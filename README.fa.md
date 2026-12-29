<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio FastAPI">
  </picture>
  <h1>Papilio FastAPI</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

مسیرهای FastAPI را در کنترلرها گروه‌بندی کنید، ساختار پاسخ‌ها را در OpenAPI نشان دهید و خطاهای برنامه را به پاسخ HTTP تبدیل کنید. مجوز و محدودیت درخواست را روی مسیرهای موردنظر تنظیم کنید.

کلاس‌های `AuthStore`، `Perm`، `Verifier` و `Authorizer` را از [`papilio_http.auth`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md) بگیرید. برنامهٔ شما هویت و قواعد دسترسی را تعیین می‌کند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from papilio_fastapi import Controller, FastAPI, get


class Books(Controller):
    path = "/books"

    @get("")
    async def index(self) -> list[str]:
        return []


app = FastAPI(controllers=[Books])
```

## امکانات اختیاری

`dishka`, `cursor`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cli`

نمونهٔ نصب

```sh
python -m pip install "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" ".[dishka]"
```

## بسته‌های مرتبط

[`papilio-http`](https://github.com/PapilioAPI/papilio-http) · [`papilio-litestar`](https://github.com/PapilioAPI/papilio-litestar) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-fastapi/issues)
