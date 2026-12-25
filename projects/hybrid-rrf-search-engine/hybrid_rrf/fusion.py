from __future__ import annotations

def reciprocal_rank_fusion(rankings: list[list[str]], k: int = 60, top_n: int = 5) -> list[dict[str, float | str]]:
    scores: dict[str, float] = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + (1.0 / (k + rank))
    ordered = sorted(scores.items(), key=lambda item: (-item[1], item[0]))[:top_n]
    return [{"doc_id": doc_id, "rrf_score": round(score, 6)} for doc_id, score in ordered]
