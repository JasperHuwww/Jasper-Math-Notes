# P1 via two disjoint random restrictions

Local research, 2026-12-27. [PROOF] denotes a mathematical argument in this file. Only the [box lemma](review-lean/P1085Box.lean) and [one-round fragment bounds](review-lean/Fragment.lean) have local Lean checks here, with the latter conditional on domination of the shifted law. See the [independent paper review](independent-review.md). ProofMesh note #20077 summarizes the research. No full theorem was submitted.

## Result and scope

Use the model of [D53, D57, D59](balanced-k22-node.md) and [P1](problem-labelled-AK.md).
At each prime p a word alternates class digits from [p²] and labels from [p]. A pair is handled if at some prime its first difference is a label. **Every distinct pair must be handled at some allowed prime.** For every positive integer d with prime factors in the allowed set, prescribing the class prefixes through depths v_p(d) leaves at most C₀(1+A/d²) members, regardless of labels. Assume C₀ ≥ 1 and A ≥ 1.

**Theorem 1 [PROOF].** Fix C ≥ 1, 0 < a < 1 and 0 < β < 1. Put L large, P=L^a, Q=L^C, α=(1+β)/2. With handler primes in [P,Q], at **arbitrary depths**, the size is at most

    4 C₀ Q² A^α.

The same statement holds if each prime has a fixed available word length common to all members, with capacity required only at available depths. The threshold for L depends on a,C,β. The parameter L stays fixed even inside cells with scale much smaller than exp(L).

**Corollary 2 [PROOF].** In P1 with all handler primes ≤ (log A)^C, the size is at most A^(1/2+o(1)) as A tends to infinity for fixed C,C₀. This includes the isolated members and allows arbitrarily many repeated first classes per prime within the alphabet bound.

Indeed take L=log A, a=1/2 and retain a common vector of first labels at p<P by pigeonholing. The loss is at most exp(P log P)=A^o(1). No retained pair can be depth-one handled at these primes. Apply Theorem 1 to the remaining primes and then let β be arbitrarily small. The same proof works when the small primes have usable depths h_p with Σ_{p<P} h_p log p=o(log A), by fixing those label prefixes. The cost here is paid **once**. This does not yet treat unrestricted depth at the smallest primes.

**Update.** Theorem 3 in §7 extends the exponent to arbitrary depths at all these primes. See the [joint rank audit](joint-rank-audit.md) for a second finish and the [grid proof](grid-three-restrictions.md) for a geometric application. The stronger conjectural polylogarithmic factor over √A and the real 3-D unit-distance problem remain separate questions.

## 1. Common labels and the rank test [PROOF]

In depth one, choose a set S_x of primes per member. Draw one independent uniform label for each (p,class) and use the same draw for every member. Put d_x=∏_{p∈S_x}p. Let Z_x be d_x times the indicator that all chosen labels of x match. Then E Z_x=1 and K=E ZZᵀ is positive semidefinite. With I_{xy} the primes selected by both at which their classes agree,

    K_{xy} = 0 if they disagree in any label on I_{xy},
             ∏_{p∈I_{xy}}p otherwise.           K_{xx}=d_x.

For any R≥1 let M_R=Σ_{d≤R}d³. With D_{xy} the product of all handling primes, the following inequality uses ordered off-diagonal pairs:

    n²/M_R ≤ Σ_x d_x + Σ_{x≠y, D_{xy}>R} K_{xy}.                 (1)

Proof. On a set where all pair products are ≤R, the truncated inclusion-exclusion matrix from [the rank calculation](../arithmetic-tensor-geometry/applications.md) is the identity. More explicitly, sum (-1)^|T| times the indicator of simultaneous handling on T over prime sets with product ≤R, including the all-ones term for the empty set. Each summand has at most (∏_T p)³ row types. Thus this set has size ≤M_R. In the graph of pairs with D>R, for any nonnegative weights z with sum one the mass of diagonal and ordered edges is ≥1/M_R. To see it, whenever two adjacent vertices have positive weight, move their combined weight to just one endpoint. Their internal contribution is fixed and the rest is affine, so one choice does not increase the mass. Repeat to reach an independent support and use Cauchy–Schwarz. Apply the homogeneous inequality to z=Z and use E(Σ Z)²≥n².

For T>R, the term D>T in (1) is at most

    (max_x d_x) C₀ n (QT + 2A/T).

For fixed x stop multiplying shared handling primes just after crossing T and sum the class capacities over T<d≤QT. The remaining middle term is a **weighted** count. Even one matched label inflates it by p. The next argument couples two restrictions with identical marginals and disjoint selected atom sets. It controls all remaining pairs together, without paying max d_x.

## 2. A small list of important classes per member [PROOF]

Assume a counterexample to Theorem 1. Pass to a cell of scale B≥1 maximizing the ratio of size to B^α, including the original family as an option. A cell prescribes both class and label prefixes of total modulus m and has scale A/m². There are finitely many relevant nonempty cells. Discard these fixed prefixes in the chosen cell. Validity and capacity survive, including at the same prime when further digits remain. For finite words maximize only over available prefixes and remove any prime whose digits are exhausted. In particular P1 with a single digit pair needs only the given squarefree capacities. Write X for this family and n=|X|>4 C₀ Q² B^α.

For any set of first classes at distinct primes of product d≤√B, its joint class has size ≤n d^{-β}. Indeed split by the d possible label vectors and use maximality for the resulting cells of scale B/d². This argument uses the label alphabets and works even with later handling at the same prime.

Write U={(p,c)}, u_p(x)=(p,c₁^p(x)), v_p(x)=|{y∈X:u_p(y)=u_p(x)}|/n. For a fixed prime set T of product d,

    Σ_{x∈X} ∏_{p∈T} v_p(x) ≤ C₀(1+B/d²).                    (2)

Group by the joint class, bound its multiplicity by capacity, and sum the products of marginal probabilities over all tuples. This is the box inequality of D57.

Set s=P^{-β/4}. Except for o(n) members, there exists a set H_x of their first-class atoms with

    ∏_{(p,c)∈H_x} p ≤ √B,      Σ_{p:u_p(x)∉H_x} v_p(x) ≤ s.     (3)

Here and below the small error is uniform in B≥1. To prove this, fix a bad x. Starting at the empty list, append an unused prime with probability proportional to v_p(x) until the product first exceeds √B. At each step the denominator is >s by badness. The stopping time is at most m=⌊log(√B)/log P⌋+1. Summing probabilities of all ordered stopping lists and then applying (2), the number of bad members is at most

    2C₀ Σ_{j=1}^m s^{-j} · #{ordered stopping lists of length j}
    ≤ 2C₀ Q√B Σ_{j=1}^m (h/s)^j,     h=Σ_{P≤p≤Q} 1/p.

Indeed every stopping product is ≤Q√B, and the sum of reciprocal products of ordered lists of length j is ≤h^j. Since h≤1+log Q, for large L we have h/s≤P^{β/2}. Thus the bound is at most 4 C₀ Q√B P^{β/2} B^{β/4}=o(n). If no list can cross, there are no bad members.

Keep the good family G, with g=|G|≥n/2. For every nonempty atom set T,

    |{x∈G:T⊆H_x}|/g ≤ 2 P^{-β |T|}.                           (4)

Indeed co-occurring atoms have distinct primes and product ≤√B by (3), so the joint class bound applies. Also |H_x|≤k=⌈Q⌉. We will use (4) only for the short lists, and (3) for everything left off them.

## 3. Selecting a member inside a random set [PROOF]

Here is a self-contained spread argument. Fix any constant q∈(0,1/2). Give each atom an independent probability q of belonging to R. For any subfamily F⊆G of size ≥g/10,

    Pr[there exists x∈F with H_x⊆R] = 1-o(1).                 (5)

The estimate is uniform over these subfamilies. Work with the indices of F and normalized uniform weights, including repetitions of lists. By (4), the mass containing any nonempty T is ≤r^{-|T|}, where r=P^β/20.

Use b=⌈log₂ k⌉+1 independent rounds of Bernoulli sets W with inclusion probability u=q/b. Their union can be enlarged to have the law of R. At the start of a round the remaining lists S_i have size ≤l, initially k. They are subsets of their original lists, with their original weights. Each S_i together with the previously sampled sets covers some original list from F. Empty lists already give success.

For each i, take a current S_j contained in W∪S_i minimizing |S_j∖W|, breaking ties deterministically. Replace S_i by S_j∖W, a subset of S_i, discarding the index if the replacement has size >l/2. Make all replacements simultaneously. Both invariants persist. The expected discarded weight in this round, conditional on its input, is at most

    2^l r^{-l/2} u^{-l}.

Indeed let V=W∪S_i. For each V admitting a current list choose a canonical one S(V)⊆V independently of i. If i is discarded then |S(V)∖W|>l/2, hence |S(V)∩S_i|>l/2. For fixed V these indices have total weight ≤2^l r^{-l/2} by the subset bound. For fixed i the law of W∪S_i has density at most u^{-l} with respect to the Bernoulli law of W. Summation gives the estimate.

Replace l by ⌊l/2⌋ each time. The total expected discarded weight is o(1) since b=O(log L) and r is a positive power of L. If all weight is lost the discarded weight is one. Otherwise some final list is empty, proving (5).

Consequently one can sample from R an index X_R∈G or a failure symbol, using private randomness, so that success has probability ≥9/10, H_{X_R}⊆R on success, and each individual selection probability is ≤1/g. For completeness, send mass from Bernoulli outcomes R of supply Pr(R) to eligible indices of capacity 1/g. By the finite max-flow min-cut theorem the unmet mass is the maximum over F⊆G of

    |F|/g − Pr[there exists x∈F with H_x⊆R].

For small F this is ≤1/10 and for large F use (5). The flow divided by the supply gives the desired sampling rule.

## 4. A common law on two disjoint restrictions [PROOF]

For each atom independently put it in R only, S only, or neither with probabilities q,q,1−2q. For any fixed 1<t<2 and sufficiently small constant q=q(t)>0, every pair of nonnegative functions satisfies

    E f(R) h(S) ≤ ||f||_t ||h||_t.                            (6)

It suffices to prove this on one atom since conditioning on all but one atom and iterating the norm bound proves the product case. Normalize both t-norms to one, ignoring zero functions. Then f≤q^{-1/t}. The second derivative of z^t on this interval is bounded below by t(t−1)q^{(2−t)/t}. Hence, writing Δf=f(1)−f(0),

    1−E f ≥ [1−(E f)^t]/t ≥ (t−1)(1−q) q^{2/t} (Δf)²/2.

The first inequality uses the tangent at one. The second follows from the quadratic lower bound and Var f=q(1−q)(Δf)². The same holds for h. Since 1−(E f)(E h) is at least the average of the two deficits, it dominates q²|Δf Δh| once (t−1)(1−q)q^{2/t}/2≥q². The covariance is exactly −q² Δf Δh. This proves (6).

Apply the sampling rule of §3 to R and S with independent private randomness. Denote the outputs by x,y. For any I,J⊆G use (6) on the conditional selection probabilities, which are in [0,1]. It gives

    Pr[x∈I, y∈J] ≤ (|I| |J| / g²)^{1/t}.                      (7)

This is the joint control. The marginals alone would not give (7).

## 5. Contradiction [PROOF]

Both selections succeed with probability ≥4/5. If x,y succeed and share a first class u, at least one endpoint omitted u from its list because R and S are disjoint. Define B_u={x∈G:u occurs at x}, I_u={x∈B_u:u∉H_x}. By (3),

    Σ_u |I_u| |B_u| / g² ≤ (n/g) s ≤ 2s.

There are at most Q³ atoms. By (7), the union bound and Hölder, the probability of two successful selections sharing any first class is at most

    2 Σ_u (|I_u| |B_u| / g²)^{1/t} ≤ 2 (Q³)^{1−1/t} (2s)^{1/t} = o(1)

on choosing 3C(t−1)<aβ/4 and then fixing q as in §4. All arguments in §3 hold with this fixed q. Equal outputs also share a class if there is at least one prime. With no primes, validity gives n≤1 immediately. Thus there exist distinct members sharing no first class at any handler prime. This contradicts validity and proves Theorem 1.

## 6. Scope of the first argument

The proof in §§2–5 uses the common probability space to exclude all simultaneous class coincidences. It bypasses the need to bound the unweighted middle term in the rank test separately. The conflict with validity arises in a maximal-ratio cell, so this does not assert an unconditional upper bound on the number of intermediate pairs in an arbitrary family.

For primes below L^a acting at arbitrary depths, fixing labels only temporarily changes the scale. In particular a frozen label at 2 does not preclude handling at the next binary digit. Repeating the loss of Corollary 2 at each induction step is unjustified. Section 7 controls the cost by retaining a window in the maximization.

## 7. Fixed label windows close the arbitrary-depth gap [PROOF]

**Theorem 3.** In the full abstract digit model, for each fixed C≥1 and C₀, with all handler primes ≤(log A)^C, the size is ≤A^(1/2+o(1)), with **no depth restriction**. This implies the desired bound for N_iso as well. The argument permits a class alphabet of at most 3p² at every position, including the first digit after any previously fixed cell. The factor 3 only changes the atom count in §5. In Theorem 1 too, the first-class alphabet bound should be understood at every cell, as in D53.

Fix β,α as in Theorem 1. Take L=log A, P=L^(1/2), Q=L^C and for each prime p<P set

    h_p = ⌈(5/β) log P / log p⌉,     W = ∏_{p<P} p^{h_p}.

Then log W=O_β(P log P)=o(log A). At any cell of scale B≥1, impose a window consisting of **common labels for the next h_p digits at each p<P**, leaving the classes there unrestricted. Maximize size divided by B^α over both the cell and the windows. The original size is at most W times this maximum ratio times A^α by pigeonholing at the root.

Suppose the maximum exceeds 4 C₀ Q². Denote the maximizing family by X. All of §2 works for p≥P because passing to a cell at those primes leaves the windows unchanged. No argument in §§2–4 needs the validity assumption until the final contradiction.

For a prime p<P put d=p^{h_p}. Handling in X at p requires agreement in the next h_p class digits, since the labels already agree. Let J be any such joint class within X. If d≤√B, J lies in a genuine descendant cell of scale B/d². Keep all other windows and select a fresh common h_p-label vector in the new p-window, retaining at least |J|/d. Maximality yields

    |J|/d ≤ n d^{-2α},        |J|/n ≤ d^{-β} ≤ P^{-5}.

If d>√B, capacity instead gives |J|≤2 C₀. In particular |J|/n≤1/(2Q²). The window was **replenished only at p**. The first bound charges d rather than W and so is uniform in the number of earlier descents.

Use the same two selections on G as in §§3–5. At any p<P, the relative masses b_J=|J∩G|/g sum to one and have maximum O(P^{-4}) since Q≥P². By (7), the probability of both selected members landing in the same J is at most

    Σ_J b_J^{2/t} ≤ (max_J b_J)^{2/t−1}.

Take t<3/2 as well as satisfying the choice in §5. Summing over p<P gives o(1). The terms p≥P are o(1) by §5. Thus with positive probability both selected members have no possible handler and are distinct (equality falls in the same-class event at any available prime). This is impossible. The original family therefore has size ≤4 C₀ W Q² A^α. Letting β range over fixed positive constants proves Theorem 3.

**Check on boundary cases.** No cell below scale one is used for maximality. If there are no available primes, the family has at most one member. Missing primes may also be left out of the windows. Adding a factor 3 to the class alphabet affects the number of atoms only, not the label split. This proof uses neither a shift to virtual primes nor the assertion that a relative small prime has become large.
