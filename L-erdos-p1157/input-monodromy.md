# Input pivots. Linear covers and the exceptional duality

[PROOF, provisional hand proof] Use [input boundary §1](input-boundary.md) with $l=5$. The open set for this calculation allows zero off-diagonal entries $b_i$ and requires every $a_i$ nonzero and $\det A\ne0$. Taking out the coordinate hyperplanes later preserves generic components.

## 1. Based specializations

Each solution space is a vector space of dimension $l$ over $\mathbb F_Q$. In fact $y^{[Q]}=D y$ for an invertible matrix $D$. The leading monomials $y_i^Q$ are relatively prime, giving degree $Q^l$, and the Jacobian is invertible. A basis of solutions over $\mathbb F_Q$ is also a basis over the algebraically closed field. Otherwise raising a shortest relation with one coefficient 1 to the $Q$-th power and cancelling $D$ proves that all its coefficients belong to $\mathbb F_Q$.

Choose a common geometric base point with $b_i=0$ and all $a_i$ algebraically independent, enlarging the algebraically closed constants. The two coordinate bases there have vectors $u_i e_i$, with
$$
                     u_i^{Q-1}=c^{-1}a_i^{1-P}.
$$
For each $i$, vary just $b_i=b$ on an affine line through this point. Its monodromy is a subgroup of the common geometric monodromy in these bases. To see the simultaneous inclusion, take the component of the joint ordered frame cover containing the chosen frames. This finite étale component is preserved by the right changes of frame sending the chosen point into the same component. Each connected specialization through that point stays inside it. The frame stabilizer is the generic monodromy group in this identification, since components are the generic orbits and changes of frame are simply transitive on each full fibre. Extending algebraically closed constants does not disconnect the original components.

Let $j=i+1$ cyclically. In scaled coordinates the two only nonconstant basis lifts require
$$
 \begin{split}
 t-t^Q &= A_1(b-a_j^{1-P}b^P),\qquad A_1=u_j/(a_i u_i),\\
 t'-t'^Q &= A_2(b-a_i^{1-P}b^P),\qquad A_2=u_i/(a_j u_j).
 \end{split}                                                     \tag{1}
$$
Their translations are the elementary matrices at $(i,j)$ on $R$ and $(j,i)$ on $C$. Here $t$ is the new $i$-th coordinate of the $j$-th basis vector on $R$, and $t'$ is the new $j$-th coordinate of the $i$-th basis vector on $C$.

## 2. Image of the translations

If the image is proper in the additive $\mathbb F_Q^2$, some nonzero $(\alpha,\beta)$ over $\mathbb F_Q$ annihilates it under absolute trace. The sum of the two trace polynomials applied to $\alpha t,\beta t'$ then belongs to the rational function field in $b$. Subtract its $p$-th power. Modulo functions $v-v^p$, the result is the linear polynomial with coefficient
$$
 \alpha A_1+\beta A_2
 -(\alpha A_1 a_j^{1-P})^{1/P}-(\beta A_2 a_i^{1-P})^{1/P}.           \tag{2}
$$
A nonzero such polynomial cannot be $v-v^p$, by its simple pole at infinity. Put $e=(1-P)/(Q-1)$. As monomials in $a_j$ the four terms have exponents
$$
                e,\quad -1-e,\quad eQ/P,\quad (-1-e)/P.
$$
This comparison can be made in a field with rational powers of the independent $a_i$. The first two exponents are different since $Q=2P-1$ is impossible modulo $p$. Neither equals its own reduced exponent since $P\ne Q$ and $P>1$. Cross equality occurs precisely at $Q=P^2$. Thus outside that case both elementary subgroups occur independently. In all cases each projection is surjective on the indicated elementary subgroup by the one-term version of (2).

The cycle of elementary subgroups generates $\mathrm{SL}_l(\mathbb F_Q)$, by the elementary commutator on a directed path of distinct vertices and Gaussian elimination. Consequently outside $Q=P^2$ the joint group contains the product of the two special linear groups.

## 3. Coupling at $Q=P^2$

Here on geometric solutions put
$$
            I(z,y)=(z^{[P]})^t A y,\qquad
            \mathcal T=\{t:t^Q=c^{-P-1}t\}.
$$
The equations in [input boundary](input-boundary.md) give
$$
 I(z,y)^Q=(z^{[PQ]})^t A^{[Q]}y^{[Q]}
         =c^{-P}(z^{[P]})^t A^{[P]} y^{[Q]}=c^{-P-1}I(z,y).
$$
This perfect pairing takes values in the constant one-dimensional $\mathbb F_Q$-space $\mathcal T$. It is linear in $y$ and $P$-semilinear in $z$, with perfection following from §1 and invertibility of $A$. The geometric action on $C$ is determined by the action on $R$. By §2 the latter contains $\mathrm{SL}_l(\mathbb F_Q)$.

On two independent ordered vectors on each side the orbit invariant is exactly the matrix of the four values of $I$, with **every** matrix in $\mathcal T^{2\times2}$ attained. Indeed take the two vectors in $R$ to the first two coordinate vectors and view the other pair as independent covectors. Prescribe their restriction to the first plane. To see transitivity on extensions, interpret the two covectors as a surjection to dimension two. Match the fixed plane identically, extend a basis of its intersection with the kernel to a kernel basis on each side, and use lifts of a complement to the plane image in the target. These give an isomorphism as required. There is a spare kernel vector outside the plane since $l\ge5$, so the determinant can be corrected to 1. Existence also follows by using two spare coordinates to ensure surjectivity. Off the coupled case transitivity on the two independent frames separately gives one orbit.

## 4. Nonvanishings and Frobenius

The frame count indeed computes the generic components for the actual walk on pairs with no scalar dependencies. At a generic word every nonzero solution has every coordinate nonzero. Otherwise transitivity on nonzero solutions forces a coordinate to vanish identically, contrary to §1. Thus evaluation at a coordinate is injective on the solution space. Every intermediate output $M_a(y_i)$ is also nonzero on nonzero solutions, since transitivity would otherwise put the $Q^l$ distinct values of $y_i$ in the kernel of a polynomial of degree $Q$. The same applies to the second orientation. Consequently independence of the two track vectors in one orientation is equivalent to their evaluated entries having ratio outside $\mathbb F_Q$, for the relevant input or output. The generic component count therefore survives all required opens.

Now use $F=\mathbb F_{p^k}$ with $c\in F^\times$. Frobenius on the geometric components in §3 acts entrywise on the pairing matrix, by the defining polynomial for $I$. Hence the number of fixed top components in the coupled case is $|\mathcal T\cap F|^4$. Otherwise the number is one. This statement concerns the top components **over the word space**, without having to prescribe any Frobenius conjugacy class in a fibre.
