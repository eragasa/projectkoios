"""Software evidence for public semantic-package exports.

The package export surface is the artifact owner. Exact object identity proves
only that reviewed names resolve to their implementation owners.
"""

from __future__ import annotations

import projectkoios.docs.semantic as semantic
import projectkoios.docs.semantic.blocks as blocks
from projectkoios.docs.semantic.blocks.tagged_display_math import (
    DisplayMathEnvironment,
    DisplayMathRowNumbering,
    TaggedDisplayMath,
    TaggedDisplayMathRow,
)
from projectkoios.docs.semantic.display_math_migration import (
    migrate_display_math_v1_to_v2,
)
from projectkoios.docs.semantic.document_v2 import SemanticDocumentV2
from projectkoios.docs.semantic.transcript_v2 import SemanticTranscriptV2


class TestSemanticPackageExports:
    """Own exact identity evidence for the semantic package exports.

    The test compares each supported facade name and the complete ``__all__``
    inventories against independently imported implementation owners. It does
    not claim that unexported implementation modules are private or unstable.
    """

    def test__exports__resolve_to_reviewed_owners(self) -> None:
        """Verify every declared public name retains exact owner identity.

        Notes
        -----
        Exact object identity and ordered inventory equality are the package
        contract oracle. Passing does not add any transitive export or broader
        compatibility promise.
        """

        assert blocks.DisplayMathEnvironment is DisplayMathEnvironment
        assert blocks.DisplayMathRowNumbering is DisplayMathRowNumbering
        assert blocks.TaggedDisplayMath is TaggedDisplayMath
        assert blocks.TaggedDisplayMathRow is TaggedDisplayMathRow
        assert blocks.__all__ == (
            "DisplayMathEnvironment",
            "DisplayMathRowNumbering",
            "TaggedDisplayMath",
            "TaggedDisplayMathRow",
        )
        assert semantic.SemanticDocumentV2 is SemanticDocumentV2
        assert semantic.SemanticTranscriptV2 is SemanticTranscriptV2
        assert (
            semantic.migrate_display_math_v1_to_v2
            is migrate_display_math_v1_to_v2
        )
        assert semantic.__all__ == (
            "SemanticDocumentV2",
            "SemanticTranscriptV2",
            "migrate_display_math_v1_to_v2",
        )
