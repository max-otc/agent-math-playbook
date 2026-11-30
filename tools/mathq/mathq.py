#!/usr/bin/env python3
"""Persistent proof queue. Run with --queue PATH or from its problem directory."""
import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from uuid import uuid4
from zoneinfo import ZoneInfo


DEFAULT_TZ = os.environ.get("MATHQ_TZ")
CLOSED = {"P", "X"}
WORKERS = {"worker", "coordinator", "referee", "checker"}
PROVE = {"prove", "build"}
DEADLINE = 20 * 60
RESCORE = IDLE = 10 * 60
LIMIT = 50
ROUNDS = {"round", "ack", "add", "score", "register", "stop", "target"}
ADMIN_HELP = {
    "ack": "Acknowledge a finished impact pass (referee or coordinator).",
    "add": "Add a node, or a HINGE with both outcomes.",
    "register": "Register a lane with a role and methods.",
    "round": "Close a round; counts rounds without a closed node.",
    "score": "Set the value (0-100) of a node.",
    "stop": "Stop the run and cancel every live claim.",
    "target": "Record the verified target statement file.",
}


class Refusal(ValueError):
    pass


def identifier(value):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}", value):
        raise Refusal(f"Invalid identifier: {value!r}")
    return value


def names(value):
    return list(dict.fromkeys(identifier(part) for part in value.split(",") if part))


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}-{uuid4().hex}")
    try:
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def timezone_for(value=None):
    name = value or DEFAULT_TZ
    return ZoneInfo(name) if name else datetime.now().astimezone().tzinfo or timezone.utc


def stamp(now, tz=None):
    return datetime.fromtimestamp(now, timezone_for(tz)).isoformat(timespec="seconds")


def node(parent=None, kind="AND", value=0, methods=(), assumes=(), complement=None, hard=False,
         owner=None, statement=None):
    return dict(parent=parent, kind=kind, value=value, methods=list(methods),
                assumes=list(assumes), complement=complement, hard=hard,
                grade="U", r=0, done=[], children=[], owner=owner, statement=statement)


def initialize(path, problem, lanes, parent=None):
    with locked(path):
        if (path / "state.json").exists():
            return
        now = time.time()
        registered = {
            name: dict(role=spec["role"], methods=spec.get("methods", []), touched=now)
            for name, spec in lanes.items()
        }
        nodes = {"YES": node(kind="ROOT"), "NO": node(kind="ROOT")}
        seed = [
            ("yes-build", "YES", 70, "build", "Find a construction that gives a yes answer."),
            ("yes-search", "YES", 75, "search", "Find a finite screen for proposed constructions."),
            ("no-joint", "NO", 75, "prove", "Find an obstruction shared by the candidate routes."),
            ("no-lift", "NO", 70, "prove", "Find an obstruction that persists at larger scales."),
        ]
        for name, parent_node, value, method, statement in seed:
            owner = next((lane for lane in registered if lane.endswith("-" + name)), None)
            nodes[name] = node(parent_node, value=value, methods=("falsify", method),
                               owner=owner, statement=statement)
            nodes[parent_node]["children"].append(name)
        for name in ("YES", "NO"):
            nodes[name].update(value=60, methods=["reformulate", "theory"],
                               statement=f"Find a precise {name} route for {problem}.")
        state = dict(problem=problem, target=None, nodes=nodes, lanes=registered, parent=parent,
                     claims={}, tasks={}, proposals={}, notices={}, rounds=0,
                     advanced=[], round_ids=[], closed_round=False, dry_rounds=0, pivot=False,
                     solved=None, stopped=False, sequence=0, events=[])
        write(path / "state.json", json.dumps(state, indent=2) + "\n")


@contextmanager
def locked(path):
    path.mkdir(parents=True, exist_ok=True)
    with (path / ".lock").open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield


class Queue:
    def __init__(self, path, state, now):
        self.path = path
        self.state = state
        self.now = now
        self.nodes = state["nodes"]
        self.lanes = state["lanes"]
        self.claims = state["claims"]
        self.tasks = state["tasks"]
        self.proposals = state["proposals"]
        self.notices = state["notices"]

    def save(self):
        write(self.path / "state.json", json.dumps(self.state, indent=2) + "\n")

    def sync_claims(self):
        # State commits first. Rebuild its active claim directories after any interrupted write.
        directory = self.path / "claims"
        live = {self.slot_path(c): c for c in self.claims.values() if c["status"] == "LIVE"}
        for marker in directory.iterdir():
            if marker not in live:
                for leftover in marker.glob(".claim.json-*"):
                    leftover.unlink()
                (marker / "claim.json").unlink(missing_ok=True)
                marker.rmdir()
        for marker, claim in live.items():
            marker.mkdir(exist_ok=True)
            view = {**claim, "started_at": stamp(claim["started"]), "heartbeat_at": stamp(claim["beat"])}
            write(marker / "claim.json", json.dumps(view, indent=2) + "\n")

    def slot_path(self, slot):
        node_name, method = slot["node"], slot["method"]
        return self.path / "claims" / f"{len(node_name)}-{node_name}__{method}"

    def event(self, message):
        self.state["events"].append(f"{stamp(self.now)} {message}")

    def sequence(self, prefix):
        self.state["sequence"] += 1
        return f"{prefix}-{self.state['sequence']}"

    def notice(self, key, target, message, repeat=None):
        self.notices[key] = dict(target=target, message=message, repeat=repeat, sent=None)

    def referee(self):
        return next((lane for lane, spec in self.lanes.items() if spec["role"] == "referee"), None)

    def lineage(self, name):
        while name:
            yield name
            name = self.nodes[name]["parent"]

    def scope(self, name):
        return next((p for p in self.lineage(name) if self.nodes[p]["kind"] == "HINGE"),
                    self.lineage_side(name))

    def lineage_side(self, name):
        return list(self.lineage(name))[-1]

    def open(self, name):
        return all(self.nodes[p]["grade"] not in CLOSED and not self.nodes[p]["hard"]
                   and not self.nodes[p].get("suspended") for p in self.lineage(name))

    def blocked(self, name):
        ancestors = set(self.lineage(name))
        return any(task["type"] == "impact" and not task["ack"]
                   and task["scope"] in ancestors for task in self.tasks.values())

    def member(self, lane):
        if lane not in self.lanes:
            raise Refusal(f"Unknown lane: {lane}. Ask the coordinator to register it.")
        return self.lanes[lane]

    def can_work(self, lane, slot):
        spec = self.lanes[lane]
        if "task" in slot:
            task = self.tasks[slot["task"]]
            if task["type"] == "impact":
                return spec["role"] in {"referee", "checker"}
            return spec["role"] in {"referee", "checker"} and lane != self.proposals[task["proposal"]]["author"]
        owner = self.nodes[slot["node"]]["owner"]
        if owner is not None:
            return spec["role"] in WORKERS and owner == lane
        return spec["role"] in WORKERS and ("*" in spec["methods"] or slot["method"] in spec["methods"])

    def open_slots(self):
        busy = {(c["node"], c["method"]) for c in self.claims.values() if c["status"] == "LIVE"}
        pending = {p["node"] for p in self.proposals.values() if p["status"] == "PENDING"}
        slots = []
        for key, task in self.tasks.items():
            if not task["done"] and (task["node"], key) not in busy:
                slots.append(dict(node=task["node"], method=key, task=key, value=100,
                                  why=task["why"]))
        if self.state["stopped"] or self.state["target"] is None:
            return []
        if self.state["solved"]:
            return slots
        for name, n in self.nodes.items():
            if n["value"] < LIMIT or name in pending or not self.open(name) or self.blocked(name):
                continue
            methods = [*n["methods"], *(["re-split"] if n["r"] >= 2 else [])]
            for method in dict.fromkeys(methods):
                if (name, method) in busy or method in n["done"]:
                    continue
                if method in PROVE and "falsify" not in n["done"]:
                    continue
                slots.append(dict(node=name, method=method, value=n["value"],
                                  statement=n["statement"] or name, why="SUSPECT after two rounds" if method == "re-split"
                                  else f"{n['grade']} node, priority {n['value']}"))
        slots.sort(key=lambda slot: -slot["value"])
        research = [slot for slot in slots if "task" not in slot]
        live = [c for c in self.claims.values() if c["status"] == "LIVE" and "task" not in c]
        scopes = {self.scope(s["node"]) for s in research + live}
        if len(scopes) == 1 and self.nodes[next(iter(scopes))]["kind"] == "HINGE":
            occupied = {c["method"] for c in live}
            checker_active = any(c["status"] == "LIVE" and "task" in c for c in self.claims.values())
            slots = [s for s in slots if ("task" in s and not checker_active)
                     or ("task" not in s and s["method"] not in occupied)]
        return slots

    def next(self, args):
        spec = self.member(args.lane)
        if self.state["target"] is None:
            return dict(action="WAIT", lenses=0, instruction="Coordinator must record the verified target.")
        live = [c for c in self.claims.values() if c["lane"] == args.lane and c["status"] == "LIVE"]
        slots = [s for s in self.open_slots() if self.can_work(args.lane, s)]
        limit = 2 - len(live)
        if args.node or args.method:
            if not (args.node and args.method):
                raise Refusal("Specify both --node and --method.")
            slot = next((s for s in slots if (s["node"], s["method"]) == (args.node, args.method)), None)
            if not slot:
                if any((c["node"], c["method"]) == (args.node, args.method) and c["status"] == "LIVE"
                       for c in self.claims.values()):
                    raise Refusal("Node and method already claimed.")
                if args.node in self.nodes and not self.open(args.node):
                    raise Refusal("Node or ancestor is P, X or HARD.")
                if args.node in self.nodes and args.method in PROVE and "falsify" not in self.nodes[args.node]["done"]:
                    raise Refusal("Finish the falsify pass before proving or building.")
                if args.node in self.nodes and self.blocked(args.node):
                    raise Refusal("Wait for the impact pass and referee acknowledgment.")
                raise Refusal("Slot is unavailable for this lane.")
            slots = [slot]
        if args.claim:
            spec["touched"] = self.now
        if not slots or limit <= 0:
            return dict(action="WAIT", lenses=0, active=len(live),
                        instruction="Keep live claims. Check status for the next available slot.")
        slot = slots[0].copy()
        distinct = {s["method"] if "task" not in s else "independent-check" for s in slots}
        if args.claim:
            token = uuid4().hex
            slot.update(claim=token, lane=args.lane, status="LIVE", started=self.now, beat=self.now)
            self.slot_path(slot).mkdir()
            self.claims[token] = slot.copy()
            self.notices.pop(f"idle:{args.lane}", None)
        slot.update(action="CLAIM" if args.claim else "NEXT", lenses=min(limit, len(distinct)),
                    deadline=stamp(self.now + DEADLINE))
        return slot

    def claim(self, token):
        claim = self.claims.get(token)
        if not claim:
            raise Refusal("Unknown claim.")
        return claim

    def beat(self, args):
        c = self.claim(args.claim)
        if c["status"] != "LIVE":
            return dict(action="CANCEL", reason=c.get("reason", c["status"]))
        c["beat"] = self.now
        return dict(action="CONTINUE", deadline=stamp(self.now + DEADLINE))

    def release(self, args):
        claim = self.claim(args.claim)
        if claim["status"] != "LIVE":
            raise Refusal("Claim is no longer live.")
        claim.update(status="RELEASED", ended=self.now)
        self.lanes[claim["lane"]]["touched"] = self.now
        self.event(f"{claim['lane']} released {claim['node']} {claim['method']}")
        return dict(action="RELEASED")

    def require_evidence(self, value):
        if not value:
            raise Refusal("Report requires an evidence file.")
        source = Path(value).expanduser().resolve()
        if not source.is_file():
            raise Refusal(f"Evidence file missing: {source}")
        data = source.read_bytes()
        if not data.strip():
            raise Refusal("Evidence file is empty.")
        return dict(path=str(source), sha256=hashlib.sha256(data).hexdigest())

    def targets(self, values):
        ids = names(values or "")
        for name in ids:
            if name not in self.nodes or name in {"YES", "NO"} or not self.open(name):
                raise Refusal(f"Route must be an open non-root node: {name}")
        return ids

    def proposed_nodes(self, values, progress_node):
        result = {}
        for item in values:
            parts = item.split(":")
            if len(parts) != 4:
                raise Refusal("Use --new-node ID:PARENT:VALUE:METHODS.")
            name, parent, value, methods = parts
            identifier(name)
            if name in self.nodes or name in result:
                raise Refusal(f"Node already exists: {name}")
            if parent not in self.nodes or not self.open(parent) or self.nodes[parent]["kind"] == "HINGE":
                raise Refusal(f"New node requires an open parent outside the hinge's outcome pair: {parent}")
            if progress_node not in self.lineage(parent):
                raise Refusal(f"New node must extend {progress_node}.")
            methods = names(methods)
            if not methods:
                raise Refusal("Supply at least one method for the new node.")
            result[name] = node(parent, value=priority(value), methods=with_screen(methods))
        return result

    def report(self, args):
        claim = self.claim(args.claim)
        if claim["status"] != "LIVE":
            raise Refusal(f"Claim is {claim['status']}; pull the next slot.")
        name = claim["node"]
        if args.node and args.node != name:
            raise Refusal(f"Report must name the claimed node: {name}")
        evidence = self.require_evidence(args.evidence)
        task_id = claim.get("task")
        verdict = args.verdict
        if task_id:
            if args.new_node or args.advance or args.outcome:
                raise Refusal("Use PASS/FAIL for a proof check or DONE for an impact pass.")
            result = self.report_task(task_id, verdict, args.closes, evidence)
        else:
            if verdict not in {"DEAD", "ALIVE", "SOLVED"}:
                raise Refusal("Use DEAD, ALIVE or SOLVED on a research claim.")
            if verdict != "ALIVE" and (args.advance or args.new_node):
                raise Refusal("Use a separate ALIVE report to add proof nodes.")
            if args.outcome and (verdict != "SOLVED" or args.outcome != self.lineage_side(name)):
                raise Refusal("A full solution must match the YES or NO skeleton of the claim.")
            if verdict == "DEAD" and name in {"YES", "NO"}:
                raise Refusal("Refuting a route requires a route claim. A full result requires SOLVED.")
            if verdict == "ALIVE":
                if args.closes:
                    raise Refusal("Use checked evidence to close routes.")
                additions = self.proposed_nodes(args.new_node, name)
                if claim["method"] != "falsify" and not (str(args.advance or "").strip() or additions):
                    raise Refusal("Describe what advanced on the claimed node, or add a child node.")
                for new_name, n in additions.items():
                    self.insert(new_name, n)
                n = self.nodes[name]
                if n["grade"] != "T":
                    n["grade"] = "T" if claim["method"] == "falsify" else "H"
                n["done"].append(claim["method"])
                n["r"] = 0
                self.state["advanced"].append(name)
                result = dict(action="RECORDED", verdict=verdict)
            else:
                closes = self.targets(args.closes)
                key = self.sequence("check")
                self.proposals[key] = dict(node=name, method=claim["method"], author=claim["lane"],
                                           verdict=verdict, outcome=args.outcome, evidence=evidence,
                                           closes=closes, status="PENDING")
                self.tasks[key] = dict(type="check", node=name, proposal=key, done=False,
                                       why=f"Independently re-derive {verdict} for {name}; evidence {evidence['path']}")
                for peer, spec in self.lanes.items():
                    if spec["role"] in {"checker", "referee"} and peer != claim["lane"]:
                        self.notice(f"{key}:{peer}", peer, f"{key}: independently check {name} {verdict}.")
                result = dict(action="PENDING", check=key)
        claim.update(status="REPORTED", evidence=evidence, verdict=verdict, advance=args.advance, ended=self.now)
        self.lanes[claim["lane"]]["touched"] = self.now
        self.notices.pop(f"idle:{claim['lane']}", None)
        self.event(f"{name} {claim['method']} {verdict} ({result['action']})")
        return result

    def report_task(self, key, verdict, closes, evidence):
        task = self.tasks[key]
        if task["type"] == "impact":
            if verdict != "DONE":
                raise Refusal("Impact pass requires DONE and a file listing effects or none.")
            for target in self.targets(closes):
                self.grade(target, "X")
            task.update(done=True, evidence=evidence)
            return dict(action="ACK_REQUIRED", impact=key)
        if verdict not in {"PASS", "FAIL"} or closes:
            raise Refusal("Independent check requires PASS or FAIL against the proposal.")
        proposal = self.proposals[task["proposal"]]
        if evidence["path"] == proposal["evidence"]["path"] or evidence["sha256"] == proposal["evidence"]["sha256"]:
            raise Refusal("Independent check requires separate evidence from the original report.")
        task.update(done=True, evidence=evidence)
        if verdict == "PASS" and self.require_evidence(proposal["evidence"]["path"]) != proposal["evidence"]:
            raise Refusal("Original evidence changed. Report FAIL and submit the new evidence with a new claim.")
        proposal["status"] = verdict
        for peer in self.lanes:
            self.notices.pop(f"{key}:{peer}", None)
        if verdict == "PASS":
            name = proposal["node"]
            outcome = proposal["outcome"]
            if outcome:
                target = self.state["target"]
                if self.require_evidence(target["path"]) != target:
                    raise Refusal("The verified target changed. Restore the recorded bytes before checking.")
                self.state["solved"] = dict(outcome=outcome, node=proposal["node"], proposal=proposal["evidence"],
                                            check=evidence, at=self.now)
                self.grade(outcome, "P")
                self.notice("solved:parent", "parent",
                            f"Checked full solution for {self.state['problem']}. Apply the send gates in {self.path.parent}.")
            else:
                self.grade(name, "P" if proposal["verdict"] == "SOLVED" else "X")
            for target in proposal["closes"]:
                self.grade(target, "X")
        return dict(action="RECORDED", verdict=verdict)

    def grade(self, name, grade):
        n = self.nodes[name]
        if n["grade"] == grade:
            return
        if n["grade"] in CLOSED:
            self.event(f"CONFLICT on {name}: existing {n['grade']}, new {grade}")
            self.notice(f"conflict:{name}", self.referee(), f"Review conflicting grades on {name}.")
            return
        n.update(grade=grade, r=0)
        self.state["closed_round"] = True
        self.state["dry_rounds"] = 0
        self.state["pivot"] = False
        for target in (self.referee(), "parent"):
            self.notices.pop(f"pivot:{target}", None)
        self.event(f"{name} {grade}")
        key = self.sequence("impact")
        task = dict(type="impact", node=name, scope=self.scope(name), done=False, ack=False,
                    why=f"{name} is {grade}. Check effects on every open branch; record any cuts or none.")
        self.tasks[key] = task
        self.notice(key, self.referee(),
                    f"{key}: complete the impact pass and acknowledge re-scoring for {name}.", RESCORE)
        if grade == "P" and n["complement"]:
            self.grade(n["complement"], "X")
        if grade == "X":
            for other, detail in self.nodes.items():
                if any(name in self.lineage(a) for a in detail["assumes"]):
                    self.grade(other, "X")
        parent = n["parent"]
        if parent is not None:
            parent_node = self.nodes[parent]
            kind = parent_node["kind"]
            # The side roots require a checked full proof. A hinge scores its outcomes independently.
            if parent_node["parent"] and parent_node["children"] and self.open(parent):
                child_grades = [self.nodes[child]["grade"] for child in parent_node["children"]]
                if (kind == "OR" and "P" in child_grades) or (kind == "AND" and all(g == "P" for g in child_grades)):
                    self.grade(parent, "P")
                elif kind == "AND" and "X" in child_grades:
                    self.grade(parent, "X")

    def cancel(self):
        for claim in self.claims.values():
            if claim["status"] != "LIVE":
                continue
            task = self.tasks.get(claim.get("task"))
            if task and task["type"] == "impact":
                continue
            name = claim["node"]
            if self.state["stopped"]:
                claim.update(status="CANCELLED", reason="Coordinator stopped this run")
            elif self.state["solved"] and not task:
                claim.update(status="CANCELLED", reason="Checked full solution")
            elif not self.open(name):
                claim.update(status="CANCELLED", reason=f"{name} or an ancestor is P, X, HARD or suspended")
        for key, proposal in self.proposals.items():
            if proposal["status"] == "PENDING" and (self.state["solved"] or not self.open(proposal["node"])):
                proposal["status"] = "SUPERSEDED"
                self.tasks[key]["done"] = True
                for peer in self.lanes:
                    self.notices.pop(f"{key}:{peer}", None)
                for claim in self.claims.values():
                    if claim.get("task") == key and claim["status"] == "LIVE":
                        claim.update(status="CANCELLED", reason="Proposal superseded")

    def tick(self):
        self.cancel()
        active = set()
        for claim in self.claims.values():
            if claim["status"] != "LIVE":
                continue
            owner = claim["lane"]
            if self.now - claim["beat"] >= DEADLINE:
                claim.update(status="EXPIRED", reason="Heartbeat expired")
                self.event(f"{owner} released {claim['node']} {claim['method']}")
                self.notice(f"idle:{owner}", owner, f"Heartbeat expired. Run mathq next --lane {owner} --claim.")
            else:
                active.add(owner)
        slots = self.open_slots()
        for lane, spec in self.lanes.items():
            if (spec["role"] in WORKERS and lane not in active and not self.state["solved"]
                    and self.now - spec["touched"] >= IDLE
                    and any(self.can_work(lane, slot) for slot in slots)):
                self.notices.setdefault(f"idle:{lane}", dict(
                    target=lane, message=f"Run mathq next --lane {lane} --claim for current demand.",
                    repeat=None, sent=None))

    def round(self, args):
        round_id = identifier(args.id)
        if round_id in self.state["round_ids"]:
            raise Refusal("Round already recorded.")
        self.state["round_ids"].append(round_id)
        self.state["rounds"] += 1
        advanced = set(self.state["advanced"])
        if not self.state["solved"]:
            for name, n in self.nodes.items():
                if name not in advanced and self.open(name) and n["methods"]:
                    n["r"] += 1
            self.state["dry_rounds"] = 0 if self.state["closed_round"] else self.state["dry_rounds"] + 1
            if self.state["dry_rounds"] >= 3 and not self.state["pivot"]:
                self.state["pivot"] = True
                for target in (self.referee(), "parent"):
                    self.notice(f"pivot:{target}", target, "PIVOT: three rounds without a node closing.")
        self.state.update(advanced=[], closed_round=False)
        return dict(action="PIVOT" if self.state["pivot"] else "ROUND", round=self.state["rounds"])

    def insert(self, name, n):
        self.nodes[name] = n
        self.nodes[n["parent"]]["children"].append(name)

    def add(self, args):
        name = identifier(args.node)
        if args.parent not in self.nodes or not self.open(args.parent) or name in self.nodes:
            raise Refusal("New node requires an existing open parent and an unused ID.")
        assumes = names(args.assumes or "")
        if any(a not in self.nodes or not self.open(a) for a in assumes):
            raise Refusal("Each assumption must be an existing open node.")
        if self.nodes[args.parent]["kind"] == "HINGE":
            raise Refusal("A hinge has exactly two outcomes. Add under one outcome.")
        if args.owner:
            self.member(args.owner)
        methods = with_screen(names(args.methods or ""))
        items = {name: node(args.parent, args.kind, priority(args.value), methods,
                            assumes, hard=args.hard, owner=args.owner, statement=args.statement)}
        if args.kind == "HINGE":
            children = names(args.outcomes or "")
            if len(children) != 2 or any(child == name or child in self.nodes for child in children):
                raise Refusal("Declare two distinct unused complementary IDs with --outcomes A,B.")
            for child, other in (children, children[::-1]):
                items[child] = node(name, kind="OR", value=priority(args.value),
                                    methods=("falsify", "reformulate"), complement=other)
        elif args.outcomes:
            raise Refusal("Use --outcomes only on a HINGE.")
        for new_name, n in items.items():
            self.insert(new_name, n)
        self.state["advanced"].append(args.parent)
        return dict(action="ADDED", nodes=list(items))

    def ack(self, args):
        task = self.tasks.get(args.impact)
        if not task or task["type"] != "impact" or not task["done"]:
            raise Refusal("Finish the impact pass before acknowledging re-scoring.")
        task["ack"] = True
        self.notices.pop(args.impact, None)
        return dict(action="ACKNOWLEDGED", impact=args.impact)

    def target(self, args):
        if self.state["target"] is not None:
            raise Refusal("The verified target is already recorded.")
        self.state["target"] = self.require_evidence(args.evidence)
        self.event(f"{args.lane} verified the target: {self.state['target']['path']}")
        slots = self.open_slots()
        for peer in self.lanes:
            if any(self.can_work(peer, slot) for slot in slots):
                self.notice(f"idle:{peer}", peer, f"Target verified. Run mathq next --lane {peer} --claim.")
        return dict(action="TARGET_VERIFIED", evidence=self.state["target"])

    def stop(self, args):
        self.state["stopped"] = True
        self.event(f"{args.lane} stopped the run")
        return dict(action="STOPPED")

    def status(self):
        slots = self.open_slots()
        action = "STOPPED" if self.state["stopped"] else "SOLVED" if self.state["solved"] else (
            "PIVOT" if self.state["pivot"] else "STATUS")
        return dict(problem=self.state["problem"], target=self.state["target"], round=self.state["rounds"], action=action,
                    hinge=[n for n in self.nodes if self.nodes[n]["kind"] == "HINGE" and self.open(n)],
                    nodes={name: {k: n[k] for k in ("parent", "kind", "grade", "value", "r", "statement")}
                           for name, n in self.nodes.items()},
                    owners={key: {k: c[k] for k in ("node", "method", "lane")}
                            for key, c in self.claims.items() if c["status"] == "LIVE"},
                    open_slots=slots, stuck=[n for n in self.nodes if self.open(n) and self.nodes[n]["r"] >= 2],
                    impact=[key for key, task in self.tasks.items() if task["type"] == "impact" and not task["ack"]],
                    portfolio=self.state.get("portfolio", {}),
                    notices=[{**notice, "id": key} for key, notice in self.notices.items()],
                    recent=self.state["events"][-5:])

    def send_gates(self):
        solved = self.state["solved"]
        if not solved:
            return
        root = self.path.parent
        proof = root / f"PROOF-{datetime.fromtimestamp(solved['at'], timezone_for()):%Y-%m-%d}.md"
        checks = root / "SEND-CHECKLIST.md"
        if not proof.exists():
            def rel(path):
                try:
                    return str(Path(path).resolve().relative_to(root.resolve()))
                except ValueError:
                    return path
            write(proof, f"# Proof note: {self.state['problem']}\n\n"
                  f"- Answer: {solved['outcome']}\n- Dated: {stamp(solved['at'])}\n"
                  f"- Target statement: {rel(self.state['target']['path'])}\n"
                  f"- Proof evidence: {rel(solved['proposal']['path'])}\n"
                  f"- Independent check: {rel(solved['check']['path'])}\n\n"
                  "## Proof\n\nThe coordinator writes the self-contained proof here, "
                  "from the proof evidence and the check.\n")
        if not checks.exists():
            write(checks, "# Send gates\n\n"
                  "- [ ] Complete the dated proof note.\n"
                  "- [ ] Check the Lean kernel, standard axioms and absence of sorry.\n"
                  "- [ ] Confirm independent statement fidelity.\n"
                  "- [ ] Publish the proof to the problem's venue.\n")

    def deliver(self, notify_cmd=None):
        path = self.path / "notices.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as handle:
            for key, notice in self.notices.items():
                sent, repeat = notice["sent"], notice["repeat"]
                if sent is not None and (not repeat or self.now - sent < repeat):
                    continue
                record = dict(id=key, target=notice["target"], message=notice["message"],
                              created=stamp(self.now))
                handle.write(json.dumps(record, ensure_ascii=False) + "\n")
                print(json.dumps(record, ensure_ascii=False))
                if notify_cmd:
                    argv = [part.format(message=notice["message"], target=str(notice["target"] or ""),
                                        queue=str(self.path), notice=key) for part in notify_cmd]
                    try:
                        result = subprocess.run(argv, timeout=5, capture_output=True, check=False)
                    except (OSError, subprocess.TimeoutExpired):
                        continue
                    if result.returncode:
                        continue
                notice["sent"] = self.now


def with_screen(methods):
    return list(dict.fromkeys((["falsify"] if PROVE.intersection(methods) else []) + methods))


def priority(value):
    try:
        result = int(value)
    except ValueError as exc:
        raise Refusal("Priority must be an integer from 0 to 100.") from exc
    if not 0 <= result <= 100:
        raise Refusal("Priority must be an integer from 0 to 100.")
    return result


RANK = {"PASSED": 0, "ADVANCED": 1, "UNTOUCHED": 2}


def rebalance_tree_portfolio(trees, lens_cap):
    """Refute trees with a dead blocker, halve the rest by blocker status, and split lenses among survivors.

    A tree in its first rung (rungs == 0) is never cut for lack of progress. A halving cut grades a tree S
    (suspended): its claims stop, but it is not refuted and can be reopened.
    """
    for tree in trees:
        if tree["blocker"] == "DEAD":
            tree.update(grade="X", lenses=0)
    live = sorted((t for t in trees if t["blocker"] != "DEAD"), key=lambda t: RANK[t["blocker"]])
    keep = max(2, -(-len(live) // 2))
    survivors = []
    for tree in live:
        if tree["rungs"] == 0 or len(survivors) < keep:
            survivors.append(tree)
        else:
            tree.update(grade="S", lenses=0)
    notices = []
    if survivors:
        base, extra = divmod(lens_cap, len(survivors))
        for index, tree in enumerate(survivors):
            tree["lenses"] = base + (index < extra)
    if len(survivors) < 2:
        notices.append("Open a new tree from FRAMINGS.md or MISSING.md.")
    if sum(t["drifting_verdicts"] for t in survivors) >= 2:
        notices.append("Start a blind reframer.")
    return {"trees": trees, "notices": notices}


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--queue", type=Path, default=Path("queue"))
    cli.add_argument("--tz", help="IANA timezone; defaults to the local timezone or MATHQ_TZ.")
    commands = cli.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="Create a queue for a problem.")
    init.add_argument("--problem", required=True)
    init.add_argument("--lane", action="append", default=[], metavar="NAME:ROLE:METHODS")
    nxt = commands.add_parser("next", help="Show or claim a slot.")
    nxt.add_argument("--lane", required=True)
    nxt.add_argument("--node")
    nxt.add_argument("--method")
    nxt.add_argument("--claim", action="store_true")
    commands.add_parser("beat", help="Renew a live claim.").add_argument("--claim", required=True)
    commands.add_parser("release", help="Release an uncompleted claim.").add_argument("--claim", required=True)
    report = commands.add_parser("report", help="Submit evidence against a claim.")
    report.add_argument("--claim", required=True)
    report.add_argument("--node")
    report.add_argument("--evidence", required=True)
    report.add_argument("--verdict", required=True)
    report.add_argument("--new-node", action="append", default=[])
    report.add_argument("--advance")
    report.add_argument("--closes")
    report.add_argument("--outcome", choices=["YES", "NO"])
    tick = commands.add_parser("tick", help="Release stale claims and deliver notices.")
    mode = tick.add_mutually_exclusive_group()
    mode.add_argument("--watch", action="store_true")
    mode.add_argument("--detach", action="store_true")
    tick.add_argument("--notify-cmd", nargs="+", help="Argument template; placeholders: {message}, {target}, {queue}, {notice}.")
    commands.add_parser("status", help="Print the queue state as JSON.")
    portfolio = commands.add_parser("portfolio", help="Rebalance tree lenses after blocker and referee updates.")
    portfolio.add_argument("--lane", required=True)
    portfolio.add_argument("--lens-cap", required=True, type=int)
    portfolio.add_argument("--tree", action="append", default=[], metavar="ID:BLOCKER:RUNGS:DRIFTING",
                           help="BLOCKER is PASSED, ADVANCED, UNTOUCHED or DEAD; RUNGS is the number of rungs completed.")
    for command in sorted(ROUNDS):
        admin = commands.add_parser(command, help=ADMIN_HELP[command])
        admin.add_argument("--lane", required=True)
        if command in {"add", "score"}:
            admin.add_argument("--node", required=True)
            admin.add_argument("--value", required=True)
        if command == "add":
            admin.add_argument("--parent", required=True)
            admin.add_argument("--kind", choices=["AND", "OR", "HINGE"], default="AND")
            admin.add_argument("--methods")
            admin.add_argument("--assumes")
            admin.add_argument("--outcomes")
            admin.add_argument("--hard", action="store_true")
            admin.add_argument("--owner")
            admin.add_argument("--statement")
        elif command == "round":
            admin.add_argument("--id", required=True)
        elif command == "target":
            admin.add_argument("--evidence", required=True)
        elif command == "ack":
            admin.add_argument("--impact", required=True)
        elif command == "register":
            admin.add_argument("--owner", required=True)
            admin.add_argument("--role", choices=sorted(WORKERS), default="worker")
            admin.add_argument("--methods", default="*")
    return cli


def execute(args, now=None):
    path = args.queue.resolve()
    if args.command == "init":
        lanes = {}
        for spec in args.lane or ["worker:worker:*", "referee:referee:"]:
            parts = spec.split(":", 2)
            if len(parts) != 3:
                raise Refusal("Use --lane NAME:ROLE:METHODS.")
            name, role, methods = parts
            if role not in WORKERS:
                raise Refusal(f"Invalid lane role: {role}")
            lanes[identifier(name)] = dict(role=role, methods=["*"] if methods == "*" else names(methods))
        initialize(path, args.problem, lanes)
        return dict(action="INITIALIZED", queue=str(path), lanes=list(lanes))
    with locked(path):
        path_state = path / "state.json"
        if not path_state.is_file():
            raise Refusal(f"Queue has not been initialized: {path}")
        (path / "claims").mkdir(exist_ok=True)
        queue = Queue(path, json.loads(path_state.read_text()), time.time() if now is None else now)
        queue.tick()
        # Persist expiries even when the caller holds a stale token.
        queue.save()
        queue.sync_claims()
        if args.command in ROUNDS or args.command == "portfolio":
            if queue.member(args.lane)["role"] not in {"coordinator", "referee"}:
                raise Refusal("This action requires the coordinator or referee.")
        if args.command == "score":
            if args.node not in queue.nodes:
                raise Refusal(f"Unknown node: {args.node}")
            queue.nodes[args.node]["value"] = priority(args.value)
            result = dict(action="SCORED", node=args.node)
        elif args.command == "register":
            owner = identifier(args.owner)
            if owner in queue.lanes:
                raise Refusal(f"Lane already registered: {owner}")
            queue.lanes[owner] = dict(role=args.role, touched=queue.now,
                                      methods=["*"] if args.methods == "*" else names(args.methods))
            result = dict(action="REGISTERED", lane=owner)
        elif args.command == "portfolio":
            trees = []
            for value in args.tree:
                parts = value.split(":")
                if len(parts) != 4:
                    raise Refusal("Use --tree ID:BLOCKER:RUNGS:DRIFTING.")
                name, blocker, rungs, drifting = parts
                if blocker not in {"PASSED", "ADVANCED", "UNTOUCHED", "DEAD"}:
                    raise Refusal("Tree blocker must be PASSED, ADVANCED, UNTOUCHED or DEAD.")
                try:
                    rung_count, drifting_count = int(rungs), int(drifting)
                except ValueError as exc:
                    raise Refusal("Tree rungs and DRIFTING count must be integers.") from exc
                if rung_count < 0 or drifting_count < 0:
                    raise Refusal("Tree rungs and DRIFTING count must be non-negative.")
                trees.append(dict(id=identifier(name), blocker=blocker, rungs=rung_count,
                                  drifting_verdicts=drifting_count, grade="U", lenses=0))
            if args.lens_cap < 0:
                raise Refusal("Lens cap must be non-negative.")
            result = rebalance_tree_portfolio(trees, args.lens_cap)
            for tree in trees:
                if tree["id"] in queue.nodes:
                    queue.nodes[tree["id"]]["suspended"] = tree["grade"] == "S"
                    action = {"S": "suspended", "X": "refuted"}.get(tree["grade"], "kept")
                    queue.event(f"{tree['id']} {action} at rung")
            queue.state["portfolio"] = result
            result = dict(action="REBALANCED", **result)
        elif args.command == "tick":
            queue.deliver(args.notify_cmd)
            result = queue.status()
        elif args.command == "status":
            result = queue.status()
        else:
            result = getattr(queue, args.command)(args)
        queue.cancel()
        queue.save()
        queue.sync_claims()
        queue.send_gates()
        return result


def terminate(_signal, _frame):
    raise SystemExit(0)


def watch(args):
    pid = args.queue.resolve() / "tick.pid"
    with (pid.parent / ".tick-lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        signal.signal(signal.SIGTERM, terminate)
        write(pid, f"{os.getpid()}\n")
        try:
            while True:
                status = execute(args)
                if status["action"] == "STOPPED" or (status["action"] == "SOLVED" and not status["impact"]):
                    return
                time.sleep(120)
        finally:
            pid.unlink(missing_ok=True)


def detach(args):
    queue = args.queue.resolve()
    if not (queue / "state.json").is_file():
        raise Refusal(f"Queue has not been initialized: {queue}")
    argv = [sys.executable, "-I", str(Path(__file__).resolve()), "--queue", str(queue), "tick", "--watch"]
    if args.notify_cmd:
        argv += ["--notify-cmd", *args.notify_cmd]
    # The live worker owns .tick-lock and tick.pid. A second start exits on the same lock.
    process = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL, start_new_session=True)
    if process.poll():
        raise Refusal("The tick worker failed to start.")
    return dict(action="TICK_STARTED")


def main():
    args = parser().parse_args()
    global DEFAULT_TZ
    if args.tz:
        DEFAULT_TZ = args.tz
    try:
        if args.command == "tick" and args.watch:
            watch(args)
        elif args.command == "tick" and args.detach:
            print(json.dumps(detach(args)))
        else:
            print(json.dumps(execute(args)))
    except (Refusal, OSError) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
