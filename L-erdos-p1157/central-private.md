# Arbitrary private unary tests on central sections

[PROOF mod LIT, provisional hand proof.] This removes the common-colour hypothesis of [central sampling](central-sampling.md). The approximation error allowed in a single replacement depends only on density and the number of initial summands. In particular it need not shrink as the common partitions grow.

## 1. The conclusion

Use the alternating chart of [central sampling §1](central-sampling.md), over any fixed odd prime. Write $z=u-v-B(i,j)$. Suppose for each projected pair $s=(i,j)$ the mark has the form
$$
     f_s(u,v)=\sum_{\ell=1}^{b}
       P_{s\ell}(u,v)\,a_{s\ell}(u)b_{s\ell}(v)c_{s\ell}(z).            \tag{1}
$$
The three unary functions are arbitrary complex functions bounded by one, private to the cell and summand. Each $P$ has an expansion into phases of total degree at most two with absolute coefficient sum at most one. For example $P$ can prescribe any list of quadratic values. A fixed bound on the absolute coefficient sum can be handled by changing $b$. Only the resulting $f$ must take values in $[0,1]$.

At any density $d>0$ the square average (1) of central sampling has a uniform positive lower bound depending only on $p,b,d$. In particular this applies to arbitrary bounded-colour maps of each argument chosen *after* seeing both projected indices, with arbitrary bounded lists of local quadratic readings. Expand the truth table by its accepting patterns. It applies also to marks dominating such a weight, and with an $o(1)$ mean absolute error. It is not a statement for arbitrary marks.

We prove the stronger variant in which (1) need only be a representation up to error in **both** directional box norms, as specified in §6. First take (1) exactly.

## 2. Iteration framework

Suppose there is a sequence with mean $\ge d$ and actual square count tending to zero. Work initially on a positive fraction of projected cells of mean $\ge d/2$. We describe a bounded number of passes. The projected coordinates can always be two translates of the same vector space $U$ in the original $V$, and the current central coordinates are $u,v\in Z'$ for a subspace $Z'\le Z$. The current label domain is $Z'-B(i,j)$, one fixed coset throughout the grid. We maintain
$$
      B(i,U),\ B(j,U),\ B(U,U)\subset Z'.                             \tag{2}
$$
Keep the original functions in their original coordinates, restricted to these domains. The actual count with independent uniform starts and step in this chart tends to zero, with step in $U\times Z'$. We need the density assumption only on an active fraction of projected cells bounded below. For exact marks $|U|\to\infty$ follows from the count. Otherwise the projected step zero gives an additive square count bounded below on active cells by (3) of central sampling. For the weighted version apply that lemma to a superlevel set.

For each projected axis value (row $i$, column $j$, label $i-j$) keep one finite partition of its current central domain. For each unary function $g$ of (1) keep an additional private list of quadratic polynomials on that domain. Let $g^*$ be conditional expectation on the join of its common partition and its private list. The complexity at a pass is uniformly bounded in the sequence. Initially use trivial partitions and empty lists.

The cell energy is the sum of $\mathbb E|g^*|^2$ over its $3b$ unaries, hence at most $3b$. We maintain one common lower bound $e$ for every active cell, initially zero. We will raise $e$ by a fixed positive amount on the next active set. No restriction on the size of that set relative to earlier active sets is needed beyond a fixed positive fraction of the new grid.

## 3. Protecting the old partitions

Fix a small $\tau>0$ depending only on $b,d,p$. Write $\lambda=\lambda(p,\tau)>0$ for the correlation in the ordinary $U^3$ inverse theorem at norm greater than $\tau$, with a factor of two allowed in the input bound. Choose $\eta>0$ with $3b\eta<\lambda^2/2$ and $\sqrt{\eta}<\lambda/2$. The sampling in [central sampling §3](central-sampling.md) can ensure, on every retained projected cell and every allowed superspace $W$ of the sample in $Z'$, that

* the mean of $f_s$ changes by $o(1)$,
* the new energy using the restricted old factors is at least the old energy minus $3b\eta$,
* the $L^2$ distance from each old $g^*$ to the conditional expectation recomputed on the restricted old factors is at most $\sqrt{\eta}$.

For the label, identify its old domain with $Z'$ by $w\mapsto w-B(i,j)$. For the last two assertions sample each atom mass and its integral against $g$ to arbitrarily small fixed tolerance. The summands $|m|^2/q$ for atom integral $m$ and mass $q$ are uniformly continuous even at zero for $|m|\le q$, with value zero there. The squared distance on that atom is $|m-qg^*|^2/q$, also continuous under this convention. The factor sizes are bounded. The $o(1)$ in the first assertion is obtained by the slow diagonal choice below.

Choose a new projected grid as in (6) of central sampling within the current chart, with $W\le Z'$ given by its §4. In addition to the demands just made, include within (7) all private quadratics for $g^*$ and the approximating quadratics for the common partition atoms described in §4 below. For label functions use their arguments $u-v-B(i,j)$, so (7) on either axis permits all the required label changes. The new projected differences lie in $U$ and the new central subspace contains $K$, giving (2) and the common label coset at the next pass.

Here is the quantifier order. For fixed new rank $k$ and fixed tolerances, a positive fraction of projected grids succeed by central sampling §§3–4, working inside the current chart. In §4 there, express each shift at the chosen cell using that cell's $i,j$, with the auxiliary tuples now in $U^k$. All generators belong to $Z'$ by (2). The bound on the codimension in $Z'$ is finite. We may insist on injective parameter map since $|U|\to\infty$. The mean actual count for nonzero parameter steps on successful grids tends to zero by the last averaging argument of central sampling §6. Choose one such grid, then let $k$ increase sufficiently slowly and the first tolerance decrease sufficiently slowly. The zero parameter now costs $o(1)$. The resulting new sequence has vanishing actual count, and **every** new projected cell has the old density bound up to $o(1)$. All functions $g^*$ used in the following comparison are the old ones restricted to this grid. We recompute only in the energy increment.

## 4. Comparing the structured terms

Define the ideal law as in central sampling §5, using additive steps on the new grid and replacing the natural offset for the **label unary** at every cell by the fixed offset $-B(i_0,j_0)$. Retain the original $P_{s\ell}$ at its current two inputs. We require each $P$ to be invariant under the allowed corrections for the pointwise comparison. When each expansion has bounded length, include its quadratic phases directly in (7). For the general expansion see §6.

In each square expand the four sums, then replace the twelve unary occurrences by $g^*$ one at a time in each term. Also do this for the original single-cell average and its ideal counterpart. We postpone bounding the errors in those replacements to §5. Once all twelve replacements have been made, the structured terms in the actual and ideal square averages differ as little as desired, uniformly on projected squares. The same holds for the single-cell averages.

Indeed expand $g^*$ in its atom indicators and private value tests with coefficients of modulus at most one. Whenever two occurrences use the same form from central sampling (9), their *actual* arguments agree, and their *ideal* arguments agree. Their projected axis indices also agree. Thus their common atom indicators multiply to zero or one atom of the same partition in each law. The two private quadratic tests may be different and are both retained. Now smooth the seven or fewer common atoms by (4) of central sampling, using the same approximants for both laws. Choose the smoothness accuracy after the atom expansion size so the sum of all errors is below the desired comparison tolerance. The seven directions and the character expansions of the private tests give the same estimate as in central sampling §5. The restricted norms of the common atom residuals are protected by (5) there, along with the observables in §3 above. Once smoothed, all terms agree by (7). All choices affecting the number of tests in (7) precede the codimension bound and the sample size. No new smoothed atom is retained as a permanent partition at this stage.

## 5. The increment and the end of the proof

There is a point to check with signed expansions. The ideal evaluation of (1), denoted by $\widetilde f$, has modulus at most $b$ but may leave $[0,1]$. For any fixed nonnegative integers $a,c$ compare the single-cell means of $f^a\bar f^c$ and $\widetilde f^a\overline{\widetilde f}{}^c$ directly. After expansion group all the unaries with the same argument into a single bounded function. There are just three arguments and no repeated forms left. Give each such product its own temporary $U^3$ approximation and include its quadratics and sampling tests in §3. These products can be private since the comparison involves only one cell. The proof of §4 compares the two means to arbitrary accuracy, without any error from the permanent conditional expectations.

In particular, by polynomial approximation on the disk of radius $b$ for the distance to $[0,1]$, we can arrange that $\widetilde f$ is arbitrarily close in mean absolute value to its nearest point in $[0,1]$, and that the means of $\widetilde f$ and $f$ are arbitrarily close. Only a fixed tolerance is needed. The clipped function has mean at least $d/4$ on the new chart. Fix $\beta>0$ from additive square counting at this density for $[0,1]$-valued marks, by taking a superlevel set. Choose the single-cell tolerances so that clipping costs at most $\beta/8$ in the square integral by telescoping with factor $4b^3$. Thus the real part of the ideal square integral is at least $7\beta/8$.

Take the structured comparison tolerance below $\beta/8$. The actual count tends to zero. In at least one of the two laws, one of at most $12 b^4$ unary replacements therefore has absolute error bounded below by $\beta/(48b^4)$ along a subsequence. Use $\tau=\beta/(200b^4)$ in §3. With a fixed positive fraction of the projected squares, the corresponding conditional error has absolute value above $\tau$. The same three Cauchy–Schwarz differences as before show that on each such square
$$
          \|(g-g^*)\,q\|_{U^3}>\tau.                               \tag{3}
$$
Here $q$ is either one or the other occurrence on that form, original or structured. This assertion is made *before* expanding the structured factors, which are still bounded by one. Only the original four $P$ factors are expanded, at total absolute cost at most one. Since the paired functions have identical arguments, (3) is on the current axis domain with no relative translation, in either law. The common translate does not affect the norm.

For a fixed replacement and projected axis value, the two projected cells in (3) have independent uniform other indices. This is immediate for a row or column from the independent projected step. For a label they are the two diagonal cells, with the same projected difference and independent uniform projected rows. If the factor is single no partner is needed. Freeze one possible partner per axis value keeping at least the original proportion of successful cells by averaging. This freezes a **function**, including its old approximation if used, on the whole current domain of that axis. Now (3) holds on a positive fraction of the new projected cells for these choices.

On each of these cells a quadratic phase detects the product with correlation at least $\lambda$. Replace $g^*$ by its recomputed projection in (3)'s correlation, losing at most $\sqrt\eta$. Add the detecting quadratic to the private list and refine the common partition by a fixed mesh of the frozen partner in the unit disk with error at most $\lambda/4$ and representatives in the disk. The resulting measurable test has modulus at most one and correlation at least $\lambda/4$ with the new residual. Thus that unary gains at least $\lambda^2/16$ in projection energy. Choose $\eta$ in §3 small enough also that $3b\eta\le\lambda^2/32$. All other energies are nondecreasing under refinement once recomputed. Keeping precisely these successful cells active raises $e$ by $\lambda^2/32$.

The lower bound on cell density has lost only $o(1)$ per pass. The increment, the bound $3b$ and the threshold for the fraction kept do not depend on previous partition complexity. After finitely many passes the energy bound is violated. This proves the assertion for bounded phase lists.

## 6. Absolute sums and a box-norm version

For arbitrary phase expansions as in §1, at the beginning of each pass approximate every $P$ on its current cell by an average of $N$ quadratics with unit coefficients, allowing the zero function as a summand. Sampling with probabilities given by absolute coefficients gives mean squared error at most $1/N$, so fix a successful approximation separately on each cell. The phase factors multiplying the characters can be complex constants. In the definition of the new chart protect the mean squared errors by §3 as well. Choose $N$ as large as needed before selecting the chart. The ideal comparison uses the same $P$ at its unshifted inputs, so its replacement costs the same single-cell error bound. In the actual square each slot individually is uniform on the current central domain. For each of the single-cell moment comparisons and the structured square comparison the aggregate substitution error is therefore arbitrarily small by telescoping. There is no need to change $P$ in the residual step or in the underlying mark for the next pass. This proves (1) with the full absolute-sum convention.

Here is a precise additional version. Assume bounded $[0,1]$-valued marks $F$ of mean at least $d$ are approximated by $[0,1]$-valued $f$ as in (1), with $b$ fixed and
$$
     \mathbb E_s\big(\|F_s-f_s\|_{\Box,+}+
                        \|F_s-f_s\|_{\Box,-}\big)=o(1).             \tag{4}
$$
The norms use one increment in each of $(h,0),(0,h),(h,\pm h)$, with independent uniform $h$ in the centre. The eighth power is the mean of the multiplicative differences over the three increments. Then the conclusion holds for $F$. Indeed the norms dominate absolute means by successive Cauchy–Schwarz. In a projected square the four inputs have the central forms $(u,v),(u+t+A,v),(u,v+t+D),(u+t+A,v+t+D)$. Against the other three arbitrary bounded slots, drop their factors one by one by Cauchy–Schwarz in the respective kernels of their forms. For the first slot the directions $(1,0,-1),(0,1,-1),(1,1,-1)$ in $(u,v,t)$ give the plus norm. For the second slot use the kernels of the first, third and fourth slots, namely $(0,0,1),(0,1,-1),(1,1,-1)$. Their images in the second slot are $(1,0),(-1,1),(0,1)$, giving the minus norm. The other cases follow by simultaneous reversal. Constants in the forms have no effect. Every projected slot has uniform marginal, so telescoping and (4) suffice.

In general a box approximation in one direction does not automatically control the other. The extra unary for the minus norm is a function of $u+v$. In an actual square the two crossed sums differ by $B(i-j,h')$, and the two corresponding unary factors cannot be combined at a common argument by the proof of (3). No assertion about unrestricted functions of the fourth direction is made.

## 7. A chart conclusion with a lower bound independent of complexity

Here is the form needed for [the relative cap](central-cap.md). For exact $[0,1]$ models (1) with a fixed complexity bound $b$ on a positive fraction of projected cells of mean $\ge d$, put the model equal to zero elsewhere. Assume $|V|\to\infty$. For an arbitrary mark on the same board of actual count $o(1)$, there are charts as in (2) with $|U|\to\infty$ in which

* the arbitrary mark still has actual count $o(1)$,
* the model has actual count at least $\beta(d)/4$, for the additive lower bound of §5, independently of $b$ and of the initial active fraction,
* on every chart cell one can also require the original averages of any bounded list of bounded central observables to be preserved to $o(1)$, including any fixed Cartesian power of that cell's central domain restricted to the same $W$.

For the last assertion supply one observable at each cell for each desired test, in the coordinates of the original $Z$, then restrict the same observables throughout the passes. Apply (5) of central sampling at each pass. For the first assertion use the nonzero-step averaging of §3 on the arbitrary mark. Stop if the model has count at least $\beta/4$ on the new chart. Otherwise the comparison of §5 still forces an increment, since $7\beta/8-\beta/8-\beta/4=\beta/2$. This gives the asserted charts on a subsequence, which suffices for every contradiction argument. Equivalently a bad subsequence cannot exist. In particular (4) can be replaced by a sufficiently small fixed pair of tolerances on a positive fraction of dense cells, where the tolerance depends on $p,d$ alone. Indeed preserve the individual eighth powers by the last assertion and telescope there.
