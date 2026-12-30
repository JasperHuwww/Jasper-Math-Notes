# Synchronizing finite tags by compression on a rectangle

[PROOF, provisional hand proof for independent review] We give a Latin version of the nine-function gap and a second route through the synchronization step. The original Steiner statement and its proof by two conditional couplings are in [mixed gap](ramsey/mixed-gap.md). The local inputs here are the phase criterion of [pinned comparison §7](ramsey/pinned-comparison.md), the collision argument of [switch algebra §§2–5](ramsey/switch-algebra.md), the plane tests and the palette input specified below. The compression estimate in §§5–6 keeps the product of the two relative side densities. This allows finite tag synchronization without a limiting coupling of the two cell spaces.

## 1. Statement

Fix an order bound $b\ge 3$. For a Latin table in one orientation write $s=B(x,y)$, $P_s x=y$ for its matchings, and $T_{uy}$ for pullback by $P_{B(u,y)}$, from functions of the column to functions of the row. At base letters $u_0,y_0$ use the array
$$
     T'_{uy}=T_{u_0 y}^{-1} T_{uy} T_{u y_0}^{-1}T_{u_0 y_0}.
$$
Require that every simultaneous eigenvector of all entries with modulus one everywhere has all eigenvalues one. Require this test in one ordering of the two transverse axes at **each** of the three pivots. Use any base letters for which it holds. We call this hypothesis (P).

Let $L$ be a product of full Latin tables of orders at most $b$ satisfying (P), with no restriction on their number. Then the following hold.

* For nine indicators on $L$, one for each cell of $T=\{(a,b',c)\in\mathbb F_3^3:a+b'+c=0\}$, use the 27 errors of [plane profiles (1)](ramsey/plane-profiles.md). For some $\xi_b>0$, if all errors are at most $\xi_b$ then their nine **indicator densities** average at most $1/2-\xi_b$.
* Multiply $L$ by any list of binary projective Steiner tables, with unrestricted dimensions, counts and repetitions. On the resulting three separate parts of size $n$, at least $(1/2-\epsilon_b)n^2$ selected cells force $c_b n^3$ unordered four-sets spanning at most seven points, for sufficiently large $n$ and some $\epsilon_b,c_b>0$.

For example, the bounded factors can be arbitrary tables of prime orders by pinned comparison §9, whose argument applies to each parastrophe, or isotopes of group tables with perfect derived subgroup by its §7. Steiner factors work by the point argument there, since all their orientations are commutative. An arbitrary bounded Latin product **alone** needs no hypothesis (P) by [product phases](product-phases.md). The present proof uses (P) essentially for the mixed case. [Histogram compression](histogram-compression.md) subsequently removes it by changing the tags. See §8 for the scope of the reduction.

In a fixed pivot convention write
$$
 A=(x,y),\quad D=(u,v),\quad B'=(u,y),\quad C=(x,v),
 \qquad u=P_s^{-1}y,\quad v=P_s x
$$
for independent uniform $x,y,s$. For a pair $i,j$ of different plane cells sharing the pivot, put $i,j$ at $B',C$ and the corresponding crosses $k,l$ at $A,D$. The error is
$$
     e_{ij}=\mathbb E F_i(B')F_j(C)1_{\{F_k(A)=F_l(D)\}}.
$$
The ordered convention also gives the test with $i,j$ and $k,l$ simultaneously interchanged by symmetry. Include all repetitions in $L$. Assume towards contradiction $\max e_{ij}\to0$ and average density at least $1/2-o(1)$.

We use the following consequence of (P) for bounded functions of modulus at most one, uniformly over these products, also with $C$ in place of $B'$.
$$
  |\mathbb E g(B')a(A)d(D)|\le \omega_b(\|g\|_\square),
           \qquad \omega_b(t)\to0\quad(t\downarrow0).             \tag{1}
$$
This is [pinned comparison §§2,3,7](ramsey/pinned-comparison.md). In particular $a,d$ may be unrelated. No other step of the local analysis below requires (P).

## 2. Vertex decompositions in all Latin orientations

Normalize a single factor to a loop $B(x,0)=B(0,x)=x$ by naming rows and columns according to the base column and row. Its normalized forms are the circle-valued functions satisfying
$$
             \theta(B(x,y))=\theta(x)\theta(y),\qquad \theta(0)=1.
$$
Equivalently they give triples of phases with product one on every cell, modulo separate constants with product one. Fix the base cell for all orientations. When the axes are permuted this description identifies the lists on all three sides up to conjugation and relabelling. The forms constitute a finite abelian group. Indeed each image is a finite subgroup by closure, and evaluation at a uniform letter on the joint list is uniform on its image subgroup by the Latin translations. In particular the individual characters are orthonormal, including the trivial one. Products of forms separate over factors by varying one letter at a time with the other inputs neutral. For the finite-label construction we only need the list of product forms.

Write $W$ for the orthogonal complement of the character lines at a position. The even translation group on a vertex, for example generated on rows by $P_s^{-1}P_t$, is transitive. Its one-dimensional subrepresentations are precisely the form lines. A common eigenfunction has constant absolute value, and can be normalized to have value one at zero. Its values $f(P_s^{-1}y)$ separate as a function of $s$ times a function of $y$ by comparing with one base matching. Setting $y=0$ gives the first factor $f(s)$ up to scale, and putting $s=y$ gives the other factor $1/f(y)$. This proves the assertion. It works also on the symbol side using either of the other orientations.

A vertex index $\lambda$ chooses one form line or $W$ per position. Put $|\lambda|_W$ equal to its number of $W$ positions. For a sequence of vertex functions of modulus at most one suppose
$$
         \max_{|\lambda|_W\le r}\|U_\lambda\|_2\to 0
                             \quad\text{for each fixed }r.         \tag{2}
$$
All norms use probability measures. Then $T_U(x,y)=U(B(x,y))$ has operator norm tending to zero. To see this, one character at a position gives a rank-one kernel and a $W$ term is orthogonal in each argument to the corresponding character lines by the change $s=B(x,y)$. Thus the index blocks act between orthogonal input and output subspaces, conjugating the input characters if required. Each norm is at most the $L^2$ norm of the corresponding block of $U$.

For a unit block $h$ with $r$ complement positions, the squared Hilbert–Schmidt norm of $T_hT_h^*$ is at most $(1-c/2)^r$ with $c=c(b)>0$. Indeed its kernel is obtained from $h\otimes\bar h$ by the product of the local averages of $R_y\otimes\bar R_y$, where $R_y$ pulls a symbol function back to rows by $x\mapsto B(x,y)$. For each local average $M$, Jensen and its equality case give $M^*M\preceq(1-c)I+cJ$, where $J$ averages the simultaneous even translations on the symbol. Equality in the contraction requires all translates to agree, and the finite list gives the gap. Tensoring selects each complement position with probability $c$. At $l$ selected positions the projection of $hh^*$ is positive of trace one and commutes with the independent groups. On its supporting space each local irreducible has dimension at least two by the characterization above. Every nonzero eigenspace therefore has dimension at least $2^l$ by the product representation argument of [product phases §3](product-phases.md). Its squared Hilbert–Schmidt norm is at most $2^{-l}$. Averaging proves the estimate. This proves the asserted implication from (2) by cutting off $r$.

## 3. Low degree on the two crosses

Define the self-adjoint Markov operator
$$
              K h(x,y)=\mathbb E_s h(P_s^{-1}y,P_s x).
$$
In each coordinate the switches are involutions. The components $w_i$ are their orbits. Each state has a loop, so the local norm off the invariant subspace is at most a fixed $\rho<1$ by finiteness. Take $0<\rho<1$. Given a component both individual vertices are uniform, since each has uniform distribution after a step from any state. Use degree counting the positions off the invariant subspace, equivalently ordinary product degree conditional on the component list $w$. Let $P_{\le r}$ denote projection to degree at most $r$ **inside the product of the local images of $K_i$**. In particular, for a real function $f$,
$$
      \langle f,K f\rangle\ge
             -\rho\|P_{\le r}f\|_2^2-\rho^{r+1}\|f\|_2^2.         \tag{3}
$$
All these projections commute with component restrictions.

We need the following version of [switch algebra (2)](ramsey/switch-algebra.md). Under (2), for arbitrary $|V|\le1$ and fixed $r$,
$$
         \mathbb E U(x)V(y) D_1(x,y) D_2(x,y)=o(1),             \tag{4}
$$
where each $D_j$ belongs to the range of $P_{\le r}$ and has $L^2$ norm at most one given every $w$. Constants are permitted. In particular one may take $D_2=\bar D_1$ and $D_1=P_{\le r}f$ for any $|f|\le1$. Also $\mathbb E U(x)V(y)K f(x,y)=o(1)$ by truncation. These implications are uniform, and extend to sequences with (2) in iterated limits.

Here are details of the extension to general Latin factors and a check of the conditional collision estimate.

1. For a single local index pair use the convention $a(x)\overline{b(y)}$. The image of $K_i$ lies in the sum of spaces with equal indices. Indeed $\theta(P_s^{-1}y)=\theta(s)\overline{\theta(y)}$, and similarly for $P_s x$. Two different character indices thus give zero, and an unmatched character and $W$ give zero by changing $s$ to the opposite vertex. Two $W$ terms stay in the corresponding space since each matching takes the span of characters onto the span of characters. Equal character pairs are invariant.
2. The projection of $U(x)\overline{V(y)}$ to degree at most $2r$ has squared norm at most
$$
                2^{2r}\sum_\lambda (3/4)^{|\lambda|_W}
                                              \|U_\lambda\|_2^2.
$$
Project to invariants at independently selected positions with probability $1/2$. This retains expected squared weight $2^{-j}$ at degree $j$. Enlarge the invariants to those of the paired even actions $(P_s^{-1}P_t,P_s P_t^{-1})$. The two representations may differ. The action projects onto the full even group on each axis. On a first-axis isotypic component of dimension parameter $d$ the projection of a rank-one operator $a b^*$ is averaging an intertwiner. Its squared norm is at most $\|a\|^2\|b\|^2/d$. Indeed only the matching isotypic component of $b$ contributes by Schur orthogonality, and Cauchy on the two matrix coefficients gives the bound by the trace-one argument of §2 on each side. Different first-axis components stay orthogonal. Each selected $W$ contributes a factor at most $1/2$. This gives the displayed inequality, and also the swapped version.
3. Put $g=D_1D_2$. Conditional on $w$ all fixed $L^p$ norms of either factor are bounded in terms of $b,r,p$ by the elementary product degree estimate of [switch algebra §2](ramsey/switch-algebra.md), with atom floor $b^{-2}$. Let $P_i$ project to the local image and $N_i=I-P_i$. Subtracting the conditional mean in position $i$ gives $h_{ji}$ from $D_j$. Terms with zero or one centred factor belong to the image at $i$, since component-constant multipliers preserve that image. Hence
$$
     \sum_i\|N_i g\|_{2\mid w}
       \le C\sum_i\|h_{1i}\|_{2\mid w}\|h_{2i}\|_{2\mid w}\le Cr .
$$
Here each sum of squared norms counts supports with multiplicity at most $r$. This uses the image projection, which commutes with component restrictions. No such commutation for the equal-index projection is needed.
4. Discard lists with more than a sufficiently large fixed $l$ complement positions on either vertex by step 2 and the bounded norm of $g$. Blocks of $g$ between lists at Hamming distance greater than $2r$ vanish by step 1 and the degree bound. Discard $U$ lists whose radius-$2r$ ball has $V$ squared mass less than $\delta$, at cost $O(\sqrt\delta)$ by Cauchy over the orthogonal list pairs. A maximal $4r$-separated collection among the remaining lists, using distances strictly greater than $4r$, has size at most $1/\delta$. Assign the remaining lists to these centres. Each piece needs only the $V$ lists within $6r$ of the centre. Replacing its $W$ positions by trivial characters leaves both sides in a fixed radius $d=6r+l$ about an all-character list.
5. On such a piece let $a_i^2,b_i^2$ be the respective squared masses departing from the centre at $i$. Their total sum is at most $2d$. Exclude the bounded set $I$ where either exceeds $\sigma^2$. Apply $P_i$ to $g$ successively off $I$. Each difference at $i$ has conditional norm bounded by $\|N_i g\|_{2\mid w}$ even after the preceding projections. The centre-centre pairing there vanishes against the difference by local invariance, even conditionally on $w$. The other pairings cost at most $C_d(a_i+b_i)\|N_i g\|_{2\mid w}$ by conditional Hölder. Indeed after dividing by the central characters the restricted vertex functions have ordinary degree at most $d$ and each vertex marginal given $w$ is uniform. Thus the total cost is $O_d(\sigma)$. After replacement the two vertex lists must agree off $I$. The squared pairing is bounded by $C(b+1)^{|I|}\max_{|\lambda|_W\le l}\|U_\lambda\|_2^2$ by Cauchy over eligible pairs. Apply (2), then send $\sigma$ down, then remove the finite reductions. This proves (4).

## 4. Two nested lists of finite partitions

Pass to subsequences so the laws of all fixed finite lists below stabilize in distribution. Use separate lists on the three vertex sets. At a finite level the external labels are arbitrary finite vertex partitions. They include deterministic tags consisting of finitely many raw factor coordinates and finitely many product forms on all three sides. A cell external atom specifies one label on each of its three vertices. Denote the conditional averages of $F_i$ on level $a$ external cell atoms by $p_i^a$. Arrange the following properties in the order of limits $n$ along the sequence first, then the partition level to infinity. Here $n$ may simply be the sequence index.

* For any fixed earlier pivot cylinder indicator $h$, the residual $(F_i-p_i^a)h(s)$ has cut norm tending to zero on the two other axes, for each pivot.
* For every fixed external vertex cylinder indicator $U$, the residual $U-\bar U_j$, where the bar denotes conditional mean on level $j$ deterministic tags alone, satisfies (2) in this order of limits.

This needs only the energy argument of [mixed gap §2](ramsey/mixed-gap.md). For the first requirement add the two witnessing sets for a failed cut test of tolerance $1/a$, gaining at least $1/a^2$ in squared conditional mean, since $h$ is already measured. For the second, check all lists with at most $a$ complement positions at the same tolerance. Name the exceptional raw positions and the product form on the remaining positions for a violating list. Its entire summand is now measurable, giving the same energy gain for $U$ on the deterministic tags. Recheck the fixed earlier requests until simultaneous success using the sum of their energies. All new labels enter later requests. There is a finite bound on the alphabet and number of additions at each stage as the local form orders divide $\operatorname{lcm}(1,\ldots,b)$. Pass to subsequences after fixed stages. Nested conditional means are Cauchy in the iterated $L^2$ sense by orthogonality and convergence of the bounded increasing energies, including uniformly over any two fixed late levels after the sequence limit.

We detail the deterministic tags for non-prime local orders. For every finite list of forms stabilize, for **every** combination with exponents modulo the common exponent, whether its support is bounded or tends to infinity. Add all positions of bounded combinations to the raw list, stabilizing their local data as well. Include these labels in the external construction. Cofinal changes of the deterministic levels preserve the second requirement by the $L^2$ Cauchy property. Thus one may work at completed levels $j$, including these finitely many extra raw positions for the forms at that level. They are named no later than the next construction stage. No choice of a basis over a field is needed.

At such a fixed level the deterministic quotient is the product of the raw table and the joint image group of the remaining forms, of size $q$. Indeed delete the raw parts from the forms, recoverable from the raw values. The joint image is uniform by translation and the operation there is addition in loop coordinates. Every nontrivial character of the image is a combination of the listed characters, for instance by finite Fourier inversion since the coordinate characters separate points. Its support now tends to infinity. Stabilize the finite image group. These descriptions work in every pivot convention by relabelling the three quotient alphabets. In particular the quotient has equal fibres and order $M_j=q$ times the raw order. All events at a fixed completed level are finite external cylinder tests at some later level.

## 5. Returns and the two side densities

Fix an orientation. Use $\mathbb E_j$ for expectation in the rectangle law conditioned on the level-$j$ deterministic tags of $x,u$ agreeing. This event has probability $1/M_j$ and is equivalent to the corresponding agreement for $y,v$, or to the pivot tag of $s$ equalling the tag of $B(x,y)$. All four individual cells remain uniform. For $B'$ one may fix $u,y$ and draw $x$, and for $A$ fix $x,y$ and draw $s$. All four have the same deterministic cell tag under return.

Below $o_j(1)$ denotes an error whose limsup in absolute value along the sequence goes to zero as $j\to\infty$. Additional finite levels used inside a proof always tend to infinity **after** the sequence limit at fixed $j$. Fix external vertex atoms $U,V$ on the row and column, writing the same letters for their indicators. Put
$$
      R=U V,\qquad z_j=\bar U_j\bar V_j .
$$
Thus $z_j$ is a function of the deterministic cell tag. For bounded cylinder indicators $H$ on the pivot and arbitrary cell tests of modulus at most one the following hold.
$$
\begin{aligned}
 \mathbb E_j a(A)d(D)(H(s)-\bar H_j(s)) &=o_j(1),\\
 \mathbb E_j a(A)(R(D)-z_j(A)) &=o_j(1),\\
 \mathbb E_j a(B')(R(C)-z_j(B')) &=o_j(1).
\end{aligned}                                                     \tag{5}
$$
Tests can vary with the table. The swapped formulas hold as well. These are $L^1$ conditional-mean estimates as the multiplying tests are arbitrary.

For the first line replace $H$ by $\bar H_t$ with $t$ arbitrarily large at fixed $j$. Release the conditioning at cost $M_j$ and split tag agreement into finitely many products on $A,D$. The replacement is valid by (1) and §2 on the residual. Lowering $t$ to $j$ costs $o_j(1)$ by the Cauchy property and uniform pivot marginal. For the second line do the same for $U,V$ separately using (4) with one factor $K f$ truncated at large fixed degree. Multiplication of a residual by a fixed deterministic cylinder $d$ is allowed because it is the residual of $dU$ at all sufficiently late stages. The two replacements use arbitrary bounded functions on the opposite vertex. Lower the means to level $j$ as before.

For the third line one must test a **matched** partner. At fixed $s$ and fixed deterministic row tag, the other matched row is uniform on that tag. Hence its conditional mean of $R$ is the average of $U(x)V(P_s x)$ on this fibre. Against any bounded test of $s$ and the tag, both replacements by fine deterministic means are valid by §2 applied to the vertex being replaced, viewing that vertex as the output in the other Latin orientation. More explicitly, release the conditioning at fixed $j$ and fix the tag of $u$. Absorb the average of the test on $(u,P_s u)$ at this tag into a bounded function of $s$. The remaining average is a trilinear cell average in $x,v,s$ with the corresponding tag restriction on $x$. Apply the operator bound to the residual vertex and use the two other factors as unit-bounded tests. Then lower both means to $j$. This proves (5). Moreover in the original single-cell law
$$
         \mathbb E R(A)\,t_j(A)
                  (H(B(x,y))-\bar H_j(B(x,y)))=o_j(1)             \tag{6}
$$
for any deterministic level-$j$ cell weight $|t_j|\le1$. Use §2 on the pivot after separating $t_j$ at fixed $j$, and lower the mean using the uniform cell marginal. Equation (6) asserts no conditional independence given an arbitrary cell pattern.

## 6. Compression and a uniform lower bound

For real $|d|\le1$ on cells and any weight $0\le t_j\le1$ constant on level-$j$ deterministic cell tags, we claim
$$
 \mathbb E_j t_j R(A)R(D)(d(A)+d(D))^2
       \ \ge\ 2(1-\rho)\mathbb E\, t_j R z_j d^2-o_j(1).          \tag{7}
$$
The expectation on the right is on a single uniform cell. The diagonal terms follow from (5). For the cross term we prove
$$
 \mathbb E_j t_j R(A)R(D)d(A)d(D)
       \ \ge\ -\rho\,\mathbb E\, t_j R z_j d^2-o_j(1).             \tag{8}
$$

Fix $j$ and condition first on a common raw cell. The remaining switch is the original product on the remaining factors conditioned on the row quotient returning. Within this section put $a,b'$ for specific row and column form tags in the group of order $q$, and $I$ for the rectangle of these tags. Conditional on $I$ and return, the cross term without $t_j$ is
$$
               q^3\langle w,K w\rangle,\qquad w=1_I R d
$$
with $K$ on the remaining factors. Indeed $I$ has probability $q^{-2}$ and return has probability $q^{-1}$ given the initial state. The restriction of both states to $I$ enforces return.

For fixed $r$, put $D_0=P_{\le r}w$. For large enough sequence index,
$$
             \mathbb E 1_I |D_0|^2\le q^{-1}\|D_0\|_2^2.            \tag{9}
$$
Expand $1_I$ in the $q^2$ character pairs, of coefficient moduli $q^{-2}$. The square has degree at most $2r$ given the components. Each pair of unequal indices, in the conjugated convention of §3, differs on a number of positions tending to infinity. Orthogonality to invariants at these positions kills its integral. For the $q$ remaining pairs bound by $\|D_0\|_2^2$. The loss is $1/q$, and no claim of $1/q^2$ would be justified.

Here is the detail needed when the side densities vary within the tag. Fix $\alpha>0$. At an auxiliary finite level $h\ge j$ trim $U$ by $\bar U_h\le\bar U_j+\alpha$ and $V$ by the analogous condition. Write $R'$ for the trimmed rectangle. The global cost in (8) tends to zero as $j\to\infty$ at fixed $\alpha$, uniformly in the choice of finite $h\ge j$ after taking sequence limits. This follows by the Cauchy property, Chebyshev and the uniform marginals. Use $w=1_I R'd$ and redefine $D_0$ accordingly. By projection and Cauchy,
$$
       \|D_0\|_2^4\le\|w\|_2^2\,\mathbb E 1_I R'|D_0|^2 .
$$
Replace both vertex indicators in $R'$ by their deterministic conditional means at a still finer level $t$ using (4). The error tends to zero as $t\to\infty$ at fixed $j,h,r$. To justify the fixed raw section, extend $D_0$ constantly in the raw coordinates, put the two raw restrictions and form restrictions into the vertex tests, and divide by the fixed raw-cell probability. The hypotheses on $D_0$ in (4) hold since $w$ is bounded and the projection preserves the conditional norm bound. The trimmed indicators are fixed external cylinder tests. At all late $t$ their means are the trimming indicators times $\bar U_t,\bar V_t$. Replace these last two means by $\bar U_h,\bar V_h$ by Cauchy with the uniform fourth moment bound on $D_0$. This costs a vanishing amount as $h\to\infty$ at fixed $j,r$ after the $t$ limit. Thus by (9),
$$
    \|D_0\|_2^2\le
       (\bar U_j+\alpha)(\bar V_j+\alpha)q^{-1}\|w\|_2^2+o(1).
$$
Here the two means on the right are constant on the indicated rectangle. The estimate follows from the quadratic inequality for $\|D_0\|_2^2$ without dividing by a possibly small norm.

Apply (3) and multiply by $q^3$. Since $q^2\|w\|_2^2$ is the single-cell mean of $R'd^2$ given the raw cell and $I$, the coefficient from the first term is at most $\rho(z_j+2\alpha+\alpha^2)$ in magnitude, and the remaining loss is at most $q\rho^{r+1}$. Sum with the actual tag probabilities and weights. The untrimmed cross term differs by at most twice the global trimming cost. This cost is independent of $r$ in the iterated upper bound. Take $r\to\infty$ at fixed $j$ after the preceding estimates, then $j\to\infty$, then $\alpha\downarrow0$. This proves (8) and (7). The factor $z_j$ on the negative term is essential for the next step.

## 7. A single-cell implication

Let $p_i$ denote the limit conditional mean given the full three vertex lists, in the single-cell distributional limit. This limit can be built on a countable product of finite sets, including the actual nine bits $m$. We prove
$$
      p_i+p_j>1 \quad\Longrightarrow\quad m_k\ne m_l
                                \quad\text{almost surely}.        \tag{10}
$$
In this section use $i,i'$ for the plane pair to leave $j$ for the return level. Fix a positive tolerance $\tau$ and an external level $a$. Partition the initial transverse pair into rectangles $R=UV$ of its two external atoms. For each such rectangle let $H_R$ be the union of pivot atoms on which
$$
                        p_i^a+p_{i'}^a>1+\tau .
$$
For finite tables take the limiting atom means in this definition, choosing zero at null atoms. This changes their use as finite conditional expectations by a vanishing $L^1$ error at fixed $a$. Write $z_{j,R}$ for $z_j$ on this choice of $U,V$. For $0<\lambda<1$ take
$$
       w_{j,R}=\frac{1_{\{z_{j,R}\ge\lambda\}}}{z_{j,R}},
$$
with value zero at a zero denominator. Write
$\Delta_a=\sum_h\|p_h-p_h^a\|_1$ in the single-cell limit. It tends to zero.

Under return consider the nonnegative weight
$$
       W=\sum_R w_{j,R}R(A)R(D) H_R(s).
$$
For the matched positions the two indicators $R(A)R(D)$ equal $R(B')R(C)$, exactly. Thus whenever a term is nonzero the two matched cells are in the same triggering external atom. On $E_1=\{F_k(A)=F_l(D)\}$ we have
$$
     \mathbb E_j W1_{E_1}(F_i(B')+F_{i'}(C)-1)
                       \le M_j e_{ii'}/\lambda .
$$
The same inequality holds for the other equality $E_2=\{F_l(A)=F_k(D)\}$ with the matched indices interchanged. For each fixed $a,j,\lambda$ replace the linear matched terms by their conditional means at an arbitrarily fine external level. Indeed after releasing return, each multiplier is a fixed finite sum of products on $A,D$ times the earlier pivot indicator. Use the cut requirement of §4 and (1). This works for $C$ by symmetry.

Lower the fine means to level $a$. The cost for either matched term is at most its single-cell $L^1$ cost plus $o_j(1)$ at fixed $a,\lambda$. In fact, for any $0\le f\le1$,
$$
     \mathbb E_j W f(B')\le
     \sum_R\mathbb E\, w_{j,R}R(B') z_{j,R} f(B')+o_j(1)
                  \le\mathbb E f+o_j(1).
$$
We dropped $H_R$ and used the third line of (5). This bound is uniform in $f$, so applies even as the fine level increases. It is important here to control both matched marginals after reweighting, with no factor depending on the number of external atoms. With $d=F_k+F_l-1$, if neither equality holds then $d(A)+d(D)=0$. Consequently
$$
   \mathbb E_j W(d(A)+d(D))^2
                         \le 8\Delta_a/\tau+o_j(1)                \tag{11}
$$
in the iterated upper-limit sense. The constant uses the two orderings and the squared bound four.

Replace $H_R(s)$ by $\bar H_{R,j}(s)$ in (11) via the first line of (5), expanding the square. The weight $w_{j,R}$ belongs to the initial cell and is bounded at fixed $\lambda$. The new pivot weight equals $\bar H_{R,j}(B(x,y))$ by return. Apply (7) to each rectangle, scaling the weight by $\lambda$ and then dividing by $\lambda$. This yields
$$
 2(1-\rho)\sum_R\mathbb E\,R\,1_{\{z_{j,R}\ge\lambda\}}
                     \bar H_{R,j}(B(x,y))d^2
                          \le 8\Delta_a/\tau+o_j(1).
$$
At fixed $a$ the discarded mass is at most $\lambda$ per rectangle since $\mathbb E[R\mid\text{deterministic cell tag}]=z_{j,R}$ by uniform independent row and column. Take the iterated bound as $j\to\infty$ and then $\lambda\downarrow0$.

Finally we need the event with the **actual** pivot at the initial cell. Where $\bar H_{R,j}\ge\beta$ its indicator costs at most $\bar H_{R,j}/\beta$. On the other tags drop $d^2$ and apply (6) to each $R$, losing at most $\beta+o_j(1)$ in total. Hence for every $\beta>0$ the single-cell limit satisfies
$$
     \mathbb E 1_{\{p_i^a+p_{i'}^a>1+\tau\}}(m_k+m_l-1)^2
            \le \beta+\frac{4\Delta_a}{\beta(1-\rho)\tau}.          \tag{12}
$$
Send $a\to\infty$ using $L^1$ convergence and a trigger with slack $2\tau$ on the limit, then $\beta,\tau\downarrow0$. This proves (10). In particular no independence of the actual pivot and the nine bits has been used.

## 8. Completion and scope

Condition (10) on the three vertex labels. If $p_i+p_{i'}>1$ then $p_k+p_l=1$, and a single pattern of positive conditional probability satisfies all the required inequalities of bits. For $a_i=2p_i-1$ this gives
$$
                     \sum_i a_i\le-\max_i |a_i|
$$
by [plane profiles §3](ramsey/plane-profiles.md). Indeed at each threshold $t$ the vector $\operatorname{sgn}(a_i)1_{\{|a_i|>t\}}$ satisfies the finite sign test. A positive thresholded sum at a pair implies a strictly positive original sum. Opposite equal magnitudes at the crosses stay opposite. Integrate the finite bound. The average density assumption forces every $p_i=1/2$ almost surely.

In the original experiment the difference between the error and the complementary error is the expectation of $(F_i(B')+F_{i'}(C)-1)1_{E_1}$. Replace each linear term by its fine external conditional mean by (1) and §4, then use convergence to $1/2$. Thus all complementary errors also vanish. Sample a common matched cell, its partner in each orientation and both associated crosses in each, ten slots in all. Use the same-cell palette bound of [dense fillings §§1–4](ramsey/dense-fillings.md) with $2^9$ colours on the bounded products. The local joint laws have equal uniform marginals and positive diagonal at every cell since each of the three partners can be the initial cell. The list of local laws is finite at fixed $b$. With uniformly positive probability all ten slots have the same pattern. Outside the union of the 54 error events this pattern and its complement would each have at most three marks by [ternary gap §4](ramsey/ternary-gap.md). This is impossible. The nine-function assertion follows.

For the host application suppose instead the selected density approaches at least half with subcubic four-cell count. The three half cuts and flips give negligible double-presence and double-absence at each pivot by [half cap §§1,7](half-cap.md) and [ternary gap §2](ramsey/ternary-gap.md). Apply the three binary comparisons and simultaneous ternary image of §3 there leaving the bounded product as an independent outside experiment. Each fixed plane pair has vanishing mean error by the **four-test** comparison with the two relevant complements allowed. Every plane cell has uniform image, so the expected average density is still at least $1/2-o(1)$. The nine-function assertion applies except with probability $o(1)$ by Markov, a contradiction. This proves the claimed uniform existence of the two constants.

The input on binary factors is specific to those tables. The argument does not apply to arbitrary unbounded Latin factors. It yields no arbitrary-density assertion and does not settle BES(7,4). The threshold result for a single vertex set of a Steiner system in [mixed gap §1](ramsey/mixed-gap.md) has the additional quotient dependencies there. The proof here is for separate parts. The finite-table simplifications in [product phases §§8,10](product-phases.md) also apply to this result when the fibre products obey the present hypotheses and any incomplete factors have bounded orders. For the latter one can even allow arbitrary incomplete bounded factors, by fixing them before applying the theorem.

## 9. Overlap and finite checks

[DATA] The independent extension [mixed Latin](ramsey/mixed-latin.md) reaches the same mixed host family using the coupling in mixed gap. In that proof the image rather than the equal-index projection in switch algebra (5) is important for commuting with the component restrictions. The two projections need not be identified. In mixed gap (6) an event of positive single-cell mass with its actual pivot has positive mass on the set where its conditional trigger probability given the transverse labels is positive. This justifies using a fresh pivot for a positivity argument. One must still refine by a common rational threshold as done there. I found no conflict in these steps. Here (7)–(12) give the alternative estimate, including an explicit bound for the cost of the pivot change.

[Checker](code/check_codex_mixed_returns.py), seed 16331. Independent enumeration gives 614 feasible ternary sign lists out of 19,683, all satisfying the required bound, and the error-free binary pattern counts are $1,9,9,21$ at sizes zero to three. The checker also tested 46,332 mixed-space cancellations, 195,864 ordered returns and 783,456 weighted terms over six orientations, including a noncommutative order-five raw table. In 388 component sections the $1/q$ estimate (9) is attained for the matching tag. These checks cover finite accounting only.
