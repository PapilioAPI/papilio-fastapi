<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio FastAPI">
  </picture>
  <h1>Papilio FastAPI</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Group FastAPI routes in controllers, publish response schemas and map application errors to HTTP responses. Configure permissions and rate limits on the routes that need them.

Import `AuthStore`, `Perm`, `Verifier` and `Authorizer` from [`papilio_http.auth`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md). Your application supplies the identity and access rules.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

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

Example installation

```sh
python -m pip install "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" ".[dishka]"
```

## Related packages

[`papilio-http`](https://github.com/PapilioAPI/papilio-http) · [`papilio-litestar`](https://github.com/PapilioAPI/papilio-litestar) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-fastapi/issues)
