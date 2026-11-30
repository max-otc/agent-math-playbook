# mathq

`mathq` is a standard-library proof-queue CLI. A queue records a verified target, worker claims, evidence, independent checks, branch cuts, notices and proof publication gates.

## Start in 60 seconds

Run from the repository root. This example uses a fake problem and temporary files.

```sh
Q="$(mktemp -d)/queue"
mkdir -p "$(dirname "$Q")"
printf 'Fake target statement.\n' > "$(dirname "$Q")/target.md"
printf 'Candidate evidence.\n' > "$(dirname "$Q")/proof.md"
printf 'Independent derivation.\n' > "$(dirname "$Q")/check.md"
python3 tools/mathq/mathq.py --queue "$Q" init --problem 'A fake finite construction problem' --lane 'worker:worker:*' --lane 'referee:referee:' --lane 'checker:checker:'
python3 tools/mathq/mathq.py --queue "$Q" target --lane referee --evidence "$(dirname "$Q")/target.md"
python3 tools/mathq/mathq.py --queue "$Q" add --lane referee --node hinge --parent YES --kind HINGE --outcomes construction,no-construction --methods '' --value 95
CLAIM="$(python3 tools/mathq/mathq.py --queue "$Q" next --lane worker --node construction --method falsify --claim | python3 -c 'import json,sys; print(json.load(sys.stdin)["claim"])')"
python3 tools/mathq/mathq.py --queue "$Q" report --claim "$CLAIM" --verdict SOLVED --outcome YES --evidence "$(dirname "$Q")/proof.md"
CHECK="$(python3 tools/mathq/mathq.py --queue "$Q" next --lane checker --node construction --method check-1 --claim | python3 -c 'import json,sys; print(json.load(sys.stdin)["claim"])')"
python3 tools/mathq/mathq.py --queue "$Q" report --claim "$CHECK" --verdict PASS --evidence "$(dirname "$Q")/check.md"
python3 tools/mathq/mathq.py --queue "$Q" tick
python3 tools/mathq/mathq.py --queue "$Q" status
```

Example output (paths shortened to `/tmp/example`, long lines cut with `...`):

```text
{"action": "INITIALIZED", "queue": "/tmp/example/queue", "lanes": ["worker", "referee", "checker"]}
{"action": "TARGET_VERIFIED", "evidence": {"path": "/tmp/example/target.md", "sha256": "..."}}
{"action": "ADDED", "nodes": ["hinge", "construction", "no-construction"]}
{"action": "PENDING", "check": "check-1"}
{"action": "RECORDED", "verdict": "PASS"}
{"id": "impact-2", "target": "referee", "message": "impact-2: complete the impact pass and acknowledge re-scoring for YES.", ...}
{"id": "solved:parent", "target": "parent", "message": "Checked full solution for A fake finite construction problem. Apply the send gates in /tmp/example.", ...}
{"problem": "A fake finite construction problem", "target": {...}, "action": "SOLVED", ...}
{"problem": "A fake finite construction problem", "target": {...}, "action": "SOLVED", ...}
```

The two `next --claim` calls print into shell variables. `tick` prints each notice, then the status; `status` prints the status again.

The queue path and claim IDs vary per run. The tick writes notices to `$Q/notices.jsonl` and prints each delivered notice.

## Queue steps

- `init` creates the queue and starter routes. Register worker streams with `--lane NAME:ROLE:METHODS`.
- `target` records the target statement and its file hash. Workers wait until this is set.
- `add` creates AND or OR nodes, or a HINGE with exactly two complementary children. A child can declare assumptions and a priority.
- `next --claim` atomically claims an available node and method. `beat` renews a claim; `release` returns it.
- `report` requires non-empty evidence. DEAD and SOLVED remain pending until a distinct checker report passes. ALIVE can advance a node or add child nodes.
- `tick` expires claims, updates notices and prints pending notices. `tick --detach` runs it every two minutes. `--notify-cmd` passes an argv template to a user-selected runner; placeholders are `{message}`, `{target}`, `{queue}` and `{notice}`. No shell is used.
- `status` shows the target, owners, open slots, stuck nodes, impact checks and recent events.
- `portfolio --lens-cap N --tree ID:BLOCKER:RUNGS:DRIFTING` applies the tree rules at a rung. BLOCKER is `PASSED`, `ADVANCED`, `UNTOUCHED` or `DEAD`. A dead blocker refutes its tree (grade X). The other trees are ranked by blocker status, and the upper half is kept, at least 2. A tree with 0 rungs completed is never cut for lack of progress. A halving cut grades a tree S (suspended, not refuted). The lens cap is split among the survivors. Two `DRIFTING` referee verdicts across live trees add a `Start a blind reframer.` notice. Fewer than 2 survivors add an `Open a new tree` notice.

Timestamps use the local timezone. Set `MATHQ_TZ` or pass `--tz Area/City` to use an IANA timezone. Notices are stored in the queue directory. A checked solution creates `PROOF-YYYY-MM-DD.md` and `SEND-CHECKLIST.md` with independent statement, formal-kernel, dated-note and venue-publication gates.

Example: `python3 tools/mathq/mathq.py --queue "$Q" portfolio --lane referee --lens-cap 10 --tree a:DEAD:1:0 --tree b:DEAD:1:0 --tree c:DEAD:1:0 --tree d:ADVANCED:1:1 --tree e:PASSED:1:1` refutes three trees and gives five lenses to each survivor.
