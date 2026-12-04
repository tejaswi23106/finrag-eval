"""Load documents and split them into chunks with one of three strategies."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    text: str


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    doc_id: str
    title: str
    text: str


def _title_of(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def load_documents(corpus_dir: str | Path) -> list[Document]:
    """Every .md / .txt file is one document; its file stem is the doc_id."""
    corpus_dir = Path(corpus_dir)
    docs = []
    for path in sorted(corpus_dir.glob("*")):
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8").strip()
        if text:
            docs.append(Document(path.stem, _title_of(text, path.stem), text))
    if not docs:
        raise FileNotFoundError(f"no .md/.txt documents in {corpus_dir}")
    return docs


def _fixed_windows(text: str, size: int, overlap: int) -> list[str]:
    """Character windows of ~`size`, cut at word boundaries, overlapping by ~`overlap`."""
    if overlap >= size:
        raise ValueError("overlap must be smaller than chunk_size")
    words = text.split()
    pieces, current, length = [], [], 0
    i = 0
    while i < len(words):
        word = words[i]
        if current and length + len(word) + 1 > size:
            pieces.append(" ".join(current))
            # step back to create overlap
            back, kept = 0, []
            for w in reversed(current):
                if back + len(w) + 1 > overlap:
                    break
                kept.insert(0, w)
                back += len(w) + 1
            current, length = kept, back
        current.append(word)
        length += len(word) + 1
        i += 1
    if current:
        pieces.append(" ".join(current))
    return pieces


def _split_sections(text: str) -> list[str]:
    """Split markdown on level-2/3 headings; the heading stays with its section."""
    parts = re.split(r"(?m)^(?=#{2,3} )", text)
    return [p.strip() for p in parts if p.strip()]


def _split_paragraphs(text: str, size: int) -> list[str]:
    """Merge consecutive paragraphs until a chunk would exceed `size` characters."""
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks, current = [], ""
    for p in paras:
        if current and len(current) + len(p) + 2 > size:
            chunks.append(current)
            current = p
        else:
            current = f"{current}\n\n{p}" if current else p
    if current:
        chunks.append(current)
    return chunks


def chunk_documents(docs: list[Document], strategy: str = "section",
                    chunk_size: int = 800, overlap: int = 100) -> list[Chunk]:
    """
    strategies
      fixed     - word-boundary character windows with overlap
      section   - one chunk per markdown section; long sections fall back to fixed windows
      paragraph - consecutive paragraphs merged up to chunk_size
    Every chunk is prefixed with its document title so it is self-describing.
    """
    chunks: list[Chunk] = []
    for doc in docs:
        if strategy == "fixed":
            pieces = _fixed_windows(doc.text, chunk_size, overlap)
        elif strategy == "section":
            pieces = []
            for section in _split_sections(doc.text):
                if len(section) > chunk_size * 1.5:
                    pieces.extend(_fixed_windows(section, chunk_size, overlap))
                else:
                    pieces.append(section)
        elif strategy == "paragraph":
            pieces = _split_paragraphs(doc.text, chunk_size)
        else:
            raise ValueError(f"unknown chunking strategy: {strategy}")
        # Drop heading-only pieces (e.g. a lone "# Title" line): they carry no content but
        # would still take a retrieval slot. The title is already prefixed to every chunk.
        if strategy != "fixed":  # fixed windows collapse newlines, so a line test does not apply
            pieces = [p for p in pieces
                      if any(line.strip() and not line.lstrip().startswith("#") for line in p.splitlines())]
        for i, piece in enumerate(pieces):
            body = piece if piece.startswith(f"# {doc.title}") else f"[{doc.title}]\n{piece}"
            chunks.append(Chunk(f"{doc.doc_id}::{i}", doc.doc_id, doc.title, body))
    return chunks
