# Joint constraints in selected near-completions

[PROOF, provisional, priority independent review] The input for rounding is [matching colours](matching-colours.md). There are two applications. With arbitrary new triples we obtain a hereditary lower bound. With the additional owner constraints of [Pasch extensions](pasch-extensions.md) we obtain all four cross patterns even for adaptively marked arms, and a count on the entire added table. The status of a crossed pair in the old table is different from the colour of the new entry there.

## 1. Four actual positions

Consider any list of candidates with a designated tip $(a,b,c)$ in three parts of size $n$. Candidates at the same tip may have additional data. Require a capacity vertex for each of the three pairs in the tip, with disjoint types, and allow additional capacity vertices. Assume polynomially many candidates, bounded rank, $O(n^2)$ vertices, weights with vertex sums at most one and distinct pair codegrees $o(1)$. Write $w_{abc}$ for the aggregate weight at a tip. It is $o(1)$ uniformly, since two different pair types pin the tip.

Use the tensors on four candidate slots with tip pattern
$$
      (a,b,c),\quad (p,b,z),\quad(p,d,c),\quad(a,e,z).              \tag{1}
$$
The letters in different parts are always distinct. Allow arbitrary bounded masks fixed before rounding, including all choices of signs on the pivot $b$ as coefficients and any constraints on equality or inequality within a part. The completion sums of matching colours (2) are at most $n$ at one pin and one for any two or more pins. Indeed, the first pin leaves at most $n$ total weight on the second arm and then a pair sum on each cross. With the third slot fixed sum over $b$ and for each $b$ use three pair sums, first on the two arms and then the other cross. The two arms fixed leave two pair sums. The first and third fixed leave a pair sum over $z$ and then over $e$. Both crosses fixed leave the product sum over $b$, at most one. These cases and their symmetries exhaust the possibilities. The same bounds hold for tests using just the first two slots, with the shared pivot and any coefficient of modulus at most one. One slot may instead range over a prescribed fixed old array of pair sums at most one, integrated into the coefficients of the test on the other slots.

Thus a selected matching of new tips $U$ compares on (1) with the product model, even after arbitrary colouring of its entries in a fixed palette. The same statement holds on every axis simultaneously. Include the constant linear test and both two-slot and four-slot tests. Coefficients in $\{-1,1\}^n$ on the pivot permit **sum of absolute errors** over pivots at total scale $o(n^3)$. This uses only $\exp(O(n))$ tests per type. Projection to tips commutes with the products for coefficients using only the tips.

In counting (1) in $U$, equal arms cost $O(n^2)$ and distinct arms force $a\ne p,c\ne z,b\notin\{d,e\}$ by Latin uniqueness. The case $d=e$ has weight at most $n^3\max w_{abc}=o(n^3)$ in the product model, by summing the arms and then the first cross. It therefore has actual count $o(n^3)$ by including that tensor. Each remaining ordered record has seven vertices. Exactly two records describe its unordered set, because the two arms share the only repeated letter on the three-letter axis, and their order determines the two crosses. The three choices of this axis give disjoint types.

## 2. Arbitrary additions on quasirandom holes

Let $T$ be a partial Latin table with all three hole projections at normalized cut distance $o(1)$ from a fixed constant $\lambda>0$. This includes the half regime of [half cap §7](../half-cap.md) with $N=o(n^3)$ at $\lambda=1/2$, and the empty table at $\lambda=1$. Then there exists a near-full partial Latin extension $T\cup U$, retaining every original entry, with the following simultaneous property. Every $S\subseteq U$ with $\alpha=|S|/n^2$ has at least
$$
           \left(\frac{3\alpha^6}{2\lambda^2}-o(1)\right)n^3       \tag{2}
$$
unordered four-entry sets on **exactly seven** points, entirely in $S$. The lower bound per pivot axis is one third of this. Thus any fixed $k$-colouring of the added part has at least $(3\lambda^4/(2k^5)-o(1))n^3$ monochromatic sets. For the entire added part the leading lower bound is attained by these extensions.

Use weights $1/(\lambda^2 n)$ on all triples of holes, with the three pair capacities. Every hole has weighted degree $1+o(1)$ in mean absolute error. To see the common-neighbour claim, take the normalized product of two hole indicators and sum over the common letter. In $L^1$ over the two free letters replace one indicator by $\lambda$ by the cut bound on each fixed neighbourhood of the other, then use its degree concentration. Restriction to holes cannot increase the error sum. Trim by the product of reciprocal excess degree factors as in product nibble, at total cost $o(n^2)$. The codegrees are at most $1/(\lambda^2 n)$ and the total remaining weight is $\lambda n^2+o(n^2)$. Use §1.

For the product subweight $v$ modelling $S$ let $f_b(a,c)=nv_{abc}$, $P(a,c)=\mathbb E_b f_b(a,c)$. Then $f_b\le1/\lambda^2$, $P\le1$, and $\mathbb E P=\alpha+o(1)$. The normalized ordered count in (1) is
$$
      \mathbb E_{b,a,c,p,z} f_b(a,c) f_b(p,z) P(p,c) P(a,z).
$$
Just as in [typical four (3)](typical-four.md), this dominates $\mathbb E_b C_4(\sqrt{f_bP})$. Each function inside the four-corner mean is supported in the rectangle of the two hole neighbourhoods at $b$, of relative area $A_b$. By Cauchy on that rectangle the bound is at least
$$
  \mathbb E_b\frac{(\mathbb E_{a,c}\sqrt{f_b P})^4}{A_b^2}
       \ge \lambda^{-4}(\mathbb E_{a,b,c}\sqrt{f_bP})^4-o(1).
$$
Use zero on empty rectangles. The last step follows by restricting to $A_b=\lambda^2+o(1)$ on a typical set of pivots, using boundedness and Jensen. Since $P$ has support of measure at most $\lambda+o(1)$,
$$
      \mathbb E\sqrt{f_b P}\ge\lambda\,\mathbb E P^{3/2}
                      \ge\sqrt{\lambda}\,\alpha^{3/2}-o(1).
$$
This gives $\alpha^6/\lambda^2$ per ordered orientation. Apply §1 to prove (2). For the full set the ordered count is $\lambda^4+o(1)$ per orientation in $n^3$ units. Indeed $P$ differs in mean by $o(1)$ from the $XZ$ hole indicator, and the original $f$ before trimming is the product of the three hole indicators divided by $\lambda^2$. The eight different pairs on $a,p,b,c,z$ then give $\lambda^8/\lambda^4+o(1)$ by successively replacing one indicator at a time by $\lambda$ using its cut bound after fixing all other vertices. Each replacement has a product of two one-variable tests because the eight pairs are distinct. All errors from trimming are $o(1)$ by the one-pin bound or boundedness.

## 3. Additions with Pasch certificates

Use either input of [Pasch extensions §1](pasch-extensions.md), with
$$
                 D=1+N/n^2,\qquad Dd(w)=o(1),
           \qquad d(w)=n^{-2}\sum_{a,b,c} w_{abc}^2.              \tag{3}
$$
Here $N$ refers to the original table. In particular at $N=O(n^2)$ the extra rate is automatic once $d(w)=o(1)$. This covers the conditional [ball prisms](ball-prisms.md) case, retaining its metric and ordinary scarcity dependencies and the endpoint moment assumption. For [transported prisms](transported-prisms.md) it suffices to add $D^2 R^3\nu=o(1)$ there. The letters $R$ and $D$ denote different parameters.

Use either six-role version. First discard heavy tips at a slowly vanishing threshold $\beta$ with $d(w)/\beta=o(1)$ and trim degrees as in §2. Distinct capacity pairs have codegree at most $6\beta$ by the determinations in Pasch extensions §2. The tip square sum can only decrease. Take the initial marginal error tending to zero slowly, retaining (3). Apply §1 for each version separately. This gives near-full extensions with the original Pasch and owner guarantees. If one keeps the prescribed word bound at a **fixed** tolerance, all ensuing full-mass lower bounds lose $O(\epsilon)$ for initial error at most $\epsilon$ and missing mass $O(\epsilon)n^2$. Letting the error tend to zero can make the constants in the word lengths grow.

Fix the $Y$ pivot and let $G$ be the original $XZ$ indicator. For **every** $S,V\subseteq U$, let $s_b=|S_b|/n,t_b=|V_b|/n$ be their actual normalized pivot loads. For any one of the four patterns of the two bits $G(p,c),G(a,z)$, the ordered pair count on $S_b\times V_b$ divided by $n^2$ is at least
$$
                      s_bt_b(s_b+t_b)/16                         \tag{4}
$$
up to a deficit whose mean over $b$ is $o(1)$, uniformly over both sets. Colour by the two membership bits, include the two-slot tests of §1 and the linear tests with arbitrary signs on the pivot. These give the joint count and both marginal loads in mean absolute error for a single product field. Its two subweights satisfy [diffuse crosses (1)](diffuse-crosses.md), proving (4) by continuity. In fact for each pivot one can take the largest deficit there over both sublists before averaging, by assembling the choices separately. If $V$ is a sublist of the old table chosen after rounding, include as additional candidates its deterministic entries with separate colours in a fixed measure. Equivalently for the version with $V=T$ fixed one can directly integrate the old slot into a linear test. The next paragraph details the adaptive version.

For adaptive $V\subseteq T$ extend both $u$ and $w$ by the same disjoint list of unit atoms indexed by $T$. Linear discrepancy is unchanged for every test. In the two-arm comparison the common-pivot slot sum is still at most $2n$ with two pins bounded by one. Apply matching colours to the enlarged arrays, adding a fixed type indicator in the tensors and linear tests. The resulting subweight on the old side need not be diffuse. Use [diffuse crosses (4)](diffuse-crosses.md) to obtain $s_bt_b^2/(2(4+t_b))$ in place of (4). The argument works simultaneously on all three axes for the same $U$.

## 4. Counting actual seven-point sets among the certified additions

Take both arms in $U$. Its normalized loads are $1/2+o(1)$ in mean by the hole degrees and near-completeness. The $00$ count in (4) is at least $(1/64-o(1))n^3$ per axis. Each unfilled hole accounts for at most $n$ arm pairs per crossed position, by uniqueness in the two pivot matchings at a given $b$. Thus only $o(n^3)$ of these pairs lack a crossing in $U$. Use §1 for repetitions, the six-point loss, multiplicity and disjointness of axes. The added set alone contains at least
$$
                         (3/128-o(1))n^3                          \tag{5}
$$
unordered four-sets on exactly seven points. If one retains $S\subseteq U$ with $|S|=\alpha n^2$, the analogous argument gives
$$
        \frac32\left(\alpha^3/8-2(1/2-\alpha)\right)n^3-o(n^3)
$$
inside $S$, using Jensen and charging crosses outside $S$. This last expression is useful only close to full retention. For arbitrary dense $S$, (4) counts both **arms** in $S$ with crosses in $U$, without guaranteeing that those two entries are in $S$.

If the mask of Pasch extensions §2 satisfies $Dd(w)/p=o(1)$, the same conclusions hold with probability tending to one over that mask. Indeed the expected new scaled square sum before extra trimming is $d(w)/p$, and the degree error estimate there applies. Trimming to vanishing codegrees and (3) then work by Markov and a slow diagonal. This includes independent auxiliary Latin labels in its stated regime with the strengthened rate.

No claim in these sections forces a fourth old entry. The hereditary result (2) allows new triples without a Pasch certificate. The certified version retains the rate hypothesis in (3) and the original six-role dependencies.
