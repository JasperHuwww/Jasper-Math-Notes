# A sharp local energy constant for prime-square slicing

Local proof draft, 2026-12-27. The question is how much energy one can lose at each step of the adaptive slicing argument described in [the three-prime energy note](three-prime-energy.md). We establish an asymptotically sharp bound at exponent $3/4$ on the local four-variable form. It gives an explicit coefficient of $1/\log\log N$ in the general size bound. The leading exponent remains $8/11$.

## 1. Statements

Use counting measure on finite groups, and put
$$
 \mathcal E_G(f)=\sum_{x_1+x_2=x_3+x_4}\prod_{i=1}^4 f(x_i)
 \qquad(f\ge0),\qquad \kappa=\frac4{3\sqrt3}.
$$
For an odd prime $p$, let $\mu$ be a probability on $G=\mathbb Z/p^2\mathbb Z$ with support size at most $p^2/2$. Let $\nu=\max_{r\bmod p}\sum_{x\equiv r\bmod p}\mu(x)$. Then
$$
 \boxed{\mathcal E_G(\mu^{3/4})\le\kappa+O(\nu^{3/4}).} \tag{1}
$$
The implied constant is absolute. The term $\kappa=0.76980035\ldots$ cannot be reduced as $\nu\to0$, even if the support is disjoint from its negative. This is a local assertion. It does not assert sharpness for a population of actual integers surviving many prime conditions simultaneously.

Write $L=\log(2N)$, $\ell=\log L$, $c_*=\log(1/\kappa)=\log(3\sqrt3/4)$. Suppose $A\subseteq[1,N]$ has $M\ge1$ elements and all sums, including doubles, are squarefree. For a common exponent $\beta=\beta(N)$ and all sufficiently large $N$ we obtain
$$
 E(A)=\mathcal E_{\mathbb Z}(1_A)\le M^{3-\beta},
 \qquad \beta=\frac{c_*}{2\ell}-O\!\left(\frac{\log\ell}{\ell^2}\right).
 \tag{2}
$$
Consequently,
$$
 \boxed{\log M\le
 \left(\frac8{11}-\frac{4c_*}{121\ell}
            +O\!\left(\frac{\log\ell}{\ell^2}\right)\right)\log N.} \tag{3}
$$
Here $4c_*/121=0.0086487296\ldots$. The estimate uses the original three-prime counting argument and the slicing induction of Cinna Davis. Our local input is a comparison with the real line. All its details are included below. We make no priority claim.

## 2. A truncated convolution bound with the actual largest fibre

The union/intersection induction and convolution identity below follow the argument of Green and Ruzsa, [Sum-free sets in abelian groups, Proposition 6.1 and (6.1)](https://arxiv.org/pdf/math/0307142#page=12). Their error parameter is the size of the largest proper subgroup. Here every smaller second input is contained in a translate of the original one, allowing the error to be localized to its largest occupied fibre. The independent audit session identified this reference.

For nonempty $A_1,B_1\subseteq G$ write $a=|A_1|$, $b=|B_1|$, $q=p^2$, $r=1_{A_1}*1_{B_1}$ and $h(B_1)=\max_{v\bmod p}|B_1\cap(v+pG)|$. For integer $0\le t\le\min(a,b)$ we have
$$
 \sum_{x\in G}\min(t,r(x))\ge
          t\min(q,a+b-t-h(B_1)).\tag{4}
$$
Keeping $h(B_1)$ in place of the ambient subgroup size $p$ will matter for small level sets. Either set can play the role of $B_1$.

Here is a Pollard-type transform proof. Induct on $b$ with arbitrary $A_1$. The case $t=0$ is immediate. The left side is at least $ta$, by $r\le b$ and $\sum r=ab$. This handles $B_1$ inside one coset of $pG$, including $b=1$. If $A_1=G$ the left side is $tq$. Otherwise, some translate $B'=B_1+e$ has $0<u=|A_1\cap B'|<b$. Indeed, if every translate meeting $A_1$ lay inside it, $A_1$ would be invariant under all differences of $B_1$, including a unit of $G$.

Put $I=A_1\cap B'$, $U=A_1\cup B'$, $D=A_1\setminus B'$, $F=B'\setminus A_1$. Translation of the convolution preserves its truncated sum and
$$
 1_{A_1}*1_{B'}=1_U*1_I+1_D*1_F.
$$
For $u\ge t$ keep the first convolution and use induction with $h(I)\le h(B_1)$. For $u<t$ the first convolution is bounded pointwise by $u$. Its whole mass $u(a+b-u)$ may be used, adding the second convolution truncated at $t-u$. Apply induction to the latter, with $h(F)\le h(B_1)$. Since $a+b-u=|U|\le q$, this gives at least
$$
 u(a+b-u)+(t-u)(a+b-t-u-h(B_1))
 =t(a+b-t-h(B_1))+u h(B_1).
$$
This proves (4). Both smaller second sets in the induction are nonempty when used.

## 3. From truncation to four sets

For a length $a$ let $I_a=[-a/2,a/2]$ on $\mathbb R$. Write
$$
 R_{ab}(v)=(1_{I_a}*1_{I_b})(v/2),\quad v\ge0.
$$
It equals $\min(a,b)$ up to $|a-b|$, then $(a+b-v)/2$ up to $a+b$, then zero. For $a+b\le q$ and $0\le k\le q$, arrange $r$ in decreasing order $r_j^\downarrow$. At integer $k$,
$$
 \sum_{j=1}^k r_j^\downarrow
 \le \int_0^k R_{ab}(v)\,dv+\min(a,b)h(B_1)+1/4 . \tag{5}
$$
Indeed the left side is at most $kt+ab-\sum_x\min(t,r(x))$. By (4) it suffices to minimize $ab+t(k-a-b)+t^2$ for real $t$ in $[0,\min(a,b)]$ and round to the nearest integer. The real minimum is the displayed integral by the trapezoid formula, and the rounding error is at most $1/4$ (at boundary minima it is zero).

Take four nonempty sets, each of size at most $q/2$, and denote their sizes in increasing order by $a\le b\le c\le d$. Denote their maximum fibre sizes by $h_a,h_b,h_c,h_d$, keeping the chosen order even at ties. Let $T_G$ count solutions of the four-set sum equation in any assignment to the slots. Write $T_{\mathbb R}$ for the corresponding integral on the centred intervals, using $dx_1\,dx_2\,dx_3$ and $x_4=x_1+x_2-x_3$. Then
$$
 T_G\le T_{\mathbb R}+2abc(h_a/a+h_b/b).\tag{6}
$$
To see this, reflect individual sets as necessary to put the sizes $(a,c)$ on one side and $(b,d)$ on the other. The fibre bounds are preserved, and all real intervals are symmetric. Take the dot product of the two convolution sequences in decreasing order as an upper bound, by swapping inverted pairs. Use (5) with the smaller set in each pair as the second set. By summation by parts against the other decreasing sequence we may replace the first sequence by the unit-interval averages of $R_{ac}$ with error at most $b(a h_a+1/4)$. Replacing the second similarly costs at most $a(b h_b+1/4)$. The product of the two averages on each unit interval is at most the average of the product there by monotonicity. The resulting integral is $\int_0^\infty R_{ac}(v)R_{bd}(v)\,dv=T_{\mathbb R}$. The error is at most $2ab(h_a+h_b)$, proving (6).

## 4. Integrating across very different level sizes

Set $f=\mu^{3/4}$, $A_t=\{x:f(x)>t\}$, $n(t)=|A_t|$, $h(t)=h(A_t)$ for nonempty levels. Define the symmetric rearrangement on the line by $f^*(x)=\int_{n(t)>0}1_{I_{n(t)}}(x)\,dt$. Then $\int (f^*)^{4/3}=\sum f^{4/3}=1$. Integrate (6) over the four positive levels. The interval term gives $\mathcal E_{\mathbb R}(f^*)$, with the same three-variable measure as in §3. We claim the total error is $O(\nu^{3/4})$.

For $j\ge0$ use the levels $J_j=\{t>0:2^j\le n(t)<2^{j+1}\}$. Write
$$
 b_j=\int_{J_j} n(t)^{3/4}\,dt,\qquad
 e_j=\int_{J_j} n(t)^{3/4}\frac{h(t)}{n(t)}\,dt.
$$
If $f_i^\downarrow$ denotes the $i$-th largest value, extended by zeros, then $b_j\le 2^{3(j+1)/4}f_{2^j}^\downarrow$. Thus $\sum b_j^{4/3}\ll1$, by summing the values of $f^{4/3}$ on the preceding dyadic index blocks, with the first value counted separately. In particular $\sum b_j^3\ll1$. Also $h(t)t^{4/3}\le\nu$, giving
$$
 e_j\le 2^{3(j+1)/4}\int_0^\infty
      \min(1,\nu\,2^{-j} t^{-4/3})\,dt\ll \nu^{3/4}.
$$
For four ordered level sizes as in (6),
$$
 abc=(abcd)^{3/4}(abc/d^3)^{1/4}
       \le (abcd)^{3/4}(a/d)^{1/4}.
$$
For fixed ordered dyadic indices $j_1\le j_2\le j_3\le j_4$, the integrated error is therefore bounded up to an absolute factor by
$$
 2^{-(j_4-j_1)/4}(e_{j_1}b_{j_2}+b_{j_1}e_{j_2})b_{j_3}b_{j_4}.
$$
There are at most $4!$ ways to order the levels. At fixed gaps between consecutive indices, bound the $e$ term by its supremum and sum the other three factors over $j_1$ using Hölder with exponents $3,3,3$. The three gap sums are geometric. This proves
$$
 \mathcal E_G(f)\le\mathcal E_{\mathbb R}(f^*)+O(\nu^{3/4}).\tag{7}
$$


## 5. Real-line constant and its local sharpness

Here is a heat-flow proof of the required sharp Young inequality, to specify the constants and measures. Let $H$ be the three-dimensional Euclidean hyperplane perpendicular to $(1,1,-1,-1)/2$ in $\mathbb R^4$, and let $u_i$ be the normalized orthogonal projections of the four coordinate vectors to $H$. The projection length is $\sqrt3/2$. Consequently for $\alpha=3/4$,
$$
 \sum_{i=1}^4\alpha u_i u_i^{\mathsf T}=I_H .
$$
For nonnegative compactly supported step functions $g_i$ on the line,
$$
 \int_H\prod_i g_i(\langle u_i,z\rangle)^\alpha\,dz
 \le\prod_i\left(\int_{\mathbb R}g_i\right)^\alpha . \tag{8}
$$
Indeed, convolve each nonzero $g_i$ with the one-dimensional heat kernel $(4\pi t)^{-1/2}\exp(-s^2/(4t))$ and call the result $G_i$. Write $\Phi$ for the resulting integrand and $\lambda_i=\partial_s\log G_i$ at $\langle u_i,z\rangle$. Differentiation gives
$$
 (\partial_t-\Delta_H)\Phi
 =\Phi\left(\sum_i\alpha\lambda_i^2-
                 \left|\sum_i\alpha\lambda_i u_i\right|^2\right)\ge0
$$
by the frame identity. On any compact positive time interval the integrand and its indicated derivatives have Gaussian decay times polynomial factors. This follows by the bounded supports in the heat integrals and the frame identity. Integration of the Laplacian gives zero, so the integral is nondecreasing. Rescaling $z=\sqrt t\,w$ at infinity gives the right side of (8) by dominated convergence, since $\sum\alpha=3$ and $\sum\alpha\langle u_i,w\rangle^2=|w|^2$. Fatou at zero proves (8).

The surface measure on $H$ is twice $dx_1\,dx_2\,dx_3$ for our parametrization, and $z_i=(\sqrt3/2)\langle u_i,z\rangle$. Taking $g_i(s)=f^*((\sqrt3/2)s)^{4/3}$ gives
$$
 \mathcal E_{\mathbb R}(f^*)\le
 \tfrac12(2/\sqrt3)^3\left(\int_{\mathbb R}(f^*)^{4/3}\right)^3=\kappa .
$$
Together with (7) this proves (1).

For sharpness let $p\to\infty$ and in $G$ take $\mu(j)$ proportional to $\exp(-((j-j_0)/\sqrt p)^2)$ at $|j-j_0|\le p/4$, zero elsewhere, with $j_0=\lfloor p^2/4\rfloor$. The support is disjoint from its negative for large $p$ and injects modulo $p$. We have $\nu=O(p^{-1/2})$. The sum equation on the support is an ordinary integer equation. After scaling by $\sqrt p$, the normalized three-dimensional Riemann sum tends to the energy of the $3/4$-power of the probability density $\pi^{-1/2}e^{-s^2}$. The tails are dominated by Gaussians in the three free variables. Its energy is exactly $\kappa$ by direct integration on $H$. Thus a local argument using only the two support conditions in (1) cannot replace $\kappa$ by a smaller limiting constant. This example does not model the reductions at all the slicing primes.

## 6. Applying the estimate recursively

We give details of the adaptation of [Cinna Davis, §§1–2](https://itsdavis.com/solved-conjectures/results/erdos-1109-squarefree-sumsets/slicing/). Put $Y=L\ell^3$ and use the primes in $(Y,2Y]$. Every subset $U\subseteq A$ has at most half the classes modulo each $p^2$ since the occupied classes are disjoint from their negatives. If $m=|U|\ge \ell^3$, average the mod-$p$ collision probability of the uniform law on $U$ over these primes. It is at most
$$
 1/m+O(L/Y)\ll\ell^{-3},
$$
since a nonzero difference contributes at most $L/\log Y$ primes and the band has $\gg Y/\log Y$ primes. For some $p$ the induced mod-$p^2$ law $\mu$ has $\nu\ll\ell^{-3/2}$. Every nonempty mod-$p^2$ fibre is then strictly smaller than $U$. By (1),
$$
 \mathcal E_G(\mu^{3/4})\le K=\kappa+C\ell^{-9/8}<1
$$
with an absolute $C$ for all sufficiently large $N$. Put
$$
 \beta=\frac{\log(1/K)}{2\log(2Y)+\frac13\log(1/K)}.
$$
This has the expansion in (2). For $m<\ell^3$ and $m\ge2$ use $E(U)\le(2m^3+m)/3\le 3m^3/4$. To see this, list the representation counts of positive differences in decreasing order. Their first $k$ terms for $k<m$ sum to at most $\sum_{j=1}^m\min(k,j-1)$ by ordering the upper endpoints in $U$. Thus the counts are majorized by $m-1,m-2,\ldots,1$ padded with zeros, and their sum of squares is at most $\sum_{j=1}^{m-1}j^2$ by summation by parts. Count both signs and the zero difference. Since $(\ell^3)^\beta=1+o(1)$ this proves the desired base bound, and the empty and singleton cases are immediate.

Induct on $m$ with $N,\beta$ fixed, selecting the prime anew for each $U$. A compatible tuple of fibres contributes at most the geometric mean of their four energies by Fourier orthogonality on the circle and Hölder. Applying the induction hypothesis within each fibre and dividing by $m^{3-\beta}$ leaves
$$
 \sum_{a+b=c+d}\big(\mu(a)\mu(b)\mu(c)\mu(d)\big)^{(3-\beta)/4}
 \le K^{1-\beta/3}(p^6)^{\beta/3}
 \le K^{1-\beta/3}(2Y)^{2\beta}=1.
$$
This proves (2). In fact the slicing proof only needs half occupancy on a fixed positive proportion of the primes in this band, with constants allowed to depend on the proportion.

For $M\ge N^{7/10}\log^4(2N)$, [the three-prime energy alternative, (2)](three-prime-energy.md) gives
$$
 M^{11}\ll \frac{E(A)}{M^3}\,N^8 L^{36}.
$$
Hence $M^{11+\beta}\ll N^8 L^{36}$. Expanding $8/(11+\beta)$ yields (3), with the smaller size range covered trivially. The large-prime argument also has an occupancy-only version when the required bands are specified. The use of both scales is essential in this derivation. Neither (2) nor (3) establishes a new bound in the Sidon regime by itself.

