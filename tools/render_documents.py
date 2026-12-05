"""Command-line entry point for configured structured-document rendering."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from projectkoios.architecture.docs.renderer import ArchitectureDocumentRenderer
from projectkoios.architecture.docs.validator import (
    ArchitectureDocumentValidator,
)
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
    DocumentType,
)
from projectkoios.docs.validator import (
    JsonDocumentValidator,
    ValidatedJsonDocument,
)
from projectkoios.policy.docs.renderer import PolicyDocumentRenderer
from projectkoios.policy.docs.validator import PolicyDocumentValidator
from projectkoios.tasks.docs.renderer import TasksDocumentRenderer
from projectkoios.tasks.docs.validator import TasksDocumentValidator

REPOSITORY_ROOT: Path = Path(__file__).resolve().parents[1]
CONFIGURATION_PATH: Path = (
    REPOSITORY_ROOT / "specs/json/document-families/configuration.json"
)
CONFIGURATION_SCHEMA_PATH: Path = (
    REPOSITORY_ROOT / "specs/json/document-families/schema/v0/schema.json"
)


class DocumentRenderingCommand:
    """Run configured document rendering from one repository checkout.

    Parameters
    ----------
    repository_root
        Active repository checkout containing configured sources and outputs.
    configuration_path
        Authoritative document-family configuration source.
    configuration_schema_path
        Pinned schema for the family configuration.
    """

    __slots__ = (
        "_configuration_path",
        "_configuration_schema_path",
        "_repository_root",
    )

    def __init__(
        self,
        *,
        repository_root: Path,
        configuration_path: Path,
        configuration_schema_path: Path,
    ) -> None:
        self._repository_root = repository_root
        self._configuration_path = configuration_path
        self._configuration_schema_path = configuration_schema_path

    def action(self, *, argv: list[str] | None = None) -> int:
        """Render or check configured authoritative documents.

        Parameters
        ----------
        argv
            Optional command-line arguments excluding the executable name.

        Returns
        -------
        int
            Process exit code: zero for success and one for stale output.
        """

        parser: argparse.ArgumentParser = self._parser()
        arguments: argparse.Namespace = parser.parse_args(argv)
        configuration: DocumentFamilyConfiguration = self._configuration()
        family_name: DocumentFamilyName = DocumentFamilyName.from_wire(
            arguments.family
        )
        family: DocumentFamily = configuration.require(name=family_name)
        source_paths: tuple[Path, ...] = self._source_paths(
            arguments=arguments,
            family=family,
        )
        stale_paths: list[Path] = []
        for source_path in source_paths:
            renderer: (
                ArchitectureDocumentRenderer
                | PolicyDocumentRenderer
                | TasksDocumentRenderer
            ) = self._renderer(family=family, source_path=source_path)
            if arguments.write:
                output_path: Path = renderer.write()
                print(f"Wrote {output_path.relative_to(self._repository_root)}")
            elif not renderer.check():
                stale_paths.append(source_path)
        if stale_paths:
            for stale_path in stale_paths:
                print(
                    "Document rendering is stale: "
                    f"{stale_path.relative_to(self._repository_root)}",
                    file=sys.stderr,
                )
            return 1
        if arguments.check:
            print(f"{family.name.to_wire()} document rendering is current.")
        return 0

    def _configuration(self) -> DocumentFamilyConfiguration:
        """Load the validated family configuration.

        Returns
        -------
        DocumentFamilyConfiguration
            Immutable configured family inventory.
        """

        validator: JsonDocumentValidator = JsonDocumentValidator(
            schema_path=self._configuration_schema_path,
            source_path=self._configuration_path,
        )
        validated: ValidatedJsonDocument = validator.validate()
        return DocumentFamilyConfiguration.from_mapping(values=validated.values)

    def _parser(self) -> argparse.ArgumentParser:
        """Return the complete command-line parser.

        Returns
        -------
        argparse.ArgumentParser
            Parser for family, source selection, and rendering mode.
        """

        parser: argparse.ArgumentParser = argparse.ArgumentParser()
        parser.add_argument(
            "--family",
            choices=[name.to_wire() for name in DocumentFamilyName],
            required=True,
        )
        selection: argparse._MutuallyExclusiveGroup = (
            parser.add_mutually_exclusive_group(required=True)
        )
        selection.add_argument("--source", type=Path)
        selection.add_argument("--all", action="store_true")
        mode: argparse._MutuallyExclusiveGroup = (
            parser.add_mutually_exclusive_group(required=True)
        )
        mode.add_argument("--check", action="store_true")
        mode.add_argument("--write", action="store_true")
        return parser

    def _renderer(
        self,
        *,
        family: DocumentFamily,
        source_path: Path,
    ) -> (
        ArchitectureDocumentRenderer
        | PolicyDocumentRenderer
        | TasksDocumentRenderer
    ):
        """Construct the closed renderer selected by the family.

        Parameters
        ----------
        family
            Configured family selecting schema, paths, and document type.
        source_path
            Authoritative source selected for the rendering operation.

        Returns
        -------
        ArchitectureDocumentRenderer | PolicyDocumentRenderer |
        TasksDocumentRenderer
            Family-specific renderer using configuration-owned paths.
        """

        if family.document_type is DocumentType.ARCHITECTURE:
            architecture_validator: ArchitectureDocumentValidator = (
                ArchitectureDocumentValidator(
                    repository_root=self._repository_root,
                    family=family,
                    source_path=source_path,
                )
            )
            return ArchitectureDocumentRenderer(
                repository_root=self._repository_root,
                validator=architecture_validator,
            )
        if family.document_type is DocumentType.POLICY:
            policy_validator: PolicyDocumentValidator = (
                PolicyDocumentValidator(
                    repository_root=self._repository_root,
                    family=family,
                    source_path=source_path,
                )
            )
            return PolicyDocumentRenderer(
                repository_root=self._repository_root,
                validator=policy_validator,
            )
        task_validator: TasksDocumentValidator = TasksDocumentValidator(
            repository_root=self._repository_root,
            family=family,
            source_path=source_path,
        )
        return TasksDocumentRenderer(
            repository_root=self._repository_root,
            validator=task_validator,
        )

    def _source_paths(
        self,
        *,
        arguments: argparse.Namespace,
        family: DocumentFamily,
    ) -> tuple[Path, ...]:
        """Return configured all-source or selected-source paths.

        Parameters
        ----------
        arguments
            Parsed command-line arguments.
        family
            Configured family owning source containment.

        Returns
        -------
        tuple[Path, ...]
            Deterministically ordered authoritative source paths.
        """

        if arguments.all:
            return family.source_paths(repository_root=self._repository_root)
        selected_source: Path = arguments.source
        if not selected_source.is_absolute():
            selected_source = self._repository_root / selected_source
        return (selected_source,)


def main(argv: list[str] | None = None) -> int:
    """Delegate command-line execution to the configured command object.

    Parameters
    ----------
    argv
        Optional command-line arguments excluding the executable name.

    Returns
    -------
    int
        Process exit code returned by `DocumentRenderingCommand`.
    """

    command: DocumentRenderingCommand = DocumentRenderingCommand(
        repository_root=REPOSITORY_ROOT,
        configuration_path=CONFIGURATION_PATH,
        configuration_schema_path=CONFIGURATION_SCHEMA_PATH,
    )
    return command.action(argv=argv)


if __name__ == "__main__":
    raise SystemExit(main())
