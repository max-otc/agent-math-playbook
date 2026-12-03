# How Erdős problems cracked, May–Nov 2026

123 problems flipped to solved from 1 May to 30 Nov 2026: 65 full flips on the site, the rest variants in formal-conjectures. 23 are bookkeeping (old result, new Lean link or status sync); 4 have no method on record. 97 cracks remain. 66 were AI-assisted.
General kinds of root: [KINDS.tsv](KINDS.tsv) (19 kinds).

## Patterns

1. **Long-open and prize problems fell to machinery from outside the problem's field, or to a recent heavy theorem.** #90 unit distances ($500, open since 1946): class-field towers from algebraic number theory. #1 ($500): Siegel-lemma lattices from geometry of numbers. #701 (Chvátal): Walsh-Fourier from Boolean analysis. #143 ($500; 2025 paper, marked in the window): the Duffin–Schaeffer GCD-graph method. #3 ($5000; marked solved in formal-conjectures on 23 Sep 2026, site not yet updated): Kelley–Meka and Leng–Sah–Sawhney nilsequence increments. #625 ($1000): a 2024 second-moment paper. The subfield's own toolkit had been tried on each of these for decades.
2. **Fresh, zero-prize problems fell to the subfield's standard tool with one parameter twisted.** #190: the local lemma with the colour count growing in k. #1139: CRT covering with *squared* primes. #138: a colouring of Z/q^D with D growing in k. #358: random subset plus Borel–Cantelli, then repair the exceptions. The tool was standard; the twist was the crack.
3. **Disproofs came from self-similar, multi-scale constructions.** #196 (2-adic reverse-colex order), #183 (recursive product colouring), #741 and #869 (block-by-block scales chosen by dependent choice), #330 and #486 (stage-wise residue reservoirs). Each fixes one scale, proves an invariant, then extends. 32 of the 97 cracks were disproofs.
4. **A crack often came from the proof of a near-neighbour.** #92 from #90; #1190 from #202; #351 from #283; #986 and #920 from one pseudorandom-graph paper. Once one problem in a cluster falls, its neighbours fall within days.
5. **Literature sweeps still settle about one problem in ten** (#131, #557, #857, #319, #985): an old or recent paper already holds the answer.
6. **Computer search cracked only 4**, all finite objects later checked in Lean (#193, #307 variant, #341, #1097).

## What the crack had that earlier attempts lacked

- A tool from another field, imported by someone fluent in it (patterns 1, 5).
- A parameter freed that earlier attempts held fixed: colour count, dimension, scale, prime power (pattern 2).
- An explicit invariant that lets a construction extend scale by scale (pattern 3).

## Shape to angle

| problem shape | angle that cracked it |
|---|---|
| density or asymptotic bound on integers | Fourier or sieve with a recent estimate; probabilistic count |
| "is there an infinite set or sequence" with "no" expected | multi-scale block construction with an invariant |
| colouring or Ramsey, exact growth | local lemma or random host with a growing parameter |
| geometry or distances | algebraic construction (number fields, lattices) |
| ordering or permutation of ℕ | 2-adic self-similar order completed from safe finite prefixes |
| covering or prime gaps | CRT covering with higher prime powers |

Use [PROCESS.md](../PROCESS.md) to turn these observations into a plan.
