# Both centre signs from one adjacent spectral tail

[PROOF, provisional hand proof for independent audit] Under the quadratic count hypothesis in the half regime, **one adjacent sign** satisfying square-root uniform integrability on a single positive strip suffices for both centre signs at the given output. The corresponding input sign case is [local centres §10](local-centres.md), with different hypotheses. No strict half-density gap is claimed here.

The new step uses the anchor of the parallel [partner rectangles](ramsey/partner-rectangles.md) **on a singular residual**, while continuing to test the original signs. At a fixed ratio between rank and multiplicity, a bounded density comparison with independent endpoints suffices. The resulting lower bound on leading energy is incompatible with the orthogonality in [shared masks](shared-masks.md). The proof below needs no numerical optimization, power gain in the multiplicity, quantitative noisy channel or computer search.

## 1. Statement and inputs

Let $E\subset X\times Y\times Z$ be a partial Latin square on three parts of size $n$, $|E|=(1/2+o(1))n^2$, and $N=O(n^2)$ unordered four-edge sets spanning at most seven points. Use the shadows $F,G,H$ and signs $f,g,h$ on $XY,XZ,YZ$, and the matching $P_b:A_b\to B_b$ with inverse $T_b$ at label $b\in Y$. With $K_\sigma$ as in [centre split §1](centre-split.md), the assertion is
$$
 \boxed{\quad\liminf_n\min(K_+,K_-)>0.\quad}                      \tag{1}
$$
Explicitly the statistic is $n^{-4}$ times the sum over $p,t$ with $g(p,t)=\sigma$ and ordered $b,s$ with $p\in A_b\cap A_s,\ t\in B_b\cap B_s$ of
$G(T_b t,P_s p)G(T_s t,P_b p)$.

We assume for $A=f$ **or** $A=h$ that on one strip consisting of a positive fraction of its rows or of its columns (zero elsewhere), the restricted matrix $A_0$ satisfies
$$
   \lim_{L\to\infty}\limsup_n n^{-2}
             \sum_{\sigma_i(A_0)>L\sqrt n}\sigma_i(A_0)^2=0 .
$$
By [strip supply §5](strip-supply.md) and exchange of inputs, use the full $f$ in this hypothesis. The other two signs need no tail assumption. The half-regime cut, degree and angle inputs are those of [half cap §7](half-cap.md), with the cap and equality comparison credited to Wu–Peng there.

We recall three earlier inputs in the form needed. The last two apply along a subsequence with a fixed $K_\sigma=o(1)$.

* For any random data including $b$, let $x$ be a sampled row of $g$ or a sampled column. Suppose $(b,x)$ has atoms $O(n^{-2})$ and the law of $x$ given the data has maximum atom $o(1)$ uniformly. On the probability space $A_b$, the mean of the corresponding vectors $g(x,P_b\,\cdot)$ or $g(\cdot,x)$ then has squared norm at most
  $$
                            15/32+o(1)
  $$
  in probability over the data, on typical labels of size $n/2+o(n)$. This is [partner rectangles §§2–3](ramsey/partner-rectangles.md), applied also on any positive-probability subset of the data. The stronger [noisy anchors §2](noisy-anchors.md) is unnecessary. The same marginal and atom hypotheses allow any fixed finite sequence of refinements with conditional mass bounded below.
* Write a triangle with missing outer pairs as
  $$
        (a,s,t),(r,b,t),(r,s,c),\qquad \omega=(a,b,c),
        \qquad F(a,b)=G(a,c)=H(b,c)=0 .
  $$
  Write $m$ for full multiplicity. There are $\Omega(n^3)$ favourable occurrences with $d_{bs}\ge-\eta_n$ for sufficiently slowly vanishing $\eta_n>0$, where
  $$
      d_{bs}=\frac2n\sum_{p\in A_b}f(p,s)h(s,P_b p),\qquad
      Q_\omega=\frac2n\sum_{p\in A_b}g(p,c)g(a,P_b p).
  $$
  On these occurrences $m\to\infty$ in probability by [fibre descent §5 (14)](fibre-descent.md) and the label-pair count there or [column masks §8](column-masks.md). The upper tail $m/n\to0$ in probability on all triangles follows from [octahedron diamonds §§1–4](ramsey/octahedron-diamonds.md) and [prism overlap (2)](prism-overlap.md).
* On the favourable occurrences, outside negligible mass, $Q_\omega\ge(1+d_{bs})/2-o(1)$. On their discrepancy rows
  $$
       B_\omega^-=\{p\in A_b:g(p,c)g(a,P_b p)=-1\}
  $$
  one has $f(p,s)=-h(s,P_b p)=-\sigma g(p,t)$ except for $o(n^4)$ tests globally. These are [one flat side §§4–5](one-flat-side.md). The discrepancy condition on $00$ uses the opposite switch over the **entire** triangle law before any selection. All later selections in this proof only discard records from these conclusions.

Let $B_g(k)=\sum_{i\le k}\sigma_i(g/n)^2$. Use $L=15/32$ exactly in what follows. A family of positive mass means $\Omega(n^3)$ occurrences on the sequence under consideration.

## 2. Independent endpoint comparison

With data $D$ including $b$, take conditionally **independent** endpoints $i\in X,j\in Z$ with both pair marginals $(b,i),(b,j)$ and conditional atom bounds as in the first input. We claim in probability
$$
     \left|\left\langle g(i,P_b\,\cdot),g(\cdot,j)
                     \right\rangle_{A_b}\right|\le L+o(1),        \tag{2}
$$
using probability norm on $A_b$. Work on typical labels throughout. The data need not be independent of the endpoints.

For fixed $\eta>0$ refine only the $i$ law, partitioning into leaves of conditional mass bounded below by a constant depending on $\eta$. Except for mass at most $\eta$ the leaf covariance operators have norm at most $\eta$, in the probability space on $A_b$. Indeed split at the mean of any unit projection of variance above $\eta$. Both sides have mass at least $\eta/8$ and the mean of squared centroid norms increases by at least $\eta^2/4$ on the splitting distribution, since the centred projection has magnitude at most two. The total is at most one, so $\lceil4/\eta^3\rceil$ rounds suffice. The partner-rectangles input bounds the squared norms of the two centroids by $L+o(1)$ in probability at the refined data. For fixed $j$, the conditional variance in $i$ of the inner product on a finished leaf is at most $\eta$. To replace the $j$ vector by its centroid one can refine its law the same way, independently given $D$. Both original marginals are preserved, and all conditional atoms remain $o(1)$ at fixed $\eta$. Centring one factor and then the other costs mean squared error at most $4\eta$ on finished leaf pairs. Cauchy on the two means and then $\eta\downarrow0$ give (2).

## 3. An anchor tested with a different matrix

Let $\mathcal T$ be any family of distinct triangles with its **own** multiplicity $m_0\le C k$ and $k=o(n)$. Suppose throughout the family
$$
                              Q_\omega\ge q>L
$$
for fixed $q$. This lemma uses no vanishing centre statistic. For an $X$ by $Z$ matrix $R$ with each full row of normalized norm at most one, put
$$
          Q_R(a,b,c)=\frac2n\sum_{p\in A_b}R(a,P_b p)g(p,c).
$$
Suppose that, for each fixed $\gamma,\xi>0$, one may delete at most $\xi n$ rows so every unit-ball test on $Z$ has at most $O_{\gamma,\xi}(n/k)$ remaining rows of $R$ with full inner product at least $\gamma$ in absolute value. Then
$$
                 n^{-3}\sum_{\tau\in\mathcal T}|Q_R(\omega_\tau)|
                                                               =o(1).       \tag{3}
$$

Otherwise take a positive mass where $\lambda Q_R\ge\epsilon$ for a fixed sign $\lambda$ and $\epsilon>0$. At each $b$ weight the graph on $a,c$ by the numbers of these occurrences. Weighted degrees are at most $n$, by uniqueness given $b,s$ and either endpoint. Delete exceptional $b$ to have $|A_b|/n=1/2+o(1)$ uniformly, and a sufficiently small fixed fraction of rows as in the hypothesis at threshold $\epsilon^2/8$. Each deleted row costs at most $n^2$ occurrences. Iteratively delete any vertex of weighted degree below $\alpha n$ from each graph. Since there are at most $2n^2$ vertices, a sufficiently small fixed $\alpha$ leaves positive mass.

Sample a uniform surviving occurrence with labels $b,c,a$. Given $b,c$ draw $i$ independently from the same weighted row law as $a$. Set $D=(b,a)$ and $j=c$. In the initial law write $\eta_D(j)=\Pr(j\mid D)$. Both $\eta_D(j)$ and $\Pr(i\mid D,j)$ are bounded by $Ck/(\alpha n)$ by the two minimum degrees. Both $(b,i),(b,j)$ are diffuse with atoms $O(n^{-2})$.

Use the unit-ball vectors $r_i=1_{B_b}R(i,\cdot)$ on the full $Z$. Given $b,c$ each has inner product at least $\epsilon/2$ with the common test $\lambda 1_{B_b}g(T_b\,\cdot,c)$. Hence the conditional mean of $\langle r_a,r_i\rangle_Z$ is at least $\epsilon^2/4$ by independence. Retain the event
$$
                     \mathcal E=\{\langle r_a,r_i\rangle_Z
                                                   \ge\epsilon^2/8\}
$$
and only data $D$ with $\Pr(\mathcal E\mid D)\ge c_0$ for a sufficiently small fixed $c_0>0$. This retains a probability bounded below. In this law write $\pi_D(i)$ for the first endpoint marginal given $D$. It has support size at most $C_1 n/k$ by the partner assumption, testing with $r_a$. Also $\pi_D(i)\le Ck/(\alpha c_0n)$ by conditioning. The joint law given $D$ has the pointwise bound
$$
          \Pr(i,j\mid D,\mathcal E)\le
                      \frac{Ck}{\alpha c_0 n}\,\eta_D(j).         \tag{4}
$$
Discard $i$ with $\pi_D(i)<k/(2C_1 n)$ at a cost of at most half the mass for each $D$. On the rest (4) is at most $2CC_1/(\alpha c_0)$ times $\pi_D(i)\eta_D(j)$. Thus under the retained data law followed by **independent** sampling from $\pi_D$ and the **original** $\eta_D$, there is positive probability of an edge $(i,j)$ of the surviving graph at $b$. The joint marginals of $(b,i),(b,j)$ are still diffuse: for $i$ this is the bounded conditioning cost, and for $j$ the new data law has bounded density relative to the old one. The two conditional maxima are $O(k/n)=o(1)$.

Every such edge has the **original** comparison $Q(i,b,j)\ge q$, regardless of the auxiliary matrix $R$. This contradicts (2), since $2|A_b|/n=1+o(1)$. This proves (3). In particular:

1. Take $k=\lceil\sqrt n\rceil$, $R=g$. The partner bound is [diffuse rows §4](diffuse-rows.md). Thus, on any family with $Q\ge q>L$, the portion of its occurrences with $m_0\le C\sqrt n$ is negligible for each fixed $C$. Apply (3) to that portion.
2. Take any $k\to\infty$ with $k=o(n)$ and any fixed integer $J\ge1$. With $l=\lfloor k/J\rfloor$ and $D_l$ the first $l$ terms of $g$ in entry scale, take $R=g-D_l$. Each row has normalized norm at most one by projection on the right, and $\|R/n\|_{\rm op}^2\le 1/(l+1)$. Thus Bessel gives at most $n/((l+1)\gamma^2)$ high partners, with no deletion. This application makes the **residual** comparison negligible even at $m_0=O(k)$, for every fixed $J$.

The conditional law in (4) need not have the same second marginal as the independent experiment. Using the old second marginal is what permits the bounded density comparison.

## 4. A common rank below the median

Suppose (1) fails. Pass to a subsequence with a fixed vanishing sign. Let $\epsilon_0=1/1000$. By §1 and pigeonholing into a fixed number of intervals, retain a positive mass $\mathcal T$ of favourable triangles on which
$$
      1/2\le q\le 1,\qquad
      q-\epsilon_0\le Q_\omega\le q+\epsilon_0                     \tag{5}
$$
for a fixed $q$. We may arrange that full multiplicity is uniformly $o(n)$ by the upper tail of §1. Denote by $m_0$ the multiplicity **in $\mathcal T$ itself**. As $q-\epsilon_0>L$, §3 applied to $\mathcal T$ shows that its triangle-weighted median $M$ of $m_0$ satisfies
$$
                              \sqrt n=o(M),\qquad M=o(n).
$$
Use all roots with $m_0\le M$ as the lower family and all roots with $m_0\ge M$ as the upper family, retaining their entire $\mathcal T$ lists. Both families have positive mass. Overlap at the median poses no problem.

On the lower family apply §3, case 2, at $k=M$. For each fixed $J$ the mean absolute residual comparison tends to zero at rank $\lfloor M/J\rfloor$. Choose a sequence of ranks $l=o(M)$ tending to infinity so that both
$$
 \sqrt l\,\sigma_{l+1}(g/n)=o(1),\qquad
                   n^{-3}\sum_{\rm lower}|Q_{g-D_l}|=o(1).        \tag{6}
$$
Indeed use $J=2^j$ with $r\le j<2r$ for $r\to\infty$ sufficiently slowly. All residual errors can be required to tend to zero uniformly on this finite window by a diagonal choice with $4^r=o(M)$. The sum of $l\sigma_{l+1}^2$ over these candidates is bounded by an absolute constant using disjoint dyadic intervals of singular energies. Take a minimizing rank. Pass further so that $B_g(l)\to B$.

We recall two facts about this separation, to make the treatment of possibly unbounded entries of $D_l$ explicit:
$$
 \begin{split}
       \mathbb E_p D_l(p,t)^2 &= B+o_{L^1(t)}(1),\\
       \mathbb E_{p\in A_b}D_l(a,P_b p)^2&= B+o_{L^1(a,b)}(1).
 \end{split}                                                      \tag{7}
$$
Use typical $b$ in the second line. The first is [one product §2 (4)](ramsey/one-product.md) and the second is [pivot transfer §1 (2)](ramsey/pivot-transfer.md), which do not need a multiplicity assumption for (7). For a direct check, write $D=D_l$. At each $y$ compare $D_y(i,j)=D(i,P_y j)$ on $A_y^2$ with its negative transpose. The sum has rank at most $2l$. Pair it with the analogous sum for $g$ and subtract the two residual terms. After division by its normalized Frobenius norm when nonzero, its norm is bounded by the norm of the sum for $g$ plus $2\sqrt{2l}\,\sigma_{l+1}(g/n)$. Here the normalized norm uses denominator $n$ on each axis. Thus it tends to zero in mean by the angle flip. The entrywise product $J=gD$ is invariant under the transposition on the matching up to vanishing mean absolute error by Cauchy, and has normalized norm at most one.

Test this invariance by a row mark $\phi$ of magnitude at most one. At $(p,t)$ the original averaged weight is $\phi(p)\mathbb E_y F(p,y)H(y,t)=\phi(p)/4+o_{L^2}(1)$. The transposed weight is $\mathbb E_y F(p,y)H(y,t)\phi(T_y t)=\mathbb E\phi/4+o_{L^2}(1)$. To see this replace $F$ by $1/2$ at fixed $t$ by cut, then reindex $y$ by the rows matched to $t$ and use the cut bound on $G$. Both errors are uniform in the mark. Since the row means of $J$ equal the squared row norms of $D$, they equal $B+o_{L^1}(1)$. Interchange the axes for the first line of (7). To restrict a row to $B_b$, replace $D^2$ by $Dg$ on this set in mean absolute error over $a,b$. At each $b$ use row signs for the errors and the column restriction on $D$ as a rank-$l$ test against $g-D$, costing at most $\sqrt l\,\sigma_{l+1}(g/n)$ in full denominators. Now replace $H(b,\cdot)$ by $1/2$ against each row of $Dg$ by the vanishing normalized operator norm of $h$. Each such row has norm at most one. Dividing by $|A_b|/n$ at typical $b$ proves the second line.

## 5. Lower energy from the smaller lists

In the lower family remove pairs $a,b$ with fewer than $\alpha n$ occurrences there. This costs at most $\alpha n^3$, leaving positive mass for sufficiently small fixed $\alpha$. Sample uniformly from the remaining occurrences. Given $a,b$, the law of $c$ has atoms at most $M/(\alpha n)=o(1)$ and the marginal $(b,c)$ has atoms $O(n^{-2})$ since $s$ determines the triangle there. Thus for
$$
                      v_{ab}(p)=\mathbb E[g(p,c)\mid a,b]
$$
one has $\|v_{ab}\|_{A_b}^2\le L+o(1)$ in probability by §1. The marginal of $a,b$ is diffuse too. By (5)–(7), after averaging the residual error over the conditional law of $c$,
$$
 q-\epsilon_0\le \frac{2|A_b|}n
          \langle D_l(a,P_b\,\cdot),v_{ab}\rangle_{A_b}+o(1)
                                \le\sqrt{B L}+o(1)
$$
in probability. In particular
$$
                         B\ge (q-\epsilon_0)^2/L .                \tag{8}
$$
This uses only one truncated factor. Truncating both and then applying Cauchy to the two individual factors without averaging the endpoint would lose the essential factor $L$.

## 6. Upper energy from the larger lists

We include the argument needed from [shared masks §§2–4](shared-masks.md). Draw a uniform occurrence from the upper family. Given the root, sample independently with replacement twice from its $m_0\ge M$ representations, with labels $s,j$ and $t_s=P_s a,t_j=P_j a$. All three occurrences have the same marginal law. On the probability space $A_b$ define
$$
  v(p)=-\mathbb E_s f(p,s)h(s,P_b p),\qquad
  u(p)=-\sigma\mathbb E_s f(p,s)g(p,t_s).
$$
Extend $u$ by the same formula to the full $X$. Set $d=\mathbb E_s d_{bs}\ge-o(1)$ and $\beta=|B_\omega^-|/|A_b|=(1-Q_\omega)/2+o(1)$. The following hold in probability at the root:
$$
 \begin{gathered}
   \int v=-d+o(1),\qquad \int u=o(1),\qquad \int uv=o(1),\qquad
                         \int_{B_\omega^-}(2-u-v)=o(1),\\
   \int u^2=\mathbb E_{p\in X}u(p)^2+o(1)\le1-B+o(1).
 \end{gathered}                                                    \tag{9}
$$
The integrals on the left use $\mu_b$, the uniform probability measure on $A_b$.

For the means of $u$ and $uv$ in (9), test $g(\cdot,t_s)$ against any bounded vector fixed by $b,s,j$, using a factor $1_{A_b}$ and full denominators. Each $(b,s,j,t_s)$ has atom $O(1/(n^3 M))$ by uniqueness of the first triangle given $b,s,t_s$. For any fixed tolerance, after an arbitrarily small fixed deletion fraction of symbols, at most $O(\sqrt n)$ symbols per $b,s,j$ have a large correlation by [diffuse rows §6](diffuse-rows.md). Since $\sqrt n=o(M)$ and the symbol marginal is diffuse, the mean absolute test is negligible. Take the other factors in each moment as the test. The assertion on $B_\omega^-$ follows directly from §1 and nonnegativity of the integrand.

For the change of domain in the last line expand $u^2$ with $s,j$. The test of $f(\cdot,b)$ is the product of $f(\cdot,s)f(\cdot,j)$ and $g(\cdot,P_s a)g(\cdot,P_j a)$, fixed by $a,s,j$. The atom of $a,s,j,b$ is again $O(1/(n^3 M))$. For each test there are only $O(1)$ high columns outside an arbitrarily small fixed deletion of $b$ by truncation of $f$ and Bessel. This makes the domain correction negligible.

Finally in the pairing of $u$ with its defining sum on all $X$ the portion using $D_l(\cdot,t_s)$ is negligible. Indeed the vectors at this root lie in a space of dimension at most $l$ and their norms are at most one. The sum over all labels of the squared projections of $u f_{\rm low}(\cdot,s)$ to that space is at most $C^2 l$ for truncation of $f$ at $C\sqrt n$. The mean absolute pairing costs at most $C\sqrt{l/M}=o(1)$. The discarded $f$ part costs at most its normalized Frobenius norm times a marginal constant by the diffuse label law. Send $C$ to infinity. By (7) the residual columns $g-D_l$ have squared norms $1-B+o(1)$ in mean absolute error over $t_s$ by orthogonal projection. Cauchy bounds the full squared norm of $u$ by its norm times $\sqrt{1-B+o(1)}$ plus $o(1)$ in probability. This proves (9).

If $q+\epsilon_0\ge1$, (8) already contradicts $B\le1$. Otherwise take typical roots with converging bounded parameters in (9). In the limit $\beta\ge(1-q-\epsilon_0)/2>0$. The three functions $1,v+d,u$ are orthogonal in the limiting Gram matrix. Their inner products with the discrepancy indicator are $\beta,\beta(1+d),\beta$ respectively. Their squared norms are at most $1,1,1-B$, and $d\ge0$. The nonzero inner products force positive squared norms. Bessel gives
$$
               \beta\left(2+\frac1{1-B}\right)\le1,\qquad
               B\le \frac32-\frac1{2(q+\epsilon_0)} .             \tag{10}
$$
But $(q-\epsilon_0)^2/L-3/2+1/(2(q+\epsilon_0))$ is strictly positive on $[1/2,1]$. At $1/2$ it exceeds $1/40$ and its derivative is positive since $2(1/2-\epsilon_0)/L>2$. This contradicts (8) and proves (1).

## 7. Scope and provenance

The parallel session independently identified the residual anchor and final energy comparison while this note was being written, and communicated an information-based version of the argument. Its written [alternative proof](ramsey/flat-centres.md) uses a fixed-dimensional partition at the anchor and a two-vector Gram estimate. I checked the projection step in §3 there and the two-vector version of the final bound. Its [partner rectangles](ramsey/partner-rectangles.md), [flipped activation](ramsey/flipped-activation.md) and [octahedron diamonds](ramsey/octahedron-diamonds.md) are important inputs here. This version replaces the entropy comparison at bounded ratios by a product-measure argument. The precise conclusion is positive reversal mass at each of the two centre signs in the indicated orientation. This does not imply a strict half gap or the arbitrary-density BES conjecture.


## 8. Corollary and checks

If **any one** of $f,g,h$ satisfies the strip hypothesis above, all six statistics, two signs in each of three orientations, have positive lower limits. Indeed take that sign as an adjacent one for two choices of output, and use [local centres §1](local-centres.md) for the remaining choice. In particular this follows from signed cut $O(n^{-1/2})$ on any such strip by the trimming estimate of [short extensions §7](short-extensions.md).

[DATA] [check_codex_adjacent_centres.py](code/check_codex_adjacent_centres.py) checks (4), its marginal comparison and the independent edge lower bound exactly on 254 nonempty weighted systems, 1,150 retained anchor laws and 59,378 ordered posterior pairs. It also checks the rational gap $1143146/39140625$ and 1,500 numerical residual partner inequalities. These computations do not check the limiting lemmas.

