# Repeated subtables on a fixed alphabet

[PROOF, provisional hand proof] Only one odd orientation is needed. There is no Gram or degree hypothesis. The signs in this note are on one common real board $P$, and (1) of [return cycles](return-cycles.md) is required exactly on every pair of distinct occupied positions with the same label. Matched signs have modulus one. Write $Z$ for the number of zero entries of $P$.

## 1. An elementary obstruction on a full square

On the occupied positions of a partial Latin table make a graph joining the two crossed positions of two distinct entries with the same label whenever both crosses are occupied. Call this the switch graph here. On a full square of order $b\ge3$ **every component contains an odd cycle**.

Indeed let a real function $D$ on positions change sign on each edge. For each permutation $\pi_i$ from rows to columns belonging to a label $i$,
$$
                   D_{x,\pi_i u}=-D_{u,\pi_i x}\quad(x\ne u).
$$
Sum over $i$. The row sums at any two distinct rows are opposite, hence zero since $b\ge3$. The column sums vanish by the same argument. Now for fixed $i,x$, adding the sum in row $x$ to the sum in column $\pi_i x$ gives $2D_{x,\pi_i x}=0$. This forces $D=0$, so no component is bipartite. At order two the graph is a matching.

## 2. Two copies

Suppose a fixed signed pattern has two copies on disjoint row sets and disjoint column sets with **the same actual label at each pattern entry**. Allow row and column switches of signs when identifying a copy. These switches can be made on the ambient board simultaneously and preserve (1).

First suppose the signs of both copies agree with $H$ on pattern entries. Write $E$ for the block on first rows and second columns and $E'$ for the block on second rows and first columns in the respective pattern coordinates. Comparing the two copies of each entry gives $E'=-E$ at pattern positions. For a switch using matched $(x,j),(u,v)$ and crossed $(x,v),(u,j)$, all in the pattern, comparing across copies now gives
$$
          E_{xv}=H_{xj} H_{uv} E_{uj}.
$$
By the internal odd product, $D=E H$ (entrywise) changes sign at the two crosses. Thus $E,E'$ vanish on every nonbipartite component. For a full pattern with $b\ge3$ both **entire** off-diagonal blocks vanish.

For clarity, arbitrary extra sign changes on individual labels need care. Suppose the signs of the second copy are $\eta_i H$ on label $i$. On an entry of label $k$ the relation is now $E'=-\eta_k E$. Thus on a switch with matched label $i$ and second cross of label $k$ the equation becomes $D_{xv}=-\eta_i\eta_k D_{uj}$. We use only exact sign agreement after row and column switches in the counting bound below.

## 3. Fixed alphabet

Fix $b\ge3$ actual labels. All full subtables on those labels have disjoint row sets and disjoint column sets, counting each set of positions once. Indeed one common row determines the same $b$ columns and even one common column determines the rows. For each subtable choose row and column numberings, making the first matching diagonal. There are at most
$$
                 T_b=(b!)^{b-1}2^{(b-1)^2}
$$
signed types since one can switch the first row and column to be positive. If $s_i$ copies have type $i$ then $b^2\sum_i s_i(s_i-1)\le Z$ by §2. Hence their total number of rows satisfies
$$
               b\sum_i s_i\le bT_b+\sqrt{T_b Z}.                  \tag{1}
$$
This is uniform in the chosen alphabet. With $Z=o(m^2)$, any fixed number of specified lists of a near-full quotient therefore has vanishing row mass on full subtables on that alphabet. For $Z=0$ the bound is independent of the ambient order. At order two the conclusion fails even on a full sign board.

The proof also works on general fixed partial patterns when one switch component contains an odd cycle. For each type with $s$ disjoint copies use just one position of that component to charge $s(s-1)$ distinct zeros. In particular with $Z=o(m^2)$ there cannot be linearly many pairwise disjoint copies using the same actual labels. If the pattern is connected as a bipartite graph of rows and columns, each prescribed image of a prescribed vertex determines the whole copy by following the prescribed labels. Hence a greedy disjoint selection loses at most a constant factor and there are $o(m)$ copies in total. For a full square this statement uses the ordered alphabet throughout. It makes no claim that the sum over growing alphabets is negligible.

## 4. A sharper order-four test

For four fixed labels, on any full order-four subtable the three relative permutations with respect to the first are precisely the three fixed-point-free involutions on four letters. Indeed the board inside the subtable is Hadamard, by summing the four odd matching identities. The length bound in [odd matching cycles §2](odd-matching-cycles.md) excludes length four, and the permutations are derangements. Normalize the reference to the positive diagonal. The three other signed matrices $A,B,C$ in label order are skew orthogonal, since their relative two-cycle products are negative. Each relative pair also has only transpositions, so the three anticommute. The product $ABC$ is diagonal by the unsigned action. It commutes with the three matrices, hence is a constant $\chi I$ by transitivity, where $\chi=\pm1$.

Between two different copies, again normalize both reference lists to the positive diagonal. For their cross block $E$, comparison at the reference gives $E'=-E^\top$. Each other matching with signed matrices $A,A'$ in the two copies gives $E A'^\top=A E$ by (1). Multiplying these three intertwining equations in the same order gives $\chi E=-\chi' E$. Consequently even without identifying the two signed types, copies with equal $\chi$ force a full zero block between them. We can replace $T_4$ by **two** in (1). In particular there are at most two such subtables when $Z=0$.

The bound of two is attained on the binary order-eight example of [real shadow inertia §6](real-shadow-inertia.md), by taking the four labels of a two-dimensional subspace. The same calculation works in larger binary translation patterns with many generators only when the required products are scalar. It does not impose binary addition on general Latin tables.

## 5. Only one closing entry is needed, even without transpositions

Fix **three** lists $o,a,b$, with $a,b$ different and different from $o$. Number columns so that $o$ is the positive diagonal on its domain, without imposing anything at its holes. Consider a starting letter $x$ with entries
$$
\begin{array}{c|c}
 \text{label}&(\text{row},\text{column})\\ \hline
 o &(r,r),(s,s)\\
 a &(x,r),(s,u)\\
 b &(x,s),(r,u)\\
 d &(x,u).
\end{array}                                                       \tag{2}
$$
In particular $r,s$ are the images of $x$ and $u$ is their common next image in the two orders. Only the single entry of the fourth list is required. The label $d$ is allowed to equal $o$. The four maps from valid starts to $x,r,s,u$ respectively are injective. For $r,s$ this is immediate and for $u$ use composition. In particular $d$ is determined by the start.

Let $n_d$ count these starts according to their closing label and let $n_*=\sum_d n_d$. Then
$$
                    \boxed{\sum_d n_d^2\le 8 n_*+2Z.}           \tag{3}
$$
More precisely each $n_d\le8$ on a sign board. At $Z=o(m^2)$ even a single fixed closing label can account for only $o(m)$ starts. When $d=o$ and $u=x$ this tests the common return of the two opposite paths.

**Proof.** Write $c_x=P_{xu}P_{xr}P_{ru}$, a unit sign. The same product through $s$ is $-c_x$. Indeed the two comparisons at $a,b$ read
$$
 P_{xu}=-P_{xr}P_{su}P_{sr}=-P_{xs}P_{ru}P_{rs},
$$
where $P_{sr}=-P_{rs}$ by $o$, and all the factors are units since $P_{xu}$ is a unit. Compare two different starts with the same $d$. When $x\ne s'$, $r\ne s'$ and $r\ne x'$, use $a,o,b$ successively to obtain
$$
 P_{xu'}=-P_{xr}P_{s'u'}P_{s'r}
        = P_{xr}P_{s'u'}P_{rs'}
        =-P_{xr}P_{s'u'}P_{ru}P_{x's'} P_{x'u}.
$$
The direct comparison at $d$ gives $P_{xu'}=-P_{xu}P_{x'u'} P_{x'u}$. If $c_x=c_{x'}$ these give opposite coefficients and force both entries to vanish.

For each start, at most four choices of the other start are lost to equality or one of the three exceptional positions. Every remaining same-sign comparison costs a distinct zero at $(x,u')$, by injectivity even across labels. The number of ordered comparisons including the equal starts within $(d,c)$ classes is at least $\sum_d n_d^2/2$. This proves (3). When $Z=0$ each class has at most four members, proving the pointwise claim. The two order-four subtables in §4 give eight starts with the same $d$ in the order-eight example. Thus the absolute constant on a full sign board is sharp.

Equivalently, on any positive fraction of starts where the two paths agree and the closing entry exists, their closing label has collision probability $O(1/m+Z/m^2)$ under independent uniform choices from those starts. On a near-full quotient one may disregard $o(m)$ defects in the three lists, but a missing closing position can be correlated with the paths. No availability at such a position follows just from ambient density.

## 6. Inverse comparison

On a full table normalized at $o$ as in §5, let $\pi,\sigma$ denote the permutations at any two other distinct labels. Put $D=\{x:\sigma\pi x=x\}$. Then $\pi(D)=\{x:\pi\sigma x=x\}$. The intersection consists of starts in (2) with closing label $o$. In fact this special closing label is impossible even once. Indeed $u=x$ and the three reference entries at $x,r,s$ give $P_{xr}P_{ru}=P_{xs}P_{su}=-1$ by skewness, whereas the two products in §5 are opposite. Therefore
$$
      2|D|\le m,\qquad D\cap\pi(D)=\varnothing.
$$
This bounds the agreement of $\sigma$ with $\pi^{-1}$ by $m/2$. In fact no directed successor pair of $\pi$ has both ends in $D$. With $o(m)$ holes on each of $o,a,b$, the two bounds become $m/2+o(m)$ and $o(m)$ for arbitrary completions, regardless of $Z$. A failure at the diagonal closing entry in this case costs at most the number of holes of $o$ since $u=x$. The other failures are bounded by a constant times the sum of holes since each intermediate letter is a permutation of the start. In particular approximate inversion of two distinct relative lists is excluded. No conclusion here requires a second signing.
