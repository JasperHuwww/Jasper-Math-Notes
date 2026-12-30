# Replacing one subgroup direction by an ordinary norm on a fibre product

[PROOF, provisional hand proof.] The comparison in §§1–3 is elementary and does not use a decomposition or any inverse theorem. It works for every subgroup of a finite abelian group. The inverse consequence in §4 is stated only for split subgroups where an ordinary polynomial inverse is available.

## 1. Statement

Let $Z$ be finite abelian, $H\le Z$, $|f|\le1$ and $k\ge1$. Use normalized averages, $\Delta_t f(z)=f(z)\overline{f(z+t)}$, $D_t=\Delta_{t_1}\cdots\Delta_{t_k}$, and write
$$
      M=\mathbb E_{h\in H}\|\Delta_h f\|_{U^k(Z)}^{2^k},
       \qquad F(z,h)=f(z)\overline{f(z+h)} .
$$
Then
$$
      \|F\|_{U^{k+1}(Z\times H)}^{2^{k+1}}
         \ \ge\ M^{2^{k+1}}.                         \tag{1}
$$
In particular $F$ has large ordinary norm if the box with $k$ full and one subgroup directions is large. The use of a fibre product keeps an arbitrary phase on the quotient invisible.

## 2. Interpolating moments

Let $X=Z/H$ and set $A_t(x)=\mathbb E_{z\bmod H=x}D_t f(z)$ for $t\in Z^k$. Use $\langle A,B\rangle=\mathbb E_x A(x)\overline{B(x)}$. For $I\subseteq [k]$ put
$$
        T_I=\mathbb E_{t,u} |\langle A_t,A_{t+u}\rangle|^2
$$
where $t$ is uniform and $u$ has independent uniform $H$ entries on $I$ and zero elsewhere. Commuting derivatives gives $M=\mathbb E_t\|A_t\|_2^2$, hence $T_\varnothing\ge M^2$. With all coordinates resampled the inner product equals
$$
        \mathbb E_{z,h} D_{(t,u)} F(z,h).
$$
Indeed $z,z+h$ are independent lifts given their common coset. Squaring the modulus and averaging over $t,u$ introduces one more full direction. Thus $T_{[k]}$ is the left side of (1).

We claim $T_I\le \sqrt{T_{I\cup\{j\}}}$ for $j\notin I$. Equation (1) follows by iteration. The proof of the claim uses Fourier truncation only in the **one** subgroup coordinate being resampled. Truncation frequencies can depend on all the other increments.

## 3. A one-coordinate estimate

Fix the other coordinates of $t,u$. Fix a representative $\sigma(x)$ of each coset. Conditional on $s=t_j\bmod H$, take $t_j=\sigma(s)+a$ with $a$ uniform in $H$. Denote the two vectors in the inner product by $A(a),B(a)$. For the second set
$$
    b_x(v)=\left(\prod_{\ell\ne j}\Delta_{t_\ell+u_\ell}\right)
                      f(\sigma(x)+v),\qquad v\in H ,
$$
where the product denotes composition. Then
$$
 B(a)(x)=\mathbb E_v b_x(v)
    \overline{b_{x+s}(v+a+\sigma(x)+\sigma(s)-\sigma(x+s))}.
$$
With Fourier coefficients in $a$, this implies up to character indexing by inversion
$$
       |\widehat B_\xi(x)|=|\widehat b_x(\xi)||\widehat b_{x+s}(\xi)|.
$$
Use the indexing $B(a)=\sum_\xi\overline{\xi(a)}\widehat B_\xi$ and $\widehat b_x(\xi)=\mathbb E_v b_x(v)\overline{\xi(v)}$. For $w_\xi=\mathbb E_x|\widehat b_x(\xi)|^2$ we have
$$
                 \sum_\xi w_\xi\le1,\qquad
          \mathbb E_s\|\widehat B_\xi\|_2^2=w_\xi^2 .               \tag{2}
$$
Independence of the two cosets after averaging over $s$ gives the square, and neither the weights nor the truncation below depend on $s$.

For $\lambda>0$ put $\theta_\xi=w_\xi/(w_\xi+\lambda)$ and $B_\theta(a)=\sum_\xi\theta_\xi\overline{\xi(a)}\widehat B_\xi$. By $4w\lambda\le(w+\lambda)^2$,
$$
     \sum_\xi\theta_\xi^2\le 1/(4\lambda),\qquad
     \mathbb E_{s,a}\|B(a)-B_\theta(a)\|_2^2
       =\sum_\xi (1-\theta_\xi)^2w_\xi^2\le\lambda/4.
$$
For each $a,s$ Cauchy and full Parseval, with $A(a)$ fixed, give
$$
 |\langle A(a),B_\theta(a)\rangle|^2
   \le (4\lambda)^{-1}\sum_\xi|\langle A(a),\widehat B_\xi\rangle|^2
   = (4\lambda)^{-1}\mathbb E_{a'}|\langle A(a),B(a')\rangle|^2 .
$$
Here $a'$ is independent uniform, as after resampling the $j$th subgroup entry. Use $\|A(a)\|_2\le1$ for the discarded part. The triangle inequality in $L^2$, integrating also the frozen data, gives
$$
       \sqrt{T_I}\le \tfrac12\sqrt\lambda+
                             \tfrac12\sqrt{T_{I\cup\{j\}}/\lambda}.
$$
At $\lambda=\sqrt{T_{I\cup\{j\}}}$ this gives
$T_I\le\sqrt{T_{I\cup\{j\}}}$, with the zero case by a limit. This proves (1). Constant functions of modulus one attain equality.

## 4. A mixed inverse on a direct summand

Suppose $Z=X\oplus H$ via a homomorphic section. If $M$ is bounded below, (1) gives a positive ordinary $U^{k+1}$ norm for $F$. Suppose the ordinary inverse on $Z\times H$ gives correlation with a degree-at-most-$k$ circle polynomial phase $e(P(z,h))$. Write $z=(x,y)$ and fix $y'=y+h$ by averaging. The resulting correlation has the same lower bound for some $y'$ against
$$
                 a(x)e(Q(x,y)),\qquad
        Q(x,y)=P((x,y),y'-y),\qquad |a|\le1 ,
$$
possibly with both phases conjugated according to the correlation convention. The factor $a$ comes from the fixed slice of $f$. In particular the quotient dependence is unrestricted and the polynomial is global.

We use this at $k=3$ for elementary abelian $Z$ at a fixed odd prime. The ordinary inverse here is [Tao–Ziegler, Theorem 1.11](https://arxiv.org/pdf/1101.1469#page=4). Nonclassical cubic values at three can be recorded by the bounded list in [cubic descent](cubic-descent.md). Discretizing $a$ to a fixed accuracy depending only on the correlation gives the ordinary energy increment on adding one finite quotient colour and the polynomial readings. With an arbitrary norm tolerance function of the coarse complexity, joint coarse and fine factors now follow by the same projection energy argument as [high commutator rank §4](high-commutator.md). Only the coarse complexity is needed for events using the coarse conditional means.

## 5. Checks

The [exact moment checker](code/check_codex_quotient_latin.py) used 326 functions and verified all 3,752 one-coordinate comparisons, with 2,040 strict inequalities. This included every fourth-root-valued function on the order-four cyclic group with its order-two subgroup and three full directions. The direct computation of the norm on the fibre product was included for product orders at most twelve. No asymptotic or inverse assertion is certified by these tests.
