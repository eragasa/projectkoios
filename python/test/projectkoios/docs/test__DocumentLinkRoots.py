"""Verify named links in document-family Markdown.

Tests use synthetic checkout paths and literal expected destinations. They do
not establish the correctness of Markdown anchors or external URLs.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from projectkoios.architecture.docs.renderer import ArchitectureDocumentRenderer
from projectkoios.architecture.docs.validator import (
    ArchitectureDocumentValidator,
)
from projectkoios.docs.configuration import (
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)
from projectkoios.docs.link_roots import DocumentLinkRoots
from projectkoios.docs.validator import JsonDocumentValidator


class TestDocumentLinkRoots:
    """Check explicit link destinations, containment, and rendered bytes."""

    def test__rewrite__preserves_literals_and_ordinary_links(
        self, *, tmp_path: Path
    ) -> None:
        """Replace only the named destination in the selected rendering.

        Parameters
        ----------
        tmp_path
            A private fixture checkout for an extraction source file.
        """
        source = tmp_path / "packages/ingestion/src/pdf/artifacts.py"
        source.parent.mkdir(parents=True)
        source.touch()
        links = DocumentLinkRoots(
            roots=(("ingestion-src", "packages/ingestion/src"),)
        )
        literal = (
            "`[literal](repo:unknown/a)`\n<!-- [literal](repo:unknown/b) -->\n"
        )
        fenced = "```text\n[literal](repo:unknown/c)\n```\n"
        normal = "[local](a.md) and [external](https://example.org).\n"
        authored = (
            "[Source](repo:ingestion-src/pdf/artifacts.py#extract)\n"
            f"{literal}{fenced}{normal}"
        )
        assert links.rewrite(
            markdown=authored,
            repository_root=tmp_path,
            output_path="docs/architecture/pdf/index.md",
        ) == (
            "[Source](../../../packages/ingestion/src/pdf/artifacts.py#extract)\n"
            f"{literal}{fenced}{normal}"
        )

    @pytest.mark.parametrize(
        ("target", "message"),
        (
            pytest.param(
                "repo:absent/a.py",
                "unknown document link root",
                id="unknown-root",
            ),
            pytest.param(
                "repo:source/missing.py", "does not exist", id="missing-file"
            ),
            pytest.param(
                "repo:source/../a.py",
                "canonical relative path",
                id="parent-escape",
            ),
            pytest.param(
                "repo:source//a.py",
                "canonical relative path",
                id="absolute-file",
            ),
            pytest.param(
                "repo:source/%2E%2E/a.py",
                "canonical relative path",
                id="encoded-parent",
            ),
            pytest.param(
                "repo:source/a.py#",
                "invalid document link target",
                id="empty-fragment",
            ),
        ),
    )
    def test__destination__rejects_invalid_targets(
        self, *, tmp_path: Path, target: str, message: str
    ) -> None:
        """Reject unknown, missing, malformed, or escaping destinations.

        Parameters
        ----------
        tmp_path
            Checkout containing the configured root.
        target
            One invalid named link destination.
        message
            Expected explanation of the failure.
        """
        (tmp_path / "source").mkdir()
        links = DocumentLinkRoots(roots=(("source", "source"),))
        with pytest.raises(ValueError, match=message):
            links.destination(
                target=target,
                repository_root=tmp_path,
                output_path="docs/architecture/index.md",
            )

    def test__destination__keeps_a_contained_symlink_name(
        self, *, tmp_path: Path
    ) -> None:
        """Preserve the authored name after checking a symlink's destination.

        Parameters
        ----------
        tmp_path
            Checkout containing an alias for a filename with spaces.
        """
        root = tmp_path / "source"
        root.mkdir()
        target = root / "file with spaces.py"
        target.touch()
        (root / "alias.py").symlink_to(target)
        links = DocumentLinkRoots(roots=(("source", "source"),))

        assert (
            links.destination(
                target="repo:source/alias.py",
                repository_root=tmp_path,
                output_path="docs/index.md",
            )
            == "../source/alias.py"
        )

    def test__rewrite__does_not_treat_a_code_span_as_a_fence(
        self, *, tmp_path: Path
    ) -> None:
        """Resolve a named link following an inline triple-backtick span.

        Parameters
        ----------
        tmp_path
            Checkout containing one named target file.
        """
        root = tmp_path / "source"
        root.mkdir()
        (root / "doc.md").touch()
        links = DocumentLinkRoots(roots=(("source", "source"),))

        assert (
            links.rewrite(
                markdown="```literal```\n\n[Source](repo:source/doc.md)\n",
                repository_root=tmp_path,
                output_path="docs/index.md",
            )
            == "```literal```\n\n[Source](../source/doc.md)\n"
        )

    def test__rewrite__preserves_fence_and_comment_contents(
        self, *, tmp_path: Path
    ) -> None:
        """Leave code in a quoted fence and fence-like comments untouched.

        Parameters
        ----------
        tmp_path
            Checkout containing a file linked immediately after the example.
        """
        root = tmp_path / "source"
        root.mkdir()
        (root / "doc.md").touch()
        links = DocumentLinkRoots(roots=(("source", "source"),))
        literal = (
            "> ~~~\n> [Example](repo:absent/x)\n> ~~~~\n\n"
            "~~~\n> ~~~\n[Example](repo:absent/y)\n~~~\n\n"
            "<!--\n```\n[Example](repo:absent/z)\n-->\n\n"
        )

        assert (
            links.rewrite(
                markdown=literal + "[Source](repo:source/doc.md)\n",
                repository_root=tmp_path,
                output_path="docs/index.md",
            )
            == literal + "[Source](../source/doc.md)\n"
        )

    def test__destination__rejects_symlink_outside_named_root(
        self, *, tmp_path: Path
    ) -> None:
        """Reject a file alias into a sibling directory of the same checkout.

        Parameters
        ----------
        tmp_path
            Checkout with a file outside the configured root.
        """
        (tmp_path / "source").mkdir()
        sibling = tmp_path / "other.py"
        sibling.touch()
        (tmp_path / "source" / "link.py").symlink_to(sibling)
        links = DocumentLinkRoots(roots=(("source", "source"),))
        with pytest.raises(ValueError, match="escapes its configured root"):
            links.destination(
                target="repo:source/link.py",
                repository_root=tmp_path,
                output_path="docs/architecture/index.md",
            )

    def test__architecture_renderer__uses_validated_named_roots(
        self, *, tmp_path: Path, repository_root: Path
    ) -> None:
        """Exercise the configuration schema and Architecture renderer together.

        Parameters
        ----------
        tmp_path
            Checkout for a synthetic document and its referenced file.
        repository_root
            Checkout containing the shared configuration and family schemas.
        """
        family_schema_path = "specs/json/architecture/schema/v0/schema.json"
        architecture_id = "projectkoios.architecture.sample-reader"
        configuration = {
            "$schema": "https://projectkoios.com/specs/json/document-families/schema/v0/schema.json",
            "schema_version": 1,
            "families": [
                {
                    "name": "Architecture",
                    "document_type": "architecture",
                    "source_root": "specs/json/architecture",
                    "output_root": "docs/architecture",
                    "schema_path": family_schema_path,
                }
            ],
            "link_roots": {"source": "python/src"},
        }
        config_path = tmp_path / "configuration.json"
        config_path.write_text(json.dumps(configuration), encoding="utf-8")
        checked = JsonDocumentValidator(
            schema_path=repository_root
            / ("specs/json/document-families/schema/v0/schema.json"),
            source_path=config_path,
        ).validate()
        family = DocumentFamilyConfiguration.from_mapping(
            values=checked.values
        ).require(name=DocumentFamilyName.ARCHITECTURE)
        schema = tmp_path / str(family.schema_path)
        schema.parent.mkdir(parents=True)
        schema.write_bytes(
            (repository_root / str(family.schema_path)).read_bytes()
        )
        target = tmp_path / "python/src/review.py"
        target.parent.mkdir(parents=True)
        target.touch()
        source = tmp_path / "specs/json/architecture/reader/index.json"
        source.parent.mkdir()
        source.write_text(
            json.dumps(
                {
                    "$schema": "https://projectkoios.com/specs/json/architecture/schema/v0/schema.json",
                    "schema_version": 1,
                    "architecture_id": architecture_id,
                    "architecture_version": "0.1.0",
                    "status": "Draft",
                    "title": "Sample Reader",
                    "sections": [
                        {
                            "title": "Source",
                            "blocks": [
                                {
                                    "type": "paragraph",
                                    "text": "[Reader](repo:source/review.py)",
                                }
                            ],
                            "sections": [],
                        }
                    ],
                }
            ),
            encoding="utf-8",
        )
        renderer = ArchitectureDocumentRenderer(
            repository_root=tmp_path,
            validator=ArchitectureDocumentValidator(
                repository_root=tmp_path,
                family=family,
                source_path=source,
            ),
        )
        output, markdown = renderer.validated_rendering()
        assert output == tmp_path / "docs/architecture/reader/index.md"
        assert b"[Reader](../../../python/src/review.py)\n" in markdown
        assert b"repo:source" not in markdown
