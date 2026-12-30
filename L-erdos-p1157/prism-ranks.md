# One common rank in terms of repeated triangle tips

[PROOF, provisional hand proof for independent audit] We remove the two additional rates in [simultaneous ranks §1](simultaneous-ranks.md). The argument uses the matched Gram transfer of the parallel [column overlap §§2–5](ramsey/column-overlap.md). Here the low comparison is known only on a window. The switch uses the **sum of two tests** with exchanged windows, and the Gram argument selects the labels after controlling the projection on the larger window.

## 1. Statement

Use [rectangle centres §1](rectangle-centres.md) throughout. The partial Latin square has size $(1/2+o(1))n^2$, and the number $N$ of four-edge sets on at most seven vertices is $O(n^2)$. Put
$$
 M_*=n^{-3}\sum_\omega m(\omega)^2,\quad
 k_*=\left\lfloor n\left(\frac{1+M_*}{n}\right)^{1/1800}\right\rfloor .
$$
Here $m$ counts triangles at triples $\omega$ with all three pairs missing. These quantities are invariant under permutations of the parts. If the minimum of the six signed centre counts tends to zero, then $k_*=o(n)$ and for every fixed $0<\delta\le1$,
$$
  \boxed{\quad\liminf_n\ \min_{L\in\{f,g,h\}}
       \ \min_{\substack{R\text{ a rectangle on the axes of }L\\
                   \text{both sizes}\ \ge\delta n}} B_{1_R L}(k_*)>0,\qquad
             B_A(k)=\sum_{j\le k}\sigma_j(A/n)^2 .\quad}             \tag{1}
$$
In particular if $M_*=O(n^{1-\gamma})$ for fixed $0<\gamma\le1$, we can use $\lceil n^{1-\gamma/1800}\rceil$. Changing a rank by a bounded factor costs at most that factor in the energy inequality, by monotonicity of the singular values. This only forces a positive fraction of energy at the indicated rank. It gives no unconditional gap below half density.

Pass to a subsequence fixing the vanishing sign $\sigma$ and output $Y$. By [octahedron diamonds (6)](ramsey/octahedron-diamonds.md), $M_*=o(n)$. On the input $g$, [local descent (1)](local-descent.md) suffices since $k_*$ eventually exceeds both $\lceil M_*\rceil$ and every subpolynomial rank. It remains to exclude
$$
      B_{1_R f}(k_*)=o(1),\qquad
      A=(n/(1+M_*))^{1/3600}\to\infty,\qquad w=\sqrt n A             \tag{2}
$$
along a subsequence with a fixed positive lower bound on both side densities. Exchanging inputs then treats $h$. We use the angle and cut conclusions as in rectangle centres §1, with the half cap and equality comparison credited to Wu–Peng there.

## 2. Windows and a local estimate without an annulus error

Use [rectangle centres §§2–3](rectangle-centres.md) at the single rank $k_*=\lfloor n/A^2\rfloor$, as in [simultaneous ranks §2](simultaneous-ranks.md). Write $x,y,z$ for the three distance functions, $\mu$ for their common limiting law, and $d_X,d_Y$ for the two profile distances. On $\{x\le r_*\}\times\{y\le r_*\}$ we can write $f=L+E$ with ordinary operator norm $\|L\|_{\rm op}\le w$ and normalized Frobenius norm $\|E\|_2=o(1)$ by singular truncation. All vector and matrix averages below use full probability normalization unless otherwise specified.

Use continuity radii $0<\lambda<\tau_0/40$, $0<\tau_0<r_*/3$, with
$$
 I=\{x\le\lambda\},\quad C=\{x\le\tau_0\},\quad
 \iota=\lim |I|/n>0,\quad \rho=\lim |C|/n>0.
$$
Choose $\lambda$ sufficiently small for the later bounds in simultaneous ranks §§2,4,5 before any further choice of label set. Fix $0<\kappa<\lambda/10$ at a continuity radius, to be made small after these choices. Put $S_0=\{y\le\kappa\}$, $u_0=\tau_0+3\kappa$. For a random conditional row law $\pi$ supported on $\{x\le u_0\}$, with marginal atoms $O(1/n)$ and maximum conditional atom $o(1/w)$, we claim
$$
    \mathbb E\int_{\{z\le u_0\}}\left(\sum_i\pi(i)g(i,t)\right)^2\,dt=o(1).
                                                                    \tag{3}
$$
In particular the error tends to zero at **fixed** $\lambda,\kappa$.

Take a continuity point $2u_0<d<r_*$. For small fixed $\nu>0$ partition the sampled region into a bounded number of sets of $d_X$-diameter at most $\nu$ up to an arbitrarily small exceptional fraction, by the step approximations in [local centres §3](local-centres.md). Work first with a single cell $P$ of density bounded below. For all but $o(n)$ symbols $t$ choose a reference edge $(i_0,j_0,t)$ with $i_0\in P$ satisfying the distance inequalities of rectangle centres (3) and comparing distances to within $o(1)$ with all but $o(n)$ edges at $t$. This uses the cut of $G$ on $P$ and the matched distance comparison there. Let $U_P$ be the set of such $t$ with $y(j_0)\le d$. It contains $\{z\le u_0\}$ up to $o(n)$ points, since $y(j_0)\le x(i_0)+z(t)+o(1)$. For all but $o(n^2)$ edges $(i,j,t)$ with $i\in P$,
$$
                  |y(j)-y(j_0)|\le d_Y(j,j_0)\le\nu+o(1).
$$

Apply [diffuse rows §1](diffuse-rows.md) to a law confined to $P$, drawing the fresh label $j$ with weight $1_{\{y(j)\le d\}}$ and full denominator. The both-positive term costs $o(1)$ by the quadratic count and the conditional atom bound. The $L$ term costs at most $w\max_i\pi(i)$ in each conditional law and $E$ costs $o(1)$ by the diffuse marginal. In the constant term change the weight to $1_{U_P}(P_j i)$ on defined images. The error is at most
$$
              n^{-1}\#\{j:|y(j)-d|\le2\nu\}+o(1).
$$
Indeed the changing weight requires such a label outside the exceptional edges. This estimate has coefficient one for **every** cell. With $v(t)=\sum_i\pi(i)g(i,t)$ the new constant term is $\mathbb E\int_{U_P}(1+v)v/2$, and its linear term is negligible by cut of $G$ and the diffuse marginal.

Refine the original data by the cell of the sampled row. Jensen bounds the original squared norm by the refined one in expectation. Cells of negligible density or arbitrarily small total probability can be discarded. For a fixed finite partition, conditional cell probabilities below a sufficiently small fixed threshold also cost arbitrarily little in total. On the rest the marginal and atom hypotheses hold with changed fixed constants. Average the preceding bounds using the cell probabilities, then send all discarded masses down and $\nu$ to zero using continuity at $d$. This proves (3). No factor counting the cells multiplies the annulus error.


## 3. Small lists and a separated projection

For a triangle $(a,s,t),(r,b,t),(r,s,c)$ use $p\in A_b$, $z_p=P_b p$ and write
$$
 g_1=g(p,c),\quad g_2=g(a,z_p),\quad W=g_1g_2,\qquad
 Q_J=\frac2{|J|}\sum_{p\in A_b\cap J}W,\quad
 d^J_{bs}=\frac2{|J|}\sum_{p\in A_b\cap J}f(p,s)h(s,z_p).
$$
Use $J_{ij}$ for the quadrants $F(p,s)=i$, $H(s,z_p)=j$ on $A_b$, and $\Gamma=J_{11}\cup J_{00}$. Fix $\eta_n\downarrow0$ slowly so at least one order per pair has $d^J_{bs}\ge-\eta_n$ off $o(n^2)$ exceptions for $J=C,I$, by [strip supply (5)](strip-supply.md). All multiplicities in §§3–7 are
$$
        m_{S_0}=\#\{\text{triangles at the root with } b,s\in S_0\}.
$$
They will **not** be recomputed after selecting a smaller label set. Call lists with $m_{S_0}\le A^4$ small.

On small lists with $r\in C$, $b,s\in S_0$, both $Q_C$ and $Q_I$ are negligible in absolute triangle mean with original denominator. Otherwise retain a positive family with one comparison of fixed sign bounded away from zero. At fixed $b,c$ keep only groups with at least $\alpha n$ occurrences for sufficiently small fixed $\alpha>0$. Sample a uniform remaining occurrence, conditioning on $b,c$. The atom bound for $a$ is $A^4/(\alpha n)=o(1/w)$, and its marginal is diffuse by injectivity at $a,b,s$. Outside negligible exceptions $x(a)\le u_0$ by rectangle centres (4). Discard these exceptions before trimming. For $p\in C\cap A_b$, $z(P_b p)\le u_0$ except for $o(n^2)$ pairs $p,b$ by the distance inequalities. The law of $b$ is diffuse. Apply (3) and Cauchy to the signed average against $g(p,c)$ after pushing $p$ along $P_b$. This contradicts the choice of family.

Thus on the same triangles the two baseline implications of [centre split (3)](centre-split.md) exhaust the positive comparisons on $C\cap A_b$. Explicitly, with errors on $o(n^4)$ tests,
$$
  W=Z_s(p)+U_\tau(p),\qquad
  Z_s=\frac{f(p,s)+h(s,z_p)}2,\qquad
  U_\tau=\sigma g(p,t)\frac{f(p,s)-h(s,z_p)}2 .                    \tag{4}
$$
Indeed $W=1$ is forced on the union of the masks $g(p,t)=\sigma,F(p,s)=1$ and $g(p,t)=-\sigma,H(s,z_p)=1$. This union has half the size of $C\cap A_b$ up to $o(n)$ in triangle mean, by cut of $G$ at fixed $b,s$ as $t$ varies injectively, and the two linear cut tests for $F,H$. The same exhaustion holds on $I$.

Let $\mathcal L$ be the small triangles with $b,s\in S_0$, $r\in I$ and
$$
              d^C_{bs}\ge-\eta_n\quad\text{or}\quad d^I_{bs}\ge-\eta_n .
$$
We will use a rank $k=n^{o(1)}$ singular head $D$ of the **whole** $g$, at entry scale, such that for $e=\iota/20$ and $\beta=e^2/10^4$,
$$
 \sqrt k\,\sigma_{k+1}(g/n)=o(1),\qquad
           \|1_C D(\cdot,t)\|_2\ge\beta
            \quad\text{on }\mathcal L\text{ except }o(n^3).          \tag{5}
$$
Here and below the window norm still has denominator $n$.

To prove (5), the bounded case in [strip supply §3](strip-supply.md) excludes every fixed multiplicity bound on each favourable order, using the agreement mask on the corresponding $J$. In particular $m_{S_0}\to\infty$ in the sense of negligible unconditional exceptions on $\mathcal L$. By the quadrant counts we have $|J_{11}\cap C|\ge en$ off negligible mass on either order, since $I\subset C$.

Apply [local descent §§2–3](local-descent.md) with the following specifications, spelling out the uniformity of the constants.
* Use $A_b\cap C$ as the common set, and (4) for either sign of $U_\tau$. The proof uses its value on the difference of the agreement masks and a diagonal contraction in the projection test, both unchanged.
* At any fixed $\alpha>0$ use **any** rank $k\ge n^\alpha$ of the full $g$. If the window norm in (5) is less than $\beta$ on positive mass, replacing the column by its residual costs at most $\beta$ on the window. The full normalized op norm of the residual is at most $n^{-\alpha/2}$. These are exactly the approximation and covariance hypotheses in local descent (5),(7).
* The family density need not be $e$. If it is bounded below by $a_0>0$, take a label $b$ carrying at least $a_0 n^2$ occurrences and keep roots retaining at least $a_0/2$ of their $m_{S_0}$ occurrences. We may first require diverging multiplicity and (4) with at most $\beta n$ errors. The bounds in local descent (3) use constants depending on $a_0$, with $m_{S_0}$ in place of $m$. All subsequent fixed positive retentions have the same property. The lower bound $e^2/8-7\beta-o(1)$ in the mixed test uses only $|J_{11}\cap C|\ge en$. In particular $\beta$ does not depend on $a_0$ or on $S_0$.

This gives the claimed window bound uniformly in the chosen rank for each fixed exponent, by taking a contrary sequence of ranks. Decrease the exponent slowly, and minimize $k\sigma_{k+1}^2$ over a slowly diverging number of dyadic multiples still of subpolynomial size. The sum over these candidates is bounded by the singular square sum times two. This yields (5), without using monotonicity of a restricted column norm.

## 4. A pooled switch and two projected factors

For now let $S\subseteq S_0$ be **any** label set of fixed positive lower density. Define the boundary allowance
$$
   \partial_\kappa=\limsup_n n^{-1}\sum_{d\in\{\lambda,\tau_0\}}
                         \#\{i:|x(i)-d|\le3\kappa\},
     \qquad\partial_\kappa\longrightarrow0\quad(\kappa\downarrow0).
$$
In the next two sections the constants in front of powers of $\partial_\kappa$ are absolute. Terms $o(1)$ can depend on all fixed choices including the lower density of $S$. Use the integral
$$
 \int Z=\frac{1}{|S|^2 n^2}
       \sum_{\tau:\ b,s\in S}\ \sum_{p\in A_b}
      (1_I(r)1_C(p)+1_C(r)1_I(p))Z(\tau,p).
$$
Write $D_1=D(p,c),D_2=D(a,z_p)$ and put $J=gD$ entrywise, with $J_c$ its column. The use of $J$ as a matrix here is separate from row windows and the quadrant subscripts. We claim
$$
                 \int_{00}(D_1-D_2)^2
                              \le O(\sqrt{\partial_\kappa})+o(1).   \tag{6}
$$

On any quadrant and any sublist of triangles, the integrals of $D_i(g_j-D_j)$ are $o(1)$ for either placement of both factors. At fixed $b,s$ the allowed list has injective $a$ and $c$ coordinates. For each of the two weights separately one has a rectangle in $p$ and list position, with injective maps on both axes for each matrix, up to transpose. The normalized nuclear versus operator cost is at most $\sqrt k\,\sigma_{k+1}(g/n)$. In particular we may move the projected factor from position one to position two in $\int D_1g_2$. Each single $D_i$ has squared integral at most two.

As in [one product §6](ramsey/one-product.md),
$$
       \int_{11}D_i^2=\int_{00}D_i^2+o(1)\qquad(i=1,2)             \tag{7}
$$
even on an arbitrary sublist. Replace the squares by $D_i g_i$. At position one compose the mask $1_{A_b}(p)(f(p,s)+h(s,z_p))/2$ with the indicator of the permitted list of $c$ at $b,s$ and pair against $J$. The mask on $p,s$ has normalized operator norm $o(1)$ uniformly in $b$ by cut and partial injection. The list and $J$ have bounded normalized Frobenius norms. At position two push the mask along $P_b$ and use the indicator of the permitted list of $a$. The extra row windows only restrict these operators. The factor $n/|S|$ from using the smaller denominator is fixed.

Move the projected factor to position two on $10$, then use [opposite centres (5)–(6)](opposite-centres.md). In explicit coordinates, put $u=P_s p$, $v=T_b u$, $z_p=P_b p$. The new triangle is $(v,b,u),(p,s,u),(p,b,z_p)$ and the new test row is $a$. Its first projected factor is exactly $D_2$, and the other sign is $g(v,t)=g(p,c)$ off negligible errors. The two weighted tests interchange up to the change from $r$ to $a$ in the window indicators. By [rectangle centres (15)](rectangle-centres.md) the cost in counts of this change is at most $\partial_\kappa+o(1)$ in our normalization, including both boundaries. This bound can also be taken with a factor two by counting from both sides. By Cauchy with a **single** projected factor,
$$
      \int_{10}D_1g_2-\int_{01} D_1g_2
                                =O(\sqrt{\partial_\kappa})+o(1).
$$
Neither this switch nor the analogous count in §7 restricts to small lists.

Finally $\int f(p,s)D_1 g_2=o(1)$. At each $b$ the matrix on $p,s$ formed by summing $D_1g_2/n$ over the permitted triangles has normalized Frobenius norm at most one for each summand of the weight by Cauchy and list injectivity. Its normalized nuclear norm is at most $\sqrt k$. Indeed expand $D(p,c)=\sum_{j\le k}d_j(p)v_j(c)$ in an orthonormal basis of its row space. Factor the matrix through $j,a$ with counting measure in $j$, uniform in $a$. The two factors $1_{A_b}(p)d_j(p)g(a,z_p)$ and $v_j(c)$ on the permitted list at $s,a$ have Hilbert–Schmidt norms at most $1,\sqrt k$ respectively since $\sum_j d_j(p)^2\le1$ and each $c$ occurs once at most for each $s$. Include the row and label restrictions. Testing against (2) costs $o(1)+O(w\sqrt k/n)=o(1)$ with full normalization, and renormalizing on $S$ preserves convergence.

On $11$ we have $g_1=g_2$ off negligible exceptions by the baselines. Averaging the two placements there, then applying (7) and the rectangular replacements, gives
$$
        \int f(p,s)D_1g_2=\tfrac12\int_{00}(D_1-D_2)^2
                             +O(\sqrt{\partial_\kappa})+o(1).
$$
This proves (6).


## 5. Restricted column overlaps

Put $K^C(c,t)=\langle 1_C J_c,J_t\rangle$, still with denominator $n$. We claim
$$
      \frac{1}{|S|^2 n}\sum_{\tau\in\mathcal L:\ b,s\in S}|K^C(c,t)|
                             \le O(\partial_\kappa^{1/4})+o(1).   \tag{8}
$$
In this section use just the first summand of the weight, restricted to $\mathcal L$, denoting this integral by $\int'$. On $00$ in this list, (4) gives $g_1=-g_2$ off negligible tests. Use the same rectangular replacements after first testing with a single projected factor. This gives $\int'_{00}(D_1+D_2)^2=o(1)$. The integrand in (6) is nonnegative, so by (7)
$$
                 \int'_{\Gamma} D_1^2\le O(\sqrt{\partial_\kappa})+o(1).
$$
Hence on agreement the integral of $|D_1 D(p,t)|$ is $O(\partial_\kappa^{1/4})+o(1)$ by Cauchy, using the full norm bound for each column $t$. On the mixed quadrants, (4) gives
$$
                J_c(p)J_t(p)=\sigma f(p,s)D_1 D(p,t)g_2 .
$$
Errors here have integrated absolute value $o(1)$, since the map to $b,c,t$ is injective and
$$
   n^{-4}\sum_\tau\sum_p D(p,c)^2D(p,t)^2
            \le \mathbb E_p(\mathbb E_c D(p,c)^2)^2\le1.           \tag{9}
$$

The tensor bound of [column overlap (2)–(4)](ramsey/column-overlap.md) applies to $\int'\theta_\tau f(p,s)D_1D(p,t)g_2$ with arbitrary $|\theta_\tau|\le1$. In detail, use the same factorization as in §4 with indices $i,j,a$, left factor $d_i(p)d_j(p)g(a,z_p)$ and right factor $\theta_\tau v_i(c)v_j(t)$ on the list. The left squared Hilbert–Schmidt norm is at most one. The right squared Hilbert–Schmidt norm averaged over $b$ is at most $k^2$ by the injection into $b,c,t$. The normalized squared Frobenius cost of the product averaged over $b$ is at most one by (9) and Cauchy. Row weights restrict to $C$, label weights to $S_0$. Thus the pairing with (2) is $o(1)+O(wk/n)=o(1)$ before the fixed change of normalization. Choosing the signs of the partial overlaps proves (8) with an additional $1_{A_b}$ inside the inner product. To remove it, at fixed $c,t$ the mean absolute error over $b$ in replacing $F(p,b)$ by $1/2$ is at most $\|f/n\|_{\rm op}\|J_c J_t\|_2/2$. This gives $o(1)$ by (9) and the injection before restricting the sum. This proves (8).

## 6. Matching the compact parts on a common label set

We deduce a consequence with the order of the small constants explicit. For every fixed $\varepsilon>0$, if $\kappa$ is sufficiently small depending on $\varepsilon,\iota$ and the two boundary radii, there exists after subselection an $S\subseteq S_0$ of density bounded below such that
$$
                \#\{\tau\in\mathcal L:b,s\in S\}
                                      \le \varepsilon |S|^2 n .   \tag{10}
$$
No lower density of $S$ enters the choice of $\kappa$.

Use [column overlap §§4–5](ramsey/column-overlap.md) on $J$. We recall the ingredients because the restriction in (8) is important. By the separated rank in (5), $D$ inherits skew on the matched squares in mean square. At a single matching test the sum with its transpose, divided by its norm, against the corresponding sign sum and the two residuals. The error is bounded by $2\sqrt{2k}\,\sigma_{k+1}(g/n)$ since the test has rank at most $2k$. Averaging and using the angle bound proves the assertion. Thus $J$ is invariant there in mean absolute error. The norm of each row and each column of $J$ is at most one. The full row Gram matrix of $J$ at $r,r'$ agrees with the full column Gram matrix at $P_b r,P_b r'$ with mean absolute error $o(1)$ over matching triples. Indeed clip $J$ at height $T$, insert the image restriction using cut of $H$, transpose, and remove the domain restriction by cut of $F$. Both restrictions carry a factor two. Unclipping costs $O(1/T)$ in the averaged Gram entries by the row and column norm bounds, as in (7) there.

Take a singular expansion $J=\sum_i\lambda_i u_i v_i^\top$ in probability units, passing to limits of each singular value, then a truncation $J^0$ at $j_n\to\infty$ sufficiently slow that the sum of absolute differences of singular squares from their limits through $j_n$ tends to zero. Write
$$
       \xi_r=(\lambda_i u_i(r))_{i\le j_n},\qquad
       \upsilon_c=(\lambda_i v_i(c))_{i\le j_n}.
$$
Both families have norms at most one and admit bounded-size nets at any fixed radius after omission of any fixed small fraction, by truncating the square-summable limiting sequence. Their inner products recover the full Gram entries to $o(1)$ in mean square. As in (8)–(9) of that note,
$$
 n^{-3}\sum_{b,\ r,r'\in A_b}
 \left|\|\xi_r-\xi_{r'}\|^2-\|\upsilon_{P_b r}-\upsilon_{P_b r'}\|^2\right|
                                                      =o(1).      \tag{11}
$$
For the needed diagonal assertion, group the matching at each $b$ by the two net cells. In groups of size $\ge d n$, compare each edge with all edges of its group to recover the two squared norms up to the net errors and an averaged $o(1)/d$. Smaller groups cost at most $d$ times the fixed cell count. First let $n$ grow, then $d$ decrease, then the net errors decrease. This avoids applying an averaged estimate to its diagonal.

For the restricted test there are two more facts.
1. $K^C(c,t)=\langle 1_C J^0_c,J^0_t\rangle+o_{L^2(c,t)}(1)$, since either residual in the composed Gram operator costs at most its operator norm times the Hilbert–Schmidt norm of the other factor. Restriction is contractive, and $\|J^0_c-J^0_t\|_2=\|\upsilon_c-\upsilon_t\|$.
2. On $\mathcal L$, except $o(n^3)$ occurrences, $\|1_C J^0_t\|_2\ge\beta^2/2$. Indeed its mean with the mask $1_C$ differs from $\langle1_C,J_t\rangle$ by $o(1)$ in column mean square by residual operator norm. This last quantity equals $\|1_C D_t\|_2^2+o(1)$ in column mean absolute error, by testing $D$ on $C$ times arbitrary column signs against $g-D$, with cost $\sqrt k\,\sigma_{k+1}(g/n)$. Now use (5) and the diffuse $t$ marginal.

Let $d_0=\beta^4/200$. We may arrange that for every $b,s\in S$ and all but $\varepsilon n/4$ of their common rows $r$,
$$
                    \|\upsilon_{P_b r}-\upsilon_{P_s r}\|\le 8d_0.
$$
To see this take a net of radius $d_0$ on rows missing $<\varepsilon n/100$ rows, and partition the covered rows into its cells. At each typical $b\in S_0$ ignore cells with fewer than $d n$ matched rows, choosing $d>0$ so their total is below $\varepsilon n/100$. By (11) in every remaining cell choose a matched reference whose image lies within $3d_0$ of all but $o(n)$ images in the cell. The reference can be required to belong on the image side to a fixed finite net of radius $d_0$ missing fewer than $dn/2$ symbols, since $P_b$ is injective. Record for each cell either an omission or the index of the image net cell at this reference. A positive-density subset $S$ has identical records. Triangle inequality gives the asserted bound. This uses all the row cells at once.

Thus on $\mathcal L$ with $b,s\in S$, apart from at most $\varepsilon |S|^2 n/4+o(n^3)$ occurrences, $K^C(c,t)\ge\beta^4/8$ by the two facts above, since $t=P_b r,c=P_s r$. The Gram errors are negligible here because $c,t$ have multiplicity at most $n$. Taking $\partial_\kappa$ sufficiently small in (8) proves (10). The rank and the nets may depend on $S_0$, whereas the coefficient of $\partial_\kappa^{1/4}$ and the overlap threshold do not.


## 7. Getting back to the large lists

Call $m_{S_0}>A^4$ large. On large lists in the original triangle measure, for $J=C,I$,
$$
  Q_J\ge(1+d^J_{bs})/2-o(1),\qquad
  b_{10}^J-b_{01}^J=b_{00}^J+o(n),                               \tag{12}
$$
where $b_{ij}^J$ counts $W=-1$ in $J\cap J_{ij}$. These are the tests in [rectangle centres §6](rectangle-centres.md). Average over the full $S_0$ list at the root before any further selection. Against the common discrepancy set on $J$, the normalized signed mean of $f(\cdot,s)$ costs $O(A/\sqrt{m_{S_0}})$ by (2) plus a discarded error negligible by the diffuse $s$ marginal. The $11$ discrepancy is negligible on all lists. Comparing the resulting $10$ discrepancy with its allowed baseline mask gives the first inequality of (12). Both estimates hold with vanishing mean errors in the full denominators, even upon restriction to the later $S$.

Put $\chi=\iota/32$. The mass of large triangles with $r\in I$ and $d^I_{bs}\ge1-\chi$ is $o(n^3)$. Indeed otherwise (12) gives $Q_I\ge1-\chi$ up to vanishing errors there, and the activation proof in rectangle centres §6 applies directly. At fixed $a,b$ with linearly many retained occurrences the symbol atoms tend uniformly to zero after discarding a negligible mass at $m$ not uniformly sublinear. On $V=\{p\in I\cap A_b:g(a,z_p)=1\}$ that proof gives $(\iota(1-\chi)/4)^2\le\iota\chi/2$, which is false.

Now choose $\varepsilon$ in (10) sufficiently small compared with $\iota\chi$, for instance $\varepsilon=\iota\chi/10^4$. On pairs with $d^I_{bs}\ge1-\chi$ the small triangles at $r\in I$ are included in $\mathcal L$. Since each such typical order has at least $\iota n/8$ triangles on $I$, the fraction of these pairs in $S^2$ is at most $8\varepsilon/\iota+o(1)$. By skew the same bound holds for $d^I_{bs}\le -1+\chi/2$. At least $1/2-o(1)$ of orders in $S^2$ have $d^C_{bs}\ge-\eta_n$. Outside the last negative tail, each typical such order carries at least $\iota\chi n/16-o(n)$ triangles on $I$. Subtract the small ones again by (10). This leaves at least $\iota\chi |S|^2 n/100$ **large** triangles with $r\in I$ and $d^C_{bs}\ge-\eta_n$. They satisfy $Q_C\ge1/2-o(1)$ up to negligible exceptions.

For completeness, on the small lists with $r\in C$, (4) gives $b_{10}^J-b_{01}^J=o(n)$ for both windows in triangle mean by cut of $G$ at fixed $b,s$, and the equality in mean of the two mixed quadrant sizes. Use this and (12) on the pooled integral of §4. The $10$ and $01$ discrepancy integrals agree to $O(\partial_\kappa)+o(1)$ by the same switch, this time with bounded entries. Consequently
$$
                      \int_{00}1_{\rm large}1_{\{W=-1\}}
                               \le O(\partial_\kappa)+o(1) .
$$
Choose $\kappa$ initially small enough for (10) and this estimate, using the lower count just obtained, whose coefficient is independent of $\kappa$. For any prescribed small fixed tolerance we can retain a positive family satisfying [rectangle centres (13)](rectangle-centres.md), including simultaneous agreement of $f(p,s),-h(s,z_p),-\sigma g(p,t)$ on $W=-1$ up to that tolerance relative to $|C\cap A_b|$. The $00$ discrepancies have just been bounded, and the other quadrants use only the baselines. All endpoint restrictions follow from the metric inequalities. This step selects no new multiplicity threshold.

## 8. The exponent

The mass of triangles with full multiplicity $>n/A^{3550}$ is at most
$$
                n^3 A^{3550} M_*/n\le n^3 A^{-50}=o(n^3).
$$
Discard them and bin $Q_C$ as in [simultaneous ranks (5)](simultaneous-ranks.md). We have its full input, with $3550$ in place of $10050$. For clarity we check the numerical and scale changes in applying §§2,4,5 of that proof.

* The estimates for (4) there use $A^2\le w$, $w=o(n)$, the atom bounds and (2) here. In particular at maximum atom $o(A^{-2})$ the loss $O(A^2 u)$ vanishes. No comparison involving a fourth moment occurs. Take $L_0=15/32+1/1000$ there.
* At any upper bound $M\le n/A^{3550}$ on the selected family's own multiplicities, a positive-probability anchor event with $O(A^2 n/M)$ partners gives conditional mutual information at most $2\log_2 A+O(1)$. Take $T=\lceil3500\log_2 A\rceil$. After the two transcript deletions the posterior atoms are $O(A^2 2^T M/n)=O(A^{-48})$. Thus the conditional information estimate gives a comparison at most
$$
                   L_0+\sqrt{4\ln 2/3500}+o(1)<0.499 ,
$$
contradicting the retained lower bound. This works also at arbitrarily slowly diverging $A$.
* As there, first exclude own multiplicity $O(w)$ and then truncate the row comparison at $\lfloor M/(J_0 A^2)\rfloor$ for every fixed $J_0$ on the lower half at the triangle median $M$. The partner costs are $O(w)$ and $O_{J_0}(A^2n/M)$ respectively. Since $w/A^2\to\infty$ we obtain a common separated rank $l\to\infty$, $l=o(M/A^2)$. The upper half errors $O(w/M)$, $O(A^2/M)$ and $O_\rho(A\sqrt{l/M})$ vanish. The proof of simultaneous ranks §5 now yields
$$
        \frac{(q-0.001)^2}{L_0}\le B
                        \le\frac32-\frac1{2(q+0.001)},\qquad q\ge1/2 .
$$
The two bounds are incompatible. As in [rectangle centres §10](rectangle-centres.md), take the large-order limit at each fixed tolerance before decreasing it. All window errors in the last comparison are controlled before choosing $\kappa$ or $S$.

This contradiction proves (1). In particular the small-list step no longer requires a diagonal rate for bounded multiplicity or a bound on $A^4 D_4(g)$. The qualitative inputs in the projection argument still influence the lower energy constant and the onset of the estimate.


[DATA] [check_codex_prism_ranks.py](code/check_codex_prism_ranks.py) checked 35,739 pooled switches, including unmatched records and 85 boundary changes, 4,292 reference weights with 106 changes, and 54,400 restricted inner products in 160 Gram truncations. The checks include all 11,813 labelled partial squares through order three and 100 larger cyclic restrictions. The two numerical margins in §8 were checked with rational upper bounds. These finite identities do not certify the selection or limiting arguments.


[Continuation, independently checked here] The parallel [window ranks](ramsey/window-ranks.md) improves the exponent in (1) to $1/59$ with the two-phase argument. I checked the changes in the window, atom, likelihood and energy estimates. In particular $wA^4/n\to0$, $wA^2/n\to0$, and the rates for the two posterior atoms are different. Using the telescoped chord sum $\sum_{j=0}^{31}s_j((1-t_j)^2-(1-t_{j+1})^2)$ gives a squared-mean bound before window error of $0.448517137996\ldots$. The information factor is $1.000832325876\ldots$, and the terminal lower minus upper energy bound at $q=1/2$ is $0.057334023765\ldots$. These three margins were independently checked with exact rational arithmetic. The elementary $1/1800$ version above avoids the two-phase step.

