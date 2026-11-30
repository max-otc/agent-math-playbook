# Contributing

Three kinds of contribution help most: a strategy with evidence, a run report, and a fix to the tools.

## Add or change a strategy

1. Open a pull request that edits [STRATEGIES.md](STRATEGIES.md). Use the entry format below.
2. Give evidence. A strategy without evidence goes in as `proposed`.
3. One strategy per pull request.

Entry format:

```markdown
### <Name>
- When: <the situation where it applies>
- How: <the steps, 2 to 5 lines>
- Cost: <agent-hours or boxes, and what it displaces>
- Evidence: <level> <links: papers, project pages, run reports>
- Status: proposed | supported | standard
```

Evidence levels:

| Level | Meaning |
|---|---|
| E1 | one run or one published anecdote |
| E2 | three or more runs, or one documented project at scale |
| E3 | a measured comparison: the same problems run with and without the strategy |

A strategy moves to `supported` at E2 and to `standard` at E3.

## Report a run

Copy [docs/run-report.md](docs/run-report.md) to `reports/<yyyy-mm-dd>-<problem>.md` and fill it in. Failed runs are as useful as solved ones: say which trees you opened, which you cut, why, and what it cost.

Do not publish lemmas, candidates or partial results of a problem you still attack. Report the process numbers now and the mathematics after a solution is public.

## Change the tools

- Tools use the Python standard library only.
- One test per behaviour. Run `python3 -m unittest discover -s tools/mathq` and `python3 -m unittest discover -s tools/solve` before you open the pull request.
- Comments state what the code does.

## Writing

Short sentences. Plain words. One idea per paragraph. Name methods, not products or models.
