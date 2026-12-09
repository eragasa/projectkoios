"""Deterministic rendering of structured Architecture documents."""

from __future__ import annotations

import hashlib
import posixpath
from pathlib import Path, PurePosixPath

from projectkoios.architecture.docs.index import ArchitectureDocumentIndex
from projectkoios.architecture.docs.validator import (
    ArchitectureDocumentValidator,
    ValidatedArchitectureDocument,
)


class ArchitectureDocumentRenderer:
    """Render one Architecture source through an existing validator.

    Parameters
    ----------
    repository_root
        Root directory containing the declared Architecture output.
    validator
        Existing Architecture validator owning strict source validation.
    """

    __slots__ = ("_repository_root", "_validator")

    def __init__(
        self,
        *,
        repository_root: Path,
        validator: ArchitectureDocumentValidator,
    ) -> None:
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
            The declared output escapes ``docs/architecture``.
        """

        validated: ValidatedArchitectureDocument = self._validator.validate()
        output_path: Path = (
            self._repository_root / validated.context.output_path
        )
        architecture_root: Path = (
            self._repository_root / "docs/architecture"
        ).resolve()
        if not output_path.resolve().is_relative_to(architecture_root):
            raise ValueError(
                "architecture output_path must remain under docs/architecture"
            )
        rendered: bytes = self._render(validated=validated)
        return output_path, rendered

    def write(self) -> Path:
        """Write the validated Markdown and return its path.

        Returns
        -------
        Path
            Repository path written with deterministic Markdown bytes.
        """

        output_path: Path
        rendered: bytes
        output_path, rendered = self.validated_rendering()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(rendered)
        return output_path

    def check(self) -> bool:
        """Return whether the declared Architecture Markdown is current.

        Returns
        -------
        bool
            ``True`` only for a regular, non-symlinked, byte-current output.
        """

        output_path: Path
        rendered: bytes
        output_path, rendered = self.validated_rendering()
        return (
            output_path.is_file()
            and not output_path.is_symlink()
            and output_path.read_bytes() == rendered
        )

    def _render(
        self,
        *,
        validated: ValidatedArchitectureDocument,
    ) -> bytes:
        """Add generated-file provenance to semantic document Markdown.

        Parameters
        ----------
        validated
            Semantic document, exact source bytes, and rendering context.

        Returns
        -------
        bytes
            Deterministic UTF-8 Markdown ending in one newline.
        """

        document: ArchitectureDocumentIndex = validated.document
        source_path: str = validated.context.source_path
        output_path: str = validated.context.output_path
        render_command: str = validated.context.render_command
        source_link: str = posixpath.relpath(
            source_path,
            str(PurePosixPath(output_path).parent),
        )
        source_sha256: str = hashlib.sha256(validated.source_bytes).hexdigest()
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
            f"> Render this file with `{render_command}`; "
            "do not edit it independently.",
            "",
            f"- Architecture ID: `{document.architecture_id}`",
            f"- Architecture version: `{document.architecture_version}`",
            f"- Status: **{document.status}**",
            f"- Source SHA-256: `{source_sha256}`",
            "",
        ]
        if body:
            lines.append(body)
        return ("\n".join(lines).rstrip() + "\n").encode("utf-8")
