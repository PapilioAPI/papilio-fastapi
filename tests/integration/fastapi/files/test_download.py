from collections.abc import AsyncGenerator

import pytest

from papilio_api.errors import PayloadTooLargeError, UnsupportedMediaTypeError
from papilio_api.fastapi.files import binary_request, binary_response, download
from papilio_api.files import Image, UploadPolicy


async def source() -> AsyncGenerator[bytes, None]:
    yield b"abc"
    yield b"def"


@pytest.mark.anyio
async def test_download_headers_and_chunks() -> None:
    response = download(source(), filename="گزارش.pdf", size=6)
    assert response.headers["content-disposition"].startswith("attachment; filename*=UTF-8''")
    assert response.headers["content-length"] == "6"
    assert response.headers["x-content-type-options"] == "nosniff"
    assert [chunk async for chunk in response.body_iterator] == [b"abc", b"def"]
    assert binary_request()["requestBody"] == binary_response()[200]
    with pytest.raises(ValueError):
        download(source(), filename="file\r\nheader")


@pytest.mark.anyio
async def test_streaming_limit() -> None:
    stream = await UploadPolicy(max_bytes=3).open(source())
    with pytest.raises(PayloadTooLargeError):
        async for _ in stream:
            pass


@pytest.mark.anyio
async def test_reject_before_writing() -> None:
    pytest.importorskip("magic")
    with pytest.raises(UnsupportedMediaTypeError):
        await UploadPolicy(accept=(Image,)).open(source())
