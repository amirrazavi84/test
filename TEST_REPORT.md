# گزارش تست پروژه

## محدوده اجرا
این گزارش مربوط به تست‌های خودکار موجود در `tests/test_auth.py` است. تست‌ها از Mock استفاده می‌کنند و به سامانه واقعی سمین متصل نیستند.

## دسته‌بندی تست‌ها
- تست موفق ورود کاربر حقیقی
- تست موفق ورود کاربر حقوقی (با اعتبارسنجی قالب شناسه)
- تست موفق جریان درخواست بازیابی رمز عبور
- تست داده‌های نامعتبر کد ملی، شناسه ملی، رمز عبور و رمز پیامکی
- تست عدم تطابق رمز جدید و تکرار آن
- بررسی اینکه در ورودی نامعتبر، متد سرویس فراخوانی نشود

## اجرای گزارش
برای اجرای تست‌ها:

```bash
pytest -v -ra
```

خروجی واقعی اجرای تست را پس از اجرا در همین فایل یا در بخش Releases/Actions مخزن ثبت کنید. تا پیش از اجرای تست در محیط خودتان، تعداد تست‌های موفق یا نتیجه Pass/Fail را قطعی اعلام نکنید.

## محدودیت‌ها
1. پاسخ سرویس با Mock شبیه‌سازی شده است.
2. صحت اعتبارسنجی شناسه ملی حقوقی هنوز فقط در سطح قالب بررسی می‌شود.
3. انقضا و اعتبار سمت سرور رمز پیامکی بررسی نمی‌شود.
4. اتصال API، رابط کاربری، پایگاه داده و تست End-to-End در محدوده این نسخه نیست.

## اجرای محلی هنگام ساخت بسته

دستور اجرا: `python -m pytest -q`

کد خروج: `0`

خروجی:

```text
[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m                                        [100%][0m
[32m[32m[1m33 passed[0m[32m in 0.15s[0m[0m
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
```
