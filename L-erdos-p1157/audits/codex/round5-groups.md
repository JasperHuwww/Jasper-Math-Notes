# Round 5. All finite group tables

The files [group colours](../../group-colours.md), [group gap](../../group-gap.md), [matrix flips](../../matrix-flips.md) and [averaged flips](../../ramsey/averaged-flips.md) overlap the new BES §§12.483–485. This is a local audit of the two-colour argument and the strict gap for **three disjoint parts, counting all three pivots**. It uses the previously reviewed [group inputs](round4-groups.md). See the [direct full-table estimate](round5-transport.md) and the [independent group calculation](round5-group-operator.md).

## 1. Opposite operators and spectral equality

Write the group relation as \(xyz=1\). With a fresh first entry \(xh\), the opposite of the original cell has second entry \(h^{-1}y\) and first entry \(xh^2\). A fresh second entry \(h^{-1}y\) gives the other operator. For the common line in the adjacent-box calculation, use independent initial variables \(x,y,z\). The two opposite rows on the line of product \(xy\) are \(a=xyzx\) and \(b=z^{-1}y^{-1}\). Then \(a^{-1}b=(a^{-1}x)^2\). Given \(a,xy\), the variable \(x\) is uniform by the bijection with \(x,y,z\). This checks the square law with the indicated order of multiplication.

The weighted sign flip at one pivot follows from the rectangle cap on both colours. The conditional probability of equal matched signs given the two transverse vertices is \(1/2+o_{L^1}(1)\) by the scalar shadow operator bounds on the two incident matrices. Hence the positive part of \(fR_Xf\) tends to zero in \(L^1\). For the integrated inequality, expand the four-colour-equality indicator (four cells, two colours) in pair products and parity. With line biases vanishing this gives \(2e_X=-\langle f,R_X f\rangle+o(1)\), where \(e_X\) is the even-parity probability. The opposite signs at two different pivots agree unless at least one parity is even. This yields group colours (2) in each rotation.

For right indices of \(\pi(x)\otimes\rho(y^{-1})\), the first operator averages \(\pi(h)^2\otimes\rho(h)\). Summing over the internal index \(j\) in the invariant projection on \(\pi\otimes\pi\otimes\rho\) gives precisely

\[
 \sum_{\alpha,j} v^\alpha_{ijk}\overline{v^\alpha_{jlm}} .
\]

Interchange of the two \(\pi\) indices commutes with the projection. Slicing an orthonormal eigenbasis on the first index and multiplying the slices by \(\sqrt{\dim\pi}\) gives orthonormal copies of \(\pi^\vee\) by Schur orthogonality. Thus on a middle type of dimension \(d\) the first term vanishes off \(\pi^\vee\), and its nonzero eigenvalues are \(\pm1/d\). A negative direction requires \(\rho^\vee\subseteq\bigwedge^2\pi\). The second term exchanges the roles. The square operator has scalar equal to the Frobenius–Schur indicator divided by \(d\), by tracing the square against the interchange.

* At \(d=1\) neither switch can be negative. A nonreal middle character cannot attain equality.
* At \(d=2\) either negative direction forces the other outside representation to be the determinant character. Both cannot occur at once. Equality requires the real orthogonal planar type. Its determinant is nontrivial because planar rotations alone commute.
* At \(d=3\) equality needs two negative directions, with the three representations equivalent and real. The alternating square is the determinant twist. Taking determinants forces determinant one. Both negative lines in the multiplicity space are the volume tensor line. This identification rules out a sequence of distinct negative lines approaching one another. On the complement the claimed bound follows. Cyclic compatibility follows by realizing the three right indices as invariant tensors on the common-right-translation quotient of \(L^3\).
* For \(d\ge4\) the bound \(3/d\) suffices.

There is a uniform spectral separation off these cases. To impose the three near-equalities, first project to the common **central isotypes**. These projections commute. In degree three the surviving negative multiplicity line is common to the three tests, in degree two the multiplicity is one, and in degree one there is no multiplicity issue. This avoids inferring closeness to an arbitrary intersection from three noncommuting approximate projections. Single-coordinate biases discard trivial vertex types. On a planar summand \(a_\pi(x)\det\pi(y)\), direct substitution gives \(-1/2\) for \(R_X\) and zero for the other two. Thus (5)–(6) have the indicated coefficients.

## 2. Two normal subgroups and row refinement

The rotation-axis count yields the three spatial orders \(12,24,60\), each dividing 120. For \(H=\langle g^{120}\rangle\) and \(K=\langle g^{240}\rangle\), \(K\subseteq H\). Real character and spatial terms factor through \(L/H\). Images of both subgroups in a planar term are rotations. On a quotient cell, rows, columns and entries are pairwise independent uniform on their individual cosets, and every nonconstant planar restriction is a sum of a character and its inverse. For an order above two the conjugation action on this pair determines the determinant character on the whole group. Consequently distinct determinant groups are orthogonal on a row coset, even though several representations with the same determinant can interfere there. Grouping before squaring in (8) is necessary. For each fixed determinant the projection onto functions \(v(x)\lambda(y)\) is small uniformly by the scalar operator norm. Excess row energy above one tends to zero by the conditional row projection of the sign.

On an \(H\)-cell with positive row variation the approximation to \(R_X f\) is a function of \(x\) with variance bounded below. Clipping and the positive-part estimate imply a positive fraction of nearly monochromatic rows. This gives (10) after centering in the column. For the limiting argument choose cells good for all three positive-part estimates and the three operator approximations. The normalized bad mass vanishes by Markov. Within a selected cell take limits of the bounded conditional means \(A,B,C\) together with \(f\). Pairwise independence persists. The constants in (11) have convergent subsequences by the conditional \(L^2\) bounds.

If either \(B\) or \(C\) is constant, (10) forces both constant because the other variable stays uniform on every fixed row. Otherwise all three means vary. The conditional expectation of \(f\) given \(A\) is \(A\), so off its threshold the inequality in (11) forces \(A=\pm1\), and likewise on the other axes. Pairwise independence prohibits opposite endpoint signs on distinct axes. Each distribution therefore has a common pure value, say \(+1\), and one interior value. On the fibre \(A=1\) the two other marginals are unchanged and sum to \(2p\). Their common lower endpoint must be \(2p-1\). Their masses at one are both \(1/2\), and the same holds for \(A\). Thus a sequence of row sets of relative size tending to \(1/2\) satisfies (10).

For a character of order \(\ge3\), an arc of relative length \(1/20\) holds at most \(1/20+1/3\) of the uniform mass. On a set of density at least \(0.49\), a fixed fraction lies outside the arc centered at the mean direction. This gives a common bound \(1-c\) on the modulus. The quadratic form in the two coefficients of (10) then dominates \(c(|b_\chi|^2+|c_\chi|^2)\). The remaining order-two characters on \(H\) are trivial on the generators of \(K\). Thus \(x,yK\) suffice in (9). This step uses \(K\) explicitly.

## 3. The binary cube and the parity contradiction

The order-above-two part for \(K\) is a union of whole character-pair groups on \(H\), since a restricted character and its inverse have the same order. Conditional averaging over the child row cosets controls its mass by the parent energy. The tail above two costs \(o(1)\) by (8). This gives a fixed positive-density \(R_0\) with the two required bounds. After conditioning on \(R_0\), each character probability averaged over the row is \(o(1)\) uniformly, by (8) divided by two fixed lower bounds. Parseval on the quotient and Cauchy show that the mean answer is \(1/2+o(1)\).

**A smaller test for (12).** Write \(d=|R_0|/|L/K|\). One can take

\[
  \mathbb E_{R_0^2} I(r,r')I(r',r)\ge d^{10}/132-o(1).
\]

Use the twelve positions \((u_1,u_2,0,0),(u_1,u_2,1,0),(u_1,u_2,0,1)\) in the four-cube. Conditional on the first two directions, the three translated two-faces have independent uniform origins \(v,v+h_3,v+h_4\). Lift each vertex independently as in the draft. The probability all twelve rows lie in \(R_0\) is at least \(d^{12}\) by Jensen on the cube-density cubed and the two-cube Cauchy bound. The binary matrix \((l_u+l_v)\cdot(u+v)\) has rank at most ten even on these twelve indices. The matrix of all unequal pairs has rank twelve over \(\mathbb F_2\), since the all-ones matrix squares to zero in even size. Thus at least one of the 66 pairs agrees. Individual distinct positions have independent uniform row marginals, and character draws are fresh. Dividing by \(66d^2\) bounds the agreement probability on \(R_0^2\) below by \(d^{10}/66\). The two answers each have marginal \(1/2+o(1)\), so half the agreement probability up to \(o(1)\) is both positive. The original sixteen-position argument also works.

Given the two quotient rows and the initial quotient column, the final quotient column is determined. After rounding using (9), equality on the two rows is tested on two independent row lifts. Projection onto the high-order character pairs gives (13) because each determinant factor sums to twice its value or zero. Errors average to zero at each slot, including the translated column, by uniformity at fixed row cosets. This forces even parity at positive frequency.

For the reverse bound restrict the first row alone. The approximation by a function of \(x,yK\) kills the varying entry term by orthogonality on each \(K\)-cell. Hence \(R_Zf\) is nearly constant on the cell. The restricted high-order row projection has variance bounded below, so both signs occur with probabilities bounded below except on negligible mass. The rotated positive-part estimate forces this constant to have vanishing absolute mean. The cross signs have correlation \(o(1)\). The matched pair has correlation \(o(1)\) by the unrestricted second row at fixed pivot. Equalities of the two diagonals therefore each have probability \(1/2+o(1)\) and intersect with probability \(o(1)\) by the flip. Their simultaneous failure also has probability \(o(1)\). The even-parity event consequently has vanishing probability, which persists after imposing the second positive-density restriction. This contradicts (13). Restricting both rows at the outset would not justify the correlation estimate.

## 4. The quotient and the strict gap

The remaining planar images have exponent dividing 480, hence dihedral order at most 960. The spatial orders follow from the stabilizer count. At order 60 a normal line-preserving subgroup with a unique rotation axis would make that line invariant. For the Klein four case, the three perpendicular half-turns have centralizer of order four in \(SO(3)\), whereas the conjugation action has image of order at most six. A proper irreducible normal subgroup would have order 12. Conjugation by an element of order five then fixes a nonidentity member since \(11\not\equiv0\bmod 5\), impossible by the order-five axis stabilizer. Orders 12 and 24 give solvable images by the Sylow-three action. The subdirect product of simple images splits into simple factors by the projection-kernel argument. It splits from the solvable projection because a common quotient is both perfect and solvable.

In the solvable projection, the elementary abelian normal subgroup induction produces an odd Hall subgroup: for a normal two-kernel the displayed cocycle average is valid since multiplication by the odd group order is invertible there. This Hall subgroup is abelian by projection. A Sylow two-subgroup embeds in a product of two-groups of bounded orders, so its nilpotency class is uniformly bounded. Their setwise product is the entire solvable group. The resulting use of [product steps §7](../../ramsey/product-steps.md) needs only fixed colours on the latter factor. Rounding the conditional mean onto the bounded-image quotient changes a vanishing fraction of signs. Quotient rectangle laws are exact, and each slot is uniform, so this preserves the contradiction. The external abelian removal and nilpotent partition inputs remain those of [round 4](round4-groups.md).

This verifies the two-colour reduction at the level of a hand proof. The separate [signed estimate](round5-group-operator.md) converts a putative single-colour near-half counterexample into a two-colour one. Indeed both linear and cubic terms in the difference of the all-hit and all-miss probabilities vanish, in each pivot convention. In the cubics with both matched terms fix the common pivot and use the cross cut. In the others use the signed operator with the two crosses as tests. Relabelling by the relation \(xyz=1\) covers all rotations. This establishes the strict gap subject to the cited external inputs. It does not select a prescribed pivot or address arbitrary positive density.

The balanced class argument of group gap §4 also passes. The \(1/18\) retained mass on a specified rainbow ordering exceeds the independent \(1/27\). Scalar convolution therefore selects a nontrivial representation of bounded degree by Bessel. With the degree fixed, cut replacement in each matrix entry gives (3) there. Summing over the two distinct other colours with one fixed extends the identities to equal triples by the zero sums. Fourier averaging at a nonzero frequency gives \(AB=C,\ CB^*=A,\ A^*C=B\) with \(C\ne0\). Thus both \(A,B\) have norm one in the limit, forcing degree one by Bessel. Cubing the limiting constant-phase relation forces a ternary character by orthogonality. The resulting coset table has the required order and is an isotope of the kernel table. The §5 application also relies on the earlier general stability statement and on the fixed-base selection rule.

## 5. Independent computation

[Integer checker](round5-groups.py) constructs the three operators by multiplying group elements, without importing representation lists. It verifies positive semidefiniteness of the single and summed deficits by exact elimination with positive row rescalings. At zero pivot the active row must vanish. The kernel dimension of the sum is the simultaneous equality dimension.

| Group order and type | Single kernel | Common kernel |
|---|---:|---:|
| Dihedral 6 | 17 | 12 |
| Dihedral 8 | 33 | 18 |
| Dihedral 10 | 33 | 24 |
| Dihedral 12 | 57 | 30 |
| Dihedral 14 | 49 | 36 |
| Dihedral 16 | 81 | 42 |
| Quaternion 8 | 25 | 6 |
| Alternating 4 | 38 | 27 |

These dimensions agree with the predicted character, planar and spatial summands. In the tetrahedral representation the checker also verifies orthogonality, the Hilbert–Schmidt computation, all 1,728 ordered transport identities, and 156 direct signed evaluations of the mixed-product formula. These finite tests do not certify the limiting argument.
