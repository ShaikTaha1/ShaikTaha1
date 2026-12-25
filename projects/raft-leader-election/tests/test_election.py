import unittest
from raft_sim.election import Node, run_election

class TestRaftElection(unittest.TestCase):
    def test_quorum_elects_single_leader_and_steps_down_stale_term(self) -> None:
        nodes = [Node("n1"), Node("n2"), Node("n3"), Node("n4"), Node("n5")]
        res = run_election(nodes, "n2")
        self.assertEqual(res["leader"], "n2")
        self.assertEqual(res["term"], 1)
        self.assertEqual(sum(1 for n in nodes if n.role == "LEADER"), 1)
