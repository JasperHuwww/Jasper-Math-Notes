# Fixed lengths for the owners and two output-preserving hole matchings

[PROOF, provisional hand proof] Compare [nearby tips](ramsey/nearby-tips.md)
and [transported pairs](ramsey/transported-pairs.md). Those arguments
permit a much smaller separation of scales and the latter balances
all three tip pairs. Here we pay for a height gap and obtain constant
lengths, without metric coarsening. The two hole tests use every
possible new row, including a row absent from the pivot list.

## 1. Statement

Consider an order-$n$ partial Latin table $T$ at $d=1/2+o(1)$.
Specify $X$, let $A$ be its raw page matrix as in
[matching answers §3](matching-answers.md), and choose $j=1$ or $2$.
Put
$$
 B=A^j,\quad R=\max(1,\operatorname{tr} B),\quad
 L=\max(1,\operatorname{tr} B^2),\quad b=8j,\quad
          v=n^3/(Q_Y+Q_Z).
$$
All $Q$ count ordered actual arms with both crosses occupied and
include repeats. Assume
$$
                      \log^*v-\log^*R\longrightarrow\infty .       \tag{1}
$$
In particular $R=o(n)$ and $L\le R$. For each fixed $\epsilon>0$
and sufficiently large $n$, there is a law on three actual entries
$$
            (x,y,z),\qquad (s,p,z),\qquad (s,y,u)                 \tag{2}
$$
with all six letters distinct within their parts, and the following
properties.

* The meeting triple $(s,y,z)$ is missing in $T$. The comparison
  of $x$ with $s$ costs at most $b$ in the word presentation of $T$,
  so this target has word cost at most $b+1$. The other two comparisons
  each cost at most $b+2$.
* All three individual entry laws are within $\epsilon$ in total
  variation of the uniform law on $T$. The pairs $(x,p),(x,u)$ are
  **holes**, and their two laws are within $\epsilon$ of the uniform
  laws on the respective hole sets. Each meeting triple has probability
  at most $C_\epsilon L/n^3$.
* If also $LQ_X/n^3=o(1)$, one can require $(p,u)$ to be a hole.
  More generally either this all-holes version holds or
  $Q_X^\circ\gg_\epsilon n^3/L$ at this prescribed pivot, where
  the circle excludes repetitions. There is no uniformity assertion
  about the last hole.

Thus the lengths on the specified axis are $8$ under the condition
on $K$ and $16$ under that on $r=\operatorname{tr}A^2$.
The corresponding atom scales are given by $r$ and
$\operatorname{tr}A^4$, enlarged to at least one.
All errors below can be taken arbitrarily small at the expense of
the constant in the atom cap.

## 2. Nearly saturating the row capacities

Fix $0<\theta<1/10$ independent of $n$. There is a symmetric
nonnegative matrix $P$ with
$$
 \begin{split}
  & a_x=\sum_s P(x,s)\le1,\quad \mathbb E_x(1-a_x)\le2\theta,\\
  & P\le C_\theta B\quad\text{entrywise},\qquad
                   \|P\|_*\le C_\theta R .                        \tag{3}
 \end{split}
$$
For any $W\subset X$ of size $\ge\theta n$ the density $d_W$ of
entries on $W$ in full units is at least $\theta/3$ eventually by
the row degree estimate in matching answers. For $A$ we have
$$
       \mathbf1_W^\top A\mathbf1_W/n
          =\mathbb E\lambda(W)^2\ge d_W^8 .
$$
Indeed the mean page mass ending in $W$ is at least the rectangle
density on the opposite shadow of entries on $W$ alone. The three
other slots may all be taken on $W$. Two Cauchy steps give $d_W^4$.
For $A^2$ use $\|A\mathbf1_W\|_2^2/n\ge
(\mathbf1^\top A\mathbf1_W/n)^2\ge d_W^{16}$.

Starting at zero let $W$ be the rows still of sum at most $1-\theta$.
While $|W|\ge\theta n$, add $\theta\,1_W B 1_W$, with diagonal
indicators on both sides. No capacity is exceeded, and total mass
in units $n$ increases by at least $\theta(\theta/3)^{16}$.
This proves (3). The trace bound uses the positive semidefiniteness
of each summand. In particular $\|P\|_F^2\le C_\theta^2 L$. Do not
clip the matrix entrywise before using the trace tests.

## 3. Three entry marginals

Start with the unnormalized weight $4P(x,s)/n^2$ for each record
(2), allowing repetitions. Use $O(\theta)+o(1)$ for errors in
unhalved absolute sum, with $\theta$ fixed before the limit in $n$.
The desired reference weights are $2/n^2$ on actual entries or on
holes in the specified shadow.

The first entry has weight $4c_{xyz}/n^2$ in
[matching answers (1)](matching-answers.md). Its error from the
reference is $O(\theta)+o(1)$ by (3) there and (3) here.
At the second entry its weight in units $4/n^2$ is
$$
             \sum_{x:G(x,z)=1}P(s,x) F(s,P_z x).
$$
Here $P_z$ is the actual matching from rows to columns. This is
$a_s/4+o(1)$ in bracketed absolute mean. Indeed the signed part
with $f$ in place of $F$ is negligible by matching trace tests (2),
taking the sign of the sum separately at each first arm $(s,p,z)$.
The constant part uses the first line of matching answers (1) on
$G$ at input $z$. Exchange $Y,Z$ for the third entry. These are
marginals for one law, including their common physical names.

## 4. Testing holes, including rows off the matching

Delete $x=s$, costing at most $4\operatorname{tr}P/n=o(1)$.
The remaining names are distinct by linearity. On (2) with
$F(x,p)=1$ both crosses at $z$ are occupied. Its weight is at most
$4\sqrt{C_\theta R/v}$ by Cauchy as in matching trace tests §2.
Likewise $G(x,u)=1$ costs $o(1)$. Delete both types.

At an $XY$ hole $(x,p)$ start with the simpler mass in units $4/n^2$
$$
                D(x,p)=\sum_{s:F(s,p)=1}P(x,s)G(x,z_s),
               \qquad (s,p,z_s)\in T .                            \tag{4}
$$
Each term already gives $y=P_{z_s}x$ when its weight is nonzero.
The omitted test $F(s,y)=1$ loses at most the $P$-weighted **minus**
mass at $Z$, since $F(x,p)=0$ is fixed. This is $o(1)$ in aggregate
by matching trace tests (3). The other deletions just paid for
also cost $o(1)$.

We claim $\mathbb E_{x,p}|D(x,p)-a_x/4|=o(1)$, even on the full board.
The constant part on expanding $G$ follows by (1) of matching answers
on $F$. For the sign part use the matching at $p$ with the rows on
the tested side allowed to be **all of $X$**. For each $p$ the
matrix $g(x,z_s)$ is a submatrix of $g$ with all its rows and
distinct columns. The coefficient is $P(x,s)$ times a sign depending
on $(x,p)$. Its trace norm is bounded by $\|P\|_*$, by taking a
column restriction and changing whole row signs. The load at fixed
$x,z_s$ is at most one since each $s,z_s$ gives at most one $p$.
Thus the proof of matching trace tests (2) applies verbatim with
the $Y$ count. This gives the claim, hence the $XY$ hole marginal.
For $XZ$ interchange the last two axes.

Finally, if the third tip pair is occupied, the two owners at $s$
have both crosses occupied, the first being $(y,z)$. Given the
ordered arms at $s$ the other row $x$ is determined. The squared sum
of the original weights of all (2) is at most
$16\|P\|_F^2/n^3$ by the choice of at most $n$ columns for $x,s$.
The total mass charged to this event is therefore at most
$4C_\theta\sqrt{LQ_X^\circ/n^3}$. This proves the alternative after
allowing a small fixed error.

## 5. Atoms, words and integer matchings

The meeting triple determines (2) uniquely. Discard weights above
$C' L/n^3$, losing at most $16 C_\theta^2/C'$ by the squared sum.
Choose $\theta$ small, then $C'$ large, and normalize the retained
law. The reference measures all have mass $1+o(1)$, proving §1.

Use the word convention $xyz=1$ on a cell and cost by conjugated
relators and their inverses. A single split page proves $xs^{-1}$
at cost eight. A term of $A^2$ concatenates two such comparisons.
The two actual cells at $z$ then compare $p,y$ at additional cost
two and similarly at $y$ for $u,z$. In fact all eight words on
the box have cost at most $2b+3$. Besides the entries and the meeting
triple, $xpz$ and $xyu$ cost at most $b+1$, and $spu$ at most $b+3$.
For $xpu$ substitute $p=s^{-1}xy$ and $u=y^{-1}s^{-1}$ using the
three cells. This gives $(xs^{-1})^2$.

For a concrete consequence, all but $\epsilon n^2$ actual entries
$(s,p,z)$ can be matched injectively to distinct holes $(x,p)$ with
$G(x,z)=1$, through such triangles, at the same fixed word bounds.
Likewise $(s,y,u)$ can be matched to $(x,u)$. These are two separate
integer matchings. To see the first assertion take the corresponding
two marginals at a much smaller tolerance, scale the joint array by
$|T|$ and trim at each vertex to load one. The total loss is
$O(\epsilon')n^2+o(n^2)$ at tolerance $\epsilon'$, because the numbers
of holes and entries differ by $o(n^2)$. A bipartite graph carrying
this fractional matching has a matching of at least its weight by
the augmenting-path proof of the matching-cover equality. Moreover
one can successively remove $\gg_\epsilon n/L$ such matchings with
no repeated assignment. Indeed one edge specifies the entire ordered
triangle, so after rescaling its weight is $O_{\epsilon'}(L/n)$.
Deleting that many matchings with a sufficiently small leading
constant costs at most $\epsilon n^2/4$ in all.

## 6. Exclusions and a conditional simultaneous rounding

For each of the three ordered comparison pairs preselect one comparison
proof when the pair occurs. The bounds $b,b+2,b+2$ apply. At fixed
pair any **one** of the four other letters specifies the triangle.
For example at fixed $y,p$, specifying $x$ gives $z$ then $s,u$.
Specifying $u$ gives $s$ then $z,x$. The choices $s,z$ are immediate.
The other cases follow by rotating the incidence triangle. Hence
any list of at most $k$ forbidden outside letters for each compared
pair costs at most $3 C_\epsilon k L/n$ in probability. In particular
one can discard the outside vertices in the three preselected proofs,
with their respective comparison pairs held fixed, at negligible loss.
This supplies separate proofs avoiding all four other letters of
the chosen triangle. The three proofs need not be disjoint from one
another. This argument also allows $k=o(n/L)$.

[DEDUCTION conditional on a local rounding lemma] Under the all-holes
hypothesis one may use [paired rounding §§1,6](ramsey/paired-rounding.md)
to impose all five roles at once. For each fixed tolerance there are
$\gg_\epsilon n/L$ batches with no triangle repeated between batches.
In each batch one can assign triangles covering almost all of the
three separate copies of $T$ in (2) and the two hole sets, with no
reuse within any role. Here almost all means at most $\epsilon n^2$
missed per role. Alternatively use three rounds in one batch, each
round with no physical entry repeated among any of its three roles,
covering $T$ up to the same tolerance, the two hole sets shared across
all three rounds with no reuse and covered up to that tolerance.

Indeed the rescaled weights of §5 have arbitrarily small fixed mean
degree error in the five parts and maximum atom $O_\epsilon(L/n)$.
Two owner roles determine the triangle, as do an owner and either
hole. For example $(s,y,u)$ and $(x,p)$ determine $z$ from $s,p$,
and $(s,y,u)$ and $(x,u)$ determine $z$ from $x,y$. The other cases
follow by interchanging $Y,Z$ or directly from the first owner.
For three rounds split each triangle weight equally among the three
possible copies of the physical table. Codegrees involving entries
still tend to zero by the bounded number of ways to designate roles.
The two holes together are the one exceptional bipartite projection
allowed by that lemma. Its fixed-tolerance version now applies.
Deleting all copies of each used triangle costs $O_\epsilon(nL)$
weight per batch. Taking the leading batch constant sufficiently
small leaves the required degree tolerance throughout. The separate
bipartite assignments in §5 do not depend on this rounding input.

[DATA] [Integer checks](code/check_codex_matching_answers.py) tested
560 matrices from 280 partial tables, 71,400 subset bounds, 39,742
ordered records including coincidences and 39,760 hole tests.
The script also tests 29 reverse-load examples from matching trace
tests §4. It does not check the limiting steps or the rounding lemma.
