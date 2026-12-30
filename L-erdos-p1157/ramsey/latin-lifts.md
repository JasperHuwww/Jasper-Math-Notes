# Complete Latin lifts and the difference between synthetic and least marks

[PROOF, provisional hand proof] The first part identifies the actual least marks on arbitrary complete Latin lifts. The second part gives a conditional obstruction to strengthening [marked sign arrays §1](../marked-sign-arrays.md) using only the two rectangle bounds, angular invariance and signed cuts. The construction is relative to any hypothetical half-regime sequence. It does not construct such a sequence.

## 1. Basic counts

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$. Replace each vertex by a fibre of $q$ copies and each edge $e$ by an arbitrary full Latin table of order $q$ on its three fibres, independently of the tables used at other edges. Denote the lift by $\widetilde E$, of order $nq$. The shadows are exact pullbacks and the density is unchanged.

At any one of the three parts, let $C$ count ordered pairs of cells at a common vertex with both opposite crosses occupied, **including** repetitions. Then $\widetilde C=q^3 C$ since there are $q$ common tags and $q$ choices for each of the two remaining input tags. In a tripartite linear system the sum of the three $C$ is comparable up to absolute factors to $|E|+N$, where $N$ counts four-edge sets on at most seven vertices. Indeed each nonrepeated pair with both crosses gives a witness. Conversely a witness has at least two vertices on each side, since one common vertex would force four on each of the others. Thus its sizes are $2,2,2$ or a permutation of $2,2,3$. On two size-two parts it fills a rectangle and has a repeated third value on a diagonal. The witness has only boundedly many descriptions. In particular
$$
      |\widetilde E|+\widetilde N\asymp q^3(|E|+N).
$$
A half-regime sequence stays in that regime with no upper bound on $q$. In that case $\widetilde R=1+\widetilde N/(nq)^2\asymp qR$, $R=1+N/n^2$.

Let $\widetilde S$ be arbitrary lifted labels, with $\beta_s$ the selected proportion of the fibre at $s$. In the notation of [reverse words (3)](../reverse-words.md), the lifted unsigned three-step count on $\widetilde S^2$ is the base count weighted by $\beta_b\beta_s$ on the two labels, in full denominators. The same holds for each centre bit. Indeed the four variables $p,t,b,s$ are free and every defined output projects to the prescribed base output. The definitions include repeated indices.

## 2. The least invariant support descends

For $b,s$ let $W_b(p,s)$ be the number of unmasked disagreement triangles at testing row $p$, divided by $n$ as in [angular support §7](angular-support.md), before trimming and without label restriction. Set
$$
 B(p,s)=\mathbb E_b\beta_b W_b(p,s),\qquad W_\beta(p,s)=\beta_s B(p,s).
$$
Use tildes for quantities in the lift and an upward arrow for pullback. With row tag $u$ and label tag $v$ one has exactly
$$
 \widetilde W((p,u),(s,v))=1_{\widetilde S}(s,v) B(p,s),
 \qquad
 \widetilde A\widetilde W=(A W_\beta)^\uparrow,\qquad
 \widetilde A J^\uparrow=(AJ)^\uparrow .                           \tag{1}
$$
Here $A$ is the angular average on row-label pairs over independent uniform symbols, a partial pullback with zeros. For the first identity fix the two lifted labels. Each triangle in the base has $q$ choices of the tag at its inner row. This determines all other vertices, and the holes and test signs depend only on the base. Conversely every lifted triangle projects to one since holes project to holes. For the middle identity, averaging over the tag at a fixed moving symbol makes the new label tag uniform by Latin uniqueness. The new row tag is irrelevant to the first formula. This uses completeness of every table but no consistency between tables.

Take a half-regime sequence, passing to an extraction on which the least invariant supports exist as in [angular support §2](angular-support.md). Here only the coverage and invariance line of its (2) is needed. The discounted sum and slow threshold in that proof produce these least supports for arbitrary weights in $[0,1]$ without a multiplier assumption. Write $L_\beta$ for the least one on the base with weight $W_\beta$. Then the lifted least one satisfies
$$
                    \boxed{\quad\widetilde L=L_\beta^\uparrow
                              +o_{L^1}(1).\quad}                  \tag{2}
$$

Indeed $L_\beta^\uparrow$ is invariant in mean and covers $\widetilde W$ by (1) and averaging the tags. For the reverse inclusion let $\widetilde D$ be any invariant covering indicator. Invariance and self-adjointness imply
$\langle1-\widetilde D,\widetilde A^j\widetilde W\rangle=o(1)$ for every fixed $j\ge0$. For $j\ge1$ this gives
$\langle1-\widetilde D,(A^jW_\beta)^\uparrow\rangle=o(1)$ by (1). For $j=0$ on this latter list use invariance once again:
$$
 \langle1-\widetilde D,(A W_\beta)^\uparrow\rangle
      =\langle\widetilde A(1-\widetilde D), W_\beta^\uparrow\rangle
      =\tfrac14\langle1-\widetilde D,W_\beta^\uparrow\rangle+o(1).
$$
The degree estimate $A1=1/4+o_{L^1}(1)$ follows from the shadow cuts. The bounded discounted sum of the base iterates is therefore covered after pullback. Test on each fixed positive level of this sum before taking the slow threshold, as in angular support §2. This proves that $L_\beta^\uparrow$ is contained in $\widetilde D$ in mean. Taking the two least supports proves (2). The proof applies also with rows and symbols exchanged. Trimming a vanishing total discrepancy weight does not change the class of invariant covers.

In particular the nonzero normalized singular values of a pulled-back matrix are the original normalized singular values, by tensoring with the normalized all-ones matrix. The approximation in (2) preserves its normalized squared energy up to vanishing error. Arbitrarily large tag tables alone cannot add positive escaping energy to a step-approximable least support. This statement concerns the corresponding weighted base list, not a prescribed unweighted square.

## 3. A conditional obstruction at the level of arbitrary marks

Specialize all tag tables to $w=u+a$ on $V=\mathbb F_2^{2l}$ of order $q=4^l$, with $l\to\infty$. Use $u,a,w$ for the tags of a real edge and $v$ for the tag of the independent test label. For $r,t\in\mathbb F_2^l$ put $Q(r,t)=r\cdot t$ and let $B$ be the nondegenerate polar form of $Q$. Define synthetic marks
$$
     J_X(u,v)=1_{\{Q(u+v)=0\}},\qquad
     J_Z(w,v)=1_{\{Q(w+v)=0\}} .
$$
Each mark is exactly angularly invariant. At a fixed symbol tag $c$ the new pair has tags $(c+v,c+u)$, preserving the sum, and similarly for the dual move. Both marks have cut limit $1/2$ since
$$
             (-1)^{Q(u+v)}=(-1)^{Q(u)}(-1)^{B(u,v)}(-1)^{Q(v)}
$$
and the central matrix has orthogonal rows of squared length $q$. The normalized operator error is $1/(2\sqrt q)$ including after pullback. The signed marks have vanishing cut norm in the half regime, since the base sign has vanishing normalized operator norm and taking the tensor product with a bounded tag mark cannot enlarge it. These marks have rank at most $q$. If $R\to\infty$, one may arrange $q=R^{o(1)}\to\infty$ so even their ranks are subpower in $\widetilde R$. We make no unconditional rank assertion for the signed marks.

Choose an edge mark and label-pair mark by
$$
     U=1_{\{a\ne0,\ Q(a)+B(a,u)=1\}},\qquad
     D=1_{\{B(a,v)=0\}} .
$$
They retain $(1-1/q)/4$ of the edge-test mass by nondegeneracy. On every retained pair,
$$
              Q(u+v)+Q(w+v)=Q(a)+B(a,u)+B(a,v)=1 .
$$
Thus the two marks are complementary there. No sign pair can occur with both, even though the assumptions used for [marked sign arrays §§1–3](../marked-sign-arrays.md) hold. Each centred tag matrix $J-1/2$ has all $q$ normalized singular values equal to $1/(2\sqrt q)$. This illustrates the escaping bands of [escaping bands §1](escaping-bands.md) for arbitrary marks.

The example does not give the needed coverage. In fact for any $\widetilde S$ as in §2 the fraction of total lifted discrepancy missed by either mark is $(1-1/\sqrt q)/2$ whenever the total is positive, using the discrepancy in the appropriate orientation. For fixed $v$ the row tag is uniform in (1), and the quadratic form has bias $q^{-1/2}$ by summing over its second input. At positive lower label density the total has positive lower limit by [three-input paths (1)](three-input-paths.md). Thus even a nonminimal cover cannot be obtained this way. In particular this obstruction does not rule out simultaneous tests for the actual least supports.

## 4. Checks

[DATA] [Finite checks](check_latin_lifts.py), seed 1157346, used 60 partial cyclic bases, randomly permuted Latin tables on individual edges and binary group lifts. They checked 180 angle counts, 60 comparisons with the weighted centre counts and 22,140 positions for both discrepancy and first angular average. The direct four-edge enumerations on 61 small tables found 1,956 witnesses. The 13 group cases with positive discrepancy all obeyed the missed-mass formula. At tag orders 4, 16 and 64 the script checked 4,368 orthogonality and bias comparisons, 266,304 angular symmetries and 65,484 retained complementary pairs. The finite tests do not supply a half-regime example.
