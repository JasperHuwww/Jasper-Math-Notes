# Latin permutation lists of minimum size

[PROOF, provisional hand proof for independent audit] We give a distribution on exactly $r$ permutations at every order $r$, sufficient for all the conclusions of [lift profiles §§1–7](lift-profiles.md), at arbitrary aspect ratio. Use the same distribution independently at every block, with any predetermined class to randomize and any prescribed full internal Latin operation at each block. When $r,m\to\infty$ even 68-wise independence suffices. The list depends only on $r$. Each input has uniform image, which requires at least $r$ permutations. No assumption on the supersaturation of the base is needed for the profile comparison.

There are two arguments. First we construct permutations which partition the bipartite edges and mix **ordered pairs** in operator norm. Then we exploit averaging over the two internal pivot labels in a squared move. The construction also gives simultaneous mixing of longer matching tuples in one orientation of a Latin square, addressed separately below.

## 1. Random generation by deleting perfect matchings

Write $n=r$ for the list construction. Start with the complete bipartite graph with parts $X,Y$ of size $n$. At remaining degree $d$ choose one uniform perfect matching $P_d$ of the remaining graph and delete it. Stop at $d_0=\lceil n^{1/3}\rceil$ and use any decomposition of the remainder into perfect matchings. All choices are possible since regularity gives Hall's condition. Each perfect matching acts as a permutation matrix from $X$ to $Y$, and we use ordinary Euclidean norms. Denote by $J$ the matrix with every entry $1/n$.

For a fixed $a,b\ge0$, $a+b>0$, let $U_d^{a,b}$ transport ordered distinct $a$-tuples in $X$ forward by $P_d$ and ordered distinct $b$-tuples in $Y$ backward by $P_d^{-1}$, with the two outputs in corresponding order. There is no exclusion between parts. Write $J_{a,b}$ for the uniform matrix between the two spaces. With probability tending to one
$$
      \left\|n^{-1}\sum_{d=1}^n U_d^{a,b}-J_{a,b}\right\|_{\rm op}
                  \le C_{a,b}\sqrt{\log(2n)/n}.                    \tag{1}
$$
The same holds for any finite list of fixed choices simultaneously. This is a law of sequential sampling. No comparison to the uniform law on Latin squares is required.

## 2. A switching estimate with a fixed set of constraints

Suppose the remaining graph has degree $d>d_0$, normalized adjacency $M$ and $\|M-J\|_{\rm op}\le1/2$. For any fixed $k$ disjoint allowed edges, the probability of including them all in a uniform perfect matching is
$$
                    d^{-k}\big(1+O_k(\log^2(2n)/d)\big).           \tag{2}
$$
We prove the conditional assertion for one edge $e=(x,y)$ after fixing at most $k-1$ others. Work in the nonempty set of matchings containing those others. For each matching $P$ direct a walk on $X$ from $i$ to $j$ if $(i,Pj)$ is allowed, giving probability $1/d$ per edge. Its transition matrix $T$ is doubly stochastic and has the same centred norm bound as $M$. Consequently
$$
       |(T^l)_{ij}-1/n|\le 2^{-l},\qquad (T^l)_{ij}\le 1/d
                        \quad(l\ge1).
$$
Use $L=2\lceil 6\log_2(2n)\rceil+2$. If $P$ contains $e$, count simple directed $L$-cycles starting at $x$ and avoiding the prescribed rows. Their number is
$$
              \frac{d^L}{n}\big(1+O_k(L^2/d)\big).
$$
If $P$ omits $e$, count such cycles with first arc $x\to P^{-1}y$. Their number is $d^{L-1}/n$ with the same relative error, since $P^{-1}y$ differs from $x$ and avoids all prescribed rows.

For the details, count walks of length $l=L$ from $x$ to $x$ or $l=L-1$ from $P^{-1}y$ to $x$. Their unrestricted probability at the final vertex is $1/n+O(n^{-5})$. A visit to any given forbidden row at an intermediate time has joint probability with that endpoint at most $2/(nd)$, by the longer and shorter segment estimates. For a coincidence at two times at distance $j$, excluding the two endpoints together, bound the return factor by $\max_v (T^j)_{vv}$ and the remaining product summed over the repeated site by the endpoint entry of $T^{l-j}$. Again the product is at most $2/(nd)$. This includes coincidences with one endpoint. The union bound proves both counts.

Along each cycle replace the partner of each row by the old partner of its successor. This is invertible by the reversed cycle, still with root $x$. It exchanges precisely the two counted classes of pairs of a matching and a cycle. Thus the odds for inclusion are $(1+O_k(L^2/d))/d$. The same relative estimate holds for the probability. Positivity on each side follows from the count on the other side, so induction gives (2). The bound on the centred norm was needed only for the full graph, even in the conditional calculation.

## 3. Spectral control of the remaining graph

We use the following elementary estimate for adaptive real square matrices of dimension $D$. Given conditionally centred increments $Y_i$ with deterministic norm bounds $c_i$, one has
$$
 \Pr\{\|\textstyle\sum_i Y_i\|_{\rm op}>u\}
          \le 2D\exp\{-u^2/(2\textstyle\sum_i c_i^2)\}.           \tag{3}
$$
Apply the trace argument of [lift profiles §10](lift-profiles.md) to their self-adjoint dilations. For clarity, for fixed self-adjoint $C,V$ with $\|V\|\le c$, differentiating $h(t)=\operatorname{tr}e^{C+tV}$ twice gives the integral over $0\le s\le1$ of
$\operatorname{tr}(V e^{s(C+tV)}V e^{(1-s)(C+tV)})$. In an eigenbasis of $C+tV$, convexity bounds it by $\operatorname{tr}(V^2 e^{C+tV})\le c^2h(t)$. The derivative formula follows by the exponential series. Integrating the differential inequality and taking conditional expectation when $C$ is fixed by the past and $V$ conditionally centred gives $\mathbb E[h(t)\mid C,\mathrm{past}]\le h(0)\cosh(ct)$ for $t\ge0$. Use $\cosh(ct)\le e^{c^2t^2/2}$ successively with $C$ the scaled earlier sum. The trace dominates the exponential of the largest eigenvalue, equal in this dilation to the exponential of the scaled norm. Optimize in $t$ to get (3).

Until the first time $\|M_d-J\|>1/2$, put $\overline P_d=\mathbb E[P_d\mid\mathrm{past}]$ for the current matching. By (2) for $k=1$ the absolute row and column sums of $\overline P_d-M_d$ are $O(\log^2(2n)/d)$, hence so is the operator norm. The exact update is
$$
 M_{d-1}-M_d=(M_d-\overline P_d)/(d-1)
                         +(\overline P_d-P_d)/(d-1).
$$
Stop both increments at the indicated failure. From degree $n$ down to any $d\ge d_0$ the first terms cost $O(\log^2(2n)/d)$ in total. Apply (3) to the second ones with squared bounds summing to at most $8/d$ for large $n$. A union bound over the stopping horizons shows that with probability tending to one, simultaneously,
$$
          \|M_d-J\|\le C\big(\sqrt{\log(2n)/d}+\log^2(2n)/d\big).
                                                                    \tag{4}
$$
Indeed the right side is below $1/2$ throughout for large $n$, excluding even the first failure. The initial matrix was $J$.

## 4. Simultaneous transport

For $k=a+b$ let $B_d$ be the restriction of $M_d^{\otimes a}\otimes (M_d^*)^{\otimes b}$ to the two distinct-tuple spaces. It has nonnegative entries and row and column sums at most one. At steps covered by (2),
$$
       \|\mathbb E[U_d^{a,b}\mid\mathrm{past}]-B_d\|
                                   =O_k(\log^2(2n)/d).              \tag{5}
$$
In the descriptions with $k$ disjoint bipartite edges this is the relative estimate (2). All other positions have small total mass separately down any column and along any row. Indeed, given the input tuples, in the true matching a collision requires some specified forward input to hit some specified backward input. This costs $O_k(1/d)$ by (2). In the product matrix a possible conflict or repetition requires at least one of these hits, in the forward or backward sampling, also at cost $O_k(1/d)$. The same argument starting from the outputs exchanges forward and backward. The bound by absolute row and column sums proves (5).

The difference from replacing all factors of the uncompressed product by $J$ is at most $k\|M_d-J\|$. On the distinct-tuple spaces the resulting constant matrix is $((n)_a(n)_b/n^k)J_{a,b}$, within $O_k(1/n)$ of $J_{a,b}$, with $(n)_a=n(n-1)\cdots(n-a+1)$. Now use (3) on the transport matrices minus their conditional means, with norm bound two in dimension at most $n^k$. The deviation of the sum is $O_k(\sqrt{n\log(2n)})$ with probability tending to one. The conditional biases by (4) and (5) sum to $O_k(\sqrt{n\log(2n)}+\log^3(2n))$, and the last $d_0$ terms cost at most $2d_0$. This proves (1).

In particular for each $r\ge2$ fix a list of the $r$ disjoint permutations so obtained with (1) at $(a,b)=(2,0)$, increasing the absolute constant for initial orders. Identify both sides with $[r]$ and let $\pi$ be a uniform list element. Use $H=1^\perp\subseteq\mathbb R^r$ and the ordinary Hilbert–Schmidt structure on matrices. On operators on $H$, extend by zero on the constants when needed. The map
$$
     \mathcal E(B)=\mathbb E_\pi\pi B\pi^*,\qquad
     \mathcal I(B)=\frac{\operatorname{tr} B}{r-1}I_H
$$
satisfies
$$
      \|\mathcal E-\mathcal I\|_{\rm HS\to HS}
                     \le\rho=C\sqrt{\log(2r)/r}.                  \tag{6}
$$
In fact, on all $r$ by $r$ matrices, ordered off-diagonal entries are transported as in (1). Diagonal entries are averaged exactly, by the partition of the bipartite edges. Averaging the two classes separately gives the orthogonal projection onto the span of $I,J$, restricting to $\mathcal I$ on $H$. This also proves (6) for the adjoint, using inverse permutations.

## 5. A return estimate against arbitrary other coordinates

Take **any** Latin family of orthogonal matching matrices $H_i$, $1\le i\le r$, acting from the centred source to the centred target. Thus before restriction their sum is the all-ones matrix. Define $D_{ij}=H_i^*H_j$ on $H$. Consider either array
$$
   A_{ij}=\mathcal E(D_{ij}) \qquad\text{or}\qquad
   A_{ij}=\mathbb E_\pi D_{\pi^{-1}i,\pi^{-1}j}.                   \tag{7}
$$
These are respectively the source and pivot relabellings in the squared transport, with inverse conventions permitted by (6). The estimates use **all** ordered pairs $i,j$, including equality. Write $\eta=\rho+(r-1)^{-1/2}$. Then
$$
 \begin{split}
   \mathbb E_{i,j}|\langle u,A_{ij}v\rangle|^2&\le\eta^2
                                      &&(\|u\|=\|v\|=1,\ u,v\in H),\\
   \mathbb E_{i,j}\|A_{ij}\|_{\rm HS}^2&\le r\eta^2.               \tag{8}
 \end{split}
$$

For the first array and the first inequality test the original permutation $D_{ij}$ by $\mathcal E^*(uv^*)$, a matrix of Hilbert–Schmidt norm at most $\eta$ by (6). It kills constants, so we may use the full permutation. For fixed $i$ these full permutations are disjoint as $j$ varies, with their $r$ nonzero entries each. Cauchy on each support and averaging in $j$ give the bound. For the second inequality the traceless component of each $D_{ij}$ has squared norm at most $r-1$, and the scalar component has squared norm $(r-1)$ for $i=j$ and $1/(r-1)$ otherwise. The latter averages to one. Apply (6) on the first component and orthogonality.

For the second array, put $B_{ij}=\langle H_i u,H_j v\rangle$. This scalar matrix on the **label** space has row and column sums zero, entries bounded by one and constant diagonal $\langle u,v\rangle$. Thus $\|\mathcal E(B)\|_{\rm HS}/r\le\eta$ by (6), proving the first bound. For the second, apply (6) entry by entry in a fixed orthonormal basis of $H$, taking $u,v$ basis vectors. The squared norms of the unaveraged label matrices sum to $r^2(r-1)$, and those of their scalar projections sum to $r^2$ since only equal basis vectors have nonzero trace $r$. This proves (8).

For **any** contractions $R_{ij}$ of a common auxiliary Euclidean space we obtain
$$
          \left\|\mathbb E_{i,j} A_{ij}\otimes R_{ij}\right\|
                                  \le C r^{1/4}\eta .              \tag{9}
$$
Here no bound on that space is needed. Identify a unit input and output with matrices $V,U$ from the auxiliary space to $H$ of Hilbert–Schmidt norm one. The summands of the pairing are $\operatorname{tr}(U^* A_{ij} V R_{ij}^*)$. Keep the $l=\lceil\sqrt r\rceil$ largest singular terms of $V$ in $V_0$ and write $V_1=V-V_0$. The averaged absolute value for $V_1$ is at most
$$
        \sqrt r\,\eta\ \|V_1\|_{\rm op}\|U\|_{\rm HS}
                        \le \sqrt{r/l}\,\eta
$$
by the second bound of (8) and Hilbert–Schmidt duality. For $V_0$, the trace norm of $U^* A_{ij} V_0$ is at most $\sqrt l$ times its Hilbert–Schmidt norm. The mean square of that latter norm is at most $\eta^2$, by expanding in columns of $U,V_0$ and using the first bound of (8). This proves (9). In particular only the **input** needs a rank split.

One cannot bound the norm of every separate averaged return by $o(1)$ for a list of this size. For distinct $x,y$ define $D(\pi^{-1}x)=\pi^{-1}y$ for each list element. Both sides exhaust the points and never agree, so $D$ is a derangement and $\mathcal E(D)$ sends $x$ to $y$ with certainty on the full point space. Its centred norm is one. The disjoint-support step in (8) avoids that obstruction.

## 6. Application to lifted profiles

Use the list fixed after (5), or the trivial list at $r=1$. At an assigned move in [lift profiles §4](lift-profiles.md), fix the permutations in the other blocks. After multiplying the matching tensors at internal labels $i,j$, those other components contribute contractions $R_{ij}$. The chosen component in the assigned direction is precisely (7) after averaging its relabelling. The source case comes from composing $H_i\pi^{-1}$ and $H_j\pi^{-1}$ with the first adjointed. For a pivot the two matchings instead read the two inverse images. The Latin property and the use of distinct blocks are all that is needed. Thus the mean of the positive contraction on the input type is bounded above by
$$
          \lambda I,\qquad
          \lambda=\min\{1,C' r^{-1/4}\sqrt{\log(2r)}\}.             \tag{10}
$$
This works both with four coordinates and with two in the trilinear estimate of §5 there, including the reversed moves. It is also valid if the lists vary by block with the same bound in (6). The estimate does not depend on $m$ or on the prescribed Latin tables.

With $r,m\to\infty$ we have $r^4\lambda^{17}\to0$. Apply [lift profiles §8](lift-profiles.md) with $17$ in place of five. Each product at distinct indices uses at most $68$ blocks, so independence on all subfamilies up to this size suffices. For bounded $r$ use full independence and the uniform single-image law as in case 2 of that note. These two limits also prove the assertion with full independence and no growth condition on $r$ by subsequences. In particular with high probability every fixed positive-density mark gets cubic supersaturation on all the bases covered by the transfer in §6 there, using exactly one uniform choice among $r$ possibilities per block. The probability assertion is for each prescribed deterministic input, uniformly in that input. There is no union bound over the inputs.

Pure cyclic shifts give a Latin list whose pair walk preserves the difference. They need not meet (6). The construction here concerns the optimal support size **subject to uniform one-point marginals**, with no assertion of necessity of (6) for the profile conclusion.

## 7. A second application on the list table itself

Take $P_d$ as the matchings at symbols $d$ of a full Latin table. At $(a,b)=(2,2)$, (1) is precisely an estimate for the simultaneous matching operator $W$ on ordered rectangles with distinct sides, after reordering outputs. The extension to the repeated-side states has no transitions between the two sectors. On a real unit-bounded cell function $f$ this gives
$$
            \|W\Box f\|_2^2
             \le \|f\|_\square^8+O(\log(2n)/n).                    \tag{11}
$$
Indeed, the repeated-side fraction is at most $2/n$, the distinct-sector mean differs from the full mean by $O(1/n)$, and the constant and centred parts are orthogonal. Here $\Box f$ is the product over four corners and $\|f\|_\square^4$ its full mean. The bound is simultaneous in $f$. Thus the diagonal counting argument in [mixed lifts §2](mixed-lifts.md), or directly the Cauchy argument of [Theorem Q](theorem-Q.md), gives (C) of [one-part counting](one-part-counting.md), since $\|f\|_\square^4$ is at most four times the normalized cut norm. Consequently with high probability every fixed positive-density subset has cubically many matched squares in this prescribed orientation.

In fact the host has $O(\sqrt{n\log(2n)})$ as an upper bound on the **average number of intercalate partners per cell**, with a possibly enlarged constant. Use a random independent sign of each symbol as $f$. Write $T_s$ for the single crossed move. The fraction of ordered matched descriptions whose crossed symbols agree is
$\mathbb E_f\mathbb E_{s,x,y}f(x,y)f(T_s(x,y))$. Use (1) at $(1,1)$, with the squared overall mean of $f$ of expectation $1/n$. This gives the stated bound after multiplying by $n$. Thus the supersaturation can require exactly seven vertices. Only the single orientation from the sampling rule is used here.

[DATA] [Finite checks](code/check_codex_latin_menus.py) passed 191,374 rooted switches, 924 conditional odds comparisons and 1,136 tensor calculations in each of the two assigned cases at orders up to nine. The checks include preserving frozen edges, reversing the distinguished arc, conjugating the return, placing the inverse on the pivot, and the two terms in a rank split. They do not prove the asymptotic concentration.
