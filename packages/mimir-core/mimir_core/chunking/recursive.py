class RecursiveTextChunker:
    def __init__(self, chunk_size: int = 800, chunk_overlap: int = 120):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk(self, text: str):
        tokens = text.split()
        chunks, i = [], 0
        while i < len(tokens):
            j = min(i + self.chunk_size, len(tokens))
            chunks.append(" ".join(tokens[i:j]))
            if j == len(tokens):
                break
            i = max(0, j - self.chunk_overlap)
        return chunks
