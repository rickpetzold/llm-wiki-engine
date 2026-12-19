"""Core data types and the two pluggable interfaces.

Everything above these interfaces (chunking, rank fusion, policies, answering, eval)
exists once. Only Source and IndexStore have more than one implementation:

    Source:     FolderSource (local)  | BucketSource (Cloud Storage, later)
    IndexStore: SqliteStore (local)   | PostgresStore (Cloud SQL, later)

Keep these interfaces small. Add a method only when a caller needs it.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Any, Iterator, Protocol


@dataclass
class Note:
    path: str                                   # relative to the vault, e.g. "Ideas/foo.md"
    meta: dict[str, Any]                        # parsed frontmatter, see docs/schema.md
    body: str
    links: list[str] = field(default_factory=list)


@dataclass
class Chunk:
    path: str                                   # note it belongs to
    heading: str
    text: str
    embedding: list[float] | None = None
    embedding_model: str | None = None          # stored with every vector (decision 0006)


@dataclass
class Hit:
    path: str
    heading: str
    rank: int                                   # position in its result list; fusion uses only this


@dataclass
class Filters:
    """Hard filters applied inside the store, before ranking."""
    types: list[str] | None = None              # normative, decision, descriptive, event, external
    statuses: list[str] | None = None           # draft, active, archived
    scope: str | None = None
    updated_after: date | None = None


class Source(Protocol):
    """Where notes are read from."""

    def list_paths(self) -> Iterator[str]: ...
    def read(self, path: str) -> str: ...
    def fingerprint(self, path: str) -> str: ...   # changes when the file changes


class IndexStore(Protocol):
    """Where chunks, vectors and frontmatter columns live."""

    def upsert_note(self, note: Note, chunks: list[Chunk]) -> None: ...
    def delete_note(self, path: str) -> None: ...
    def keyword_search(self, query: str, filters: Filters, limit: int) -> list[Hit]: ...
    def vector_search(self, embedding: list[float], filters: Filters, limit: int) -> list[Hit]: ...
    def note_meta(self, path: str) -> dict[str, Any]: ...
