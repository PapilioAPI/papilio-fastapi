<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio FastAPI">
  </picture>
  <h1>Papilio FastAPI</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-fastapi/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-fastapi/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-fastapi?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-fastapi/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-fastapi/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-fastapi/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

مسیرهای FastAPI را در کنترلرها گروه‌بندی کنید، ساختار پاسخ‌ها را در OpenAPI نشان دهید و خطاهای برنامه را به پاسخ HTTP تبدیل کنید. مجوز و محدودیت درخواست را روی مسیرهای موردنظر تنظیم کنید.

کلاس‌های `AuthStore`، `Perm`، `Verifier` و `Authorizer` را از [`papilio_http.auth`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md) بگیرید. برنامهٔ شما هویت و قواعد دسترسی را تعیین می‌کند.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-fastapi uvicorn
```

</div>

## نمونهٔ استفاده

کد را در app.py ذخیره و با دستور uvicorn app:app اجرا کنید. در مسیر /docs درخواست GET /books را آزمایش کنید. پاسخ یک آرایهٔ خالی است.

<div dir="ltr">

```python
from papilio_fastapi import Controller, FastAPI, get

class Books(Controller):
    path = "/books"

    @get("")
    async def index(self) -> list[str]:
        return []

app = FastAPI(controllers=[Books])
```

</div>

## امکانات اختیاری

`dishka`, `cursor`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cli`

<div dir="ltr">

```sh
python -m pip install "papilio-fastapi[dishka]"
```

</div>

## راهنماهای کاربردی

- [FastAPI quickstart](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/README.md)
- [Authentication in FastAPI](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/authentication.md)
- [Authorization in FastAPI](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/authorization.md)
- [Run FastAPI from the command line](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/cli.md)
- [Conditional requests](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/conditional.md)

## بسته‌های مرتبط

[`papilio-http`](https://github.com/PapilioAPI/papilio-http) · [`papilio-litestar`](https://github.com/PapilioAPI/papilio-litestar) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-fastapi/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-fastapi/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-fastapi/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-fastapi/blob/main/SECURITY.md)

</div>
