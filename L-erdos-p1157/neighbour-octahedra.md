# Marked octahedra on a graph of negligible pairs

[PROOF, provisional hand proof] This checks the $m=4$ question of [the literature handoff](literature/for-p1157.md). The common-neighbour weight in [word repetitions (1)](word-repetitions.md) is sufficient **without any saturation hypothesis**. The resulting inverse statement is local to the support of the graph. The group in the inverse statement need not be abelian.

## 1. The count

Assume the half regime, $N=O(n^2)$ and $\mathbb E DK_3=o(1)$ for a symmetric simple label graph $D$. Let $B_h$ consist of the actual cells whose label lies in $D_h$. In this note rows are $X$, columns are $Z$ and entries are the labels in $Y$. For any mark $A\subseteq E$, let $q_A(\mathbf b)$ count ordered actual rectangles in $A$ with ordered labels $\mathbf b$ around the circuit. Repetitions are permitted. Put $q=q_E$,
$$
  w(\mathbf b)=n^{-1}\left|\bigcap_{i=1}^4D_{b_i}\right|,\qquad
  d_A=\mathbb E_h |A\cap B_h|/n^2
      =n^{-2}\sum_{e\in A}|D_{k(e)}|/n .
$$
Here $k(e)$ is the label. With $\operatorname{hom}$ denoting the raw part-respecting labelled count,
$$
 \sum_{\mathbf b}q_A(\mathbf b)w(\mathbf b)
      =\mathbb E_h\operatorname{hom}(C_4,A\cap B_h)
      \ \ge\ n^4 d_A^4 .                                         \tag{1}
$$
The equality holds rectangle by rectangle. At fixed $h$ take the squared common-column count summed over the two rows. Cauchy over the row pair and then the column degrees gives the fourth power of the edge density after division by $n^4$. Apply Jensen over $h$.

Write $\ell_n(\lambda)=n^{-4}\sum_{q\le\lambda n} q w$. By word repetitions, $\lim_{\lambda\downarrow0}\limsup_n\ell_n(\lambda)=0$. Consequently
$$
 \begin{split}
  \sum_{\mathbf b}q_A(\mathbf b)^2 w(\mathbf b)
      &\ge\lambda n^5\big(d_A^4-\ell_n(\lambda)\big)_+^2,\\
  \mathcal N_A=\sum_{\mathbf b}q_A(\mathbf b)^2
      &\ge\lambda n^5\big(d_A^4-\ell_n(\lambda)\big)_+^2 .          \tag{2}
 \end{split}
$$
Indeed at most $n^3/\lambda$ words have $q>\lambda n$, and (1) loses at most $n^4\ell_n(\lambda)$ when discarding the others. Apply weighted Cauchy on the remaining words. Equivalently the first sum in (2) is $\mathbb E_h\mathcal N_{A\cap B_h}$. In the unmarked case one can omit the square on the positive part by just using $q^2\ge\lambda n q$ on the retained words. A useful uniform estimate for marked multiplicities is
$$
     n^{-4}\sum_{q_A\le\alpha n}q_A w
                         \le\ell_n(\lambda)+\alpha/\lambda.       \tag{3}
$$

For $A=E$ the degrees of the label matchings are $n/2+o(n)$ in absolute mean by the half cuts. Hence $d_E=\frac12\mathbb E D+o(1)$. Any positive-density counterexample graph forces $\Omega(n^5)$ ordinary octahedra. More generally **every** dense mark on labels of degree at least $\delta n$ for fixed $\delta>0$ has this conclusion, uniformly for a fixed positive mark density. This applies on either side of local saturation after negligible degree exceptions. At the one-quarter endpoint it applies to every dense mark, since almost all labels have degree $(1/4+o(1))n$. Outside these hypotheses no such claim is made for unrelated marks.

There is also a version inside one moving neighbourhood. For every fixed $a>0$, outside any prescribed small fraction of the $h$, **all** marks $A_h\subseteq B_h$ of size at least $a n^2$ have $\mathcal N_{A_h}\ge c n^5$ for a common $c>0$ depending on the fraction and $a$. Indeed for fixed small $\lambda$, the mean over $h$ of the normalized mass of rectangles of $B_h$ with $q\le\lambda n$ is $\ell_n(\lambda)$. Use Markov to keep that mass below $a^4/2$ and apply the same Cauchy estimate without $w$ to each submark, using the ordinary fourth-power lower bound there. This does not yield one constant outside a vanishing fraction by that argument.

## 2. Definition and degeneracies

[Source check] In [Gowers–Long, Definition 1.7 and the following discussion](https://arxiv.org/pdf/1904.08732#page=7) the two rectangles have four equalities at corresponding corners. Traversing the corners in circuit order instead of column order permutes the same four slots in both copies. With the partial Latin operation $(x,z)\mapsto k(x,z)$ this gives precisely $\mathcal N_A$ in (2), including ordering. Their maximal count $n^5$ uses repetitions. In our notation the same bound follows from $q_A\le n$ by propagating from one row and $\sum q_A\le n^4$.

Even if all vertices must be distinct within each part, the loss is $O(n^4)$. A coincidence of two rows or two columns inside the first rectangle costs at most $n^3$ choices and at most $n$ copies, and likewise for the second. Equality of any two of the four labels costs at most $n^3$ first rectangles by the two-edge forest bound. A specified vertex shared across copies in the row or column part allows at most one second rectangle for each first rectangle by propagation. The four label identifications across copies are prescribed. These are all within-part coincidences.

## 3. What the inverse theorem supplies

[Source check] [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9) applies directly to the marked table in (2) whenever its count is at least $\varepsilon n^5$ for fixed $\varepsilon>0$. At each fixed integer $b$ it gives a subset of cells of density at least
$$
                         \kappa_b=\varepsilon^{\,b^{25b}}
$$
and separated vertex labels $\phi,\psi,\omega$ into a group with bi-invariant metric, possibly taking infinite distance, satisfying
$$
         d(\phi(x)\psi(z),\omega(k(x,z)))\le 1/b                  \tag{4}
$$
on the subset. Separation is within each of the three parts at scale one. See also their [construction from discs](https://arxiv.org/pdf/1904.08732#page=11) for the separation of distinct generators. Their Theorem 1.11 supplies the quadrangle condition on a dense subset. Neither gives a dense exact group subtable. In particular we cannot assume that one subset of fixed density works as $b$ grows.

For fixed $b$, a fixed lower graph degree and any fixed error allowance in $n^2$ units, one may cover the corresponding active cells except for this allowance by boundedly many disjoint pieces satisfying (4). Apply (2) to what remains while its mass exceeds the allowance. The positive lower bound on the density removed is uniform at these fixed parameters. The groups and labellings may differ between pieces.

[Scope] The 'poor' alternative of [prism overlap (6)](prism-overlap.md) is a different implication about the two signed centres. It uses uniform integrability of the squared $\sqrt n$-rescaled singular values of $g/n$ in addition to the half regime and quadratic count. No such integrability is used in (1)–(3). A single poor mark without a degree or overlap condition need not contradict (2). The weighted counting argument alone says nothing about either individual centre.

## 4. A sufficient metric condition at a fixed tolerance

[PROOF] Here is a precise extra condition that would suffice against $N=O(n^2)$. It isolates one role of the large abelian subgroup in [Solymosi, Theorem 6](https://arxiv.org/pdf/1309.0133#page=6), which counts configurations in dense subsets of **finite group tables**. We use only a dense-square count on a finite abelian parameter group. The ambient group below may be infinite and noncommutative.

Suppose a partial Latin table on parts of size $n$ satisfies (4) on a cell set $A_0$. Fix $r,\eta\ge0$ with
$$
              2r<1,\qquad 4r+2/b+\eta<1 .
$$
Let $H$ be a finite abelian group of order $m$. In the metric group take two lists $a_h,c_h$ indexed by $H$, each internally separated by more than $2r$. Require
$$
      d(a_h c_j, a_{h+d} c_{j-d})\le\eta\qquad (h,j,d\in H).       \tag{5}
$$
The same proof allows (5) to fail on $o(m^3)$ triples. Suppose there are at most $K n^2$ ordered pairs of centres $(L,R)$ and at least $\delta n^2 m^2$ distinct incidences
$$
 \begin{gathered}
   (L,R,x,z,h,j),\qquad (x,z)\in A_0,\qquad
   d(\phi(x),L a_h)\le r,\qquad d(\psi(z), c_j R)\le r .           \tag{6}
 \end{gathered}
$$
In counting these incidences require that **for fixed $(x,z,h,j)$ only one pair of centres is charged**. This condition is automatic if assigning one covering centre to each initial translated coordinate. For fixed $K,\delta>0$ and all sufficiently large $m$ these conditions give
$$
                              N\gg_{\delta,K} n^2 m.               \tag{7}
$$

Indeed each pair of centres defines a marked $H\times H$ board by the charged $(h,j)$. Each index specifies at most one vertex in its own part by separation of the vertex images and $2r<1$. Distinct such indices specify distinct vertices by list separation. At least $\delta n^2/2$ boards have density at least $\delta/(2K)$. Each contains $\gg_{\delta,K}m^3$ ordered squares on $h,h+d$ and $j,j-d$ with $d\ne0$.

For completeness the last count follows from the partite tetrahedron removal lemma. On four independent variables $u_{00},u_{10},u_{01},u_{11}\in H$ set
$$
           h=-u_{10}-u_{11},\quad j=u_{01}+u_{11},
              \quad d=u_{00}+u_{10}+u_{01}+u_{11}.
$$
Each mark $(h+\alpha d,j-\beta d)$ omits $u_{\alpha\beta}$. The diagonal $d=0$ gives at least $(\delta/(2K))m^3$ tetrahedra with disjoint triples, since the free choice of $u_{11}$ and the pair $h,j$ determine the four variables, and a face fixes the fourth variable on the diagonal. Removal gives $\gg_{\delta,K} m^4$ tetrahedra. Divide by the $m$ choices of $u_{11}$ and discard $O(m^2)$ zero steps.

On the opposite corners use (5), the common left and right translates and bi-invariance. Their output labels are at distance at most $4r+2/b+\eta<1$, hence equal. Thus the four cells span at most seven vertices. A specified ordered configuration has at most $m^2$ preimages by fixing $h,j$ at its first corner. These determine the charged centre pair, and the other row and column determine their indices. There are boundedly many orderings, proving (7).

For example it suffices to cover all $\phi(x)a_h^{-1}$ and $c_j^{-1}\psi(z)$ on the used vertices by two lists of balls of radius $r$ whose cardinalities have product at most $Kn^2$, with $|A_0|\ge\delta n^2$. No commutation of arbitrary ambient elements was used. The missing step is to produce sufficiently large lists with both (5) and (6) at comparable constants. Even a result requiring $b\ge b_0(\kappa)$ for a piece of density $\kappa$ would need compatibility with the actual $\kappa_b$ above. The density loss cannot be ignored. This is the scale issue in the earlier [attack log §§12.23–25](attack-log.md).

## 5. Checks and the fourth-label constants

[DATA] [Checks](code/check_codex_neighbour_octahedra.py) tested 168 small partial Latin tables with 5,964 tail bounds. They checked 91,736 injective and 554,557 degenerate ordered rectangle pairs against the four slot equalities, 18,700 face omissions in the abelian parameter construction and 5,922 translated squares with a noncommutative ambient group.

[Independent check] In [fourth lists §2](fourth-lists.md), the rectangle identity uses two independent probes and the actual matching operator, with the same ordering on its two diagonals. At fixed first symbol the single specified transition determines the second by uniqueness in a row of the partial Latin table. Thus the $1/n$ line estimate and the $1/n^3$ normalized marginal apply even after marking. The matrix divided by $n^2$ is a subprobability. The previous $g/8$ bound included a Markov deletion after a $g/4$ bound on heavy lines. A new global Cauchy estimate gives length at least $g^2 n/(16\tau_0)$ on at least $g/4$ of the triples. In the full estimate $g=\Delta^2$. The [finite tests](code/check_codex_fourth_lists.py) passed all 240 strengthened comparisons. The counterexamples in [the literature notes P1–P2](literature/negative-results.md) address the moment or operator constraints without this coupling.
