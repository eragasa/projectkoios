"""Artifact-owned contracts for the public Project Koios catalog.

These routine software-verification tests establish the catalog's bounded
shape, ownership wording, review metadata, and public-safe links. They do not
establish publication approval, scientific validity, repository conformance,
or the correctness of externally owned capabilities.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast
from urllib.parse import urlsplit


class TestPublicProjectCatalog:
    """Own structural and public-safety evidence for the project catalog."""

    def _reject_duplicate_fields(
        self,
        pairs: list[tuple[str, object]],
    ) -> dict[str, object]:
        """Build one mapping while rejecting duplicate JSON members.

        Parameters
        ----------
        pairs
            Ordered name-value pairs supplied by the standard JSON decoder.

        Returns
        -------
        dict[str, object]
            Mapping containing each unique member exactly once.

        Raises
        ------
        ValueError
            Raised when the source contains a duplicate member name.

        Notes
        -----
        This helper establishes duplicate-member rejection only. It does not
        validate the remaining catalog structure or semantics.
        """

        result: dict[str, object] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON field: {key}")
            result[key] = value
        return result

    def _catalog(self, *, repository_root: Path) -> dict[str, object]:
        """Load the authoritative public project catalog from the checkout.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.

        Returns
        -------
        dict[str, object]
            Decoded catalog mapping used by this artifact-owned test class.

        Raises
        ------
        json.JSONDecodeError
            Raised when the maintained catalog is not valid JSON.
        ValueError
            Raised when the maintained catalog repeats a member name.

        Notes
        -----
        Loading proves only syntactic JSON readability and duplicate-member
        rejection. Individual tests own the semantic assertions.
        """

        return cast(
            dict[str, object],
            json.loads(
                (
                    repository_root / "public/project-catalog.json"
                ).read_bytes(),
                object_pairs_hook=self._reject_duplicate_fields,
            ),
        )

    def test__root__has_bounded_shape_and_unique_identity(
        self,
        repository_root: Path,
    ) -> None:
        """Require the public catalog root and project identity to be bounded.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.

        Notes
        -----
        Exact key and identity comparisons are independent structural oracles.
        Passing does not establish the truth of editorial project claims.
        """

        catalog: dict[str, object] = self._catalog(
            repository_root=repository_root
        )

        assert set(catalog) == {"schema_version", "projects"}
        assert catalog["schema_version"] == "1"
        projects = cast(list[dict[str, object]], catalog["projects"])
        identifiers = [cast(str, project["id"]) for project in projects]
        slugs = [cast(str, project["slug"]) for project in projects]
        assert identifiers == ["projectkoios"]
        assert len(identifiers) == len(set(identifiers))
        assert len(slugs) == len(set(slugs))

    def test__project_record__separates_owner_claims_and_limits(
        self,
        repository_root: Path,
    ) -> None:
        """Keep product claims bounded by source-repository ownership.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.

        Notes
        -----
        Exact metadata and prohibited-text checks establish the reviewed
        editorial boundary. They do not validate owner repositories, CI runs,
        releases, or scientific conclusions.
        """

        project = cast(
            list[dict[str, object]],
            self._catalog(repository_root=repository_root)["projects"],
        )[0]

        assert set(project) == {
            "id",
            "slug",
            "name",
            "tagline",
            "summary",
            "status",
            "review",
            "source_revisions",
            "evidence",
            "topics",
            "purposes",
            "principles",
            "capabilities",
            "limitations",
            "links",
        }
        assert project["status"] == "active-development"
        review = cast(dict[str, object], project["review"])
        assert review == {
            "record_version": "1.0.1",
            "reviewed_on": "2026-11-29",
            "review_url": "https://github.com/eragasa/projectkoios/pull/15",
        }
        assert len(cast(list[object], project["source_revisions"])) == 3
        evidence = cast(list[dict[str, object]], project["evidence"])
        assert len(evidence) == 3
        assert evidence[0] == {
            "label": "Public overview review",
            "url": "https://github.com/eragasa/projectkoios/pull/15",
        }
        principles = cast(list[str], project["principles"])
        assert (
            "Source repository owners define source units and contracts"
            in principles
        )
        capabilities = cast(list[dict[str, object]], project["capabilities"])
        assert {capability["status"] for capability in capabilities} == {
            "available",
            "in-development",
        }
        capability_text: str = json.dumps(
            capabilities,
            ensure_ascii=False,
        )
        assert "Protected API and web verification" not in capability_text
        assert "GitHubTask CI" not in capability_text
        limitations = cast(list[str], project["limitations"])
        assert any("scientific validation" in item for item in limitations)
        assert any(
            "remote-user authentication" in item for item in limitations
        )

    def test__public_content__contains_only_safe_links_and_text(
        self,
        repository_root: Path,
    ) -> None:
        """Reject machine-local text and unsafe public link components.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.

        Notes
        -----
        Exact string and URL-component checks cover the maintained catalog.
        Passing does not establish that every linked external resource remains
        available or that its claims are independently valid.
        """

        document: dict[str, object] = self._catalog(
            repository_root=repository_root
        )
        serialized: str = json.dumps(document, ensure_ascii=False)

        assert "/Users/" not in serialized
        assert "~/" not in serialized
        assert not any(ord(character) < 32 for character in serialized)

        projects = cast(list[dict[str, object]], document["projects"])
        for project in projects:
            links = cast(list[dict[str, str]], project["links"])
            for link in links:
                parsed = urlsplit(link["url"])
                assert parsed.scheme == "https"
                assert parsed.hostname == "github.com"
                assert parsed.username is None
                assert parsed.password is None
                assert parsed.port is None
                assert parsed.query == ""
                assert parsed.fragment == ""
