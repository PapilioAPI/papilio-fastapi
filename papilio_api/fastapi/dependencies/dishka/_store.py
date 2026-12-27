from typing import TypeVar

from dishka import AsyncContainer

from ....auth import AuthStore
from ....permissions import Authorizer, Verifier
from ..._native import Request
from ...security import HTTPBearer

_User = TypeVar("_User")


class DishkaAuthStore(AuthStore):
    """Use services from the current request container."""

    def bearer(self, service: type[Verifier[_User]]) -> None:
        extract = HTTPBearer(auto_error=False)

        @self.authenticate
        async def identity(request: Request) -> _User | None:
            credentials = await extract(request)
            if credentials is None:
                return None
            container: AsyncContainer = request.state.dishka_container
            verifier = await container.get(service)
            return verifier.verify(credentials.credentials)

    def permission(self, kind: type, service: type[Authorizer[_User]]) -> None:
        @self.authorize(kind)
        async def check(request: Request, user: _User, scope: str, permission: int) -> None:
            container: AsyncContainer = request.state.dishka_container
            authorizer = await container.get(service)
            await authorizer.authorize(user, scope, permission)
