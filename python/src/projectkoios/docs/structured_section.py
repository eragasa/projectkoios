"""Shared exact-wire codec for structured semantic document sections."""

from __future__ import annotations

from collections.abc import Mapping
from typing import cast

from projectkoios.docs.code import CodeBlock
from projectkoios.docs.diagrams import MermaidDiagram
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.lists.numbered import NumberedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import DocumentSection, DocumentSectionContent
from projectkoios.docs.tables import Table, TableCell, TableColumn, TableRow
from projectkoios.serialization.lists import DataList
from projectkoios.serialization.typed_values import SerializableValue


class StructuredDocumentMappingReader:
    """Read exact built-in values from one structured document mapping.

    Parameters
    ----------
    values
        Mapping whose members are read without coercion, defaults, or aliases.
    family_name
        Lowercase document-family name used in diagnostic messages.
    """

    __slots__ = ("_family_name", "_values")

    def __init__(
        self,
        *,
        values: Mapping[str, SerializableValue],
        family_name: str,
    ) -> None:
        """Retain one exact mapping and its diagnostic family name.

        Parameters
        ----------
        values
            Mapping whose members are read without coercion.
        family_name
            Nonempty lowercase family name used only for diagnostics.

        Raises
        ------
        TypeError
            ``values`` is not a mapping or ``family_name`` is not a string.
        ValueError
            ``family_name`` is empty.
        """

        if not isinstance(values, Mapping):
            raise TypeError(f"{family_name} values must be a mapping")
        if type(family_name) is not str:
            raise TypeError("family_name must be a built-in string")
        if not family_name:
            raise ValueError("family_name must be nonempty")
        self._values = values
        self._family_name = family_name

    def require_keys(self, *, expected: set[str], label: str) -> None:
        """Require exactly one declared member inventory.

        Parameters
        ----------
        expected
            Complete accepted member-name set.
        label
            Human-readable mapping role used in failures.

        Raises
        ------
        ValueError
            Actual member names differ from ``expected``.
        """

        if set(self._values) != expected:
            raise ValueError(f"{label} fields must be exact")

    def value(self, *, name: str) -> object:
        """Return one raw optional member value.

        Parameters
        ----------
        name
            Member name to retrieve.

        Returns
        -------
        object
            Raw member value, or ``None`` when the member is absent.
        """

        return self._values.get(name)

    def string(self, *, name: str, label: str) -> str:
        """Return one required nonempty built-in string member.

        Parameters
        ----------
        name
            Member name to retrieve.
        label
            Human-readable member role used in failures.

        Returns
        -------
        str
            Exact nonempty built-in string.
        """

        return self.string_value(value=self.value(name=name), label=label)

    def string_value(self, *, value: object, label: str) -> str:
        """Validate and return one raw nonempty built-in string.

        Parameters
        ----------
        value
            Raw candidate value.
        label
            Human-readable value role used in failures.

        Returns
        -------
        str
            Exact nonempty built-in string.

        Raises
        ------
        TypeError
            ``value`` is not a nonempty built-in string.
        """

        if type(value) is not str or not value:
            raise TypeError(f"{label} must be a nonempty string")
        return value

    def integer(self, *, name: str, label: str) -> int:
        """Return one required built-in integer member.

        Parameters
        ----------
        name
            Member name to retrieve.
        label
            Human-readable member role used in failures.

        Returns
        -------
        int
            Exact built-in integer.

        Raises
        ------
        TypeError
            The member is not a built-in integer.
        """

        value: object = self.value(name=name)
        if type(value) is not int:
            raise TypeError(f"{label} must be an integer")
        return value

    def values_list(
        self,
        *,
        name: str,
        label: str,
    ) -> list[SerializableValue]:
        """Return one required source-ordered built-in list.

        Parameters
        ----------
        name
            Member name to retrieve.
        label
            Human-readable list role used in failures.

        Returns
        -------
        list[SerializableValue]
            Exact built-in list retaining source order.

        Raises
        ------
        TypeError
            The member is not a built-in list.
        """

        value: object = self.value(name=name)
        if type(value) is not list:
            raise TypeError(f"{label} must be a list")
        return cast(list[SerializableValue], value)


class StructuredDocumentSectionCodec[SectionT: DocumentSection]:
    """Map one closed structured-section wire shape to semantic components.

    Parameters
    ----------
    family_name
        Lowercase family name used for exact diagnostics.
    section_type
        Concrete ``DocumentSection`` specialization constructed recursively.

    Notes
    -----
    This collaborator owns only the shared Architecture/Policy block wire
    shape. Family document identity and filesystem behavior remain external.
    """

    __slots__ = ("_family_name", "_section_type")

    def __init__(
        self,
        *,
        family_name: str,
        section_type: type[SectionT],
    ) -> None:
        """Retain the family diagnostic name and concrete section type.

        Parameters
        ----------
        family_name
            Nonempty lowercase family name used for diagnostics.
        section_type
            Concrete ``DocumentSection`` specialization to reconstruct.

        Raises
        ------
        TypeError
            ``family_name`` or ``section_type`` has the wrong type.
        ValueError
            ``family_name`` is empty.
        """

        if type(family_name) is not str:
            raise TypeError("family_name must be a built-in string")
        if not family_name:
            raise ValueError("family_name must be nonempty")
        if not issubclass(section_type, DocumentSection):
            raise TypeError("section_type must specialize DocumentSection")
        self._family_name = family_name
        self._section_type = section_type

    def validate_section(self, *, section: SectionT) -> None:
        """Validate the family wire-compatible semantic component inventory.

        Parameters
        ----------
        section
            Concrete family section under validation.

        Raises
        ------
        TypeError
            A component cannot be represented by the structured wire shape.
        ValueError
            The section is empty or a code block omits its language.
        """

        if not isinstance(section, self._section_type):
            raise TypeError("section must match the configured section_type")
        if not section.content:
            raise ValueError(
                f"{self._family_name} section must contain content"
            )
        for component in section.content:
            if isinstance(component, self._section_type):
                continue
            if isinstance(component, Paragraph):
                self._paragraph_text(paragraph=component)
                continue
            if isinstance(component, BulletedList):
                for item in component.items:
                    self._paragraph_text(paragraph=item)
                continue
            if isinstance(component, NumberedList):
                for item in component.items:
                    self._paragraph_text(paragraph=item)
                continue
            if isinstance(component, Table):
                for row in component.rows:
                    for cell in row:
                        self._string_cell(value=cell.value)
                continue
            if isinstance(component, CodeBlock):
                if component.language is None:
                    raise ValueError(
                        f"{self._family_name} code blocks require a language"
                    )
                continue
            if not isinstance(component, MermaidDiagram):
                raise TypeError(
                    f"unsupported {self._family_name} section component"
                )

    def from_mapping(
        self,
        *,
        values: Mapping[str, SerializableValue],
    ) -> SectionT:
        """Reconstruct one recursive section from its exact wire mapping.

        Parameters
        ----------
        values
            Exact section mapping after strict schema validation.

        Returns
        -------
        SectionT
            Validated concrete family section.
        """

        reader: StructuredDocumentMappingReader = self._reader(values=values)
        reader.require_keys(
            expected={"title", "blocks", "sections"},
            label=f"{self._family_name} section",
        )
        content: list[DocumentSectionContent] = []
        for value in reader.values_list(
            name="blocks",
            label=f"{self._family_name} blocks",
        ):
            if not isinstance(value, Mapping):
                raise TypeError(
                    f"{self._family_name} block must be a mapping"
                )
            content.append(self._component_from_mapping(values=value))
        for value in reader.values_list(
            name="sections",
            label=f"{self._family_name} child sections",
        ):
            if not isinstance(value, Mapping):
                raise TypeError(
                    f"{self._family_name} section must be a mapping"
                )
            content.append(self.from_mapping(values=value))
        return self._section_type(
            title=reader.string(
                name="title",
                label=f"{self._family_name} title",
            ),
            content=tuple(content),
        )

    def to_mapping(
        self,
        *,
        section: SectionT,
    ) -> Mapping[str, SerializableValue]:
        """Return one section's exact blocks/children wire mapping.

        Parameters
        ----------
        section
            Concrete validated family section.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact structured section fields.
        """

        self.validate_section(section=section)
        blocks: list[SerializableValue] = []
        sections: list[SerializableValue] = []
        for component in section.content:
            if isinstance(component, self._section_type):
                sections.append(self.to_mapping(section=component))
            else:
                blocks.append(self._component_to_mapping(component=component))
        return {
            "title": section.title,
            "blocks": blocks,
            "sections": sections,
        }

    def _component_from_mapping(
        self,
        *,
        values: Mapping[str, SerializableValue],
    ) -> DocumentSectionContent:
        """Reconstruct one universal component from an exact block mapping.

        Parameters
        ----------
        values
            Exact block mapping after strict schema validation.

        Returns
        -------
        DocumentSectionContent
            Universal semantic component matching the block type.
        """

        reader: StructuredDocumentMappingReader = self._reader(values=values)
        block_type: str = reader.string(
            name="type",
            label=f"{self._family_name} block type",
        )
        if block_type == "paragraph":
            reader.require_keys(
                expected={"type", "text"},
                label=f"{self._family_name} paragraph block",
            )
            return Paragraph(
                parts=(reader.string(name="text", label="paragraph text"),)
            )
        if block_type in {"bullet_list", "numbered_list"}:
            reader.require_keys(
                expected={"type", "items"},
                label=f"{self._family_name} list block",
            )
            paragraphs: tuple[Paragraph, ...] = tuple(
                Paragraph(
                    parts=(
                        reader.string_value(value=value, label="list item"),
                    )
                )
                for value in reader.values_list(
                    name="items",
                    label=f"{self._family_name} list items",
                )
            )
            if block_type == "numbered_list":
                return NumberedList(items=DataList(items=paragraphs))
            return BulletedList(items=DataList(items=paragraphs))
        if block_type == "table":
            reader.require_keys(
                expected={"type", "columns", "rows"},
                label=f"{self._family_name} table block",
            )
            columns: DataList[TableColumn] = DataList(
                items=tuple(
                    TableColumn(
                        name=reader.string_value(
                            value=value,
                            label="table column",
                        )
                    )
                    for value in reader.values_list(
                        name="columns",
                        label=f"{self._family_name} table columns",
                    )
                )
            )
            rows: list[TableRow[str]] = []
            for raw_row in reader.values_list(
                name="rows",
                label=f"{self._family_name} table rows",
            ):
                if type(raw_row) is not list:
                    raise TypeError(
                        f"{self._family_name} table row must be a list"
                    )
                rows.append(
                    TableRow(
                        cells=DataList(
                            items=tuple(
                                TableCell(
                                    value=reader.string_value(
                                        value=value,
                                        label="table cell",
                                    )
                                )
                                for value in raw_row
                            )
                        )
                    )
                )
            return Table(columns=columns, rows=DataList(items=tuple(rows)))
        if block_type == "code":
            reader.require_keys(
                expected={"type", "language", "source"},
                label=f"{self._family_name} code block",
            )
            return CodeBlock(
                source=reader.string(name="source", label="code source"),
                language=reader.string(
                    name="language",
                    label="code language",
                ),
            )
        if block_type != "diagram":
            raise ValueError(
                f"unsupported {self._family_name} block: {block_type}"
            )
        reader.require_keys(
            expected={"type", "notation", "source"},
            label=f"{self._family_name} diagram block",
        )
        notation: str = reader.string(
            name="notation",
            label="diagram notation",
        )
        if notation != "mermaid":
            raise ValueError(f"unsupported diagram notation: {notation}")
        return MermaidDiagram(
            source=reader.string(name="source", label="diagram source")
        )

    def _component_to_mapping(
        self,
        *,
        component: object,
    ) -> Mapping[str, SerializableValue]:
        """Return one universal component's exact block mapping.

        Parameters
        ----------
        component
            Universal semantic component accepted by the configured family.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact block mapping.
        """

        if isinstance(component, Paragraph):
            return {
                "type": "paragraph",
                "text": self._paragraph_text(paragraph=component),
            }
        if isinstance(component, BulletedList):
            return {
                "type": "bullet_list",
                "items": [
                    self._paragraph_text(paragraph=item)
                    for item in component.items
                ],
            }
        if isinstance(component, NumberedList):
            return {
                "type": "numbered_list",
                "items": [
                    self._paragraph_text(paragraph=item)
                    for item in component.items
                ],
            }
        if isinstance(component, Table):
            return {
                "type": "table",
                "columns": [column.name for column in component.columns],
                "rows": [
                    [self._string_cell(value=cell.value) for cell in row]
                    for row in component.rows
                ],
            }
        if isinstance(component, CodeBlock):
            if component.language is None:
                raise ValueError(
                    f"{self._family_name} code block requires language"
                )
            return {
                "type": "code",
                "language": component.language,
                "source": component.source,
            }
        if isinstance(component, MermaidDiagram):
            return {
                "type": "diagram",
                "notation": "mermaid",
                "source": component.source,
            }
        raise TypeError(
            f"unsupported {self._family_name} section component"
        )

    def _paragraph_text(self, *, paragraph: Paragraph) -> str:
        """Return text-only paragraph content accepted by the wire shape.

        Parameters
        ----------
        paragraph
            Semantic paragraph whose parts must all be built-in strings.

        Returns
        -------
        str
            Concatenated text content.
        """

        if not all(type(part) is str for part in paragraph.parts):
            raise TypeError(
                f"{self._family_name} paragraphs must contain only text parts"
            )
        return "".join(
            part for part in paragraph.parts if isinstance(part, str)
        )

    def _string_cell(self, *, value: object) -> str:
        """Return one exact built-in string table-cell value.

        Parameters
        ----------
        value
            Candidate semantic table-cell value.

        Returns
        -------
        str
            Exact built-in string.
        """

        if type(value) is not str:
            raise TypeError(
                f"{self._family_name} table cells must be strings"
            )
        return value

    def _reader(
        self,
        *,
        values: Mapping[str, SerializableValue],
    ) -> StructuredDocumentMappingReader:
        """Create one exact reader retaining the configured family name.

        Parameters
        ----------
        values
            Mapping read by the collaborator.

        Returns
        -------
        StructuredDocumentMappingReader
            Exact non-coercing reader.
        """

        return StructuredDocumentMappingReader(
            values=values,
            family_name=self._family_name,
        )
