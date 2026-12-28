<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio FastAPI">
  </picture>
  <h1>Papilio FastAPI</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Group FastAPI routes in controllers, publish response schemas and apply error handlers, permissions and limits at the appropriate scope.

Group endpoints in controllers. Configure error conversion, response descriptions and permissions where they apply. Install only the integrations used by your routes.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

```sh
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" .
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
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" "papilio-http @ git+https://github.com/PapilioAPI/papilio-http.git@main" ".[dishka]"
```

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-fastapi/issues)
