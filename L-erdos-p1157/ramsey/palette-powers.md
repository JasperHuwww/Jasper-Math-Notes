# Large palettes and homomorphism powers of the two seven-point types

[PROOF, provisional, high priority independent review] For each $r\ge3$, we first take the limiting minimum in the uniform labelled $S(2,r,n)$ model at fixed palette size $k$. We then let $k$ grow. This is separate from the fixed-palette comparison as $r$ grows in [palette converse](palette-converse.md). A useful change at $r=4$ is that the expanded sail becomes $r$-partite.

## 1. Statement

Let $B_r,S_r$ denote the expanded split Pasch and sail, respectively, in [negative four §1](negative-four.md), each on $4r-5$ points. For a finite probability space and a symmetric $[0,1]$ function $f$ of $r$ independent labels write $\mu=\mathbb E f$, $Q=t_{B_r}(f)$, $R=t_{S_r}(f)$, where $t$ is the expectation of the product on independent vertex labels reused at every occurrence of each vertex. Write
$$
      s_r=\sup_{0<\mu<1}\frac{\log\max(Q,R)}{\log\mu}.
$$
With $c_{r,k}$ the limiting minimum monochromatic fraction of [palette converse (2)](palette-converse.md),
$$
       \boxed{\quad c_{r,k}=k^{1-s_r+o_k(1)},\qquad
           4+\frac1{r-2}\le s_r\le4+\frac{2}{2r-5}.\quad}         \tag{1}
$$
In particular the extra power over the independent benchmark $k^{-3}$ is $1/r+O(1/r^2)$ as $r\to\infty$ in this order of limits. With $\ell=r-2$ the following finite-palette lower bound also holds:
$$
           c_{r,k}\ \ge\ \frac{2}{3\ell+2}\, k^{-3-2/(2r-5)} .     \tag{2}
$$
For $r=3$ the split alone suffices on the lower-bound side, improving the prefactor in (2) to $3/5$.

For a single pattern we use the exponent convention of [H. Lee, Definition 1.2](https://arxiv.org/pdf/2509.08680#page=2) with the full edge count included, in contrast with the excess convention of [Nie–Spiro, Problem 1.5](https://arxiv.org/pdf/2309.12873#page=5). For two patterns the maximum inside the logarithm is important. No minimax interchange is assumed. The finite probability formulation gives the same supremum as simple finite $r$-graphs. Approximate the masses by rational numbers, blow up each atom proportionally, and independently include each $r$-set with its prescribed probability. The bounded pattern product means converge to the integrals, since sampling a repeated vertex has vanishing probability and two independent samples use disjoint sets of vertices with high probability. Both patterns and the density can be approximated simultaneously.

## 2. Entropy estimates for one colour

Use natural logs. Assume $\mu>0$. Tilt the product measure on $r$ labels by $f/\mu$ and denote by $p_j$ the first $j$ marginal density, $p_0=1$. Let
$$
    D_j=\int p_j\log p_j,\qquad d_j=D_j-D_{j-1},\qquad L=\log(1/\mu).
$$
Then $0\le d_1\le\cdots\le d_r$, and $D_r\le L$. Indeed $d_j$ is the expected divergence of one remaining coordinate from its original law given $j-1$ exposed coordinates. Conditioning on another coordinate cannot decrease that mean by convexity, using symmetry to identify the remaining coordinate. The upper bound follows from $f\le1$. Write $u=p_1$, $P=p_2$, $H=p_3$.

The following estimates are on counts normalized by $\mu^4$:
$$
 \begin{split}
 \log(Q/\mu^4)&\ge 6D_2-2D_3-D_1=3d_1+4d_2-2d_3,                \tag{3}\\
 \log(R/\mu^4)&\ge 3D_2-d_4 \qquad (r\ge4).                     \tag{4}
 \end{split}
$$

For (3) the normalized split integral is
$$
     \mathbb E_{b,a,c,p,z} H(b,a,c) H(b,p,z) P(a,z) P(p,c).
$$
At fixed $b$ exchange $a,p$ and use the geometric mean of the two integrands, as in [typical four (3)](typical-four.md). The resulting lower bound is $C_4(K_b)$ with $K_b(a,c)=\sqrt{H(b,a,c)P(a,c)}$. This four-corner integral is at least $\langle v,K_b v\rangle^4$ for any unit vector $v$ by the fourth Schatten norm, or two applications of Cauchy. Use $v(a)=\sqrt{P(a,b)/u(b)}$ for $u(b)>0$. With respect to the conditional law $H(b,a,c)/u(b)$ on $a,c$, the inner product equals the mean of
$$
         \sqrt{\frac{P(a,c)P(a,b)P(c,b)}{H(b,a,c)}} .
$$
Every factor is positive on the support. Apply Jensen to its logarithm. When averaging $C_4(K_b)$ over $b$ change the measure to $u(b)$ and divide the integrand by $u(b)$, omitting zero rows. Another log Jensen gives (3), since the three pair marginals of the tilted triple have the same law. In particular
$$
                     Q\ge\mu^{4+2/(r-2)} .                       \tag{5}
$$
In (5) use $d_3\le L/(r-2)$. This strengthens the exponent six of typical four when $r>3$.

For (4) the normalized sail integral is $\mathbb E H(a,b,c)P(x,a)P(x,b)P(x,c)$. Use the actual four-coordinate law $p_4$ as a trial measure. Log Jensen on its support gives $D_3+3D_2-D_4$, which proves (4). In particular $R\ge\mu^{4+1/(r-3)}$ for $r\ge4$.

For $r\ge4$, $L\ge d_3+(r-3)d_4$ implies $\min(2d_3,d_4)\le 2L/(2r-5)$. Use (3)–(4) together. At $r=3$ use (5). This proves the upper bound on $s_r$ in (1). For $r\ge4$ the split alone admits a second estimate:
$$
        \log(Q/\mu^4)\ge 3D_3+2D_2-2D_4
                          =3d_1+3d_2+d_3-2d_4.                   \tag{6}
$$
Sample $b,c,z$ from $p_3$ and, conditionally, $a,p$ independently from the law of the fourth coordinate given those three under $p_4$. This trial law has divergence $2D_4-D_3$ and has the required two triple and two pair marginals. Thus Jensen gives (6). Combining (3) and (6) by $\min(2d_3,2d_4-d_3)\le4L/(3r-7)$ yields
$$
              Q\ge\mu^{4+4/(3r-7)}\qquad (r\ge3),                \tag{7}
$$
including $r=3$ by (5). All estimates also hold for the constant zero and one functions by direct inspection.

## 3. From powers to palettes

For any symmetric probability field sum the lower bound $\max(Q,R)\ge\mu^{s_r}$ over the colours. By [palette converse (2)](palette-converse.md), each maximum is paid with weight at least $2/(3\ell+2)$. Jensen gives $c_{r,k}\ge 2k^{1-s_r}/(3\ell+2)$ and proves (2). The variant using just (7) gives the prefactor $3\ell/(3\ell+2)$ with exponent $-3-4/(3r-7)$.

Conversely fix a field $f$ with $0<\mu<1$ and $\max(Q,R)=\mu^s$. Replace it by its $m$-fold tensor product on independent label coordinates, obtaining density $p=\mu^m$ and the two counts at most $p^s$. Take $m=\lfloor\log((\log k)^2/k)/\log\mu\rfloor$ for sufficiently large $k$, so $(\log k)^2/k\le p<(\log k)^2/(k\mu)$. Use $k-1$ independent trials of this product, with fresh labels at every point in each trial and an independent acceptance coin at each edge conditionally on the labels. Give each edge the first accepting colour, or colour $k$ if all trials fail. This is a legitimate probability field on the enlarged label alphabet because the coins are private to the edges.

In any one pattern the event of no acceptance on any of its four edges in a trial has probability at most $1-p$ by looking at just one fixed edge. The event that all four accept has probability at most $p^s$. Independence across trials therefore bounds the monochromatic probability by
$$
                     p^{s-1}+(1-p)^{k-1}=k^{1-s+o(1)}
$$
as an upper estimate. This proves the exponent identity in (1) by taking $s$ arbitrarily close to the supremum. The endpoints of the power interval below ensure $s_r>4$. For $r=3$, one may tensor any candidate for the split with a **single** copy of the complete tripartite support on three labels to kill the sail, after taking arbitrarily many independent copies of the original candidate. The split has a tripartite assignment and the sail does not. Thus $s_3$ equals the split exponent alone. This shortcut would fail for $r\ge4$, since an expanded sail admits an $r$-partite assignment.

## 4. A common construction for both patterns

We include the elementary high-dimensional sphere argument underlying the construction. It is of Behrend and Ruzsa–Szemerédi type. Fix $r$. For arbitrarily large $m$ there is a subset $A\subseteq[m]$ of size $m\exp(-O_r(\sqrt{\log m}))$ with no nonconstant solution of
$$
             i x+j y=(i+j)z,\qquad i,j\ge1,\quad i+j\le r .
$$
Take dimension $d=\lfloor\sqrt{\log m}\rfloor$, base $B=\lfloor m^{1/d}\rfloor$ and digits in $\{0,\ldots,\lfloor B/(2r)\rfloor-1\}$. Translate the encoded integers by one. The equations have no carries after removing the translation. A largest class of digit vectors of fixed squared length has the asserted size since there are at most $1+dB^2$ lengths. Strict convexity forces equality of the three vectors.

Use $r$ disjoint classes of $rm$ points and the edges
$$
              \{(j,x+j y):0\le j<r\},\qquad x\in[m],\ y\in A.
$$
Two points in different classes determine at most one edge. Three pairwise intersections of three edges at distinct points must have three distinct class indices. Order them as $a<b<c$. The slopes of the three lines through the pairs of these points then satisfy the displayed equation with coefficients $b-a,c-b$. This forces the three edges to coincide. Thus the host is linear and has no loose triangle.

Its edge indicator under uniform independent vertex sampling has density $\mu=m^{-(r-2)+o(1)}$. Under a homomorphism of a loose triangle the three shared points remain distinct since each pair lies in a source edge. The three image edges either all coincide or are all different by linearity, and the latter is impossible. In both $B_r$ and $S_r$ every edge lies in a loose triangle, and these triangles are connected by common edges. All four edges must therefore map to one host edge. There are $O_r(m^2)$ possible images as ordered vertex assignments, so
$$
                    \max(Q,R)\le m^{-(4r-7)+o(1)} .
$$
This gives $s_r\ge(4r-7)/(r-2)$ as required. The same collapse on an expanded Pasch involves only $4r-6$ points, so this argument does **not** give that exponent for hosts with substantial Pasch fractions.

These estimates concern homomorphisms of a dense model and the corresponding limiting coloured counts in typical exact hosts. They do not prove an every-host lower bound on $M_k/N$.

## 5. All links of a single polynomial construction

There is a simultaneous version for $r>t\ge2$ which clarifies the difference between the family with a common $(t-2)$-set and the full four-block question. Put $\ell=r-t$ and $s=\ell+2$. Adjoin the same $t-2$ new vertices to each block of $B_s$ or $S_s$. Denote the two resulting patterns by $B_{r,t}$ and $S_{r,t}$, and their product averages by $Q_{r,t},R_{r,t}$ for a single symmetric function of $r$ independent labels. Then
$$
   \boxed{\quad 4+\frac1\ell
      \ \le\ s_{r,t}:=\sup_{0<\mu<1}
           \frac{\log\max(Q_{r,t},R_{r,t})}{\log\mu}
      \ \le\ 4+\frac{2}{2\ell-1}.\quad}                              \tag{8}
$$
In the upper bound, applying the two-pattern result to each core separately and then integrating gives a factor $1/2$ by passing through $Q+R$. This factor can be removed by applying it to every tensor power of the original field and taking roots. More explicitly, conditional on the $t-2$ independent labels let the link function have mean $\mu_A$. The sum of the two product integrals is at least $\mathbb E_A\mu_A^{4+2/(2\ell-1)}\ge\mu^{4+2/(2\ell-1)}$. Tensorization gives $Q_{r,t}^m+R_{r,t}^m\ge\mu^{m(4+2/(2\ell-1))}$ for all $m$. The single split estimate (7) gives $Q_{r,t}\ge\mu^{4+4/(3\ell-1)}$ directly.

For the other direction take the same slope set $A$ as in §4 and the integer polynomials
$$
     P(X)=a_0+\cdots+a_{t-2}X^{t-2}+y X^{t-1},
       \qquad a_i\in[m],\quad y\in A.
$$
The edge consists of $(j,P(j))$ at $0\le j<r$ in $r$ disjoint classes of size $C_{r,t}m$ for a sufficiently large integer $C_{r,t}$. There are $m^{t-1}|A|=m^{t-o(1)}$ edges and any $t$ points determine at most one edge by interpolation. Fix $t-2$ points that occur in an edge, at abscissae in $I$. Interpolate their values with a polynomial $P_0$ of degree below $t-2$ (zero when $I$ is empty). Every edge through them satisfies
$$
             P(X)=P_0(X)+\prod_{i\in I}(X-i)(a+yX).
$$
At each remaining class $j$ the map $z\mapsto(z-P_0(j))/\prod_{i\in I}(j-i)$ is injective, so in these coordinates the residual edges are lines of slope in $A$. The proof of §4 only used the abscissae and slopes, and applies also with rational intercepts. Thus **every** such link is linear without a loose triangle. There is no independent choice of a candidate colour for different projections of the same block.

Under a homomorphism of either anchored type the root vertices map injectively, and every outside vertex has image outside the root, since it is in a block with the entire root. All four blocks therefore map to one edge by the link argument. There are $O_{r,t}(m^t)$ possible vertex assignments, whereas the two patterns each have $4\ell+t+1$ vertices. Their product integrals are at most $O_{r,t}(m^{-4\ell-1})$. The edge density is $m^{-\ell+o(1)}$, giving the other side of (8).

## 6. Consequences for one common core and longer paths

The limiting minimum fraction among the two anchored types in a uniform labelled $S(t,r,n)$ is obtained by the same probability fields with weights $3\ell/(3\ell+2)$ and $2/(3\ell+2)$. Indeed [typical four §2](typical-four.md) and [uniformity gain §4](uniformity-gain.md) apply for both types with any fixed palette. For a pinned slot choose the core in boundedly many ways inside that block. The stated one-pin and multiple-pin estimates then apply in the link on $n-t+2$ points. Each actual link is a full $S(2,s,n-t+2)$. The exact identities of uniformity gain §3 apply in each link, and summing the split counts of typical four at density one forces only $o(n^{t+1})$ expanded Pasches in these links in total. The core is unique on these targets by [negative four §5](negative-four.md). Thus the ratio and the optimization also hold if these negligible expanded Pasches with common core are included. In particular with high probability every subset of relative block density $\alpha$ in this model has at least
$$
         \left(\frac{\ell^2}{4(t-2)!}\alpha^{\,4+4/(3\ell-1)}
                        -o(1)\right)n^{t+1}
$$
anchored expanded split Pasches. The multiplicity is the one in typical four §4. Applying the first-success procedure of §3 to the two anchored patterns gives the limiting minimum fraction $k^{1-s_{r,t}+o_k(1)}$ as $k\to\infty$ after the order limit. For $t\ge3$ this faster decay does not apply to the four-cycle on pairs in [pair circuit](pair-circuit.md). Its common intersection is one point smaller.

The same construction gives an upper estimate on the minimum for the path in [typical paths §1](typical-paths.md) with $h\ge3$ blocks. In the link every two consecutive spokes with the transversal form a loose triangle. These triangles cover all the blocks and all share the transversal, so every homomorphism again collapses to one edge. The span is $h\ell+t+1$. The product integral is at most $O_{r,t,h}(m^{-h\ell-1})$. Consequently for each fixed $h$ the minimum monochromatic fraction on that type admits the upper bound $k^{1-h-1/\ell+o_k(1)}$, by §3 with $h$ positions. This upper estimate holds for every host carrying this type, by independent vertex labels and independent conditional colour draws. No lower bound of this order is claimed.

[Finite checks](check_palette_powers.py) test the rational power comparisons, the log inequalities numerically, the trial marginals exactly and 2,478 links of small polynomial examples. The count of maps in the test includes factorials for arbitrary private point assignments within the image edge. The tests do not address typicality of a design.

## 7. A weighted finite-palette constant

For $\ell=r-t\ge2$ set $\theta=1/(2\ell-1)$ and $a=\ell/4$, $b=1/6$. By (3) and (4) applied in one link of uniformity $\ell+2$,
$$
  Q^\theta R^{1-\theta}
       \ge\mu^4\exp\left(-\frac{2(d_3+(\ell-1)d_4)}{2\ell-1}\right)
       \ge\mu^{4+2/(2\ell-1)} .
$$
Here $d_j$ refer to the marginal divergences in §2. Use weighted AM–GM on $aQ+bR$, and then Jensen over the common core and over the colours. By the counts in §6 the full uniform host has, with high probability for every fixed $k$, at least
$$
      \left(\frac{\ell}{(t-2)!}
        \left(\frac{a}{\theta}\right)^\theta
        \left(\frac b{1-\theta}\right)^{1-\theta}
              k^{-3-2/(2\ell-1)}-o(1)\right)n^{t+1}
$$
monochromatic four-sets just on the two anchored types. For a uniform labelled $S(2,5,n)$ this gives $(45/4)^{1/5}(5/8)^{4/5}k^{-17/5}$ as the coefficient of $n^3$ before the error. One may take the maximum with the split-only coefficient $(9/4)k^{-7/2}$ from §6. These are lower bounds at fixed $k$ for typical hosts, with no assertion on a prescribed system.
