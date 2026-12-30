# Fixed-size tuples and local signed relation types

Local draft, 2026-12-27. Unreviewed. This strengthens [both digits of a label](aggregate-lifts.md), using its list assumptions, blocks, notation, common balanced prior and error estimates. Everything here concerns list-local populations. A test preserving the labels of the same vertices across different primes can be stronger than the test below.

## 1. Statement

Fix any number $b\ge2$ of sampled vertices, independent of $N$. Given a population, draw a uniform ordered tuple of $b$ distinct vertices. For each $p\in P$ record all the relations on its positions
$$
 i_a\equiv \pm i_c\bmod p,\qquad i_a\equiv\pm i_c\bmod p^2
 \qquad(1\le a<c\le b),
$$
keeping both signs separate. Call the isomorphism class under permutations of the $b$ positions the **type** at $p$. Permutations are allowed independently at each prime in defining the measurement. The tuple itself stays fixed over all primes.

Write $\mathcal T$ for the finite set of types on unit labels, the same for all sufficiently large $p$. Indeed the structure consists of nonzero coarse antipodal pairs, each containing $p$ fine antipodal pairs with the two coarse sides distinguished relative to each other. A choice of sides, a permutation of coarse pairs and a permutation of fine pairs inside each coarse pair describe all relabellings preserving the relations. A type uses at most $b$ coarse pairs and $b$ fine pairs per coarse pair. Denote by $0$ the generic type in which all $b$ coarse pairs are different.

Let $H_{B,t}$ count the primes of block $B$ with type $t$ in the sampled tuple. Keep
$$
 k\ge3,\quad 0<\epsilon<1,\quad
 1\le d\le {\epsilon\log N\over1000 k^2\log\log N},\quad
 r+d\le |B|\le2(r+d)
$$
with consecutive blocks in the band $P$ of [the preceding paper](aggregate-lifts.md), and $r$ the maximum number of tested band primes in a list.

**Theorem T.** There are populations of common exact size $M\ge N^{1-o(1)}y^{-2d}$ satisfying the orientation and singleton conditions of D2, for which conditional on $u_S$ all mixed moments of the array $(H_{B,t})_{B,t}$ through total degree $d$ are constants independent of $S,u_S$. The population and its law may depend on $b,d$. In particular for $d=o(\log N/\log\log N)$ the size is $N^{1-o(1)}$.

For $b=2$ these types give the five categories of D2. For higher $b$ the order-one statistics already include block sums of counts of any prescribed local relations among at most $b$ vertices. For a single prime the expectation of a labelled event is its symmetrization, since the tuple is exchangeable conditional on the population. This covers products of empirical pair frequencies at one prime by splitting according to the equality pattern of the sampled positions and then using the uniform distinct tuple. To see the scope, let
$$
 e_p(A)=\Pr_{i\ne j\in A}(p^2\mid i-j),\qquad
 o_p(A)=\Pr_{i\ne j\in A}(p^2\mid i+j).
$$
For $b\ge4$ the result shares conditional expectations of $\sum_{p\in B}o_p^2$, $\sum_{p\in B}o_pe_p$, and $\sum_{p\in B}e_p^2$ along with the analogous mixed coarse and fine versions. It does not automatically share the conditional expectation of $(\sum_{p\in B}o_p)^2$, whose off-diagonal terms use specified positions at two primes.

## 2. A finite invertible matrix from resampling

For each type $t$ take any representative ordered tuple. Draw $b$ times independently, uniformly with replacement from its $b$ positions. Let $K_{t,t'}$ be the probability of type $t'$ after resampling. The matrix is independent of the representative and of the prime for sufficiently large primes.

**Lemma.** $K$ is invertible. Its restriction $K_*$ to the nonzero rows and columns is also invertible.

Here is a direct proof. First use the space of *labelled* relation patterns on positions $1,\ldots,b$, before passing to isomorphism classes. For an arbitrary function on these patterns, sampling with replacement corresponds to averaging its value after pullback by every map from $[b]$ to $[b]$. Alternatively, on an alphabet of all unit labels modulo one sufficiently large $p^2$ let $\mu$ be a distribution on the alphabet. For coefficients $a_t$, the expectation of $a_{\text{type}}$ under independent $\mu$-draws is a homogeneous polynomial of degree $b$ in the label probabilities. If $Ka=0$, it vanishes on every empirical distribution of denominator $b$, by taking each possible tuple as the starting configuration.

On the probability simplex, polynomials of degree at most $b$ are determined by those grid values. For $n=(n_j)$ of sum $b$ the product $\prod_j\binom{b\mu_j}{n_j}$ is 1 at the grid point $n/b$ and 0 at all others. The number of points equals the dimension of polynomials of degree at most $b$ after eliminating the last variable, by counting monomials. Thus the original homogeneous polynomial vanishes on the simplex and hence on the positive orthant by scaling. Every monomial of degree $b$ is contributed by exactly one type, since two ordered tuples with the same multiplicities are permutations. Each type occurs. Therefore $a=0$. Finally a nongeneric tuple cannot give a generic sample, and $K_{00}=b!/b^b$. Expanding down column 0 proves the assertion for $K_*$. $\square$

## 3. Realizing a resampling row on the integers

Use the prior from [D2 §2](aggregate-lifts.md), and fix $S,u_S$. For an unlisted $p\in P$ we may leave it unrestricted, or assign a nongeneric type $t$ to it. At most $d$ primes are assigned. If $t$ has labels $v$ with multiplicities $n_v$ modulo $p^2$, lift each $v$ to exactly $n_v\lfloor p/b\rfloor$ distinct residues modulo $p^3$. This is possible since $n_v\le b$. The number of allowed residues is $b\lfloor p/b\rfloor\asymp p$. For independent uniform sampling from these allowed residues, the projected probabilities are exactly $n_v/b$ and the induced tuple law is row $t$ of $K$.

Allow all translates by multiplication by units modulo $p^3$ of this prototype set, counted with their multiplicities. Such multiplication preserves all four relations. Over the assigned primes choose the translations jointly with probabilities proportional to the sizes of their corresponding intersections with the agreeing vertex set. From such an intersection pick a uniform $M$-subset. These sets need not partition the vertex set. Every agreeing vertex is covered by the same number of translation choices, since units act transitively on unit residues. Consequently its marginal probability is exactly $M$ divided by the number of agreeing vertices.

The period calculation in D2 §2 extends to these restrictions. There are at most $d$ assigned positions of modulus $p^3$ and at most $d$ other observed positions of modulus $p^2$. The period multiplier is at most $y^{5d}=N^{5\alpha}$ with $\alpha=d\log y/\log N\le\epsilon/(1000 k)$. In the proof of D2 §2 replace $4\alpha$ by $5\alpha$ in both the CRT error and the point-cell density lower bound. The relative error is still $O(N^{-\epsilon/(12k)})$. On summing the point cells of any translated assignment, each assigned prime costs a density factor
$$
 {b\lfloor p/b\rfloor\over p^2(p-1)}\gg p^{-2}
$$
conditional on being a unit. Thus a common $M$ as in the theorem fits every intersection. In conditional expected products of local bounded functions on at most $d$ observed primes the true and ideal means differ by $O_b(1)^d O(N^{-\epsilon/(12k)}+b^2/M)$, using independent sampling followed by deletion of repeated integers. The estimate is uniform over translations. It also holds at observed listed primes by the further specification argument of D2.

## 4. Centring and recovering the type probabilities

Write $e(t)$ for the row of nonzero type indicators (the zero vector at the generic type). For each block let $a_B$ be its **reference vector**, namely the nonzero type probabilities for independent uniform unit draws at the largest prime of $B$. Each entry is $O_b(1/\min B)$ by a union bound on collisions of coarse pairs. Set
$$
 Z(t)=(e(t)-a_B)K_*^{-1}.
$$
These are bounded functions depending only on the block and the type. The ideal mean under a restriction of type $t\ne0$ is the $t$th unit row minus $a_B K_*^{-1}$.

We need the bound $O_b(\Delta_B)$ on the entries of the mean of $Z$ for both listed and unrestricted primes, where
$$
 \Delta_B=\max_{p\in B}1/(p-1)-\min_{p\in B}1/(p-1)+1/(\min B)^2 .
$$
For independent uniform units the probability of a repeated fine pair is $O_b(1/p^2)$. After discarding this event the type is determined by the signed coarse pattern. The probabilities of coarse patterns before discarding are polynomials in $1/(p-1)$ of bounded degree with coefficients depending only on $b$. Indeed for $j$ distinct coarse pairs the numerator has a factor $((p-1)/2)_{\underline j}$ times a constant depending on the pattern, and the denominator is $(p-1)^b$. This gives the required variation across the block.

For a listed prime the probability of a repeated fine pair is still $O_b(1/p^2)$. The unordered coarse pairs remain exactly uniform. Given these pairs, each side has conditional probability $1/2+O(1/p)$ under the balanced orientation. The side bias matters only when a coarse pair repeats, of probability $O_b(1/p)$. Coupling the side choices on that event gives an additional error $O_b(1/p^2)$. This proves the claimed bound on type probabilities and hence on the mean of $Z$.

## 5. Applying the finite mixture

The target in these transformed coordinates is
$$
 \mathbb E\prod_B\prod_{p\in B}(1+x_B\cdot Z(t_p))
   =\prod_B(1+\tau_B\textstyle\sum_j x_{B,j})^{|B|}
      \pmod{\text{terms of degree }>d},
 \qquad \tau_B=C_b d\,\Delta_B ,
$$
for a sufficiently large fixed constant $C_b$. The following details check that the estimates in [D2 §§4–5](aggregate-lifts.md) are uniform for this larger but fixed alphabet.

* Divide out all listed factors. Set $h=|\mathcal T|-1$. If the listed means have absolute value $\le A_b\Delta_B$, the sum of absolute coefficients of inverse degree $q$ within a block is at most $(h s_B A_b\Delta_B)^q$, where $s_B$ is the number of listed primes of that block. For a profile of degree $j_B$ in the block the relative cost is at most $(h A_b j_B/(C_b d))^q$ since $s_B\le |B|-j_B+1$. Choose $C_b>1000h(A_b+1)$. Dividing coefficients by the number of their unlisted realizations yields moments within 1% of $g_T=\prod_B \tau_B^{j_B}\binom{|B|}{j_B}/\binom{|B|-s_B}{j_B}$ on support $T$.
* At an unlisted prime, the $h$ rows of restricted means differ from the identity by $O_b(l^2/y)$ in column and row sum norms. The unrestricted mean has entries bounded by $A_b\Delta_B$. Subtract that mean from the rows and invert. In transformed products the resulting linear correction per factor has absolute coefficient sum $O_b(l^2/y)$ and the constant costs at most $2A_b\Delta_B$. Relative to $g_T$, deleting a factor costs at most $1/\tau_B$. Thus the relative correction including all nonidentity terms is at most $1.01[(1+O_b(l^2/y)+2A_b/(C_b d))^d-1]<0.01$ for large $N$. Increase $C_b$ if necessary. The probabilities of extending any specified partial assignment are between $0.9g_T$ and $1.1g_T$.
* The one-position extension sum relative to the parent is $O_b((1+r)d\sum_B |B|\Delta_B)=o(1)$ as in D2. The inversion on partial assignments applies with $h$ types. The ideal convex hull contains all independent perturbations of the nonconstant target coefficients of size $N^{-\epsilon/(20k)}$, since $h$ is fixed, the inverse listed product has coefficient absolute sum $1+o(1)$, and $g_T\ge N^{-2\alpha}$. After the change of basis the perturbations cost only $O_b(1)^d$ in norm.
* The corresponding actual coefficient errors are $\le N^{-\epsilon/(12k)+\alpha+o(1)}$ by §3 since each sums at most $(h|P|)^d$ products. The same convex separation as D2 gives the target exactly. The change back to type indicators is affine and blockwise constant, so multiplication of the local generating functions gives all the claimed mixed factorial moments and hence ordinary moments. Conditioning on a uniformly marked population member as in D2 preserves all singleton overlap requirements. This proves T. $\square$

## 6. Which information is being lost?

Even if the type at each of two primes is the same, **the positions involved may differ**. With four positions one prime can have just a single fine collision at positions 1 and 2. A second prime can have just a single fine collision either at positions 1 and 2 or at positions 3 and 4. The two local isomorphism classes do not see the difference. As a result we have not matched the expectation of a prescribed product of two labelled relations across different primes by the type calculation. This is a scope limitation of the argument. When $b=2$ there is no such distinction. For larger $b$ the open test is to retain the *same* vertex labels across primes, especially the difference between selecting a common endpoint and selecting two disjoint pairs.

