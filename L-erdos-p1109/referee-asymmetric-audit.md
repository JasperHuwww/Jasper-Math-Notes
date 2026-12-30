# Independent review of the asymmetric and joint manuscripts

2026-12-27. Scope covers [the asymmetric handoff](HANDOFF-asymmetric-codex.md), rows 258–264, and the previous integer lifting results needed for the $9/22$ exponent. The concurrent aggregate-pair investigation was outside the review. This is an independent AI audit with four new local Lean lemmas. The complete theorems remain paper arguments.

## Findings and repairs

* [The earlier LS manuscript](lsplus-rounds.md), theorem statement and title. The implication for $r=o(\log\log N)$ is $\operatorname{LS}_+^r(G_N)\ge N^{1/2-o(1)}$. Equality was unsupported. The actual lower bound and its obstruction to small-round arguments are unchanged. The previous note 8227 had the same issue. The new note clarifies this without altering the historical record.
* [Joint character patterns](joint-character-patterns.md), §§1 and 4. With free ties, the lookup-table condition alone need not enforce the prime-square condition. For shifts 1 and 2 at $p=11$, the vertices $5$ and $237$ are squarefree and $1\bmod4$, and both have the fixed word $(1,1,1,1)$. Their sum is $2\cdot11^2$. The converse failure is witnessed in §1 at $p=17$. I corrected the stated scope. The counting conclusions for the restricted class are unchanged.
* [Joint lift paths](joint-lift-paths.md), §§4 and 7. The growing-list endpoint count assumes fixed $c>0$. The simultaneous-list statement uses $0<\epsilon<1$ so all singletons eventually occur. At $\epsilon=1$ the only list is empty, while $\epsilon>1$ excludes even the empty list and the minimum over assignments was undefined.
* [Dense orientation](dense-orientation.md), §5. Including $1/2$ in the rational repair requires $B\ge2$.
* [Asymmetric shifts](asymmetric-shifts.md), §8. Stated the degree and majorization hypotheses of Theorem E explicitly, as in §7. The product restriction alone would not imply the conclusion.

## Arithmetic and lifting

I checked [the finite lift](lsplus-fibres.md), [variance transfer](lsplus-transfer.md) and [short triples](lsplus-triples.md) in this order. The relevant graph is the induced graph on squarefree $1\bmod4$ integers, with every odd prime through $\sqrt{2N}$ available. An active sign has a uniquely determined split into equal and opposite congruences since the labels are nonzero modulo the odd prime squares. An equality-only extension larger than $H$ is paid once per hit. Padding a diagonal upwards preserves the comparison with the all-ones matrix. The selected column uses the lower-level points restricted to $k^2$-classes. The complementary column uses the extra unit of budget. Every extension chain is counted with weight $r^{\omega(k/q)}$ since the state family is closed under divisors. A Rankin exponent $\eta>0$ followed by $1/(s+\eta)<b<1/s$ gives the required subpower loss at $r\le(\log N)^{s+o(1)}$.

For the transfer the ratio-energy calculation requires the nonunit split $g=\gcd(z,d^2)$ even for the inverse-square frequencies. The use of $V>d$ removes the second factor from the geometric sum bound because $d^2/d=d<V$. The contribution from any fixed $(d,B)$ to the exceptional fraction is at most $N^{o(1)}(N/B+N/d)/X^2$. The same retained set of vertices works for all $q$ because a fixed $i,d,b,v$ determines the witness for a fixed $q\mid d$.

I independently obtained the following exponent checks for Theorem III+.

1. With $x=\log_N D$, $z=\log_N B_0$, $t=\rho-x$, the remaining range is $1-2\rho+t-o(1)\le z\le3\rho-1-t+\delta$. The class contains at least $N^{1-\rho-x-o(1)}$ distinct positions, since a single integer costs at most its divisor count. Pieces of length $N^{t+\delta}$ leave enough disjoint triples. After charging $O(N^{-2x})$ per class, the exponent target is $1-t$.
2. Compatibility of the three square congruences makes the pairwise gcds divide the offsets and their difference. Thus $M\ge N^{6z-3t-3\delta-o(1)}>8N$. An admissible $d$ determines at most one $n$. The factor $J^{-1}$ in the frequency sum survives taking an estimate for each fixed $f$.
3. For a normalized quadratic sum of order $N^{-v}$, the Dirichlet denominator is at most $N^{2v+o(1)}$. The case $q=1$ is immediate from the approximation itself. All other cases use spacing within blocks of length $\lfloor q/2\rfloor$. The integer $u$ obtained after dividing the numerator by $b_1^2$ costs $N^{\max(0,4z-2x+2v)+o(1)}$. Both remaining divisible integers are nonzero since $3V+t+\delta<2z$.
4. Subtracting $1-t$ in the two cases gives upper bounds $14\rho-6+11\delta+o(1)$ and $44\rho-18-4t+31\delta+o(1)$. Both are negative with $\delta=(9/22-\rho)/100$. The limiting box is $(\rho,t,z,v)=(9/22,0,5/22,1/11)$. The proof takes fixed $\rho<9/22$ before the limit and does not claim an endpoint saving.
5. The final denominator is $XH^{s-1}=N^{1-\rho(2-s)}$. Thus the lower exponent is $(9/22)(2-s)$ after taking the liminf. It is a bound for the relaxation. I found no material gap in this argument.

## Paths and population couplings

In [joint lift paths](joint-lift-paths.md), §2, the frequency denominator of $R^s$ is at most $N^{(1-a)/2}$. The Gram row bound applies on each progression after combining equal frequencies. The variance-sensitive exponential bound gives $D_c\ll T_c^2s/m$. Summing with weights $M_c/M$ and concavity removes $Q$ and yields the claimed $\beta$. The operator argument applies Cauchy–Schwarz to the positive forms $I-P_j$, then telescopes the squared norms since $I-P_j^2\succeq I-P_j$. No commutation is required. The support of the nonnegative product detects exactly those starting vertices with the prescribed path. The endpoint count uses only nonzero flips, so different flip sets cannot merge at one endpoint.

For §7 there are $d_SN+O(q_S^2)$ initial candidates. The total small-prime error is $O(N^{1-2\epsilon/3})$ and the remaining square-divisor tail is $O(N^{1-\epsilon/3})$. Both fit uniformly since $|S|!=O(q_S)$ and $|S|=o(\log N)$. Conditional on $u_S$, the seed is uniform among the compatible vertices, hence the completed population is uniform among the compatible $M$-subsets. Only events of sublists of $S$ can be inserted in (7) by this argument.

For §8, deleting vertices of degree greater than $\lceil 8N^{2-\lambda}/n_*\rceil$ costs at most $n_*/4$. Greedy deletion costs at most another $n_*/4$. The conditional hit probability is therefore at least $\xi$ at every step. The exponential bound on coverage failure beats the $2^{O(y^3)}$ assignments. Each monitored clique intersects the final independent set in at most one vertex. For §8.1 the initial law of $J$ is changed when a uniform seed is drawn first. The factor $1/t_i$ in the posterior is consequently essential. The reverse conditional kernel conditioned on a uniformly marked member recovers the intended population law and the exact joint singleton identities. No conclusion of full legality outside $S$ follows. Sharing every pair inclusion probability, on the other hand, would imply simultaneous exclusion of every tested forbidden pair by nonnegativity.

## Character estimates

The shifted-square differencing uses at most seven blocks. The final absolute complete mean has saving at least $0.035/128>1/4000$ because the factors of $q_0$ see independent complete shifts. The auxiliary-label argument in §8 of [asymmetric shifts](asymmetric-shifts.md) uses the Gram matrix over **shifts**, not the Gram matrix over labels. For the latter, the reflected shift identity in [dense orientation](dense-orientation.md) correctly includes $(\chi_p(-1)-1)/p$. The Weil applications use products with simple roots after removing possible square factors. I checked the degree dependence in [Heath-Brown and Pierce, Lemma 3.1](https://arxiv.org/pdf/1404.1677#page=12).

The amplified quadratic sieve needs all square-product pairs of tuple coefficients. The bound by $(2r-1)!!\,m^r$ counts all of them, including repetitions, in agreement with [Liu, equation (2) and §5.1](https://arxiv.org/pdf/2505.09637). The binary quadratic count splits by the common gcd, then by a root class, and the norm-one units have geometrically separated absolute values. In the two-shift finite overlap inequality both extremal cases at $\theta=1/3$ give $1/6$. The cubic obstruction controls each quadratic projection individually before the concentration step and uses a common fixed shift after averaging. I found no defect in these estimates after the scope clarifications.

## Verification and publication

Lean 4.36.0 (arm64, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9) compiled both new files locally without diagnostics. Each theorem's printed axioms were exactly propext, Classical.choice and Quot.sound.

The launcher was `/Users/jasperhu/.elan/bin/lean` with the explicit selector `+leanprover/lean4:v4.36.0`. The installed binary is `/Users/jasperhu/.elan/toolchains/leanprover--lean4---v4.36.0/bin/lean`. For each check the process-local `LEAN_PATH` was the colon-separated expansion of `/Users/jasperhu/Goldbach/goldbach-work/lean/.lake/packages/*/.lake/build/lib/lean`. No default toolchain or environment file changed. In that package tree, `mathlib/Mathlib/Data/Real/Basic.lean` publicly imports `Mathlib.Basic.Real.Basic` and marks the former module deprecated since 2026-08-27. The replacement object is `mathlib/.lake/build/lib/lean/Mathlib/Basic/Real/Basic.olean`.

* [RefereeTripleArithmetic.lean](RefereeTripleArithmetic.lean) checks P1109.Referee.offset_divisor and P1109.Referee.exponent_budget over the integers and reals, respectively. They assume the indicated congruences, numerator reduction, and limiting dyadic inequalities. There is no Lean verification of the analytic estimates or of the whole graph lift.
* [RefereeMarkedLists.lean](RefereeMarkedLists.lean) checks P1109.Referee.marked_mixture and P1109.Referee.list_overlap. They are the finite-sum consequences of the marking identity, exact cardinality and reverse kernel normalization. The construction of the measure and the existence of the supported convex decomposition remain paper arguments.

All five local scripts passed. The arithmetic tests covered 12,348 CRT cases, 8,109 triple congruences, 18,456 inverse numerator reductions, 460 quadratic differences, 100 kernels and five limiting exponent vertices. The list checks covered 100 uniform seed cases, 1,696 monitored seed cases and 36 clique comparisons. The path checks covered 2,454 conditional distributions and 432 order and mask cases. The asymmetric and earlier fibre scripts also passed, including 2,393 shift Gram cases and 140,952 pair checks. The analytic exponential sums and path operators use floating point. No asymptotic conclusion is inferred from finite experiments.

After reporting the findings to the parent session, I posted [the reviewed English update](referee-asymmetric-progress.txt) via the configured ProofMesh task_notes tool on task L-erdos-p1109, node pm1109_kernel_obstruction. The receipt and a subsequent read both matched the text as note 20078, kind blocker. This was the only remote write. No claim, credential operation, lease, submission, verification job, or notice acknowledgment was performed.

### Reviewed SHA-256 digests

    094f35cf52a458d915a18644de9ddb8157a6687b4dd18e4d045425ff0d95eafb  asymmetric-shifts.md
    3c3b7f8fcbe585553ba7ba76216fdc5c4123daa975a21c48be35ee8fb1b28026  dense-orientation.md
    a39b8b86cfbf8bf4e935b1dc409bc2b117d8243ceea2cef7972c246711793b02  joint-character-patterns.md
    07b505a9a297c5bd03d383e7208ffa0e58aa929a46d5c29fd614886b4c1937cd  joint-lift-paths.md
    e3ba69404b1894d8fc12f62551f89c119a999f5d83a59041119928e523721c47  lsplus-triples.md
    c022c011c4fc1109578d7e5da1acbc418f964fe3e84e3f0c051c7e5725f94173  lsplus-rounds.md
    f34adc73241c1b2305b9eb717acc59f50349427deb269293c6e631e6bd2a1cf4  RefereeMarkedLists.lean
    8a003765e3b6af26e1aa733d85a4329c5060a830d661d8b6ac07612667b7943a  RefereeTripleArithmetic.lean
    ddf1e186dc7d3c2002f038017f262f237412094b2310027c34ab8085d44e3845  referee-asymmetric-progress.txt
