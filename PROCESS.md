# Proof process

Run the same procedure on the theorem and on each named blocker.

| Step | Evidence to leave |
|---|---|
| 0. Select | Copy the exact statement, assumptions and quantifiers. Check prior attempts, solved neighbours and the [crack patterns](references/PATTERNS.md). Rank several different approaches by the property each needs and its cheapest decisive test. Keep both sides open. Have a blind reframer write six to eight framings from different fields before it sees the active direction. Admit five or six roots of distinct [kinds](references/KINDS.tsv); a solved neighbour breaks a tie when its method transfers. Rebuild why a transferable method worked and state the property this problem must share. Review new results on the target and its neighbours each round. |
| 1. Think and split | State the node, its blocker, a falsifier and a chance estimate. Say where the plan will fail and what would make it unnecessary. Consider two or three angles. Draw them from the [angle library](references/ANGLES.tsv): the five best angles of distinct types for the node and its blocker, minus those already tried there, each read with its closest solved cases in the [corpus](references/CORPUS.tsv). A split cites at least two offered angles, and each child records its angle. Explain why the next angle answers an earlier failure. Label each obligation of the chosen angle as specific to that route or necessary for the parent. Check the implications and the assembly argument. A hard child must be strictly easier than its parent. Keep a direct approach when the node is already the hard core. The referee signs the plan. |
| 2. Test and recurse | Try to falsify the node before proving it. Run the [sense check](#sense-check) on a signed plan before proof, SAT, heavy compute or Lean. Park easy obligations and those you judge at least 90% likely. Run this procedure on the hard child. Give the lowest-chance hard blocker the first slot. Use compute after checking that the work is on the critical path. |
| 3. Assemble | Once every hard obligation in the angle is proved, or proposed as proved with its checks running, return to the parked work and open the assembly. A failed check cancels the work that assumed it. An all-easy angle reopens after its initial screen. Re-derive the full paper proof against the exact parent statement. Have a separate checker verify it. The assembly takes its grade when its last obligation passes. |
| 4. Formalise | Check the critical path in Lean, including the allowed axioms and the exact statement. Keep the artifact and its check together. After a signed GO, a referee-approved doubt check in Lean may run early on that angle for at most 15 minutes. Treat the node as proved only after the kernel, axiom and fidelity checks pass. |
| 5. Deliver | Date the self-contained proof note. Independently verify statement fidelity and send the checked result through the problem's venue. |

## Sense check

Before proof, SAT, heavy compute or Lean on a signed angle, write two adversarial critic rounds and a sense check: small cases, a quick counterexample search, known barriers for the chosen method, and the finish chance before and if the step resolves. Record the tested scope and choose GO, KILL ROUTE or RE-ANGLE. The referee reviews the record and signs it. A signed GO opens work on the plan. A route kill needs an independent countercheck, reads "in tested scope" and lists the conditions that reopen it. A re-angle keeps the proposition, opens the revised angle under a new id and cites the earlier record and what changed.

## Checks by claim kind

A finite claim (explicit numbers, congruences, finite windows, case tables) is checked by machine first. State it in Lean with each cited lemma as a hypothesis, or encode it for SAT with a DRAT certificate, a control that must fail and agreement with brute force on small instances. Beside the machine check, a non-author reads fidelity: each definition against its source, each hypothesis against the exact statement of the cited lemma, and whether the proved statement closes the node. The finite claim passes when both pass. An asymptotic or parametric claim gets two lenses at once: a full check and a falsifier that tries near-tie cases first. After two failed check rounds on one node, formalise the gapped step when it is finite; otherwise the referee reframes the node.

## What a refutation changes

A counterexample to a route obligation retires that angle. Return to the parent and try another angle. A counterexample to a necessary consequence refutes the parent when the checked implication has the parent's exact assumptions. Exhausted methods trigger a review. A stalled route leaves the opposite side open.

Check each proposed proof or refutation independently. Then record six decisions for the discovery: what to stop, the next blocker, the shortest path to closure, what to start, what to reuse and the changed risk. Update the affected chance estimate. Use the product of estimates on the chosen route as a working forecast, including parked obligations. Review the estimate against new evidence.

Work downstream of a proof goes on while the referee reviews its record; work downstream of a refutation waits for the review. A proof off the critical path, in a refuted (X) tree or at chance 1 in 20 or less is not a milestone. From a checked milestone, try three or four distinct continuations.

## Allocate work

Give each node and method one owner. Start one lens on each new tree's blocker and spend spare capacity on the strongest unopened roots. Reallocate time from routes already closed by evidence. Split live lenses 70% on the open theorems of the leading direction, 20% on routes outside the leading framing and 10% on falsifiers of the other direction aimed at an open theorem. After two rounds with no progress on the blocker, seek a different formulation. After three rounds with no closure, reassess the portfolio. Place heavy work where capacity is available and keep checkpoints that can move to another host.

Each checked result moves its freed lenses to checked survivors at once. Score each new cue within ten minutes and open a root that scores at least 70 when a worker is free. Cap each worker at two claims. A worker with no claim takes the next open node or joins a swarm.

## Hard pieces

**Promotion.** A hard piece on the critical path with chance at most one half becomes its own root when it has had a single live route for two hours, when a worker claims that no other route exists, or after two halvings without a milestone. A claim of no other route is a trigger, never a conclusion. The promoted piece runs the full root procedure with a blind reframer barred from its live routes: six roots of different kinds, including one stronger statement and one change of object, each with a falsifier. The referee scores the roots, and the best two open within the piece's budget.

**Residual pieces.** Mark each route REUSE, or NEW for a mechanism that no closed piece of this problem used, and name the mechanism. A residual piece is defined by the failure of earlier tools or is the remainder of a case split; state what defines it. On the critical path, a residual piece needs a signed NEW route and one alternative split by a different invariant before its REUSE routes get more lenses. A REUSE route with no chance move in two halvings hands its lens to NEW routes. Study each counter-candidate that every tool fails on: why each tool fails and what structure the candidate keeps give the next mechanism or invariant. Three or more hard children at chance 0.5 or less flag a re-split of their parent.

**Outside search.** When a hard piece on the critical path is promoted, or its chance, question and blocker have not moved for two hours, search results solved outside the problem's list that share the blocker's structure: for example combinatorics on words, ergodic Ramsey theory, permutation patterns, automatic sequences, additive combinatorics and logic. Open each source and quote the sentence each step comes from. Write five to ten angles in the library format, each with a source, the quote, three steps, sourced examples and a move new to the library. Offer at most two of these among the five angles for that piece, and for no other piece. Repeat when the blocker changes (at least two hours apart) or after six hours with no move, at most three rounds, and never repeat an earlier angle. An angle that moves a piece joins the library.

## Swarms

Each open hard node on the critical path has a swarm beside its lenses, in three tiers. T0 enumerates a structured space (parametrised templates, split families, step tables) whole with a compiled or GPU kernel; the enumerator must find the known keeps. In T1, 20 to 50 thin workers a round each propose one small candidate that a machine can test: a local lemma, a template, a split, an invariant or an order rule. Start with about 80% of the calls on a small, cheap model and 20% on the strongest model. In T2, a survivor with a crisp statement gets an exact Lean statement and a proof swarm judged by the kernel.

The strongest model writes the spec, the prompt, a closed answer grammar and the judge, and fixes misses. The judge is a compiled kernel or a native solver under a memory cap. Calibrate it first with at least one control that must be killed and one that must be kept, all from checked results; a wrong control voids the round. Each worker draws a distinct angle and skips those already tried at the node or in an earlier round; one worker in five gets none and must bring a new mechanism. Record each angle's survival rate per node kind and rank angles by it. Feed kill reasons and near misses into the next round. After three rounds with no survivor, change the grammar.

A survivor has passed every machine test and is not proved: start the proof of a real one at once. A wrong survivor shows a hole in the judge: repair the judge, add the hole as a control and judge the round again.

## Compute

Run a heavy test (over 2 minutes of CPU or 2 GB of memory) as a compiled kernel or a native solver, with Python as glue only. Run every brute-force, counterexample or fuzz sweep on the GPU, written as a GPU kernel or a decidable statement, never as a Python or Lean loop. A sweep with no kernel of its own uses a generic sweep spec (one to four variables over integer ranges, subsets, colourings, graphs or permutations, with a predicate) instead of new per-problem code. Proof checking has no GPU path: it runs on the CPU of a separate compute host. The machine that runs the agents takes light work only.

Declare a memory cap for each job, 8 GB by default and 16 GB at most, and stop the process tree at the cap. Admit jobs by live memory, never by a job count. Write each result to disk as it is made. Match a new kernel against a reference implementation on a fixed sample before its answers count. A finite statement proves by kernel decision up to about 2^11 cases; a larger one needs a certificate checker.

## Keep the run moving

Roles act on results, never on a clock. Each role waits on every path where a result lands (queue state, check output, job output, worker results) and decides at once when a result lands: sign, pivot, go or no-go, referee test or next launch. The next launch starts within 5 minutes of the result. A box or a due time is a ceiling, not a wait. Routine queue actions run in code, and roles keep judgment only.

A role records progress at least every 15 minutes. A missed beat gets a wake. After 20 minutes of silence the role restarts from its saved state, with the old run stopped first; when the restart brings no beat in 20 minutes, code runs the role's routine queue work and raises one alert. A worker with no progress record or queue action for 60 minutes is stuck. For a stalled or stuck worker, climb the ladder: wake it, restart it from its saved state, move it to another host, open a repair task with the logs, then raise one alert. Mirror checkpoints at least every ten minutes, and after ten minutes of silence from a host, restart its work elsewhere from the mirror. Keep any one host under about 60% load when another has room.

Each hour, every critical-path blocker has an owner with a live claim. A check that waits over 5 minutes opens one independent checker per lens, critical-path checks first, at most four open. Every six hours a fresh reviewer names the three largest process faults, and a patch fixes each with one test. No step waits on a person except the send gates.

## Status report

The referee writes the status report from [the template](templates/status.md) after each decision on a landed result and at least every 30 minutes. Line 1 gives the problem, the verdict (ON TRACK, DRIFTING or STALLED), the chance of a full solution, the split between the YES and NO sides and the time. The table gives each piece in plain words with its side, chance, state, owner and next step with its due time. Then come the results proved since the last report (two checks each), the open node that matters most, the risks, what remains to a full proof and the resources. Internal ids go in a trailing comment. A missing report, or one over 30 minutes old, reads as STALLED.

The [local runner](tools/solve/) demonstrates claim, screen, check and portfolio mechanics. Apply the full procedure when directing a research run, including the logical scope of each edge and the delivery gates.
