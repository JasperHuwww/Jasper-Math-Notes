# Round 7 · BES · Fractional rounding, simultaneous shifts and the original cell

2027-01-01. Starting snapshot [Ramsey 1208](../../ramsey/progress.md) and [BES §12.836](../../attack-log.md), with [profiles](../../crossing-profiles.md) and [the two-orbit deduction](../../../arithmetic-tensor-geometry/tensor-curve-1157.md) also available. Local deductions are provisional and unpublished. The literature check is of statements and selected proof passages, without a complete proof audit.

## 1. A warning before using a weighted matching statement

**[SOURCE]** Keevash–Staden, [Ringel's tree packing conjecture in quasirandom graphs](https://ems.press/content/serial-article-files/50361#page=22), JEMS 27 (2025), DOI [10.4171/JEMS/1604](https://doi.org/10.4171/JEMS/1604), Lemma 2.8 and ensuing discussion, printed pp. 1790–1791. I inspected the typeset formula on p. 1790. Its weighted setting is unusually close to [catalogue §1](../../crossing-catalogue.md). Take $C^{-1}\ll\alpha\ll\beta\ll r^{-1},\ell^{-1}$, edge weights at least $C^{-1}$, vertex loads at most one and pair loads below $C^{-\beta}$. It specifies one distribution on matchings, for which a given clean test $f$ with nonempty pinned sums $f_S(H,\omega)\le C^{-\beta} f(H,\omega)$ has failure probability at most $\exp(-C^\alpha)$ at relative error **also** $C^{-\beta}$. For a linear test the nonzero pinned sums are its individual coefficients. The distinction between the two exponents matters.

**[OBSTRUCTION] Literal reading of this quantitative statement.** Fix the hierarchy with $0<\beta<1$, put $B=\lceil C^\beta\rceil$ and take $8B$ disjoint graph stars with $2B$ edges each. Give each edge weight $1/(2B)$. This is at least $1/C$ for large $C$, vertex loads are at most one and pair loads are below $C^{-\beta}$. Use independent fair bits on edges as the coefficients of a random linear test, zero on all other tuples. This is clean. Its weighted sum $T$ has mean $4B$ and variance one. With probability $1-o(1)$ we have $|T-4B|\le B^{1/4}$, which also gives the pinned-sum condition.

For any fixed matching of size $m\le8B$, its test value has distribution $\operatorname{Bin}(m,1/2)$. Success on the preceding typical event forces this value into $4B\pm(B^{1/4}+6)$. For $m<3B$ this is impossible at large $B$. Otherwise the largest atom is $O(B^{-1/2})$, giving probability $O(B^{-1/4})$. This uniform upper bound plus the probability of an atypical test tends to zero. Averaging over a matching distribution independent of the test contradicts the asserted success probability for every eligible test. This calculation needs no independence between $T$ and the matching's test value. It concerns the printed exponents only. I found no correction in the bounded search and draw no conclusion about later applications or the paper's main theorem. Use a separate small error exponent as in Ehard–Glock–Joos when its hypotheses fit.

## 2. Source comparison

**Target.** Fixed uniformity $r\ge2$, $O(N)$ vertices, $N=n^2$, edge instances allowed to be parallel, nonnegative weights $w$, vertex loads at most one, pair loads at most $\xi=o(1)$ at any rate. Seek one matching with additive error $o(N)$ on every one of $\exp(o(N))$ prescribed signed tests of modulus at most one. A union bound at this scale is available with failure $\exp(-c_\eta N)$ for each fixed tolerance $\eta N$, followed by a slow diagonal. A single random matching with the right one-edge marginals need not have this concentration.

* **[SOURCE]** Kahn, [A linear programming perspective on the Frankl–Rödl–Pippenger theorem](https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291098-2418%28199603%298%3A2%3C149%3A%3AAID-RSA5%3E3.0.CO%3B2-Y), March 1996, Theorem 1.5 as reproduced in the publisher abstract, **abstract only**. This is the closest qualitative onset. Bounded rank, fractional matching, pair load tending to zero, **fixed** number of nonnegative costs. For each cost one needs $\sum c_e^2w_e=o((\sum c_ew_e)^2)$. The publisher's online display of the conclusion has ambiguous notation, so I use this only as a fixed-family precedent. No uniform error for growing families is inferred.
* **[SOURCE]** Ehard–Glock–Joos, [Pseudorandom hypergraph matchings](https://arxiv.org/pdf/1907.09946v1#page=3), v1, 23 July 2019, Theorems 1.2–1.3, pp. 3–4, [journal version](https://doi.org/10.1017/S0963548320000280). Theorem 1.2 needs an $r$-graph with maximum degree at most $D$, maximum codegree at most $D^{1-\gamma}$, $0<\gamma<1$. Put $\eta=\gamma/(50r^2)$. Both edge count and number of tests are at most $\exp(D^{\eta^2})$. For nonnegative costs with sum at least $D^{1+\gamma}\max c$, the output is $(1\pm D^{-\eta})\sum c/D$. There is **no** minimum degree condition. Theorem 1.3 allows clean $j$-edge tests for $j\le L$, with $\eta=\gamma/(50L^2r^2)$, provided every $i$-edge pin has total extension cost at most the test mass divided by $D^{i+\gamma}$. The factor is then $D^{-j}$. Edge sets are simple in the stated setup.
* **[SOURCE]** Glock–Joos–Kim–Kühn–Lichev, [Conflict-free hypergraph matchings](https://arxiv.org/pdf/2205.05564v1#page=8), v1, 11 May 2022, Theorems 3.1 and 3.3, pp. 8–9. The host degree range is $[(1-D^{-\epsilon})D,D]$, pair codegree at most $D^{1-\epsilon}$. The vertex and test budgets are each $\exp(D^{\epsilon^2/\ell})$ for bounded conflict size $\ell$. Conflict conditions (C1)–(C5) control degrees, extensions and shared neighbourhoods. Test conditions (W1)–(W4) include mass at least $D^{j+\epsilon}$, small links and zero weight on forbidden configurations. Tests approximate the $j$th power of the selected edge fraction with relative error $D^{-\epsilon/900}$. With fixed $\Gamma,\ell$ their other parameter condition $\mu^{-\Gamma\ell}\le D^{\epsilon^2}$ allows a sufficiently slow power decay for the leftover fraction $\mu$. Encoding a full capacity class merely as forbidden pairs can give almost identical conflict neighbourhoods, so encode the capacities as vertices instead.
* **[SOURCE]** Joos–Mubayi–Smith, [Conflict-free hypergraph matchings and coverings](https://arxiv.org/pdf/2407.18144v2#page=6), v2, 24 June 2026, Theorems 4.1–4.2, pp. 6–7. They retain the nearly regular degree range and polynomial codegree gap. At most $\exp(D^{\epsilon^3})$ tests. Semi-trackable tests get an upper bound $D^{\epsilon/4}$, while trackable ones get a two-sided relative bound. A useful option for sparse exceptional events, still with a restricted family.
* **[SOURCE]** Delcourt–Postle, [Finding an almost perfect matching in a hypergraph avoiding forbidden submatchings](https://arxiv.org/pdf/2204.08981v4#page=7), v4, 24 August 2026, Theorem 1.16 and Corollary 1.17, p. 7. The corollary includes bounded **multi**hypergraphs with maximum degree $D$ and pair codegrees at most $D^{1-\beta}$. With empty forbidden system the matching size is at least $(1-D^{-\alpha})|E|/D$. The theorem's bipartite one-side perfect variant needs the specified degree surplus and configuration bounds. Neither conclusion controls all signed tests on one output.
* **[SOURCE]** Gould–Kelly, [Advancing the Rödl Nibble](https://arxiv.org/pdf/2511.11375v1#page=4), v1, 14 November 2025, Theorem 1.4 and §1.3, pp. 4–6. Better leftovers from a codegree sequence for nearly regular hypergraphs. Their weights are on vertices, with both support and per-vertex test participation bounded by $D^{\log D}$. Two matchings covering exactly the same vertices can disagree completely on an edge test.
* **[SOURCE]** Keevash, [The existence of designs II](https://arxiv.org/pdf/1802.05900v1#page=7), v1, 16 February 2018, Theorem 1.12, p. 7. For sufficiently large $n$ and $\binom ri\mid\binom{n-i}{r-i}$ for $0\le i<r$, a fixed rainbow pattern on the $r$-subsets of a $q$-set can be decomposed across the complete host carrying one copy of each colour per $r$-edge. The simultaneous role constraints are relevant. Our host is prescribed by the actual matchings and can have holes and irregular loads. This complete-host instance does not supply the desired packing.

### 2.1. Which conversions really work?

**[DEDUCTION]** Suppose the total fractional mass is $\Theta(N)$. Convert a signed test $a$ into the nonnegative tests $1$ and $2+a$, then subtract twice the former. Their sums against $w$ are $\Theta(N)$, with second moments $O(N)$. For a simple host with common weight $1/D$ and $N\gg D^\gamma$ this meets the Ehard–Glock–Joos mass requirement and yields $O(D^{-\eta}N)$ error. If the total mass is $o(N)$, the empty matching already meets the additive target. For parallel instances one can merge equal supports and average their test values **with their relative weights**. After selecting supports, choose one realization independently per support in these proportions. Hoeffding concentration at fixed tolerance $\delta N$ gives failure $\exp(-\Omega_\delta(N))$ and restores the original tests even for the intended catalogue.

For integerization into a multihypergraph with multiplicities $\lfloor Dw_e\rfloor$, the error against any bounded linear test is at most $|\operatorname{supp}w|/D$ in scaled mass. If this is $o(N)$ and $\xi\le D^{-\beta}$, Delcourt–Postle gives the desired **size** lower bound. Ehard–Glock–Joos does not state this multigraph reduction. Even granting such a version, the exponent problem remains. In the orbit host, $r=k^2$, there are $O(n^{k+1})$ candidates and $\xi=O(1/n)$. Taking $D=n^k$, $\gamma=1/(2k)$ makes the floor loss $O(n)$ and meets the codegree inequality for large $n$. Yet the logarithm of the permitted family in Theorem 1.2 is just
$$
 D^{\eta^2}=n^{1/(10000k^9)} .
$$
A family with logarithm $n$ already escapes this guarantee. Inflating $D$ is constrained by $D^\gamma\lesssim1/\xi$ on examples with a saturated pair load and negligible rounding error on that pair. For $\xi=1/\log N$ this can be only polylogarithmic in $N$ for fixed $\gamma$. No direct external replacement for the full catalogue was found.

## 3. A weaker sufficient hypothesis for vanishing loss

**[DEDUCTION conditional on the local catalogue and integral lemmas]** In [group shifts §§1–3](../../crossing-groups.md) each candidate has $k$ arm vertices and $k$ vertices in each of the separate source and target classes for each of the $(k-1)/2$ positive directions. This gives $k^2$ vertices. Odd order orients each pair once. One matching makes every shift simultaneously Latin. Arms at each label are disjoint, and the board vertex for a given direction forbids repeated cells in that shift. Capacities for different directions must remain separate. The action on a chosen orbit is $T_{g,s}=M_sR_s(g)$, giving $T_{a,s}T_{b,s}^{-1}T_{c,s}=T_{ab^{-1}c,s}$. Thus the original matching on retained arms is still present. Fixed-loss pricing allows bounded palettes. The following vanishing-loss variant, as in [uniform §§1–5](../../crossing-uniform.md), assumes no such palette.

Write $D_s$ for the rows incident to label $s$, $d_s=|D_s|$, $F$ for the occupied board and $I_s(x,y)=1_{\{x\in D_s,\ y\in M_sD_s\}}$. Drop labels costing $o(n^2)$ arms. For all remaining labels suppose $d_s\ge cn$, and the $D_s\times D_s$ matrix $F(x,M_su)$ has cut discrepancy $o(1)$ **on its own square** from some $\rho_s\in[c,1]$, uniformly in those labels, for fixed $c>0$. Define on allowed endpoints, zero elsewhere,
$$
 p_s(x,y)=\frac{I_s(x,y)F(x,y)}{\rho_s d_s},\qquad
 q_s(x,y)=\frac{I_s(x,y)F(M_s^{-1}y,M_sx)}{\rho_s d_s}.
$$
Require only the overload estimate
$$
 \sum_{x,y}\left[\left(\sum_s p_s(x,y)-1\right)_+
       +\left(\sum_s q_s(x,y)-1\right)_+\right]=o(n^2).            \tag{1}
$$
Under these assumptions the same simultaneous packing covers $|E|-o(n^2)$ arms and has bounded comparison densities $np_s,nq_s$ for the respective orientations. If $Q^\circ=o(n^3)$ all negative outputs may be placed in holes.

Indeed let $a=\binom k2$. For label $s$ give each ordered tournament embedding weight $(k\rho_s^a d_s^{k-1})^{-1}$. The one- and two-pin calculations of uniform §2 apply with $d_s,\rho_s$ in place of the global parameters. To see the required averaged control, delete the arc between two pins if both are fixed, then compute the second moment by gluing two copies only on the pins. Every required unordered vertex pair occurs at most once. Telescoping against the cut bound gives the squared mean prediction plus $o(1)$ on the normalized scale. Summed absolute arm-load error is $o(n^2)$, and each directed source or target load per triple agrees with $p_s$ or $q_s$ up to $o(n^2)$ total absolute error. Diagonal pins cost $O(n)$ in total. Equation (1) lets us trim the excess with $o(n^2)$ mass loss. Removing a bad reverse arc costs at most $O_{k,c}(Q^\circ/n)$ by two pins. The weight cap $O_{k,c}(n^{1-k})$ gives pair loads $O_{k,c}(1/n)$ by [group shifts §5](../../crossing-groups.md). Round all the prescribed tests at once. The rotations have corresponding bounded densities by relabelling endpoints, so the [integral estimates](../../crossing-integrals.md) apply. This statement does not assert comparison with a global constant.

The original global assumptions imply this criterion by discarding exceptional labels and using $d_s/n=\delta+o(1)$ there and the cross-degree condition of uniform (1). Strict enlargement occurs on two disjoint full Latin squares of equal size in disjoint halves of all three parts. Here $\rho_s=1$, $d_s=n/2$, and the two summed loads are exactly one on the diagonal blocks and zero off them. Every global pair shadow has a fixed cut discrepancy. This example has many witnesses. It only distinguishes hypotheses. Conversely, [variance §3](../../crossing-variance.md) excludes automatic vanishing loss with hereditary (H) on arbitrary hosts. The integer triangle $x+y=s<n$ preserves a small additive residual under small changes to its three shadows. This obstruction also has witnesses.

## 4. Preserving joint choices over the same original cell

**[DEDUCTION]** A bounded-degree list of tests linking the arm copy of each actual occupied cell to its source copies has natural scale $n^2$. Replacing the list by independent uniformly sampled cells changes that scale. The [earlier orbit argument](../../../arithmetic-tensor-geometry/tensor-curve-1157.md) controls pairs of whole orbits at one label on the $n^3$ scale. The following variant of the nibble keeps a different statistic, even when the two orbit labels differ.

### 4.1. Statement

In the catalogue setting fix $j,L$ independent of $N$. A test has nonnegative masses $\lambda(\mathbf v)$ on ordered tuples of $j$ **distinct capacity vertices**, with
$$
 \sum_{\mathbf v:v_i=v}\lambda(\mathbf v)\le L
 \qquad(1\le i\le j,\ v\in V).
$$
Allow an arbitrary signed function $a(\mathbf v,\mathbf e)$ of modulus at most one on tuples of edge instances $e_i\ni v_i$. Set
$$
 P(z)=\sum_{\mathbf v}\lambda(\mathbf v)
       \sum_{\substack{e_i\ni v_i\\e_i\text{ pairwise disjoint}}}
       a(\mathbf v,\mathbf e)\prod_{i=1}^j z_{e_i}.
$$
For any prescribed $\exp(o(N))$ such tests, **one matching** satisfies
$$
 \sup_P|P(1_{\mathcal M})-P(w)|=o(N).                             \tag{2}
$$
Boundedly many choices of $j$ and the original catalogue fit simultaneously. One may omit disjointness in both sums at this error. For the input, incident fractional choices at distinct anchors $u,v$ collide with mass at most $(r+1)\xi$. The first edge contains $v$ with mass at most $\xi$, and otherwise the second edge uses one of its $r$ vertices together with $v$. For the output, two selected incident edges can intersect only by being equal. Include the extra linear test charging a selected edge the mass of anchor tuples with two anchors in that edge. Its coefficient is bounded by $O_{j,r}(L)$ and its predicted sum is $O_{j,r,L}(N\xi)$. A bounded linear test is itself the case $j=1$ by splitting an edge equally over its vertices. This justifies the unfiltered version, including repeated use of the same selected orbit.

### 4.2. Proof of (2)

Use the proposal and removal coins in [catalogue §§2–4](../../crossing-catalogue.md). The state $z$ is the indicator of the matching already accepted **plus** the fractional weights on surviving vertices, with disjoint supports in vertices. For a fixed round let $u_e$ denote the current residual weights, $\alpha$ the proposal rate, $q=1-\alpha$, and $\xi_t$ the current upper bound on pair loads. Before trimming, a residual edge has new weight
$$
 z'_e=1_{\{\text{isolated proposal }e\}}
           + q^{1-r}u_e\,1_{\{\text{all vertices of }e\text{ survive}\}}.
$$
Previously accepted edges stay fixed. For $h\le j$ disjoint residual edges with positive weight, expand the expected product.

1. With only survival terms, the joint survival formula on at most $jr$ vertices gives $q^h(1+O_{j,r}(\xi_t))\prod u_e$. Indeed the correction factors come from proposals meeting the union twice, of total weight at most $\binom{jr}2\xi_t$.
2. With one specified isolated proposal, the contribution is $\alpha(1+O_{j,r}(\alpha))\prod u_e$. Conditional on this proposal, all other incident proposals at the $hr$ involved vertices have summed probabilities at most $hr\alpha$. Extra removal coins have probabilities at most $\alpha$ each, since proposal survival alone has probability at least $q$. Disjointness prevents the specified proposal itself killing a requested survivor.
3. Two or more specified proposals cost $O_{j,r}(\alpha^2)\prod u_e$ in total by independence and the bounded rescaling.

Since $q^h+h\alpha=1+O_j(\alpha^2)$, summing absolute drift costs $O_{j,r,L}((\alpha^2+\xi_t)N)$ per test, using vertex loads at most one and total anchor mass $O(N)$. This calculation is conditional on the past, so the same bounds apply with the previously accepted factors present.

For concentration, before trimming all vertex loads are bounded by $1+q^{1-r}$. A single proposal toggle changes isolated status for at most $r$ other edges, because those isolated before insertion or after deletion are disjoint. The total fractional weight changed by lost or restored survival is at most $rq^{1-r}$. A vertex coin toggle has a smaller bound. Thus the change in the edge vector has bounded $\ell^1$ norm. On nonnegative vectors with vertex loads at most $C$, telescoping gives
$$
 |P(z)-P(y)|\le jLr C^{j-1}\|z-y\|_1 .
$$
Each changed edge can occupy a given slot at one of at most $r$ anchors. All other slots are bounded by the load condition. The Bernoulli concentration in catalogue §2 now gives $\exp(-c_\eta N)$ tails at fixed additive tolerance $\eta N$, enough for all tests. The one trimming cost is $o_{\mathbb P}(N)$ in $\ell^1$ by the load variance estimate in catalogue §3, hence also for the full list.

For $T$ fixed rounds $\xi_t\le q^{(1-r)T}\xi=o(1)$ and the residual mass is $q^T\sum w_e+o_{\mathbb P}(N)$ by the linear estimate in catalogue §4. Discarding it at the end costs $O(q^T N)+o_{\mathbb P}(N)$. The total error divided by $N$ is $O(T\alpha^2+q^T)+o_{\mathbb P}(1)$. Choose $T=\lceil\alpha^{-1}\log(1/\alpha)\rceil$ for fixed small $\alpha$, pass to large $N$, then diagonalize. No prescribed decay of $\xi$ is required.

### 4.3. Test to carry into the BES session

For each occupied cell $c=(x,y)$ take the arm vertex corresponding to its unique original triple and the positive source vertex $c$ in each of a fixed list of **different** directions. Give the resulting tuple mass one. Each capacity vertex is used once per slot. The score can inspect the complete chosen orbit at each copy of $c$, the original label, the incoming labels, their matched arms, and deterministic data of the original table. Under vanishing coverage loss all these readings exist except on $o(n^2)$ cells because each positive output is inside $E$ and has the retained size. Formula (2) predicts their aggregate from independent fractional incident choices **conditional on the individual cell**, even for nonlinear scores of the several orbits. At fixed loss the formula includes only tuples with every requested incidence present. One can also form the disjoint union of separate orientation packings and anchor at the same actual triple in all three views, without imposing any false common board capacity across views.

This gives a concrete test against a proposed model of the original arms. For example prescribe an indicator that the incoming labels fall in a given pair of sets and that their two partner rows have an occupied incidence in a fixed original shadow. Its prediction sums over the two incident orbit distributions at the same cell. The result need not factor after averaging over cells. A test chosen adaptively from all subsets of the $n^2$ cells, or one designed to detect a single exceptional witness, is outside the error guarantee. The identity table is still singular. No zero-witness conclusion follows from this rounding alone.

**Priority.** Keep the local linear catalogue for its full family size. Test the same-cell formula before attempting a relative counting theorem for singular matched arms. For coverage in a nonuniform host check the two summed overloads in (1). Neither the external design guarantees nor the orbit estimates provide these overloads from freeness.

**End of track check.** Ramsey 1208 and BES §12.836 were still the latest numbered entries. The source checks and deductions above do not change either local log.
