from collections.abc import AsyncIterable

from papilio_http.transport.download import download_headers

from .._native import StreamingResponse


def download(
    chunks: AsyncIterable[bytes],
    *,
    filename: str,
    media_type: str = "application/octet-stream",
    size: int | None = None,
    inline: bool = False,
) -> StreamingResponse:
    """Stream bytes using a safe Content-Disposition and an optional known size."""
    headers = download_headers(filename, size, inline)
    return StreamingResponse(chunks, media_type=media_type, headers=headers)


def _content(media_types: tuple[str, ...]) -> dict[str, object]:
    return {
        "content": {
            mime: {"schema": {"type": "string", "format": "binary"}}
            for mime in media_types or ("application/octet-stream",)
        }
    }


def binary_request(*media_types: str) -> dict[str, object]:
    return {"requestBody": _content(media_types)}


def binary_response(*media_types: str, status: int = 200) -> dict[int | str, dict[str, object]]:
    return {status: _content(media_types)}
