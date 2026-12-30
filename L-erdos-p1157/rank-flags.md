# A positivity lemma for a varying visible subgroup

[PROOF, provisional] The data-dependent choice of phases in [affine flags](affine-flags.md) raises an issue of null sets. The following lemma separates it from the finite argument.

## 1. Setting

Let $\Gamma$ be a countable discrete abelian group, $K$ its compact dual, $\sigma$ Haar measure, and $z$ an auxiliary variable with probability law $\rho$ on a compact metrizable space. For $D\le\Gamma$ write $t_D$ for the image of $t\in K$ on this subgroup of characters. Conditional Haar measure given $t_D$ is Haar measure on $t+D^\perp$. We use the notation $P_D$ for this fibre average, leaving $z$ fixed. These statements follow also by keeping precisely the characters in $D$ in Fourier polynomials.

Let $0\le p(z,t)\le1$. Suppose the law $\nu$ of records $(z,t,\omega)$ is a finite measure with marginal $p\,d\rho\,d\sigma$, and is dominated by a finite measure $\mu$ on the same variables. We allow a fixed factor in the domination. All spaces of types are standard Borel. Suppose two subgroups $L=L_\omega$, $H=H_\omega$ are measurably specified by the type and satisfy

1. $L\cap H=\{0\}$. Each $L$ is the increasing union of members of a **fixed countable chain** of subgroups, including zero.
2. Under $\mu$, conditionally on $(z,\omega,t_L)$, the variable $t$ is Haar on $t+L^\perp$.

Define $p_H(z,t_H)$ by averaging $p$ over $t+H^\perp$. Use any Borel version of $p$ between zero and one and the actual coset integral. Then
$$
                        p_H(z,t_H)>0\qquad \nu\text{-a.e.}           \tag{1}
$$
In this statement the record distribution may be singular after conditioning on $\omega$. Product absolute continuity of the marginal alone cannot be applied after choosing a null set separately for each type.

## 2. A simultaneous exceptional set

Choose finite Fourier polynomials $p_j(z,t)$ in $t$, with bounded measurable coefficients, converging with $\sum_j 2^{2j}\|p_j-p\|_1<\infty$ in the product law, and put $e_j=|p_j-p|$. Such approximations follow by density. The maximal inequality for nonnegative conditional expectations gives
$$
      \sup_{D\ \mathrm{in\ the\ chain}} P_D e_j(z,t)\longrightarrow0
                                                               \tag{2}
$$
almost everywhere for the product law, hence for $\nu$. Indeed apply the finite ordered version to any finite subchain, taking the first crossing of $2^{-j}$ and bounding its probability by $2^j\|e_j\|_1$. Then exhaust the chain and sum over $j$.

For each fixed chain member $D$ approximate $t_D$ by nested finite Borel partitions generating its Borel sets, with diameters tending to zero. Off one simultaneous product null set for all $D,j$, the average of $e_j(z,\cdot)$ on the inverse images of the successive partition cells of $t_D$ tends to $P_D e_j(z,t)$. This is conditional expectation convergence with $z$ kept, and all these cells can be taken to have positive mass at the records in question.

## 3. Testing against a zero set

Fix a record outside these simultaneous exceptions and put $A=\{s:p_H(z,s_H)=0\}\subseteq K$ for its actual $H,z$. Thus $1_A$ is $H$-measurable and $p(z,\cdot)1_A=0$ almost everywhere in Haar measure. For each member $D\subseteq L$ of the chain we claim
$$
  \int_{t+D^\perp}|p_j(z,s)|1_A(s)\,d\sigma_{t,D}(s)
                  \le P_D e_j(z,t),                               \tag{3}
$$
where $\sigma_{t,D}$ denotes normalized coset measure. On every positive-mass partition cell as above the analogous comparison holds immediately. Its left side tends to the one in (3) at **every** $t_D$ with positive-mass cells. Indeed for any single character $\gamma$ the fibre average of $\gamma\,1_A$ is continuous in $t_D$. There is at most one $\eta\in H$ with $\gamma+\eta\in D$, since $H\cap D=0$. The integral is zero if there is none, and otherwise is a fixed Fourier coefficient of $1_A$ times the character $\gamma+\eta$ at $t_D$. This calculation holds on every fibre by approximating $1_A$ in $L^1$ on the $H$ quotient, since each $D$ fibre projects to uniform Haar measure there. Uniform approximation of $|p_j(z,\cdot)|$ by Fourier polynomials finishes the continuity proof. This avoids an exceptional set depending on $A$.

Along chain members increasing to $L$, the left side in (3) converges to the same integral on $t+L^\perp$, again by the single-character calculation and uniform approximation. It is therefore at most the supremum in (2). In particular for $\nu$-almost all $(z,\omega,t_L)$ it tends to zero as $j\to\infty$. The assertion just obtained is measurable in these variables, for example by Fourier approximation or coset integration. By domination and assumption 2 the conditional $\nu$-law on this fibre has bounded density with respect to fibre Haar measure, with a bound allowed to depend on $(z,\omega,t_L)$. This follows by dividing the joint Radon–Nikodym derivative by its conditional mean where that mean is positive. Consequently $|p_j|1_A$ tends to zero in conditional probability and hence in $\nu$-probability. But $p_j\to p$ in $\nu$-probability by its product marginal, and $p>0$ almost everywhere under that marginal. This proves (1).

The chain need not have only countably many cuts. Requiring simultaneous differentiation for every possible $L$ or $H$ would leave a gap in this argument.
