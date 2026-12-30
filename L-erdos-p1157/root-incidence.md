# Repeated roots and shared middle edges

[PROOF, provisional hand proof for audit] The comparison in [prism overlaps (2)](prism-overlap.md) uses ordered Latin octahedra including repetitions. At $M\lesssim\sqrt n$ the usual deletion of $O(n^4)$ terms need not leave anything. Here a different count retains distinct vertices at every diverging scale of $M$. The two rectangles in §3 have **transposed** arrays of entries. No assertion about nondegenerate ordinary ordered octahedra follows by identifying those two counts.

## 1. An incidence graph at arbitrary density

Use a partial Latin square $E\subset X\times Y\times Z$, all parts of size $n$. Keep any list of distinct triangles
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
whose three outer pairs $ab,bc,ac$ are missing in the host. Write $m(a,b,c)$ for the number kept at this root and put
$$
              M_0=n^{-3}\sum m^2,\qquad P=n^{-3}\sum m\le1 .
$$
For each $b$ join a middle edge $(r,b,t)$ to a root $(a,b,c)$ if the triangle occurs. Each incidence has a unique internal label $s$. At a fixed root these labels are distinct and the middle edges form a matching between rows and symbols. At a fixed middle edge each of $a,c,s$ separately determines the other two by linearity. In particular two distinct neighbours there have different $a$, different $c$ and different $s$.

For fixed integers $k,h\ge2$ count ordered arrays
$$
 \begin{array}{ll}
 (r_i,b,t_i) & (1\le i\le k),\\
 (a_j,s_{ij},t_i),\quad(r_i,s_{ij},c_j) & (1\le i\le k,\ 1\le j\le h).
 \end{array}                                                     \tag{1}
$$
All $kh$ incidences must be kept, and vertices must be distinct within each part. Set
$$
    P_k=\sum_{a,b,c}(m(a,b,c))_k,\qquad
    B_k=\sum_b (\deg_E b)_k\le n^{k+1}
$$
using falling factorials with zero below $k$. The count of (1) is at least
$$
   B_k\left(P_k/B_k-(h-1)(k^2+1)\right)_+^h                      \tag{2}
$$
if $B_k>0$, with $x_+=\max(x,0)$. Equivalently one may replace $B_k$ on the right, in both places, by $n^{k+1}$, including the case $B_k=0$.

Indeed for each ordered choice of middle edges in a single matching at $b$, let $L$ be their number of common roots. The sum of $L$ is $P_k$. Distinct roots already have disjoint $a$ and $c$ coordinates by the injectivity at the first middle edge. No $a_j$ is an $r_i$, nor is a $c_j$ a $t_i$, by the missing pairs at $b$. Each label previously used forbids at most $k$ new roots, one through each middle edge. A single root uses $k$ distinct labels, none equal to $b$. This proves the lower bound $(L-(h-1)(k^2+1))_+^h$ per choice. Jensen, with zero padding if needed, gives (2).

The edge set has $k+2kh$ different members on exactly $1+2k+2h+kh$ vertices. It lies $(k-2)(h-1)$ vertices below the allowance of three more vertices than edges. Each unordered set can arise only $O_{k,h}(1)$ times by assigning its edges and vertices to the displayed positions. The count is therefore meaningful even without ordering.

## 2. Scales

In particular $P_2=n^3(M_0-P)$. For every fixed $h\ge2$, if $M_0\to\infty$ then there are
$$
              \Omega_h(n^3 M_0^h)
              \quad\text{distinct sets of $4h+2$ edges
              on $4h+5$ vertices}.                               \tag{3}
$$
The implied constant counts only the form (1) with $k=2$. In general if $M_0\to\infty$ then
$$
   P_k\ge n^3 P\,(M_0/P-k+1)_+^{k-1}
            \ge n^3 (M_0-k+1)_+^{k-1}.
$$
Use the law of a uniformly selected incidence, under which $\mathbb E m=M_0/P$, and $(m-1)_{k-1}\ge(m-k+1)_+^{k-1}$. Thus for $M_0^{k-1}/n^{k-2}\to\infty$ the corresponding number of distinct sets in (1) is
$$
                 \Omega_{k,h}\left(n^{k+1}
                    (M_0^{k-1}/n^{k-2})^h\right).                 \tag{4}
$$
For all $k,h$ the displayed system alone is $(7,4)$-free. To see it, any four edges meeting in at most seven vertices must contain a loose triangle. In a linear triple system the four triples have at most six pair intersections. Saving at least five vertices from the disjoint count requires a triangle in the intersection graph. If three triples meet at one vertex, to save five vertices the fourth must meet all three away from that vertex, also giving a loose triangle. In (1) the only loose triangles use one middle edge and the two arms of a single incidence. Indeed two arms of the same kind meet only within a fixed row or column of their index array, and a pair of different kinds can meet only at equal indices. A middle edge meets only its own arms and the other middle edges. Every additional edge meets the six vertices of an incidence triangle in at most one vertex. This proves the claim.

## 3. Two transposed rectangles with a common matching

For $k=h=2$ view $Y$ as the set of entries in the $XZ$ square. On $(r_1,r_2)\times(c_1,c_2)$ one sees the matrix $(s_{ij})$, and on $(a_1,a_2)\times(t_1,t_2)$ one sees its transpose. Both pairs of rows and both pairs of columns are disjoint. The cells $(r_1,t_1),(r_2,t_2)$ have common entry $b$. That label is recovered from the two ordered rectangles with the indicated roles. Thus (3) gives $\Omega(n^3 M_0^2)$ such pairs with the additional equal entries and the specified missing pairs. For $h>2$ this gives simultaneous $2\times h$ and $h\times2$ rectangles with two equal entries in the off-diagonal block.

## 4. Every dense output subset if a centre sign vanishes

At half density with $N=o(n^3)$ suppose $K_\sigma\to0$ for one sign, with $Y$ the output. Take any $S\subset Y$ of density bounded below. Keep all triangles above with $b,s\in S$. In this case $M_0\to\infty$ uniformly at fixed minimum density of $S$. To check the restriction on the multiplicity, use [fibre descent (14)](fibre-descent.md) with **kept** multiplicity. On the list with kept multiplicity at most a fixed $L$, Cauchy and [centre split (3a)](centre-split.md) bound $n^{-3}\sum_\tau |Q(\tau)|$ by $2\sqrt{L D_4(g)}=o(1)$. The path error is then negligible there by the baseline tests for the chosen sign. In [column masks §7](column-masks.md) the only use of the multiplicity bound is on the retained table at $b$, so the same argument excludes $d_{bs}\ge-\eta_n$ on this list up to $o(n^3)$ for any $\eta_n\downarrow0$. A slowly decreasing $\eta_n$ leaves $\Omega(n^3)$ favourable occurrences with both labels in $S$ by the skew count in §8 there. Let $L$ increase. In particular (3) gives $\omega(n^3)$ nondegenerate sets of every indicated size inside each such restriction.

At $N=O(n^2)$ assume in addition $D_4(g)=O(n^{-\gamma})$ with $\gamma>0$. Then [fibre descent (15)](fibre-descent.md) forces $Q(\tau)$ bounded below by an absolute positive constant on the favourable list except at negligible cost. Apply the same Cauchy bound to this list with the actual retained moment instead of $L$. This proves $M_0=\Omega(n^\gamma)$, hence $\Omega_h(n^{3+h\gamma})$ distinct sets in (3) in each dense output subset. The same rate follows if a **whole** adjacent sign has $\beta=O(n^{-\gamma})$ in [strip transfer (1)](strip-transfer.md), for $0<\gamma\le1$.

If the source cut rate only holds on one positive-density strip, [strip transfer §3](strip-transfer.md) still gives this count in the full host by (3), without a restriction on output labels. With input $D_4(g)$ polynomially small only on one rectangle the same full-host implication follows from [local descent §1](local-descent.md). All conclusions are conditional necessary structures, with no deduction of a four-edge witness.

