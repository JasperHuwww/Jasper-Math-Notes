# Moving a selected prediction to almost every real cell

[PROOF, provisional hand proof] The positive-area selectors of [joint faces](joint-faces.md) can be removed entirely. This uses the matching estimate of [matching selectors §2](matching-selectors.md) at a single slot and the hereditary octahedron count of [neighbour octahedra §1](neighbour-octahedra.md). In particular the fourth label of an actual rectangle is now allowed in the spectral conclusion.

## 1. Statement

Assume the half regime, $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Take $I,J$ of positive lower densities with $\mathbb E_{I\times J}D=1/2+o(1)$. On this rectangle use $q_s(k)=2D(s,k)-1$. Use an arbitrary dense mark $B$ of actual cells $(y,k,z)$ with labels $k\in J$. Write $e=(y,z)$ and $k(e)$ for the label on a marked cell. Use uniform $s\in I$ and the full denominators on the two other axes. Extend by zero off the mark.

Call a bounded array on $(s,y,z)$ approximable on the three pairs if to every fixed $L^1$ accuracy it has a bounded step approximation on the joint partition given by finite partitions of $(s,y),(s,z),(y,z)$ of uniformly bounded complexity. Both partitions and coefficients can depend on the order. The approximation can be clipped, so for bounded arrays this is equivalent to approximation to arbitrary fixed $L^2$ accuracy. It is also equivalent to using bounded sums of bounded products on the three pairs, with all bounds allowed to depend on the accuracy. For the latter implication quantize each factor, then clip the resulting step function. This class is closed under finite sums, products and continuous bounded transformations on bounded intervals.

We claim that
$$
                       F(s,y,z)=B(y,z)q_s(k(y,z))                  \tag{1}
$$
is approximable on the three pairs. This holds in both orientations. In particular every bounded model $S$ with $\mathcal D(F-S)=o(1)$ as in [label product bands (3)](label-product-bands.md) and itself approximable on the three pairs satisfies $\|F-S\|_2=o(1)$. Indeed approximate $F-S$ at fixed accuracy and test against that approximation. An equivalent formulation for signs is prediction by a Boolean function of the three bounded alphabets with arbitrarily small error in the original measure.

Work on the extraction of joint faces with **only** $R=R_X$ and its compact cut model $W=W_X$. Here $W$ stays positive in probability on $I\times B$. The selected array $RF$ is approximable on the three pairs by [matching selectors §3](matching-selectors.md). It suffices to obtain (1) on an extraction of every subsequence. If the required complexities at some fixed accuracy were unbounded we could first take a subsequence on which they tend to infinity.

## 2. A uniform test on one label matching

For every sequence of weights $0\le C(e)\le B(e)$,
$$
  \mathbb E_{s,k}\left|
      n^{-1}\sum_{y:(y,k,P_k y)\in B} C(y,P_k y)
                           (R-W)(s,y,P_k y)\right|=o(1).           \tag{2}
$$
The error is uniform over the weights, including weights chosen after the selector. To see the absolute value, approximate $R-W$ in $L^1$ by a fixed sum $a_j(s,y)b_j(y,z)$ using the selector and compact model properties. Replace $a_j$ by a step approximation in signed cut norm. At each $k$ the weight and $b_j$ combine to a bounded test on $y$, so the replacement costs at most the cut error in the absolute mean over $s$. Thus the inner sum with its factor $1/n$ is approximable in $L^1$ by step functions on $s,k$ after quantizing the remaining coefficients in $k$. The sign of such a step function is an allowed test up to a bounded sum of global cut errors of $R-W$, since every set of $k$ pulls back to a cell test, still multiplied by $C$. Testing by this sign loses at most twice the approximation error. This proves (2). In particular the same estimate holds in mean over an additional parameter indexing arbitrary such weights.

## 3. Octahedra rooted at a cell

Count ordered pairs of rectangles in $B$ with corresponding labels equal. For two marked cells $e=(y,z)$ and $e'=(y',z')$ of the same label let $a(e,e')$ be the count of such pairs with the indicated upper left cells, divided by $n^2$. The arrays have coordinates
$$
      \begin{pmatrix}(y,z)&(y,t)\\(x,z)&(x,t)\end{pmatrix}
       \qquad
      \begin{pmatrix}(y',z')&(y',t')\\(x',z')&(x',t')\end{pmatrix}.    \tag{3}
$$
There are at most $n^2$ completions. Choose $x,t$, then $x',t'$ are forced by the matches at the lower left and upper right. Set $a=0$ on all inadmissible pairs. For $e\in B$ write
$$
     d(e)=n^{-1}\sum_{e':\,k(e')=k(e)} a(e,e').
$$
The law of $d$ stays positive in probability on $B$. Indeed otherwise there are a further subsequence and a dense submark on which $d=o(1)$ uniformly, by taking a threshold decreasing slowly to zero. This submark contains $\Omega(n^5)$ pairs (3) by neighbour octahedra (2), since all but $o(n)$ labels in $J$ have degree into $I$ at least $|I|/3$ by the cut conclusion at saturation. But the sum over its roots $e$ of $n^3d(e)$ is $o(n^5)$. This argument allows some pairs $e,e'$ of a common label to have no such completions.

Define
$$
     H_R(s,e)=n^{-1}\sum_{e':\,k(e')=k(e)} a(e,e')R(s,e'),
$$
and similarly $H_W$, with zeros off $B$. Then
$$
                  \mathbb E_{s,y,z}|H_R-H_W|=o(1).                \tag{4}
$$
Indeed fix the first row $y$. For a marked $e'$ use $k=k(e')$ and define
$C_y(e')=a((y,P_k y),e')$ when this first cell is marked, zero otherwise. This is a cell weight independent of $s$. Now (2) applies with $e'$ as the free cell. At fixed $y$ the map $k\mapsto P_k y$ is a partial injection, so the averaging over $k$ accounts for every marked $z$ with exactly the original denominator. Average in $y$. Freezing an entire root, including its label, in (2) would not be justified.

Both $H_W$ and $H_R$ stay positive in probability on $I\times B$. For the former observe that
$$
    \mathbb E_{s,e} n^{-1}\sum_{e':\,k(e')=k(e)}
              a(e,e')1_{\{W(s,e')<u\}}
         \le \mathbb E_{s,e'} B(e')1_{\{W(s,e')<u\}}.
$$
This uses only the bound $a\le1$ and at most $n$ roots per label. On $d(e)>\eta$ except for pairs where the inner low mass exceeds $\eta/2$, we have $H_W(s,e)\ge u\eta/2$. Choose $\eta$ first and then $u$, and use (4).

## 4. A coordinatewise change of variables

The point of the octahedron is that $H_R$ and $F H_R$ are both approximable on the three pairs. Use the three free parameters $\pi=(x,x',t)$, each uniform on its full part. First determine $t'$ by matching $(x,t)$ with $(x',t')$. Next determine
$$
        y'=\theta_\pi(y)=T_{k(y,t)}t',\qquad
        z'=\psi_\pi(z)=P_{k(x,z)} x'.                              \tag{5}
$$
All lookups require the real cells. Each map is a partial injection. Let $C_\pi(y,z)$ check all required definitions, marks and the final equality of the two upper left labels, assigning zero on failure. Then
$$
    H_R(s,y,z)=\mathbb E_\pi C_\pi(y,z)
                 R(s,\theta_\pi(y),\psi_\pi(z)).
                                                                    \tag{6}
$$
This is exact, with $n^3$ in the denominator of the average in $\pi$, since each completion fixes that triple and the triple recovers all entries. For $F H_R$ the identical formula holds with $RF$ on the right, by equality of the upper left labels. No changes in the probe $s$ occur.

For either right side first approximate the array being evaluated at $e'$ by a fixed three-pair step function. The error under any $\pi$ stays bounded by the original full-denominator error by partial injectivity. After this replacement an average over $m$ independent samples of $\pi$ has expected squared error at most $1/m$ from the full average, using bounded approximants of absolute value at most one. Choose a deterministic sample giving this accuracy. For each of the boundedly many fixed parameter triples, pull back the three partitions using (5), adding domain tests and $C_\pi$ to the cell partition. This proves the assertion. Finally $(F H_R)/\max(\delta,H_R)$ approximates $F$ to arbitrarily small error by §3. Apply the closure property in §1 at fixed $\delta$, then send $\delta$ to zero. This proves (1).

In particular the uncertainty in joint faces vanishes on the whole mark. The slowly vanishing thresholds defining its two selectors can now capture all but a negligible set of triples. The sign conclusion itself is independent of the choices of those thresholds.

## 5. Spectra for correlated probes

Let $\pi$ now denote any probability law on a tuple of fixed length $h$ in $I^h$, where every one-coordinate marginal is bounded by $C/|I|$ for fixed $C$. No higher marginal condition is required. With $K\subseteq\{k:d_B(k)\ge\eta\}$, $\eta>0$ fixed as in matching selectors §1, use this column law and the full uniform label law on the matrix
$$
               V(k,\mathbf s)=1_K(k)\prod_{i=1}^h q_{s_i}(k).
$$
For every $A_n\to\infty$ we have
$$
                \sum_{j>A_n(1+\tau_B)}\lambda_j(V)^2=o(1).       \tag{7}
$$
Indeed pull back (1) separately in each position. The $L^2$ approximation errors for bounded factors increase by at most $\sqrt C$ by the single marginals. Multiply and integrate along each matching, multiplying by $1_K/d_B$ on the mark, set to zero outside $K$. This is an allowed bounded cell multiplier. The result is a fixed-accuracy approximation by bounded linear combinations of matching selectors (5) with the tuple as index. Its trace test (6) holds for any probability law on the column index. This proves (7). It also works for a bounded function of these $h$ signs with a possibly tuple-dependent truth table by expansion into a fixed number of products, including the constant.

Thus one can take all the labels on any dense list of actual rectangles or cycles, or of any fixed number of copies of a common word with a fixed positive fraction of their maximal count. For the latter, a specified label costs a factor $1/n$ in the first cycle by Latin injectivity, and each additional copy costs at most $n$ choices given the word. The same applies to the two tested rectangles in a path of [signed fourth lists](signed-fourth-lists.md) when sampled at positive density in their original path measure, by the label loads. This makes no assertion for the law conditioned on a particular light triple of labels or on an arbitrary fixed record fibre of zero relative size.

## 6. A uniform space after deleting exceptional probes

There is a stronger statement that also handles very sparse choices of the fourth label. Fix $h,\eta,K$ as above. For every $A_n\to\infty$ there are $I_*\subseteq I$ with $|I\setminus I_*|=o(n)$ and one space $\mathcal H$ of functions on the label axis of dimension at most $A_n(1+\tau_B)$ such that
$$
     \max_{\mathbf s\in I_*^h}
           \operatorname{dist}_{L^2(Y)}\big(V(\cdot,\mathbf s),\mathcal H\big)
                           =o(1).                                 \tag{8}
$$
With the same conclusion one can include all degrees up to $h$, constants on $K$, and every bounded truth table on the resulting signs. The space in (8) need not be the leading singular space under the uniform tuple law.

Here is a direct proof. Work at distance tolerance $\varepsilon>0$ and allow deleting $\varepsilon n$ indices. In (1) take a bounded three-pair approximant to sufficiently small fixed squared error. By Markov, after such a deletion, each surviving probe has error at most $\varepsilon\eta/(2h)$ in $L^2(y,z)$. Consequently every surviving tuple has a combination $\widetilde V$ of matching selectors (5) with error at most $\varepsilon/2$ on the label axis. Use the same cell factors $c_1,\ldots,c_L$ for every tuple by expanding the same fixed partitions and absorbing the common bounded degree inverse. Write the combination with coefficients of absolute sum at most $C$ independent of the order, incorporating any tuple dependence of a coefficient in its row factor. We may include lower degrees and the constant by taking a finite union of the expansions.

Greedily choose a column at distance greater than $\varepsilon$ from the span of earlier choices. Write $Z_i$ for its unit residual at step $i$. They are orthonormal. If there are $m$ steps, use the probability test of matching selectors §4 on this index set. For the input family $(Z_i)$, the fourth inner-product moment is exactly $1/m$. Thus for every common cell factor the absolute average pairing is at most $(\tau_B/m)^{1/16}$. On the other hand each pairing with its own approximant is greater than $\varepsilon/2$. This gives
$$
                     m\le (2C/\varepsilon)^{16}\tau_B.            \tag{9}
$$
The final span works. Send $\varepsilon$ down slowly after fixing $A_n$, and use the finite expansion into products for truth tables. The same argument applies with $K=J$ for the full marked side, extending by zero on the negligible low-degree set first.

In particular for a growing list of fourth probes it is enough that the probes in use survive the deletion, regardless of how they are selected afterwards. In any family of the positive total path mass used in [fourth lists §2](fourth-lists.md), deleting $o(n)$ possible labels from any specified slot loses $o(1)$ mass by its one-label load. Thus one may first enforce survival in (8) in the reverse orientation and then apply the line extraction to the remaining mass with an arbitrarily small fixed slack. This does not give a pointwise guarantee at an independently prescribed test label. Nor does an arbitrary list supplied in advance have to meet $I_*$.

## 7. Finite accounting

[DATA] [Checks](code/check_codex_all_cells.py) on 56 full and thinned cyclic tables counted 169,918 matched arrays by both parameterizations, including 38,520 pairs disjoint on the row and symbol axes. They verified 7,058 partial changes of variables, 8,369 root identities, 224 low-mass bounds and the equality of the two ways of taking absolute means in (4). A further 279 rational Gram–Schmidt prefixes checked the moment $1/m$ in (9). These are finite bookkeeping tests, not evidence for the limiting cut or saturation hypotheses.
