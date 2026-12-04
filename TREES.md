# Trees: when to start, rush, kill and switch

Two errors cost the most. A wrong tree spends the budget on a framing that cannot work. Too long in a tree spends it on a framing that has stopped paying. The rules below set when to open a tree, what to attack first, when to cut it, and when to move.

The theory gives the shape of each rule, not its constants. The constants are defaults from early runs on medium problems. A run that beats them is a contribution: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Terms

| Term | Meaning |
|---|---|
| Tree | one top-level framing of the problem; its nodes are the claims that framing needs |
| Blocker | the node of a tree most likely to fail, per unit of cost |
| Box | one lens on one node with one method for a fixed time (default 60 min) |
| Rung | a halving point: trees are ranked and the lower half is cut (default every 2 boxes) |
| Index | `p * V / c`: chance the tree settles the problem, times the value of the result, over the cost of its next box |

## Start a tree

1. **At the start**, the blind reframer writes 6 to 8 framings. Rank them by index. Open the top 4 as trees.
2. **Open another tree** when any of these holds:
   - fewer than 2 trees are live.
   - the referee writes DRIFTING twice in a row. The reframer runs again, and each framing the attack lacks becomes a tree.
   - an unopened framing has a higher index than the best live tree's next box. This is Weitzman's rule: open the box with the highest reservation value. Stop when the best result in hand beats every unopened box.
   - a checked obstruction suggests a framing that gets around it.
3. **Never open** a tree whose root is as hard as the target, or one that implies a known open problem.

## Rush the blocker

1. The first box of every tree goes to its blocker: falsify first (counterexample search), then prove.
2. Order inside a tree:
   - claims that must all hold (AND): attack in decreasing order of `q / c`, where `q` is the chance the claim fails.
   - alternative routes where one suffices (OR): try in decreasing order of `p / c`, where `p` is the chance the route works.
   For independent steps this order gives the lowest expected cost of a verdict. Simon and Kadane (1975) prove it for alternatives, Barnett (1983) for AND and OR nodes.
3. Easy nodes wait until the blocker survives. Exception: a lemma that every tree needs goes to a cheap, checked worker at once.

## Kill a tree

1. **Blocker dead.** A checked DEAD verdict on the blocker refutes the tree and cancels every claim in it. A counterexample can suggest a repaired statement that is still strong enough. That repair is a new tree (Lakatos: incorporate the lemma, do not bar the monster).
2. **Halving.** At each rung, rank the live trees: blocker passed, then advanced (a node closed or opened), then untouched, then blocker dead. Keep the upper half, at least 2 trees. Freed lenses move to the survivors.
3. **Protect slow starters.** In its first rung, a tree is cut only for a dead blocker. Lack of progress is not enough (Hyperband keeps patient brackets for this reason).
4. **Leap routes.** A route is a leap when its answer must be a uniform statement that no case computation yields: a limit or compactness argument, a change of object, an extremal or minimal counterexample. It keeps one lens through its first three rungs, whatever its rank, and gets more rungs while the case computation moves no chance. After that it is ranked like the rest.
5. **Sunk cost does not count.** Boxes already spent never raise a tree's rank.
6. **A timeout is not a refutation.** A box that ends with no verdict leaves the node open. Only a proved obstruction kills a node.

## Maximum time in a tree

| Signal | Action |
|---|---|
| a node with no advance in 2 boxes | SUSPECT: split it differently or reframe it |
| 3 rounds with no node closed in the tree | forced review (PIVOT): the referee cuts or reframes the tree |
| index below another tree's or framing's index | switch (next section) |

Each box with no result lowers the tree's chance. Let `p` be the prior chance and `d` the chance that one box resolves the blocker if the framing is right. After a fruitless box, `p <- p(1 - d) / (1 - p d)` (Bayesian search, Koopman). With `p = 0.30` and `d = 0.25`:

| Fruitless boxes | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Chance | 0.30 | 0.24 | 0.19 | 0.15 | 0.12 |

## Switch

1. Triggers: a higher index elsewhere, a PIVOT, or a halving cut.
2. Before the move, write the attempt and its obstruction to `TRIED.md`. A checked obstruction becomes a barrier lemma that later trees can use.
3. Prefer a transformed problem to a blank one (Pólya): specialise, generalise, drop a condition, work backwards, or solve an auxiliary problem. The transformed problem is a new tree.
4. Suspend, do not delete. Keep the reductions of a cut tree and reopen it when a new tool appears. Polymath5 stalled in 2010, and the 2015 solution reused its reductions.

## Budget by problem size

- **Per node.** A node's budget is a share of its parent's budget, set by its value. A node whose expected cost passes 3 boxes becomes a sub-problem with its own portfolio ([PROCESS.md](PROCESS.md), fractal form).
- **Medium problem, example.** 8 lenses, 4 trees, 60-min boxes, a rung every 2 boxes. Hours 0 to 2: 2 lenses per tree. Hour 2: keep 2 trees, 4 lenses each. Hour 4: keep the best 2 trees, or open a new framing if one tree is dead.
- **Unknown signal speed.** Some trees show their value early, some late. When you cannot tell which, run two brackets (Hyperband). The aggressive bracket has many trees and halves every 2 boxes. The patient bracket has 2 trees and no halving for 6 boxes. Split lenses 2 to 1.
- **Doubling.** Start with a small total budget. When it runs out and the referee rates the run ON TRACK, double it. Otherwise stop and write the run report.
- **Hard problem.** The same rules apply at every level. At the top, a box is a milestone (days to weeks) and a rung is a milestone review. Theory building (a field layer and a formal blueprint) is a tree of its own. Its value is the number of trees it unblocks.

## Sources

- Simon, H. A. and Kadane, J. B. (1975). Optimal problem-solving search: all-or-none solutions. *Artificial Intelligence* 6(3), 235-247.
- Barnett, J. A. (1983). Optimal searches from AND and OR nodes. *Proceedings of IJCAI-83*.
- Weitzman, M. L. (1979). Optimal search for the best alternative. *Econometrica* 47(3), 641-654.
- Koopman, B. O. (1953). The optimum distribution of effort. *Operations Research* 1(2), 52-63.
- Jamieson, K. and Talwalkar, A. (2016). Non-stochastic best arm identification and hyperparameter optimization. *AISTATS*.
- Li, L. et al. (2018). Hyperband: a novel bandit-based approach to hyperparameter optimization. *JMLR* 18(185).
- Kocsis, L. and Szepesvári, C. (2006). Bandit based Monte-Carlo planning. *ECML*.
- Auer, P., Cesa-Bianchi, N. and Fischer, P. (2002). Finite-time analysis of the multiarmed bandit problem. *Machine Learning* 47, 235-256.
- Pólya, G. (1945). *How to Solve It*. Princeton University Press.
- Lakatos, I. (1976). *Proofs and Refutations*. Cambridge University Press.
