"""Portable recursive semantic-section boundary."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from projectkoios.base import DataObjectModel
from projectkoios.docs.base.equation import BaseEquation
from projectkoios.docs.base.paragraph import BaseParagraph

if TYPE_CHECKING:
    from projectkoios.docs.latex.section import TexSection
    from projectkoios.docs.md.section import MarkdownSection


class BaseSection(DataObjectModel, ABC):
    """Define recursively nested semantic document blocks.

    Attributes
    ----------
    title
        Human-readable section title.
    content
        Ordered semantic blocks. A nested ``BaseSection`` is a subsection,
        ``BaseParagraph`` is prose with inline content, and ``BaseEquation`` is
        display mathematics.
    """

    __slots__ = ()

    title: str
    content: tuple[BaseSection | BaseParagraph | BaseEquation, ...]

    @abstractmethod
    def to_md(self, *, heading_level: int = 2) -> MarkdownSection:
        """Create a Markdown-specialized semantic section.

        Parameters
        ----------
        heading_level
            Positive Markdown heading level assigned to this section.

        Returns
        -------
        MarkdownSection
            Format specialization retaining the same semantic tree.
        """

    @abstractmethod
    def to_tex(self, *, section_level: int = 0) -> TexSection:
        """Create a LaTeX-specialized semantic section.

        Parameters
        ----------
        section_level
            Nonnegative zero-based LaTeX sectioning level.

        Returns
        -------
        TexSection
            Format specialization retaining the same semantic tree.
        """
