# From products of sparse scalars to box estimates

[PROOF, provisional] All fields below are finite. The internal order $q$ grows, and the vector dimension is arbitrary. This note uses [elementary growth tools](field-growth.md) and the existing [matrix phase argument](scalar-extensions.md). It gives an alternative to the collision threshold in [sparse slopes](sparse-slopes.md).

## 1. Producing additive cancellation

For a probability law $\lambda$ on $K^\times$, $K=\mathbb F_q$, use the following condition at a fixed $\alpha>0$.
$$
 \max_x\lambda(x)\le q^{-\alpha},\qquad
 \max_{c\in K^\times,\ F\subsetneq K\ \mathrm{subfield}}
                   \lambda(cF^\times)\le q^{-\alpha}.                   \tag{1}
$$
An empty maximum is zero. One can decrease $\alpha$ to absorb a fixed multiplicative loss. Products with independent scalars and inversion preserve (1). We can and do take $\alpha\le1/4$.

There are an integer $l$ and $c>0$ depending only on $\alpha$ such that for every nontrivial additive character $\chi$ and independent $a_j$ with this law,
$$
            |\mathbb E\chi(a_1\cdots a_l)|\le q^{-c}                    \tag{2}
$$
for large $q$. By conditioning, the same holds at every greater length. We give details to specify the uniformity for nonuniform laws and arbitrary extension degrees.

Work additively, with counting norms of probability masses. Let $\tau$ have $\|\tau\|_2^2=1/M$ in the range $q^\alpha\le M\le q^{1-\alpha/2}$. Replace $\tau$ by the law $\tau'$ of $a(U-U')$ for independent $U,U'\sim\tau$ and $a\sim\lambda$. For some $c_0(\alpha)>0$,
$$
             \|\tau'\|_2^2\le q^{-c_0}/M.                               \tag{3}
$$
Otherwise along a sequence we have
$$
 q^{-o(1)}/M\le \|\tau'\|_2^2
       =\mathbb E_{a,b}\|\tau*\widetilde{(b/a)_*\tau}\|_2^2 ,
$$
by rearranging the collision of the two scaled differences. Here $a,b$ are independent and $z_*$ scales the additive variable by $z$. Each integrand is at most $1/M$ by the probability convolution bound. Thus on a set of ratios $z=b/a$ of probability $q^{-o(1)}$ the integrand is at least $q^{-o(1)}/M$.

By [growth §3](field-growth.md) choose $X_z,Y_z$ in the unscaled support of $\tau$ with sizes $M q^{o(1)}$ and $|X_z-zY_z|\le M q^{o(1)}$. On a further ratio set of mass $q^{-o(1)}$ all these sets lie in the same pair of dyadic levels, each of size $M q^{o(1)}$. For the conditional law on this set draw two independent ratios. By Cauchy the expected intersection size of the two rectangles $X_z\times Y_z$ is at least $M^2 q^{-o(1)}$. Consequently there is $z_0$ with
$$
 |X_z\cap X_{z_0}|,\ |Y_z\cap Y_{z_0}|\ge M q^{-o(1)}
$$
on a set of original ratio mass $q^{-o(1)}$. Put $T=X_{z_0}$. We have $|T-T|\le M q^{o(1)}$ by inserting $z_0Y_{z_0}$ in the difference triangle inequality. Likewise $|T-(z/z_0)T|\le M q^{o(1)}$ by inserting successively $X_z\cap T$ and $z(Y_z\cap Y_{z_0})$. In detail, the three numerator factors are bounded by $|T-T|,|X_z-zY_z|,|z_0Y_{z_0}-T|$, and the two inserted sets give the denominator.

The set of these $z/z_0$ has size at least $q^{\alpha-o(1)}$ and is in no proper subfield, by (1) with one factor fixed. By [growth §§1–2](field-growth.md), starting with the negative scalars if necessary, the small-sum estimate would hold for every scalar. This contradicts (1) of that note. Thus (3) holds with a uniform power saving.

Start at $\tau_0=\lambda$ and iterate (3). The squared norm never increases, by convexity and convolution. After a fixed number $i=i(\alpha)$ of iterations it is at most $q^{-1+\alpha/2}$. For (2) take $l=i+2$. Square the absolute expectation by Cauchy keeping the scalar factors after $U$ fixed and differencing two independent copies of $U$. Absorb the first remaining scalar to replace $\tau_j$ by $\tau_{j+1}$. Iteration bounds the $2^i$-th power by
$$
  \left|\mathbb E_{U\sim\tau_i,\ a\sim\lambda}\chi(aU)\right|
    \le \sqrt{q\|\tau_i\|_2^2\|\lambda\|_2^2}\le q^{-\alpha/4}
$$
using additive Parseval. This proves (2).

## 2. Spectral mass on a large multiplicative spectrum

Let $K_f(u,v)$ be the internal box of [weighted scalar estimates §2](weighted-scalar.md) on any fixed base rectangle or any probability average of such boxes. Put $D_hK_f(u,v)=K_f(hu,v/h)$ and $w_\theta=\|P_\theta K_f\|_2^2$ for the projections of this action onto multiplicative characters. For any law satisfying (1) and $l$ as above,
$$
       \sum_{\theta\ne1} w_\theta|\widehat\lambda(\theta)|^{2l}
                           \le q^{-c}+1/(q-1).                          \tag{4}
$$
Indeed, the sum equals the difference between $\langle K_f,D_h K_f\rangle$ averaged at $h$ with law $(\lambda*\widetilde\lambda)^{*l}$ and with the uniform multiplicative law. The convolutions in this formula are multiplicative. Write $C(u,\eta)$ for the Fourier coefficients in $v$. The correlation is
$$
              \mathbb E_u\sum_\eta\overline{C(u,\eta)}C(hu,h\eta).
$$
For each $u$ the absolute sum of the first coefficients is at most one. For each $u,\eta$ the second factor extends to $h=0$ by the same formula, with additive Fourier absolute sum at most one by the unitary coefficient calculation in the cited §2. Both bounds survive averaging over rectangles. The constant additive term cancels, and each other character costs at most the right hand side of (4) by (2) applied to the ratio law. This proves (4). In particular there is no count of the number of large multiplicative eigenvalues here.

## 3. Two uses of (4)

For the averaged $K_f$ of [scalar extensions (6)](scalar-extensions.md) with $\Delta(f)\to0$, $\|P_1 K_f\|_2^2=o(1)$ by its §5, using the transpose for the dilation and [linear cones](linear-cones.md) for variable dimension. Use the actual slope law for $\lambda$. Since $W_0^2$ is the ratio average of $D_h$, (4) yields $\|W_0^l K_f\|_2^2=o(1)$, hence $\|W_0K_f\|_2=o(1)$ by spectral Hölder. This includes the singleton base used in the affine-piece problem.

Next take the invariant good set and fixed return length $2l_0$ of [weighted scalar estimates §1](weighted-scalar.md). At fixed $\epsilon>0$ truncate (3) there at $N(w)\le A$ with error less than $\epsilon^{2l_0}/2$. Write $\sigma$ for the nonnegative measure with these truncated return weights on the product ratios $H(w)$. If any nontrivial block has norm at least $\epsilon$, then
$$
 \sigma(K^\times)\ge\epsilon^{2l_0}/2,\quad
 \sigma\le A(\lambda*\widetilde\lambda)^{*l_0}.
$$
Thus the normalized law $\lambda'=\sigma/\sigma(K^\times)$ satisfies (1) at exponent $\alpha/2$ for large orders. Every such large block has $|\widehat{\lambda'}(\theta)|\ge\epsilon^{2l_0}/(2A)$. Apply (4) at that exponent to each individual input rectangle and integrate. All the indicated nontrivial blocks together have $o_\epsilon(1)$ squared input norm, also after projecting off base constants. Complex conjugation of the character preserves the test. The trivial block on the mean-zero space costs $o(1)$ by the base gap, and the small blocks cost at most $\epsilon$ together. This handles the weighted base part.

Consequently **every** scalar assignment satisfying (1) suffices for the cubic exact-seven conclusion of [scalar extensions §1](scalar-extensions.md) for the stated quasirandom group bases, for bases with the stated gap and weighted test (10), and for the integrable-return bases above. In particular this covers the fixed-exponent twisted bases subject to the geometric inputs in [fixed exponents](fixed-exponents.md). In all cases $m,q\to\infty$ with no relative growth condition, and $d\ge1$ may vary. Indeed the largest slope atom is $o(1)$ for the intercept estimate. The base reduction, transpose phase tags and removal of intercalates are unchanged. The polynomial spread is in the internal field size, even if the dimension tends to infinity. Over prime fields it suffices to bound the largest atom by any fixed negative power.
