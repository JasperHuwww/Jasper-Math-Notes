# Two systems of label groups with dense actual subtables

[PROOF, provisional hand proof] This combines the rank and correlation estimate of [label covers §2](label-covers.md) with a crossed trace after averaging the matching labels. It obtains growing subtables on the two sides at one common scale. There is no assumption of a pre-existing partition of the row or symbol part.

## 1. Statement

Use the half regime, $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Assume local saturation on $I\times J$, i.e. both densities are bounded below and $\mathbb E_{I\times J}D=1/2+o(1)$. Write $M(k,s)=2D(s,k)-1$ there and zero elsewhere, with $k\in J,s\in I$. All probability measures use full denominators. Take any band of $M$ starting at rank $r$ with energy bounded below by a positive constant. Such a choice exists by [common label bands (1)](common-label-bands.md), and $r\to\infty$, $r=o(n)$. Put $m=\lfloor n/r\rfloor$.

There are two collections $\mathcal I,\mathcal J$ of disjoint groups within $I,J$ respectively. Each consists of $\Theta(r)$ groups of size $\Theta(m)$, with the size constant within each collection. The following hold.

1. For the projections $P_I,P_J$ averaging on these groups and zero elsewhere,
$$
                            \|P_J M P_I\|_2^2\gg1.                 \tag{1}
$$
In particular on a positive proportion of group pairs the density of $D$ exceeds $1/2$ by a fixed amount, and on another positive proportion it falls below $1/2$ by a fixed amount.
2. On either side take **any** dense mark $B$ of actual cells labelled in the union of the groups. Write $B_C$ for its row-symbol graph at group $C$. Then
$$
         \sum_C \operatorname{hom}(C_4,B_C)\gg n^2 m^2.            \tag{2}
$$
This has the maximal order. In fact (2) also holds when one first keeps arbitrary subgroups of sizes at least a fixed proportion of the original size, provided the mark on their union remains dense.
3. At any fixed loss $\varepsilon n^2$, the marked cells can be covered up to that loss by $O_\varepsilon(r^2)$ edge-disjoint subtables, each using one label group and at most $O(m)$ rows and $O(m)$ symbols. Each has $\Omega_\varepsilon(m^2)$ edges and minimum degree $\Omega_\varepsilon(m)$ on its used vertices in each part. Within a group a row or symbol appears in $O_\varepsilon(1)$ subtables. After a further loss $\varepsilon n^2$ the subtables each have $O_\varepsilon(m^2)$ actual four-edge sets on at most seven vertices. These use the actual matching labels, with no identification inside a group.

Constants can depend on the sequence, the band lower bound and fixed positive mark densities. The row sets and symbol sets are local to the individual groups. The conclusions do not identify a common row partition, force half density in a subtable, or assert near equality of the neighbourhoods of all labels in a group.

## 2. Selecting the groups in succession

We first describe a selection rule for one index side. Suppose $Z$ is $M$ followed on the other axis by an orthogonal projection. For instance, for the $s$ side use $Z=P M$ with an orthogonal projection $P$ on the $k$ axis. Assume
$$
       \|Z\|_2^2\ge d,\qquad
       \operatorname{rank} Z\le C r,\qquad
       \|Z\|_{\rm op}\le C/\sqrt r                                 \tag{3}
$$
for fixed positive $d,C$. We claim that there are $\gg r$ disjoint groups of $\lfloor c n/r\rfloor$ indices each, for some fixed $c>0$, such that the average of the corresponding vectors of $Z$ over **any nonempty subset of any one group** has norm at least $\xi>0$. The constants can be fixed before further deletions.

Indeed every vector has norm at most one. A positive fraction of indices have norm at least $\sqrt{d/2}$. While half of this original fraction remains, restrict $Z$ to the remaining indices. Its pairing with $M$ is its squared norm, since the original projection acts on the other axis. Apply all cells (1) with a degree inverse as in label covers §3. When grouping $s$, take **entries $k$ and probe $s$** in label covers (3). When grouping $k$, transpose both $M,Z$ and take entries $s$ and probe $k$. In this orientation the columns of the restricted $Z$ have norm at most one. The omission of the negligible low-degree labels on the entry side costs $o(1)$ by Cauchy. We get $\gg n^2/r$ pairs of the surviving vectors with absolute inner product at least a fixed $\xi$. One unit direction therefore pairs with at least $c n/r$ vectors with the same sign at magnitude at least $\xi$. Remove a group of the stated size, and repeat. No future restriction of the group loses this one-direction bound.

First take $Z_I=M_{[r,2r)}$, the singular band on the two full axes. This is a left projection of $M$ and satisfies (3). Group the $s$ indices in $I$ by the rule. The resulting averaging projection $P_I$ gives
$$
          \|Z_I P_I\|_2^2=\langle M P_I,Z_I P_I\rangle\ge d_1>0 .
$$
Here $Z_I P_I$ has operator norm at most $1/\sqrt r$. The matrix $M P_I$ has rank $O(r)$. Delete from it its top $\lfloor c_1 r\rfloor$ singular terms with $c_1>0$ small enough. The removed pairing costs at most $\sqrt{c_1}$ by nuclear norm against operator norm. Thus the remainder $Z_J$ has norm bounded below and operator norm $O(1/\sqrt r)$. It is a **right** projection of $M$ since the nonzero right singular vectors of $M P_I$ lie in the range of $P_I$. Apply the same rule to the $k$ indices, obtaining $P_J$. As $\|P_J Z_J\|_2^2\gg1$ and the right space used is contained in the range of $P_I$, (1) follows.

On the selected rectangle the mean of $P_J M P_I$ tends to zero by the label cut, applied to the two unions of groups. Its absolute value is at most one. Thus (1) forces both signs with a fixed margin on positive mass. Equal group sizes give the assertion about the number of group pairs.

## 3. Averaging the inputs inside a group

We work on the $I$ side, writing $Z=Z_I$. The same proof with $Z_J$ transposed applies on the other. Let $B$ be the proposed mark. For fixed small $\eta>0$ keep labels of marked degree at least $\eta n$. Some fixed positive proportion of groups retain at least a fixed positive proportion of their labels, since the original mark was dense. In each such group keep a subset of a common size $l=\Theta(m)$, deleting the other groups entirely. Write $P$ for the orthogonal projection onto functions constant on these smaller groups and zero elsewhere. Denote the retained mark by $B_0$. Then
$$
 \langle ZP,M\rangle=\|ZP\|_2^2\gg1,\qquad
         \|ZP\|_{\rm op}\le C/\sqrt r .
$$
The first bound uses the uniform mean property of every subset from §2. Both row and column norms of $ZP$ are at most one. Indeed $Z_I$ is a singular band of a bounded matrix. On the other side $Z_J$ is a singular truncation of the bounded matrix $M P_I$. A singular truncation acts by orthogonal projection on either side, and subsequent group averaging preserves both bounds.

Lift $M$ with **entries $s$** on $B_0$, so $k$ is now the probe. Insert $n/\deg_{B_0}(s)\le1/\eta$ on the real cells to reproduce the pairing exactly, since $ZP$ vanishes outside the retained groups. By [all cells §1](all-cells.md), there are bounded tests $a(k,y),b(k,z),c(y,z)$ for which
$$
      \left|\mathbb E_{k,z} b(k,z)
            \langle a(k,\cdot), M_z^c P v_k\rangle\right|\gg1,      \tag{4}
$$
where $v_k=(ZP)(k,\cdot)$, and $M_z^c$ maps from the label part to rows by the actual matching of $B_0$ at $z$ with entry multiplier $c(y,z)$. Indeed the degree inverse is a bounded cell factor and the approximation error is paid against the lifted $ZP$ in $L^2$. The inserted $P$ in (4) fixes every input.

The crossed estimate of [comparison traces §2](comparison-traces.md) applies to $M_z^c P$, which are still contractions. The fourth inner-product moment of the input columns is $O(1/r)$ by (3), their norm bound and the Hilbert–Schmidt norm bound. Hence
$$
   \operatorname{tr} (T_P^4)\gg r,\qquad
    T_P=\mathbb E_{z,t} (P M_z^*M_t P)\otimes(P M_t^* M_z P),      \tag{5}
$$
using the unsigned $M_z$ of $B_0$. Indeed $P$ has nonnegative entries so absolute values of the signed trace expansion are bounded by the unsigned expansion. This step uses no angular condition on a smoothed table.

## 4. From the trace to actual rectangles

Use the orthonormal basis of normalized group indicators in the range of $P$. The compressed entry of $P M_z^* M_t P$ at groups $C,D$ counts rows having labels in $C,D$ at $z,t$ respectively, divided by $l$. Thus $T_P$ has nonnegative entries
$$
       (T_P)_{C_1 C_2,C_3 C_4}
             =\frac{N(C_1,C_3,C_4,C_2)}{n^2 l^2},                \tag{6}
$$
where $N$ counts ordered real rectangles with the first row in groups $C_1,C_3$ and the second in groups $C_4,C_2$, reading columns $z,t$. The sum of the entries is at most $n^2/l^2$. As the operator is symmetric and contractive, (5) gives a lower bound $\gg r$ on its squared Hilbert–Schmidt norm. Some entry is at least $c_2 l/n$ since $l=\Theta(n/r)$. Hence its numerator is $\gg n l^3$.

By Schatten Hölder around the four-cycle, a mixed count $N$ is at most the geometric mean of the four monochromatic rectangle counts in the participating groups. One can equivalently use two Cauchy steps on the cycle. Every single group has degree at most $l$ on both sides, hence at most $n l^3$ rectangles by propagating three steps. Thus some original group has $\gg n m^3$ rectangles. All constants hold for any marked sequence of a fixed positive lower density, by the subsequence criterion.

For the sum in (2), if it were $o(n^2 m^2)$ along a subsequence, remove all groups with count above $\delta_n n m^3$ for $\delta_n\downarrow0$ sufficiently slowly. Only $o(r)$ groups are removed, costing $o(n^2)$ cells. The conclusion of the preceding paragraph for this remaining mark is impossible. The upper bound follows from the same three-step degree bound on each group. This proves (2).

## 5. Extracting dense subtables

On any residual mark of density at least $\varepsilon$ take the group with many rectangles from §4. Some one cell is the first corner of $\gg_\varepsilon m^2$ rectangles since the group contains $O(nm)$ cells. Its column neighbours and row neighbours, together with the group of labels, thus support $\gg_\varepsilon m^2$ actual cells of the mark. Use at most the group size per axis. Repeated row or column costs only $O(m)$ of these completions. Peel vertices of degree below $c_\varepsilon m$ with $c_\varepsilon>0$ sufficiently small. Since the total number of vertices is $O(m)$, this still keeps a fixed positive fraction of the displayed count.

Remove those cells and continue until the residual has size below $\varepsilon n^2$. This gives the stated edge-disjoint cover. Within a group a row or symbol is incident to at most the group size in total, so it participates in at most $O_\varepsilon(1)$ of the peeled subtables. The sum of within-subtable four-edge counts is at most $N=O(n^2)$ by disjointness. Discarding subtables above a large fixed multiple of $m^2$ in that count costs at most another $\varepsilon n^2$ cells by their size bound. The order $m$ tends to infinity, so in particular each remaining subtable has subcubic count at its own scale.

It is possible to take the scale in §1 from any band of fixed positive energy. It is not possible here to choose the density of the extracted subtables in advance of the band lower bound. No claim is made about the relative distribution of the label graph inside each pair of groups.

## 6. Finite accounting

[DATA] [Group tests](code/check_codex_label_tiles.py) compared the two orders of counting in (6) on 81 boards, checked 5,137 mixed Hölder inequalities, 4,031 rooted subtable counts and 504 group projection identities. The fully occupied cyclic boards with equally sized cosets attain the three-step upper bound in every group. These tests do not verify the asymptotic analytic inputs.
