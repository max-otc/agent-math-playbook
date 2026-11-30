import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import mathq


class MathQueueTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)
        self.queue = self.root / "queue"
        lanes = {
            "worker": dict(role="worker", methods=["*"]),
            "other": dict(role="worker", methods=["*"]),
            "checker": dict(role="checker", methods=[]),
            "referee": dict(role="referee", methods=[]),
        }
        mathq.initialize(self.queue, "Fake statement", lanes)
        self.evidence = self.root / "evidence.md"
        self.evidence.write_text("Research evidence for the claimed node.")
        self.check = self.root / "check.md"
        self.check.write_text("Independent re-derivation.")
        self.now = 1_800_000_000
        self.target = self.root / "TARGET.md"
        self.target.write_text("Verified target statement.")
        self.runq("target", "--lane", "referee", "--evidence", str(self.target))

    def runq(self, *args, now=None):
        parsed = mathq.parser().parse_args(["--queue", str(self.queue), *args])
        return mathq.execute(parsed, now=self.now if now is None else now)

    def add(self, name, *flags, parent="YES", methods="search", value="90"):
        return self.runq("add", "--lane", "referee", "--node", name, "--parent", parent,
                         "--methods", methods, "--value", value, *flags)

    def claim(self, node, method, lane="worker"):
        return self.runq("next", "--claim", "--lane", lane, "--node", node, "--method", method)["claim"]

    def report(self, claim, verdict, *flags, evidence=None):
        path = self.evidence if evidence is None else evidence
        return self.runq("report", "--claim", claim, "--verdict", verdict, "--evidence", str(path), *flags)

    def proof(self, node, method, verdict, *flags):
        claim = self.claim(node, method)
        task = self.report(claim, verdict, *flags)["check"]
        check = self.claim(node, task, "checker")
        return self.report(check, "PASS", evidence=self.check)

    def test_workers_wait_for_a_verified_target(self):
        self.queue = self.root / "unverified"
        mathq.initialize(self.queue, "New target", {
            "worker": dict(role="worker", methods=["*"]),
            "referee": dict(role="referee", methods=[]),
        })
        result = self.runq("next", "--claim", "--lane", "worker")
        self.assertEqual(result["action"], "WAIT")
        self.runq("target", "--lane", "referee", "--evidence", str(self.target))
        self.assertTrue(self.runq("next", "--claim", "--lane", "worker")["statement"])

    def test_duplicate_claim_has_one_winner(self):
        self.add("A")
        argv = [sys.executable, "-I", str(BASE / "mathq.py"), "--queue", str(self.queue),
                "next", "--claim", "--node", "A", "--method", "search", "--lane"]
        left = subprocess.Popen([*argv, "worker"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        right = subprocess.Popen([*argv, "other"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        left.communicate(timeout=10)
        right.communicate(timeout=10)
        self.assertEqual(sorted([left.returncode, right.returncode]), [0, 1])
        self.assertEqual(len(list((self.queue / "claims").iterdir())), 1)

    def test_proving_requires_finished_falsify(self):
        self.add("A", methods="prove")
        with self.assertRaisesRegex(mathq.Refusal, "falsify"):
            self.claim("A", "prove")
        self.report(self.claim("A", "falsify"), "ALIVE")
        self.assertTrue(self.claim("A", "prove"))

    def test_x_cancels_subtree_and_claims_rebalance(self):
        self.add("A")
        self.add("child", parent="A")
        self.add("outside", parent="NO", value="95")
        token = self.claim("child", "search", "other")
        self.proof("A", "search", "DEAD")
        self.assertEqual(self.runq("beat", "--claim", token)["action"], "CANCEL")
        replacement = self.runq("next", "--claim", "--lane", "other")
        self.assertEqual(replacement["node"], "outside")

    def test_expiry_fences_the_stale_token(self):
        self.add("A")
        stale = self.claim("A", "search")
        later = self.now + mathq.DEADLINE
        self.runq("tick", now=later)
        self.assertEqual(self.runq("beat", "--claim", stale, now=later)["action"], "CANCEL")
        fresh = self.runq("next", "--claim", "--lane", "other", "--node", "A", "--method", "search", now=later)
        self.assertNotEqual(stale, fresh["claim"])
        self.assertTrue(any("released A search" in event for event in self.runq("status")["recent"]))

    def test_suspect_after_two_rounds_and_pivot_after_three(self):
        self.add("A")
        for sequence in (1, 2):
            self.assertEqual(self.runq("round", "--lane", "referee", "--id", f"r{sequence}")["action"], "ROUND")
        with self.assertRaisesRegex(mathq.Refusal, "already recorded"):
            self.runq("round", "--lane", "referee", "--id", "r2")
        self.assertIn("A", self.runq("status")["stuck"])
        self.assertTrue(self.claim("A", "re-split"))
        self.assertEqual(self.runq("round", "--lane", "referee", "--id", "r3")["action"], "PIVOT")

    def test_dead_waits_for_independent_check(self):
        self.add("A")
        token = self.claim("A", "search")
        result = self.report(token, "DEAD")
        self.assertEqual(result["action"], "PENDING")
        self.assertEqual(self.runq("status")["nodes"]["A"]["grade"], "U")
        with self.assertRaises(mathq.Refusal):
            self.claim("A", result["check"])
        with self.assertRaises(mathq.Refusal):
            self.claim("A", "search", "other")
        check = self.claim("A", result["check"], "checker")
        with self.assertRaisesRegex(mathq.Refusal, "separate evidence"):
            self.report(check, "PASS")
        self.report(check, "PASS", evidence=self.check)
        self.assertEqual(self.runq("status")["nodes"]["A"]["grade"], "X")

    def test_missing_evidence_cannot_end_a_claim(self):
        self.add("A")
        token = self.claim("A", "search")
        with self.assertRaisesRegex(mathq.Refusal, "Evidence file missing"):
            self.report(token, "DEAD", evidence=self.root / "missing.md")
        self.assertEqual(self.runq("beat", "--claim", token)["action"], "CONTINUE")

    def test_proved_complement_cancels_the_other_branch(self):
        self.add("hinge", "--kind", "HINGE", "--outcomes", "A,B", methods="")
        self.add("B-child", parent="B")
        keep = self.claim("B-child", "search", "other")
        self.proof("A", "reformulate", "SOLVED")
        self.assertEqual(self.runq("status")["nodes"]["B"]["grade"], "X")
        self.assertEqual(self.runq("beat", "--claim", keep)["action"], "CANCEL")

    def test_refuted_assumption_ancestor_cascades_across_sides(self):
        self.add("A")
        self.add("A-child", parent="A")
        self.add("B", "--assumes", "A-child", parent="NO")
        token = self.claim("B", "search", "other")
        self.proof("A", "search", "DEAD")
        self.assertEqual(self.runq("beat", "--claim", token)["action"], "CANCEL")

    def test_checked_barrier_closes_listed_route(self):
        self.add("A")
        self.add("B", parent="NO")
        token = self.claim("B", "search", "other")
        self.proof("A", "search", "SOLVED", "--closes", "B")
        status = self.runq("status")
        self.assertEqual(status["nodes"]["B"]["grade"], "X")
        self.assertEqual(status["nodes"]["NO"]["grade"], "U")
        self.assertEqual(self.runq("beat", "--claim", token)["action"], "CANCEL")

    def test_hinge_waits_for_impact_and_referee_acknowledgment(self):
        self.add("hinge", "--kind", "HINGE", "--outcomes", "A,B", methods="")
        self.add("A-live", parent="A")
        self.add("A-dead", parent="A")
        self.proof("A-dead", "search", "DEAD")
        impact, = self.runq("status")["impact"]
        with self.assertRaisesRegex(mathq.Refusal, "impact"):
            self.claim("A-live", "search")
        with self.assertRaisesRegex(mathq.Refusal, "Finish the impact"):
            self.runq("ack", "--lane", "referee", "--impact", impact)
        token = self.claim("A-dead", impact, "checker")
        self.report(token, "DONE", evidence=self.check)
        with self.assertRaisesRegex(mathq.Refusal, "impact"):
            self.claim("A-live", "search")
        self.runq("ack", "--lane", "referee", "--impact", impact)
        self.assertTrue(self.claim("A-live", "search"))

    def test_invalid_new_node_and_incomplete_hinge_are_refused(self):
        with self.assertRaisesRegex(mathq.Refusal, "open parent"):
            self.add("A", parent="missing")
        with self.assertRaisesRegex(mathq.Refusal, "complementary"):
            self.add("hinge", "--kind", "HINGE", "--outcomes", "A")
        self.add("A")
        self.proof("A", "search", "DEAD")
        with self.assertRaisesRegex(mathq.Refusal, "open parent"):
            self.add("A-child", parent="A")

    def test_hard_and_low_priority_nodes_never_offer_a_lens(self):
        self.add("hard", "--hard")
        self.add("library", value="20")
        names = {slot["node"] for slot in self.runq("status")["open_slots"]}
        self.assertTrue(names.isdisjoint({"hard", "library"}))
        with self.assertRaisesRegex(mathq.Refusal, "HARD"):
            self.claim("hard", "search")

    def test_lens_count_follows_available_work(self):
        self.add("A", methods="search,theory,reduce")
        best = self.runq("next", "--claim", "--lane", "worker")
        self.assertEqual(best["lenses"], 2)
        self.assertEqual(self.runq("next", "--claim", "--lane", "worker")["lenses"], 1)
        self.assertEqual(self.runq("next", "--claim", "--lane", "worker")["lenses"], 0)

    def test_one_open_hinge_deduplicates_methods_across_outcomes(self):
        self.add("hinge", "--kind", "HINGE", "--outcomes", "A,B", methods="")
        self.add("worker-only", "--owner", "worker", parent="A", methods="falsify", value="95")
        for name in ("YES", "NO", "yes-search", "yes-build", "no-joint", "no-lift"):
            self.runq("score", "--lane", "referee", "--node", name, "--value", "0")
        first = self.runq("next", "--claim", "--lane", "other")
        self.assertEqual(first["lenses"], 2)
        self.assertNotEqual(first["node"], "worker-only")
        second = self.runq("next", "--claim", "--lane", "worker")
        self.assertNotEqual(first["method"], second["method"])
        self.assertEqual(self.runq("next", "--claim", "--lane", "worker")["lenses"], 0)

    def test_nested_or_pass_marks_parent_p(self):
        self.add("route", "--kind", "OR", methods="")
        self.add("A", parent="route")
        self.proof("A", "search", "SOLVED")
        status = self.runq("status")
        self.assertEqual(status["nodes"]["route"]["grade"], "P")
        self.assertEqual(status["nodes"]["YES"]["grade"], "U")

    def test_only_checked_full_solution_prepares_send_gates(self):
        self.add("A")
        token = self.claim("A", "search")
        key = self.report(token, "SOLVED", "--outcome", "YES")["check"]
        gates = self.root / "SEND-CHECKLIST.md"
        self.assertFalse(gates.exists())
        self.report(self.claim("A", key, "checker"), "PASS", evidence=self.check)
        self.assertTrue(gates.is_file())
        self.assertTrue(list(self.root.glob("PROOF-*.md")))
        self.assertEqual(self.runq("status")["action"], "SOLVED")


    def portfolio(self, *trees, cap="10"):
        return self.runq("portfolio", "--lane", "referee", "--lens-cap", cap,
                         *[part for tree in trees for part in ("--tree", tree)])

    def test_tree_portfolio_closes_dead_roots_and_reassigns_lenses(self):
        result = self.portfolio("a:DEAD:1:0", "b:DEAD:1:0", "c:DEAD:1:0", "d:ADVANCED:1:1", "e:PASSED:1:1")
        self.assertEqual([tree["grade"] for tree in result["trees"]], ["X", "X", "X", "U", "U"])
        self.assertEqual([tree["lenses"] for tree in result["trees"]], [0, 0, 0, 5, 5])
        self.assertEqual(result["notices"], ["Start a blind reframer."])

    def test_halving_keeps_upper_half_and_protects_first_rung(self):
        self.add("c")
        token = self.claim("c", "search")
        result = self.portfolio("a:UNTOUCHED:1:0", "b:PASSED:1:0", "c:UNTOUCHED:2:0",
                                "d:ADVANCED:1:0", "e:UNTOUCHED:0:0", "f:UNTOUCHED:3:0", cap="9")
        grades = {tree["id"]: tree["grade"] for tree in result["trees"]}
        self.assertEqual(grades, dict(a="U", b="U", c="S", d="U", e="U", f="S"))
        self.assertEqual(sum(tree["lenses"] for tree in result["trees"]), 9)
        self.assertEqual(result["notices"], [])
        self.assertEqual(self.runq("beat", "--claim", token)["action"], "CANCEL")
        self.portfolio("c:PASSED:2:0", "b:PASSED:1:0")
        self.assertTrue(self.claim("c", "search", "other"))


if __name__ == "__main__":
    unittest.main()
