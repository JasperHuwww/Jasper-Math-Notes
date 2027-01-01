# Conditional degrees on a directed triangle and a row tensor

[PROOF with a finite exact certificate, provisional] We use the notation and sampling in [common holes §§1,3](common-holes.md). The constant in the final bound is independent of the laws and of the side length. The earlier quadratic argument is separate and is not required.

## 1. Result

Let $T$ be a partial Latin table of density $d$. Take independent random probability laws of uniform mean on the three axes. Given these laws take two iid draws from each. Use a uniform order $X,Y,Z$ of the axes. At the actual entry $(x,y,z)$ above $e=F(x,y)=1$ let $a=F(s,y), b=G(s,z), c=F(x,t), h=H(t,z), r=F(s,t)$ as before. Use the full denominator, setting terms with $e=0$ to zero. Then
$$
 \boxed{3.944 P+3.336 R\ \ge\ 1.551d-.62,\quad
   P=\mathbb E eab,\quad R=\mathbb E e(1-a)(1-c)bhr.}                 \tag{1}
$$
In particular at $d=2/5$ the right side is $1/2500$. Both absent crosses are retained. The proof uses all six orders for one common system of laws. We make no prescribed-order claim.

## 2. Two lower bounds at the same actual entry

Write $\mu,\nu,\pi$ for the random laws on $X,Y,Z$, and $f=2/5$. Under the base weight $e$, use
$$
 \alpha=\mu G(\cdot,z), \quad \omega=\nu H(\cdot,z),\quad
 \rho_x=\nu F(x,\cdot),\quad \xi=\pi H(y,\cdot).
$$
**Conditioning.** For $\alpha,\omega,\rho_x$ the laws on $X,Y$ have the posteriors given $x,y$. To define the joint experiment draw the law on $Z$ from its posterior given $z$ as well. This leaves the other variables unchanged. Indeed an equivalent finite measure gives every actual entry weight $1/n^2$ and attaches the product of the three posteriors. For instance the posterior on $Z$ multiplies the prior probability of $\pi$ by $n\pi(z)$. Thus this same experiment works after rotating the axes. It would be wrong to resample $\pi$ from its prior in the cyclic comparison.

Put $D=\mathbb E e\rho_x$, $U=\mathbb E e\rho_x^2$, $Q=2fD-f^2d$, $J=U-Q$. By permutation of the axes all four variables have the same first and second moments with weight $e$. Define
$$
               M=\mathbb E e\alpha\omega,\qquad L=\mathbb E e\alpha\rho_x.
$$
The two squares give
$$
 \begin{split}
      0\le \mathbb E e(\alpha+\omega-2f)^2 &= 2J+2(M-Q),\\
      0\le \mathbb E e(\alpha+\rho_x+\xi-3f)^2 &= 3J+6(L-Q).
 \end{split}
$$
Indeed the three ordered readings in the second line have directions $X\to Z,Y\to X,Z\to Y$. Rotation permutes their three cross products. Consequently
$$
                         M+L\ge 2Q-3J/2.                             \tag{2}
$$

## 3. Upper charge and row moments

Condition now on $\mu,\nu,x,s$, with $x,s$ conditionally iid from $\mu$. Use the four column pattern probabilities of the two rows of $F$ under $\nu$. For patterns $00,11,10,01$ these are $1-u-j,u-j,v=j+z_0,w=j-z_0$, respectively. In particular $\rho_x=u+z_0$, $\rho_s=u-z_0$. With $\beta=\mathbb E_{y\sim\nu} e(1-a)b$, $\beta'$ the row interchange, set
$$
 B=(\beta+\beta')/2,\quad Z=\beta w+\beta'v-vw,\quad
 T_2=u^2+z_0^2,\quad T_3=u^3+3uz_0^2 .
$$
The row averages satisfy
$$
 \mathbb E(u,T_2,T_3,j,B)=(d,D,U,d-D,D-P).
$$
For the powers use $\mathbb E e\rho_x^k=\mathbb E\rho_x^{k+1}$ before conditioning on an entry, and exchange $x,s$. The first two charges of [common holes (5)](common-holes.md) are
$$
           \mathbb E Z\le R,\qquad M+\mathbb E B(u+j)\le D+P+R.
$$
The same $\rho_x$ appears in $L=\mathbb E eb\rho_x$. Hence $0\le L-\mathbb E\beta\rho_x=\mathbb E eab\rho_x\le P$. As $u+j=\rho_x+w$, exchangeability gives
$$
   \mathbb E B(u+j)=\mathbb E\beta\rho_x+\tfrac12\mathbb E(Z+vw).
$$
Combining these identities and (2) yields
$$
             2Q-\tfrac32 J-D+\tfrac12\mathbb E(Z+vw)\le 2P+R.      \tag{3}
$$

Two nonnegative averages on this same row law will be used. The first is $\mathbb E[(u-f)^2-z_0^2]\ge0$, by taking the conditional square of the mean of $\rho_x-f$. For the second let $W_x(t)=F(x,t)-\rho_x$ in $L^2(\nu)$. Then
$$
  C=\langle W_x,W_s\rangle=u(1-u)+z_0^2-j,\qquad
  \mathbb E[C^3\mid\mu,\nu]=
   \left\|\mathbb E_{x\sim\mu} W_x^{\otimes 3}\right\|^2\ge0.        \tag{4}
$$
This is an entrywise cubic moment. In particular $C$ itself need not have a fixed sign.

## 4. Scalar inequality on the full simplex

Write $q=2fT_2-f^2u$, $J_0=T_3-q$. For all the pattern probabilities above, $0\le\beta\le v$ and $0\le\beta'\le w$, the following holds with exact decimal constants.
$$
\begin{split}
  2q-\tfrac32 J_0-T_2+\tfrac12(Z+vw)
     \ \ge\ &-.62+1.551u-.5285(j+T_2-u)+1.944(B-T_2)\\
         &-2.336Z+1.81((u-f)^2-z_0^2)+10.232 C^3 .                \tag{5}
\end{split}
$$
Average (5) and use (3), (4) and $\mathbb E Z\le R$ to prove (1).

Here are the precise finite operations verifying (5). They use [check_cyclic_rows.py](check_cyclic_rows.py), with no external optimizer. The difference is affine in the two choices, so take $\beta=i v,\beta'=k w$ for $i,k\in\{0,1\}$. In the four pattern probabilities it has degree at most six. For each endpoint pair, homogenize the difference to degree six using the sum of the four probabilities. Denote the polynomial by $g$. Its Bernstein coefficients indexed by $|\alpha|=6$ are
$$
     b_\alpha=\frac1{6!}\sum_{0\le\ell\le\alpha}
             (-1)^{6-|\ell|}\binom{\alpha}{\ell}g(\ell).
$$
Indeed the mixed difference annihilates every monomial of degree six except the one with exponent $\alpha$, giving the factor $\prod_i\alpha_i!$ there. The Bernstein basis on the simplex is nonnegative and sums to one.

If some coefficient is nonpositive, bisect the longest edge in the original four barycentric coordinates, taking the lexicographically first tied pair. In the child replacing vertex $a$ by its midpoint with $b$ the new coefficient at $\alpha$ is
$$
 2^{-\alpha_a}\sum_{l=0}^{\alpha_a}\binom{\alpha_a}{l}
                            b_{\alpha+l(e_b-e_a)} .
$$
This follows by expanding the symmetric multilinear form at the midpoint in $\alpha_a$ arguments. The program uses a common denominator at each node, multiplied by $2^6$ per level. The two children cover the parent including its boundary. The following leaf counts, maximal depths and smallest leaf coefficients certify strict positivity.

| $i,k$ | leaves | depth | minimum |
|---|---:|---:|---:|
| 0,0 | 76 | 14 | $423/20480000$ |
| 0,1 | 182 | 15 | $423/20480000$ |
| 1,0 | 166 | 13 | $203/15360000$ |
| 1,1 | 117 | 13 | $7539/655360000$ |

[DATA] [check_cyclic_sampling.py](check_cyclic_sampling.py) computes actual-entry posterior moments separately from the row and rectangle experiments. It checks both square identities, the transfer to $L$, (3), (4) and the final bound on 576 experiments, with 23,964 oriented entries and 95,994 conditional row tests. These finite samples are additional checks.

## 5. Scope

For the applications in [common holes §5](common-holes.md) replace the density hypothesis by $\liminf d\ge 2/5$. The stronger margin in (1) also permits the same $10^{-5}$ cap on preparatory density loss. Even $\liminf d>620/1551$ works with this cap decreased in terms of the margin. The selection of an order still comes after averaging. The ordinary cube hypothesis $K=o(n)$ belongs to the physical projection and deletion results. It does not enter (1). No lower bound for occupation of an additional pair of tips follows here.
