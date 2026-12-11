"""Repository-local console projections into semantic documents."""

from __future__ import annotations

from .editor import (
    RepositoryTaskEditor,
    RepositoryTaskEditorDocument,
    serve_repository_task_console,
)
from .projection import compose_repository_task_transcript
from .task_transcript import (
    RepositoryTaskTranscriptComposer,
    RepositoryTaskTranscriptRequest,
    RepositoryTaskTranscriptResult,
)

__all__: tuple[str, ...] = (
    "RepositoryTaskEditor",
    "RepositoryTaskEditorDocument",
    "RepositoryTaskTranscriptComposer",
    "RepositoryTaskTranscriptRequest",
    "RepositoryTaskTranscriptResult",
    "compose_repository_task_transcript",
    "serve_repository_task_console",
)
