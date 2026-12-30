# Short turns on both sides of the terminal circle

This continues [return detours §9](quadrangle-return-detours.md).
The collaborator asked for the two directions of departure
on $G$ to place the **whole new gaps strictly on opposite
sides of $F$**. With the four-cycle count this requires
care over the cost of splitting the left poles. Here is a
solution throughout the excess range using bounded even
cycles, normalized walk weights and comparison of two
traces. The only cutting and incidence bounds used here
are those already in [near lenses](quadrangle-near-lenses.md)
and [induced extensions](quadrangle-induced-trees.md).
There is no stronger cutting preprint dependency in this version.

## 1. Statement

Use $Z=Xk$, $X=n^{1/9} k^{-11/9}\gg1$, $k\to\infty$.
Thus $w=X^3 k^4$, $Z\to\infty$. The letter $Z$ is local
to this note. In the two conclusions of return detours
§1, including the second site and the joint product of
§9, allow the three-step path to be replaced by a path
of odd length from 3 to **111** by §8 (16383 with
the simpler argument in §§2–6). For every chosen
direct edge $GF$, prescribe independently either direction
from the direct position on $G$ and either direction
from the common direct position on $F$. All four choices
can be realized jointly per layer. At every corner of the
resulting even cycle the two direct crossing positions
on that pole satisfy

$$
 \begin{split}
        k &< {\rm cyclic\ index\ distance}\le\lceil X k^2\rceil,\\
          &{\rm angular\ distance}\le 2\pi/\lceil Z^2\rceil .
 \end{split}                                                    \tag{1}
$$

The first line refers to the original gap positions,
the second to the actual selected intersection sites on
the supporting circle. At the two end poles of the detour
the specified direction realizes the short index distance.
As in §9, the other meeting $z'$ of $G,F$ is farther than
$c'Xk^4$ prepared positions from the direct gap in **both**
directions on $G$. Consequently each entire departing
gap from $G$ is on the requested side of $F$, and both
sides are available. The two sides are distinguished by
the endpoints $b,q$ of the direct gap. Each of the two
new ordinary marks on the departing gap has the same
nonzero sign of the circle slack of $F$ as the endpoint
in that direction. There is no analogous assertion for
the last gap on $F$ relative to $G$.

The proof below works with one fixed restriction and its
capped auxiliary witness, not with a cap on all original
events. The length bound is only for uniformity and is
unlikely to be optimal. In the joint product the lengths
can be made constant across layers for each direction
pair by pigeonhole. These are necessary configurations.
The bound on the mass of configurations admitting such
signed returns is open.

## 2. Splitting and normalization [PROOF]

Use the fixed reserve of return detours §9. We want
to discard as direct choices those edges for which some
direction pair and some lists admit no such path in the
reserve. The lists may forbid up to $\lfloor X^4 k^8\rfloor$
original **support labels** anywhere internally, and
$\lceil4k\rceil$ positions on each end pole for the
first and last steps. The forbidden labels may depend
on the entire direct edge. Each detour must be clean on
all its crossing poles and their six points per edge in
the sense of §9, before completing copies are renewed.

If a fixed witness has failing mass $\ge\zeta w^6$,
freeze a failing test on each of its bad edges and keep
one of the four direction pairs of positive mass. Divide
by $C R^2$ as in return detours §2. There remains mass
$$
     M\gg_\zeta n d,\qquad d=X^7 k^{11}.
$$
Each ordered pair of supports has edge weight at most
one, and any specified physical crossing gap has weight
$O(X^4 k^7)$ by the witness cap. Every recorded point
has full support degree $\le T=n^{2/5}$.

Use the designated pole as the left label, the other
as the right one. At each pole split positions into
consecutive blocks of at most $\lceil Xk^2\rceil$ indices.
Refine by $\lceil Z^2\rceil$ equal angular sectors of
the **selected site**, in the same cyclic order. This
gives $O(n Z^2)$ pieces on each shore in total since
$I/(Xk^2)=n Z^2$. No maximum list length enters.
Within each piece use the linear order along the original
list in the direction specified for that shore. Split
each nonempty piece proportionally into clones to cap
degrees by
$$
                  \Delta=M/(n Z^2)\gg_\zeta X^5 k^9.
$$
Thus the number of vertices is still $O(n Z^2)$ on each
shore. The total weight from a given vertex to any
**original** opposite label is at most one. The total
to any given gap at the vertex is still $O(X^4 k^7)$.

Use the symmetric weighted adjacency matrix $P$ of the
bipartite graph, dividing the cloned entries by $\Delta$.
It has nonnegative entries, every row and column sum at
most one, and eigenvalues in $[-1,1]$. Its labels include
the pieces and the clones, but restrictions will always
use the original geometric objects. Powers of $P$ count
weighted walks with independently expanded edge records.

## 3. Choosing a length by a trace ratio [PROOF]

Write $T_s=\operatorname{tr} P^s$ for even $s$.
The all-ones Rayleigh quotient is at least an absolute
constant since the sum of entries is $2nZ^2$ and the
dimension is $O(nZ^2)$. Thus $T_s$ is bounded below
by a positive constant for each fixed even $s$. Also
$$
      T_2\le 2n Z^2/\Delta\ll_\zeta X^6 k^4\ll_\zeta Z^6
$$
using the maximum entry $1/\Delta$. Telescope the
thirteen ratios $T_{2^j}/T_{2^{j+1}}$ for $1\le j\le13$.
Some even $t=2^j\le8192$ therefore satisfies
$$
                      T_t/T_{2t}\ll_\zeta Z^{6/13}.           \tag{2}
$$
This choice may depend on the failing submeasure.
The exponent $6/13<1/2$ will pay for exclusions even
when they refer to a distant edge on the walk.

## 4. Controlling all nonlocal incidences [PROOF]

Work on walks of length $2t$ from §3, weighted by the
product of the normalized edge weights. For a fixed
directed first edge and $2\le h\le t$, reject the last
step of a prefix of length $h$ if the pole just reached

* has either original support label on the first edge,
* is on that edge's frozen forbidden support list, or
* contains any of its six points.

When $h=2$ also veto any turn at the shared pole using
a listed gap of the first edge or coming within $k$
cyclic positions of its gap. The tests use the original
orientations even when a walk traverses an edge backwards.
Given the first edge and a prefix of length $h-1$, the
last-step row mass of this veto is at most
$$
     p_*\ll \frac{1+X^4k^8+6T+(1+k) X^4k^7}{\Delta}
               \ll_\zeta 1/Z .                              \tag{3}
$$
Indeed each forbidden support label has pre-normalization
price at most one from that clone. A listed or nearby
gap constrains the transition at the shared pole. This
estimate works for arbitrary lists assigned to an edge.

Let $V_h(u,v)$ count just such violating length-$h$
prefixes from $u$ to $v$ in normalized weight. Its row
sums are at most $p_*$ by (3). Its column sums are at
most one since $0\le V_h\le P^h$ entrywise. Thus
$\|V_h\|_{2\to2}\le\sqrt{p_*}$ by weighted Cauchy on
each row and summation over rows. The violating closed
walk weight at these slots is
$$
 \operatorname{tr}(V_h P^{2t-h})
       \le \sqrt{p_*}\sum_i|\lambda_i(P)|^{2t-h}
       \le \sqrt{p_*}\,T_t=o(T_{2t}).                         \tag{4}
$$
To justify the first inequality use an orthonormal
eigenbasis of $P$ and bound each diagonal entry of $V_h$
in that basis by its norm. No symmetry of $V_h$ is
required. The last step uses (2) and $Z^{-1/2+6/13}\to0$.

Union over all first slots, both directions, and all
$h$ above. The number of tests is bounded independently
of $n$. An off-edge vertex of the cycle is reached from
one of the endpoints **starting with the given edge**
in at most $t$ steps, because the two possible lengths
sum to $2t+1$ and both are at least two. Thus the vetoes
cover all off-edge vertices, including the farthest ones.
This proves cleanliness outside $o(T_{2t})$ weight.
All pole labels are distinct. Extra incidences on a pole
off an edge are excluded. Points belonging to different
edges can coincide only at an ordinary mark on a shared
pole, and this is ruled out by the index separation.
Repeated labels within one shore and across different
shores are both tested.

## 5. Obtaining the two prescribed turns [PROOF]

Root a walk at a right vertex. Total weight is $T_{2t}/2$
by bipartiteness and cyclic rotation. Call a first
two-step segment favorable if at the intermediate left
vertex the first gap is weakly before the second in
the desired left order. Reversing the walk and starting
at the right vertex just reached interchanges the two
gaps. Consequently at least half the rooted weight
is favorable, allowing ties at this stage.

For each pair $f,v$ of right vertices let $a_{fv}$
be the mass of all length-$t$ paths from $f$ to $v$
and $b_{fv}$ that of paths with favorable first segment.
Here $t$ is even. Split at the opposite vertex and
reverse the second half. Then
$$
 \sum a_{fv}^2=T_{2t}/2,\qquad
 \sum a_{fv}b_{fv}\ge T_{2t}/4,\qquad
 \sum b_{fv}^2\ge T_{2t}/8 .
$$
The last estimate is Cauchy. It gives walks favorable at
**both** left neighbors of the starting right vertex.
By §4 some such walk survives every veto. At the initial
right vertex take the earlier of its two gaps in the
requested right order. The corresponding edge has the
desired left comparison as well. This edge has a valid
alternative path of length $2t-1$ in the reserve. It
obeys its own frozen lists. Because the two sites at
every turn lie in one piece and their gaps differ by
more than $k$, all turns satisfy (1). For poles with a
very short list the bound in (1) is still true, but to
interpret its direction as an adjacent quarter use the
initial lower length cutoff $N\gg w$ as in
[recursive windows §6](quadrangle-recursive-windows.md).
Then $\lceil Xk^2\rceil=o(N)$. This contradicts the
choice of the failing edges.

## 6. Returning to the product [PROOF]

The preceding argument bounds the bad mass by
$\zeta w^6$ in each fixed witness. Apply the last-edge
and designated status test on the good direct choices
as in return detours §9. No walk is chosen until after
the availability assertion in the full reserve has
been proved. The lists used then are legitimate by
the universal quantifier defining a good edge.

Use the menu construction of return detours §§4,8 with
$P_0=\lceil k^2 T\rceil$ and frequency caps
$\lceil P_0/k\rceil$ at both ends. The number of inner
poles per walk is bounded by an absolute constant, so
the total labels to forbid for their distinctness within
a menu are $O(k^2T)=o(X^4 k^8)$. Likewise the number of
points and incidence tests per sampled path is bounded.
All $O(1/k)$ and $O(1/k^2)$ menu conflict probabilities
are unchanged up to absolute factors. The extra dangerous
support list in the dense-family argument, and the
subsequent exclusions at root marks and completing
supports, also increase by at most fixed factors.
Take the constants for the number of simultaneous
layers and the danger threshold sufficiently small.
Renew completing copies in the reserve for the path
steps and in the final family for the direct edge.

Finally, on $G$ the other site $z'$ is separated from
the direct gap on both sides by $\gg Xk^4$ **prepared**
positions. This also bounds the separation in the full
index order. The prescribed gap at distance in (1)
therefore lies strictly in the appropriate component of
$G\setminus\{z,z'\}$. The entire gap, including its
two endpoints, has the asserted strict side of $F$.
This establishes the sign statement at all growth
rates of $k$ in the excess regime.


## 7. A tunable locality bound [PROOF]

For any fixed $0<\theta\le1$ one may instead require
$$
      k<{\rm distance}\le\lceil k Z^\theta\rceil,\qquad
      {\rm angle}\le 2\pi/\lceil Z^{3-\theta}\rceil .
$$
Use $Z^{3-\theta}$ in place of $Z^2$ in the number of
pieces and choose blocks of the stated length. Then
$\Delta\gg X^4 k^8 Z^\theta$, $p_*\ll Z^{-\theta}$ and
$T_2\ll X^2 Z^{6-2\theta}\ll Z^{8-2\theta}$. Take an
integer $m>2(8-2\theta)/\theta$ in place of thirteen.
The loss in (4) is $O(Z^{(8-2\theta)/m-\theta/2})=o(1)$,
so the resulting maximum path length is $2^{m+1}-1$.
This is a fixed-parameter assertion. No uniformity as
$\theta\downarrow0$ is intended.


## 8. A 111-step bound at the scale of (1) [PROOF]

The collaborator supplied a Hilbert–Schmidt estimate for
the longer vetoes and a nine-stage trace comparison giving
155 steps. We start that comparison at $t=2$ with a smaller
first saving, obtaining **111**. This changes the internal
support list budget from §2, while retaining every geometric
conclusion of §1 at $\theta=1$.

Use $C(k^2T+X^2+k)$ forbidden labels, with fixed $C$
large enough for the menus, dangerous supports and all
other tests of §6. The $h=2$ bound in (3) is unchanged.
For $h\ge3$ only support labels are forbidden. For each
first edge $e$ let $\Pi_e$ project onto all vertices
with those forbidden labels, including old pole repetitions
and the supports through any of the six points.
The row sums of $P\Pi_e$ are at most
$$
      p\ll_\zeta (k^2T+X^2+k)/\Delta
                    \ll_\zeta X^{-7/5}k^{-13/5}
                    \ll_\zeta Z^{-7/5}.
$$
Thus the operator norms of $P\Pi_e$ and $V_h$ are at
most $\sqrt p$. We have the additional bound
$$
            \|V_h\|_{\rm HS}^2\le p T_{2h-4}.
$$
Indeed, after a first edge $u\to v$ the row is
$\mathbf e_v^{\mathsf T}P^{h-2}P\Pi_e$. Its squared
norm is at most $p\|\mathbf e_v^{\mathsf T}P^{h-2}\|^2$.
Average with the first-edge weights using convexity
(include the zero vector for unused mass). Sum over
$u$ using the column cap one to get the claimed trace.
Consequently
$$
  \operatorname{tr}(V_h P^{2t-h})
       \le \sqrt{p T_{2h-4} T_{4t-2h}}
       \le \sqrt{p T_{2h-4} T_{2t}}.                          \tag{5}
$$
This uses Cauchy on the matrix entries and $h\le t$.

Take the sequence
$$
       (t_0,\dots,t_9)=(1,2,4,6,10,14,20,28,40,56),
       \qquad s_0=0,\quad s_j=0.49+0.69(j-1)\quad(j\ge1).
$$
Use the first $j\ge1$ with $T_{2t_j}\ge Z^{-s_j} T_2$.
It exists since $s_9=6.01>6$ and $T_{112}\gg1$. Write
$t=t_j$. To see that the vetoes cost $o(T_{2t})$, put
$S_v=\sum_i|\lambda_i(P)|^v$. These moments are decreasing
and log-convex by Hölder. They coincide with $T_v$ for
even integers.

* For $h=2$, the relative loss in (4), keeping
  $S_{2t-2}$ there, is at most a constant times
  $Z^{-1/2+(s_j-s_{j-1})/(t_j-t_{j-1})}$. This follows
  by interpolation between $T_{2t_{j-1}}$ and $T_{2t}$.
  The exponent is at most $-0.01$.
* For $h\ge3$ necessarily $j\ge2$. If
  $h\le t_{j-2}+1$, then $2t_j-h\ge2t_{j-1}$
  by the displayed sequence. Use (4) with
  $S_{2t-h}\le T_{2t_{j-1}}$ and the smaller norm
  $\sqrt p$. The exponent is at most $-0.7+0.69$.
* Otherwise $2h-4\ge2t_{j-2}$. In (5) the relative
  loss is at most a constant times
  $Z^{(-1.4+s_j-s_{j-2})/2}\le Z^{-0.01}$.

Thus §§5–6 apply and $2t-1\le111$. No change is made to
the trace comparison of §§3–4 if the larger list budget
there is desired.
