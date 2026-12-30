# Both normalizations can be small in a drawing with private supports

This is the separate collaborator's two-polynomial construction.
The proof below records the exact regular version. It rules out
a proposed transfer based just on the drawing and its local
part sizes. It is **not** a counterexample to the incidence
bound. The number of supporting circles is deliberately too large.

## 1. Combinatorial data

Take a large integer $m$, $L_0=4m^3$, and a prime $L_1$ between
$13m^5$ and $26m^5$. Write $M=L_0 L_1\asymp m^8$. The bounded
ratio choice follows from Bertrand's postulate. Bracketed integers
stand for the set from one to the indicated bound.

* A row is $(i,y,g)$ with $i\in[m]$, $y$ modulo $L_0$, and
  $g(t)=u t^2+v t+z$, $u\in[m],v\in[m^3],z$ modulo $L_1$.
* A column is $(f,D,E)$ with $f(t)=A t^2+B t+C$,
  $A\in[m],B\in[m^2],C$ modulo $L_0$ and $D,E$ modulo $L_1$.
* Put $\lambda_f(i)=2iA+B$. Join the row to the column if
$$
          y=f(i)\pmod {L_0},\qquad
          g(\lambda_f(i))=Di+E\pmod {L_1}.
$$

There are $m^5 M$ rows and $m^3 M L_1$ columns. A row has
$m^3L_1$ neighbors (choose $A,B,D$), a column $m^5$ neighbors
(choose $i,u,v$). Duplicate uniformly to $s$ vertices per
shore for a common multiple of the two counts. Then the simple
degree is $s/M$ everywhere. In particular every positive simple
codegree on either side is at least $s/M^2$, by the number of
twins on the opposite side. Give every edge $r=2Mk$ copies for
any positive integer $k$ and put $w=sk$. This gives constant
gap degree $2w$ and constant $g_x=1/2$ in the notation of the
other notes. Every active diagonal has $W\ge 2wk$.

In the frozen reciprocal measure, up to constants common to
all records, the following sampling is exact if repeats are
allowed. Pick a column uniformly and two independent uniform
neighbor rows, then a second uniform common column. Pick copies
uniformly. This is the forward orientation. The reverse sampling
starts with a row. To omit coincident rows or columns, discard
and condition. Their probabilities are at most
$M/s+M^2/s$, negligible for the sizes used here.

## 2. Open geometric tests

Start the column point at $(\epsilon A,\epsilon B)$. Let
$x_i=-2+i/(m+1)$ and $s_i=-x_i$. Start the row at
$$
 x=x_i+\eta u,\qquad
 Y=-2ix-\epsilon\eta v/(2s_i),
 \qquad \eta=1/(100m^8),\quad\epsilon=1/(100m^{10}).
$$
All rows are left of all columns. Some initial positions coincide.
We only use strict separations and then perturb the finite lists.

**Forward.** Suppose the two row indices $i,j$ are distinct
and two different base polynomials $f,f'$ are common. Their
difference vanishes at $i,j$ modulo $L_0$. Subtract these equations.
The absolute value of
$(j-i)((i+j)(A'-A)+B'-B)$ is below $L_0$, so this is zero as an
integer. Thus $A'\ne A$ and the line through the two column points
has slope $-(i+j)$. The signed heights of the two rows relative
to it have opposite signs: at $i$ the test is
$$
 (j-i)x-\epsilon\eta v/(2s_i)-\epsilon(B+(i+j)A),
$$
with dominant first term, and at $j$ the dominant term reverses.
Hence neither pair of opposite straight segments intersects.

**Reverse.** Suppose the two columns agree on a single row index
$i$ in the first congruence, and $\lambda=\lambda_f(i)$ and
$\lambda'=\lambda_{f'}(i)$ are distinct. All common rows have the
same $i,y$. Two such rows with different base $g$ have
$$
             (\lambda+\lambda')(u'-u)+v'-v=0.
$$
Indeed the product with $\lambda'-\lambda$ vanishes modulo $L_1$,
whose two factors include a nonzero first factor modulo the prime,
and the bracket has absolute value $\le 7m^3<L_1$.
Thus $u'\ne u$ and the row secant slope is
$-2i+\epsilon(\lambda+\lambda')/(2s_i)$. For the slope $T$ toward
the first column the exact formula is
$$
   \frac{s_i(T+2i)}{\epsilon}
      =\frac{s_i\lambda+\eta v/2}{s_i-\eta u+\epsilon A}.
$$
It differs from $\lambda$ by less than $1/8$ since
$1<s_i<2,\ \lambda\le3m^2$. The same holds for the second
column with $\lambda'$. Thus the column points are strictly on
opposite sides of the row line. Again neither opposite pair
crosses.

Separate all marks by sufficiently small generic perturbations,
preserving all the finitely many strict separations. Realize
each individual copy by a different upper circular graph
sufficiently close to its straight chord, still preserving every
certified nonmeeting. For each such pair of disjoint compact
segments the distance is positive after perturbation. One may
take arbitrarily small angular lengths. Generic marks avoid
concyclic quadruples and collinear triples. Choose circles
generically within these open choices. They avoid third marks
and singular slack matrices on every rectangle, since the
last pencil has at most one bad choice after three valid ones.
No new intersection of opposite arcs in the protected tests
is introduced.

## 3. Probability of the exceptions

In the forward law, the two indices agree with probability $1/m$.
At fixed different $i,j$ the first base $f$ is uniform before
the two evaluations. The map $f\mapsto(f(i),f(j))$ has at
most $3m^2 L_0$ possible **images in total**, by recording $f(i)$
and $(i+j)A+B$. For every candidate base in the given fiber
the two row labels determine exactly one $D,E$ since $i\ne j$
modulo $L_1$. Thus conditional on the rows the second base is
uniform in that fiber. The mean inverse fiber size is at most
$3/m$ by dividing the number of images by $m^3 L_0$.
This bounds the probability of repeated base $f$.

In the reverse law, given the first row the two choices of
$(A,B)$ are independent uniform. Equality of derivatives has
probability at most $1/m^2$ since fixing $A'$ determines $B'$.
A second shared index $j\ne i$ costs at most $1/m$ in total
by the forward integer relation, summing over $j,A'$. Otherwise
all common rows have the same $i,y$. The original $g$ is
uniform independently of the two choices of $(A,B)$ and
their tests just made. For distinct derivatives, recording
$g(\lambda)$ and $(\lambda+\lambda')u+v$ gives at most
$7m^3L_1$ images of $g\mapsto(g(\lambda),g(\lambda'))$.
Each common base $g$ has equal multiplicity. Averaging the
reciprocal fiber size among the $m^4 L_1$ inputs bounds the
probability of identical $g$ by $7/m$.

Thus **both** normalized crossing fractions are
$O(1/m)=O((k/r)^{1/8})$. On any restriction retaining a fixed
positive fraction of copies, with denominators frozen, crossed
weight can only decrease. Total forward and reverse weight
each stay a positive fraction by Cauchy on the paths and then
on their diagonal sums. The same small fraction result holds
after such a restriction with constants depending on its density.

Disjoint parts can realize the exponents $n=s^3 k^2$ and
$I=nw$ with $n$ marks, taking $s$ sufficiently large and even.
One may take $s$ of order $M^3 k^3$ up to an absolute factor,
so the multiplicity fits $O(Xk)$ for $X=n^{1/9}k^{-11/9}$.
Each part has $2s=2w/k$ marks. The realization uses one support
per physical edge, or $\Theta(I)$ different supports, and does
not supply paired positions on long lists, the global
arrangement budget, or the other incidence consequences of
at most $n$ supports. In particular it does not address the
projected selection on paired occurrences.
