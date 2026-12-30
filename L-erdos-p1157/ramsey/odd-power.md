# Cost of breaking alternating cycles in Latin products

[PROOF, provisional hand proof] This determines the exponent in the **unsigned** obstruction of [odd short §2](odd-short.md), for arbitrary fixed Latin bases. It only treats internal antidiagonals. No assertion about realizing a signing, or avoiding witnesses in a dense product, follows.

## 1. Endpoint laws

Let $A$ be a full Latin table of order $b>1$, with $M_s$ its matching sending a row to the column of symbol $s$. Let $L$ be the least common multiple of the lengths of cycles of $P=M_s^{-1}M_t$ over all ordered $s,t$, including fixed points when $s=t$. Sample $X,s,t$ uniformly and independently. Put
$$
          X_i=P^iX,\qquad Y_i=M_s X_i,\qquad
          \pi_r=\mathop{\rm Law}(X,Y_r),\qquad
          D_r=\sum_{x,y}\pi_r(x,y)\log(b^2\pi_r(x,y)).
$$
The indices are residues modulo $L$, and all logarithms are natural. Both one-coordinate marginals of $\pi_r$ are uniform. Each pair has positive probability from $s=t$. Exchanging the symbols gives $\pi_{1-r}=\pi_r$. At $r=0,1,2,-1$ this law is uniform, by the complete version of [odd short (1)](odd-short.md). Rotation at fixed symbols preserves the measure on records, so $(X_i,Y_{i+r})$ also has law $\pi_r$.

## 2. Sharp exponent at a fixed base

Take $m=b^k$ and the direct power $A^k$. For an ordinary set $B$ of deleted row-column positions, count **surviving records** $(X,s,t)$ with $s\ne t$ on a closed alternating cycle whose every internal antidiagonal is broken by $B$. Here all its matching entries must be undeleted. The denominator is $m^3$, with no conditioning. Put
$$
            \kappa=\frac{\max_r D_r}{\log b}.
$$
If the count is $\Omega(m^3)$ then
$$
                           |B|\ge m^{2-\kappa-o(1)}.              \tag{1}
$$
If $\kappa>0$ there is a choice of $|B|\le m^{2-\kappa+o(1)}$ for which the count is $(1-o(1))m^3$. If $\kappa=0$ the count is at most $L^2m|B|$ for every $k$, so a deletion of vanishing density does not suffice.

Indeed the length of a random cycle in the full power equals $L$ with probability tending to one. Each proper divisor $d$ has $\Pr(P^d X=X)<1$ on the base, and the probability in the product is the $k$th power. A closed surviving cycle is a full original cycle. A record counted above has at least one of the $L^2$ positions $(X_i,Y_{i+r})$ deleted. For each offset the probability law of this position is $\pi_r^{\otimes k}$. Except for $o(1)$ probability its point mass is between
$$
     \exp[-k(2\log b-D_r)-k^{2/3}]\quad\text{and}\quad
     \exp[-k(2\log b-D_r)+k^{2/3}]
$$
by the variance bound for the sum of the negative log probabilities. A union bound gives (1) and the uniform case follows immediately.

Conversely choose a maximizing $r$ when $\kappa>0$ and delete the entire typical set given by this interval. Its size has the claimed upper bound by the lower point mass. With probability $1-o(1)$ all positions at offsets $r,1-r$ are in the deleted set, and no matching position is there by uniformity at offsets $0,1$. On a length-$L$ cycle an antidiagonal indexed by $l$ meets offset $r$ exactly if $2i+r=l\bmod L$ is solvable. For odd $L$ one offset suffices. For even $L$ the two offsets cover both parities. This proves the matching upper bound, including survival. In fact every offset with divergence strictly below the maximum survives at all starts with high probability by the same typical mass estimate.

## 3. Varying factors of bounded order

For a sequence of products with factor orders $2\le b_j\le b_*$ and order $m=\prod_j b_j\to\infty$, fix $L$ divisible by all possible cycle lengths, for example $b_*!$. Set
$$
            E_m=\max_{r\bmod L}\sum_j D_{j,r}.
$$
The exact criterion for breaking all antidiagonals on a proportion tending to one of the original records while preserving their matching entries by deleting $o(m^2)$ ordinary positions is
$$
                                 E_m\to\infty.                     \tag{2}
$$
In this regime deleting $m^2\exp(-E_m+O(E_m^{2/3}))$ positions suffices, and a positive fraction along such a sequence requires at least $m^2\exp(-E_m-O(E_m^{2/3}))$ positions. These are bounds on the deletion size, with constants allowed to depend on $b_*$ and the desired positive fraction.

To see this use the log likelihood against uniform of each offset law. Its variance is at most $C(b_*)$ times its mean since there are finitely many single-factor laws, and the uniform one contributes nothing to either. Hence at every offset an error $E_m^{2/3}$ around its own mean suffices with probability tending to one. Delete the likelihood upper level set with log likelihood at least $E_m-E_m^{2/3}$ for a maximizing offset. Its size follows by summing probabilities. Each actual length divides $L$, so the antidiagonal test works without requiring concentration on a single period. The exceptional $s=t$ records have probability $1/m$. The lower bound follows by the same union bound as in §2. Finally on any subsequence where $E_m$ stays bounded each offset has only boundedly many nonuniform factors and hence has bounded density ratio to uniform, which precludes a positive proportion. Equivalently (2) requires the number of factors having **some** nonuniform endpoint law to tend to infinity, by finiteness of the list and the common period.

## 4. The period-six exponent

Suppose all periods divide six. Only $3,4$ can have positive divergence and these agree. The two columns $Y_3,Y_4$ are independent uniform since $X_3$ is independent of $(s,t)$ and they are the two images at that row. Thus, writing $\mathsf H$ for entropy,
$$
 2\mathsf H(Y_3\mid X)\ \ge\ \mathsf H(Y_3,Y_4\mid X)
      =\log b+\mathsf H(X\mid Y_3,Y_4)
      \ \ge\ (1+1/b)\log b .
$$
For the last step, $Y_3=Y_4$ exactly at $s=t$, of probability $1/b$, and conditioned on any particular common value there, $X$ is uniform. It follows that
$$
                 \kappa\le (1-1/b)/2.                              \tag{3}
$$
In fact the inequality is strict. Equality would give conditional independence of $Y_3,Y_4$ given $X$ with the same conditional law. For each $y$, averaging the square of its conditional probability would then give $1/b^2$, the square of its mean. Thus all the conditional probabilities would be uniform, yielding $\kappa=0$.

For the six-element example of odd short §2 the count ratios to uniform are $2,1,1,1,1/2,1/2$ in each row. Thus $D_3=(\log 2)/6$, and the exponent of the least deletion size for a positive fraction in the powers is
$$
                    2-\frac{\log 2}{6\log 6}=1.93552\ldots .
$$
The assertion is about **density on the original cubic record space**. A dense family of positive signed six-cycles would have to pass the same necessary deletion test. This does not make the construction a signed example.

## 5. Small bases

[Finite checker](check_odd_power.py) lists the reduced matching arrays of orders two through six by successive rows, first row and column in natural order. Independent relabellings of rows, columns and symbols preserve the period and the multiset of probabilities at every offset, so reduction suffices. The reduced counts are $1,1,4,56,9408$. Among the last group exactly 456 have period dividing six. Of these 336 have uniform endpoints and the other 120 have the histogram of §4. The smaller orders with periods dividing six have uniform endpoints. The comparison uses the integer $\prod c_{xy}^{c_{xy}}$ for the endpoint counts $c_{xy}$ and never rounds an entropy.

Consequently even with mixed factors of orders at most six and all periods dividing six, the exponent in §4 is best possible for this particular deletion problem. Indeed each nonuniform factor contributes the same divergence and consumes $\log 6$ of the total log order. This need not hold for larger bases.
