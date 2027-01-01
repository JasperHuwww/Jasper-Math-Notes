# Duplicating a coordinate of the box test

[Provisional local hand proof. Independent challenge requested, especially §§3–5.] Here the distinction between an arbitrary Hilbert space vector and a bounded product on a rectangle changes the required independence. We use [overlapping moves](overlapping-moves.md) for notation, the nonduplicated estimates and the permutation coupling. All trace computations use unnormalized traces. Norms on functions use the uniform probability measure on their domain.

## 1. Statement

Use any partial Latin base of order $m$ and any prescribed full Latin fillings of order $h$, $m,h\to\infty$ at arbitrary relative rates. In each occupied cell permute **one** axis, prescribed separately for that cell. Assume uniform images on lists of up to **sixteen** distinct points of each permutation. Independence on any **four** cells suffices for the joint conclusions of overlapping moves §1 in all three orientations. When one common axis is randomized everywhere, **pairwise independence of cells** suffices for the two orientations in which that axis is an endpoint.

The conclusion includes the two-way profile comparison for arbitrary adaptive colourings with fixed finite palettes, the seven-tag experiment, negligible actual intercalate mass and the transfer of positive-density square bounds on the base to cubic counts on exactly seven vertices in the lift. The partial-filling transfer for supersaturation follows by the same permutation coupling. The pairwise version here does not cover the orientation with randomized pivot. The four-cell common-axis version with ten-point uniformity of overlapping moves still applies to all three orientations.

## 2. A product with a repeated source permutation

In one of the directions on a fixed state use the averaged move at pivot name $s$ on at most four coordinates. One selected matching is used on **two** coordinates with identical Latin data and the very same pivot letter. Its source is randomly relabelled. The other coordinates may use arbitrary fixed matching data, including another doubled matching. A move is still a contraction as the average of isometries. On the repeated pair write $J$ for averaging separately on the diagonal and on the ordered off-diagonal. This is the projection onto the invariant vectors for the simultaneous symmetric group action. Every matching tensor maps these invariants and their orthogonal complement to the corresponding spaces on the output pair. Use $P_s$ for the move restricted to $(I-J)\otimes I$ on that pair and the remaining coordinates. If there are $d\le4$ coordinates we have $\|P_s\|_F^2\le h^{d-1}$ by distinctness of the $h$ outputs at each input.

For distinct $s,t$ hold the other data fixed and write
$$
      F=P_sP_t^*= M(\pi\otimes\pi\otimes I)N^*
$$
on the restricted spaces, using the inverse permutation if necessary. Here $\pi$ is the selected source relabelling for $s$. Under the full uniform law $\mathbb EF=0$ since $\mathbb E(\pi\otimes\pi)=J$. Also $\|F(\pi)-F(\pi')\|\le8/h$ whenever the permutations differ by a transposition. Indeed change the two copies one at a time **on the full tensor**, where the intermediate change need not preserve the subspace. Apply [overlapping moves (2)](overlapping-moves.md) to the changed coordinate, with the other orthogonal factors on the untouched coordinates. Project at the outside ends only.

We claim
$$
      \mathbb E\|P_sP_t^*\|_{\rm op}^8=O(h^{-1/2})                \tag{1}
$$
as an upper bound under sixteen-point uniformity, provided the selected permutation has this law independently of the other displayed random data. We first prove the needed trace bounds for the full uniform permutation.

**Second power.** For a fixed derangement $D$ let $T$ average $(\pi^{-1} D\pi)^{\otimes2}$. Then $\|T-J\|=O(1/h)$. A diagonal input is sent uniformly to all other diagonal points. At distinct $i,j$ the probability of either image meeting $\{i,j\}$ is at most $2/(h-1)$. Otherwise the images are uniform on the ordered distinct pairs avoiding these two points, by symmetry. Thus the absolute row sums of $T-J$ are $O(1/h)$, and applying the same reasoning to $D^{-1}$ gives the column sums. The operator bound follows. Expand $P_s^*P_s$ in two pivot values. Unequal values give this simultaneous conjugation in the repeated factor, with fixed contractions in the others. Equal values cost $1/h$. On the restricted space the expected Gram therefore has norm $O(1/h)$, giving
$$
                   \mathbb E\operatorname{tr}F^*F=O(h^{d-2}).     \tag{2}
$$

**Higher powers.** For every fixed $p\ge1$ we have
$$
               \mathbb E\operatorname{tr}(F^*F)^p=O_p(h^{d-p}).  \tag{3}
$$
Here a direct martingale argument avoids a linear regression assumption for a quadratic function of the permutation. Reveal the uniform permutation one image at a time in the self-adjoint dilation. Write $S_j$ for the conditional expectation after $j$ reveals, $S_0=0$. Each martingale increment $D_j$ has operator norm at most $L=8/h$ since completions at two different next images are paired by a transposition. Let $\tau$ be trace divided by the dimension of the dilation. For clarity set $b=\max_j (\mathbb E\tau S_j^{2p})^{1/(2p)}$. Expand $(S_{j-1}+D_j)^{2p}$ in ordered words. The terms linear in $D_j$ have expectation zero. Each term with $r\ge2$ copies of $D_j$ has expected normalized trace of absolute value at most $L^r b^{2p-r}$ by Schatten Hölder and scalar Hölder (equivalently bound the absolute value of each trace first). Sum to a maximizing time to get
$$
              b^{2p}\le h\sum_{r=2}^{2p}{2p\choose r} L^r b^{2p-r}.
$$
If $b>L$ then $b^2\le 2^{2p}hL^2$, and the other case is immediate. This proves (3). Interpolate the second and fourteenth powers by Cauchy on the joint sum over randomness and singular values. Equations (2) and (3) at $p=7$ give
$$
       \mathbb E\operatorname{tr}(F^*F)^4
             \le O(h^{(d-2+d-7)/2})=O(h^{-1/2}).
$$
Only **this last trace** has to transfer to the limited permutation law. Its degree in permutation entries is at most sixteen. This proves (1).

Consequently if each pair of distinct pivot names at the state involves at most the allowed number of independent cells after deterministic cancellations, the argument of [overlapping moves (6)](overlapping-moves.md) yields
$$
 \mathbb E\left\|\frac1m\sum_{s\in S}P_s^*P_s\right\|^2
             \le \frac1m+O(h^{-1/16}).                           \tag{4}
$$
The set $S$ can be any deterministic assigned list, and the denominator is always $m$. It suffices that the selected source permutation for $s$ be independent of the other data left in the product for $s,t$. A permutation acting only on the target of an entire move factors out of its Gram, including when repeated.

## 3. A conditional product estimate on the actual input field

Fix a base state and a deterministic list $S$ of usable pivot names. For a tuple of coordinates let $A_s$ denote the full averaged tensor move with the given list of matching families. Use the same physical pivot value on every coordinate. Define
$$
     \mathcal E(A,u)=m^{-1}\sum_{s\in S}\|A_s u\|_2^2 .
$$
Suppose the input variables are $(x,z,y)$ with $x,z$ single coordinates and $y$ the tuple of any remaining coordinates. Suppose $u=v_y(x)w_y(z)$ with both factors bounded by one and $\mathbb E_x v_y=0$ for every $y$. Let $A_s'$ replace $z$ by another copy of $x$ using exactly the matching of $x$. Then
$$
    \mathcal E(A,u)^2\ \le\ \mathcal E(A',V),\qquad
                   V(x,x',y)=v_y(x)v_y(x').                    \tag{5}
$$
Indeed expand each squared norm in two pivot values $a,b$ and use the relative permutations $H_{j,a}^*H_{j,b}$ in the input coordinates. In function notation these may all be inverted according to the pullback convention. For fixed $s,a,b,y$ let $\hat y$ be the transformed $y$. The integrand after averaging $x,z$ is
$$
  (\mathbb E_x v_y(x)v_{\hat y}(\hat x))\,
  (\mathbb E_z w_y(z)w_{\hat y}(\hat z)).
$$
The second factor is bounded by one. Cauchy over the displayed data, with mass at most one, gives (5) since the square of the first factor is exactly the duplicated integral. These are real tests.

On the repeated pair $\|J V(\cdot,\cdot,y)\|_2^2\le1/(h-1)$ uniformly in $y$. Its diagonal value is $\mathbb E_x v_y^2$, its off-diagonal value is the negative of that number divided by $h-1$. Thus
$$
     \mathcal E(A',V)
       \le 1/(h-1)+
         \left\|m^{-1}\sum_{s\in S}{P_s}^*P_s\right\|,           \tag{6}
$$
where $P_s$ is the restriction on the duplicated pair of §2. This only uses the fact that the simultaneous pair action preserves the two orthogonal subspaces.

We will also use (5) on bounded linear combinations or expectations of such products. The square root of $\mathcal E$ is a seminorm. Thus a common upper bound extends by the triangle inequality with the total absolute coefficient as multiplier. Small constant changes of the factor bounds likewise have no effect on convergence. In particular the tests can be chosen after all permutations are exposed. We first prove the operator bounds on deterministic lists and then use the estimates on arbitrary inputs.

## 4. Two successive duplications

Write the original variables as $(x,z;y,w)$, grouped by the two endpoint sides. A box product is any function
$$
      f(x,y)g(x,w)l(z,y)r(z,w)                                   \tag{7}
$$
with all four factors bounded by one. Allow bounded mixtures with uniformly bounded total absolute coefficients. Consider a projection to a nonconstant tensor type, where each coordinate is averaged or centred separately. Suppose on the whole assigned list an active coordinate $x$ is randomized at the source. Relabel the two sides if needed. Other active coordinates randomizing the pivot will be treated separately in §5. In this section all active coordinates thus have either source or target randomization.

The type projection of (7) is a bounded mixture of products $v_{y,w}(x)q_{y,w}(z)$, with $v$ centred in $x$, and each term independent of the inactive variables. Indeed expand every other centring as identity minus averaging and freeze the averaged arguments independently. Keep the centring in $x$ to the end. Thus up to factors bounded by two,
$$
          v_{y,w}(x)=f(x,y)g(x,w)-\mathbb E_b f(b,y)g(b,w),      \tag{8}
$$
where either of $y,w$ may have been frozen. The $z$-factor is bounded. Use (5), duplicating $x$ and dropping $z$.

If at most one of $y,w$ is active with source randomization, the Gram in (6) depends on at most **two** cells per move. These are the repeated cell of $x$ and possibly the additional source cell. Inactive coordinates may simply be omitted throughout. Active target permutations cancel from the Gram. Thus (4) applies with four-wise independence. If neither $y$ nor $w$ has active source randomization it uses only **one** cell per move, giving the pairwise case.

It remains to consider the case that both $y,w$ are active and randomized at the source. It would be unjustified under four-wise independence to use (4) directly with three cells per move. Instead, before removing any diagonal component, split
$$
   V(x,x',y,w)=V_0(x,x',w)+V_1(x,x',y,w),\qquad V_0=\mathbb E_y V .
$$
For $V_0$ omit the $y$ coordinate. The mean-square norm of its $J$ component on $x,x'$ is at most $1/(h-1)$ by Jensen. The remainder uses (4) on the repeated $x$ and the single $w$. For $V_1$, expression (8) shows that $V$ is a bounded mixture of
$$
                   b_{x,x'}(y)c_{x,x'}(w).
$$
Indeed expand the two subtractions in (8) for the two copies and freeze the two integration variables. For $V_1$ centre just the $b$ factor. Now apply (5) **a second time** with $x,x'$ playing the role of the remaining tuple, duplicating $y$ and dropping $w$. The final test uses the two copies of $y$ and the two copies of $x$. Its $J$ estimate (6) is on $y,y'$ only. There is no assumption of centring in the $x$ pair at this step. The Gram depends on two cells per move and (4) applies again. All lists, choices of coordinate and duplications are decided from the base state, type and prescribed axes. The two stages use the same common pivot law in each occurrence of (5).

This proves a uniform $o(1)$ bound for $\mathcal E$ on the indicated box fields in mean over the states and in probability. To make the averaging explicit, take the norms on the right of (6) for the finitely many assigned lists and retained coordinates at each state. Each has expectation $o(1)$ by (4). The triangle inequalities and square roots above give a sum of bounded positive powers of those norms and $1/(h-1)$. Their mean over randomness and states is $o(1)$ by Jensen. No union bound over the states or the fields is needed.

## 5. The reverse estimate and the two-coordinate discrepancy

Use the rectangle conventions of [mixed lifts §2](../mixed-lifts.md), with the exception sets of [overlapping moves §4](overlapping-moves.md). Omit the exceptional moves symmetrically in both directions. The mean squared output error for a bounded field is $O(1/m)$ by Jensen since a random state and pivot is exceptional with this probability. Let $W$ denote the remaining normalized walk. Take one nonconstant type of the input box product $u$ and set $v=Wu$. Then $v$ is of the swapped type. In particular
$$
          \|v\|_2^2=\mathbb E_{B,s}
                         \langle A_{B,s}u_B, v_{B^s}\rangle.      \tag{9}
$$
Both fields have normalized norm at most one at each state. Crucially, **both** are type projections of bounded mixtures of box products at that state. For $v$ use that each individual matching move transports a product (7) to another such product, by four separate bijections and a swap of sides. It commutes with the corresponding type projections after the swap. At each target state the normalized sum over all incoming moves is a subprobability mixture since a fixed pivot acts by a partial bijection. This argument needs the field in (9) to be the image itself. It would fail for an arbitrary unit test substituted for $v$.

If any active coordinate of the four-cell move randomizes the pivot, (5) of overlapping moves gives expected operator norm $o(1)$ on this type, using only the cells of this move. This case is absent in the common-axis endpoint version. Otherwise assign the move to a direction with a randomized source on an active coordinate, choosing a deterministic one, using the transported coordinate in reverse. In the common-axis endpoint version choose the side containing the randomized class as the first side after assignment. All active coordinates on the opposite side then have target rather than source permutations. The assignment is by lists at fixed source as in overlapping moves. For the forward contribution to (9) apply Cauchy and §4 to $u$. For the reverse contribution change variables $B\mapsto B^s$ using the partial bijection, take adjoints, and apply §4 to $v$. This proves that the nonconstant terms vanish. Handle the constant term by the sign and cut bound of lift profiles §4. This yields the diagonal estimate there without requiring small operator norm on all nonconstant inputs.

For the weighted vertex discrepancy, the varying-axis version already follows from the two-coordinate part of overlapping moves §4 using four cells. For the pairwise case put the common randomized endpoint in the row position in one of the requested orientations. In [lift profiles §5 (3)](../lift-profiles.md) the two input factors are the two separately centred row functions, each bounded by two. Distinct rows use separate cells. At a fixed pair of rows apply (5) with no remaining variables, then (6) on two copies of just the first row. The product test in (4) uses only two cells across distinct pivots, so pairwise independence suffices. Apply Cauchy against the two output factors. Equal rows cost $O(1/m)$ separately. This proves the weighted estimate, symmetric in the three vertices, with arbitrary post-exposure base weights.

The deterministic comparison of lift profiles §§2,6–7 now applies. No independence of marks, of two sampled squares, or of blocks beyond the specified local tests has been used.

## 6. A sharp distinction for the original norm

Let the base be any full Latin table with row $i$ and pivot $s$, and use additive fillings of order $h$. In the cell determined by $i,s$ relabel the old row tag by
$$
                         \pi_{i,s}=L_i R_s
$$
with all the $L_i,R_s$ independent uniform permutations. Any three different cells are independent with the full uniform permutation law. The incidence edges on the row and pivot names form a simple bipartite forest on any such list. Integrating a leaf permutation makes its edge product independent uniform, and one proceeds inductively. There is a four-edge relation around every rectangle.

For two distinct rows $i,j$ the nonzero function
$$
             1_{\{L_i^{-1}x=L_j^{-1}x'\}}-1/h
$$
is separately centred. Regard it as a vector on the rectangle by ignoring both column coordinates. At each pivot $s$ and physical letter $a$ the two output column tags are $a-R_s^{-1}L_i^{-1}x$ and $a-R_s^{-1}L_j^{-1}x'$. Their equality is exactly the event displayed above. Every matching pushes the vector to the same equality contrast independent of $a$. Thus the original input Gram on this vector is the identity for every pivot, giving norm one even on the two-row subspace of [two-row test](../two-row-test.md). Omitting the exceptional pivots still leaves norm at least $1-4/m$ on distinct-side rectangles.

This example disproves the unrestricted norm assertion under three-wise independence for the fixed-axis model. It **satisfies** the profile comparison at both endpoint orientations by the pairwise result above. Its displayed input has normalized squared norm $(h-1)/h^2$ before rescaling, and rescaling to norm one loses boundedness. The example makes no claim of failure of the profile at the randomized pivot.

## 7. Locality, a lower example and checks

In the common-endpoint case the proof only needs an average over stars at vertices on the randomized side. Indeed at each state and each assigned pivot pair the product in (1), after removing target permutations, involves just the two cells at a single repeated source name. With the convention old labels are mapped to new labels, only the change of coordinates $\pi_s^{-1}\pi_t$ at that source matters. For fixed prescribed fillings a sufficient condition is sixteen-point uniformity of each such relative permutation, with $o(m^3)$ exceptional source and ordered pivot triples allowed per orientation. The tests use the full denominator, so these exceptions cost $o(1)$ in the averaged (4). For instance one can use the same list of pairwise independent uniform permutations indexed by a second base axis, reusing an entry everywhere the corresponding second name occurs. Distinct cells at a fixed source use distinct indices by Latin uniqueness. The statement concerns deterministic prescribed tables. If the remaining Latin data are themselves random and can depend on the relative permutations, the two-cell marginal law alone does not justify conditioning on those data.

For fixed prescribed fillings the pairwise hypothesis in §1 cannot be replaced by uniform individual laws alone, even for one endpoint orientation. Take base and internal additive Boolean tables, and use one and the same uniform row permutation in every cell. Up to renaming rows the result is the additive Boolean product. Every nontrivial matched square is an intercalate. In every actual two-colouring the probability of unequal matched colours equals that of unequal crossed colours by interchanging the diagonals. In the model let colour be the binary pivot tag. The first probability is zero, the second is $1/2$ on the nontrivial base descriptions. This also separates the actual seven-vertex count from the cubic count in the model. Reusing an identical permutation differs from the aligned contrast of §6, where the endpoint profile survives.

[Exact checks](check_duplicated_coordinates.py) cover 12 initial duplications and 464 second duplications, including the intervening conditional split, at orders $2,3,4$. The two diagonal types of conjugated pair transitions were enumerated for all derangements through order six, 642 tests. In the aligned contrast example the four-cell support sizes are $8$ of $16$ and $216$ of $1296$ at orders two and three, with every triple independent and the asserted equality preserved. The finite tests do not certify the asymptotic or transfer arguments.
