import json
from typing import Any
from datetime import date
from typing_extensions import override

import pydantic

from .._compat import model_dump


def openapi_dumps(obj: Any) -> bytes:
    """
    Serialize an object to UTF-8 encoded JSON bytes.

    Extends the standard json.dumps with support for additional types
    commonly used in the SDK, such as `datetime`, `pydantic.BaseModel`, etc.
    """
    return json.dumps(
        obj,
        cls=_CustomEncoder,
        # Uses the same defaults as httpx's JSON serialization
        ensure_ascii=False,
        separators=(",", ":"),
        allow_nan=False,
    ).encode()


def is_json_media(content_type: str) -> bool:
    """Return whether a content type is JSON: one whose subtype is `json` or `x-json`, or ends in `+json`. A type of one JSON value a line, such as `application/x-ndjson`, is not JSON."""
    subtype = content_type.split(";")[0].strip().lower().rpartition("/")[2]
    return subtype in ("json", "x-json") or subtype.endswith("+json")


class JsonNull:
    """A request body of JSON `null`, as a body of `None` sends no body at all."""


json_null = JsonNull()


class _CustomEncoder(json.JSONEncoder):
    @override
    def default(self, o: Any) -> Any:
        if isinstance(o, JsonNull):
            return None
        # A date and a date with a time, which subclasses it, are sent in ISO 8601.
        if isinstance(o, date):
            return o.isoformat()
        if isinstance(o, pydantic.BaseModel):
            return model_dump(o, exclude_unset=True, mode="json", by_alias=True)
        return super().default(o)
