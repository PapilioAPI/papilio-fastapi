from collections.abc import Awaitable, Callable
from typing import Annotated, TypeVar

from papilio_http.errors import ForbiddenError

from .._native import Depends, HTTPException

_Identity = TypeVar("_Identity")


def authorize(
    identity: Callable[..., _Identity | Awaitable[_Identity]],
    allows: Callable[[_Identity], bool],
    *,
    code: str | None = None,
) -> Callable[..., Awaitable[_Identity]]:
    """Require a local permission check and return the authenticated identity."""
    source = Depends(identity)

    async def require_permission(user: Annotated[_Identity, source]) -> _Identity:
        if allows(user) is True:
            return user
        if code is not None:
            raise ForbiddenError(code=code)
        raise HTTPException(status_code=403, detail="Forbidden")

    return require_permission
