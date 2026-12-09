"""Pure bibliography aggregation for one recursive semantic document."""

from __future__ import annotations

from projectkoios.docs.semantic.bibliographies.bibliography import Bibliography
from projectkoios.docs.semantic.bibliographies.entry import BibliographyEntry
from projectkoios.docs.semantic.documents.document import SemanticDocument
from projectkoios.docs.semantic.documents.sections.section import (
    DocumentSection,
)


class BibliographyAggregator:
    """Collect local section bibliographies in stable document order."""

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
                existing: BibliographyEntry | None = entries_by_id.get(entry.id)
                if existing is not None:
                    if existing != entry:
                        raise ValueError(
                            "bibliography entry identity has conflicting values"
                        )
                    continue
                result = result.add(entry=entry)
                entries_by_id[entry.id] = entry
        return result

    @classmethod
    def _walk_sections(
        cls,
        *,
        document: SemanticDocument,
    ) -> tuple[DocumentSection, ...]:
        """Return recursive sections in stable document order."""

        ordered: list[DocumentSection] = []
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
