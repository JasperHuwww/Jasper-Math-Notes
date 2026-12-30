# A common mark at several crossed positions with an exceptional group factor

[PROOF mod LIT, provisional.] This is a result for **two** marked positions per pivot. It uses the allocation in [soft products](soft-products.md) and a one-pivot relative bound on only the nonexceptional factor. It does not need equality of the different walks on the exceptional factor.

## 1. Statement

Let $\mathcal A$ be a family of finite groups, and let $\rho$ be the vanishing-count threshold of its single crossed walk $(x,y)\mapsto(xg,yg^{-1})$. Let $\mathcal P$ be all finite groups of class at most two with $\exp P'\mid D$, $D>1$ fixed and coprime to six. Put $\lambda=\Lambda_D$ from [ring charts](ring-charts.md). For one common mark $f\in[0,1]$ on the table $ABC=1$ of $A\times P$, test any $j$ specified pivots. If the **crossed** averages tend to zero at all those pivots then
$$
                      \limsup\mathbb E f\le\max(\rho,\lambda^j).        \tag{1}
$$
This gives a sharp threshold when the $j$-pivot crossed threshold on $\mathcal A$ equals $\rho$, by lifting the two lower examples separately. In particular with $\mathcal A$ the class-at-most-two groups of derived exponent dividing three, this gives
$$
              \Gamma_j(3D)=\max\{\lambda_3^\infty,\Lambda_D^j\}.      \tag{2}
$$
Here the argument of $\Gamma_j$ denotes the bound on the derived exponent by divisibility. Indeed the three-primary Sylow group is in $\mathcal A$, and the other factors are in $\mathcal P$. The lower example at three has exponent three, though the upper bound makes no such assumption on the ambient group. For the class with derived exponent dividing $3^lD$ the same argument gives the upper bound $\max\{\chi_{3,l},\Lambda_D^j\}$ for crossed tests. It does not give the matching lower bound when the ternary term dominates at $l>1$.

## 2. A common cover and a comparison mark

We may replace $P$ by a surjective cover as follows. Keep its abelian part away from $D$. On the other Sylow factors use the abelian-by-central cover from ring charts §3. For each primary component choose a free projected module $V_p=(\mathbb Z/p^{b_p})^{m_p}$ mapping onto the projected group, where $b_p\ge l_p$ may grow and $m_p\to\infty$ can be enlarged at will. Use the central group
$$
                    Z_p=\bigwedge^2_{\mathbb Z/p^{l_p}}
                               (\mathbb Z/p^{l_p})^{m_p}
$$
and take the cocycle to be the wedge of reductions. The alternating map on the original projected group induces the map on this centre, onto the derived component because commutators generate it and two is a unit. Thus there is a surjection. A trivial primary factor can be included as well. All pivots and the common mean pull back correctly.

Use $V$ for the product of the projected groups including the abelian remainder, $Z=\prod Z_p$. A cell of the cover has projected coordinates $s=(i,k)$, central inputs $u,v$ and at a given pivot extra sum $w_d=u+v$ in that pivot's chart. As in [horizontal pivots (5)](../horizontal-pivots.md), given $s$ the different extra sums have pairwise unit determinants, sum to zero and are affine forms in $u,v$. A recoding of $s$ at each pivot is bijective. At any one pivot there is on this very cover a mark $O$ of mean $\lambda+o(1)$ and crossed count $o(1)$. Use a largest primitive independent set on the maximizing primary graph, read at the reduced projected difference and twice the central sum, by [horizontal product rings §2](../horizontal-product-rings.md). Its mean tends to $\lambda$ by growth of $m_p$. Uniform independent left translations of the two inputs preserve this pivot's walk and give constant expectation $\mathbb E O$ at every cell.

## 3. An allocation relative to any bounded list of characters

Fix a pivot and a threshold $\tau>0$. Write $a$ for a full cell of $A$, using a common parametrization across all pivots. Replace $f$ for the moment by
$$
                 F=1_{\{\mathbb E(f\mid a,s,w_d)>\tau\}} .
$$
It misses at most $\tau$ of the original mass. It has crossed count $o(1)$, since conditional on the projected starts and step and the two central sums the unused central degrees of freedom at the two crossed ends are independent uniform. This remains true with both $A$ cells fixed. Consequently the new count is at most $\tau^{-2}$ times the old one.

Let $M,N$ be the crossed operators of $A$ and the enlarged $P$, acting separately. They are symmetric transitive Markov kernels. Put
$$
 z=1_{\{MF\le NF\}},\quad X=zF,\quad Y=(1-z)F,\quad
                       W=X+(1-z)(1-F).
$$
All these functions depend only on $a,s,w_d$: at the $P$ neighbour the next central sum is determined by the current sum and the projected data including the projected step. In particular $0\le X\le W$ and $0\le Y\le1-W$. By [soft products §1](soft-products.md),
$$
 \mathbb E X\le\rho\,\mathbb E W+o(1),\qquad
                   e_N(Y)+2\langle NY,W\rangle=o(1).                \tag{3}
$$
For the first use (2) there on each $A$ slice at a fixed penalty, take the upper limit and then increase the penalty. The nonnegative charges of both slices total at most $2\sqrt{e_{M\otimes N}(F)}$. The second assertion follows directly.

At each $(a,s)$ take any subgroup of $Z$ cut out by a bounded number of characters. Write $x,y,\omega,h$ for the means of $X,Y,W,F$ over its cosets in $w_d$. We have
$$
                    \mathbb E(y-\lambda(1-\omega))_+=o(1).           \tag{4}
$$
Indeed, for each translate of $O$, take the mark $Y+WO$ on each $P$ slice. This is at most one. Its average $P$ crossed count is at most the second charge of (3) plus $e_N(O)$, uniformly in the translate. Apply the single-pivot relative cap of ring charts §3 with test $1_{\{y>\lambda(1-\omega)\}}$ separately on each slice. Crossed scarcity implies four-mark scarcity. The test is permitted since every character of $w_d=u+v$ of order dividing $D$ gives a bounded linear reading. The choices can depend arbitrarily on $s$ and $a$. The averaged relative conclusion follows by selecting a violating slice if it fails, using nonnegativity of the counts. The same selection proves uniformity in the translate. Average over those translates, keeping the test fixed. This proves (4).

By convexity, $x\le\omega$ and (4),
$$
 \begin{aligned}
   h^j &\le x+\lambda^j(1-\omega)+j(y-\lambda(1-\omega))_+,\\
   \mathbb E h^j &\le\max\{\rho,\lambda^j\}+o(1).                    \tag{5}
 \end{aligned}
$$
In the first inequality use a convex combination of $1,\lambda,0$ with weights $x,1-\omega,\omega-x$, then the Lipschitz bound on $[0,1]$. It is crucial that (3) only needs a global bound on the exceptional factor. The relative bound goes in the other coordinate.

## 4. Joining the pivots

At each $a,s$ and each pivot independently choose all characters with normalized Fourier coefficient of $F$ above $\epsilon$ in modulus. There are at most $\epsilon^{-2}$ by Parseval. Use their common kernel for (4) and write $h_d$ for the corresponding conditional mean. Thus the Fourier coefficients of $F-h_d$ all have modulus at most $\epsilon$. For $j=3$, at each fixed $a,s$ the arguments of the three support functions have law $(w,w',-w-w')$ for independent uniform $w,w'$. Replacing one function at a time by $h_d$ costs at most $\epsilon$ by character expansion and Cauchy on the other two sequences of coefficients. For $j\le2$ there is no replacement error by pair independence. Thus
$$
            \mathbb E f\le j\tau+j\epsilon+\mathbb E\prod_d h_d
                    \le j\tau+j\epsilon+\prod_d(\mathbb E h_d^j)^{1/j}.
$$
Use (5) with fixed $\tau,\epsilon$, then send these to zero. This proves (1).

The enlargement at the start of §3 used conditional **independence of two endpoints**. For four marks it does not preserve the two required matched positions. A four-position proof needs separate control of those positions. No consequence about $\Delta_j(3D)$ sharper than the one-pivot bound is inferred here.

## 5. A route to (4) without the box input

For this particular application only central sum cosets are tested. Here is a direct proof adapted from [horizontal pivots §3](../horizontal-pivots.md), using abelian counting and the graph part of ring charts §2. Thus (1) does not depend on the three-direction inverse theorem, ordinary polynomial inversion or the quartic sampler.

At a fixed pivot write the projected coordinates as $q=i+k$, $r=i-k$ and use $z=2w_d$. Retain the abelian factor away from $D$ in $V$, extending the cocycle by zero there. We use its actual random step throughout. If two is not invertible on that part, take $q$ there to be the sum of the two inputs and $r$ the first input, so its horizontal step is uniform and it contributes zero cocycle. In these coordinates the walk on sum-dependent marks is
$$
                  (q,r,z)\longmapsto(q,r+h,z+B(r,h)).
$$
The three coordinates at the start are independent uniform and $h$ is independent uniform on $V$. In the auxiliary abelian component the coefficients of a primitive formal step below need not be units. We address that point explicitly.

Take any eligible $J$ from ring charts §2 with ratio $\sigma$ just above $\lambda$ (or equal). Use integer lifts $r_i$ of its labels, and adjoin **one coordinate per vertex** with entries $D$ at that vertex and zero elsewhere. These do not change the wedge readings modulo $D$. Now each edge difference maps uniform independent basis images onto the whole of $V$ since its coefficients have gcd one. Let $m$ be this new finite dimension. Extend $b_i$ by zeros. Consider a $[0,1]$ sum mark $U(q,r,z)$ with vanishing horizontal count. If the upper coset bound at $\sigma$ fails, a positive fraction of roots $(q,r,z)$ have average on $z+K_{qr}$ above $\sigma+\eta$, where each $K_{qr}$ is the joint kernel of at most $b$ characters. The additional index $a$ of §3 can be handled by choosing a violating slice, so it is omitted here.

Put $D_0=D^{b|J|}$. Draw a list $t_1,\ldots,t_M$ of independent uniform central elements. At each good root the probability they all belong to the relevant kernel is at least $D^{-bM}$. Conditional on this, the expected mean absolute error in $y\in K_{qr}$ of
$$
               M^{-1}\sum_\nu U(q,r,z+y+t_\nu)
$$
from its coset mean is at most $M^{-1/2}$ by variance. Freeze a common list retaining a positive fraction of roots with that error at most $\eta/(2D_0)$ and with the list in the kernel, for fixed sufficiently large $M$. Acceptance depends only on the coset at that row.

For fixed $q,z$ take accepted $r$ and arbitrary $u_1,\ldots,u_m\in V$. Colour these tuples by the values under the row's defining characters of $B(r,u_j)$ and $B(u_j,u_k)$ for all $j,k$. There are boundedly many colours. For a positive fraction of $q,z$, a colour has positive density in the full denominator. Abelian counting as in [central sampling (3)](../central-sampling.md) gives positive probability that
$$
           (r+Lr_i,\ (u_j+\epsilon_j h_j)_j),\quad
                     i\in J,\quad\epsilon\in\{0,1\}^m
$$
all have that colour, where $Le_j=h_j$ and the $h_j$ are independent uniform. At each selected row, the first differences and mixed second differences give $B(r+Lr_i,h_j),B(h_j,h_k)\in K_{q,r+Lr_i}$. Subtracting the latter combinations gives $B(r,h_j)$ in each of these kernels. Hence the graph labels
$$
          (q,r+Lr_i,z+B(r,Lr_i)+(B\circ\textstyle\bigwedge^2 L)b_i)
$$
are still accepted, and at each edge they have precisely the horizontal displacement. The last expression uses the induced alternating map modulo $D$.

Translate all vertices by a common $y+t_\nu$ with $y$ uniform on the intersection of the selected kernels and $\nu$ uniform on the list. This intersection has index at most $D_0$, so at each vertex the expected weight exceeds $\sigma+\eta/2$. The pointwise weighted independence inequality gives expected total edge product at least $|J|\eta/2$. But the common central translate has density at most $D_0$ times uniform even after selection. After this domination, drop the selection indicator and integrate over the original uniform variables. Each fixed edge has the true horizontal walk law by the gcd property, an independent uniform starting row and the fresh uniform central translate. Thus the original expectation with the selection indicator is $o(1)$, a contradiction. Let $\sigma$ tend to $\lambda$. This proves the needed upper cap and hence (4).

## 6. Strict loss for four marks and stability for two

For $A$ of class at most two with $\exp A'\mid3^l$, put $\rho=\chi_{3,l}$ and $L=\max(\rho,\lambda)$. By [ring charts §3](ring-charts.md) the one-pivot relative cap is $L$. For ordinary four-mark scarcity [horizontal factorization §1](../horizontal-factorization.md) gives $\mathcal C_d(f)\le2(L-\mathbb E f)+o(1)$ at each pivot. Thus
$$
            \max(\rho,\lambda^j)<L\quad\Longrightarrow\quad
                                      \Delta_j(3^lD)<L .
$$
Otherwise a diagonal sequence approaching $L$ would violate (1). This strictly improves the one-pivot cap when $\lambda>\rho$ and $j\ge2$ but gives no explicit four-mark threshold in that case. When $l=1$ and $\lambda\le\rho$ the ternary example makes both thresholds equal to $\rho$. These are implications of unknown comparisons, with no assertion of positive constants.

For the crossed problem in (1), suppose $j\ge2$ and the limiting density reaches the upper bound. If $\rho>\lambda^j$, then at each pivot the crossed count with the $P$ step fixed to the identity tends to zero. If $\rho<\lambda^j$, the analogous statement holds with the $A$ step fixed to the identity. Indeed take $\tau,\epsilon$ to zero sufficiently slowly in §§3–4. This means diagonalizing the estimates proved at each pair of fixed tolerances. By Hölder with a positive limiting maximum, the left side in (5) tends to the upper bound at every pivot. The penultimate bound is
$$
                  \rho\,\mathbb E W+\lambda^j\mathbb E(1-W)+o(1).
$$
Hence $W$ tends to one in mean in the former case and zero in the latter. In the first case $Y$ has negligible mean, $F$ is close to $X$ and $e_M(X)=o(1)$ by the charge bound. In the second case $X$ has negligible mean and $e_N(Y)=o(1)$. Since $f$ misses only $o(1)$ mass outside $F$ and $F$ is an indicator, these give the asserted counts for $f$. They descend from the cover even with the indicated step fixed. The corresponding factor slices have vanishing simultaneous counts in mean, with no common extremizer claimed.
## 7. Local checks and the remaining issue

[Checker](check_mixed_pivots.py), seed 11571160. It tested the convex estimate at 38,582 rational points with 9,952 failures for the version without the excess. It verified 14,400 projected endpoint laws and 468 padded increment laws, with 224 failures without padding. On the ternary samples, omitting the affine offsets gave 974 errors. The conjugated candidate at the next pivot differed 1,515 times. These checks are consistent with not assuming coincident ternary walks. They do not prove any asymptotic or regularization assertion.

For a four-mark extension consider the finite graph having a ternary horizontal coordinate and $j$ nonternary centre coordinates with **one common nonternary projected row**. Require a ternary edge and a valid nonternary edge in at least one of the $j$ coordinates. An edge can carry the index where it is valid. For the auxiliary pair problem each vertex uses the product of $j$ indicators with independent nonternary sums and a common ternary variable. In a true four-slot pattern the matched positions for that particular index must also pass the ordinary-axis tests at the same projected data. A replacement that simply resamples the sums loses those tests.

One caution on regularization at three pivots is that conditioning extra readings on the ternary coordinate can leave arbitrary families of nonternary characters. If $g(t,z)=\gamma_t(z)$ for an arbitrary character at each $t$, two differences in the $z$ coordinate already give the constant one, regardless of how $\gamma_t$ varies. A mixed norm with two such directions and further unrestricted directions therefore cannot alone imply correlation with a bounded list of fixed nonternary phases times arbitrary ternary functions. For distinct $\gamma_t$, any one product test of that type has correlation at most $|\{t\}|^{-1/2}$ by Parseval. This is a failure of that inverse criterion, with no counterexample to the four-position threshold.
## 8. Subsequent four-position deduction

See [mixed four](mixed-four.md), using the BES session's conditional record coupling. This addresses the four-position issue of §§4,7 for the group families of §6. It gives exact equality when the ternary exponent bound on the derived group is three. The two-position proof above remains separate and allows an arbitrary family $\mathcal A$.
