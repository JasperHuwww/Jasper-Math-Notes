# Gluing the three-direction inverse theorem across distinct odd primes

[PROOF mod LIT, provisional, independent review requested.] This is a deduction from the prime-field inputs. The direction convention reflects the second coordinate of [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2), which attributes the first proof to Astra. We use its statement on a single prime field as a preprint input and do not certify its proof. For ordinary $U^3$ use [Tao–Ziegler, Theorem 1.11](https://arxiv.org/pdf/1101.1469#page=4). The other input is [abelian homomorphism counting](../central-sampling.md) from [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6). No novelty claim.

## 1. Statement

Let $Z=\prod_{p\in P}\mathbb F_p^{n_p}$ for a fixed finite set $P$ of odd primes, with no bound on the dimensions. A quadratic phase on $Z^j$ will mean a product of the ordinary degree-at-most-two phases on the primary summands. On $Z^2$ put
$$
 \|f\|_{\Box}^8 =
   \mathbb E_{X,Y,H,S,T}\prod_{i,j,k=0}^1
        \mathcal C^{i+j+k}f(X+iH+kT,Y+jS+kT),                      \tag{1}
$$
where $\mathcal C$ denotes conjugation, and all starts and steps are independent uniform on $Z$. We claim that if $|f|\le1$ and $\|f\|_\Box\ge\delta>0$ then
$$
 \left|\mathbb E f(X,Y)A(X)B(Y)C(X-Y)e(Q(X,Y))\right|
                                  \ge c(P,\delta)>0                 \tag{2}
$$
for some unimodular unary functions and quadratic phase in the stated sense. One can absorb the pure and linear terms in the unary functions. We also obtain ordinary $U^3$ inversion on $Z$ with the corresponding phases and no unary factors. There is no uniformity here for a growing list of primes or for prime powers.

Call the products multiplying $f$ in (2) the phases for (1). They are closed under products, conjugation and translations. The alternating product of the eight translates of any one such phase in (1) is one. Hence multiplication by it preserves the norm. Multiplication by any bounded-by-one unary on one of the three axes contracts the norm by convex averaging of unimodular functions. We use the triangle inequality and the mixed eight-function Cauchy–Schwarz inequality for the cube, both following by the successive corner reflections. For a reflection in one direction, change the start to a uniform translate along that direction, replace the two values of that translate on the opposite faces by independent uniforms, and apply Cauchy–Schwarz to the two face means. Repeat for the three directions. The same facts hold for $U^3$ with quadratic phases.

## 2. Approximation criterion and the slice step

It suffices to approximate every unit-bounded function in the norm to any fixed error $\epsilon>0$ by a sum of the indicated phases with bounded total absolute coefficient, uniformly in dimensions. In fact expand the cube with $f$ at the origin and use such an approximation at the other seven corners. The telescoping error is at most $7\epsilon(1+\epsilon)^6$ by the mixed inequality. At fixed steps the seven phases multiply to a translated product of the same type as a function of the start. Thus an eighth power at least $\delta^8$ gives a correlation at least $(\delta^8-7\epsilon(1+\epsilon)^6)/K^7$ for total coefficient bound $K\ge1$. No supremum bound on the approximant is needed in this direction.

Conversely, an inverse theorem of the stated form gives approximations with a bounded **number** of terms and unit-bounded scalar coefficients. Take conditional means on a growing list of phase value bins, adding a new phase whenever the residual has norm above $\epsilon$. Apply the inverse theorem to the residual divided by two and take a sufficiently fine fixed mesh to retain half the correlation. Thus projection energy increases by a fixed amount until the norm test passes. In the box case bin the three unary functions individually and include all quadratic values. Every atom expands into a product of unary indicators and quadratic-value indicators. Fourier expansion on the finite value groups and writing each indicator as the average of two unimodular functions gives the assertion. The argument for $U^3$ uses only quadratic values.

Induct on $|P|$, peeling off $U=\mathbb F_p^n$, with $V$ the product of the other factors. Put $N=\exp V$ (one for the trivial group), so $p\nmid N$. Write $X=(x,a)$ and $Y=(y,b)$ with $x,y\in U$ and $a,b\in V$. First approximate on each individual $U$-slice at fixed $a,b$ by the inverse theorem on $U$. The global norm of the error is at most the maximum slice error by conditioning on the whole $V$-cube and using the mixed inequality on $U$. Pad to a common bounded length. It suffices to approximate individual terms
$$
             d_{ab} A_{ab}(x)B_{ab}(y)C_{ab}(x-y)e_p(Q_{ab}(x,y)),  \tag{3}
$$
where $|d_{ab}|\le1$ and all the unaries are bounded by one. All data are private to the full pair $(a,b)$. Here $e_p(t)=\exp(2\pi i t/p)$. We make errors arbitrarily small at each stage after fixing the earlier lengths. In particular no rate of the inverse inputs is needed.

## 3. From private unary data to private quadratic data

For the row array $g_{ab}=A_{ab}$ take a partition of $U$ common to all $b$ at each $a$, and in addition a private list of quadratic functions at each $(a,b)$. Let $g^*$ be the conditional mean of $g$ on the join, on that slice. We can make replacing $g$ by $g^*$ in (3) cost at most $\epsilon$ in the global box norm with bounded partition sizes and list lengths. The bound is independent of the other unary arrays.

Indeed put $r=g-g^*$. If the cost exceeds $\epsilon$, expand the eighth power of the error. Conditional on $V$-parameters $a,b,h,s,t$, the two row occurrences at $i=k=0$ combine to
$$
                           r_{ab}(x)\overline{r_{a,b+s}(x)}.         \tag{4}
$$
On a positive fraction of the $V$-cubes the absolute conditional integral is bounded below. In the five $U$ variables (start row, start column, row step, column step, diagonal step), use the directions
$$
                    (1,0,-1,0,0),\qquad (1,1,0,0,-1),
                       \qquad (1,0,0,0,0).
$$
The first kills all column forms and rows with $i=1$, the second all difference forms and the remaining row with $i=0,k=1$. Three differences kill the complete quadratic phase. All directions change $x$ by a unit. Thus successive Cauchy–Schwarz gives a fixed positive lower bound for the $U^3$ norm of (4), absorbing the absolute factors at most two of other residuals. This depends on $\epsilon$ only.

The indices $b,b+s$ are independent uniform given $a$. Freeze one $b'$ for each $a$ so that on a positive fraction of pairs $(a,b)$ the norm of $r_{ab}\overline{r_{ab'}}$ is large. By ordinary $U^3$ inversion on $U$, for each such pair it has correlation bounded below with a quadratic phase, allowing the bound four on the product. Add a fine fixed mesh of the frozen old residual to the common partition and the detecting quadratic to the private list. The resulting measurable test, of modulus at most two, correlates with the old residual at that pair by a fixed amount. The average squared norm of the projections therefore increases by a fixed positive amount. Iterate until successful, since this energy is at most one. Choices are made on the full product law before any conditioning on a successful partner.

The column follows by interchange of inputs. For the difference use the change $(X,Y)\mapsto(X-Y,-Y)$, which permutes the directions up to signs and makes the designated argument a row. Its outer indices also remain independent uniform. Make all three replacements, using unit-bounded conditional means throughout. Expand the three joins. Each resulting term has the form
$$
              A_a(x)B_b(y)C_{a-b}(x-y)\ d_{ab}e_p(Q_{ab}(x,y)).
$$
The new unary functions depend only on their indicated axes and have modulus at most one. We can approximate the remaining private quadratic term separately, then multiply back, using contraction and the bounded expansion length. This proves the claimed reduction.

## 4. Detecting common quadratic data

Suppose $d_{ab}e_p(Q_{ab})$ has norm greater than a fixed $\epsilon$ and vanishes off a set of outer cells $S$. We will separate an exact piece on a subset of $S$ of density bounded below. Write the homogeneous part of $Q_{ab}$ as
$$
           \tfrac12 x^T L_{ab}x+x^T M_{ab} y+\tfrac12 y^T D_{ab}y,
$$
where $L,D$ are symmetric. Conditional on the outer cube, the alternating sum polynomial on the five inner variables has Hessian of rank at most $R=R(p,\epsilon)$ on a positive fraction of cubes with every vertex in $S$. Indeed the absolute mean of a quadratic phase of rank $r$ is at most $p^{-r/2}$ by squaring and averaging one linear difference. The bound on the eighth power gives the claim, even with complex weights. In what follows write $d=a-b$ when used as a difference subscript, separately from the weight $d_{ab}$.

Read the Hessian on pairs of directions changing just one face of each of two cube axes. With $u,v$ the two standard input vectors and $w=u+v$, the three pairs give, at the root,
$$
 \begin{aligned}
 \operatorname{rk}(M_{ab}-M_{a+t,b+t})&\le R,\\
 \operatorname{rk}((L+M)_{ab}-(L+M)_{a,b+s})&\le R,\\
 \operatorname{rk}((D+M^T)_{ab}-(D+M^T)_{a+h,b})&\le R .             \tag{5}
 \end{aligned}
$$
In detail use the three changes of the five inner variables
$(1,0,-1,0,0),(0,1,0,-1,0),(1,1,0,0,-1)$, corresponding respectively to $u,v,w$ at the faces $i=0,j=0,k=0$ and zero on the opposite faces. Pulling back the joint Hessian on two of these maps cannot increase rank. The two vertices on the common face intersection enter with opposite signs.

On a positive fraction of roots in $S$, the conditional fraction of successful cubes is bounded below by some $\nu>0$. At each such root every one of the three tests (5) holds with probability at least $\nu$ for a uniform partner on its own axis. Sample independently one partner per difference, row and column. The probability all three work at that root is at least $\nu^3$. Thus on a positive subset of cells we have tables $K_{a-b},U_a,V_b$ approximating respectively $M,L+M,D+M^T$ to rank $R$. These are simultaneous inequalities on the same cells.

Write $\operatorname{sym}(A)=(A+A^T)/2$, $\operatorname{skew}(A)=(A-A^T)/2$. At each retained cell the skew part of $M$ is within rank $2R$ of both $\operatorname{skew}(U_a)$ and $-\operatorname{skew}(V_b)$. There is a fixed skew matrix $T$ within rank $6R$ of the skew part of $M$ on a positive subset. Indeed take a column $b_0$ with positively many incident rows each still having positive row density, by first dropping rows of density below half the current density. Set $T=-\operatorname{skew}(V_{b_0})$ and keep all current cells on those rows. The rank triangle inequality proves the claim.

On this subset subtract the quadratic
$$
 \tfrac12 x^T\operatorname{sym}(U_a)x+
 \tfrac12 y^T\operatorname{sym}(V_b)y-
 \tfrac12(x-y)^T\operatorname{sym}(K_{a-b})(x-y)+x^T T y .            \tag{6}
$$
Its phase is an allowed global phase. The remaining pure Hessian blocks have ranks at most $4R$ each and the cross block at most $8R$, so the full remaining Hessian has rank at most $24R$. The homogeneous residual factors through that many linear forms on each slice. Fourier expansion on their value group expresses this piece exactly using at most $p^{24R}$ private linear phases times outer weights of modulus at most one, times the common phase (6).

Remove the whole extracted subset and repeat on the original private quadratic term restricted to its complement while the norm exceeds $\epsilon$. Each extraction removes a positive fraction in the **full denominator** depending only on $p,\epsilon$. Hence the number of pieces and their total lengths are bounded. Neither the low-rank perturbations nor the matrices in (6) must be shared between successive pieces.

## 5. Private linear phases and the coprime step

For a private linear term $d_{ab}e_p(\alpha_{ab}x+\beta_{ab}y)$ with norm greater than $\epsilon$, a positive fraction of outer cubes have all their vertices in its support and all inner linear coefficients of the alternating sum zero. The letters $\alpha,\beta$ are in the dual of $U$. Reading the same **single** face directions as in (5) gives
$$
 \begin{aligned}
 \alpha_{ab}-\alpha_{a,b+s}-\alpha_{a+t,b+t}+\alpha_{a+t,b+s+t}&=0,\\
 \beta_{ab}-\beta_{a+h,b}-\beta_{a+t,b+t}+\beta_{a+h+t,b+t}&=0,\\
 (\alpha+\beta)_{ab}-(\alpha+\beta)_{a+h,b}
      -(\alpha+\beta)_{a,b+s}+(\alpha+\beta)_{a+h,b+s}&=0 .         \tag{7}
 \end{aligned}
$$
In coordinates $(a,d)$ with $d=a-b$, the first is a rectangle with opposite indices $(a+t,d-s)$ independent uniform given the root. The second uses $(b,d)$ and opposite indices $(b+t,d+h)$. The third uses $(a,b)$ and opposite indices $(a+h,b+s)$. At every root with conditional probability at least $\nu$ of a successful cube, each of these rectangle tests passes separately with probability at least $\nu$. Take **three independent** opposing index pairs, one per test, and freeze them globally. By averaging, on a positive fraction of support cells we obtain
$$
              \alpha_{ab}=A_a+C_d,\qquad
              \beta_{ab}=B_b+D_d,\qquad
              \alpha_{ab}+\beta_{ab}=I_a+J_b .                     \tag{8}
$$
Here a rectangle expresses the value at the root by the two opposite sides minus the opposite corner. Independence is used only for the new choices, not asserted for the original three opposite pairs.

On these cells
$$
                     (I_a-A_a)+(J_b-B_b)=C_d+D_d=:R_d .
$$
We record the elementary consequence of coprimality. If $P_a+Q_b=R_{a-b}$ on a set $S'\subset V^2$ of fixed positive density with values in an abelian group killed by $p$, there is a positive-density subset of $S'$ on which $R_{a-b}$ is constant. By abelian homomorphism counting, a positive fraction of uniform $a,b,h$ have $(a+ih,b+jh)\in S'$ for all $0\le i,j<N$. The shifts are homomorphisms in $h$ and the list size is fixed. Diagonal equality of the differences gives
$$
                   P_{a+(i+1)h}-P_{a+ih}=Q_b-Q_{b+h}
$$
for every $i$ cyclically. Summing shows the increment is killed by $N$, hence zero. Thus $R_{a-b+h}=R_{a-b}$ and the initial cell belongs to $S'$. To see that the frequent value occurs **on** $S'$, the shifted cell $(a+h,b)$ belongs there too. Alternatively, for each $d$ let $s_d$ be the fraction of cells on difference $d$ lying in $S'$. The event implies both $R_{d+h}=R_d$ and membership of the two cells. To avoid any assumption of independence between those memberships, first restrict $S'$ to differences with $s_d\ge |S'|/(2|V|^2)$ and apply counting to this restricted set. Now $d,d+h$ are independent uniform before selection, so one value occurs on a positive fraction of the retained differences, each carrying the stated minimum fraction of cells. This proves the consequence, including when $V$ is trivial.

Applying it in (8) gives $R_d=c$ on a positive fraction of the support. There
$$
                \alpha_{ab}x+\beta_{ab}y
                       =A_a x+(B_b+c)y+C_{a-b}(x-y).
$$
This is precisely a global unary product after exponentiation. As in §4 extract this piece with its original outer weight and repeat until the residual has small norm. The positive lower bound for removed measure depends on $\epsilon,N$ only. The argument does not assert that a phase alignment persists off the selected piece.

## 6. Finishing the induction

All remaining terms have the form of a global phase times a weight $d_{ab}$ on $V^2$. Apply the approximation on $V$ from the inductive inverse theorem. For a function depending only on the $V$ pair its global norm is exactly its $V$ norm. Multiplication by the retained phase is an isometry. This gives the approximation criterion of §2 on the whole group and proves (2). The error choices are nested finitely. For instance in approximating a single term allocate half the desired tolerance to the current reduction and divide the rest by the obtained bound on the number of summands before the next reduction.

For ordinary $U^3$, use the same slice and approximation criterion with one input. At a private quadratic $Q_a(x)$ whose weighted term has large norm, two face directions intersect in two vertices. The same Hessian argument gives rank distance at most $R$ between the quadratic Hessians at $a$ and $a+t$ on a positive fraction of such pairs. These indices are independent uniform, so fix one second index and extract a positive-density piece whose homogeneous part is a fixed quadratic plus bounded rank. After Fourier expansion reduce to $\alpha_a x$. A single face direction gives
$$
                   \alpha_a-\alpha_{a+h}-\alpha_{a+s}
                                  +\alpha_{a+h+s}=0
$$
on a positive fraction of cubes supported on the current set. Fix $a=a_0$ leaving a positive fraction of pairs $(h,s)$. Apply the coprime argument in §5 to $P_h=\alpha_{a_0+h}$, $Q_{-s}=\alpha_{a_0+s}-\alpha_{a_0}$, $R_{h+s}=\alpha_{a_0+h+s}$ on those pairs. This finds a constant value of $\alpha$ on a positive density of indices in the support, since $h+s$ is uniform before selection. Extract and repeat. The remaining weights depend on $V$ alone, so induction gives the desired ordinary $U^3$ approximation. The base case in each induction is the single-field theorem.

The ordinary inverse obtained here can also approximate an indicator by a bounded quadratic partition in $U^3$ using conditional means as in §2. Both the box and ordinary conclusions hold on subgroups of $Z$ as well, since these are products of subspaces of the primary factors. Only the single-prime box theorem is an input to the box induction. The ordinary induction and the coprime step do not use that preprint.
## 7. Checks and subsequent scope

[Exact checker](check_coprime_box.py), seed 11571153, compared 8,640 Hessian blocks and 4,320 single-face linear coefficients with finite differences. Omitting the transpose in the column block gave 848 disagreements. Among normalized full Pexider solutions on the two coprime cyclic examples all eight were constant in the difference. At equal prime three there were six nonconstant examples. These do not test the analytic deductions. For the ordinary inverse in the squarefree case see also [Candela, González-Sánchez and Szegedy, Corollary 3.17](https://arxiv.org/pdf/2311.13899#page=14), which covers higher degrees as well. The further reduction to prime powers for the three directions is in [power box](power-box.md).
