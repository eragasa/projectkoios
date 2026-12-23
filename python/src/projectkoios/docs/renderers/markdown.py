"""Deterministic Markdown rendering for semantic documents."""

from __future__ import annotations

import re
from collections.abc import Mapping
from types import MappingProxyType
from typing import cast

from projectkoios.docs.semantic.bibliographies.aggregator import (
    BibliographyAggregator,
)
from projectkoios.docs.semantic.bibliographies.bibliography import Bibliography
from projectkoios.docs.semantic.bibliographies.entry import BibliographyEntry
from projectkoios.docs.semantic.bibliographies.entry_field import (
    BibliographyEntryField,
)
from projectkoios.docs.semantic.blocks.code import CodeBlock
from projectkoios.docs.semantic.blocks.diagram import Diagram
from projectkoios.docs.semantic.blocks.display_math import DisplayMath
from projectkoios.docs.semantic.blocks.lists.bulleted import BulletedList
from projectkoios.docs.semantic.blocks.lists.numbered import NumberedList
from projectkoios.docs.semantic.blocks.paragraph import Paragraph
from projectkoios.docs.semantic.blocks.proof import Proof
from projectkoios.docs.semantic.blocks.proof_v2 import ProofV2
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.blocks.sections.section_v2 import (
    DocumentSectionV2,
)
from projectkoios.docs.semantic.blocks.table import Table
from projectkoios.docs.semantic.blocks.tagged_display_math import (
    TaggedDisplayMath,
)
from projectkoios.docs.semantic.citation import Citation
from projectkoios.docs.semantic.citation_item import CitationItem
from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.document_v2 import SemanticDocumentV2
from projectkoios.docs.semantic.inline_math import InlineMath
from projectkoios.docs.semantic.text import Text
from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceMaterial,
)

from .base import DocumentRenderer, RenderableSemanticDocument
from .target import DocumentRenderingTarget

_FOOTNOTE_LABEL_PATTERN: re.Pattern[str] = re.compile(r"^[A-Za-z0-9_.:-]+$")


class MarkdownDocumentRenderer(DocumentRenderer[str]):
    """Render semantic documents to deterministic portable Markdown.

    Parameters
    ----------
    bibliography_entries
        Optional exact presentation text keyed by bibliography-entry identity.

    Attributes
    ----------
    _bibliography_entries
        Immutable owner-provided bibliography presentation overrides.

    Notes
    -----
    Rendering is pure with respect to the source document. Citations become
    deterministic Markdown footnotes and diagrams become fenced source blocks.
    """

    __slots__ = ("_bibliography_entries",)

    def __init__(
        self,
        *,
        bibliography_entries: Mapping[str, str] | None = None,
    ) -> None:
        """Configure optional bibliography-entry presentation text.

        Parameters
        ----------
        bibliography_entries
            Optional exact text keyed by bibliography-entry identity. Missing
            entries use deterministic field-derived text.
        """

        self._bibliography_entries = MappingProxyType(
            dict(bibliography_entries or {})
        )

    @classmethod
    def rendering_target(cls) -> DocumentRenderingTarget:
        """Return the Markdown presentation target.

        Returns
        -------
        DocumentRenderingTarget
            :attr:`DocumentRenderingTarget.MARKDOWN`.
        """

        return DocumentRenderingTarget.MARKDOWN

    def render(self, *, document: RenderableSemanticDocument) -> str:
        """Render one semantic document without mutating source state.

        Parameters
        ----------
        document
            Authoritative semantic document or transcript specialization.

        Returns
        -------
        str
            Deterministic Markdown ending with one newline.

        Raises
        ------
        TypeError
            If ``document`` or a closed semantic member has an unsupported
            runtime type.
        ValueError
            If bibliography identities conflict or a citation cannot form a
            stable Markdown footnote.
        """

        if not isinstance(document, (SemanticDocument, SemanticDocumentV2)):
            raise TypeError(
                "document must be a SemanticDocument or SemanticDocumentV2"
            )
        # Aggregate once so recursive sections share one identity-consistent
        # bibliography and one deterministic footnote namespace.
        bibliography: Bibliography = BibliographyAggregator.aggregate(
            document=document
        )
        definitions: dict[str, str] = {}
        blocks: list[str] = [f"# {document.title}"]
        blocks.extend(
            self._render_section(
                section=section,
                heading_level=2,
                definitions=definitions,
                bibliography=bibliography,
            )
            for section in document.sections
        )
        for entry in bibliography.entries:
            self._record_definition(
                definitions=definitions,
                label=self._citation_key(entry=entry),
                text=self._bibliography_entry(entry=entry),
            )
        if definitions:
            definition_lines: list[str] = ["## References"]
            definition_lines.extend(
                f"[^{label}]: {text}" for label, text in definitions.items()
            )
            blocks.append("\n".join(definition_lines))
        return "\n\n".join(block.rstrip() for block in blocks) + "\n"

    def _render_section(
        self,
        *,
        section: DocumentSection | DocumentSectionV2,
        heading_level: int,
        definitions: dict[str, str],
        bibliography: Bibliography,
    ) -> str:
        """Render one recursive section and its descendants.

        Parameters
        ----------
        section
            Section to render.
        heading_level
            Requested Markdown heading depth.
        definitions
            Mutable render-local footnote-definition accumulator.
        bibliography
            Aggregated bibliography used for citation resolution.

        Returns
        -------
        str
            Rendered section subtree.
        """

        # Markdown has six heading levels; deeper semantic nesting is retained
        # in order while presentation depth is capped at level six.
        marker: str = "#" * min(heading_level, 6)
        blocks: list[str] = [f"{marker} {section.title}"]
        for item in section.content:
            if type(item) in (DocumentSection, DocumentSectionV2):
                blocks.append(
                    self._render_section(
                        section=cast(
                            DocumentSection | DocumentSectionV2,
                            item,
                        ),
                        heading_level=heading_level + 1,
                        definitions=definitions,
                        bibliography=bibliography,
                    )
                )
            else:
                blocks.append(
                    self._render_block(
                        value=item,
                        definitions=definitions,
                        bibliography=bibliography,
                    )
                )
        return "\n\n".join(block.rstrip() for block in blocks)

    def _render_block(
        self,
        *,
        value: object,
        definitions: dict[str, str],
        bibliography: Bibliography,
    ) -> str:
        """Render one member of the closed section-content union.

        Parameters
        ----------
        value
            Concrete semantic block or canonical Task record.
        definitions
            Mutable render-local footnote-definition accumulator.
        bibliography
            Aggregated bibliography used for citation resolution.

        Returns
        -------
        str
            Markdown representation of ``value``.

        Raises
        ------
        TypeError
            If ``value`` is outside the closed supported union.
        """

        # Exact-type dispatch mirrors DocumentSection's closed runtime union.
        if type(value) is Paragraph:
            return self._render_paragraph(
                paragraph=value,
                definitions=definitions,
                bibliography=bibliography,
            )
        if type(value) is DisplayMath:
            return self._render_display_math(value=value)
        if type(value) is TaggedDisplayMath:
            return self._render_tagged_display_math(value=value)
        if type(value) is Proof:
            return self._render_proof(
                proof=value,
                definitions=definitions,
                bibliography=bibliography,
            )
        if type(value) is ProofV2:
            return self._render_proof_v2(
                proof=value,
                definitions=definitions,
                bibliography=bibliography,
            )
        if type(value) is BulletedList:
            return self._render_list(
                items=value.items,
                marker="-",
                definitions=definitions,
                bibliography=bibliography,
            )
        if type(value) is NumberedList:
            return self._render_list(
                items=value.items,
                marker="1.",
                definitions=definitions,
                bibliography=bibliography,
            )
        if type(value) is Table:
            return self._render_table(table=value)
        if type(value) is CodeBlock:
            return self._render_code(
                source=value.source,
                language=value.language,
            )
        if type(value) is Diagram:
            return self._render_code(
                source=value.source,
                language=value.notation.to_wire(),
            )
        if type(value) is TaskSourceMaterial:
            return (
                f"- Requirements source `{value.source_id}`: "
                f"`{value.repository_path}` (`{value.sha256}`, "
                f"{value.byte_count} bytes)"
            )
        if type(value) is DevelopmentTask:
            return self._render_task(task=value)
        if type(value) is TaskDecompositionEdge:
            return (
                f"- `{value.parent_task_id}` contains "
                f"`{value.child_task_id}`: {value.contribution}"
            )
        if type(value) is TaskDependencyEdge:
            return (
                f"- `{value.prerequisite_task_id}` output "
                f"`{value.prerequisite_output}` is required by "
                f"`{value.dependent_task_id}` input "
                f"`{value.dependent_input}`: {value.rationale}"
            )
        raise TypeError(f"unsupported Markdown block: {type(value).__name__}")

    def _render_paragraph(
        self,
        *,
        paragraph: Paragraph,
        definitions: dict[str, str],
        bibliography: Bibliography,
    ) -> str:
        """Render paragraph inline content in semantic order.

        Parameters
        ----------
        paragraph
            Paragraph whose inline union is rendered.
        definitions
            Mutable footnote-definition accumulator.
        bibliography
            Aggregated bibliography used for citation resolution.

        Returns
        -------
        str
            Concatenated Markdown inline content.

        Raises
        ------
        TypeError
            If an inline value is outside the closed paragraph union.
        """

        parts: list[str] = []
        for item in paragraph.content:
            if type(item) is Text:
                parts.append(item.value)
            elif type(item) is InlineMath:
                parts.append(f"${item.expression}$")
            elif type(item) is Citation:
                parts.append(
                    self._render_citation(
                        citation=item,
                        definitions=definitions,
                        bibliography=bibliography,
                    )
                )
            else:
                raise TypeError(
                    f"unsupported Markdown inline value: {type(item).__name__}"
                )
        return "".join(parts)

    def _render_citation(
        self,
        *,
        citation: Citation,
        definitions: dict[str, str],
        bibliography: Bibliography,
    ) -> str:
        """Render all items in one semantic citation.

        Parameters
        ----------
        citation
            Citation containing ordered bibliography references.
        definitions
            Mutable footnote-definition accumulator.
        bibliography
            Aggregated bibliography used for identity resolution.

        Returns
        -------
        str
            Concatenated Markdown footnote references.
        """

        return "".join(
            self._render_citation_item(
                item=item,
                definitions=definitions,
                bibliography=bibliography,
            )
            for item in citation.items
        )

    def _render_citation_item(
        self,
        *,
        item: CitationItem,
        definitions: dict[str, str],
        bibliography: Bibliography,
    ) -> str:
        """Render one citation item and record its footnote definition.

        Parameters
        ----------
        item
            Citation item to resolve.
        definitions
            Mutable footnote-definition accumulator.
        bibliography
            Aggregated bibliography containing ``item.reference_id``.

        Returns
        -------
        str
            Markdown footnote reference including semantic affixes.

        Raises
        ------
        KeyError
            If the referenced bibliography identity is absent.
        ValueError
            If locator labels are empty after normalization or one label maps
            to conflicting definition text.
        """

        entry: BibliographyEntry = bibliography.entry_by_id(
            entry_id=item.reference_id
        )
        label: str = self._citation_key(entry=entry)
        definition: str = self._bibliography_entry(entry=entry)
        if item.locator is not None:
            locator_kind: str = self._label_part(value=item.locator.kind)
            locator_value: str = self._label_part(value=item.locator.value)
            label = f"{label}:{locator_kind}:{locator_value}"
            definition += f"; {item.locator.kind} {item.locator.value}"
        self._record_definition(
            definitions=definitions,
            label=label,
            text=definition,
        )
        return f"{item.prefix or ''}[^{label}]{item.suffix or ''}"

    def _render_proof(
        self,
        *,
        proof: Proof,
        definitions: dict[str, str],
        bibliography: Bibliography,
    ) -> str:
        """Render one proof and its closed content sequence.

        Parameters
        ----------
        proof
            Proof record to render.
        definitions
            Mutable footnote-definition accumulator.
        bibliography
            Aggregated bibliography used by proof paragraphs.

        Returns
        -------
        str
            Markdown proof block.

        Raises
        ------
        TypeError
            If proof content contains an unsupported value.
        """

        blocks: list[str] = [f"**{proof.title or 'Proof'}.**"]
        for item in proof.content:
            if type(item) is Paragraph:
                blocks.append(
                    self._render_paragraph(
                        paragraph=item,
                        definitions=definitions,
                        bibliography=bibliography,
                    )
                )
            elif type(item) is DisplayMath:
                blocks.append(self._render_display_math(value=item))
            else:
                raise TypeError("proof contains an unsupported value")
        return "\n\n".join(blocks)

    def _render_proof_v2(
        self,
        *,
        proof: ProofV2,
        definitions: dict[str, str],
        bibliography: Bibliography,
    ) -> str:
        """Render one v2 proof and its tagged-display content.

        Parameters
        ----------
        proof
            Version-two proof record to render.
        definitions
            Mutable footnote-definition accumulator.
        bibliography
            Aggregated bibliography used by proof paragraphs.

        Returns
        -------
        str
            Markdown proof block containing v2 display state.

        Raises
        ------
        TypeError
            If proof content contains an unsupported value.
        """

        blocks: list[str] = [f"**{proof.title or 'Proof'}.**"]
        for item in proof.content:
            if type(item) is Paragraph:
                blocks.append(
                    self._render_paragraph(
                        paragraph=item,
                        definitions=definitions,
                        bibliography=bibliography,
                    )
                )
            elif type(item) is TaggedDisplayMath:
                blocks.append(self._render_tagged_display_math(value=item))
            else:
                raise TypeError("proof v2 contains an unsupported value")
        return "\n\n".join(blocks)

    @staticmethod
    def _render_display_math(*, value: DisplayMath) -> str:
        """Render opaque display mathematics as a fenced MathJax block.

        Parameters
        ----------
        value
            Display-math record with opaque expression text.

        Returns
        -------
        str
            Markdown display-math block with an optional label.
        """

        label: str = f" {{#{value.label}}}" if value.label is not None else ""
        return f"$$\n{value.expression}\n$${label}"

    @staticmethod
    def _render_tagged_display_math(*, value: TaggedDisplayMath) -> str:
        """Render one v2 display as its complete canonical JSON fence.

        Parameters
        ----------
        value
            Tagged display whose canonical semantic bytes form the payload.

        Returns
        -------
        str
            Exact projectkoios-display-math fence ending with one newline.

        Raises
        ------
        ValueError
            If the canonical semantic codec omits its required trailing newline.

        Notes
        -----
        The complete :meth:`TaggedDisplayMath.to_json` bytes are decoded as
        UTF-8 and concatenated without stripping, compacting, or reformatting.
        """

        payload: str = value.to_json().decode("utf-8")
        if not payload.endswith("\n"):
            raise ValueError(
                "tagged-display canonical JSON must end with one newline"
            )
        return "```projectkoios-display-math\n" + payload + "```\n"

    def _render_list(
        self,
        *,
        items: tuple[Paragraph, ...],
        marker: str,
        definitions: dict[str, str],
        bibliography: Bibliography,
    ) -> str:
        """Render paragraph items as one Markdown list.

        Parameters
        ----------
        items
            Ordered paragraph items.
        marker
            Markdown list marker, such as ``-`` or ``1.``.
        definitions
            Mutable footnote-definition accumulator.
        bibliography
            Aggregated bibliography used by item citations.

        Returns
        -------
        str
            Markdown list preserving multiline indentation.
        """

        lines: list[str] = []
        for item in items:
            rendered: str = self._render_paragraph(
                paragraph=item,
                definitions=definitions,
                bibliography=bibliography,
            )
            parts: list[str] = rendered.splitlines() or [""]
            lines.append(f"{marker} {parts[0]}")
            lines.extend(f"   {line}" for line in parts[1:])
        return "\n".join(lines)

    @staticmethod
    def _render_table(*, table: Table) -> str:
        """Render a rectangular table as a Markdown pipe table.

        Parameters
        ----------
        table
            Validated rectangular semantic table.

        Returns
        -------
        str
            Markdown table with escaped separators and explicit line breaks.
        """

        def cell(value: str) -> str:
            """Escape one table cell for pipe-table syntax.

            Parameters
            ----------
            value
                Exact semantic cell text.

            Returns
            -------
            str
                Markdown-safe cell text.
            """

            return value.replace("|", r"\|").replace("\n", "<br>")

        lines: list[str] = [
            "| " + " | ".join(cell(value) for value in table.columns) + " |",
            "| " + " | ".join("---" for _ in table.columns) + " |",
        ]
        lines.extend(
            "| " + " | ".join(cell(value) for value in row.cells) + " |"
            for row in table.rows
        )
        return "\n".join(lines)

    @staticmethod
    def _render_code(*, source: str, language: str | None) -> str:
        """Render source text with a collision-safe Markdown fence.

        Parameters
        ----------
        source
            Exact code or diagram source.
        language
            Optional fence language identifier.

        Returns
        -------
        str
            Fenced source block whose delimiter exceeds any source backticks.
        """

        # Choosing a fence longer than every source run prevents source text
        # from terminating the block early.
        longest: int = max(
            (len(match.group()) for match in re.finditer(r"`+", source)),
            default=0,
        )
        fence: str = "`" * max(3, longest + 1)
        body: str = source if source.endswith("\n") else source + "\n"
        return f"{fence}{language or ''}\n{body}{fence}"

    @staticmethod
    def _render_task(*, task: DevelopmentTask) -> str:
        """Render one canonical development task as structured Markdown.

        Parameters
        ----------
        task
            Canonical Task record to present.

        Returns
        -------
        str
            Deterministic heading, objective, and field lists.
        """

        blocks: list[str] = [
            f"### `{task.task_id}` — {task.title}",
            task.objective,
        ]
        fields: tuple[tuple[str, tuple[str, ...]], ...] = (
            ("Inputs", task.inputs),
            ("Outputs", task.outputs),
            ("Changes", task.changes),
            ("Acceptance", task.acceptance),
            ("Non-goals", task.non_goals),
        )
        for title, values in fields:
            blocks.append(
                f"**{title}**\n" + "\n".join(f"- {value}" for value in values)
            )
        return "\n\n".join(blocks)

    @staticmethod
    def _citation_key(*, entry: BibliographyEntry) -> str:
        """Return a citation key valid as a Markdown footnote label.

        Parameters
        ----------
        entry
            Bibliography entry owning the candidate key.

        Returns
        -------
        str
            Validated citation key.

        Raises
        ------
        ValueError
            If the key contains unsupported footnote-label characters.
        """

        if _FOOTNOTE_LABEL_PATTERN.fullmatch(entry.citation_key) is None:
            raise ValueError(
                "citation_key cannot form a Markdown footnote label"
            )
        return entry.citation_key

    def _bibliography_entry(self, *, entry: BibliographyEntry) -> str:
        """Return deterministic presentation text for one entry.

        Parameters
        ----------
        entry
            Bibliography entry to present.

        Returns
        -------
        str
            Owner override, selected conventional fields, or citation key.
        """

        override: str | None = self._bibliography_entries.get(entry.id)
        if override is not None:
            return override
        fields: Mapping[str, BibliographyEntryField] = entry.fields_by_name()
        values: tuple[str, ...] = tuple(
            fields[name].value
            for name in (
                "author",
                "editor",
                "title",
                "journaltitle",
                "booktitle",
                "publisher",
                "date",
                "year",
            )
            if name in fields
        )
        return ". ".join(values) if values else entry.citation_key

    @staticmethod
    def _label_part(*, value: str) -> str:
        """Normalize one locator component for a footnote label.

        Parameters
        ----------
        value
            Semantic locator text.

        Returns
        -------
        str
            Nonempty label-safe component.

        Raises
        ------
        ValueError
            If normalization removes every character.
        """

        label: str = re.sub(r"[^A-Za-z0-9_.-]+", "-", value).strip("-")
        if not label:
            raise ValueError("citation locator cannot form a footnote label")
        return label

    @staticmethod
    def _record_definition(
        *,
        definitions: dict[str, str],
        label: str,
        text: str,
    ) -> None:
        """Record one deterministic footnote definition.

        Parameters
        ----------
        definitions
            Mutable render-local definition mapping.
        label
            Stable Markdown footnote label.
        text
            Definition text associated with ``label``.

        Raises
        ------
        ValueError
            If ``label`` was already associated with different text.
        """

        # Reusing an identical definition is deterministic; conflicting text
        # would make the same footnote label presentation-dependent.
        existing: str | None = definitions.get(label)
        if existing is not None and existing != text:
            raise ValueError(f"footnote label {label!r} has conflicting text")
        definitions.setdefault(label, text)
