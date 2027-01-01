# Moving phase classes on a partial Latin table

[PROOF, provisional hand proof] The conclusion is a cancellation test at half density. It extends [skew products §1](skew-products.md) from invariant scalar tests to classes that can be permuted and modified by bounded partitions depending on the pivot. The diagonal is supplied by [compact diagonal](compact-diagonal.md). All cuts below allow arbitrary bounded complex unary factors.

## 1. Phase classes

Use a partial Latin table as in [compact diagonal §1](compact-diagonal.md), with $F(x,y)$ its occupied indicator and $f=2F-1$. Suppose
$$
 F,G,H=1/2+o_{\rm cut}(1),\qquad
 \mathbb E_{z,x,u}G(x,z)G(u,z)|f(x,P_z u)+f(u,P_z x)|=o(1).
 \tag{1}
$$
This holds at density tending to $1/2$ with $o(n^3)$ unordered witnesses on at most seven points, by [half cap §§1,7](half-cap.md). For the second assertion one can also sum the two indicators on each active rectangle by the cut of $F$ and discard the negligible both-positive count.

A phase is a unit modulus function. Write $\mathcal B_k$ for phases on a product of two parts of the form
$$
             \alpha(x)\beta(y)\omega(i(x),j(y))
$$
for phases $\alpha,\beta,\omega$ and at most $k$ types on each side. Multiplication multiplies the budgets, conjugation preserves them, and restriction to subsets is allowed.

Let $\mathcal D_n$ be any collection of phases on $X\times Y$ containing $1$. Require the following two properties.

* For each $\eta>0$ there is $k(\eta)$ such that $D,D'\in\mathcal D_n$ and $\|D\overline{D'}\|_{\rm cut}>\eta$ imply $D\overline{D'}\in\mathcal B_{k(\eta)}$.
* For every $\eta>0$, outside at most $\eta n$ exceptional pivots there is a uniform finite budget $l(\eta)$ such that each $D\in\mathcal D_n$ has some $D'\in\mathcal D_n$ with
$$
         D(x,P_z u)\overline{D'(u,P_z x)}\in\mathcal B_{l(\eta)}
           \quad\text{on } X_z\times X_z .                         \tag{2}
$$

The conditions are for all sufficiently large $n$ at each tolerance. The identity (2) is exact **including $u=x$**. In the first condition we may take the cut norm to be the supremum of correlations with products of unit-bounded unary tests. Then
$$
                   \boxed{\quad\sup_{D\in\mathcal D_n}
                         \|f\bar D\|_{\rm cut}=o(1).\quad}           \tag{3}
$$
The choices in (2) can depend on the pivot and the phase. Even when the classes are known to be permuted, it does not suffice to apply the single-phase argument to their sum, since the finite type changes can depend on both active indices.

## 2. Compact coefficients

Pass to an arbitrary nonprincipal ultralimit of the sequence, also allowing a subsequence first. Use the Hilbert ultraproduct of normalized $L^2(X\times Y)$ and the closed span $\mathcal K$ of products of uniformly bounded unary sequences. The bounded elements of $\mathcal K$ used below are precisely bounded sequences approximable in mean square by bounded product partitions at each fixed tolerance along the ultrafilter. One direction uses quantization of the bounded unary factors, the other expands a step. An orthogonal residual of a bounded sequence has vanishing cut norm if represented by bounded arrays, by choosing the two witnessing unary functions at each order.

Let $D$ range over sequences from $\mathcal D_n$. Identify two when their quotient is in $\mathcal B_k$ on an ultrafilter-large set for some fixed $k$. Multiplication by this quotient preserves $\mathcal K$ in both directions. Inequivalent phases have orthogonal subspaces $D\mathcal K$ by the first condition. Define
$$
      c_D=\operatorname{proj}_{\mathcal K}(f\bar D),\qquad
      e_D=\|c_D\|_2^2.
$$
The coefficients have representatives bounded by one. Indeed choose nested bounded product partitions whose step projections of $f\bar D$ converge in $L^2$ to $c_D$ by approximating the projection itself and taking common refinements. Each such conditional mean has modulus at most one. Taking a representative and radially clipping at one therefore does not change it in the ultraproduct. The energy and the summand $D c_D$ depend only on the class. By orthogonality the sum of energies over any finite set of different classes is at most one.

If (3) fails on the chosen limit, the positive maximum energy $e$ exists and the list $D_1,\ldots,D_m$ of its distinct maximizing classes is nonempty and finite. Indeed there are at most $1/b$ classes of energy at least $b>0$. Put $c_i=c_{D_i}$. The class of $1$ has zero energy by (1).

## 3. The maximizing list is transported

Call a pivot sequence typical here if its flip error tends to zero and, for every $i$,
$$
  \mathbb E_{x,y}G(x,z)H(y,z)|c_i(x,y)|^2\ \longrightarrow\ e/4.   \tag{4}
$$
These properties hold up to vanishing tolerance off a vanishing fraction of pivots. Indeed $|c_i|^2$ is compact, and on any fixed product partition the active mass is asymptotically one quarter in mean absolute error over $z$ by the two incidence cuts. Its approximation error costs at most its global $L^1$ error.

Take a typical sequence satisfying (2) with bounded budget. For $D_i$ let $D'$ be its image. On active indices we have
$$
 f(x,P_z u)\bar D_i(x,P_z u)
   =-\bar D_i(x,P_z u)D'(u,P_z x)\, f(u,P_z x)\bar D'(u,P_z x)
       +o_{L^1}(1).
$$
Replace each occurrence of $f\bar D$ by $c_D$. The resulting error tends to zero in **cut** on the active square with full denominator, by separate partial permutations and the bounded type budget. Each side now is compact on that square extended by zero. A compact sequence with vanishing cut has vanishing $L^2$ norm by orthogonality to its own approximations. Thus the active mean squares of the two coefficients agree. We cannot use (4) directly for the new, pivot-dependent $D'$. We first know only $e_{D'}\ge e/4$ from its full norm.

Include the finitely many classes of energy at least $e/4$ in the typicality test (4), using their own energies on the right. This extra condition is imposed before choosing the pivot sequence. Now $|c_{D'}|$ agrees in $L^2$ with the modulus of one of these fixed representatives. Hence $e_{D'}=e$ and the image is in the maximizing list. Different source classes have different images. Otherwise $D_i\bar D_{i'}$ on the active rectangle is a phase in a bounded type budget by (2). Its cut there is bounded below since one type rectangle has mass at least $(1/4-o(1))/k^2$ for a fixed budget $k$, and the unary factors can be canceled. This contradicts inequivalence. Consequently the image assignment is a permutation.

For clarity, fix $\eta>0$ and use just the pivots covered by the second hypothesis with budget $l(\eta)$ and the enlarged typicality test. For a uniform finite budget $K$ on an ultrafilter-large set of orders, each such pivot admits a permutation $\pi_z$ of the maximizing list satisfying (2) for $D_i,D_{\pi_z i}$ with budget $K$. If this failed, pick a sequence where the least possible budget diverges, by maximizing it at each order. The preceding argument for that sequence and multiplication by the bounded type quotients to the chosen representatives give a fixed budget, a contradiction. Empty pivot sets require no test. We may choose $\eta<1/2$ so that typical covered pivots always exist on the relevant orders.

## 4. Diagonal return and cancellation

With these permutations the compact comparison just proved says
$$
 c_i(x,P_z u)=
  -\bar D_i(x,P_z u) D_{\pi_z i}(u,P_z x)c_{\pi_z i}(u,P_z x)
                  +o_{L^1}(1)                                      \tag{5}
$$
in the full active average on the retained pivots. This follows also by choosing a worst such pivot if necessary. At fixed $i$ split by the finitely many values of $\pi_z i$. Combine the two types at an index into one of at most $K^2$ types. By (1) of [compact diagonal](compact-diagonal.md), (5) holds in diagonal mean too. All compactness arguments in that note work taking the ultralimit at each fixed tolerance.

Multiply by $D_i(x,P_z x)$ there and sum over $i$. For $h=\sum_i D_i c_i$ this gives $2h(x,P_z x)=o_{L^1}(1)$ on the retained incidence. Discarding the other pivots costs at most $2m\eta+o(1)$ in the doubled expression. Letting $\eta$ decrease gives $\mathbb E F|h|\to0$ by disjointness of the matching graphs. But
$$
       \langle F,h\rangle
          =\tfrac12\langle 1+f,h\rangle
          \ \longrightarrow\ me/2>0,
$$
using orthogonality to the constant class and the projection identity. This proves (3). The argument shows why the pivot-dependent image must first be placed on a finite list before testing its activation.

## 5. Bicharacters

Let $X,Y$ be finite abelian groups of equal order and take all bicharacters as $\mathcal D_n$. If the map $x\mapsto D(x,\cdot)$ has image size $r$, the associated normalized kernel has operator norm $1/\sqrt r$ by character orthogonality. Both type counts needed to describe $D$ are at most $r$ by the two radicals. Thus the first hypothesis holds for quotients.

Suppose that, up to $o(n^2)$ exceptional entries, each $P_z$ is the restriction of an affine isomorphism $x\mapsto A_zx+b_z$. Deleting the errors preserves (1) with the new signs since each changed position occurs as a cross at most $n$ times in either slot. Now take
$$
                   D'(u,y)=D(A_z^{-1}y,A_z u).
$$
This gives (2) with separate unary phases. Hence (3) holds without an exponent bound.

More generally, allow
$$
                      P_z x=A_z x+b_z(x)                         \tag{6}
$$
where at each pivot the shifts lie in a translate of a subgroup of bounded size. The linear part is still one isomorphism per pivot. In the quotient in (2) the constant offsets give separate unary phases, and the varying factors use evaluations of characters on the bounded shift subgroup or its pullback by $A_z$. Recording the shifts and those restrictions gives bounded types. Thus (3) still holds. In bounded exponent, any bounded list of shifts per pivot suffices. The [adaptive version](adaptive-characters.md) allows the test character on one input to depend arbitrarily on the other input.
