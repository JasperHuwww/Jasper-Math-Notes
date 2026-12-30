# Arbitrary diffuse block laws over a quotient with just a count bound

[PROOF, provisional, independent audit wanted] This uses the quotient argument of [transitive lifts §§2–5](transitive-lifts.md), the net in its §8 and [block moments §1](block-moments.md). The diagonal comparison has a bounded density version. For the other slots the dense model needs only a one-sided comparison. No completion of partial Latin tables is needed here.

## 1. Statement

Let $B$ be a partial Latin table of order $m\to\infty$ and $\mathcal I$ a nonempty family of pivot orientations. For every fixed $\delta>0$ assume every subset of at least $\delta m^2$ actual triples contains at least $b(\delta)m^3$ ordered boxes summed over those orientations, with $b(\delta)>0$ common to the sequence.

Independently for each actual triple $e$ take a random partial Latin table $L_e$ on the three fibres of size $r$ over its vertices, with $\log r=o(m^2)$. The laws may vary arbitrarily with $e$. Write
$$
        D_e(a,b,c)=r\,\Pr((a,b,c)\in L_e).
$$
Use zeros over missing base cells. Assume
$$
 \lim_{K\to\infty}\limsup_m\ m^{-2}\sum_e
        \mathbb E_{a,b,c} D_e(a,b,c)1_{D_e(a,b,c)>K}=0 .            \tag{1}
$$
All three coordinates in this average are uniform and independent.

For each fixed $\kappa>0$, with probability tending to one **every** subset of at least $\kappa(mr)^2$ of the lifted edges contains $\Omega((mr)^3)$ ordered nontrivial boxes on at most seven vertices. The same holds for exactly seven if the corresponding quotient has $o(m^3)$ intercalate boxes. This uses only the count hypothesis on the base, in contrast with the (H) transfer of [averaged matching Grams](averaged-matching-grams.md). The constants can depend on (1). For example arbitrary block-specific distributions on partial Latin tables with probabilities at most $K/r$ work. This includes independent shifts by any law of maximum atom $O(1/r)$ on one designated vertex part of each prescribed partial block, using regular group actions that may differ between blocks.

Sections 6–7 give a second sufficient condition in place of (1). In particular even translations supported on an arbitrarily slowly growing number of choices per block are possible for selected lists.

## 2. Reducing to density at most one

Take fixed $K\ge1$ so that the mean mass above $K$ is below $\kappa/8$. Delete all triples at those positions in the realized blocks. With high probability the normalized loss is below $\kappa/4$, since block contributions lie in $[0,1]$ in block units and are independent. Retain each remaining block independently with probability $1/K$, leaving the empty table otherwise. This gives independent partial blocks with $D_e\le1$.

It is enough to prove the assertion for these thinned laws at threshold $\kappa/(4K)$. Indeed whenever the original board fails on a mark and the first loss is small, select one failing mark by any fixed ordering before the independent block thinning. Its expected retained density is at least $3\kappa/(4K)$ and the variance is at most $m^{-2}$. With conditional probability $1-o(1)$ it retains at least $\kappa/(4K)$. Every resulting box was already in the original mark. This transfer uses the same count constant and avoids a union bound over marks.

## 3. Diagonal comparison

Suppose now $D_e\le1$. Work in any one orientation using the notation of [averaged matching Grams §§1,5](averaged-matching-grams.md). The comparison (2) there holds with high probability. Its proof uses neither a base counting assumption nor a profile assumption. Here each expected matching is a kernel of density $D_e$ at the specified internal pivot, relative to uniform row and column coordinates.

For $|f|,|g|\le1$ real put $X=B_f,Y=B_g$ and
$$
 \mathcal C(f)=\sup_{|U|,|V|,|\psi|\le1}
      |\mathbb E f(i,x,j,y)\,U(i,x)V(j,y)\psi(i,j)|.
$$
Then $|\langle X,\mathcal V Y\rangle|\le\mathcal C(f)$. Indeed at fixed $s,t$ integrate the four internal target coordinates uniformly, with four density factors. Freeze these coordinates and the entire second source row and column. The unfrozen first row and column meet two density factors bounded by one, each on one side only. Both other corners of $X$ touching the first corner separately have this form as well. The entire $Y$ depends only on the two unfrozen **base** indices. Undefined moves impose separate masks. This proves the bound, uniformly in the frozen variables. Thus on high-probability events the diagonal form is at most $(\mathcal C(f)+o(1))^{1/4}$ in absolute value, by the box Cauchy inequality at each actual lifted pivot and Hölder. The same holds on the other diagonal by symmetry. This gives the diagonal hypothesis of transitive lifts §2. Use real tests and zero extension throughout, including when a partial lifted matching does not exist.

## 4. Centred comparison for a marked triple of classes

Let $A_e(a,b,c)$ be $r$ times the actual triple indicator, and $R_e=A_e-D_e$. For any deterministic base weight $|\psi_e|\le1$,
$$
 Z_\psi=\sup_{|U|,|V|,|W|\le1}\left|
     m^{-2}\sum_{e=(i,j,s)}\psi_e\,\mathbb E_{x,y,t}
                      R_e(x,y,t) U(i,x)V(j,y)W(s,t)\right|=o(1)    \tag{2}
$$
in probability with a tail $\exp(-c_\epsilon m^2)$ at each fixed tolerance, uniformly over the deterministic choice. This assertion for one $\psi$ will be applied to deterministic nets only.

Cauchy against $W$ and expansion at fixed $s,t$ give the crossed two-slot matrix. More explicitly for the two edges $(i,j,s),(I,J,s)$ the product of the residual kernels is $R_{ij}(x,y,t)R_{IJ}(X,Y,t)$ integrated at independent internal endpoints, with the two test values $U(i,x)V(J,Y)$ and $U(I,X)V(j,y)$. Thus $Z_\psi^2$ is bounded by the norm of the average crossing on one full cell with the two **centred** matching operators, weighted by $\psi_{ij}\psi_{IJ}$. Each centred factor is a difference of two contractions. The repeated edge costs at most $4/m$, as a specified row and column fix the repeated letter. Colour for the two remaining slots and condition exactly as for [averaged matching Grams §5](averaged-matching-grams.md), now with dimension $(mr)^2$ and norm per matrix block at most $4/m$. The chosen factor is centred without any projection off the internal constants. This proves the stated tail by the same moment comparison.

Use the nets of [transitive lifts §8](transitive-lifts.md) for all products of any fixed number of the tests $\mathcal T$ of its §2. Their cardinality at fixed accuracy is $\exp(o(m^2))$. For each edge the integrated absolute residual is at most two, by the partial matching bound. Therefore (2) holds uniformly for all such products, in probability. We need only finitely many fixed degrees and tolerances at a fixed density, and take a finite union over orientations.

In particular for any three global vertex classes, write $p_e$ for the mass in them under $A_e$, $p_e^0$ under $D_e$, and $q_e$ for their independent product proportions. We have **pointwise** $p_e^0\le q_e$. For any $0\le h_e\le p_e$ there is $0\le h'_e\le q_e$ with
$$
      \sup_{\psi\in\mathcal T} |\langle h-h',\psi\rangle_B|\le\eta  \tag{3}
$$
for any fixed positive tolerance $\eta$, in normalized units. In the separation proof of transitive lifts §3, for a signed convex combination $g$ of tests, replace the final comparison by
$$
        \langle h,g\rangle_B-\langle q,g_+\rangle_B
                   \le\langle p-p^0,g_+\rangle_B .
$$
Approximate $g_+$ by the same fixed polynomial. Equation (2) supplies the required upper bound, since $p-p^0$ uses three class indicators. Thus the marked classes may be chosen after all blocks are revealed.

## 5. Counting with partial blocks

Use [transitive lifts §§4–5](transitive-lifts.md) with (3) and the diagonal bound in §3. Here are the details that depend on the block model.

* Project the marked indicator on the two side classes at fixed quotient edge using the **full product** of the two uniform fibre measures. Its values on the original pair grid are zero at missing positions before projecting. The two diagonal replacements are allowed even though their predictions may be nonzero at holes. Matched slots are unchanged, so their two contributions at a common pivot still have the exact form (6) there, setting the matched value to zero at a missing move. The pivot partitions there use only bounds by one on the functions being projected.
* For every triple of final classes apply (3) to its marked mass. The resulting independent model has density at most one per internal triple. Its mean density approximates the original up to the number of class triples times $\eta$. At each quotient edge both the actual marked measure and the model have all two-coordinate marginals **bounded above** by uniform product. For the actual measure this follows from partial Latin uniqueness. For the model it follows from domination by independent triples. Thus the normalization factors and the small-class error $(4K_0+J)\theta$ of transitive lifts §5 still apply, where $K_0,J$ bound the initial and final class counts. Conditional on a fixed pivot class the side marginals, in the unrenormalized marked measure divided by the uniform pivot class proportion, are at most uniform. No conditional probability given a successful mark is used. Telescoping the four coefficients therefore costs exactly the same bound there.
* The lower bound in that proof now uses only the independent model. Trim the low diagonal classes for all requested orientations. Sample one independent internal vertex at each base vertex. The model gives a dense quotient mark with positive probability and the assumed quotient count gives the lower bound. On nontrivial quotient boxes the five quotient vertices on the matched slots are distinct, and the two sampled diagonal weights are bounded by their side-class masks. The two matched model factors are constant in the common pivot class when the other coordinates are fixed, by the choice of final partition there. Thus averaging these five sampled vertices gives the desired lower bound in (6). The diagonal masks cost a fixed factor depending only on the initial density.

Choose all tolerances in the order of transitive lifts §5 at the reduced fixed threshold, then let $m$ increase. The number of lifts of any quotient box is at most $r^3$. This permits the omission of trivial quotient boxes, and of intercalate boxes under the additional hypothesis of §1.

The proof allows dependence within each sampled table. It needs independence across base cells in §§2–4. A deterministic table with small probabilities only after averaging over a whole base matching need not pass the two comparisons.

## 6. A second theorem allowing sparse laws

Uniform integrability in (1) can instead be replaced by the following Gram condition. In a requested orientation write $i,j$ for the two base side vertices and $s$ for the pivot. Use the triple densities $D_e$ above, and let
$$
          (M_{ijt}v)(x)=\mathbb E_y D_{(i,j,s)}(x,y,t)v(y)
$$
on the occupied base edges, zero elsewhere. These matrices are nonnegative doubly substochastic by partial Latin uniqueness. Let $\Pi$ be averaging on a single internal fibre, and define
$$
  \epsilon_X=\mathbb E_i
       \big\|(1-\Pi)\big(\mathbb E_{j,t}M_{ijt}M_{ijt}^*\big)(1-\Pi)\big\|.
                                                                    \tag{4}
$$
This number belongs to the **part** $X$ of $i$, not the choice of the other side. Indeed its quadratic form at a centred vector $u_i$ is the average over the incident base edges (denominator $m$) of
$$
            \mathbb E_{y,t}|\mathbb E_x u_i(x)D_e(x,y,t)|^2 .
$$
Define the other two numbers likewise. For every requested orientation it suffices to have $\epsilon_X=o(1)$ on one of its two side parts, allowing a different choice for each orientation. In particular two small numbers suffice for all three orientations. No condition on the number of tables per block or pointwise upper bound $D_e\le K$ is used. Retain the independence and size hypotheses of §1.

For the proof use the actual laws with **no thinning**. In the product reference of §3 replace $M_{ijt}$ by $\Pi M_{ijt}$ and the inverse by its adjoint in all four positions. This costs at most $4\sqrt{\epsilon_X}$ by the first estimate in [averaged matching Grams §2](averaged-matching-grams.md), using $P_i=\Pi$. Its proof works equally with the norm of the compressed residual in place of the ordered eigenvalue. The new density is $\mathbb E_x D_e(x,y,t)\le1$. Consequently the diagonal comparison of §3 applies in this orientation.

For the model of §4 choose **one** part satisfying (4), reordering the three variables for the following calculation. The centred estimate (2) is unchanged because it used only partial uniqueness and independence. For any global vertex classes with indicators $U_i,V_j,W_s$, the expected mass $p^0_e$ differs from
$$
        \bar U_i\,\mathbb E_{x,y,t}D_e(x,y,t)V_j(y)W_s(t)\le q_e
$$
by at most $(\mathbb E_{y,t}|\mathbb E_x(U_i(x)-\bar U_i)D_e(x,y,t)|^2)^{1/2}$. The normalized sum of these errors is at most $\sqrt{\epsilon_X}$ by (4). This suffices in the separation inequality, uniformly even for classes depending on the samples. In particular all orientations still use one model. This proves the assertion by §5.

A useful variant is to only require the diagonal comparison at the other orientations. For example (3) of averaged matching Grams at a nonpivot side suffices for this step, using the same two compressed factors. In its §3 the integral $F(i,j)$ now has vanishing **absolute mean** for $\mathcal C(f)\to0$, by including its sign as the arbitrary base-cell weight and truncating exactly as there. One can thus bound the product with the opposite diagonal directly without any base cut assumption. The other source coordinates are frozen first and the other target coordinates integrated against measures of mass at most one. For the common model at least one part must still give the upper comparison in §4.

## 7. Examples without bounded density

Take $r=q_0^2$ for a growing prime $q_0$, $\log q_0=o(m^2)$, with the three internal parts copies of the plane over its field. Assign to each base cell $e=(i,j,s)$ a fixed line $L_e$ through zero. In the block use $t=y-x-z_e$ with independent $z_e$ uniform on $L_e$. For a fixed $e$ the quadratic form of §6 is the squared norm of averaging a centred input on the cosets of $L_e$, on **any** of the three parts, by a change of variables. In the Fourier basis each nonconstant character is fixed by the averaging for just one line and killed for all others. Consequently
$$
       \epsilon_X\le\mathbb E_i\max_L m^{-1}\#\{e\ni i:L_e=L\}.
$$
For example colour the full $m$ by $m$ grid by $i+j$ modulo $h=\min(q_0+1,m)$ using integer indices, assign different lines to the $h$ colours and keep the given partial cells. Both side parts then satisfy (4) with upper bound $1/h+1/m$. Thus all three orientations may be requested even on a base specified solely by its count bound. In each individual block the law has only $\sqrt r$ possible translations, each positive value of $D_e$ is $\sqrt r$ and each $M_{ijt}$ has $\sqrt r$ singular values one. For bases of positive density this fails (1).

The support can be much smaller in a different example. Take $r=2^d$, $d\to\infty$, $d=o(m^2)$ and a fixed integer sequence $h\to\infty$ with $d=o(mh)$. In each occupied block choose a fixed list of $h$ shifts in the binary vector space, repetitions allowed, and use an independent uniform index in the list. There exist lists working for all three parts in (4). To see this first choose the lists by independent uniform shifts. For a fixed nontrivial character its empirical mean $Z_e$ in a list is the average of $h$ independent fair signs. At a fixed base vertex the eigenvalue in (4) is $m^{-1}\sum_{e\ni i}|Z_e|^2$. The sign tail $\Pr(h|Z_e|^2>u)\le2e^{-u/2}$ gives $\mathbb E\exp(h|Z_e|^2/4)\le3$ by integration. Hence the probability this eigenvalue exceeds $\delta$ is at most $3^m\exp(-mh\delta/4)$. A union bound over $3m(2^d-1)$ choices works for a slowly vanishing $\delta$. Fix the lists before sampling the table indices. This verifies the spectral criterion for the prescribed laws. For $d=O(m)$ the support bound $h$ may grow arbitrarily slowly. The assertion for prescribed lists depends on the Gram test, not just on the list size.
