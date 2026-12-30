# Erdős #1109 — exact lifts and shared vertices, rows 298–302

Local research handoff, 2026-12-27. This continues [the previous handoff](HANDOFF-polynomial-codex.md). Write $L=\log(2N)$, $M=|A|$ for $A\subseteq[1,N]$. The original condition includes squarefree doubles. No new general upper exponent in this batch. The current [dense result](HANDOFF-eight-eleven-codex.md) and [sparse examples](HANDOFF-sparse-codex.md) still apply.

## What to read first

1. [Marked walks §§1–5](sidon-marked-walks.md) give an unconditional sufficient condition for a prime square to divide a sum. The unsolved step is to force enough **square products** on these walks. The character tests are consequences.
2. [Fixed-column rank §6](sidon-walk-rank.md) gives a short, unconditional statement for every true set. Its input is a positive logarithmic surplus of sums over differences. It gives affine dimension bounds after allowing arbitrary comparison columns. This is separate from the walk criterion.
3. [Weighted anchors](sidon-weighted-anchors.md) give genuinely private prime factors for many sums against common anchors. They improve the size thresholds in rows 285–286 and allow additional prescribed comparisons.

## One prime and many primes

At a fixed $p$, first impose $x+z=0\bmod p$. The second digit is $(x+z)/p\bmod p$, with the carry included. For windows of length at most $H$ moving independently in each first residue even after the test prime $q$ is known, [row 298](sidon-lift-windows.md) gives an unconditional second-prime character estimate. With $C_p$ the sum of squared occupancies modulo $p^2$, the relative error at scale $H C_p$ tends to zero if $H C_p/(ML)\to\infty$ and $Q=LHC_p/M$. The norm argument uses fixed dyadic partitions with bounded degree at each scale. For singleton cells one digit can be a perfect matching. [Row 299](sidon-lift-matching.md) realizes this by actual integers while enforcing several, but not all, prime conditions. A freely varying weight on the vertices completely removes any sign cancellation in this example.

For $y=L^k$, fixed $k>2$, take $P\asymp y/\log y$ marked primes in $(y/2,y]$, $M\ge y^2$, and cap each selected subpopulation $A_p$ at $O(W)$ per residue modulo $p^2$, $W=M/y^2$. Fix a digit per first residue and prime. Put every selected incidence into **one** bipartite graph on two copies of $A$, preserving its mark $p$. All vertex functions in the second-prime test are shared across marks. The degree bound is $D\asymp PW$. A bad incidence has $p^2\mid x+z$. The maximum multiplicity $U$ is at most $L/\log(y/2)$.

For the number $Z_8$ of closed oriented eight-step walks with square product of sum labels, including repeated positions, [row 300](sidon-marked-walks.md) gives
$$
 Z_8/D^8\ll L^4/y^2+bU/D^2
$$
with $b$ the number of bad incidences. At each good position a different label must be divisible by the mark. Reserve a low-indegree position for closure and reverse the path if necessary. At least three steps now require a divisor of a previously known sum. No mutual independence of these divisibilities is used. A positive fixed lower bound on $Z_8/D^8$ would therefore give $\gg D^2/U$ actual square hits.

With no bad incidences and $\gg MPW$ edges, lists of $o(y^2/L^4)$ square classes per pair of endpoints cannot cover a positive fraction of the four-step paths. A single common nonzero integer digit, reduced modulo each prime and omitting its prime divisors, suffices to populate a graph if a positive proportion of the primes have $\gg M^2/p$ opposite first-residue pairs. That hypothesis is not proved here for arbitrary subpopulations or bands. Even then this choice of digits alone cannot force a bad edge.

## What the tests say

* Under quadratic GRH, a Legendre sign at $q\asymp L^\ell$, $\ell>2$, has mean cut discrepancy $o(MPW)$ on the fixed graph without bad edges. Edge weights are fixed in advance. The equation for the expected path second moment is used separately for each endpoint pair, taking square roots before summing.
* Unconditionally one can average over multiplicative characters of $q$ or $q^2$ with $Q/L\to\infty$. One may keep the high-digit character fixed and average the twists from the field. The unit part of the sum is allowed. Edge weights can depend on $q$ before the twist. The equality of alternating products suffices in this argument and even removes the bad-edge term. That equality is strictly stronger than square product. For example $6,110,390,286$ occur cyclically from rows $5,109$ and columns $1,281$ and give a square product with $6\cdot390\ne110\cdot286$.
* These are absolute errors at the full graph scale. A mask selecting only the missing zero digit can have no edges. The character arguments give no lower bound for its size.

## Unconditional constraints on every squarefree-sum set

For $m$ elements in one dyadic block, match opposite nonzero residues at each prime, weighting by $\log p$. The sum-versus-difference inequality leaves weight $\gg m^2$ above $c m$. Each vertex meets any one prime at most once in its matching. [Row 301 §§1–4](sidon-walk-rank.md) normalizes these weights by the degrees and counts closed walks with vanishing parity vector. This gives bounds for stationary paths, even after arbitrary endpoint factors.

For the rank alone, when $m\ge CL$, at least half the columns $z$ carry recorded matchings of weight $\gg m$ with at most $\log |n|$ weight marked by divisors of any prescribed nonzero $n$. Matchings may differ between columns. For every comparison $c\ne z$ and every base row $u$, the products
$$
 (x+z)(x+c)(u+z)(u+c)
$$
span dimension $\gg m/L$ modulo squares even restricted to primes above $c_1m$. A witness at $x+z$ must divide $c-z$ or occur in the parity vector for $(x+z)(x+c)$. The support of all vectors in a linear span is covered by the supports of a basis chosen from them. This proves [§6, (9)](sidon-walk-rank.md), including the version for a fixed number of comparison columns and affine subspaces. The whole-set corollary has rank $\gg M/L^2$ at $M\ge C'L^2$.

[Row 302](sidon-weighted-anchors.md) fixes $b$ common anchors with $\gg_b m/L^b$ rows having private witnesses against the anchor factors and doubles, or $\gg_b\sqrt{m/L^b}$ rows with privacy against all other sums and nonzero differences. After the anchors, a fixed number of comparison columns and one base row can be prescribed before choosing the rows. This works by bounding the product weight of all tagged rows whose witness divides a prescribed integer. For a general set replace $m/L^b$ by $M/L^{b+1}$. The character-word corollary invokes quadratic GRH.

The independent auditor also supplied a simultaneous version, now [§7 of row 302](sidon-weighted-anchors.md). For example when $m/L^b\ge C_{a,b} L$, choose the rows and all their witnesses before seeing up to $a$ extra columns and the base row. For each comparison, at least half the chosen rows retain the extra privacy after deletions depending on that comparison. The proof uses a two-colouring to separate offending witnesses from their targets before taking a union bound over the comparison data.

## Verification and outstanding work

[Local Lean](SidonMarkedWalks.lean) with Lean 4.36.0 checked `matching_surplus`, `witness_arrows`, `cut_position` and `expose_path`. The axiom reports involve only propext, Classical.choice and Quot.sound. These cover finite steps. The walk bounds, rank conclusions and analytic estimates have not been formalized in full.

[Finite regressions](code/check_lift_walks.py) checked 1,552 windows, 6,072 closed walks, 615 tagged rows and 197,728 column-support incidences. The integer weights in the last checks are $p$ in place of $\log p$ to check combinatorial charging exactly. A separate AI audit session reported no substantive gap in rows 296–302, including the weighted paths, rank and anchors, and confirmed the local regressions and Lean checks it ran. The later §7 is its proposed extension. No human review or complete formal verification. No ProofMesh operation by this session for these rows.

The next arithmetic question is whether **absence of the zero digit on all marks** creates a restriction on the same integer path products that competes with the dispersion estimate. For example, at a good position the marked unit part is fixed modulo its own prime, giving a necessary square-residue condition for the product of all unit parts of a square walk. Such a restriction alone is an upper constraint. A proof via (3) still needs a lower bound, or a separate contradiction to simultaneous missing digits. Keep the case of few opposite first residues separate. The quartic construction in the earlier handoff rules out assuming first-residue pairs at every prime.

