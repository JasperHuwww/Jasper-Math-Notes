# Large positive Gram cliques on every strip

[PROOF, provisional hand proof] This test uses [universal switching §7](universal-switching.md), the first orientation of [moving glue §3](ramsey/moving-glue.md) applied after choosing a direction, and [adaptive triangles §§1–4](adaptive-triangles.md). It requires no hypothesis on a spectral head or on the decay rate of the four-edge count beyond the half regime. All occurrences are counted with full denominators.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square with $(1/2+o(1))n^2$ edges and $N=o(n^3)$ four-edge sets on at most seven points. Use $F,G,H$ and $f,g,h$ for its shadow indicators and signs in the notation of [reverse words](reverse-words.md). For $S\subset Y$ of density bounded below write $K(S)$ for the unsigned three-step reversal count on $S^2$, divided by $n^4$, as in [square synchronization](square-synchronization.md). Use the two Gram kernels
$$
     J_Z(c,c')=\mathbb E_p g(p,c)g(p,c'),\qquad
     J_X(a,a')=\mathbb E_z g(a,z)g(a',z).
$$
We use their values with sign, not absolute values. Suppose $K(S)\to0$. Then for **every** fixed $\theta<1/8$, in each graph on $Z$ or $X$ joining distinct vertices with $J>\theta$,

* every moving subset of density bounded below has clique number tending to infinity,
* we can pack disjoint cliques of size tending uniformly to infinity covering a $1-o(1)$ fraction of the vertices.

Both assertions hold also at a threshold tending to $1/8$ sufficiently slowly from below. In particular the existence on one side of a fixed-density subset with bounded clique number at any fixed threshold below $1/8$ implies $\liminf K(S)>0$. The conclusion is uniform over $|S|\ge\rho n$ for any fixed $\rho>0$. For instance it suffices to have only $O(n)$ pairs with $J>\theta$ on that subset. Indeed such a graph has an independent set of order $n$ by the random-order bound.

In fact $K(S)\to0$ implies that $g$ admits a rank-$o(n)$ approximation of normalized Frobenius error $o(1)$ by [residual masks §7](residual-masks.md). The present proof needs no projection. Where the comparison in (5) tends to one on the indicated lists, the clique threshold on those strips improves to $1/2$ from below. The separate [Gram window criterion](ramsey/gram-window.md) excludes $K(S)\to0$ when $B_g(1+N/n^2)=o(1)$.

## 2. Simultaneous restriction to a strip, small multiplicity and favourable order

Fix any $C\subset Z$ of density bounded below. Consider triangles
$$
       (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
                    F(a,b)=G(a,c)=H(b,c)=0.                       \tag{2}
$$
Write $m(a,b,c)$ for the **unrestricted** number of such representations at the tip, counting even labels outside $S$. We prove there is a positive $n^3$-mass sublist with
$$
      b,s\in S,\quad t,c\in C,\quad m(a,b,c)=o(n),\quad
      d_{bs}=2\mathbb E_{p\in X} F(p,b) f(p,s)h(s,P_b p)
                                          \le o(1)                \tag{3}
$$
uniformly, with undefined terms zero. This step does not use smallness of $K(S)$. More generally we may replace $b,s\in S,\ t,c\in C$ by the requirement that both edges at $r$ be in **any** single mark $E_0\subset E$ of size $\Omega(n^2)$. The stated case uses all edges with label in $S$ and symbol in $C$, a dense mark by the cut of $H$.

Use the switching $\chi_X$ on real edges for the common **row** orientation. Equation (10) of universal switching, permuted to this orientation, reads
$$
     n^{-4}\sum_{\text{triangles (2)}}
            m(a,b,c)1_{\{\chi_X(r,b,t)=\chi_X(r,s,c)\}}=o(1).
                                                                    \tag{4}
$$
Therefore after requiring equal signs we can discard all but uniformly sublinear multiplicities at a cost of $o(n^3)$ triangles, by a slow diagonal. At each row take ordered pairs of distinct edges of $E_0$ with equal signs. There are $\Omega(n^3)$ pairs by Cauchy, with only $O(n^2)$ diagonals removed. Orient by $d_{bs}\le d_{sb}$. At least half the pairs survive. By [reverse words (7)](reverse-words.md), $d_{bs}+d_{sb}=o(1)$ in mean absolute error, and each ordered label pair costs at most $n$ slots, so we can impose the last condition of (3) at negligible loss.

Now impose $H(s,t)=1$ on this oriented list. This is necessary to put $c$ in the desired position in (2). The cut of $H$ alone would not justify insertion with all the marks. Split by the common sign and use position $(r,b)\mapsto t=P_b r$ in the actual table, with free test label $s$. Membership of $(r,b,t)$ in the chosen class is a position mark, the other edge's membership is a mask on $(r,s)$, and the orientation and label restrictions are on $(b,s)$. Thus [moving glue §§1,3](ramsey/moving-glue.md) gives positive mass with $H(s,t)=1$. This gives the edge $(a,s,t)$ by definition. Any failed outer hole in (2) now gives a failed ordinary flip, each with a bounded number of lifts because the occupied third edge is determined by the angle and its crossing. Drop such pairs, then use (4). This proves (3). In particular we did not assume that the direction supplying the real third edge is independent of the two marks.

## 3. Large simultaneous responses

Use (3) for $C,S$ under $K(S)\to0$. Both active tests of adaptive triangles (2) hold by §7 of that note. Thus for all but negligible occurrence mass, with a uniform vanishing tolerance,
$$
            Q=2\mathbb E_p1_{A_b}(p)g(p,c)g(a,P_b p)
                                    \ge 1/2-o(1),                 \tag{5}
$$
where $A_b=\{p:F(p,b)=1\}$. Put $q=1/2$, or take $q=1$ if the comparison tends to one on this sublist. Let $M_n=o(n)$ bound the multiplicities in (3). At each $a,b$ use the same test for all surviving columns. After removing $b$ with atypical degree at negligible cost, we have
$$
      v_{ab}=1_{A_b}g(a,P_b\cdot),\qquad
      \|v_{ab}\|_2^2=1/2+o(1),\qquad
      \langle g_c,v_{ab}\rangle\ge q/2-o(1).                     \tag{6}
$$

## 4. Packing

There are $\Omega(n^2)$ pairs $a,b$ each carrying $\Omega(n)$ surviving occurrences by the total mass and the bound of $n$ per pair. Each such pair gives at least $\Omega(n/M_n)$ distinct columns in $C$ satisfying (6). For **any** subcollection of $l$ of these columns, the normalized squared norm of their arithmetic mean is at least $q^2/2-o(1)$ by Cauchy. If all their distinct inner products are at most $\theta$, the same quantity is at most $1/l+(1-1/l)\theta$. For fixed $\theta<q^2/2$ this bounds the size of an independent set by a constant. The elementary finite graph Ramsey theorem therefore gives cliques of unbounded size in $C$. The same proof applies to rows after transposition, which preserves the unsigned statistic. For any fixed clique size a maximal disjoint packing leaves $o(n)$ vertices, since otherwise the leftover set itself violates the preceding result on a subsequence. Slow diagonal choice gives the asserted packing and threshold version.

This tests a fixed positive level of the signed Gram kernels and does not require the spectra to be uniformly integrable. It leaves open the case of many such positive clusters, and it gives no four-edge configuration directly.

## 5. Checks

[DATA] [Finite tests](code/check_codex_residual_masks.py) on 240 systems included 14,779 oriented pairs with arbitrary edge marks, 1,085 repeated tips and 15,459 common-probe inequalities. The activation and flip losses are retained separately. The finite counts do not estimate the asymptotic removal constant.
