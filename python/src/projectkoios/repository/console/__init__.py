"""Repository-local console projections into semantic documents."""

from __future__ import annotations

from .task_transcript import (
    RepositoryTaskTranscriptComposer,
    RepositoryTaskTranscriptRequest,
    RepositoryTaskTranscriptResult,
)

__all__: tuple[str, ...] = (
    "RepositoryTaskTranscriptComposer",
    "RepositoryTaskTranscriptRequest",
    "RepositoryTaskTranscriptResult",
)
