from collections.abc import AsyncGenerator, Callable

from papilio_http.errors.mapping import Converter, convert


def translate(
    handlers: dict[type[Exception], Converter],
) -> Callable[[], AsyncGenerator[None, None]]:
    caught = tuple(handlers)

    async def dependency() -> AsyncGenerator[None, None]:
        try:
            yield
        except caught as exc:
            for cls in type(exc).__mro__:
                if cls in handlers:
                    raise convert(handlers[cls], exc) from exc
            raise

    return dependency
