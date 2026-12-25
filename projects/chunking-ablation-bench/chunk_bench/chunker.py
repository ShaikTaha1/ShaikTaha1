from __future__ import annotations

def sliding_chunks(text: str, chunk_words: int = 40, overlap_words: int = 10) -> list[str]:
    if chunk_words <= 0 or overlap_words < 0 or overlap_words >= chunk_words:
        raise ValueError("Invalid chunk/overlap sizes")
    words = text.split()
    step = chunk_words - overlap_words
    chunks: list[str] = []
    for start in range(0, len(words), step):
        part = words[start : start + chunk_words]
        if part:
            chunks.append(" ".join(part))
        if start + chunk_words >= len(words):
            break
    return chunks

def measure_duplication_ratio(text: str, chunks: list[str]) -> float:
    orig = max(1, len(text.split()))
    total = sum(len(c.split()) for c in chunks)
    return round(total / orig, 3)
