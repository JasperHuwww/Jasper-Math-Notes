# Endpoint concentration for resampling and real paths

[PROOF, provisional hand proof] We work in a half-density partial Latin square $E$ on $X,Y,Z$ of order $n$, with $N=o(n^3)$ as in [pair centres §1](pair-centres.md). In particular all three shadows $F,G,H$ are cut-close to $1/2$. We use $g=2G-1$, $P_b:A_b\to B_b$ for the matching at $b\in Y$ and $T_b=P_b^{-1}$. Averages use the original full denominator. Failed evaluations contribute zero mass. Unlike [anchor walk](anchor-walk.md) this test makes no assumption on $N/n^2$ or on the rates of decay of the three fourth moments.

## 1. A criterion for singular endpoint laws

Let $\omega$ be an arbitrary random parameter and let $\phi_\omega$ be a partial injection on $Z$. Use a uniform independent initial symbol $c$ and an independent uniform test row $p$. Keep any subset of the positions $(\omega,c)$ in the domain, or thin them with weights in $[0,1]$. Denote this weight by $w(\omega,c)$, zero off the domain. Suppose a mask $A(\omega,p)$ satisfies the following two conditions.

1. For some fixed $\epsilon>0$, all but $o(1)$ of the weighted positions have $\mathbb E_p A(\omega,p)\ge\epsilon$.
2. On these tests we have $g(p,\phi_\omega c)=\chi(\omega,c)g(p,c)$ except for $o(1)$ mass in the full product, with weight $wA$. The prescribed sign $\chi$ is arbitrary.

Write
$$
     B(c,d)=\mathbb E_\omega w(\omega,c)1_{\{\phi_\omega c=d\}}.
$$
This is substochastic in both directions. For every fixed $L$,
$$
       \boxed{\quad \frac1n\sum_{c,d}B(c,d)1_{\{B(c,d)\le L/n\}}
                                      =o(1).\quad}               \tag{1}
$$
In particular all but $o(1)$ of the mass in units of $n$ is carried on **some** $o(n^2)$ pairs. The latter follows by increasing $L$ sufficiently slowly and counting the heavier pairs. Conversely such concentration implies (1). This describes mass, not necessarily the size of the full support. The same proof works with any target sign depending only on $c,p$ in place of $g(p,c)$.

**Proof.** Retain just the indicated light pairs. Use the independent inputs $c,\omega$ with output $d=\phi_\omega c$ and subprobability weight $w$ after the restriction. Given $c$ the output mass at each $d$ is at most $L/n$ by construction. Given $\omega$ it is at most $1/n$ by injectivity. Split positions by $\chi$ and split the test by the sign $g(p,c)$. The two masks depend on $\omega,p$ and $c,p$ respectively. On any contrary positive mass the first condition gives a positive tested part in one of these four cases. Both values of the output sign must occur on positive mass by [moving glue §§3–4](moving-glue.md). This contradicts the second condition. The proof also accepts the iterated lower-tail version of condition 1, by first dropping positions of arbitrarily small test mass.

## 2. Arbitrary lists of triangles and every fixed power

Take any list of distinct triangles
$$
            (a,s,t),(r,b,t),(r,s,c),\qquad
                F(a,b)=G(a,c)=H(b,c)=0 .                         \tag{2}
$$
Impose just the following test, up to $o(n^4)$ errors on the list:
$$
              p\in A_b\cap A_s
                  \quad\Longrightarrow\quad
                      g(p,c)=g(a,P_b p).                          \tag{3}
$$
This is the first active test of [reverse words (6)](../reverse-words.md). It holds for every sublist on $bs\in D$ if $\mathbb E 1_D K_3=o(1)$ for the unsigned reversal count, even for an arbitrary graph $D$ by [adaptive triangles §7](../adaptive-triangles.md). No smallness on the unmarked pairs is used. Write $M_{c,(a,b)}$ for the multiplicity at this tip **in the list**, and define an ordinary matrix with ordinary matrix products by
$$
                            B=n^{-3}MM^\top.                     \tag{4}
$$
Then (1) holds with $B$ replaced by $B^h$ for **every fixed** $h\ge1$. More generally, the same statement holds on products of any fixed number of matrices $n^{-3}M_i (M'_i)^\top$ from possibly different lists satisfying (3), in either order. The common tip indices for each resampling are $(a,b)$. The statement for rows follows by transposing the host and requiring the dual active test.

Indeed take one independent uniform triple of labels $b,s,s'$ for each step. For fixed $b,s$ the map $c\mapsto a$ on the first list is the partial injection
$$
                           T_s P_b T_s c .
$$
For fixed $b,s'$ take the inverse map $a\mapsto c'=P_{s'}T_bP_{s'}a$ on the second list. The one-step kernel is precisely (4) or its indicated two-list variant, since once $b,c,s$ are given the triangle is forced. Compositions are partial injections at fixed words. Use the mask
$$
                      A(\omega,p)=\prod_i F(p,b_i)F(p,s_i)F(p,s'_i).
$$
Its mean at the word is $2^{-3h}+o_{L^1}(1)$ over all words by successive cut estimates in the independent label slots. Each step preserves $g(p,\cdot)$ on the mask by (3) at both triangles, outside negligible mass. For the first comparison the current symbol is subuniform given the letters, by prefix injection. For the second, the intermediate $a$ is likewise subuniform, and $(a,b,s')$ determines the second triangle. Thus each comparison costs at most the normalized number of exceptions of (3) on the relevant list. This verifies §1 for every fixed product without multiplying any conditional error by a reciprocal list size.

## 3. Spectral and support consequences

Suppose the single list of (4) has size at least $\delta n^3$. Its total transition mass $\langle{\bf1},B{\bf1}\rangle$ in the probability inner product is at least $\delta^2$, by summing the squares of the list lengths at $(a,b)$. The matrix $B$ is positive semidefinite and doubly substochastic. Therefore
$$
                  n^{-1}\sum_{c,d}B^h(c,d)\ge\delta^{2h}
$$
by Jensen on its eigenvalues seen by the constant vector. From (1), at least $\delta^{2h}-o(1)$ of this mass is above $L/n$ for every fixed $L$. Consequently
$$
      \operatorname{tr}(B^{2h})=\sum_{c,d} B^h(c,d)^2
                       \ge L(\delta^{2h}-o(1)) .
$$
Since $L$ is arbitrary and every eigenvalue is in $[0,1]$, for every fixed real $p>0$ and every fixed integer $r\ge0$,
$$
 \boxed{\quad
       \sum_{j>r}\sigma_j(M/n^{3/2})^p\ \longrightarrow\infty .
       \quad}                                                     \tag{5}
$$
Take $4h\ge p$ and subtract the first $r$ terms. For $p=2$ this recovers divergence of the normalized sum of squared multiplicities. Higher powers impose a stronger spectral requirement. For instance, if $\mathcal M=\operatorname{tr} B$ and $\lambda_j$ are the eigenvalues of $B$ in decreasing order, then
$$
                 \mathcal M\, \lambda_{r+1}^{\,2h-1}
                           \longrightarrow\infty                 \tag{6}
$$
for every fixed $r,h\ge1$. If $\mathcal M=n^{o(1)}$, every fixed-index eigenvalue of $B$ must be at least $n^{-o(1)}$. If $\mathcal M$ grows polynomially, (6) still excludes polynomial decay of any fixed-index eigenvalue, since always $\mathcal M\le n$ and $h$ may be arbitrarily large but fixed. These statements do not give a dimension-free positive lower bound on such eigenvalues.

There is also a transition-count version. The bipartite graph on $Z$ and the holes $(a,b)$ with **integer weights** $M_{c,(a,b)}$ has $(MM^\top)^h(c,d)$ walks of length $2h$ from $c$ to $d$, counting choices of parallel edges. Thus almost every walk, in the full $n^{3h+1}$ denominator, lands at a pair with more than $L n^{3h-1}$ such walks, for each fixed $L$. This need not hold for unweighted paths on the simple support graph.


## 4. Endpoint pairs that cannot carry disagreement

The argument here applies also to heterogeneous products from §2. Write $T$ for such a product of length $h$, $l=3h$ and
$$
      D(c,d)=\Pr_p[g(p,c)\ne g(p,d)],\qquad R=1+N/n^2.
$$
Assume (3). For any set $J\subset Z^2$ we have
$$
       \frac1n\sum_{(c,d)\in J} T(c,d) D(c,d)=o(1)                \tag{7}
$$
in **either** of the following regimes.

* $|J|=O(nr)$ with $B_f(r)=\sum_{j\le\lceil r\rceil}\sigma_j(f/n)^2=o(1)$, $f=2F-1$.
* $|J|=o(n^2/R)$.

These bounds are uniform over sets of the stated sizes, including choices made from $T$ and $g$. They are on the *disagreement* part. In particular we are not excluding a large mass on the diagonal here.

For the first assertion keep only paths landing in $J$. Their disagreement on the product mask is negligible by §2. Replace the factors $F(p,i)$ of the mask one by one by $1/2$. Fix the initial $c$ and all the other letters. As the current letter $i$ varies, the matrix paired against $f(p,i)$ consists of columns
$$
    w_i\, U(p)1_{\{g(p,c)\ne g(p,d_i)\}},
$$
where $0\le w_i,U\le1$ and $w_i$ vanishes unless $d_i$ exists and $(c,d_i)\in J$. The product of remaining masks is common to the columns. The rank is at most $|J(c)|$ and the normalized Frobenius norm is at most one. Orthogonal projection onto the column space bounds the pairing by $\sqrt{B_f(|J(c)|)}$. By concavity of the partial sums with linear interpolation and Jensen, averaging over $c$ costs at most $\sqrt{B_f(\lceil |J|/n\rceil)}$, interpreted as zero for the empty set. This is $o(1)$. The final test has multiplier $2^{-l}$.

For the second assertion use [fresh flip (4)–(5)](../fresh-flip.md) once at each deletion instead. The paths in §2 have indicator weights. Condition on $c,d$ and all letters other than $i$, retaining the paths landing in $J$. The remaining letter is uniform on its fibre. Fibres of size below $L$ account for at most $L|J|/n^2$ before conditioning, since the free initial symbol and the $l$ letters have denominator $n^{l+1}$. Choose $R\ll L$ with $R/L\to0$ and $L|J|/n^2=o(1)$. On any subsequence with retained mass bounded below, the normalized marginal of $i$ is still $O(1/n)$. The disagreement set intersected with the other remaining masks is fixed on each fibre. Thus negligible intersection with $F(\cdot,i)$ forces its full measure to be negligible. If the retained mass tends to zero the claim is immediate. Iterate for the fixed number of letters. This proof also works for arbitrary thinning by first proving the assertion for the unthinned paths.

## 5. A nontrivial range of endpoint frequencies

Use the full list of (2) and set $\alpha=1/32$. Even without (3),
$$
 B{\bf1}=\alpha{\bf1}+o_{L^1}(1),\qquad
 n^{-1}\operatorname{tr} B\le 1/128-2^{-80}+o(1).
$$
Indeed the numbers of choices at either kind of hole $(a,b)$ or $(b,c)$ are $n/4+o_{L^1}(n)$ by [square synchronization §2](../square-synchronization.md) at $S=Y$. The first count can be replaced by $n/4$ in the row sums since each hole contributes at most $n$ occurrences. For the other count use that $c$ has $n/2+o_{L^1}(n)$ missing labels. The trace is exactly the moment bounded in [triangle ledger (1)](triangle-ledger.md). In particular $n^{-1}\sum_{c,d}B^h(c,d)=\alpha^h+o(1)$.

For any $J$ with at most $kn$ ordered pairs,
$$
  \frac1n\sum_{(c,d)\in J} B^h(c,d)
       \le \alpha^h\sqrt{k(1/4-2^{-75})}+o(1)                    \tag{8}
$$
for fixed $h,k$. Zero the rows and columns with row sum above $\alpha+o(1)$, taking a slowly vanishing tolerance so only $o(n)$ rows are removed. Denote the remaining principal compression, padded with zeros, by $C$. The loss in total mass divided by $n$ is $o(1)$ even for fixed powers, by telescoping with doubly substochastic factors. Now $C$ is positive semidefinite of norm at most $\alpha+o(1)$. Cauchy on $J$ gives an upper bound $\sqrt{k\operatorname{tr}(C^{2h})/n}$, and $\operatorname{tr}(C^{2h})\le(\alpha+o(1))^{2h-1}\operatorname{tr} B$. This proves (8), strictly below the total even for four arbitrary predictions per initial symbol. For the diagonal itself the same trace estimate at power $h$ gives the stronger upper fraction $1/4-2^{-75}+o(1)$.

Now assume $K_3^Y=o(1)$ globally. There is a constant $\xi>0$, independent of the fixed $h$, with
$$
        \liminf_n\frac{1}{n\alpha^h}
                  \sum_{c,d}B^h(c,d)D(c,d)\ \ge\ \xi.             \tag{9}
$$
For $h=1$ the left hand expression before taking limits is exactly the sum of the common-hole distances in [one branch (6)](one-branch.md), divided by $\alpha n^3$. At a fixed hole the internal symbol $t$ or the internal label $s$ gives equivalent indices. There are $(1/4+o(1))n^3$ eligible $b,t,t'$, so (6) there gives a positive lower bound. For powers use the compression $C$ above and put $Q=C/(\alpha+\epsilon_n)$ with the clipping tolerance $\epsilon_n$. Its spectrum lies in $[0,1]$. Thus $Q^h\preceq Q$ in semidefinite order. The mass of $Q^h$ divided by $n$ is $1+o(1)$ and the same holds for $Q$. Subtract the pairing with the positive semidefinite kernel $(1-2D(c,d))_{cd}=g^\top g/n$ from each total mass and divide by two. This yields (9).

In particular, in the normalized path measure $B^h(c,d)/(n\alpha^h)$ a positive mass has $D(c,d)\ge\xi/2$ and simultaneously
$$
      n B^h(c,d)\longrightarrow\infty,\qquad
      r B^h(c,d)\longrightarrow0,\qquad
      n B^h(c,d)/R=O(1) .                                        \tag{10}
$$
Here $r$ can be any scale in §4. The first two bounds hold in measure by (1) and (7), applying (7) to the entries at least $\eta/r$ for fixed $\eta>0$. The last bound is tightness on the indicated part, by (7) applied to entries above $L_nR/n$ for any $L_n\to\infty$. One may retain a positive mass with a fixed upper constant and two slowly moving cutoffs for the other bounds. With bounded $R$ this is already impossible, recovering the global conclusion of [fresh flip §1](../fresh-flip.md). With unbounded $R$ the interval need not be empty. It is important that (9) uses the global unsigned hypothesis, while (7) and (1) use only the first test on the chosen lists.


## 6. Finite checks

[DATA] [Integer checks](check_sparse_walks.py) include the multiplicity Gram formula, both trace and row-sum formulas for the squared kernel, and the partial path maps on 194 hosts with 22,667 resampling records and 95,389 active row comparisons. See [real swaps §5](real-swaps.md) for the other checks. These tests concern the finite accounting only.

