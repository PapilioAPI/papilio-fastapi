from enum import Enum

import pytest
from fastapi import Request
from httpx import ASGITransport, AsyncClient

from papilio_api.auth import AuthStore
from papilio_api.fastapi import Controller, FastAPI, error_handlers, get
from papilio_api.perms import Perm


class Action(Enum):
    export = "export"


@pytest.mark.anyio
async def test_protection() -> None:
    store = AuthStore()
    calls: list[str] = []

    @store.authenticate
    async def current(request: Request) -> str | None:
        calls.append("identity")
        return request.headers.get("x-user")

    @store.authorize(Perm)
    async def read(request: Request, user: str, scope: str, permission: Perm) -> bool:
        calls.append(scope)
        return permission == Perm.read and user != "blocked"

    @store.authorize(Action)
    async def export(request: Request, user: str, scope: str, permission: Action) -> bool:
        calls.append(permission.value)
        return user == "admin"

    class Reports(Controller):
        auth_store = store
        path = "/reports"
        scope = "reports"
        perms = Perm.read

        @get("/export", perms=Action.export)
        async def report(self) -> str:
            return "ok"

    class Public(Controller):
        path = "/public"

        @get("")
        async def health(self) -> str:
            return "ok"

    app = FastAPI(controllers=[Reports, Public], exception_handlers=error_handlers())
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/public")
        assert response.status_code == 200 and not calls
        response = await client.get("/reports/export")
        assert response.status_code == 401
        response = await client.get("/reports/export", headers={"x-user": "blocked"})
        assert response.status_code == 403
        response = await client.get("/reports/export", headers={"x-user": "reader"})
        assert response.status_code == 403
        calls.clear()
        response = await client.get("/reports/export", headers={"x-user": "admin"})
        assert response.status_code == 200
        assert calls == ["identity", "reports", "export"]


def test_unregistered_checks_fail_at_startup() -> None:
    class Private(Controller):
        @get("/private", perms=Perm.read)
        async def read(self) -> str:
            return "ok"

    with pytest.raises(ValueError, match="AuthStore"):
        FastAPI(controllers=[Private])
    store = AuthStore()

    @store.authenticate
    async def current(request: Request) -> str:
        return "reader"

    with pytest.raises(ValueError, match="No authorizer"):
        FastAPI(auth_store=store, controllers=[Private])
