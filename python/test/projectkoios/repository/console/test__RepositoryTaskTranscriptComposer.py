from __future__ import annotations

import json
from pathlib import Path, PurePosixPath

import jsonschema
import pytest
from projectkoios.docs.renderers.markdown import MarkdownDocumentRenderer
from projectkoios.docs.semantic.transcript import SemanticTranscript
from projectkoios.repository.base import Repository, RepositoryWorktree
from projectkoios.repository.console import (
    RepositoryTaskTranscriptComposer,
    RepositoryTaskTranscriptRequest,
)
from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceMaterial,
)

_ROOT = Path(__file__).resolve().parents[5]
_SOURCE = PurePosixPath("specs/json/tasks/semantic-documents.json")


def _request() -> RepositoryTaskTranscriptRequest:
    return RepositoryTaskTranscriptRequest(
        worktree=RepositoryWorktree(
            repository=Repository(
                name="projectkoios",
                remote_url="https://github.com/eragasa/projectkoios",
            ),
            root=_ROOT,
        ),
        source_path=_SOURCE,
    )


def test__composer__produces_deterministic_semantic_transcript() -> None:
    composer = RepositoryTaskTranscriptComposer()

    first = composer.action(request=_request())
    second = composer.action(request=_request())

    assert first == second
    assert first.source_sha256 == (
        "8c34014325bf82b6e5d4ce50afeb6f6bf24111ae8ec0e746bf4a7c636c89e311"
    )
    transcript = first.transcript
    assert type(transcript) is SemanticTranscript
    assert transcript.id == transcript.transcript_identity
    assert transcript.source_identity == (
        "urn:projectkoios:repository-source:sha256:" + first.source_sha256
    )
    assert transcript.source_span_ids == (
        "specs/json/tasks/semantic-documents.json#whole-file",
    )
    assert transcript.complete is False
    assert len(transcript.limitations) == 2
    assert [section.id for section in transcript.sections] == [
        "task-document-scope",
        "requirements-sources",
        "tasks",
        "decomposition",
        "dependencies",
    ]


def test__composer__preserves_canonical_task_records_in_source_order() -> None:
    transcript = (
        RepositoryTaskTranscriptComposer().action(request=_request()).transcript
    )

    source_materials = transcript.sections[1].content
    tasks = transcript.sections[2].content
    decomposition = transcript.sections[3].content
    dependencies = transcript.sections[4].content

    assert all(type(value) is TaskSourceMaterial for value in source_materials)
    assert all(type(value) is DevelopmentTask for value in tasks)
    assert all(type(value) is TaskDecompositionEdge for value in decomposition)
    assert all(type(value) is TaskDependencyEdge for value in dependencies)
    assert [
        value.task_id for value in tasks if type(value) is DevelopmentTask
    ] == [
        "establish-semantic-document-algebra",
        "separate-task-record-authority",
        "generate-semantic-document-schema",
        "establish-semantic-document-renderers",
        "deprecate-legacy-document-surfaces",
    ]


def test__composer__produces_a_renderable_review_document() -> None:
    transcript = (
        RepositoryTaskTranscriptComposer().action(request=_request()).transcript
    )

    rendered = MarkdownDocumentRenderer().render(document=transcript)

    assert rendered.startswith(
        "# Establish the presentation-neutral semantic document algebra\n"
    )
    assert "## Tasks" in rendered
    assert (
        "### `establish-semantic-document-algebra` — "
        "Establish the semantic document algebra"
    ) in rendered
    assert "## Dependencies" in rendered


def test__composer__round_trips_through_semantic_transcript_contract() -> None:
    transcript = (
        RepositoryTaskTranscriptComposer().action(request=_request()).transcript
    )

    represented: object = json.loads(transcript.to_json())

    assert SemanticTranscript.from_json(transcript.to_json()) == transcript
    jsonschema.Draft202012Validator(SemanticTranscript.json_schema()).validate(
        represented
    )


@pytest.mark.parametrize(
    "source_path",
    [
        PurePosixPath("../private.json"),
        PurePosixPath("specs/json/policy/python/code.json"),
        PurePosixPath("specs/json/tasks/schema/v0/schema.json"),
        PurePosixPath("specs/json/tasks/not-json.txt"),
    ],
)
def test__request__rejects_sources_outside_tasks_inventory(
    source_path: PurePosixPath,
) -> None:
    with pytest.raises(ValueError):
        RepositoryTaskTranscriptRequest(
            worktree=_request().worktree,
            source_path=source_path,
        )
