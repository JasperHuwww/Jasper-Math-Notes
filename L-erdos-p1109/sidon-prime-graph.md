# Unconditional cancellation on a fixed graph with moving vertex selections

2026-12-27. This uses the same integer differences across **products of distinct primes**, and orthogonality of translates of the Legendre symbol. There is no GRH input. It applies to arbitrary fixed pair weights, even those defined by the integers themselves, and permits arbitrary prime-dependent weights on the two ends of the graph. The graph mask must be common to the tested primes.

## 1. Statement

Let $A\subseteq[1,N]$, $M=|A|>0$, $L=\log(2N)$. Let $\mathcal P$ be the odd primes in $(y/2,y]$, $P=|\mathcal P|$, $y$ sufficiently large. Fix any nonzero complex matrix $G(x,z)$ on $A^2$ of modulus at most one. Set $e=\sum_{x,z}|G(x,z)|$ and $\delta=e/M^2$. For every $p$ use one of the kernels
$$
 K_p(x,z)=\chi_p(x+z),\qquad \chi_p(x-z),\qquad
                 \chi_p(x^2-z^2).
$$
The choice may even depend on $p$. For any fixed integer $r\ge1$ we have
$$
 \boxed{\quad
 \frac1e\mathbb E_p\sup_{|\alpha|,|\beta|\le1}
 \left|\sum_{x,z}G(x,z)\alpha(x)\beta(z) K_p(x,z)\right|
 \ll_r \delta^{-1/(2r)}
 \left(\frac L{\sqrt y}+\frac{\sqrt y}{M^{1/(2r)}}\right).\quad} \tag{1}
$$
The supremum allows complex functions chosen independently at every prime and after seeing the entire matrix. It includes arbitrary restrictions of each vertex by its full residue modulo $p^2$. Only the graph weights $G$ are fixed before averaging. A fixed positive proportion of the primes can replace the whole band at the cost of a constant by nonnegativity.

For a graph of density bounded below, $r=1$ gives $o(1)$ as soon as $y/L^2\to\infty$ and $M/y\to\infty$. At $y=L^k$ and $M=\lceil y^2\rceil$ this includes all $k>2$. For density $\gg1/L$, $r=1$ works when $k>3$ and $M/(Ly)\to\infty$. For every $k>2$ choose a fixed $r>1/(k-2)$ and assume $M/(Ly^r)\to\infty$. This gives $o(1)$ at density $\gg1/L$. These statements require neither the Sidon property nor private factors.

## 2. A moment estimate

Choose maximizing weights separately at each prime, absorbing a unit phase in one of the weights so that the tested sum is nonnegative real. Let
$$
 W(x,z)=\mathbb E_p\,\alpha_p(x)\beta_p(z)K_p(x,z).
$$
We will show
$$
 \frac1{M^2}\sum_{x,z}|W(x,z)|^{2r}
 \ll_r (L^2/y)^r+y^r/M. \tag{2}
$$
Given (2), move the prime average inside the tested sum. The answer divided by $e$ is bounded by the mean of $|W|$ for the probability $|G|/e$. Hölder and $|G|\le1$ give (1).

Expand the moment over ordered $2r$-tuples of primes, with the final $r$ weights conjugated. For a tuple let $n$ be the number of distinct primes, $a$ the number of them occurring an odd number of times, $j=2r-n$ and $D$ their squarefree product. For an odd multiplicity the kernel remains $K_p$, for an even one it is the indicator that the argument is nonzero modulo $p$. The two products of endpoint weights are arbitrary functions on the separate vertices of modulus at most one.

The matrix $(\chi_p(s-t))_{s,t\bmod p}$ has operator norm $\sqrt p$. Its row Gram matrix is $pI-\mathbf1\mathbf1^{\mathsf T}$ since distinct rows have inner product $-1$ (substitute $(s-t)/(s'-t)$ in the sum). A reflection handles the plus sign. For the difference of squares, pulling the rows and columns back along squaring costs at most $\sqrt2$ on each side by Cauchy–Schwarz. The even-multiplicity matrices have norm at most $p$ by their entry bound. By CRT the full matrix on residues modulo $D$ is a tensor product and has norm at most
$$
 2^{2r} y^{n-a/2},\qquad n-a/2\le r
$$
since $a+2(n-a)\le2r$.

Collect the endpoint weights in their respective residue classes modulo $D$. Both vectors have squared norm at most $\sum_b n_{D,b}^2$, where $n_{D,b}$ counts the vertices in that class. Thus the normalized absolute contribution of the tuple is
$$
 \ll_r y^{n-a/2}\rho_D,\qquad
 \rho_D=M^{-2}\sum_{b\bmod D}n_{D,b}^2 . \tag{3}
$$

## 3. Averaging the same difference

Fix the equality pattern of the tuple, which has probability at most $P^{-j}$. Its $n$ remaining different primes are uniformly drawn without replacement. A fixed difference $x-z\ne0$ has at most $L/\log(y/2)$ prime divisors in the band, hence
$$
 \mathbb E[\rho_D\mid\text{pattern}]\le
        M^{-1}+(C L/y)^n
$$
by $P\gg y/\log y$ and the falling factorial probability. This uses the actual integer difference, before the two weights are chosen. No equidistribution of the vertices is assumed.

In (3) the diagonal term thus costs $O_r(y^r/M)$ in total. For one pattern the other term costs
$$
 \ll_r P^{-j}L^n y^{-a/2}
 \ll_r L^n(\log y)^j y^{-j-a/2}.
$$
Here $j+a/2\ge r$. If $y\le N$ the logarithms are bounded by $L$, giving $O_r((L^2/y)^r)$. If $y>N$ then $y^r/M\ge1$ and (2) holds trivially. There are boundedly many patterns for fixed $r$. This proves (2), including tuples with repeated primes.

## 4. Applications to the earlier private graph and to the sparse sample

For the graph from [the private-prime argument](sidon-private-primes.md) we may apply (1) on its $t\asymp\sqrt{|A|}/L$ selected vertices, replacing $M$ by $t$. In particular the normalized conclusion of [the character graph test](sidon-private-characters.md) holds **unconditionally** for $k>3$ and $|A|/L^{2k+4}\to\infty$. For $k>2$ the condition $|A|/L^{2kr+4}\to\infty$ suffices for any fixed $r>1/(k-2)$. The earlier conditional estimate has different size requirements.

Endpoint multipliers such as $\chi_p(x)^i\chi_p(z)^j$ are absorbed directly. An extra odd power of $\chi_p(x-z)$ in a sum test changes the kernel to $\chi_p(x^2-z^2)$. A positive even power deletes the pairs $x\equiv z\bmod p$, whose total normalized prime average is at most $\delta^{-1}(1/M+O(L/y))$ by the same divisibility budget. Thus the previous twists are also available in the indicated ranges.

On a full sample $M=\lceil y^2\rceil$, any fixed graph of positive density has negligible mean discrepancy even after either vertex is restricted separately by an arbitrary set of prime-square residues, and even for the product of the sum and difference signs. For example, on any two separately selected vertex populations, after normalization by $M^2$ the four simultaneous nonzero sign patterns of $(x+z,x-z)$ each have prime-averaged absolute discrepancy $o(1)$ from one fourth of the selected pair fraction. Indeed the three nonconstant Walsh terms are the three kernels of §1, and zeros cost $O(1/M+L/y)$ on average since $0<x+z\le 2N$. This holds on almost all primes for all the selections at once, by Markov.

These are absolute errors at the scale of the full graph. The diagonal restrictions $x+z\equiv0\bmod p$ and $x+z\equiv0\bmod p^2$ are joint tests, and the sum character itself vanishes there. No lower bound for either event is implied. The [moving-centre result](sidon-moving-centres.md) is a different uniform conclusion that can control lists of only logarithmically many exceptional residue classes, for which a whole-graph error alone is insufficient.
