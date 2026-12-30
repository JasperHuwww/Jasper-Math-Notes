# Completing the six crosses from one projection at arbitrary density

[PROOF, provisional hand proof] This combines the diagonal of [five crosses](five-crosses.md) with the finite fourth moment of [arm energy §1](ramsey/arm-energy.md). No angular flip or half-density hypothesis enters the comparison.

## 1. Statement

Let $D\subset E$ be partial Latin squares on three common parts of size $n$, $|D|\ge\delta n^2$. Fix $h\ge2$. Seek $\Omega(n^{2h})$ ordered initial cells of $D$ with every cross occupied. We allow all crosses in the $XY$ plane to be completed in $E$, and require all others in $D$. Write $F$ for the $XY$ projection of $E$. Use
$$
        B_F(k)=\sum_{j\le k}\sigma_j(F/n)^2
$$
with zeros beyond $n$. Parameterize $D$ by $Y,Z$ with $X$ as entries. Write $m_D(\mathbf x)$ for the number of ordered rectangles in this presentation with given ordered entries $\mathbf x\in X^4$, allowing repetitions. Each rectangle in sums below must be fully occupied in $D$.

Suppose integers $k_n\ge1$ satisfy
$$
 \begin{split}
 \lim_{C\to\infty}\limsup_n n^{-4}
       \sum_{m_D(\mathbf x)>C k_n}m_D(\mathbf x)&=0,\\
 \lim_{j\to\infty}\limsup_n
       \big(B_F(\lceil C k_n\rceil)-B_F(j)\big)_+&=0
                       \quad\text{for every fixed }C>0 .
 \end{split}                                                      \tag{1}
$$
Then the sought count has positive lower limit in the stated units. The constant may depend on the sequences in (1). In particular one may use
$$
        k_n=\max(1,\lceil n^{-4}\sum_{\mathbf x}m_D(\mathbf x)^2\rceil).
                                                                    \tag{2}
$$
The first line then follows by Markov. This scale is $o(n)$ when $N(D)=O(n^2)$ by [ordinary scarcity §1](ordinary-scarcity.md). In that regime it thus suffices that the squared singular mass on the chosen plane between bounded and sublinear ranks vanishes, in the sense of the second line for every $k_n=o(n)$. This allows positive mass at fixed ranks. With $D=E$ one plane suffices for the full marked count, and with an ambient host having subcubic four-cell count, [five crosses §3](five-crosses.md) then gives **all** prescriptions of the $6\binom h2$ bits. Both $D$ and the plane in this last application refer to the marked table. No claim is made that (1) holds automatically.

## 2. A positive main term

Pass to an arbitrary subsequence. As in [pattern compression §2](pattern-compression.md), on a further subsequence take $0\le P\le1$ with
$$
 \|F-P\|_{\rm cut}=o(1)
$$
and with approximations by bounded step matrices in normalized $L^2$, at each fixed accuracy using boundedly many classes. For example take a slowly increasing diagonal of nested weak regularity partitions with converged energies. The limiting squared error between levels is their difference of limiting energies. Write $R=F-P$. Its largest normalized singular value is $o(1)$ by the cut bound. Indeed truncate unit $L^2$ tests at a fixed constant and then let that constant grow, using boundedness for the discarded $L^1$ tails.

For the main term leave all $XZ,YZ$ requirements in $D$ and use $P$ for every $XY$ cross in both directions. This term has positive lower limit. Here is a proof keeping errors relative to a single selected class.

Take $t=\delta/8$. The mass of $D$ on $P(x,y)<2t$ is at most $3t+o(1)$ in units of $n^2$. To see this majorize by a continuous piecewise linear function equal to one up to $2t$, zero from $3t$ onwards and valued in $[0,1]$. Against this function of $P$ one can replace $F$ by $P$ by fixed step approximation and the cut bound. Use $1_{\operatorname{proj}_{XY}D}\le F$.

Put $\kappa=\delta/4$. For each sufficiently small fixed $\epsilon>0$ we can partition the rows into boundedly many classes with functions $p_I(y)$, so all but at most $\delta n/8$ rows satisfy
$$
                      \mathbb E_y |P(x,y)-p_I(y)|\le\epsilon .
$$
This follows by step approximation with error chosen after $\epsilon$. Some class of good rows $I$ of size $q\gg n$ has at least $\kappa q n$ cells of $D$ with $P(x,y)\ge2t$ and $p_I(y)\ge 3t/2$. Indeed violating the second test at a good row costs at most $2\epsilon n/t$ positions there. The lower bound on $q/n$ may depend on the partition size.

Keep these cells and sample ordered stars of $h$ arms at a common symbol. There are at least $\kappa^h q^h n$ by convexity. For an ordered pair of distinct roles, an unwanted cross $P(x_i,y_j)<t$ costs at most
$$
                      (2\epsilon/t)q^h n
$$
stars. First choose $x_i\in I$ and an exceptional $y_j$ for that row, then $x_j\in I$. These determine the common symbol and hence $y_i$, leaving at most $q^{h-2}$ choices. Choose $2h(h-1)\epsilon/t<\kappa^h/2$ as well as the earlier smallness requirement. This choice is independent of the eventual size of $I$.

We have $\Omega(n^{h+1})$ diagonal stars satisfying every threshold in both directions. The projection lift of [five crosses §1](five-crosses.md) passes them to $\Omega(n^{2h})$ tuples satisfying all $XZ,YZ$ crosses in $D$ and the same $P$ thresholds. This proves positivity of the main term.

## 3. What a failure forces

Suppose the required count is $o(n^{2h})$. Telescope the $XY$ factors from the main term to the true $F$. One slot with $R(x_i,y_j)$ must have a contribution bounded away from zero in absolute value on a further subsequence. Freeze the other $h-2$ cells and the symbol of the test cell $j$. For fixed $s=y_j$ these data determine cell $j$ if defined. The other factor using $x_i$ against this cell reads its frozen symbol. As in [five crosses §3](five-crosses.md), this gives a test
$$
  \left|n^{-3}\sum_{(x,y,z)\in D,\,s}
               U(x,y,z) R(x,s) W(y,s) Z(z,s)\right|\ge 2\zeta       \tag{3}
$$
for some $\zeta>0$, with weights bounded by one. In particular the opposite $XY$ factor is in $W$. All frozen cells have their own individual tests, which cause no change of denominator.

Let $r$ be any integer with $B_R(r)\le\zeta^2$. Remove the first $r$ singular terms of $R$, writing $Q$ for the tail. The tested $(x,s)$ marginal is dominated by uniform and hence the loss in (3) is at most $\zeta$. Columns of $Q$ have probability $L^2$ norm at most one by projection, and $\lambda_1(Q)=\sigma_1(Q/n)\le 1/\sqrt{r+1}$. Write
$$
              c_Q(\mathbf x)=\mathbb E_s\prod_{\alpha=1}^4 Q(x_\alpha,s).
$$
The two Cauchy steps of [arm energy (1)](ramsey/arm-energy.md) give
$$
 \zeta^4\le n^{-4}\sum_{\mathbf x}m_D(\mathbf x)|c_Q(\mathbf x)|,\qquad
             \mathbb E_{\mathbf x}|c_Q(\mathbf x)|^2
               \le \sum_j\lambda_j(Q)^4\le1/(r+1).              \tag{4}
$$
In the second estimate the four $x$ coordinates are uniform independent.

In addition,
$$
              n^{-4}\sum_{\mathbf x}m_D(\mathbf x)|c_Q(\mathbf x)|^{3/2}
                          \le1.                                  \tag{5}
$$
Indeed any three specified entries have at most $n$ lifts, choosing the common row of two of them and completing by Latin uniqueness. At each $s$, use Hölder on the four triples of entries. The geometric mean of the four products of the three squares is precisely the absolute fourfold product to power $3/2$. Each triple of squares has integral at most one by the load bound and the column norm. Use Jensen in $s$.

Consequently, for some $c>0$ independent of $r$, at least $c n^4$ actual rectangles satisfy both
$$
              m_D(\mathbf x)\ge c(r+1),\qquad |c_Q(\mathbf x)|\ge c.
                                                                    \tag{6}
$$
In fact the contribution of multiplicities below $a(r+1)$ to (4) is at most $\sqrt a$ by Cauchy, and values of $|c_Q|<b$ cost at most $b$. Choose $\sqrt a=b=\zeta^4/4$ and use (5) on the remainder. No bounded entry assumption on $Q$ was used.

## 4. Comparing the ranks

For any $l_n$ satisfying the second line of (1) with $l_n$ in place of $\lceil Ck_n\rceil$, we have $B_R(l_n)=o(1)$. Here is the rank argument to avoid confusing a cut approximation with a Hilbert space approximation. For every fixed $j$, the top $j$ singular values of $F/n$ and $P/n$ differ by $o(1)$ by the operator bound on $R$. Uniformly for any orthogonal row projection $\Pi$ of rank $\le l_n$, let $\Pi'$ project onto its sum of ranges with the leading $j$ left singular directions of $P$. Then
$$
 \|\Pi R\|_2^2\le\|\Pi'R\|_2^2
 \le B_F(l_n+j)-B_P(j)+2\left(\sum_{i>j}\lambda_i(P)^2\right)^{1/2}+o_j(1).          \tag{7}
$$
Expand $\Pi'F=\Pi'P+\Pi'R$. The cross against the first $j$ terms of $P$ is negligible by the operator norm. The other terms cost at most the displayed square-root error by Cauchy and $\|R\|_2\le1$. This error tends to zero as $j\to\infty$ by step approximation.

If $l_n$ is bounded the conclusion follows directly. Otherwise pass to $l_n\to\infty$ and note $B_F(l_n+j)-B_F(l_n)\le j/l_n$. Take the supremum in (7), then let $j\to\infty$. This proves the claimed transfer with the square-root error.

By (1) we may now choose $r=\lceil C_n k_n\rceil$ with $C_n\to\infty$ sufficiently slowly and $B_R(r)=o(1)$. Equation (6) contradicts the first line of (1). This proves §1.
