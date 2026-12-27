from typing import Annotated

import httpx
import pytest
from dishka import Provider, Scope, make_async_container

from papilio_api.errors import ForbiddenError
from papilio_api.fastapi import Controller, Depends, FastAPI, error_handlers, get
from papilio_api.fastapi.dependencies.dishka import authenticate, authorize, setup_dishka
from papilio_api.permissions import Authorizer, Perm, Verifier


class Tokens:
    def verify(self, token: str) -> str | None:
        return None if token == "invalid" else token


class Denied(Exception):
    code = "denied"


class Policy:
    async def authorize(self, user: str, key: str, mask: int) -> None:
        if (user, key, mask) != ("reader", "reports", 1):
            raise Denied()


@pytest.mark.anyio
async def test_service_dependencies_are_opt_in() -> None:
    provider = Provider(scope=Scope.REQUEST)
    provider.provide(Tokens)
    provider.provide(Policy)
    container = make_async_container(provider)
    current = authenticate(Tokens)
    require = authorize(current, Policy)

    class Reports(Controller):
        @get("/public")
        async def public(self) -> str:
            return "public"

        @get("/reports", dependencies=[require("reports", Perm.read)])
        async def read(self, user: Annotated[str, Depends(current)]) -> str:
            return user

    app = FastAPI(
        controllers=[Reports], exception_handlers=error_handlers({Denied: ForbiddenError})
    )
    setup_dishka(container, app)
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        assert (await client.get("/public")).status_code == 200
        assert (await client.get("/reports")).status_code == 401
        for token, status in [("reader", 200), ("invalid", 401), ("guest", 403)]:
            response = await client.get("/reports", headers={"Authorization": f"Bearer {token}"})
            assert response.status_code == status
    await container.close()


@pytest.mark.anyio
@pytest.mark.parametrize("defaults", [True, False])
async def test_store_resolves_current_request_services(defaults: bool) -> None:
    from papilio_api.fastapi.dependencies.dishka import DishkaAuthStore

    provider = Provider(scope=Scope.REQUEST)
    provider.provide(Tokens)
    provider.provide(Policy)
    store = DishkaAuthStore()
    if defaults:
        provider.alias(Tokens, provides=Verifier)
        provider.alias(Policy, provides=Authorizer)
        store.bearer()
        store.permission(Perm)
    else:
        store.bearer(Tokens)
        store.permission(Perm, Policy)

    class Reports(Controller):
        scope = "reports"
        error_handlers = {Denied: ForbiddenError}

        @get("/reports", perms=Perm.read)
        async def read(self) -> str:
            return "ok"

    app = FastAPI(auth_store=store, controllers=[Reports], exception_handlers=error_handlers())
    async with make_async_container(provider) as container:
        setup_dishka(container, app)
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            for token, status in [("reader", 200), ("invalid", 401), ("guest", 403)]:
                response = await client.get(
                    "/reports", headers={"Authorization": f"Bearer {token}"}
                )
                assert response.status_code == status
