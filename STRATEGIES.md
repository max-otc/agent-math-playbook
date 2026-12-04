# Strategies

Each entry gives when to use it, how, what it costs, and the evidence for it. [CONTRIBUTING.md](CONTRIBUTING.md) defines the evidence levels (E1 to E3) and the status words. Numbers come from the cited source and apply to that source only.

This file covers how to run an attack. The mathematical first moves (53 roots, with priors and Lean templates) are in [references/ROOTS.md](references/ROOTS.md); [scripts/selector.py](scripts/selector.py) ranks them for a given statement.

## Allocation

### Tree portfolio, blocker first, halving
- When: from the first hour of any problem with more than one plausible framing.
- How: open 4 trees at once. Give each tree's first box to its blocker. Halve at every rung and move freed lenses to the survivors. Rules in [TREES.md](TREES.md).
- Cost: the first rung spends 4 trees' worth of boxes. It saves the cost of a deep wrong tree.
- Evidence: E2. A hybrid formal prover selects a promising action, then attacks its hardest subgoal first [S8]. Polymath8 moved effort to the estimate that limited the bound and cut the prime gap bound from 70,000,000 to 4,680 in 3 months [S1]. Successive halving and Hyperband give the halving rule (Jamieson and Talwalkar 2016; Li et al. 2018).
- Status: supported.

### One owner per task
- When: two or more agents work the same problem.
- How: agents pull slots from one queue. A slot is a node and a method. A second claim on the same slot is refused. A closed node cancels its subtree, and freed agents pull the next slot.
- Cost: one queue process and a heartbeat per agent.
- Evidence: E2. The Equational Theories Project gave each task one claimant. More than 50 contributors settled 22,028,942 implications [S3]. In the PFR formalisation, about 20 volunteers worked from the blueprint's dependency graph and finished in three weeks [S5].
- Status: supported.

### Automate the cheap cases first
- When: the problem splits into many similar cases.
- How: run cheap automatic methods over every case. Send only the cases they leave to the strong lenses.
- Cost: compute for the sweep. It saves strong-lens time on easy cases.
- Evidence: E2. In the Equational Theories Project, cheap methods left fewer than 1,000 implications for the hard methods [S4].
- Status: supported.

### Bounded attempts
- When: every box.
- How: cap each attempt by time or calls. A box that ends with no verdict is unresolved. It is not a refutation, and the node stays open.
- Cost: none.
- Evidence: E2. A lab's proof agents cap each episode at 5 prover queries and 90 edits, and typically run 400 simulations per subgoal [S10].
- Status: supported.

### Leap routes keep their place
- When: a route's answer must be a uniform statement that no case computation yields: a limit or compactness argument, a change of object, an extremal or minimal counterexample.
- How: mark the route a leap. It keeps one lens through its first three rungs and one owner through its first 3 hours, whatever its score or rank. While the case computation moves no chance, it gets more rungs. After that it is ranked like the rest.
- Cost: one lens per leap route for three rungs.
- Evidence: E1. In one attack, a limit route sat at zero effort for 60 hours under a score bar while finite work ran, and an outside limit argument solved the problem. On a frozen replay of 21 decision points, the rule left ranking accuracy unchanged (0.67 before and after).
- Status: proposed.

## Framing

### Blind reframing
- When: at the start, and whenever the referee writes DRIFTING twice in a row.
- How: one agent that has not seen the attack writes 6 to 8 framings from different fields and ranks them. Then it lists the ones the attack lacks. Each missing framing becomes a new tree.
- Cost: one agent for one or two boxes.
- Evidence: E1. It counters anchoring: a tree grows from its first framing and never tests the others. A lab's proof agents keep a pool of valid sketches and pick from the 64 best rated, for the same reason [S10].
- Status: proposed.

### Transform before you abandon
- When: a blocker stalls but is not refuted.
- How: specialise, generalise, drop a condition, work backwards, or solve an auxiliary problem (Pólya 1945). The transformed problem is a new tree. The old evidence stays.
- Cost: one box per transform.
- Evidence: E2. A classical heuristic (Pólya 1945). A first-hand research report found the obstruction, kept the construction and proved a weaker bound [S12].
- Status: supported.

### Cornering
- When: the core node resists every lens for 2 rounds.
- How: run special cases of the core beside the main attack: small parameters, extra structure, a weaker conclusion. Map each result back to the core and ask which part of the argument survives.
- Cost: cheap lenses. They do not displace the strongest lens on the core.
- Evidence: E1.
- Status: proposed.

### Suspend, do not delete
- When: a tree is cut without a refutation.
- How: save its reductions and checked lemmas. Reopen it when a new tool or theorem appears.
- Cost: storage.
- Evidence: E2. Polymath5 stalled in 2010. The 2015 solution reused its reductions together with new results on multiplicative functions [S2].
- Status: supported.

## Verification

### Falsify first
- When: every new node, before any proof attempt.
- How: search for a counterexample: small cases, exhaustive search, SAT, random tests. The queue refuses a proof claim before a finished falsify pass.
- Cost: minutes per node. It saves proof attempts on false claims.
- Evidence: E2. Counterexamples expose hidden lemmas and should edit the proof (Lakatos 1976). A hybrid formal prover tries the negation of a goal [S8].
- Status: supported.

### Independent checker, statement first
- When: every DEAD and SOLVED verdict.
- How: a different agent re-derives the claim from the evidence file alone and re-runs every script and formal proof. It first checks that the statement proved is the statement claimed. A FAIL names the gap.
- Cost: about one box per claim.
- Evidence: E2. In a 100-agent swarm experiment, 37 results were valid and then 34 false results were accepted in 27 minutes. Compiled proofs did not keep the meaning of the theorem [S11].
- Status: supported.

### Literature first
- When: before any attack, and once per round by the referee.
- How: search for an existing solution, a counterexample, or a theorem that implies the statement. Read the problem's own page and its discussion.
- Cost: one box.
- Evidence: E2. The community register of AI contributions to Erdős problems separates new solutions from solutions found in the existing literature [S9].
- Status: supported.

## Theory

### Field layer and formal blueprint
- When: hard problems, and any field where several trees need the same definitions and lemmas.
- How: build a library of definitions, lemmas and barriers for the field. A formal blueprint links the top theorem to its node lemmas. The dependency graph then shows the blocker and the free work.
- Cost: high at first. Every later tree and problem reuses it.
- Evidence: E2. PFR: about 20 volunteers, 3 weeks [S5]. Carleson: a 30-page proof became a 120-page blueprint [S7]. Fermat's Last Theorem: a multi-year blueprint split into independent parts [S6].
- Status: supported.

### Reverse-engineer recent solves
- When: at the pick stage and each referee round.
- How: for each recent solve near the target, rebuild why the method worked and what it ruled out. Predict what its authors try next. Seed the ideas list and the skeleton with it.
- Cost: one box per solve.
- Evidence: E1.
- Status: proposed.

## Sources

Projects and labs:

- [S1] Polymath, The "bounded gaps between primes" Polymath project: a retrospective (2014). https://arxiv.org/abs/1409.8361
- [S2] Gowers, EDP28: problem solved by Terence Tao (2015). https://gowers.wordpress.com/2015/09/20/edp28-problem-solved-by-terence-tao/
- [S3] The Equational Theories Project, final report (2025). https://arxiv.org/abs/2512.07087
- [S4] Tao, The Equational Theories Project: advancing collaborative mathematical research at scale (2025). https://terrytao.wordpress.com/2025/12/09/the-equational-theories-project-advancing-collaborative-mathematical-research-at-scale/
- [S5] Tao, talk slides on the PFR formalisation (2024). https://terrytao.wordpress.com/wp-content/uploads/2024/04/pfr.pdf
- [S6] Fermat's Last Theorem project blueprint, introduction. https://imperialcollegelondon.github.io/FLT/blueprint/sect0001.html
- [S7] van Doorn, Carleson project talk (2025). https://florisvandoorn.com/talks/carleson2504.pdf
- [S8] A hybrid formal prover, methods sections 2.1-2.2 (2025). https://arxiv.org/abs/2510.01346
- [S9] Community register of AI contributions to Erdős problems. https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems
- [S10] Evolutionary proof agents, methods A.1 (2026). https://arxiv.org/abs/2605.22763
- [S11] Research-swarm failure experiment, sections 2-3 (2026). https://arxiv.org/abs/2609.04170
- [S12] Tao, New Nikodym set constructions over finite fields (2025). https://terrytao.wordpress.com/2025/11/12/new-nikodym-set-constructions-over-finite-fields/

Theory sources: [TREES.md](TREES.md#sources).
