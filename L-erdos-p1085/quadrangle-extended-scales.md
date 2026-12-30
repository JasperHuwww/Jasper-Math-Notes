# Extending the annuli using the four vertex weights

Local manuscript. Use the notation of [the annular
construction](quadrangle-annuli.md) and [the four-weight
comparison](quadrangle-four-weights.md), §§1–3. The second row
below depends on [the transfer from the cutting preprint](quadrangle-cutting-transfer.md).
This strengthens a necessary condition in the excess range.

## 1. Statement

Let $I=nw$, $K_0=w^3/n$, $L=\max(1,\log\log n)$ and
$K_0/L^3\to\infty$. Use the following bounds, with any
sufficiently small fixed $\epsilon>0$.

| Incidence and lens input | $T$ | uniform power of $K_0$ available for $T$ |
|---|---|---|
| [Ezra et al.](https://arxiv.org/pdf/2012.04204) | $n^{1/39-\epsilon}K_0^{43/39}$ | any fixed power below $18/13$ |
| [Chan and Zheng, Thm. 1.1](https://arxiv.org/pdf/2612.08300) and the transfer | $n^{1/19-\epsilon}K_0^{59/57}$ | any fixed power below $104/57$ |

For the last column choose $\epsilon$ small enough depending
on the desired power. The second row uses the stated cutting
theorem as an external input.

For every integer $t_0\le t\le T$, the strip forces
$\gg w^6t^2$ weight of events with **four** factors $g_x$,
$g_x=\min(1,w/d_x)$ on positive selected degrees and 1
otherwise. The four original annular arcs have list lengths
in $[t,2t)$ and the two crossing arcs meet once transversely.
The points are noncyclic and noncollinear, the four supports
have exactly the prescribed eight incidences among them and
all other vertex incidences are excluded geometrically.
Here and below the constants are uniform in the indicated range.
One can delete any sufficiently small fixed fraction of the $It$
candidate copies before the lower bound.

For $t\le\min(T,cK_0^2)$ one may additionally require rank four.
More generally exclude at each ordered site $(C,F,z)$ any
relation between the two plane labels of Euclidean operator norm
at most $c'K_0/\sqrt t$, including the diagonal to ensure rank.
This follows directly from (4) in the four-weight note. Both
weighted connector populations can be required to exceed
$c'' K_0 t$ at used sites. The conclusion about distinct
connector counts follows as in the original annular proof.

## 2. Candidates and cutoffs

Use $v=\log_n w$, $a=\log_n t$. Constants implicit in the
exponents can be taken arbitrarily small. For the two rows set

| Input | $v_{\max}$ | $p_*$ | $q_*$ |
|---|---|---|---|
| Ezra et al. | $4/11$ | $2/3$ | $2/9$ |
| Chan and Zheng | $16/45$ | $3/4$ | $8/37$ |

Then $1/3\le v\le v_{\max}+o(1)$. Write
$$
 s=1+2a-2v,\quad S=C t^2 n/w^2,\quad
 r=1/3+p_*(a-v),\quad R=\lceil n^{r+\delta}\rceil .
$$
Here $\delta$ is sufficiently small in terms of $\epsilon$.
Use the same global random sample of marks as in the original
annular proof, §2, to delete multiplicities above $R$. This
costs $o(It)$ since $t=o(w)$ and the two lens tail powers
are $3/2$ and $4/3$ respectively. All literature losses in
this proof are chosen small enough in terms of $\delta$.

Remove short lists, turns at least $\pi$ and arcs hitting
horizontal extrema as before. Use the partition with the
additional costs $g_x^{-1}$ and $A=A_0t$ from §1 of the
four-weight proof. Delete arcs crossing a cut, losing
$O(It/A_0)$. Every nonsingleton part has $s_i\le S$ marks,
$\sum_i s_i\le n$, and the reciprocal-weight square bound (1)
there holds. **No cutoff on full or selected degrees is needed
in this argument.** Both the moment estimates and the order
of the carrier deletions below are important.

## 3. Medium and large carriers [PROOF]

For each nonsingleton part consider the carriers (circles or
lines) incident to at least $k$ of its marks. The sum of their
mark counts is
$$
 J_i(k)\ll n^{o(1)}
       (s_i+s_i^2/k^2+s_i^3/k^{1/q_*}). \tag{1}
$$
This is the rich-circle tail of the respective input and the
ordinary line estimate, used only at polynomially growing $k$.
Let $u=n^b$ and $V=n^{s/2+\delta}$, with $0<b<s/2$ chosen
in §6.

First delete every candidate whose endpoints lie on any
carrier containing between $u$ and $V$ marks of that part.
In a dyadic class with between $k$ and $2k$ marks, a carrier
allows at most $O(k^2 R)$ copies. The total loss over all
classes and parts is at most
$$
 O\left(n^{1+o(1)} R
       \left(V+S/u+S^2/u^{1/q_*-1}\right)\right). \tag{2}
$$
Indeed use $kJ_i(k)$, $s_i\le S$ and $\sum s_i\le n$.
The first term grows with $k$ and the other terms decrease.
This direct pair count will be $o(It)$.

Only above $V$ do we use the different-label argument.
Since $q_*\le1/4$, (1) gives $J_i(V)\ll n^{o(1)}s_i$.
Assign one available large carrier to each labelable pair.
Two different labels through a common endpoint intersect
in at most two points. The resulting number of ordered
different-label paths is at most
$$
 2R^2\sum_i J_i(V)^2\ll n^{1+o(1)}R^2 S=o(Iw t^2). \tag{3}
$$
At each mark retain just a largest label among its labeled
copies, as in §3 of the annular proof. Cauchy applied to the
discarded counts costs $o(It)$. The label equal to the support
at a mark costs $O(nt)$ more. The remaining labeled copies
on each list form a matching and are discarded at cost at
most $I/2$. Choose $t_0$ large enough. No surviving side now
lies on a carrier with at least $u$ marks in the part.

## 4. Weighted strip and cyclic errors [PROOF]

Use the weights $\sqrt{g_xg_y}$ on candidate arcs with endpoints
$x,y$. By [the four-weight inequality (2)](quadrangle-four-weights.md),
the mixed square is $\gg w^6t^2$. The total number $D_x$
of incident candidate copies satisfies
$D_x\le 2td_x$, $\sum D_x\le 2It$, $g_xD_x\le 2tw$.
The repeated-index error in [the strip](quadrangle-strip.md)
is $O(R^2\sum_x g_x^2D_x^2)=O(R^2t^2 wI)$.

For the cyclic or collinear rectangles apply the truncated
cubic moment in [the carrier proof, §3](quadrangle-carrier-pruning.md)
at the mark $x$, with threshold $Ru$ and multiplicity bound
$R$. This covers all incident carriers that contribute since
all four marks are in one part. When bounding the product of
the two incident counts at the ends $x,y$ of a fixed side
by half the sum of their squares, keep the factor $g_x$ on
the square at $x$ and $g_y$ on the square at $y$. This is
valid since all four factors are at most one. The total cost
is therefore
$$
 O\left(R\sum_x g_x\left(RD_x^2\log(2n)+(Ru)^2D_x\right)\right)
 \ll R^2 wI t^2\log(2n)+R^3 u^2 It . \tag{4}
$$
It is $o(w^6t^2)$ by §6. This is the cubic moment with the
singleton subtraction, so only finitely many carriers enter.

## 5. All extra vertices, including endpoint ties [PROOF]

The independent audit suggested exploiting $g_b d_b\le w$
to count the remaining two sides through $q$ when $D$ carries
$bp$ and also contains $a$. We use this and invert at $p$ to
sum over all $D$ at once. No part-dependent rich-support
deletion is required.

Fix $p$ with $d_p>0$. Invert around $p$. All $d_p$ supports
selected at $p$ become distinct lines. Give each inverted
neighbor $a$ weight $m_{pa}$, the multiplicity of the
surviving physical pair, at most $R$. These weights sum to
at most $2t d_p$. The total incidence weight of these points
with those lines is
$$
 B_p=\sum_{D:\ p\text{ selected on }D}
       \sum_{a\ne p:\ a\in D} m_{pa}
 \ll R^{1/3}t^{2/3}d_p^{4/3}+t d_p+R d_p. \tag{5}
$$
Indeed sample each point with probability $m_{pa}/R$ and
apply the ordinary point-line estimate and concavity. We count
full incidence at $a$, with no selection assumption there.

Every term of (5) has already chosen the support $D$ and a
copy $ap$. There are at most $2t$ choices of $bp$ on that
support from $p$. Given $b$ there are at most $2t d_b$ choices
of $bq$ followed by at most $R$ choices of $aq$. Keep the
two factors $g_b$ and $g_p$. Thus all rectangles of this
type cost at most
$$
 O(t^2 R w\sum_p g_p B_p)
 \ll I t^2 R w\left((R t^2 w)^{1/3}+t+R\right). \tag{6}
$$
Here $g_p d_p^{1/3}\le w^{1/3}$. By symmetry the same estimate
covers every extra vertex on any side support. The upper count
ignores all tags and crossing requirements, with a bounded
factor for roles. In particular every opposite endpoint contact
of a genuine rectangle is included, since the four physical
marks are distinct. So are coincident supports. After this
subtraction the positive sign tests of the strip yield one
transverse interior crossing of the chosen opposite arcs.
The argument also applies if an endpoint is an omitted mark
on the other support.

## 6. Power verification

All tests below are strict before the losses in $R$ and $V$.
Put $B=(5v-1+a-3r)/2$. The conditions suffice in the form
$$
\begin{aligned}
 & 2r<4v-1, \qquad 0<b<\min(s/2,B),\\
 & r+\max\{s/2,s-b,2s-(1/q_*-1)b\}<v+a,\\
 & r+\max\{a,(r+2a+v)/3\}<4v-1 .
\end{aligned} \tag{7}
$$
The first test controls (3), the repeated indices and the
first term of (4), as well as the last summand of (6).
The condition $b<B$ pays for the second term of (4). The
next line pays for (2) and the last for the rest of (6).
In particular all errors after taking squares are compared
to **$w^6 t^2$** at the actual $v$.

To choose $b$ put
$$
 b_-=\max\{0,s-v-a+r,(2s-v-a+r)/(1/q_*-1)\}.
$$
We have $b_-<s/2$ since $s/2<v+a-r$ by the first
test and $q_*\le 1/4$. We also have $b_-<B$. Take the
midpoint of $b_-$ and $\min(B,s/2)$. For clarity, solving
the individual affine inequalities for $a$ gives the following
upper bounds at the limiting ends of the $v$ interval.

| input and $v$ | $2r<4v-1$ | $B>0$ | $B>s-v-a+r$ | $(1/q_*-1)B>2s-v-a+r$ | $r+a<4v-1$ | $r+(r+2a+v)/3<4v-1$ |
|---|---|---|---|---|---|---|
| Ezra et al., $1/3$ | $1/12$ | $1/3$ | $1/39$ | $1/39$ | $2/15$ | $1/21$ |
| Ezra et al., $4/11$ | $9/44$ | $6/11$ | $18/143$ | $18/143$ | $12/55$ | $3/22$ |
| Chan and Zheng, $1/3$ | $1/9$ | $1/3$ | $1/19$ | $13/231$ | $1/7$ | $1/15$ |
| Chan and Zheng, $16/45$ | $26/135$ | $104/225$ | $104/855$ | $104/825$ | $64/315$ | $29/225$ |

The bound from the third column of tests is smallest at both
endpoints in each row. Its interpolation, minus $\epsilon$,
is precisely $\log_n T$. Hence (7) holds by affinity and
the strict margin absorbs $o(1)$ in the range of $v$.
One can take $\delta$ small enough uniformly. Finally
$K_0\le n^{3v_{\max}-1+o(1)}$ gives the last column
of §1. The proof does not give a new bound on the contribution
of widely separated plane labels.
