import re
import pytest
from unittest.mock import Mock


def validate_national_code(code):
    if not isinstance(code, str):
        return False

    if not re.fullmatch(r"\d{10}", code):
        return False

    if len(set(code)) == 1:
        return False

    check = int(code[9])
    total = sum(int(code[i]) * (10 - i) for i in range(9))
    remainder = total % 11

    expected = remainder if remainder < 2 else 11 - remainder

    return check == expected


def validate_national_id(national_id):
    if not isinstance(national_id, str):
        return False

    if not re.fullmatch(r"\d{11}", national_id):
        return False

    if len(set(national_id)) == 1:
        return False

    return True


def validate_password(password):
    if not isinstance(password, str):
        return False

    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"\d", password):
        return False

    if not re.search(r"[^A-Za-z0-9]", password):
        return False

    return True


def real_user_login(client, national_code, password):

    if not validate_national_code(national_code):
        raise ValueError("کد ملی نامعتبر است")

    if not validate_password(password):
        raise ValueError("رمز عبور معتبر نیست")

    return client.login(
        national_code=national_code,
        password=password
    )


def legal_user_login(client, national_id, password):

    if not validate_national_id(national_id):
        raise ValueError("شناسه ملی نامعتبر است")

    if not validate_password(password):
        raise ValueError("رمز عبور معتبر نیست")

    return client.login(
        national_id=national_id,
        password=password
    )


def forgot_password(
    client,
    national_code,
    sms_code,
    new_password,
    confirm_password
):

    if not validate_national_code(national_code):
        raise ValueError("کد ملی نامعتبر است")

    if not re.fullmatch(r"\d{6}", sms_code):
        raise ValueError("رمز پیامکی باید ۶ رقم باشد")

    if not validate_password(new_password):
        raise ValueError("رمز عبور جدید معتبر نیست")

    if not confirm_password:
        raise ValueError("تکرار رمز عبور نباید خالی باشد")

    if new_password != confirm_password:
        raise ValueError("رمز جدید و تکرار آن یکسان نیستند")

    return client.reset_password(
        national_code=national_code,
        sms_code=sms_code,
        new_password=new_password
    )



@pytest.fixture
def client():
    mock_client = Mock()
    mock_client.login.return_value = {
        "success": True,
        "message": "ورود موفقیت‌آمیز بود"
    }

    mock_client.reset_password.return_value = {
        "success": True,
        "message": "رمز عبور با موفقیت تغییر یافت"
    }

    return mock_client



def test_real_user_login(client):

    result = real_user_login(
        client,
        "8724777021",
        "RealUser@123"
    )

    assert result["success"] is True

    client.login.assert_called_once_with(
        national_code="8724777021",
        password="RealUser@123"
    )



def test_legal_user_login(client):

    result = legal_user_login(
        client,
        "76774682677",
        "LegalUser@123"
    )

    assert result["success"] is True

    client.login.assert_called_once_with(
        national_id="76774682677",
        password="LegalUser@123"
    )



def test_forgot_password(client):

    result = forgot_password(
        client,
        "8724777021",
        "654321",
        "NewPassword@123",
        "NewPassword@123"
    )

    assert result["success"] is True

    client.reset_password.assert_called_once()



@pytest.mark.parametrize("code", [
    "",
    "123",
    "12345678901",
    "abcdefghij",
    "1111111111",
    "1234567890"
])

def test_invalid_national_codes(code):

    assert validate_national_code(code) is False



@pytest.mark.parametrize("national_id", [
    "",
    "123",
    "123456789012",
    "abcdefghijk",
    "11111111111"
])

def test_invalid_national_ids(national_id):

    assert validate_national_id(national_id) is False



@pytest.mark.parametrize("password", [
    "",
    "123456",
    "password",
    "PASSWORD123",
    "Password123",
    "Pass@1"
])

def test_invalid_passwords(password):

    assert validate_password(password) is False



@pytest.mark.parametrize("password", [
    "Password@123",
    "TestUser#456",
    "SeminUser@2026"
])

def test_valid_passwords(password):

    assert validate_password(password) is True



def test_password_mismatch(client):

    with pytest.raises(ValueError, match="یکسان نیستند"):

        forgot_password(
            client,
            "8724777021",
            "654321",
            "NewPassword@123",
            "DifferentPassword@123"
        )

    client.reset_password.assert_not_called()




@pytest.mark.parametrize("sms_code", [
    "",
    "123",
    "1234567",
    "abcdef",
    "12ab56"
])

def test_invalid_sms_code(client, sms_code):

    with pytest.raises(ValueError):

        forgot_password(
            client,
            "8724777021",
            sms_code,
            "NewPassword@123",
            "NewPassword@123"
        )

    client.reset_password.assert_not_called()



def test_empty_password(client):

    with pytest.raises(ValueError):

        real_user_login(
            client,
            "8724777021",
            ""
        )

    client.login.assert_not_called()


def test_empty_national_code(client):

    with pytest.raises(ValueError):

        real_user_login(
            client,
            "",
            "RealUser@123"
        )

    client.login.assert_not_called()



if __name__ == "__main__":
    pytest.main(["-v", __file__])