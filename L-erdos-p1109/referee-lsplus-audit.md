# Independent local audit, Erdős 1109

Reviewed on 2026-12-27. The starting context was [the local handoff](HANDOFF-lsplus-codex.md). I rederived the steps below from the graph, product law, finite LP, and lift definitions. This is an independent AI review, with three local Lean lemmas and finite numerical checks. It is neither external peer review nor a formalization of the four papers.

**Verdict.** I found no material error requiring a change to the four reviewed manuscripts or their regression script. I left those sources intact. In particular Theorem II gives a relaxation lower bound $N^{2/5-o(1)}$ at $\lfloor\log N\rfloor$ rounds. The proof of the lifted orientation theorem pays for the biased singleton under new pins, and the proof of Theorem B works uniformly over the stated vertex-dependent groupings. No upper bound on the integer independence number follows. Two older or tempting invalid shortcuts and their actual resolutions are recorded below.

## 1. Finite recursion and random conditioning

In [lsplus-fibres.md](lsplus-fibres.md), each odd-prime residue different from zero labels one of two opposite signed basis vectors. A multiple of $p$ that is nonzero modulo $p^2$ is allowed. Removing a diagonal is safe exactly when it is an isolated block in the positive semidefinite summand. All off-diagonal entries thus come from the full product. Keeping the empty support unchanged ensures the Schur comparison with $J$, including on a singleton. On a $q$-fibre, omitted prime factors of $q$ cannot create an edge.

**Invalid shortcut.** The product test $p^2\mid(i-j)(i+j)$ is too weak to characterize signed activity. For $i=5,j=85,p=5$, both integers are squarefree and $1\bmod4$, and $25$ divides $80\cdot90$ but neither factor. The earlier theta argument should use the implication from activity to product divisibility only. The new paper already uses the two separate signed congruences, which are mutually exclusive on the stated vertex set. In particular assignment to $a$ and $b$ is legitimate.

The selected branch has marginal $1$ at the selected vertex, zero on neighbors, and exactly one contribution $1/D$ for each equality extension of every other eligible vertex. Repeated hits are necessary. The tail pays per hit and uses legal singletons. The excluded branch needs the extra $1$ in the denominator to ensure $1/(D-1)\le1/D_{m-1}(q)$. The box argument is valid because the edge construction admits zeroing by simultaneous row and column deletion, and adjoining a fixed 1 duplicates row and column zero in the padded matrix. The empty vertex set is directly feasible.

For $F^r$, the position of first appearance of each new prime is independent of every other one. Divisor closure of the finite family permits every intermediate support. Thus a chain ending at $k$ has multiplicity $r^{\omega(k/q)}$, including the identity case $r=0$. The fixed small Rankin exponent $\eta>0$ permits $1/(s+\eta)<b<1/s$, giving a product logarithm $O((\log N)^{sb+o(1)})=o(\log N)$ before sending $\eta$ to zero. The first integer union over bad vertices has power $2-2(1+s)/3+(2s-1)/3=1$ before its logarithmic saving.

In the random model the event identifying the survivor set factors by vertex. For each survivor the nonzero restrictions then factor by prime. After fixing one row, contributions from distinct other rows are independent even with pairwise truncation at $R_{ij}=N^4$. Conditioning instead on simultaneous truncation success would lack that justification. The divisor estimate bounds the truncated sums per row, and $O(N^2\log N/N^4)$ bounds the probability of some discarded pair, independently of the row concentration step. The union over $O(N^{3/2})$ row-state pairs is valid. The simultaneous round statement uses one event independent of the depth.

## 2. Arithmetic transfer

For [lsplus-transfer.md](lsplus-transfer.md), equality of residues of $b^{\pm2}z$ forces the same $g=(z,d^2)$, because all $b$ are units. Dividing by $g$ takes the products to the unit group modulo $n=d^2/g$, with the trivial group at $n=1$. The ratio energy uses list multiplicities. At fixed first two $b$ values, the product of the other two is restricted to at most $2^{\omega(n)}$ classes of unit roots, valid even for the inverse-square energy. Counting integer products and their divisor representations gives the asserted Cauchy bound. Signed nonzero $z$ causes at most a constant sign factor. In the estimate after square roots, division by $g$ absorbs the factor $\sqrt g$ in the $B/d$ term.

For long $v$ the constant frequency cancels **before** Parseval. The frequency block has dual energy at inverse squares and factor $\min(V,m/T)^2/m$. After multiplication by $T(1+T/d)$ the first piece costs at most $V$ and the second at most $m/d=d<V$. This includes nonunit frequencies through the preceding gcd argument. For $m=1$ the variance vanishes.

The map $d=qa$, $n=i+j=b^2v$ gives $n\equiv2i\bmod d^2$ and fixes the witness from $i,d,b,v$ for fixed $q$. Counting all admissible tuples is an upper bound even if multiple tuples witness one support. Each residue occurs at most $2N/d^2$ times because $d$ is odd. The deviation threshold $N^\varepsilon X/d$ therefore cancels the $d^2$ in this multiplicity, leaving an exceptional fraction at most
$$
N^{-2\varepsilon+o(1)}(NH^2/X^3+N/X^2).
$$
This is $o(1)$ for $X=N^{3/5}$ and $H=N^{2/5}$. The deletion depends on $d$ once, before the fibre recursion. For $d>H$, $N/d^2\le X/d$, and at most $N^{o(1)}$ choices of $b$ occur per witness. The harmonic sum over $d=qa$ and $T_q\ll X/q$ leave $XH^{s-1}$ in the denominator, giving exponent $(2/5)(2-s)$.

The reduction at $X=\sqrt N$ uses that for squarefree odd $d$ and $i\in W$ one has $(2i,d^2)\mid d$. This suffices for the unit root argument in the block $V\le L_d$, $B<d$. The large-deviation union (5) in §4.1 is still a hypothesis in the reviewed proof. The displayed high moment input is only proved there at $j=1$.

## 3. Joint lifts of the test coordinates

In [lsplus-orientations.md](lsplus-orientations.md) the common data are the test expectations and the listed vertex means. The laws implementing different projections may differ. The base mixture can therefore use one component for each vertex of the projection. Each component is legal, includes the fixed stable set, has the full test means, and adds the distinguished vertex with probability $1/J_0$. An event involving several queried bits at one prime still has the correct expectation because required bits contain at most one per prime and all other bits stay independently fair.

The Walsh monomials shared by two truncated densities give precisely the unpruned small test supports. Pinned labels give zero signed basis vectors. Opposite labels on a pinned bit are impossible among compatible active vertices, so omitting those rows creates no nonzero edge entry. The remaining matrix is a sum of pruned positive semidefinite summands. Padding yields one joint Gram matrix, with constants for fixed vertices and the original tests in the common fair-law space.

**Invalid shortcut.** A legal singleton with marginal 1 generally forces some free bit, contradicting its fair test expectation. The current proof instead spends $J_0/D$ per omitted hit, using the seed law under the newly pinned bits. The marginal of the added vertex is then $1/J_0$. Extending the integer cutoff to $\sqrt N$ eliminates the integer equality tail. This resolves the issue both for selected vertices and for oversized test extensions.

For a **selected** vertex the new pins agree with every surviving nonneighbor. The unrestricted equality extensions dominate the actual off-diagonal counts, since the latter omit pinned bits. The inductive boxes or deletion in a legal integral outcome can scale the excess separately at every coordinate while keeping all test means unchanged. For an **excluded** vertex the seed residual law gives
$$
(Dz-z_i^+)/(D-1)=((D-J_0)z+(J_0-1)w_i)/(D-1).
$$
Only the first component needs a positive free-vertex marginal. The inequality $D-J_0\ge D_{m-1}(q)$ provides at least $1/(D-1)$, enough for every required residual. The minor bound $Z_{ij}\le D$ supplies nonnegativity.

For a **test or its complement**, disjoint assignments of the queried free bits partition the event. On each assignment, compatibility gives a multiplier $2^{a_j}$ because joint expectations of its indicator with the truncated density are exact. Expanding that factor over subqueries forces one fibre per nonempty intersection. Distinct bits at the same prime have empty intersection of required vertices. Small extensions cost at most $\lambda D_{m-1}(q)/D$ since the remaining primes exceed $\log N$. For an oversized extension, choosing any member counts all others by a single term in its omitted equality list. The resulting bound $1+T_q$ covers the singleton case too. Thus both event polarities fit the budget, even for nonmonotone tests. The proof requires no joint law for all vertex variables.

## 4. Width, duality and the arithmetic obstruction

In [orientation-width.md](orientation-width.md) the moment perturbation preserves every prescribed pattern by the falling-factorial formula. Its negative part at a node is covered by the original binomial mass. The mixture weight $1/h$ is legitimate for every projection, including a clique. In the model each fixed orientation gives independent fair match signs conditional on the vertex set. The squared character sum takes values in $[0,1]$ with expectation $1/K$, and the exponential union bound uses the number of **bits** in the string. The elementary endpoint constant $1+\log((\log 2)(k-1)/k)$ is positive for $k\ge3$. The model cutoff here must include the tested primes, as it does in the full model.

For $h=1$ with no added edges the primal has one global probability vector and independent copies constrained to the same degree-$t$ moments. Maximizing at vertex $i$ selects it exactly on its required cylinder. The Lagrange signs are $+\mathbb E_\nu v$ and $-\mathbb E_{\nu_i}v$. The separate maxima over the local laws supply precisely the smallest admissible constant terms of the majorants. Finite LP strong duality applies because the primal has a feasible probability law and bounded objective. This equality does not extend automatically to $h>1$. In particular the majorants may involve *unrequired* bits.

For Theorem B, fixing $i$ and regrouping by $C=i-z^2$ preserves the exact squarefree condition on $i$. The character sum is $-1$ by factoring $z^2-a^2=2i$ away from primes dividing $i$. Pairwise CRT with independent tie coins makes the group variances $O(n+n^2y^2/Z)$. Fixed $b$ permits a common good event for a single grouping. The forced primes cost at most a subpower factor since $\omega(i)!\le i$. For the other groups the common noise parameter gives mean $vn+O_b(\sqrt n)$ and the two independent binomial masses pay at most a polynomial in $n$ times $\exp(O_b(1+t^2/n))$ in reciprocal probability on the consecutive interpolation grid. This is subpower with the stated large-group cutoff. Local interpolation followed by extrapolation of degree at most $bt$ to 1 costs $\exp(O_b(t+1))$. Signs at real arguments are immaterial since the final grid values are nonnegative. Empty groups and degree zero reduce to constants. Drawing the shift rather than optimizing it separately gives a single law for every summand, with no union bound over the number of groupings.

## 5. Executed checks and limits

Local Lean 4.36.0 (arm64, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9) compiled both files against existing Mathlib objects. The command-line checks returned exit code 0. For each theorem the printed dependencies were exactly the three standard axioms propext, Classical.choice and Quot.sound.

* [RefereeFibreChains.lean](RefereeFibreChains.lean) proves P1109.Referee.cost_eq for any finite downward-closed family of supports and any commutative semiring. This covers the full additive recurrence (4) of the finite lift.
* [RefereeColumns.lean](RefereeColumns.lean) proves P1109.Referee.selected and P1109.Referee.excluded. They formalize the convex combinations given the lower-level boxes, the overlap domination, the residual identity and the budget inequalities. One can omit deterministic coordinates and add a zero-hit term of the slack mass. Nonnegativity of the target for the excluded column still needs the mathematical minor argument.

No Lean statement here establishes the graph kernel, the arithmetic estimates, the entire induction, or the final theorems. Local compilation does not imply any remote verification.

The original [regression script](code/check_lsplus_fibres.py) was inspected and rerun with assertions active. It reported 140952 pair checks, 276 witness triples, three cutoffs through depth eight, 96 variance and energy cases, 8402 assignment events, 51 PSD cases, four score cases, 182 seed and exclusion cases, 422 shifted identities and four interpolation cases. The Parseval comparison uses floating point, while the PSD reductions and interpolation identities use exact arithmetic. These tests check finite identities only.

**Local follow-ups.** [Growing groups](referee-growing-groups.md) extends Theorem B to $b+t=o(\log N)$ for total degree $t$. [Sharper atoms and endpoint bounds](referee-width-endpoint.md) gives a relative atom estimate, an elementary endpoint improvement, and enlarged parameter ranges after lifting in §4. These two new arguments are separate from the independent review and should themselves be checked. Their new regression scripts [check_referee_groups.py](code/check_referee_groups.py) and [check_referee_atoms.py](code/check_referee_atoms.py) passed 117 local plus 564 tensor checks and 59 atom cases respectively. The former initially exposed floating point division on a one-node empty product in the test itself. Starting that product at a rational unit fixed the test. The [candidate progress note](referee-progress-note.txt) summarizes only the reviewed fixed-group result. No ProofMesh operation was performed.

Reviewed source SHA-256 digests in file order:

    a2e485bc9fbbe600f0d24cdc4e593d7c2212ce4a8f008f43ef69dd27b1913d47  lsplus-fibres.md
    d435c6922189df0fefede59e8873bd43b71c89d4f293c852e194e61e81d23c45  lsplus-transfer.md
    fb4362b9a5d9d97f30b200eeb87ebeab3e011e476ff4abb49d446a78121497df  lsplus-orientations.md
    97129f1336c06b11506fd10be22cd9b485078cc055d93a41c80f8b0e27320a8d  orientation-width.md
    e01c57efc547df0428b855dcf739d8b76292b98f6ef5f1d415ea874efb4c59de  code/check_lsplus_fibres.py
