# Arbitrary output dimension for polynomial Latin tables over growing fields

[PROOF mod LIT and the earlier local analytic lemmas, provisional hand proof.] The exceptional directions in [scalar offsets](scalar-polynomial-latin.md) can be kept simultaneously in every output dimension, using [one subgroup direction](one-subgroup.md) and [varying quotients](quotient-latin.md). Neither the dimensions nor the number of coefficient relations need to stay fixed.

## 1. Statement

Fix an odd prime $p$, degree bound $D$ and $\delta>0$. Let $Q=p^h$ tend to infinity, $V=\mathbb F_Q^r$ for arbitrary $r\ge1$, and $Z$ any finite $\mathbb F_p$-space. Take any $b\ge0$, any polynomial map $P:V^2\to\mathbb F_Q^b$ of total degree at most $D$ in each **output component** and any $\mathbb F_p$-linear $T:\mathbb F_Q^b\to Z$. Put $C=TP$. On the Latin table of order $n=|V||Z|$ with rule
$$
          (i,u)\star(k,v)=(i-k,u-v-C(i,k)),                         \tag{1}
$$
every mark of density at least $\delta$ contains $\Omega_{p,D,\delta}(n^3)$ four-sets on exactly seven points with any one prescribed pivot. The constants are uniform in $r,b,Z,T,P$. This includes the natural vector-valued polynomial case $Z=\mathbb F_Q^b$, $T=1$.

The conclusion extends to aligned portions of partial Latin tables as in [polynomial Latin §5](polynomial-latin.md) with the fixed density, order comparison and one diffuse projection hypotheses there. For an arbitrary covering of the marked triples by finitely many colours, one colour has the same conclusion with the appropriately decreased density. No joint constraints on the number of permitted colours and the dimensions are imposed beyond fixing the number of colours.

## 2. Spectral dichotomy at each character

Fix $q\in V$. Each character $\chi$ of $Z$ composed with $T$ has the form
$$
                 z\longmapsto e_p(\operatorname{Tr}(\alpha\cdot z))
$$
for some $\alpha\in\mathbb F_Q^b$. This uses the nondegenerate absolute trace pairing, even when $p\mid h$. Thus
$$
          \chi(D_q(x,y))=e_p(\operatorname{Tr} B(x,y)),\qquad
          B(x,y)=\alpha\cdot(P(y,q-x)-P(x,q-y)).
$$
Discard terms in one variable only, which multiply the rows and columns by phases. Combine all mixed terms of $B$ with exponents $p^a E$ for the same reduced $E$, by the inverse Frobenius sum of [scalar offsets (2)](scalar-polynomial-latin.md). There are two possibilities.

* Every mixed coefficient cancels. The character matrix is then separated. By (1) of [varying quotients](quotient-latin.md), $\chi\in J_q^\perp$.
* Some mixed coefficient survives. With $s\le D$ its maximum digit weight and $B_0=\lfloor\log_p D\rfloor$, the derivative proof of scalar offsets §3 gives
$$
               \|K_{q,\chi}\|_{\rm op}
                  \le \left((s-1)p^{2B_0}/Q\right)^{1/(3\cdot2^s)} .
$$
Here $s\ge2$ in this branch, which is empty if $D<2$. The proof uses the reduced monomials after all coefficient cancellations. It does not need a bound on the number of original polynomials combined.

Thus the norm outside $J_q^\perp$ tends uniformly to zero for **all** $q,\chi$. No union bound over the dual group or over projected positions is involved. Condition (2) of varying quotients holds with $L=0$. The difference degree of $C$ is at most $D$ by additivity of $T$, so that proof applies at the output pivot. Solving the Latin equation for either other pivot uses signed permutations of central entries and an invertible linear substitution on the two projected arguments. The resulting signed offset has the same description, with signs incorporated in $T$. This proves §1. The proof uses the three-direction inverse input [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2) and the $U^4$ input [Tao–Ziegler, Theorem 1.11](https://arxiv.org/pdf/1101.1469#page=4), as detailed in varying quotients.

## 3. A varying exceptional line

Take $r=1$, $Z=\mathbb F_Q^2$ and
$$
                    C(i,k)=(i^2k,i^2k^2).
$$
A direct subtraction from the two values at zero gives
$$
 D_q(i,j)-d_{(j,q-j)}+d_{(i,q-i)}=(1,2q)(i^2j-ij^2).
$$
The values $i^2j-ij^2$ span the additive field, since adding the values at $i=\pm1$ gives $2j$. Thus $J_q=\mathbb F_Q(1,2q)$ and every $q$ has exactly $Q$ separated characters, all of norm one. The exceptional line changes at every sum. A quotient reading can be taken as
$$
              (w_2-d_{s,2})-2q(w_1-d_{s,1}) .
$$
These are precisely equal at the two crosses. The first spectral hypothesis [polynomial Latin (3)](polynomial-latin.md) fails for every fixed cutoff less than one. The example is not isotopic to a group, by the first-coordinate associator from scalar offsets §5.

## 4. Limits

This treats an explicit family of full tables and aligned partial tables. For a sequence with fixed base field and growing vector dimensions, low-rank scalar forms can have norms bounded away from zero without being separated. In particular (2) of varying quotients need not hold on the universal exterior-square models over a fixed field. The passage to growing fields uses a bounded ordinary degree in those field coordinates. An arbitrary $\mathbb F_p$-polynomial in the digits does not have such a bound. No dense chart extraction or unrestricted BES assertion follows.

## 5. Checks

[Finite checker](code/check_codex_quotient_latin.py) tested 20,412 true sum displacements for §3 over the fields of orders 9 and 27. The corrected quotient readings always agreed. There were 18,054 raw representative mismatches, 18,088 failures when omitting the correction $d_s$ and 17,348 failures for slope $q$ in place of $2q$. All 810 separated-character occurrences agreed with the stated lines. The checker also tested 200 target-direction comparisons and 6,050 partner changes from [varying quotients §§3–4](quotient-latin.md). These are local arithmetic tests only.
