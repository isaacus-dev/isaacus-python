from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple, Union, Mapping, TypeVar, Optional, Sequence, cast
from datetime import date, datetime
from urllib.parse import quote, unquote, parse_qs, quote_plus, unquote_plus
from typing_extensions import Literal, get_args

from ._types import Omit, NotGiven, ArrayFormat, NestedFormat, not_given
from ._utils import flatten
from ._utils._json import openapi_dumps

_T = TypeVar("_T")

PrimitiveData = Union[str, int, float, bool, None]
# this should be Data = Union[PrimitiveData, "List[Data]", "Tuple[Data]", "Mapping[str, Data]"]
# https://github.com/microsoft/pyright/issues/3555
Data = Union[PrimitiveData, List[Any], Tuple[Any], "Mapping[str, Any]", "Styled"]
Params = Mapping[str, Data]


class Querystring:
    array_format: ArrayFormat
    nested_format: NestedFormat

    def __init__(
        self,
        *,
        array_format: ArrayFormat = "repeat",
        nested_format: NestedFormat = "brackets",
    ) -> None:
        self.array_format = array_format
        self.nested_format = nested_format

    def parse(self, query: str) -> Mapping[str, object]:
        # Note: custom format syntax is not supported yet
        return parse_qs(query)

    def stringify(
        self,
        params: Params,
        *,
        array_format: ArrayFormat | NotGiven = not_given,
        nested_format: NestedFormat | NotGiven = not_given,
    ) -> str:
        # Each name and value is percent-encoded as `application/x-www-form-urlencoded` has it, so a space is `+`. A pair whose name is `_Encoded` is encoded already, keeping its separators, such as the commas between the items of a comma-separated list.
        opts = Options(qs=self, array_format=array_format, nested_format=nested_format)
        return "&".join(
            f"{key}={value}"
            if isinstance(key, _Encoded)
            else f"{quote_plus(key, safe='')}={quote_plus(value, safe='')}"
            for key, value in flatten([self._stringify_item(key, value, opts) for key, value in params.items()])
        )

    def stringify_items(
        self,
        params: Params,
        *,
        array_format: ArrayFormat | NotGiven = not_given,
        nested_format: NestedFormat | NotGiven = not_given,
    ) -> list[tuple[str, str]]:
        opts = Options(
            qs=self,
            array_format=array_format,
            nested_format=nested_format,
        )
        return [
            (unquote_plus(key), unquote_plus(value)) if isinstance(key, _Encoded) else (key, value)
            for key, value in flatten([self._stringify_item(key, value, opts) for key, value in params.items()])
        ]

    def _stringify_item(
        self,
        key: str,
        value: Data,
        opts: Options,
    ) -> list[tuple[str, str]]:
        if isinstance(value, Styled):
            return list(value.pairs)

        if isinstance(value, Mapping):
            items: list[tuple[str, str]] = []
            nested_format = opts.nested_format
            for subkey, subvalue in value.items():
                items.extend(
                    self._stringify_item(
                        # TODO: error if unknown format
                        f"{key}.{subkey}" if nested_format == "dots" else f"{key}[{subkey}]",
                        subvalue,
                        opts,
                    )
                )
            return items

        if isinstance(value, (list, tuple)):
            array_format = opts.array_format
            if array_format == "comma":
                # A list or mapping has no text of its own inside a comma-separated value, so it is refused rather than sent as its Python representation.
                if any(isinstance(item, (list, tuple, Mapping)) for item in value):
                    raise TypeError(
                        f"The query parameter {key} is comma-separated, so it cannot contain a list or a mapping."
                    )

                # Each item is encoded before the items are joined, so that a comma inside an item is told apart from the commas between them.
                return [
                    (
                        _Encoded(quote_plus(key, safe="")),
                        ",".join(
                            quote_plus(self._primitive_value_to_str(item), safe="")
                            for item in value
                            if item is not None
                        ),
                    ),
                ]
            elif array_format == "repeat":
                items = []
                for item in value:
                    items.extend(self._stringify_item(key, item, opts))
                return items
            elif array_format == "indices":
                items = []
                for i, item in enumerate(value):
                    items.extend(self._stringify_item(f"{key}[{i}]", item, opts))
                return items
            elif array_format == "brackets":
                items = []
                key = key + "[]"
                for item in value:
                    items.extend(self._stringify_item(key, item, opts))
                return items
            else:
                raise NotImplementedError(
                    f"Unknown array_format value: {array_format}, choose from {', '.join(get_args(ArrayFormat))}"
                )

        return [] if value is None else [(key, self._primitive_value_to_str(value))]

    def _primitive_value_to_str(self, value: PrimitiveData) -> str:
        # copied from httpx
        if value is True:
            return "true"
        elif value is False:
            return "false"
        elif value is None:
            return ""
        return str(value)


_qs = Querystring()
parse = _qs.parse
stringify = _qs.stringify
stringify_items = _qs.stringify_items


class Options:
    array_format: ArrayFormat
    nested_format: NestedFormat

    def __init__(
        self,
        qs: Querystring = _qs,
        *,
        array_format: ArrayFormat | NotGiven = not_given,
        nested_format: NestedFormat | NotGiven = not_given,
    ) -> None:
        self.array_format = qs.array_format if isinstance(array_format, NotGiven) else array_format
        self.nested_format = qs.nested_format if isinstance(nested_format, NotGiven) else nested_format


Style = Literal["form", "spaceDelimited", "pipeDelimited", "deepObject", "json"]
"""How a parameter is written: in one of OpenAPI's query styles, or as JSON where the parameter's `content` is JSON."""

_DELIMITERS = {"form": ",", "spaceDelimited": "%20", "pipeDelimited": "%7C"}


class _Encoded(str):
    """The name of a query pair whose name and value are percent-encoded already."""


def _encode(text: str, *, reserved: bool = False) -> str:
    """Percent-encode text as RFC 6570 does: every character but the unreserved ones, or, where `reserved`, keeping the reserved characters a query may hold and percent-encoded triples. `[`, `]`, and `#` cannot be in a query, and `&`, `=`, and `+` mean something in one, so they are encoded even then."""
    if not reserved:
        return quote(text, safe="")
    return re.sub(r"%(?![0-9A-Fa-f]{2})", "%25", quote(text, safe=":/?@!$'()*,;%"))


def _text(value: object, name: str) -> str:
    """Return a single value as the text OpenAPI writes it in: a Boolean in lowercase, `None` as nothing, a date or time in ISO 8601, anything else as `str()` does."""
    if isinstance(value, (list, tuple, Mapping)):
        raise TypeError(
            f"The parameter {name} has a list or mapping inside a list or mapping, which its style cannot serialize."
        )
    if value is True:
        return "true"
    if value is False:
        return "false"
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return str(value)


def styled_pairs(
    name: str, value: object, *, style: Style = "form", explode: bool = True, reserved: bool = False
) -> List[Tuple[str, str]]:
    """Return a parameter as the name and value pairs OpenAPI's style writes it in, each percent-encoded.

    An array is a pair for each item where it explodes, else one pair whose value joins the items with the style's delimiter. An object is a pair for each property where it explodes, named after the property, else one pair joining each property's name and value. `deepObject` names each property `name[property]`, and `json` sends the value as JSON. `None` is left out.
    """
    key = _encode(name)

    if value is None:
        return []

    if style == "json":
        return [(key, _encode(openapi_dumps(value).decode(), reserved=reserved))]

    if isinstance(value, Mapping):
        entries = [(str(k), v) for k, v in cast("Mapping[object, object]", value).items() if v is not None]

        if style == "deepObject":
            return [
                pair
                for k, v in entries
                for pair in styled_pairs(f"{name}[{k}]", v, style="deepObject", reserved=reserved)
            ]

        if explode:
            return [(_encode(k), _encode(_text(v, name), reserved=reserved)) for k, v in entries]

        if not entries:
            return []

        return [
            (
                key,
                _DELIMITERS[style].join(
                    _encode(part, reserved=reserved) for k, v in entries for part in (k, _text(v, name))
                ),
            )
        ]

    if isinstance(value, (list, tuple)):
        items = [
            _encode(_text(item, name), reserved=reserved)
            for item in cast("Sequence[object]", value)
            if item is not None
        ]

        if explode or style == "deepObject":
            return [(key, item) for item in items]

        return [(key, _DELIMITERS[style].join(items))] if items else []

    return [(key, _encode(_text(value, name), reserved=reserved))]


class Styled:
    """A query parameter written in an OpenAPI style, as pairs whose names and values are percent-encoded already."""

    pairs: List[Tuple[str, str]]

    def __init__(
        self, name: str, value: object, *, style: Style = "form", explode: bool = True, reserved: bool = False
    ) -> None:
        self.pairs = [
            (_Encoded(key), text)
            for key, text in styled_pairs(name, value, style=style, explode=explode, reserved=reserved)
        ]


def style_query(
    query: Optional[Mapping[str, Any]], styles: Mapping[str, Tuple[Style, bool, bool]]
) -> Optional[Mapping[str, Any]]:
    """Return a query whose parameters named in `styles` are written in their OpenAPI style, given as the style, whether it explodes, and whether it keeps reserved characters, or `None` where the query is `None`."""
    if query is None:
        return None

    return {
        key: Styled(key, value, style=styles[key][0], explode=styles[key][1], reserved=styles[key][2])
        if key in styles
        else value
        for key, value in query.items()
    }


def cookie_text(cookies: Mapping[str, object], styles: Mapping[str, Tuple[Style, bool]]) -> Union[str, NotGiven]:
    """Return the `Cookie` header of the cookie parameters given, each written in OpenAPI's `form` style, or as JSON, and joined by `; `, or `not_given` where none is given."""
    pairs = [
        pair
        for name, value in cookies.items()
        if value is not None and not isinstance(value, (NotGiven, Omit))
        for pair in styled_pairs(name, value, style=styles[name][0], explode=styles[name][1])
    ]
    return "; ".join(f"{key}={text}" for key, text in pairs) if pairs else not_given


Encoding = Tuple[Union[Style, Literal["text"]], bool, bool]
"""How a property of a form or multipart body is written: in an OpenAPI style, given as the style, whether it explodes, and whether it keeps reserved characters, or as `json` or `text` by its content type."""


class FormBody(Dict[str, object]):
    """A form or multipart body, with how each property that its `encoding` names is written, and the content type of each multipart part it names."""

    encodings: Mapping[str, Encoding]
    part_types: Mapping[str, str]

    def __init__(
        self, body: Optional[Mapping[str, object]], encodings: Mapping[str, Encoding], part_types: Mapping[str, str]
    ) -> None:
        super().__init__(body or {})
        self.encodings = encodings
        self.part_types = part_types


def content_parts(name: str, value: object, media: Optional[str]) -> List[Tuple[str, str, bool]]:
    """Return a property of a form body written by its content type, as its name, its text, and whether the text is JSON: each item of an array separately, leaving out `None`, a mapping or a value whose content type is `json` as JSON, and anything else as text."""
    if isinstance(value, (list, tuple)):
        return [
            part
            for item in cast("Sequence[object]", value)
            if item is not None
            for part in content_parts(name, item, media)
        ]

    if media == "json" or isinstance(value, Mapping):
        return [(name, openapi_dumps(value).decode(), True)]

    return [(name, _text(value, name), False)]


def form_text(body: Mapping[str, object], encodings: Mapping[str, Encoding]) -> str:
    """Return a form body as `application/x-www-form-urlencoded`: each property its `encoding` gives a style in that style, as a query parameter, and each other property by its content type, percent-encoded as RFC 1866 asks, with a space as `+`."""
    pairs: List[Tuple[str, str]] = []

    for name, value in body.items():
        style, explode, reserved = encodings.get(name, ("text", False, False))

        if style not in ("json", "text"):
            pairs.extend(styled_pairs(name, value, style=cast(Style, style), explode=explode, reserved=reserved))
            continue

        pairs.extend(
            (quote_plus(key, safe=""), quote_plus(text, safe="")) for key, text, _ in content_parts(name, value, style)
        )

    return "&".join(f"{key}={text}" for key, text in pairs)


def form_data_parts(
    body: Mapping[str, object], encodings: Mapping[str, Encoding], part_types: Mapping[str, str]
) -> List[Tuple[str, Tuple[None, bytes, Optional[str]]]]:
    """Return the parts of a multipart body, other than its files, as `httpx` takes them: each property its `encoding` gives a style as a part for each pair of that style, and each other property by its content type, as text, or as JSON with the content type `application/json`, unless its `encoding` names another."""
    parts: List[Tuple[str, Tuple[None, bytes, Optional[str]]]] = []

    for name, value in body.items():
        style, explode, reserved = encodings.get(name, ("text", False, False))

        if style not in ("json", "text"):
            pairs = styled_pairs(name, value, style=cast(Style, style), explode=explode, reserved=reserved)
            parts.extend((unquote(key), (None, unquote(text).encode(), part_types.get(name))) for key, text in pairs)
            continue

        parts.extend(
            (key, (None, text.encode(), part_types.get(name, "application/json" if is_json else None)))
            for key, text, is_json in content_parts(name, value, style)
        )

    return parts
