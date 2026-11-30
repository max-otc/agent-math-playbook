#!/usr/bin/env python3
"""Run a local, supervised proof search from one problem file."""

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import shlex
import signal
import subprocess
import sys
import threading
import time
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


ROOT = Path(__file__).resolve().parents[2]
MATHQ = ROOT / "tools" / "mathq" / "mathq.py"
ROLES = ("coordinator", "referee", "checker", "reframer")
LOG_LIMIT = 50 * 1024 * 1024
TICK_SECONDS = 120
PLACEHOLDERS = ("PROBLEM", "PROBLEM_FILE", "RUN_DIR", "QUEUE", "MATHQ", "LANE")


class SolveError(Exception):
    pass


def read_problem(path):
    source = Path(path).expanduser().resolve()
    if not source.is_file():
        raise SolveError(f"Problem file does not exist: {source}")
    problem = source.read_text(encoding="utf-8").strip()
    if not problem:
        raise SolveError("Problem file is empty.")
    return source, problem


def problem_title(problem):
    first = next(line for line in problem.splitlines() if line.strip())
    return first.lstrip("#").strip()[:120]


def mathq(queue, *args, tz=None):
    argv = [sys.executable, "-I", str(MATHQ), "--queue", str(queue)]
    if tz:
        argv += ["--tz", tz]
    argv += list(args)
    result = subprocess.run(argv, text=True, capture_output=True, check=False)
    if result.returncode:
        raise SolveError(result.stderr.strip() or f"mathq exited {result.returncode}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise SolveError(f"mathq returned invalid JSON: {result.stdout[:200]}") from exc


def queue_command(queue, tz=None):
    command = [sys.executable, "-I", str(MATHQ), "--queue", str(queue)]
    if tz:
        command += ["--tz", tz]
    return shlex.join(command)


def render_briefs(run_dir, problem_file, problem, queue, lane_names, tz=None):
    brief_dir = run_dir / "briefs"
    brief_dir.mkdir(parents=True, exist_ok=True)
    shared = {
        "PROBLEM": problem,
        "PROBLEM_FILE": str(problem_file),
        "RUN_DIR": str(run_dir),
        "QUEUE": str(queue),
        "MATHQ": queue_command(queue, tz),
    }
    result = {}
    for lane in lane_names:
        role = "lens" if lane.startswith("lens-") else lane
        template = ROOT / "templates" / f"{role}.md"
        if not template.is_file():
            raise SolveError(f"Missing role template: {template}")
        content = template.read_text(encoding="utf-8")
        values = {**shared, "LANE": lane}
        for key, value in values.items():
            content = content.replace("{{" + key + "}}", value)
        if "{{" in content or "}}" in content:
            raise SolveError(f"Unfilled placeholder in {template}")
        dest = brief_dir / f"{lane}.md"
        dest.write_text(content, encoding="utf-8")
        result[lane] = dest
    return result


def lane_specs(lenses):
    specs = ["coordinator:coordinator:*", "referee:referee:*", "checker:checker:*"]
    specs.append("reframer:worker:*")
    specs.extend(f"lens-{i:02d}:worker:*" for i in range(1, lenses + 1))
    return specs


class CappedLog:
    def __init__(self, path, limit=LOG_LIMIT):
        self.path = path
        self.old = path.with_name(path.name + ".1")
        self.limit = limit
        self.lock = threading.Lock()
        self.size = 0
        self.handle = None

    def write_pipe(self, pipe):
        try:
            with self.lock:
                self.path.parent.mkdir(parents=True, exist_ok=True)
                self.size = self.path.stat().st_size if self.path.exists() else 0
                self.handle = self.path.open("ab")
            while True:
                chunk = pipe.read(65536)
                if not chunk:
                    break
                with self.lock:
                    offset = 0
                    while offset < len(chunk):
                        if self.size >= self.limit:
                            self.handle.close()
                            self.old.unlink(missing_ok=True)
                            if self.path.exists():
                                self.path.replace(self.old)
                            self.handle = self.path.open("ab")
                            self.size = 0
                        take = min(len(chunk) - offset, self.limit - self.size)
                        self.handle.write(chunk[offset:offset + take])
                        self.size += take
                        offset += take
                    self.handle.flush()
        finally:
            with self.lock:
                if self.handle:
                    self.handle.close()
                    self.handle = None
            pipe.close()


class Supervisor:
    def __init__(self, args, run_dir, queue, briefs, lane_names):
        self.args = args
        self.run_dir = run_dir
        self.queue = queue
        self.briefs = briefs
        self.lane_names = lane_names
        self.children = {}
        self.log_threads = {}
        self.restarts = {name: 0 for name in lane_names}
        self.started = time.monotonic()
        self.stopped_reason = ""

    def start(self, lane):
        if self.args.agent == "stub":
            return
        argv = []
        for item in shlex.split(self.args.agent):
            item = item.replace("{brief}", str(self.briefs[lane]))
            item = item.replace("{prompt}", self.briefs[lane].read_text(encoding="utf-8"))
            argv.append(item)
        if not argv:
            raise SolveError("--agent must contain an argv template.")
        try:
            child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                     stderr=subprocess.STDOUT, start_new_session=True)
        except OSError as exc:
            raise SolveError(f"Could not start {lane}: {exc}") from exc
        self.children[lane] = child
        capped = CappedLog(self.run_dir / "logs" / f"{lane}.log")
        thread = threading.Thread(target=capped.write_pipe, args=(child.stdout,), daemon=True)
        thread.start()
        self.log_threads[lane] = thread

    def stop(self):
        for child in self.children.values():
            if child.poll() is None:
                try:
                    os.killpg(child.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
        deadline = time.monotonic() + 3
        for child in self.children.values():
            remaining = max(0, deadline - time.monotonic())
            try:
                child.wait(timeout=remaining)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(child.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
        for thread in self.log_threads.values():
            thread.join(timeout=1)

    def run(self):
        if self.args.dry_run:
            for lane in self.lane_names:
                print(f"{lane}: {self.briefs[lane]}")
                if self.args.agent != "stub":
                    argv = [part.replace("{brief}", str(self.briefs[lane]))
                            .replace("{prompt}", "<rendered prompt>")
                            for part in shlex.split(self.args.agent)]
                    print(shlex.join(argv))
            return "DRY RUN"
        if self.args.agent == "stub":
            self.run_stub()
        else:
            for lane in self.lane_names:
                self.start(lane)
        deadline = self.started + self.args.hours * 3600
        last_tick = 0
        try:
            while True:
                status = mathq(self.queue, "status", tz=self.args.tz)
                if status["action"] == "SOLVED" and (self.queue.parent / "SEND-CHECKLIST.md").is_file():
                    self.stopped_reason = "checked SOLVED"
                    break
                if status["action"] == "STOPPED":
                    self.stopped_reason = "mathq STOPPED"
                    break
                now = time.monotonic()
                if now >= deadline:
                    self.stopped_reason = "hours limit"
                    break
                if self.args.agent != "stub":
                    for lane, child in list(self.children.items()):
                        if child.poll() is not None:
                            self.restarts[lane] += 1
                            self.start(lane)
                if now - last_tick >= TICK_SECONDS:
                    mathq(self.queue, "tick", tz=self.args.tz)
                    last_tick = now
                time.sleep(min(0.25, max(0.01, deadline - now)))
        finally:
            self.stop()
        return self.stopped_reason

    def stub_call(self, *args):
        return mathq(self.queue, *args, tz=self.args.tz)

    def stub_report(self, lane, node, method, verdict, body, *, outcome=None):
        claim = self.stub_call("next", "--lane", lane, "--node", node,
                               "--method", method, "--claim")["claim"]
        evidence = self.run_dir / "evidence" / f"{node}-{verdict.lower()}.md"
        evidence.parent.mkdir(parents=True, exist_ok=True)
        evidence.write_text(body + "\n", encoding="utf-8")
        args = ["report", "--claim", claim, "--verdict", verdict, "--evidence", str(evidence)]
        if outcome:
            args += ["--outcome", outcome]
        if verdict == "ALIVE":
            args += ["--advance", "A toy witness advances the route."]
        return self.stub_call(*args)

    def stub_check(self, lane, task, body):
        slots = self.stub_call("status")["open_slots"]
        slot = next(item for item in slots if item.get("task") == task)
        claim = self.stub_call("next", "--lane", lane, "--node", slot["node"],
                               "--method", task, "--claim")["claim"]
        check = self.run_dir / "evidence" / f"{task}-independent-check.md"
        check.write_text(body + "\n", encoding="utf-8")
        return self.stub_call("report", "--claim", claim, "--verdict", "PASS",
                              "--evidence", str(check))

    def run_stub(self):
        target = self.run_dir / "TARGET.md"
        target.write_text(f"Toy target supplied by {self.args.problem.name}.\n", encoding="utf-8")
        self.stub_call("target", "--lane", "coordinator", "--evidence", str(target))
        trees = [("stub-dead", "NO", "99", "Toy counterexample route."),
                 ("stub-stalled", "YES", "96", "Toy route that makes no progress."),
                 ("stub-alive", "YES", "98", "Toy construction route."),
                 ("stub-solved", "YES", "97", "Toy checked solution route.")]
        for node, side, value, statement in trees:
            self.stub_call("add", "--lane", "coordinator", "--node", node, "--parent", side, "--kind", "OR",
                           "--value", value, "--methods", "search", "--statement", statement)
        dead = self.stub_report("lens-01", "stub-dead", "search", "DEAD",
                                "Deterministic toy obstruction: the candidate fails the toy condition.")
        self.stub_check("checker", dead["check"], "Independent check confirms the toy obstruction.")
        impact_status = self.stub_call("status")
        impact_id = impact_status["impact"][0]
        impact_slot = next(item for item in impact_status["open_slots"]
                           if item.get("task") == impact_id)
        impact_slot = self.stub_call("next", "--lane", "referee", "--node", impact_slot["node"],
                                     "--method", impact_id, "--claim")
        impact = impact_slot["task"]
        impact_file = self.run_dir / "evidence" / f"{impact}-impact.md"
        impact_file.write_text("Checked the closed route; no other route is affected.\n", encoding="utf-8")
        self.stub_call("report", "--claim", impact_slot["claim"], "--verdict", "DONE",
                       "--evidence", str(impact_file))
        self.stub_call("ack", "--lane", "referee", "--impact", impact)
        self.stub_report("lens-02", "stub-alive", "search", "ALIVE",
                         "A toy witness advances the route.", outcome=None)
        self.stub_call("portfolio", "--lane", "referee", "--lens-cap", str(self.args.lenses),
                       "--tree", "stub-dead:DEAD:1:0", "--tree", "stub-stalled:UNTOUCHED:1:0",
                       "--tree", "stub-alive:ADVANCED:1:0", "--tree", "stub-solved:ADVANCED:1:0")
        solved = self.stub_report("lens-03", "stub-solved", "search", "SOLVED",
                                  "Complete toy proof: the toy statement follows by direct inspection.",
                                  outcome="YES")
        self.stub_check("checker", solved["check"],
                        "Independent re-derivation verifies every step and the exact toy statement.")


GRADES = {"P": "proved", "X": "refuted", "S": "suspended at a rung (halving)", "H": "advanced, unchecked",
          "T": "tested", "U": "open"}


def write_run_summary(path, started, ended, reason, status, restarts, run_dir, stub=False):
    state = json.loads((run_dir / "queue" / "state.json").read_text(encoding="utf-8"))
    nodes = state["nodes"]
    portfolio = {tree["id"]: tree for tree in (state.get("portfolio") or {}).get("trees", [])}
    roots = [name for name, node in nodes.items() if node["parent"] in {"YES", "NO"}]
    proofs = sorted(p.name for p in run_dir.glob("PROOF-*.md"))
    prefix = str(run_dir) + "/"
    agent = ("stub (simulated run: the stub plays every role and does no mathematics)"
             if stub else "agent command")
    lines = ["# Run summary", "",
             f"- Problem: {state['problem']}",
             f"- Agent: {agent}",
             f"- Result: {status['action']} ({reason})",
             f"- Started: {started}", f"- Ended: {ended}",
             f"- Proof note: {', '.join(proofs) if proofs else 'none'}",
             "- Send checklist: " + ("SEND-CHECKLIST.md" if (run_dir / "SEND-CHECKLIST.md").exists() else "none"),
             "- Evidence: evidence/", "",
             "## Trees", "", "| Tree | Side | Status | Lenses at last rung |", "|---|---|---|---|"]
    for name in roots:
        node = nodes[name]
        grade = "S" if node.get("suspended") else node["grade"]
        if (state.get("solved") or {}).get("node") == name:
            grade = "solved and checked"
        lenses = portfolio.get(name, {}).get("lenses", "")
        lines.append(f"| {name} | {node['parent']} | {GRADES.get(grade, grade)} | {lenses} |")
    lines += ["", "The queue creates the four starter routes (yes-build, yes-search, no-joint, no-lift) in every run.",
              "", "## Events", "",
              "Codes: X refuted, P proved, PENDING waits for an independent check, RECORDED done, "
              "ACK_REQUIRED waits for the referee to acknowledge an impact pass.", ""]
    lines += [f"- {event.replace(prefix, '')}" for event in state["events"][-30:]]
    restarted = {lane: count for lane, count in sorted(restarts.items()) if count}
    lines += ["", "## Role restarts", ""]
    lines += [f"- {lane}: {count}" for lane, count in restarted.items()] or ["- none"]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("problem", type=Path)
    cli.add_argument("--agent", required=True, help='argv template with {brief} or {prompt}, or "stub"')
    cli.add_argument("--lenses", type=int, default=6)
    cli.add_argument("--hours", type=float, default=8)
    cli.add_argument("--run-dir", type=Path)
    cli.add_argument("--dry-run", action="store_true")
    cli.add_argument("--tz")
    return cli


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        if args.lenses < 1 or args.hours <= 0:
            raise SolveError("--lenses must be positive and --hours must be greater than zero.")
        if args.tz:
            try:
                ZoneInfo(args.tz)
            except ZoneInfoNotFoundError as exc:
                raise SolveError(f"Unknown timezone: {args.tz}") from exc
        problem_file, problem = read_problem(args.problem)
        agent_parts = shlex.split(args.agent)
        if args.agent != "stub" and (not agent_parts or not any(
                "{brief}" in part or "{prompt}" in part for part in agent_parts)):
            raise SolveError("--agent must be an argv template containing {brief} or {prompt}.")
        stamp = datetime.now(ZoneInfo(args.tz) if args.tz else None).strftime("%Y%m%d-%H%M%S")
        run_dir = (args.run_dir or Path("runs") / f"{problem_file.stem}-{stamp}").expanduser().resolve()
        queue = run_dir / "queue"
        if (queue / "state.json").exists():
            raise SolveError(f"Run folder already holds a run: {run_dir}. Pass a new --run-dir.")
        run_dir.mkdir(parents=True, exist_ok=True)
        lane_names = [*ROLES, *(f"lens-{i:02d}" for i in range(1, args.lenses + 1))]
        specs = lane_specs(args.lenses)
        mathq(queue, "init", "--problem", problem_title(problem), *sum((["--lane", item] for item in specs), []), tz=args.tz)
        briefs = render_briefs(run_dir, problem_file, problem, queue, lane_names, args.tz)
        supervisor = Supervisor(args, run_dir, queue, briefs, lane_names)
        started_dt = datetime.now(ZoneInfo(args.tz) if args.tz else None).astimezone()
        reason = supervisor.run()
        status = mathq(queue, "status", tz=args.tz)
        ended_dt = datetime.now(ZoneInfo(args.tz) if args.tz else None).astimezone()
        write_run_summary(run_dir / "RUN.md", started_dt.isoformat(timespec="seconds"),
                          ended_dt.isoformat(timespec="seconds"), reason, status, supervisor.restarts,
                          run_dir, stub=args.agent == "stub")
        if args.agent == "stub":
            for proof in run_dir.glob("PROOF-*.md"):
                proof.write_text("> Simulated run: the stub agent wrote this note. No mathematics was done.\n\n"
                                 + proof.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"{status['action']}: {run_dir / 'RUN.md'}")
        for proof in sorted(run_dir.glob("PROOF-*.md")):
            print(f"Proof note: {proof}")
        return 0 if reason != "hours limit" else 0
    except (SolveError, OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
