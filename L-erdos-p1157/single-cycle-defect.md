# A single cycle of positive matched rectangles

[PROOF with finite integer step, provisional] Consider one order-$n$ Hadamard matrix $A$. Take $D$ to be the diagonal of its diagonal signs, and put
$$
      E=(AD+DA^\top)/2-I,\qquad K=(AD-DA^\top)/2.
$$
Assume $DED=-E$ and $E\mathbf1=0$. If the support graph of $E$ has a **single nonempty component which is a cycle**, then
$$
                               n\in\{8,12\}.                         \tag{1}
$$
This is local to one matching. In a full joint zero $B=Q=0$ of [matching defects](matching-defects.md), the possibility $12$ is separately excluded by the [complete table test](clean-orders.md). At eight the one-cycle case occurs in a full table.

## 1. Two numbers on each frequency plane

The local proofs of [matching defects §§3–5](matching-defects.md) need only the hypotheses here. They show that the length is $2l$ for odd $l\ge3$ and $n=2l+2$. Write the cross block of $E$ on the two sides as $V=I-S$ with $S$ a cyclic shift on $l$ positions, after choosing the starting edges and orientation. The same proof works with an overall negative sign on $V$. Put
$$
      \alpha_j=2-2\cos(2\pi j/l),\qquad 1\le j<l .
$$
Each nonzero eigenvalue $\alpha_j$ of $E^2$ occurs on one real two-plane in each side. The two indices $j,l-j$ denote the same plane. For this eigenvalue identify the second plane with the first by $V/\sqrt{\alpha_j}$. On their sum $E$ is now the block interchange times $\sqrt{\alpha_j}$. Since $K$ commutes with $E^2$ and $E$, on this sum it has the form
$$
                    \begin{pmatrix}J&W\\W&J\end{pmatrix}
$$
with $J,W$ real skew matrices of order two. Write $J^2=-\beta_j I$, $W^2=-\gamma_j I$. Both are multiples of the same quarter-turn, so comparison in $K^2=(I+E)^2-nI$ gives
$$
 \boxed{\quad \beta_j+\gamma_j=2l+1-\alpha_j,\qquad
                  \beta_j\gamma_j=\alpha_j .\quad}                \tag{2}
$$

The restriction $K_{11}$ to the first side is a skew tournament matrix, annihilating the constant vector. Therefore
$$
 \sum_{j=1}^{l-1}\beta_j=l(l-1),\qquad
      1\le\prod_{j=1}^{l-1}\beta_j\le l^2 .                        \tag{3}
$$
For the first equality sum its entry squares. For the product inequalities, the restrictions of $K_{11}K_{11}^\top$ and $K_{12}K_{12}^\top$ to the sum-zero space of that side have eigenvalues $\beta_j$ and $\gamma_j$ respectively. Here $K_{12}$ uses the second cycle side only. There is no leakage at a nonzero frequency to an isolated vertex by commutation with $E^2$. Both restrictions preserve the integral sum-zero lattice and have positive integer determinant by (2). Their determinant product is $\prod_j\alpha_j=l^2$, by evaluating $(x^l-1)/(x-1)$ at $1$.

## 2. A trace versus determinant inequality

Assume $l\ge7$. For each $j$ the smaller of the two numbers in (2) is at most $3/l$. Indeed the larger is at least $(2l-3)/2$, so the smaller is at most $8/(2l-3)<1$. Iterating once gives at most $4/(2l-4)\le3/l$. The larger is between $2l-4$ and $2l+1$.

Let $M$ index large $\beta_j$, and $P$ small $\beta_j$. The two sets have the same size $r=(l-1)/2$. If $|M|\le(l-3)/2$, even the upper estimate $(2l+1)(l-3)/2+3$ is too small in (3). If $|M|\ge(l+1)/2$, the lower estimate $(2l-3-3/l)(l+1)/2$ is too large. Indices occur in equal-value pairs, so $r$ must be even and $l\equiv1\pmod4$. Retaining $\alpha_j$ in (2) gives
$$
   \sum_M\alpha_j=r-\sum_M\gamma_j+\sum_P\beta_j\le r+3/2,
    \qquad \sum_P\alpha_j\ge 3r+1/2 ,
$$
since the sum over all $j$ is $2l$. In particular the small $\beta_j$ have a bias towards large $\alpha_j$.

Here and below logarithms are natural. For $0<t\le4$,
$$
      \log t\ge 1.38-.84(4-t)-\big(\log(.16/t)\big)_+.           \tag{4}
$$
Use concavity between $.16$ and $4$, then monotonicity of the affine function below $.16$. The endpoint bounds follow from $\log 2\ge 2(1/3+1/81)$ and $\exp(.92)>2.5$ by the first five Taylor terms.

For $1\le j\le l/2$ with $\alpha_j<.16$, one has $\pi j/l<.21$ and $2\sin(\pi j/l)\ge6.2j/l$ by $\sin t\ge t-t^3/6$ in this interval. Hence
$$
 \sum_{j=1}^{l-1}\big(\log(.16/\alpha_j)\big)_+
    \le 4\sum_{j\ge1}\big(\log(2l/(31j))\big)_+
    \le 8l/31 .
$$
For $l\ge169$ we use the sharper upper bound $8l/31-2(1+\log(4l/31))$. Indeed the positive part of the logarithm on the right is convex as a function of $j$, so the sum is at most the integral starting at $1/2$ by the midpoint inequality on each unit interval.

Write $H_j=2l+1-\alpha_j-\min(\beta_j,\gamma_j)$ for the larger number. The sum of $\log H_j$ over $M$ is at least that over $P$. To see this subtract $\log(2l+1)$ on each term. Bound each resulting logarithmic loss from below by $(\alpha_j+\min(\beta_j,\gamma_j))/(2l+1)$ and from above by the same numerator divided by $2l-4$. The difference of the two log sums is thus at least
$$
       \frac{3r+.5}{2l+1}-\frac{r+3}{2l-4}\ \ge\ 0 \qquad(l\ge7).
$$
Apply (4) just on $P$ and use (2). For $l\ge169$ this gives
$$
\begin{aligned}
 \sum_j\log\beta_j
 &\ge\sum_P\log\alpha_j\\
 &\ge .54r+.42-8l/31+2(1+\log(4l/31))
       > 2\log l .
\end{aligned}
$$
The last comparison uses $\log(31/4)<2.06$ by the exponential series through degree seven and $(.27-8/31)169+.15+2>4.12$. This contradicts (3).

## 3. The finite interval

For the odd integers $3\le l<169$, put $m=(l-1)/2$. Each $\mu=\sqrt{\alpha_j}$ has multiplicity two at $E$. Hence [matching defects (5)](matching-defects.md) requires
$$
             N_l=\prod_{j=1}^m \big((n-1-\alpha_j)^2-4\alpha_j\big)
                       \quad\text{to be an integer square}.         \tag{5}
$$
In detail, for each irreducible factor of the polynomial with roots $\alpha_1,\ldots,\alpha_m$, the product on that factor is the rational norm of a square in $\mathbb Q(\alpha_j)$. The roots are distinct algebraic integers and the product is integral. The descent to $\mathbb Q(\mu^2)$ matters here.

Compute without numerical eigenvalues. The monic polynomial
$$
              D_m(x)=1+\sum_{j=1}^m T_j(x),
    \quad T_0=2,\quad T_1=x,\quad T_{j+1}=xT_j-T_{j-1}
$$
has roots $2-\alpha_j$ by the geometric series on the $l$-th roots. The quadratic inside (5) has roots $n+1\pm2\sqrt n$ in the $\alpha$ variable. Thus
$$
           N_l=D_m(1-n+2\sqrt n)D_m(1-n-2\sqrt n).
$$
[The integer check](code/check_codex_matching_defects.py) uses pairs in $\mathbb Z[t]/(t^2-n)$ even for square $n$. The only square values in the tested interval are $4$ at $l=3$ and $3481$ at $l=5$. For a smaller certificate use $l\equiv1\bmod4$ for $l\ge7$ from §2 and $3\nmid l$ from [matching defects §5](matching-defects.md). Here are all remaining failures. Each entry $l:b$ means $N_l\equiv b\bmod p$ for a nonsquare $b$, checkable by the displayed recurrence modulo $p$.

| $p$ | $l:b$ |
| --- | --- |
| 5 | 13:3, 17:2, 37:2, 77:2, 85:3, 97:2, 113:3, 137:2, 145:2, 157:2 |
| 7 | 29:6, 53:5, 65:3, 73:3, 101:3, 109:5, 121:6, 133:6 |
| 11 | 125:2, 149:10, 161:10 |
| 13 | 61:7 |
| 17 | 41:10 |
| 19 | 25:13, 49:14 |
| 23 | 89:22 |

This proves (1) with that finite calculation. No exclusion for a union of several cycles is asserted by this argument.

## 4. Removing the zero row sums

In fact (1) holds assuming only that $A$ is Hadamard, $D$ gives its diagonal signs, and $DED=-E$. More generally we only need the off-diagonal support graph of $E$ to be a single cycle plus isolates. An odd cycle of length $v$ would give rank $v$ since the two cyclic orientations give equal nonzero terms in its determinant and there is no perfect matching. The rank bound (6) of matching defects, which uses only commutation and the entry magnitudes, would force $n=v$ odd and at least three, impossible for a Hadamard matrix. For an even cycle one can choose a diagonal bipartition involution in place of $D$ for the anticommutation step. In particular for an actual two-colouring with $Q=0$ and **just one** Hadamard sign board the exclusion applies on each opposite matching whose positive-product graph is a single cycle plus isolates. Indeed this board gives $s_X=s_Y=1$, hence $B_Z=0$ in [three Gram matrices (1)](three-gram.md). The joint condition on the other two orientations is unnecessary.

To prove this, restrict to a cycle of length $2l$ with $l\ge2$. The support and rank bound (6) and the eigenvalue multiplicity and square results of matching defects §§3–4 still apply. They only used the anticommutation, Hadamard and symmetry hypotheses. By simultaneous sign switches on the corresponding rows and columns of $AD$, its upper off-diagonal block in $E$ can be written as $V=I-S$, with $S$ a signed $l$-cycle. To obtain this, switch successively on a spanning path of the support. If the cycle sign of $S$ is positive, take $S$ ordinary. Then $E\mathbf1=0$ after switching and the proof is complete.

For negative cycle sign the block $V$ is invertible, so (6) gives $n=2l$, and $l$ is even. The squared eigenvalues are now
$$
          \alpha_j=2-2\cos((2j+1)\pi/l),\qquad 0\le j<l,
$$
each repeated on both sides. The half-integer frequencies again pair to give real planes. Apply exactly the two-plane calculation of §1, now without a constant mode. It gives
$$
  \beta_j+\gamma_j=2l-1-\alpha_j,\quad \beta_j\gamma_j=\alpha_j,
  \qquad \sum_j\beta_j=l(l-1),\qquad 1\le\prod_j\beta_j\le4.        \tag{6}
$$
In the product bound use $\det(I-S)=2$.

For $l\ge500$ the smaller number is at most $3/l$, since the larger first has lower bound $(2l-5)/2$, hence the smaller is below one and the larger at least $2l-6$. Put $M,P$ as in §2. Both sets have size $r=l/2$, since
$$
     (r-1)(2l-1)+3 < l(l-1) < (r+1)(2l-5-3/l).
$$
Now $\sum_M\alpha_j\le r+1.5$ by (6) and hence $\sum_P\alpha_j\ge 3r-1.5$. The half-integer version of the logarithmic loss in §2 is bounded by $8l/31$ by the midpoint inequality on the intervals starting at zero. Thus
$$
 \sum_j\log\beta_j\ \ge\
       .54r-1.26-8l/31+r\log((2l-6)/(2l-1))
       \ \ge\ (.27-8/31)l-1.26-2 >\log4 ,
$$
a contradiction.

For even $2\le l<500$ the analogue of (5) must again be an integer square. This time the monic polynomial for the distinct $2-\alpha_j$ is simply $T_{l/2}$, so test
$$
               T_{l/2}(1-n+2\sqrt n)T_{l/2}(1-n-2\sqrt n).
$$
The [same checker](code/check_codex_matching_defects.py) finds no nonnegative square. At $l=2,4$ the values are negative. This excludes the negative cycle sign throughout and proves the strengthening. The local test also works for an ordinary Hadamard board unrelated to any specified full Latin square, by choosing a permutation of its columns and normalizing the diagonal.
