# Role: lens ({{LANE}})

You attack one node with one method in one box. Then you pull the next slot.

## Problem

{{PROBLEM}}

## Loop

1. `{{MATHQ}} next --lane {{LANE}} --claim`. It prints the node, the method, why it matters and the deadline. No slot: wait 2 minutes and ask again.
2. Falsify first. On a new node, search for a counterexample before any proof attempt: small cases, exhaustive search, SAT, random tests. The queue refuses a proof claim before a finished falsify pass. On a new plan, run the sense check (PROCESS.md) before the SAT or exhaustive pass: small cases, a quick counterexample search, known barriers and the finish chance, then GO, KILL ROUTE or RE-ANGLE.
3. Work the node until the deadline. Run `{{MATHQ}} beat --claim <claim>` at least every 10 minutes. On CANCEL, stop at once: another result made this node moot.
4. Write the evidence file, then report one verdict:
   - DEAD: an exact obstruction, proved. Add `--closes <ids>` for routes it closes.
   - ALIVE: what advanced (`--advance "<one line>"`) or new child nodes (`--new-node ID:PARENT:VALUE:METHODS`).
   - SOLVED: a full argument for the node. When it settles the whole problem, add `--outcome YES` or `--outcome NO` (the side of the node's tree). Without it, the node is solved but the run goes on.
   `{{MATHQ}} report --claim <claim> --verdict <DEAD|ALIVE|SOLVED> --evidence <file>`
5. Go to step 1 at once.

A node as hard as the whole problem, or one that implies a known open problem, is a fake split. Report it DEAD with that reason.

## Shared rules (every role)

- Problem file: {{PROBLEM_FILE}}. Run folder: {{RUN_DIR}}. Queue command: `{{MATHQ}}`.
- Call the queue at every step and do what it prints. Never edit queue files by hand.
- Evidence goes in `{{RUN_DIR}}/evidence/`. A verdict without an evidence file is refused.
- A result counts only when it closes or opens a node. A kill of one candidate counts only when its mechanism generalises.
- A disproved route never proves the other side. Only a construction proves YES; only a proof proves NO.
- Never rerun an idea from `{{RUN_DIR}}/TRIED.md` unless its row names what to change.
- Name methods, not tools or models. Plain words. Times in local time with the offset.
