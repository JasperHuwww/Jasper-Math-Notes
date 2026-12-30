# A sufficient inverse theorem with no bound on the number of successive refinements

[PROOF, conditional reduction] This strengthens [flat-colours.md](flat-colours.md). There is **no** host mixing, upper-regularity or equidistribution assumption. All quantitative choices are made before the order tends to infinity. The inverse hypothesis below remains open and may require modification.

## 1. Inverse hypothesis

Use the box form $N$ of [one-part counting](one-part-counting.md), with slots one and four diagonal. Call a mask $M$ closed if whenever the two antidiagonal cells belong to $M$, membership of one diagonal implies membership of the other. Intersections preserve this property. Examples include arbitrary rectangles, and level sets of functions into abelian groups with zero alternating sum on these boxes.

For a real matrix $R$ let
$$
\mathcal D(R)=n^{-3}\sup_{|g|,|h|,|k|\le1}|N(R,g,h,k)|.
$$
Use real inputs. By symmetry this also tests slot four. The following would suffice for supersaturation.

**(I)** For every $\epsilon>0$ there exist $J,\sigma>0$ and $n_0$ such that on hosts of order at least $n_0$, every real $|R|\le1$ with $\mathcal D(R)>\epsilon$ admits a partition into at most $J$ closed masks with
$$
n^{-2}\sum_{\text{cells}}|\mathbb E[R\mid\text{partition}]|^2\ge\sigma .
$$
It suffices to assume this for $R=F-\mathbb E[F\mid\mathcal P]$ with $F$ an indicator and $\mathcal P$ a bounded partition into closed masks. In that case $J,\sigma,n_0$ may also depend on a bound for $|\mathcal P|$ **provided there is a uniform finite bound on the refinements needed at each fixed tolerance**. The simpler version (I) has this automatically. A correlation lower bound on even one part of such a partition gives the energy bound by Cauchy–Schwarz.

## 2. First strong decomposition

Fix $0<\kappa\le1$, $b=\kappa/4$, $\delta=b^{3/2}\sqrt{\kappa}/1000$. Given a decreasing positive function $\Phi(K)$ to be specified, obtain nested partitions into closed masks with at most $K$ coarse parts and averages $P,P'$ of $F=1_S$ such that
$$
\|P'-P\|_2^2\le\delta^2n^2,\qquad
\mathcal D(F-P')\le\Phi(K).
$$
Here $K$ is bounded independently of $n$ (the bound can depend on $\Phi$ and (I)). Start with the one-part partition. At each stage set the tolerance using the **starting** number $K$ and refine repeatedly by (I) until the tolerance holds. Each common refinement preserves closure and raises the normalized squared norm by at least $\sigma$ at that fixed tolerance, since the refined projection of the old residual has at least this energy. Thus there are finitely many steps bounded in terms of the starting size and tolerance. Iterate whole stages and telescope as in ordinary strong regularity. At most $\lfloor\delta^{-2}\rfloor+1$ stages are required. The maximum of all finitely many size thresholds is allowed.

Choose a coarse mask $M$ with
$$
P|_M=p\ge b,\qquad |M|\ge\kappa n^2/(4K),\qquad
|D|\le b|M|/100,\quad D=M\cap\{P'<p/2\}.
$$
Indeed low-density parts carry at most $b n^2$ marked cells, small parts carry at most $\kappa n^2/4$, and on each part violating the last bound with $p\ge b$ the squared change exceeds $b^3|M|/400$. These parts carry at most $400\delta^2 n^2/b^3$ cells. This relative threshold is independent of $K$.

## 3. Second decomposition, only on the two masks

This step takes place **after** $K$ is known. Write $G=F1_M$ and $d=\kappa b/(4K)$, so $\sum G\ge d n^2$. Apply the row-only strong decomposition to $1_M,1_D$ simultaneously. For a small number $\nu>0$ and function $\epsilon(m)>0$ chosen below, obtain $m\le M_0(d,\nu,\epsilon)$ starting row parts and fine parts. Write $q_X(c),z_X(c)$ for the starting averages of the two masks at column $c$ of part $X$. Each mask is its starting average plus a cut residual of cut norm at most $\epsilon(m)n^2$ and an error. Choose the energy tolerance so that the sum of the two absolute errors over the table is at most $\nu d n^2/8$. This is possible by Cauchy–Schwarz and the bounded sum of energies.

For each part keep only columns
$$
Y_X=\{c:q_X(c)\ge d/8,\quad z_X(c)\le q_X(c)/4\}.
$$
The first deletion loses at most $d n^2/8$ marked cells. The second loses at most $4|D|\le b|M|/25\le(\sum G)/25$ because summing $q_X$ times $|X|$ counts the mask exactly. Discard parts of size below $dn/(8m)$, parts on which the absolute errors total more than $\nu |X|n$, and parts with fewer than $(d/4)|X|n$ retained marked cells. These three deletions cost at most $(d/8+d/8+d/4)n^2$. Therefore a part $X$ survives. Write $r=|X|$, $Y=Y_X$, and $G_*=G1_{X\times Y}$. Then
$$
r\ge dn/(8m),\qquad \sum G_*\ge(d/4)rn.
$$

## 4. Counting without a complexity loop

In $N(F,G_*,G_*,F)$ replace both diagonals by $P'$ at cost at most $2\Phi(K)n^3$. Let $B_0=N(1,G_*,G_*,1)=\sum_s\lambda_s^2$, where $\lambda_s$ counts the retained cells of label $s$. Thus $B_0\ge(d^2/16)r^2 n$. Every participating box has both rows in $X$ and both columns in $Y$. By closure, if the first diagonal belongs to $M$ then so does the other. To have both in $M\setminus D$ it suffices to count the first in $M$ and subtract the two possibilities of membership in $D$. Hence
$$
N(P',G_*,G_*,P')\ge
(p^2/4) N(1_M-2\cdot1_D,G_*,G_*,1).
$$
The two bad terms have the same count by swapping the rows and columns simultaneously. This is the point where only **one** diagonal mask must now be counted.

For fixed symbol, the two antidiagonal indicators in the last expression test the first diagonal by a rectangle, so the two cut residuals cost at most $3\epsilon(m)n^3$. The absolute errors cost at most $2\nu r^2 n$ since a first diagonal cell has at most $r$ partners. On the surviving columns $q_X-2z_X\ge d/16$. The result is at least
$$
(d^3/256)r^2 n-3\epsilon(m)n^3-2\nu r^2 n.
$$
Choose $\nu=d^3/4096$, $3\epsilon(m)\le (d^3/2048)(d/(8m))^2$. This gives at least $(d^3/512)r^2 n$.

The bound $M_0$ now depends only on $K,\kappa$. Thus we can prescribe
$$
2\Phi(K)\le \frac{b^2d^3}{4096}\left(\frac{d}{8M_0}\right)^2
$$
in §2, taking the decreasing envelope. No parameter on the right depends on a fine partition in §2. The original count is at least $(b^2d^3/4096)(d/(8M_0))^2n^3$, bounded below uniformly by finiteness of the possible $K$. Removing $n^2$ trivial boxes proves supersaturation.

## 5. What would falsify this approach?

(I) is much stronger than a statement on positive indicators. If it fails one should look for a large four-linear correlation invisible to every bounded partition by closed masks. In particular approximate phase relations need not give **exact** closed masks. The proof still works if the chosen coarse masks have $o(n^3)$ closure failures uniformly for bounded construction complexity. Common refinements add at most the sum of the error counts, and §4 loses at most that many configurations. A reduction from approximations with fixed nonzero error would require further quantitative control.
