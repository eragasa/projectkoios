"""Expose the narrow version-two semantic-document composition facade.

The package retains implementation ownership in named modules and re-exports
only the reviewed v2 roots and explicit single-value migration entry point.
Version-one classes remain available from their existing defining modules.
"""

from .display_math_migration import migrate_display_math_v1_to_v2
from .document_v2 import SemanticDocumentV2
from .transcript_v2 import SemanticTranscriptV2

__all__: tuple[str, ...] = (
    "SemanticDocumentV2",
    "SemanticTranscriptV2",
    "migrate_display_math_v1_to_v2",
)
