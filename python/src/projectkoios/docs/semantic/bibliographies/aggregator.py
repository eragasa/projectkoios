"""Pure bibliography aggregation for one recursive semantic document."""

from __future__ import annotations

from typing import cast

from projectkoios.docs.semantic.bibliographies.bibliography import Bibliography
from projectkoios.docs.semantic.bibliographies.entry import BibliographyEntry
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.blocks.sections.section_v2 import (
    DocumentSectionV2,
)
from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.document_v2 import SemanticDocumentV2

type SemanticDocumentRoot = SemanticDocument | SemanticDocumentV2
type SemanticSection = DocumentSection | DocumentSectionV2


class BibliographyAggregator:
    """Collect local section bibliographies in stable document order.

    Notes
    -----
    Aggregation is pure and deterministic. The first occurrence of an entry
    identity determines order; later occurrences must be exactly equal.
    """

    __slots__ = ()

    @classmethod
    def aggregate(cls, *, document: SemanticDocumentRoot) -> Bibliography:
        """Return the identity-consistent bibliography aggregated from sections.

        Parameters
        ----------
        document
            Closed v1 or v2 semantic document whose sections are inspected.

        Returns
        -------
        Bibliography
            Stable first-occurrence bibliography.

        Raises
        ------
        TypeError
            If ``document`` is not a supported semantic-document root.
        ValueError
            If one entry identity is associated with conflicting values.
        """

        if not isinstance(document, (SemanticDocument, SemanticDocumentV2)):
            raise TypeError(
                "document must be a SemanticDocument or SemanticDocumentV2"
            )
        result: Bibliography = Bibliography()
        entries_by_id: dict[str, BibliographyEntry] = {}
        for section in cls._walk_sections(document=document):
            bibliography: Bibliography | None = section.bibliography
            if bibliography is None:
                continue
            for entry in bibliography.entries:
                # Repeated identities are harmless only when the complete
                # semantic entry is identical at every section occurrence.
                existing: BibliographyEntry | None = entries_by_id.get(entry.id)
                if existing is not None:
                    if existing != entry:
                        raise ValueError(
                            "bibliography entry identity has conflicting values"
                        )
                    continue
                result = result.with_entry(entry=entry)
                entries_by_id[entry.id] = entry
        return result

    @classmethod
    def _walk_sections(
        cls,
        *,
        document: SemanticDocumentRoot,
    ) -> tuple[SemanticSection, ...]:
        """Return recursive sections in stable document order.

        Parameters
        ----------
        document
            Semantic document whose section tree is traversed.

        Returns
        -------
        tuple[SemanticSection, ...]
            Version-matched preorder traversal preserving sibling order.
        """

        ordered: list[SemanticSection] = []
        # Reversing before stack insertion preserves source order during the
        # iterative preorder traversal without recursion-depth dependence.
        pending: list[SemanticSection] = list(reversed(document.sections))
        while pending:
            section: SemanticSection = pending.pop()
            ordered.append(section)
            children: tuple[SemanticSection, ...] = tuple(
                cast(SemanticSection, item)
                for item in section.content
                if type(item) in (DocumentSection, DocumentSectionV2)
            )
            pending.extend(reversed(children))
        return tuple(ordered)
