# Extending a weighted root while excluding conflicts between columns

This note refines [the triple argument](quadrangle-triple-extension.md).
Section 1 is finite and uses no cutting theorem. The application
in §§2–3 uses [Chan and Zheng, Theorem 1.1](https://arxiv.org/pdf/2612.08300#page=3)
as a preprint input through [the hereditary transfer](quadrangle-cutting-transfer.md).
This application works throughout the excess range, including
$K_0=n^{o(1)}$. It removes the lower bound on $K_0$ in §5
of the triple proof for this branch. No argument here verifies
the full cutting preprint.

## 1. Finite weighted estimate [PROOF]

Within disjoint parts of at most $S$ marks and total size at
most $n$, put $z_{xy}=m_{xy}/R\in[0,1]$ for the current
undirected multiplicities, with zero diagonal. For this section
the $z$ may be arbitrary symmetric weights of this kind.
The row and column factors $\alpha_x,\beta_x$ belong to $[0,1]$.
Take $0<g_x\le1$ with
$$
   g_x\sum_y z_{xy}\le d,\qquad
   \sum_i\left(\sum_{x\in i}1/g_x\right)^2\le B_2 .
$$
A root $(a,b;p,q)$ on four distinct marks has mass bounded by
$$
 R^4\alpha_a\alpha_b\beta_p\beta_q
        z_{ap}z_{aq}z_{bp}z_{bq}.
$$
Allow an arbitrary forbidden relation on rectangles, invariant
under reordering within each shore. Its raw mass $\mathcal C$
is the sum of $R^4 z_{ap}z_{aq}z_{bp}z_{bq}$ on ordered
forbidden rectangles, ignoring the vertex factors.

Define
$$
 h_{pq}=\sum_a\alpha_a z_{ap}z_{aq},\qquad
 \widehat h_{pq}=\sqrt{g_p g_q}\,h_{pq}\le d.
$$
The bound follows by taking the geometric mean of the two
degree estimates. For a third row $c$ distinct from $a,b$
put
$$
 l_i=\beta_i\sqrt{g_i}\,z_{ai}z_{bi}z_{ci},\qquad t=\sum_i l_i.
$$
Here and below the list $l$ depends on the ordered row triple.
In its positive support put an undirected conflict between
two different columns when **any** two of $a,b,c$ give a
forbidden rectangle there. Write
$$
 D_i=\sum_{j:\,ij\ {\rm conflict}}l_j,\qquad
 Q=\sum_i l_i D_i.
$$

Fix $T\ge4$, $M\ge4$, $0<\theta\le 1$ and $J\ge1$.
For given $p,q$, call $c$ suitable for the root when $l_p l_q>0$,
$t>M$, $p,q$ do not conflict, $D_p,D_q\le t/8$ and
$Q\le t^2/(128J)$. Count roots of positive mass with
$\widehat h_{pq}<T$, or with at least $\theta\widehat h_{pq}$
unsuitable third-row weight, where each $c\ne a,b$ is given
weight $\alpha_c\sqrt{g_p g_q}z_{cp}z_{cq}$.
The total mass of these roots is at most
$$
 \boxed{R^4 B_2 T^2+
 \frac{O(1)}{\theta T}
        \left(R^4 n S^2 M^2 + Jd\,\mathcal C\right).} \tag{1}
$$

For the first failure sum the pair squares
$R^4 h_{pq}^2\le R^4 T^2/(g_p g_q)$. For the second,
multiply the root bound by the third-row weight.
The result is exactly
$$
 R^4\alpha_a\alpha_b\alpha_c\,l_p l_q.
$$
This is where the factor $\sqrt{g_p g_q}$ in the additional
row weight matters. On triples with $t\le M$, summing over
$p,q$ costs at most $M^2$. There are at most $n S^2$ triples.
On each other triple the mass $l_p l_q$ with an unsuitable
pair is at most $(1+16+128J)Q$. Indeed the conflict itself
costs $Q$, the two large-degree tests each cost at most $8Q$,
and when the $Q$ test fails even $t^2$ costs at most $128JQ$.

Now expand $Q$ for the row triples. For conflicts involving
$a,b$ at $p,q$ the sum over $c$ contributes at most
$\sqrt{g_p g_q}h_{pq}\le d$ after keeping the two square
roots. This costs at most $d\mathcal C$ with the $R^4$
restored. The other two choices of row pair cost the same.
Divide by $\theta T$ to finish (1). In particular there is
no ratio of two different column codegrees in (1).

A root outside these tests has suitable third-row weight at least
$(1-\theta)\widehat h_{pq}-2$, allowing for the two excluded
rows. For each such triple, outside the two neighborhoods of
$p,q$ remove all columns with $D_i>t/(16J)$. The total removed
mass including both neighborhoods is at most $3t/8$.
Selecting any remaining column and removing it and its
neighbors costs at most $1+t/(16J)$. Hence for
$4\le J\le M/16$, starting from $p,q$ we may select
$\lfloor J\rfloor$ additional pairwise compatible columns.
At every step $\gg t$ mass of choices remains, also allowing
an extra forbidden list of mass at most $t/16$ chosen at
that step. For this assertion take $M\ge64$ so the cost
of the original two columns is small. All marks are
distinct since $z_{xx}=0$.

## 2. Applying the estimate to actual cyclic failures [LIT + PROOF]

Use $P=n^{1/3}$, $k=K_0=w^3/n$, $w=P k^{1/3}$ and $I=nw$.
In the original pruned family take $g_x=\gamma_x$ at positive
degrees and $g_x=1$ otherwise. Take $\alpha=1,\beta=g$ or
the reverse for the two orientations. The factor $U/W_{ab}$
in the original weight is at most one. These choices give
the root bound in §1 **in both directions**, without assuming
that all marks have comparable degrees.

Use an arrangement partition with reciprocal weights $1/g_x$
as in [the four-weight proof, §§1 and 4](quadrangle-four-weights.md)
at scale one, with a large fixed constant. Thus
$S\ll P k^{-2/3}$ and $B_2\ll n S$. One may use the common
partition of [induced extensions, §§4–5](quadrangle-induced-trees.md),
since its original selected-degree weights dominate $1/g_x$
up to a factor of two in reciprocal cost. Require the current
family to have no side on a carrier of $\ge u=P^{39/100}$
marks of the part, as achieved there after the matching
deletion. All estimates apply to arbitrary subsets of this
prepared family. Delete gaps on pairs above the additional cap
$$
 R=\left\lceil P^{1/4+\delta} k^{-1/4}\right\rceil,\qquad
                    \delta=1/2000 .
$$
By the cutting transfer (3) this costs $o(I)$ using a
sufficiently small fixed power loss. Also $k\le P^{1/5+o(1)}$
by (4) there. The cap $D_x\le\sqrt n$ on frozen degrees
costs $o(I)$ more. All root data are unchanged.
Take $d=w/R$.

Forbid four marks on one generalized circle. By the
[truncated moment](quadrangle-carrier-pruning.md), §3, and
[the degree estimate](quadrangle-connector-codegrees.md), §2,
$$
 \mathcal C\ll R^2 I H\log(2n)+R^3 u^2 I,\qquad
 H=n^{2/3} w^{-5/6}=P^{7/6}k^{-5/18}. \tag{2}
$$
This is a raw count. Both ends of every side are below
the carrier threshold $Ru$ in multiplicity mass. The first
term uses $\sum_{D_x\le\sqrt n}D_x^2\ll IH$, which follows
from [Janzer et al., Corollary 1.12](https://arxiv.org/pdf/2411.07188#page=4).
No third-vertex or singular estimate is needed in (2).

Choose
$$
 T=P^{99/200} k^{5/6},\qquad
 M=P^{6/25} k^{3/2},\qquad
 J=\lceil k\rceil,\qquad \theta=P^{-1/1000}.
$$
Then the deficient **original** mass of (1) is $o(n^2)$
simultaneously for both orientations. For verification the
powers of $P,k$ in the four summands after division by $n^2$
are given below. Ignore a single logarithm in the third row.

| contribution | $P$ exponent | $k$ exponent |
|---|---:|---:|
| $R^4 n S T^2$ | $-1/125$ | $0$ |
| $R^4 n S^2 M^2/(\theta T)$ | $-3/250$ | $-1/6$ |
| $Jd R^2 I H/(\theta T)$ | $-1/12+1/200+1/2000+1/1000$ | $11/36$ |
| $Jd R^3 u^2 I/(\theta T)$ | $-11/50+1/200+2/2000+1/1000$ | $1/3$ |

All powers stay strictly negative after including the
$P^{1/5+o(1)}$ upper bound on $k$. The geometric mean
factor in (1) avoids the additional $H/w$ in the third row.

## 3. Obtaining the simultaneous full-rank drawing [PROOF]

Start with the original weight $\gg w^6$ on all four actual
deep sides of [induced extensions, §5](quadrangle-induced-trees.md).
The two extra cap deletions above cost $o(w^6)$ by the original
gap load. Remove pairs with fewer than $\xi k$ current deep
copies for small fixed $\xi>0$. This loses $O(\xi n S k)$ copies,
hence an arbitrarily small fraction of the root weight.
Apply §2 on this resulting graph. Each remaining root admits
in either orientation a third row and $\lfloor c k\rfloor$
additional columns, with **every** four-cycle noncyclic,
where $c>0$ is any sufficiently small fixed constant.
The two orientations need not be combined into one drawing.

Choose the vertex lists for each root vertex tuple before
selecting its four copies. By the product argument of
[triple extension, §4](quadrangle-triple-extension.md),
avoiding extra old-support incidences with these new marks
in both lists loses an arbitrarily small fraction of $w^6$
for $c$ small compared with $\xi$. Then keep those root
copies fixed and choose the other gap copies greedily from
the deep lists. Every previously forbidden extra mark costs
at most one support and each completed noncyclic rectangle
costs at most one more for rank. There are at most
$3+\lfloor ck\rfloor$ extra marks and
$2(1+\lfloor ck\rfloor)$ completed rectangles per new edge.
Consequently all four-cycles can be made rank four at once,
with exactly the specified incidences on the entire drawing.

Thus throughout the excess range, conditional on the cutting
input, **original** mass $\gg w^6$ admits the above two
extensions to $K_{3,2+\lfloor ck\rfloor}$. This conclusion
includes actual full-rank crossed subrectangles on every
three columns by crossing parity. The argument does not
yet force the original root itself to cross.

## 4. Every root copy outside the deficient set [PROOF]

In this preprint-dependent branch there is a stronger statement.
One can extend **each** nondeficient full-rank root, even a
prescribed crossed root whose support choices were selected
after seeing all crossings. To do so make one more deletion
before the test in §2. Remove each gap whose own support has
at least $v=P^{23/100}$ geometric marks in its part.
The rich-support calculation of [induced extensions, §3](quadrangle-induced-trees.md)
costs
$$
 O(n^{1+o(1)}(1+P/v^2+P^2/v^{9/2}))=o(I)
$$
since $2-9(23/100)/2=193/200<1$. Every relevant root support
now contains fewer than $v$ marks of that part. The third-row
choices have mass $\gg T$, each candidate of mass at most one.
Avoid the at most $4v$ marks of all four old supports other
than prescribed endpoints. Then for each successive column
choice use the same exclusions in §1, since $4v=o(M)$.
The original four choices do not have to be resampled.
Apply the greedy incidence and rank tests only to the new
edges. This proves the claim on a graph with minimum positive
multiplicity at least $\xi k$ and $c$ small compared with $\xi$.

In particular, start from **any** dense restriction of the
cleaned original gaps in [homogeneous stars, §3](quadrangle-homogeneous-stars.md).
Use the carrier cutoff and partition of the current proof in
the preparation, then impose the caps in §§2 and 4 and the
small-multiplicity floor. The losses beyond the cleaning can
be made less than half the density. The star proof applies
with these caps, since the free choice of a small fixed density
only changes constants, and these are the parameters of
[adaptive lists, §3](quadrangle-adaptive-lists.md) at $j=1$
or stronger. To spell this out, the usable path sum is
$\gg Iw$, the reciprocal denominator $O(nS)$, and the
repeated, cyclic and extra incidence costs are
$$
 O(I[R^2 w\log(2n)+R^3 u^2+Rw((Rw)^{1/3}+1+R)])=o(w^6).
$$
Use $g_xD_x\le w$ on the frozen degrees, and count only
supports of current copies in the inversion. Restore
completions at the fixed crossings within the chosen graph,
where one last singular choice costs a vanishing fraction.
This gives four-factor weight $\gg w^6$ on actual
full-rank crossed roots. In (1) use $\alpha=\beta=g$.
The same estimates give $o(n^2)$ deficient weight, since
the raw cyclic count already ignored all factors. The
remaining crossed roots all admit the two extensions of §3
while preserving the actual crossing on the specified copies.
Neither the extensions nor the roots in this assertion
need meet the original eligibility and normalization tests.
