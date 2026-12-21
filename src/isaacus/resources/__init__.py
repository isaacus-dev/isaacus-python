# File generated from our OpenAPI spec by Pristine SDK. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .embeddings import (
        EmbeddingsResource,
        AsyncEmbeddingsResource,
        EmbeddingsResourceWithRawResponse,
        AsyncEmbeddingsResourceWithRawResponse,
        EmbeddingsResourceWithStreamingResponse,
        AsyncEmbeddingsResourceWithStreamingResponse,
    )
    from .rerankings import (
        RerankingsResource,
        AsyncRerankingsResource,
        RerankingsResourceWithRawResponse,
        AsyncRerankingsResourceWithRawResponse,
        RerankingsResourceWithStreamingResponse,
        AsyncRerankingsResourceWithStreamingResponse,
    )
    from .enrichments import (
        EnrichmentsResource,
        AsyncEnrichmentsResource,
        EnrichmentsResourceWithRawResponse,
        AsyncEnrichmentsResourceWithRawResponse,
        EnrichmentsResourceWithStreamingResponse,
        AsyncEnrichmentsResourceWithStreamingResponse,
    )
    from .extractions import (
        ExtractionsResource,
        AsyncExtractionsResource,
        ExtractionsResourceWithRawResponse,
        AsyncExtractionsResourceWithRawResponse,
        ExtractionsResourceWithStreamingResponse,
        AsyncExtractionsResourceWithStreamingResponse,
    )
    from .classifications import (
        ClassificationsResource,
        AsyncClassificationsResource,
        ClassificationsResourceWithRawResponse,
        AsyncClassificationsResourceWithRawResponse,
        ClassificationsResourceWithStreamingResponse,
        AsyncClassificationsResourceWithStreamingResponse,
    )

else:
    # A resource's module is imported when one of its names is first used, so that using one resource does not import the others.
    _MODULES = {
        f"{prefix}{name}Resource{suffix}": module
        for name, module in [
            ("Embeddings", ".embeddings"),
            ("Classifications", ".classifications"),
            ("Rerankings", ".rerankings"),
            ("Extractions", ".extractions"),
            ("Enrichments", ".enrichments"),
        ]
        for prefix in ("", "Async")
        for suffix in ("", "WithRawResponse", "WithStreamingResponse")
    }

    def __getattr__(name: str) -> object:
        if name not in _MODULES:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

        import importlib

        value = getattr(importlib.import_module(_MODULES[name], __name__), name)
        globals()[name] = value
        return value


__all__ = [
    "EmbeddingsResource",
    "AsyncEmbeddingsResource",
    "EmbeddingsResourceWithRawResponse",
    "AsyncEmbeddingsResourceWithRawResponse",
    "EmbeddingsResourceWithStreamingResponse",
    "AsyncEmbeddingsResourceWithStreamingResponse",
    "ClassificationsResource",
    "AsyncClassificationsResource",
    "ClassificationsResourceWithRawResponse",
    "AsyncClassificationsResourceWithRawResponse",
    "ClassificationsResourceWithStreamingResponse",
    "AsyncClassificationsResourceWithStreamingResponse",
    "RerankingsResource",
    "AsyncRerankingsResource",
    "RerankingsResourceWithRawResponse",
    "AsyncRerankingsResourceWithRawResponse",
    "RerankingsResourceWithStreamingResponse",
    "AsyncRerankingsResourceWithStreamingResponse",
    "ExtractionsResource",
    "AsyncExtractionsResource",
    "ExtractionsResourceWithRawResponse",
    "AsyncExtractionsResourceWithRawResponse",
    "ExtractionsResourceWithStreamingResponse",
    "AsyncExtractionsResourceWithStreamingResponse",
    "EnrichmentsResource",
    "AsyncEnrichmentsResource",
    "EnrichmentsResourceWithRawResponse",
    "AsyncEnrichmentsResourceWithRawResponse",
    "EnrichmentsResourceWithStreamingResponse",
    "AsyncEnrichmentsResourceWithStreamingResponse",
]
