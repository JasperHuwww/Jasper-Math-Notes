# Local reweighting at a single pivot

[PROOF, provisional hand proof] The following variant of [averaged flips §1](ramsey/averaged-flips.md) discards both incident shadow hypotheses for twists of small **unsigned** norm. It gives the one-pivot complement transfer on all groups by combining with the ordinary row-column cut on bounded degrees. It does not need the other two pivot counts. All measures are uniform probability measures, including on a restricted part.

## 1. Setup

Let $F$ be the occupied cells of a partial Latin table on $X,Y,Z$ of order $n$, $f=2F-1$. Write $P_s$ for the partial matching from rows to columns at letter $s$ and $G(x,s)$ for membership of $x$ in its domain. Let $T_{xy}$ be unitary blocks from a column fibre to a row fibre, with dimensions allowed to vary with the table. Use operators averaging the input, with kernels
$$
                 T,\qquad D=fT,\qquad R=FT=(T+D)/2.
$$
Write $T_i=T_{i,P_s i}$ locally. Suppose that in full units, with unused pairs contributing zero,
$$
 \eta=\mathbb E_{s,i,j}G(i,s)G(j,s)\left(
 |f(i,P_s j)+f(j,P_s i)|+
 \|T_{i,P_s j}T_j^*-T_iT_{j,P_s i}^*\|\right)=o(1).             \tag{1}
$$
Then
$$
                    \|T\|=o(1)\implies\|D\|=o(1).                \tag{2}
$$
There is no assumption on $G$, no full matching extension, and no cut assumption in (2). In particular $G$ can vanish on whole columns of the row-letter projection.

## 2. A local decomposition

For any $0<\delta<1$ and nonempty row set $A$, some $I\subseteq A$ has $p=|I|/n\ge c(\delta,|A|/n)>0$ with
$$
 G(i,s)=h(s)+B(i,s)+C(i,s),\quad h(s)=\mathbb E_{i\in I}G(i,s),
 \quad \mathbb E_{I,Z}|B|\le\delta,\quad
 \|C\|_{\mathrm{op},I\times Z}\le\delta\sqrt p.                   \tag{3}
$$
The constant can be taken uniform over $|A|/n$ bounded below. For clarity write $G_{\mathcal P}$ for averaging on row parts at each individual $s$, and work on $A\times Z$. Start with the trivial partition $\mathcal P$ of $A$ and put $a_0=|A|/n$. If $|\mathcal P|=m$, refine to $\mathcal P'$ until
$$
          \|G-G_{\mathcal P'}\|_{\rm op}\le
                         \delta\sqrt{a_0}/(2m)=\epsilon .
$$
This takes boundedly many binary splits of the whole partition. The fourth power of the residual norm is at most the normalized four-cycle trace, in turn at most four times the cut norm by testing the remaining edge against signed weights after freezing the two other vertices. A violating rectangle therefore gives a row split raising the squared norm of the projection by at least $\epsilon^8/16$, by orthogonality and Cauchy. All operator norms here use the indicated probability spaces.

If $\|G_{\mathcal P'}-G_{\mathcal P}\|_2^2>\delta^2/4$, start again with $\mathcal P'$ in place of $\mathcal P$. There are at most $4/\delta^2$ such restarts, so the final $m$ is bounded independently of $n$. Select a coarse part $I$ of relative size $q=|I|/|A|\ge1/(2m)$ where $B=G_{\mathcal P'}-G_{\mathcal P}$ has local mean absolute value at most $\delta$. Indeed the small parts occupy less than half and the large-error parts at most a quarter by the stopping condition. On $I$ the norm of $C=G-G_{\mathcal P'}$ is at most $\epsilon/\sqrt q\le\delta\sqrt p$. This proves (3).

## 3. Averaging with the reciprocal profile

For $I$ as in (3) let $p=|I|/n$, $h=h_I$, $0<\lambda<1$ and $w_s=1_{h(s)\ge\lambda}/h(s)$, zero on the omitted set. A subscript $I$ restricts output rows to $I$, so the adjoint averages over $I$. Let $a(i)$ be any row field of pointwise norm at most one on $I$. Then
$$
 \boxed{\quad
 \|D_I^*a\|_2^2\le
 \|D_I^*a\|_2\|T_I^*a\|_2+
       2\lambda+\frac{4\delta}{\lambda}
                     +\frac{\eta}{\lambda p^2} .\quad}            \tag{4}
$$
The factor $\sqrt p$ in (3) will pay for sampling a column of the restricted matching.

At a fixed $s$ consider the real part of
$$
 \mathbb E_{i,j\in I} w_s G(i,s)G(j,s)
   \langle D_{i,P_s j}T_j^*a(j),a(i)\rangle.                    \tag{5}
$$
By interchanging $i,j$ and using (1), the mean real part costs at most $\eta/(2\lambda p^2)$ in absolute value. Replace $G(i,s)$ by $h(s)$. The contribution of $B$ costs at most $\delta/\lambda$ by summing $j$ first with the integrand bounded. For the other error put
$$
 U_s(y)=\mathbb E_{i\in I}C(i,s)D_{iy}^*a(i).
$$
For every fixed $y$ apply (3) on each component of the vector-valued input. Thus $\mathbb E_{s,y}\|U_s(y)\|^2\le\delta^2 p$. The remaining error in (5) after averaging is bounded by
$$
 \lambda^{-1}\mathbb E_{s,j\in I}G(j,s)\|U_s(P_s j)\|
                 \le\delta/\lambda
$$
by Cauchy, since for fixed $s$ the column measure from $j\in I$ is bounded by $1/p$ times uniform. After replacement $w_s h(s)$ restricts to $h\ge\lambda$. Restoring the omitted letters costs at most $\mathbb E_{h<\lambda}h\le\lambda$ in full letter units. The resulting average is exactly $\operatorname{Re}\langle R_I^*a,D_I^*a\rangle$ since each occupied cell occurs once. Multiplying by two and using $2R_I=T_I+D_I$ proves (4).

## 4. A witness survives restriction

If $\|D\|\ge\sigma>0$, take a unit column field $v$ attaining the norm, and $a=Dv$. It has pointwise norm at most one by Cauchy. The set $A$ where $\|a(i)\|\ge\sigma/2$ has mass at least $3\sigma^2/4$. For **every** nonempty $I\subseteq A$,
$$
 \|D_I^*a\|\ge\operatorname{Re}\langle D_I^*a,v\rangle
             =\mathbb E_{i\in I}\|a(i)\|^2\ge\sigma^2/4.
$$
Here $a$ on the left denotes its restriction. Choose $\lambda$ small enough and then $\delta$ small enough that $2\lambda+4\delta/\lambda<\sigma^4/32$. On the set (3) the other two costs in (4) vanish since $\|T_I\|\le\|T\|/\sqrt p$, $\|D_I\|\le1$ and $p$ has a fixed positive lower bound. This contradicts (4), proving (2).

## 5. All finite groups, one prescribed pivot

In a group table of growing order take arbitrary marks of density at least $1/2-o(1)$ with $o(n^3)$ marked matched rectangles **at the letter pivot alone**. Then the complementary colour has $o(n^3)$ such rectangles at this same pivot. Thus on any family of finite groups the one-pivot strict half gap with cubic supersaturation is equivalent to the two-colour cubic theorem at that pivot. For the reverse implication to the two-colour theorem take the majority colour. For the forward transfer to the density theorem apply this paragraph to an alleged extremizing sequence.

Indeed, write the table as $uy$, take $x,u,y$ uniform and set $v=x^{-1}uy$. The matched slots are $(u,y),(x,v)$ and the crosses $(x,y),(u,v)$. By [half cap §1](half-cap.md), $f$ has cut norm $o(1)$ and the density tends to half. Thus (1) holds in its scalar sign term. At fixed letter the mean cross sign on the active square in full units is $o(1)$ by the cut, and the double-positive probability is negligible on average. No cut on the other two projections has been used.

As in [group gap §2](group-gap.md), for any irreducible unitary representation $\pi$ put $T_{yu}=\pi(uy)$, with output index $y$. Apply (2) to this **transposed** table. On $s=uy=xv$ one has $xy=s(uv)^{-1}s$, so the block error is zero. When $d_\pi\to\infty$ the unsigned operator norm is at most $1/d_\pi$ by Schur orthogonality. When $d_\pi$ stays bounded, expand the entries of $\pi(u)\pi(y)$ and use the small scalar operator norm of $f$ from the cut. In either case the signed operator norm tends to zero, uniformly by the subsequence criterion.

For the hard cubic use the regular representation on the fibre. Its orthogonal decomposition into these same blocks followed by the unitary inversion of the output variable gives
$$
 \sup_{\|h\|_2,\|k\|_2\le1}
 \left|\mathbb E_{u,y,x} f(u,y)h(u,x^{-1}uy)\overline{k(y,x)}\right|
                           =o(1).                                \tag{6}
$$
Specifically right translation acts on the fibre by $h(u,t)\mapsto h(u,tuy)$, and then $t=x^{-1}$. In the difference between the two colours' counts the linear terms vanish by balance. Two cubic terms follow from (6) by exchanging the matched slots. The other two follow by fixing $s$ and applying the cut to the single cross. This proves the claimed transfer. It is an implication at vanishing count and does not assert comparison for every mark with small row-column cut.

## 6. Finite checks

[DATA] [Local flip checks](code/check_codex_local_flips.py) tested the transposed convention with noncommuting permutation blocks and arbitrary membership, restriction and profile cutoffs. The 360 weighted comparisons included 2,921 active pair tests and 538 omitted profiles. The script checks the two algebraic averages and charges before the regularity argument, not the limiting statement.
