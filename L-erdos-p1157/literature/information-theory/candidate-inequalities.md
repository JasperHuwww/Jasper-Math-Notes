# Candidate inequalities (Agent C)

Notation follows `ramsey/hidden-centres.md` §2 and `ramsey/sublist-centres.md` §§1–2. The cut norm $\nu(J)$ takes the
supremum over $|\alpha|,|\beta|\le1$ with full denominators. $\delta'$ is the deleted mass in full-denominator units,
$n^{-3}\sum_\tau(1-w_\tau)$. Thresholds are computed in `literature/experiments/check_deletion_accounting.py`.

---

## C0. CVaR / bathtub identity (exact deletion functional)

[VERIFIED LITERATURE] This is the bathtub principle (Lieb–Loss, *Analysis*, Thm 1.14) and the dual representation of CVaR
(Rockafellar–Uryasev 2000). For real integrable $X$ and $0<\delta<1$:
$$
  \sup\{\mathbb E[(1-w)X]:0\le w\le1,\ \mathbb E(1-w)=\delta\}=\int_0^\delta q_X(1-u)\,du=\delta\,\mathrm{CVaR}^{\uparrow}_\delta(X).
$$
The supremum is attained by deleting the top-$\delta$ quantile. SCV Lemma 3 (see `extractions.md` E1) is the same
statement for resilience.

**Use.** Every deletion charge in the local notes is linear in $1-w$. So the adversary's worst case is exactly
$\delta\,\mathrm{CVaR}^\uparrow_\delta$ of the **per-triangle charge**
$$\Gamma(\tau)=Q_\tau+\Psi_F(\tau),\qquad \Psi_F(\tau)=\mathbb E_z[F(a,z)\,2\chi(b,z)X_\tau(T_bz)].$$
Here $F$ is the first-term test weight of asymmetric-shifts (11). The current proof bounds $\Gamma\le1+.66$ pointwise,
which is the case $\mathrm{CVaR}=\sup$.

## C1. Per-triangle alignment: there is no cancellation between the two charges

[LOCAL PROOF] Averaging the comparison $LY_0\ge\chi X_\tau$ (hidden-centres §2) over the fresh probe gives
$$\mathbb E_z[\chi LY_0]=Q_\tau/2,$$
since $z=P_bp$ runs over $B_b$. Hence
$$
       Q_\tau\ \ge\ 2\,\mathbb E_z[\chi X_\tau(T_bz)]-\mathrm{err}_\tau,\qquad \mathbb E|\mathrm{err}|\to0. \tag{C1}
$$
So for a constant test, the upper-side removed baseline of a triangle is dominated by its own score, **with the same
sign**.

[COUNTEREXAMPLE TO PROPOSED INFERENCE] The proposal was that the joint law of (deleted score, deleted baseline) lets the
two deletion charges cancel. By (C1) they are positively aligned, so the adversary's top-$Q$ deletion is also the
worst-baseline deletion for constant tests. Any gain must come from the **non-constant** test $F(a,z)$, that is, from the
probe geometry and not from the joint law of the two charges.

## C2. Square-root resilience of cut-small kernels (new elementary lemma) and the deleted baseline

**Lemma S.** [LOCAL PROOF] Let $|J|\le1$ on a finite product probability space and $|\beta|\le1$. Then for every real
$\alpha$ with $|\alpha|\le1$:
$$
   |\mathbb E\,\alpha(i)J(i,j)\beta(j)|\ \le\ \|\alpha\|_2\sqrt{\nu(J)}\ \le\ \sqrt{\mathbb E|\alpha|\cdot\nu(J)} .
$$
*Proof.* Put $\gamma=J\beta$, so $|\gamma|\le1$. Then
$\|J\beta\|_2^2=\mathbb E_i\gamma(i)\,\mathbb E_jJ(i,j)\beta(j)\le\nu(J)$. Apply Cauchy–Schwarz and use $\alpha^2\le|\alpha|$. ∎

[EXPERIMENT] 8,000 brute-force tests in the script passed. Equality ratio 1 occurs, e.g. at full support with
$\nu=1$.

**Weighted form of sublist-centres (4).** [LOCAL PROOF, modulo sublist-centres §2] Rerun the proof of (4) with weights
$1-w_\tau$, using Lemma S at each pivot instead of the plain cut bound:
- at the pivot $(a,b)$ the deletion weight sits on the $s$ axis;
- at the pivot $(t,s)$ it sits on the $b$ axis;
- then apply Cauchy–Schwarz over pivots.

For every test $|T(a,z)|\le1$ this gives
$$
 2|\mathcal B_{1-w}|\le\sqrt{\delta'}\Big(\sqrt{\nu(f)}+\sqrt{\nu(h)}+\sqrt{\Lambda_X}
       +\tfrac12\big(\sqrt{\nu(g)}+\sqrt{\Lambda_Z}\big)\Big)+\frac{2B_Y}{n^3},
 \qquad \Lambda_X=\mathbb E_a1_I\lambda_X,\ \Lambda_Z=\mathbb E_t1_D\lambda_Z.                    \tag{C2}
$$
Compare the original (4): it gives $\Lambda$ with no factor $\sqrt{\delta'}$. Compare the asymmetric-shifts charge: it
is $\delta'$ with no $\Lambda$. (C2) interpolates between them. The **linear** terms vanish for arbitrary deletion
weights in both cases.

**Transfer to the first term of asymmetric-shifts (11).** [CONDITIONAL] The test there is
$$\Phi(a,z)=\mathbb E_u\big[|\nu-\xi_z|\,1_{\{g(a,z)=-s\}}\,\Pr(u\mid a)/p_-\big],$$
which is unbounded where the branch is rare. Truncate at level $M$ and use $|R|\le1-p_a$ on the truncated part, where
the mass of $\{p_-<2/M\}$ is $\le 7\cdot(2/M)$ by the hidden-centres (7) type bound. This gives a deletion charge
$$
   \le\ M\rho+\frac{28\,c_0\,\delta}{M}\ \Rightarrow\ \le 2\sqrt{28c_0\,\rho\,\delta},\qquad
   \rho\lesssim\tfrac12\sqrt{\delta}\,(\sqrt{\Lambda_X}+\tfrac12\sqrt{\Lambda_Z}),
$$
that is, a charge of order $\delta^{3/4}\Lambda^{1/4}$ instead of $.66\delta$. It is better only when
$\Lambda\lesssim1.5\cdot10^{-5}\delta$.

*Missing step:* a mass bound for rare branches, valid under the binned light law, with explicit constant $c_0$. The
claimed form is $\Pr(p_-<\lambda)\le7\lambda+o(1)$; check it against hidden-centres (7).

**Effect.** Even with deletion charge 0 and the unscaled constant, $\delta^*=1/3-c=149/3750$. With charge $K\sqrt{\delta\Lambda}$:
- $K\sqrt\Lambda=.01\Rightarrow\delta^*=.0378$;
- $K\sqrt\Lambda=.05\Rightarrow.0309$;
- break-even with the current .0239 near $K\sqrt\Lambda\approx.1$.

**Not a quarter route** (accounting-diagnosis §3).

## C3. Quantitative sublist bound (the real target for the quarter)

[CONDITIONAL] Keep the cutoff $\lambda$ in `sublist-centres.md` §3 fixed instead of sending it to 0. The first term costs
$(1+\xi)\beta_{\mathcal L}/\lambda$ and the omitted probes cost $2(1+\xi)7\lambda$, where
$$\beta_{\mathcal L}=\mathbb E_{a,z}|\mathbb E[2\chi X_\tau\mid a,z]|$$
on the conditioned list law. Optimizing at $\lambda=\sqrt{\beta/14}$ gives
$$
  \mathbb E_{\mathcal L}Q\ \le\ 2(1+\xi)\sqrt{14\,\beta_{\mathcal L}}+2.82\sqrt{\theta_{\mathcal L}}+o(1),
  \qquad 2(1+\xi)\sqrt{14}=9.5786\ (\xi=7/25).                                  \tag{C3}
$$
By sublist-centres (4) (or (C2) with $w$ the list indicator):
$$\beta_{\mathcal L}\le\varepsilon_0^{-1}d_{\mathcal L}^{-1}\Big(\Lambda_X+\tfrac12\Lambda_Z\Big)+o(1),$$
where $d_{\mathcal L}$ is the list density and $\varepsilon_0$ the probability of the "unrewarded message and light row"
event in posterior-probes (4)–(5).

**Quarter consequence.** Take the retained list from cycle-transport / cycle-surplus §5: after an arbitrary quarter
deletion, a positive mass $\ge 9/186800$ has $Q\ge4\rho/35$. If its $\beta_{\mathcal L}<(4\rho/35/9.5786)^2\approx1.42\cdot10^{-4}\rho^2$,
then (C3) forces $\theta_{\mathcal L}$ bounded below, so the retained multiplicity exceeds $Cv_*^\beta$.

This is the quantitative form of sublist-centres (3). Either quarter deletion gives a polynomial tail, or the retained
high-score list carries mean input-product cut norm $\ge\Lambda_0>0$ with an explicit $\Lambda_0$ that depends on
$\varepsilon_0$.

*Missing steps:*
- (i) an explicit lower bound on $\varepsilon_0$ in posterior-probes (4)–(5);
- (ii) confirming that the conditioned law inflates $\beta$ only by $1/\varepsilon_0$, since $|\mathbb E[2\chi X\mid a,z]|$
  depends on $a$ only through the unchanged row law.

The point of an explicit $\Lambda_0$: it converts the qualitative dichotomy in arm-energy §5 into one with a fixed
threshold, so the structural side can use a **fixed** head norm.

## C4. Variance (resilience) version of the lower side

[LOCAL PROOF, trivial] For any $0\le w\le1$ with $\mathbb E w=p$:
$$\mathbb E[wQ]\ge p\,\mathbb E Q-\sigma_Q\sqrt{p(1-p)}.$$
At $p=3/4$ and $\mathbb EQ=1/3$ this beats the sharp cycle bound $1/12$ iff $\sigma_Q<.385$. Then the quarter would
follow from a **proportional** upper bound with $c<1/3-\dots$.

[OPEN] No upper bound on $\mathrm{Var}(Q)$ or on $\mathrm{CVaR}^\uparrow_{1/4}(Q)$ is available unconditionally. The
needed quantity is $\mathrm{CVaR}^\uparrow_{1/4}(Q)+\kappa'<.4525$. Centre-split (3a) gives $\sum Q^2$ on
$\{D_4m<c\}$, which is spectral. Record this as the second precise unconditional target.

## C5. What would make the upper side fully proportional (C1-type "resilient baseline")

[OPEN, precise missing step] One would need hidden-centres (3) for the **weighted** list:
$$|B_w(a,z)|\le(D^w_a+D'^w_z)/2,$$
with the biases recomputed in the weighted law, together with the activation bounds (5)/(6) for the weighted posterior.
The latter hold, since they are uniform over message subfamilies. The former fails as written, because the proof of (3)
replaces $H(b,t)$ and $1-F(a,b)$ by $1/2$ using **separation of weights between $b$ and $t$**, and an arbitrary
$w(a,b,t)$ couples them.

By (C2) the linear terms are fine. The obstruction is exactly the two mixed terms, i.e. the input products $U_a$,
$U'_t$. Proportionality would give $\delta^*=149/2649$, which is still below a quarter.
