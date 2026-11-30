# Local solver

Run from the repository root:

```sh
python3 tools/solve/solve.py PROBLEM.md --agent 'claude -p {prompt}' --lenses 6 --hours 8 --run-dir runs/problem
```

The runner initializes one queue, renders role briefs, starts the coordinator, referee, checker, reframer and lenses, and checks the queue every 120 seconds. It restarts exited roles while the run is open, stops every role after checked `SOLVED` or the hours limit, and writes `RUN.md`. Each role log rotates at 50 MB. The agent command is split into argv; `{brief}` receives a path and `{prompt}` receives the rendered brief text.

Run the deterministic demo without an agent account:

```sh
python3 tools/solve/solve.py examples/toy-problem.md --agent stub
```

Example output (paths shortened):

```text
SOLVED: .../runs/toy-problem-<yyyymmdd-hhmmss>/RUN.md
Proof note: .../runs/toy-problem-<yyyymmdd-hhmmss>/PROOF-YYYY-MM-DD.md
```

The stub opens four trees. One blocker dies and its tree is refuted after an independent check. One tree is suspended at the first rung. One advances, and one reaches a checked solution. `RUN.md` lists the trees, their status and the event log. Evidence files and `SEND-CHECKLIST.md` stay in the run directory.

Other argv examples:

```sh
python3 tools/solve/solve.py PROBLEM.md --agent 'codex exec {prompt}'
python3 tools/solve/solve.py PROBLEM.md --agent 'claude -p {brief}' --dry-run
```

The runner uses Python's standard library. Roles need access to the `mathq` command shown in each rendered brief and must write evidence files before reporting verdicts.
