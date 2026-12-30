# Few strongly biased quadratic centres, even when they move with the prime

2026-12-27. Unconditional result about a single integer set. It places restrictions on local explanations of the sparse problem. The [Dickson inverse theorem](polynomial-dickson-inverse.md) needed a single polynomial common to the primes. Here the local quadratic shifts, signs and selected lists can be chosen independently after seeing all the reductions. A large deviation at one centre is still possible.

## 1. Statement

Let $A\subseteq [1,N]$ have $M>0$ elements, write $L=\log(2N)$, and take primes $p\in(y/2,y]$ of count $P$. Write
$$
 b_p(u)=\left|M^{-1}\sum_{x\in A}\chi_p(x-u)\right|,\qquad
 C_p(u)=\max_{a\in\mathbb F_p^\times}\frac{\#\{x\in A:x\bmod p\in u+a\mathbb F_p^2\}}M ,
$$
where $\chi_p$ is the Legendre symbol and $\mathbb F_p^2$ in this note denotes the set of squares **including zero**. We use $y$ sufficiently large. Fix $\eta\in(0,1)$, $\epsilon\in(0,1/2)$. There is $C=C(\eta,\epsilon)$ such that with $t=\lceil C\log y\rceil$, the proportion of primes admitting **any** $t$ distinct centres with
$$
 \frac1t\sum_{i=1}^t b_p(u_i)\ \ge\ \eta
$$
is at most
$$
 \boxed{\quad O_{\eta,\epsilon}\!\left(y^{\epsilon}\left(\frac L{\sqrt y}+
                      \frac{\sqrt y}M\right)\right).\quad} \tag{1}
$$
The same result holds for the condition $t^{-1}\sum_i C_p(u_i)\ge 1/2+\eta$. It holds also when square-image membership is tested modulo $p^2$ and the centres are distinct modulo $p$, since reduction to the field can only increase the counts. No condition on the signs or size of the centres when lifted to integers is imposed.

For example, let $y=L^k$ for fixed $k>2$ and $M\ge y^{1/2+\delta}$ for any fixed $\delta>0$. Outside a power-small proportion of primes there are at most $O_{\eta,k,\delta}(\log\log N)$ centres for which a quadratic image contains more than $1/2+\eta$ of the actual vertices. This includes $M=\lceil y^2\rceil$ of the sparse test. A quadratic with leading coefficient invertible modulo $p$ has this form by completing the square. A Dickson polynomial $\lambda D_{2^j}(T,a)$ with nonzero scale has outer centre $-2\lambda a^{2^{j-1}}$, since $D_{2m}=D_m^2-2a^m$. Thus the bound applies to the distinct outer centres of arbitrary such explanations at the prime. Multiplicities of parametrizations of the same centre are not controlled.

## 2. A small subset of the field carries the biased vertices

Fix a prime and take any indicated list of centres. Choose signs $\varepsilon_i$ to make each signed mean nonnegative. Put
$$
 S(r)=\sum_{i=1}^t\varepsilon_i\chi_p(r-u_i),\qquad
 E_p=\{r:S(r)\ge\eta t/2\}.
$$
At least $\eta M/2$ elements of $A$ reduce into $E_p$, since $S\le t$ everywhere and its empirical mean is at least $\eta t$. For the alternative formulation note that
$$
 2 C_p(u)=1+b_p(u)+\frac{\#\{x\in A:x\equiv u\bmod p\}}M .
$$
The last terms sum to at most one over distinct centres. Hence the alternative implies the first formulation once $t\ge1/\eta$.

For any positive integer $s$,
$$
 \frac1p\sum_{r\in\mathbb F_p}S(r)^{2s}
 \le (2s)^s t^s + \frac{2s}{\sqrt p} t^{2s}. \tag{2}
$$
In the expansion, tuples with every multiplicity even are counted above by pairing positions and choosing one centre for each pair. The other products have a nonempty squarefree part of degree $l$. The [complete quadratic character sum bound, e.g. Katz, introduction](https://web.math.princeton.edu/~nmk/mellin330.pdf#page=6) gives an absolute sum at most $(l-1)\sqrt p$ on that part, and deleting the extra roots of even multiplicity costs at most $2s-l$ more. Signs have absolute value one. This proves (2) uniformly.

It follows that
$$
 |E_p|/p\le (8s/(\eta^2t))^s+
                  (2/\eta)^{2s}\,2s/\sqrt p
             \ll_{\eta,\epsilon} y^{-1/2+\epsilon}. \tag{3}
$$
Indeed choose $s=\lfloor c\log y\rfloor$ with $c=\epsilon/(4\log(2/\eta))$ and $C$ large enough that $8c/(\eta^2 C)\le e^{-2/c}$. Then the first term is at most $y^{-1}$ and the second $\ll y^{-1/2+\epsilon}$. Using this smaller moment than the list length allows every fixed $k>2$ in §1.

## 3. Paying for coincidences on actual integers

Write $n_{p,r}=\#\{x\in A:x\equiv r\bmod p\}$. Every prime counted in §1 satisfies
$$
 \sum_r n_{p,r}^2\ge\frac{(\eta M/2)^2}{|E_p|}
  \gg_{\eta,\epsilon} M^2/y^{1/2+\epsilon}
$$
by (3). Across the entire band,
$$
 \sum_p(\log p)\sum_r n_{p,r}^2\le
 M\sum_p\log p+\sum_{x\ne x'\in A}\log|x-x'|
 \ll My+M^2 L .
$$
The sum on the right uses ordered pairs. Every prime in the left sum for a fixed pair divides that same nonzero integer difference. Since $P\asymp y/\log y$, this proves (1). There is no comparison of independently chosen vertex populations and no union bound over the possible lists.

## 4. Global centres that can recur

Take the polylogarithmic parameters of §1 and fix $C_0$. There are at most $O_{\eta,k,\delta}(\log\log N)$ distinct rational numbers $u$ of height at most $N^{C_0}$ for which
$$
 \frac1P\sum_p C_p(u\bmod p)\ \ge\ 1/2+\eta . \tag{4}
$$
Use any convention in $[0,1]$ for undefined reductions. Otherwise choose $t$ such centres, using the constant from §1 with $\eta/2$. Bad reductions and coincidences among these $t$ centres occur at proportion $O_{C_0}(t^2 L/y)=o(1)$ by summing the logarithms of denominators and nonzero cross differences. On all remaining primes outside the exceptional set in (1), the mean over the list is below $1/2+\eta/2$. This contradicts (4) after averaging. The argument includes the case where the orientation at a given centre switches between arbitrary square and nonsquare dilations at different primes.

If $A$ is Sidon and $M\ge y^{1/2+\delta}$, its Sidon property is not needed in this estimate. Under the additional squarefree-sum condition the negative centres $-C$ with $C\in A$ are of special interest. At each good prime **all** vertices $C$ giving $C_p(-C)\ge1/2+\eta$ lie in $O_{\eta,k,\delta}(\log\log N)$ residue classes modulo $p$. At most $O_{\eta,k,\delta}(\log\log N)$ individual $C$ can satisfy (4) at these centres. This is unconditional. Quadratic GRH actually excludes (4) at every such negative centre by the distinct squarefree sums, as explained below.

## 5. Conditional concentration at a surviving centre

Assume only the quadratic GRH input [here, §1](sidon-private-characters.md). At a fixed rational centre $u=b/c$, $c>0$, of height $\le N^{C_0}$, let $\alpha_D$ be the fractions of all vertices in the respective nonzero rational square classes of $x-u$. Then uniformly
$$
 \frac1P\sum_p b_p(u)^2
    =\sum_D\alpha_D^2+O_{C_0}(L\log y/\sqrt y).
$$
Expand the square and test the integer $(cx-b)(cx'-b)$, discarding the primes dividing $c$. A nonsquare has small mean by the stated character estimate. A nonzero square gives one except for primes dividing it, of proportion $O_{C_0}(L/y)$. A zero product contributes zero. The mean vertex fraction at $u$ modulo $p$ is at most $1/M+O_{C_0}(L/y)$. Thus (4) forces some one class of size at least $(4\eta^2-o(1))M$ when $M\to\infty$. Such a class is in an actual rational image $u+(x_0-u)\mathbb Q^2$ with $x_0\in A$ and polynomially bounded coefficients. Under squarefree sums it satisfies [the rational-input estimate](polynomial-rational-input.md) at $d=2$. At $u=-C$ for $C\in A$ the classes have size one by squarefreeness, hence (4) cannot hold.

This leaves two separate possibilities unexcluded by these tests. A small list of positive or arbitrary centres might recur, or there might be no strong local quadratic bias at all. In particular a prime-square orientation balanced on both digits need not show a large field character. The proof does not reduce a general antipode-free support to a quadratic image.
