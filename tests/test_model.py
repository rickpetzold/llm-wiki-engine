from rickwiki.model import Chunk, Filters, Note


def test_types_construct():
    note = Note(path="a.md", meta={"type": "decision"}, body="# A\ntext")
    chunk = Chunk(path=note.path, heading="A", text="text")
    assert chunk.embedding is None
    assert Filters().statuses is None
