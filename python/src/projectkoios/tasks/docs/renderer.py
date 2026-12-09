"""Deterministic rendering of validated development-task documents."""

from __future__ import annotations

import hashlib
import posixpath
from pathlib import Path, PurePosixPath

from projectkoios.tasks.docs.index import TasksDocumentIndex
from projectkoios.tasks.docs.validator import (
    TasksDocumentValidator,
    ValidatedTasksDocument,
)


class TasksDocumentRenderer:
    """Render one configured task source through an existing validator.

    Parameters
    ----------
    repository_root
        Active checkout containing the configured ``docs/tasks`` output tree.
    validator
        Existing validator owning strict source and evidence validation.
    """

    __slots__ = ("_repository_root", "_validator")

    def __init__(
        self,
        *,
        repository_root: Path,
        validator: TasksDocumentValidator,
    ) -> None:
        """Store the repository and validator used for rendering.

        Parameters
        ----------
        repository_root
            Active checkout containing task outputs.
        validator
            Configured task validator for one source.
        """

        self._repository_root = repository_root
        self._validator = validator

    def validated_rendering(self) -> tuple[Path, bytes]:
        """Return the contained output path and deterministic Markdown.

        Returns
        -------
        tuple[Path, bytes]
            Repository output path and rendered Markdown bytes.

        Raises
        ------
        ValueError
            The derived output escapes ``docs/tasks``.
        """

        validated: ValidatedTasksDocument = self._validator.validate()
        output_path: Path = (
            self._repository_root / validated.context.output_path
        )
        tasks_root: Path = (self._repository_root / "docs/tasks").resolve()
        if not output_path.resolve().is_relative_to(tasks_root):
            raise ValueError("task output_path must remain under docs/tasks")
        return output_path, self._render(validated=validated)

    def write(self) -> Path:
        """Write the validated Markdown and return its path.

        Returns
        -------
        Path
            Repository output written with deterministic bytes.
        """

        output_path: Path
        rendered: bytes
        output_path, rendered = self.validated_rendering()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(rendered)
        return output_path

    def check(self) -> bool:
        """Return whether the generated task Markdown is byte-current.

        Returns
        -------
        bool
            ``True`` only for a regular, non-symlinked, current output.
        """

        output_path: Path
        rendered: bytes
        output_path, rendered = self.validated_rendering()
        return (
            output_path.is_file()
            and not output_path.is_symlink()
            and output_path.read_bytes() == rendered
        )

    def _render(self, *, validated: ValidatedTasksDocument) -> bytes:
        """Add exact-source provenance to semantic document Markdown.

        Parameters
        ----------
        validated
            Semantic task document, exact source bytes, and derived context.

        Returns
        -------
        bytes
            Deterministic UTF-8 Markdown ending in exactly one newline.
        """

        document: TasksDocumentIndex = validated.document
        source_path: str = validated.context.source_path
        output_path: str = validated.context.output_path
        source_link: str = posixpath.relpath(
            source_path,
            str(PurePosixPath(output_path).parent),
        )
        source_sha256: str = hashlib.sha256(
            validated.source_bytes
        ).hexdigest()
        semantic_markdown = validated.context.link_roots.rewrite(
            markdown=document.to_md(),
            repository_root=self._repository_root,
            output_path=output_path,
        ).removesuffix("\n")
        title: str
        body: str
        title, separator, body = semantic_markdown.partition("\n\n")
        if not separator:
            body = ""
        lines: list[str] = [
            f"<!-- Generated from {source_path}. -->",
            "",
            title,
            "",
            "> **GENERATED MARKDOWN.**",
            f"> [`{source_path}`]({source_link}) is authoritative.",
            "> Render this file with "
            f"`{validated.context.render_command}`; "
            "do not edit it independently.",
            "",
            f"- Task document ID: `{document.document_id}`",
            f"- Document version: `{document.document_version}`",
            f"- Status: **{document.status}**",
            f"- Source SHA-256: `{source_sha256}`",
            "",
        ]
        if body:
            lines.append(body)
        return ("\n".join(lines).rstrip() + "\n").encode("utf-8")
