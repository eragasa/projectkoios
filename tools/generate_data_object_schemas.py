"""Generate deterministic JSON Schemas from authoritative DataObject models."""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

from projectkoios.docs.semantic.document import SemanticDocument
from projectkoios.docs.semantic.document_v2 import SemanticDocumentV2
from projectkoios.docs.semantic.transcript import SemanticTranscript
from projectkoios.docs.semantic.transcript_v2 import SemanticTranscriptV2
from projectkoios.json_schema import (
    DataObjectSchemaGenerationRequest,
    DataObjectSchemaGenerationResult,
    DataObjectSchemaGenerator,
)
from projectkoios.tasks.records import DevelopmentTask

REPOSITORY_ROOT: Path = Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True, kw_only=True)
class _SchemaArtifact:
    """Bind one generation request to its repository-relative artifact path."""

    path: Path
    request: DataObjectSchemaGenerationRequest


class DataObjectSchemaGenerationCommand:
    """Write or check every configured model-first schema artifact."""

    __slots__ = ("_artifacts", "_repository_root")

    def __init__(self, *, repository_root: Path) -> None:
        """Configure generation for one active repository checkout.

        Parameters
        ----------
        repository_root
            Active checkout containing source models and generated artifacts.
        """

        self._repository_root = repository_root
        self._artifacts: tuple[_SchemaArtifact, ...] = (
            _SchemaArtifact(
                path=Path(
                    "specs/json/tasks/schema/development-task/v1/schema.json"
                ),
                request=DataObjectSchemaGenerationRequest(
                    model_type=DevelopmentTask,
                    schema_id=(
                        "https://projectkoios.com/specs/json/tasks/schema/"
                        "development-task/v1/schema.json"
                    ),
                    schema_version="1.0.0",
                    title="Project Koios DevelopmentTask DataObject",
                    description=(
                        "Closed generated contract for one canonical "
                        "DevelopmentTask record. Task document graph and "
                        "source-evidence invariants remain outside this schema."
                    ),
                ),
            ),
            _SchemaArtifact(
                path=Path(
                    "specs/json/docs/semantic-document/schema/v1/schema.json"
                ),
                request=DataObjectSchemaGenerationRequest(
                    model_type=SemanticDocument,
                    schema_id=SemanticDocument.SCHEMA_ID,
                    schema_version=SemanticDocument.SCHEMA_VERSION,
                    title=SemanticDocument.SCHEMA_TITLE,
                    description=SemanticDocument.SCHEMA_DESCRIPTION,
                ),
            ),
            _SchemaArtifact(
                path=Path(
                    "specs/json/docs/semantic-transcript/schema/v1/schema.json"
                ),
                request=DataObjectSchemaGenerationRequest(
                    model_type=SemanticTranscript,
                    schema_id=SemanticTranscript.SCHEMA_ID,
                    schema_version=SemanticTranscript.SCHEMA_VERSION,
                    title=SemanticTranscript.SCHEMA_TITLE,
                    description=SemanticTranscript.SCHEMA_DESCRIPTION,
                ),
            ),
            _SchemaArtifact(
                path=Path(
                    "specs/json/docs/semantic-document/schema/v2/schema.json"
                ),
                request=DataObjectSchemaGenerationRequest(
                    model_type=SemanticDocumentV2,
                    schema_id=SemanticDocumentV2.SCHEMA_ID,
                    schema_version=SemanticDocumentV2.SCHEMA_VERSION,
                    title=SemanticDocumentV2.SCHEMA_TITLE,
                    description=SemanticDocumentV2.SCHEMA_DESCRIPTION,
                ),
            ),
            _SchemaArtifact(
                path=Path(
                    "specs/json/docs/semantic-transcript/schema/v2/schema.json"
                ),
                request=DataObjectSchemaGenerationRequest(
                    model_type=SemanticTranscriptV2,
                    schema_id=SemanticTranscriptV2.SCHEMA_ID,
                    schema_version=SemanticTranscriptV2.SCHEMA_VERSION,
                    title=SemanticTranscriptV2.SCHEMA_TITLE,
                    description=SemanticTranscriptV2.SCHEMA_DESCRIPTION,
                ),
            ),
        )

    def action(self, *, argv: list[str] | None = None) -> int:
        """Write artifacts or fail when checked bytes are stale.

        Parameters
        ----------
        argv
            Optional command-line arguments excluding the executable name.

        Returns
        -------
        int
            Zero when all writes complete or checked bytes are current; one
            when at least one checked artifact is missing or stale.
        """

        parser: argparse.ArgumentParser = self._parser()
        arguments: argparse.Namespace = parser.parse_args(argv)
        generator: DataObjectSchemaGenerator = DataObjectSchemaGenerator()
        stale_paths: list[Path] = []
        artifact: _SchemaArtifact
        for artifact in self._artifacts:
            result: DataObjectSchemaGenerationResult = generator.action(
                request=artifact.request
            )
            output_path: Path = self._repository_root / artifact.path
            if arguments.write:
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_bytes(result.schema_bytes)
                print(f"Wrote {artifact.path}")
            elif (
                not output_path.is_file()
                or output_path.read_bytes() != result.schema_bytes
            ):
                stale_paths.append(artifact.path)
        if stale_paths:
            for stale_path in stale_paths:
                print(
                    f"DataObject JSON Schema is stale: {stale_path}",
                    file=sys.stderr,
                )
            return 1
        if arguments.check:
            print("DataObject JSON Schemas are current.")
        return 0

    def _parser(self) -> argparse.ArgumentParser:
        """Return the complete write-or-check command-line parser."""

        parser: argparse.ArgumentParser = argparse.ArgumentParser()
        mode: argparse._MutuallyExclusiveGroup = (
            parser.add_mutually_exclusive_group(required=True)
        )
        mode.add_argument("--check", action="store_true")
        mode.add_argument("--write", action="store_true")
        return parser


def main(argv: list[str] | None = None) -> int:
    """Run configured model-first schema generation for this checkout.

    Parameters
    ----------
    argv
        Optional command-line arguments excluding the executable name.

    Returns
    -------
    int
        Process exit code returned by the command object.
    """

    command: DataObjectSchemaGenerationCommand = (
        DataObjectSchemaGenerationCommand(repository_root=REPOSITORY_ROOT)
    )
    return command.action(argv=argv)


if __name__ == "__main__":
    raise SystemExit(main())
