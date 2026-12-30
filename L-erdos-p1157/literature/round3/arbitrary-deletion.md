# Arbitrary deletion: the record, its ceiling, and the two-branch gap (round 3, Agent C)

Written 2026-12-29 by round-3 Agent C. Scope: deletion of an arbitrary (fractional)
occurrence set, with no path hypothesis on $h=H_X+H_Z$. Scripts are in
[`agentC/`](agentC/). The exact certificates are in [`agentC/cert.py`](agentC/cert.py),
which reports `all 24 certificate groups passed`. No Codex file was modified. Codex results
used here are provisional hand proofs, and every statement below that relies on them is
classified as such.

**Standing hypotheses (H).** These are the unmarked half regime, $N=o(n^3)$ and
$K_+^Y=o(1)$, and $v_*=n/(1+N/n^2)$. We use the original law on the
$M_0=(1/8+o(1))n^3$ occurrences $\tau=((a,s,t),(r,b,t),(r,s,c))$, and all means use the
original denominator. A deletion is $0\le D_{\rm del}\le1$ with $e=\mathbb E D_{\rm del}$.
The **target** is the following. For fixed $\gamma>0$ and every fixed $C_0>0$,
$\liminf M_0^{-1}\sum_\omega(m_R(\omega)-\lfloor C_0v_*^\gamma\rfloor)_+>0$ after **every**
deletion with $e\le1/4$.

Notation:
* $Q_\tau$ is the score.
* $S_D=\mathbb E DQ$ and $S_R=\mathbb E RQ$.
* $\kappa:=\mathbb E D(1-Q)=e-S_D$ is the *deleted-score deficit*, called $h_D$ in
  [opposite charge](../../ramsey/opposite-charge.md).
* $\pi_X,\pi_Z$ are the monochrome cycle probabilities and $\Pi=\pi_X+\pi_Z$. Under
  $K_+^Y=o(1)$, $\mathbb E Q=1/3+\Pi/3+o(1)$ by [opposite cuts §4](../../ramsey/opposite-cuts.md).
* $h=H_X+H_Z$ is formed from the consecutive omission products of
  [common cuts §1](../../ramsey/common-cuts.md).
* $\bar q=(q_X+q_Z)/2$.

---

## 0. Answers in brief

| question | answer | class |
|---|---|---|
| Does any later item supersede item 529? | **No.** Items 530–650 have no larger subcubic unscored fraction that is unconditional in $h$. Items 606–641 add path-conditional, scored or spectral statements. Items 642–650 restrict high scores. | checked |
| Current record | $\delta_{\max}(10^{-10})\ge .14096$ from [pooled charge (7)](../../ramsey/pooled-charge.md). Independent exact recomputation gives ratio $.1409647$, margin $4.7\cdot10^{-6}$. | [CONDITIONAL] on the provisional chain |
| Re-optimisation of that family | Optimal within $1.1\cdot10^{-6}$ at $\gamma\le1/10000$. Only the $\gamma=1/2500$ row moves, from $.10489$ to **$.10510$**, which is certified. | [CONDITIONAL] (constants only) |
| Can parameter optimisation alone reach 1/4? | **No.** An explicit witness $W_1$ satisfies every inequality of the family at $e=1/4$ with zero excess. A loss-free ceiling for the pooled family is $.2118$. | [RELAXATION OBSTRUCTION] |
| A new $h$-sensitive inequality | $\mathbb E RQ\ge1/3-e+h/3-o(1)$, improving $h/4$. Equivalently $\kappa\ge(h-\Pi)/3-o(1)$. | [PROVED LOCALLY] from the cited inputs |
| Large-$h$ / deficit branch | $e<e_{\max}(\kappa)$ suffices, with $e_{\max}(1/8)=.23112$ and $e_{\max}(.1501)>1/4$. | [CONDITIONAL] |
| Gap at exact quarter | No branch covers $h\in(1.21\cdot10^{-6},\ .4503+\Pi)$. The witness $W_1$ ($h=3/8$, $\Pi=0$) shows this rigorously for the current inequalities. | [RELAXATION OBSTRUCTION] |

---

## 1. The current record and its dependency chain (Task 1)

### 1.1 History of the subcubic unscored fraction at $\gamma=10^{-10}$

The entries are as stated in the log.

| item | source | fraction |
|---|---|---|
| 465 | tip costs §5 | .12193 |
| 490 | threshold signs | .13749 |
| 497 | incident signs §§4–5 | .13808 |
| 508 | opposite charge §§4–6 | .13820 |
| 512 | gini signs §§4–5 | .13905 |
| 515 | nested hinges §4 | .13907 |
| 522 | partner probes §§2–4 | .13953 |
| **529** | **pooled charge §4** | **.14096** |

At $\gamma=10^{-6},1/40000,1/10000,1/2500$ item 529 gives $.13924,.13226,.12342,.10489$.
For reference, under the extra hypothesis $N=O(n^2)$ the record is $.16518$ (item 515). That
regime is not the one asked about.

**Nothing later supersedes 529.** I read every item from 530 to 650 that mentions deletion.
* **557, 560, 563, 566, 572, 594, 599, 601.** These carry extra spectral hypotheses, such as
  $B_g$, saturation, a head mass or $N=O(n^2)$, or they give no polynomial rate. An example
  is 572, which bounds $mD_4(g)$.
* **606–607, 618–620, 636–637.** These are path-conditional. They need $h$ small at
  $e\approx1/4$.
* **607 and 636 (1).** These are score bounds. They state no polynomial inference.
* **623–624, 628–650.** These restrict *high scores* on low-multiplicity lists. They give no
  lower bound on the abundance of surviving high scores. For example, the private-probe cap
  $\approx.4485$ on the conditional mean score of a low-multiplicity list never binds
  against the retained mean $(1/3-e)/(1-e)<1/3$.
* **Label cycles §7.** Gives $.12056$ in the subcubic case, so it is not larger.
* **Tip costs §7.** Explicitly "does not alone sharpen the scalar margins".

### 1.2 Dependency chain of the record (all provisional hand proofs)

[pooled charge (7)](../../ramsey/pooled-charge.md) depends on the following.
* (1) Row integral $\|\Pi_a\|\le e$, from partner probes §1.
* (2) Column inequality, using hidden centres (6) and median tilts §§2–4.
* (3)–(5) Application before changing the row law, using partner probes (6), opposite
  charge (2), joint profiles (3) (hinge $J$) and nested hinges §4.
* The vertex price of [gini signs §4](../../ramsey/gini-signs.md) at $t=0$, which uses
  threshold signs §4 (activation cap $b=.60-\alpha$), vertex signs (2) and gini signs (4)
  ($B=.2072$, $C=.2432$, $a_0=.6525\lambda$).
* [opposite charge (8)](../../ramsey/opposite-charge.md), the two orders at a label pair.
* The entropy charge $2.867\sqrt{p\theta}$ from label cycles and cycle bias.
* Tip costs §1. This is only the trivial direction: $M_0e=\sum(m-T)_+$ for the cap, and a
  deletion lowers it by at most one per occurrence.

The final scalar form is
$$
\liminf e\ \ge\ \frac{A-\alpha/2-b_0}{1+M/(2-z_0)+J-b_0},\qquad
A=\tfrac13-B(.60-\alpha)+.6525\lambda(C^2-.0485),\quad b_0=2.867\sqrt\gamma,
$$
with $\alpha=(\sigma-g_0)(1-z_0)^2/2$, $\sigma=32/(4+y)^2-1$, $J=8y^2/(4+y)^2$ and
$M=\sigma-2\alpha-g_0$. The side conditions are $0<\alpha\le.1$, $g_0\le\min(\alpha,.04)$,
$2g_0\le z_0(\sigma-2\alpha)$, the vertex reserve $\eta(\alpha,\lambda)\ge\eta$ (gini signs
§4 tests), and $g_0\sqrt{e_0}\le .08\eta$.

### 1.3 Independent exact check and re-optimisation

[`agentC/cert.py`](agentC/cert.py) §1 re-implements the vertex-reserve tests and the ratio
in `Fraction`, independently of the Codex checker. It confirms all five published rows. At
$\gamma=10^{-10}$ the ratio is $.1409647$, with strict margin $4.72\cdot10^{-6}$ over
$.14096$.

[`agentC/pooled_opt.py`](agentC/pooled_opt.py) runs a random local search over
$(z_0,y,\lambda,g_0)$. The binding constraints at the optimum are
$g_0\sqrt{e_0}\le .08\eta$ and the vertex reserve.

| $\gamma$ | published | optimised (float) |
|---|---|---|
| $10^{-10}$ | .14096 | .1409658 |
| $10^{-6}$ | .13924 | .1392480 |
| $1/40000$ | .13226 | .1322653 |
| $1/10000$ | .12342 | .1234287 |
| $1/2500$ | .10489 | **.1051099** |

The last row is certified by `cert.py` at $(z_0,y,\lambda,g_0)=10^{-5}(55984,77651,23623,3555)$,
with ratio $.1051098>.10510$. **[CONDITIONAL]** on the same chain. This is a change of
constants only.

**Loss decomposition at the record point** ($\gamma=10^{-10}$):
* numerator $A-\alpha/2=.19875$, where $A=.21916$ and the vertex price is $Bb=.11585$;
* opposite-order loss $K=M/(2-z_0)=.2020$;
* hinge loss $J=.2077$;
* denominator $1.4097$.

---

## 2. Joint optimisation of the existing inequalities (Task 2)

1. **Opposite charge (8) is tight within its relaxation.** Its pointwise inequality is
   equality at $|d_{bs}|=z_0$ with the negative order fully omitted, and at
   $a_\pm=0,\ v=0$. The only global input is $r_R+r_D=(1-\mathbb Ed^2)/2$, and the
   $\alpha/2$ is exact given that identity. No admissible joint constraint on
   $(r_R,r_D,r_{RD})$ improves it unless a host bound on $\mathbb E_{b,s}d_{bs}^2$ is added.
   None is available locally. Gini signs §3 bounds vertex means $c_i$, which are not the
   label-pair $d_{bs}$.
2. **Tip costs (21)**, $S_D-S_R\le2(e-r_D)$, gives $S_D\le1/6+\epsilon/2+e-r_D$. This beats
   $S_D\le e$ only when $r_D>1/6$. But $r_D\le e(1-e)$ (label cycles §7.2), so it is
   useless for $e\le .21$ and negligible at $e=1/4$.
3. **The pooled family and the Gini $\rho>0$ family do not depend on the deleted score.** In
   pooled charge (5) the opposite switch costs exactly $h_D=\kappa$, and the identity
   $S_D+h_D=e$ cancels it. In gini signs (6) with $\rho>0$ the loss is $-kh_D$, which
   cancels the same way. Hence no information about $\kappa$ or $h$ can improve these two
   families.
4. **Only the Gini $\rho=g_*=0$ variant sees the deficit.** It has no $h_D$ loss and bounds
   $kS_D$ from below. This is the source of the deficit branch in §4.2. At $\kappa=0$ that
   variant gives only $.13891$, below the record.
5. **Sensitivity** ([`agentC/whatif.py`](agentC/whatif.py)). These are hypothetical scalings
   of the three losses in the pooled ratio, not theorems.

   | scaling of $(K,J,Bb)$ | max ratio |
   |---|---|
   | $(1,1,1)$ | .14097 |
   | $(1,0,1)$ | .17909 |
   | $(0,0,1)$ | .21046 |
   | $(1,1,0)$ | .22250 |
   | $(.5,.5,.5)$ | .21445 |
   | $(.25,.25,.5)$ | .23844 |
   | $(.3,.3,.3)$ | .25417 |
   | $(0,0,0)$ | .33478 |

   So **all three** losses must fall to about 30% of their present size before $1/4$ is
   reached. Removing any one or two of them is not enough.

---

## 3. Verdict on 1/4: a relaxation obstruction (Task 3)

**[RELAXATION OBSTRUCTION] Witness $W_1$.** Take
$$
e=\tfrac14,\ \ S_D=\tfrac18\ (\kappa=\tfrac18),\ \ S_R=\tfrac5{24},\ \ \Pi=0,\ \ h=\tfrac38,\ \
d_{bs}\equiv0\ (r_R=\tfrac38,\ r_D=\tfrac18),\ \ r_{RD}\in[0,\tfrac18],\ \ \theta=0
$$
(zero remaining excess). The statistics of $W_1$ satisfy the following, for **every**
admissible parameter tuple where parameters occur:

* Pooled charge (6) with any $g_0\le\alpha$:
  $\mathrm{RHS}\le\frac13-\frac35B+L_0^{\max}+\frac1{10}(B-\frac18)-\frac7{72}=.12279<\frac14$.
* Gini signs (6) with $\rho=0$ and any $t\ge0$:
  $kS_D-\mathrm{RHS}\ge-\frac5{24}+\frac35B-L_0^{\max}+\frac7{72}=.01043>0$. This uses the
  exact identity
  $\frac{j(y)}8+\frac{h(y)}4-\frac7{72}=\frac{4(2y-1)^2}{9(4+y)^2}\ge0$ (minimum at $y=1/2$),
  together with $t(13/48-B)\ge0$ and $\alpha(1/4-B)\ge0$.
* The same with $\rho>0$: the extra $-kh_D$ loss dominates $g_*r_{RD}$.
* Label cycles (13)/(15), unmarked: $S_D+eP(1/2)=.2222\ge .18838$.
* Tip costs (21).
* Minority refinement (1): $S_R=5/24\ge1/12+3\cdot10^{-7}$.
* The cyclic parity charge, in both the stated form $h/4$ and the refined form $h/3$ of
  §4.1. The latter holds with equality.
* The private-probe cap: $S_R/p=5/18\le .4485$.

Here $L_0^{\max}=.6525\cdot.4\cdot(C^2-.0485)=.00278$, using $\lambda\le .3+\alpha\le .4$
from $Z(W)\ge-.1$. `cert.py` §4 checks these constants exactly. It also evaluates both
families at 3,000 random admissible exact tuples, including $\rho>0$.

**Consequence.** No choice of parameters in these families proves the target at $e=1/4$.
Their conclusions are all consistent with a zero-excess quarter deletion. The witness also
has $h=3/8$, far outside the small-$h$ branch, and $\kappa=1/8<\kappa^*$, so it defeats the
two-branch scheme too (§4).

**Ceiling of the pooled family, independent of the witness.** Since $B<1/2$,
$\alpha\ge0$, $K,J\ge0$, and the ratio decreases in $b_0$,
$$
\frac{A-\alpha/2-b_0}{1+K+J-b_0}\ \le\ \tfrac13-\tfrac35B+L_0^{\max}=.21179<\tfrac14 .
$$

**Structural reason.** The vertex price charges $B\cdot b$, where $B\ge1/6$ is the vertex
disagreement baseline and $b\ge .50$ is the activation cap. Already $\frac16\cdot .60=.10>\frac1{12}$.
So $1/3-Bb<1/4$, even before the per-unit losses $K+J\approx .41$ are subtracted.

To reach $1/4$ in this form one needs **both** of the following:
* $A_{\rm eff}:=A-\alpha/2>1/4$, which needs a vertex-price loss below $1/12$ (now about
  $.135$);
* $K+J<4A_{\rm eff}-1\le1/3$ (now $.41$).

Within the constraint $\alpha\le .1$ the hinge/opposite trade-off gives $\min(K+J)\approx .327$.
So the denominator requirement is at the edge of the parametrisation even with a perfect
numerator.

**What a counterexample would need.** $W_1$ is not a host. It is an assignment of the scalar
statistics. There is no claim that the quarter target is false.

---

## 4. Two branches: the small-$h$ stability branch and the large-$h$ (deficit) branch (Task 4)

### 4.1 A sharper cyclic parity charge — [PROVED LOCALLY] relative to the cited inputs

**Claim.** Under (H), for every fractional $D$,
$$
 H_j\le\pi_j+\tfrac32\,\mathbb E D(1-q_j)+o(1)\quad(j=X,Z),\qquad\text{hence}\qquad
 \boxed{\ \mathbb E(1-D)Q\ \ge\ \tfrac13-e+\tfrac{H_X+H_Z}{3}-o(1),\quad
   \kappa\ge\tfrac{h-\Pi}{3}-o(1).\ }
$$
This improves the coefficient $1/4$ of [common cut rates (8)](../../ramsey/common-cut-rates.md),
item 607.

*Proof.* On a uniform directed cycle in orientation $j$, the three designated agreements sum
to $1+2I$ ([opposite cuts §1](../../ramsey/opposite-cuts.md)). If $I=0$, exactly one arc
agrees; call it arc 1, and let arcs 2 and 3 fail. The three consecutive pairs satisfy
$D_1D_2\le D_2$, $D_3D_1\le D_3$ and $D_2D_3\le(D_2+D_3)/2$. So
$\sum_{\rm pairs}D_fD_a\le\frac32(D_2+D_3)=\frac32\sum_{\rm arcs}D\,1_{\rm fail}$, with
equality at $D\equiv1$ on the cycle. If $I=1$, the sum is at most $3$.

Average over uniform cycles. The arcs of a uniform cycle carry the occurrence law, and
$q_j$ is the conditional agreement probability given the arc. This gives
$3H_j\le3\pi_j+\frac32\cdot3\,\mathbb E D(1-q_j)+o(1)$.

Then use $\mathbb E q_j=(1+2\pi_j)/3$, so
$\mathbb E R\bar q=\frac13+\frac\Pi3-e+\mathbb E D(1-\bar q)\ge\frac13-e+\frac h3$. The
$\Pi$ terms cancel exactly. Finally use $\mathbb ERQ+B_R=\mathbb ER\bar q$ with
$0\le B_R\le64K_+$ ([opposite cuts §7](../../ramsey/opposite-cuts.md)). The same identity
with $R\equiv1$ gives $|\mathbb EDQ-\mathbb ED\bar q|\le64K_++o(1)$. $\square$

[`cert.py`](agentC/cert.py) checks the pointwise inequality and its tightness on a $21^3$
grid.

**Side corollary [CONDITIONAL on minority refinement §§2–4].** In
[minority refinement §4](../../ramsey/minority-refinement.md), the step $h\le\Pi+4u$ becomes
$h\le\Pi+3u$, so $r^2\le12g_0$ in place of $16g_0$. Assume $g_0\le4\cdot10^{-7}$. Then still
$r\le .00220$, and $.48^5/84=3.03\cdot10^{-4}>2(4\cdot10^{-7})+58(.0022)^2=2.82\cdot10^{-4}$.
So (1) there improves to $\mathbb ER\bar q+(e-1/4)_+\ge1/12+4\cdot10^{-7}-o(1)$, and (2)
improves to $\liminf\sqrt{D_4M_R}\ge1/192+1/40000000$. This is for the lead or Agent E to
forward. Not otherwise used here.

### 4.2 The deficit branch — [CONDITIONAL] on gini signs (6) with $\rho=g_*=0$ and opposite charge (8)

**Statement.** Assume (H). Fix $\gamma$, $C_0>0$ and $T=\lfloor C_0v_*^\gamma\rfloor$.
Suppose the deletions satisfy $\limsup\mathbb ED_{\rm del}\le e$ and
$\liminf\mathbb ED_{\rm del}(1-Q)\ge\kappa$. Then the remaining normalised excess above $T$
has lower limit at least $e_{\max}(\kappa)-e$, where
$$
 e_{\max}(\kappa)=\max\frac{A-\alpha/2-b_0+k\kappa}{1-t+z_0\sigma+J-b_0},\qquad
 A=\tfrac{1-t}3-B(.60-\alpha-t)+.6525\lambda(C^2-.0485),
$$
with $k=1-3t/2$ and $\alpha=\sigma(1-z_0)^2/2$. The maximum is over the gini signs §4 tests
with $\rho=0$.

*Proof.* Apply gini signs (6) with $\rho=g_*=0$ to the weights
$R=R_{\rm del}\min(1,T/m_{R_{\rm del}})$. The inequality holds for arbitrary weights $R$,
with $\theta$ computed on $R$'s own tip sums (opposite charge §1, pooled charge §§3–4). So
$\theta\le p(\gamma+o(1))$. For these weights:
* $e_{\rm tot}=e_{\rm del}+X$, where $X$ is exactly the normalised remaining excess;
* $D_{\rm tot}\ge D_{\rm del}$, and $(1-Q)_-$ is negligible, so
  $\kappa_{\rm tot}\ge\kappa-o(1)$;
* $S_D=e_{\rm tot}-\kappa_{\rm tot}$.

Bound $\alpha r_R+\beta r_D\le\alpha/2+z_0\sigma e$ by (8), and $2.867\sqrt{p\theta}\le b_0p$.
The result is linear in $e_{\rm tot}$:
$e_{\rm tot}(1-t+z_0\sigma+J-b_0)\ge A-\alpha/2-b_0+k\kappa_{\rm tot}$. $\square$

**Certified values** (`cert.py` §§2–3, parameters $(z_0,y,\lambda,t)\cdot10^5$ from
[`deficit_table.py`](agentC/deficit_table.py)), at $\gamma=10^{-10}$:

| $\kappa$ | 0 | 1/400 | 1/200 | 1/100 | 1/40 | 1/20 | 1/10 | 1/8 | 3/20 | .1501 |
|---|---|---|---|---|---|---|---|---|---|---|
| $e_{\max}\ge$ | .13890 | .14062 | .14239 | .14595 | .15670 | .17484 | .21227 | .23112 | .24998 | **.25005** |

At $\gamma=1/120000$: $\kappa\ge .1563$ gives $e_{\max}>1/4$.

At exact quarter deletion, then, the target holds when the deleted quarter has conditional
mean score at most $1-4\kappa^*\approx .3996$. Here $\kappa^*\approx .1500$ at
$\gamma=10^{-10}$ and $.1562$ at $\gamma=1/120000$. The deficit branch beats the record
$.14096$ once $\kappa\gtrsim .0028$.

### 4.3 The small-$h$ branch

[minority refinement (3)](../../ramsey/minority-refinement.md) **[CONDITIONAL]**: at $e=1/4+o(1)$
with $h\le1.21\cdot10^{-6}$, the excess exceeds $1/1000$ at $\gamma=1/120000$. Agent A's
candidates would extend this to $h\le3$–$6\cdot10^{-6}$, but they are unverified here.

My reading of §§2–3 there is that it extends to $3s_0/2+4h\le(.0022)^2$, where
$s_0=(1/4-e)_+$, so it applies only within about $3\cdot10^{-6}$ of the quarter. This range
is not separately audited.

### 4.4 The exact gap

The coverage map under (H) at $\gamma=10^{-10}$ ($\gamma=1/120000$ for branch S):

| branch | covers | class |
|---|---|---|
| P (pooled, 529) | $e\le .14096$, any $h,\kappa$ | [CONDITIONAL] |
| D (deficit, §4.2) | $e<e_{\max}(\kappa)$. Via §4.1, $\kappa\ge(h-\Pi)/3$, and $h\le2e$ | [CONDITIONAL] |
| S (stability) | $e\approx1/4$, $h\le h_0=1.21\cdot10^{-6}$ | [CONDITIONAL] |

**At $e=1/4$:**
* Branch D applies iff $\kappa\ge\kappa^*\approx .1500$.
* The parity link guarantees $\kappa\ge(h-\Pi)/3$. So branch D covers $h\ge3\kappa^*+\Pi\approx .4503+\Pi$.
  This is non-empty only when $\Pi<.0497$, since $h\le1/2$.
* With the old coefficient $1/4$, branch D would cover no $h$ at all, since $h/4\le1/8<\kappa^*$.
* **Uncovered:** $h\in(1.21\cdot10^{-6},\ .4503+\Pi)$, together with any $\Pi\ge h$, and
  every $\kappa<\kappa^*$.
* $W_1$ ($h=3/8$) certifies the gap rigorously for $h\le3/8$. For
  $3/8<h<.4503$ the gap is [NUMERICAL EVIDENCE]: the float maximisation gives
  $e_{\max}(.15)=.24998<1/4$.

**Away from the quarter:** for $e\in(.14096,\ 1/4-3\cdot10^{-6})$ only branch D applies, and
it needs $\kappa\ge\kappa^*(e)$:

| $e$ | $\kappa^*(e)$ |
|---|---|
| .15 | .0157 |
| .175 | .0502 |
| .20 | .0837 |
| .225 | .1169 |

These values are [NUMERICAL EVIDENCE] from [`kappa_star.py`](agentC/kappa_star.py).

### 4.5 A concrete family inside the gap

Take $D_x=(1-x)1_C+x/4$, where $C$ is a balanced directed label cut. At the level of
statistics, put $Q=1$ on $C$ and mean $1/9$ elsewhere, and $\Pi=0$. Then:
* $e=1/4$;
* $h=x(1-x)/4+x^2/8$;
* $\kappa=x/6$.

Branch S needs $x\lesssim5\cdot10^{-6}$, and branch D needs $x\ge .9006$.

For $x\le3/4$ these statistics satisfy every inequality of §3, by the monotonicity in $S_D$
of the Gini check. So **every mixture with $5\cdot10^{-6}\lesssim x\le .75$ is uncovered.**

Even with the cut known, the label cycles (3) tolerance on a square of density $1/2$ is a
relative deletion below $\Delta_0(1/2)/1.6=1/120$. That handles only $x<1/30$.

### 4.6 Why the two branches cannot be joined by a linear charge — [RELAXATION OBSTRUCTION] for the scheme

Branch S needs $h\le h_0$. Any link of the form $\kappa\ge c(h-\Pi)$ with $c\le1/2$ then
leaves $(h_0,\kappa^*/c+\Pi)$ uncovered, unless $\kappa^*\le c\,h_0\approx4\cdot10^{-7}$.
But $\kappa^*$ near $0$ means branch D at $e=1/4$ with essentially zero deficit, and that
**is** the unconditional theorem. Also $\Pi$ is not controlled by any local inequality, and
$\Pi\ge h$ voids the link entirely.

So "small-$h$ + large-$h$" can only work if one branch reaches macroscopic $h$ by a new
mechanism. That would be either:
* stability at macroscopic distance from a cut (branch S), or
* a converter whose deficit threshold is not bounded below (branch D).

---

## 5. Missing structural input and recommendations

1. **The vertex-price × activation product** (§3) is the first wall. Any further
   optimisation of the unscored chain is capped at $.2118$, and in practice at
   $\approx .141$. A new scalar route needs a *retained-only* vertex price, so that the
   price $Bb$ is paid on the retained mass $p$ rather than on the full list. Or it needs an
   activation cap below $1/2$ on the relevant profiles. **Highest-value inequality (my
   judgement):** a version of pooled charge (5) in which $Bb$ is replaced by roughly
   $Bb\,p$, or which charges the vertex price against the retained score, together with
   $K+J\le1/3$. By the sensitivity table, roughly a 70% cut in all three losses would give
   $1/4$.
2. **Robust stability (branch S at macroscopic $h$).** We need a decomposition
   $D=D_{\rm cut}+D_{\rm res}$ for every $e=1/4$ deletion, with the distance to a cut
   controlled **linearly** in $h-\Pi$. Present bounds go like $\sqrt h$ or $h^{1/4}$
   (minority cuts, common cut rates (1)). The mixtures of §4.5 achieve linear dependence.
3. **A marked-square arbitrary-deletion theorem.** Its tolerance must be comparable to the
   residual density that 2 leaves inside $B^2,L^2$ (relative $\approx x/4$, up to $1/4$).
   The present tolerance is $\Delta_0(1/2)/1.6=1/120$. The bottleneck is the weak marked
   gap $g_4(\rho/3)$, which is quadratic in the marked score. An unmarked-strength analogue
   ($.18838$-type) on a square would help a great deal.
4. **Recursion.** Items 2 and 3 suggest a recursive scheme. The residual deletion on a
   square is again a deletion of a marked list, and a near-cut of it gives sub-squares. The
   density halves at each level, which costs in $\gamma$ (label cycles: $\rho^4/3200$). A
   total-deletion budget might bound the depth. **[CONJECTURE / research direction]**, not
   developed.
5. **Small certified gains already available.**
   * The $\gamma=1/2500$ row improves to $.10510$.
   * The parity coefficient improves from $1/4$ to $1/3$ (§4.1).
   * Minority refinement (1) improves to $4\cdot10^{-7}$ (§4.1 corollary).
   * The deficit branch $e_{\max}(\kappa)$ (§4.2) is new as a stated result. It is a
     corollary of existing inequalities, not a new mechanism.
6. **Not recommended.**
   * Further tuning of pooled charge (7): it is optimal to $10^{-6}$.
   * Using $h$ or $\kappa$ in the pooled or $\rho>0$ families: it cancels.
   * The round-2 invalid targets: a top-quarter mean below $.1535$, or the $C_T$ converse
     at $\delta=0$. Neither is used anywhere here.

## 6. Reproduction

All scripts are Python 3.9 stdlib.

```
cd literature/round3/agentC
python3 cert.py           # exact: record rows, 1/2500 row, deficit table, kappa*, W1, parity (24 groups)
python3 pooled_opt.py     # float re-optimisation of pooled charge (7)
python3 deficit_table.py  # float optimisation + exact certification of e_max(kappa)
python3 kappa_star.py     # float kappa*(e)
python3 whatif.py         # hypothetical loss scalings (not theorems)
python3 largeh_opt.py     # e_max as a function of h with kappa = h/4 (old coefficient)
```

`largeh_opt2.py` explores the restriction $\lambda\le(1-5.5t)/4$. That restriction came from
a monochrome bookkeeping concern which §4.1 makes unnecessary: the $\Pi$ terms cancel
exactly once one works with $\kappa=e-S_D$ directly. The script is kept only as a record.

Checked against `ramsey/progress.md` through item 650 (tail read at the end of this
session).

---

## 7. Follow-up (2026-12-29, later): items 651–681 and an updated witness $W_2$

This section was added after Ramsey items 651–681. Script:
[`agentC/w2_cert.py`](agentC/w2_cert.py), exact `Fraction` arithmetic; all assertions pass.

### 7.1 The record, recomputed

The record chain (row charge 655 → twin projections 672–674 → cross probes 675–676 →
balanced columns 677–678) still ends in the **same consolidated inequality** as pooled
charge (6):
$$
e\ \ge\ A-\alpha r_R-\beta r_D+g\,r_{RD}-eJ-b_0p,\qquad A=\tfrac13-Bb+L_0(C),
$$
with $a_0=.6525(1-W)$. The new items only enlarge the admissible pair coefficient, to
$g\le2\min(.04,\alpha)$, by better pair prices. Then opposite charge (8) gives twin
projections (9).

I re-implemented the ratio and the vertex side conditions independently. The grid
pair-budget tests are Codex's own; I re-ran them but did not rederive them. Results:
* tilt $2.867$: **.1418177**;
* tilt $2.738$ (item 678): **.1418184**.

Both are consistent with the claimed .141817 and .141818. **[CONDITIONAL]** on the
provisional chain.

**Loss decomposition at the record point:**
* numerator $A-\alpha/2=.19553$, with vertex price $Bb=.11356$, $\alpha/2=.02596$ and
  $L_0=.00175$;
* $K=z_0(\sigma-g)=.18389$;
* $J=.19491$;
* denominator $1.37873$.

The gap to $1/4$ is $.10818$. With this numerator, reaching $1/4$ would need a denominator
of $.782<1$, which is impossible. The loss-free ceiling $\frac13-\frac35B+L_0^{\max}\le .2118$
of §3 still applies unchanged, because the form and $B=.2072$ are unchanged.

### 7.2 Witness $W_2$ — [RELAXATION OBSTRUCTION]

Item 670 excludes $h=3/8$, so I replace $W_1$ by a cell-homogeneous, tip-explicit
assignment. The tip structure:
* "High" tips carry occurrence mass $1/4$, with $m/T\to\infty$ and $Q=1/2$.
* "Low" tips carry mass $3/4$, with $m\le T$ and $Q=5/18$, and
  $Q_X=Q_Y=Q_Z=5/18$ on them.

The deletion is exactly the canonical excess, i.e. all but $T$ occurrences at each high tip.
This gives the statistics:
* $e=1/4$, with zero remaining excess and $\theta\to0$;
* $\mathbb EQ=1/3$, so $\epsilon=\Pi=0$;
* $S_D=1/8$, $S_R=5/24$, $\kappa=1/8$;
* $h=1/8=2e^2$, the random-like value;
* $d_{bs}\equiv0$, so $r_R=3/8$, $r_D=1/8$, $r_{RD}\le r_D$;
* omission fraction $1/4$ at every cell, row and symbol;
* all vertex and input biases and arm block averages $0$.

**Checks.**
* **Consolidated record inequality**, for every admissible parameter tuple including
  $g\le2\alpha$: $\mathrm{RHS}\le A_{\max}-\sigma/8-J/4\le A_{\max}-7/72=.1346<1/4$.
  This also holds with the 671 vertex-part variant.
* **Gini $\rho=0$ / deficit family:** margin $.0104$, unchanged.
* **656** excess covariance: $\operatorname{Cov}(D,Q)=1/24\ge .01673$. Its necessary
  conditions also hold: tail advantage $.1667>.06682$, and $\operatorname{sd}\mathbb E[Q\mid m]=.096>.03858$.
* **657 / parity:** $\kappa=1/8\ge h/3$.
* **666:** $S_R\ge1/12+3.7\cdot10^{-6}$.
* **670:** $h\le .3407$.
* **652–653:** low-tip $Q=5/18\le F_*(1/2)<.374$. The high-tip survivors are negligible
  because $m/T\to\infty$.
* **658/662/669:** every label or cell mark sees relative omission $1/4$. This exceeds the
  required $\le .0923/1.6$, $\rho^2/192$ and $q/144$.
* **Label cycles (1)** on every marked list.
* **626:** three-score sum $5/6\le1$.
* **671/680/681:** trivially satisfied, since all biases and $S$ are $0$.
* **Branches:** the deficit branch is inactive ($\kappa<.1501$), and so are the small-$h$
  branches 659/663/665 ($h>.0005$).

So the closure of these inequalities **does not** imply 25% survival.

**What this is not.** $W_2$ is not a host counterexample, and no claim is made that the
quarter target is false. It shows that the current statistics cannot close 25%. The
ingredient that must change is still the vertex-price/activation numerator, $\le .2118$
even with all losses removed, together with $K+J\approx .38$ per deleted unit.
