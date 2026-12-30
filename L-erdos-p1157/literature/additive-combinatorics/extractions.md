# Additive combinatorics and inverse theorems: 10-point extractions (Agent B, 2026-12-29)

Abbreviations:
- **Host**: half regime, $N\le Cn^2$, $\mathbb E DK_3=o(1)$.
- **Spread**: `spread-label-model.md`.
- **thm:metric**: local `ramsey/metric.tex`; see `abelian-labelling-audit.md`.

The 10 points are: (1) reference; (2) exact theorem; (3) hypotheses; (4) mechanism; (5) local objects; (6) available
hypotheses; (7) missing hypotheses; (8) transfer lemma; (9) attempt or obstruction; (10) next step.

Earlier local work already used Gowers–Long (attack-log Rounds 2–4, lines 270–440, Programme G). This file adds only
what is new relative to that.

---

## E1. Gowers–Long, partial associativity (highest relevance)

**(1) Reference.** W. T. Gowers, J. Long, GAFA 30 (2020) 1583–1647, arXiv:1904.08732.

**(2) Exact statements.** [VERIFIED LITERATURE] From the §1 text via ar5iv.
- **Definition 1.7 (octahedron).** Two rectangles in $A$ with the four corner labels matching. All three 2-shadows of
  an octahedron are pairs of 4-cycles, so **the count is orientation-invariant**.
- **Lemma 1.8.** $\epsilon n^3$ associative triples give $\ge\epsilon^4n^5$ octahedra.
- **Theorem 1.9.**
  - *Hypotheses:* $|X|=|Y|=|Z|=n$, $E\subset X\times Y$, and $\lambda:E\to Z$ a partial Latin square with
    $\ge\epsilon n^5$ octahedra.
  - *Conclusion:* for every integer $b$ there are $A\subset E$ of density $\ge\epsilon^{b^{25b}}$, a metric group $G$
    (bi-invariant metric, $\infty$ allowed), and maps $\phi,\psi,\omega$ with images 1-separated **in all three
    parts**, such that $d(\phi(x)\psi(y),\omega(z))\le1/b$ on $A$.
- **Theorem 1.11.** $\epsilon n^5$ octahedra give $B\subset A$ with $|B|\ge\alpha(\epsilon)n^2$ satisfying the
  quadrangle condition.
- **Example 1.1 and Green, arXiv:1911.11866.** δ-nets of SO(3): no dense exact-group piece exists.

**(3) Hypotheses.** Absolute octahedron density $\epsilon n^5$ in the whole square. Density loss is
double-exponential in $b$.

**(4) Mechanism.**
- §2: dependent random selection (Lemma 2.6, pass to a random neighbourhood $N(v)$) gives "C-well-defined completion
  operations" (Theorem 2.2, density $\epsilon^{10}$).
- Then disc and van Kampen replacements.
- The metric group is the presented group $G_P$ with metric $(1/b)\cdot$area (local attack-log 2.1).
- Plünnecke is explicitly unavailable.

**(5) Local objects.**
- The host itself.
- Octahedra are ordered rectangle pairs with equal label words: $\sum_{\mathbf b}q(\mathbf b)^2$, where $q$ is the
  word multiplicity of word-repetitions (1) at $m=4$, or $q(t,u,w,v)$ in neighbour-paths (4).

**(6) Available.** [CONDITIONAL]
- neighbour-paths (4) and word-repetitions (1) say almost all rectangles, weighted by
  $M^{[m]}_{S_{il}}$ or $|S(\mathbf b)|/n$, have word multiplicity $\ge\epsilon n$.
- even-returns, near (3), already counts "ordered pairs of copies" at scale $n^5$.
- **If** the total weight is $\Omega(n^4)$, then the host has $\Omega(n^5)$ octahedra and **Theorem 1.9 applies to the
  host**.
- *Session A should confirm the positivity of that weight.* It should follow from the half-cap cuts if
  four-label common neighbourhoods have density bounded below on rectangles. That is not automatic.

**(7) Missing.**
- Nothing for applying Theorem 1.9.
- What is missing is a way to turn its conclusion into $N\gg n^2$.

**(8) Transfer lemma (the "metric Solymosi" lemma, [OPEN]).**
- *Setting:* $(\phi,\psi,\omega)$ is a $1/b$-approximate labelling of a $\kappa$-dense piece into a metric group,
  1-separated in all parts.
- *Claim:* the piece contains $\ge f(\kappa,b)\,n^2$ configuration-(a) witnesses, with
  $f(\kappa,b)\to\infty$ as $n\to\infty$ (for suitable fixed $b$).

**(9) Attempt and obstructions.**
- (i) *Abelian $G$* (or a separated abelian quotient): handled by thm:metric, which gives $\Omega(n^3)$ intercalates.
  [LOCAL PROOF]
- (ii) *Exact groups* (the $b=\infty$ case, the discrete metric): Solymosi's Theorem 6 (E4) gives
  $\ge\mu|A_0|n^2$ configuration-(a) quadruples with $|A_0|\ge e^{\nu\sqrt{\log n}}$. **This is superquadratic, so it
  already contradicts $N\le Cn^2$.** [VERIFIED LITERATURE] Note that $n^3$-supersaturation in arbitrary groups is
  *open*: Solymosi conjectures $\xi n^3$.
- (iii) *General metric groups:* Solymosi's algebra needs a set $A_0$ of **pairwise commuting** elements with the
  labelling dense on a coset product $\ell A_0\times A_0r$.
  - Metric replacement: about $e^{\nu\sqrt{\log n}}$ elements, pairwise $(1/(10b))$-commuting.
  - In $G_P$, a commutator of van Kampen area $<b$ is itself a bounded-size host configuration. So "metric Pyber" is a
    statement that the host contains many bounded commutator discs.
  - This is GL's open "rough approximate group" description problem. Local Theorem D (attack-log 3.1) solves it only
    for compact Lie models via a torus.
- **Chain.** Host ⇒ $\Omega(n^5)$ octahedra (conditional) ⇒ GL piece ⇒ [metric Solymosi] ⇒ $N\gg n^2$, a
  contradiction. This would exclude the half-regime host **outright**. Expect it to be roughly as hard as the target.

**(10) Next step.** Confirm (6) in the local notes; it is cheap. Then attempt metric Solymosi in the special case
where $G$ is the GL group of a host already carrying the §12.286 approximate $\mathbb F_2^h$ quotients. Those give an
abelian quotient of every fixed size, so the obstruction is the kernel. Compare Spread: kernel $S_3^d$.

---

## E2. Fox–Sudakov, dependent random choice

**(1) Reference.** Random Structures Algorithms 38 (2011), arXiv:0909.3271.

**(2) Exact statements.** [VERIFIED LITERATURE]
- **Lemma 2.1.** If $d^t/n^{t-1}-\binom nr(m/n)^t\ge a$, there is $U$ with $|U|\ge a$ in which every $r$-set has
  $\ge m$ common neighbours.
- **Lemma 5.1 (pairs, bipartite).** If $e(G)=c|A||B|$ and $0<\epsilon<1$, there is $U\subset A$ with
  $|U|\ge c|A|/2$ in which a $(1-\epsilon)$ fraction of ordered pairs have $\ge\epsilon c^2|B|/2$ common neighbours.
- **Proposition 4.1.** "All pairs" is impossible in general.

**(3) Hypotheses.** None beyond the edge count. **No positive density is needed.**
- Losses are polynomial: $c^2$ for pairs, $c^t$ for $r$-sets.
- Theorem 3.5 runs at density $2^{-\omega^2/2}$ with growing $t$.

**(4) Mechanism.** Take the common neighbourhood of $t$ random vertices, then delete bad $r$-sets.

**(5) Local objects.** Lists of correlated labels: a positive fraction of $I$-columns whose energy lies in a band of
rank $\le C(1+\tau_B)$ (label-product-bands (1), comparison-traces (3)). The list has relative density
$c\sim1/\tau_B$ (in Spread: frequency classes at level $j$, density $1/(m2^j)$).

**(6) Available.** Everything Lemma 5.1 needs.

**(7) Missing.** Nothing for DRC itself.

**(8) Transfer.** [LOCAL PROOF, trivial] Inside a list of relative density $c=1/\tau_B$:
- Lemma 5.1 gives $U$ of relative size $c/2$.
- Most pairs in $U$ have $\ge\epsilon|B|/(2\tau_B^2)$ common witnesses, which is nontrivial while
  $\tau_B=o(|B|^{1/2})$.

**(9) Obstruction.** [LOCAL PROOF for the location of the loss; heuristic accounting for the exponents] The loss is downstream, not in DRC.
- A pair-based witness count gives $N\gtrsim|U|^2\cdot|B|/\tau_B^2$, roughly $n^3/\tau_B^{4}$ for $|U|\sim n/\tau_B$.
  This beats $Cn^2$ only if $\tau_B\le n^{1/4-\delta}$, or $n^{1/2-\delta}$ with a linear common-neighbourhood count.
- Spread has $\tau_B=n2^{-d}\asymp n/\log n$, from the trace formula $n\cdot\Pr(\text{commute})$ and
  $2^d\asymp\log n$.
  - Spread **does not defeat DRC**, but it lives entirely in the near-linear-$\tau_B$ window where polynomial losses
    are fatal.
  - Any regularity, removal or DHJ step after DRC needs **positive** relative density, and fails outright.

**(10) Next step.** Split Objective A by $\tau_B$. There is no local upper bound beyond $\tau_B=o(n)$.
- For $\tau_B\le n^{1/4-\delta}$, polynomial-loss arguments (DRC + Cauchy–Schwarz) are viable.
- The near-linear window is where Spread lives, and needs a structurally different argument (E5).

---

## E3. PFR / Marton: Gowers–Green–Manners–Tao

**(1) Reference.** arXiv:2311.05762, Ann. Math. 201 (2025); torsion version arXiv:2404.02244, Ann. Fac. Sci.
Toulouse (2026).

**(2) Exact statements.** [VERIFIED LITERATURE]
- **2311.05762 Theorem 1.2.** For $A\subset\mathbb F_2^n$ with $|A+A|\le K|A|$, $A$ is covered by $\le2K^{12}$ cosets
  of a subgroup of size $\le|A|$. Liao (2404.09639) improves $C$; ar5iv reports 11, a search snippet reports 9.
- **Corollary 1.4.** For $f:\mathbb F_2^m\to\mathbb F_2^n$ with $|\{f(x)+f(y)-f(x+y)\}|\le K$, $f=g+h$ with $g$
  linear and $|\mathrm{im}\,h|=O(K^{C})$.
- **Theorem 1.8.** Entropic version.
- **2404.02244 Theorem 1.1.** If $G$ has torsion $m$ and $|A+A|\le K|A|$, then $A$ is covered by $(2K)^{O(m^3)}$ cosets
  of $H\le G$ with $|H|\le|A|$.

**(3) Hypotheses.** An exact finite set in an ambient abelian group with small doubling. For Corollary 1.4: a group
domain and an exact error set of size $K$.

**(4) Mechanism.** Entropy decrement on the Ruzsa distance.

**(5) Local objects.** Sign-string labels $U,V,W\in\{\pm1\}^{I\cup J}$ (profile-blocks (1)). The approximate
$\mathbb F_2^h$ additions of §12.286.

**(6) Available.** Exponent two, and approximate additivity in the Hamming metric.

**(7) Missing.**
- (a) **No ambient group on the domain.** The domain is a Latin square, so there is no $f(x+y)$.
- (b) The error set is a Hamming ball of radius $o(1)$ in $\mathbb F_2^{|I|}$, of size $2^{H(o(1))|I|}$, not $K$.
- (c) There is no exact small-doubling set: the label strings have doubling $\approx n$, not $O(1)$.

**(8)–(9) Obstruction.** [COUNTEREXAMPLE TO PROPOSED INFERENCE] "Apply PFR to the profile strings" is not
well-posed. Within one profile class (diameter $o(1)$) the strings form a set of doubling about $|{\rm class}|$, and
PFR returns nothing beyond the trivial cover.
- The only legitimate PFR entry point is the bounded quotient: the §12.286 approximate $\mathbb F_2^h$ map, $h$ fixed.
- There, exact structure is already available by finiteness, so PFR adds nothing.

**(10) Next step.** None. Discard PFR for Objective A.

---

## E4. Solymosi, (7,4) in finite groups; Nenadov–Sudakov–Tyomkyn; Long

**(1) Reference.** Solymosi, CPC 24 (2015) 680–686, arXiv:1309.0133. NST, Math. Proc. Camb. Phil. Soc. (2020),
arXiv:1902.07614. Long, arXiv:1902.07693.

**(2) Exact statements.** [VERIFIED LITERATURE]
- **Solymosi, Theorem 1.** Triples $(a,b,ab)$ with $|S|\ge cn^2$ contain 7 points spanning 4 triples.
- **Solymosi, Theorem 6.** $\ge\mu|A_0|n^2$ quadruples $(\alpha,\beta),(\alpha,\gamma),(\delta,\gamma),(\delta,\beta)$
  with $\alpha\beta=\delta\gamma$. Here $A_0$ is abelian, $|A_0|\ge e^{\nu\sqrt{\log n}}$ (Pyber), and $\mu=\mu(\kappa)$.
  He *speculates* the right count is $\xi n^3$.
- **NST, Theorem 1.3.** Existence of $k$ triples on $\le\min(k+3,8\sqrt k)$ points, with no count.
  - The proof uses an Erdős–Straus abelian subgroup, then density Gallai–Witt and multidimensional DHJ.

**(3) Hypotheses.** An **exact** group table, with positive density.

**(4) Mechanism.**
- Find an abelian subgroup $A_0$ and a dense coset product.
- Build a 4-partite 3-graph on $(ac,cb,acb,c)$.
- Apply Frankl–Rödl $K_4^{(3)}$ removal.
- Commutativity $c_1c_2=c_2c_1$ closes the configuration.

**(5)–(7).** Spread is an exact group table, so Theorem 6 applies to it and is consistent with $N=\Omega(n^3)$.
- For the host: no exact group piece is known to exist.
- Theorem 6 is the **exact $b=\infty$ endpoint of E1(8)**.

**(8) Transfer** (to the GL output). See E1(8)–(9). The missing input is a metric Pyber: many pairwise approximately
commuting elements with a dense labelled coset product.

**(9) Observation.** [VERIFIED LITERATURE + LOCAL PROOF]
- For the local hypothesis $N\le Cn^2$, **superquadratic** counts suffice, and Solymosi gives
  $e^{\nu\sqrt{\log n}}n^2$.
- So the local programme never needs the open $n^3$ group result. This sharpens attack-log 4.3, which cites the
  $n^3$ question.

**(10) Next step.** Write metric Solymosi as an explicit lemma with the GL metric $(1/b)\cdot$area. Identify exactly
which bounded-area discs play the role of commuting pairs (E1(9)(iii)).

---

## E5. Neumann, commuting probability (new connection)

**(1) Reference.** P. M. Neumann, Bull. LMS 21 (1989). Amplified forms: Eberhard, arXiv:1411.0848, Theorems 2.3–2.4.

**(2) Exact statement.** [VERIFIED LITERATURE, as stated in secondary sources; the precise bounds were not re-read]
If $\Pr(xy=yx)\ge\epsilon$, then $G$ has a normal $R$ with $|G:R|$ and $|[R,R]|$ bounded in terms of $\epsilon$.

**(3) Hypotheses.** An exact finite group.

**(4) Mechanism.** Counting via centralizers and class equation.

**(5) Local objects.** The crossed fourth trace $\tau_B$ (comparison-traces (1)). In a group table it equals
$n\cdot\Pr(\text{commute})$ (spread-label-model §3). So **$\tau_B/n$ is the Latin-square commuting probability**, and
the local fact $\tau_B=o(n)$ (comparison-traces (2)) is the analogue of "commuting probability $\to0$".

**(6) Available.** $1\ll\tau_B=o(n)$.

**(7) Missing.**
- A Latin-square Neumann theorem.
- Any lower bound $\tau_B\ge n^{1-o(1)}$ or upper bound $\tau_B\le n^{1-\delta}$.

**(8) Candidate transfer.** [CONJECTURE]
- Claim: if a dense mark has crossed trace $\tau\ge n/T$, it contains a piece of relative density $T^{-O(1)}$ admitting
  an approximate labelling into an abelian-by-bounded metric group.
- Spread fits this: $T=2^d$, with the abelian subgroup $A_3^d\times(\text{2-part})$ of index $2^d$.

**(9) Obstruction.**
- Even granting (8), the abelian piece has **vanishing** relative density $T^{-O(1)}$, and in Spread it has **odd**
  order part $\mathbb Z_3^d$, so it has no intercalates.
- One then needs configuration (a) (squares) at density $T^{-O(1)}$. That requires multidimensional Szemerédi with
  usable bounds, which is impossible at $T\asymp\log n$ with known bounds.
- **This explains structurally why the relative density $1/\tau_B$ appears and why it is lethal for DHJ/removal-based
  closing steps.**

**(10) Next step.** Use $\tau_B/n$ as the organising parameter. A useful local lemma would be any bound
$\tau_B\le n^{1-\delta}$ at saturation. That would move Objective A into the polynomial-loss window of E2.

---

## E6. Density Hales–Jewett and Croot–Sisask (inputs of thm:metric)

**(1) Reference.** Polymath, arXiv:0910.3926, Theorem 1.4. Croot–Sisask, arXiv:1003.2978.

**(2)–(4).** [VERIFIED LITERATURE, standard] DHJ: density $\delta$ subsets of $[k]^m$ contain a combinatorial line
for $m\ge m_0(k,\delta)$. Croot–Sisask: sampling-based almost-periods of convolutions.

**(5)–(9).** These are used correctly in thm:metric: fixed alphabet, fixed density.
- They are the reason thm:metric needs positive density (E2(9), audit §4.1).
- Croot–Sisask has polynomial-type dependence in its abelian form; DHJ does not.
- **The bottleneck is DHJ, not Croot–Sisask.**

**(10) Next step.** For intercalates alone ($d=1$, exponent two), test whether a Croot–Sisask/Bogolyubov-type argument
could replace DHJ with quasi-polynomial bounds.
- The target is squares $\{x,x+g\}\times\{y,y+g\}$ in a dense subset of $G\times G$ with $G=\mathbb F_2^h$ (exact case).
- [OPEN; likely hard] This is the 2-D "squares" problem in $\mathbb F_2^n\times\mathbb F_2^n$, for which no
  polynomial bounds are known to me.

---

## E7. Brandt's quadrangle criterion; 99% rigidity (Drápal, Levi)

**(1) Reference.**
- Gowers–Long Proposition 1.4 (Brandt).
- Drápal, Eur. J. Combin. 13 (1992) 335–343. Statement via secondary sources: Ivanyos–Le Gall–Yoshida
  arXiv:1107.0133, and Vojtěchovský–Wanless arXiv:1509.05660.
- Levi's 99% theorem, as cited in GL §1.

**(2) Statements.** [VERIFIED LITERATURE, secondary for Drápal]
- A Latin square satisfying the quadrangle condition is a group table.
- Distinct non-isomorphic group tables differ in $>|G|^2/9$ cells (later $2|G|^2/9$; $\ge n^2/4$ for 2-groups).
- GL attribute to Levi: with associativity density near 1, $\phi(x\circ y)=\phi(x)\phi(y)$ holds for almost all pairs.

**(5)–(9).** The local host is in a "1%" regime. The quadrangle condition is a **closure** (no violations), while the
host is (conditionally) octahedron-rich: oct + viol $\ge\kappa^8n^5-n^4$ (attack-log 3.2).
- 99% rigidity would apply only after GL Theorem 1.11 produces a quadrangle-condition piece.
- Such a piece is a *partial* square, which is not covered by Brandt.

**(10) Next step.** Low priority.

---

## E8. Gishboliner–Solymosi, arXiv:2606.25931

**(2) Statement.** [VERIFIED LITERATURE, abstract] A linear $r$-graph with
$\ge\frac{(k-2)n^2}{r^2((r-2)(k-2)+1)}+\frac nr$ edges has $k$ edges on $\le(r-2)k+3$ vertices. For triple systems the
density is about $2(k-2)/(3(k-1))$; at $k=4$ this is $4/9$.

**(9).** This is an existence result above a density threshold, proved by local averaging. It has no inverse
content. Local memory already records it as the prior art for the 4/9 bound. There is nothing further for
Objectives A or D beyond that.

---

## E9. Quantitative BSG (Balog–Szemerédi; Gowers; Sudakov–Szemerédi–Vu; Schoen)

**(2)** [LITERATURE, standard; exponents not re-verified this session]
$E(A,B)\ge|A|^{3}/K$ gives $A'\subset A$ with $|A'|\ge K^{-O(1)}|A|$ and $|A'-A'|\le K^{O(1)}|A|$.

**(5)–(9).**
- The local box norm (§12.291) is $\mathbb E_{\rm boxes}\Gamma^2\ge c$ with $\Gamma=\mathbb E_i\prod_j q_i(k_j)$.
- In a group table this equals $\mathbb E_{i,i'}\|q_iq_{i'}\|_{U^2}^4$, an **average of products' $U^2$ norms**, not an
  additive energy of one set.
- BSG needs an energy statement for a **single** set or graph in an ambient group. The analogue here would be the
  graph $\{(k,Q(k))\}$ of the code map, with box-relations as "additive quadruples".
- Without an ambient group on labels, BSG has no host. GL is precisely the Latin-square replacement, and it requires
  exact collisions (octahedra), not biased code sums.

**[COUNTEREXAMPLE TO PROPOSED INFERENCE]** "Positive box norm ⇒ (via BSG) dense 99%-labelling."
- Spread satisfies the hypothesis.
- If thm:metric holds, Spread has no dense separated abelian labelling (audit §4.3).
- A nonabelian metric labelling (Spread's $G$ itself) does exist, so only the abelian conclusion is refuted.

---

## E10. Bateman–Katz, arXiv:1104.2862 (low relevance)

[LITERATURE, main theorem only, from memory and not re-fetched] Cap sets in $\mathbb F_3^n$ have size
$O(3^n/n^{1+\epsilon})$. The engine is a structural dichotomy for the large spectrum: high additive energy forces
concentration on low-dimensional subspaces, otherwise higher-energy counting applies.

**Transferable idea.** An energy-increment dichotomy on the **set of frequencies**. In Spread, the frequency map $r$
is arbitrary, and its levels are disjoint and spread. Any energy statement about frequencies must come from host
hypotheses ($N$, $K_3$), because the tests are blind to $r$ (§12.295). No direct transfer.
