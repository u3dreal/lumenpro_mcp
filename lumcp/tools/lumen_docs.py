# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Read-only MCP resources exposing the bundled Lumen Pro manual.

Provides:
    lumen://manual          - the full manual (all chapters + glossary).
    lumen://manual/chapter-N - one chapter (1..16) by its chapter id.
    lumen://manual/<slug>   - one chapter by its filename slug.
    lumen://planning        - the lighting planning guide (lumen method workflow).
    lumen://glossary        - the Lumen concept glossary.

Chapters are located by scanning the bundled RST files and reading the
``.. _chN:`` target each file defines (see the wiki-to-RST converter).
"""

__all__ = (
    "register",
)

import os
import re

from lumcp.tools_helpers.rst_parse_docs import data_dir
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module

_CHAPTER_RE = re.compile(r"^\.\. _ch(\d+):\s*$")


def _lumen_dir() -> str:
    return os.path.join(data_dir(), "lumen")


def _chapter_files() -> list[tuple[int, str, str]]:
    """
    Return sorted ``(num, slug, path)`` for every ``chNN-*.rst`` file.
    """
    lumen_dir = _lumen_dir()
    chapters: list[tuple[int, str, str]] = []
    for fn in os.listdir(lumen_dir):
        if not (fn.startswith("ch") and fn.endswith(".rst")):
            continue
        path = os.path.join(lumen_dir, fn)
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                match = _CHAPTER_RE.match(line)
                if match:
                    num = int(match.group(1))
                    slug = fn[:-4]
                    chapters.append((num, slug, path))
                    break
    chapters.sort(key=lambda item: item[0])
    return chapters


def _read(path: str) -> str:
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def _resolve_chapter(name: str) -> str | None:
    """
    Resolve a chapter name (``7``, ``ch7``, ``chapter-7``, ``ch07-7-...``,
    or a slug) to a file path, or ``None``.
    """
    name = name.strip().lower()
    name = re.sub(r"^chapter[-_ ]", "", name)
    name = re.sub(r"^ch0*(\d+)$", r"\1", name)
    chapters = _chapter_files()
    if name.isdigit():
        target = int(name)
        for num, _slug, path in chapters:
            if num == target:
                return path
        return None
    for num, slug, path in chapters:
        if slug == name or slug.endswith("-" + name):
            return path
    return None


def _full_manual() -> str:
    parts: list[str] = []
    for _num, _slug, path in _chapter_files():
        parts.append(_read(path).rstrip())
        parts.append("")
    planning = os.path.join(_lumen_dir(), "lighting-planning.rst")
    if os.path.isfile(planning):
        parts.append(_read(planning).rstrip())
        parts.append("")
    glossary = os.path.join(_lumen_dir(), "lumen-glossary.rst")
    if os.path.isfile(glossary):
        parts.append(_read(glossary).rstrip())
    return "\n".join(parts)


def register(mcp: FastMCP) -> None:
    @mcp.resource("lumen://manual")
    def lumen_manual() -> str:
        """Concatenated Lumen Pro manual (all chapters + glossary)."""
        return _full_manual()

    @mcp.resource("lumen://manual/{chapter}")
    def lumen_chapter(chapter: str) -> str:
        """One Lumen Pro manual chapter (e.g. ``chapter-7`` -> analysis planes)."""
        path = _resolve_chapter(chapter)
        if path is None:
            return "No such Lumen manual chapter: {!r}. Available: {:s}".format(
                chapter,
                ", ".join("chapter-{:d}".format(num) for num, _s, _p in _chapter_files()),
            )
        return _read(path)

    @mcp.resource("lumen://planning")
    def lumen_planning() -> str:
        """The Lumen Pro lighting planning guide (plan-first lumen method workflow)."""
        path = os.path.join(_lumen_dir(), "lighting-planning.rst")
        return _read(path) if os.path.isfile(path) else "(no planning guide bundled)"

    @mcp.resource("lumen://glossary")
    def lumen_glossary() -> str:
        """The Lumen Pro concept glossary (keywords -> Lumen names)."""
        path = os.path.join(_lumen_dir(), "lumen-glossary.rst")
        return _read(path) if os.path.isfile(path) else "(no glossary bundled)"
