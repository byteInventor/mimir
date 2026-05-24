from mimir_core.chunking.recursive import RecursiveTextChunker

def test_chunker():
    t = ' '.join(['x']*2000)
    chunks = RecursiveTextChunker(100,10).chunk(t)
    assert len(chunks) > 1
