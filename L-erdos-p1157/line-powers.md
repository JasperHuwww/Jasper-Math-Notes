# Alternating cycles and a line-power test for two-colour Latin Ramsey

[PROOF, local draft, unrefereed] Work in full Latin squares of order $n\to\infty$ with two-coloured edges. We prove a sufficient condition for $\Omega(n^3)$ monochromatic $(7,4)$ configurations, using **only powers of the relative permutations in a single family of lines**. There is no sign condition on any one-cell operator. See [Ramsey switch](ramsey-switch.md) for a different test involving the square of a relative permutation, and [the cube test](intercalate-cube.md) for the opposite regime of almost all intercalates.

## 1. Good angles

Give the two colours signs $+1,-1$. At an ordered pair of edges through a vertex in part $i$, denote the two matched signs by $b,c$ and the two crossed signs by $a,A$. This includes repeated edges. Sample a uniform vertex of the part and two independent uniform incident edges. Use the same notation $M_i$ as below for the probability of four **monochromatic** signs of either colour, and put
$$
B_i=\Pr(b=c,\ a=A).
$$
For each of the other two parts let $\ell_j$ denote the mean squared line bias of the sign. Then
$$
2M_i-B_i
=\mathbb E 1_{b=c} b(a+A)/2
=(\ell_j+\ell_k)/2\ge0. \tag{1}
$$
Indeed $1_{b=c}b=(b+c)/2$ and the four mixed products are pairs of independent edges on their common line, twice in each part. In particular $B_i\le 2M_i$. Calling $b=c,\ a=A$ a bad angle includes both monochromatic boxes and those with two signs of each colour in these two pairs.

Suppose there are $o(n^3)$ monochromatic configurations. Thus all three $M_i=o(1)$, including the $1/n$ diagonal contribution. Both colours have density $1/2+o(1)$, with vanishing cut discrepancy from this constant in all projections by [half-cap §§1,7](half-cap.md). Hence the three signs of the edges extending the three pairs of a uniform independent vertex triple are jointly uniform in the limit. To see this, count each prescribed three signs by replacing one pair indicator at a time by $1/2$, fixing the remaining vertex and testing the cut norm. This also applies with fewer prescribed signs.

## 2. A local orientation on two lines

Fix the part of symbols, and write $H_w:X\to Y$ for the matching at symbol $w$. Put $p=H_z^{-1}H_w$ and read an alternating walk from a uniform row $x$, using independent uniform symbols $w,z$. For a line sign $f_w(x)$ at the edge $(x,H_wx,w)$ define
$$
X_{2j}=f_w(p^j x),\qquad X_{2j-1}=f_z(p^j x),\qquad
D_i=1_{\{X_{i-1}=X_i=X_{i+1}\}} .
$$
No averaging over choices of the part is needed. Each three consecutive signs has the uniform limiting law. The middle edge is uniform and the other line is uniform independent of it, so the three signs are read from the three pairs of a uniform vertex triple. In particular $\Pr(D_i=1)=1/4+o(1)$, for both parities.

Four consecutive edges are a box at the common endpoint of the middle two. The two middle edges sample independent edges on their common line. Thus, except with probability $o(1)$ at each position,
$$
 X_i=X_{i+1}\quad\Longrightarrow\quad X_{i-1}=-X_{i+2}. \tag{2}
$$
Every fixed window satisfies all these implications with probability tending to one. In particular an uninterrupted run of equal signs is either a singleton or has length three on the interior of a good window. More precisely define
$$
U_i=(-1)^i X_i(1-2D_i).
$$
Then $U_i=U_{i+1}$ whenever (2) holds there. For opposite signs both $D$'s vanish, and for equal signs exactly one of them is one. Equivalently all mixed adjacent pairs in a good window assign the plus to the same one of the two lines. This statement does not extend an error estimate to windows of unbounded length.

For every fixed integer $h\ge1$ this gives
$$
(-1)^h\mathbb E X_0 X_h=4\Pr(D_0=D_h=1)+o(1)\ \ge-o(1).
\tag{3}
$$
Indeed $U_0=U_h$ with probability $1-o(1)$, and each $D$ has mean $1/4+o(1)$. Two such centres cannot be at distance one or two on a good window. In particular the left side tends to zero for these distances. The sign of every fixed lag is constrained.

## 3. A host test using one line family

On rows with normalized inner product let $P_{wz}$ act by pullback by $p$. For a fixed integer $m\ge2$ define positive symmetric stochastic operators
$$
B_{w,m}=\mathbb E_z R_{wz,m}^* R_{wz,m},\qquad
R_{wz,m}=\frac1m\sum_{j=0}^{m-1}P_{wz}^{\,j}.
$$
For **all but $o(n)$ individual $w$**, we claim
$$
 \langle f_w,B_{w,m} f_w\rangle\ge b_m-o(1),\qquad
 b_m=\frac14+\frac{4\{m/4\}(1-\{m/4\})}{m^2}. \tag{4}
$$
Here braces give fractional part. First condition on $w$. Every fixed list of window exceptions has conditional probability $o(1)$ outside $o(n)$ lines by Markov. Moreover
$$
\mathbb E_{x,z}[D_0\mid w]=1/4+o(1)
$$
outside $o(n)$ lines. In fact given the middle edge $(x,y,w)$, this is a common signed-neighbour fraction of $x,y$ in the symbol part, with both signs required to equal $f_w(x)$. For either prescribed sign this fraction is $1/4+o(1)$ in $L^2$ over uniform $(x,y)$. Its first two moments count a two-edge path and a four-cycle on the projections, so this follows by the same cut telescoping as in §1. The uniform middle edge has uniform $(x,y)$. Averaging absolute errors and then conditioning proves the assertion. Shifting by any even distance preserves the conditional average since $p$ is a permutation.

On a good window put $J=\sum_{j=0}^{m-1}D_{2j}$. The square of the sum of the $m$ even signs equals $(m-2J)^2$. Given a typical $w$, the mean of $J$ is $m/4+o(1)$. For an integer random variable of mean $a$, the variance is at least $\{a\}(1-\{a\})$ by averaging $(J-\lfloor a\rfloor)(J-\lfloor a\rfloor-1)\ge0$. This proves (4), absorbing the bounded cost of the bad windows. The same proof gives (3) conditionally on typical $w$ for even $h$.

Write $D_{w,j}=\mathbb E_z (P_{wz}^j+P_{wz}^{-j})/2$. For typical $w$, $\langle f_w,D_{w,1}f_w\rangle=o(1)$, since $D_{w,1}$ is the constant projection and line means have vanishing mean square. Thus for $m\ge3$ define
$$
L_{w,m}=\frac{2}{(m-1)(m-2)}\sum_{j=2}^{m-1}(m-j)D_{w,j},\qquad
a_m=\frac{m^2 b_m-m}{(m-1)(m-2)}.
$$
Expanding $B_{w,m}$ proves
$$
\lambda_{\max}(L_{w,m}|_{\mathbf1^\perp})\ge a_m-o(1)
\tag{5}
$$
for all but $o(n)$ symbols. The norm of the centred $f_w$ is $1-o(1)$ and its constant contribution is $o(1)$. For example $m=5$ gives
$$
 \lambda_{\max}\big((3D_{w,2}+2D_{w,3}+D_{w,4})/6\,\big|_{\mathbf1^\perp}\big)
 \ge 1/6-o(1).
$$
The numbers $a_m$ tend to $1/4$. Thus if for any one fixed $m$ a fixed positive fraction of the lines have the upper eigenvalue below $a_m$ by a fixed positive amount, the host has $\Omega(n^3)$ monochromatic configurations in every two-colouring. The assertion follows by taking a contradicting sequence, and works for any one choice of the line part.

## 4. An example and limits

For abelian sum tables of order coprime to six, $p$ is translation by $z-w$ up to convention. Each of $2,3,4$ is invertible, so all three operators in the last display are the constant projection. For elementary abelian two-groups the same mixture includes the identity with weight $4/6$ and the test fails. The [cube argument](intercalate-cube.md) handles that regime. The strip of hosts between these sufficient tests remains open. Even for a full host, the proof uses **both** colours throughout (2).
