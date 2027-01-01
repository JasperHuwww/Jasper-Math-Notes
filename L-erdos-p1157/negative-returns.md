# A trace penalty for using the same minus records

[PROOF, provisional hand proof] Use [negative capacity §§1–3](negative-capacity.md).
The two-page estimate here allows arbitrary four-corner error $\eta$.
The new input to the reversal identity is a return through a minus
record. The matrix in the middle must remain positive semidefinite,
but the other factor can be cut down entry by entry.

## 1. Statement

Assume $\Delta+S_0=o(1)$ and $K=o(n)$. Use
$L_X=r_X/m_X^2,\ k_X=K/m_X$ on each axis. Let $\nu$ count ordered
minus records at pivot part $Z$ in units of $n^3$. Pass to any
subsequence with
$$
 4\nu L_X\to 1+a^2,\qquad 4\nu L_Y\to1+b^2,\qquad
 4\nu k_Y\to c<\infty .
$$
Here $a,b\ge0$ by negative capacity (6). The limits of $4\nu k_X$
and $4\nu k_Y$ agree as both $m$'s tend to $1/256$.
If $N=o(n^3/\min(r_X,r_Y))$, then, writing $s=\min(a,b)$,
$$
  \boxed{\quad (1-ab)_+
     \le \frac{\sqrt c}2\left(s+\sqrt{s^2+4(a+b)}\right).\quad}     \tag{1}
$$
In particular joint equality in the two separate bounds
$4\nu L_X,4\nu L_Y\ge1-o(1)$ would require $\nu K\to\infty$
at low count. A fixed violation at bounded scales gives
$\Omega(n^3/\min(r_X,r_Y))$ unordered four-sets using at most seven
vertices. In the case $N=O(n^2)$ use [ordinary scarcity §1](ordinary-scarcity.md)
with its inverse-theorem inputs to supply $K=o(n)$.

For example, the limits $4\nu L_X,4\nu L_Y\le1.04$ and
$4\nu k_Y\le 3/2$ are incompatible with that low count:
the right side is at most $\sqrt{3/2}(1+\sqrt{41})/10<.96$.
This is a test of the measured scales. No upper bound on $\nu K$
is asserted.

## 2. A finite matrix estimate

For a board with $m$ actual entries write $[D]=m^{-1}\sum_{ij}D_{ij}$
and $\tau(D)=\operatorname{tr}D/m$. All matrices on the entries are
block diagonal over the pivot, and products are matrix products.
Write $J$ for the symmetric zero-one mask of minus records.
Assume $[J]=t>0$ and let $E=J/t$. Take symmetric nonnegative matrices
$C\le P$, $B\le Q$ entrywise, with $Q$ positive semidefinite. Put
$$
 x^2=t\tau(C^2Q),\quad z^2=t\tau((C-E)^2),\quad
 v=[(PQ)\circ J],\qquad \rho=\|Q\|_{\rm op}.
$$
The entrywise product is $\circ$. Then
$$
        t\tau(CB)\le x\sqrt{t\tau(Q)},\qquad
        x^2\le v+z\sqrt{\rho}\,x.                                 \tag{2}
$$
Indeed $0\le\tau(CB)\le\tau(CQ)$ by entrywise order, and
$\tau(CQ)^2\le\tau(Q)\tau(C^2Q)$ by Cauchy on $Q^{1/2},C Q^{1/2}$.
For the second inequality use
$$
 t\tau(C^2Q)=t\tau(E C Q)+t\tau((C-E) C Q).
$$
The first term is at most $v$ by nonnegativity. The other costs
at most $z\sqrt{t\tau(C^2Q^2)}\le z\sqrt{\rho}\,x$ by Cauchy
and $Q^2\preceq\rho Q$. In particular no positive semidefiniteness
of $B,C$ is used. Also
$$
 t\tau(CB)\ge[C\circ J]+[B\circ J]-1-
                    \sqrt{t\tau((C-E)^2)t\tau((B-E)^2)} .           \tag{3}
$$
This is the expansion about $E$ and Cauchy.

## 3. Restrict on the actual matchings

With $m=|T|$, for $i=(x_i,y_i,z)$ at a pivot set
$$
 P^0_{ij}=2 A(x_i,x_j)/m_X,\qquad Q^0_{ij}=2 B_Y(y_i,y_j)/m_Y
$$
on the same pivot block, where $A,B_Y$ are the raw full-part matrices.
Here $[J]=t=\nu n^3/m$. The matrices are positive semidefinite and
have bounded row sums. Their row sums are $1+o(1)$ in mean absolute
error on the $m$ entries. Indeed in the first case the row sum is
$$
   \frac{2n}{m_X}\mathbb E_D\lambda_D(x_i)
                    \sum_s\lambda_D(s)G(s,z) .
$$
Replacing $G$ by $1/2$ costs $o(1)$ in mean by summing first over
all $x_i,z$ and using the mean signed degree estimate of negative
capacity §3. What remains is $n\lambda(x_i)$, which tends to one
in mean since the row-law marginal is close to uniform.
The other axis uses $H$ instead.

Delete a common $o(m)$ indices where either row sum is above $1+o(1)$
or either endpoint has normalized degree above $1/2+o(1)$, with slowly
decreasing tolerances. Take principal restrictions $P,Q$, padding
zeros back to size $m$. Both have operator norm at most $1+o(1)$,
both still have row sums tending to one in mean. In particular
$$
 t\tau(Q)\le\frac{\nu n^3}{m^2}\,(1+o(1))n k_Y=c+o(1) .             \tag{4}
$$
Indeed each retained $y$ participates at most $(1/2+o(1))n$ times
in the trace of the doubled matrix.

For $C$, retain $P$ only on minus records whose pair $(x_i,x_j)$
has $c(x_i,x_j)\le1/4+o(1)$ in negative capacity (2).
Define $B$ by the analogous cut in $Q$ on its own pairs.
These further cuts lose $o(1)$ in $[\cdot]$ by (5) there:
on a fixed ordered row pair the total charge is proportional to the
fraction of pivots retained. Further,
$$
 [C]=[B]+o(1)=1+o(1),\qquad
 t\tau(C^2)\le t\frac{4n}{m}(1/4+o(1))L_X=1+a^2+o(1).
$$
Thus $t\tau((C-E)^2)\le a^2+o(1)$, and likewise $b^2+o(1)$ for $B$.
By Cauchy on the support of $J$ these imply
$$
             [\,|P-Q|\,]\le a+b+o(1),                            \tag{5}
$$
with entrywise absolute values. Masking the factors separately is
important for the coefficient $1/4$ on the squared sum. Using all
row pairs without the codegree cutoff could pay for rare large atoms.

## 4. Paying for the reverse test

Put $D=PQ$ and $U_{ij}=F(x_i,y_j)$ within the matching.
By [short triangle reversal (1)](short-triangle-reversal.md),
$$
 v=[D]-2[D\circ U]+[(D-D^\top)\circ U]+[D\circ U\circ U^\top].
                                                                    \tag{6}
$$
The last term is $o(1)$: the squared Frobenius norm of $D$ is
$O(n\min(L_X,L_Y))$ by the contraction bounds and the at most $n$
uses of each full-part pair. Use Cauchy with at most $m+12N$ positive
records, and $r_X,r_Y\le K=o(n)$.

The first term tends to one and the second single-cross mean
$[D\circ U]$ is at least $1/2-o(1)$. For clarity we verify the
normalizations. Removing the principal cuts costs $o(1)$ by bounded
row sums. With $(x,y,z)$ the intermediate entry, the two outside
letters $s,t$ have weights $A(x,s)/m_X$ and $B_Y(y,t)/m_Y$ before
the two doublings. Use the independent probability laws on $(x,s)$
and $(y,t)$ as in negative capacity §1. The single-cross expression is
$$
 \frac4d\,\mathbb E F(x,y) G(s,z)H(t,z) F(s,t),\qquad z=T(x,y)
$$
with integrand zero when $F(x,y)=0$. Replace $G(s,z),H(t,z)$ by
$1-F(s,y),1-F(x,t)$ at cost $o(1)$. Indeed a double one is paid
by the one-shift costs since the opposite marginal is bounded by
a constant times uniform. The double zero also costs $o(1)$:
the signed difference of these two costs against uniform opposite
input is the sum of the two codegree means minus the mean degree,
which tends to zero by negative capacity (5). Now expand at half.
Each nonconstant proper term on the four edges has an input used
only once. Its conditional signed degree has mean absolute value
$o(1)$ by the same raw degree estimate as in §3 (integrate the other
unused draw with its mass at most one). The last, four-sign term is
nonnegative by taking the squared inner product conditional on
the two keys, then averaging. This proves the claimed lower bound.

Finally $D-D^\top=(P-Q)Q-Q(P-Q)$ has total entry sum zero.
Testing it on $U$ costs at most half its entrywise absolute sum,
hence at most $a+b+o(1)$ in normalized units by (5).
Consequently $v\le a+b+o(1)$. This uses the pivot with the actual
middle entry throughout, including in the positive-record count.

Insert in (2)–(4) to get
$$
        1-ab-o(1)\le x\sqrt{c+o(1)},\qquad
        x^2\le a+b+o(1)+(a+o(1))x.
$$
Interchange the factors to use $b$ instead, since the minus mask is
symmetric. Taking the nonnegative root gives (1).

## 5. Joint equality without the trace hypothesis

Keep $\Delta+S_0=o(1)$, $N=o(n^3/\min(r_X,r_Y))$ and suppose
$$
                  4\nu L_X,\ 4\nu L_Y\longrightarrow1.           \tag{7}
$$
One can equivalently assume $\max(r_X,r_Y)=o(n)$ in place of
$K=o(n)$ since $K^2/n\le r_X,r_Y\le K$. There is **no** upper assumption on $\nu K$.
Use $R=A/m_X$ on the full row part and $R'=B_Y/m_Y$ on columns.
We claim
$$
 \frac{\operatorname{tr}R^3}{\operatorname{tr}R^2}\to0,\qquad
 \frac{\operatorname{tr}(R')^3}{\operatorname{tr}(R')^2}\to0.        \tag{8}
$$
In particular either full matrix with a fixed positive fraction of
its squared spectral mass above any fixed positive eigenvalue excludes
(7) at low count.

First, the uncut $P^0,Q^0$ of §3 both satisfy
$$
        [\,|P^0-E|\,]=o(1),\qquad t\tau((P^0-E)^2)=o(1),            \tag{9}
$$
and similarly on columns. The first follows by §3 since $a=b=0$.
For the second, the bound for $C$ in §3 gives
$t\tau((C-E)^2)=o(1)$, $t\tau(C^2)=1+o(1)$. For any set of
full row pairs of $n^{-1}R$-mass $o(1)$ we can remove the set from
$C$ at $o(1)$ loss in $[\cdot]$ and retain the same lower bound
$t\tau(C^2)\ge1-o(1)$ by Cauchy against $E$. Hence its full-part
squared $R$-mass must be $o(L_X)$: the remaining squared sum
multiplied by $4nt(1/4+o(1))/m$ is an upper bound on this retained
$t\tau(C^2)$ and the multiplier times $L_X$ tends to one.
In particular the excessive codegrees cost $o(L_X)$. Counting
all pairs with their actual codegrees now gives $t\tau((P^0)^2)\le1+o(1)$,
proving (9).

By §4 and (9),
$$
          [((P^0)^2)\circ J]=o(1).
$$
Indeed $P^0 Q^0$ has negligible minus mass, and changing the
second factor costs $o(1)$ in normalized entrywise absolute sum by
bounded row sums. Apply (2) with both factors equal to $P^0$ and
$C=P^0$. This gives
$$
                     t\tau((P^0)^3)=o(1).                         \tag{10}
$$
It is important that the cube in (10) is first taken **within**
each matching.

To pass to the full part, put $D_z=\operatorname{diag}(G(\cdot,z))$,
$\bar D=n^{-1}\sum_z D_z=\operatorname{diag}(d_x)$. Then
$$
 \frac1{8n}\operatorname{tr}((P^0)^3)
 =\mathbb E_z\operatorname{tr}\big((R^{1/2}D_z R^{1/2})^3\big)
 \ge \operatorname{tr}\big((R^{1/2}\bar D R^{1/2})^3\big).
                                                                    \tag{11}
$$
Use cyclicity and convexity on positive semidefinite matrices:
the second derivative along a line at $V$ in direction $W$ is
$6\operatorname{tr}(VW^2)\ge0$. The right side differs from
$\operatorname{tr}R^3/8$ by $o(L_X)$. In the cyclic expansion,
vertices with $|d_x-1/2|$ larger than a slowly decreasing tolerance
have $o(1)$ incident $n^{-1}R$-mass and hence $o(L_X)$ incident
squared mass by the preceding argument. Their triangle sum costs
$o(L_X)$ by $\|R\|_{\rm op}\le 1/m_X$ and
$(R^3)_{xx}\le\|R\|_{\rm op}(R^2)_{xx}$.
The remaining terms use $d_x=1/2+o(1)$ and nonnegative entries.
As $nt L_X/m\to1$, (10)–(11) give (8).

## 6. The next comparison on the same axis

For every fixed integer $l\ge2$ take weights $R^l/n$ on ordered
row pairs. They have total $1+o(1)$ and marginal $1+o_{L^1}(1)$
relative to uniform, by telescoping the row-sum error of $R$
using its bounded column sums. Under these weights,
$$
      \frac1n\sum_{x,s}(R^l)_{xs} T_0(x,s)\longrightarrow 1/8 .     \tag{12}
$$
In contrast, the one-step expression tends to zero.
Indeed the squared sum of $R^l$ is $o(L_X)$ by (8) and the bounded
spectrum. Thus the mean of $V$ is $o(1)$ by Cauchy and (7), and
that of $W$ is $o(1)$ since $\pi L_X=o(1)$. We give the codegree
argument since a growing squared sum alone does not permit a cut
replacement. Use $g_z(x)=2G(x,z)-1$. The sum
$\mathbb E_z g_z^\top R g_z/n=o(1)$ by negative capacity (5) and
the marginals. Since $0\preceq R^l\preceq\|R\|_{\rm op}^{l-1}R$,
the same holds at length $l$. Expanding $G$ at half gives mean
codegree $1/4+o(1)$. Now use (2) of negative capacity and symmetry.
The same argument applies to $R'$. This uses a power on a single
part before restricting the pivot. It does not assert independent
physical endpoints in a conditioned two-step matching walk.

For $l=2$ this gives a separate short-target consequence. At (7) and
low count there are $\Omega(n^3/\operatorname{tr}R^4)=\omega(n^3/L_X)$
distinct missing triples with all three pairs occupied and a proof
of length at most seventeen in the [letter pages](letter-pages.md)
word convention. Indeed any positive $R^2(x,s)$ gives two consecutive
eight-entry substitutions through an intermediate physical row.
Use the base entry $(x,y,z)$ and substitute $s$ for $x$. The mass
of coincidences $x=s$ is at most $L_X/n=o(1)$. For the other
triples use weights $(R^2)_{xs}/n^2$. The pair $(y,z)$ determines
$x$, so the squared sum is at most $\operatorname{tr}R^4/n^3$.
Apply Cauchy to (12). In particular no claim of a fourth actual
entry is needed to interpret this conclusion.

## 7. A local tournament on almost every list

Under (7) and the other hypotheses of §5, take a uniform actual
entry $i=(x,y,z)$ and list the entries $j$ in that matching with
$J_{ij}=1$. Write $D_i$ for the list and draw an arrow $j\to k$
when $F(x_j,y_k)=1$. For all but $o(m)$ anchors, simultaneously,
$$
 \begin{split}
 |D_i|&=(1+o(1))t,\qquad t\to\infty,\\
 \#\{(j,k)\in D_i^2:U_{jk}+U_{kj}\ne1\}&=o(t^2),\\
 \sup_{S,T'\subseteq D_i}
   \left|\sum_{j\in S,k\in T'}(U_{jk}-1/2)\right|&=o(t^2).          \tag{13}
 \end{split}
$$
This is cut uniformity of the **directed** graph on a physical
list with both coordinates tied to the same matching.

Indeed (9) gives the size estimate in mean and $t\sim n/(2L_X)$.
Averaging the two defects against independent $P^0_{ij},P^0_{ik}$
at an anchor is exactly the minus and plus test on $(P^0)^2$.
The first tends to zero by §5 and the second by the Cauchy bound
of §4. On anchors of typical list size one can replace both rows
by $E$ in mean absolute error by (9) and the bounded row sums.
This proves the second assertion.

For the last assertion write $f=2F-1$. The mean signed box product
$\mathbb E f(x,y)f(s,y)f(x,t')f(s,t')$ for the independent laws
$R/n,R'/n$ tends to zero. In fact §4 gives $[D\circ U]=1/2+o(1)$
by (6), and its expansion is $1/2$ plus $1/2$ times that product
mean up to $o(1)$. Write $p_D=\lambda_D/b_D$ on positive row
keys, with the analogous $q_{D'}$ on column keys. Their independent
key weights are proportional to $b_D^2,b_{D'}^2$. Thus
$$
 \mathbb E_{D,D'}\sup_{|a|,|b|\le1}
 \left|\sum_{s,t'}p_D(s)q_{D'}(t') f(s,t')a(s)b(t')\right|=o(1)
$$
in these weights, by two Cauchy steps for the box fourth power
and Jensen. This estimate passes to $R(x,\cdot),R'(y,\cdot)$
averaged over uniform $x,y$: expand each as a nonnegative mixture
of the conditional probabilities, take the supremum inside, and
sum out $x,y$ to recover exactly the stated key weights.
Restrict to occupied $(x,y)$ at bounded cost. Restrict each
remaining coordinate to its matched list at the actual $z$, at
cost at most four for the two doublings. Every subset of this
list can be tested on its row coordinate alone or its column
coordinate alone, by injectivity. Finally replace $P^0,Q^0$ by
$E$ as above. This proves (13) with the supremum inside the
anchor average on the retained anchors.

In particular for each fixed $h$ and any prescribed tournament on
$h$ labels, a typical anchor admits
$(2^{-\binom h2}+o(1))t^h$ ordered injective realizations on its
list. Discard pairs with equal directions by the second estimate,
then telescope one directed pair at a time by the third estimate
after freezing the other labels. Directions outside the list and
equalities of the actual owners of different arrows are not specified.

## 8. Exact costs at every fixed power after deletion

Under §5 take any fixed finite list of integers $l\ge2$.
For any $\epsilon>0$ one may delete at most $\epsilon n^2$ entries
once, obtaining simultaneously for each $l$
$$
 \Omega_{\epsilon,l,\mathrm{list}}\left(\frac{n^3}{\operatorname{tr}R^{2l}}\right)
        =\omega(n^3/L_X)                                           \tag{14}
$$
distinct originally missing triples having all three owners retained
and minimum costs **both** $8l+1$ for integral incidence and
conjugated cyclic words. Each has $\Omega_{\epsilon,l,\mathrm{list}}(n^{4l-1})$
ordered injective derivations by the indicated chain. One can retain
$\Omega_{\epsilon,l,\mathrm{list}}(n)$ vertex-disjoint owner triangles
at each length. The column version can be included in the same list.
The minimum assertions concern the subtable only.

Here are details on collisions in the chains. Read $R^l$ as $l$
consecutive [eight-entry comparisons](eight-relators.md) on $X$,
meeting at the preceding path end and otherwise with distinct names.
Before imposing injectivity the weight of each realization including the
base entry is $1/(m_X^l n^{4l+2})$ in (12). The two extra owner
entries $(s,p,z),(s,y,w)$ are determined. At each step with fixed
start there are at most $n^4$ choices (four vertices of the cycle).
The incoming mass at any letter is $O_l(1/n)$ by bounded column sums,
while future unrestricted weight is bounded. An equal end costs in
mean $O_l(K/n)$ by the trace, and the other internal coincidences
cost $O_l(1/n)$ by [eight count §3](eight-count.md).
The former estimate also follows from
$\operatorname{tr}R/n\le\sqrt{L_X/n}=o(1)$.

For an earlier forbidden name and a fixed start, a cycle vertex or
one of its four step letters has at most $n^3$ assignments hitting
the name, by Latin uniqueness. A path vertex at steps one through
three also costs at most $n^3$: specify the first three step letters
and one initial cycle vertex, and one of the step letters is determined
by the prescribed path vertex and the preceding letters.
For the final path end the forbidden names can depend arbitrarily on
the earlier history. At a start $u$ use the largest entry of $R(u,\cdot)$.
Its mean is at most $\sqrt{L_X/n}=o(1)$ by Cauchy. These bounds suffice
because only boundedly many names need be avoided at each step.
Finally choose a base entry through the initial letter $x$.
Each forbidden $y,z,p,w$ costs at most one base choice. The three
owners have the required separations since $x\ne s$.

Thus injective diagrams retain positive mass. At a target $(s,y,z)$
the weight is at most $(R^l)_{xs}/n^2$ with $x$ determined by $y,z$.
The squared sum is at most $\operatorname{tr}R^{2l}/n^3$.
The three target-pair marginals are each $O_l(n^{-2})$ pointwise by
the two sum bounds and Latin uniqueness. This gives (14) by Cauchy
and the disjointness by greedy selection, even after retaining any
positive constant mass and discarding targets with too few derivations
(at most a small constant mass by the individual weight).

For simultaneous protection, take a disjoint union of the finite
patterns as the naming alphabet in [letter exact §3](letter-exact.md).
The two owner slots off the base have private outer names. The base
coefficient must be one, and one unit must cross **each** split cube,
by conservation at the successive intermediate names and alternation
inside each cube. Retraction killing all other patterns preserves the
lower bound. The matching word upper bound is by substitution.
To justify simultaneity, the weight of labelled copies at each length
has variance $O_l(1/n)$. Every fixed vertex in any slot has mass
$O_l(1/n)$: for a step start or end use the marginal bounds, for the
other step vertices use the $n^3$ bound just proved, and for the base
and two owners use the bounds for varying the base. Disjoint copies
use independent names, so this controls the covariance sum.
All finitely many weights therefore retain a positive fraction
simultaneously with high probability. The deletion and degree guarantees
of letter exact apply unchanged.
