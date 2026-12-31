# An obstruction to extending the sign identities by moments

[JOINT PROOF, provisional hand proof.] Use the hypothetical regime and notations of [horizontal six](horizontal-six.md) and [horizontal chain](horizontal-chain.md). In particular $p$ runs through a sequence of odd primes with $p\lambda_p^\infty\ge1/2$. This note concerns each sufficiently large **fixed** prime on this sequence, after taking the dimension limit. We use [horizontal grading §§3–7](../horizontal-grading.md) for arbitrary fixed products. The analysis below neither supplies a sequence realizing the hypothesis nor assumes a representing measure is determined by its moments.

## 1. Fixed spectral layers and high moments

Except for brackets, use ordinary probability norms in this note. With absolute constants, for all sufficiently large $q$ we get
$$
          p^{q/8-O(1)}\ \le\ \|K\|_q\ \le\ p^{q/2+O(1)}              \tag{1}
$$
in the dimension limit. In particular compact support or even a finite absolute exponential moment at such a prime would be inconsistent with the hypothesis. The same even moments hold for $-P$ by the sign rule. The growth estimate alone does not establish moment indeterminacy.

For the proof put $d=i-1$ and define for $n=d+\ell$, $\ell\ge0$,
$$
  L_{n,d}=\prod_{\substack{0\le j\le n\\j\ne d}}
              \frac{T^2-r^{2j}}{r^{2d}-r^{2j}},\qquad
  v_{i,\ell}=L_{n,d}g,\qquad
  u_{i,\ell}=-r^{-d}T v_{i,\ell}.
$$
These approximate $g_i$ and $h_i=Sg_i$, respectively. The denominator estimate of horizontal chain §2 gives
$$
 \begin{split}
 \|u_{i,\ell}\|_\infty+\|v_{i,\ell}\|_\infty
      &\le C_0 p^{i^2-1+2i\ell},\\
 \|v_{i,\ell}-g_i\|_2 &\le C_0 r^{\ell(\ell+1)},\\
 \|u_{i,\ell}-h_i\|_2 &\le C_0 r^{(\ell+1)^2} .               \tag{2}
 \end{split}
$$
Indeed the inverse denominator costs at most $C p^{d(d-1)+2d(n-d)}$. Bound the numerator factors by $p^2(1+r^{2j+2})$ and use the initial $D=Tg$ bounded for the odd polynomial. On the remaining spectrum $|T|\le r^{n+1}$, the product costs at most $C\prod_{j=d+1}^n r^{2(j-d)}$. The odd polynomial gains another $r^{n+1-d}$. These bounds include the kernel of the walk.

At every fixed $p,i$, interpolation of the successive differences in (2) between $L^2$ and $L^\infty$ gives summability in each fixed finite $L^q$, including for $v_{i,\ell}$. Consequently $g_i,h_i$ have bounds on all fixed moments uniform in the dimension. The bounds themselves depend on the rank and moment.

For $s=2q/(q-1)$ and $i\le q/3$, interpolation gives
$$
                  \|h_i\|_s\le C p^{(i^2-1)/q}.
$$
For the initial approximant interpolate using its bounded $L^2$ norm. For the increment from $\ell$ to $\ell+1$ the additional exponent beyond $(i^2-1)/q$ is at most
$$
            2i(\ell+1)/q-(1-1/q)(\ell+1)^2 ,
$$
which is summable in powers of $p$ uniformly for $q\ge12$. Now take $i=\lfloor q/4\rfloor$. By horizontal chain (1),
$$
     \|K\|_q\ge
          \frac{x|b_i|p^{i-1}}{\|h_i\|_s\|h_{i+1}\|_s}
          \ge c x p^{\,i-1-(i^2-1+(i+1)^2-1)/q}.
$$
Use $x\ge1/(2p)$. For the upper bound apply (2) to $K=g_1$ and integrate the tail directly.

For $t\ge1$ let $u=\log_p t$. When $u$ exceeds an absolute constant choose $\ell\ge0$ maximal with $C_0p^{2\ell}\le t/2$. Then $\ell\ge u/2-O(1)$ and (2) implies
$$
         \mathbb P(|K|>t)\le 4 C_0^2 t^{-2}p^{-2\ell(\ell+1)}
                              \le p^{-u^2/2+C_1u+C_1}.
$$
The last estimate holds also on the initial bounded range of $u$ by enlarging $C_1$. Integrate against $q t^{q-1}\,dt$. After substituting $t=p^u$, the integral above one is at most
$$
     q\sqrt{2\pi\log p}\ p^{(q+C_1)^2/2+C_1}
$$
by completing the square. Take $q$-th roots to prove (1).

## 2. A signed measure with all polynomial moments zero

Use a joint subsequential limit of the real variables $g,D,P,K,J$, the countably many $g_i,h_i$, and $Z=Sg$ in finite dimension. This means weak convergence of their finite lists along a common subsequence. Uniform second moment bounds give tightness, and (2) gives uniform integrability of every fixed polynomial in the fixed layers. Products with **one** factor $Z$ and such a polynomial are uniformly integrable as well, by the uniform second moment bound on $Z$ and Hölder with a higher moment of the polynomial. Brackets still use normalization by $x$.

In the resulting probability space,
$$
        J=\sum_{i\ge2} c_i h_i,\qquad
        R=\sum_{i\ge2} c_i g_i,\qquad c_i=r^{i-1},
$$
where both series converge in $L^2$ by orthogonality and the geometric weights. The first equality follows from the uniform $L^2$ bound on the omitted tail in finite dimension. We do **not** assert $Z=\sum_i h_i$ in this limit.

For each fixed $i\ge2$ form a real signed measure on the line
$$
  \sigma_i(B)=[Z h_i\,1_{\{K\in B\}}]-[g g_i\,1_{\{-P\in B\}}].
$$
Every absolute moment is finite. For every integer $n\ge0$,
$$
             [Z K^n h_i]=[g(-P)^n g_i].                           \tag{3}
$$
Indeed in finite dimension move $S$ across the inner product and use horizontal grading §7 on $K^n h_i$, starting at the fixed-rank input $h_i$. Each factor $K=F+G$ becomes $-F+G=-P$. The error is vanishing in $L^2$ at fixed $p,i,n$ and the pairing with $g$ costs a bounded norm. The uniform integrability just proved passes (3) to the joint limit.

Nevertheless infinitely many of the $\sigma_i$ are nonzero. The series $\sum_{i\ge2}c_i\sigma_i$ converges in total variation by Cauchy and represents
$$
                \sigma(B)=[ZJ\,1_{\{K\in B\}}]-[gR\,1_{\{-P\in B\}}].
$$
This measure has a finite absolute first moment, and
$$
         \int t\,d\sigma(t)=[ZKJ]+[gPR]=1/4+O(\sqrt r).             \tag{4}
$$
To see this, $\|KJ\|_*=O(1)$ by horizontal six (4). In finite dimension
$$
      \|Z+P-J/r\|_* \le \sqrt M
$$
since the terms at ranks two and four cancel and the remaining coefficients on $h_i$ are $1-r^{i-2}$. This upper bound passes to the limit by lower semicontinuity. Thus $[ZKJ]=-[PKJ]+[KJ^2]/r+O(\sqrt r)$, with the first term $O(r)$ and the second $1/4+O(r)$ by horizontal six (3)–(4). The other term $[gPR]$ is $O(r)$ by bounded $g$ and $\|R\|_*\le r$. All these steps use limiting random variables or uniformly integrable finite products.

If only finitely many $\sigma_i$ were nonzero, (3) would force a zero first moment in (4), a contradiction for sufficiently large $p$. Each nonzero $\sigma_i$ has zero total mass, so its positive and negative parts normalized by their common mass are **distinct probability measures with the same moments of every order**. This is a conditional conclusion about weighted laws, not a determinacy statement for the law of $K$ itself. Neither convergence in total variation nor equality of all moments at each fixed layer permits interchanging the infinite sum with the first moment in (4).
