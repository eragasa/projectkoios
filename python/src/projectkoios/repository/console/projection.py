"""Pure repository Tasks-document to semantic-transcript projection."""

from __future__ import annotations

import hashlib
from pathlib import PurePosixPath

from projectkoios.docs.semantic.blocks.paragraph import Paragraph
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.source_reference import SourceReference
from projectkoios.docs.semantic.text import Text
from projectkoios.docs.semantic.transcript import SemanticTranscript
from projectkoios.tasks.docs.index import TasksDocumentIndex

_PROJECTION_VERSION = "repository-task-transcript:v1"


def compose_repository_task_transcript(
    *,
    document: TasksDocumentIndex,
    source_bytes: bytes,
    source_path: PurePosixPath,
) -> tuple[str, SemanticTranscript]:
    """Project one validated Tasks document into a semantic transcript."""

    if type(document) is not TasksDocumentIndex:
        raise TypeError("document must be TasksDocumentIndex")
    if type(source_bytes) is not bytes or not source_bytes:
        raise TypeError("source_bytes must be nonempty bytes")
    if type(source_path) is not PurePosixPath:
        raise TypeError("source_path must be PurePosixPath")
    source_sha256 = hashlib.sha256(source_bytes).hexdigest()
    source_identity = (
        "urn:projectkoios:repository-source:sha256:" + source_sha256
    )
    span_id = f"{source_path.as_posix()}#whole-file"
    source_reference = SourceReference(
        source_identity=source_identity,
        span_id=span_id,
    )
    transcript_digest = hashlib.sha256(
        (
            f"{_PROJECTION_VERSION}\0{source_identity}\0{document.document_id}"
        ).encode()
    ).hexdigest()
    transcript_identity = (
        "urn:projectkoios:repository-task-transcript:sha256:"
        + transcript_digest
    )
    sections: list[DocumentSection] = [
        DocumentSection(
            id="task-document-scope",
            title="Task document scope",
            content=(
                Paragraph(
                    content=(
                        Text(
                            value=(
                                f"{document.title}. {document.purpose} "
                                f"Source document {document.document_id} "
                                f"version {document.document_version} has "
                                f"status {document.status}."
                            )
                        ),
                    ),
                    source_references=(source_reference,),
                ),
            ),
            source_references=(source_reference,),
        ),
        DocumentSection(
            id="requirements-sources",
            title="Requirements sources",
            content=document.source_materials,
            source_references=(source_reference,),
        ),
        DocumentSection(
            id="tasks",
            title="Tasks",
            content=document.tasks,
            source_references=(source_reference,),
        ),
    ]
    if document.decomposition_edges:
        sections.append(
            DocumentSection(
                id="decomposition",
                title="Decomposition",
                content=document.decomposition_edges,
                source_references=(source_reference,),
            )
        )
    if document.dependency_edges:
        sections.append(
            DocumentSection(
                id="dependencies",
                title="Dependencies",
                content=document.dependency_edges,
                source_references=(source_reference,),
            )
        )
    transcript = SemanticTranscript(
        id=transcript_identity,
        title=document.title,
        sections=tuple(sections),
        source_identity=source_identity,
        transcript_identity=transcript_identity,
        provenance=(source_reference,),
        source_span_ids=(span_id,),
        complete=False,
        limitations=(
            "This diagnostic projection preserves canonical Task records "
            "and graph edges but does not authorize execution, acceptance, "
            "publication, or release.",
            "Provenance currently identifies one whole-file source span "
            "rather than member-level byte ranges.",
        ),
    )
    return source_sha256, transcript
