"""Semantic validation of authoritative structured policy sources."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentRenderingContext,
    DocumentType,
)
from projectkoios.docs.validator import (
    JsonDocumentValidator,
    JsonObject,
    ValidatedJsonDocument,
)
from projectkoios.policy.docs.collection import (
    PolicyCollection,
    PolicyCollectionMember,
    PolicyDocumentBinding,
    PolicyDocumentCollection,
)
from projectkoios.policy.docs.index import PolicyDocumentIndex
from projectkoios.serialization.lists import DataList


@dataclass(frozen=True, slots=True)
class ValidatedPolicyDocument:
    """Bind one validated Policy document to exact source evidence.

    Parameters
    ----------
    document
        Reconstructed semantic Policy leaf or resolved collection document.
    source_bytes
        Exact authoritative bytes used for validation and hashing.
    context
        Configuration-derived source, output, and render-command metadata.
    """

    document: PolicyDocumentIndex | PolicyDocumentCollection
    source_bytes: bytes
    context: DocumentRenderingContext


class PolicyDocumentValidator:
    """Validate one authoritative Policy leaf or collection source.

    Parameters
    ----------
    repository_root
        Active checkout containing configured schemas and referenced leaves.
    family
        Configured Policy family owning schema and path rules.
    source_path
        Selected authoritative Policy JSON source.
    """

    __slots__ = (
        "_context",
        "_family",
        "_json_validator",
        "_repository_root",
        "_schema_path",
        "_source_path",
    )

    def __init__(
        self,
        *,
        repository_root: Path,
        family: DocumentFamily,
        source_path: Path,
    ) -> None:
        """Construct one configured strict Policy validator.

        Parameters
        ----------
        repository_root
            Active checkout containing Policy sources and outputs.
        family
            Configured family whose document type must be ``policy``.
        source_path
            Selected authoritative JSON source beneath the family root.
        """

        if family.document_type is not DocumentType.POLICY:
            raise ValueError("policy validator requires a policy document type")
        self._repository_root = repository_root
        self._family = family
        self._source_path = source_path
        self._schema_path = repository_root / str(family.schema_path)
        self._context = family.rendering_context(
            repository_root=repository_root,
            source_path=source_path,
        )
        self._json_validator = JsonDocumentValidator(
            schema_path=self._schema_path,
            source_path=source_path,
        )

    def validate(self) -> ValidatedPolicyDocument:
        """Return the validated leaf or resolved collection document.

        Returns
        -------
        ValidatedPolicyDocument
            Semantic document, exact source bytes, and rendering context.
        """
        return self._validated_document(
            validated=self._json_validator.validate()
        )

    def validate_bytes(self, *, source_bytes: bytes) -> ValidatedPolicyDocument:
        """Validate candidate bytes without modifying the source repository."""

        return self._validated_document(
            validated=self._json_validator.validate_bytes(
                source_bytes=source_bytes
            )
        )

    def _validated_document(
        self, *, validated: ValidatedJsonDocument
    ) -> ValidatedPolicyDocument:
        document: PolicyDocumentIndex | PolicyDocumentCollection
        if "collection_id" in validated.values:
            root: PolicyCollection = self._collection_from_values(
                values=validated.values,
                referenced_paths=set(),
            )
            collection = PolicyDocumentCollection(
                schema_id=self._string(
                    values=validated.values,
                    name="$schema",
                ),
                schema_version=self._integer(
                    values=validated.values,
                    name="schema_version",
                ),
                collection_id=root.collection_id,
                title=root.title,
                members=root.members,
            )
            self._validate_complete_collection(collection=collection)
            document = collection
        else:
            document = PolicyDocumentIndex.from_json(validated.source_bytes)
        return ValidatedPolicyDocument(
            document=document,
            source_bytes=validated.source_bytes,
            context=self._context,
        )

    def _collection_from_values(
        self,
        *,
        values: JsonObject,
        referenced_paths: set[Path],
    ) -> PolicyCollection:
        """Resolve one embedded collection and every referenced leaf.

        Parameters
        ----------
        values
            Schema-validated collection mapping.
        referenced_paths
            Mutable resolved-path inventory enforcing global uniqueness.

        Returns
        -------
        PolicyCollection
            Resolved homogeneous recursive collection node.
        """
        collection_id: str = self._string(
            values=values,
            name="collection_id",
        )
        title: str = self._string(values=values, name="title")
        raw_members: object = values.get("members")
        if type(raw_members) is not list:
            raise ValueError("policy collection members must be a list")
        members: list[PolicyCollectionMember] = []
        for raw_member in raw_members:
            member_values: JsonObject = self._object(value=raw_member)
            if "collection_id" in member_values:
                members.append(
                    self._collection_from_values(
                        values=member_values,
                        referenced_paths=referenced_paths,
                    )
                )
                continue
            name: str = self._string(values=member_values, name="name")
            source_path: str = self._string(
                values=member_values,
                name="source_path",
            )
            members.append(
                self._binding_from_source(
                    name=name,
                    source_path=source_path,
                    referenced_paths=referenced_paths,
                )
            )
        return PolicyCollection(
            collection_id=collection_id,
            title=title,
            members=DataList(items=tuple(members)),
        )

    def _binding_from_source(
        self,
        *,
        name: str,
        source_path: str,
        referenced_paths: set[Path],
    ) -> PolicyDocumentBinding:
        """Validate and bind one contained leaf Policy source.

        Parameters
        ----------
        name
            Collection-local leaf reference name.
        source_path
            Repository-relative authoritative leaf path.
        referenced_paths
            Mutable resolved-path inventory enforcing global uniqueness.

        Returns
        -------
        PolicyDocumentBinding
            Exact reference correlated with semantic leaf and output path.
        """
        selected_path: Path = (self._repository_root / source_path).resolve()
        source_root: Path = (
            self._repository_root / str(self._family.source_root)
        ).resolve()
        if not selected_path.is_relative_to(source_root):
            raise ValueError("policy reference must remain under source_root")
        if selected_path == self._source_path.resolve():
            raise ValueError("policy collection must not reference itself")
        if selected_path == self._schema_path.resolve():
            raise ValueError("policy collection must not reference its schema")
        if selected_path in referenced_paths:
            raise ValueError("policy source references must be unique")
        referenced_paths.add(selected_path)
        validated: ValidatedJsonDocument = JsonDocumentValidator(
            schema_path=self._schema_path,
            source_path=selected_path,
        ).validate()
        if "collection_id" in validated.values:
            raise ValueError("policy collection members must reference leaves")
        document: PolicyDocumentIndex = PolicyDocumentIndex.from_json(
            validated.source_bytes
        )
        context: DocumentRenderingContext = self._family.rendering_context(
            repository_root=self._repository_root,
            source_path=selected_path,
        )
        return PolicyDocumentBinding(
            name=name,
            source_path=context.source_path,
            output_path=context.output_path,
            document=document,
        )

    def _validate_complete_collection(
        self,
        *,
        collection: PolicyDocumentCollection,
    ) -> None:
        """Require the root hierarchy to contain every configured leaf.

        Parameters
        ----------
        collection
            Resolved authoritative root collection document.

        Notes
        -----
        Every discovered non-root Policy source must occur exactly once.
        """
        declared_paths: set[Path] = {
            (self._repository_root / binding.source_path).resolve()
            for binding in collection.iter_bindings()
        }
        discovered_paths: set[Path] = {
            path.resolve()
            for path in self._family.source_paths(
                repository_root=self._repository_root
            )
            if path.resolve() != self._source_path.resolve()
        }
        if declared_paths != discovered_paths:
            raise ValueError(
                "all_policies must reference every configured policy leaf"
            )

    def _object(self, *, value: object) -> JsonObject:
        """Return one exact JSON object value.

        Parameters
        ----------
        value
            Candidate collection member value.

        Returns
        -------
        JsonObject
            Exact built-in JSON object.
        """
        if type(value) is not dict:
            raise ValueError("policy collection member must be an object")
        return value

    def _string(self, *, values: JsonObject, name: str) -> str:
        """Return one required exact nonempty string member.

        Parameters
        ----------
        values
            JSON object containing the required member.
        name
            Member name to retrieve.

        Returns
        -------
        str
            Exact nonempty built-in string.
        """
        value: object = values.get(name)
        if type(value) is not str or not value:
            raise ValueError(f"policy collection {name} must be nonempty")
        return value

    def _integer(self, *, values: JsonObject, name: str) -> int:
        """Return one required exact built-in integer member.

        Parameters
        ----------
        values
            JSON object containing the required member.
        name
            Member name to retrieve.

        Returns
        -------
        int
            Exact built-in integer.
        """
        value: object = values.get(name)
        if type(value) is not int:
            raise ValueError(f"policy collection {name} must be an integer")
        return value
