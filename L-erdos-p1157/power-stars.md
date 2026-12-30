# Ordinary sums of exponents in the binary two-colour construction

[PROOF, provisional hand proof] We improve the two-colour exponent of [compressed stars](compressed-stars.md) by passing from coordinate monomials on a binary vector space to ordinary powers on a binary field. No multiplicative property of the Latin base is needed. The base is the additive table of the field.

## 1. Statement

Write
$$
          \lambda=4(\sqrt2-1),\qquad
          \kappa_*=\frac{1}{\log_2\lambda}=1.37278404\ldots .
$$
For every sufficiently large $n$ there is a balanced two-colouring of a full Latin table with at most
$$
                   n^3(\log n)^{-\kappa_*+o(1)}                  \tag{1}
$$
monochromatic four-sets on at most seven points, summing over the colours. Balance allows a difference of one in odd order. At every sufficiently large power-of-two order one may require all these sets to be Pasches. The fraction of squares with even colour sum, in each of the three orientations, is at most $(\log n)^{-\kappa_*+o(1)}$.

## 2. Powers and shifts

Let $K=\mathbb F_{2^d}$ with $m=|K|$. For $0\le a\le m-1$ write $|a|$ for the number of bits in its support and $x\preceq a$ if the support of $x$ is contained there. Here $x$ denotes an integer exponent. Write $v^0=1$, including at zero.

For $|a|\ge2$ choose the smaller-weight member of every unordered pair $\{x,a-x\}$ for $x\preceq a$, breaking ties arbitrarily. Denote the selected exponents by $\mathcal L_a$ and set
$$
                 B_a(i,u)=\sum_{x\in\mathcal L_a}(i+u)^x i^{a-x}.
$$
The following identities are in $K$:
$$
           B_a(i,0)=0,\qquad
           B_a(i,u)+B_a(i+u,u)=u^a .                             \tag{2}
$$
Indeed at zero the $2^{|a|-1}$ equal terms cancel. Translation interchanges the two complementary terms and the full sum is the binomial expansion of $((i+u)+i)^a$. Here the nonzero binomial coefficients in characteristic two occur precisely at submasks, by factoring into Frobenius powers.

Suppose $E\subseteq\{0,\ldots,m-1\}$ contains $0,1,2$ and has the following property, with exponents in a fixed bounded initial segment handled separately if necessary. For each desired leading exponent $c$ there are ordinary nonnegative integers
$$
     c=b+a,\qquad |a|\ge2,\qquad
     b+x\in E\quad(x\preceq a,\ 2|x|\le|a|).                     \tag{3}
$$
Fix $s\in K$. Use the functions of $v$
$$
                       v^b B_a(i,v+s).                            \tag{4}
$$
They vanish at $v=s$. For every fixed $i$, expansion gives only powers in $E$, since $(i+s+v)^x$ uses exponents $y\preceq x$. With $u=v+s$, adding the functions for $i$ and $i+u$ gives $v^b(v+s)^a$, with leading coefficient one at $v^c$ by (2). For any exceptional $c$ within the bounded initial segment, include $0,\ldots,c$ in $E$ and use $i(v+s)^{c-1}$ for $c\ge2$, with difference $(v+s)^c$. For $c=1$ use $i^{2^{d-1}}(v+s)^{2^{d-1}}$, also including $2^{d-1}$ in $E$. The difference is $(v+s)^{2^d}=v+s$ as a function on $K$.

These $m-1$ difference functions for $1\le c\le m-1$ have polynomial representatives of respective degrees $c$ with nonzero leading coefficients. They form a basis of all $K$-valued functions vanishing at $s$, since a nonzero polynomial of degree less than $m$ cannot vanish at all $m$ field elements. In particular take their linear combination for $1_{v\ne s}$. Apply the same coefficients to the primitives (4) and the exceptional primitives, then apply one fixed binary linear functional $K\to\mathbb F_2$ taking $1$ to $1$. This gives binary functions $a_{s,i}$ vanishing at $s$ and satisfying
$$
                a_{s,i}(s+u)+a_{s,i+u}(s+u)=1
                              \qquad(u\ne0).                      \tag{5}
$$
They lie in one common binary space of dimension at most $d|E|$, the image of the span of $v^e$, $e\in E$, over $K$ under that functional. This space contains the constants. Using the ordinary field trace without a multiplier would give zero on $1$ in even dimension.

The ordinary addition in (3) is essential. The supports of $a,b$ may overlap, and binary carries are allowed. There is no reduction of any exponent modulo $m-1$ in (3)–(4).

## 3. Covering all the leading powers

Let $0<\theta<1/2$ be fixed. In each range $2^t\le c<2^{t+1}$, $0\le t<d$, take $k=\lfloor\theta t\rfloor$. Use the exceptional rule for the bounded initial ranges with $k<2$. Put
$$
                  \mathcal A_t=\{0\le a<2^t:|a|=k\}.
$$
For each $c$ in the range, all $\binom tk$ differences $b=c-a$ are distinct and in $[0,2^{t+1})$. Choose at most
$$
                   \left\lceil(t+2)\,2^{t+1}/\binom tk\right\rceil
$$
shifts $b$ covering the entire range. Independent uniform draws miss any prescribed $c$ with probability at most $e^{-t-2}$ and a union bound suffices. For each chosen $b$ include $b+x$ for $0\le x<2^t$, $|x|\le\lfloor k/2\rfloor$, omitting sums above $m-1$. Any $x\preceq a$ for the chosen representation of $c$ has $b+x\le c$, so the omissions are harmless. This proves (3). The cost is at most
$$
       d^{O(1)} 2^{\,d(1-H_2(\theta)+H_2(\theta/2))}
$$
by the binomial theorem and the entropy bounds used in [compressed stars §3](compressed-stars.md). More explicitly one pays the number of shifts times $\sum_{j\le k/2}\binom tj$ in each range, with a polynomial allowance for rounding and summation.

The minimum occurs at $\theta=1-1/\sqrt2$. Indeed the derivative of $H_2(\theta)-H_2(\theta/2)$ is $\log_2((1-\theta)/\sqrt{\theta(2-\theta)})$, changing sign there from positive to negative. At this parameter the exponential base is $4(\sqrt2-1)$. Thus the binary dimension is at most $d^{O(1)}\lambda^d$. This bypasses the lower estimate of [compressed stars §6](compressed-stars.md) for constructions using disjoint coordinate cores.

## 4. Latin tables and counts

Use (5) as (1) of [compressed stars](compressed-stars.md). If $r$ is the binary dimension just constructed, take a fibre of size $2^{3r-1+p}$ for any padding integer $p\ge0$. This gives the full order $n=m2^{3r-1+p}$. Each colour is half the table and has, per pivot, exactly $n^3/(8m)$ ordered matched squares including repetitions. The number of unordered monochromatic witnesses of each colour is $n^3/(32m)-n^2/8$, all Pasches. The whole square has odd colour sum if and only if the two matched ends lie over different base cells.

At $n=2^L$ choose $d=\lfloor(\log_2 L-C\log_2\log_2 L)/\log_2\lambda\rfloor$ with sufficiently large fixed $C$, and pad to the target. For other orders use the product and transversal prolongation in [compressed stars §4](compressed-stars.md). Its cost $O(n^{5/2})$ is negligible relative to (1). The argument of §5 there gives the matching $\Theta_\delta(n^3/m)$ estimate for the minimum count in a density-$\delta$ subset of each resulting host, $0<\delta\le1/2$. This comparison inside the hosts uses abelian removal. The upper bound and the field argument above need no removal theorem.

## 5. Checks

[DATA] [Checker](code/check_codex_power_stars.py) constructs binary fields directly by searching for primitive polynomials. It uses greedy covers with $k$ at least two for the small ranges where possible. It expands the primitives into exponent coefficients, checks their support, and solves by descending leading degree for the target $(v+s)^{m-1}$, which vanishes at $s$ itself. Through dimension six all pivots are tested. In dimensions seven and eight it tests a sample including zero and one. Over dimensions two to eight this gives 1118784 directed tests in the field before applying a functional, including the zero-direction tests. There were 370 leading-degree choices with overlapping bit supports for $a,b$.
