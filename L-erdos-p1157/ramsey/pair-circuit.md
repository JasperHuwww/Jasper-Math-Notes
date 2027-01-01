# A four-cycle on pairs in typical designs of strength at least three

[PROOF, provisional, high priority independent review] Uses the bounded linear test conclusion of [design entropy (1)](design-entropy.md), hence the design enumeration cited there. We need a one-sided sampling argument. Two pinned consecutive blocks may have many joint completions, and the total count need not be controlled by a deterministic one-block bound.

## 1. Statement

Fix $r>t\ge3$, $\ell=r-t$, $M=\binom nt/\binom rt$ and $L=n^t$. Take $n$ through admissible orders. With probability tending to one a uniform labelled $S(t,r,n)$ has the following property simultaneously for every subset $S$ of density $\alpha=|S|/M$. There are at least
$$
          \left(\frac{\ell^4\alpha^4}{128(t-3)!}-o(1)\right)n^{t+1}       \tag{1}
$$
unordered four-block sets in $S$ of this type. Use a common $(t-3)$-set $A$, four disjoint pairs $X_0,\ldots,X_3$ off $A$, and the blocks
$$
       A\cup X_i\cup X_{i+1}\cup Z_i,\qquad i\in\mathbb Z/4,
$$
where the $Z_i$ are disjoint sets of $\ell-1$ additional private vertices each. All displayed groups are mutually disjoint. The span is exactly $4(r-t)+t+1$. Thus each fixed $k$-colouring has at least
$$
          \left(\frac{\ell^4}{128(t-3)!\, k^3}-o(1)\right)n^{t+1}          \tag{2}
$$
monochromatic four-sets, even counting only this type. The constant in front of $k^{-3}$ is the uncoloured product-model prediction for this type. This gives a different large-palette lower bound from the two types with a common $(t-2)$-set in [palette powers](palette-powers.md). It makes no assertion about an upper tail for the total number of four-sets in the uniform model.

Call a choice of $A$ and ordered pairs $X_0,\ldots,X_3$ in cyclic order, with the realizing blocks, a description. The core is the intersection of all four blocks, and adjacency is recovered by the larger pairwise intersection. Each unordered set has exactly $8\cdot 2^4=128$ descriptions by dihedral symmetry and the orders within the pairs. Let $T$ count descriptions on an ordered four-tuple of candidate blocks, with **all** the stated disjointness. Use the same letter for its multilinear sum against block arrays. We prove (1) at the level of descriptions.

## 2. A one-sided test from sampled completions

Write $u$ for the uncoloured design, $a=1_S$, and $w_B=1/\binom{n-t}{\ell}$ on all candidate $r$-sets. As in [matching colours §3](matching-colours.md), for any deterministic family of $\exp(o(L))$ tests of modulus at most one, with high probability every $a$ admits a single $b=w F$, $0\le F\le1$, with
$$
       \sum_B(a_B-b_B)D(B)=o(L)
$$
uniformly over the family. For clarity, include the constant one. At fixed accuracy $\eta$ start at the zero field, add $\pm\eta D$ for a violated test against $a-uF$ at threshold $\eta M$, and project pointwise to $[0,1]$. Each step decreases the squared distance to $a$ on the actual blocks by at least $\eta^2 M$. Test all possible terminal fields times each test against $u-w$ by design entropy. The list still has log size $o(L)$. Let $\eta$ tend to zero slowly. Thus $\sum b_B=(\alpha+o(1))M$ too.

Suppose $T(a,a,a,a)\le C_0 nL$ for a sufficiently large fixed $C_0$ (otherwise (1) holds already). For a slot $i$ let $D(B)$ be the sum of $T$ with block $B$ pinned at $i$, using any choice $v_j\in\{a,b\}$ in the three other slots, divided by $n$. In each such slot take $m=\lceil L n^{-1/6}\rceil$ independent samples from $v_j/L$, padded by a null symbol on which $T$ is zero. Replace $v_j$ by $L/m$ times the sample counts. Take all samples independently. The new function $\widehat D$ is nonnegative with $\mathbb E\widehat D=D$. We show below that
$$
           \frac1L\sum_B w_B\,\mathbb E\widehat D(B)^2=O(1).             \tag{3}
$$
For each fixed $J\ge1$ put **all** possible functions $\min(\widehat D,J)/J$ on the deterministic test list. They cost $O(m\log n)=o(L)$ in log cardinality. The list does not depend on $u,a,b$. Apply the comparison for $a,b$ and then average over the samples. We obtain
$$
 \sum a_B D(B)\ge \sum b_B\,\mathbb E\min(\widehat D(B),J)-o_J(L)
       \ge\sum b_B D(B)-O(L/J)-o_J(L).
$$
The second step uses $b\le w$ and (3). We needed no second moment on the actual pinned slot. Telescope the four positions with this same field, then let $J$ grow after the order limit. This proves
$$
                         T(a,a,a,a)\ge T(b,b,b,b)-o(nL).                 \tag{4}
$$
Equivalently take a slow diagonal over fixed tolerances. The positive sign and the direction matter in this step.

## 3. Removing the disjointness restrictions for the moment estimate

At a fixed core $A$, use the ordered pairs of different points off $A$ as indices. For an array $v$ let $G_v(X,Y)$ be the sum of $v_B$ over blocks containing $A,X,Y$ if the two pairs are disjoint, and zero otherwise. The core is suppressed in the notation. These are symmetric nonnegative matrices. For $a$ every positive entry is one, with a unique realizing block, since the four points together with $A$ include a $t$-set. For $w$ the value on disjoint pairs is $\ell/(n-t)$. Each row sum for $a,w$ is $O(n)$ by the load at $A,X$ and one additional point, and each individual letter occurs in only $O(1)$ neighbours of a given pair for $a$. Set $G=G_a+G_w$. We claim
$$
                     \sum_A\operatorname{tr}G^4=O(nL).                 \tag{5}
$$
Here and below matrix multiplication uses ordinary sums. For $G_w$ the estimate is immediate by the entry bound. For $G_a$ its trace counts all cyclic descriptions dropping disjointness beyond adjacent pairs. At each core the following exhaust the extra walks, costing $O(n^4)$.

* If two consecutive realizing blocks coincide, the first block costs $O(n^3)$ choices by counting covered $t$-sets through the core. It determines three pairs up to bounded choices, and the last pair costs $O(n)$ by a row sum.
* Otherwise consecutive blocks meet precisely in the core and their shared pair, by the packing property. In particular all four pairs are disjoint, since opposite pairs sharing a letter would force such a coincidence.
* If opposite realizing blocks have any additional common letter, choose the first block and its two pairs in $O(n^3)$ ways, and an extra letter in that block. Choose the next pair along the cycle at cost $O(n)$. This pair, the core and the extra letter give a $t$-set determining the opposite block, so the final pair costs $O(1)$. The extra letter here lies outside the four pairs, since each letter of each pair occurs on a neighbouring block and consecutive intersections are exact. This argument also covers any possible repetition not yet ruled out.

Thus $\sum_A\operatorname{tr}G_a^4\le T(a,a,a,a)+O(nL)$. For the sum matrix use the Schatten four-norm triangle inequality, or expand the sixteen words and use Cauchy twice with $\|UV\|_F^2\le(\operatorname{tr}U^4\operatorname{tr}V^4)^{1/2}$ for symmetric $U,V$. This proves (5).

## 4. Checking (3) including repeated sample indices

Let $\lambda=a+w$. For each subset $I$ of the other three slots, pin these too and denote by $W_I$ the unnormalized sum of descriptions with all remaining arrays equal to $\lambda$, omitting pinned weights. Put
$$
       B_I=\sum_{B_i,(B_j)_{j\in I}} w_{B_i}
                         \prod_{j\in I}\lambda_{B_j}\ W_I^2 .
$$
Grouping two sample triples by the exact set of shared indices as in matching colours §2, nonnegativity gives
$$
      \frac1L\sum_B w_B\mathbb E\widehat D(B)^2
            \le\frac1{n^2 L}\sum_I (L/m)^{|I|} B_I .                   \tag{6}
$$
A shared index contributes only one weight and a factor $L$, and its frequency is at most $1/m$ per shared slot. Coincident block values at independent indices use the ordinary independent sum.

For each pinned block there are boundedly many choices of its core and incident ordered pairs. Separate these choices before squaring with bounded cost by Cauchy. Drop restrictions on the other positions as in §3.

* For $I=\varnothing$, a pinned edge of the cycle leaves a three-step walk. Thus
$$
      B_\varnothing\le\frac Cn\sum_A\sum_{X,Y}(G^3)_{XY}^2
       =\frac Cn\sum_A\operatorname{tr}G^6
       \le C'n\sum_A\operatorname{tr}G^4=O(n^2 L)
$$
by the row bound on $G$. The $1/n$ is from $G_w$.
* For one adjacent pin, write the fixed part as $X,Y,Z$ with $X,Y$ using $w$. Thus
$$
 B_I\le\frac Cn\sum_A\sum_{X,Y,Z}G(Y,Z)(G^2)_{ZX}^2
             \le C'\sum_A\operatorname{tr}G^4=O(nL).
$$
* With an opposite pin or at least two additional pins, all four ordered pairs have been determined up to bounded choices. Thus $W_I=O(1)$ by the entry bound. Summing the first power with its pinned weights gives at most $\sum_A\operatorname{tr}G^4$.

Consequently (6) is bounded as asserted, since $(L/m)^3\le n^{1/2}$. These bounds apply to every mixed term of the telescoping in (4).

## 5. The fractional count

For $b=wF$ let $f$ on $r$ independent uniform point labels be $F$ of their unordered set for distinct labels and zero otherwise. Its mean is $\alpha+o(1)$. In the product count with weight $w$ in each position every injective assignment has the same weight. Replacing the assignment by independent labels costs $O(1/n)$ in a bounded expectation. At fixed core labels integrate the private labels of each block first. The resulting symmetric kernel $K(X,Y)$ has two independent point labels in each argument. The four-factor integral is
$$
                C_4(K)\ge(\mathbb E_{X,Y}K(X,Y))^4
$$
by two applications of Cauchy. Averaging the core by Jensen gives at least $(\alpha+o(1))^4$. Finally
$$
 T(w,w,w,w)=
 \frac{(n)_{t-3+8+4(\ell-1)}}{(t-3)!\,((\ell-1)!)^4\binom{n-t}{\ell}^{\,4}}
       =\left(\frac{\ell^4}{(t-3)!}+o(1)\right)n^{t+1},
$$
where the factorial in the numerator is falling. This and (4) yield (1), and summation with Jensen yields (2).

The proof does not transfer an arbitrary upper bound through (4). In particular one cannot infer from (1) that the ratio to the full actual count is at least $\alpha^4-o(1)$. Nor is this a statement for every deterministic design.
