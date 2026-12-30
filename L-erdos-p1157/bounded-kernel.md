# A finite union of small balls as a local kernel

[PROOF, provisional hand proof] Under (1) of
[rounded directions](rounded-directions.md) we have
$$
                          C_Y(A)=\omega(n^2).                       \tag{1}
$$
In particular the same absolute tolerance $10^{-15}$ works at every
fixed positive density. This argument uses the local structure theorem
of Breuillard–Green–Tao in one case. It does not give a quantitative
rate in (1).

## 1. Growing the list

Use the normalized $R,B$ and the local packing result of
[rounded directions §1](rounded-directions.md), with
$\rho=10^{-7}, a=10^{-3}, \sigma=10^{-2}$.
Keep a nonempty $T\subset R$ and put
$$
              D=T^{-1}T,\qquad W=D^{2000}\subseteq B^{4000}.
$$
Initialize $T=R$, $S=\{1\}$. Maintain the following properties.

* The elements of $S\subseteq B^{4000}$ have pairwise distances $>a$
  and pairwise commutation errors at most $\sigma$.
* Every element of $S$ commutes with every member of the **current**
  $W$ to error at most $\sigma$. Earlier elements of $S$ may have
  left $W$.

Let $K$ consist of the elements of $W$ at distance at most $a$ from
$S$. Check whether
$$
 \begin{split}
 &K=K^{-1},\quad (KK)\cap W\subseteq K,\\
 &(b^{-1}Kb)\cap W\subseteq K\qquad (b\in W).                       \tag{2}
 \end{split}
$$
There is no bound required on the diameter of $K$. If a test fails
choose one offending output $y\in W\setminus K$. Each $u\in K$
commutes with every member of $W$ to error at most $\sigma+2a$.
The inverse has the same bound, a product twice the bound, and
$b^{-1}ub$ is within $\sigma+2a$ of $u$. In all three cases $y$
therefore commutes with $W$ to error at most $3(\sigma+2a)<1/4$.
It is at distance $>a$ from all of $S$ and already commutes with
each member of $S$ to error $\sigma$, since $y\in W$.

To restore the second property after inserting $y$, fix $t_0\in T$
and set $u_t=t_0^{-1}t$. The points $u_t y u_t^{-1}$ are in
$B^{4004}$ in the ball of radius $1/4$ about $y$. Pass to a subset
$T'\subseteq T$ of size at least $c_\delta |T|$ on which these
conjugates have diameter at most $\rho$. The difference
$u_t^{-1}u_{t'}=t^{-1}t'$ commutes with $y$ to error at most $\rho$.
Products of 2000 such differences commute with $y$ to error at most
$2000\rho\le\sigma$. All the old bounds hold on the smaller word set.
Replace $T$ by $T'$ and continue.

At each order this process terminates because $B^{4000}$ is finite.
Suppose (1) fails on a sequence with $C_Y(A)=O(n^2)$. Unbounded
numbers of insertions would give a subsequence satisfying the direction
hypothesis of [rounded directions §3](rounded-directions.md), contradicting
§4 there. Thus on this sequence $|S|=O(1)$ and $|T|\gg n$ at termination.
The constants can now depend on the bound for $|S|$.

## 2. A local quotient with bounded fibres on separated lists

Use $x\sim y$ iff $x^{-1}y\in K$ on $D^{400}$ and set
$$
               [x][y]=[z]\quad\Longleftrightarrow\quad
                      (xy)^{-1}z\in K\qquad (x,y,z\in D^{400}).      \tag{3}
$$
These are the algebraic tests of [ball stabilizers §2](ball-stabilizers.md).
Here are the length checks in powers of $D$. The identity is in $K$,
and symmetry and transitivity use (2) on differences of length at most
800. Inversion of classes uses conjugation of an inverse difference.
Changing $x$ to $xu$ inserts $y^{-1}u^{-1}y$ on the left of the
error, of length at most 1600. The final error has length at most
1200 after cancellation. Changing $y,z$ only multiplies an error by
a member of $K$ on the left or right. Two answers have difference
in $K$ by (2). For $[p]=[x][y]$ and $[q]=[p][z]$ the error
$$
            (xyz)^{-1}q=z^{-1}((xy)^{-1}p)z\cdot(pz)^{-1}q
$$
is in $K$ since the conjugated factor has length at most 2000 and
the last product at most 1600. For the other bracketing the error
is $((yz)^{-1}p')((xp')^{-1}q')$. The difference of answers is
therefore in $K$ whenever both exist. Inverse products and identity
products always exist. This gives a discrete symmetric local group
in the sense of [Breuillard–Green–Tao, Definition B.1](https://arxiv.org/pdf/1110.5008#page=78).

For any subset write square brackets for its image among these classes.
The core $\mathcal A=[D^2]$ has well-defined products through length
200. For each subinterval use the class of the literal product of
chosen length-two representatives. Every split gives that class by (3).
The following two bounds have different reasons.

* For $j\le400$, $|[D^j]|=O(n)$ by the cover of $B^{2j}$, since
  two elements in a common ball have distance less than $a$ and their
  difference lies in $W$ within $a$ of $1\in S$.
* Every class is contained in $x K$ for a representative $x$, hence
  in $|S|$ balls of radius $a$. A list separated by more than $2a$
  has at most $|S|$ members in each class. In particular
  $|[D]|\ge |T|/|S|\gg n$ by the list $t_0^{-1}T$.

Take a maximal family of disjoint translates $x[D]$ with
$x\in\mathcal A^2$. They lie in $[D^5]$ and have $|[D]|$ elements
by cancellation. There are boundedly many. By maximality their
translating elements give a covering of $\mathcal A^2$ by the
corresponding $x\mathcal A$. Symmetrizing the list inside
$\mathcal A^3$ verifies the [local approximate group definition](https://arxiv.org/pdf/1110.5008#page=3)
with bounded constant.

## 3. Passing actual cells to the local group

Return to **all** symbols of the initial chart and rows in $T$, each
of degree at least $\delta n/2$. Keep symbols of degree at least
$\delta |T|/4$ on $T$. Of the remaining $\gg n^2$ cells a positive
fraction use symbols sharing a label with one fixed $z_0$ on $T$,
by the disjoint representative argument of rounded directions §1.
For each such symbol, comparison of the two cells with a common
label gives $b_z\in D$ within $2\epsilon$ of $Z_z Z_{z_0}^{-1}$.
Set $r_t=t_0^{-1}t\in D$. Use one incident cell per retained label
to define $c_i=r_t b_z\in D^2$. This is within $3\epsilon$ of
$t_0^{-1}Y_i Z_{z_0}^{-1}$, using the normalized labels. Consequently
$$
                     d(r_t b_z,c_i)\le6\epsilon
              \quad\text{and}\quad [r_t][b_z]=[c_i]
$$
on every retained cell. Each of the three lists has separation at
least $1-6\epsilon>2a$ before taking classes.

On each axis choose one vertex uniformly in each nonempty class of
its list, independently over axes and classes. The expected retained
cell count is at least $|S|^{-3}$ times the preceding count. Thus
there is an injectively labelled subtable still of size $\gg n^2$,
with exact products in $\mathcal A^2$. No normality beyond (2) or
small absolute diameter of a whole class was used.

## 4. The structural input

The setting now matches [local discretization §§5–6](local-discretization.md).
For clarity we recall the deduction. By [Breuillard–Green–Tao,
Theorem 2.10](https://arxiv.org/pdf/1110.5008#page=13), $\mathcal A^4$
contains a coset nilprogression of size $\gg n$, with bounded rank
and bounded normal-form constant. Along a further subsequence we obtain
distinct $a_i\in\mathcal A^4$ indexed by a growing finite abelian
group or a growing integer interval, with $a_i a_j$ depending only
on the sum of indices. If the finite subgroup grows, take a growing
abelian subgroup as proved by the Sylow argument in the linked §5.
If it stays bounded, a side in the quotient nilprogression grows.
Local properness gives distinct positive powers up to twice a growing
interval length. Lift the generator and take successive powers in
the normalising neighbourhood, as justified there using
[Lemma B.12](https://arxiv.org/pdf/1110.5008#page=83). All those
powers lie over the quotient progression. The length bound 200 is
used for core products, not as the length of this interval.

For each actual cell of the injective subtable and each pair of
indices $i,j$ place a mark at $(i,j)$ on the board named by
$([r_t]a_i^{-1},a_j^{-1}[b_z])$. The two axes of board names have
size $O(n)$ by §2. At a fixed position the two inputs are recovered
by cancellation. Thus for index set size $m$ there are $\gg n^2m^2$
marks, and $\gg n^2$ boards have density bounded below. On each,
the abelian square count of [neighbour octahedra §4](neighbour-octahedra.md)
gives $\gg m^3$ squares with opposite sums equal, with both axes
changing. For the interval use the cyclic group of order $2m$,
so congruence implies integer equality. A square yields an actual
rectangle counted by $C_Y(A)$ by the sum rule and label injectivity.
The two first indices and the rectangle recover the board and all
other indices. Thus $C_Y(A)\gg n^2m$, contradicting the contrary
sequence and proving (1).

## 5. Checks

[DATA] [Finite accounting](code/check_codex_rounded_directions.py)
tested a product and an inverse insertion, 10,584 conjugate closures
and 512 choices of the three transversals, with the predicted 2,304
total surviving entries. The separate tests of ball stabilizers, local
discretization and neighbour octahedra also passed. They check finite
calculations only.
