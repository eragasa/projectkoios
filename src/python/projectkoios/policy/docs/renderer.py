"""Deterministic rendering of validated structured Policy documents."""

from __future__ import annotations

import hashlib
import posixpath
from pathlib import Path, PurePosixPath

from projectkoios.docs.configuration import DocumentRenderingContext
from projectkoios.policy.docs.collection import PolicyDocumentCollection
from projectkoios.policy.docs.validator import (
    PolicyDocumentValidator,
    ValidatedPolicyDocument,
)


class PolicyDocumentRenderer:
    """Render one configured Policy source through an existing validator.

    Parameters
    ----------
    repository_root
        Root directory containing the declared ``docs`` output tree.
    validator
        Existing validator owning source loading, schema validation, reference
        resolution, and semantic reconstruction.
    """

    __slots__ = ("_repository_root", "_validator")

    def __init__(
        self,
        *,
        repository_root: Path,
        validator: PolicyDocumentValidator,
    ) -> None:
        """Retain the repository boundary and configured validator.

        Parameters
        ----------
        repository_root
            Active checkout containing configured Policy outputs.
        validator
            Existing validator for one authoritative Policy source.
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
            The declared output path escapes the repository ``docs`` tree.
        """

        validated = self._validator.validate()
        output_path = self._repository_root / validated.context.output_path
        docs_root = (self._repository_root / "docs").resolve()
        if not output_path.resolve().is_relative_to(docs_root):
            raise ValueError("policy output_path must remain under docs")
        return output_path, self._render(validated=validated)

    def write(self) -> Path:
        """Write the validated Markdown and return its path.

        Returns
        -------
        Path
            Repository path written with deterministic Markdown bytes.
        """

        output_path, rendered = self.validated_rendering()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(rendered)
        return output_path

    def check(self) -> bool:
        """Return whether the declared Markdown output is current.

        Returns
        -------
        bool
            ``True`` only for a regular, non-symlinked, byte-current output.
        """

        output_path, rendered = self.validated_rendering()
        return (
            output_path.is_file()
            and not output_path.is_symlink()
            and output_path.read_bytes() == rendered
        )

    def _render(self, *, validated: ValidatedPolicyDocument) -> bytes:
        """Add exact-source provenance to semantic Policy Markdown.

        Parameters
        ----------
        validated
            Semantic leaf or collection document, exact bytes, and context.

        Returns
        -------
        bytes
            Deterministic UTF-8 Markdown ending in exactly one newline.
        """

        document = validated.document
        metadata: tuple[str, ...]
        if isinstance(document, PolicyDocumentCollection):
            metadata = (f"- Collection ID: `{document.collection_id}`",)
        else:
            metadata = (
                f"- Policy ID: `{document.policy_id}`",
                f"- Policy version: `{document.policy_version}`",
                f"- Status: **{document.status}**",
            )
        return self._render_document(
            semantic_markdown=document.to_md(),
            metadata=metadata,
            source_bytes=validated.source_bytes,
            context=validated.context,
        )

    def _render_document(
        self,
        *,
        semantic_markdown: str,
        metadata: tuple[str, ...],
        source_bytes: bytes,
        context: DocumentRenderingContext,
    ) -> bytes:
        """Combine semantic Markdown with configured generated-file metadata.

        Parameters
        ----------
        semantic_markdown
            Document-owned Markdown beginning with one level-one title.
        metadata
            Family-specific generated metadata lines.
        source_bytes
            Exact authoritative source bytes used for validation.
        context
            Configuration-derived source and output routing.

        Returns
        -------
        bytes
            Generated UTF-8 Markdown ending in exactly one newline.

        Raises
        ------
        ValueError
            Semantic Markdown does not contain a separated title block.
        """

        semantic_text = context.link_roots.rewrite(
            markdown=semantic_markdown,
            repository_root=self._repository_root,
            output_path=context.output_path,
        ).removesuffix("\n")
        title, separator, body = semantic_text.partition("\n\n")
        if not separator:
            raise ValueError("policy semantic Markdown requires a title body")
        source_link = posixpath.relpath(
            context.source_path,
            str(PurePosixPath(context.output_path).parent),
        )
        source_sha256 = hashlib.sha256(source_bytes).hexdigest()
        lines: list[str] = [
            f"<!-- Generated from {context.source_path}. -->",
            "",
            title,
            "",
            "> **GENERATED MARKDOWN.**",
            f"> [`{context.source_path}`]({source_link}) is authoritative.",
            f"> Render this file with `{context.render_command}`; "
            "do not edit it independently.",
            "",
            *metadata,
            f"- Source SHA-256: `{source_sha256}`",
            "",
            body,
        ]
        return ("\n".join(lines).rstrip() + "\n").encode("utf-8")
