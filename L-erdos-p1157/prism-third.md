# Summing the three loads of a prism

[PROOF, provisional hand proof conditional on the local box transfer] Let $T$ be a partial Latin table on three parts $X,Y,Z$ each of size $m$. Let $m_\omega$ count triangles at tip $\omega$, including the degenerate representation by three copies of a cell. Write
$$
     P=m^{-4}\sum_\omega m_\omega^2 .
$$
There are absolute $\epsilon,\gamma>0$ such that at all sufficiently large orders,
$$
        P\ge 2/3-\epsilon
          \quad\Longrightarrow\quad
        \#\{\text{six-cell grids in }T\}\ge\gamma m^4.            \tag{1}
$$
This strengthens the prism application of [two-end overlap](two-end-overlap.md). It uses [box tip transfer (10)](ramsey/box-tip-transfer.md), which has a separate graph removal input. The mixed Gram assertion in two-end overlap is independent of that input. By [grid crosses (1)](ramsey/grid-crosses.md), the conclusion in (1) gives a single colour with cubic matched-rectangle counts in all three orientations for any fixed palette, with constants now depending on the palette. The same threshold works when $P$ is computed on an arbitrary sublist, by taking the full list for this proof.

**Update.** [Cyclic load](cyclic-load.md) and [three brackets §5](three-brackets.md) now give (1) at $1/2-\epsilon$, independently of this proof.

## 1. Conditional loads

Write $\mathcal T$ for the list of triangles. In one orientation a triangle consists of
$$
      (x,t,a),\quad (r,y,a),\quad (r,t,b)                       \tag{2}
$$
with outer triple $(x,y,b)$. This is an unordered triple of cells, indexed unambiguously by its three internal vertices $(r,t,a)$. It is the same list in all three orientations. The degenerate cases cost at most $m^2$. Use mass $m^{-3}$ per occurrence, denoting integration by $\int_{\mathcal T}$. Use mass $m^{-2}$ per cell, denoting integration by $\int_T$. Both measures have mass at most one. Set
$$
    g(t')=m_{\omega(t')}/m,\qquad
    \int_{\mathcal T}g=P,\qquad
    p_Z(e)=m^{-1}\sum_{t':\,e_Z(t')=e}g(t'),
$$
where $e_Z(t')$ is the unique cell of (2) in the role $(r,t,b)$, the cell bearing the outer $Z$ vertex. Define $p_X,p_Y$ by permutation. Each is at most one and has integral $P$. Put $p=(p_X+p_Y+p_Z)/3$.

Let $P_a$ interchange rows and columns according to the actual matching of $a$. For $i=(a,h)$ let $Q_i=P_h P_a$ and define a subtable $A_i^Z$ by retaining $e=(r,t,b)$ if
$$
                         (Q_i r,Q_i t,b)\in T .                  \tag{3}
$$
As always this requires definedness. The probability over uniform $a,h$ of retaining $e$ is **exactly** $p_Z(e)$. The first step determines $x=P_a t$ and $y=P_a r$. The second chooses a representation of $(x,y,b)$ using the common label $h$. This is a bijection even with repetitions. Use $A_i^X,A_i^Y$ in their own orientations as well. Choose uniformly one orientation and then a uniform pair in that orientation, writing $A$ for the random subtable. Thus $\Pr(e\in A)=p(e)$.

## 2. A first bound and equality conditions

Suppose along a sequence the number of grids is $o(m^4)$. Then
$$
                \mathbb E_A\int_{\mathcal T}g\,1_{\{t'\subset A\}}
                      =o(1).                                     \tag{4}
$$
Indeed, in [box tip transfer §§1–5](ramsey/box-tip-transfer.md) take source and target both $T$, with the two coordinate injections of (3). Repeat each of the $m^2$ indices $m$ times. Prescribing one row and its image allows at most $m$ original indices by fixing $a$ and recovering $h$. The repeated family therefore has load at most $m^2$ as required. Apply (10) of that note with the original host, dividing by $m^7$ and adding the negligible degenerate contribution. Do this separately in each orientation.

For $k=k_A(t')$ the number of the three positions belonging to $A$, use $k\le2+1_{\{k=3\}}$. The integral of $g$ against the three role tests is $\int_T(p_X+p_Y+p_Z)p$. Consequently
$$
         3P^2\le 3\int_T p^2
       =\mathbb E_A\int_{\mathcal T}g k\le 2P+o(1).                \tag{5}
$$
Thus $\limsup P\le 2/3$. Assume $P\to2/3$. Then $|T|=(1-o(1))m^2$, $p=2/3+o_{L^2}(1)$, and
$$
              \mathbb E_A\int_{\mathcal T}g\,1_{\{k\ne2\}}=o(1).  \tag{6}
$$
For the last assertion use (4) to remove $k=3$ before pricing the deficits at $k=0,1$.

## 3. A complementary subtable

For any $A$, let $d_A(v)$ be its degree at a vertex divided by $m$. For a uniform vertex $v$ on the union of the three parts, we have
$$
 \int_{\mathcal T}\binom{k}{2}=3\mathbb E_v d_A(v)^2+o(1)
$$
uniformly in $A$. At each choice of a shared part, two cells sharing the internal vertex determine the third by its remaining pair of internal vertices. Missing third positions cost at most $m(m^2-|T|)$ per part, by fixing that missing pair and then the shared vertex. Ordered choices of the two cells are used for their two specified roles. The formula includes repeated cells. Consequently
$$
\begin{split}
   4/3-o(1)&\le 3\mathbb E_{A,v} d_A(v)^2+o(1)\\
       &=\mathbb E_A\int_{\mathcal T}\binom{k}{2}\\
       &\le P+\mathbb E_A\int_{\mathcal T}(1-g) k+o(1)
        = 4/3+o(1).                                               \tag{7}
\end{split}
$$
The lower bound uses $\mathbb E d_A=P$. The upper uses (6) on $g$ and $\binom{k}{2}\le k$ on $1-g$. For the final equality $\int_{\mathcal T} k=3|A|/m^2+o(1)$ uniformly, again by near-fullness. Thus the mean squared degree deviation from $2/3$ tends to zero, and $k=1,2$ have vanishing $(1-g)$-weighted mass in expectation. Combining with (6) at $k=1$, choose one deterministic $A$ for which its complement $U=T\setminus A$ satisfies
$$
     \mathbb E_v |d_U(v)-1/3|=o(1),\qquad
     \int_{\mathcal T}1_{\{|t'\cap U|=2\}}=o(1).                  \tag{8}
$$
Here and below incidences within a triangle are counted with multiplicity.

## 4. Extracting the three classes

For a vertex $v$ and a different part $J$, let $N_J(v)$ be its neighbours in the projection of $U$. For any ordering $I,J,K$ of the parts, for all but $o(m^2)$ occupied pairs $i,j$ of $U$ on $I,J$ we have
$$
                       |N_K(i)\triangle N_K(j)|=o(m).            \tag{9}
$$
Indeed for $z\in N_K(i)\setminus N_K(j)$ the three pairs $ij,iz,jz$ give a triangle of (8) if $jz$ is present in $T$. Otherwise count it by one of the $o(m^2)$ holes and the remaining vertex. Sum, reverse the two parts, then take a slow tolerance. This proves (9).

We detail the elementary partition consequence. Restrict at first to vertices of normalized degree $1/3+o(1)$ having only $o(m)$ exceptions in (9) on both sides. Only $o(m)$ vertices are lost. Pick such a vertex $x$ on $X$. Set $B=N_Y(x), C=N_Z(x)$. By (9), all but $o(m)$ vertices $y$ in $B$ have $N_Z(y)$ within $o(m)$ of $C$. Choose one such typical $y$ and put $D=N_X(y)$. By (9) at $y$, all but $o(m)$ vertices in $C$ have $N_X(z)$ within $o(m)$ of $D$. Thus the $B,C$ and $D,C$ projections are full up to $o(m^2)$. So is $D,B$: all but $o(m)$ vertices in $B$ have a neighbour in $C$ typical for the preceding $N_X$ conclusion and good in (9) at their pair. Hence their $N_X$ is close to $D$. Each of $D,B,C$ has size $(1/3+o(1))m$. By the degree estimates in (8) all edges leaving these classes in their pair projections number $o(m^2)$.

Remove the three classes and repeat on the complements, with the original denominator $m$. The degrees of all but $o(m)$ remaining vertices still equal $m/3+o(m)$ into the remainders, and the same comparison (9) holds there by restriction. The argument yields three triples of classes with the last $o(m)$ vertices assigned arbitrarily. Give the parts tags $0,1,2$ in the order extracted on all three sides. In each pair projection membership in the shadow of $U$ agrees with equal tags up to $o(m^2)$ pairs.

## 5. The ambient ternary quotient

For every cell of $T$, the three pairwise tests of membership in the shadows of $U$ all agree, by linearity. Therefore, outside $o(m^2)$ cells, either the three tags coincide or they are all different. Equivalently, writing tags with bars,
$$
                        \bar x+\bar y+\bar z=0\quad\text{in }\mathbb F_3 .
$$
Delete the exceptions, obtaining $T'$. This changes $P$ by $o(1)$ since any one cell lies in at most $3m$ triangles, and changing a multiplicity by one costs at most $2m$ in the sum of squares. But at an outer triple $(x,y,b)$ represented in $T'$ the repeated label $a$ of (2) must satisfy
$$
                            \bar b=\bar x+\bar y+2\bar a .
$$
This fixes its tag uniquely. There is at most one representation per $a$, so every multiplicity is at most $(1/3+o(1))m$. Thus $P(T')\le1/3+o(1)$, a contradiction. This proves (1).

The argument uses local graph removal through (4). It gives no numerical choice of $\epsilon$. It does not assert a positive lower bound on $P$ in an arbitrary dense table.

[DATA] [Integer checks](code/check_codex_prism_third.py) on 11,875 boards, including all partial tables through order three, used 101,424 triangle records and 328,119 random-map outcomes (enumerated without sampling). They checked the three role identities, finite degree and missing-pair corrections and 20 exact ternary quotients. The uses of removal, asymptotic stability and the resulting absolute constants are hand arguments.
