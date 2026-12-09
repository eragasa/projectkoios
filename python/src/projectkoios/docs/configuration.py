"""Configuration of authoritative structured-document families."""

from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path, PurePosixPath
from typing import cast

from projectkoios.docs.link_roots import DocumentLinkRoots
from projectkoios.docs.validator import JsonObject
from projectkoios.serialization.enums import StrWireEnum


class DocumentFamilyName(StrWireEnum):
    """Identify one named authoritative document family."""

    ARCHITECTURE = "Architecture"
    POLICY = "Policy"
    TASKS = "Tasks"


class DocumentType(StrWireEnum):
    """Select one closed semantic document implementation."""

    ARCHITECTURE = "architecture"
    POLICY = "policy"
    TASKS = "tasks"


@dataclass(frozen=True, slots=True)
class DocumentRenderingContext:
    """Bind one source to its derived output and render command.

    Parameters
    ----------
    source_path
        Repository-relative authoritative JSON source path.
    output_path
        Repository-relative generated Markdown output path.
    render_command
        Standard repository command that regenerates the output.
    link_roots
        Named local directories available when rendering links.
    """

    source_path: str
    output_path: str
    render_command: str
    link_roots: DocumentLinkRoots = DocumentLinkRoots()


@dataclass(frozen=True, slots=True)
class DocumentFamily:
    """Configure one authoritative document family.

    Parameters
    ----------
    name
        Stable full family name used by operators and command-line interfaces.
    document_type
        Closed semantic implementation used to validate and render documents.
    source_root
        Repository-relative root containing authoritative JSON documents.
    output_root
        Repository-relative root containing generated Markdown mirrors.
    schema_path
        Repository-relative pinned JSON Schema for the family.
    link_roots
        Named directories shared by the configured document families.
    """

    name: DocumentFamilyName
    document_type: DocumentType
    source_root: PurePosixPath
    output_root: PurePosixPath
    schema_path: PurePosixPath
    link_roots: DocumentLinkRoots = DocumentLinkRoots()

    def __post_init__(self) -> None:
        for label, value in (
            ("source_root", self.source_root),
            ("output_root", self.output_root),
            ("schema_path", self.schema_path),
        ):
            if value.is_absolute() or ".." in value.parts:
                raise ValueError(f"{label} must be repository-relative")
        if self.source_root.suffix:
            raise ValueError("source_root must be a directory path")
        if self.output_root.suffix:
            raise ValueError("output_root must be a directory path")
        if self.schema_path.suffix != ".json":
            raise ValueError("schema_path must identify a JSON schema")

    def source_paths(self, *, repository_root: Path) -> tuple[Path, ...]:
        """Return every authoritative source in deterministic path order.

        Parameters
        ----------
        repository_root
            Root directory containing the configured source and schema paths.

        Returns
        -------
        tuple[Path, ...]
            Sorted JSON document paths excluding the family schema tree.
        """

        source_directory: Path = repository_root / str(self.source_root)
        schema_root: Path = (
            repository_root / str(self.schema_path.parent.parent)
        ).resolve()
        return tuple(
            path
            for path in sorted(source_directory.rglob("*.json"))
            if not path.resolve().is_relative_to(schema_root)
        )

    def rendering_context(
        self,
        *,
        repository_root: Path,
        source_path: Path,
    ) -> DocumentRenderingContext:
        """Derive output metadata for one contained authoritative source.

        Parameters
        ----------
        repository_root
            Root directory containing the configured family trees.
        source_path
            Selected authoritative source path.

        Returns
        -------
        DocumentRenderingContext
            Derived source path, mirrored output path, and standard command.

        Raises
        ------
        ValueError
            The source is outside the configured source root, is inside the
            family schema tree, or does not use the ``.json`` suffix.
        """

        source_root: Path = (repository_root / str(self.source_root)).resolve()
        selected_source: Path = source_path.resolve()
        if not selected_source.is_relative_to(source_root):
            raise ValueError("document source must remain under source_root")
        schema_root: Path = (
            repository_root / str(self.schema_path.parent.parent)
        ).resolve()
        if selected_source.is_relative_to(schema_root):
            raise ValueError(
                "document source must not be in the family schema tree"
            )
        relative_source: Path = selected_source.relative_to(source_root)
        if relative_source.suffix != ".json":
            raise ValueError("document source must use the .json suffix")
        repository_source: PurePosixPath = self.source_root.joinpath(
            *relative_source.parts
        )
        relative_output: PurePosixPath = PurePosixPath(
            *relative_source.with_suffix(".md").parts
        )
        repository_output: PurePosixPath = self.output_root / relative_output
        render_command: str = (
            "python3.14 -m tools.render_documents "
            f"--family {self.name.to_wire()} "
            f"--source {repository_source.as_posix()} --write"
        )
        return DocumentRenderingContext(
            source_path=repository_source.as_posix(),
            output_path=repository_output.as_posix(),
            render_command=render_command,
            link_roots=self.link_roots,
        )

    @classmethod
    def from_mapping(cls, *, values: JsonObject) -> DocumentFamily:
        """Reconstruct one family from an exact validated mapping.

        Parameters
        ----------
        values
            Schema-validated family configuration mapping.

        Returns
        -------
        DocumentFamily
            Immutable family configuration.
        """

        expected: set[str] = {
            "name",
            "document_type",
            "source_root",
            "output_root",
            "schema_path",
        }
        if set(values) != expected:
            raise ValueError("document family fields are invalid")
        return cls(
            name=DocumentFamilyName.from_wire(
                cls._string(values=values, name="name")
            ),
            document_type=DocumentType.from_wire(
                cls._string(values=values, name="document_type")
            ),
            source_root=PurePosixPath(
                cls._string(values=values, name="source_root")
            ),
            output_root=PurePosixPath(
                cls._string(values=values, name="output_root")
            ),
            schema_path=PurePosixPath(
                cls._string(values=values, name="schema_path")
            ),
        )

    @classmethod
    def _string(cls, *, values: JsonObject, name: str) -> str:
        """Return one required exact string member.

        Parameters
        ----------
        values
            Mapping containing the required member.
        name
            Required member name.

        Returns
        -------
        str
            Required built-in string value.
        """

        value: object = values.get(name)
        if type(value) is not str:
            raise ValueError(f"document family {name} must be a string")
        return value


@dataclass(frozen=True, slots=True)
class DocumentFamilyConfiguration:
    """Own the complete identity-unique document-family inventory.

    Parameters
    ----------
    families
        Ordered configured document families with unique names.
    link_roots
        Named directories shared by the configured document families.
    """

    families: tuple[DocumentFamily, ...]
    link_roots: DocumentLinkRoots = DocumentLinkRoots()

    def __post_init__(self) -> None:
        if not self.families:
            raise ValueError("document families must be nonempty")
        names: tuple[DocumentFamilyName, ...] = tuple(
            family.name for family in self.families
        )
        if len(set(names)) != len(names):
            raise ValueError("document family names must be unique")

    def require(self, *, name: DocumentFamilyName) -> DocumentFamily:
        """Return the family with the exact requested name.

        Parameters
        ----------
        name
            Required full family name.

        Returns
        -------
        DocumentFamily
            Matching configured family.

        Raises
        ------
        KeyError
            No configured family has the requested name.
        """

        for family in self.families:
            if family.name is name:
                return replace(family, link_roots=self.link_roots)
        raise KeyError(name.to_wire())

    @classmethod
    def from_mapping(
        cls,
        *,
        values: JsonObject,
    ) -> DocumentFamilyConfiguration:
        """Reconstruct the configuration from a validated mapping.

        Parameters
        ----------
        values
            Schema-validated configuration mapping.

        Returns
        -------
        DocumentFamilyConfiguration
            Immutable family inventory.
        """

        required = {"$schema", "schema_version", "families"}
        if not required <= values.keys() <= required | {"link_roots"}:
            raise ValueError("document-family configuration fields are invalid")
        link_values: object = values.get("link_roots", {})
        if type(link_values) is not dict:
            raise ValueError("document link roots must be an object")
        links = DocumentLinkRoots.from_mapping(
            values=cast(JsonObject, link_values)
        )
        if values.get("schema_version") != 1:
            raise ValueError("document-family schema_version must be 1")
        family_values: object = values.get("families")
        if type(family_values) is not list:
            raise ValueError("document families must be a list")
        families: list[DocumentFamily] = []
        for family_value in family_values:
            if type(family_value) is not dict:
                raise ValueError("document family must be an object")
            families.append(
                DocumentFamily.from_mapping(
                    values=cast(JsonObject, family_value)
                )
            )
        return cls(families=tuple(families), link_roots=links)
