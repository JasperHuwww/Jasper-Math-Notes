# Cyclic fans at the log-free scale

This proves an alternative to §§2–3 of [weighted fans](quadrangle-weighted-fans.md).
It does **not** use the Chan–Zheng preprint. The incidence
input is [B. Janzer, O. Janzer, A. Methuku and G. Tardos,
Corollaries 1.11–1.12](https://arxiv.org/pdf/2411.07188#page=4)
(JJMT), through [the transfer used in induced extensions](quadrangle-induced-trees.md).
The central estimate is for a cyclic rectangle with an extra
common neighbor of two opposite marks. Keeping this extra
neighbor is important at the smaller excesses.

## 1. Statement

Take a symmetric fractional loopless graph on $n$ planar
marks with edge weights $0\le z_{xy}\le1$, vertex weights
$0<g_x\le1$, and
$$
 \sum_x 1/g_x\le Cn,\qquad
 g_x\sum_y z_{xy}\le d,\qquad d\ge n^{1/6}.
$$
Every component is contained in a part. Any generalized circle
(an ordinary circle or a straight line) containing the endpoints
of an edge has at most $u=C d^{117/200}$ marks in that part.
There is no restriction on the number of marks on it in other
parts. We prove
$$
 \boxed{\quad
 \mathcal B=\sum_{\substack{a,b,c,p,r\ \mathrm{distinct}\\
                    a,b,p,r\ \mathrm{on\ a\ generalized\ circle}}}
       g_a g_b g_c(g_p g_r)^{3/2}
       \prod_{x\in\{a,b,c\}} z_{xp}z_{xr}
       \ll_C n d^3 .\quad} \tag{1}
$$
This has no logarithmic loss. Only the finite lemma requires
$d\ge n^{1/6}$ for the sampling step, and any fixed positive
power works.

Sample each unordered edge independently with probability $z$.
All six edges in each term are distinct, so the resulting simple
graph count has expectation $\mathcal B$. With probability at
least $1-n\exp(-c_0 d)$ every degree is $\le 3d/g_x$ by the
binomial exponential-moment bound, also valid for unequal
probabilities. The exceptional contribution is at most
$n^6\exp(-c_0 d)=o(1)$. Thus it suffices to prove (1) on the
simple graph with neighborhoods $N(x)$ and those degree bounds.
All neighborhoods used in a term lie in one part.

## 2. Two neighborhood counts [PROOF]

Fix the extra row $c$. Write $A=N(c)$ and put $c$ in a dyadic
class $L\le1/g_c<2L$. There are $O_C(n/L)$ such $c$, each
with $|A|\le 6Ld$ and weight at most $1/L$. The letter $L$
here is local to the proof. Put
$$
                 X=d^{2/5} L^{7/20}.
$$
Each term of (1) has a unique carrier $J$ through $a,b,p,r$.
The two columns $p,r$ are in $A$. Put $x_J=|J\cap A|$.
For any $y\ge3$ the number of carriers with $x_J\ge y$ is
$$
 O\left(\frac{Ld}{y}+\frac{(Ld)^2}{y^3}
                     +\frac{(Ld)^3}{y^{11/2}}\right). \tag{2}
$$
This follows by applying JJMT Corollary 1.12 on $A$ and the
ordinary point-line theorem, absorbing the linear carrier
term for large $y$. For bounded $y\ge3$ use uniqueness through
three distinct marks. This estimate is on the neighborhood $A$,
not on the ambient part.

**Many columns on the carrier.** For $x_J>X$, use at most
$u^2$ choices for $a,b$ and $x_J^2$ for the ordered columns.
Sum (2) dyadically, going up to $u$ since a contributing
carrier contains a side. For this class $L$ the cost is
$$
 \ll \frac{n}{L^2}u^2
  \left((Ld)u+\frac{(Ld)^2}{X}
               +\frac{(Ld)^3}{X^{7/2}}\right)
 \ll n\left(\frac{d^{551/200}}{L}
      +\frac{d^{277/100}}{L^{7/20}}
      +\frac{d^{277/100}}{L^{9/40}}\right).
$$
All three bounds sum to $O(nd^3)$ over dyadic $L$.

**Few columns relative to neighbors of one column.**
For $x_J\le X$ use $p$ for the column of **larger** weight
$g_p\ge g_r$, breaking ties once. A factor two suffices to
restore the original orders, and $(g_p g_r)^{3/2}\le g_p^3$.
Take dyadic $K\ge2$ with
$$
                 K\le |J\cap N(p)|<2K .
$$
There are $O((d/g_p)^2/K^3+(d/g_p)/K)$ choices of such $J$
through $p$, by inversion at $p$ and the ordinary rich-line
estimate on the inverted $N(p)$. This needs $K\ge2$ and
follows by counting pairs for bounded $K$. Given the
carrier and $p,c$, use at most $4K^2$ choices of $a,b$
and $x_J$ choices of $r$.

Handle here just the case $x_J\le \max(3,K^{19/20}L^{3/5})$.
Sum over $c$ adjacent to $p$, at most $3d/g_p$ choices with
weight at most $1/L$ each. The two rich-line terms use
$x_J\ll K^{19/20}L^{3/5}$ and $x_J\le X$ respectively.
After the factor $g_p^3$ and summation over $p$, the cost
for $L,K$ is
$$
 \ll n\left(d^3 K^{-1/20}L^{-2/5}
             +d^2 K d^{2/5}L^{-13/20}\right).
$$
Sum the first term geometrically. For the second use $K\le u$
and $2+117/200+2/5=597/200<3$.

## 3. Intermediate case [PROOF]

It remains to consider
$$
     \max(3,K^{19/20}L^{3/5})<x_J\le X .
$$
Use the overlap
$$
 B_{ac}=\sum_{p\in N(a)\cap N(c)} g_p,\qquad
 \sum_a B_{ac}=\sum_{p\in N(c)} g_p |N(p)|\ll Ld^2 .
$$
This is where capping the weighted degrees, on the column
side as well as on the row side, enters the incidence argument.

If $B_{ac}\le d/K^{21/20}$, first fix $a,c,p,r$.
There are at most $2K$ choices for $b$ since $a,p,r$
determine $J$ and $b\in J\cap N(p)$. Use
$(g_pg_r)^{3/2}\le g_p g_r$. The cost summed over these
$a,c$ is therefore at most
$$
 O\left(K\sum_{c\ {\rm in\ class}}g_c
       \sum_{a:\ B_{ac}\le d/K^{21/20}} B_{ac}^2\right)
 \ll n d^3 K^{-1/20}/L.
$$

Otherwise the possible $a$ for this $c$ belong to a set
of size $m\ll Ld K^{21/20}$. For a dyadic range
$Y\le x_J<2Y$ with $Y\ge 4$, the number of relevant
carriers is
$$
          N\ll (Ld)^3/Y^{11/2}
$$
by (2), since $Y\le X\le (Ld)^{2/5}$. For each incidence
of one of the $m$ marks with a carrier, choose its two
columns in at most $4Y^2$ ways, and **only then** choose
$b$ in at most $2K$ ways using $p$. Keep $g_c\le1/L$ and
drop all other factors. By the point-circle and point-line
incidence bounds the cost is
$$
 \ll \frac{n}{L^2}K Y^2
      \left(m^{6/11}N^{9/11}+(mN)^{2/3}+m+N\right). \tag{3}
$$
Here $Y\gg K^{19/20}L^{3/5}$. We give the summation details.

* The first term is at most
  $O(n d^3 L K^{173/110} Y^{-5/2})$.
  Summing first in $Y$ gives
  $O(n d^3 L^{-1/2}K^{-353/440})$.
* The second is at most
  $O(n d^{8/3} L^{2/3} K^{17/10}Y^{-5/3})$.
  Summing first in $Y$ gives
  $O(n d^{8/3} L^{-1/3}K^{7/60})$.
  Sum $K\le u$ and use $8/3+(117/200)(7/60)<3$.
* For the $m$ term sum first up to $X$ in $Y$ to obtain
  $O(n d^{9/5}L^{-3/10}K^{41/20})$. For instance
  $9/5+(117/200)(41/20)=11997/4000<3$.
* The $N$ term is $O(n d^3 L K Y^{-7/2})$ before
  summation in $Y$, giving
  $O(n d^3 L^{-11/10}K^{-93/40})$ afterwards.

Each resulting series sums over dyadic $K,L$ with the asserted
bound. This proves (1). In particular the elementary cubic
moment with a maximum common-neighbor bound, which would have
lost a logarithm and a power on rich carriers, is unnecessary.

## 4. Paying for the original measure [PROOF]

Return to the [original excess problem](rank-four-quadrangles.md).
Use $P=n^{1/3}, k=K_0=w^3/n$, $w=P k^{1/3}$. Take the deep
survivor graph in [induced extensions, §§4–5](quadrangle-induced-trees.md)
or any further restriction. We have
$$
 S\ll P k^{-2/3},\qquad R\asymp P^{1/3}k^{-2/9},
 \qquad d=w/R\asymp P^{2/3}k^{5/9}.
$$
Here $R$ is a fixed large multiple of the indicated scale
rounded up. Use $g_x=\gamma_x$ at positive frozen degrees
and $g_x=1$ elsewhere. The reciprocal cost in each part is
$O(S)$ with $S$ taken as the upper bound above, since
$D_x$ is at most twice the selected incidence degree.
Set $z_{xy}=m_{xy}/R$ using current multiplicities.
Then $g_x\sum z_{xy}\le d$ and the carrier exclusion
$P^{39/100}\ll d^{117/200}$ is exactly sufficient for (1).

For any subfamily $\mathcal F$ of surviving original certified
events, denote its original weight by $Q_0(\mathcal F)$ and
its four-factor count by $Y(\mathcal F)$, using $g_ag_bg_pg_q$
per physical choice. There is a comparison in the direction
needed for exceptional upper bounds:
$$
 \boxed{Q_0(\mathcal F)^2\ll w^6\,Y(\mathcal F).} \tag{4}
$$
Indeed, Cauchy with the four-factor weight leaves the second
factor
$$
 \sum_{\mathcal F}\frac{U^2\gamma_p\gamma_q}
                    {g_a g_b W_{ab}^2}
 \le U^2\sum_{(a,b)\ {\rm used}}\frac1{g_a g_b}
 \ll U^2 n S\ll w^6 .
$$
For each ordered diagonal the full two-path mass before
exclusions is $W_{ab}^2$ in the original graph. The used
diagonals lie in single parts, even though the path mass
in the denominator need not be local. No inverse at zero
is needed. Bounded ordering conventions only affect constants.

## 5. All excesses without the new preprint [PROOF]

Use §1 of [weighted fans](quadrangle-weighted-fans.md) with
$\alpha=\beta=g$ on this graph. Forbid cyclic or collinear
rectangles. In the proof of that finite estimate the term
$d\mathcal C$ bounds the mass of one kind of conflict after
summing the extra row. We have bounded this exact mass by
$R^4\mathcal B$ instead. For each of the three possible
conflicting row pairs the other row is $c$ of (1). Thus
in either orientation, with $\mathcal F$ the family failing
the test there,
$$
 Y(\mathcal F)\ll n R^4\left(
       S T^2+\frac{S^2 M^2+Jd^3}{\theta T}\right). \tag{5}
$$
Write
$$
 T_0=P^{1/3} k^{16/9},\quad T=\tau T_0 .
$$
For $T,M,J,\theta$ satisfying the finite hypotheses, (4)–(5)
give
$$
 \boxed{\quad
 \frac{Q_0(\mathcal F)}{w^6}
 \ll \left[\tau^2+\frac{(M/k^3)^2+J/k^3}{\theta\tau}\right]^{1/2}.
 \quad} \tag{6}
$$
Indeed $nR^4 S T_0^2\ll w^6$,
$S k^6\ll T_0^3$, and $d^3 k^3\ll S T_0^3$
with the displayed choices of caps.
In particular for $\theta=1/10$, $J=\lceil k\rceil$,
$M=k^2$ and $\tau=k^{-2/3}$ the loss in the original weight
is $O(w^6 k^{-2/3})=o(w^6)$. Alternatively take $\tau$
a small fixed constant, $M=c_1 k^3$, $J=c_2 k^3$ for
sufficiently small constants in that order. This loses an
arbitrarily small fixed fraction of $w^6$.

After the small-multiplicity pruning in
[triple extension, §3](quadrangle-triple-extension.md), a
positive fraction of the original weight thus admits, **in
each orientation separately**, a choice of a third row and
$\gg k^3$ extra columns with every four-cycle noncyclic.
These choices pertain first to the simple endpoint graph.
Use just $\lfloor c k\rfloor$ of the extra columns for the
simultaneous induced full-rank drawing. Choose the vertex
extensions by tuple before using any of the four physical
root copies. For the loss on the latter, sum the enlarged
products only over eligible first paths with $W_{ab}\ge U$.
Before the other geometric exclusions their original mass
is at most $2IwU$. Thus the union of forbidden old-support
choices costs as little as desired by taking $c$ small.
The greedy rank and incidence exclusions are exactly as in
[weighted fans, §3](quadrangle-weighted-fans.md). This proves
the induced $K_{3,2+\lfloor ck\rfloor}$ assertion, with all
its rectangles noncyclic and of rank four, **throughout** the
excess range using JJMT alone. This removes the power threshold
in §5 of the previous triple proof.

This estimate controls a restricted family in the original
measure. It does not bound the weight of the surviving roots
or specify which of the nine rectangles of a chosen $K_{3,3}$
must cross.
