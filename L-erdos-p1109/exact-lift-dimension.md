# Simultaneous exact lifts and a dimension interval below half the logarithmic scale

> **Update, rows 340–344.** [The sequential prime argument](sequential-prime-lifts.md) improves the coefficient of $1/\ell$ by an unspecified positive absolute amount. This excludes the earlier first-correction saturation hypothesis. See [the new handoff](HANDOFF-sequential-codex.md) for the scope of the conditional results and the checks.

> **Later status.** [The later rank argument, §6](lift-tensor-ranks.md) pins both dimensions to $(4/11+o(1))L/\ell$ under the same hypothesis and reduces the model modulus to $N^{8/11+o(1)}$.

Local proof, 2026-12-27. This combines the inverse theorem at the first correction coefficient, a CRT observation from the independent audit session, and the finite entropy bound in [Freiman information](freiman-information.md). The conclusion permits many primes at once. All of their lifts are exact additive coordinates on one large subset of the original set.

## 1. Statement

Let $L=\log(2N)$, $\ell=\log L$, $c_*=\log(3\sqrt3/4)$, $m_*=8/11$. Assume a sequence $A\subseteq[1,N]$ of size $M$ with all sums squarefree including doubles and
$$
 \log M\ge\left(m_*-\frac{4c_*}{121\ell}-o(1/\ell)\right)\log N. \tag{1}
$$
This is the same hypothetical regime as [the common-law inverse](sharp-slicing-inverse.md). In particular $M=N^{8/11+o(1)}$. Fix $C>1$, as large a constant as desired. For some subset $B\subseteq A$ and some set $\mathcal P$ of all but $o(1)$ of the primes in $(CL,2CL]$ we have

* $|B|=M^{1-o(1)}$, with an optimizing probability $\mu$ on $B$ giving $o(1)$ mass to any $M^{1-\epsilon}$ points, uniformly for each fixed $\epsilon>0$.
* For every $p\in\mathcal P$ there is a unit $a_p\bmod p^2$ and an integer $b_p$ such that
$$
 Y_p(x)=[a_p x-b_p]_{p^2},\qquad \max_{p\in\mathcal P,x\in B}|Y_p(x)|/p^2=o(1).
 \tag{2}
$$
Here square brackets denote centred residues. In particular every additive quadruple in $B$ obeys the **ordinary integer equality** for all the $Y_p$ simultaneously. This is stronger than convergence in probability for every fixed list of primes.
* Write $d$ for the dimension modulo constants of the real span of these functions and $d_{\rm all}$ for the whole space of Freiman homomorphisms of order two on $B$ modulo constants. Then
$$
 \boxed{ \left(\frac4{11}-o(1)\right)\frac L\ell
   \le d\le d_{\rm all}\le (D_*+o(1))\frac L\ell,\qquad
 D_*=\frac{18c_*}{11}\exp\left(\frac{c_*}{3\log3}\right)
   =0.46348094\ldots . }\tag{3}
$$
* Under $\mu$, every nonconstant integer linear combination of the lifts has standard deviation at least $L^{2-o(1)}$, irrespective of the coefficient sizes. This includes combinations also using $x$ itself. For every set $J$ of primes in $\mathcal P$ giving a basis of the lift space, reduction of $B$ modulo $\prod_{p\in J}p^2$ is injective, with modulus $\le N^{2D_*+o(1)}$.

Thus one obtains an actual integer configuration with more lifted primes than its dimension and with many simultaneous linear dependencies. This is a necessary condition under (1), not an impossibility result. The full rank costs in (3) refer to independent additive functions, not independent random variables.

## 2. A CRT consequence of uniform spread

The independent auditor suggested applying the progression estimate to first-residue lists in bands with fixed $Y/L$. Let $\lambda$ be any probability on $A$ giving $o(1)$ mass to sets of size $M^{1-\epsilon}$ for each fixed $\epsilon>0$. At each prime of $(CL,2CL]$ let $S_p$ be an arbitrary list of $L^{o(1)}$ residues modulo $p$, uniformly over the band. Then
$$
 \mathbb E_p\lambda(x\bmod p\in S_p)=o(1). \tag{4}
$$
Otherwise a fixed positive mass of vertices agrees with the lists at a fixed positive proportion of the primes. Choose $t=\lfloor cL/\ell\rfloor$ of these agreements with a sufficiently small fixed $0<c<1$. The number of choices of the primes and residues is $\exp(O_C(L/\ell)+o(L))=\exp(o(L))$. For each choice CRT places the vertex in one progression of step $D=N^{c+o(1)}$. On reindexing this progression inside $[1,N]$, the interval of indices has length $H=N^{1-c+o(1)}$. All primes in [the three-prime band for $H$](upper-eight-eleven.md) are coprime to $D$, so the occupied classes modulo their squares remain at most half under the invertible affine changes of index. Thus each choice costs $\le N^{(1-c)8/11+o(1)}$ vertices. Their union contradicts spread. This proves (4). In particular the maximum mass on a first residue tends to zero for all but a vanishing fraction of primes.

The same counting proof permits lists of $p^\gamma$ first residues for any fixed $\gamma<8/11$, or $p^{2\gamma}$ complete residues modulo $p^2$ for $\gamma<8/11$, choosing $c<1/2$ in the second case. The list cost becomes $N^{c\gamma+o(1)}$ or $N^{2c\gamma+o(1)}$ and the progression exponent loses $8c/11$ or $16c/11$. In particular (4) includes fixed small multiples of $L$, regardless of whether a simple average of the difference budget gives a vanishing cap. Likewise every interval of $N^{1-\epsilon}$ consecutive integers has $o(1)$ mass by the same upper bound. This forces the normalized integer scale of [Gaussian endpoints, §5](gaussian-endpoints.md) to be $N^{1-o(1)}$ whenever that law has the stated spread.

## 3. From near-unit phases to simultaneous exact equality

Start with the optimizer $f_0$ and its laws $\mu_0,\Pi_0$ in [the common-law proof, §§2–3](sharp-slicing-inverse.md). In particular
$$
 \beta_0=(c_*/2+\xi_0)/\ell,\quad r_0=4/(3-\beta_0),\quad
 \mu_0=f_0^{r_0},\quad
 \mathcal C_0\ge M^{(1-o(1))\xi_0/\ell}
$$
for some slowly vanishing $\xi_0>0$. The spread there and (4) give the vanishing first-residue cap at all but $o(1)$ of the primes in our band. The [primitive peak conclusion](sharp-slicing-inverse.md) therefore holds for these primes, since $\log p/\ell\to1$. By taking vanishing errors sufficiently slowly and omitting $o(1)$ of the band we have a set $\mathcal P_0$ with one choice of $a_p,b_p$ per prime as in (2) and
$$
 \max_{p\in\mathcal P_0}\mu_0(|Y_p|>\epsilon_N p^2)=o(1)
 \quad\text{for some }\epsilon_N\to0 .
$$
No independence of these events is used.

For $\mu_0$-mass $1-o(1)$ the number of failed tests is $o(|\mathcal P_0|)$ with a uniform vanishing relative threshold, by Markov. Simultaneously we may require $\mu_0(x)\le M^{-1+o(1)}$ by the spread property, since for fixed $\epsilon>0$ there are at most $M^{1-\epsilon}$ atoms above $M^{-1+\epsilon}$. Let $S$ be this retained set. The mass of quadruples with any slot outside $S$ is $o(1)$ under $\Pi_0$, so
$$
 \mathcal E_{\mathbb Z}(f_0 1_S)\ge(1-o(1))\mathcal C_0.
$$
Partition $S$ by the list of failed primes. There are $K=\exp(o(L/\ell))$ cells by the binomial bound, since $|\mathcal P_0|\asymp_C L/\ell$. For one cell $S_1$ we have
$$
 \mathcal E_{\mathbb Z}(f_0 1_{S_1})
       \ge K^{-4}(1-o(1))\mathcal C_0 . \tag{5}
$$
Indeed the fourth root of the energy is the $L^4$ norm of the Fourier sum and obeys the triangle inequality. Every surviving prime outside this cell's list satisfies (2) on all of $S_1$. Call that family $\mathcal P$. The equation is exact on each coordinate since $4\epsilon_N<1$.

## 4. Reoptimizing without losing the large size

Take $\xi_1\to0$ sufficiently slowly that $\xi_0=o(\xi_1)$, $\log K=o(\xi_1 L/\ell)$ and $\ell^2=o(\xi_1 L)$, and let $\beta_1=(c_*/2+\xi_1)/\ell$, $r_1=4/(3-\beta_1)$. Write $v=f_0 1_{S_1}$. On $S_1$ we have $v\le M^{-(1-o(1))/r_0}$, so
$$
 \|v\|_{r_1}^4\le
 M^{-4(1-o(1))(1/r_0-1/r_1)}
 =M^{-(1-o(1))(\beta_1-\beta_0)}.
$$
Use $v/\|v\|_{r_1}$ in (5), then maximize anew over $S_1$. This gives
$$
 \log\mathcal C_1\ge(1-o(1))(\xi_1/\ell)\log M. \tag{6}
$$
Let $B$ be the positive support of this maximizer $f_1$, $\mu=f_1^{r_1}$, and $\Pi$ its quadruple law. The spread estimate in [the common-law proof, §2](sharp-slicing-inverse.md) applies unchanged. More explicitly the norm maximum on any $m$-point subset has fourth power at most $(1+\log m)^4 m^{\beta_1-\beta_{\rm low}}$, where $\beta_{\rm low}=c_* /(2\ell)-O(\log\ell/\ell^2)$ is the uniform hereditary energy exponent in [sharp slicing](sharp-slicing.md). Choose also $\log\ell/\ell=o(\xi_1)$. Comparing to (6) on $m\le M^{1-\epsilon}$ and restricting one slot gives $\mu$-mass $o(1)$. Hence $|B|=M^{1-o(1)}$. The bound on integer linear combinations in §1 follows from [Freiman information, (3)](freiman-information.md) since $\exp(c_*/\beta_1)=L^{2-o(1)}$.

## 5. Dimension and injection

The product of all $p^2$ for $p\in\mathcal P$ is $N^{2C+o(1)}$ by the prime number theorem. The vector of lifts therefore distinguishes the elements of $B$. Any basis selected among the lifts still distinguishes them, since the remaining coordinates are affine combinations of the basis. Each basis coordinate takes at most $(2CL)^2$ possible values. Thus
$$
 d\ge \frac{\log |B|}{2\log(2CL)}\ge (4/11-o(1))L/\ell .
$$
Equality of residues modulo the product on the basis would give equality of all the basis values, proving the claimed injection. In fact this is a Freiman isomorphism into the cyclic group of that modulus. Any sum equality in the image lifts to exact equality on each basis coordinate by (2). Affine dependence transfers it to every selected prime, so the two actual sums are congruent modulo a product exceeding $2N$ and hence equal.

For the other direction the entropy budget is
$$
 D=\beta_1 H(\mu)-\log\mathcal C_1
 \le (4c_*/11+o(1))L/\ell.
$$
For any fixed $a>0$, if $d_{\rm all}\ge\lceil aL/\ell\rceil$ take that many independent coordinates. Then $\beta_1\log\lceil aL/\ell\rceil=c_*/2+o(1)$. By [Freiman information, (2)](freiman-information.md),
$$
 D\ge (2e^{-c_*/(3\log3)}/9-o(1))\,aL/\ell.
$$
This is impossible for $a>D_*$. This proves (3). Since $2D_*<1$, the dimension estimate gives a cyclic Freiman model of size $\le N^{0.926962+o(1)}$ using actual prime squares. The image is not known to have squarefree sums when its elements are represented by ordinary integers. Occupancy outside the basis primes cannot be transported by a general Freiman isomorphism.

For a finite illustration take $B=\{1,37,73,109\}$, which has squarefree sums including doubles. At $p=5,7$ use the lifts $[36^{-1}(x-1)]_{p^2}$ with the inverse taken modulo $p^2$. Both give the same four values $0,1,2,3$ in order and the full modulus exceeds twice the largest element. The basis prime $5$ suffices for the Freiman isomorphism. The representatives modulo $25$ are $1,12,23,9$, occupying three classes modulo $4$, and $12+12$ is not squarefree. This illustrates the limitation of the transfer argument without any claim about near-extremal examples.
