# Papilio FastAPI architecture

Group FastAPI routes in controllers, publish response schemas and apply error handlers, permissions and limits at the appropriate scope.

## Usage boundary

Group endpoints in controllers. Configure error conversion, response descriptions and permissions where they apply. Install only the integrations used by your routes.

## Package boundary

The repository builds `papilio_fastapi` from the directory of the same name at the repository root. Start at [the public API](papilio_fastapi/__init__.py).

The package groups its public code under `conditional`, `errors`, `files`, `inputs`, `lifecycle`, `middleware`, `pagination`, `responses`, `routing`, `security`, `testing`.

## Family dependencies

```mermaid
graph LR
    papilio-fastapi --> papilio-auth
    papilio-fastapi --> papilio-http
    papilio-fastapi -. optional .-> papilio-cli
```

## Import migration

This project owns the `fastapi` functionality extracted from `papilio-api`. Import it through `papilio_fastapi`. [See usage](docs/README.md).
