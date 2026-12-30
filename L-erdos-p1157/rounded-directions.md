# Rounding products of directions at fixed accuracy

[PROOF, provisional hand proof] The metric error in a chart can be an
absolute constant, independent even of the density. This note proves the
counting step. [Bounded kernel](bounded-kernel.md) supplies the directions.

## 1. Scales and normalization

A partial Latin table $A$ has three parts of size at most $n$, at least
$\delta n^2$ cells for a fixed $\delta>0$, and coordinates in a group
with bi-invariant distance $d$. Each list is internally one-separated.
Allow the group and the lists to vary with $n$. Suppose
$$
 d(X_x Z_z,Y_i)\le\epsilon\le10^{-15}\qquad ((x,i,z)\in A).
 \tag{1}
$$
Write $C_Y(A)$ for the number of ordered rectangles on distinct rows
and distinct symbols with equal labels on the diagonal $00,11$. All four
cells must belong to $A$. We will prove $C_Y(A)/n^2\to\infty$.
Set
$$
 \rho=10^{-7},\qquad a=10^{-3},\qquad \sigma=10^{-2}.
$$

Apply the row normalization of [soluble charts §2](soluble-charts.md)
with the finite estimates of [local discretization §2](local-discretization.md).
Here are the details to specify exactly how far the covers are needed.

* Discard rows of degree less than $\delta n/2$. Call a pair poor if
  the common symbol degree is less than $\xi n$, with $\xi=2^{-10}\delta^3$.
  Over symbol neighbourhoods the sum of poor-pair counts is at most
  $\xi n^3$. Neighbourhoods of size at least $\delta n/4$ have total size
  at least $\delta n^2/4$, so some such neighbourhood of size $l$ has
  at most $l^2/8$ poor pairs. Keep its rows with at most $l/4$ poor
  partners there, forming $U$ of size at least $l/2$. For each ordered
  pair in $U$, at least $l/2$ middle rows have at least $\xi n$ common
  symbols with each endpoint separately.
* Identify rows with their coordinates. The resulting length-four walks
  give $\gg_\delta n^3$ distinct label quadruples per pair since an initial
  row and the labels determine the walk. The alternating product of their
  coordinates approximates the outer difference $xy^{-1}$ to $4\epsilon$.
  A maximal $>8\epsilon$ separated list of such differences has disjoint
  quadruple lists, giving a cover by $O_\delta(n)$ balls of radius
  $8\epsilon$. Group the pairs by centre and apply Cauchy. There are
  $\gg_\delta n^3$ coincidences
  $d(ab^{-1},a'b'^{-1})=d((a')^{-1}a,(b')^{-1}b)\le16\epsilon$.
  At fixed $a',a$ there are at most $n$ choices on the right, by
  separation. Thus for some $a_*$ there are $\gg_\delta n$ partners
  $a$ for which $a_*^{-1}a$ has $\gg_\delta n$ representations by
  $x^{-1}y$ from $U$ to accuracy $16\epsilon$.
* Multiply rows and labels on the left by $a_*^{-1}$. Write $R$ for
  these normalized partners and $B=R\cup R^{-1}\cup\{1\}$. Every
  element of $B$ has the stated representations, keeping $U$ in its
  original coordinates. For a fixed word of $j$ factors choose
  representations independently, record $x_1,y_j$ and the centres for
  $y_i x_{i+1}^{-1}$, $1\le i<j$. Given the factors this recovers all
  choices successively by separation. The record determines the product
  to within $(16j+8(j-1))\epsilon$. The $\gg_{\delta,j} n^j$ records
  per word out of $O_{\delta,j}(n^{j+1})$ give, by maximal separation,
  $$
    B^j\text{ covered by }O_{\delta,j}(n)
          \text{ balls of radius }48j\epsilon,\quad 1\le j\le 40001 .
    \tag{2}
  $$
* Restrict to symbols of degree at least $\delta |R|/4$ on $R$, retaining
  $|A_0|\gg_\delta n^2$ cells. A maximal set $P$ of these symbols with
  disjoint incident label sets on $R$ has size $O_\delta(1)$. Comparing
  shared labels gives $Z_z\in (B^2P)_{2\epsilon}$, with subscript denoting
  a metric neighbourhood and $P$ written in coordinates.

We use two consequences. In every ball of radius $1/4$, the points of
$B^j$, $j\le40000$, can be partitioned into $O_\delta(1)$ sets of
diameter at most $\rho$. Indeed multiply a maximal $>\rho/2$ separated
subset on the right by $R$, using all pairs. Distinct right factors
give distance at least $1/2$, and a common right factor preserves
distance. Apply (2) at $j+1$ and divide by $|R|$, since
$96\cdot40001\epsilon<\rho/2$. Assign each point to a nearest member
of the subset.

Also there is a bounded list $\mathcal K\subset B^{4002}$ with
$$
                  B^{4002}\subseteq(\mathcal K B^2)_\rho .
 \tag{3}
$$
Choose a maximal list with the translates $kR$ at cross distances
greater than $\rho$. Its size is bounded by (2) at 4003. For each
$w\in B^{4002}$ some $wr$ is within $\rho$ of a $kr'$, as needed.
All bounds here precede the choice of a word length.

## 2. A finite product Ramsey convention

Suppose a fixed number of ordered pools have sizes tending to infinity.
For any fixed finite number of colourings of
$\prod_i\binom{\text{pool}_i}{r_i}$, with bounded palettes and
$r_i\in\{0,1,2\}$, thin the pools to sizes still tending to infinity
so each colouring is constant. For one colouring enumerate the pools
on the same initial index set, colour increasing lists of $\sum_i r_i$
indices by using consecutive groups of sizes $r_i$ in the respective
pools, and apply finite Ramsey. Split the homogeneous indices into
successive blocks, one per pool. Iterate for the finitely many colourings.
In particular an ordered pair of tuples may be tested with any prescribed
pattern of $<,=,>$ in its slots. No rate of growth is needed.

## 3. Uniform control of all variable positions

Suppose there are $S\subseteq B^{4000}$ with $|S|\to\infty$,
pairwise distances $>a/3$, and
$$
                         d(st,ts)\le\sigma\qquad(s,t\in S).        \tag{4}
$$
For each fixed $p\ge1$ we construct disjoint ordered pools
$S_1,\ldots,S_p\subset S$ of sizes tending to infinity and functions
$H_j:\prod_{i\le j} S_i\to B^2$, $H_0=1$. Write
$D_j(I,I')=H_j(I)^{-1}H_j(I')$. The requirements at each $j$ are

1. $d(D_j(I,I')t,tD_j(I,I'))\le\rho$ for each $t$ in a later pool.
2. Choose any $W\subseteq[j]$ and two assignments of the slots outside
   $W$, one for each of two tuples $I,J$. In the slots of $W$ insert
   the same arbitrary letters into both. As those letters vary, the set
   of values $H_j(I)H_j(J)^{-1}$ has diameter at most $\rho$.
3. For distinct tuples $I,I'$ the distance of $H_j(I),H_j(I')$ is
   greater than $1/4$.

Begin with arbitrary disjoint pools of growing size. Proceed by induction,
allowing further thinning. By (3) assign to each $(I,s)$ a translate
$k\in\mathcal K$ and an $H_j(I,s)\in B^2$ with
$d(H_{j-1}(I)s,k H_j(I,s))\le\rho$. Thin by §2 until the translate
$k_j$ is common to the entire step. Its location on the left gives
$$
 d\big(D_j(Is,I's'),s^{-1}D_{j-1}(I,I')s'\big)\le2\rho .           \tag{5}
$$
The following three thinnings restore the same bounds at every step.

* For each fixed later $t$, all $H_j(I)tH_j(I)^{-1}$ are within
  $2\sigma+5\rho$ of one another by (5), (4) and property 1 at the
  previous step. Indeed the distance between two such conjugates is
  the commutation error of their inner difference with $t$. These
  points lie in $B^{4004}$ in one ball of radius $1/4$. Partition into
  boundedly many sets of diameter $\rho$ by §1, numbering the parts
  separately at each $t$. Colour the prefix and $t$ by that number.
  Use §2 for each later pool. This gives property 1.
* For property 2, compare two settings of the common letters, writing
  $I,J$ and $I',J'$ for the resulting tuples. The distance in question
  equals $d(D_j(I,I'),D_j(J,J'))$. If $j\in W$ the outer multipliers
  in (5) coincide in the two comparisons, so the distance is at most
  $5\rho$ by the preceding property 2. If $j\notin W$, each difference
  is conjugated by its own final letter. Property 1 at $j-1$ makes the
  bound $7\rho$. Thus for each fixed outside assignment the values
  $H_j(I)H_j(J)^{-1}\in B^4$ lie in a ball of radius $1/4$. Partition
  and number as above, now separately at each outside assignment.
  For each $W$ and each order pattern on the outside slots use the
  part number as colour, using one letter in each common slot. §2
  makes the diameter at most $\rho$ simultaneously.
* Before further thinning, outputs differing in just one slot have
  distance $>a/3-2\rho$ by (5), using (4)'s separation hypothesis
  for the last slot and property 3 at $j-1$ for earlier slots.
  Homogenize the test of distance at most $1/4$ for each distinct
  pair pattern by §2. If a pattern gave this small distance, fix the
  first tuple at the appropriate extremes in the unequal slots.
  Fix all but one unequal slot of the second tuple. There are still
  arbitrarily many choices for that slot. Their outputs all lie in
  a single ball of radius $1/4$ and are mutually at distance
  $>a/3-2\rho>\rho$. This contradicts §1. This proves property 3.

All three requirements persist under further thinning. In particular
the errors at the terminal length are independent of $p$.

## 4. Counting actual cells

Take fixed deterministic centre assignments at radius $\rho$ for
$B^3$ and $(B^4P)_{2\epsilon}$, with at most $C_\delta n$ centres
each by (2). Take $c_\delta>0$ with $|A_0|\ge c_\delta n^2$.
Now choose a fixed length $p$ for the density Hales–Jewett theorem
at alphabet size four and density $c_\delta/(2C_\delta^2)$
([Polymath, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2)).
Use §3 at this length. At each position independently choose an ordered
pair of distinct letters, uniformly from its pool. Write $H(u)$ for
$H_p$ evaluated at the choices indicated by a binary string $u$.

For every word $(u,v)$ over $\{0,1\}^2$ and every cell of $A_0$ with
row and symbol coordinates $r,z$, put a mark at this word on the board
indexed by the two assigned centres of
$$
                         r H(u)^{-1},\qquad H(v)z .
$$
Each board has at most one mark per word by separation. There are
$4^p |A_0|$ marks, so $\gg_\delta n^2$ boards meet the density
threshold. Each contains a combinatorial line. Write its four words
as $(u_i,v_j)$, $i,j\in\{0,1\}$. At its nonempty set $W$ of variable
positions the two strings use bits $i,j$ respectively. Off $W$ they
are fixed independently.

For a board with centres $L,R'$ the row at $(u_i,v_j)$ is within
$\rho$ of $L H(u_i)$ and the symbol is within $\rho$ of
$H(v_j)^{-1}R'$. Thus each axis depends only on its own bit, and
its two vertices are distinct by property 3. Property 2 on $W$ gives
distance at most $\rho$ between the diagonal products
$H(u_i)H(v_i)^{-1}$ for $i=0,1$. The actual diagonal labels are
therefore at distance at most $5\rho+2\epsilon<1$ and coincide.

Conversely, fix an ordered actual rectangle and a word line. Freeze
all random choices except the bit-one letter at one variable slot,
including the bit-zero letter there among the frozen data. The $00$
corner determines the board, since its two strings use only bit zero
at that slot. The other row then allows at most one remaining choice
by property 3. Thus the expected number of board-line incidences is
at most $O_p(C_Y(A))/(\min_i |S_i|-1)$. Comparing with the deterministic
lower bound proves $C_Y(A)=\omega(n^2)$ under (4).

## 5. Checks

[DATA] [Finite accounting](code/check_codex_rounded_directions.py)
tested 4,062 prefix comparisons, 1,431 later conjugations and 117,684
simultaneous diagonal comparisons, of which 57,804 had nonzero errors.
There were 142 nonexact roundings and 880 actual squares. The model
uses common noncentral left translations and noncommuting directions
in a direct product with several distance scales. Reversing the order
in the symbol reconstruction fails the board test. These are checks
of the identities after thinning, not proofs of the asymptotic Ramsey
steps.
