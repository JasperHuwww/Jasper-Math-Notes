# Only the two active row coordinates need testing

[PROOF, local draft] A deterministic simplification of [mixed-lifts §§9–10](mixed-lifts.md). The one-sided cut class, auxiliary rectangle approximations and the special random triple bound (11) in that note are all avoidable for its conclusions. This proof works in several orientations at once, with the original two-sided cut class. The criterion below tests fewer tensor types than the one-sided parameter there.

## 1. Statement

Use [mixed-lifts §§1–3](mixed-lifts.md) with arbitrary full Latin blocks of order $r$ on an order-$m$ partial quotient. Let $\mathcal I$ consist of any requested orientations, and assume quotient supersaturation summed over $\mathcal I$ for every fixed positive density. In each orientation choose either side to call the row, independently of the other orientations. Assume $m\to\infty$.

For a quotient rectangle $B$ and pivot $x$ use the same internal pushforward $P_{B,x}$ as in (1) of that note. On $[r]^4$ let $E_i$ denote averaging over internal coordinate $i$ alone, in the order $b_1,b_2,t_1,t_2$. Define
$$
\mathcal H_{12}=\ker E_1\cap\ker E_2,\qquad
\lambda_B=\left\|\mathbb E_x P_{B,x}^*P_{B,x}\big|_{\mathcal H_{12}}\right\|,\qquad
\Lambda_{12}=\mathbb E_B\lambda_B.
$$
This means zero mean separately in each of the two row variables with the other three coordinates held fixed. No requirement is made on the two column coordinates. The operator inside the norm preserves this space. In contrast the earlier $\Lambda_Y$ allowed all functions of joint row mean zero and therefore tested a larger space.

**Theorem.** If $\Lambda_{12}=o(1)$ in every requested orientation then for each fixed $\kappa>0$ the lift has $\Omega_{\kappa,b}((mr)^3)$ nontrivial ordered boxes summed over those orientations in every marked set of size at least $\kappa(mr)^2$. No randomness is required.

## 2. Diagonal estimate

Let $W$ be the simultaneous walk on rectangles from §2 of the mixed-lifts note. Use the orthogonal tensor decomposition into constants and mean-zero factors in each of the four internal variables, with arbitrary dependence on $B$. Every move permutes the factors by the swap $(1\,3)(2\,4)$ and preserves their constant or mean-zero status. Thus different types have mutually orthogonal images under $W$. Also $W$ is self-adjoint, since each defined full matching move is a partial involution.

Put $h=\Box k$, the product of the four cell tests with $|k|\le1$, so $\|h_B\|_2\le1$ for every $B$. We claim
$$
\|Wh\|_2^2\le 4\mathcal C(k)+2\Lambda_{12},
\tag{1}
$$
where $\mathcal C(k)$ is the original test with a global row function, global column function and arbitrary quotient-cell weight. Split into three orthogonal sets of tensor types.

* **At least one inactive row and at least one inactive column.** These types are covered by the four projections $E_i E_j$ with $i\in\{1,2\}$, $j\in\{3,4\}$. Each has $\|E_i E_j h\|_2^2\le\mathcal C(k)$. Indeed insert the sign of the projected average and fix the other full row and column. The sign then depends only on the two free quotient vertices, and the other three cell factors split into a row test, column test and constant. The squared norm is bounded by the first absolute moment since $|h|\le1$. Sum the four estimates and use contraction.
* **Both rows active.** Denote the projection of $h$ to these types by $u$. Its internal $L^2$ norm at every $B$ is at most one by orthogonal projection. The original pushforward Jensen bound gives $\|Wu\|_2^2\le\mathbb E_B\lambda_B\|u_B\|_2^2\le\Lambda_{12}$.
* **Both columns active and at least one row inactive.** Denote this projection by $v$. Again $\|v_B\|_2\le1$. Put $g=Wv$, which has both rows active. For the target quotient rectangle $B^x$, omitting undefined moves, self-adjointness gives
$$
\begin{aligned}
\|g\|_2^2
 &=\langle Wg,v\rangle
 =\mathbb E_{B,x}\langle P_{B,x}g_B,v_{B^x}\rangle\\
 &\le\mathbb E_B\sqrt{\lambda_B}\|g_B\|_2
 \le\sqrt{\Lambda_{12}}\,\|g\|_2.
\end{aligned}
$$
Here we used Cauchy–Schwarz first over $x$ at fixed $B$, then over $B$. Thus $\|Wv\|_2^2\le\Lambda_{12}$ even though we have **only a mean** bound on the norms over rectangles.

This proves (1). By the initial Cauchy–Schwarz calculation in [mixed-lifts §2](mixed-lifts.md), either diagonal slot has the counting bound $(4\mathcal C(k)+2\Lambda_{12})^{1/8}$.

## 3. Triple estimate

The ordinary discrepancy (4) of the mixed-lifts note follows already from $\Lambda_{12}=o(1)$ in a **single** orientation. To see it, centre the row function $U$ at each $y$. Its centred normalized norm is at most one per row. The removed mean gives zero discrepancy by the uniform column-pivot marginal. After Cauchy–Schwarz against the pivot test the absolute value squared is bounded by the mean over $x,y,y'$ of
$$
\left\|\mathbb E_a (H_{x,y,a}U_y)\otimes(H_{x,y',a}U_{y'})\right\|_2
$$
with missing incidences zero, exactly as in (10) of [mixed-lifts §9](mixed-lifts.md). The source tensor $U_y\otimes U_{y'}$ is in $\mathcal H_{12}$, being separately centred. Add two dummy quotient columns. For each $x$ the probability both are incident to it is $d_x^2$, where $d_x$ is its normalized degree. Thus the mean square with weight $d_x^2$ is at most $\Lambda_{12}$. Removing the weight on $d_x\ge t$ costs $t^{-2}$, and the other letters cost at most $t^2$ since both quotient rows have to be incident. This proves the claim by Cauchy–Schwarz. The discrepancy permits an arbitrary scalar on each quotient edge and three global vertex tests. This class is symmetric in the three roles.

## 4. Simultaneous counting

Apply [mixed-lifts §3.2](mixed-lifts.md) separately in each orientation using (1) and the original cut class. Thus each diagonal threshold $D_i$ uses global side partitions and the quotient cell. Use $\tau=\kappa/12$ and the common matched set $G=F\prod_i D_i$ on actual triples. Its mass is at least $\kappa-3\tau$. On each vertex part start from the common refinement of all the global partitions obtained there. Use §3.3 of the same note once, refining global partitions by witnesses for the actual marked triple discrepancy. The estimate in §3 above allows conversion of the resulting bounded model to independent internal coordinates. This gives one $A$ satisfying (6) of that note with $0\le A\le D_i$ for every $i$, since all those masks are measurable at the start. The original number of terms in each diagonal mask is kept when expanding the two masks to replace the matched edges. Thus one chooses the diagonal cut tolerance first, the triple tolerance second, and only then the size thresholds. The independent sampling of §3.4, with one common sample per quotient vertex for all orientations, gives the lower bound $(\kappa/4)(\kappa/8)^4 b(\kappa/8)-3/m$ before the factor $\tau^2$ and the approximation errors. This proves the theorem.

## 5. Consequences

For random uniform symbol relabellings the stronger full test was proved in [mixed-lifts §4](mixed-lifts.md). For random uniform row relabellings the stronger one-sided test was proved in §9, and transposition handles column relabellings. With a fixed randomized vertex class put it on the row side whenever it is not the pivot. This proves the simultaneous random theorem directly using §§1–4 above. Varying the prescribed randomized class and passing to partial blocks works exactly as in §§7 and 10.3 of that note. The restricted growth theorem with arbitrary one-point uniform distributions still needs the separate [quotient test argument](transitive-lifts.md).

For the affine formula (9) in the mixed-lifts note, the only hyperplanes that need checking have normals with **both** first entries nonzero. Even for the simpler matchings $H_{x,y,a}(b)=a+\lambda_{x,y} b+e_{x,y}$ this means that, for a typical pair of rows, the two reciprocal lists must have low coincidence under affine changes with nonzero slope. The earlier explicit two-pole family is still covered.

