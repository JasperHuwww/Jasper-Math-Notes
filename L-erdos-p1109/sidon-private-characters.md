# Quadratic character tests on private sums at small primes

2026-12-27. Conditional extension of [the private-prime lemma](sidon-private-primes.md). The graph, private primes and anchors are unconditional. All prime-distribution conclusions in this file assume GRH for the Riemann zeta function and quadratic Dirichlet $L$-functions. The full hypotheses are mathematical ones, with no assumption that a particular Lean environment supplies the estimates. There is no implication from opposite character words to opposite residues modulo $p^2$.

## 1. Input and notation

Let $A\subseteq[1,N]$ have squarefree pair sums including doubles. Put $L=\log(2N)$, $y=L^k$ for fixed $k>2$ and $\mathcal P=(y/2,y]\cap\mathbb P$. Write $\chi_p$ for the Legendre symbol, zero on multiples of $p$. For each fixed $C$ and each nonzero nonsquare integer $D$ with $|D|\le(2N)^C$ we have, under the stated hypothesis,
$$
 \left|\mathbb E_{p\in\mathcal P}\chi_p(D)\right|\ll_C
 \epsilon,\qquad
 \epsilon={L\log y\over\sqrt y}=o(1).
 \tag{1}
$$
This follows from [Grenié and Molteni, Explicit versions of the prime ideal theorem for Dedekind zeta functions under GRH, Theorem 1.1](https://arxiv.org/pdf/1312.4463#page=2) with $T=\max(5,\sqrt x)$, applied to $\mathbb Q(\sqrt D)$ and $\mathbb Q$. The former has degree two and absolute discriminant at most $4|D|$, and its Dedekind zeta function factors into the two indicated types. Subtract the prime ideal sums. Away from the ramified primes, the coefficient of $\log p$ at $p$ in the difference is the quadratic character of the field. Higher prime powers contribute $O(\sqrt x\log^2 x)$, and deleting primes dividing $2D$ costs $O_C(L)$ in logarithmic weight. This gives $O_C(\sqrt x L\log x)$ at $x\asymp y$, which yields (1) by partial summation and the dyadic prime count. All products used below have fixed degree. No claim about uniformity for arbitrary numbers of factors is needed.

## 2. Mixed local patterns on fixed actual anchors

Take the $b$ anchors $C_1,\ldots,C_b$ and $v=|V|$ rows from [§4 of the private-prime lemma](sidon-private-primes.md), with fixed $b\ge1$ and $M=|A|\gg_b L^{2b+2}$, $M/L^{2b+2}\to\infty$ so $v\to\infty$. They are chosen **before** the prime. Define
$$
 u_p(x)=\chi_p(x),\quad z_{p,j}(x)=\chi_p(x-C_j),\quad
 w_{p,j}(x)=\chi_p(-x-C_j).
$$
A regular word has no zero coordinate. At all but $o(|\mathcal P|)$ primes the empirical regular-word subprobability $\mu_p$ on $V$ satisfies
$$
 \mu_p(u,z,w)=2^{-b}\pi_p(u,z)+o(1),\qquad
 \sum_z\pi_p(u,z)=1/2+o(1)\quad(u=\pm1), \tag{2}
$$
where $\pi_p$ is its $(u,z)$ marginal. Errors are uniform in the finitely many words. In particular the $w$ coordinates are asymptotically uniform even conditionally on the other displayed bits in the joint mass sense of (2). No uniform distribution of $z$ is asserted.

Indeed fix a Walsh monomial involving at least one $w$ bit and any of the other bits. Its mean on $V$ has prime mean square $\ll_b 1/v+\epsilon$. To see this, expand over two rows. For distinct $x,x'$ the argument of the resulting character is not a square by a private prime on a selected sum $x+C_j$. That prime divides none of the other factors and occurs to exponent one. Now apply (1). The same estimate for $u$ alone follows from the squarefree, distinct individual vertices, since each $2x$ is squarefree. The proportion of irregular rows has prime average $O_b(L/y)$ by counting prime divisors of each nonzero factor. Markov's inequality and Walsh inversion on the regular part prove (2).

The effect of replacing the row residue by its negative is
$$
 \sigma_p(u,z,w)=(\chi_p(-1)u,w,z).
$$
Thus the fraction of ordered pairs of rows having opposite regular patterns is
$$
 \sum_{u,z,w}\mu_p(u,z,w)\mu_p(\sigma_p(u,z,w))
 =2^{-2b-1}+o(1) . \tag{3}
$$
To compute this, sum $\pi_p(u,z)\pi_p(\chi_p(-1)u,w)$ first over $z,w$. Removing the diagonal costs at most $1/v$. For $p\equiv3\bmod4$ all matches are nonfixed. For $p\equiv1\bmod4$ this count can include fixed words. The conclusion persists on any fixed positive proportion of the primes, in the sense that at most $o(|\mathcal P|)$ primes fail. It does not assert a similar error in a shrinking prime subcollection.

This improves the size range of [the earlier pattern investigation](joint-character-patterns.md) for anchors selected from the population and under the displayed hypothesis. It provides no such estimate at arbitrary externally prescribed anchors.

## 3. Arbitrary vertex subsets and a private sum graph

Take the private graph on $t$ vertices given by the unconditional lemma. Let $e$ denote its number of **ordered** edges, so $e\gg t^2/L$. Orient matrix coordinates by a fixed vertex order and let $H_p$ be zero outside the graph, with entries $\chi_p(x+y)$ on its edges. For any fixed nonnegative exponents $i,j,l$ one may additionally multiply the entries by
$\chi_p(x)^i\chi_p(y)^j\chi_p(x-y)^l$
(exponent zero means the factor one). For every such matrix,
$$
 \mathbb E_p\|H_p\|_{\rm op}^4\le
 \mathbb E_p\operatorname{tr}((H_pH_p^{\mathsf T})^2)
 \ll t e+\epsilon e^2 . \tag{4}
$$
Expand the trace as four edges of a rectangle with row vertices $x,x'$ and column vertices $z,z'$. Equal rows or equal columns cost at most $2te$ by counting degrees. A loop kills a term. In every remaining rectangle the four vertices are distinct, and the private prime of the first edge certifies that the character argument is nonsquare, even in the presence of the extra factors. There are at most $e^2$ such ordered rectangles by specifying the two opposite edges. This proves (4).

For arbitrary prime-dependent real weights $\alpha_p,\beta_p$ on the vertices of absolute value at most one,
$$
 {1\over e}\mathbb E_p
 \sup_{\alpha_p,\beta_p}\left|\sum_{x,z}\alpha_p(x)H_p(x,z)\beta_p(z)\right|
 \ll \left({L^3\over t}+\epsilon L^2\right)^{1/4}. \tag{5}
$$
Use the Euclidean norms at most $\sqrt t$ and (4). In particular when $k>6$ and $M/L^8\to\infty$, this is $o(1)$. Thus even after arbitrary separate selections of the two vertices at each prime, including selections using their full prime-square residues, the signed sum-character imbalance on the private graph is $o(e)$ for almost every prime. Conditioning on either value of $\chi_p(x-z)$ is also allowed by combining the estimates with powers one and two of that symbol.

This controls an absolute error relative to the whole graph. A set of edges selected by the **joint** condition $p\mid x+z$ is not a Cartesian product in general. It is also precisely where the character in (5) vanishes. The estimate cannot directly count lifts satisfying $p^2\mid x+z$.


## 4. Row normalization improves the graph estimate

The separate p1109 audit session supplied this refinement. For the matrices in §3 let $d_x$ be the degree on the underlying private graph at row $x$, independent of the prime. Omit isolated rows. Weighted Cauchy–Schwarz gives
$$
 \sup_{\alpha,\beta}|\alpha^{\mathsf T}H_p\beta|^2
 \le e\left(t+\sum_{z\ne z'}
      \left|\sum_x H_p(x,z)H_p(x,z')/d_x\right|\right).
$$
Indeed, the sum of the $d_x$ is $e$, and the terms with $z=z'$ in the expanded weighted second moment cost at most one per row. Write $C_{zz'}$ for the common neighbours of the two vertices. The same nonsquare rectangle argument bounds the prime mean of each absolute value by
$$
 \left(\sum_{x\in C_{zz'}}d_x^{-2}\right)^{1/2}
   +O(\sqrt\epsilon)\sum_{x\in C_{zz'}}d_x^{-1}.
$$
The sum of the first terms over $z\ne z'$ is at most $t\sqrt{t}$ by Cauchy–Schwarz and $\sum_x d_x(d_x-1)/d_x^2\le t$. The second terms cost $O(\sqrt\epsilon)e$. Dividing by $e^2$ and taking square roots improves (5) to
$$
 {1\over e}\mathbb E_p\sup_{\alpha,\beta}|\alpha^{\mathsf T}H_p\beta|
 \ll (L^2/t+\epsilon)^{1/4}.
$$
This suffices for every fixed $k>2$ and $M/L^6\to\infty$.

## 5. More rows when full privacy is dispensable

The separate audit session also proposed the following direct certificate for (2)–(3). For fixed $b\ge2$ they hold with $v\gg_b M/L^{b+1}$ assuming $M/L^{b+3}\to\infty$. For $b=1$ it suffices to have $M/L^3\to\infty$.

Work in the dyadic block of $m\gg M/L$ vertices used in the private-prime proof. In (3) of that note discard $D_p>K m L$ as before, and discard primes with $n_0>K L$ at cost $O(m^2/K)$ since $\sum_p n_0\log p\le mL$ and the surplus per prime is at most $m/2$. In the remaining local expression (2) discard each opposite pair of classes with combined size $h>K L$. Its positive contribution is at most $h/2$, while the two classes contribute at least $h^2/4-h/2$ to $D_p$. Thus this costs another $O(m^2/K)$ over all primes, by $\sum_p D_p\log p\le\binom m2 L$. For large fixed $K$ we still obtain $\gg m^2/L$ directed edges $(x,C)$ with witnesses $p$ having
$$
 D_p\le K m L,\quad n_0\le K L,\quad
 x\equiv-C\ne0\bmod p,\quad n_x+n_{-x}\le K L
$$
where subscripts are taken modulo $p$ at this prime.

Keep rows of degree $d_x\ge c m/L$, with $c$ small enough to preserve a positive fraction of the edges. At each row choose an ordered list of $b$ distinct neighbours uniformly. Given one choice and its witness $p$, the fraction of neighbours in $0,\pm x$ modulo $p$ is $O_K(L/d_x)=o(1)$. Also the number of vertices $y$ with $n_y+n_{-y}>C_b L^2$ is $O_K(m/(C_b L))$ from $\sum_z n_z^2\ll_K mL$. By choosing $C_b$ sufficiently large and taking a union bound over the ordered pairs of slots, a positive fraction of lists per row have every other slot avoiding $0,\pm x$ and in opposite classes of combined size at most $C_b L^2$ at this witness. There are $\gg_b m^{b+1}/L^b$ good row-list choices by the degree lower bound and total degree. One list therefore serves $v\gg_b m/L^b$ rows.

For each such row and each marked positive factor $x+C_j$ the witness divides none of the other local factors $x,x-C_i,x+C_i$ on that row. On all other rows combined it can affect only $O_b(L^2)$ rows via any of the factors, or $O(L)$ if $b=1$. The excluded fraction in the second-moment proof of (2) is therefore $O_b(L^2/v)$ or $O(L/v)$ respectively, which tends to zero under the claims. Nothing here gives privacy against sums between two non-anchor rows. That stronger property is still used in the graph statements of §§3–4.

