# L-erdos-p1055 — orbit product cover (2026-12-27, Codex)

Local research handoff. No claim, remote write, experiment or Lean check.
Based on the read-only v1 snapshot in this session. Recheck availability before any claim.
See [node-status.md](node-status.md) for the December 22 snapshot and
[heuristics-research.md](heuristics-research.md) §§2–4 for the earlier chain analysis.

## What changed

The open list has four v1 nodes. The earlier `p1055_no_rigid_peak_chains`
is absent. The list alone does not establish how it was resolved.

| Node | Difficulty | Checkpoint | Failure records | Research question |
|---|---|---|---:|---|
| `p1055_orbit_product_cover` | hard, preferred S | no | 0 | Cover every admissible terminal prime for sufficiently large m |
| `micro_5fec95b7924d48939a7c9fff936649dd_2` | normal | yes | 8 | Escaping primes in arbitrarily large dyadic windows for each k |
| `micro_ef314acd7e284b8ebd95b982064a3762_1` | normal | yes | 3 | More than n prime or balanced-semiprime values in every sufficiently large box |
| `micro_cf79a319cdde48a1ba7179ac38d5baf9_2` | normal | yes | 3 | Sieved primitive semiprime count plus twin count at most n for arbitrarily large n |

Sources: `list_work`, both pages of `inspect_task` failures, task notes through
#7719 and lemma search for `p1055`. Peer notes #7473, #7578 and #7719 are
leads. The counts in the table are reports, not disproofs. The older estimates
R/n ≈ 1.53 and S/n ≈ 0.62 are heuristic and do not settle either counting node.

## First local target — p1055_orbit_product_cover

The planner reports a Lean check of the telescoping reduction and leaves the
interval cover open. The open listing has `depends_on = []`. The frozen template,
allowed imports, shared prelude and GRH permissions have not been checked.
The arguments below are on paper only. No GRH assumption is used.

Fix K ≥ 1. The target is eventual in m, uniformly over the remaining parameters.
Write M = 2^m, h(x) = gcd(D,x), f(x) = x − h(x), x_i = f^[i](A),
R = {x_0,…,x_s}. In particular s ≥ 2, m ≤ 4Ks, 2^s ≤ D, 2^s D < M,
A < D, x_s = 0 and |R| = s+1. Retain the sum, nesting and projection
hypotheses from the node. Given a prime b > M with Db < M²+M and Db−A < M²,
find nonzero x in R and a prime p ≤ M with Db ≡ x mod p·h(x).

### [PROOF, paper] Exact meaning of a missed b

Set N_x = (Db−x)/h(x). This is integral and N_0 = b. For x > 0 in R,
h(x) is a proper divisor of D, so N_x > (D/h(x))(b−1) ≥ 2M.
Also N_x < M². For x = A use Db−A < M² directly. For 0 < x < A
the nesting condition gives 2h(A) | h(x), hence N_x < (M²+M)/2 ≤ M².
Thus p·h(x) | Db−x iff p | N_x, and a composite N_x has a prime
factor ≤ M. A missed b is equivalent to simultaneous primality of all
the nonterminal N_x.

For i < s the recurrence gives

    N_{x_i} + 1 = (h(x_{i+1}) / h(x_i)) · N_{x_{i+1}}.

The ratios are even integers by nesting. This connects the target to the
earlier variable-multiplier chain and run/gap work.

### [PROOF, paper] Projection tests are necessary for a miss

Temporarily omit both projection inequalities. Suppose b is missed. For every
positive q with all prime factors ≤ M, every N_x (including b) is coprime to q.
Consequently gcd(Db−x,q) = gcd(h(x),q). For I ⊆ R, translation followed by
reflection sends the distinct residues of I injectively into the allowed set V
via a ↦ Db−a mod q. This proves the first inequality.

Let c_v count the preimages in I of v in V. Then ∑ c_v = |I| and ∑ c_v² is
the ordered equal-residue pair count in the second inequality. Sum
(c_v−j)(c_v−j−1) ≥ 0 over V using integer arithmetic, including empty fibers.
This proves the second inequality for every natural j. In fact the second
inequality follows from the first alone by padding the fiber list with zeros.

Hence the tests can prune candidate orbits before searching b. They impose
no additional restriction on an actual all-prime witness. There is no need
to enumerate infinitely many q to certify a finite miss.

### Boundary case and remaining obstruction

Take D = 2^s and A = D−1. Then x_i = D−2^i and h(x_i) = 2^i for
0 ≤ i ≤ s, giving ∑ h = 2D−1 = D+A. For i < j the gap 2^j−2^i is
less than 2^j and has gcd 2^i with 2^j. The normalized values in reverse
order are 2^r(b−1)+1 for 0 ≤ r ≤ s. These are precisely the doubling
runs considered in the earlier notes.

The planner's example m=5, s=2, D=4, A=3, b=79 gives 313, 157, 79.
It satisfies the size bounds for K=1. A single miss only rules out thresholds
m₀ ≤ 5 for that K. Refutation needs unbounded m for one fixed K.

## Next local steps

1. Use the example as a regression test. For a fixed K and m, enumerate
   ceil(m/(4K)) ≤ s with s ≥ 2 and 2s < m, then 2^s ≤ D < M/2^s.
   Filter the A-orbits by the exact structural conditions.
2. For each survivor search primes from M+1 through floor((M²+A−1)/D).
   This upper bound also enforces Db < M²+M since A < D < M.
   Record the first small prime divisor found or certify all normalized
   values prime by exact trial division at small scales.
3. Separate pure doubling runs from mixed ratios. Compare the latter with
   the run/gap lemma in §3 of the earlier notes. The unresolved step is a
   uniform exclusion of long all-prime chains under the size constraints.
   Finite coverage alone cannot establish that step.
