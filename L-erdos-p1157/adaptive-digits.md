# A precision obstruction after reading the Frattini coordinates

[PROOF, negative for one method] In [primitive squares §8](primitive-squares.md) bounded-rank queries of unlimited order can be made before reading all the exponent bits. The following limits a possible extension in the reverse order. It concerns a simultaneous choice of lifts, without any assertion about the existence of an extremal mark.

Write $T=T(m,l)$ and take $l\ge m+1$. There is an epimorphism
$$
                 E:T\to(\mathbb Z/p^{m+1})^m
$$
lifting the Frattini map $\pi$, by reading exponent sums in the cyclic base of the monomial group, one variable at a time. For $z\in\mathbb F_p^m$ take the coefficients $\widetilde z_i\in\{0,\ldots,p-1\}$. Define cyclic readings with values in $\mathbb Z/p^{m+1}$ by
$$
              \lambda_z(g)=E_1(g)+
                        \sum_{i=1}^{m}p^i \widetilde z_i E_i(g).
$$
All readings are onto, agree modulo $p$ and have target generator rank one.

Take any $h\ne0$ and $z$. If $\pi g=h$, put $i=\min\{j:h_j\ne0\}$. Then
$$
    \lambda_{z+h}(g)-\lambda_z(g)
                  \equiv p^i \widetilde h_i^2 \pmod {p^{i+1}}.     \tag{1}
$$
In particular there is **no lift** of $h$ simultaneously in the two kernels at $z,z+h$. If we increase the precision by one in both the domain and codomain, not even membership in the order-$p$ subgroups of both targets is possible. This stronger failure rules out requiring both readings merely to be constant on the fibres of $\pi$ in the generated subgroup, since $g^p$ must then be killed. The example uses only the first of the two vertices of a projected cell, and already obstructs every projected affine line in that input.

For bounded-order readings there is a contrasting observation of the Ramsey session. If a positive fraction of projected cells have a specified property, choose an arbitrary section $s$ of $\pi$. On these cells $z\in V^2$ and arbitrary $t\in V^k$ record the bounded list of values $\rho_z(s(t_i))$ in a fixed bounded alphabet. One code occurs on positive joint density. Apply [primitive squares (4)](primitive-squares.md) in its homomorphism form to all the slots
$$
      (z+(r\cdot h,u\cdot h), t),\quad
      (z+(r\cdot h,u\cdot h),t+h),\qquad r,u\in\mathbb F_p^k ,
$$
where $h\in V^k$. For fixed $k$ a positive fraction of all such choices work, so we can take independent $h_i$ for $m$ large. Then $s(t_i)^{-1}s(t_i+h_i)$ are simultaneous lifts in the kernels at every projected cell of the grid. The growing targets in (1) preclude using this conclusion with only a rank bound. They do not disprove conditional equidistribution for such targets by another argument.
