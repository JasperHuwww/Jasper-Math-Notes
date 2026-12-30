# The two lifted label signs need only pair tests

[PROOF, provisional hand proof] Use [all cells](all-cells.md) in both orientations. Throughout, the two real cells are sampled independently in full denominators. Their rows and symbols may be on the same host parts, but there are four separate variables.

## 1. A four-variable consequence

Take the hypotheses of all cells §1, and any dense cell marks $A(a,t)$ with labels in $I$ and $B(y,z)$ with labels in $J$. Write
$$
     Q(a,t,y,z)= A(a,t) B(y,z)\, q_{k(a,t)}(k(y,z)).
$$
The sign on the right is extended by zero off the real domain. Every fixed $L^2$ accuracy admits an approximation to $Q$ by a bounded step function of **six pair partitions**, of bounded complexity at this accuracy. The six pairs are
$$
                       at,\quad yz,\quad ay,\quad az,\quad ty,\quad tz.     \tag{1}
$$
After including the marks, the approximation can take values in $\{-1,+1\}$ on their product, zero elsewhere, with arbitrarily small error probability. The statement also holds with the two sets of variables interchanged.

By all cells (1), $Q$ is approximable by a bounded function of partitions on
$$
                      aty,\quad atz,\quad yz,\quad at .            \tag{2}
$$
Indeed the label of $(a,t)$ has at most $n$ lifts, giving a bounded error charge on $(s,y,z)$. The reverse orientation gives the same assertion on
$$
                      ayz,\quad tyz,\quad at,\quad yz.             \tag{3}
$$
We give the intersection argument, including the orders of precision.

First approximate $Q$ to arbitrarily small $L^1$ error by two functions $P,P'$ of (2) and (3), with absolute value at most one, zero off $AB$. Fix both complexities. In the disjoint expansion of $P$ replace each triple-class indicator by its conditional mean on a bounded joint partition of its three pairs, with arbitrarily small error against products of three bounded pair tests on that triple. Simultaneous partitions exist by squared energy increment, as in [label product bands §2](label-product-bands.md), summing the energies over the finitely many indicators. Use one partition per triple for all its classes. In particular the resulting probabilities still sum to one. Write $\widetilde P$ for the result. It is supported on $AB$ and has absolute value at most one since its value is a convex combination of the entries of the original step table. Use values zero for unused entries.

In $\langle P,P'\rangle$ these replacements cost arbitrarily little. Expand both finite tables, replace one triple at a time and freeze the omitted coordinate. Every other factor, including a previous replacement, becomes a function of at most two of the three free variables, or is a product of such factors after expanding its pair partition. In fact one need not expand the previously replaced class, since the *other* triple in (2) uses at most two of the free variables after freezing. Thus the error multiplier only depends on the original two complexities. We obtain $\langle \widetilde P,Q\rangle\ge\mathbb E AB-o_\varepsilon(1)$ as the original and then the replacement errors are made small. Since $\widetilde P^2\le AB$, its squared distance to $Q$ tends to zero. This proves (1).

## 2. Balance when omitting any one cross pair

Fix one of $ay,az,ty,tz$. Uniformly for any product of bounded tests on the remaining pairs, the mean of $Q$ against this product is $o(1)$. More generally each factor may use any coordinates that do not contain the chosen pair. For example, omit $ay$ and freeze $t,z$. Now the two labels are separate partial injections of $a,y$, and the other factors are separate tests on those variables. Apply the vanishing cut bound on the label rectangle, with constants adjusted for the label densities. This proves the claim without any regularity approximation.

Thus at any fixed pair approximation of §1, on each choice of five colours omitting a cross pair, the signed sum of the predicted values is small on average in absolute value. Specifically the sum over the five-colour atoms of the absolute integrals is at most the $L^1$ approximation error plus $o(1)$, by the finite number of atoms. The approximation can be taken to arbitrarily small fixed error before passing to the order limit. This assertion alone would also hold if the predictor were identically zero. Section 1 supplies the simultaneous accuracy in the six colours.

For two independent actual rectangles the same predictors evaluate all sixteen pairs of label entries up to an arbitrarily small total error. Each of the sixteen quadruples has bounded load in the full eight-vertex denominator. An arbitrary fixed positive-density thinning of these pairs of rectangles is permitted. There is no independence assertion on those sixteen signs.

## 3. Complete cross tests on repeated arrays

Here is a separate application of the matching argument permitting simultaneous **real** selections at all corners. Fix a binary relation $V(s,k)$ on $I\times J$ satisfying
$$
             \mathbb E_{s,k\in Y} d_A(s)d_B(k)V(s,k)\gg1           \tag{4}
$$
with zeros off the rectangle and marked matching degrees normalized by $n$. This includes either $D$ or its complement on the rectangle by the cut bound. In each direction choose one of the two selectors of joint faces, writing $R^B(s,f)$ for testing a cell $f\in B$ and $R^A(k,e)$ for testing $e\in A$. Allow negligible deletions from these selectors, such as sign prediction failures. Use a common extraction. Put
$$
   G(e,f)=1_A(e)1_B(f)V(k(e),k(f))R^B(k(e),f)R^A(k(f),e).
$$
Then $G$ has positive density in denominator $n^4$. At fixed labels $s,k$, summing over the two independent lifts gives exactly the product of the one-slot matching averages for the two selectors times $V(s,k)$. First discard small degrees in (4). Both matching averages have a positive lower tail by [matching selectors (4)](matching-selectors.md), so a union bound suffices. No product of the two directions of selection on a *single* marked cell at the same probe is needed.

For $m\ge1$ take a family of $m$ ordered rectangles whose four labels agree at corresponding corners. Require all $4m$ cells to be in the given mark. At any fixed positive lower density, every submark of $A$ or $B$ has $\Omega(n^{m+3})$ such families. For $m=1$ use the elementary fourth power bound. In general (1)–(2) of [neighbour octahedra](neighbour-octahedra.md) give $\sum q_{\rm mark}^2\gg n^5$. Use Jensen on the multiplicity to power $m-1$ with probabilities proportional to $q_{\rm mark}$ and $\sum q_{\rm mark}\le n^4$. The upper bound $n^{m+3}$ is immediate. One may discard $O_m(n^{m+2})$ families with any unrequired coincidence, by the same propagation as in that note §2. For $m=1$ this uses the forest bound on two labels and the elementary row or symbol collision count.

For any fixed $m,l\ge1$ there are
$$
                              \Omega(n^{m+l+6})                    \tag{5}
$$
pairs of such families of sizes $m,l$ respectively on $A,B$, with **all** $16ml$ pairs of cells passing $G$. Indeed a positive fraction of the $f$ have a dense neighbourhood. Count first families inside each such neighbourhood. There are at most $n^{m+3}$ possible first families, so $\Omega(n^{m+3})$ of them have a common neighbourhood of size $\Omega(n^2)$. Inside each common neighbourhood count second families. This also removes coincidences between the two families. For any one previously used vertex, fixing it in any given position of a second family costs a factor $1/n$ in its trivial bound by starting with the rectangle containing that vertex.

In particular $m=l=2$ yields $\Omega(n^{10})$ pairs of octahedra with all 64 tests. For $m=l=1$ the four opposite probes are the labels of an actual rectangle, with no free replacement of the fourth one. The conclusion is a positive-density assertion on the joint choices. It does not impose arbitrary different relations on the $16$ label pairs, or make them independent. The approximation conclusion in §§1–2 and the selection assertion (5) may be imposed together by the individual quadruple loads.

## 4. Checks

[DATA] [Checks](code/check_codex_six_pair_tests.py) passed on 40 boards. There were 9,780 probability tables in the convex replacement check, 160 cross-pair omissions, 938 common neighbourhood counts and 160 paired counts with either one or two copies per side. These compare finite sums and norms, without the asymptotic saturation assumptions.
