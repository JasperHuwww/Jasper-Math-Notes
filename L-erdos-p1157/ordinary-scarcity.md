# Ordinary octahedra, bounded relations and reversal counts

[PROOF, provisional hand proof] The metric input is
[bounded kernel](bounded-kernel.md) with [rounded directions](rounded-directions.md).
Sections 1–3 here have no half-density assumption.

## 1. Octahedra imply superquadratically many four-sets

Write $\mathcal N_E$ for the number of ordered pairs of ordered
rectangles with the same four entries at corresponding corners in a
partial Latin square $E$ of order $n$. Repetitions are permitted.
For each fixed $c>0$, if $\mathcal N_E\ge c n^5$ then for **every**
colouring of the cells with a fixed number of colours, some one colour
has $\omega(n^2)$ occupied rectangles with equal entries on one diagonal.
The same colour works for all three choices of entry axis, with separate
rectangles allowed.

Indeed, use [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9)
at the fixed integer $b=10^{15}$. It supplies within-part one-separated
coordinates and error at most $1/b$ on a set of cells of positive
density depending only on $c,b$. See also the [orientation and degeneracy
check](neighbour-octahedra.md) and their [metric construction](https://arxiv.org/pdf/1904.08732#page=11).
Take a largest colour class on this set and apply bounded kernel (1).
The metric equation $X Z\simeq Y$ can equally be written
$Y Z^{-1}\simeq X$ and $X^{-1}Y\simeq Z$ by bi-invariance. Inversion
preserves separation. The tolerance does not depend on the guaranteed
density of the colour class.

Each rectangle has four distinct cells on at most seven vertices. A
four-set has boundedly many orders. Thus in any sequence with
$N=O(n^2)$ four-sets on at most seven vertices,
$$
                              \mathcal N_E=o(n^5).                  \tag{1}
$$
In fact the diagonal rectangle count $O(n^2)$ in just one orientation
suffices. The small-error threshold is fixed before the use of the
inverse theorem. No extraction uniform in a varying $b$ is needed.

## 2. Bounded relations

At $N=O(n^2)$ each fixed positive-density mark contains a collision
using at most $10^{15}$ cell relators. More precisely in the free group
on the three disjoint parts, some $v(v')^{-1}$ for distinct generators
on one axis is a product of at most this many conjugates of
$x z i^{-1}$ or its inverse for cells $(x,i,z)$ of the mark.

Otherwise use the minimum such length of a group element as its norm,
truncate at $10^{15}$ including infinite values, and divide by $10^{15}$.
This gives a bi-invariant metric by conjugation invariance, inversion
and concatenation. The mark is a separated metric chart of the required
accuracy, a contradiction. Iterating while at least half the original
mark remains gives at least $|A|/(2\cdot10^{15})$ cell-disjoint witnesses
in a mark $A$ of fixed positive density for sufficiently large $n$.
One can also take a maximal disjoint family, whose unused remainder
has size $o(n^2)$. Only relator cells count in the support. Retraction
to their generators preserves the relation, and both endpoints must
occur by exponent sums. This absolute budget replaces the density-dependent
one of [linear tolerance](linear-tolerance.md) at quadratic count.
No seven-vertex bound on these relation supports is implied.

## 3. Triangle multiplicities

For paths
$$
                  (a,s,t),\quad(r,b,t),\quad(r,s,c)                 \tag{2}
$$
let $m(a,b,c)$ count the representations of the outer triple. Every
sublist satisfies
$$
       \sum_{a,b,c}m(a,b,c)^2\le n^{3/2}\sqrt{\mathcal N_E}=o(n^4)
                     \qquad(N=O(n^2)).                            \tag{3}
$$
The finite inequality is [prism overlap (2)](prism-overlap.md).
It compares the coincidences of the two outer rows, of the two outer
symbols and of the middle label in two representations. Each of the
two Gram squares on the first two comparisons is exactly the ordinary
octahedron count. The middle comparison has at most $n^3$ entries.
In particular for each fixed $\lambda>0$ the total occurrence mass
on $m\ge\lambda n$ is $o(n^3)$, even for the full list.

## 4. The half regime

Now assume $|E|=(1/2+o(1))n^2$, still with $N=O(n^2)$. Use
[half cap §7](half-cap.md), with shadows $F,G,H$ on $XY,XZ,YZ$
respectively and $g=2G-1$. At $b\in Y$ write $P_b:A_b\to B_b$ for
its matching and $T_b$ for the inverse. The unsigned statistic is
$$
 K_3(b,s)=n^{-2}\!\!\sum_{p\in A_b\cap A_s,\ t\in B_b\cap B_s}
                 G(T_b t,P_s p)G(T_s t,P_b p).
$$
For each of the three output axes the following holds for every
fixed $c<1/405504$,
$$
                    |\{(b,s): K_3(b,s)<c\}|=o(n^2).               \tag{4}
$$
A short route to a smaller absolute constant is [pair Gram (3)](ramsey/pair-gram.md)
applied to the entire triangle list, now justified by (3) here.
This gives $2^{-39}-o(1)$ in mean positive deficit. Alternatively
[neighbour octahedra (2)](neighbour-octahedra.md) and (1) here already
rule out every dense graph of negligible pairs. The proof below gives
the stated constant and avoids completed signed maps.

Use actual triangles (2) with the three outer pairs missing. Define
$$
  U=\{p\in A_b:g(p,c)\ne g(a,P_b p)\},\qquad
  L=|U\cap A_s|/n.
$$
We will show that for every $\eta<1/50688$ there are only $o(n^3)$
triangles with $L\le\eta$. The case $\eta<0$ is empty. Suppose the
contrary and restrict to that positive list. Use its own multiplicities.
By (3) we can discard negligible mass to require $m\le M_n=o(n)$,
keeping whole roots. Either some bounded range $m\le C$ has positive
mass on a subsequence, or we may further retain whole roots with
$m\ge l_n\to\infty$ at negligible loss.

## 5. Growing multiplicities

By [activation cap (1)](ramsey/activation-cap.md) applied to (3),
$2n^{-1}\sum_{p\in A_b}g(p,c)g(a,P_b p)\le7/9+o(1)$
in probability with full occurrence normalization. Indeed discard
roots of large **full** multiplicity first using (3). This conclusion
persists on a positive sublist. Therefore $\mathbb E |U|/n\ge1/18-o(1)$
since $|A_b|/n=1/2+o(1)$ in triangle mean. Each $b$ occurs at most
$n^2$ times.

Sample a root with its occurrence weight, then a uniform representing
$s$. Its conditional atoms are at most $1/l_n$ and its marginal
atoms are $O(1/n)$ since $s,a,b$ determine (2). Apply the fresh
matching comparison [fresh flip (6)–(9)](fresh-flip.md) to $U$.
In that notation $\mathbb E bd=\mathbb E |U|/(4n)+o(1)$,
$\mathbb E(bd-a)\le\eta+o(1)$ by the charge to $L$, and
$\mathbb E a^2\le2\eta+o(1)$ by the common-input comparison with
error $O((1+N/n^2)/l_n)$. Hence
$$
                     1/72\le\eta+\sqrt{2\eta}+o(1),
$$
which is impossible even at $\eta=1/50688$.

## 6. Bounded multiplicities and a forest saving

Now $m\le C$. For each $b$ the average over independent $a,c$ of
$$
          \left|n^{-1}\sum_{p\in A_b}g(p,c)g(a,P_b p)\right|
$$
is $o(1)$ uniformly, by the cut of $g$ on $p,c$ at fixed $a,b$.
The list law of $a,b,c$ has bounded density relative to uniform, so
this absolute correlation is negligible in list mean. The common-row
count $|A_b\cap A_s|/n$ is $1/4+o(1)$ in the same sense by the cut
of $F$ and the at-most-$n$ load on $b,s$. Discard negligible errors.
Writing $f=2F-1$, we obtain
$$
  |\{p\in A_b:f(p,s)\ne g(a,P_b p)g(p,c)\}|
                              \le (2\eta+o(1))n .                   \tag{5}
$$
Indeed the product is positive on $|A_b|/2+o(n)$ rows and misses
at most $\eta n$ positives on $A_b\cap A_s$.

Choose $b$ with $|A_b|/n=1/2+o(1)$ retaining $\Omega(n^2)$ triangles,
and one label $s$ per occupied position $(a,c)$. This table is
partial Latin. Given $s$ and $a$ or $c$, the middle matching at $b$
recovers the rest by tracing (2) forwards or backwards. Let $y$ be a
fresh uniform symbol. On $H(s,y)=1$ write $x_y(s)=T_s y$. Call $s$
active when moreover $x_y(s)\in A_b$. Delete the $o(n)$ labels
whose activation probability differs from $1/4$ by more than a slow
vanishing tolerance. This uses the cut of $F$ on the fixed $A_b$
and costs $o(n^2)$ entries.

Sample an ordered alternating six-cycle in the table uniformly,
allowing repeats. Its count is $\Omega(n^6)$ by the sixth Schatten
moment. By [weighted glue §1](ramsey/weighted-glue.md), the probability
that all six labels are active at $y$ is at least $4^{-6}-o(1)$.
Explicitly the ordered count is the sixth power of the Schatten
6-norm, convex in the table indicator. Apply Jensen to its activated
subtables and use monotonicity on nonnegative entries.
Two distinct slots have label atoms $O(1/n^2)$ jointly by Latin
uniqueness. Hence all fifteen flips at $y$ hold except at probability
$o(1)$, including the cost of coincidences. On simultaneous activation
the product of the 36 signs $f(x_y(s_i),s_j)$ is then $-1$. If all
approximations (5) at these arguments held it would be $+1$, since
each of the two vertex variables occurs twice in the cycle.

For the error using the argument at slot $i$ and approximation at
slot $j$, freeze the formal vertices incident to either slot. Given
them, let $\phi(y)$ indicate activation at $i$ and failure of (5)
at $j$ at that argument. Its mean is at most $2\eta+o(1)$ by
injectivity in $y$, and at most $\eta$ if $i=j$, since in this
case $f(x_y(s_i),s_j)=1$ and the error counts towards $L$.

There are $k=4,3,2$ unfrozen vertices according as $i=j$, the slots
are adjacent, or they are disjoint. Choose $k$ new edges of the cycle
bringing in one new vertex each from the frozen set successively.
For an upper bound keep just $H(s_l,y)=1$ at these new edges besides
$\phi$. In the mean on cycles we may replace these $k$ factors by
$2^{-k}$ with $o(1)$ total error. To verify this, for any fixed
$\phi$ in $[0,1]$ one has
$$
 \mathbb E_{s_1,\ldots,s_k}
 \left|\mathbb E_y\phi(y)\left(\prod_l H(s_l,y)-2^{-k}\right)\right|
                  =o(1)
$$
uniformly by telescoping and the cut of $H$, freezing the other
$k-1$ labels. At fixed frozen data each tuple of the new labels
has at most one completion by the forest order. Thus summing the
absolute errors before dividing by the original $\Omega(n^6)$ count
costs $o(1)$. The main term uses the actual number of completions,
so this estimate has no density loss on $\eta$.

Summing the 36 charges gives
$$
       4^{-6}\le (6/16+2\cdot12/8+2\cdot18/4)\eta+o(1)
                              =(99/8)\eta+o(1).
$$
This is impossible for $\eta<1/50688$.

## 7. Translation to pairs

For $b\ne s$, almost every $t\in B_b\cap B_s$ in full mean gives
exactly one triangle with this unordered label pair and this $t$.
The flip at $t$ chooses whether $T_b t$ is active at $s$ or $T_s t$
at $b$. The other two holes follow from the other flips, with
$o(n^3)$ total exceptions by reconstructing the triangle at the failed
angle. The common-symbol count is $n/4+o(n)$ in absolute pair mean
by cut. For the order (2), a discrepancy at $p$ gives
$$
       g(T_b t,P_s p)=-g(p,c)=g(a,P_b p)=g(T_s t,P_b p)
$$
by the flip at $s$. Each bad flip or coincidence costs at most $n$
choices of $b$ after specifying $r,p,s$. The two orders use disjoint
$t$ up to negligible errors. Thus the equal-cross probability is at
least $\eta/4$ in mean positive deficit. The two equal outcomes have
probabilities differing by $o(1)$ uniformly in $b,s$, since the
difference is the half sum of the two individual signs on the common
rectangle, each cut-small by partial injectivity. This proves (4)
by choosing $8c<\eta<1/50688$.

If one shadow sign is flat in the sense of
[pair centres §1](ramsey/pair-centres.md), (1) here also discharges
the extra octahedron hypothesis for their conclusion about both signs.
For a flat input sign the more precise bounds of [marked composition
§8](marked-composition.md) apply. The unrestricted conclusion (4)
does not separate the centre signs or exclude exceptional individual
pairs. Neither (1) nor (4) proves a strict density gap or general
BES(7,4).

## 8. Checks

[DATA] [Finite accounting](code/check_codex_ordinary_scarcity.py)
passed on 21 six-cycle systems and 352 reversal systems, including
458,172 forest recoveries, 32,268 error comparisons (22,671 retaining
nonzero cut residuals), 13,318 jointly activated cycles and 142,702
ordered tests. The prism overlap and weighted glue checks also passed.
The tests retain failed flips on finite examples. They do not prove
asymptotic scarcity.
