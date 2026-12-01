# Root library: global attack strategies for the first split

53 roots. Each is a first move for an open problem: when it applies, the split it makes, a cheap first test, the usual blocker, cost, solved examples, a prior and the Lean template that carries it. Priors come from the starting moves of 115 resolved Erdős problems.

## Use

- Pick: `python3 scripts/selector.py select --file examples/toy-problem.md --exclude <ids already running> --top 6`. It tags the shape, lists every root whose tags meet it, and ranks by prior x cost factor (cost 1 = 1.0 to cost 5 = 0.4).
- Run LIT-SWEEP before the selector; then exclude it.
- A new root from a blind reframe: `scripts/selector.py add ...`. A tree's result: `scripts/selector.py outcome --id X --problem P --result win|partial|dead|open`. Own results move the prior: (prior x 5 + wins) / (5 + tries).

## How recent Erdős solves started

First move = the first split or strategy, not the whole proof. The 14 most recent solves on record:

| first move | solves | problems |
|---|---|---|
| EXPLICIT-ALG | 4 | #1182 #906 #670 #97 |
| DOUBLE-COUNT | 2 | #643 #14 |
| CRT-COVER | 1 | #1139 |
| EXTREMAL | 1 | #742 |
| LIFT-ITERATE | 1 | #479 |
| CHANGE-OBJECT | 1 | #473 |
| STRENGTHEN-IND | 1 | #111 |
| GENERALISE | 1 | #701 |
| SEARCH-SAT | 1 | #307 |
| LIT-SWEEP | 1 | #1110 |

Direction: construct 8, bound 4, reframe 1, literature 1. Building the object came first in 8 of 14.

All 115 solves on record. 32 rows rest on an unread method (mostly AI-assisted solves tagged ELEMENTARY); they count half in the priors.

| first move | solves |
|---|---|
| LIT-SWEEP | 39 |
| ELEMENTARY | 22 |
| PROOF-MINING | 10 |
| CHANGE-OBJECT | 9 |
| EXPLICIT-ALG | 9 |
| ANALYTIC-NT | 6 |
| FOURIER | 3 |
| SEARCH-SAT | 3 |
| SIEVE | 2 |
| DOUBLE-COUNT | 2 |
| STRENGTHEN-IND | 2 |
| GENERALISE | 2 |
| RAMSEY | 2 |
| PROB | 1 |
| LIFT-ITERATE | 1 |
| EXTREMAL | 1 |
| CRT-COVER | 1 |

Older solves lean on the literature; recent ones on construction. Per-root solve lists: column `first_move` in [roots.tsv](roots.tsv).

## Roots

| id | name | applies when | cost | prior | first move in |
|---|---|---|---|---|---|
| LIT-SWEEP | Literature sweep for solution or variant | Problem is listed open but may be solved, solved in disguise, or a special case of a known theorem | 1 | 0.346 | 39/115 |
| ELEMENTARY | Short counting or construction argument | Small statement where a direct construction, an inequality chain or a short count suffices; often reached after a good reformulation | 1 | 0.110 | 22/115 |
| PROOF-MINING | Mine the proof of a neighbour (Lakatos) | A near statement has a known proof; find exactly which property it uses, then relax or replace it; lemma-incorporation and proof-generated concepts | 3 | 0.091 | 10/115 |
| EXPLICIT-ALG | Algebraic and explicit constructions | Lower bound or existence by a structured example: finite fields, Cayley graphs, digits, substitutions, polynomials | 3 | 0.088 | 9/115 |
| CHANGE-OBJECT | Reformulate in another object | Same statement has an equivalent form in another group, field, dual, complement, graph, polynomial or continuous setting where tools exist | 3 | 0.078 | 9/115 |
| ANALYTIC-NT | Exponential sums, L-functions, analytic number theory | Additive problem in primes or integers; counts by circle method; correlation of multiplicative functions; zero-free region input | 4 | 0.058 | 6/115 |
| FOURIER | Fourier analysis, circle method, Gowers norms, transference | Count solutions of a linear equation in a dense or arithmetic set; need pseudorandomness vs structure split | 3 | 0.030 | 3/115 |
| SEARCH-SAT | Computer search, SAT/ILP/SMT, local search, evolutionary program search, then formal check | Finite-parameter claim or a bound where a witness or a refutation lives in a bounded search space | 2 | 0.030 | 3/115 |
| DOUBLE-COUNT | Double counting | Relation between two finite sets; count pairs two ways to bound a size or force a coincidence | 1 | 0.021 | 2/115 |
| SIEVE | Sieve methods | Primes or almost-primes in a sparse set, gaps, tuples, counting integers with no small prime factor | 4 | 0.021 | 2/115 |
| PROB | Probabilistic method: first moment, second moment, alterations | Show a structure exists by showing a random object has it with positive probability; bound a count or threshold by expectation and variance | 2 | 0.019 | 1/115 |
| GENERALISE | Inventor's paradox: prove a more general statement | Direct attack has too many coincidences; a bigger class has cleaner structure or a stronger induction hypothesis | 3 | 0.017 | 2/115 |
| STRENGTHEN-IND | Strengthen the statement so induction closes | Natural induction fails because the hypothesis for n is too weak to yield n+1 | 3 | 0.017 | 2/115 |
| EXTREMAL | Extremal principle and criticality | Statement is about a finite or well-ordered structure; take a minimal or maximal counterexample or object | 2 | 0.012 | 1/115 |
| ABSORB | Absorption method (including iterative absorption) | Exact result (perfect matching, Hamilton cycle, design) where an almost-perfect structure is easy by nibble or regularity | 4 | 0.010 | 0/115 |
| AUX-PROBLEM | Auxiliary or related solved problem | A neighbouring problem is solved, or the unknown resembles a known one; reuse its result or method | 2 | 0.010 | 0/115 |
| COMPACTNESS | Compactness: Konig lemma, compactness theorem, Tychonoff, Rado selection | Infinite statement follows from every finite sub-case; or a finite bound exists because a limit object cannot avoid the pattern | 1 | 0.010 | 0/115 |
| CONTAINERS | Hypergraph containers | Count or bound independent sets in a hypergraph (H-free graphs, sum-free sets, AP-free sets) or transfer an extremal result to sparse random sets | 4 | 0.010 | 0/115 |
| COUNTEREX-FIRST | Look for a counterexample first | Statement is open either way, or proofs keep failing at the same point (Lakatos refutation) | 2 | 0.010 | 0/115 |
| CRT-COVER | Covering congruences and CRT | Need many integers (or a long window) each with a divisibility property, or need to rule out a residue structure | 2 | 0.010 | 1/115 |
| DECIDE-AUTOMATIC | Decide inside automatic objects | The object sought (colouring, ordering, word) may be k-automatic and the property is first-order over (N,+) with automatic predicates | 2 | 0.010 | 0/115 |
| DENSITY-INC | Density increment | Set of positive density in an abelian group or [N] should contain a pattern; Fourier or counting shows a structured piece has higher density | 3 | 0.010 | 0/115 |
| DISCHARGING | Discharging | Structural claim on planar or sparse graphs: every graph in a class has a reducible configuration; local degree or face conditions | 4 | 0.010 | 0/115 |
| DRC | Dependent random choice | Dense graph or hypergraph; need a large vertex set in which all small subsets have many common neighbours | 2 | 0.010 | 0/115 |
| DST-BAIRE | Descriptive set theory, Baire category, generic constructions | Existence of an infinite object in a Polish or Baire space; typical elements; a construction in countably many stages each open dense | 3 | 0.010 | 0/115 |
| ENTROPY | Entropy method: Shannon entropy, Shearer lemma, Kahn-Kalai, PFR-style | Counting problem with a symmetric or product structure; or additive-combinatorics doubling-to-structure theorem | 3 | 0.010 | 0/115 |
| ERGODIC | Ergodic and dynamical views | Density or recurrence patterns in integers; pattern in a set of positive density transfers to a measure-preserving system | 4 | 0.010 | 0/115 |
| FINITIZE | Finitary-infinitary correspondence and compactness | Infinite statement can be converted to a finite quantitative one (or the reverse) via compactness, ultraproducts or correspondence principle | 3 | 0.010 | 0/115 |
| FLAG | Flag algebras | Asymptotic density inequality for induced substructures of graphs, digraphs, hypergraphs or permutations in the limit n to infinity | 3 | 0.010 | 0/115 |
| FUSE-RECENT | Fuse a recent theorem with a classical method | A 2024-26 result nearly implies the target; the gap is a quantifier, constant or side case | 1 | 0.010 | 0/115 |
| GAMES | Game reformulation: strategy stealing, Maker-Breaker, Banach-Mazur, determinacy | Existence claim recast as a win for one player; or a second player cannot win by symmetry; or a topological set is a game payoff | 3 | 0.010 | 0/115 |
| HARD-CORE | No free lunch: locate the hard core | Plan reduces the problem to a statement that looks easy; check where the hard content moved (Tao, no-free-lunch) | 1 | 0.010 | 0/115 |
| HINDMAN | IP sets, Milliken-Taylor, central sets, partition regularity (Rado/Deuber) | Which equations, systems or patterns in N are preserved under finite colourings | 3 | 0.010 | 0/115 |
| INVARIANT | Invariants and colourings as obstructions | Question asks whether a state is reachable, a tiling exists, or a pattern is impossible | 2 | 0.010 | 0/115 |
| LIFT-ITERATE | Lift one solution to a larger one | Infinitely-many or unbounded questions where solutions may be closed under an operation (n to np, Vieta jumping, products, tensor powers) | 2 | 0.010 | 1/115 |
| LLL | Lovasz local lemma (symmetric, asymmetric, lopsided, algorithmic) | Many bad events, each depends on few others and each has small probability; need a configuration avoiding all of them | 2 | 0.010 | 0/115 |
| LP-SDP | LP and SDP duality, Delsarte, Lovasz theta | Upper bound on a packing, code, independent set or clique-type quantity; a dual feasible point certifies the bound | 3 | 0.010 | 0/115 |
| MIN-CE | Minimal counterexample and infinite descent | Statement for all n of a well-ordered size parameter; a smallest failure can be reduced to a smaller failure | 2 | 0.010 | 0/115 |
| NIBBLE | Rodl nibble, random greedy processes, differential-equation method | Near-perfect packing, covering, matching or colouring in an almost-regular hypergraph with small codegrees; independent sets of nearly optimal size in locally sparse graphs | 4 | 0.010 | 0/115 |
| NONSTANDARD | Nonstandard analysis, ultraproducts, transfer | Statement with quantifier alternation over large finite structures; limit objects; asymptotic claims turned into exact ones | 3 | 0.010 | 0/115 |
| PIGEONHOLE | Pigeonhole principle | Finite or infinite set mapped into fewer classes; some class is large; a repeated value or a long run exists | 1 | 0.010 | 0/115 |
| POLY | Polynomial method: slice rank, Combinatorial Nullstellensatz, Chevalley-Warning, polynomial partitioning | Extremal bound for a set avoiding a pattern in a vector space over a finite field, a grid, or geometry in R^d; construct a low-degree polynomial vanishing on the set | 3 | 0.010 | 0/115 |
| POTENTIAL | Potential functions, monovariants, weight shifting | Process or game on a finite state with a quantity that must move one way; or a weighted count that certifies a win or a bound | 2 | 0.010 | 0/115 |
| RAMSEY | Ramsey theory: Ramsey, van der Waerden, Hales-Jewett, canonical Ramsey | Every finite colouring of a structure contains a monochromatic copy of a pattern; or find the least n for which this holds | 2 | 0.010 | 2/115 |
| REGULARITY | Szemeredi regularity lemma, removal lemmas, hypergraph regularity | Dense graph/hypergraph statement where few copies of a pattern force few edges to delete, or a dense set must contain a pattern | 3 | 0.010 | 0/115 |
| SPECIALISE | Small, special and extreme cases | Statement is parametrised (n, k, dimension, alphabet) and the general case gives no entry point | 1 | 0.010 | 0/115 |
| SPECTRAL | Eigenvalues and expander mixing | Regular or near-regular graph or matrix problem where counts follow from eigenvalue gaps; independent sets, edge counts, interlacing | 2 | 0.010 | 0/115 |
| STABILITY | Stability method (Erdos-Simonovits, Furedi), exact via stability | Extremal problem with a conjectured unique extremal structure; near-extremal examples must resemble it, then perturb to the exact answer | 3 | 0.010 | 0/115 |
| SYMMETRISE | Symmetry, WLOG and normalisation | Problem has a symmetry group or scaling, and extra freedom can be fixed (order, position, coordinates) to reduce cases | 1 | 0.010 | 0/115 |
| TENSOR-POWER | Tensor power trick and amplification | An inequality holds with a lossy constant; product or tensor structure lets the constant be amplified to optimal | 2 | 0.010 | 0/115 |
| ULTRAFILTER | Ultrafilters, Stone-Cech compactification, idempotent ultrafilters | Partition-regularity or density statement for a semigroup; want a single object witnessing all colourings | 3 | 0.010 | 0/115 |
| WEAKEN | Prove a weaker version first | Full statement resists; partial results (one colour, positive density, finite range, extra hypothesis, weaker constant) are meaningful | 2 | 0.010 | 0/115 |
| WORK-BACKWARDS | Work backwards from the goal | Goal has a clear last step; assume it and ask what would immediately imply it (Pappus analysis) | 2 | 0.010 | 0/115 |

## Root details

### Meta strategies

**AUX-PROBLEM: Auxiliary or related solved problem** (cost 2, prior 0.010; shapes any)
- Split: Which known problem has the same unknown or the same data | Can its result be used as a lemma | Can its method be used after a modification | What does the difference between the two problems force
- Cheap test: Search 5 neighbouring statements in literature and Erdős-problem database; mark which results transfer as a lemma and which only as a method
- Blocker: Neighbour differs in an essential hypothesis; transfer needs an unproved lemma
- Solved: Fermat's Last Theorem (1995, Wiles via Frey curve and modularity) | Primes in arithmetic progressions of every length (2004, Green-Tao via Szemerédi) | Bounded gaps between primes (2013, Zhang, from GPY sieve)
- Lean: GAP: have key := neighbour_lemma ..., then exact; use generic lemma instantiation

**CHANGE-OBJECT: Reformulate in another object** (cost 3, prior 0.078; shapes any)
- Split: What equivalent statement lives in a different category | Which tool (algebra, topology, analysis, linear algebra) fits the new form | Does the translation lose or gain information | Is the equivalence provable and cheap
- Cheap test: Write the statement in 2 other languages (graph, polynomial, matrix, finite-field model) and check if a known theorem names the new form
- Blocker: Translation is faithful but the new form is equally hard; or the translation is one-way only
- Solved: #473 finite (2026, Hamilton path in the prime-sum graph) | Distinct distances in the plane (2010, Guth-Katz; reformulated to line incidences in R^3) | Cap set problem in F_3^n (2016, Croot-Lev-Pach, Ellenberg-Gijswijt; finite-field model plus polynomial method) | Sensitivity conjecture (2019, Huang; signed adjacency matrix)
- Lean: Equiv; Iff.intro; Equiv.forall_congr; Mathlib SimpleGraph / Matrix API for the new object

**COUNTEREX-FIRST: Look for a counterexample first** (cost 2, prior 0.010; shapes yes-no,finite-check,extremal,colouring,graph)
- Split: What is the most extreme or structured candidate object | Does a computer search or SAT over small size find one | Which proof step would the counterexample violate | Does the failure suggest a corrected statement
- Cheap test: Run SAT or local search on the smallest instances for 1 day; analyse why the first non-solutions fail
- Blocker: Counterexamples may be too large for search; failure to find evidence is weak
- Solved: #196 (2026, permutation of N with no monotone 4-AP) | #670 (2026, dimension-29 configuration) | Hedetniemi conjecture (2019, Shitov) | Borsuk conjecture (1993, Kahn-Kalai)
- Lean: GAP: exact ⟨witness, by decide⟩ ; Not.intro ; native_decide for finite counterexample

**EXTREMAL: Extremal principle and criticality** (cost 2, prior 0.012; shapes extremal,graph,order,geometry,additive)
- Split: What quantity to minimise or maximise | What happens if the extremal object is perturbed | Does a contradiction or reduction appear | What local structure does criticality force
- Cheap test: Take a minimal counterexample on paper, list its local properties (degrees, gaps) and derive one inequality
- Blocker: Extremal object may not be unique or locally constrained enough
- Solved: #742 (2026, Murty-Simon via edge-critical graphs) | Sylvester-Gallai theorem (1948, Kelly) | Four colour theorem structure via minimal counterexample (1976, 1997) | Erdős-Szekeres cups and caps arguments
- Lean: WellFounded.min; Nat.find; Finset.exists_max_image; Finset.exists_min_image; well-founded induction WellFounded.induction

**FINITIZE: Finitary-infinitary correspondence and compactness** (cost 3, prior 0.010; shapes exist-infinite,colouring,density,finite-check,analytic)
- Split: What finite statement is equivalent by compactness | What quantitative bound does the finite form give | Is the finite form checkable by SAT or computation | Which infinite tool (ergodic, ultraproduct) proves it, and does it produce a bound
- Cheap test: State the finite version with an explicit N(k) and test the first k by SAT or search
- Blocker: Compactness gives no bound; or the finite form is too large to check
- Solved: Boolean Pythagorean triples (2016, Heule-Kullmann-Marek; finite check on {1..7824}) | Erdős discrepancy C=2 (2014, Konev-Lisitsa) | Szemerédi via Furstenberg correspondence (1977)
- Lean: IsCompact; Filter.Ultrafilter; Combinatorics.exists_mono_homothetic_copy ?; GAP: compactness over Finset-indexed colourings via Tychonoff (isCompact_univ_pi ?)

**GENERALISE: Inventor's paradox: prove a more general statement** (cost 3, prior 0.017; shapes any)
- Split: What is the natural family containing the instance | Which hypotheses of the instance are never used | Is the general statement still plausible (test a counterexample) | Does the general form admit induction or an operator
- Cheap test: List which hypotheses the best partial proof never uses; try dropping each and test the weaker-assumption claim on small cases
- Blocker: General statement may be false or strictly harder; no gain if the extra generality adds no structure
- Solved: #701 (2026, Chvátal conjecture from a monotone correlation inequality) | Green-Tao theorem on primes (2004, via relative Szemerédi in pseudorandom sets) | Roth in primes (1939, van der Corput) via general additive Fourier analysis | Multidimensional Szemerédi (1978, Furstenberg-Katznelson)
- Lean: GAP: state lemma over a generic type with typeclass hypotheses (e.g. [AddCommGroup G]) and specialise by instantiation

**HARD-CORE: No free lunch: locate the hard core** (cost 1, prior 0.010; shapes any)
- Split: What deep input must any proof contain (a named hard theorem or estimate) | Where does the plan use it | Is the reduction conservative (no content smuggled) | If the hard core is a known open problem, stop
- Cheap test: Write the plan as a reduction and name the single step that is as hard as the original; check it against known equivalent hard statements
- Blocker: Reduction is circular or equivalent to the original; effort spent on trivial parts
- Solved: Twin primes parity barrier (Selberg, sieve cannot separate parity) | Riemann hypothesis reductions known equivalent forms | Erdős discrepancy (2015, Tao identifies Elliott as the hard core)
- Lean: GAP: represent reduction as P ↔ Q and check Q for equivalence

**INVARIANT: Invariants and colourings as obstructions** (cost 2, prior 0.010; shapes colouring,finite-check,graph,geometry)
- Split: What quantity is preserved by every allowed move | Does it separate the start and target | Which colouring or weighting makes it visible | Is there a complete invariant
- Cheap test: Test small colourings or mod-p weightings on the target and start states; see if a value differs
- Blocker: No simple invariant exists, or the invariant is not complete
- Solved: Hilbert's third problem (1900, Dehn invariant) | Kneser conjecture (1978, Lovász; topological invariant) | Domino and polyomino tilings (1990, Conway-Lagarias tiling group)
- Lean: Relation.ReflTransGen.head_induction_on; Finset.sum_involution; ZMod parity; GAP: invariant f with f (step s) = f s

**LIT-SWEEP: Literature sweep for solution or variant** (cost 1, prior 0.346; shapes any)
- Split: Which names and notations does the problem have | Which database or review lists it as solved | Does a stronger known theorem imply it | Does the known proof need a hypothesis we lack
- Cheap test: Search 3 notations plus the Erdős-problem database, MathOverflow and recent arXiv; read the abstract of every hit
- Blocker: Different terminology hides the result; solution is conditional or has an error
- Solved: #1110 (2026, a 2022 theorem) | #108 (2025, Nguyen-Walczak note) | #1219 (2025, Shelah 1975) | #547 (2025, Zhao 2011)
- Lean: GAP: none; formalise the cited theorem as a hypothesis axiom-free lemma statement (sorry-free requires proof)

**PROOF-MINING: Mine the proof of a neighbour (Lakatos)** (cost 3, prior 0.091; shapes any)
- Split: Which hypothesis does each step of the neighbour proof use | Which step fails for our statement and why | What concept would make that step true (proof-generated concept) | Is the failing instance a monster to bar or a true counterexample
- Cheap test: Annotate the neighbour proof line by line with the property it uses; try the first failing step on our statement for 1 hour
- Blocker: Hidden dependence on the neighbour structure; redefining the concept can change the problem (monster-barring)
- Solved: Cap sets in F_3^n (2016, Ellenberg-Gijswijt; mined the Croot-Lev-Pach proof for Z_4^n) | Bounded gaps between primes (2013, Maynard; reworked GPY sieve weights) | Kelley-Meka 3-AP bound (2023; reworked the density-increment step)
- Lean: GAP: copy the neighbour proof, abstract the used property as a structure or Prop-valued hypothesis, then prove it for our case

**SPECIALISE: Small, special and extreme cases** (cost 1, prior 0.010; shapes any)
- Split: Which parameter values are decidable | What pattern do the first values show | Which special case is the real obstruction | Does the pattern have an OEIS-style or closed form
- Cheap test: Compute the first 5-10 values by hand or SAT/brute force and compare with the conjectured formula
- Blocker: Small cases mislead (Strong Law of Small Numbers) and the first non-trivial case can already be as hard as the whole problem
- Solved: Erdős discrepancy problem C=2 (2014, Konev-Lisitsa) | Boolean Pythagorean triples (2016, Heule-Kullmann-Marek) | Happy ending problem n=6 (2006, Szekeres-Peters)
- Lean: GAP: decide / native_decide on the finite instance; Finset.range enumeration; Nat.le_induction for the pattern once found

**STRENGTHEN-IND: Strengthen the statement so induction closes** (cost 3, prior 0.017; shapes any)
- Split: What extra quantity must be carried (weights, two-sided bounds, a family of colourings) | Does the stronger claim hold at the base | Does the step now close with slack | Is the strengthened claim still plausible by small cases
- Cheap test: Write the failed induction step, read off exactly what extra inequality it needs, add it to the hypothesis, check base case and one step numerically
- Blocker: Strengthened statement false or its step needs an even stronger one (infinite regress)
- Solved: #111 variant (2026, weighted inductive colouring of shift graphs) | Diagonal Ramsey exponential improvement R(k,k) <= (4-eps)^k (2023, Campos-Griffiths-Morris-Sahasrabudhe) | Kelley-Meka 3-AP bound (2023) via strengthened density-increment | Erdős-Szekeres bound R(s,t) <= C(s+t-2,s-1) (1935)
- Lean: Nat.strong_induction_on; Nat.le_induction; Nat.rec with a conjunction invariant P n ∧ Q n

**SYMMETRISE: Symmetry, WLOG and normalisation** (cost 1, prior 0.010; shapes any)
- Split: Which symmetry acts on the statement | What normal form does each orbit have | Do the cases collapse to a few | Does averaging over the group give a bound
- Cheap test: List the symmetry group, fix a normal form, count remaining cases
- Blocker: Normalisation hides a case; symmetric extremiser need not exist
- Solved: Erdős-Szekeres convex position (1935, ordering normalisation) | Sunflower and Frankl-type shifting arguments | Averaging in Roth-type density arguments
- Lean: GAP: wlog tactic; Finset.sum_comm; group-action orbits MulAction.orbit

**TENSOR-POWER: Tensor power trick and amplification** (cost 2, prior 0.010; shapes asymptotic,extremal,additive,graph)
- Split: Is the object closed under products | How does the quantity behave under products (multiplicative or additive) | Does taking k-th roots remove the constant loss | What is the limit
- Cheap test: Check if the quantity is supermultiplicative under products; compute for two small cases
- Blocker: Quantity not multiplicative under products; product destroys the property
- Solved: Shannon capacity lower bounds via products (1979, Lovász theta) | Ramsey lower-bound product constructions | Hausdorff-Young and Young-type inequalities (Tao tensor power trick)
- Lean: GAP: Finset.prod / Fintype product with pow_le_pow_left and Real.rpow roots

**WEAKEN: Prove a weaker version first** (cost 2, prior 0.010; shapes any)
- Split: Which condition can be dropped or relaxed without trivialising | Which parameter regime (small, large, bounded) is accessible | Does the weak form imply the full one by a bootstrap or iteration | What is the best known weak form in the literature
- Cheap test: List the 3 weakest non-trivial variants and check each against literature and small cases for status
- Blocker: Weak version is trivial or does not bootstrap; the real difficulty sits in the gap
- Solved: Erdős discrepancy problem (2015, Tao: logarithmically averaged Elliott case then reduction) | Bounded gaps between primes (2013, Zhang; weakened from gap 2 to a finite bound) | Kakeya in finite fields (2008, Dvir) before Euclidean Kakeya
- Lean: GAP: prove Q : weaker, then lemma Q → P with extra input; use Iff or implication chain with explicit hypothesis list

**WORK-BACKWARDS: Work backwards from the goal** (cost 2, prior 0.010; shapes any)
- Split: What single statement implies the goal | What hypotheses does that statement need | Are they among the givens | Reverse the chain into a forward proof
- Cheap test: Write the goal as the conclusion of a lemma chain 3 deep and check each intermediate for plausibility on small data
- Blocker: Backward chain branches or reaches false intermediate claims; analysis is not synthesis
- Solved: Sensitivity conjecture (2019, Huang; asked for a signed matrix with the needed eigenvalue, then built it)
- Lean: GAP: apply, refine and suffices tactics, chain suffices h : Q from ... ; refine ?_ reversal via calc

### Toolkits

**ABSORB: Absorption method (including iterative absorption)** (cost 4, prior 0.010; shapes extremal,graph,order,asymptotic)
- Split: Build a small absorbing structure A that can fix any small leftover set | Cover almost everything with an approximate structure avoiding A (nibble or regularity) | Cover the small remainder using A | Iterate through nested vortices if absorbers need to be absorbed
- Cheap test: Test whether every small leftover vertex set has linearly many absorbers (random choice of O(log n) gadgets gives this)
- Blocker: Absorbers must exist for every leftover; tight thresholds with no slack kill the method
- Solved: Hamilton cycles in dense hypergraphs (2006, Rodl-Rucinski-Szemeredi); existence of combinatorial designs (2014, Keevash; Erdos-Hanani conjecture); Ringel's conjecture (2021, Montgomery-Pokrovskiy-Sudakov; Glock-Kuhn-Lo-Osthus 2020); Erdos-Faber-Lovasz conjecture for large n (2023, Kang-Kelly-Kuhn-Methuku-Osthus)
- Lean: GAP: absorbing lemma (any bounded leftover set of vertices can be absorbed using a prepared absorber family) and Rodl nibble approximate cover; no Mathlib structure for designs or hypergraph matchings

**ANALYTIC-NT: Exponential sums, L-functions, analytic number theory** (cost 4, prior 0.058; shapes additive,multiplicative,asymptotic,analytic)
- Split: Write count as an integral of exponential sums (circle method) | Split major and minor arcs | Bound minor arcs (Vinogradov, Weyl, Type I/II); major arcs by L-function zeros | Verify numerics for the small range
- Cheap test: Compute the singular series and compare with brute-force counts at n up to 10^6
- Blocker: Minor-arc bound too weak at the target exponent; zero-free region insufficient
- Solved: Ternary Goldbach (Helfgott 2013) | Primes in arithmetic progressions, Dirichlet (Dirichlet 1837) | Multiplicative functions in short intervals (Matomaki-Radziwill 2016) | Sarkozy squares difference (Sarkozy 1978)
- Lean: Nat.forall_exists_prime_gt_and_eq_mod? (Mathlib.NumberTheory.LSeries.PrimesInAP); riemannZeta; LSeries; ArithmeticFunction.vonMangoldt?; ZMod.stdAddChar; GAP: circle-method major/minor arc template, Weyl differencing, zero-free region

**COMPACTNESS: Compactness: Konig lemma, compactness theorem, Tychonoff, Rado selection** (cost 1, prior 0.010; shapes exist-infinite,colouring,graph,density)
- Split: State the property as constraints indexed over a compact space (product of finite sets) | Prove each finite sub-family satisfiable | Conclude the whole family is satisfiable by compactness / Konig | Optionally reverse the argument to get a finite bound (but without an effective bound)
- Cheap test: Phrase the property as a closed condition on {0,1}^N or on a profinite product; the method bites if every finite sub-constraint set is satisfiable by a known finite case
- Blocker: Gives no bound (non-effective); the finite sub-case is itself the open problem; or the constraint set is not closed
- Solved: Chromatic number of an infinite graph equals sup over finite subgraphs (1951, de Bruijn-Erdos); infinite Hall marriage theorem for locally finite families (1948, M. Hall); finite van der Waerden from infinite van der Waerden; Rado selection principle and infinite Ramsey to finite Ramsey
- Lean: isCompact_pi_infinite (Tychonoff) | IsCompact.elim_finite_subcover | isCompact_iff_finite_subfamily_closed | IsCompact.nonempty_iInter_of_directed_nonempty_isCompact_isClosed | exists_seq_forall_proj_of_forall_finite (Konig, Mathlib.Order.KonigLemma) | exists_seq_covby_of_forall_covby_finite | Finite.exists_infinite_fiber | GAP: de Bruijn-Erdos (graph is k-colourable iff all finite subgraphs are; no such statement found in Mathlib.Combinatorics.SimpleGraph)

**CONTAINERS: Hypergraph containers** (cost 4, prior 0.010; shapes extremal,graph,additive,asymptotic)
- Split: Encode the objects as independent sets of a hypergraph | Run the container algorithm: a small family of containers covers all independent sets | Count containers times subsets to bound the number of objects | Use the same family to transfer Turan or Ramsey results to random subsets
- Cheap test: Check the hypergraph has a degree-bounded co-degree profile; the method bites if max co-degree decay lets containers shrink to (1+o(1))*extremal size
- Blocker: Needs good codegree conditions; exact or small-p results often need stability on top
- Solved: Sharp count of sum-free subsets of [N] (2015, Balogh-Liu-Sharifzadeh-Treglown); sparse-random Turan and Ramsey (2015, Balogh-Morris-Samotij and Saxton-Thomason); number of H-free graphs refined to 2^(ex+O(n^(2-c))) (2015, Balogh-Morris-Samotij); Kleitman-Winston for C4-free (1982)
- Lean: GAP: hypergraph container lemma (Balogh-Morris-Samotij / Saxton-Thomason: exist containers C(I) with |C|<=(1-delta)|V| and few fingerprints) and the supersaturation input; Mathlib has no containers

**CRT-COVER: Covering congruences and CRT** (cost 2, prior 0.010; shapes multiplicative,additive,exist-infinite,asymptotic)
- Split: Pick moduli and residues that cover the target window | Lift by CRT to infinitely many n | Size the moduli product to get the growth rate
- Cheap test: ILP or greedy search for a covering of the first window with small primes
- Blocker: Moduli product too large for the bound; covering impossible (minimum-modulus theorems)
- Solved: #1139 (2026, two-fold residue covering); large prime gaps (Erdős 1935, Rankin 1938); Sierpiński numbers (Sierpiński 1960); odd numbers not 2^k+p (Erdős 1950)
- Lean: Nat.chineseRemainder; Nat.chineseRemainderOfList; ZMod.chineseRemainder; GAP: covering-system template

**DECIDE-AUTOMATIC: Decide inside automatic objects** (cost 2, prior 0.010; shapes colouring,order,additive,exist-infinite,finite-check)
- Split: Write the property as a first-order formula with automatic predicates | Enumerate small automata for the object | Decide each candidate exactly; a hit is a proof
- Cheap test: Encode one known automatic object (Thue-Morse, bit-reversal order) and decide the property in an automata prover in one hour
- Blocker: The true witness is not automatic; state blow-up
- Solved: Many conjectures on automatic sequences settled by decision procedure (Shallit and coauthors, 2016-2023); additive bases of palindromes in bases 2-4 (Rajasekaran-Shallit-Smith 2020)
- Lean: DFA; NFA (Mathlib.Computability); GAP: replay an automaton proof as a finite-state invariant checked by decide

**DENSITY-INC: Density increment** (cost 3, prior 0.010; shapes density,additive,asymptotic)
- Split: Count pattern instances and compare with the random count | If count is too small, find a large Fourier coefficient or Gowers-norm bias | Pass to a subprogression/subspace where density rises by a fixed amount | Iterate; the number of steps bounds the final quantitative result
- Cheap test: Compute the pattern count against density^k n^(d); the method bites if a bias yields a density gain of delta^c on a progression of size n^c
- Blocker: Iteration count gives only slowly decaying bounds; higher-complexity patterns need Gowers U^k norms and an inverse theorem
- Solved: Roth theorem for 3-APs (1953, Roth); r_3(N) << N (log log N)^2/log N (1987, Heath-Brown, Szemeredi) and N exp(-c (log N)^(1/9)) (2020, Bloom-Sisask); cap-set-free sets in F_3^n (1995, Meshulam) and 3-AP bound N exp(-c (log N)^(1/12)) (2023, Kelley-Meka); Szemeredi theorem quantitative bounds (2001, Gowers)
- Lean: Corners.roth_3ap_theorem (Mathlib.Combinatorics.Additive.Corner.Roth; via regularity, not increment) | Corners.corners_theorem | rothNumberNat | Behrend.roth_lower_bound_explicit | GAP: Roth density-increment iteration (Fourier bias implies increment on subprogression) and Meshulam F_3^n bound

**DISCHARGING: Discharging** (cost 4, prior 0.010; shapes graph,extremal,finite-check)
- Split: Assign initial charges with negative total (Euler formula) | List unavoidable configurations by local rules | Show each configuration is reducible (colouring extends) | Redistribute charge by rules and reach a contradiction
- Cheap test: Code the rules and run on random planar graphs; look for a configuration the rules leave negative
- Blocker: Rule set grows large; reducibility needs computer; Euler-type formula not available outside planar and bounded-genus
- Solved: Four colour theorem (Appel-Haken 1976; Robertson-Sanders-Seymour-Thomas 1997) | Acyclic 5-colouring of planar graphs (Borodin 1979) | Wegner-type bounds on square colouring (Hartke-Jahanbekam-Thomas 2016) | Planar graphs without short cycles are 3-colourable (Grotzsch type, Borodin et al.)
- Lean: SimpleGraph.sum_degrees_eq_twice_card_edges; GAP: discharging template (charge function, Euler identity, finite local rules checked by decide, reducibility lemma); Euler formula for planar graphs absent

**DOUBLE-COUNT: Double counting** (cost 1, prior 0.021; shapes extremal,graph,finite-check,order)
- Split: Define the incidence relation | Count pairs by rows and by columns | Apply Cauchy-Schwarz or convexity to one side | Compare with the other side to get the bound
- Cheap test: Count incidences on a small example; check Cauchy-Schwarz step is tight at the extremal case
- Blocker: Count not tight; need a weighted or probabilistic version
- Solved: #643 part ii (2026, hypergraph extremal counting) | #14 (2025, counting argument) | Kovari-Sos-Turan bound for K_{s,t} (Kovari-Sos-Turan 1954) | Erdős-Ko-Radó via cyclic orders (Katona 1972) | Sperner and LYM inequality (Lubell 1966) | Fisher inequality (Fisher 1940; Bose 1949)
- Lean: Finset.sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow; Finset.card_mul_le_card_mul; Finset.sum_comm; IsAntichain.sperner; Finset.sum_mul_sq_le_sq_mul_sq (Cauchy-Schwarz)

**DRC: Dependent random choice** (cost 2, prior 0.010; shapes graph,extremal,colouring,asymptotic)
- Split: Pick t random vertices and take the common neighbourhood U | Show E|U| is large via Jensen on degrees | Delete the (few) small subsets of U with small common neighbourhood | Embed the target bipartite or sparse graph greedily into U
- Cheap test: With edge density p, compute n p^t - C(n,s) (m/n)^t for the chosen t; the method bites if this exceeds m
- Blocker: Density too low (p^t n must beat C(n,s) (m/n)^t); target graph not sparse or not bipartite-like enough
- Solved: Turan numbers ex(n,H)=O(n^(3/2)) for bipartite H with one side of degree <=2 (2003, Alon-Krivelevich-Sudakov, and Furedi 1991 earlier); Ramsey numbers of sparse graphs linear in |V| for bounded degree (2003, Kostochka-Sudakov and 2007, Fox-Sudakov); Burr-Erdos for bounded-degree bipartite: r(H)<=2^(d+5)|V| (2009, Fox-Sudakov); Erdos-Simonovits subdivisions bound (2003, Alon-Krivelevich-Sudakov)
- Lean: ConvexOn.map_sum_le (Jensen for the first-moment step) | Finset.exists_le_card_fiber_of_mul_le_card_of_maps_to (averaging to pick one t-tuple) | GAP: dependent random choice lemma (graph on n vertices, edge density p, integers t,s,m: there is U with |U| >= n p^t - C(n,s)(m/n)^t n in which every s-set has >= m common neighbours) and the Kovari-Sos-Turan bound; neither is in Mathlib

**DST-BAIRE: Descriptive set theory, Baire category, generic constructions** (cost 3, prior 0.010; shapes exist-infinite,analytic,colouring)
- Split: Place candidates in a complete metric or Polish space | Show each requirement is an open dense set (or comeagre) | Intersect countably many by Baire | Or run a back-and-forth with finite approximations meeting countably many dense sets
- Cheap test: Check each requirement is open and dense by hand for the first 3 stages; if one is nowhere dense, switch to measure
- Blocker: Requirement set only meagre or null; uncountable many requirements; wrong topology
- Solved: Typical continuous function is nowhere differentiable (Banach 1931; Mazurkiewicz 1931) | Mycielski independent sets for meagre relations (Mycielski 1964) | Erdős-Kakutani decomposition of the reals (Erdős-Kakutani 1943) | Cantor-Bendixson perfect set (Cantor 1883)
- Lean: dense_iInter_of_isOpen_nat; dense_iInter_of_isOpen; IsGδ; IsClosed.exists_nat_bool_injection_of_not_countable; Order.cofinal_meets_idealOfCofinals; Order.iso_of_countable_dense; GAP: Mycielski theorem and Kuratowski-Ulam

**ELEMENTARY: Short counting or construction argument** (cost 1, prior 0.110; shapes finite-check,extremal,additive,multiplicative,order)
- Split: Fix a concrete example size and check by hand | Find the one-line construction or inequality | Prove it for general n by induction or direct count | Verify edge cases
- Cheap test: Script for n up to 30; try greedy and explicit constructions
- Blocker: Problem is open because elementary tries fail; the bound needs a hidden structure
- Solved: #14 (2025, short counting bound, Lean) | Bertrand's postulate (Erdős 1932) | Erdős-Anning: infinitely many non-collinear points with integer distances are impossible (Erdős-Anning 1945) | Product of consecutive integers is no perfect power (Erdős-Selfridge 1975) | Erdős-Mordell inequality (Erdős 1935; Mordell-Barrow 1937)
- Lean: Nat.exists_prime_lt_and_le_two_mul (Mathlib.NumberTheory.Bertrand); Finset.card_union_add_card_inter; Nat.choose; Nat.Prime.sq_add_sq; ZMod.erdos_ginzburg_ziv?

**ENTROPY: Entropy method: Shannon entropy, Shearer lemma, Kahn-Kalai, PFR-style** (cost 3, prior 0.010; shapes extremal,additive,graph,asymptotic)
- Split: Pick a uniform random object in the set to be counted | Express H(X) as log of the count | Bound H(X) by subadditivity, Shearer, or chain rule over coordinates/projections | For additive: compare H(X+Y) with H(X),H(Y) via Ruzsa distance, then iterate a decrement
- Cheap test: Write the log-count as the entropy of a uniform variable and test whether Shearer or chain-rule bound gives the conjectured exponent
- Blocker: Bounds are tight only for product-like extremisers; entropy lacks stability; PFR-style needs finite-field torsion
- Solved: Marton / Polynomial Freiman-Ruzsa conjecture over F_2^n (2023, Gowers-Green-Manners-Tao); Kahn: independent sets in regular graphs at most that of K_(d,d) unions (2001, Kahn); Bregman's permanent bound (2003, Radhakrishnan); Loomis-Whitney and Shearer-type counts (1986, Chung-Graham-Frankl-Shearer)
- Lean: GAP: Shannon entropy of a finite random variable with subadditivity, chain rule, Shearer lemma and Ruzsa distance (PFR is formalised in the separate Lean project teorth/pfr, not in Mathlib); Mathlib has only topological entropy (Mathlib.Dynamics.TopologicalEntropy)

**ERGODIC: Ergodic and dynamical views** (cost 4, prior 0.010; shapes density,additive,exist-infinite,asymptotic)
- Split: Pass to a system via Furstenberg correspondence (or symbolic shift) | Prove multiple recurrence or a structure theorem for the factor | Pull recurrence back to a pattern in the set | Track quantifier on density (upper Banach, upper)
- Cheap test: Test a toy case of the pattern on a rotation or Bernoulli shift; check the recurrence holds there
- Blocker: Only qualitative results; no bounds; correspondence needs the right averaging; polynomial patterns need characteristic factors
- Solved: Szemeredi theorem (Furstenberg 1977) | Sarkozy-Furstenberg: difference set contains a square (Furstenberg 1977; Sarkozy 1978) | Polynomial van der Waerden (Bergelson-Leibman 1996) | Erdős discrepancy problem (Tao 2016, uses dynamics-flavoured entropy and Elliott-type input)
- Lean: MeasureTheory.Conservative; MeasureTheory.Conservative.ae_mem_imp_frequently_image_mem (Poincare); birkhoffSum; MeasureTheory.MeasurePreserving; Ergodic; Combinatorics.exists_mono_homothetic_copy (van der Waerden); GAP: Furstenberg correspondence principle and multiple recurrence

**EXPLICIT-ALG: Algebraic and explicit constructions** (cost 3, prior 0.088; shapes extremal,additive,graph,asymptotic,order)
- Split: Pick an algebraic family with the right symmetry (field, group, digit rule) | Compute the parameter of the family in closed form | Check the property by character sums or counting | Compare to the upper bound
- Cheap test: Build the family for small parameters and check by computer; compare size to best known
- Blocker: Algebra gives the right exponent but not the constant; explicit only after derandomising a probabilistic bound
- Solved: #166 (2023, Mattheus-Verstraete, R(4,k) from an algebraic pseudorandom construction) | #97 (2026, convex sets with many unit distances) | #670 (2026, dimension-29 configuration) | #906 (2026, entire-function construction) | Sidon sets of size sqrt n (Singer 1938; Bose-Chowla 1962) | 3-AP-free sets of size n exp(-c sqrt log n) (Behrend 1946) | Square-free infinite word on 3 letters (Thue 1906) | Explicit Ramsey graphs (Frankl-Wilson 1981; Chattopadhyay-Zuckerman 2016)
- Lean: Behrend.roth_lower_bound; SimpleGraph.circulantGraph; GaloisField; FiniteField.exists_root_sum_quadratic; ZMod.stdAddChar; Nat.Prime.sq_add_sq; GAP: Singer/Bose-Chowla Sidon set, Thue-Morse and automatic sequences

**FLAG: Flag algebras** (cost 3, prior 0.010; shapes extremal,graph,asymptotic,order)
- Split: Write target as linear form in densities of small induced flags | Choose flag types and size k | Solve SDP for PSD multipliers (Cauchy-Schwarz squares) | Round to rational certificate and check exactly
- Cheap test: Run SDP at k=5 or 6 vertices; if bound is far from the conjectured value, no PSD certificate at that size
- Blocker: Optimum is not tight at feasible k; extremal structure is not flag-determined; certificate size explodes
- Solved: Minimal triangle density (Razborov 2008) | Erdős pentagon conjecture, 5-cycles in triangle-free graphs (Hatami-Hladky-Kral-Norin-Razborov 2013; Grzesik 2012) | Hypergraphs do jump (Baber-Talbot 2011) | Caccetta-Haggkvist 0.3465n (Hladky-Kral-Norin 2017)
- Lean: GAP: flag-algebra layer (types, induced densities, averaging operator, limit-density inequality) then PSD certificate check via Matrix.PosSemidef with exact rationals; carriers: Matrix.PosSemidef, SimpleGraph.extremalNumber, SimpleGraph.IsTuranMaximal

**FOURIER: Fourier analysis, circle method, Gowers norms, transference** (cost 3, prior 0.030; shapes additive,density,multiplicative,asymptotic,analytic)
- Split: Write the count as an integral/sum of Fourier transforms over a group or the circle | Split into major arcs (main term) and minor arcs (error) | Bound minor arcs via exponential-sum estimates or large-spectrum structure | For higher complexity, replace characters by Gowers norms and an inverse theorem
- Cheap test: Compute the second-moment of the Fourier transform of the set; the method bites if the largest nontrivial coefficient is <= delta^c |A|
- Blocker: Equations of complexity >= 2 need higher-order Fourier analysis; sparse sets (primes) need a transference principle
- Solved: Cameron-Erdos: number of sum-free subsets of [N] is O(2^(N/2)) (2003-2004, Sapozhenko and Green); ternary Goldbach (2013, Helfgott; large n 1937 Vinogradov); primes contain arbitrarily long APs (2008, Green-Tao); Roth theorem (1953, Roth)
- Lean: AddChar orthogonality: wInner_cWeight_eq_boole, wInner_cWeight_self (Mathlib.Analysis.Fourier.FiniteAbelian.Orthogonality) | Mathlib.Analysis.Fourier.FiniteAbelian.PontryaginDuality | ZMod.dft, ZMod.dft_apply (Mathlib.Analysis.Fourier.ZMod) | Behrend.roth_lower_bound_explicit | GAP: Gowers uniformity norms U^k with inverse theorem, circle-method major/minor arc decomposition, Weyl differencing, transference

**FUSE-RECENT: Fuse a recent theorem with a classical method** (cost 1, prior 0.010; shapes any)
- Split: List recent results on the same objects | Check which implies or nearly implies the target | Close the gap with a classical step
- Cheap test: arXiv search on the problem's objects; read 10 abstracts
- Blocker: The recent theorem has the wrong quantifier or constant
- Solved: #202 and #1190 (2026, recent theorem plus classical method); #131 (2025, non-averaging bound applied); #857 (sunflower bound applied)
- Lean: GAP: import the recent theorem as an axiom-free Lean statement first

**GAMES: Game reformulation: strategy stealing, Maker-Breaker, Banach-Mazur, determinacy** (cost 3, prior 0.010; shapes colouring,graph,exist-infinite,yes-no)
- Split: Define the game whose winning strategy equals the object | Show a non-losing role by strategy stealing, or give an explicit pairing or potential strategy | Check determinacy conditions for infinite games | Translate the strategy back
- Cheap test: Solve the game by brute force on small boards; check pairing strategies
- Blocker: Strategy stealing gives existence but no construction; infinite games need large-cardinal hypotheses outside Borel
- Solved: Hex first player wins (Nash 1949) | Borel determinacy (Martin 1975) | Erdős-Selfridge criterion (Erdős-Selfridge 1973) | Hamilton cycle Maker-Breaker game (Hefetz-Krivelevich-Stojakovic-Szabo 2009)
- Lean: SetTheory.PGame? (Mathlib.SetTheory.Game, combinatorial game values only); GAP: Maker-Breaker framework (board, hypergraph, strategy, winning predicate), strategy-stealing lemma, Gale-Stewart open-game determinacy

**HINDMAN: IP sets, Milliken-Taylor, central sets, partition regularity (Rado/Deuber)** (cost 3, prior 0.010; shapes colouring,additive,multiplicative,yes-no)
- Split: Write the pattern as a linear or polynomial system | Test Rado's columns condition (linear) or find the IP / central structure (nonlinear) | Show solutions inside any central set or IP set | If a counter-colouring is expected, build it mod p or by the digit method
- Cheap test: Run Rado's columns-condition test on the coefficient matrix; for nonlinear systems test mod small primes for obstruction colourings
- Blocker: Nonlinear patterns lack a Rado-type criterion; mixed additive-multiplicative cases need new ideas
- Solved: Monochromatic {x, x+y, xy} (2017, Moreira); Schur theorem (1916), Rado's theorem (1933); Hindman's finite sums theorem (1974); Erdos sumset conjecture B+C in a positive-density set (2019, Moreira-Richter-Robertson)
- Lean: Hindman.exists_FS_of_finite_cover? (to_additive form) | Hindman.exists_FP_of_finite_cover | Hindman.FP_partition_regular | Hindman.exists_idempotent_ultrafilter_le_FP (Mathlib.Combinatorics.Hindman) | GAP: Rado's columns theorem, Milliken-Taylor theorem, central sets and Deuber (m,p,c)-sets

**LIFT-ITERATE: Lift one solution to a larger one** (cost 2, prior 0.010; shapes exist-infinite,multiplicative,extremal,graph)
- Split: Find a map n to F(n) that keeps the property | Find one seed | Treat the small exceptional cases
- Cheap test: List all solutions up to 10^6 and look for factor or ratio patterns between them
- Blocker: No operation keeps the property; the lift needs an unproved prime existence
- Solved: #479 (2026, primitive-divisor lift n to np); Vieta jumping (IMO 1988); product constructions for Ramsey lower bounds (Abbott 1965)
- Lean: Set.infinite_of_not_bddAbove; Nat.strong_induction_on; GAP: Zsigmondy primitive-divisor theorem

**LLL: Lovasz local lemma (symmetric, asymmetric, lopsided, algorithmic)** (cost 2, prior 0.010; shapes extremal,colouring,graph)
- Split: Define bad events A_i over independent variables | Build the dependency graph and bound its max degree d | Check e p (d+1) <= 1 or the weighted asymmetric condition | Optionally run Moser-Tardos resampling to make it algorithmic
- Cheap test: Count the events touching each event and its probability; the method bites if e*p*(d+1) <= 1 for some parameter choice
- Blocker: Dependency degree too large or probabilities too high (needs a dense, nearly independent structure); for few events, use plain union bound
- Solved: Property B: k-uniform k-regular-ish hypergraphs are 2-colourable (1975, Erdos-Lovasz); R(3,k) >= c k^2/log^2 k (1977, Spencer); linear arboricity ceil(Delta/2)+O(Delta^(2/3) log^(1/3) Delta) (1988, Alon); algorithmic LLL (2010, Moser-Tardos)
- Lean: GAP: Lovasz local lemma (symmetric form: prod over events, e*p*(d+1)<=1 implies P(no bad event)>0) on a finite probability space with a dependency graph, built on ProbabilityTheory.IndepSets / iIndepSet; Mathlib has no named LLL (searched the Mathlib tree for Lovasz and LocalLemma)

**LP-SDP: LP and SDP duality, Delsarte, Lovasz theta** (cost 3, prior 0.010; shapes extremal,geometry,graph,asymptotic)
- Split: Relax the object to a positive-definite or positive-type function or a vector program | Write the dual and the conditions it must meet | Find a dual feasible point (numeric then exact) | Check tightness or match against a construction
- Cheap test: Solve LP or SDP numerically for small parameters; compare with known best object
- Blocker: Gap between relaxation and truth; dual certificate needs a special function (modular form) that is hard to guess
- Solved: Shannon capacity of the 5-cycle (Lovasz 1979) | Sphere packing in dimension 8 (Viazovska 2016) | Sphere packing in dimension 24 (Cohn-Kumar-Miller-Radchenko-Viazovska 2017) | Delsarte LP bound for codes (Delsarte 1973)
- Lean: geometric_hahn_banach_point_closed (separation for weak duality); ProperCone.hyperplane_separation_point? (Mathlib.Geometry.Convex.Cone.Dual or Analysis.Convex.Cone.Dual); Matrix.PosSemidef; GAP: Delsarte/Lovasz weak-duality lemma (any feasible dual gives bound) and exact rational dual check

**MIN-CE: Minimal counterexample and infinite descent** (cost 2, prior 0.010; shapes exist-infinite,yes-no,additive,multiplicative,graph)
- Split: Assume a counterexample exists, take one of least size | Derive structure of the least one (coprimality, criticality) | Build a strictly smaller counterexample | Contradiction, or conclude the set of counterexamples is empty
- Cheap test: Search small cases for a minimal failure; if none, check which structure lemmas hold
- Blocker: Reduction step does not shrink the size; minimal object not rigid enough
- Solved: Fermat n=4 (Fermat c.1640) | Fermat n=3 (Euler 1770) | Lagrange four squares (Lagrange 1770) | Mordell-Weil theorem (Weil 1929)
- Lean: Nat.find; Nat.find_min; WellFounded.has_min; WellFounded.min_mem; Fermat42.exists_minimal; not_fermat_42; GAP: general minimal-counterexample wrapper (well-founded measure, structure lemma, strict reduction => universal statement)

**NIBBLE: Rodl nibble, random greedy processes, differential-equation method** (cost 4, prior 0.010; shapes graph,extremal,asymptotic,colouring)
- Split: Check the hypergraph is almost regular with codegrees o(degree) | Take a small random batch of edges and delete everything it touches | Show the regularity and codegree conditions persist with controlled error | Iterate until a vanishing fraction remains and finish by a trivial greedy
- Cheap test: Compute degree and codegree sequences of the auxiliary hypergraph; the method bites if the degree is large and the maximum codegree is o(degree)
- Blocker: Hypergraph not near-regular, codegrees too large (not locally sparse), or exact (not asymptotic) result needed; then use absorption on top
- Solved: Erdos-Hanani conjecture, near-optimal designs (1985, Rodl); R(3,k) >= c k^2/log k, so R(3,k) = Theta(k^2/log k) (1995, Kim); upper bound R(3,k) <= (1+o(1)) k^2/log k (1980, Ajtai-Komlos-Szemeredi); Pippenger-Spencer asymptotic chromatic index of uniform hypergraphs (1989)
- Lean: GAP: Rodl nibble / Pippenger-Spencer lemma (D-regular k-uniform hypergraph with codegrees o(D) has a matching covering all but o(n) vertices), proof by iterated random batch with concentration of degrees using ProbabilityTheory.measure_ge_le_exp_mul_mgf; no Mathlib material beyond Chernoff and union bound

**NONSTANDARD: Nonstandard analysis, ultraproducts, transfer** (cost 3, prior 0.010; shapes exist-infinite,asymptotic,graph,additive,analytic)
- Split: Form an ultraproduct or hyperfinite object from finite examples | Apply transfer (Los) to carry first-order properties | Use Loeb measure or standard part to get a genuine limit object | Prove the statement for the limit and pull back
- Cheap test: State the claim as a first-order sentence; check which parts are not first-order (bounds, sizes)
- Blocker: Quantitative bounds are lost; only qualitative corollaries; non-first-order data
- Solved: Hypergraph removal lemma (Elek-Szegedy 2007) | Approximate groups, Hrushovski's Lie model (Hrushovski 2012; Breuillard-Green-Tao 2012) | Freiman-type results on upper Banach density (Jin 2001) | Ax-Grothendieck (Ax 1968)
- Lean: Filter.hyperfilter; Filter.Germ; Hyperreal.ofSeq; Hyperreal.omega; Hyperreal.epsilon; FirstOrder.Language.Theory.isSatisfiable_iff_isFinitelySatisfiable (compactness); FirstOrder.Language.Ultraproduct.sentence_realize (Los); GAP: Loeb measure

**PIGEONHOLE: Pigeonhole principle** (cost 1, prior 0.010; shapes finite-check,extremal,order,additive,multiplicative)
- Split: Choose the map from objects to classes | Count to force a fibre of the stated size | Extract the pair or run from the fibre | Check sharpness by a matching example
- Cheap test: Count fibres for small n by script; try several maps
- Blocker: Map not found; bound off by a constant; need weighted version
- Solved: Monotone subsequence of length sqrt n (Erdős-Szekeres 1935) | Any n+1 of {1..2n} contain a divisibility pair (Erdős 1938/Posa) | Erdős-Ginzburg-Ziv (Erdős-Ginzburg-Ziv 1961) | Dirichlet approximation (Dirichlet 1842)
- Lean: Finset.exists_lt_card_fiber_of_mul_lt_card_of_maps_to; Fintype.exists_lt_card_fiber_of_mul_lt_card; Fintype.exists_ne_map_eq_of_card_lt; Finite.exists_ne_map_eq_of_infinite; Finset.exists_ne_map_eq_of_card_lt_of_maps_to?

**POLY: Polynomial method: slice rank, Combinatorial Nullstellensatz, Chevalley-Warning, polynomial partitioning** (cost 3, prior 0.010; shapes extremal,additive,geometry,asymptotic,order)
- Split: Encode the pattern as a polynomial identity or vanishing condition | Use degree counting (dimension of polynomial space vs size of set) or slice rank of the pattern tensor | Conclude the set is small or the identity forces a zero | In geometry, partition space by a polynomial into cells with few points
- Cheap test: Compute the dimension of degree-<=d polynomials versus the size of the set; the method bites if dimension < set size forces a nonzero vanishing polynomial
- Blocker: Needs algebraic structure (fields, bounded degree); fails for integers with no polynomial encoding
- Solved: Distinct distances in the plane at least c n/log n (2015, Guth-Katz; Erdos distinct distances problem, #89? unverified); cap sets in F_3^n at most 2.756^n (2017, Ellenberg-Gijswijt and Croot-Lev-Pach); Kakeya in finite fields (2009, Dvir); Erdos-Heilbronn conjecture (1994, Dias da Silva-Hamidoune; polynomial proof 1996, Alon-Nathanson-Ruzsa)
- Lean: MvPolynomial.funext_set (polynomial vanishing on a grid) | MvPolynomial.sum_eval_eq_zero | char_dvd_card_solutions (Chevalley-Warning) | char_dvd_card_solutions_of_sum_lt | ZMod.erdos_ginzburg_ziv | ZMod.cauchy_davenport | MvPolynomial.totalDegree | GAP: Alon's Combinatorial Nullstellensatz (nonvanishing coefficient implies a non-root on a product grid), slice rank and Tao's symmetric slice-rank bound, polynomial partitioning

**POTENTIAL: Potential functions, monovariants, weight shifting** (cost 2, prior 0.010; shapes extremal,graph,order,finite-check)
- Split: Find a quantity that changes monotonically each step | Show it is bounded so the process ends | Or sum weights over losing configurations and show total below 1 | Read off the conclusion at the terminal state
- Cheap test: Simulate the process for small n; test candidate potentials for monotonicity by script
- Blocker: Potential does not exist or is not integer-valued; weights too coarse for the threshold
- Solved: Erdős-Selfridge criterion for Maker-Breaker games (Erdős-Selfridge 1973) | Conway soldiers cannot reach row 5 (Conway 1961) | Chip-firing terminates (Bjorner-Lovasz-Shor 1991) | Beck games on van der Waerden hypergraph (Beck 1981)
- Lean: WellFounded.has_min; Finset.exists_max_image; Finset.sum_le_sum; Finset.exists_le_of_sum_le; GAP: potential-method template (state type, measure to a well-founded order, strict decrease lemma, terminal-state extraction) and weight-sum win criterion for Maker-Breaker

**PROB: Probabilistic method: first moment, second moment, alterations** (cost 2, prior 0.019; shapes extremal,graph,asymptotic,colouring,additive,order)
- Split: Pick a distribution (uniform, binomial p, random permutation) | Write the bad-event count X as a sum of indicators | Bound E[X] (first moment) or Var[X] (second moment) | If E[X] is too large, delete one element per bad event (alteration) and optimise p
- Cheap test: Compute E[bad] as an explicit function of n and p; the method bites if some p gives E[bad] < 1 (or E[bad] < size of the object)
- Blocker: Expectation is never small enough (the extremal object is structured, not random); then use alterations, LLL or nibble
- Solved: Ramsey lower bound R(k,k)>2^(k/2) (1947, Erdos); graphs of large girth and large chromatic number (1959, Erdos); Kahn-Kalai expectation-threshold conjecture (2022, Park-Pham); sum-free subset of size >n/3 in any set of n integers (1965, Erdos)
- Lean: Finset.exists_lt_card_fiber_of_mul_lt_card_of_maps_to (averaging) | MeasureTheory.exists_le_integral (first moment) | MeasureTheory.mul_meas_ge_le_integral_of_nonneg (Markov) | ProbabilityTheory.meas_ge_le_variance_div_sq (Chebyshev) | ProbabilityTheory.IndepFun.variance_sum | MeasureTheory.measure_biUnion_finset_le (union bound) | ProbabilityTheory.measure_ge_le_exp_mul_mgf (Chernoff tail) | Mathlib.Probability.Combinatorics.BinomialRandomGraph (G(n,p) as a measure) | GAP: threshold lemma for monotone graph properties and the Erdos-Renyi G(n,p) first/second moment calculation for subgraph counts

**RAMSEY: Ramsey theory: Ramsey, van der Waerden, Hales-Jewett, canonical Ramsey** (cost 2, prior 0.010; shapes colouring,graph,additive,order,finite-check)
- Split: State the pattern and colour count | Reduce to a base Ramsey/vdW/Hales-Jewett statement | Apply product / induction on colours or dimension | Extract quantitative bound or counterexample colouring (search)
- Cheap test: Search for a colouring avoiding the pattern by SAT on small n; if none exists up to the expected threshold the method bites; otherwise a counterexample pins the bound
- Blocker: Bounds are tower-type or worse; target pattern not covered by a known Ramsey theorem (not partition regular)
- Solved: Happy-ending / monotone subsequences (1935, Erdos-Szekeres); Hales-Jewett (1963) and van der Waerden (1927); R(k,k) <= (4-eps)^k (2023, Campos-Griffiths-Morris-Sahasrabudhe); primitive recursive vdW bounds (1988, Shelah)
- Lean: Combinatorics.Line.exists_mono_in_high_dimension (Hales-Jewett) | Combinatorics.Subspace.exists_mono_in_high_dimension | Combinatorics.exists_mono_homothetic_copy (van der Waerden generalisation) | Finite.exists_infinite_fiber (infinite pigeonhole) | GAP: finite and infinite Ramsey theorem R(k,l), Schur numbers, canonical Ramsey (Erdos-Rado); no Ramsey number statement in Mathlib

**REGULARITY: Szemeredi regularity lemma, removal lemmas, hypergraph regularity** (cost 3, prior 0.010; shapes graph,density,additive,extremal)
- Split: Apply the regularity lemma to get an equipartition with epsilon-regular pairs | Clean the reduced graph (delete sparse, irregular, tiny pairs) | Apply counting lemma on the reduced graph | Transfer to a removal or density statement; for APs use Ruzsa-Szemeredi triangle removal
- Cheap test: Reduce the target to a statement about H-copy density; the method bites if the bound needed is a tower and the claim is qualitative (o(n^2), epsilon-removal)
- Blocker: Tower-type bounds; sparse graphs (not dense) need sparse regularity; hypergraph versions need heavy hypergraph regularity
- Solved: Roth theorem (1978, Ruzsa-Szemeredi via triangle removal); Ramsey-Turan RT(n,K4,o(n)) = n^2/8 (1972 upper bound, Szemeredi; 1976 matching construction, Bollobas-Erdos); Erdos-Frankl-Rodl: H-free graphs number 2^((1+o(1))ex(n,H)) (1986); Szemeredi theorem for k-APs via hypergraph removal (2006, Gowers, Rodl-Skokan, Nagle-Rodl-Schacht)
- Lean: szemeredi_regularity (Mathlib.Combinatorics.SimpleGraph.Regularity.Lemma) | SimpleGraph.triangle_removal | SimpleGraph.FarFromTriangleFree | Finpartition.IsUniform / SimpleGraph.IsUniform (Mathlib.Combinatorics.SimpleGraph.Regularity.Uniform) | Corners.corners_theorem | Corners.roth_3ap_theorem | GAP: counting lemma for general H and hypergraph regularity

**SEARCH-SAT: Computer search, SAT/ILP/SMT, local search, evolutionary program search, then formal check** (cost 2, prior 0.030; shapes finite-check,colouring,extremal,additive,graph)
- Split: Encode as SAT/ILP/SMT with symmetry breaking | Solve; extract witness or UNSAT proof (DRAT or LRAT) | Verify by an independent checker | Generalise the witness to a family or reduce infinite case to finite
- Cheap test: Encode n=5..10 and see the solver time curve; extrapolate
- Blocker: Solver blow-up; no passage from finite instance to the infinite statement
- Solved: #196 (2026, permutation of N with no monotone 4-AP, constructed and checked in Lean) | #307 variant (2026, searched witness plus kernel-checked certificate) | Boolean Pythagorean triples, 2-colouring up to 7824 (Heule-Kullmann-Marek 2016) | Schur number S(5)=160 (Heule 2018) | Erdős discrepancy C=2 bound 1160 (Konev-Lisitsa 2015) | Keller dimension 7 (Brakensiek-Heule-Mackey-Narvaez 2020)
- Lean: decide; native_decide; bv_decide (Lean core, LRAT-checked); decide +kernel; GAP: SAT-encoding soundness lemma (CNF models iff combinatorial witnesses) and LRAT proof import

**SIEVE: Sieve methods** (cost 4, prior 0.021; shapes multiplicative,asymptotic,exist-infinite)
- Split: Define sifted set and level of distribution | Choose weights (Brun, Selberg, GPY, Maynard-Tao) | Prove main term and error by distribution input | Detect parity barrier and add a bilinear or Type I/II input
- Cheap test: Compute sifted counts numerically; test weights for positivity on short tuples
- Blocker: Parity barrier; need level of distribution beyond Bombieri-Vinogradov
- Solved: Large gaps between primes (Erdős #4; Ford-Green-Konyagin-Maynard-Tao 2018) | Bounded gaps between primes (Zhang 2014; Maynard 2015) | Chen's theorem p+2 almost prime (Chen 1973) | Sum of twin-prime reciprocals converges (Brun 1919)
- Lean: SelbergSieve; BoundingSieve (Mathlib.NumberTheory.SelbergSieve); Nat.primeCounting; GAP: Brun sieve, large sieve, GPY and Maynard-Tao weights, Bombieri-Vinogradov

**SPECTRAL: Eigenvalues and expander mixing** (cost 2, prior 0.010; shapes graph,extremal,asymptotic)
- Split: Encode the object as a matrix (adjacency, Laplacian, signing) | Bound extreme eigenvalues (Rayleigh, interlacing, trace) | Convert to combinatorial bound (Hoffman, mixing lemma) | Compare with construction
- Cheap test: Compute spectrum of the extremal candidate for n up to 30; check if Hoffman-type ratio is tight
- Blocker: Eigenvalue bound not tight; graph irregular; non-normal operator
- Solved: Sensitivity conjecture (Huang 2019) | Moore graphs of diameter 2, degree 2, 3, 7, 57 (Hoffman-Singleton 1960) | Friendship theorem (Erdős-Renyi-Sós 1966, spectral proof Wilf 1971) | Bipartite Ramanujan graphs of every degree (Marcus-Spielman-Srivastava 2015)
- Lean: Matrix.IsHermitian.spectral_theorem; Matrix.IsHermitian.eigenvalues; Matrix.IsHermitian.trace_eq_sum_eigenvalues; SimpleGraph.lapMatrix; SimpleGraph.isHermitian_adjMatrix?; GAP: expander mixing lemma and Hoffman ratio bound for regular graphs

**STABILITY: Stability method (Erdos-Simonovits, Furedi), exact via stability** (cost 3, prior 0.010; shapes extremal,graph,asymptotic)
- Split: Prove an approximate extremal result (e.g. Erdos-Stone or density bound) | Prove stability: near-extremal structures are close to the extremal one | Show any deviation from the extremal structure strictly loses | Conclude exactness for n large
- Cheap test: Compute the extremal construction and its local perturbations; the method bites if all local changes strictly lower the objective by a linear amount
- Blocker: Needs a clear unique extremal structure; large-n only (no small-n answer); several near-extremals break it
- Solved: Exact Turan number for colour-critical graphs for n large (1968, Simonovits; proves Erdos conjecture); Turan number of the Fano plane for large n (2005, Furedi-Simonovits and Keevash-Sudakov); Erdos-Sos conjecture for large trees (announced, Ajtai-Komlos-Simonovits-Szemeredi); Turan stability (1966, Erdos-Simonovits)
- Lean: SimpleGraph.IsTuranMaximal | SimpleGraph.turanGraph | turanGraph_cliqueFree | SimpleGraph.IsTuranMaximal.finpartition (Zykov symmetrisation, Mathlib.Combinatorics.SimpleGraph.Extremal.Turan) | GAP: Erdos-Stone and Erdos-Simonovits stability theorem and the clean-up (cleaning plus edge-gain) step

**ULTRAFILTER: Ultrafilters, Stone-Cech compactification, idempotent ultrafilters** (cost 3, prior 0.010; shapes colouring,additive,multiplicative,exist-infinite)
- Split: Embed the semigroup in beta S with the extended operation | Show beta S is a compact right-topological semigroup, so it has an idempotent (Ellis-Numakulu) | Use the idempotent ultrafilter p: each cell of p encodes all sets in the partition class | Read off the combinatorial consequence (IP set, central set)
- Cheap test: Check the target pattern is closed under the operation and that a cell-by-cell argument is available; the method bites if the pattern is an IP-type or semigroup structure
- Blocker: Pattern not tied to semigroup structure (needs density or quantitative bounds); gives only qualitative results
- Solved: Hindman's theorem (1974; short proof Galvin-Glazer, via idempotents); Central sets contain solutions of all partition-regular systems (1990, Bergelson-Hindman); Schur's theorem and Rado systems via central sets; nonlinear Diophantine equations partition regularity (2018, Di Nasso-Luperi Baglini)
- Lean: Ultrafilter.exists_le (Order.Filter.Ultrafilter.Defs) | exists_ultrafilter_of_finite_inter_nonempty | isCompact_iff_ultrafilter_le_nhds | StoneCech (Mathlib.Topology.Compactification.StoneCech) | Ultrafilter.semigroup (Mathlib.Combinatorics.Hindman) | Ultrafilter.eventually_mul | exists_idempotent_of_compact_t2_of_continuous_mul_left (Mathlib.Topology.Algebra.Semigroup) | exists_idempotent_in_compact_add_subsemigroup

## Lean layer

35 roots name Mathlib declarations for the first step; 46 name a gap (28 have both). Names come from mathlib4 source; a name marked ? is unconfirmed. Gaps a Lean proof-template library must add:

- ABSORB: absorbing lemma (any bounded leftover set of vertices can be absorbed using a prepared absorber family) and Rodl nibble approximate cover; no Mathlib structure for designs or hypergraph matchings
- ANALYTIC-NT: circle-method major/minor arc template, Weyl differencing, zero-free region
- AUX-PROBLEM: have key := neighbour_lemma ..., then exact; use generic lemma instantiation
- COMPACTNESS: de Bruijn-Erdos (graph is k-colourable iff all finite subgraphs are; no such statement found in Mathlib.Combinatorics.SimpleGraph)
- CONTAINERS: hypergraph container lemma (Balogh-Morris-Samotij / Saxton-Thomason: exist containers C(I) with |C|<=(1-delta)|V| and few fingerprints) and the supersaturation input; Mathlib has no containers
- COUNTEREX-FIRST: exact ⟨witness, by decide⟩ ; Not.intro ; native_decide for finite counterexample
- CRT-COVER: covering-system template
- DECIDE-AUTOMATIC: replay an automaton proof as a finite-state invariant checked by decide
- DENSITY-INC: Roth density-increment iteration (Fourier bias implies increment on subprogression) and Meshulam F_3^n bound
- DISCHARGING: discharging template (charge function, Euler identity, finite local rules checked by decide, reducibility lemma); Euler formula for planar graphs absent
- DRC: dependent random choice lemma (graph on n vertices, edge density p, integers t,s,m: there is U with |U| >= n p^t - C(n,s)(m/n)^t n in which every s-set has >= m common neighbours) and the Kovari-Sos-Turan bound; neither is in Mathlib
- DST-BAIRE: Mycielski theorem and Kuratowski-Ulam
- ENTROPY: Shannon entropy of a finite random variable with subadditivity, chain rule, Shearer lemma and Ruzsa distance (PFR is formalised in the separate Lean project teorth/pfr, not in Mathlib); Mathlib has only topological entropy (Mathlib.Dynamics.TopologicalEntropy)
- ERGODIC: Furstenberg correspondence principle and multiple recurrence
- EXPLICIT-ALG: Singer/Bose-Chowla Sidon set, Thue-Morse and automatic sequences
- FINITIZE: compactness over Finset-indexed colourings via Tychonoff (isCompact_univ_pi ?)
- FLAG: flag-algebra layer (types, induced densities, averaging operator, limit-density inequality) then PSD certificate check via Matrix.PosSemidef with exact rationals; carriers: Matrix.PosSemidef, SimpleGraph.extremalNumber, SimpleGraph.IsTuranMaximal
- FOURIER: Gowers uniformity norms U^k with inverse theorem, circle-method major/minor arc decomposition, Weyl differencing, transference
- FUSE-RECENT: import the recent theorem as an axiom-free Lean statement first
- GAMES: Maker-Breaker framework (board, hypergraph, strategy, winning predicate), strategy-stealing lemma, Gale-Stewart open-game determinacy
- GENERALISE: state lemma over a generic type with typeclass hypotheses (e.g. [AddCommGroup G]) and specialise by instantiation
- HARD-CORE: represent reduction as P ↔ Q and check Q for equivalence
- HINDMAN: Rado's columns theorem, Milliken-Taylor theorem, central sets and Deuber (m,p,c)-sets
- INVARIANT: invariant f with f (step s) = f s
- LIFT-ITERATE: Zsigmondy primitive-divisor theorem
- LIT-SWEEP: none; formalise the cited theorem as a hypothesis axiom-free lemma statement (sorry-free requires proof)
- LLL: Lovasz local lemma (symmetric form: prod over events, e*p*(d+1)<=1 implies P(no bad event)>0) on a finite probability space with a dependency graph, built on ProbabilityTheory.IndepSets / iIndepSet; Mathlib has no named LLL (searched the Mathlib tree for Lovasz and LocalLemma)
- LP-SDP: Delsarte/Lovasz weak-duality lemma (any feasible dual gives bound) and exact rational dual check
- MIN-CE: general minimal-counterexample wrapper (well-founded measure, structure lemma, strict reduction => universal statement)
- NIBBLE: Rodl nibble / Pippenger-Spencer lemma (D-regular k-uniform hypergraph with codegrees o(D) has a matching covering all but o(n) vertices), proof by iterated random batch with concentration of degrees using ProbabilityTheory.measure_ge_le_exp_mul_mgf; no Mathlib material beyond Chernoff and union bound
- NONSTANDARD: Loeb measure
- POLY: Alon's Combinatorial Nullstellensatz (nonvanishing coefficient implies a non-root on a product grid), slice rank and Tao's symmetric slice-rank bound, polynomial partitioning
- POTENTIAL: potential-method template (state type, measure to a well-founded order, strict decrease lemma, terminal-state extraction) and weight-sum win criterion for Maker-Breaker
- PROB: threshold lemma for monotone graph properties and the Erdos-Renyi G(n,p) first/second moment calculation for subgraph counts
- PROOF-MINING: copy the neighbour proof, abstract the used property as a structure or Prop-valued hypothesis, then prove it for our case
- RAMSEY: finite and infinite Ramsey theorem R(k,l), Schur numbers, canonical Ramsey (Erdos-Rado); no Ramsey number statement in Mathlib
- REGULARITY: counting lemma for general H and hypergraph regularity
- SEARCH-SAT: SAT-encoding soundness lemma (CNF models iff combinatorial witnesses) and LRAT proof import
- SIEVE: Brun sieve, large sieve, GPY and Maynard-Tao weights, Bombieri-Vinogradov
- SPECIALISE: decide / native_decide on the finite instance; Finset.range enumeration; Nat.le_induction for the pattern once found
- SPECTRAL: expander mixing lemma and Hoffman ratio bound for regular graphs
- STABILITY: Erdos-Stone and Erdos-Simonovits stability theorem and the clean-up (cleaning plus edge-gain) step
- SYMMETRISE: wlog tactic; Finset.sum_comm; group-action orbits MulAction.orbit
- TENSOR-POWER: Finset.prod / Fintype product with pow_le_pow_left and Real.rpow roots
- WEAKEN: prove Q : weaker, then lemma Q → P with extra input; use Iff or implication chain with explicit hypothesis list
- WORK-BACKWARDS: apply, refine and suffices tactics, chain suffices h : Q from ... ; refine ?_ reversal via calc

## Shape tags

exist-infinite, colouring, density, extremal, asymptotic, additive, multiplicative, graph, geometry, order, finite-check, analytic, yes-no; `any` fits every shape. The selector reads them from the statement by keyword; `--tags` overrides.
