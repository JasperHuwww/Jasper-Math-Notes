# A two-end estimate for the original weighted opposite-pair tail

Local manuscript continuing the [cutting transfer, §4](quadrangle-cutting-transfer.md).
This depends on [Chan and Zheng, Theorem 1.1](https://arxiv.org/pdf/2612.08300)
through the lens and incidence estimates there. The critical
improvement uses the cyclic adjacency of the **second** fixed
circle. Retain the original $U,W,\gamma$, the exact original
eligibility conditions and the actual original supported gaps.

## 1. Statement

For any fixed $\eta>0$, after $o(I)$ extra gap deletions the
total weight on ordered opposite pairs $C,F$ carrying weight
at least
$$
 \boxed{\quad \Lambda=n^{420/1073+\eta}\quad}
$$
each is $o(n^2)$. The same holds for the other two opposite
positions. Here $420/1073=0.3914259\ldots$ improves $29/74$
by $1/2146$. More useful than the numerical difference is
the second bound in §4 for high length classes. This only
addresses the tail.

## 2. Simultaneous length and endpoint degree pruning

Keep the length classes, multiplicity caps $M_X$, visit caps
$b_X$, global cap $R$ and all deletions of the cutting transfer,
§4. Put $w=n^v$, $X=n^x$. As there, powers before small losses
lie on the triangle
$$
 1/3\le v\le 16/45,\qquad 0\le x\le (16-45v)/37 .
$$
Define
$$
 r=1/3-3v/4,\quad m=r-13x/12,\quad
 z=r+(m-3v+1)/2,\qquad
 y=(16/45-v-37x/45)\,15/8 .
$$
Thus the powers of $R,M_X,T_X=2Rb_X$ are $r,m,z$ up to
$O(\delta)+o(1)$ as before. In each class remove every gap
whose endpoint has original selected incidence degree above
$$
 D_X=n^\delta w\max(1,n^y).
$$
The count of marks with such degree is at most $nw/D_X$.
Apply the incidence estimate of the transfer to these marks
and the at most $n/X$ circles in the class. The mixed term is at most
$$
 n^{o(1)}(nw/D_X)^{8/15}(n/X)^{37/45}
 \le I n^{-8\delta/15+o(1)}.
$$
The ordinary crossing term is $O(n^{4/3-2\delta/3+o(1)})$.
Linear terms are negligible. Each incidence deletion affects
at most two gaps, and there are only $O(\log n)$ classes.
This proves the claimed total deletion cost. All cap
parameters are frozen before the tail estimates.

## 3. Using both ends of a genuine second gap

Classify $C,F$ by their two length classes and put the
shorter class first, so that $M_{X_F}\le M_X$. Exchanging
the roles by rotating the rectangle preserves the bounds
$U/W_{ab}\le1$ and the two intermediate weights.
Fix $C$, and let $P_C^*$ contain its surviving gap endpoints.
For the surviving symmetric multiplicities $m_{uv}$ put
$$
 Z(b)=\sum_{p\in P_C^*}\gamma_p m_{pb},
 \qquad Z'(q)=\gamma_q\sum_{a\in P_C^*}m_{aq}.
$$
The sums $S_C,S'_C$ of these two functions satisfy
$$
 S_C\le w h_C,\qquad S'_C\le 2D_X h_C ,
 \qquad \max(Z,Z')\le T_X .
$$
For the second sum each $a\in P_C^*$ has selected degree
at most $D_X$. For either maximum only the part of the
tested endpoint contributes and it has at most $2b_X$
usable endpoints on $C$.

For a **fixed oriented gap** $bq$ on $F$, the contribution
summed over the gaps on $C$ is at most
$$
  2R\min(Z(b),Z'(q)). \tag{1}
$$
Indeed $p$ determines at most two $a$ on the cyclic list of
$C$ and $a$ determines at most two $p$. Use the bound $R$
on the other multiplicity in each case and drop all tests
after bounding $U/W_{ab}$ by one. This argument uses the
actual consecutive choices of $bq$ throughout.

### A bipartite crossing estimate

For $j$ tested circles $F$ in the second class and mark sets
of sizes $l,k$, the number of oriented surviving gaps from
the first set to the second is
$$
 O\left(M_X(l+k)+(M_X l k j^2)^{1/3}\right). \tag{2}
$$
Randomly bipartition the physical marks to keep a quarter
of the oriented gaps in expectation, so overlaps of the two
sets cause no problem. There are $O(j^2)$ crossings in the
drawing by the usual local perturbation, and multiplicity
is at most $M_X$ on each physical pair. Use the random
representative proof of the [multigraph crossing bound](next-dense-low-codegree.md),
last paragraph. For a simple bipartite graph with $e$ edges
use a minimum-crossing drawing with $Z$ crossings, all with
four distinct endpoints. If $e>12(l+k)$, retain left and
right vertices with probabilities $12k/e,12l/e$ respectively.
In the vertex-sampling inequality the three-times-vertex
term is at most half the expected edge count. Thus
$e^3\ll l k Z$. After the random representative step the
expected edge count is the original count divided by $M_X$,
and expected minimum crossings are $O(j^2/M_X^2)$.
Concavity proves (2).

Integrate (2) over thresholds $0<h<T_X$ for $Z(b),Z'(q)$
in (1). The linear terms integrate exactly to the two sums.
By Hölder the integral of $(lk)^{1/3}$ is at most
$(S_C S'_C T_X)^{1/3}$. Thus for **any** $j$ tested circles,
their total weight at $C$ is
$$
 V_C\ll R\left(M_X(S_C+S'_C)
       +(M_X S_C S'_C T_X j^2)^{1/3}\right). \tag{3}
$$
No loss from dyadic weight classes is needed in this estimate.

## 4. Combining the two bounds

For $F$ of weight at least $\Lambda$ at $C$, put
$j\le V_C/\Lambda$ in (3) and solve. After summing over $C$
and using $\sum h_C^2\le 2wX I$, this gives
$$
 \sum_C V_C\ll R M_X D_X I+
     R^3 M_X T_X w D_X\, w X I/\Lambda^2 . \tag{4}
$$
The first power $1+2v+r+m+y$ has maximum $15/8$. The second
term is $o(n^2)$ if the power of $\Lambda$ strictly exceeds
$$
 B=(3r+m+z+x+4v-1+y)/2.
$$
From the one-end incidence calculation (7) of the transfer
we already suffice with a power strictly exceeding
$$
 A=(45r+21z+16x+48v-8)/37
$$
together with the two smaller thresholds bounded by $5/24$
and $40/111$. Apply whichever proof is stronger in each
pair of classes. At the three vertices the values are

| $(v,x)$ | $A$ | $B$ |
|---|---|---|
| $(1/3,0)$ | $115/296$ | $5/12$ |
| $(1/3,1/37)$ | $29/74$ | $43/111$ |
| $(16/45,0)$ | $202/555$ | $17/45$ |

The maximum of $\min(A,B)$ occurs on the bottom edge
$v=1/3$ at $x=25/1073$ and is $420/1073$. For example
$A$ has slope $1/8$ in $x$ and $B$ has slope $-13/12$.
Their convex combination cancelling $x$ takes the value
$420/1073$ there and decreases with $v$. This bounds the
minimum throughout the triangle. Choose $\delta$ and all
input losses small enough in terms of $\eta$, also allowing
the $O(\delta)+o(1)$ perturbation of the triangle and
$O(\log^2 n)$ class pairs. All estimates apply after a
reflection of the cycle to put the other pair in the two
fixed positions, since the argument respects the intermediate
vertices and uses no eligibility assumption for the upper bound.

## 5. Feeding the bipartite bound back into the visit cutoff

The independent audit proposed the following further improvement.
The threshold in §1 can be lowered to
$$
 \boxed{\qquad \Lambda=n^{607/1554+\eta}.\qquad} \tag{5}
$$
This has the same hypotheses as §1. Additional gap deletions
cost $o(I)$ in total.

Classify oriented gaps $ap$ of $C$ also by the original selected
degree of $a$, using one bottom class of degrees up to $w$,
then dyadic classes between $w n^d$ and $2 w n^d$. Take $d=0$
for the bottom class. By §2, $0\le d\le y+O(\delta)+o(1)$.
A nonsingleton part has at most
$O(\ell^2 n w^{-2} n^{-d})$ marks in the degree class by both
terminal cost bounds of the partition. Here $\ell=\log(2n)$.

For fixed length and degree classes in one part let $e_i$
count oriented gaps in the class on supports contributing at
least $b$ such gaps there. Apply (2) to these at most $e_i/b$
supports. The two vertex set sizes are bounded by $s_i$ and
$\min(s_i,O(\ell^2 n w^{-2} n^{-d}))$. Thus
$$
 e_i\ll M_X s_i+
       M_X s_i\ell^2 n w^{-2} n^{-d}/b^2 .
$$
This follows by cubing if the linear term does not suffice.
Discard these visits with
$b=\ell^4\max(1,\sqrt{M_X n^{-d}/K_0})$. The sum lost per
class pair is $O(n M_X+I/\ell^6)$. Delete the underlying
physical copies in both orientations if flagged in either.
All class pairs together cost $o(I)$.

Now for a fixed class of $ap$ use its separate projections
onto $p$ and $a$ in $Z$ and $Z'$ respectively. The proof of
(1) is unchanged. The sums are at most $w h_C$ and
$4w n^d h_C$. The maximum has power $z-d/2$ instead of $z$,
up to small losses, since $m-3v+1=2y+2x\ge d$ in the limiting
region. Equations (3) and (4) and the one-end incidence
estimate now give threshold powers
$$
 A'=A-21d/74,\qquad
 B'=(3r+m+z+x+4v-1)/2+d/4 .
$$
The linear terms and the two smaller thresholds are no larger
than before. We have
$$
 \min(A',B')\le (5A'+2B')/7\le 607/1554 .
$$
Indeed the middle expression is independent of $x$, decreases
with $v$ and has coefficient $-34/259$ on $d$. Equality is
attained at $v=1/3,d=0,x=13/777$ in the limiting region.
If a whole ordered opposite pair has weight at least (5),
one bin supplies at least the threshold divided by the number
of bins. Charge the whole pair to that bin with the same
logarithmic factor. The strict power slack covers these
factors. This proves (5) for both opposite choices.
