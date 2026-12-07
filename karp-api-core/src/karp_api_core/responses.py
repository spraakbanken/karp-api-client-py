"""Responses."""

from collections.abc import MutableMapping
from http import HTTPStatus

import attrs


@attrs.define
class Response[T]:
    """A response from an endpoint."""

    status_code: HTTPStatus
    content: bytes
    headers: MutableMapping[str, str]
    parsed: T | None


__all__ = ["Response"]
