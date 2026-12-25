from __future__ import annotations

def compare_traces(golden_tools: list[str], candidate_tools: list[str]) -> dict[str, object]:
    exact = golden_tools == candidate_tools
    shared = len(set(golden_tools) & set(candidate_tools))
    union = max(1, len(set(golden_tools) | set(candidate_tools)))
    return {
        "exact_match": exact,
        "jaccard_similarity": round(shared / union, 3),
        "missing_tools": [t for t in golden_tools if t not in candidate_tools],
        "unexpected_tools": [t for t in candidate_tools if t not in golden_tools],
    }
