<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio FastAPI">
  </picture>
  <h1>Papilio FastAPI</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

ساخت کنترلرهای FastAPI، مستندسازی پاسخ‌ها، تبدیل خطا و اعمال دسترسی و محدودیت درخواست.

مسیرها را در کنترلر گروه‌بندی کنید. تبدیل خطا، مستندات پاسخ و مجوز را در محدودهٔ لازم تنظیم کنید.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" .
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
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" ".[dishka]"
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-fastapi/issues)
