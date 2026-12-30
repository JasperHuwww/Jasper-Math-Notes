# Changing all four cyclic shifts in the weighted sum

Local manuscript continuing [the one-list estimate](quadrangle-shift.md).
Use [the original quadrangles](rank-four-quadrangles.md) in the excess
range. Write $a,C,p,D,b,F,q,E,a$ for the cycle, $w=I/n$,
$U=\epsilon w^4/n$, $\ell=\log(2n)$ and $L=\max(1,\log\log n)$.
All weights retain the original $W_{ab},\gamma_p,\gamma_q$ and all
original eligibility tests at shift one.

## Result [PROOF using the incidence and lens estimates]

After $o(I)$ extra gap deletions, change any nonempty subset of
$s$ sides to arbitrary chords between marks on their lists. On
a changed side on $G$ give each chord coefficient of absolute value
at most $J/h_G$, where $h_G$ is the **original** list length.
Retain four distinct circles and vertices, $W_{ab}\ge U$, and
the weight $U\gamma_p\gamma_q/W_{ab}$. Retain the vertex and
circle cutoffs of §1 even for changed sides. Other tests may be
dropped for the upper bound.

The sum of the **absolute** contributions is

$$
 O\left(n^{2-s/9}(J\ell^3)^s\right),\qquad 1\le s\le4. \tag{1}
$$

There is no requirement that a changed pair be adjacent on any
list. In particular any selection of at most $n^{1/10}$ frequencies
on **each** list can be subtracted simultaneously from all four
successor kernels at a total cost of $o(n^2)$. The estimate holds
even relative to the original path mass separately on each diagonal.
It does not bound the product of the four remaining kernels.

## 1. Pruning and notation

Let $d_x$ count *all* original circles geometrically through $x$,
including incidences not selected. Use
[the incidence bound and lens estimate](quadrangle-rich-traces.md)
from [Ezra, Raz, Sharir and Zahl, Theorem 1 and §5.1](https://arxiv.org/pdf/2012.04204).
In particular $w\ll n^{4/11}\ell^{2/11}$. Put

$$
 H=n^{2/3}w^{-5/6}\ell,\qquad
 R_0=\left\lceil(n^{1/2}\ell^2/w)^{2/3}\right\rceil .
$$

Discard vertices with $d_x>H$, circles with $h_G<w/\ell$, and
gap copies on pairs with original multiplicity $\mu_{xy}>R_0$.
The last test applies to genuine edges only. Circle and pair
deletions cost $O(I/\ell+n)$ as in the trace note. Since
$H\gg n^{4/11}\ell^{28/33}$, the degree tail in
[the order calculation, §2](quadrangle-orders.md) applies also
to $d_x$. Summing dyadically, the cost of the vertex deletion
is at most

$$
 O(n\ell+n^2/H^2+n^{9/5}\ell^{2/5}/H^{6/5})=o(I).
$$

Indeed the second term divided by $I$ is
$n^{-1/3}w^{2/3}/\ell^2$, and the third gives $\ell^{-4/5}$.
A lost incidence costs at most two gaps. Such deletions preserve
$\Omega(w^6)$ by the original load bound. All remaining genuine
multiplicities $m_{xy}$ are bounded by $\mu_{xy}$ and $R_0$,
and $\sum_y m_{xy}\le2d_x$.

For an ordered pair of distinct endpoints on $G$, one may use
either of the two cyclic directions, with the index in
$\mathbb Z/h_G$. A genuine term requires a surviving oriented gap
at shift one. A chord term costs at most $2J\ell/w$ after summing
directions. One may use the common extension which gives zero
to a shift-one occurrence if that directed gap was deleted and
otherwise allows every nonzero shift. At no stage are new neighbors
created by reindexing after a deletion.

## 2. Two path bounds at fixed endpoints

Fix $a,b$ with $W_{ab}\ge U$ among surviving vertices. Ignore
all restrictions between the paths, bounding coefficients by their
envelopes even if they depend on all other data. A genuine path
has total weight at most $W_{ab}$, including the intermediate
factor $\gamma_p$.

**One changed side.** Suppose $ap$ is genuine. Invert about $b$.
The circles through $b$ become at most $H$ distinct lines. The
images of $p\ne b$ have weights $m_{ap}\gamma_p\le R_0$ with
sum at most $2H$. Each candidate for the chord $pb$ gives an
incidence. The weighted point-line bound gives path mass at most

$$
 O\left(\frac{J\ell}{w}
  (R_0^{1/3}H^{4/3}+H+R_0H)\right)
 \ll \frac{J\ell}{w}R_0^{1/3}H^{4/3}.
$$

For the weighted bound, sample each image independently with
probability its weight divided by $R_0$, use the simple crossing
estimate for the sampled points and the lines, then take expectations
by concavity and multiply by $R_0$. Here $H/R_0^2\to\infty$.
The other placement follows by exchange of $a,b$. Dividing by
$W_{ab}\ge U$ gives a relative bound

$$
 B_1\ll J\ell^3 n^2 w^{-19/3}. \tag{2}
$$

**Two changed sides.** Choose a circle through $a$ and a distinct
one through $b$. There are at most two possible intermediate points,
irrespective of their marks. Using $\gamma_p\le1$, the path mass is
at most $2H^2(2J\ell/w)^2$. Dividing as before gives

$$
 B_2\ll J^2\ell^4 n^{7/3} w^{-23/3}. \tag{3}
$$

Keeping distinct circles within this path is essential to this
argument. The bounds also allow intermediate points at incidences
outside the selected relation if chord coefficients are defined there
and still satisfy the same envelope.

## 3. Product and frequency calculation

Put $B_0=1$. If $i,j$ sides change on the two paths respectively,
the bound at $(a,b)$ is $UW_{ab}B_i B_j$. In particular the
denominator is not replaced by a count on the new graph.
Both (2) and the square root of (3) are
$O(J\ell^3 n^{7/6}w^{-23/6})$ since $w^3\ge n$ eventually.
Summing uses $U\sum W_{ab}\le2\epsilon w^6$. For $s=i+j\ge2$,
$6-23s/6<0$, so $w\ge n^{1/3}$ proves (1). For $s=1$ use
(2) directly, giving $O(J\ell^3 n^2 w^{-1/3})$. This proves
(1), with a lower log power than in the previous one-list estimate.

For each side $e$ and any set $\Lambda_e$ of at most $J$ frequencies
on its oriented list of length $h$, set

$$
 A_e(t)=\frac1h\sum_{k\in\Lambda_e}
       \exp(2\pi i k(t-1)/h),\qquad
 T_e(t)={\bf1}_{t=1}-A_e(t).
$$

Use the common extension in §1, zero for repeated vertices or
circles. The extension must agree with the desired tested weight
when all four shifts equal one. On expanding $\prod_e T_e$, the
all-delta term is the original surviving weight. All 15 other terms
together cost $o(n^2)$ even in absolute value if
$J\ell^3=o(n^{1/9})$. This remains true for any subfamily specified
by extra tests. The result localizes the large mass to the product
of the four complementary frequency sums. A single prescribed shift
is still uncontrolled.

## 4. A stronger estimate on the support of genuine endpoint pairs

Here keep the additional test that **each** changed pair $xy$ has
$\mu_{xy}>0$. The chord on its chosen circle need not be consecutive.
Let $N_x=|\{y:\mu_{xy}>0\}|$ and $H_{xy}$ count *all* circles through
both points. We claim one may delete $o(I)$ more genuine gap copies
and mask out the corresponding endpoint pairs so that

$$
 H_{xy}\le T\mu_{xy},\qquad
 T=\ell^2 n^{10/11}w^{-7/3} \tag{4}
$$

on every remaining pair. Indeed $\sum N_x\ll n^2/w^2$ by the
original support estimate. Invert at each surviving $x$, take the
$N_x$ images of its neighbors and the $d_x$ lines. The point-line
bound followed by Hölder gives

$$
 \sum_{x:d_x\le H}\sum_{y:\mu_{xy}>0} H_{xy}
 \ll
 \sum N_x+\sum d_x+
 (\sum N_x)^{2/3}\left(\sum_{x:d_x\le H}d_x^2\right)^{1/3}.
$$

The middle sum is $O(n^{15/11}\ell^{2/11})$ and the second moment
is $O(n^{19/11}\ell^{4/11})$ by the full-incidence version of
[the degree estimate](quadrangle-orders.md), since $H<n^{1/2}$.
The right side is $o(TI)$ by the two endpoint bounds on $w$.
Thus the pairs violating (4) cost $o(I)$ in genuine gaps. Use the
mask on every chord in this version.

Now each changed side on a fixed pair costs at most
$2J\ell H_{xy}/w\le (2J\ell T/w)\mu_{xy}$, independently of
all other side choices. The absolute bound for $s$ changes is

$$
 2\epsilon w^6(2J\ell T/w)^s. \tag{5}
$$

For $s=1$ this is $O(J\ell^4 n^{62/33})$ since the power of $w$
is $8/3$. For $s\ge2$ the power is negative and the bound is
$O(n^2(J\ell^3 n^{-20/99})^s)$. Thus $J=n^{3/25}$ is allowed
for $o(n^2)$ in all mixed terms. Even $J=n^{1/5}$ gives
$o(w^6)$ on this mask. No statement about averages without the
mask follows from (5). The unmasked estimate is (1).
