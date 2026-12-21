# File generated from our OpenAPI spec by Pristine SDK. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING

from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource

if TYPE_CHECKING:
    from .universal.universal import (
        UniversalResource,
        AsyncUniversalResource,
        UniversalResourceWithRawResponse,
        AsyncUniversalResourceWithRawResponse,
        UniversalResourceWithStreamingResponse,
        AsyncUniversalResourceWithStreamingResponse,
    )

else:
    # A nested resource's module is imported when one of its names is first used, so that using this resource does not import those beneath it.
    _MODULES = {
        f"{prefix}{name}Resource{suffix}": module
        for name, module in [("Universal", ".universal.universal")]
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


__all__ = ["ClassificationsResource", "AsyncClassificationsResource"]


class ClassificationsResource(SyncAPIResource):
    @cached_property
    def universal(self) -> UniversalResource:
        """Classify documents with an Isaacus classification model."""
        from .universal.universal import UniversalResource

        return UniversalResource(self._client)

    @cached_property
    def with_raw_response(self) -> ClassificationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/isaacus-dev/isaacus-python#accessing-raw-response-data-eg-headers
        """
        return ClassificationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ClassificationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/isaacus-dev/isaacus-python#with_streaming_response
        """
        return ClassificationsResourceWithStreamingResponse(self)


class AsyncClassificationsResource(AsyncAPIResource):
    @cached_property
    def universal(self) -> AsyncUniversalResource:
        """Classify documents with an Isaacus classification model."""
        from .universal.universal import AsyncUniversalResource

        return AsyncUniversalResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncClassificationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/isaacus-dev/isaacus-python#accessing-raw-response-data-eg-headers
        """
        return AsyncClassificationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncClassificationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/isaacus-dev/isaacus-python#with_streaming_response
        """
        return AsyncClassificationsResourceWithStreamingResponse(self)


class ClassificationsResourceWithRawResponse:
    def __init__(self, classifications: ClassificationsResource) -> None:
        self._classifications = classifications

    @cached_property
    def universal(self) -> UniversalResourceWithRawResponse:
        """Classify documents with an Isaacus classification model."""
        from .universal.universal import UniversalResourceWithRawResponse

        return UniversalResourceWithRawResponse(self._classifications.universal)


class AsyncClassificationsResourceWithRawResponse:
    def __init__(self, classifications: AsyncClassificationsResource) -> None:
        self._classifications = classifications

    @cached_property
    def universal(self) -> AsyncUniversalResourceWithRawResponse:
        """Classify documents with an Isaacus classification model."""
        from .universal.universal import AsyncUniversalResourceWithRawResponse

        return AsyncUniversalResourceWithRawResponse(self._classifications.universal)


class ClassificationsResourceWithStreamingResponse:
    def __init__(self, classifications: ClassificationsResource) -> None:
        self._classifications = classifications

    @cached_property
    def universal(self) -> UniversalResourceWithStreamingResponse:
        """Classify documents with an Isaacus classification model."""
        from .universal.universal import UniversalResourceWithStreamingResponse

        return UniversalResourceWithStreamingResponse(self._classifications.universal)


class AsyncClassificationsResourceWithStreamingResponse:
    def __init__(self, classifications: AsyncClassificationsResource) -> None:
        self._classifications = classifications

    @cached_property
    def universal(self) -> AsyncUniversalResourceWithStreamingResponse:
        """Classify documents with an Isaacus classification model."""
        from .universal.universal import AsyncUniversalResourceWithStreamingResponse

        return AsyncUniversalResourceWithStreamingResponse(self._classifications.universal)
