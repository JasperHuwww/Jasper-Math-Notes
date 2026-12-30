# How uniform positive sets persist under errors in alternating cycles

[PROOF, provisional hand proof] We prove a quantitative version of [extreme rectangles](extreme-rectangles.md). A cube identity comes from the suffixes in its §3. Changing one bit of one suffix costs a **second** difference on the cube, for which the inverse operator has a dimension-free bound. We obtain a loss of order at least $1/\log^2 n$ from the extremal pair average in any sufficiently wide rectangle with no monochromatic configurations. This concerns that pair average, not the mark density.

## 1. Four signs

Take $m\ge3$ columns, each a bijection from $n$ rows to $n$ symbols, with a sign on each entry. Repetitions of entire columns are allowed in the estimates. We do not use distinctness of the symbols across a row. Write $f_i(x)=h_i(L_i x)$ for column $i$, and put $p(x)=\mathbb E_i f_i(x)$, $q(z)=\mathbb E_i h_i(z)$, $C=\int p^2$, $D=\int q^2$. Both means over columns are uniform. Let
$$
      A=\frac{m(C+D)/2-1}{m-1}.
$$
This is the average of the two sign correlations on an ordered pair of distinct column indices. For such a pair $i,j$, take a uniformly random side and a uniformly random vertex on it. If this vertex is $z$, use the four successive signs
$$
      f_j(L_i^{-1}z),\quad h_i(z),\quad h_j(z),\quad f_i(L_j^{-1}z)
$$
and at a row interchange the two charts. Let $K$ count changes between consecutive signs. Set $\eta=\mathbb E|K-1|$ and $P=\Pr(K=0)$.

The middle change has probability $(1-A)/2$, and each outer change has the same probability by bijectivity and averaging both sides. Since $|K-1|=K-1+2\,1_{K=0}$,
$$
                  \eta=\frac{1-3A}{2}+2P .                       \tag{1}
$$
In a Latin rectangle $P$ is the monochromatic probability in the two large-part orientations, with distinct column indices. No input on the third pivot is required.

Write $\mu_X,\mu_Z$ for the distributions of positive column sets on each side. Let $\lambda$ be the law obtained by first choosing a uniform number $t\in[0,1]$ and then including each index independently with probability $t$. As in [extreme rectangles (5)](extreme-rectangles.md), this gives uniform size and uniform set given size. For $\mu=\mu_X$ or $\mu_Z$ we prove
$$
   \|\mu-\lambda\|_1\le 9m^3\eta,\qquad
   |\mathbb E_\mu g-\mathbb E_\lambda g|\le 5m^2\eta              \tag{2}
$$
whenever changing one bit changes $g$ by at most $1/m$. The first norm is the sum of absolute masses. The second test need not be invariant under permutations of the labels.

## 2. Repairing the local orders

At a vertex $v$ on either side take its positive set $B$ and the positive sets $D_i$ at the opposite vertices reached by column $i$. The bit $i$ of $D_i$ is fixed to $1_{i\in B}$. Whenever $K=1$ the bits at $j$ in $D_i$ and at $i$ in $D_j$ are complementary. If $i,j$ have different signs at $v$ each bit also agrees with the sign at its own incident edge. Correct these two rules separately on every failing unordered pair. This needs at most two bit changes per pair, giving a mean number $b$ of changes over both sides bounded by $m(m-1)\eta$. The sets $B$ are never changed. Only their local lists of opposite sets are modified.

The two same-sign groups now carry tournaments as in §3 of extreme rectangles. Let $\tau_v$ count cyclic triples in both of them together. In the $z$ chart the sum of squared **corrected** opposite sign means at $z$ is exactly
$$
           (m+1)(m+2)/(3m)-q(z)^2-8\tau_z/m^2.
$$
Indeed each cyclic triple loses two from the sum of squared outdegrees, as seen by counting transitive triples. A bit change costs at most $4/m$ in the sum of squared means. Sum the displayed formula in both charts and average. With $\bar\tau$ the mean over vertices on both sides we get
$$
 \frac{8\bar\tau}{m^2}
 \le (m+1)\left(\frac{m+2}{3m}-\frac{C+D}2\right)+4b/m
 \le \left(\tfrac23(m+1)+4(m-1)\right)\eta .                   \tag{3}
$$
Here the bracket on the first line is $(m-1)(1/3-A)/m$, and we used (1).

Every tournament can be made transitive by reversing at most its number of cyclic triples in arcs. Choose a vertex, place its in-neighbours first, then the vertex, then its out-neighbours. Each incorrect arc across these groups gives a distinct cyclic triple containing the chosen vertex. Recurse on the two smaller groups, which charge disjoint further triples. This costs two bit changes per reversal. Thus the mean number $b_*$ of bit edits including the first corrections satisfies
$$
                      b_*\le b+2\bar\tau\le 2m^3\eta .           \tag{4}
$$
The final sets $D_i'$ are precisely suffixes in an order with $B$ first, starting at $i$ for $i\in B$ and strictly after $i$ otherwise. Each edit at $D_i$ was a flip of some bit $j\ne i$.

## 3. Telescoping and inverting on the cube

On measures on subsets let $T_i$ flip coordinate $i$, $\Delta_i=I-T_i$, $L=\sum_i\Delta_i$ and $J$ take complements. For the suffix list at a vertex,
$$
      \sum_i\Delta_i\delta_{D_i'}
              =\delta_{[m]}+\delta_\varnothing-2\delta_{B^c}.    \tag{5}
$$
Indeed the suffixes from positive columns telescope from the whole set to $B^c$, and the negative ones telescope from the empty set to $B^c$. In the original list, each column is a bijection, so averaging (5) at symbols and then at rows gives
$$
 \begin{split}
       L\mu_X+2J\mu_Z&=\delta_{[m]}+\delta_\varnothing+E_Z,\\
       L\mu_Z+2J\mu_X&=\delta_{[m]}+\delta_\varnothing+E_X .
 \end{split}                                                     \tag{6}
$$
Each error is a weighted sum of $\Delta_i\Delta_j\delta_T$ with $i\ne j$, since this is precisely the effect of an individual bit edit on the left of (5). The mean total absolute coefficient over the two errors is at most $b_*$. The target $\lambda$ obeys $(L+2J)\lambda=\delta_{[m]}+\delta_\varnothing$. This follows either by substituting its masses from (5) of extreme rectangles or by using the exact construction there.

Separate the mean and half-difference of the two laws, subtracting $\lambda$ in the mean. On products of sign coordinates of degree $k$, $L$ has eigenvalue $2k$ and $J$ has eigenvalue $(-1)^k$. Therefore on degrees at least two both $L\pm2J$ have strictly positive eigenvalues. The errors in (6) have only these degrees. For either sign the inverse applied to an elementary error is
$$
 \int_0^\infty e^{-tL}\big(\cosh(2t)I\mp\sinh(2t)J\big)
                       \Delta_i\Delta_j\delta_T\,dt .             \tag{7}
$$
This is just integration of scalar exponentials on the finite cube. The factors of $e^{-tL}$ in $i,j$ contribute $e^{-4t}$ on this error. The remaining factors average bit flips and have norm at most one on signed measures in $\ell^1$. Thus (7) has norm at most $\int_0^\infty 4e^{-2t}dt=2$. Against a test $g$ in (2) replace $4$ by $2/m$, since a mixed difference costs at most twice a first difference, even after complement and the remaining flips. This gives bounds $4b_*$ and $2b_*/m$ respectively for the contribution in either law, adding the bounds on the mean and half-difference.

Both laws have mass one. For degree one, let $s_i=\mathbb E_x f_i(x)=\mathbb E_z h_i(z)$. At a pair $i,j$ the two outer signs sum to zero whenever $K=1$, and their means sum to $s_i+s_j$. Therefore the mean of $|s_i+s_j|$ on distinct indices is at most $2\eta$. With three different indices use $2s_i=(s_i+s_j)+(s_i+s_k)-(s_j+s_k)$ to obtain $\sum|s_i|\le3m\eta$. The degree-one density relative to uniform is the linear combination of the individual signs with these coefficients. Its norm costs at most $3m\eta$ and its pairing with $g$ at most $3\eta/2$ by conditioning on each bit. This and (4) prove (2).

## 4. A logarithmic obstruction and arbitrary lists

Let
$$
                  w=\lceil 16\log_2(2n)\rceil .
$$
For $m=w$ put $g(S)$ equal to the normalized Hamming distance to the support of $\mu_X$, a list of at most $n$ sets. Its mean there is zero. In the mixture defining $\lambda$, condition on $1/4\le t\le3/4$. For any fixed word the distance $d$ in **unnormalized** units has $\mathbb E 4^{-d}\le (13/16)^m$ by independence. Thus the probability of distance at most $m/16$ is at most $(4^{1/16}\,13/16)^m\le 2^{-m/8}$. A union bound over the list costs at most $1/4$. Hence $\mathbb E_\lambda g\ge1/64$. From (2),
$$
              \eta\ge 1/(320w^2).                               \tag{8}
$$
This remains true for all $m\ge w$, by taking a uniform $w$-subset of columns and averaging. Consequently
$$
           A\le 1/3+4P/3-1/(480w^2) .                           \tag{9}
$$
For exact avoidance $P=0$. The finite correction separating the off-diagonal $A$ and $(C+D)/2$ is kept in this formulation.

Alternatively sample $w$ columns independently from **any** distribution $\pi$, recording them at distinct indices even in case of repetitions. Let $C_\pi,D_\pi$ use this distribution for the two sign means, and let $P_\pi$ count the monochromatic event with two independent samples, including repetitions. The expectations of $A$ and $P$ of the sample are $(C_\pi+D_\pi)/2$ and $P_\pi$. Therefore
$$
         \boxed{\quad (C_\pi+D_\pi)/2
                      \le 1/3+4P_\pi/3-1/(480w^2).\quad}         \tag{10}
$$
For an exact zero-count two-colouring $P_\pi=\sum_i\pi_i^2$. Thus the diffuse endpoint of column tournaments has a quantitative strict separation on lists with collision probability $o(1/\log^2 n)$ in such tables. With few witnesses the same conclusion holds when their weighted contribution is $o(1/\log^2 n)$ as well.

## 5. Sampling in the half-density problem

In the two-colouring setting of [column tournaments §1](column-tournaments.md), if the diffuse squared moment tends to $1/3$, then for **every fixed** $k\ge3$, sample $k$ columns independently given the list. The expected total variation distance from $\lambda_k$ of the pattern of signs on a uniform row, even conditional on the entire sampled list, tends to zero. The same holds on symbols. Indeed the expected defect of that sample is $1/2-3\mathbb E(C_\pi+D_\pi)/4+2\mathbb E P_\pi$ by (1). The last term vanishes by atom domination and the ordered count bound. Apply (2) to this sample. More generally the estimate works for growing $k$ when $k^3$ times the expected defect tends to zero. This condition on all sampled sign words is additional to the two scalar marginals in the earlier endpoint statement.

The size obstruction (8) applies to any list of permutations. It does not show that sparse monochromatic counts force a list near the endpoint, nor that monochromatic witnesses are inevitable in every sufficiently large full two-colouring.

[DATA] [Local checker](code/check_codex_rectangle_stability.py) verified the two local repairs, counts, mixed difference identity and total variation estimates on 1112 paired charts with possible repeated columns, and the inverse identities on the two signs at widths three to eight. See also the independent construction checks in [extreme rectangles](extreme-rectangles.md).
