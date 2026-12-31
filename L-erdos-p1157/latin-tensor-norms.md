# Tests on the weighted incidence tensor of a partial Latin table

[PROOF, provisional hand proof] All norm comparisons here are finite. The application to BES invokes [ordinary scarcity §1](ordinary-scarcity.md), including the inverse theorem and the metric inputs recorded there. Write $E\subset X\times Y\times Z$ for a partial Latin table of order $n$ and
$$
      \nu=\mathcal N_E/n^5 .
$$
Here $\mathcal N_E$ counts ordered pairs of ordered rectangles with equal entries at corresponding corners, including repetitions. Permuting axes does not affect the count. One can give the eight cells the vertices of a cube, and use one common coordinate along each edge in its designated direction. Permuting the three edge directions permutes these assignments. Choosing the first rectangle and the first row of the second determines the rest by linearity, so $0\le\nu\le1$.

The application throughout is the following. A fixed positive lower bound on $\nu$ gives, under the cited inputs, for every fixed palette some one colour with $\omega(n^2)$ actual four-sets on at most seven points, with the matched diagonal available separately in all three orientations. Even $O(n^2)$ witnesses at a single orientation forces $\nu=o(1)$. The norm inequalities below use no rate in this implication.

## 1. A weighted moment for arbitrary orthonormal directions

Allow $T$ any complex tensor supported on $E$ with entries of modulus at most one. All inner products use counting measure, conjugate linear in the first argument. Write $\|\cdot\|_p$ on matrices for the Schatten norm and $\|\cdot\|_F$ for the Euclidean norm of the array. Form
$$
 W_{xy,z}=T(x,y,z),\qquad
 L_{xx',yy'}=(WW^*)_{xy,x'y'} .
$$
Expanding $\operatorname{tr}((LL^*)^2)$ and bounding the summands in modulus gives
$$
                    \|L\|_4^4\le \nu n^5,                          \tag{1}
$$
with equality for $T=1_E$. Each matched label at a corner is summed once in $WW^*$. This is the rectangle expansion also used in [mixed four-table tests](mixed-four-tables.md).

For $u\in\mathbb C^X$ put $T_u(y,z)=\sum_x\overline{u(x)}T(x,y,z)$. For **any** orthonormal list $(u_i)$,
$$
        \boxed{\quad\sum_i\|T_{u_i}\|_4^8\le \nu n^5.\quad}        \tag{2}
$$
Indeed $v_i=u_i\otimes\bar u_i$ are orthonormal, and $L^*v_i$ is the vectorized conjugate of $T_{u_i}T_{u_i}^*$. Hence
$\|T_{u_i}\|_4^8=\langle v_i,LL^*v_i\rangle^2
 \le\|(LL^*)v_i\|^2$. Sum and apply (1). Disjoint supports of the coordinate slices give the separate bound $\|T_u\|_F^2\le n\|u\|^2$.

Two quantifiers are useful here.

* In any orthonormal basis the total squared energy on the first $k$ singular values of each slice is at most $\sqrt k\,\nu^{1/4}n^2$. Indeed each slice contributes at most $\sqrt k\,\|T_u\|_4^2$, and Hölder gives the result. The selected singular directions can depend on the slice.
* For every $a>0$ there is a subspace $H\le\mathbb C^X$ of codimension at most $\nu n/a^8$ on which **every** unit vector has $\|T_u\|_4\le a\sqrt n$. Greedily choose a violating unit vector in the current orthogonal complement until none remains. Equation (2) bounds the number chosen. The projection of $T$ off $H$ on this axis has squared energy at most $\nu n^2/a^8$.

For example, if $\nu=o(1)$ and nonzero, put $a=\nu^{1/10}$. At a positive minimum degree $\delta n$ and unit-modulus weights on the table, every unit direction in $H$ then gives a matrix of stable rank at least $\delta\nu^{-1/5}$, since $\|T_u\|_F^2\ge\delta n$ and $\|T_u\|_{\rm op}\le\|T_u\|_4$. This is a uniform statement outside a subspace of removed dimension $o(n)$, with the retained directions taken orthogonal to the removed space.

## 2. Arbitrary tensor approximants

For an unrestricted complex tensor $S$, write
$$
  R=\|S\|_F/n,\quad \kappa=n^{-2}\sum_{(x,y,z)\in E}|S(x,y,z)|,
  \qquad
  J=n^{-3/2}\inf_{S=\sum_i u_i\otimes B_i}
             \sum_i\|u_i\|\,\|B_i\|_{4/3}.
$$
The infimum uses finite lists of arbitrary length. For any one of the three choices of singled-out axis,
$$
     \boxed{\qquad \kappa^5\le {5^5\over4^4}\, R\sqrt\nu\,J^4 .\qquad}      \tag{3}
$$
Choose phases of $T$ on $E$ so that $\langle T,S\rangle=\kappa n^2$. For the subspace in §1 the removed component costs at most $R\sqrt\nu\,n^2/a^4$ by Cauchy. On the retained component pair each $B_i$ against $T_{\operatorname{proj}_H u_i}$ by Schatten duality. Hence $\kappa\le R\sqrt\nu/a^4+a J$. Minimize over $a>0$ to get (3), with the zero cases immediate.

In particular, suppose $\|S-T_0\|_F\le\rho\|T_0\|_F$ for a unit-modulus weighting $T_0$ of $E$, with $\rho<1$. Then $\kappa\ge(1-\rho)|E|/n^2$ by Cauchy, and $R\le1+\rho$. For a dense sequence and fixed $\rho<1$, bounded $J$ suffices for the application in the introduction. More generally the mass $\kappa$ alone suffices when $R,J$ are bounded. There is no entrywise control required away from the table.

In a rank-one decomposition with Euclidean unit vectors on all three factors and scalar coefficients $c_i$, one has $J\le n^{-3/2}\sum_i|c_i|$. Thus a dense sequence with $O(n^2)$ witnesses at one pivot orientation has, for **every** such approximant,
$$
                \sum_i |c_i|\gg_{\rho,\delta} n^{3/2}\nu^{-1/8}
$$
when $|E|\ge\delta n^2$. With $\sum_i |c_i|^2\le Cn^2$ the list length is $\gg_{\rho,\delta,C} n\nu^{-1/4}$. This does not lower bound unrestricted algebraic tensor rank at that scale. Cancellations with arbitrarily large coefficients are outside the last inference. An independent test for even high-rank slices appears in [realigned projections](latin-realignment.md).
