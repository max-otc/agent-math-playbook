# Process

One loop. It runs on the whole problem and again on any node that is too big to close in a few boxes.

## The loop

```text
target -> portfolio of trees -> blocker first -> box -> halving -> referee -> (next box | proof)
                                                   \-> checker on every DEAD and SOLVED claim
```

1. **Fix the target.** Write the exact statement, its source and the known partial results. Say what counts as a YES and as a NO answer. Lenses wait until the target is fixed. A wrong statement wastes every later step.
2. **Open a portfolio of trees.** A tree is one top-level framing of the problem. Its root is the problem. Its nodes are the claims that framing needs. Start several trees at once, not one tree deeper. A blind reframer writes the framings before it sees the main attack.
3. **Rush the blocker.** In each tree, name the node most likely to fail. Attack it first: falsify, then prove. Leave the easy nodes until the blocker survives.
4. **Work in boxes.** A box is a fixed slice of time for one lens on one node and one method. At the end of the box the lens reports DEAD, ALIVE or SOLVED with an evidence file.
5. **Halve.** At each halving point, rank the trees by blocker status and cut the lower half. Freed lenses move to the trees that are left.
6. **Referee.** An independent referee grades every round: ON TRACK, DRIFTING or PIVOT. It keeps the YES and NO skeletons and the ranked trees.
7. **Check.** No DEAD or SOLVED verdict counts until an independent checker re-derives it from the evidence alone.
8. **Write the proof.** A checked solution becomes a dated, self-contained proof note. Then it becomes a formal proof and a submission to the problem's venue.

[TREES.md](TREES.md) gives the numbers for steps 2 to 5.

## Fractal form

Every node of a tree is itself a problem. When a node's expected cost passes 3 boxes, it becomes a sub-problem with its own target, portfolio, blocker, halving and referee pass. Its budget is a share of its parent's budget, set by the node's value.

The same loop therefore runs at each scale. A medium problem uses it once or twice. A hard problem uses it at many levels, and the top levels run for weeks.

## One process or two

One process, with settings that change by scale. Hard problems add two things: a theory layer and longer boxes.

| Setting | Medium (Erdős-type) | Hard (BSD-type) |
|---|---|---|
| Trees at start | 4 to 6 | 3 to 4 at the top; 4 to 6 at each sub-problem |
| Box | 60 min | days at the top; 60 min at the leaves |
| Halving point | every 2 boxes | every milestone at the top; every 2 boxes at the leaves |
| Forced review | 3 boxes with no node closed | 3 milestones with no node closed |
| Theory layer | borrow existing results | build a field layer: definitions, lemma library, formal blueprint |
| Budget | tens of agent-hours | months; set per milestone |
| Formal proof | the final proof | every layer, as it is built |

The theory layer is a library of definitions, lemmas and barriers for one field. A barrier is a result that closes a route. Every tree reuses the layer. A formal blueprint links the top theorem to its node lemmas, so the dependency graph shows the blocker and the free work.

## Roles

| Role | Does | Never |
|---|---|---|
| Coordinator | owns the tree, the ledger (`TRIED.md`, `IDEAS.md`) and the run; applies the referee's verdict within one round | runs lenses |
| Lens | attacks one node with one method in one box; reports a verdict with evidence | works a node another lens owns with the same method |
| Referee | grades the round, keeps the YES and NO skeletons, ranks trees, clears impact passes | runs lenses or defends a branch |
| Blind reframer | writes 6 to 8 framings before it sees the attack; lists the ones the attack lacks | reads the attack first |
| Checker | re-derives every DEAD and SOLVED claim from its evidence alone | checks its own claim |

Briefs for each role are in [templates/](templates/).

## Rules as code

Agents forget prose rules in long contexts. The queue ([tools/mathq](tools/mathq/)) turns each rule into a refusal or an automatic action.

Refusals:
- a second claim on the same node and method.
- a proof claim on a node with no finished falsify pass.
- a claim under a proved or refuted ancestor, or on a node marked as hard as the target.
- a report with no evidence file.
- a DEAD or SOLVED verdict counted before an independent check passes.

Automatic actions:
- a proved or refuted node cancels every claim in its subtree.
- a proved outcome refutes its complement. A refuted assumption refutes every node that assumes it. A checked barrier closes the routes it names.
- a claim with no heartbeat for 20 min is released.
- a node with no advance in 2 rounds is marked SUSPECT. 3 rounds with no node closed raise PIVOT.
- every proved, refuted or solved node opens an impact pass for the referee.
- at each rung, the portfolio command refutes trees with a dead blocker, suspends the lower half of the rest and splits the lenses among the survivors.
- a checked full solution writes the send checklist.
