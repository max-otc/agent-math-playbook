import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
import unittest


BASE = Path(__file__).resolve().parent
SOLVE = BASE / "solve.py"


class SolveTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.problem = self.root / "problem.md"
        self.problem.write_text("Toy statement: every even number is even.\n", encoding="utf-8")
        self.run_dir = self.root / "run"

    def run_solve(self, *args, timeout=60):
        return subprocess.run([sys.executable, str(SOLVE), str(self.problem), *args],
                              cwd=BASE.parents[1], text=True, capture_output=True,
                              timeout=timeout, check=False)

    def fake_agent(self):
        agent = self.root / "agent.py"
        agent.write_text(textwrap.dedent("""
            import os, pathlib, signal, sys, time
            brief = pathlib.Path(sys.argv[1])
            run = brief.parent.parent
            role = brief.stem
            marker = run / "state" / (role + ".boots")
            marker.parent.mkdir(parents=True, exist_ok=True)
            count = int(marker.read_text()) + 1 if marker.exists() else 1
            marker.write_text(str(count))
            pid_file = run / "pids" / (role + ".pid")
            pid_file.parent.mkdir(parents=True, exist_ok=True)
            pid_file.write_text(str(os.getpid()))
            if role == "lens-01" and count == 1:
                os.kill(os.getpid(), signal.SIGKILL)
            while True:
                print("running", flush=True)
                time.sleep(0.1)
        """), encoding="utf-8")
        return agent

    def test_dry_run_lists_rendered_roles_and_starts_none(self):
        result = self.run_solve("--agent", "python3 -c {brief}", "--lenses", "2",
                                "--run-dir", str(self.run_dir), "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("coordinator:", result.stdout)
        self.assertIn("lens-02:", result.stdout)
        for brief in (self.run_dir / "briefs").glob("*.md"):
            self.assertNotIn("{{", brief.read_text())
        self.assertFalse((self.run_dir / "logs").exists())

    def test_stub_run_reaches_checked_solution_with_run_summary(self):
        result = self.run_solve("--agent", "stub", "--lenses", "3",
                                "--run-dir", str(self.run_dir))
        self.assertEqual(result.returncode, 0, result.stderr)
        state = json.loads((self.run_dir / "queue" / "state.json").read_text())
        self.assertEqual(state["solved"]["outcome"], "YES")
        self.assertEqual(state["nodes"]["stub-dead"]["grade"], "X")
        self.assertTrue(state["nodes"]["stub-stalled"]["suspended"])
        self.assertTrue(any("stub-alive search ALIVE" in event for event in state["events"]))
        self.assertTrue((self.run_dir / "SEND-CHECKLIST.md").is_file())
        self.assertTrue((self.run_dir / "RUN.md").is_file())
        self.assertIn("Result: SOLVED", (self.run_dir / "RUN.md").read_text())

    def test_exited_role_restarts_while_run_is_open(self):
        agent = self.fake_agent()
        result = self.run_solve("--agent", f"{sys.executable} {agent} {{brief}}", "--lenses", "1",
                                "--hours", "0.0005", "--run-dir", str(self.run_dir))
        self.assertEqual(result.returncode, 0, result.stderr)
        boots = int((self.run_dir / "state" / "lens-01.boots").read_text())
        self.assertGreaterEqual(boots, 2)
        self.assertIn("- lens-01: 1", (self.run_dir / "RUN.md").read_text())

    def test_hours_expiry_terminates_all_role_processes(self):
        agent = self.fake_agent()
        result = self.run_solve("--agent", f"{sys.executable} {agent} {{brief}}", "--lenses", "1",
                                "--hours", "0.0004", "--run-dir", str(self.run_dir))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("hours limit", (self.run_dir / "RUN.md").read_text())
        pid_files = list((self.run_dir / "pids").glob("*.pid"))
        self.assertGreater(len(pid_files), 0)
        for path in pid_files:
            pid = int(path.read_text())
            with self.assertRaises(ProcessLookupError):
                os.kill(pid, 0)


if __name__ == "__main__":
    unittest.main()
