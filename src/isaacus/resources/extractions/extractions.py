# File generated from our OpenAPI spec by Pristine SDK. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING

from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource

if TYPE_CHECKING:
    from .qa.qa import (
        QAResource,
        AsyncQAResource,
        QAResourceWithRawResponse,
        AsyncQAResourceWithRawResponse,
        QAResourceWithStreamingResponse,
        AsyncQAResourceWithStreamingResponse,
    )

else:
    # A nested resource's module is imported when one of its names is first used, so that using this resource does not import those beneath it.
    _MODULES = {
        f"{prefix}{name}Resource{suffix}": module
        for name, module in [("QA", ".qa.qa")]
        for prefix in ("", "Async")
        for suffix in ("", "WithRawResponse", "WithStreamingResponse")
    }

    def __getattr__(name: str) -> object:
        if name not in _MODULES:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

        import importlib

        value = getattr(importlib.import_module(_MODULES[name], __package__), name)
        globals()[name] = value
        return value


__all__ = ["ExtractionsResource", "AsyncExtractionsResource"]


class ExtractionsResource(SyncAPIResource):
    @cached_property
    def qa(self) -> QAResource:
        """Extract information from documents with an Isaacus extraction model."""
        from .qa.qa import QAResource

        return QAResource(self._client)

    @cached_property
    def with_raw_response(self) -> ExtractionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/isaacus-dev/isaacus-python#accessing-raw-response-data-eg-headers
        """
        return ExtractionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ExtractionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/isaacus-dev/isaacus-python#with_streaming_response
        """
        return ExtractionsResourceWithStreamingResponse(self)


class AsyncExtractionsResource(AsyncAPIResource):
    @cached_property
    def qa(self) -> AsyncQAResource:
        """Extract information from documents with an Isaacus extraction model."""
        from .qa.qa import AsyncQAResource

        return AsyncQAResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncExtractionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/isaacus-dev/isaacus-python#accessing-raw-response-data-eg-headers
        """
        return AsyncExtractionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncExtractionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/isaacus-dev/isaacus-python#with_streaming_response
        """
        return AsyncExtractionsResourceWithStreamingResponse(self)


class ExtractionsResourceWithRawResponse:
    def __init__(self, extractions: ExtractionsResource) -> None:
        self._extractions = extractions

    @cached_property
    def qa(self) -> QAResourceWithRawResponse:
        """Extract information from documents with an Isaacus extraction model."""
        from .qa.qa import QAResourceWithRawResponse

        return QAResourceWithRawResponse(self._extractions.qa)


class AsyncExtractionsResourceWithRawResponse:
    def __init__(self, extractions: AsyncExtractionsResource) -> None:
        self._extractions = extractions

    @cached_property
    def qa(self) -> AsyncQAResourceWithRawResponse:
        """Extract information from documents with an Isaacus extraction model."""
        from .qa.qa import AsyncQAResourceWithRawResponse

        return AsyncQAResourceWithRawResponse(self._extractions.qa)


class ExtractionsResourceWithStreamingResponse:
    def __init__(self, extractions: ExtractionsResource) -> None:
        self._extractions = extractions

    @cached_property
    def qa(self) -> QAResourceWithStreamingResponse:
        """Extract information from documents with an Isaacus extraction model."""
        from .qa.qa import QAResourceWithStreamingResponse

        return QAResourceWithStreamingResponse(self._extractions.qa)


class AsyncExtractionsResourceWithStreamingResponse:
    def __init__(self, extractions: AsyncExtractionsResource) -> None:
        self._extractions = extractions

    @cached_property
    def qa(self) -> AsyncQAResourceWithStreamingResponse:
        """Extract information from documents with an Isaacus extraction model."""
        from .qa.qa import AsyncQAResourceWithStreamingResponse

        return AsyncQAResourceWithStreamingResponse(self._extractions.qa)
