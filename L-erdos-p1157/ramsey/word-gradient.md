# An entropy gradient for almost complementary sets in a nonuniform binary product

[Proof, provisional, priority independent review] This is a quantitative refinement of [word sphere §4](word-sphere.md) and [star tails §§6–8](../star-tails.md). It matches the dependence on the density deficit in the construction of the latter note up to a polynomial factor in the total base size. The proof below through §4 is self-contained and applies to any two sets of the cube. It does not impose any structure on the individual sets.

## 1. Statement

On a uniform binary cube of dimension $k\ge1$ let $Y$ result from $X$ by independent flips of probabilities $0<p_i\le1/2$, and write
$$
             R=\sum_{i=1}^k 1/p_i\ge2.
$$
Suppose $\mu(A),\mu(B)\ge a>0$ and $\mu(A)+\mu(B)\ge1-\eta$, where $\eta\ge0$. Then
$$
 \boxed{\quad \Pr(Y\in A,X\in B)\ \ge\
       \exp\left(-C_a\left(\log R+(\eta^4R)^{1/3}\right)\right).\quad}
\tag{1}
$$
Logarithms are natural. At fixed $a$ the constant is independent of the dimension and all flip rates. A translation of either argument is permitted by changing the sets. In particular with $p_i=1/(2m_i)$, $R=2S$ in the notation of the star product. A single mark of density at least $1/2-\epsilon\ge a$ and its antipodal image satisfy the assumptions with $\eta=2\epsilon$.

## 2. A one-sided variance bound

Use sign coordinates and write $x^i$ for flipping just coordinate $i$ here. Set $\partial_i f(x)=(f(x)-f(x^i))/2$. For $0\le f\le1$,
$$
        \operatorname{Var}(f)\le\frac\pi2\,
          \mathbb E\left(\sum_i(f(x)-f(x^i))_+^2\right)^{1/2}.
\tag{2}
$$
To verify this let $T_t$ be uniform binary noise with correlation $t$ in each coordinate, $0<t<1$. On a sign character with support $J$, $T_t$ multiplies by $t^{|J|}$ and $\partial_i$ multiplies by $[i\in J]$. Orthogonality and integration give
$$
 \operatorname{Var}(f)
    =\int_0^1\sum_i\mathbb E(\partial_i f)(\partial_i T_t f)\,\frac{dt}t
    =\int_0^1\sum_i\mathbb E(f(x)-f(x^i))_+(\partial_i T_t f)(x)\,\frac{dt}t.
$$
The second equality pairs the two ends of each axis edge. Conditional on $x$ let $Z$ be the noisy point and $\xi_i=x_i Z_i$. The variables $(\xi_i-t)/\sqrt{1-t^2}$ are orthonormal. Direct conditioning on one bit gives
$$
              \partial_i T_t f(x)
                =\frac{t}{1-t^2}\mathbb E[f(Z)(\xi_i-t)\mid x].
$$
By the sum of squared projections, $\sum_i|\partial_i T_t f(x)|^2\le t^2/(1-t^2)$. Cauchy in the integral proves (2). The orientation in (2) matters because the entropy argument will control only moves increasing a small probability.

## 3. Fourth powers of logarithmic increments

Put $F(x)=\Pr(Y\in A\mid X=x)$ and $H(x)=\log(1/F(x))$. All transition probabilities are positive. We claim pointwise
$$
             \left(\sum_i(H(x)-H(x^i))_+^2\right)^{1/2}
                        \le (C R H(x))^{1/4}.                    \tag{3}
$$
Indeed, condition the original independent vector of flips on success $Y\in A$ with input $x$ fixed. The resulting distribution has relative entropy $H(x)$ against the original product distribution. Write $q_i$ for the conditional probability of flipping bit $i$. Then
$$
             \sum_i D(q_i\|p_i)\le H(x)
$$
where $D$ is binary relative entropy. This follows by subtracting the sum from the full divergence. The remainder is the divergence against the product of the new marginals, nonnegative by $\log u\le u-1$.

For $p=p_i,q=q_i$, dividing the two probability sums gives
$$
        \frac{F(x^i)}{F(x)}
         =q\frac{1-p}{p}+(1-q)\frac{p}{1-p}.
$$
If this exceeds one then $p<1/2$ and $q>p$, and the ratio is at most $q/p$ since the right side is a convex combination of $q/p$ and $(1-q)/(1-p)$. For $z=q/p\ge1$,
$$
 D(q\|p)\ge p(z\log z-z+1)
             \ge \tfrac18 p(\log z)^4 .
$$
The first bound uses $(1-q)\log((1-q)/(1-p))\ge p-q$. For the second, put $u=\log z\ge0$. In $e^u(u-1)+1$ the coefficients from degree two on are $(j-1)/j!$, including $1/8$ at degree four. Thus
$$
          \sum_i p_i(H(x)-H(x^i))_+^4\le 8 H(x).
$$
Cauchy with $\sum 1/p_i=R$ proves (3) with $C=8$. We also have $|H(x)-H(x^i)|\le \log R$ by the same ratio formula in both directions.

## 4. A transition layer

Write $\beta=\Pr(Y\in A,X\in B)$ and choose $L\ge 2\log R$ sufficiently large in terms of $a$. Set
$$
        f(x)=\min(1,\max(0,2H(x)/L-1)).
$$
The portion with $H<L/2$ has mass at least $\mu(A)-e^{-L/2}$ by $\mathbb E F=\mu(A)$. The portion with $H>2L$ has mass at least $\mu(B)-e^{2L}\beta$ by $\mathbb E 1_B F=\beta$. If $e^{2L}\beta\ge a/2$ we already have a lower bound. Otherwise both portions have mass at least $a/2$ when $e^{-L/2}\le a/2$. Consequently $\operatorname{Var}(f)\ge a^2/4$, by evaluating half the squared difference at two independent points. The mass in between satisfies
$$
        \mu\{L/2\le H\le 2L\}
                    \le \eta +e^{-L/2}+e^{2L}\beta .              \tag{4}
$$
A positive one-sided drop in $f$ can start only in this interval, using the bound on a one-bit jump. There its vector of positive drops has Euclidean norm at most
$$
                 (2/L)(16 R L)^{1/4}=4 R^{1/4}L^{-3/4}
$$
by (3). Equations (2) and (4) imply
$$
      \eta +e^{-L/2}+e^{2L}\beta\ \ge\
                          \frac{a^2}{8\pi} L^{3/4}R^{-1/4}.
\tag{5}
$$
Choose $L=C_a'(\log R+(\eta^4R)^{1/3})$ with $C_a'$ large enough that the first two terms on the left sum to at most half the right side, uniformly in $R\ge2$. Indeed the second summand of $L$ makes the right side dominate $\eta$, and the first makes it dominate $e^{-L/2}$. Thus either $\beta\ge(a/2)e^{-2L}$ or $\beta\ge (a^2/(16\pi))L^{3/4} R^{-1/4} e^{-2L}$. This proves (1).

## 5. Star-product interpretation

For an arbitrary word mark $\mathcal A$ of density at least $1/2-\epsilon\ge a$ take $B=\mathcal A$ and $A$ its antipodal image. The crossed success probability has (1) with $R=2S,\eta=2\epsilon$. The conditional comparison in [word sphere §3](word-sphere.md) gives
$$
 Q\ge\beta^4\ge\exp\left(-C_a''\left(\log S+1+(\epsilon^4 S)^{1/3}\right)\right)
\tag{6}
$$
at each pivot, even for order-one factors. When $S\to\infty$ repetitions have exponentially smaller probability because the product order is at least $2^S$. For two disjoint marks covering at least $1-2\epsilon$, apply this to the larger one. At $\epsilon=O(S^{-1/4}(\log S)^{3/4})$ the lower bound is polynomial in $S$. Above that scale by a diverging factor, [star tails §§2–3](../star-tails.md) yields examples with the same power in the exponent up to constants. Explicitly, for budget $S_0$ and $\epsilon\in(0,1/2)$ take $l=\lfloor(\epsilon^4S_0/200)^{1/3}\rfloor$, $k=2\lceil2l^2/\epsilon^2\rceil$ and $m=\lceil4k/l\rceil$. For $l\to\infty$, $S=km\asymp S_0$ and $S\le125 l^3/\epsilon^4\le S_0$. Either tail has density at least $1/2-\epsilon/2$, and their total ordered count is at most $e^{-2l}$. Thus when $(\epsilon^4 S_0)^{1/3}\gg\log S_0$ in the sense of a diverging ratio, the saving can exceed every polynomial. This comparison concerns the product of the original stars and the stated word tests only.

