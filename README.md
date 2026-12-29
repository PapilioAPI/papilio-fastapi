<div align="center">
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
    <a href="https://github.com/PapilioAPI/papilio-fastapi/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-fastapi/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Group FastAPI routes in controllers, publish response schemas and map application errors to HTTP responses. Configure permissions and rate limits on the routes that need them.

Import `AuthStore`, `Perm`, `Verifier` and `Authorizer` from [`papilio_http.auth`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md). Your application supplies the identity and access rules.

## Installation

```sh
python -m pip install papilio-fastapi uvicorn
```

## Quickstart

Save this as app.py. Run uvicorn app:app and open /docs to try GET /books. The response is an empty JSON array.

```python
from papilio_fastapi import Controller, FastAPI, get

class Books(Controller):
    path = "/books"

    @get("")
    async def index(self) -> list[str]:
        return []

app = FastAPI(controllers=[Books])
```

## Optional features

`dishka`, `cursor`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cli`

```sh
python -m pip install "papilio-fastapi[dishka]"
```

## Guides

- [FastAPI quickstart](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/README.md)
- [Authentication in FastAPI](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/authentication.md)
- [Authorization in FastAPI](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/authorization.md)
- [Run FastAPI from the command line](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/cli.md)
- [Conditional requests](https://github.com/PapilioAPI/papilio-fastapi/blob/main/docs/fastapi/conditional.md)

## Related packages

[`papilio-http`](https://github.com/PapilioAPI/papilio-http) · [`papilio-litestar`](https://github.com/PapilioAPI/papilio-litestar) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-fastapi/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-fastapi/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-fastapi/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-fastapi/blob/main/SECURITY.md)
