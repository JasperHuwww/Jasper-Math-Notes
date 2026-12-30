# Counterexamples and exact criteria for proposed inferences (Agent E, 2026-12-29)

Scripts: `adversarial-audit/scripts/audit_checks.py` (stdlib; `python3 -I -B audit_checks.py`, all checks pass).
None of the examples below is a half-density host with $N=o(n^3)$. Such a host would contradict the target, so
every obstruction here is to an **inference** or to a **method**.

---

## CE-1. Arbitrary deletion of a δ-fraction of triangle occurrences: exact duality (Session B)

**Setting** (as in `ramsey/progress.md` items 425, 429, 432, 435, 441, 444). Occurrences $\tau$ are triangles with three
outer holes. The tip is $h(\tau)=(a,b,c)$, with $m_h$ representations. "Good" is any per-occurrence property, e.g.
$Q(\tau)>q_0$. Let $H_h$ be the number of good representations at $h$. After deleting a set $S$, the retained multiplicity is
$r_h=m_h-|S\cap h|$. A retained good $\tau$ **survives** if $r_{h(\tau)}>T$.

**Proposition** [LOCAL PROOF, elementary; exhaustively checked on 279 small instances]. Put
$$C_T=\sum_h\min\big(H_h,(m_h-T)_+\big).$$
For every budget $B$,
$$\min_{|S|\le B}\#\{\text{survivors}\}\ \ge\ C_T-B,\qquad\text{and the minimum is }0\iff C_T\le B.$$

*Proof.* At each tip the adversary kills all survivors exactly by deleting either all $H_h$ good reps or
$(m_h-T)_+$ arbitrary reps, so the cost is $\min(\cdot)$. If tip $h$ is not killed after $x$ good and $y$ other deletions,
it keeps $H_h-x\ge\min(H_h,m_h-T)-x-y$ survivors. Summing gives the bound. ∎

**Consequences.**
1. "After deleting **any** δ-fraction, a positive proportion of occurrences is good with retained multiplicity
   $>T_n$" holds **iff** $\liminf C_{T_n}/\#\tau>\delta$.
2. Taking $H_h=m_h$ (no score condition): the criterion is $\mathbb E_\tau(1-T/m)_+>\delta$, which is exactly the
   "excess" $\sum(m-T)_+/\#\tau$ of items 435/444. The proved excess is $1/48$, improved to $149/6225\approx2.39\%$. This
   matches the deletion fractions 1–2.3% obtained there, so the local numbers are already sharp for their own input.
   **Quarter deletion needs an excess $>1/4$, a factor $\approx10.4$ beyond what is proved.**
3. With a score condition, $C_T\le\#\{\text{good}\}$. At $\delta=1/4$ one therefore needs
   $\Pr_\tau(\text{good})>1/4$ **strictly**. Items 428/441 give margins $\mu=1/200000$ and $9/186800$ at their
   thresholds. Moreover
   $$C_T>\#\tau/4\iff\sum_h\big(H_h-(m_h-T)_+\big)_+<\big(\Pr(\text{good})-\tfrac14\big)\#\tau .$$
   So **all but a μ-fraction ($\approx4.8\cdot10^{-5}$) of the good mass must sit at tips with $m_h\ge T+H_h$**.
   This is a near-**full** multiplicity tail on the high-score set, not a "positive proportion".
4. [COUNTEREXAMPLE TO PROPOSED INFERENCE] Marginals do not suffice. Consider the abstract law in which good occurrences
   (mass $1/4+\mu$) all sit at tips with $m_h=1$, while bad occurrences carry arbitrarily large multiplicity. It
   satisfies every proved marginal (score quantile, excess $\ge1/48$, divergence of $m$ in probability), yet $C_T=0$, so
   the joint statement fails even with **no** deletion. Item 425 must use a genuine coupling between high score and
   high multiplicity under its extra hypotheses (items 418/423), and the margin must cover item 3.
   In the most favourable coupling (all good reps at tips of common multiplicity $M$) quarter robustness requires
   $T/M<\mu/(1/4+\mu)$. With $\mu=9/186800$ that means $M\gtrsim5190\,T$. This is harmless in exponents
   ($M\ge v_*^{\beta'}$ with $\beta'>\beta$), but only if the tail holds on $(1-O(\mu))$ of the good mass.

**Recommendation for `ramsey/`.** State quarter-deletion results as "$C_{T_n}\ge(1/4+c)\#\tau$". Alternatively lower the
target to $\delta=\Pr(\text{good})-\kappa$ for a proved κ. Insert this criterion where items 425 and 432 (the cycle-surplus §3 consequence and
cycle-degrees §§4–6) and item 435 (median tilts §5) state deletion fractions.

---

## CE-2. Deletion against the cycle term of centre split (2) (Session B)

[LOCAL PROOF] At each matching $t$ the arcs of a sublist live in a tournament. For **any** tournament, the forward arcs of
some vertex ordering (or of its reverse) make up at least half the arcs and contain no directed cycle. So in **every** host
an adversary deleting at most a $1/2+o(1)$ fraction of the occurrences at each $t$ makes $C_Z(\mathcal L)=0$ exactly. A
second choice of orderings at the $X$-matchings (or their reverses) keeps at least half of the survivors. Hence deleting
at most $3/4$ kills $C_Z$ and $C_X$ together. This is realized inside actual hosts, not only by the abstract witnesses of
`ramsey/cycle-surplus.md` §1.

* The threshold $p>1/2$ used in items 424–425 for $C_Z$ alone is therefore exactly right.
* The quarter in Session B's targets does **not** come from the cycle term. It comes from the 3/4 score quantile and
  from the multiplicity criterion CE-1.
* [OPEN, possible gain] Let $\kappa_*$ be the largest fraction of occurrences that is acyclic in **both** families. Then
  $\kappa_*\in[1/4,1/2]$. Using $C_X$ as well as $C_Z$ would make the score bound (2) robust to deletions up to
  $1-\kappa_*$, rather than $1/2$. Computing $\kappa_*$ requires the coupling of the two arc orientations of a triangle
  (centre split §2, exchange of $X,Z$).

---

## CE-3. "Positive average four-label correlation ⇒ locally correctable / extreme-bias structure"

[COUNTEREXAMPLE TO PROPOSED INFERENCE] Work in the abelian table $G=\mathbb F_2^d$ with label $k=y+z$. The rectangle
four-label correlation of a sign $q$ is $\|q\|_{U^2}^4=\sum_\chi\hat q(\chi)^4$.
* **Noise model.** $q=\chi\cdot\xi$ with $\xi$ i.i.d. and $\mathbb E\xi=\eta$. Then $\|q\|_{U^2}^4=\eta^4+o(1)>0$. Yet
  for every bounded σ-algebra $\mathcal B$ one has $|\mathbb E[q|\mathcal B]|\le\eta+o(1)$, so there is no region of
  extreme bias and no bounded-complexity predictor beats agreement $(1+\eta)/2$.
* **Mixture model.** $q=\chi_1$ on a random half $R$ and $\chi_2\neq\chi_1$ off it. Then $\|q\|_{U^2}^4\ge1/8$. Every predictor
  measurable with respect to boundedly many characters has agreement $\le3/4+o(1)$, because
  $\Pr(P=\chi_1)+\Pr(P=\chi_2)\le1+\Pr(\chi_1=\chi_2)$. Here $q$ *is* a character on the dense set $R$, but $R$
  itself is unstructured.

So positivity of a four-label (box/$U^2$) statistic is compatible with no extreme conditional bias and no local
correction. The extreme-bias conclusion of §12.296 (negative faces (1)) is therefore a genuine **extra** consequence of
$N=O(n^2)$ plus saturation. This agrees with negative-faces §6, whose modified spread model has $|S|\le1/2$.

## CE-4. "Box-norm lower bound ⇒ algebraic structure on a dense set of actual cells"

[COUNTEREXAMPLE TO PROPOSED INFERENCE] Take a $\mathbb Z_2$-quotient Latin square of order $n$. The row, column and label
halves form the $\mathbb Z_2$ table, and the four blocks are independent intercalate-free Latin squares of order $n/2$
(these exist in abundance by Kwan–Sah–Sawhney–Simkin arXiv:2202.05088). For the label-half sign $q$, the box norm of
$q\circ L$ is exactly 1. However, no block contains an intercalate. Cross-block intercalates need two independent symbol
coincidences, so for random relabellings there are $O(n^2)$ of them. A dense quadrangle-closed piece would carry far
more. The box norm is explained entirely by a **bounded quotient**. The step from §12.289/12.290 (positive box norms)
to cell-level structure must pass through the small-count hypothesis, not the norm alone. Caveat: every complete or
half-thinned Latin square has $N=\Theta(n^3)$, so this is outside the small-count regime by design.

## CE-5. Octahedral density does not give abelian labels (literature)

[VERIFIED LITERATURE] Gowers–Long (arXiv:1904.08732, §1) and Green (arXiv:1911.11866): the $SO(3)$ $\delta$-net partial
operation has $\epsilon n^5$ octahedra but no dense part that is exactly a group. Its natural labels are in a
**nonabelian** metric group. [CONJECTURE] Abelian approximate labels with error below the separation exist only on balls of
radius $\ll\sqrt\delta$, which hold $\ll\delta^{-3/2}=o(n)$ points out of $n\asymp\delta^{-3}$. So "positive
octahedral/box density ⇒ approximate **abelian** labelling on a dense part" is false in general. The local chain does
not rely on this. It constructs $\mathbb F_2$-valued labels explicitly (neighbour paths §8, profile blocks §2). Any
future shortcut through octahedra would.

## CE-6. Finite (7,4)-free PLS above half occupancy

[VERIFIED LITERATURE, WP §6, locally re-searched in `ramsey/check_wp_boards.py`] The exact balanced maxima
$6,12,16,22,30,42$ for $N=3..8$ give occupancies $0.667,0.75,0.64,0.61,0.61,0.656$, all $>1/2$. Any "finite half cap"
or finite-$n$ statement must have explicit error terms. The $1/2$ (and every strict-gap target) is asymptotic.
