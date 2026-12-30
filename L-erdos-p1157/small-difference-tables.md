# Exact small difference tables in a metric chart

[PROOF, provisional hand proof] For each fixed $d$ and under the
absolute-accuracy chart hypothesis of [signed boards](signed-boards.md),
almost every chart cell roots one of the following actual partial
Latin tables. Coordinates on each part are injective in the selected
table. The root is the zero triple.

* The full difference table of $\mathbb F_2^d$.
* Rows, columns and labels indexed by $C_d=\{-1,0,1\}^d$, with the
  entry $u-v$ whenever $u,v,u-v\in C_d$, using integer subtraction.

Rows and columns here refer to the two inputs in the chart. The
assertion allows other entries outside the specified positions.
One may take arbitrarily many copies of one type disjoint in vertices
off the root, in the same fixed-parameter sense as signed boards.
It is enough to find a cell of one such table avoiding an arbitrary
bounded list of forbidden external vertices assigned at each possible
root. Indeed apply this existence assertion to any putative dense
exceptional set as in signed boards §3, using a maximal family of
rooted tables in the initial chart. The forbidden set consists of
their vertices off the root. Pigeonhole the types.

## 1. Many variable blocks at no additional precision cost

Use $M$ variable blocks, for a sufficiently large **fixed** $M=M(d)$.
A positive-density set of words on the nine-letter alphabet contains
a combinatorial subspace of dimension $M$ at sufficiently large
length. This follows inductively from [density Hales–Jewett,
Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2). Take an
initial block long enough for a line at half the requested density.
A positive fraction of suffixes have at least that density in their
initial block. A fixed line works for a positive fraction of suffixes
by the finite number of lines. Use the induction hypothesis on those
suffixes, with the smaller bound fixed before choosing the suffix
length.

Use the same centre assignments as [signed boards §2](signed-boards.md).
Thus each choice of sampled letters supplies $\gg n^2$ centre pairs
with a full such subspace. Denote the variable blocks by $W_j$,
$1\le j\le M$. For $u\in C_M$ set
$$
      A(u)=\bigcup_{u_j=1} W_j,\qquad
      B(u)=\bigcup_{u_j=-1} W_j,\qquad
      R(u)=D(A(u))D(B(u))^{-1}.
$$
Here $D$ is the normalized binary head of signed boards (1).
The two outside strings are fixed on each side as in the one-block
construction. Denote by $r_*,z_*$ the centre predictions there with
all variable blocks zero. Each row for $u$ is within $5\rho$ of
$r_*R(u)$ and each column for $v$ within $5\rho$ of $R(v)^{-1}z_*$.
Indeed for signed strings $u,w$ with disjoint supports,
$$
                     d(R(u+w),R(u)R(w))\le4\rho .                  \tag{1}
$$
Expand the two disjoint unions separately, using the negative union
in reverse order, and commute the negative part of $u$ past the
positive part of $w$ to cost $2\rho$. This applies also to the
outside string on its own coordinates. No summation over $M$ occurs.

For $u,v,u-v\in C_M$ the common nonzero slots of $u,v$ agree. Split
off these slots on the right in both expressions and cancel. Since
$R(-v)=R(v)^{-1}$, the remaining disjoint parts give
$$
                   d(R(u)R(v)^{-1},R(u-v))\le12\rho .
$$
Thus the actual label at $(u,v)$ lies within $22\rho+\epsilon$
of $r_* R(u-v) z_*$. In particular it equals the label $\ell(u-v)$
at $(u-v,0)$. Denote the actual row and column maps by $x(u),z(v)$.
At this stage each may have identifications. Since the zero column
is common,
$$
        \ell(u)=\ell(v)\quad\Longleftrightarrow\quad x(u)=x(v)
           \quad\Longleftrightarrow\quad z(-u)=z(-v).             \tag{2}
$$
The last comparison uses the zero row. Moreover
$$
                        \ell(w)\ne\ell(0)\quad(w\ne0)              \tag{3}
$$
since $A(w)\ne B(w)$ and the two binary heads have distance $>1/4$.
An exact translation rule follows from (2) and the entries in column
$-v$,
$$
  \ell(u)=\ell(u')\ \Longrightarrow\ \ell(u+v)=\ell(u'+v)
                        \quad(u+v,u'+v\in C_M,\ v\in C_M).        \tag{4}
$$
For example $\ell(u)\ne\ell(u')$ if $u\ne u'$ and $u-u'\in C_M$,
by translating by $-u'$.

To avoid the forbidden set at the all-zero root, proceed as in
signed boards §3. Given the subspace and its actual root, for any
nonzero index $u$ leave the bit-one letter unexposed at one slot
of a nonzero block. The two outside predictions are fixed. In $R(u)$
only one of the two binary heads in
$H(\varnothing)^{-1} H(A(u)) H(B(u))^{-1}H(\varnothing)$ varies.
Its values are $>1/4$ separated. A forbidden row or column can
therefore occur for at most one remaining choice. For a forbidden
label use the zero column. There are only boundedly many indices,
vertices and word subspaces at the fixed parameters. Summing over
the $O(n^2)$ possible roots gives expected loss $o(n^2)$. We may
therefore use a subspace avoiding all forbidden vertices in the
indicated rows, columns and labels.

## 2. Resolving collisions

All that remains is an exact finite argument using (2)–(4).
Find $d$ disjoint ordered lists of $d$ coordinates each such that,
in the cube on each list with other coordinates zero, no two vectors
with different supports have the same label. To see this, on any
pool of $m$ remaining coordinates fix two signed patterns of length
$d$ with different supports. Pick a slot used in just the first
pattern, interchanging the patterns if needed. Once the other $d-1$
indices are fixed, at most one choice of index at this slot can yield
equality. Indeed two choices give two first vectors with equal label
and nonzero difference in $C_M$, impossible by (3)–(4). Thus in a
uniform injection of the $d$ slots into the pool the probability of
any support-changing collision is at most $9^d/(m-d+1)$. Choose
$M$ larger than $9^d+d^2$ and proceed greedily.

If on one list all labels are distinct, (2) gives the desired
integer table. Otherwise on every list take a collision $u,u'$
of distinct vectors with the same support. Remove the common
equal coordinates by (4), leaving
$$
                  \ell(w_j)=\ell(-w_j),\qquad w_j\ne0
                  \quad (1\le j\le d)
$$
with pairwise disjoint supports. For $I\subseteq[d]$ write
$w_I=\sum_{j\in I}w_j$. The labels $\ell(w_I)$ are all distinct.
Indeed equality would allow removal of common summands by (4)
and then contradict (3) by taking the difference on disjoint
supports. By (4) the sign of any summand may be reversed without
changing the label of such a sum. Consequently
$$
                 \ell(w_I-w_J)=\ell(w_{I\triangle J}).
$$
Rows $x(w_I)$ and columns $z(w_J)$ give the full binary table,
injectively by (2). All constructions preserve the central cell.
This proves the assertion.

## 3. Bipartite cubic intersection graphs

Let $G$ be a fixed finite simple bipartite cubic graph with a
proper three-edge-colouring and edge connectivity at least three.
Use its graph edges as vertices of three parts according to colour,
and the three incident edges at each graph vertex as one triple.
The resulting linear triple system embeds in **both** tables above
for sufficiently large fixed $d$, taking any specified triple to
the root.

Indeed delete the corresponding graph vertex $v$. Every nontrivial
cut of $G-v$ has at least two edges. Add $v$ to the side having
more of its neighbours, so the cut size increases by at most one
in $G$. Also every two-edge cut of $G-v$ has edges of different
colours. The same extension gives a three-edge cut in $G$, which
must be rainbow since each colour is a perfect matching and the
three colour counts across the cut have the same parity. Hence
every remaining edge lies on a cycle and for any two remaining
edges of the same colour there is a cycle containing the first
and avoiding the second. For the latter claim remove the second
edge and use that the first cannot become a bridge.

Give each simple cycle of $G-v$ one coordinate, alternating $1,-1$
on its edges and zero elsewhere. The cycles are even. The vectors
sum to zero at each vertex. They separate distinct edges of the
same colour even after reduction modulo two by the cycle choices,
including the unique edge of that colour at $v$ with vector zero.
Use the first colour as input, negate the second and third colours
for the second input and output respectively. The difference
equation is satisfied in integers and modulo two. This yields the
claimed rooted copy, for example for $K_{3,3}$ and the cube graph.
Thus in particular a fixed positive ordinary octahedron density
forces $\omega(n^2)$ monochromatic six-edge grids, with arbitrarily
many otherwise disjoint rooted copies at a positive proportion of
cells. This is weaker in count than $\Omega(n^4)$ grid abundance,
which is not assumed or concluded.

## 4. Checks

[DATA] [Checks](code/check_codex_signed_boards.py) passed for
6,596 support pattern pairs including 35,200 bad coordinate injections,
90 sign-flip reductions, 680 binary sums, 696 signed exposures
and 408 rooted graph embeddings. The graph test enumerates the
simple bipartite cubic edge-coloured cases through eight nodes with
the first matching normalized and checks the cut hypothesis directly.
The artificial split-coordinate model includes directions of order
greater than two with a sum of order two.
