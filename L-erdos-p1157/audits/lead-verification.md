# Lead's independent verifications (2026-12-29)

## V1. The proposed four-label strengthening of comparison-traces (3)

**Proposed.** For a positive proportion of ordered label triples $(k_1,k_2,k_3)$ there are $\Omega(n/\tau_B)$ fourth labels
$k_4$ with $|\Gamma(k_1,k_2,k_3,k_4)|\ge c>0$, where $c$ is fixed.

**Notation.** As in [comparison traces](../comparison-traces.md):
- $q_i(k)=2D(i,k)-1$ on $J$, extended by $0$;
- $\Gamma(k_1,\dots,k_4)=\mathbb E_{i\in I}\prod_\nu q_i(k_\nu)$;
- $G(i,i')=\mathbb E_{k\in Y}q_i(k)q_{i'}(k)$, the Gram matrix of the columns;
- $\lambda_1=\lambda_1(V_1)$ in probability normalization, which is $o(1)$ by comparison traces §3.

### (a) Per-triple cap [LOCAL PROOF]

Fix a triple and put $r(i)=\prod_{j\le3}q_i(k_j)\in[-1,1]$. Then $\Gamma(k_1,k_2,k_3,\cdot)=\mathbb E_i r(i)q_i(\cdot)$, so
$$
\mathbb E_{k_4}\Gamma^2=\mathbb E_{i,i'}r(i)r(i')G(i,i')\le\lambda_1^2\,\mathbb E_i r(i)^2\le\lambda_1^2 .
$$
Consequences:
- For **every** triple, $\#\{k_4:|\Gamma|\ge c\}\le n\lambda_1^2/c^2=o(n)$.
- Every fixed-threshold list of fourth labels is sublinear. This is consistent with the proposal only because
  $n/\tau_B=o(n)$.
- Comparison traces (7) gives $\lambda_1^2\gtrsim1/\tau_B$, so the cap is never below the proposed size.

### (b) Second moment over triples [LOCAL PROOF]

$\mathbb E_{\rm triples}\,\mathbb E_{k_4}\Gamma^2=\mathbb E_{Y^4}\Gamma^2=\mathbb E_{i,i'}G(i,i')^4$.

Comparison traces (6) with $a=1$ gives $\tau_B\,\mathbb E G^4\ge\Delta^{8}$. Combined with (a):
- The proportion of triples with $\mathbb E_{k_4}\Gamma^2\ge \Delta^8/(2\tau_B)$ is at least $\Delta^8/(2\tau_B\lambda_1^2)$.
- That proportion is positive **only if $\lambda_1^2=O(1/\tau_B)$**.
- In general the second-moment mass may sit on a vanishing fraction $\asymp1/(\tau_B\lambda_1^2)$ of the triples.

### (c) What the moment bounds alone give [LOCAL PROOF]

Comparison traces (6) is finite for every $h$ with $a=2h$: $\mathbb E|\Gamma|^{4h}\ge\Delta^{8h}/\tau_B$. Since
$|\Gamma|\le1$,
$$
\Pr\nolimits_{Y^4}(|\Gamma|\ge c)\ \ge\ \sup_h\big(\Delta^{8h}/\tau_B-c^{4h}\big).
$$
- For $c<\Delta^2$ this is $\tau_B^{-1-O(\log(1/\Delta)/\log(\Delta^2/c))}$: polynomially smaller than $1/\tau_B$.
- For $c\ge\Delta^2$ it gives nothing.

### (d) The moment bounds are too weak [COUNTEREXAMPLE TO PROPOSED INFERENCE]

Take the two-point law $|\Gamma|=s$ with probability $1-\pi$ and $|\Gamma|=1$ with probability $\pi$.
- With $c\le s<\Delta^2$, it satisfies every constraint (6) once $\pi\ge \tau_B^{-1-2\log(1/\Delta)/\log(\Delta^2/s)}$, yet
  $\Pr(|\Gamma|\ge c)$ is $o(1/\tau_B)$ (take $s$ slightly below $c$).
- With $s\ge\Delta^2$ it satisfies all of (6) with $\pi=0$.

So, on moment information alone:
- **No fixed threshold above $\Delta^2$ is forced at all.**
- Below $\Delta^2$, the forced mass is polynomially smaller than $1/\tau_B$.

Any proof of the strengthening must use more of the structure of $T_B$ and $\Gamma$ than (6). Possible extra inputs:
- the factorisation of $\Gamma$ through the Gram matrix $G$;
- the per-row trace inequality before the column covariance is averaged;
- the Latin matchings.

Agent A was asked to examine the $T_B$-specific route.

**Status.** The strengthening is [OPEN]. It is not implied by the established moment bounds. Two necessary
conditions for the "positive proportion of triples" clause:
- a mass bound at the fixed threshold;
- $\lambda_1^2=O(1/\tau_B)$, or an anti-concentration replacement for it.

### (e) Update after reading attack-log §12.297 (fourth-lists.md), which was added during this round

§12.297 proves the strengthening by a route that (a)–(d) and Agent A's decoupling counter-model do not cover. It uses the
**exact** identity $\mathbb E\langle w,Tw\rangle=\Delta$, which couples the table and $D$ (this is the CT (4)-type
information).

Lead's check of the counting step [LOCAL PROOF, lead]:
- Let $\rho=R/n^2$ with $R=T^2$, a probability on $Y^4$.
- Assume $\mathbb E_\rho\Gamma^2\ge\Delta^2$, and that the three-coordinate marginals of $\rho$ have atoms
  $\le1/n^3$ (Latin line sums).
- $\sum\rho^2=\operatorname{tr}T^4/n^4=\tau/n^4$, using $T$ symmetric.
- Put $G=\{\Gamma^2\ge\Delta^2/2\}$, so $\rho(G)\ge\Delta^2/2$. Write $\rho_t$ for the mass of triple $t$ in $G$; then
  $\rho_t\le1/n^3$.
- So at least $\Delta^2n^3/4$ triples have $\rho_t\ge\Delta^2/(4n^3)$.
- By Markov on $\sum_t\sum_{k_4}\rho(t,k_4)^2\le\tau/n^4$, a positive proportion of those triples have
  $\sum_{k_4}\rho(t,k_4)^2=O(\tau/n^7)$.
- Cauchy then gives $\#\{k_4\in G_t\}\ge\rho_t^2/\sum\rho(t,k_4)^2=\Omega(n/\tau)$.

**Revised status: the strengthening is [LOCAL PROOF], conditional on the identity and atom bound of fourth-lists.md.**
The inputs to recheck there are the exact identity $\mathbb E\langle w,Tw\rangle=\Delta$ and the $1/n^3$ atom bound.
The decoupling counter-models (V1(d), Agent A's block–Sidon) remain valid for the *moment-only* and *table-only*
routes. Block–Sidon must therefore violate the R-weighted identity, consistent with Agent A's Lemma R0.
