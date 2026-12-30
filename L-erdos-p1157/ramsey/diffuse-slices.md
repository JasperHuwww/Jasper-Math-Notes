# Fourier peaks after exposing a diffuse set of coordinates

[PROOF, provisional hand proof] A finite harmonic analysis lemma for [bounded overlaps](bounded-overlaps.md). The set exposed is sampled independently of the letters. Frequencies used **after** exposure may depend arbitrarily on the exposed letters.

## 1. Statement

Let $V$ be a product of finite binary vector spaces. Use uniform probability measures on them and real Walsh coefficients. Let $F:V\to\mathbb R$ have second norm at most one. For a set $B$ of coordinates, put $U=B^c$ and write $F_z$ for the slice on $U$ at $z\in V_B$. Suppose a random set $B$ satisfies
$$
          \Pr(B\cap B'\ne\varnothing)=o(1)
$$
for an independent draw $B'$. Then, uniformly in $F$,
$$
 \mathbb E_{B,z}\max_{\theta\in V_U}
       \big(|\widehat {F_z}(\theta)|
                  -\max_{\xi:\xi_U=\theta}|\widehat F(\xi)|\big)_+
                          =o(1).                                 \tag{1}
$$
There is no bound on the alphabet sizes. The maximum over extensions inside the expression is needed, even for a single character.

## 2. A disjoint family and a product test for each slice

Take $m$ independent sets. For each fixed $m$ they are disjoint with probability $1-o(1)$. The expected value of the integrand at any fixed set after averaging letters is at most one by Parseval and Cauchy. It suffices to prove a bound tending to zero with $m$ for the uniform choice from any $m$ disjoint sets $B_1,\ldots,B_m$. Regard these as $m$ separate blocks and retain any leftover coordinates as a further block.

Put $U_i=B_i^c$. For each $i,z$ choose a maximizing frequency $\theta_i(z)$ and $a_i(z)\in\{0,\pm1\}$ giving the sign of its sliced coefficient if the positive part is nonzero and zero otherwise. The desired average equals
$$
 \frac1m\sum_i\left(
  \langle F,g_i\rangle-
  \mathbb E_z |a_i(z)|\max_{\xi:\xi_{U_i}=\theta_i(z)}|\widehat F(\xi)|
                \right),
 \quad g_i(x)=a_i(x_{B_i})\chi_{\theta_i(x_{B_i})}(x_{U_i}).        \tag{2}
$$

Fix $0<\lambda<1$. Call an output $\theta$ frequent at $i$ if its probability under $\theta_i$ is at least $\lambda$, whether or not its coefficient is used. On infrequent outputs write $g_i^-$ for $g_i$ restricted to them. Then
$$
          \left\|\frac1m\sum_i g_i^-\right\|_2^2
                         \le 1/m+\sqrt{\lambda+1/(m-1)}           \tag{3}
$$
for $m>1$. Indeed the pair pairing for $i\ne j$ requires equality of the two predicted frequencies outside $B_i\cup B_j$, by averaging those coordinates first. The predictions use independent letters on $B_i,B_j$. Its absolute value is at most the largest atom of the projected subprobability law of infrequent outputs at $i$ after forgetting $B_j$. Bound this by the square root of the collision mass of that law. For two independent infrequent outputs at $i$ (keeping their original subprobability weights), exact equality costs at most $\lambda$. Distinct outputs can become equal on forgetting at most **one** other block. Thus the mean collision mass over $j\ne i$ is at most $\lambda+1/(m-1)$. Jensen and the unit diagonal bound prove (3). This step handles predictions taking arbitrarily many values.

## 3. Frequent outputs

Fix $\beta>0$ and call a full coefficient large if its squared value exceeds $\beta$. There are at most $1/\beta$ of these. Two distinct large frequencies can project to the same point on $U_i$ for at most one $i$, so the fraction of indices at which any such collision occurs is at most $1/(m\beta^2)$. At these indices bound the frequent part of (2) by one.

Let $F^-$ consist of all remaining (small) coefficients, and put
$$
          b_{i,\theta}=\sum_{\xi:\xi_{U_i}=\theta}
                                       |\widehat {F^-}(\xi)|^2 .
$$
The same collision argument on the full frequencies gives
$$
           \frac1m\sum_i\sum_\theta b_{i,\theta}^2\le\beta+1/m.
$$
For each $i$, the mean squared sliced coefficient of $F^-$ at $\theta$ is $b_{i,\theta}$ by Parseval on $B_i$. Hence its total absolute contribution to predictions taking at most $1/\lambda$ frequent values is at most
$$
         \left(\sum_{\theta\ {\rm frequent}} b_{i,\theta}\right)^{1/2}
                   \le\lambda^{-1/2}
                            \left(\sum_\theta b_{i,\theta}^2\right)^{1/4}.
$$
For a nonexceptional $i$ the large part of each sliced coefficient is either zero or one full coefficient times a sign. Its contribution is covered by the subtracted maximum in (2). Therefore (2) is at most
$$
 \left(1/m+\sqrt{\lambda+1/(m-1)}\right)^{1/2}
       +1/(m\beta^2)+\lambda^{-1/2}(\beta+1/m)^{1/4}.
$$
Take $m$ large after $\beta$ small after $\lambda$ small. The bound is uniform. This proves (1).

## 4. Restricting letters to nonzero vectors

Suppose now $b_i=|V_i|-1$, $b_*\to\infty$ and $\sum_i 1/b_i\le C$ for the coordinates of this lemma. Take $F$ bounded by two on the product of nonzero alphabets. In (1) use the ordinary means against restricted characters, on the full nonzero product or on the remaining nonzero coordinates in a slice, and take $z$ uniform nonzero on each exposed coordinate. The same conclusion holds. To see it extend $F/2$ by zero. A sliced coefficient of the extension equals the ordinary sliced mean times $\rho_U/2$ for allowed $z$, with $\rho_U=\prod_{i\in U}b_i/(b_i+1)$. A full coefficient has factor $\rho_U\rho_B/2$. Because $\rho_B\le1$ the ordinary positive excess is at most $2/\rho_U$ times the extended excess. The conditioning on $z$ costs a further factor $1/\rho_B$. Their product is at most $2e^C$.

In the application the coordinate set itself is a sampled mask $K$. Condition on $K$ before applying this lemma. It suffices that on the retained masks $c(K)\le C$ and that conditional on each such mask the two independent draws of the bad subset have intersection probability $o(1)$ uniformly, or in mean over the retained masks. The proof with fixed $m$ gives both versions.

