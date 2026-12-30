# Task 1: the proposed four-label strengthening (Agent A, 2026-12-29)

**Proposed.** For a positive proportion of ordered label triples $t=(k_1,k_2,k_3)$ there are $\Omega(n/\tau_B)$
fourth labels $k_4$ with $|\Gamma(t,k_4)|\ge c$, where $c>0$ is fixed.

Notation is that of [comparison traces](../../comparison-traces.md) (CT). [Lead V1](../lead-verification.md)
already covers three things, and they are not repeated here:
- the per-triple cap $\mathbb E_{k_4}\Gamma^2\le\lambda_1^2$;
- the second-moment identity;
- the two-point moment laws.

This note answers the follow-up question: can the $T_B$-specific structure close the gap?

## 0. Verdict

1. **[LOCAL PROOF] No.** No hypothesis about $T_B$ alone can imply the strengthening. This covers nonnegativity,
   (sub)stochasticity of the matchings, the three-coordinate marginals of $T_B^2$, and the value of $\tau_B$
   (§1).
2. **[COUNTEREXAMPLE TO PROPOSED INFERENCE] The block–Sidon model (§2).** It satisfies every spectral and moment
   input of CT simultaneously:
   - cut-uniformity;
   - full energy in the first $\sqrt{\tau_B}\le\tau_B$ ranks, for every $a$;
   - $\tau_B\mathbb E|\Gamma|^{2a}\ge 1$ for every $a$, with $\Gamma\in\{0,1\}$.

   Yet only a fraction $\asymp\tau_B^{-1/2}$ of the triples has *any* good fourth label. It also attains the
   lead's bound "fraction $\asymp 1/(\tau_B\lambda_1^2)$" with equality.
3. **[LOCAL PROOF] The rectangle identity excludes block–Sidon.** The extra information is the probe score
   CT (4), the rectangle-level average *before* the trace step, and it rules the model out (§3). From CT (4) I
   prove a rectangle reduction: a set of triples of measure $\ge\Delta/4$ has
   $\ge(\Delta/4)^2n^2/c(t)$ good fourth labels, where $c(t)$ is a rectangle-completion collision count.
4. **[LOCAL PROOF] Group tables.** For the full group table of $G$:
   - $\tau_B=k(G)$, the class number (also checked numerically);
   - if $G$ has no nonlinear irreducible representation of dimension $<8/\Delta$, the strengthening **holds**:
     at least a fraction $\Delta/4$ of the triples have at least $(\Delta/8)\,n/\tau_B$ fourth labels with
     $|\Gamma|\ge\sqrt{\Delta/8}$ (Prop. G, §4);
   - Heisenberg groups show that the scale $n/\tau_B$ is attained up to constants [EXPERIMENT].
   - The spread-label model satisfies the strengthening with a factor $3^d$ to spare (§5).
5. **Status of the strengthening: [OPEN] in general.** It is now plausible [CONJECTURE]: every model I know that
   satisfies CT (4) also satisfies it. It cannot be proved from CT (3), CT (6) or $T_B$ data. A proof has to
   start from CT (4) with rectangle geometry. The open case is tables that are neither group-like nor have
   spread rectangle completions (§6).

## 1. A meta-lemma: $T_B$ is blind to $D$ [LOCAL PROOF]

$T_B$, $\tau_B$, the matchings $M_z$ and every marginal of $T_B^k$ are functions of the marked table $B$ alone.
$\Gamma$ is a function of $D|_{I\times Y}$ alone. In CT the only hypothesis coupling them is the scalar
inequality (6). Inequality (6) is itself derived from the coupled quantity $P$ in (4).

Hence, for any table $B$ and any graph $D$ with $\tau_B(B)\,\mathbb E|\Gamma_D|^{2a}\ge c_a$, the pair $(B,D)$
satisfies every hypothesis of the form "$T_B$-property $\wedge$ (6)". The two can be chosen independently.

So an implication from such hypotheses to a statement about how $\Gamma$ distributes over triples holds iff it
holds for every $D$ satisfying the moment bound. Lead V1(d) and §2 below refute that. **Any proof must use the
joint object $P$ of CT (4)**, which involves both the cells and $D$ ("rectangle labels"), or other joint
identities.

## 2. Block–Sidon model [COUNTEREXAMPLE TO PROPOSED INFERENCE]

**Data.**
- Fix $r$ and a set $S=\{s_1,\dots,s_m\}\subset\mathbb F_2^r$ such that every four distinct elements are linearly
  independent (the dual of a distance-5 code, for example a BCH set, with $m\asymp2^{r/2}$).
- Partition the $n$ labels into $m$ blocks $C_1,\dots,C_m$ of size $n/m$. Write $b(k)$ for the block of $k$.
- Give each $i\in I$, a positive-density label set, a vector $v(i)\in\mathbb F_2^r$, with every vector used
  equally often. Put $q_i(k)=(-1)^{\langle v(i),s_{b(k)}\rangle}$ on $J$. Below, "$i$" in a Fourier expression
  means $v(i)$.
- *Scope.* The conclusion concerns the $I$-side statement of CT (3). The model is not claimed to satisfy the
  separately stated $J$-side version. That is irrelevant to whether the $I$-side inference is valid.

**Exact computation.** $\prod_\nu q_i(k_\nu)=(-1)^{\langle i,\sum_\nu s_{b(k_\nu)}\rangle}$. The sum is $0$ iff the
multiset of blocks pairs up: patterns $aaaa$ and $aabb$. Patterns $aaab$, $aabc$ and $abcd$ leave a nonzero sum
of 2, 2 or 4 distinct elements of $S$. Hence
$$\Gamma(k_1,\dots,k_4)=\mathbf 1[\text{blocks pair up}]\in\{0,1\},\qquad
\mathbb E_{Y^4}|\Gamma|^{2a}=\tfrac3{m^2}-\tfrac2{m^3}\quad\text{for every }a .$$
The Monte Carlo check is in [experiments/gamma_models.py](experiments/gamma_models.py).

**Checking the hypotheses of CT.**
- *Balance and cut.* Each $q_i$ ($i\ne0$) is balanced. $G(i,i')=\mathbb E_b(-1)^{\langle i+i',s_b\rangle}$ and
  $V_1$ has rank $m$ with equal singular values, so $\lambda_1^2=1/m\to0$.
- *Energy, CT (3) first part.* $V_a$ has columns $\prod_\ell q_{i_\ell}$. These are again functions of $b(k)$
  only, so the rank is $\le m$ and all energy lies in the first $m$ ranks.
- *Moments, CT (3) second part and (6).* Take any table with $\tau_B\asymp m^2$, for example a group table with
  $k(G)\asymp m^2$ (§4), using a block partition of its labels. Then $\tau_B\mathbb E|\Gamma|^{2a}\asymp3$ for
  every $a$.
- *Per-triple cap.* $\mathbb E_{k_4}\Gamma(t,\cdot)^2=1/m=\lambda_1^2$ when two blocks of $t$ coincide, and $0$
  otherwise.

**Failure of the conclusion.** A triple has a good $k_4$ only if two of its blocks coincide, which is a fraction
$1-(m-1)(m-2)/m^2\approx3/m\asymp\tau_B^{-1/2}=o(1)$. Such triples have $n/m\ge n/\tau_B$ good $k_4$. This equals
the lead's V1(b) bound $1/(\tau_B\lambda_1^2)=1/m$, so that bound is sharp.

## 3. What the rectangle identity CT (4) adds [LOCAL PROOF]

**Lemma R0 (pairing patterns are rare in Latin tables).** Let $b$ be any block map on labels in a partial table
where each label occurs at most once per row and per column. The fraction of the $n^4$ ordered rectangles whose
four cell blocks pair up is at most $3\max_\beta|C_\beta|/n$.

*Proof.*
- *Pattern $b(y,z)=b(y,z')$ and $b(y',z)=b(y',z')$.* For fixed $y,y'$ let
  $N_{\alpha\beta}=\#\{z:b(y,z)=\alpha,\ b(y',z)=\beta\}$. The fraction is
  $\mathbb E_{y,y'}n^{-2}\sum N_{\alpha\beta}^2\le\mathbb E\,n^{-2}\sum_\alpha R_\alpha^2$, where
  $R_\alpha\le|C_\alpha|$ is the number of block-$\alpha$ labels in row $y$. This is at most $\max|C|/n$.
- *Diagonal pattern.* $\sum N_{\alpha\beta}N_{\beta\alpha}\le\sum N_{\alpha\beta}^2$.
- *Column pattern.* The fraction is $\mathbb E_{y,y'}(S/n)^2\le\mathbb E(S/n)$ with
  $S=\#\{z:b(y,z)=b(y',z)\}$. Then
  $\mathbb E(S/n)=\mathbb E_z\sum_\alpha(\#\{y:b(y,z)=\alpha\}/n)^2\le\max|C|/n$. $\square$

In block–Sidon, $\Gamma(k(R))^{2h}=\mathbf 1[\text{pairing}]$. Hence CT (4) gives
$\Delta^h\le P\le3/m\to0$, contradicting $\liminf\Delta>0$. **The model is excluded by the occupied-cell
identity CT (4), and by nothing on the $T_B$ side.**

**Proposition R (rectangle reduction).**
- *Rectangle parametrisation.* In the table restricted to $B$, a rectangle is determined by
  $(y,k_1,k_2,k_3)$: $z$ and $z'$ are the columns of $k_1,k_2$ in row $y$, and $y'$ is the row of $k_3$ in column
  $z$. Write $k_4=\kappa_y(t)$ for the fourth label.
- *Good rectangles.* By CT (4) with $h=1$ and $\Gamma^2\le1$, a fraction $\ge\Delta/2$ of the rectangles lie in
  $B$ and have $\Gamma(k(R))^2\ge\Delta/2$.
- *Good triples.* So a set $\mathcal T$ of triples, of measure $\ge\Delta/4$ in $n^3$ normalisation, has at
  least $(\Delta/4)n$ good rows $y$ each.
- *Collision count.* For $t\in\mathcal T$ put $w_t(k)=\#\{y:\kappa_y(t)=k\}$ and $c(t)=\sum_kw_t(k)^2$.
- *Conclusion.* By Cauchy–Schwarz,
  $$\#\{k_4:\ |\Gamma(t,k_4)|\ge\sqrt{\Delta/2}\}\ \ge\ \frac{(\Delta n/4)^2}{c(t)} .$$
  Hence the strengthening holds with $c=\sqrt{\Delta/2}$ whenever $\mathbb E_{t\in\mathcal T}c(t)\le Cn\tau_B$,
  by Markov on $\mathcal T$.
- *Unconditionally:* every $t\in\mathcal T$ has at least one good fourth label at the fixed level
  $\sqrt{\Delta/2}$, and the set $\mathcal T$ has measure $\ge\Delta/4$. This is the strongest unconditional
  statement I can prove at a *fixed* level. It does not follow from CT (6), which only gives mass
  $\tau_B^{-1-O(1)}$ (lead V1(c)).

**Limitation.** In a group table, $\kappa_y(t)=k_3k_1^{-1}k_2$ does not depend on $y$, so $c(t)=n^2$ and
rectangles produce exactly one completion. In group-like tables the other $n/\tau_B$ labels must come from
*fibres* (near-duplicate columns of $q$), not from rectangles (§4).

## 4. Group tables [LOCAL PROOF]

**(a) $\tau_B=k(G)$.**
- *Setup.* Full table of a finite group $G$, label $k=y^{-1}z$. Here $M_z^*M_t$ is right translation by
  $g=z^{-1}t$, which is uniform.
- *Trace.* $\operatorname{tr}T_B^4=n^2\Pr(g_1g_2g_3g_4=1,\ g_1^{-1}g_2^{-1}g_3^{-1}g_4^{-1}=1)
  =\Pr(g_1g_2g_3=g_3g_2g_1)\cdot n=k(G)$. This matches the derivation in
  [spread-label-model §3](../../spread-label-model.md).
- *Check.* Verified by the explicit $n^2\times n^2$ trace for $S_3$ (value 3) and $D_4$ (value 5), and by the
  formula for $\mathbb Z_6$, $Q_8$ and $\mathrm{Heis}(\mathbb F_3)$ (value 11), in
  [experiments/group_checks.py](experiments/group_checks.py).

**(b) Positive-definite structure.**
- *Definition.* $\Phi(g):=\mathbb E_t\,\Gamma(t,\kappa(t)g)^2$ with $\kappa(t)=k_3k_1^{-1}k_2$. Then
  $\Phi(1)=P\ge\Delta$ by CT (4) for the full table. Note $\Gamma^2=\mathbb E_{i,i'}\prod_\nu h_{ii'}(k_\nu)$
  with $h_{ii'}=q_iq_{i'}$.
- *Identity.* For real $h$,
  $\Phi_h(g)=\mathbb E_{k_1k_2k_3}h(k_1)h(k_2)h(k_3)h(k_3k_1^{-1}k_2g)=\mathbb E_uA(u)A(ug)$ with
  $A(u)=\mathbb E_kh(k)h(ku)$. Substitute $k_2=k_1u$.
- *Fourier form.* So $\Phi_h$ is positive definite, with Fourier coefficients
  $F_\rho=(\hat h(\rho)\hat h(\rho)^*)^2\succeq0$:
  $\Phi_h(g)=\sum_\rho d_\rho\operatorname{tr}(F_\rho\rho(g))$ and $\Phi_h(1)=\|h\|_\square^4$.
- *High-dimensional weight.* Since $d_\rho\|\hat h(\rho)\|_{HS}^2\le\|h\|_2^2\le1$, we get
  $\|\hat h(\rho)\|_{op}^2\le1/d_\rho$, hence
  $\sum_{d_\rho\ge D}d_\rho\operatorname{tr}F_\rho\le1/D$.
- *Checks.* The identity and positive definiteness are verified numerically in
  [experiments/group_checks.py](experiments/group_checks.py).

**Proposition G.**
- *Weights.* Let $W_{\rm lin}$ and $W_{\rm nl}$ be the Fourier weights of $\Phi=\mathbb E_{ii'}\Phi_{h_{ii'}}$ on
  linear and nonlinear irreducibles. Linear characters are trivial on $[G,G]$, so for $g\in[G,G]$,
  $\Phi(g)\ge W_{\rm lin}-W_{\rm nl}=\Phi(1)-2W_{\rm nl}$.
- *Statement.* If $W_{\rm nl}\le\Phi(1)/4$, then $\Phi\ge\Delta/2$ on $[G,G]$, and the following holds.
  $$\text{A fraction }\ge\Delta/4\text{ of the triples have }\ \ge\tfrac\Delta8|[G,G]|\ \ge\ \tfrac\Delta8\cdot\frac n{\tau_B}\ \text{ fourth labels with }|\Gamma|\ge\sqrt{\Delta/8}.$$
- *Why $n/\tau_B$.* We have $|[G,G]|=n/|G^{ab}|\ge n/k(G)=n/\tau_B$, because the $|G^{ab}|$ linear characters
  are among the $k(G)$ irreducibles.
- *A sufficient condition.* By the high-dimensional weight bound, $W_{\rm nl}\le\Delta/4$ holds whenever $G$ has
  no nonlinear irreducible of dimension $<8/\Delta$. Examples are extraspecial and Heisenberg groups of large
  order.

**(c) Tightness [EXPERIMENT].** Take $\mathrm{Heis}(\mathbb F_p)$, where $n=p^3$, $k(G)=p^2+p-1$ and
$n/\tau_B\approx p$. Put $q_i=f\circ\varphi_i$ with $\varphi_i$ ranging over all nonzero functionals on
$\mathbb F_p^2$ and $f=\operatorname{sign}\cos(2\pi x/p)$. At $c=0.2$–$0.3$ the median number of good $k_4$ per
triple is about $6$–$13$ times $n/\tau_B$ for $p=7,11,13$, with $\Delta_1\approx0.13$–$0.17$. The good labels
form $O(1)$ cosets of $Z=[G,G]$. **So $n/\tau_B$ is the right scale: the strengthening, if true, is sharp up to
constants.**

## 5. The spread-label model [LOCAL PROOF, relying on that note's construction]

- *Factorisation.* In [spread-label-model](../../spread-label-model.md), $q$ depends on a label only through its
  image in $W=\mathbb F_2\times V_1\times V_2\times V_3$. The fibre is $S_3^d$, of size $6^d$.
- *Completion.* Rectangle completion in $W$ is $k_4=k_1+k_2+k_3$, and $\Delta>0$ holds there (its (2)).
- *Conclusion.* By Prop. R, triples of measure $\ge\Delta/4$ have a good completion, hence at least $6^d$ good
  fourth labels. Since $n/\tau_B=2^d$, the strengthening holds with a factor $3^d$ to spare.
- *Shape of $\Gamma$.* Off rectangles and fibres, $|\Gamma|$ is $O(1/m)$-small. That size comes from the
  leading-zero-run structure of the frequency map $r$.

## 6. What remains, and the suggested proof line

- **[CONJECTURE] Strengthening under CT (4).** Every triple in the set $\mathcal T$ of Prop. R has
  $\Omega_\Delta(n/\tau_B)$ good fourth labels. The proof would combine two cases.
  - *Spread completions:* the collision count $c(t)\lesssim n\tau_B$ on average (Prop. R).
  - *Group-like completions:* when $c(t)\gg n\tau_B$, rectangles collide, an associativity-type structure that
    should force near-invariance of the columns of $q$ under a large "commutator" set, as in Prop. G.

  The precise missing lemma relates $\mathbb E_t c(t)$ to $\tau_B$:
  - $c(t)$ counts pairs of rectangles with three common labels;
  - $\tau_B$ counts closed crossed 4-walks.

  I could not derive an inequality between them [OPEN]. **Next step:** compute both on random Latin squares and on
  group tables with marks. The script stub to extend is
  [experiments/group_checks.py](experiments/group_checks.py).
- **[OPEN] Groups with many small nonlinear irreducibles** (for example $S_3^d$). Prop. G does not apply there.
  A heuristic count (sign characters on most coordinates and a non-character $\psi$ on one coordinate per index)
  still gives $\gg2^d=n/\tau_B$ good labels at small $c$, from binomial tails over coordinates.
- **Insert point.** Prop. R and Prop. G belong after CT §3 (comparison-traces.md, after eq. (7)) as "fixed-level
  consequences of (4)". Lemma R0 belongs in spread-label-model §2 as the reason pairing-type label graphs cannot
  meet the marked tests.
