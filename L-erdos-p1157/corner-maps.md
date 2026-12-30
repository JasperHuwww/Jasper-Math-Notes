# Matched corners force reciprocal occupied crosses at any density

[PROOF, provisional hand proof] This gives a direct alternative to passing through the joint moment of [joint box labels (9)](ramsey/joint-box-labels.md), [grid transfer](ramsey/grid-transfer.md) and [grid crosses](ramsey/grid-crosses.md). It strengthens the upper tail of [chart corners](chart-corners.md) to one sign of the angle bound. An application is a two-order version of the metric group question.

## 1. A four-partite lemma

Let $A$ be any partial Latin table of order $n$, written $L(x,v)=i$ on the row-symbol projection with labels as entries. Define $C(A)$ by counting ordered pairs of different cells $(x,v),(p,z)$ of the same label whose two crosses $(p,v),(x,z)$ both lie in the domain of $A$.

Let $a$ be a uniform index in an arbitrary nonempty finite set $\mathcal I$. For each index take partial injections $f_a,g_a,h_a$ on the rows, symbols and labels respectively. Let $S_a$ be the set of cells $(x,v,i)$ of $A$ with
$$
          L(f_a x,v)=L(x,g_a v)=h_a i.                            \tag{1}
$$
All evaluations are required. Assume for a fixed $K$
$$
                \max_{x,y}\Pr_a(f_a x=y)\le K/n.                 \tag{2}
$$
One may instead have the corresponding bound for $g$ or $h$. Then
$$
      \mathbb E_a |S_a|\ge\delta n^2
               \quad\Longrightarrow\quad C(A)\ge c_{\delta,K} n^3 \tag{3}
$$
for all sufficiently large $n$. In particular the table inside the conclusion can be just the common mark. Each unordered set of the four triples has boundedly many descriptions, and the four triples span at most seven vertices. Indeed the pair supplies two rows, two symbols and the common label, and the crosses supply at most two further labels.

Take independent parts $a,y,j,w$ with orders $|\mathcal I|,n,n,n$. Define five partial quantities, using $L$ in the actual table:
$$
 x=f_a^{-1}y,\quad z=g_a^{-1} w,\quad i=h_a^{-1}j,\qquad
                   L(y,v)=j,\quad L(p,w)=j .
$$
Use the four faces below, requiring definedness of the expressions used on each.

| Omitted part | Test |
|---|---|
| $a$ | $(p,v)$ is in the domain |
| $y$ | $L(p,z)=i$ |
| $j$ | $(x,z)$ is in the domain |
| $w$ | $L(x,v)=i$ |

Every source in (1) gives a distinct diagonal tetrahedron by taking $y=f_a x,\ j=h_a i,\ w=g_a v$. On it $x=p$ and $z=v$. Any face containing $a$ determines the missing part on these diagonals. In detail, when $y$ is missing use $p$ and $f_a$, when $j$ is missing use $x,z$ and $h_a$, and when $w$ is missing use $v$ and $g_a$. On the remaining face $y,j,w$ recover $p,v$ and the label $L(p,v)$. Any of the three allowed load bounds gives at most $K|\mathcal I|/n$ completions. Thus deleting a vanishing fraction of each face space cannot kill all $\delta|\mathcal I| n^2$ diagonals.

By the [partite hypergraph removal lemma](https://arxiv.org/pdf/math/0503572#page=6), as used in [record projections §2](record-projections.md), there are $\gg_{\delta,K}|\mathcal I| n^3$ full tetrahedra. At fixed $a$, every tetrahedron gives a counted pair or a coincidence. The ordered pair uniquely recovers $y,w,j$ using the three maps. There are at most $n^2$ coincidences per $a$. This proves (3). No conditioning error such as a factor $|\mathcal I|/n$ remains.

## 2. A test with a list of symbol pairs

Suppose now that $C(A)=o(n^3)$. Consider any set of corners
$$
         L(x,v)=L(p,w)=i,\qquad L(p,v)=l                          \tag{4}
$$
split into at most $K n$ classes. In a class the row pairs $(p,x)$ and the label pairs $(l,i)$ lie in partial matchings. Assume that each ordered row pair appears in at most $K$ classes. Let $h_a(v,w)$ count occurrences in each class. Then
$$
                      \sum_{a,v,w}h_a(v,w)^2=o(n^4).              \tag{5}
$$
Indeed, the sum of all loads is at most $n^3$ and each load is at most $n$. If (5) failed we could retain $\Omega(n^3)$ corners with loads at least $\xi n$ for fixed $\xi>0$. At fixed $a$ either individual symbol has load at most $n$ since $p$ determines $x$ and one symbol then determines the corner. Thus the retained pairs $(v,w)$ have maximum degree $1/\xi$ on either side. Use a bounded number of matching colours by greedy edge colouring, assigning all occurrences of a pair the same colour. After splitting by colour use source $(p,v,l)$ in (1), with $f:p\mapsto x,\ g:v\mapsto w,\ h:l\mapsto i$. Pad the new index set with empty indices to order $\lceil K' n\rceil$ for fixed sufficiently large $K'$. This retains positive mean source density and gives (2). The resulting contradiction proves (5).

This applies in particular to the classes in chart corners §2 without discarding any double negatives, or even testing the cross $(x,w)$. The upper half of chart corners (5) thus uses no half-density hypothesis. There is also no requirement of approximate group coordinates in the combinatorial version (5).

## 3. Two descriptions of a dense table

Assume a group with bi-invariant metric and
$$
       \operatorname{dist}(Y_i,X_x Z_v)\le\eta,\qquad
       \operatorname{dist}(Y_i,U_v V_x)\le\nu
                                  \qquad(L(x,v)=i).               \tag{6}
$$
Suppose at least one of $X,Y,Z$ has separation at least one, and both errors are at most $\varepsilon<1/12$. The two remaining axes and the last two lists $U,V$ need no separation hypothesis. If $|A|\ge\delta n^2$, then
$$
                               C(A)\gg_\delta n^3.                \tag{7}
$$
This strengthens [opposite products §§1–3](opposite-products.md) without a half-density hypothesis. We give the direct proof including the constants.

**Separation.** If the separated list is $X$ or $Z$, first use the following restriction. Choose an input vertex on the opposite axis so that the labels incident there retain positive cell mass. This is possible by Cauchy on the label degrees, as in opposite products §2. Use **all** cells on those labels. Their $Y$ coordinates have separation at least $1-2\varepsilon$. If $Y$ was originally separated no restriction is needed. Now choose a column so that restricting to rows used there retains positive density by the same argument. The $X$ coordinates of retained rows have separation at least $1-4\varepsilon$, by the first product. Next choose a row so that restricting to columns used there retains positive density. Their $U$ coordinates have separation at least $1-4\varepsilon$ by the second product. All three lower bounds exceed $8\varepsilon$. Write $A_0$ for the final mark.

**Averaging centres.** Count all corners (4) in $A_0$. There are $\Omega_\delta(n^3)$ by the graph triangle argument of chart corners §1. At such a corner put $d=Y_iY_l^{-1}$. Then
$$
   \operatorname{dist}(X_x X_p^{-1},d)\le 2\eta,\qquad
   \operatorname{dist}(U_w U_v^{-1},d)\le 2\nu .                   \tag{8}
$$
Take the index to be any ordered pair $(x_0,p_0)$ of retained rows, padded by empty indices to $n^2$. Its centre is $d_0=X_{x_0}X_{p_0}^{-1}$. Define $f:p\mapsto x$, $g:v\mapsto w$, $h:l\mapsto i$ by requiring the corresponding quotients in (8) and $d$ itself to be within $4\varepsilon,4\varepsilon,2\varepsilon$ of $d_0$ respectively. Each rule defines a partial injection by the separations. The probability of a fixed $f$-hit is at most $1/n$ since $p_0$ determines at most one $x_0$ within the specified tolerance.

Write $m(i,l)$ for the corner counts at each ordered label pair. Each corner contributes the source $(p,v,l)$ to (1) at all $m(i,l)$ centres obtained from corners at that pair. Indeed (8) gives the tolerances, and the centre indices are distinct since the two rows and the labels determine the corner. At a fixed index the source determines the corner. Hence
$$
             \sum_a |S_a|\ge\sum_{i,l}m(i,l)^2\gg_\delta n^4
$$
by Cauchy. Apply (3) on $A_0$ to prove (7).

Consequently any fixed finite colouring of a dense separated metric piece in an **abelian** group at this precision has a colour with $\Omega(n^3)$ reciprocal occupied crosses in every orientation. Choose a densest colour and permute the coordinates of the approximate equation, taking inverses as needed. This recovers the four-edge case of the abelian conclusions in [metric](ramsey/metric.tex) with a fixed tolerance for all positive densities. There is no bound on the cardinality of the ambient group. Equation (7) itself allows noncommuting coordinates with the specified second description. It does not apply to a second description with unrelated $Y$ coordinates, in particular one with all labels inverted.

## 4. A limitation

With just the first description in (6), the transformation from $v$ to $w$ at fixed left quotient can still depend on the row. For example in the exact operation $L(x,v)=x v$, fixing $p x^{-1}=d$ gives $w=x^{-1}d^{-1}xv$. It is the multiplicity of the same $w$ in this family, rather than the number of row pairs with the same $d$, which is used in (5). The lower half of chart corners (5) still uses the double negatives.

## 5. Direct grid count

The hypotheses (1)–(2) also give $\Omega_{\delta,K}(n^4)$ ordinary grids. This is the layout of [joint box labels §2](ramsey/joint-box-labels.md), now obtained directly from the maps. Remove from $S_a$ all sources for which $f_a x=x$. On a source this is equivalent to either of $g_a v=v$ and $h_a i=i$ by Latin uniqueness. Thus the loss in the mean count is at most $Kn$ using any one of the three allowed load bounds. A positive fraction of the remaining source tables have positive density.

At each such index partition the rows into two sets, keeping only sources with $x$ on the first side and $f_a x$ on the second. An independent fair partition retains a quarter of the sources in expectation. Use a partition attaining that bound. Take $\Omega(n^3)$ corners of retained sources
$$
          L(x,z)=L(y,v)=e,\qquad L(x,v)=d,\qquad x\ne y,\ z\ne v
$$
by graph removal, discarding $O(n^2)$ repetitions. Write $p=f_a x,\ t=g_a v,\ s=h_a e,\ b=h_a d$. Keep these six cells of $A$:
$$
 \begin{array}{c|ccc}
        & t&z&v\\\hline
      p & \cdot & s & b\\
      x & b & e & \cdot\\
      y & s & \cdot & e
 \end{array} .
$$
Here $p\ne x$ and $t\ne v$ by the deletion, $s\ne b$ by injectivity and $e\ne s$ by the deletion. The partition gives $p\ne y$, hence $b\ne e$ by column $v$ and $t\ne z$ by row $x$. This gives the six distinct edges of a grid.

Each ordered grid fixes all three hits $f_a x=p,\ g_a v=t,\ h_a e=s$, hence occurs at most $K|\mathcal I|/n$ times, and the number of orderings is bounded. This proves the claimed grid count. In particular (6) at fixed positive density gives the grid hypothesis in [grid Ramsey](ramsey/grid-ramsey.md) for all fixed palettes. This deduction uses the common-coordinate requirement of (6), and never asserts it for a general inverse piece.

[DATA] [Finite checks](code/check_codex_corner_maps.py) on 48 boards gave 25,880 diagonals, 127,147 noncoincident tetrahedra and 3,317 ordered grids. The script checks the four face loads and the fixed-index injection, the sum of squared corner loads at the chosen centres, and the six-cell layout with the partition imposed. The asymptotic removal implications are hand arguments.
