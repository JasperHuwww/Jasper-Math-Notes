# An unconditional lower bound by separating clean planes

[Local proof modulo the cited finite and transfer inputs. Provisional, independent review requested.] Use the finite four-colour problem of [four-palette (7)](four-palette.md). The bound here is unconditional within that optimization. Its interpretation in terms of actual sails still has both the stated host and nonsail hypotheses.

For $A=S-33$, $a=\mathbb E A$, in growing dimension the result is
$$
      \liminf a\ \ge\ 29519/147456,\qquad
      \boxed{\quad\frac{4895567}{1934917632}\le
            \frac{s_\infty}{6\cdot3^7}\le\frac{1895}{746496}.\quad} \tag{1}
$$
The lower bound is $4895567/4911840$ of the field construction. To obtain it combine the spanning case, the incidence estimate of [palette variance](palette-variance.md), the five-dimensional dichotomy and the punctured-pencil comparison. All the point errors below refer to one simultaneous alignment.

## 1. Reduction to a sparse error set

Pass to convergent subsequences for the bounded statistics below. Use limiting variables with $o(1)$ errors understood from bounded-rank sampling. If one of the three columns has a seed with special extensions spanning the quotient, [spanning columns](spanning-columns.md) gives the upper example as a lower bound along that subsequence. Hence work with **no** such seed in any column.

Write $p=\mathbb E J$ in the notation of palette variance. By its §§2–3,
$$
                   a\ge\max(p(1-p),.9-1.8p).
$$
For $p\le.38$ use the second bound. For $.38\le p\le.72$ use the first, which is at least $.2016$. Thus assume $p\ge.72$.

On every line let $\chi$ be the unique distinguished colour. For each colour $c$ let $\tau_c$ be its global fraction of lines, $t_c(x)$ its fraction among lines through the nonzero point $x$. Two uniformly sampled distinct incident lines agree in $\chi$ with probability at least $(1+6p)/7$. Indeed the minimum of $\sum_c k_c(k_c-1)/42$ over compositions of seven is $1/7$. Conditioning the two lines on their intersection gives agreement $\mathbb E_x\sum_c t_c(x)^2+o(1)$. Now
$$
        \mathbb E_x\sum_c t_c(x)^2\le
                        (1+2\sum_c\tau_c^2)/3+o(1).               \tag{2}
$$
For each $c$ take the centered indicator on a uniform line and subtract the sum of $t_c(x)-\tau_c$ at its three points. The resulting squared norm is nonnegative. Each of the three terms has covariance $\operatorname{Var} t_c$ with the indicator, and the three terms have pairwise covariance $o(1)$ because any two points in a randomly ordered line are a uniform distinct pair. Sum over $c$ to get (2).

Hence $\sum\tau_c^2\ge(9p-2)/7\ge16/25$. In particular the largest mass $\tau$ is above $1/2$. Since $\tau^2+(1-\tau)^2\ge16/25$, its deficit $\delta=1-\tau$ is less than $.24$. Translate colours to put this dominant colour at zero. Extend $f(0)=0$. Then $\Pr[f(x)+f(y)\ne f(x+y)]\le\delta+o(1)$ under independent uniform sampling.

For each nonzero character $\lambda$ of the two-bit target, put $F(x)=(-1)^{\lambda(f(x))}$. If the scalar test fails on fraction $\delta_\lambda$, then
$$
         1-2\delta_\lambda=\sum_\xi \widehat F(\xi)^3
                              \le\max_\xi\widehat F(\xi)
$$
by Parseval. A linear bit therefore approximates the corresponding reading with error at most $\delta_\lambda$. The three errors sum to at most $2\delta+o(1)<1/2$, so the three linear bits sum to zero. Otherwise their sum is one on half the space, requiring at least one error there. They are the readings of a common linear map, which can be subtracted from $f$. Every remaining nonzero value contributes two bit errors. The resulting support $E$ has density $e\le\delta$.

Exactly one nonzero value on a line makes the zero colour fail. Counting these lines by the first two moments gives $\delta\ge3e-6e^2$, using the point count minus twice its number of pairs as a lower bound. On $[.10,.24]$ the quadratic is at least $.24$. Consequently $0\le e\le1/10$.

## 2. Clean five-spaces

Call a subspace clean if it misses $E$. Fix one column $Bv$ for $v\ne0$. Let $P,T,N$ be the full probabilities for a random five-space to be clean and respectively special, using at most two line-sum values, or neither. These are disjoint by [ternary sail energy §§2–4](ternary-sail-energy.md). Their sum satisfies, for $0\le e\le7/200$,
$$
                  P+T+N\ge F_5(e)=\prod_{i=0}^4(1-2^i e).
$$
Indeed, given a clean $i$-space, the new coset formed by a uniform next independent generator hits $E$ with probability at most $2^i|E|/(|V|-2^i)$. Only five steps are used.

Define
$$
                 \beta=\min_{H\text{ hyperplane of }V}
                              \frac{|E\cap H|}{|V|}.
$$
The denominator is the full space. Every clean seed is contained in some hyperplane $H$ containing **all** its special extension directions, by nonspanning. At least half the extensions go outside $H$. These are nonspecial, hence two-colour by ternary sail energy §4. For this part of the count only errors outside $H$ can spoil an extension. The new coset has 16 points, so at most $16(e-\beta)+o(1)$ of **all** extensions go outside and are spoiled. This bound is uniform even though $H$ may depend on the seed and on the column.

Put $y=(1-32(e-\beta))_+$. The frequency of clean two-colour extensions is at least $y/2-o(1)$. The frequency of clean special ones is at most $1/2$. Consequently the former frequency is at least $y$ times the latter up to $o(1)$. On a uniform incident pair of a four-space and a five-space, count these events first through the seed, then through the five-space. A special five-space contains 16 seeds, and a two-colour one contains at most 22 by ternary sail energy §4. Hence
$$
           22T\ge16y P,\qquad r=\tfrac8{11}y.
$$
The unconditional probability that a random plane is clean and monochromatic in the column is at least
$$
       \frac{11T+6N}{155}\ \ge\
                 \frac{F_5(e)}{155}\frac{11r}{1+r}.                \tag{3}
$$
For the first inequality sample a plane in a uniform five-space and count only clean five-spaces, using the five-dimensional lower counts from ternary sail energy. For the second note $11r/(1+r)\le6$.

On a clean plane the offset is zero. Its score excess is four times the number of the three nonzero columns whose line values are constant on the plane, by the plane table. Add (3) for the three columns. No independence of their seed events is used. Thus clean planes supply at least
$$
     C(e,\beta)=\frac{1056}{155} F_5(e)\frac{y}{11+8y}
                           \qquad(0\le e\le7/200).                 \tag{4}
$$
Use zero beyond that interval.

## 3. Charging collinear errors to the same hyperplane test

Retain the first line of [punctured pencils (5)](punctured-pencils.md). Its $L$ is the probability that three points $x,y,x+y$ carry the same nonzero error value. Every such triple meets every hyperplane, since the quotient has order two. For a hyperplane realizing the minimum in $\beta$, choose which of the three members lies inside it and require one specified other point to be an error. Any two positions are independent, so
$$
                            L\le 3e\beta.                          \tag{5}
$$
This compares statistics for the same point set. One cannot charge the cost of the same-value triples while also assuming all the errors can be placed outside each relevant hyperplane.

For $e\le7/200$ the function $42u^2-56u^3$ is convex on $[0,e]$. Sum it over the three nonzero error masses with sum $e$. Using (5) in the pencil comparison and adding (4) gives
$$
 a\ge 7e-28e^2-\tfrac{56}{9}e^3+14e\,t(2e)
              +C(e,\beta)-\tfrac{609}{16}e\beta.                  \tag{6}
$$
For fixed $e$ this right hand side is minimized at $\beta=(e-1/32)_+$. Before this point the clean term vanishes. After it the derivative of the clean term is at least
$$
   \frac{1056}{155} F_5(7/200)\frac{11\cdot32}{19^2}
                   >\frac85 >\frac{609}{16}\frac7{200},
$$
using $F_5(7/200)=76408893/312500000$. Thus the estimate uses all possible hyperplane concentrations.

## 4. Scalar check

For $e\le1/32$ the resulting bound is $B(e)+C(e,0)$ where
$$
              B(e)=\frac{63}{8}e-49e^2+\frac{574}{9}e^3.
$$
With $z=1-32e$, the coefficients in increasing order of
$(11+8z)(B(e)+C(e,0)-29519/147456)$ are
$$
    0,\quad\frac{15323}{49152},\quad\frac{3773573}{2539520},
    \quad\frac{23011489}{22855680},\quad\frac{550703}{2856960},
    \quad\frac{1881}{158720},\quad\frac{33}{158720}.
$$
For $1/32\le e\le7/200$ use (2) of punctured pencils. The resulting cubic
$$
                    \frac{1421}{128}e-\frac{2401}{16}e^2
                                      -\frac{56}{9}e^3
$$
is concave on the interval, with endpoint values $29519/147456$ and $14721217/72000000$. For $7/200\le e\le1/10$, the separate estimate $7e-35e^2$ is at least $1617/8000$. This proves (1), with the original normalization and upper construction of four-palette §§6,8–9. The [exact checks](check_nonspanning.py) verify the scalar comparison and the local charging rule, without formally certifying the other deductions.

The only possible limiting equality case for this numerical lower bound has $e=1/32$, $\beta=0$ and all three nonzero error masses equal, by strictness of the derivative and convexity bounds. In particular the errors are asymptotically supported in an affine hyperplane avoiding zero. The same-value collinear probability vanishes. This describes necessary conditions for equality in the estimates, without asserting a realizing family.
