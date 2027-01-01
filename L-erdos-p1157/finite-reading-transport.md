# Finite group readings and a noncommutative splitting test

[PROOF, provisional hand proof] We use [compact diagonal §§6–7](compact-diagonal.md) and [finite reading classes](finite-reading-classes.md). The sign is that of an actual partial Latin table. The matching condition is extra structure and has only one orientation.

## 1. Statement

Assume [phase transport (1)](phase-transport.md). Use any finite group structures on $X,Y$. Suppose that apart from $o(n^2)$ occupied entries, each matching is given by
$$
             P_z x=b_z(x) A_z(x) d_z(x)                          \tag{1}
$$
where $A_z:X\to Y$ is an isomorphism or anti-isomorphism, and the two offset lists at each pivot have uniformly bounded cardinality. The lists may have arbitrary entries, and all choices may depend on the order. The conclusion holds also when for each $\eta>0$ the cardinality bound may depend on $\eta$ and at most $\eta n$ whole pivots are exceptional, in addition to $o(n^2)$ entry errors for that tolerance.

For every fixed finite group $B$, arbitrary homomorphisms $\psi_x:Y\to B$ and complex unit-bounded tests,
$$
     \sup_{\psi,A,v}
          |\mathbb E_{x,y} f(x,y) A(x,\psi_x(y))v(y)|=o(1).      \tag{2}
$$
The exchanged direction also holds. If the exponent of $Y$ is bounded, this implies
$$
   \sup_{|U|,|V|,|W|\le1}
      |\mathbb E_{x,p,r} f(x,pr)U(x,p)V(x,r)W(p,r)|=o(1),       \tag{3}
$$
where $p,r$ are independent uniform on $Y$. The abelian version of (3) in [adaptive characters §6](adaptive-characters.md) permits unbounded exponents for shifts in a bounded subgroup translate. The present (2) has no exponent assumption.

## 2. Minimal readings on the two axes

First handle a uniform cardinality bound outside no exceptional pivots. Delete the exceptional entries, as in adaptive characters §1. Suppose (2) or its exchanged form fails, and take an ultralimit with a positive lower bound. On expanding in the finite set of names, a coefficient of [finite reading classes (2)](finite-reading-classes.md) is nonzero for some reading, at some local size. Minimize that size over **all fixed finite targets in either orientation**. Denote the minimum by $m$. Use the two countable lists there, denoted by $R,C$ according as the indexing input is $x$ or $y$.

Fix a common continuity threshold $\tau>0$ for the weights of these lists, with some weight above it on positive mass. Denote the retained supports by $S_i^\tau$. Define
$$
        h_R=\sum_{i\in R}1_{S_i^\tau}p_i,\qquad
        h_C=\sum_{j\in C}1_{S_j^\tau}p_j.
$$
The sums are bounded by $1/(m\tau)$, with summable support measures in each list. Since the conditional sum of coefficients is the projection of $f$ onto $\mathcal K$, hence zero, each supported term has mean zero. Thus
$$
       \langle F,h_R+h_C\rangle
         =\frac m2\sum_{i\in R\sqcup C}\mathbb E 1_{S_i^\tau}w_i>0. \tag{4}
$$
The term $p_i$ in this equation is the actual expression (2) of finite reading classes with bounded compact coefficient representatives. For finite sums use exactly those representatives on the diagonal, with their actual reading names.

## 3. Transport of a reading

Choose a pivot sequence inside any prescribed sets of positive lower density, with the following simultaneous properties.

* The flip error vanishes. The typical-pivot diagonal tests of compact diagonal §§6–7 hold for every pair of listed compact coefficient vectors padded to common length, and all finite type budgets.
* For every row list term, the mean in $x$ of the absolute error replacing $H(y,z)$ by $1/2$ in the $y$ average of $\sum_t|c_{i,t}(x,y)|^2$ tends to zero. Use the corresponding requirement for column terms. These follow from the cuts as in [adaptive characters (8)](adaptive-characters.md).
* On the matched diagonal, $h_R,h_C$ can be approximated in mean by the finite sums of their chosen representatives along a subsequence of cutoffs tending to infinity. This is the summable-exceptions choice in adaptive characters §5, using disjointness of matching graphs.

The second property passes to every reading on its local size $m$ subset, since there the squared vector norm is either zero in mean or agrees on countably many unary pieces with that of a listed term. Approximate by finitely many of the pieces. This covers readings chosen using the pivot sequence.

For a row reading $\psi_x$ with target $B$ set, at $y=P_z x$,
$$
             \xi_y(u)=\psi_x(A_z(u))^{\epsilon_z},
$$
where $\epsilon_z=1$ for an isomorphism and $-1$ for an anti-isomorphism. These are column homomorphisms, with arbitrary extensions off $Y_z$. At the cross $v=P_z u$ the reading $\psi_x(v)$ is obtained from $\xi_y(u)$ by the permutation
$$
                   t\longmapsto
          \psi_x(b_z(u))\,t^{\epsilon_z}\,\psi_x(d_z(u)).         \tag{5}
$$
This depends on bounded types of $x,u$ separately. For $x$ store the images of both complete offset lists. For $u$ store the offset indices. The transported map on readings is invertible on active indices. The local size and the equivalence sets there are preserved in both directions. For an anti-isomorphism, inversion converts it to an isomorphism of the inputs, so this follows from finite reading classes §1.

Let $c,c'$ be the two coefficient vectors. With the convention that a permutation matrix sends the coordinate vector at $t$ to the one at its image, we have
$$
                    c(x,v)=-M_z(x,u)c'(u,y)+o_{L^1}(1)           \tag{6}
$$
in the active square, where $M_z$ is (5). Indeed (6) holds before compact projection for $f$ times the vector of reading indicators by the flip and (5). Both projection errors vanish in cut after these partial permutations and finitely many type restrictions. The two remaining expressions are compact, so the resulting cut-small difference vanishes in mean square. This proof applies even when either reading was chosen using the pivot. Taking squared norms and summing in active $u$ shows equality of the local weights at $x,y$ on the size $m$ subset by the second property above.

## 4. The diagonal

For almost every active $x$ the retained row terms and the retained column terms are paired bijectively at $x,y$. Indeed transport the reading, use the matching of local sizes and weights, and select the equivalent term on the other list. Uniqueness is by disjointness within equivalence sets. The reverse correspondence gives surjectivity.

Fix a paired $i,j$ and split their first indices by the countably many pieces of the equivalence between the transported $i$ and the listed $j$ in finite reading classes §2. On each piece the transported coefficient vector can be replaced in (6) by a permutation of the listed vector, padding with zeros. The permutation uses one finite type at $y=P_z x$ and one fixed finite reading of $u$. Combined with (5), this again depends on bounded types of $x,u$. Here the finite type budget on a piece can depend on the selected pivot sequence, which is why the typical-pivot conclusion is imposed at every fixed budget. These comparisons are restricted at $x$ only and available in mean over the entire active $u$ domain.

Apply compact diagonal §§6–7 to the two **listed** vectors. The combined permutation identifies the actual reading names even at $u=x$, by the exact coset rule and (5). Selecting this coordinate and multiplying by $m$ gives $p_i(x,y)=-p_j(x,y)$ in diagonal mean on the piece. Countable unions are legitimate for bounded terms. The tails of the pointwise sums of the listed expressions are small even at a chosen pivot, by summability of unary support measures. Now the third typicality property yields vanishing matched diagonal mean of $|h_R+h_C|$. A contrary positive pivot average would allow selection inside a positive-density set with this mean bounded below. Thus $\mathbb E F|h_R+h_C|\to0$, contradicting (4).

For the version with exceptional pivots fix $\eta>0$ and delete only the $o(n^2)$ erroneous entries on the covered pivots. All limiting lists, energies and representatives can be kept from the original table since changing $o(n^2)$ entries changes $f$ by $o(1)$ in $L^2$. The good diagonal argument applies on the covered pivots, by selecting inside them if their contribution is positive. Removed entries cost $o(1)$ for bounded representatives. The exceptional pivot mass contributes at most $2\eta/(m\tau)$, whereas (4) is independent of $\eta$. This also contradicts (4).

## 5. Convolution on a group of bounded exponent

Let $g:Y\to\mathbb C$ be bounded by one and $T_g h(p)=\mathbb E_r g(pr)h(r)$ with normalized $L^2$ norms. If $\|T_g\|_{\rm op}\ge\epsilon$, there is a normal subgroup $N\triangleleft Y$ of index bounded in terms of $\epsilon$ and the exponent bound, such that
$$
                        \|\mathbb E(g\mid Y/N)\|_2\ge\epsilon .   \tag{7}
$$
Indeed $T_g$ intertwines the input $h(r)\mapsto h(a^{-1}r)$ with the output $k(p)\mapsto k(pa)$. The right singular subspace for singular values at least $\epsilon$ is invariant and has dimension at most $\epsilon^{-2}$ by the squared Hilbert–Schmidt norm. The action on it has bounded image. Distinct unitary matrices of this finite group are separated in operator norm by a positive constant depending on the exponent, since their relative matrix has some nonidentity root of unity as eigenvalue. Use compactness in bounded dimension. Take $N$ to be the kernel. A maximizing input is constant on its cosets, so replacing $g$ by its coset average leaves the output on that input unchanged. The Hilbert–Schmidt bound gives (7).

For $g_x(y)=f(x,y)v(y)$ with $|v|\le1$, equation (2) implies $\mathbb E_x\|T_{g_x}\|_{\rm op}=o(1)$ uniformly in $v$. Otherwise use (7) on a positive fraction of rows, choosing a common abstract quotient group on a positive fraction since there are only finitely many group laws of bounded order. The mean absolute coset average is at least $\epsilon^2$ there. Choose the row-dependent test $A$ to align the coset averages, zero elsewhere, contradicting (2). Finally remove $W$ in (3) by Cauchy. At fixed $x,x'$ the resulting separated tests in $p,r$ cost at most $\|T_{g_x}\|_{\rm op}$ with $v=f(x',\cdot)$. This proves (3).

The conclusions are conditional tests on the projections of a hypothetical half-dense sparse table. They supply no lower bound for witnesses below half in an unrestricted host.
