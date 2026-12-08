"""Recursive collections and the authoritative Policy collection document."""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Self, overload

from projectkoios.base import DataObjectModel
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.latex.text import text_with_inline_equations_to_tex
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import DocumentSectionContent
from projectkoios.docs.structured_section import StructuredDocumentMappingReader
from projectkoios.docs.tables import Table, TableCell, TableColumn, TableRow
from projectkoios.policy.docs.index import (
    PolicyDocumentIndex,
    PolicyDocumentSection,
)
from projectkoios.serialization.lists import DataList
from projectkoios.serialization.typed_values import SerializableValue

_POLICY_SCHEMA_ID = (
    "https://projectkoios.com/specs/json/policy/schema/v0/schema.json"
)
_COLLECTION_ID_PATTERN: re.Pattern[str] = re.compile(r"^[a-z][a-z0-9_]*$")


@dataclass(frozen=True, slots=True)
class PolicyDocumentBinding(DataObjectModel):
    """Bind one collection reference to optional resolved leaf semantics.

    Parameters
    ----------
    name
        Collection-local snake-case reference name.
    source_path
        Authoritative repository-relative Policy leaf source path.
    output_path
        Optional configuration-derived generated Markdown path.
    document
        Optional resolved semantic Policy leaf document.

    Notes
    -----
    Exact root JSON reconstruction produces unresolved bindings. Configured
    validation supplies ``output_path`` and ``document`` together before
    semantic collection rendering.
    """

    name: str
    source_path: str
    output_path: str | None = None
    document: PolicyDocumentIndex | None = None

    def __post_init__(self) -> None:
        """Validate identity, repository paths, and resolution correlation.

        Raises
        ------
        TypeError
            A field has the wrong built-in or semantic type.
        ValueError
            Identity, path containment, or resolution correlation is invalid.
        """

        if (
            type(self.name) is not str
            or _COLLECTION_ID_PATTERN.fullmatch(self.name) is None
        ):
            raise ValueError("policy binding name must use snake case")
        self._validate_path(label="source_path", value=self.source_path)
        if self.output_path is not None:
            self._validate_path(label="output_path", value=self.output_path)
        if self.document is not None and not isinstance(
            self.document,
            PolicyDocumentIndex,
        ):
            raise TypeError(
                "policy binding document must be PolicyDocumentIndex or None"
            )
        if (self.output_path is None) != (self.document is None):
            raise ValueError(
                "policy binding resolution fields must be populated together"
            )

    @classmethod
    def from_mapping(
        cls,
        *,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one unresolved binding from its exact wire mapping.

        Parameters
        ----------
        values
            Exact ``name`` and ``source_path`` mapping.

        Returns
        -------
        Self
            Validated unresolved Policy binding.
        """

        reader = StructuredDocumentMappingReader(
            values=values,
            family_name="policy",
        )
        reader.require_keys(
            expected={"name", "source_path"},
            label="policy document binding",
        )
        return cls(
            name=reader.string(name="name", label="binding name"),
            source_path=reader.string(
                name="source_path",
                label="binding source_path",
            ),
        )

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact authoritative binding mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact ``name`` and ``source_path`` fields.
        """

        return {"name": self.name, "source_path": self.source_path}

    def require_document(self) -> PolicyDocumentIndex:
        """Return the resolved leaf document or reject unresolved use.

        Returns
        -------
        PolicyDocumentIndex
            Resolved semantic Policy leaf.

        Raises
        ------
        ValueError
            Configured validation has not resolved this binding.
        """

        if self.document is None:
            raise ValueError("policy binding document is unresolved")
        return self.document

    def require_output_path(self) -> str:
        """Return the resolved generated output path.

        Returns
        -------
        str
            Configuration-derived repository-relative output path.

        Raises
        ------
        ValueError
            Configured validation has not resolved this binding.
        """

        if self.output_path is None:
            raise ValueError("policy binding output_path is unresolved")
        return self.output_path

    def _validate_path(self, *, label: str, value: object) -> None:
        """Validate one nonempty repository-relative POSIX path.

        Parameters
        ----------
        label
            Field name used in diagnostic messages.
        value
            Candidate path value.

        Raises
        ------
        TypeError
            ``value`` is not a nonempty built-in string.
        ValueError
            The path is absolute or contains a parent traversal.
        """

        if type(value) is not str or not value:
            raise TypeError(f"policy binding {label} must be nonempty")
        path = PurePosixPath(value)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError(
                f"policy binding {label} must be repository-relative"
            )


type PolicyCollectionMember = PolicyCollection | PolicyDocumentBinding


@dataclass(frozen=True, slots=True)
class PolicyCollection(DataObjectModel, Sequence[PolicyCollectionMember]):
    """Represent one nested homogeneous Policy collection node.

    Parameters
    ----------
    collection_id
        Globally unique snake-case collection identity.
    title
        Human-readable collection title.
    members
        Nonempty homogeneous nested collections or leaf bindings.
    """

    collection_id: str
    title: str
    members: DataList[PolicyCollectionMember]

    def __post_init__(self) -> None:
        """Validate local identity and homogeneous member shape.

        Raises
        ------
        TypeError
            A field or member has the wrong semantic type.
        ValueError
            Identity, title, presence, or branch homogeneity is invalid.
        """

        self._validate_local()

    @classmethod
    def from_mapping(
        cls,
        *,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one recursive collection from its exact wire mapping.

        Parameters
        ----------
        values
            Exact nested collection mapping.

        Returns
        -------
        Self
            Validated recursive collection node with unresolved leaf bindings.
        """

        reader = StructuredDocumentMappingReader(
            values=values,
            family_name="policy",
        )
        reader.require_keys(
            expected={"collection_id", "title", "members"},
            label="policy collection",
        )
        members: list[PolicyCollectionMember] = []
        for value in reader.values_list(
            name="members",
            label="policy collection members",
        ):
            if not isinstance(value, Mapping):
                raise TypeError("policy collection member must be a mapping")
            if "collection_id" in value:
                members.append(cls.from_mapping(values=value))
            else:
                members.append(PolicyDocumentBinding.from_mapping(values=value))
        return cls(
            collection_id=reader.string(
                name="collection_id",
                label="collection_id",
            ),
            title=reader.string(name="title", label="collection title"),
            members=DataList(items=tuple(members)),
        )

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return this node's exact recursive authoritative mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact nested collection fields.
        """

        return {
            "collection_id": self.collection_id,
            "title": self.title,
            "members": [member.to_mapping() for member in self.members],
        }

    def __len__(self) -> int:
        """Return the number of direct collection members.

        Returns
        -------
        int
            Direct member count.
        """

        return len(self.members)

    def __iter__(self) -> Iterator[PolicyCollectionMember]:
        """Yield direct members in authoritative source order.

        Yields
        ------
        PolicyCollectionMember
            One direct nested collection or leaf binding.
        """

        return iter(self.members)

    @overload
    def __getitem__(self, index: int) -> PolicyCollectionMember: ...

    @overload
    def __getitem__(
        self,
        index: slice,
    ) -> tuple[PolicyCollectionMember, ...]: ...

    def __getitem__(
        self,
        index: int | slice,
    ) -> PolicyCollectionMember | tuple[PolicyCollectionMember, ...]:
        """Return one direct member or an immutable member slice.

        Parameters
        ----------
        index
            Integer position or source-order slice.

        Returns
        -------
        PolicyCollectionMember | tuple[PolicyCollectionMember, ...]
            Selected direct member or immutable slice.
        """

        return self.members[index]

    def iter_bindings(self) -> Iterator[PolicyDocumentBinding]:
        """Yield every leaf binding in explicit depth-first member order.

        Yields
        ------
        PolicyDocumentBinding
            One recursive leaf reference.
        """

        for member in self.members:
            if isinstance(member, PolicyDocumentBinding):
                yield member
            else:
                yield from member.iter_bindings()

    def find_collection(self, *, collection_id: str) -> PolicyCollection | None:
        """Return one recursively contained collection by exact identity.

        Parameters
        ----------
        collection_id
            Exact nested collection identity.

        Returns
        -------
        PolicyCollection | None
            Matching collection, or ``None`` when absent.
        """

        if self.collection_id == collection_id:
            return self
        for member in self.members:
            if isinstance(member, PolicyCollection):
                found = member.find_collection(collection_id=collection_id)
                if found is not None:
                    return found
        return None

    def require_collection(self, *, collection_id: str) -> PolicyCollection:
        """Return one recursively contained collection or raise ``KeyError``.

        Parameters
        ----------
        collection_id
            Exact nested collection identity.

        Returns
        -------
        PolicyCollection
            Matching nested collection.
        """

        collection = self.find_collection(collection_id=collection_id)
        if collection is None:
            raise KeyError(collection_id)
        return collection

    def _validate_local(self) -> None:
        """Validate local collection identity and homogeneous member shape.

        Raises
        ------
        TypeError
            ``members`` or one member has the wrong type.
        ValueError
            Identity, title, presence, or homogeneity is invalid.
        """

        if (
            type(self.collection_id) is not str
            or _COLLECTION_ID_PATTERN.fullmatch(self.collection_id) is None
        ):
            raise ValueError("policy collection_id must use snake case")
        if type(self.title) is not str or not self.title:
            raise ValueError("policy collection title must be nonempty")
        if not isinstance(self.members, DataList) or not self.members:
            raise ValueError(
                "policy collection members must be nonempty DataList"
            )
        if not all(
            isinstance(member, (PolicyCollection, PolicyDocumentBinding))
            for member in self.members
        ):
            raise TypeError(
                "policy collection members must be collections or bindings"
            )
        contains_collections = any(
            isinstance(member, PolicyCollection) for member in self.members
        )
        contains_bindings = any(
            isinstance(member, PolicyDocumentBinding)
            for member in self.members
        )
        if contains_collections and contains_bindings:
            raise ValueError(
                "policy collection must not mix collections and bindings"
            )
        names = tuple(
            member.name
            for member in self.members
            if isinstance(member, PolicyDocumentBinding)
        )
        if len(set(names)) != len(names):
            raise ValueError("policy binding names must be locally unique")


@dataclass(frozen=True, slots=True)
class PolicyDocumentCollection(
    BaseDocument[PolicyDocumentSection],
    Sequence[PolicyCollectionMember],
):
    """Represent the authoritative Policy collection root document.

    Parameters
    ----------
    schema_id
        Exact supported Policy schema identity.
    schema_version
        Supported Policy schema version, currently one.
    collection_id
        Stable root collection identity.
    title
        Human-readable root title.
    members
        Nonempty homogeneous root collection members.

    Notes
    -----
    ``from_json`` reconstructs unresolved source references. Configured
    validation resolves every leaf before Markdown or LaTeX rendering.
    """

    schema_id: str
    schema_version: int
    collection_id: str
    title: str
    members: DataList[PolicyCollectionMember]
    document_id: str = field(init=False)
    sections: tuple[PolicyDocumentSection, ...] = field(init=False)
    author: str | None = field(default=None, init=False)
    bibliography: Bibliography | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        """Validate root fields, global uniqueness, and semantic sections.

        Raises
        ------
        TypeError
            Schema, member, or resolved document values have wrong types.
        ValueError
            Schema identity, collection shape, or global uniqueness is invalid.
        """

        object.__setattr__(self, "document_id", self.collection_id)
        if self.schema_id != _POLICY_SCHEMA_ID:
            raise ValueError("policy schema identity is unsupported")
        if type(self.schema_version) is not int or self.schema_version != 1:
            raise ValueError("policy schema_version must be 1")
        root = PolicyCollection(
            collection_id=self.collection_id,
            title=self.title,
            members=self.members,
        )
        self._validate_global(root=root)
        sections: tuple[PolicyDocumentSection, ...] = ()
        if self._all_bindings_resolved(root=root):
            sections = self._semantic_sections(root=root)
        object.__setattr__(self, "sections", sections)

    @classmethod
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct the collection root from its exact source mapping.

        Parameters
        ----------
        values
            Exact authoritative Policy collection mapping.

        Returns
        -------
        Self
            Unresolved semantic collection document.
        """

        reader = StructuredDocumentMappingReader(
            values=values,
            family_name="policy",
        )
        reader.require_keys(
            expected={
                "$schema",
                "schema_version",
                "collection_id",
                "title",
                "members",
            },
            label="policy collection document",
        )
        root = PolicyCollection.from_mapping(
            values={
                "collection_id": reader.string(
                    name="collection_id",
                    label="collection_id",
                ),
                "title": reader.string(name="title", label="title"),
                "members": reader.values_list(
                    name="members",
                    label="policy collection members",
                ),
            }
        )
        return cls(
            schema_id=reader.string(name="$schema", label="schema identity"),
            schema_version=reader.integer(
                name="schema_version",
                label="schema_version",
            ),
            collection_id=root.collection_id,
            title=root.title,
            members=root.members,
        )

    def _mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact authoritative Policy collection mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact root schema and recursive member fields.
        """

        return {
            "$schema": self.schema_id,
            "schema_version": self.schema_version,
            "collection_id": self.collection_id,
            "title": self.title,
            "members": [member.to_mapping() for member in self.members],
        }

    def __len__(self) -> int:
        """Return the number of direct root members.

        Returns
        -------
        int
            Direct root member count.
        """

        return len(self.members)

    def __iter__(self) -> Iterator[PolicyCollectionMember]:
        """Yield direct root members in authoritative source order.

        Yields
        ------
        PolicyCollectionMember
            One direct root collection or leaf binding.
        """

        return iter(self.members)

    @overload
    def __getitem__(self, index: int) -> PolicyCollectionMember: ...

    @overload
    def __getitem__(
        self,
        index: slice,
    ) -> tuple[PolicyCollectionMember, ...]: ...

    def __getitem__(
        self,
        index: int | slice,
    ) -> PolicyCollectionMember | tuple[PolicyCollectionMember, ...]:
        """Return one direct member or an immutable member slice.

        Parameters
        ----------
        index
            Integer position or source-order slice.

        Returns
        -------
        PolicyCollectionMember | tuple[PolicyCollectionMember, ...]
            Selected direct member or immutable slice.
        """

        return self.members[index]

    def iter_bindings(self) -> Iterator[PolicyDocumentBinding]:
        """Yield every leaf binding in explicit depth-first member order.

        Yields
        ------
        PolicyDocumentBinding
            One recursive resolved leaf reference.
        """

        for member in self.members:
            if isinstance(member, PolicyDocumentBinding):
                yield member
            else:
                yield from member.iter_bindings()

    def iter_documents(self) -> Iterator[PolicyDocumentIndex]:
        """Yield every resolved leaf document in collection order.

        Yields
        ------
        PolicyDocumentIndex
            Resolved semantic Policy leaves.
        """

        for binding in self.iter_bindings():
            yield binding.require_document()

    def find_collection(
        self,
        *,
        collection_id: str,
    ) -> PolicyDocumentCollection | PolicyCollection | None:
        """Return the root or one recursively contained collection.

        Parameters
        ----------
        collection_id
            Exact root or nested collection identity.

        Returns
        -------
        PolicyDocumentCollection | PolicyCollection | None
            Matching collection, or ``None`` when absent.
        """

        if self.collection_id == collection_id:
            return self
        for member in self.members:
            if isinstance(member, PolicyCollection):
                found = member.find_collection(collection_id=collection_id)
                if found is not None:
                    return found
        return None

    def require_collection(
        self,
        *,
        collection_id: str,
    ) -> PolicyDocumentCollection | PolicyCollection:
        """Return one recursive collection or raise ``KeyError``.

        Parameters
        ----------
        collection_id
            Exact root or nested collection identity.

        Returns
        -------
        PolicyDocumentCollection | PolicyCollection
            Matching root or nested collection.
        """

        collection = self.find_collection(collection_id=collection_id)
        if collection is None:
            raise KeyError(collection_id)
        return collection

    def find(self, *, policy_id: str) -> PolicyDocumentIndex | None:
        """Return one resolved leaf document by exact Policy identity.

        Parameters
        ----------
        policy_id
            Exact semantic Policy identity.

        Returns
        -------
        PolicyDocumentIndex | None
            Matching document, or ``None`` when absent.
        """

        for document in self.iter_documents():
            if document.policy_id == policy_id:
                return document
        return None

    def require(self, *, policy_id: str) -> PolicyDocumentIndex:
        """Return one resolved leaf document or raise ``KeyError``.

        Parameters
        ----------
        policy_id
            Exact semantic Policy identity.

        Returns
        -------
        PolicyDocumentIndex
            Matching resolved document.
        """

        document = self.find(policy_id=policy_id)
        if document is None:
            raise KeyError(policy_id)
        return document

    def to_md(self) -> str:
        """Render the resolved collection document as semantic Markdown.

        Returns
        -------
        str
            Deterministic Markdown ending in exactly one newline.

        Raises
        ------
        ValueError
            One or more leaf references remain unresolved.
        """

        self._require_resolved()
        blocks: list[str] = [f"# {self.title}"]
        if self.sections:
            blocks.extend(
                section.to_md(heading_level=2).render().rstrip()
                for section in self.sections
            )
        else:
            root = PolicyCollection(
                collection_id=self.collection_id,
                title=self.title,
                members=self.members,
            )
            blocks.append(self._binding_table(collection=root).to_md().rstrip())
        return "\n\n".join(blocks) + "\n"

    def to_tex(self) -> str:
        """Render the resolved collection document as semantic LaTeX.

        Returns
        -------
        str
            Deterministic LaTeX ending in exactly one newline.

        Raises
        ------
        ValueError
            One or more leaf references remain unresolved.
        """

        self._require_resolved()
        blocks: list[str] = [
            f"\\section*{{{text_with_inline_equations_to_tex(self.title)}}}"
        ]
        if self.sections:
            blocks.extend(
                section.to_tex(section_level=0).render().rstrip()
                for section in self.sections
            )
        else:
            root = PolicyCollection(
                collection_id=self.collection_id,
                title=self.title,
                members=self.members,
            )
            blocks.append(self._binding_table(collection=root).to_tex().rstrip())
        return "\n\n".join(blocks) + "\n"

    def _semantic_sections(
        self,
        *,
        root: PolicyCollection,
    ) -> tuple[PolicyDocumentSection, ...]:
        """Derive universal sections from resolved root collections.

        Parameters
        ----------
        root
            Validated root collection with resolved leaf bindings.

        Returns
        -------
        tuple[PolicyDocumentSection, ...]
            Ordered top-level semantic collection sections.
        """

        if isinstance(root.members[0], PolicyDocumentBinding):
            return ()
        return tuple(
            self._collection_section(collection=member)
            for member in root.members
            if isinstance(member, PolicyCollection)
        )

    def _collection_section(
        self,
        *,
        collection: PolicyCollection,
    ) -> PolicyDocumentSection:
        """Derive one recursive semantic section from a collection node.

        Parameters
        ----------
        collection
            Resolved homogeneous nested collection.

        Returns
        -------
        PolicyDocumentSection
            Universal semantic section retaining member order.
        """

        first_member = collection.members[0]
        collection_identity = BulletedList(
            items=DataList(
                items=(
                    Paragraph(
                        parts=(
                            f"Collection ID: `{collection.collection_id}`",
                        )
                    ),
                )
            )
        )
        content: tuple[DocumentSectionContent, ...]
        if isinstance(first_member, PolicyDocumentBinding):
            content = (
                collection_identity,
                self._binding_table(collection=collection),
            )
        else:
            child_sections = tuple(
                self._collection_section(collection=member)
                for member in collection.members
                if isinstance(member, PolicyCollection)
            )
            content = (collection_identity, *child_sections)
        return PolicyDocumentSection(title=collection.title, content=content)

    def _binding_table(self, *, collection: PolicyCollection) -> Table[str]:
        """Return one resolved leaf collection as a semantic table.

        Parameters
        ----------
        collection
            Homogeneous collection containing resolved bindings.

        Returns
        -------
        Table[str]
            Exact source-ordered leaf summary table.
        """

        columns = (
            "Policy",
            "Policy ID",
            "Authoritative source",
            "Rendered Markdown",
            "Status",
        )
        rows: list[TableRow[str]] = []
        for member in collection.members:
            if not isinstance(member, PolicyDocumentBinding):
                raise ValueError("policy collection member shape changed")
            document = member.require_document()
            rows.append(
                TableRow(
                    cells=DataList(
                        items=(
                            TableCell(value=member.name),
                            TableCell(value=f"`{document.policy_id}`"),
                            TableCell(value=f"`{member.source_path}`"),
                            TableCell(
                                value=f"`{member.require_output_path()}`"
                            ),
                            TableCell(value=document.status),
                        )
                    )
                )
            )
        return Table(
            columns=DataList(
                items=tuple(TableColumn(name=name) for name in columns)
            ),
            rows=DataList(items=tuple(rows)),
        )

    def _validate_global(self, *, root: PolicyCollection) -> None:
        """Validate globally unique recursive collection and leaf identities.

        Parameters
        ----------
        root
            Locally validated root collection node.

        Raises
        ------
        ValueError
            A collection ID, source path, or resolved Policy ID is duplicated.
        """

        collection_ids: set[str] = set()
        policy_ids: set[str] = set()
        source_paths: set[str] = set()
        pending: list[PolicyCollection] = [root]
        while pending:
            collection = pending.pop()
            if collection.collection_id in collection_ids:
                raise ValueError(
                    "policy collection IDs must be globally unique"
                )
            collection_ids.add(collection.collection_id)
            for member in collection.members:
                if isinstance(member, PolicyCollection):
                    pending.append(member)
                    continue
                if member.source_path in source_paths:
                    raise ValueError(
                        "policy source paths must be globally unique"
                    )
                source_paths.add(member.source_path)
                if member.document is None:
                    continue
                policy_id = member.document.policy_id
                if policy_id in policy_ids:
                    raise ValueError("policy IDs must be globally unique")
                policy_ids.add(policy_id)

    def _all_bindings_resolved(self, *, root: PolicyCollection) -> bool:
        """Return whether every recursive leaf binding is resolved.

        Parameters
        ----------
        root
            Validated root collection node.

        Returns
        -------
        bool
            ``True`` only when every binding has document and output context.
        """

        return all(
            binding.document is not None and binding.output_path is not None
            for binding in root.iter_bindings()
        )

    def _require_resolved(self) -> None:
        """Reject semantic rendering while any leaf remains unresolved.

        Raises
        ------
        ValueError
            At least one recursive leaf lacks resolved document context.
        """

        for binding in self.iter_bindings():
            binding.require_document()
            binding.require_output_path()
