# Two planes marked at their common line

[Provisional hand proof with a finite comparison. Independent review requested.] In the deterministic four-colour problem of [four-palette (7)](four-palette.md), write $S=33+A$ on a binary three-space, and $a=\mathbb E A$. In the notation of [plane repair](plane-repair.md) we obtain, in limits,
$$
             a\ge 3/10,\qquad
             \frac{37}{14580}\le\frac{s_\infty}{6\cdot3^7}
                           \le\frac{1895}{746496}.                 \tag{1}
$$
This captures at least $9472/9475$ of the field construction. The host interpretation is only for the random three-tag lifts in four-palette under the subcubic monochromatic seven-point nonsail hypothesis. The ratio refers to the total count, including the baseline 33.

The further shift in [shifted planes](shifted-planes.md) settles the gap subject to the stated proof dependencies. The checker now also tests the shifted price and reports the shifted slacks. Its displayed profiles use the coordinates here, so multiply the fourth entry by the first for the shifted note's ordered cross count.

## 1. Local inequality

For a plane $W$ let $J(W)$ indicate a colour owning all seven lines, where the owner of $L$ is the unique $\chi(L)$ with omission sum zero. For $L\subset W$, mark
$$
             Q(W,L)=1_{k_{\chi(L)}(W)=4}.
$$
On a four-space take the fifteen planes and put $m=\sum J$, $A_U=\sum A$. Let $h$ count ordered pairs of distinct planes with both marked at their common line, and $g$ count ordered pairs with the first plane of indicator one and the second marked at the common line. The key inequality is
$$
 m(15-m)+\tfrac{13}{40}(h-g)
             \ \le\ \tfrac{77}{15}A_U+4-\tfrac4{15}m.             \tag{2}
$$

For $m=0$ each plane with a mark costs at least one, uses just four marked lines, and has two other incident planes per marked line. Thus $h\le8 A_U$. For $m>0$ the [integer checker](check_shared_lines.cpp) takes the joint normalized enumeration of [palette variance §1](palette-variance.md), with extra data for each colour. Normalize one indicator-one plane and put its owner at zero. For each of the 14 other planes and each colour with $k=4$, record its four owned lines, indexed by their two smallest nonzero points. Each new record adds twice the previous multiplicity of the line to the ordered count. The normalized first plane has no marks. The counts for **all four** colours add to $h$, because two marks at a common line automatically use the same colour. Marks of colours other than zero cannot be dropped from $h$. For $g$ only zero matters. Every indicator-one plane has that owner and intersects each plane with $k_0=4$ on a line owned by zero, giving $g=m\,\#\{W:k_0(W)=4\}$.

With $T$ the number of planes with some $k=4$ and $t_0$ the number with $k_0=4$, the checker obtains 1,791 profiles $(m,A_U,T,t_0,h,\text{slack})$, using the slack of (2) multiplied by 120. The equality profiles in the first five entries are
$$
 (1,2,2,0,0),\qquad (4,8,8,8,32),\qquad
 (8,7,7,7,0),\qquad (15,0,0,0,0).
$$
The minimum scaled slacks at two and three indicator planes are 524 and 10,848. This comparison uses joint compatibility through the whole four-space. In particular at the first equality case neither of the marked planes has owner zero at its marks.

## 2. A square on the line

Put $p_c=\mathbb E J_c$ for the individual indicator means, $p=\sum p_c$, and $v=p-\sum p_c^2$. For a uniform line $L$ write $P_L,Q_L$ for the conditional means over its incident planes of $J(W)$ and $Q(W,L)$. On a uniformly ordered pair of distinct planes of a uniform four-space the common line is uniform, and given this line the planes are independent uniform extensions conditioned on being distinct. Removing that conditioning costs $o(1)$. Thus in limits
$$
 \frac{\mathbb E m(15-m)}{210}=p-\mathbb E P_L^2\ge\tfrac47 v,\qquad
 \frac{\mathbb E(h-g)}{210}=\mathbb E (Q_L^2-P_LQ_L)
                                \ge-\tfrac14\mathbb E P_L^2 .
$$
The first comparison is the individual Fourier variance bound of plane repair §6, before applying the four-space cost. The second keeps the same owner and the same line in both terms. In particular $\mathbb E P_L^2\le p-4v/7$. Substituting these into (2) gives
$$
                 77a\ge\tfrac{519}4 v-\tfrac{209}{16}p-4.          \tag{3}
$$
The discarded nonnegative term on the right is $(273/4)\mathbb E(Q_L-P_L/2)^2$.

## 3. Numerical consequence

Suppose $a\le .30$. By [one column §3](one-column.md), $p\ge1/3$. By [plane repair](plane-repair.md) and [matrix seeds](matrix-seeds.md), all $p_c$ are at most $z=.2995$, since otherwise $a\ge159/512$. Thus on $[1/3,2z]$ we have $v\ge p-z^2-(p-z)^2$. Substitution gives an increasing lower bound on $a$, equal at $1/3$ to
$$
                      554608843/1848000000>.30.
$$
For $p\ge2z$ use $v\ge (1-z)p$, which matches at $2z$ and again gives an increasing lower bound. This proves (1), with the host transfer from four-palette §§6,8–9. The gap to the field construction is still open. In particular the price of an isolated indicator plane and that of a four-space with four indicator planes can be tight in (2) without saturating the Fourier bound and the line square at the same time.
