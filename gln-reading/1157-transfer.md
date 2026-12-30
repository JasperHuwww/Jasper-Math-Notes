# Two finite tests suggested by the GL(n) reading

2026-12-30 · [Source map](README.md) · [Round 5](../L-erdos-p1157/literature/round5/HANDOVER.md)

**Status.** The source statements below are separate from the two hand deductions. The latter are provisional and have no claimed priority. Both tests are finite. Neither takes an RH, automorphy or Langlands assumption.

## 1. BES(7,4) | How well can a short label predict a shadow column?

**Source idea.** [Frozen.refParent](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bd12c16cc50d275f1e40ddb2d9197921e2ff4437/lean/ResearchSupport/DeltaGln/FrozenAudit.lean#L63-L78) divides each squared sum by the actual fibre size. [Automorphic.Family.parseval](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bd12c16cc50d275f1e40ddb2d9197921e2ff4437/lean/Migrated/constantterm/gln/GaussianModel/RankTwo/Automorphic/CharacterFamilies/Parseval.lean#L25-L36) obtains a squared norm identity from orthogonality restricted to the active finite set. In place of residue classes use the fibres of an arbitrary observation, retaining the diagonal exactly. The additional sign in the estimate below comes from the local four-block exclusion.

**Inputs.** Let \(S\) be the symmetric zero-diagonal pair shadow of a linear triple system on \(n\) vertices. Write \(N_4\) for the number of unordered four-block sets spanning at most seven points. Set \(F_i(x)=S_{ix}\), \(d_i=\mathbb E_x F_i\), \(c_{ij}=\mathbb E_x F_iF_j\) with uniform \(x\). Choose \(I\sim\pi\) independently of \(x\), and \(d=\mathbb E d_I\). The identity [weighted shadow (6)](../L-erdos-p1157/weighted-shadow.md) reads
\[
 3c_{ij}=d_i+d_j-W_{ij}+Q_{ij},\qquad W=U+B\ge0 .
\]
Here \(Q\) is the fraction of common neighbours where both opposite crosses occur. On the diagonal \(W_{ii}=0,\ Q_{ii}=d_i\). For \(i\ne j\), \(Q_{ij}=0\) in a free system. Indeed a common neighbour \(x\) gives blocks \(ixu,jxv\). If they coincide both crosses vanish. Otherwise a double cross supplies two additional blocks on \(ju,iv\). The four are distinct by linearity and the disjointness of the two cross pairs, and they use at most two new points.

**Deduction A.** A label \(Y\) may be a randomized function of \(I\), chosen after seeing the entire table but conditionally independent of the test row \(x\) given \(I\). Let \(p_y=\Pr(Y=y)>0\) over the used labels, \(u_y(i)=\Pr(I=i\mid Y=y)\), and let
\[
 L=\mathbb E_{I,Y,x}\left(F_I(x)-\sum_i u_Y(i)F_i(x)\right)^2,\quad
 T=\sum_y p_y\sum_i u_y(i)^2 d_i,\quad
 H_{ij}=\sum_y p_y u_y(i)u_y(j).
\]
Then
\[
 \boxed{3L=d-T+\sum_{ij} H_{ij}W_{ij}
                   -\sum_{i\ne j}H_{ij}Q_{ij}.}                 \tag{1}
\]
Indeed \(L=d-\sum H_{ij}c_{ij}\) by conditional projection, and both marginals of \(H\) are \(\pi\). Substitution proves (1). For a deterministic partition this is exactly the projection using denominator \(p_y\) on each class. It is the *minimum* squared loss of any predictor using only \((x,Y)\). Its value can be bounded above with any explicit predictor.

**Consequences.**

* For \(N_4=0\), \(3L\ge d-T\). If all \(d_i=d>0\) on the support, the best probability of decoding \(I\) from \(Y\) is at least \(T/d\ge1-3L/d\), since \(\max_i u_y(i)\ge\sum_i u_y(i)^2\).
* For uniform \(I\) on \(m\) columns and at most \(t\) labels, \(T\le t\max_i d_i/m\). This uses \(p_yu_y(i)\le1/m\). Equal degrees and a deterministic partition into exactly \(t\) nonempty parts give \(T=dt/m\), even for highly unequal fibres. In particular any \(t=o(m)\) encoder in a free equal-degree system pays \(L\ge d/3-o(d)\).
* For uniform \(I\) on \(m\) columns and \(t\) equal-sized deterministic parts, \(\max H_{ij}=t/m^2\). Each double cross is indexed by \((i,j,x)\) inside its witness, with at most \(7^3\) choices per four-set. Thus \(\sum_{i\ne j} Q_{ij}\le343N_4/n\). If a predictor has loss at most \(\ell\), then
\[
 N_4\ \ge\ \frac{nm^2}{343t}\,[d(1-t/m)-3\ell]_+ .               \tag{2}
\]
For \(m\asymp n\) and fixed \(t\) a fixed positive bracket gives cubic count. In fact **no degree regularity is needed in (2)**. For balanced classes \(T=(t/m^2)\sum_i d_i=td/m\), with \(d\) the list mean. More generally, if every class has size at least \(s\), then \(T\le d/s\) and \(\max H_{ij}\le 1/(ms)\). This yields \(N_4\ge nms[d(1-1/s)-3\ell]_+/343\). A logarithmic list by itself gives a much smaller count. The factor \(t\) in (2) cannot be discarded by treating the posterior pair as an independent pair.

**Check on the current reduction.** In [extreme transfer §5](../L-erdos-p1157/extreme-transfer.md), \(m=\Theta(\log n)\), \(P=d/m,\ a=d(2m+1)/(3m)\). Hence \(\kappa=d-3a/2+P/2=0\). Since \(\mathbb E_{\pi\times\pi}W=2\kappa\), the nonnegative \(W\) vanishes everywhere on the sampled support. Conditional on the free construction, every deterministic partition into \(t\) parts attains **exactly** \(L=d(1-t/m)/3\). Relative to the one-class predictor the gain is \(d(t-1)/(3m)\). This holds for partitions chosen adaptively from the table. The calculation explains why compressing this strip using only column labels cannot force a contradiction. A useful next test is a partition of a *different*, linearly large set of columns coming from their incidences with the surrounding system. It must beat (2)'s threshold. No such partition follows from the moment assumptions. Allowing the label itself to see \(x\) invalidates (1).

## 2. Ramsey | Three different dense sets with very sparse joint support

**Source idea.** [URep.Irreducible.average, schur and schur_ne](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bd12c16cc50d275f1e40ddb2d9197921e2ff4437/lean/Migrated/constantterm/gln/GaussianModel/Foundations/Zeros/HarmonicAnalysis/SchurOrthogonality.lean#L107-L141) separate the scalar trace from a matrix coefficient and retain a factor \(1/\dim\) under Haar averaging. [twistedOrth](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bd12c16cc50d275f1e40ddb2d9197921e2ff4437/lean/ResearchSupport/DeltaGln/RatParameters.lean#L27-L31) illustrates why the one-dimensional part needs separate treatment. Below the group is finite and counting measure is normalized.

**Deduction B.** Conditional on a fixed private state take a finite group \(G\), independent uniform \(X,Y\), independent \(T\sim\nu\), and \(Z=(XY)^{-1}T\). The three readings are pairwise independent, by fixing \(T\) and either input. For unitary irreducibles \(\rho\) of dimension \(d_\rho\) set
\[
 \beta(\nu)=\max_{\rho\ne1}\frac{\|\mathbb E_\nu \rho(T)\|_{\rm op}}{\sqrt{d_\rho}}
\]
with empty maximum zero. For sets of marginal masses \(a,b,c\),
\[
 \left|\Pr[X\in A,Y\in B,Z\in C]-abc\right|
 \le\beta(\nu)\sqrt{a(1-a)b(1-b)c(1-c)} .                       \tag{3}
\]

**Proof.** Centre the three indicators to \(f,g,h\). Pairwise independence kills every mixed term of degree one or two. The remaining term is \(\mathbb E_\nu (f*g*h)(T)\) for normalized convolution in the displayed order. With \(\widehat f(\rho)=\mathbb E_x f(x)\rho(x)\), Fourier inversion gives the sum of
\[
 d_\rho\,\operatorname{tr}\big(\widehat f(\rho)\widehat g(\rho)
           \widehat h(\rho)\,\mathbb E_\nu\rho(T)^*\big)
\]
over nontrivial \(\rho\). Bound each trace by the product of the three Hilbert–Schmidt norms and the last operator norm. Absorb \(\sqrt{d_\rho}\) into each of the first three norms. The residual factor is at most \(\beta\). Sum by Cauchy–Schwarz and \(\ell^\infty\le\ell^2\), then use finite-group Plancherel on each factor. This proves (3). A large degree controls only its own summand. A parity character can still carry the whole obstruction.

**A genuinely sparse instance.** For odd primes \(p\to\infty\) use the additive group \(\mathbb F_p^2\), with \(T=(u,u^2)\) for uniform \(u\). Nonzero linear characters have mean zero on this graph if the quadratic coefficient is zero, and absolute mean \(p^{-1/2}\) otherwise. Indeed in the squared modulus put \(u=v+w\). Summation in \(v\) kills all \(w\ne0\) because \(2\) is invertible. Thus \(\beta=p^{-1/2}\) while the support of \((X,Y,Z)\) occupies only \(1/p\) of the cube. For all three masses at least \(\xi>0\), once \(\beta\le\xi^{3/2}/2\) the joint hit is at least \(\xi^3/2\). The same holds for tests valued in \([0,1]\) by the identical variance bound.

**Dictionary for [local sails §7](../L-erdos-p1157/ramsey/local-sails.md).** Require this bound uniformly over the tested Fano triples and private states at each fixed cutoff, with \(\beta=o(1)\). The asymptotic proof may discard an initial segment separately for each fixed \(\xi\). This differs from a positive lower bound at every scale for each finite alphabet. There is no full-support claim on powers of a fixed defective law.

There is a simultaneous reading model. At each base point, give every unordered triple of incident lines an independent copy of the construction in a fixed order. A line reads its component from every copy containing it. Any tested triple shares just one whole copy. All its remaining components have product law by pairwise independence and independence across copies. Integrating out those components leaves three separate \([0,1]\)-valued tests, so (3) still applies without a factor for the number of lines. All probabilities in the example are rational and can be realized by uniform finite fibres. Separate deterministic outputs preserve the estimate. A fixed parity constraint instead has \(\beta=1\) and can make three half-sets incompatible.

This addresses only the reading-law input of §7. A given colouring must still let two endpoint readings and private states determine the colour and the third private state. It does not give the four-wise independence used to remove that last condition in §9. Compare the complementary [positive refresh criterion](../L-erdos-p1157/literature/round5/03-correlations.md) for arbitrarily long words.

**Numerical spot checks of these deductions only.** With uniform columns, (1) had unnormalized residual below \(3\cdot10^{-14}\) both on the Pasch \(012,034,135,245\) with labels \(011010\) and on the disjoint triples \(012,345,678\) with labels \(001111111\). The Pasch had 24 ordered off-diagonal double crosses. On the quadratic graph over \(\mathbb F_7\) the largest absolute nontrivial character average was \(0.3779644730092321\), within \(5\cdot10^{-15}\) of \(1/\sqrt7\). These checks concern the normalization only.
