# Rescaling the diagonal to the number of active values

[PROOF, provisional hand proof, 2026-12-29] This strengthens the qualitative obstruction in [diagonal spread §4](diagonal-spread.md). There are no Latin assumptions on the five functions. The finite octahedron estimate is in §§1–3. The four-set estimate in §4 uses tetrahedron removal directly, independently of the metric argument of [ordinary scarcity §1](ordinary-scarcity.md).

## 1. Statement

Let $E$ be partial Latin. On a set $S$ of at least $\delta n^3$ quadruples $(a,b,c,d)$ impose the five descriptions
$$
      x=F(a,b)=G(c,d),\qquad y=H(a,c)=I(b,d),\qquad
                   z=J(a,d),\qquad (x,y,z)\in E .                \tag{1}
$$
All sets have size at most $n$, every triple of inputs is a key on $S$, and $0<\delta\le1$. Use as target only the cells hit by $S$.

There are constants $C\ge1,\epsilon>0$ depending only on $\delta$, a real $1\le r\le n$, and a sublist of size at least $\epsilon n^3$ with the following properties.

* The three output alphabets on the sublist have at most $Cr$ values each. Every target cell there occurs at most $C n^3/r^2$ times on the sublist.
* The table $E'$ of the target cells hit by the sublist has at least $\epsilon r^5$ ordered pairs of rectangles with the same word. In particular it has positive ordinary octahedron density at its **own** scale after padding to $\lceil Cr\rceil$.

The point of the second assertion is the case $1\ll r\ll n$. A lower bound which only gives $o(n^5)$ octahedra in the original host does not suffice in this range. All constants here are independent of $r$.

## 2. Selecting one scale

Take the domains of the five functions to be their used input pairs. Use the following fibre sizes
$$
\begin{array}{lll}
 R_a(x)=\#\{b:F(a,b)=x\}, & T_a(y)=\#\{c:H(a,c)=y\},&
 U_a(z)=\#\{d:J(a,d)=z\},\\
 R'_d(x)=\#\{c:G(c,d)=x\}, & T'_d(y)=\#\{b:I(b,d)=y\},&
 U'_d(z)=\#\{a:J(a,d)=z\}.
\end{array}
$$
Put
$$
  R(x)=\frac{\sum_a R_a(x)+\sum_d R'_d(x)}n,\qquad
  T(y)=\frac{\sum_a T_a(y)+\sum_d T'_d(y)}n .
$$
Each profile has sum at most $2n$. For $L=64/\delta$, retain the following comparisons at each record, where $v\sim_L w$ means both ratios are at most $L$.

1. At fixed $a$, require each pair of $R_a,T_a,U_a$ comparable. At fixed $d$ impose the corresponding comparisons on the primed quantities.
2. Require $R_a,R'_d$ each comparable to $R$, and $T_a,T'_d$ each comparable to $T$.

The first group loses at most $12 n^3/L$. For example, at fixed $a,x,y,z$ the count is bounded by the minimum of the three pairwise products of $R_a,T_a,U_a$, by the three keys containing $a$. If $R_a>L T_a$, the count is at most $T_a U_a<R_a U_a/L$. Sum over $x,z$ since they determine $y$. This loses at most $n^2/L$ for this $a$. The other ordered comparisons follow by permutations.

For the second group, at fixed $a,x$ the count is bounded by $n R_a(x)$ using the key $a,b,c$, and by $\sum_d R'_d(x)$ using $a,c,d$. The range $R_a<R/L$ costs at most $2n^3/L$ by the first bound. On $R_a>LR$ the second is at most $nR_a/L$, giving total loss at most $n^3/L$. All four comparisons together therefore cost at most $12 n^3/L$. At least $\delta n^3/2$ records remain.

For every remaining record $R(x)\sim_{L^3} T(y)$. At fixed $x,y$ there are at most $n L^2 R(x)T(y)$ records, by summing $R_a(x)T_a(y)$ over $a$. Partition the positive $T$ values into half-open intervals $[L^{6j},L^{6(j+1)})$ of fixed multiplicative width. Write $M_j$ for their $T$ mass, $N_j$ for the $R$ mass in the interval enlarged by $L^3$ at both ends, and $P_j$ for the number of remaining records in this bin divided by $n^3$. Then
$$
      \sum M_j\le 2n,\qquad\sum N_j\le 4n,\qquad
       P_j\le L^2 M_j N_j/n^2.
$$
Every $R$ lies in at most two enlarged half-open intervals. Hence
$\sum\sqrt{P_j}\le\sqrt8 L$ by Cauchy. Since $\sum P_j\ge\delta/2$, some $P_j\ge\delta^2/(32L^2)$. Keep this bin.

Write $u$ for any actual $R_a(x)$ in the retained bin and put $r=n/u$. Every retained record has all six fibre sizes and $R(x),T(y)$ between $u/B$ and $Bu$ for a constant $B$ depending only on $\delta$, for example $B=L^{14}$. Indeed $R_a$ is within $L^2$ of $T$, and each of the eight quantities is within $L^4$ of $T$. In particular there are at most $2Br$ values each of $x$ and $y$.

Put $\gamma=\delta^2/(32L^2)$. Drop pairs $x,y$ having fewer than $\gamma n u^2/(8B^2)$ records in this bin. This costs at most $\gamma n^3/2$. For any surviving pair, each $a,d$ supports at most $Bu$ of its records by $R_a(x)$ and the key $a,b,d$. Thus the number of occurrences of its value $z$ is at least $\gamma n u/(8B^3)$ in the input table of $J$. There are at most $8B^3r/\gamma$ such $z$. Each target cell has at most $n B^2 u^2$ surviving records by $R_a T_a$. This establishes the alphabet and load assertions.

## 3. Count all witnesses before removing repetitions

Use the graph from $(a,x)$ to $(d,y)$ on the surviving records. For each $b$ take **all** its edges. There are no repetitions for this $b$ by the key $a,b,d$. Each side has at most $n$ vertices in the colour by $F,I$. Thus the sum of the ordered four-cycle counts over $b$ is at least $(\gamma/2)^4 n^5$, by two Cauchy applications within a colour and Jensen across colours. A cycle has at most $Bu$ colours as seen at its first vertex by $R_a(x)$. The simple graph therefore has at least
$$
                       (\gamma/2)^4 n^5/(Bu)
$$
cycles. Giving each edge just one colour before counting could lose a factor depending on $u$.

Restrict $J$ to the surviving pairs $a,d$, obtaining $J'$. Its row and column loads per entry are at most $Bu$, by $U_a,U'_d$. Hence
$\mathcal N_{J'}\le n^5(Bu)^3$. Choose the first rectangle arbitrarily and the first row of the second arbitrarily. Its two columns and then its second row have at most $Bu$ choices each. The same matching-word injection as in [crossed partitions §5](crossed-partitions.md) gives
$$
     \mathcal N_{E'}\ge
          \frac{((\gamma/2)^4 n^5/(Bu))^2}{n^5(Bu)^3}
          =(\gamma/2)^8 B^{-5}r^5.                              \tag{2}
$$
This completes the finite proof. With a fixed triple load $K$ one may first retain a triple-keyed sublist of at least a $1/(4K)$ fraction by greedy packing.

## 4. Four-sets at the same scale

Write $N(E')$ for the number of unordered sets of four distinct cells on at most seven vertices. For the very same sublist as in §3 we have
$$
                      |E'|+24N(E')\ \ge\ c_\delta r^3.           \tag{3}
$$
In particular for $r$ sufficiently large in terms of $\delta$ one gets $\Omega_\delta(r^3)$ four-sets in the table on $O_\delta(r)$ values per part.

Use the four projections of the sublist, each retaining three of the four positions. The original quadruples supply at least $(\gamma/2)n^3$ face-disjoint tetrahedra, by the key hypothesis. By the partite removal argument of [five crosses §5](five-crosses.md), there are at least $\kappa n^4$ tuples lying in all four projections, with $\kappa>0$ depending only on $\delta$. Decrease $\kappa$ to cover bounded $n$ by the original tuples. For each tuple put
$$
 x=F(a,b),\quad x'=G(c,d),\quad y=H(a,c),\quad y'=I(b,d).
$$
In the order of the omitted position the witnesses have targets
$$
 \begin{array}{c|c}
  a &(x',y',*)\\
  b &(x',y,J(a,d))\\
  c &(x,y',J(a,d))\\
  d &(x,y,*).
 \end{array}                                                     \tag{4}
$$
These are cells of $E'$. If $x=x'$ or $y=y'$ then the common diagonal forces both, so there is only one cell. Otherwise (4) gives four different cells on at most seven vertices. This includes the case where the two stars are equal.

For each ordered image in (4), first choose $a$ arbitrarily. Then $F(a,b)=x$ and $H(a,c)=y$ give at most $Bu$ choices each for $b,c$. Finally $J(a,d)$ gives at most $Bu$ choices of $d$. These load bounds hold because every pair in use occurs in an actual retained record, even on a newly lifted tuple. Thus the image has at most $n(Bu)^3$ preimages. Division proves (3) with $c_\delta=\kappa/B^3$. For large $r$ the collapsed contributions alone cannot supply the lower bound. This argument uses no inverse theorem for octahedra.

## 5. A bounded list after fixing the other coordinates

Suppose first that every cell of the target table is in at most $D$ four-sets on at most seven vertices. For each $\delta>0$ there is $M=M(D,\delta)$ such that every family in §1 of size at least $\delta n^3$ has at least $\epsilon n^3$ records on at most $M$ target cells, with $\epsilon=\epsilon(\delta)>0$. Indeed the scale in §1 must be bounded. By (3), $c_\delta r^3\le(1+6D)|E'|\le(1+6D)C^2r^2$, since every four-set is counted at four cells. Thus some one target cell has at least $c'_\delta n^3/(1+D)^2$ records. The only removal constant involved is the one in §4.

More generally, suppose $N(E)\le D_0 n^2$ and there are at most $n^s$ fibres with four inputs each as in (1). The auxiliary maps may depend on the fibre. Assume each target cell occurs at most $D_1 n^{s+1}$ times **across all fibres**. For every fixed $\eta>0$ there is $M=M(D_0,D_1,\eta)$ such that, choosing a list of at most $M$ cells in each fibre, at most $\eta n^{s+3}$ total records are missed. This conclusion also holds on every prior restriction.

To prove this discard all cells in more than $D$ four-sets. There are at most $4D_0 n^2/D$ such cells, costing at most $4D_0D_1 n^{s+3}/D$ records. Choose $D$ so this is at most $\eta n^{s+3}/2$. On each remaining fibre, as long as there are at least $(\eta/2)n^3$ uncovered records, cover all records at a single cell by the previous paragraph. At most $(1+D)^2/c'_{\eta/2}$ steps are needed. The discarded cells have not been treated as separate exceptional sets at each fibre.

## 6. Application to repeated face projections

Start with $\Omega(n^k)$ old assignments with any $k$ out of $k+1$ terminal positions as keys. Suppose some old cell has load $O(n^{k-2})$ per actual image. This latter hypothesis persists at each descendant of that cell after a lift as in [circuit lifts §2](circuit-lifts.md), since a fixed old assignment has at most $n$ extensions in any fixed face role. For the genuine triangle this load is at most $n$ per cell in any specified role.

Suppose four face roles prescribe the agreements of a rectangle with a repeated diagonal over that old cell. Name the positions as in [crossed partitions §5](crossed-partitions.md). Allow any functional descriptions by the common inputs of each agreeing pair. For transitive agreements one may first thin as in §6 there. Freezing the $k-3$ other terminals gives exactly (1) with $s=k-3$ in §5. If $N(E)=O(n^2)$, pass to a positive-density old subfamily on which the **entire cell** is a function of just those $k-3$ other terminals. Indeed take $\eta$ below half the original density, then keep a largest class among the bounded list at each fibre. In the lift of this subfamily all four face witnesses for the cell coincide. One may repeat this for any fixed number of prescribed rectangles. Consequently these agreements alone cannot guarantee four distinct cells by projection removal on every positive restriction.

This last conclusion uses a choice of positive subfamily **before** lifting. It does not bound the number of noncollapsed rectangles in an unrestricted lift, and places no restriction on coincidences introduced solely on the new tuples. Neither the finite estimate nor its application establishes BES$(7,4)$.

## 7. Charges at individual cells

Let $S$ satisfy (1) and the triple keys, without a lower bound on $|S|$. For each used target $e$ let $m_e$ count its records. Let $D_e$ count four-sets using $e$ in the target, and $O_e$ count ordinary octahedra in which the first corner of the first rectangle is $e$, including degeneracies. For every fixed $\eta>0$ there is $c_\eta>0$ such that outside at most $\eta n^3$ records, simultaneously
$$
       \boxed{\quad (1+D_e)^2m_e\ge c_\eta n^3,\qquad
                          O_e^2 m_e^3\ge c_\eta n^9.\quad}        \tag{5}
$$
This holds with the counts taken in the table consisting only of used targets. It also holds with **own** multiplicities and target table after any deletion, since $S$ is arbitrary.

Indeed, if a proposed bad list has size at least $(\eta/2)n^3$, apply §§1–3 to that list with $\delta=\eta/2$. In the selected sublist every used target occurs at least $\gamma n u^2/(8B^2)=c_1 n^3/r^2$ times by the last deletion of §2. By (3) and $|E'|\le C^2r^2$, some target in $E'$ has $1+D_e\ge c_2 r$. By (2) some target has $O_e\ge c_3 r^3$. All constants are positive functions of $\eta$ only. Apply this argument separately to each of the two bad lists, taking $c_\eta$ smaller than both $c_1 c_2^2$ and $c_1^3 c_3^2$. No common maximizer of the two degrees is required.

For instance if $N(E)=o(n^3)$ then for each fixed $M$, only $o(n^3)$ records have cell multiplicity at most $Mn$. Otherwise (5) at small fixed $\eta$ would give $\Omega(n^2)$ cells each in $\Omega(n)$ four-sets. One can also replace this joint cap by a cap $Mn^2$ per value of **one** output. To see the latter, apply §2 to a contrary positive list. Since at most $Cr$ values occur at that output on the selected sublist, $Cr Mn^2\ge\epsilon n^3$. This forces $r=\Omega(n)$ and (3) contradicts subcubic count. Thus in [diagonal spread §4](diagonal-spread.md) the output concentration conclusion also holds assuming $N(E)=o(n^3)$ directly, with no condition on $\nu_E$.

## 8. Exact scale example

Take $n=2^m$, let $r=2^j$ with $0\le j\le m$, and let $\pi$ project a binary vector onto its first $j$ coordinates. Give $a,b,c$ all $n^3$ choices and put
$$
     d=a+b+c,\quad x=\pi(a+b)=\pi(c+d),\quad
     y=\pi(a+c)=\pi(b+d),\quad z=\pi(a+d).
$$
The target is the complete binary addition table of order $r$, padded to order $n$. Every triple of inputs is a key. At each used cell $e$,
$$
          m_e=n^3/r^2,\qquad D_e=r-1,\qquad O_e=r^3.
$$
Indeed, the two projected sums are independent uniform outputs. In the binary table a rectangle with one equal diagonal has both diagonals equal. Every four-set counted by $D_e$ is such a rectangle in some projection by [tree obstruction §4](tree-obstruction.md), and therefore an intercalate, specified at $e$ by the nonzero common difference. Finally each first corner allows $r^2$ first rectangles, and each word has $r$ preimages. Both inequalities of (5) therefore have the exact power dependence on $m_e/n^3$ on all scales, even when the ratio $n/r$ diverges.

Here the $b$-coloured four-cycle total of §3 is $n^5$. Every uncoloured cycle has exactly $n/r$ colours. Indeed an endpoint $(a,x)$ determines the projection of $b$ as $x+\pi(a)$, and an endpoint $(d,y)$ determines it as $y+\pi(d)$. Equality of these two projections suffices for an edge of **each** such colour by taking $c=a+b+d$. Thus the loss of the colour multiplicity factor in the upper comparison is real.

## 9. Finite accounting

[Scale checks](code/check_codex_local_diagonals.py) cover 140 lists. The four-face lookups yield 38,918 collapsed and 46,036 noncollapsed tuples, with 8,054 four-sets counted once per list. The code tests finite loads, the two word counts and all three scales of the projection comparison in §8. The sharp cell identities hold in all 112 tested cases. The finite bin comparisons also use $L=2$ to produce genuine losses. They do not measure a tetrahedron removal constant.
