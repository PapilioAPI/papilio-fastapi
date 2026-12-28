from dishka import AsyncContainer
from papilio_auth import Authorizer, Verifier
from papilio_http.auth import AuthStore

from ..._native import Request
from ...security import HTTPBearer


class DishkaAuthStore(AuthStore):
    """Use services from the current request container."""

    def bearer(self, service: object = Verifier) -> None:
        extract = HTTPBearer(auto_error=False)

        async def identity(request: Request) -> object | None:
            credentials = await extract(request)
            if credentials is None:
                return None
            container: AsyncContainer = request.state.dishka_container
            verifier: Verifier[object] = await container.get(service)
            return verifier.verify(credentials.credentials)

        self.authenticate(identity)

    def permission(self, kind: type, service: object = Authorizer) -> None:

        async def check(request: Request, user: object, scope: str, permission: int) -> None:
            container: AsyncContainer = request.state.dishka_container
            authorizer: Authorizer[object] = await container.get(service)
            await authorizer.authorize(user, scope, permission)

        self.authorize(kind)(check)
