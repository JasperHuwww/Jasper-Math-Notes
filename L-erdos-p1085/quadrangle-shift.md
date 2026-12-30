# A bound for averaging the cyclic shift on one opposite circle

Local manuscript. The goal is the original weighted sum of ordered
quadrangles $(a,p,b,q)$ with supports $C,D,F,E$ in cyclic order.
Here $F=C'$ in [the fixed-list calculation](quadrangle-orders.md).
The following estimate accounts for a single list at a time and
leaves the contribution from its high frequencies open.

## Result [PROOF using the incidence estimate]

Use the [original weights](rank-four-quadrangles.md) with $w=I/n$,
$\ell=\log(2n)$, $L=\max(1,\log\log n)$, $U=\epsilon w^4/n$.
Under the excess assumption, after $o(I)$ further gap deletions,
replace the choice of the successor of $q$ on $F$ by a cyclic kernel
whose individual coefficients are at most $J/|P_F|$ in absolute
value. Keep all other gaps, the normalization, and the original
eligibility condition. The sum of the **absolute** contributions
is at most

$$
 O\big(J n^{17/9}\ell^{20}\big). \tag{1}
$$

No normalization of the kernel is required. In particular this is
$o(n^2)$ even for $J=n^{1/10}$. The result applies also to predecessor
instead of successor, and to any one of the four supporting circles.
When changing the orientation, use the intermediate of the two-step
path as the fixed vertex and vary the end of the diagonal.

## 1. Precise comparison and deletions

Use the extra deletions of [the trace note](quadrangle-rich-traces.md)
with

$$
 R_0=\left\lceil(n^{1/2}\ell^2/w)^{2/3}\right\rceil,\qquad
 M=\ell^5 n^{19/18}/w^2 .
$$

Take $B_a$ to include the original punctured two-step ball, with
$\sum_a|B_a|\ll\ell^{10/3} n^2/w^2$. The extra routes in §5 of
that note are optional. The number of vertices with $|B_a|>M$ is
$O(n^{17/18}\ell^{-5/3})$, so deleting their incident gaps costs
$o(I)$ as before. Delete all gaps on circles with fewer than
$w/\ell$ marks, at cost at most $I/\ell$. For all remaining
circles $h_F=|P_F|\ge w/\ell$. Use the original orders, allowing
positions next to deleted gaps to remain in each list.

Fix a surviving gap on $E$ between $q$ and $a$, a surviving circle
$F$ through the marked point $q$, and one direction on $F$.
Let $b_j$ be the mark $j$ steps from $q$ in that direction,
$j\in\mathbb Z/h_F$. At $j=1$ the term $f(j)$ is the original
sum over $p,C,D$ at $b=b_j$, including the requirement of a surviving
gap $qb$ on $F$. At any other index, permit the chord $qb$ on $F$
without requiring adjacency. The term is zero if vertices are
repeated, and we still impose $W_{ab}\ge U$. The other three sides
remain surviving gaps. Tests for the cyclic pattern, eligibility
and full rank can be kept throughout. For either direction

$$
 0\le f(j)\le U\gamma_q\,{\bf1}_{b_j\in B_a}. \tag{2}
$$

Indeed summing over the other path costs at most $W_{ab}$, which
cancels its own denominator. This path is a **genuine original**
two-step path from $a$ to $b_j$. No shifted adjacency is used
in its definition. This is why the estimate does not simultaneously
change the other two-step path.

Replace $f(1)$ by $\sum_j c_j f(j)$ with $|c_j|\le J/h_F$.
The coefficients may depend on the fixed data. The argument bounds
the sum of $\sum_j|c_j|f(j)$ over all this data. By reversing the
cyclic order or exchanging intermediate vertices, any one changed
gap admits the same domination. When necessary drop the eligibility
test on the path used for the upper bound.

## 2. Summing the trace lengths

Let $\bar\mu$ denote surviving multiplicities, $t_{aF}=|P_F\cap B_a|$
and $V_{aF}=\sum_{q\in P_F}\bar\mu_{aq}\gamma_q$. By (2) and the
minimum list length the desired sum is at most

$$
 \frac{2 JU\ell}{w}\sum_{a,F} t_{aF} V_{aF}. \tag{3}
$$

Two estimates will be used. First $V_{aF}\le R_0 t_{aF}$ since
all the $q$ with positive multiplicity are neighbors of $a$.
Second,

$$
 \sum_{a,F} V_{aF}
 \le\sum_q |\{F:q\in P_F\}|\gamma_q D_q\le wI.
$$

Use the second bound for $t_{aF}\le r$, with
$r=n^{17/9}/w^5$. We have $r\to\infty$ since the planar incidence
bound gives $w\ll n^{4/11}\ell^{2/11}$. For larger traces use
the first bound and the rich-circle estimate of §2 of the trace note.
Explicitly for $m_a=|B_a|\le M$ the number of $F$ with
$t_{aF}\ge h$ is
$O(m_a/h+m_a^2/h^3+m_a^3\ell/h^{11/2})$. Multiply by $4h^2$
and sum from $r$ to $m_a$ on dyadic scales. This gives

$$
 \sum_{F:t_{aF}>r} t_{aF}^2\ll m_a^2 +m_a^3\ell/r^{7/2}.
$$

Using $\sum_a m_a\ll\ell^{10/3} n^2/w^2$ in (3) and collecting
factors, the bound is

$$
 O\left(
 J\ell\, r w^5+
 J\ell^{13/3} n w R_0\left(M+\frac{M^2\ell}{r^{7/2}}\right)
 \right).
$$

The three terms, ignoring logarithms and the factor $J$, are bounded
respectively by

$$
 n^{17/9},\quad
 n^{43/18}w^{-5/3}\le n^{11/6},\quad
 n^{-19/6}w^{83/6}\ll n^{41/22}\ell^{83/33}.
$$

The largest log exponent in this calculation is
$13/3+4/3+10+1+83/33<20$. This proves (1).

## 3. What is localized

For each fixed list in §1 expand the exact delta at shift one as

$$
 {\bf1}_{j=1}=\frac1{h_F}\sum_{t=0}^{h_F-1}
       \exp(2\pi i t(j-1)/h_F).
$$

The total contribution from any at most $n^{1/10}$ frequencies
per such list, even chosen separately for that list, is $o(n^2)$
by (1). In fact the same bound holds for the sum of the absolute
values of the individual normalized Fourier coefficients in that
selection, by the triangle inequality. Likewise uniform averaging
over an interval of at least $h_F/n^{1/10}$ possible shifts costs
$o(n^2)$ for the whole family.

The critical test is the actual single shift, not its average.
Consequently an excess family must retain its large mass in the
remaining Fourier terms. The derivation does not establish
independence between the cyclic shifts or cancellation among
the remaining terms. For sparse nonnegative sequences a large value
at a prescribed single index is consistent with small individual
Fourier coefficients.
