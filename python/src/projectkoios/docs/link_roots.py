"""Resolve named Markdown link targets against a configured checkout."""

from __future__ import annotations

import posixpath
import re
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from projectkoios.docs.validator import JsonObject

_NAME = re.compile(r"[a-z][a-z0-9-]{0,63}")
_SEGMENT = re.compile(r"[A-Za-z0-9._-]+")
_ANCHOR = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._~-]*")
_QUOTE_PREFIX = re.compile(r"(?: {0,3}>[ \t]?)*")
_FENCE = re.compile(r" {0,3}(`{3,}|~{3,})([^\r\n]*)")
_COMMENT_START = re.compile(r" {0,3}<!--")
_TOKEN = re.compile(
    r"(?P<comment><!--[\s\S]*?(?:-->|\Z))"
    r"|(?P<ticks>(?<![\\`])`+)"
    r"|(?<![\\!])(?P<open>\[[^\[\]\r\n]*\]\()(?P<target>repo:[^()\r\n]*)\)"
)


@dataclass(frozen=True, slots=True, kw_only=True)
class DocumentLinkRoots:
    """Map link names to directories within a repository.

    Parameters
    ----------
    roots
        Immutable pairs of root name and canonical repository-relative path.
    """

    roots: tuple[tuple[str, str], ...] = ()

    def __post_init__(self) -> None:
        names: set[str] = set()
        if len(self.roots) > 64:
            raise ValueError("at most 64 document link roots are allowed")
        for name, path in self.roots:
            if not _NAME.fullmatch(name) or name in names:
                raise ValueError("document link root names must be unique")
            names.add(name)
            self._relative_path(value=path)

    @classmethod
    def from_mapping(cls, *, values: JsonObject) -> DocumentLinkRoots:
        """Read named directory paths from configuration.

        Parameters
        ----------
        values
            Mapping from root names to repository-relative directory strings.

        Returns
        -------
        DocumentLinkRoots
            Validated roots sorted by name.

        Raises
        ------
        ValueError
            A root name or path is invalid.
        """
        pairs: list[tuple[str, str]] = []
        for name, value in values.items():
            if type(value) is not str:
                raise ValueError("document link root path must be a string")
            pairs.append((name, value))
        return cls(roots=tuple(sorted(pairs)))

    def destination(
        self,
        *,
        target: str,
        repository_root: Path,
        output_path: str,
    ) -> str:
        """Resolve a named link and return its portable Markdown destination.

        Parameters
        ----------
        target
            A ``repo:name/path`` target with an optional fragment.
        repository_root
            Checkout that contains the configured roots.
        output_path
            Repository-relative path of the generated Markdown.

        Returns
        -------
        str
            File path relative to the Markdown's parent and optional fragment.

        Raises
        ------
        ValueError
            The target is invalid, missing, or outside the named root.
        """
        if not target.startswith("repo:"):
            raise ValueError("expected a repo: document link")
        name, slash, rest = target[5:].partition("/")
        path, separator, anchor = rest.partition("#")
        if not slash or (separator and not _ANCHOR.fullmatch(anchor)):
            raise ValueError("invalid document link target")
        root = dict(self.roots).get(name)
        if root is None:
            raise ValueError(f"unknown document link root: {name!r}")
        relative = self._relative_path(value=path)
        output = self._relative_path(value=output_path)
        checkout = repository_root.resolve()
        named_root = (checkout / root).resolve()
        file = (named_root / relative).resolve()
        if not named_root.is_relative_to(checkout) or not file.is_relative_to(
            named_root
        ):
            raise ValueError("document link escapes its configured root")
        if not named_root.is_dir() or not file.is_file():
            raise ValueError(f"document link target does not exist: {target!r}")
        relative_file = posixpath.relpath(
            (PurePosixPath(root) / relative).as_posix(),
            start=output.parent.as_posix(),
        )
        return f"{relative_file}{separator}{anchor}"

    def rewrite(
        self,
        *,
        markdown: str,
        repository_root: Path,
        output_path: str,
    ) -> str:
        """Rewrite one-line ``repo:`` links in rendered family Markdown.

        Parameters
        ----------
        markdown
            The semantic Markdown before the generated header is appended.
        repository_root
            Checkout containing link targets.
        output_path
            Repository-relative path of the generated Markdown.

        Returns
        -------
        str
            Markdown with named destinations replaced. Fenced blocks, inline
            code, and HTML comments are left intact.
        """
        if "repo:" not in markdown:
            return markdown
        prose: list[str] = []
        parts: list[str] = []
        fence = ""
        fence_quote_depth = 0
        comment_block = False
        for line in markdown.splitlines(keepends=True):
            quote = _QUOTE_PREFIX.match(line)
            assert quote is not None
            quote_depth = quote[0].count(">")
            marker = _FENCE.match(line, pos=quote.end())
            if fence and quote_depth < fence_quote_depth:
                fence = ""
            if fence:
                parts.append(line)
                if (
                    marker is not None
                    and quote_depth == fence_quote_depth
                    and marker[1].startswith(fence)
                    and not marker[2].strip()
                ):
                    fence = ""
            elif comment_block or _COMMENT_START.match(line, pos=quote.end()):
                prose.append(line)
                comment_block = "-->" not in line
            elif marker is not None and not (
                marker[1].startswith("`") and "`" in marker[2]
            ):
                parts.append(
                    self._rewrite_prose(
                        prose="".join(prose),
                        repository_root=repository_root,
                        output_path=output_path,
                    )
                )
                prose.clear()
                parts.append(line)
                fence = marker[1]
                fence_quote_depth = quote_depth
            else:
                prose.append(line)
        parts.append(
            self._rewrite_prose(
                prose="".join(prose),
                repository_root=repository_root,
                output_path=output_path,
            )
        )
        return "".join(parts)

    def _rewrite_prose(
        self, *, prose: str, repository_root: Path, output_path: str
    ) -> str:
        """Keep literal spans and replace only the supported inline links.

        Parameters
        ----------
        prose
            Consecutive non-fenced Markdown lines.
        repository_root
            Checkout containing link targets.
        output_path
            Repository-relative path of the generated Markdown.

        Returns
        -------
        str
            Original prose with named link destinations resolved.
        """
        pieces: list[str] = []
        start = end = 0
        for match in _TOKEN.finditer(prose):
            if match.start() < end:
                continue
            ticks = match["ticks"]
            if ticks is not None:
                close = re.compile(rf"(?<!`){ticks}(?!`)").search(
                    prose, match.end()
                )
                if close is not None:
                    end = close.end()
            elif match["open"] is not None:
                pieces.append(prose[start : match.start()])
                href = self.destination(
                    target=match["target"],
                    repository_root=repository_root,
                    output_path=output_path,
                )
                pieces.append(f"{match['open']}{href})")
                start = match.end()
        pieces.append(prose[start:])
        return "".join(pieces)

    @staticmethod
    def _relative_path(*, value: str) -> PurePosixPath:
        """Return a relative path without empty, dot, or parent segments.

        Parameters
        ----------
        value
            Slash-separated repository or named-root-relative path.

        Returns
        -------
        PurePosixPath
            Checked canonical path.

        Raises
        ------
        ValueError
            A path segment is empty, special, or not portable.
        """
        if any(
            part in {".", ".."} or not _SEGMENT.fullmatch(part)
            for part in value.split("/")
        ):
            raise ValueError("document link needs a canonical relative path")
        return PurePosixPath(value)
