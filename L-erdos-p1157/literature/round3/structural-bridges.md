# Structural bridges beyond scalar optimisation (round 3, Agent E)

Scope: structural improvements to the conditional quarter-deletion theorem
([minority refinement §5](../../ramsey/minority-refinement.md), item 637), and to its inputs.
Records read: ramsey/progress.md through **item 650**; minority-refinement, minority-cuts,
label-cycles, cycle-bias, active-six-cycles, common-cuts, common-cut-rates, opposite-cuts §4,
rare-strips §1. Items 642–650 (rare strips, ordered conflicts, weighted boundary) do not touch
the quarter-deletion chain, so nothing below duplicates them.
Verification: [agentE/check_structural_bridges.py](agentE/check_structural_bridges.py)
(stdlib, exact `Fraction`s, 38 checks, about 3 s). Its output is in `agentE/check_output.txt`.

All Codex inputs are **provisional hand proofs** (label cycles (1), (9), (13); cycle bias (12)–(13);
minority refinement §§2–5; the arc-law and rotation identities of cycle bias §2). A result marked
[PROVED LOCALLY] is proved here *relative to those inputs*. Notation follows the Codex files:
$f_4(d)=d(4-d)/(4+d)$, $g_4=d-f_4$, $\Delta(\rho)=g_4(\rho/3)=2\rho^2/(36+3\rho)$, $b=2.867\sqrt\gamma$.

## 0. Summary

| # | result | class | changes |
|---|---|---|---|
| H | Parity charge $H_j\le\pi_j+\tfrac32\mathbb E D(1-q_j)$ (was coefficient 2). Retained score $\ge 1/3-e+h/3$ (was $h/4$). In minority refinement (1), $r^2\le12g_0$ (was $16g_0$), so the margin goes from $3\cdot10^{-7}$ to $4\cdot10^{-7}$ | PROVED LOCALLY | constants |
| Br | **Reverse-rectangle bridge.** In §5 the reversed rectangle $L\times B$ and the two $J$-rectangles also survive within the *same* $2\mu+r^2$ budget, and the first inequality of label cycles (1) on any of them caps the probe charge of both squares. Main term $2t^2\to t(2-t)$ ($\times1.58$). At $\gamma=1/120000$ the bound becomes $>.00171$ (was $>.001$). The bound $>1/1000$ now holds up to $\gamma=1/86000$ | CONDITIONAL (Codex inputs) | constants only; γ-ceiling unchanged |
| D | **Score/skew decorrelation criterion.** For the canonical polynomial excess $\varepsilon=(1-T/m)_+$: $e'(c'+f_4(\rho'))\ge .18838-b-o(1)$. If the excess is score-neutral and skew-neutral, then the original excess exceeds $1/4$, so **arbitrary quarter deletion holds** for $\gamma<1/134261$ | CONDITIONAL (on two neutrality hypotheses about the original list) | scope: a new route to the central objective |
| L | Lorentz refinement of label cycles (9): the probe cost is at most $\int_0^1C^*f_4'$, between $\tfrac35\bar C$ and $f_4(\bar C)$ | PROVED LOCALLY | none unless profiles spread |
| X | Label-cycle exponent $\rho^4/3200$: derivation and sharp constant $\rho^4/(2.0549(36+3\rho)^2)$ ($\le\rho^4/3126$). The power 4 is the ceiling of the label-cycle relaxation (concentrated-profile extremiser) | PROVED LOCALLY / RELAXATION OBSTRUCTION | — |
| R | Arbitrary deletion at fraction $e$ $\iff$ original excess $E_0(T)>e$. The path hypothesis holds exactly for excess that a small-$h$ quarter deletion can remove | PROVED LOCALLY (elementary) | reformulation |
| O | Large-$h$ branch: label-list certificates give at most $\tfrac{18}{25}\bar q<1/4$. The two-branch strategy leaves the window $h\in(\approx3\cdot10^{-5},\ .1349)$ uncovered even with idealised constants. Active six-cycles and rare strips enter only through scores | RELAXATION OBSTRUCTION | verdict: not derivable |
| J | Joint score/multiplicity control through activation cap ($Q\le7/9$ below $\epsilon v_*$) is exactly neutral in the linear certificate | RELAXATION OBSTRUCTION | — |

## 1. Lemma H: a sharper parity charge between $h$ and retained scores (priority 1)

**Statement.** Use the half regime with $N=o(n^3)$, any fractional omissions $0\le D\le1$, and orientation $j\in\{X,Z\}$. Let $\pi_j$ be the monochromatic-cycle probability and $q_j(\tau)$ the conditional cyclic agreement probability. Then
$$
   H_j\le\pi_j+\tfrac32\,\mathbb E_\tau D_\tau(1-q_j(\tau))+o(1).
$$
The previous bound ([common cut rates §6](../../ramsey/common-cut-rates.md), [minority refinement §4](../../ramsey/minority-refinement.md)) had coefficient 2.

**Proof.** On each directed cycle the three agreement indicators sum to $1+2\cdot1_{\rm mono}$ (cycle bias §3.2). A non-monochromatic cycle therefore has exactly one agreeing arc $k$ and two failing arcs $i,l$. For $D\in[0,1]$,
$$D_kD_i+D_kD_l+D_iD_l\le D_i+D_l+D_iD_l\le\tfrac32(D_i+D_l),$$
since $D_iD_l\le\min(D_i,D_l)$. On a monochromatic cycle bound the sum of the three consecutive products by 3. Now $H_j$ is one third of the cycle mean of the three consecutive products. The arc marginal of the cycle law is within $o(1)$ in total variation of the occurrence law, so $\tfrac13\mathbb E_{\rm cyc}\sum_{\rm failed}D=\mathbb E D(1-q_j)+o(1)$. The constant $3/2$ is sharp for this pointwise method, with equality when all $D=1$. ∎

**Consequences.**
1. *Retained score.* Using $\mathbb E q_j=1/3+2\pi_j/3+o(1)$ (opposite cuts §4),
   $$\mathbb E(1-D)\bar q\ \ge\ \tfrac13-e+\tfrac13\textstyle\sum_j\max(H_j,\pi_j)-o(1)\ \ge\ \tfrac13-e+\tfrac h3-o(1).$$
   Under $K_+^Y=o(1)$ the same holds for $\mathbb E(1-D)Q$ (subtract $64K_+^Y$). This strengthens the complementary large-$h$ charge of item 607 / common cut rates (8) from $h/4$ to $h/3$. The new bound dominates the old one whenever $H_j\ge\pi_j$.
2. *Minority refinement (1), (2).* Now $h\le\pi_X+\pi_Z+3u$, so $r^2=\tfrac32s_0+4h\le 12g_0$, with both the $u$ and $\pi$ coefficients tight. The constraint $r\le.0022$ then allows $g_0$ up to $.0022^2/12=4.03\cdot10^{-7}$. The contradiction of §4 still holds at $g_0=4\cdot10^{-7}$: $.48^5/84=3.0334\cdot10^{-4}>2g_0+58\cdot12g_0=2.792\cdot10^{-4}$ (checked exactly). Hence
   $$\mathbb E R\bar q+(e-1/4)_+\ge\tfrac1{12}+\tfrac4{10^7}-o(1),\qquad \liminf\sqrt{D_4M_R}\ge\tfrac1{192}+\tfrac1{40000000}.$$
   This is a factor $4/3$ on the margin, at any fixed $r$-threshold. It changes constants only. The conditional power statement (3) is unaffected, because there $h$ is a hypothesis.

## 2. Lemma Br: the reverse-rectangle bridge (priorities 2 and 4)

**Setting.** As in minority refinement §5: $e=1/4+o(1)$, $K_+^Y=o(1)$, $r=2\sqrt h\le.0022$. Labels split as $Y=B\sqcup L\sqcup J$ with densities $\beta,\lambda,\alpha$, where $\alpha\le18r$ and $\beta,\lambda\ge.45$. Here $B$ and $L$ are the majority-source and majority-sink labels outside $J$. The excess is $\mathcal E=\liminf M_0^{-1}\sum_\omega(m_R(\omega)-\lfloor Cv_*^\gamma\rfloor)_+$.

**(a) Retention.** An occurrence with labels $b$ (middle) and $s$ (ends) lies in a forward cell cut $C_j$ only if its middle is a source and its end is a sink. If $s\in B$ the end is a minority sink, and if $b\in L$ the middle is a minority source. These are exactly the two marginal charges that §5 already pays for $B^2$ and $L^2$; their sum is the nonmixed minority mass $2\mu$. Hence omissions inside
$$B^2\ \cup\ L^2\ \cup\ M_{L,B}\ \cup\ M_{J,B}\ \cup\ M_{L,J}$$
(writing $M_{U,V}=\{b\in U,s\in V\}$) cost at most $2\mu+r^2\le29r^2$, the same as for the squares alone. The reverse rectangle $M_{L,B}$ has original mass $\beta\lambda$, and the $J$-rectangles have masses $\alpha\beta$ and $\alpha\lambda$.

**(b) Coupling of charges.** Before the final Jensen step, label cycles §5 proves on a list $M_{U,V}$ that
$$\mathbb E wQ\le f_4(d_{UV})+.60(1-p)+2.867\sqrt{p\theta},\qquad d_{UV}=(D_X^V+D_Z^U)/2,$$
and the first inequality of label cycles (1) gives $q_{UV}\ge\tfrac12(\max(D_X^V,D_X^U)+\max(D_Z^V,D_Z^U))$. Hence for the square charges
$$d_{BB}\le\min(q_{BB},\,q_{LB},\,q_{JB}),\qquad d_{LL}\le\min(q_{LL},\,q_{LB},\,q_{LJ}).$$
This is a Latin-structure constraint *across* rectangles, coming from re-rooting at either endpoint. The old scalar extremiser, with square charge $d=q=\rho/3$ and nothing known about $q_{LB}$, violates it whenever $q_{LB}<\rho/3$.

**(c) Minimisation.** Square $U$ has gain at least $\rho_U/3-f_4(\min(\rho_U/3,m_U))$, where $m_B=\min(q_{LB},q_{JB})$ and $m_L=\min(q_{LB},q_{LJ})$. A rectangle with score $y$ has gain at least $g_4(y)$. Use $f_4''=-64/(4+y)^3<0$ and $f_4'(1/3)=119/169>1/2$. With $G=(g_4-b)_+$, decreasing $m_B$ below $\beta/3$ changes the total at rate $\le -\beta^2f_4'+(\beta\lambda+\alpha\beta)(1-f_4')<0$. This holds because $.45f_4'(.55/3)>.55(1-f_4'(.55/3))$; the symmetric statement holds for $m_L$. So the minimum is at $m_B=\beta/3$, $m_L=\lambda/3$ and $q_{LB}=\max(\beta,\lambda)/3$. For the single-rectangle version (without $J$) the same conclusion needs only $f_4'>1/2$ on $[0,1/3]$, so it holds for **all** $\beta,\lambda$.

**(d) Densities.** The numerator is
$$\textstyle\sum_{U}\rho_U^2(\Delta(\rho_U)-b)+\beta\lambda(\Delta(\max(\beta,\lambda))-b)+\alpha\sum_U\rho_U(\Delta(\rho_U)-b),$$
with $\beta+\lambda=1-\alpha$. It is minimised at $\beta=\lambda=t=(1-\alpha)/2$. The reason is that $F(\rho)=\rho^2(\Delta(\rho)-b)$ has $F''\ge k''-2b\ge.118-2b$ on $[.45,.55]$, where $k''=(31104\rho^2+3456\rho^3+108\rho^4)/(36+3\rho)^3$. This exceeds the at most $\Delta(t)-b\approx.004$ lost by the product term. The value $t(2-t)(\Delta(t)-b)$ increases in $t$, so the worst case is $\alpha=18r$. If $\liminf\alpha=0$, drop the $J$-lists; the bound $3t^2(\Delta(t)-b)$ with $t\to1/2$ is larger.

**Theorem Br** [CONDITIONAL on label cycles (1) and minority refinement §§2–5]. Under the hypotheses of item 637,
$$
 \mathcal E\ \ge\ \frac{t(2-t)\,(\Delta(t)-b)}{1.60-b}-29r^2,\qquad t=\frac{1-18r}2,
$$
or with $3t^2$ in place of $t(2-t)$ without the $J$-lists. Exact values (`check_structural_bridges.py` §3):

| γ | old ($2t^2$, $t=.4802$) | bridge ($3t^2$) | bridge + $J$ |
|---|---|---|---|
| 1/120000 | .0010306 | .0016161 | **.0017126** |
| 1/100000 | .0008022 | .0012735 | **.0013512** |
| 1/86000 | — | — | .0010260 ($>1/1000$) |

The γ-ceiling of the method is unchanged at $b<\Delta(t)$, i.e. $\gamma<1/54174$ at $r=.0022$: at the extremiser all three surviving lists sit at $q=t/3$. The bridge changes constants, not scope. The $h$-threshold is not changed directly, because the binding step there is $r\le.0022$ in the $\alpha$-bound of §3. Once Agent A relaxes that step, the extra room scales as shown in §2(e).

**(e) Coordinator candidates.** With Agent A's $\alpha$ bounds and loss $31r^2$, the single-rectangle bridge applies to the formula $2t^2[\dots]\to3t^2[\dots]$. The convexity and positivity conditions hold in all three cases (checked):
A: .000273 → .000600; B: .001048 → .001819; C: .000062 → .000481.
These numbers are only as good as Agent A's derivation of the $(h,\alpha,\mu)$ parameters.

## 3. Lemma D: a score/skew decorrelation criterion for the polynomial excess (priority 2)

Fix $C>0$, $\gamma>0$ and $T=\lfloor Cv_*^\gamma\rfloor$. Let $\varepsilon_\tau=(1-T/m(\omega_\tau))_+$ be the canonical excess weights (tip costs §1), and
$$e'=\mathbb E\varepsilon=E_0(T),\qquad c'=\frac{\mathbb E\varepsilon Q}{e'},\qquad
  \rho'=\frac{\mathbb E\varepsilon(1-d_{bs})/2}{e'}.$$
**Theorem D** [CONDITIONAL on cycle bias (12)–(13) and label cycles (13); half regime, $N=o(n^3)$, $K_+=o(1)$]:
$$ e'\,\big(c'+f_4(\rho')\big)\ \ge\ .18838-2.867\sqrt\gamma-o(1). $$
*Proof.* Take $w=1-\varepsilon=\min(1,T/m)$, so $\theta\le p(\gamma+o(1))$. Cycle bias (13) in the form (12) keeps the deleted score $\mathbb E(1-w)Q=e'c'$. Label cycles (13) replaces $.60(1-p)$ by $P(e',r')=e'f_4(\rho')$, valid for the unmarked bound and for every $e$. ∎

**Corollaries.**
* *Neutral excess gives quarter deletion.* If the excess carries at most average score ($c'\le1/3$) and is not skewed towards negative pair bias ($\rho'\le1/2$, i.e. $\mathbb E\varepsilon d_{bs}\ge0$), then $E_0\ge\tfrac{18}{13}(.18838-b)$. This is $>1/4$ for $\gamma<1/134261$: e.g. $.25196$ at $\gamma=1/200000$ and $.26083$ as $\gamma\to0$. By reformulation R this gives **arbitrary deletion of any fraction below that bound**, in particular arbitrary quarter deletion, with no path hypothesis. For a uniformly spread excess $\rho'=(1-\mathbb E_{b,s}d^2)/2\le1/2$ automatically, and $c'=\mathbb EQ$, which equals $1/3$ when $\pi=0$.
* One neutrality alone does not suffice: score-neutral alone gives $E_0\ge.21558$, skew-neutral alone gives $E_0\ge.13357$ ($\gamma=10^{-6}$).
* *Contrapositive (structure).* If $E_0\le1/4+o(1)$, then $c'+f_4(\rho')\ge .75352-4b$, against the neutral value $13/18=.72222$. Either the excess is score-favoured ($c'>.36463-4b$ when $\rho'\le1/2$) or skew-favoured ($\rho'>.5558$ when $c'\le1/3$).
* *With Lemma H on $\varepsilon$ itself* ($\pi=0$): $c'\le1-\tfrac43h_\varepsilon$, so $f_4(\rho')\ge\tfrac43h_\varepsilon-.24648-4b$. A large adjacent product of the canonical excess forces skew concentration; this is non-trivial only for $h_\varepsilon>.1849$.

This is the joint score/multiplicity control asked for in priority 2. It is label-free and tip-level. Its hypotheses concern the *original* list only.

## 4. The label-cycle exponent $\rho^4/3200$ (priority 3)

**Derivation.** Label cycles (3) at $\delta=0$ gives $\gamma<(\Delta_0/2.867)^2$ with $\Delta_0=g_4(\rho/3)$. The two factors of 2 in the exponent have separate sources:
(i) $q_0=\rho/3$, from "at least one of three rotations agrees" on all-$S$ cycles, which have probability $\rho$; it is sharp for that argument.
(ii) $g_4(q)=2q^2/(4+q)\sim q^2/2$, coming from $f_4$ in (9).
The square then comes from the $\sqrt{p\theta}$ tilt cost. Exactly,
$\gamma<\rho^4/(2.05492\,(36+3\rho)^2)$, which is $\rho^4/2663$ as $\rho\to0$ and $\le\rho^4/3126$ on $(0,1]$. The stated 3200 is a valid rounding, since $4\cdot3200>(39\cdot2.867)^2$.

**Relaxation obstruction** for step (ii). The constraint family (9) on the median profile $v$ is attained by $v^*=f_4'$ (decreasing rearrangement), which meets every top-level-set constraint with equality. With $C(a,\cdot)=1_{\text{top }\rho/3}$ and $q=d=\rho/3$, the cost is exactly $f_4(\rho/3)$, and all inputs used by label cycles (7)–(10) are satisfied. So within that relaxation the gain cannot exceed $g_4(\rho/3)$, and the power $\rho^4$ is the ceiling.

**Lemma L** [PROVED LOCALLY given (9) uniformly in $C_0$]. Apply (9) to the top-level sets of $v$, then use Hardy–Littlewood and Abel summation:
$$\mathbb E_zC_0v\le\int_0^1C_0^*(s)f_4'(s)\,ds\ \in\ [\tfrac35\bar C_0,\ f_4(\bar C_0)].$$
By Cauchy this is $\le\tfrac35\bar C_0+\kappa\,\sigma(C_0)$, where $\kappa=\|f_4'-3/5\|_2=.2066$ and $\sigma$ is the standard deviation in $z$.
*Corollary* [CONDITIONAL]: if the row profiles $C(a,\cdot)$ of label cycles §4 have mean standard deviation at most $\sigma_0$, the square gain is $\ge .4\rho/3-\kappa\sigma_0$ rather than $g_4(\rho/3)$. The exponent then becomes $\rho^2$, roughly $(.0465\rho-.072\sigma_0)^2$. The hypothesis is not realistic as it stands: the $B_Z(z,t)$ part of $C$ varies in $z$ intrinsically, as $D'_z$ does in cycle bias §4. A marked version of the $\mathcal V$-class argument of cycle bias §4 is the natural replacement.

**Even-cycle counts.** Active six-cycles gives a lower bound on *bias deficiency* $1-\mathbb E|d|$, which is the wrong direction for raising $q$. It does have a use here, though. The concentrated extremiser needs saturated marked biases, $|m^S_a(x)|=1$, on whole $W_B$-fibres. After permuting $X\leftrightarrow Y$, a saturated bias is an exact product prediction $f(x,y)=u_a(x)g(x,P_ya)$, which is of active-six-cycle form. So saturation on any dense **product** set $A\times X'$ is excluded, *provided* the six-cycle count also works with the output restricted to the label set $S$ [CONJECTURE, unverified]. Saturation on a non-product fibre union (block-structured $G_B$) is not excluded.

## 5. Large-$h$ branch: verdict (priority 5)

**R (reformulation)** [PROVED LOCALLY, elementary]. For an integer cap $T$, the least deletion fraction that destroys all remaining excess above $T$ equals $E_0(T)=M_0^{-1}\sum_\omega(m-T)_+$. Each deleted unit lowers the excess by at most one, and deleting $m-T$ occurrences at every tip achieves this. So "polynomial remaining multiplicity after arbitrary quarter deletion" $\iff$ $\liminf E_0(\lfloor Cv_*^\gamma\rfloor)>1/4$ for all fixed $C$. Combined with item 637, if $E_0\le1/4$ then *every* quarter deletion dominating the excess (with any choice of which occurrences to remove inside each tip) has $h>1.21\cdot10^{-6}$. By common cuts §2, an $h$-negligible deletion lies, up to $o(1)$, inside the forward cell cuts of one cell bipartition, since $\mathbb E\min(x,y)\le\sqrt{h/2}$. So the path hypothesis is exactly "the excess fits inside an (approximate) label cut".

**O1 (label-list certificates)** [RELAXATION OBSTRUCTION]. Any certificate that sums, over disjoint label-measurable lists, a gain bounded by the list score ($g_4(q)$, $q-f_4(d)$, cycle-bias $q-.6a$, the bridge) against a deletion charge from label cycles (13)–(16) with $c=1$ certifies at most $\tfrac{18}{25}\bar q$ of excess. The reason is that the charge is $\ge e(1+f_4(1/2))=\tfrac{25}{18}e$ for all $e\in(0,1]$, using $r\le e(1-e)$ ($e\le1/4$) or $r\le e/2+1/16$. So no such certificate reaches $1/4$ while $\bar q<25/72$, i.e. $\pi<.0208$, however strong the six-cycle or rare-strip score inputs are. A single list forces rate $>1/4$ only if its score exceeds $.9695$.

**O2 (two-branch window)** [RELAXATION OBSTRUCTION]. Take the full-list certificate with Lemma H ($\mathbb EDQ\le e-h/3$) at $e=1/4$. It needs a gain $A>.37829-h/3$; even the ideal $A=\bar q=1/3$ needs $h>.1349$ ($.18$ with the old $h/4$). The label-cut method, with idealised constants ($b\to0$, $\alpha\le18r$ and $\mu\le14r^2$ assumed for all $r$), stops at $h^*\approx1.8\cdot10^{-5}$ (old), $2.5\cdot10^{-5}$ (bridge) and $3.0\cdot10^{-5}$ (bridge + $J$). The window $h\in(3\cdot10^{-5},.1349)$ is therefore not covered by any combination of the present certificate types. A uniformly spread excess of $1/4$ with $h=1/8$ satisfies the parity charge, cycle bias (12)/(13), label cycles (13)/(16) on all lists of score $\le.9695$, and pooled charge (7). All these checks are scalar and exact.

**Six-cycles and rare strips.** Both constrain cyclic agreements and sign-prediction errors (bias deficiency, Hamming radii) and enter the multiplicity problem only through scores. By O1 they cannot close the large-$h$ branch. Rare strips (items 642–644) concern near-boundary lists ($\mathbb ES\to1$) and give no lower bound forcing such lists after deletion (item 649).

**Verdict:** the complementary large-$h$ branch **cannot** be derived from active six-cycles or rare-strip estimates with the present conversions [RELAXATION OBSTRUCTION]. Eliminating the path hypothesis is equivalent to $E_0>1/4$ for spread excess profiles [UNRESOLVED]. Theorem D is the only route found here that reaches $1/4$, and it needs the excess to be score- and skew-neutral.

**J (joint control via activation cap)** [RELAXATION OBSTRUCTION, elementary]. Splitting the excess at $\epsilon v_*$, with $Q\le7/9$ below and $Q\le1$ above, gives $(7/9)X+(2/9)\nu\le X$ for $\nu\le X$. The linear certificate is unchanged ($1.60$ stays), so activation cap helps only when $N=O(n^2)$, as in label cycles §6.2.

## 6. Recommended new inequality

Ranked by value for the central objective:

1. **Excess neutrality (Theorem D input).** Prove for the canonical excess at a polynomial cap that
   $$\mathbb E[\varepsilon(Q-\tfrac13)]\le o(1)\quad\text{and}\quad\mathbb E[\varepsilon\,d_{bs}]\ge -o(1),$$
   or more weakly $c'+f_4(\rho')<.75352-4b$, *outside the label-cut case*. The case $c'\approx1$ (excess on $B\times L$) is already covered by item 637, so the target is a **dichotomy**: either the excess is near-neutral, or it concentrates on an $h$-small label cut. Quantitatively, an inequality bounding the score of high-multiplicity tips by their skew load and $h_\varepsilon$ would close the problem with existing constants.
2. A marked analogue of cycle bias (7)/(14) on common squares (second moment of $M$ on all-$S$ cycles in terms of the marked $L^2$ bias), together with Lemma L. This would lift the per-square gain above $g_4(\rho/3)$ and raise the γ-ceiling $1/54174$. It improves constants only.

## 7. Recovery point

* Script: `agentE/check_structural_bridges.py` (sections 1–8); expected output: `agentE/check_output.txt`, ending in `ALL CHECKS PASSED`.
* Open steps: (i) independent audit of the retention claim 2(a), the only new step in Br beyond scalar algebra; (ii) the $S$-restricted six-cycle count in §4; (iii) whether the canonical excess can be shown neutral off label cuts (Theorem D dichotomy).
