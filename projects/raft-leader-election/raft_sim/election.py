from __future__ import annotations
from dataclasses import dataclass, field

@dataclass
class Node:
    node_id: str
    term: int = 0
    role: str = "FOLLOWER"
    voted_for: str | None = None
    votes: set[str] = field(default_factory=set)

def run_election(nodes: list[Node], candidate_id: str) -> dict[str, object]:
    cand = next(n for n in nodes if n.node_id == candidate_id)
    cand.term += 1
    cand.role = "CANDIDATE"
    cand.voted_for = candidate_id
    cand.votes = {candidate_id}
    for peer in nodes:
        if peer.node_id == candidate_id:
            continue
        if peer.term < cand.term:
            peer.term = cand.term
            peer.role = "FOLLOWER"
            peer.voted_for = candidate_id
            cand.votes.add(peer.node_id)
    quorum = (len(nodes) // 2) + 1
    if len(cand.votes) >= quorum:
        cand.role = "LEADER"
    return {"leader": cand.node_id if cand.role == "LEADER" else None, "term": cand.term, "votes": len(cand.votes), "quorum": quorum}
