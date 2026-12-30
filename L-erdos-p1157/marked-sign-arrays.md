# One invariant mark per directed incidence, with unrestricted label selection

[Provisional hand proof] We combine [angular rectangles](angular-rectangles.md), [angular support §3](ramsey/angular-support.md) and [moving glue §§1,3](ramsey/moving-glue.md). The last stage uses the ordering in [cross patterns §1](ramsey/cross-patterns.md). The quantifiers differ from [reused labels](ramsey/reused-labels.md). We allow digons, a joint restriction on the entire label tuple and the other cross signs. We prescribe **one** of the two invariant marks on each directed incidence.

## 1. Conditional rectangle test on each matching

Work at half density with $N=o(n^3)$ and $K(S)=o(1)$ for some moving dense $S\subseteq Y$. Use the extracted supports $L(p,s),L'(z,s)$ of angular rectangles §6. The proof of §§1–3 below needs only the half regime, the two rectangle bounds (2) there and
$$
             \|fL\|_\square+\|h^\top L'\|_\square=o(1).
$$
Here $h(s,z)=2H(s,z)-1$. All measures have full denominators. For a real edge $e=(p,b,z)$ and a label $s$ put
$$
  V_X(e,s)=L(p,s),\qquad V_Z(e,s)=L'(z,s),\qquad
  \chi(e,s)=(f(p,s),h(s,z)).
$$
For either fixed $\ell\in\{X,Z\}$, any $v\in\{\pm1\}^2$, and arbitrary indicators $D(b,s),U(e)$,
$$
 \boxed{\quad
  \liminf n^{-3}\sum_{e,s}U(e)D(b,s)>0
 \ \Longrightarrow\
  \liminf n^{-3}\sum_{e,s}U(e)D(b,s)V_\ell(e,s)1_{\{\chi(e,s)=v\}}>0 .
       \quad}                                                     \tag{1}
$$
In particular both input label coordinates can be outside $S$.

For $\ell=X$, at a positive fraction of $b$ the marked rows of the matching and the allowed labels each have positive relative size. At each such $b$ apply the uniform rectangle bound for $L$ and the cut bound for $fL$. Thus the mark and the first required sign hold on positive total mass. Now on the actual partial Latin position $(p,b)\mapsto z$ test $s$. Retain the position mark $U(e)$, the mask $D(b,s)$ and the mask on $(p,s)$ specifying $L$ and the first sign. Moving glue inserts the requested value of $h(s,z)$. For $\ell=Z$ start with $L'$ and $h$, then use $(z,b)\mapsto p$. This proves (1).

Equivalently, for each fixed $\delta>0$ the minimum of the matching-rectangle masses
$$
   n^{-2}\sum_{p\in P,\ s\in C}
         V_\ell((p,b,P_b p),s)1_{\{\chi((p,b,P_b p),s)=v\}}
$$
over $P\subseteq A_b,C\subseteq Y$ with $|P|,|C|\ge\delta n$ stays away from zero in probability over $b$. Assign value one to an empty minimum. Indeed select minimizing rectangles at the offending $b$ and discard the others, using (1) on the resulting masks. The same applies to the count over $p\in A_b$ alone in probability over $(b,s)$, by choosing the offending pairs in $D$ and using typical degrees. All these assertions use iterated lower tails, sending the small threshold down after taking the upper limit in $n$.

## 2. Finite arrays on arbitrarily chosen label tuples

Use a fixed list of $m$ independent labels $b_i$, with any joint $0,1$ mark on their tuple. At $b_i$ choose an independent edge $e_i=(p_i,b_i,z_i)$ possibly subject to an arbitrary separate edge mark. One may also take any fixed number of independent edges at each $b_i$, with different marks. Suppose the surviving mass is bounded below, with denominator $n$ for each label and $n$ for each edge given its label. For every sampled edge at $b_i$ and every $j\ne i$ one may specify simultaneously
$$
 \begin{split}
       &\chi(e_i,b_j)\text{ arbitrarily},\\
       &V_{\ell(i,j)}(e_i,b_j)=1,\qquad \ell(i,j)\in\{X,Z\}.
 \end{split}                                                       \tag{2}
$$
The choices can differ for repeated samples at the same label. The surviving mass is still bounded below.

Indeed before imposing any of the conditions, and after each successive one, the count given the labels factors over the individual sampled edges. To add one constraint at source $b_i$ and target $b_j$ freeze the other labels only. The existing factors for this particular edge give a single edge mark $U$, since this edge has not been tested yet at $b_j$. All remaining factors after summing out the other edges, including any previous reverse constraint, give a weight in $[0,1]$ on $b_i,b_j$. Apply (1), first restricting that weight to a fixed positive level of positive mass. If uniformity failed for the average, select contrary frozen fibres with old mass bounded below and new mass going to zero. This argument also allows the requested values and the choice of mark to depend on the label tuple by first splitting into finitely many cases.

For a double-positive incidence in (2), there is an actual triangle $(a,b_j,z_i),e_i,(p_i,b_j,c)$ with all outer pairs missing, up to negligible errors. In that case $V_X=1$ implies $L(a,b_i)=1$ by the move at $z_i$, and $V_Z=1$ implies $L'(c,b_i)=1$ by the dual move at $p_i$. Each exception costs $o(n^3)$ in the marginal at one source and target by the same accounting as [angular support (9)](ramsey/angular-support.md). Thus even both directions between two labels can carry genuine triangles with one prescribed outer mark each.

## 3. Including all six cross signs

If there is just one edge at each label slot, after (2) one may additionally specify **all**
$$
                           g(p_i,z_j),\qquad i\ne j,               \tag{3}
$$
with positive mass. To impose one such sign, freeze all other edges and the label $b_j$ of the target. Use $(b_i,z_i)\mapsto p_i$ and test $z_j$, so $p_j=T_{b_j}z_j$ depends on the test alone. All old factors involving $e_i$ and the label $b_j$ are position marks. All those involving $e_j$ and the label $b_i$ are masks on $b_i,z_j$. The reverse sign in (3), if already imposed, is a mask on $z_i,z_j$. Crosses to the frozen edges and the joint label restriction are allowed. Thus moving glue gives the next sign. The frozen axes cost $n^{2m-3}$ and the remaining axes $n^3$, with no conditioning loss. In particular with two edges this proves the conditional six-sign conclusion with the extra marks in both directions.

Without separate edge restrictions, for every fixed prescription the count in units $n^m$ given the label tuple stays away from zero in probability. Otherwise the offending tuples give a joint mark of positive density along a subsequence and have positive initial mass by the degree estimates. Repeated values in distinct independent slots and coincidences of coordinates can be dropped at cost $O_m(1/n)$ in the full denominator.

For repeated samples in §2 there is also a version of (3) if the edges in the added tests have **distinct source labels between different groups** and each label has just one designated representative participating in (3). Sum out all other samples after the labels are fixed, incorporating their counts into the joint weight. Two distinct representatives then have exactly the preceding masks. There is no assertion of (3) on two edges sampled at the very same label.

## 4. A limitation

Replacing $V_\ell$ by $V_X V_Z$ in (1) would require an additional argument. With output $z$ and test $s$ the second mark sees both that output and the test, so it cannot be declared an allowed mask. For two marks restricted to independent edge and label sets use angular rectangles §6 and [local discrepancy (8)](local-discrepancy.md). The simultaneous signs in (3) concern pairs of separately chosen edges. They do not give independent prescriptions at two positions identified by the scalar swap in square synchronization.

## 5. Three directions for arbitrary pair coefficients

Here and below assume $K(S)=o(1)$ as at the start of §1, and write $R=1+N/n^2\to\infty$. At each $b$ there is an orthogonal projection $\Pi_b$ on the rows, in the probability norm, with
$$
                          \max_b \operatorname{rank}\Pi_b=R^{o(1)} .
$$
It is chosen **before** the edge mark $U$. Let $u_b=n^{-1}\sum_{p\in A_b}U(p,b,P_bp)$. For $v=++,+-,-+,--$ in this order form four row vectors at each $b,s$,
$$
  e_v(p)=1_{A_b}(p) U(e)1_{\{\chi(e,s)=v\}},\qquad e=(p,b,P_b p).
$$
Consider the map
$$
                    \alpha\longmapsto\Pi_b\sum_v\alpha_v e_v.     \tag{4}
$$
For each fixed $\rho>0$ its third largest singular value stays away from zero in probability on $u_b\ge\rho$, with the full $(b,s)$ denominator. The same holds for the **least** singular value after restriction to any one of the four coordinate hyperplanes or to
$$
           \alpha_{++}-\alpha_{+-}-\alpha_{-+}+\alpha_{--}=0.    \tag{5}
$$
In the last case the actual functions tested are the entire span of $1,f(p,s),h(s,z)$. Here and below a lower-tail assertion on an event means that the limsup probability of the event intersected with a value at most $\delta$ tends to zero as $\delta\downarrow0$. All conclusions hold uniformly over sequences of marks, with no simultaneous pointwise choice of $U$ after seeing $s$.

Indeed take $\Pi_b$ to include the constant on $A_b$ and the column spaces of approximants to the eight matrices on $(p,s)$
$$
      1_{A_b} V_X 1_{\{f=\pm1\}},\qquad
      1_{A_b} V_Z 1_{\{h=\pm1\}},\qquad
      1_{A_b} V_X V_Z 1_{\{\chi=v\}} .
$$
By [angular support §§1–4](ramsey/angular-support.md) and [angular rectangles §6](angular-rectangles.md), these have approximants of rank $R^{o(1)}$ and vanishing mean squared error over $(b,p,s)$. Use the actual columns projected onto this space to keep norms bounded by one. The error in any pairing against the $e_v$ is then negligible in mean over $(b,s)$ by Cauchy, uniformly even in the marks.

Put $A_v=\mathbb E_p e_v V_X$, $B_v=\mathbb E_p e_v V_Z$, $C_v=\mathbb E_p e_v V_X V_Z$, and $m_v=\mathbb E_p e_v$. The first four responses before projection give the matrix
$$
        \begin{pmatrix}
          A_1&A_2&0&0\\0&0&A_3&A_4\\
          B_1&0&B_3&0\\0&B_2&0&B_4
        \end{pmatrix}.                                            \tag{6}
$$
Every displayed $A,B$ stays away from zero in probability on the prescribed event by (1), choosing $D$ to select offending pairs. When they are all positive, the first, second and third equations already determine a candidate null line. Its nonzero vectors have strict alternating signs around the square, hence are excluded from (5) and all four coordinate hyperplanes. By compactness the lower bounds are uniform while the eight entries stay in $[\delta,1]$ for fixed $\delta>0$. This proves the assertions, since each tested response differs from the projected one by a vanishing error in probability.

The same argument locates a possible fourth small singular value. On any positive-mass restriction of $u_b\ge\rho$ where unit vectors $\alpha(b,s)$ give (4) tending to zero in probability, we necessarily have
$$
 \begin{split}
     A_1 A_4 B_2 B_3 - A_2 A_3 B_1 B_4&=o(1),\\
     \sum_v C_v&=o(1),\qquad \sum_v m_v\alpha_v=o(1)
 \end{split}                                                       \tag{7}
$$
in probability there. In fact (6) must asymptotically annihilate the unit vectors. Its determinant gives the first constraint. Each $|\alpha_v|$ stays away from zero in probability by the null-line calculation, and the remaining five tests give $C_v\alpha_v=o(1)$ and the last constraint. These are necessary conditions only.

In particular let $Y_b(:,s)=\sum_v\alpha_v(b,s)e_v$ with bounded real coefficients, possibly chosen jointly in $b,s$. Suppose that at every pair the coefficients satisfy (5) or one of them is zero, allowing the choice to vary. If $\liminf\mathbb E_{b,s}u_b\|\alpha(b,s)\|_2^2>0$, then
$$
       \liminf_n\mathbb E_b \sum_{j\le\lceil R^\xi\rceil}
                     \sigma_j(Y_b/n)^2>0\quad(\xi>0).              \tag{8}
$$
Use a positive lower threshold for both $u_b$ and the coefficient norm, and project as in (4). The infimum assertion does not depend on extraction since on any contrary subsequence one can make the support extraction there. The same conclusion holds for any fixed closed set of allowed unit directions disjoint from the strict alternating sign orthants.

## 6. Many independent label tests on a common row

Let $h_0\ge1$ be fixed. Take one source $b$ and independent labels $\mathbf s=(s_1,\ldots,s_{h_0})$, all with the full denominator. Replace $e_v$ by the $4^{h_0}$ vectors
$$
               e_{\mathbf v}(p)=1_{A_b} U(e)
                     \prod_{j=1}^{h_0}1_{\{\chi(e,s_j)=v_j\}} .
$$
A common projection $\Pi_{b,h_0}$ of rank $R^{o(1)}$, again independent of $U$, has the following property. For each coordinate omit any one of its four patterns, possibly depending on the entire tuple and $b$. On the resulting box of $3^{h_0}$ patterns the least singular value of the projected map stays away from zero in probability on $u_b\ge\rho$. In particular the matrix version of (8) holds for coefficients supported on such boxes with positive weighted energy, now normalizing $Y_b$ by $n^{(1+h_0)/2}$.

For the projection use all products of $h_0$ of the first four test matrices above, one in each label variable. Approximate each factor first. For each row project the approximating vector in the label variable onto the unit ball in probability norm. This is just row scaling, so does not increase rank or distance to the true row. A tensor telescoping bound on each row now gives vanishing mean squared error in the product, since the label variables are independent. The rank on rows against tuples is bounded by the product of the ranks, by expanding the column spaces. Use the span of all these approximants.

For each choice of tests and each consistent pattern tuple the unprojected response stays away from zero in probability on the event in question, by §2 with the joint label restriction chosen to select the offending tuples. One may omit sampled edges at the target labels or sum out unmarked ones using typical matching sizes. Inconsistent entries are zero. With one omitted corner of the four-pattern square, two tests each isolate one of the two ends of the remaining three-vertex path, and a third test contains its middle vertex. Order the ends first and the middle last to obtain a lower triangular three-row submatrix with positive diagonal. Use these choices in every coordinate, with lexicographic order. The zero pattern still gives a triangular matrix and every diagonal entry is positive outside the stated lower-tail errors. No factorization of the numerical entries is needed. Compactness at a fixed lower threshold, followed by the projected test estimate as in §5, proves the assertion. For the full tensor power of (5) see [tensor responses](ramsey/tensor-responses.md). [Matching scales §6](matching-scales.md) gives a further sufficient condition for all four directions in every factor.

## 7. Checks and the remaining overlap

[DATA] [Exact tests](code/check_codex_marked_sign_arrays.py) checked all 6,561 response matrices with indicated positive weights in $\{1,2,3\}$. There were 639 singular and 5,922 invertible matrices. For every choice, any three columns were independent, appending (5) to the first three rows gave an invertible matrix, and any one additional coordinate test sufficed. The triangular certificate in §6 passed all 875,112 on- and above-diagonal checks for all 340 boxes through length four. In 108 cyclic partial tables the tests covered 4,608 label pairs, 5,978 triangular moves and 16,188 decodings of the other cross. The singular cases concern the algebra of the tests and do not assert realizability in the half regime.

For the obstruction in (7) see [matching scales](matching-scales.md). One consequence is a four-direction criterion through the spectra of the two unsigned supports themselves. The construction of the three-direction test does not use this criterion.
