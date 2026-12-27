from collections.abc import Awaitable, Callable
from typing import Annotated, TypeVar

from dishka import AsyncContainer

from ....errors import UnauthorizedError
from ....permissions import Authorizer, Verifier
from ..._native import Dependency, Depends
from ...security import BearerToken
from ._native import FromDishka, inject

_User = TypeVar("_User")


def authenticate(service: type[Verifier[_User]]) -> Callable[..., Awaitable[_User]]:
    """Resolve the application's bearer verifier in the current request scope."""

    @inject
    async def current(token: BearerToken, container: FromDishka[AsyncContainer]) -> _User:
        verifier = await container.get(service)
        user = verifier.verify(token)
        if user is None:
            raise UnauthorizedError(challenge="Bearer")
        return user

    return current


def authorize(
    identity: Callable[..., Awaitable[_User]], service: type[Authorizer[_User]]
) -> Callable[[str, int], Dependency]:
    """Bind the identity once. Each protected route declares its own requirement."""
    source = Depends(identity)

    def require(scope: str, permission: int) -> Dependency:
        if not scope or permission <= 0:
            raise ValueError("Expected a scope and a positive permission mask")

        @inject
        async def check(
            user: Annotated[_User, source], container: FromDishka[AsyncContainer]
        ) -> None:
            authorizer = await container.get(service)
            await authorizer.authorize(user, scope, permission)

        return Depends(check)

    return require
