# Papilio FastAPI guide

Group FastAPI routes in controllers, publish response schemas and apply error handlers, permissions and limits at the appropriate scope.

```python
from papilio_fastapi import Controller, FastAPI, get


class Books(Controller):
    path = "/books"

    @get("")
    async def index(self) -> list[str]:
        return []


app = FastAPI(controllers=[Books])
```

## Guides

- [FastAPI quickstart](fastapi/README.md)
- [Authentication in FastAPI](fastapi/authentication.md)
- [Authorization in FastAPI](fastapi/authorization.md)
- [Run FastAPI from the command line](fastapi/cli.md)
- [Conditional requests](fastapi/conditional.md)
- [Dishka with FastAPI](fastapi/dishka.md)
- [Files and streaming with FastAPI](fastapi/files.md)
- [Route versions and lifecycle](fastapi/lifecycle.md)
- [Request logging](fastapi/logging.md)
- [FastAPI middleware](fastapi/middleware.md)
- [Document error responses in FastAPI](fastapi/openapi.md)
- [Testing, readiness, and telemetry](fastapi/operations.md)
- [Query models](fastapi/query.md)
- [Request ID](fastapi/request-id.md)
- [FastAPI responses](fastapi/responses.md)
- [Request validation and write routes](fastapi/validation.md)

## Optional dependencies

- `dishka` — `dishka>=1.10.1,<2`
- `cursor` — `papilio-http[cursor]==0.1.0.dev0`
- `rate-limit` — `papilio-http[rate-limit]==0.1.0.dev0`
- `rate-limit-redis` — `papilio-http[rate-limit-redis]==0.1.0.dev0`
- `search` — `papilio-http[search]==0.1.0.dev0`
- `files` — `papilio-http[files]==0.1.0.dev0`
- `cli` — `fastapi-cli>=0.0.34,<0.1`, `papilio-cli==0.1.0.dev0`

## Commands

- `papilio-fastapi` → `papilio_fastapi._cli.fastapi:main`
