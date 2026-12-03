# agent-math-playbook

A process and tools for AI agents that attack open math problems. The agents run several proof trees at once and attack each tree's weakest claim first. They cut the trees that stop paying. No result counts until an independent checker re-derives it.

```mermaid
flowchart LR
  P[Problem] --> T[Fix the target]
  T --> R[Blind reframer: 6-8 framings]
  R --> F[Portfolio: 4 trees]
  F --> B[Blocker first: falsify, then prove]
  B --> C[Checker re-derives every DEAD and SOLVED]
  C --> H{Halving: rank trees}
  H -- lower half --> X[Cut]
  H -- upper half --> B
  H --> REF[Referee: ON TRACK / DRIFTING / PIVOT]
  REF -- DRIFTING twice --> R
  C -- checked SOLVED --> PR[Proof note and formal proof]
```

## Goal

1. **Now: solve alone, locally.** Give it a math problem and it works by itself, end to end, with no human in the loop. It fixes the target, builds the trees, attacks, referees, checks and writes the proof. Medium problems (Erdős-type) are the proving ground. If it cannot solve those alone and locally, scaling out makes no sense.
2. **Later: many operators.** Orchestrate agents that other people run. Examples: a shared open-problem site, or one very large problem split into parts for many contributors. This stage starts only after goal 1 works.

## Who it is for

- People who run AI agents on open problems and want a process that does not stall in one framing.
- Researchers who want a disciplined record of what was tried, what was cut and why.
- Contributors with a strategy and the evidence for it.

## 60-second start

Python 3.9 or later. No other dependency.

```sh
git clone https://github.com/max-otc/agent-math-playbook
cd agent-math-playbook
python3 tools/solve/solve.py examples/toy-problem.md --agent stub
```

The stub agent plays every role through the queue and does no mathematics. It shows the whole loop in under 60 s and calls no model. It opens four demo trees: one is refuted after an independent check, one is suspended at the first halving rung, one advances, and one reaches a checked solution. The command prints the paths of `RUN.md` (trees, status, event log) and the dated proof note, both in a new folder under `runs/`. Both files say that the run is simulated.

A real run uses any agent command line that takes a prompt:

```sh
python3 tools/solve/solve.py my-problem.md --agent "claude -p {prompt}" --lenses 6 --hours 8
python3 tools/solve/solve.py my-problem.md --agent "codex exec {prompt}" --lenses 6 --hours 8
```

`my-problem.md` is a Markdown file. Its first line is the title. Then give the exact statement, its source and what is known. Each role gets the file in its brief.

The agent command must let the agent run shell commands and write files in the run folder, with no prompt for approval: each role calls the queue and writes evidence files. Details: [tools/solve](tools/solve/).

## How it works

| File | Content |
|---|---|
| [PROCESS.md](PROCESS.md) | the recursive proof procedure, from the first blocker to a checked result |
| [TREES.md](TREES.md) | when to start a tree, rush its blocker, kill it, or switch, with numbers |
| [STRATEGIES.md](STRATEGIES.md) | the strategy catalogue: when, how, cost, evidence |
| [references/ROOTS.md](references/ROOTS.md) | the strategy library: 53 first moves for a problem, each with its first split, cheap test, blocker, cost and Lean template; priors from the first moves of 115 resolved Erdős problems ([roots.tsv](references/roots.tsv)) |
| [references/ANGLES.tsv](references/ANGLES.tsv) | the angle library: 193 moves for one node of a tree, of 19 angle types, each with its triggers, steps, cheap test, failure signs and sourced examples |
| [references/CORPUS.tsv](references/CORPUS.tsv) | 1,353 solved hard problems from many fields, 1901 to 2025, each with the move that cracked it |
| [references/PATTERNS.md](references/PATTERNS.md) | how Erdős problems cracked from May to November 2026, and the 19 general kinds of root ([KINDS.tsv](references/KINDS.tsv)) |
| [scripts/selector.py](scripts/selector.py) | ranks the library's first moves for a problem statement: `python3 scripts/selector.py select --file my-problem.md` |
| [templates/](templates/) | role briefs: coordinator, lens, referee, blind reframer, checker; the status report |
| [tools/mathq](tools/mathq/) | the proof queue: claims, verdicts, checks, cuts |
| [tools/solve](tools/solve/) | the one-command local run |
| [CONTRIBUTING.md](CONTRIBUTING.md) | how to add a strategy, report a run or fix a tool |

## Contributing

Add a strategy with its evidence, report a run (solved or not), or fix a tool. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Roadmap

| Stage | Bar | Status |
|---|---|---|
| 1a. Replay | Solve 10 medium problems whose solutions were published after the agent's training cutoff, with no human step. | open |
| 1b. Open problems | Solve 3 open medium problems end to end with no human step. Each proof passes a formal check (no `sorry`, standard axioms) and is accepted by the problem's maintainers. | open: 0 of 3 |
| 2. Many operators | One problem whose checked nodes come from at least 5 independent operators through a shared queue, with checkers independent of the authors. | starts after 1b |

Goal 1 is done when stage 1b is met. Each solved problem gets a run report in [reports/](reports/) and a case study in [docs/case-studies.md](docs/case-studies.md) once its solution is public.

## License

Apache-2.0. See [LICENSE](LICENSE).
