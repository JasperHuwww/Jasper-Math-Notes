# Paper extractions (10-point format), Agent C

Sources were read from the arXiv PDFs with text extraction, 2026-12-29, unless marked otherwise. The ten points are:
(1) reference; (2) exact result; (3) hypotheses; (4) mechanism; (5) local objects; (6) available hypotheses;
(7) missing hypotheses; (8) candidate transfer; (9) attempt or obstruction; (10) next step.

---

## E1. Steinhardt–Charikar–Valiant, *Resilience: a criterion for learning in the presence of arbitrary outliers*

1. arXiv 1703.04940 (ITCS 2018 full version).
2. [VERIFIED LITERATURE]
   - **Def 1:** $p$ is $(\sigma,\epsilon)$-resilient around $\mu$ if $\|\mathbb E[x-\mu\mid E]\|\le\sigma$ for every
     event of probability $\ge1-\epsilon$.
   - **Lemma 3:** for the mean $\mu$, resilience is equivalent to
     $\mathbb E[\langle x-\mu,v\rangle\mid\text{upper }\epsilon\text{-tail}]\le\frac{1-\epsilon}{\epsilon}\sigma$ for all
     dual-unit $v$. This is a CVaR condition.
   - Bounded variance $\sigma_0^2$ gives $(O(\sigma_0\sqrt\epsilon),\epsilon)$-resilience for $\epsilon<1/2$ (§1.3).
   - **Thm 5:** $(\sigma,1/2)$-resilience in a $\gamma$-strongly convex norm yields a half-size core with variance
     $\le288\sigma^2/\gamma$.
3. Hypotheses: a norm, a population or finite set, and either bounded moments or a strongly convex norm (Thm 5).
4. Mechanism: deletion of mass $\epsilon$ is a linear functional of the deletion weights. The worst case is the tail
   quantile (Lemma 3). Cauchy–Schwarz against the variance gives $\sqrt\epsilon$.
5. Local objects: the per-triangle charges $Q_\tau$ and $\Psi_F(\tau)$ (`candidate-inequalities.md` C0), and the
   deletion weights $1-w_\tau$.
6. Available locally:
   - lower-resilience of $Q$ (cycle-surplus (5));
   - resilience of the posterior bias $\nu$ over all events (hidden-centres (6));
   - $|Q|\le2$.
7. Missing: any upper-tail or variance bound for $Q$ or $\Psi_F$ under the arbitrary-deletion adversary.
8. Transfer: Lemma 3 becomes the CVaR identity C0. The variance form is C4. The kernel version is Lemma S (C2), which is
   resilience of the functional $\alpha\mapsto\langle\alpha,J\beta\rangle$ with "variance" $\nu(J)$.
9. Obstruction: the lower side is already sharp at $p\ge3/4$ (accounting-diagnosis §2). On the upper side, resilience
   cannot remove the unscaled constant .2936. [COUNTEREXAMPLE TO PROPOSED INFERENCE] "resilience ⇒ quarter".
10. Next: use Lemma S quantitatively (C2/C3). Do not pursue variance bounds for $Q$ unless a spectral input is accepted.

## E2. CVaR duality / bathtub principle

1. Rockafellar–Uryasev, *Optimization of conditional value-at-risk*, J. Risk 2 (2000). Lieb–Loss, *Analysis*, Thm 1.14
   (bathtub). [Standard results, not re-read for this note; the identity is proved inline in C0.]
2. [VERIFIED LITERATURE] The identity
   $$\sup_{0\le w\le1,\ \mathbb Ew=p}\mathbb E[wX]=p\,\mathrm{CVaR}^\uparrow_p(X)=\min_t\{pt+\mathbb E(X-t)_+\}.$$
3. Integrable real $X$, and a non-atomic space (or fractional weights).
4. LP duality: the dual variable $t$ is the $p$-quantile.
5. Deleted score and deleted baseline.
6. Fractional weights are allowed locally ($0\le w\le1$).
7. None for the identity. Its usefulness needs tail information on the charge.
8. It gives the exact deletion functional $\delta\,\mathrm{CVaR}^\uparrow_\delta(\Gamma)$.
9. With $\Gamma\le1.66$ pointwise it reproduces the current coefficient. Nothing better without tail data.
10. If anyone proves a tail bound for $Q$ (e.g. spectral), insert it here.

## E3. Polyanskiy–Wu, *Strong data-processing inequalities for channels and Bayesian networks*

1. arXiv 1508.06025 (v4, 2016).
2. [VERIFIED LITERATURE]
   - **Thm 1:** $\eta_f\le\eta_{TV}$.
   - **Thm 2:** $\eta_{\chi^2}\le\eta_f$ for $f\in C^2$ with $f''(1)>0$.
   - **Thm 3:** $\eta_{\chi^2}(P_{Y|X})=\eta_{KL}(P_{Y|X})$ (channel supremum).
   - **Thm 4:** $\eta_{KL}(P_{Y|X},P_X)=\sup I(U;Y)/I(U;X)$ over $U\to X\to Y$.
   - **Thm 5 / Cor 6–7:** network contraction via percolation.
   - **Thm 21:** for binary-input channels, $\eta$ lies within a factor 2 of $H^2(P,Q)$.
3. Markov chains and Polish spaces.
4. Maximal correlation (Sarmanov, eq. (9)). Evans–Schulman peeling for networks.
5. The local "entropy contraction factor $\gamma$" for every tilt of the original posterior (posterior-probes (3)–(5)) is
   an input-dependent $\eta_{KL}$ bound of Thm 4 type, with $U$ the tilt label.
6. Local: a light posterior with small atoms and binned row statistics.
7. A product or network structure would be needed for Thm 5. The local channel $a\to(b,c)$ is a single channel.
8. Thm 3 shows that replacing KL by χ² cannot improve the **worst-case** factor. Input-dependent $\eta_{\chi^2}(P_X)$
   can be strictly smaller than $\eta_{KL}(P_X)$ (eq. (10)), but this acts on the $\sqrt\gamma$ factor only.
9. It affects only $\beta(\delta)$ (accounting-diagnosis §4).
10. Low priority for the Ramsey session.

## E4. Raginsky, *Strong data processing inequalities and Φ-Sobolev inequalities for discrete channels*

1. arXiv 1411.3575 (v4, 2016), IEEE Trans. IT 62 (2016).
2. [VERIFIED LITERATURE]
   - **Thm 3.1:** $\eta\le$ Dobrushin coefficient.
   - **Thm 3.3:** $\eta_\Phi(\mu,K)\ge S_2(\mu,K)$ (maximal correlation squared).
   - **Thm 3.8:** a transport inequality $W_1(\nu,\mu)\le\sqrt{2cD(\nu\|\mu)}$ gives $\eta(\mu,K)\le2c\,\mathbb E\delta^2(a(\cdot,Y))$.
   - **Thms 3.9–3.10:** tensorization.
   - **Thm 4.1:** SDPI implies Φ-Sobolev.
3. Finite alphabets and admissible pairs $(\mu,K)$.
4. Local Taylor expansion of $\Phi$ (lower bound). Bobkov–Götze duality (upper bound).
5. The tilt contraction $\gamma$, and the binary branch tilt of row-tilts §3.
6. Small atoms and bounded densities.
7. A transport inequality for the light posterior law in a metric adapted to the probe.
8. Thm 3.8 could bound $\gamma$ by an oscillation of the likelihood ratio. It acts on β only.
9. No effect on $\delta^*$.
10. None for now.

## E5. Pinsker refinements and the joint range of f-divergences

1. Reid–Williamson, *Information, divergence and risk for binary experiments*, arXiv 0901.0356 (JMLR 2011).
   - Fedotov–Harremoës–Topsøe, IEEE IT 49 (2003).
   - Vajda (1970).
   - Gilardoni (2006/2010).
   - Harremoës–Vajda, joint range (2011; cited in PW §2.2).
   - Ordentlich–Weinberger, *A distribution dependent refinement of Pinsker's inequality* (ISIT 2004 / IEEE IT 2005;
     verified by web search only).
2. [VERIFIED LITERATURE]
   - **RW Thm 28:** tight lower bounds of $I_f$ in terms of $V$, including the explicit best Pinsker curve.
   - RW Appendix D: $KL\ge V^2/2+V^4/36$ (Kullback), Topsøe's $+V^6/270$, Vajda's
     $\log\frac{2+V}{2-V}-\frac{2V}{2+V}$, and the FHT parametric curve, RW eq. (84).
   - **OW:** $D(P\|Q)\ge\frac{\varphi(\pi_Q)}{4}V^2$, with $\varphi(\pi)=\frac1{1-2\pi}\log\frac{1-\pi}\pi$, $\varphi(1/2)=2$,
     and this factor is best possible in terms of $Q$.
3. Any $P,Q$, with $V$ the $L^1$ distance.
4. Weighted integral representation of $I_f$ over primitive (narrowband) divergences.
5. The output-divergence step "squared change of mean divided by four" (median-tilts §4, asymmetric-shifts §4,
   sublist-centres §3).
6. The output is ternary $\{0,\pm2\}$ with activation $1/2+o(1)$, and the change $\Delta\to0$.
7. Nothing is missing for applicability. The only issue is that the gain is higher order.
8. OW: a biased active output law gains the factor $\varphi(\pi)/2$, e.g. 1.04 at $\pi=1/3$. Higher-order Pinsker terms
   are $O(\Delta^4)$.
9. Pinsker is locally sharp at symmetric output. Gains of at most about 2% on the coefficient 2.967, affecting β only.
10. Not worth implementing unless β constants matter for a downstream count.

## E6. Donsker–Varadhan / Gibbs variational principle

1. Donsker–Varadhan (1975). Csiszár (1975). Standard: $\log\mathbb E_Qe^f=\sup_P\{\mathbb E_Pf-D(P\|Q)\}$.
2. [VERIFIED LITERATURE] The variational formula, and the transportation-cost form
   $\mathbb E_Pf-\mathbb E_Qf\le\sqrt{2\sigma^2D(P\|Q)}$ for $\sigma$-subgaussian $f$.
3. Integrability of $e^f$.
4. Convex duality.
5. The information cost $\theta\log v_*$ of a retained weighted law against the uniform product (median-tilts §4: the
   density $n^3m_w/l$).
6. Bounded scores.
7. Subgaussianity of $Q$ under the product law. Locally $Q$ is bounded, so DV gives $|\mathbb E_PQ-\mathbb E_QQ|\le\sqrt{2D}$.
   Here $D\approx\theta\log v_*\to\infty$, so the bound is useless at polynomial multiplicity. This is why the local
   proofs route the information through a **probe** and a binary tilt, normalizing by $\log v_*$.
8. None beyond what is used.
9. [LOCAL PROOF of the obstruction] A direct DV comparison loses a factor $\sqrt{\log v_*}$.
10. None.

## E7. Robust statistics under contamination (Huber; Diakonikolas–Kane "stability")

1. Huber (1964). Diakonikolas–Kamath–Kane–Li–Moitra–Stewart (2016); DK survey (2019). [Not re-read from primary source in
   this round; recalled.]
2. A set is $(\epsilon,\delta)$-stable if every $(1-\epsilon)$-subset has mean within δ and second moment within δ of
   the identity. For bounded covariance this holds with $\delta=O(\sqrt\epsilon)$.
3. Bounded covariance.
4. Filtering by spectral outliers.
5. Same objects as in E1.
6. As E1.
7. The local adversary is not a contamination model. It deletes and does not add, and the score must be **lower**-bounded
   on survivors. This is "resilience from below", which cycle-surplus (5) already provides.
8. None beyond E1.
9. Same obstruction as in E1.
10. None.
