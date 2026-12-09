"""Pure bibliography aggregation for one recursive semantic document."""

from __future__ import annotations

from projectkoios.docs.semantic.bibliographies.bibliography import Bibliography
from projectkoios.docs.semantic.bibliographies.entry import BibliographyEntry
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.document import SemanticDocument


class BibliographyAggregator:
    """Collect local section bibliographies in stable document order.

    Notes
    -----
    Aggregation is pure and deterministic. The first occurrence of an entry
    identity determines order; later occurrences must be exactly equal.
    """

    __slots__ = ()

    @classmethod
    def aggregate(cls, *, document: SemanticDocument) -> Bibliography:
        """Return the identity-consistent bibliography aggregated from sections.

        Parameters
        ----------
        document
            Closed semantic document whose recursive sections are inspected.

        Returns
        -------
        Bibliography
            Stable first-occurrence bibliography.

        Raises
        ------
        TypeError
            If ``document`` is not a :class:`SemanticDocument`.
        ValueError
            If one entry identity is associated with conflicting values.
        """

        if not isinstance(document, SemanticDocument):
            raise TypeError("document must be a SemanticDocument")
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
        document: SemanticDocument,
    ) -> tuple[DocumentSection, ...]:
        """Return recursive sections in stable document order.

        Parameters
        ----------
        document
            Semantic document whose section tree is traversed.

        Returns
        -------
        tuple[DocumentSection, ...]
            Preorder traversal preserving sibling order.
        """

        ordered: list[DocumentSection] = []
        # Reversing before stack insertion preserves source order during the
        # iterative preorder traversal without recursion-depth dependence.
        pending: list[DocumentSection] = list(reversed(document.sections))
        while pending:
            section: DocumentSection = pending.pop()
            ordered.append(section)
            children: tuple[DocumentSection, ...] = tuple(
                item
                for item in section.content
                if type(item) is DocumentSection
            )
            pending.extend(reversed(children))
        return tuple(ordered)
