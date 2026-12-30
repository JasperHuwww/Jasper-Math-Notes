# An intrinsic rectangle test for partial Latin tables

[PROOF, provisional hand proof for independent audit] This transfers [group gap §1](group-gap.md) without a prior embedding or a completion. In particular we need neither an ambient full Latin table nor prior control of the order of a modelling group. The tests below are **additional conditions** on actual small arrays. No assertion that they hold on every dense partial table is made.

**Update.** [Row images](row-images.md) now removes the extra axis coverage and progression assumptions. For the intrinsic criterion it suffices to keep the prediction and both original overlapping shape tests in [domino groups §1](domino-groups.md). The earlier conditional arguments below remain valid.

## 1. Tests and consequence

Let a partial Latin table have parts $X,Y,Z$ of equal order $n$ and entries in $Z$. Rectangles are ordered and completely filled. Repeated rows or columns are allowed. For $a,b,u,v\in Z$ put
$$
     N(a,b,u,v)=\#\begin{pmatrix}a&u\\ b&v\end{pmatrix}.
$$
Assume the following on a sequence.

* The total number of mistakes of the best fourth-entry rule is $o(n^4)$, that is
$$
       \sum_{a,b,u}\left(\sum_v N(a,b,u,v)-\max_v N(a,b,u,v)\right)
                               =o(n^4).                          \tag{1}
$$
* For the two displayed shapes count all completely filled arrays with these four prescribed entries and any entries at the stars:
$$
          \begin{pmatrix}a&u&w\\ b&*&*\end{pmatrix},
 \qquad  \begin{pmatrix}a&u\\ b&*\\ c&*\end{pmatrix}.             \tag{2}
$$
Let $M$ denote either count on its four-letter key, of maximum $n$ since one row or column determines the array. Require the lower-tail condition
$$
      \lim_{\eta\downarrow0}\limsup_n
           \Pr_{\rm key}\{M<\eta n\}=0                            \tag{3}
$$
for each shape, with independent uniform letters. Thus one may first choose the tolerated exceptional proportion and only then the positive multiplicity threshold.
* Use either one of the following additional tests, separately for $X$ and $Y$.
  1. With that part as **entries** on the other two parts, the count for a filled two-by-two with any three entries prescribed and the remaining slot unrestricted satisfies (3) on uniform three-letter keys. No prediction is required on this axis.
  2. There is a fixed $\xi>0$ such that, after discarding $o(n)$ vertices of this part, any two remaining vertices have at least $\xi n$ common neighbours on the opposite input part. For $X$ these are common columns in $Y$.

Then it is impossible to have both density at least $1/2-o(1)$ and $o(n^3)$ four-sets on at most seven points. The conclusion also has the usual fixed-tolerance version. For example fix a positive $\eta$ and require all the applicable coverage tests to have count at least $\eta n$ outside at most a fraction $\delta$ of keys, and at most $\delta n^4$ prediction mistakes. For the second option take a fixed $\xi$ and permit $\delta n$ deletions. Some $\delta>0$ then suffices for a strict half gap with cubic supersaturation by contradiction along decreasing tolerances.

There is also a full-host application. If a sequence of full Latin tables has $(1-o(1))n^5$ pairs of rectangles with equal corresponding entries, then every mark of density at least $1/2-\epsilon$ has $\Omega(n^3)$ four-sets for some absolute $\epsilon>0$. We apply the reconstruction to the **host** in that case, not to the mark.

## 2. From the two shapes to permutations

Assume the contrary in the partial case, so all three cuts are half by [half cap](half-cap.md). For the reconstruction in the full case use density one instead throughout. Choose a maximizing prediction $T_{ab}(u)$ in (1). Discard rectangles failing this rule in any of the four positions by reflecting the rows and columns. This costs $o(n^4)$. On the good rectangles any three entries determine the fourth. In particular for given $a,b$, the pairs $u,v$ in good rectangles form a partial bijection. Complete this to a permutation $T_{ab}$, changing the initial rule if necessary off the good rectangles. Also for given $a,u$, the map $b\mapsto v$ on such rectangles is injective.

For a uniform triple $a,b,u$ a good rectangle exists with probability $1-o(1)$. Indeed extend by a free fourth letter in the first shape of (2). Arrays with a bad constituent cost $o(n^5)$ as each rectangle has at most $n$ choices of extra column. Then (3) implies existence with an $o(1)$ exceptional fraction of keys, first using any fixed $\eta$ and then taking $\eta$ small. The same argument applies when *all three* constituent rectangles have to be good in either shape, including the pair of nonconsecutive rows or columns. We obtain
$$
 \begin{split}
 T_{u,T_{ab}(u)}(w)&=T_{ab}(w)
                  &&\text{for almost all }a,b,u,w,\\
 T_{bc} T_{ab}(u)&=T_{ac}(u)
                  &&\text{for almost all }a,b,c,u.                \tag{4}
 \end{split}
$$
All letters within each line are independently uniform except the indicated values of maps. The first equality compares the first and second columns as starting columns. The second follows down the three rows.

Let $d$ denote normalized Hamming distance on permutations. Fix a common $o\in Z$ used for $a$ in the second identity and $u$ in the first. We may choose it so that for $P_i=T_{oi}$,
$$
 \mathbb E_{i,j} d(T_{ij},P_j P_i^{-1})=o(1),\qquad
 \mathbb E_{i,j} d(T_{ij},P_{T_{ij}(o)})=o(1).                    \tag{5}
$$
Moreover for this choice almost every $(i,w)$ admits a good rectangle with key $o,i,w$. All three choices follow by averaging a sum of nonnegative errors. Discard $o(n)$ indices $i$ so every remaining $i$ has that property for all but $o(n)$ letters $w$ uniformly. Distinct remaining $P_i,P_j$ are at distance $1-o(1)$ by the injectivity at fixed $o,w$. In the second part of (5), the index $T_{ij}(o)$ avoids the discarded list up to negligible probability, since for almost all $(i,j)$ the triple $i,j,o$ has a good rectangle and the map $j\mapsto T_{ij}(o)$ is then injective at fixed $i$. Include this fourth error when choosing $o$.

## 3. Rounding differences to an actual finite group

Here are details of the stability step. They use the bi-invariant Hamming metric. After discarding another $o(n)$ indices, keep a list $\mathcal A$ of $n-o(n)$ permutations such that for every $P\in\mathcal A$, left multiplication by $P$ takes all but $o(n)$ of $\mathcal A^{-1}$ to within $\epsilon_n=o(1)$ of $\mathcal A$, with uniform errors. Indeed apply (5) and Markov before the last deletion. Deleting outputs costs at most one preimage per removed point by separation. The resulting approximate correspondence is injective on its domain. Thus multiplication by $P^{-1}$ also takes almost all of $\mathcal A$ to within $\epsilon_n$ of $\mathcal A^{-1}$.

Set $\mathcal B=\mathcal A\mathcal A^{-1}$. Every $B\in\mathcal B$ takes almost all of $\mathcal A$ to within $2\epsilon_n$ of $\mathcal A$. For any two such elements, compare their images at one common good argument. Their distance is either $\le4\epsilon_n$ or $\ge1-o(1)$, uniformly. Hence the small-distance relation is an equivalence relation for large orders. Every product $BC$ carries almost all of $\mathcal A$ within $4\epsilon_n$ of $\mathcal A$, by the same injectivity in the intermediate choice. Thus it is within $4\epsilon_n$ of some member $D$ of $\mathcal B$, using one such input and its rounded output. Define $[B][C]=[D]$. The choice of representatives and rounding cannot affect the class by the distance dichotomy. Both associations of a triple product lie within $8\epsilon_n$ of the actual product if their intermediate representatives are taken from the indicated roundings. The identity and inverse are inherited since $\mathcal B$ is symmetric and contains the identity. This gives a finite group $\Gamma$.

Its order is $(1+o(1))n$. For the lower bound fix $P_*\in\mathcal A$ and use the distinct classes of $P_iP_*^{-1}$. For the upper bound count pairs of a class representative and a good input in $\mathcal A$. A prescribed input and rounded output determine the class by separation. Thus $|\Gamma|(|\mathcal A|-o(n))\le|\mathcal A|^2$. Write $\gamma_i=[P_iP_*^{-1}]$, defining arbitrary values at the discarded indices. Then $\gamma_j\gamma_i^{-1}=[P_jP_i^{-1}]$ on retained indices.

## 4. Recovering the vertex maps

On all but $o(n^4)$ filled rectangles we have
$$
                       \gamma_b\gamma_a^{-1}
                            =\gamma_v\gamma_u^{-1}.                \tag{6}
$$
In fact the first identity in (4) makes $T_{ab},T_{uv}$ close in mean Hamming distance on the good rectangles. Each triple of prescribed entries has at most $n$ realizations, by choosing the starting row. Each pair of prescribed entries has at most $n^2$ realizations. Thus (5) transfers to both pairs and exceptional letters can be removed. Now use the distance dichotomy in §3.

Each typical pair of rows has $(p^2+o(1))n$ common columns and each typical triple has $(p^3+o(1))n$, with $p=1/2$ or $1$. These follow from the cut by first and second moments of the common neighbourhood, replacing the edges of the fixed simple bipartite graph in turn. Thus for almost every ordered row pair $x,x'$ the difference
$\gamma_{L(x',y)}\gamma_{L(x,y)}^{-1}$ is constant on almost all its common columns by (6). Denote a plurality by $D_{x,x'}$ and use arbitrary defaults. At almost every row triple these values compose, since on almost every common column they can all be read simultaneously. To see the exception bound each erroneous pair-column incidence extends at most $n$ times. Fix a typical first row $r$ in this composition. With $\alpha_x=D_{r,x}$ we have $D_{x,x'}=\alpha_{x'}\alpha_x^{-1}$ on almost all pairs. Hence by the same plurality argument on each column, using the typical column degree,
$$
                  \alpha_x\beta_y=\gamma_{L(x,y)}
                    \quad\text{on all but }o(n^2)\text{ filled cells}.       \tag{7}
$$
Discard cells with a discarded letter, and errors in (7). Keep vertices with degree $(p+o(1))n$ uniformly in this restriction, losing only $o(n)$ vertices per part by the degree cuts. Removing their incident cells loses at most $o(n)$ cells at any remaining vertex by Latin injectivity. On what remains the output map is injective. The row map and the column map have multiplicity at most two, since common images have disjoint neighbourhoods. In the full case they are already injective, as they are for any axis with the second option in §1. It is not enough for this step to know that **almost all pairs** have a common neighbour.

## 5. Ruling out identifications by coverage on the other axes

Suppose we use the first option of §1 on $X$. Set $A=\{\alpha_x:x\text{ retained}\}\subset\Gamma$, so $|A|\ge(1/2-o(1))n$. Read a rectangle with $Y,Z$ as arguments and $X$ as entries. By (7) an entry there has image $\gamma_z\beta_y^{-1}$. Thus three of its images determine the fourth by a product of the form $a b^{-1} c$ up to ordering of the first and last. The discarded incidences affect $o(n^4)$ rectangles, since any cell belongs to at most $4n^2$ ordered rectangles. By (3) for this axis almost every ordered triple of rows has a surviving rectangle with the prescribed three entries. Taking one preimage per member of $A$ gives
$$
                \Pr_{a,b,c\in A}(a b^{-1} c\notin A)=o(1).        \tag{8}
$$

For clarity, (8) puts $A$ within $o(n)$ edits of a coset of an actual subgroup. Write $d_A(g)=|gA\triangle A|/|A|$. Its mean on $ab^{-1}$ tends to zero. Fix a typical $b$ and discard $o(n)$ elements to get $A_0\subseteq A$ with $d_A(ab^{-1})=o(1)$ uniformly there. Then $d_A$ is uniformly small on $U=A_0 A_0^{-1}$ by the triangle inequality. If it is small at any $g$, then $g A_0\cap A_0\ne\varnothing$ and $g\in U$. Thus $U$ is closed under products and is a subgroup. The set $A_0$ lies in one right coset of $U$. Since $\sum_g|gA\cap A|=|A|^2$, we also have $|U|\le(1+o(1))|A|$. This proves the assertion.

If $U$ is proper it has bounded index, and at almost all retained cells $\gamma_z\in U a_0\beta_y$ for one $a_0\in A_0$. Choose a positive fraction of columns for which the indicated right coset is fixed. A positive fraction of symbols lie outside it by near-bijectivity of $\gamma$. This contradicts the half cut on $YZ$. Thus $U=\Gamma$, $|A|=(1-o(1))n$, and deleting $o(n)$ rows makes $\alpha$ injective. The column argument is identical after transposing the table and inverting the three maps to reverse the multiplication order.

It follows that, losing $o(n^2)$ cells, we have an actual subfamily of a group table of order $(1+o(1))n$ under three injections. The strict half gap in [group gap](group-gap.md) gives the contradiction. In the full-host application the rectangle multiplicities have sum $n^4$ and are at most $n$. On each key $\sum_v N=n$, so $\sum_v N^2\le n\max_v N$. A pair count $(1-o(1))n^5$ therefore implies (1), and the coverages hold with $M=n$. Apply (7) to the host before restricting the mark. This proves both conclusions.

## 6. What remains

One can use just the two tests in (2) if one is willing to allow vertex maps of multiplicity two at (7). Removing that loss by §5 needs the further coverage or common-neighbour test. The sharp half cut by itself controls common neighbours only in probability. Nor does positive ordinary octahedron density give (1) by this argument. The proof does not give a four-edge result at arbitrary fixed positive density.

[DATA] [Rectangle checker](code/check_codex_domino_groups.py) passed on 66 tables, including noncommutative group and nongroup examples. Counts include 991,402 horizontal and 992,060 vertical tests, 6,912 reconstructed keys and 778,752 differences. The same checker exercises the balanced character argument of [group gap §4](group-gap.md) on 5,832 class equations and 75 cosets, and the subgroup test on 1,341 subsets. These are finite checks only.

**Update.** [Pointed rows](pointed-rows.md) supplies a different sufficient condition in place of both additional tests. It suffices that every fixed positive-density subset of the reconstructed groups has a positive uniform three-term progression count. No such input for arbitrary groups is assumed.
