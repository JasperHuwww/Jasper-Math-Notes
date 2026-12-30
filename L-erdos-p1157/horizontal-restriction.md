# Choosing extremizers stable under all large horizontal restrictions

[PROOF, provisional hand proof.] The construction here uses only the horizontal graph and Fourier orthogonality. Notation follows [horizontal grading](horizontal-grading.md). There is no assumption of a positive limiting independence ratio.

## 1. Statement

There is a sequence of dimensions $m\to\infty$ and horizontal independent indicators $f_m$ of density tending to $\lambda_p^\infty$ with the following simultaneous properties. A rooted tree test uses constants, the mark, pointwise products and the walk $T$ any fixed finite number of times. For example $f\cdot T((Tf)^2)$ is such a test. Fix any one test $b$. On each left coset of $H\oplus\bigwedge^2H$ one can perform the same test using just the restricted indicators and steps. Denote the resulting function on the ambient graph by $b[H]$. Whenever $\dim H\to\infty$, even for varying subspaces,
$$
               \|b[H]-b\|_2=o(1).                                  \tag{1}
$$
In addition
$$
     \|\mathbb E(b\mid r,z\bmod\bigwedge^2H)-\mathbb E(b\mid r)\|_2=o(1).
                                                                     \tag{2}
$$
All norms average over the original vertices. In particular (1) is stronger than convergence in probability of unrooted tree densities on random cosets for each prescribed large $H$.

Write $\widehat b(\theta,\xi)$ for ordinary joint Fourier coefficients on the additive coordinates $(r,z)$, $L_\xi$ for the image of the alternating form and $J_{\theta,\xi}=L_\xi+\langle\theta\rangle$. For each fixed $R$ we have
$$
   \sum_{\operatorname{rk}\xi\le R,\ J_{\theta,\xi}\cap H^\perp\ne0}
                           |\widehat b(\theta,\xi)|^2=o(1).          \tag{3}
$$
This includes bounded nonzero central ranks above two. The proof selects one sequence of asymptotic extremizers. The rank-two assertion for the initial indicator on a hyperplane already holds for every asymptotically extremal sequence by horizontal grading §2.

## 2. A monotone energy

For any test $b$ with $|b|\le1$ define
$$
    D(b)=\sum_{\theta,\xi}p^{-k}
        (1+1_{\theta\in L_\xi})|\widehat b(\theta,\xi)|^2,
                    \qquad k=\operatorname{rk}\xi .               \tag{4}
$$
This is at most two. The second summand alone is $\|Tb\|_2^2$. On restricting the function, without recomputing the test, let $D_H(b)$ be the average over the left cosets of their own energies. On frequencies with preserved rank, (4) gives their contribution to $D_H(b)$ if $p^{-k}$ is replaced by $p^{-k'}$ and the membership test by $\theta|_H\in L_{\xi'}$, where $\xi'=\xi|_{\wedge^2 H}$ and $k'=\operatorname{rk}\xi'$.

Indeed use a uniform representative $(u,v)$ in the whole group. The restricted character at $(a,c)\in H\oplus\bigwedge^2H$ has constant phase $e_p(\theta(u)+\xi(v))$, central frequency $\xi'$, and horizontal frequency
$$
                  \theta|_H+\xi(u\wedge\cdot)|_H.
$$
After integrating over $v$ only equal original $\xi$ survive. For these the equality of restricted horizontal frequencies does not depend on $u$. In computing the first term of (4), integration over $u$ then forces equal original $\theta$. For the second term there is a qualification when the rank drops. We give the exact argument below.

Write $T_H$ for the walk using just the steps in $H$. At each original central frequency the second term for the restricted energy is exactly $\|(T_H b)_\xi\|_2^2$, by averaging the coset identity. If $L_\xi\cap H^\perp=0$, then $k'=k$ and $L_{\xi'}=L_\xi|_H$. Hence the phase shift in the horizontal frequency belongs to $L_{\xi'}$, and the second membership test is independent of $u$. Its contribution is as stated. If $L_\xi\cap H^\perp\ne0$, then $k'<k$ since the image of the form on $H$ has dimension at most $\dim(L_\xi|_H)$. We retain only nonnegativity for the new second term in this case. In particular with $\Delta_H(b)=D_H(b)-D(b)$ we have
$$
 \Delta_H(b)\ge
 \sum_{k'<k}(p^{-k'}-2p^{-k})\|b_\xi\|_2^2
 +\sum_{k'=k,\ \theta\notin L_\xi,\ \theta|_H\in L_{\xi'}}
                        p^{-k}|\widehat b(\theta,\xi)|^2.            \tag{5}
$$
This bounds the sum in (3) times $p^{-R}$, since ranks are even and $p\ge3$. At equal rank the second sum picks up exactly the increase in the intersection from adding $\theta$.

We also have
$$
            \|T_H b-Tb\|_2^2\le 4\Delta_H(b).                       \tag{6}
$$
For $k'<k$ use twice the sum of the two squared norms, at most $2(p^{-k'}+p^{-k})\|b_\xi\|_2^2$, by the operator norms on the cosets and on the whole group. Its ratio to the first weight in (5) is at most $20/7$. For $k'=k$, on old core frequencies ($\theta\in L_\xi$), $T_H$ agrees with $T$ exactly. The $H$-step samples the readings on $L_\xi$ uniformly. On the other frequencies $T$ is zero and the calculation with $u,v$ gives exactly the second summand of (5) for the error.

## 3. Simultaneous selection

Enumerate the tests, starting with the mark and placing subexpressions first. Among all independent indicators with dimensions tending to infinity and densities tending to $\lambda_p^\infty$, first maximize the limiting value of (4) for the first test, then for the second keeping the first optimum, and so on. Formally take the closure of limit vectors of the density and the countably many energies in the product of their compact intervals. This limit set is already closed by diagonal selection taking dimensions larger than the index. Nested compactness gives a simultaneous lexicographic maximum. Choose a realizing sequence.

We use the following elementary property of this selection. For a finite initial list, suppose a random indicator on dimensions tending to infinity has expected density tending to the optimum and expected test energies tending to the selected values up to the test preceding $b$. Then its expected $b$-energy is at most the selected value plus $o(1)$. Indeed the density converges in probability, since its upper excess is bounded by the gap between the finite maximum and the limit. Inductively each earlier energy has vanishing upper excess in probability, or one could select a deterministic sequence violating its lexicographic optimality. Convergence of its expectation and boundedness then give convergence in probability. The same upper excess argument now applies to $b$.

Fix arbitrary $H$ of dimension tending to infinity. On a uniform left coset the restricted mark is independent and has the correct density in expectation. Inductively assume that for all earlier tests (1) holds and $\Delta_H=o(1)$. The expected recomputed energies of these earlier tests converge to their optima, since a quadratic form of norm at most two on bounded inputs changes in mean by at most four times the root mean square error. For the next test (1) follows from the earlier (1) by the product inequality or by (6) and contraction, starting with zero error for the mark and constants. Thus $D_H(b)$ differs by $o(1)$ from the expected recomputed energy. The selection property gives its upper bound, and (5) supplies the lower bound. This proves $\Delta_H(b)=o(1)$ and closes the induction.

Now (3) follows from (5). For (2) all nonzero central frequencies retained have $k'=0<k$ so each pays at least $1-2p^{-2}$ in (5), even for unbounded old rank. Also
$$
    \big\|\mathbb E(b\mid\text{left coset of }H\oplus\wedge^2H)
                          -\mathbb E b\big\|_2=o(1),                 \tag{7}
$$
by (2) and (3) at $k=0$ on the nonconstant row frequencies trivial on $H$. These results hold uniformly over all choices of $H$ with increasing dimension. They need no averaging over its direction. For $b=f$ one may additionally replace the row mean in (2) by the global mean by horizontal grading §2.

## 4. Extensions

The same estimates hold for fixed linear combinations and uniform limits of bounded tree tests. In particular this covers fixed continuous functions of finitely many of the tests, by polynomial approximation on a compact box. For the spectral projections $P_k$ and $P_k^\pm$ at any fixed positive rank, restriction and recomputation agree in mean square too. The nonzero eigenvalues of $T$ lie in $\{1,\pm p^{-1},\pm p^{-2},\ldots\}$, so these spectral multipliers can be uniformly approximated on the common spectrum by polynomials in $T$. The error estimate remains valid in every coset. One can thus also apply bounded Lipschitz functions to finitely many of the projected fields and continue with bounded tree operations. For (2), (3) and (7) the corresponding Fourier or conditional expectation operators are contractions, so approximation suffices. No uniformity for a subspace chosen separately at each vertex follows from this argument.
