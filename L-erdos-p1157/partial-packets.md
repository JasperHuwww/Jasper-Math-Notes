# A sum of return errors for partial templates

[PROOF, local draft, unrefereed] 2026-12-29. This gives a second version of [centred packets §5](centred-packets.md), using **partial** auxiliary tables with arbitrary nonconstant shadows. It needs no uniformity of the one-edge density against row and column cuts. The normalization of the centring term depends on the size of the particular matching.

## 1. Statement

Take partial Latin tables $A_j$ on the same row and column alphabets of size $n$, each with $n$ available symbols and at least $\delta n^2$ edges for a fixed $\delta>0$. Use the bounded pairing discrepancy $\zeta_j$ of [return covariance (1)](return-covariance.md) between their simultaneous and independent unordered-pair walks. If
$$
                 \sum_j (\zeta_j+1/n)=o(1),
 \tag{1}
$$
then in **any** order-$n$ partial table with $o(n^3)$ ordered nontrivial boxes,
$$
                  \sum_b\max_{j,s}|E_b\cap A_{j,s}|=o(n^2).
 \tag{2}
$$
Here $E_b$ is the actual matching with symbol $b$ and $A_{j,s}$ is the matching of $s$ in template $j$. For any fixed $\ell$, one sufficient test for (1) is $o(n)$ templates with $\sum_j(\Delta_{\ell,j})^{1/(2\ell)}=o(1)$ by [return covariance (2)](return-covariance.md). This uses the covariance of the two opposite returns and does not bound the single return counts separately.

A more general sufficient condition for many boxes is the union $S$ of [centred packets §4](centred-packets.md), with each packet a submatching of a single template matching and each template matching used at most $C'$ times, for a fixed $C'$. No compatibility is imposed on the unused edges. We prove this first.

## 2. A centred square with variable domains

Fix one template. Let $P_s$ send an active row to its column, $M_s$ be the corresponding pullback from columns to rows with zero extension, $d_s$ its domain density, $M=\mathbb E_s M_s$ and $d=\mathbb E_s d_s\ge\delta$. Use $A_{iI},B_{lL'}$ from [centred packets](centred-packets.md). For row pair $u=(i,I)$ and column pair $w=(l,L')$ let
$$
 x_s(u,w)=\langle B_w,M_s A_u\rangle,\qquad
 x(u,w)=\mathbb E_s x_s(u,w)=\mathbb E_{y,j}F(y,j)B_w(y)A_u(j),
$$
where $F$ is the template occupancy. Write $w_s=P_s u$ for the image pair when both rows are active. On undefined pairs every contribution with $w_s$ is zero. Define
$$
 D_s=\mathbb E_u 1_{\{w_s\ {\rm defined}\}}
             \left(x_s(u,w_s)-\frac{d_s}{d}\,x(u,w_s)\right)^2 .
 \tag{3}
$$
The following estimates are uniform in the two real unit-bounded cell tests $f,v$:
$$
 \mathbb E_s D_s\le C_\delta(\zeta+1/n),\qquad
 \mathbb E_u 1_{\{w_s\ {\rm defined}\}}x(u,w_s)^2
 \le\min(b(f),b(v))\quad\text{for every } s .
 \tag{4}
$$
For the second inequality use Cauchy and average $\|M A_u\|_2^2$. Expanding gives
$$
 \mathbb E_{y,j,J}F(y,j)F(y,J)
                 \left(\mathbb E_i f(i,j)f(i,J)\right)^2\le b(f).
$$
For $v$ change to the image pair by partial injectivity and use the transpose.

For the first inequality compare the simultaneous average with the one sampling $s$ for $w_s$ and an independent $t$ in **both** $x_t$ and $d_t$ inside the square. For fixed $u,w$ the $t$-mean of the difference being squared is zero. Its variance is at most $C_\delta(\zeta+1/n)$ by [return covariance §4 (6)](return-covariance.md) on $A_u,B_w$ and on constants, since $|x|\le d$. This proves the independent bound.

Here are details justifying the comparison, in particular the use of unordered pairs. Expand into $x_t^2$, $d_t x_t x$ and $d_t^2 x^2$, retaining the coefficients separately. The first term uses $A_u(j)A_u(J)$ and $B_w(y)B_w(Y)$ on the two ends of the second move. For the third term use constants for this move. Each factor $x$ outside the move is an average of products of a function of $u$ with a function of $w$ with total coefficient mass $d$, by the formula for $x$. Two copies use independent auxiliary indices. These terms thus cost $O_\delta(\zeta+1/n)$, removing repeats at either pair before using the unordered-pair comparison.

For the middle term $d_t x_t$ the naive product with a constant on just the second slot need not be separately symmetric. Instead use the two tests
$$
 \frac{A_u(j)+A_u(J)}2,\qquad \frac{B_w(y)+B_w(Y)}2 .
$$
Their contraction on the full ordered pair space is
$$
 \tfrac12\big(d_t x_t(u,w)+
     \langle 1,M_t A_u\rangle\langle B_w,M_t 1\rangle\big).
 \tag{5}
$$

It remains to show that the extra product in (5) also costs $O_\delta(\zeta+1/n)$ in the comparison. The following detail avoids a square-root loss. Put
$$
 a_t(u)=\langle1,M_t A_u\rangle,\qquad
 b_t(w)=\langle B_w,M_t1\rangle,\qquad
 a=\mathbb E_t a_t,\quad b=\mathbb E_t b_t .
$$
A frozen copy of $x$ supplies separate symmetric weights $r(u),q(w)$, bounded by one. Use the difference of the simultaneous and independent averages with these weights and the first move $w_s$ as above. Write $\eta=\zeta+1/n$.

* The term $(a_t-a)(b_t-b)$ costs $O_\delta(\eta)$ separately in each average by Cauchy. The mean square for $u$ uses (6) of the cited note pointwise in $u$, and that for $w_s$ follows after changing $u$ to the image pair for each $s$ and dropping the domain restriction.
* The term $ab$ has zero difference. Consider $a_t b$ and absorb $b$ into $q$. The difference for $d_t a_t$ costs $O(\eta)$ directly by the symmetric input $(A_u(j)+A_u(J))/2$ with constant output on the second move. The contribution of $(d_t-d)(a_t-a)$ costs $O_\delta(\eta)$ by Cauchy as above. For $(d_t-d)a$ the independent average is zero. In the simultaneous average it is the covariance of $d_s$ with the first-move pairing of $ra$ and $q$. Their variances are $O_\delta(\eta)$ by the cited (6) and (5), the latter with $O(1/n)$ for the repeat correction. Thus the difference for $d\,a_t$ costs $O_\delta(\eta)$, and division by $d$ is allowed.
* For $a b_t$ interchange the ends of the first move, using the transpose for the symmetric test on the second move. The same estimates hold.

This proves the comparison for (5), and then for (3). All uses of the bounded pairing discrepancy were on functions symmetric separately on each pair. With an ordered-pair discrepancy the direct expansion would suffice.

## 3. Application

For the selected packets, sum (3) at their template letters with weight $1/n$ each. Nonnegativity and the use bound $C'$ make this $o(1)$ by (1). Extend the moved cell test by zero off the template matching domain. Its product with $f$ has box fourth power exactly
$$
                 \mathbb E_u 1_{\{w_s\ {\rm defined}\}} x_s(u,w_s)^2 .
$$
Consequently the square root of the integral of the box fourth powers is at most
$$
                  \delta^{-1}\sqrt{C\min(b(f),b(v))}+o(1)
$$
by (4). The column and row indicators of each packet are valid separate masks, since that packet is a submatching. Thus two applications of Cauchy and then Hölder give the two diagonal estimates, and [centred packets §4](centred-packets.md) applies unchanged. To deduce (2), a violation supplies a fixed $\alpha>0$ and at least $\alpha n$ actual letters each with an intersection of size at least $\alpha n$. Pick one such intersection per letter. Each template matching is used at most $1/\alpha$ times, and the total size is at least $\alpha^2 n^2$.

The lower bound on $d$ concerns the **templates**. Their actual intersections with the target need occupy only a vanishing fraction per template. The same argument does not give a contradiction if the sum of errors stays positive.

## 4. One matching per actual letter

If each actual matching is contained in a single auxiliary matching up to a total of $o(n^2)$ deletions, (1) implies (H) for the actual partial table. For each fixed $\eta>0$ discard also the actual matchings with fewer than $\eta n$ retained cells. Each template matching is now used at most $1/\eta$ times. For real tests $k$ use $\mathbb E_{s,t} b(k_t k_s)$ with $k_s$ the partial crossed pullback on the trimmed table. At fixed $t$ enlarge only $s$ to its assigned **partial** template matching. This can only increase the box fourth power by row and column restriction in the reverse direction. Apply §3 to $f=k_t$, $v=k$. The estimate is at most $\delta^{-2}b(k)+o_\eta(1)$ for $|k|\le1$. Restoring all discarded cells costs at most $8\eta+o(1)$ as in [centred packets §6](centred-packets.md). Take $\eta\downarrow0$.

For complex tests apply the same bound separately to each real product after expanding $\overline{k_t}k_s$ into four terms. Each part of $k$ has box norm at most that of $k$, and the enlarged-$s$ argument uses two independent real tests, so the final bound is $256\delta^{-2} b(k)+o(1)$ by the box triangle inequality. This argument avoids treating complex kernels as symmetric on unordered pairs. If multiple unrelated template matchings are needed within one actual letter, the cross terms of its move are uncontrolled. The count in §3 only uses repetitions within a single packet.
