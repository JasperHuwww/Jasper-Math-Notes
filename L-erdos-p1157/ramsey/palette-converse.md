# Multicolour lower bounds from the symmetric projections

[PROOF, provisional, priority independent review] Companion to [palette gain](palette-gain.md). This uses the uniform exact host and the colouring transfer of [uniformity gain §§3–4](uniformity-gain.md). It requires no assumption that the competing colour classes are balanced.

## 1. Statement

Fix $r\ge3,k\ge2$ and let $n$ run through admissible orders. On a uniform labelled $S(2,r,n)$, the minimum monochromatic fraction $M_k/N$ converges in probability to $c_{r,k}$. With $l=r-2\ge10$,
$$
            1-k^3 c_{r,k}\ \le\ 24 k/l^3+800 k^2/l^4 .            \tag{1}
$$
In particular for each fixed $k\ge3$, (1) and [palette gain (1)](palette-gain.md) give the sharp order $\Theta_k(r^{-3})$ of the smallest relative improvement over the independent expectation, over all linear $r$-graphs with targets. The typical host demonstrates the upper estimate on the infimum, and it also works for the liminf over complete systems. For $k=2$ the stronger bound is of order $r^{-6}$. The host limit here always precedes any growth of the parameters.

Use the multicolour counterpart of [uniformity gain (5)](uniformity-gain.md). Take symmetric fields of probability vectors on $r$ independent identically distributed labels in a finite probability space. For each coordinate $f$ let $Q(f),R(f)$ denote the expectations of the fourfold product on the expanded split Pasch and sail. Then
$$
          c_{r,k}=\inf\sum_f \frac{3lQ(f)+2R(f)}{3l+2}.            \tag{2}
$$
Indeed the whole-palette transfer in [matching colours §1](matching-colours.md) applies to both tensors in uniformity gain §4. In the converse direction a single field generates the block colours independently conditional on the vertex labels. The negligible Pasch fraction depends only on the uncoloured host and the counting weights $3l,2$ follow from uniformity gain §3. These arguments apply for every fixed finite palette. All inequalities below are on the finite variational problem, uniformly over its probability spaces.

## 2. One colour

Let $\mu=\mathbb E f$, $u(x)=\mu+s(x)$ be the one-point projection, $P(x,y)=\mu+s(x)+s(y)+D(x,y)$ the pair projection and $h(x,y,z)$ the triple projection. Write $W$ for the fully centred triple component, so $h$ is the sum of $\mu$, the three $s$ terms, the three $D$ terms and $W$. Every centred component integrates to zero in each of its own variables. Define
$$
     A=\|s\|_2^2,\quad \sigma=\|D\|_2^2,\quad
     \beta=\|W\|_2^2,\quad T=\operatorname{tr}D^4.
$$
Matrix operations are integral operators for the label law and kernel $2$-norms are Hilbert–Schmidt. Since $0\le f\le1$, orthogonality and symmetry imply
$$
             A\le\mu/r,\quad \sigma\le2\mu/l^2,\quad
             \beta\le6\mu/l^3 .                                  \tag{3}
$$
These use the total squared norm bound $\mathbb E f^2\le\mu$, including the $\binom rj$ copies of the component of order $j$.

Put $d_x=D(x,\cdot)$, $w(x)=\|d_x\|_2^2$, $v_x=P(x,\cdot)-u(x)=s+d_x$ and $J=\mathbb E u(x) w(x)$. The rowwise first-order bound on the other $r-1$ letters gives
$$
 \|v_x\|_2^2\le u(x)/(r-1),\qquad w(x)\le 2u(x)/l+2A .
$$
Thus $J\le\mu\sigma+\sqrt{A(2J/l+2A\sigma)}$. Splitting the root and using $\sqrt{2AJ/l}\le J/2+A/l$ yields
$$
                        J\le 2\mu\sigma+6A/l .                    \tag{4}
$$
Here $2\sqrt{2\sigma}\le4/l$. A second constraint comes from
$\mathbb E[f(\sum_i z(X_i))^2]\ge0$ for real $z$. For centred $z$ it says
$\langle z,Dz\rangle\ge-\mathbb E u z^2/(r-1)$. Applying it to $d_x$ and averaging yields
$$
                       \operatorname{tr}D^3\ge-J/(r-1).           \tag{5}
$$
All these quantities use the original probability measure. No division by a small colour size is needed.

## 3. Split count

Write $W_x(y,z)=W(x,y,z)$ and $h_x=h(x,\cdot,\cdot)$. On the decomposition into constants and centred functions the blocks of $P$ and $h_x-P$ are
$$
 P=\begin{pmatrix}\mu&s^*\\s&D\end{pmatrix},
 \qquad h_x-P=\begin{pmatrix}s(x)&d_x^*\\d_x&W_x\end{pmatrix}.
$$
Integrating the two private vertices gives $Q=\mathbb E_x\operatorname{tr}(h_x P h_x P)$. The linear residual vanishes. Multiplication gives
$$
\begin{split}
 Q={}&\mu^4+5\mu^2A+8\mu\langle s,Ds\rangle+6\|Ds\|^2
               +2A^2+T+2\mu\operatorname{tr}D^3\\
   &+2\mathbb E_x s(x)\langle s,W_x s\rangle
       +4\mathbb E_x\langle W_x s,Dd_x\rangle
       +\mathbb E_x\operatorname{tr}(W_x D W_x D).                \tag{6}
\end{split}
$$
For instance $\operatorname{tr}P^4$ supplies $4\mu^2 A$, $4\mu\langle s,Ds\rangle$, $4\|Ds\|^2$, $2A^2$, $\mu^4$ and $T$. In the second term $\mathbb E\operatorname{tr}((h_x-P)P(h_x-P)P)$ use $\mathbb E d_x\otimes d_x=D^2$ and $\mathbb E s(x)d_x=Ds$.

By completing the square the three terms after $\mu^4$ on the first line are at least $(7/3)\mu^2 A$. The three terms on the second line have absolute values at most $2A^{3/2}\sqrt\beta,\ 4\sqrt{A\beta T},\ \beta\sqrt T$, respectively. Here $\mathbb E\|Dd_x\|^2=T$ and $\|D\|_{\rm op}^2\le\sqrt T$. Bound these by $A^2+A\beta,\ T/2+8A\beta,\ T/2+\beta^2/2$. By (4) and (5),
$$
 Q\ge\mu^4+\tfrac73\mu^2 A+A^2
             -8\mu^3/l^3-12\mu A/l^2-9A\beta-\beta^2/2 .         \tag{7}
$$
In particular when $s=0$ the only potentially leading negative term at fixed $\mu$ is the triangle term $2\mu\operatorname{tr} D^3$. The triple residual costs at most $\beta\sqrt T=O(l^{-5})$ by (3).

## 4. Sail count

Assume first $\mu\ge4/l^2$. Integrate the private points on the three spokes and expand at their centre $x$. With $L(x)=\langle u,v_x\rangle=A+(Ds)(x)$,
$$
 R=\mu\mathbb E u^3+3\mathbb E u^2 L
        +3\mathbb E_x u(x)\langle v_x,Dv_x\rangle
        +\mathbb E_x\langle W,v_x^{\otimes3}\rangle.             \tag{8}
$$
We have $\mu\mathbb E u^3=\mu^4+2\mu^2A+\mu\mathbb E u s^2$. In the second term expand $u^2=\mu^2+2\mu s+s^2$. The constant part contributes $3\mu^2 A$, the linear part is bounded below by $-6\mu\sqrt\sigma A$, and $|L(x)|\le\sqrt{Au(x)/l}$. Thus
$$
          3|\mathbb E s^2 L|
           \le3A\sqrt{\mathbb E u s^2/l}
           \le\mu\mathbb E u s^2+9A^2/(4\mu l).
$$
The last two terms of (8) have absolute values at most
$6\sqrt\sigma(\mu A+J)$ and $\sqrt{\beta/l}(A+\sigma)$, using $\|v_x\|_2\le1/\sqrt l$ and $\mathbb E\|v_x\|_2^2=A+\sigma$. Since $\sqrt\sigma\le\mu$ and $\sqrt{\beta/l}\le 3\mu/(2l)$ at this cutoff, (4) implies
$$
 R\ge \mu^4 -12\mu^2 A-38\mu A/l-24\mu^3/l^2-3\mu^2/l^3
                                    -9A^2/(4\mu l).              \tag{9}
$$
For $\mu<4/l^2$ simply keep $R\ge0$. This includes the empty colour.

## 5. Summation

For $l\ge10$ combine (7) with $2/(3l)$ times (9). The residual coefficient of $\mu^2A$ is nonnegative, the coefficient of $A^2$ is at least $5/8$, and the negative terms in $\mu A/l^2$ cost at most $44$ times that quantity by (3). Completing the square costs at most $(2/5)44^2\mu^2/l^4$. The other negative terms are bounded by $24\mu^3/l^3+(2+18/l^2)\mu^2/l^4$. If $\mu<4/l^2$, omitting the sail costs at most $2\mu^4/(3l)\le(32/(3l))\mu^2/l^4$ relative to its main term, and the same final constants suffice. Hence
$$
       \frac{3lQ+2R}{3l+2}\ge\mu^4-24\mu^3/l^3-800\mu^2/l^4 .
$$
Put $S=\sum_f\mu^4\ge k^{-3}$. Interpolation against $\sum_f\mu=1$ gives $\sum_f\mu^3\le S^{2/3}$ and $\sum_f\mu^2\le S^{1/3}$. The lower bound summed over colours is at least $S(1-24k/l^3-800k^2/l^4)$. If the parenthesis is negative use nonnegativity. This proves (1).

This is a fixed-parameter order limit with a bound uniform in $r,k$ on the variational side. The estimate alone loses force for large palettes relative to $r$.
