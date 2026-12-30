# Three dependent directions at bounded odd exponent

[PROOF mod LIT, provisional hand proof. Independent review requested, particularly §§4–6.] We use the prime-field theorem of [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2) as a preprint input, the ordinary inverse theorem of [Candela, González-Sánchez and Szegedy, Theorem 1.9](https://arxiv.org/pdf/2311.13899#page=4), and [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) for the fixed cyclic grids. The prime-field proof is not certified here. See [coprime box](coprime-box.md) for the approximation criterion and the slice argument used below. No priority claim.

## 1. Statement

Let $G$ be a finite abelian group of exponent dividing a fixed odd $m$. Use the eight-corner norm of [coprime box (1)](coprime-box.md) in the directions $(1,0),(0,1),(1,1)$. For every $\delta>0$ the proposed conclusion is
$$
 |f|\le1,\quad \|f\|_\Box\ge\delta
 \quad\Longrightarrow\quad
 \left|\mathbb E f(X,Y)A(X)B(Y)C(X-Y)e(Q(X,Y))\right|
                                  \ge c(m,\delta)>0 .               \tag{1}
$$
Here $A,B,C$ are unimodular and $Q:G^2\to\mathbb R/\mathbb Z$ can be taken biadditive in the two inputs. Reflection gives the other sign. As in coprime box §2 it suffices to approximate every such $f$ in the norm to any fixed precision by sums of the displayed tests of bounded length and coefficient moduli at most one. A global unary of modulus at most one contracts the norm and a unimodular test preserves it. A phase of degree at most two can be used in place of the biadditive term. Its second difference is a symmetric bicharacter and the rest after subtracting half the diagonal is affine. All nonconstant parts take values in the $m$-torsion of the circle after normalization. Pure terms can be included in the unaries.

We first prove the prime-power case by induction on the exponent, with arbitrary multiplicities of cyclic summands of all smaller orders. Our main extra step is to remove a symmetric matrix by applying the same slice argument **again**, this time in an isotropic direct summand of the lower digits.

## 2. Two details of the slice argument

Here is the form of [coprime box §§2–4](coprime-box.md) that we use. Write coordinates as inner and outer. In a split product these are $x,y\in U$ and $a,b\in V$. A unit-bounded function can also be multiplied by a fixed twist on a larger group projecting onto these coordinates. For the split use below the twist has modulus one and the following property.

* Conditional on every outer cube its alternating product is a scalar times a character of the **five inner cube variables** (independent of any further lifts). The five variables are uniform. The norm in the argument is always the original norm upstairs with the twist retained.

In the initial nonsplit use we have no twist. The inner arguments at the eight corners are then ordinary cube arguments plus individual translations determined by the outer cube. We use the **true** row, column and difference coordinates, the last of which may have its own section correction. In either case assume (1) on the inner group.

First approximate each inner slice separately. Conditional on the outer cube, translate each corner separately in the nonsplit case. In the twisted case distribute the character among the eight corners. This is possible since the two starts and the three increments are integer linear combinations of corner coordinates. Translations and multiplication by characters preserve the individual norms. Thus mixed Cauchy–Schwarz bounds the global error by the maximum slice error even with the twist. For a term of the slice expansions use the unary synchronization of coprime box §3. After the same three differences all linear or quadratic phases disappear, including the character. In the nonsplit case the paired unary arguments are identical as actual axis values in the same section. In particular use the inner coordinate of $X-Y$ on its own fibre over $a-b$. Its deviation from $x-y$ is fixed on each slice. The change $(X,Y)\mapsto(X-Y,-Y)$ permutes the directions and merely translates or reflects inner coordinates. The frozen mesh argument therefore uses an actual common unary on each global axis. Apply the ordinary $U^3$ inverse theorem on $U$ in each energy increment. Pulling off the common unaries costs nothing. This leaves a bounded number of terms with private quadratic polynomials on $U^2$, bounded scalar weights on $V^2$, and the original twist if any.

For clarity, the rank argument also works for an arbitrary finite abelian inner group of odd bounded exponent. For a map to the dual measure rank by $\log_2|\operatorname{im}|$. Rank is subadditive under addition, invariant under duality, and nonincreasing under restriction and pullback. Squaring a quadratic exponential sum bounds its squared modulus by the reciprocal image size of the Hessian. Thus on a positive proportion of outer cubes the joint Hessian has bounded rank whenever the norm being tested is large. The face pullbacks (5) of coprime box are unchanged by translations and characters. The same three independent partner choices, common skew extraction and subtraction (6) apply. A bounded-rank residual homogeneous quadratic is constant on cosets of the kernel of its polar map, so expands in boundedly many characters with coefficients of modulus at most one. A translated pure difference quadratic contributes an additional linear and constant term.

In the split use the common skew phase is a genuine biadditive phase on the quotient and can be removed. In the nonsplit use we **keep** the common skew phase. We obtain private linear terms with their outer weights and any retained twist or skew phase. All extractions here and below remove whole subsets of outer cells with the original weight. If the norm is above a prescribed tolerance, each successful extraction removes at least a fixed positive fraction of the full outer denominator. Repeat on the complement, then distribute the remaining tolerance over the resulting bounded number of terms. Each bound may depend on $m$ and the tolerance. The only required small errors are in the upstairs norm.

## 3. A rectangle obstruction

Use $n=p^\ell$, $L=p^{\ell-1}$, $\ell\ge2$. Suppose $V$ is killed by $L$. At a positive fraction of roots $(a,b)\in V^2$ suppose we have
$$
             P_{ab}=A_a+C_{a-b},\qquad Q_{ab}=B_b+D_{a-b},
             \qquad P_{ab}+Q_{ab}=I_a+J_b                         \tag{2}
$$
with values in $(\mathbb Z/n)^k$. Suppose modulo $p$ we have $P_{ab}=-F(b)$ and $Q_{ab}=H(a)$ on these roots, for homomorphisms $F,H:V\to\mathbb F_p^k$. Then
$$
                     |\operatorname{im}(F+H)|=O_{m,\mathrm{density}}(1).
                                                                         \tag{3}
$$
Indeed, writing $d=a-b$, modulo $p$ we have $C_d-F(d)=-F(a)-A_a$ and $D_d-H(d)=H(b)-B_b$. Each is constant on a positive fraction of the current roots after restriction. For the first, $a,d$ are independent before restriction. Discard values of the left variable of frequency below half the current density, costing at most half the good roots by independence. Pigeonhole one of the boundedly many remaining values. Repeat with $b,d$ on the retained set. Now $R_d=C_d+D_d$ is a sum of a row and a column function modulo $n$, with reduction $(F+H)(d)+c$ modulo $p$.

By abelian homomorphism counting a positive fraction of uniform $a,b,h$ have the entire grid $(a+ih,b+jh)$ in this set for $0\le i,j<L$. On such a grid the increment $R_{d+h}-R_d$ is killed by $L$, by telescoping the identical row increments as in coprime box §5. In $\mathbb Z/n$ this forces the increment to be zero modulo $p$. Hence $(F+H)(h)=0$ frequently, proving (3).

To obtain (2) it suffices that on a positive fraction of outer cubes supported in the desired set, the three alternating face sums vanish for $P$ on $i=0$, $Q$ on $j=0$ and $P+Q$ on $k=0$. These are rectangles in $(a,d),(b,d),(a,b)$ respectively. At each root with conditional probability at least $\nu$ of such cubes each rectangle separately has probability at least $\nu$ over its own independent opposite indices. Freeze the three pairs of indices independently as in coprime box (7)–(8). This gives (2) on a common positive fraction. No simultaneous independence of the original opposite indices is used.

## 4. Top digit and the skew term

Take $G=(\mathbb Z/n)^r\oplus W$ with $LW=0$, $n=p^\ell$, $L=n/p$. The field case and trivial groups supply the base of induction. Let
$$
      V=(\mathbb Z/L)^r\oplus W,\qquad U=\mathbb F_p^r,\qquad
      X=(s(a)+Lx,a_W),\quad Y=(s(b)+Ly,b_W).
$$
Here $a,b\in V$, $s$ lifts just the first summand by least representatives, $x,y\in U$. Use the same convention for the three increments $h,s_0,t$ in $V$. At slot $i,j,k$ denote the outer arguments by $a'=a+ih+kt$, $b'=b+js_0+kt$. For instance the inner row is the usual affine row plus
$$
           (s(a)+i s(h)+k s(t)-s(a'))/L \pmod p .
$$
The true difference coordinate has correction $(s(a)-s(b)-s(a-b))/L$. These are exactly the translations allowed in §2.

After §2 the term to treat, with all linear coefficients written as columns, is
$$
           d_{ab} e_p\left(x^T T y+\alpha_{ab}\cdot x+\beta_{ab}\cdot y\right)
                                                                         \tag{4}
$$
where $T^T=-T$, $|d_{ab}|\le1$ and $e_q(z)=\exp(2\pi i z/q)$. Choose a skew lift $\widetilde T$ modulo $n$. Suppose the norm exceeds $\epsilon$. The quadratic part in the five inner cube variables vanishes identically in the alternating sum, since the homogeneous term is common and the corner translations affect only lower degrees. By orthogonality the linear coefficients vanish on a positive fraction of supported outer cubes. Use the three changes of coprime box §4, changing just the row on $i=0$, just the column on $j=0$ and both together on $k=0$. After multiplying the coefficients by $L$ they give exactly the three face conditions of §3 with
$$
            P_{ab}=L\alpha_{ab}-\widetilde T s(b),\qquad
            Q_{ab}=L\beta_{ab}+\widetilde T s(a) \pmod n.             \tag{5}
$$
Indeed the row change sees $T$ times the column correction. Its affine part in $j,k$ cancels on that face, leaving $-\widetilde T s(b')$. The column change uses the transpose. On $k=0$ each correction depends on only one of $i,j$ and cancels. Thus (3) bounds the image size of $2T$ on $U$. Since $p$ is odd, $T$ has bounded rank. If the norm is small, discard the term. Otherwise Fourier-expand the bounded-rank skew phase on the two inner inputs, leaving only private linear phases with outer weights. This avoids extending a top-digit skew form to a global bicharacter.

## 5. Private linears

For a private linear term of large norm, the linear coefficients of the conditional cube again vanish frequently. The translations change only constants. Use the three ordinary face equations and the freezing in §3, now over the dual $U^*$. On a positive fraction of supported roots we have
$$
   \alpha_{ab}=A_a+C_{a-b},\qquad
   \beta_{ab}=B_b+D_{a-b},\qquad
   C_{a-b}+D_{a-b}=R_{a-b}=I_a+J_b .                                \tag{6}
$$
We need affine agreement of $R$ on many such roots, since constancy as in coprime box §5 can fail.

**Affine agreement.** Keep differences $d$ on which the set in (6) has relative density at least half the initial density, obtaining a positive-density set $S\subset V$ of differences. Every subset $S'\subset S$ of fixed positive ambient density has a positive density of additive parallelograms on which $R$ is affine. Indeed the cells of (6) with $a-b\in S'$ have positive density, hence by Cauchy twice contain a positive fraction of all ordered rectangles. On each rectangle the differences form such a parallelogram, by the last equality of (6). Each ordered parallelogram occurs at most $|V|$ times. All probabilities use independent uniform parameters and allow repeated vertices.

Apply this first with $S'=S$. For a positive fraction of steps $t$ there is a positive-density set $S_t$ of starts $d\in S$ with $d+t\in S$ and $R_{d+t}-R_d$ constant on $S_t$. Indeed the collision probability of the increment with both endpoints supported is at most its largest subprobability atom. Apply the preceding paragraph again to each $S_t$. Extruding the resulting parallelograms by $t$ gives a positive fraction of three-cubes supported in $S$ on which $R$ is affine in the cube bits.

Consequently $1_S(d)e_p(R_d\cdot z)$ on $V\oplus U$ has large ordinary $U^3$ norm. For each fixed $V$ cube the average over the $U$ variables is zero or one by orthogonality, and one on the indicated cubes. Apply [Candela, González-Sánchez and Szegedy, Theorem 1.9](https://arxiv.org/pdf/2311.13899#page=4). The correlating quadratic has a fixed pure $z$ part, a mixed part $\phi(d)\cdot z/p$ for a homomorphism $\phi:V\to U^*$ and a pure $d$ part. The pure $z$ quadratic has bounded rank since some linear twist has bias bounded below. Its Fourier support has bounded size by factoring the homogeneous part through the polar quotient. Thus for one fixed $c$, $R_d=c+\phi(d)$ on a positive fraction of $S$, with the sign of $\phi$ chosen appropriately. These differences carry a positive fraction of all good roots by construction.

On those roots the first two equations of (6) give a row unary, a column unary and a true difference unary, times $e_p(\phi(a)\cdot y)$ and an outer weight. To see this, write the linear expression as
$$
      A_a\cdot x+(B_b+c-\phi(b))\cdot y+
                  C_{a-b}\cdot(x-y)+\phi(a)\cdot y .
$$
The difference correction goes into the outer weight. Extract and repeat. All homomorphisms to $U^*$ factor through $V/pV$. In matrix notation the outstanding term is
$$
                   d(a,b)e_p\left(\bar a^T S y+\psi(a_W)\cdot y\right), \tag{7}
$$
where $\bar a$ denotes the reduction of $s(a)$ modulo $p$ and $\psi:W\to U^*$ is additive. We can assume $S$ symmetric. In fact the global phase $e_n(X_0^T M Y_0)$ on the first summand has top-digit coefficients $M\bar b,M^T\bar a$ modulo $p$. Modulo the same row, column and difference unaries and an outer weight, this contributes $\bar a^T(M-M^T)y$. Subtract the skew part using division by two.

## 6. The second slice

Choose any direct decomposition of the first $r$ coordinates into $A,B$ in which $S_{AA}=0$ modulo $p$. A basis change made simultaneously on $X_0,Y_0$ is legitimate. Lift the basis matrix to an invertible matrix modulo $n$. The new top digits transform by the reduced matrix with an additive correction depending only on the lower digits, absorbed in $d$. Put $K=S_{AB}$ and use an arbitrary lift of $K$ modulo $n$. Write $a=(a_A,a')$ with $a'=(a_B,a_W)$ and similarly for $b$. Write $\widetilde\psi_A$ for any lift of the $A$ coordinates of $\psi$ as a function of $a_W$.

Divide (7) by the global phase $e_n(X_A^T K Y_B)$. Its top terms are $\bar a_A^T K y_B+x_A^T K\bar b_B$. Symmetry gives the surviving mixed terms
$$
     \left(K\bar a_B+\psi_A(a_W)\right)\cdot y_A
                            -x_A^T K\bar b_B .
$$
Thus the quotient has exactly the form
$$
       d'(a,b)\,R(X',Y')\,
       e_n\big( u(a')\cdot Y_A-X_A\cdot v(b')\big),\qquad
       u(a')=K s(a_B)+\widetilde\psi_A(a_W),\quad
       v(b')=K s(b_B),                                                \tag{8}
$$
where $X',Y'$ denote full inputs off $A$, $|R|=1$, and $|d'|\le1$. All terms involving lower digits only are included in $d'$. The reductions of $u,v$ modulo $p$ are homomorphisms. No lift of $\psi_A$ to a homomorphism modulo $n$ is required.

Now treat $a_A,b_A\in U_1=(\mathbb Z/L)^{|A|}$ as the **inner** variables, with outer group $V'=(\mathbb Z/L)^{|B|}\oplus W$. The last two factors of (8) are a fixed twist. Conditional on the entire complementary cube, the alternating product of this twist is a scalar times a character of the five $U_1$ variables. Indeed the exponent in the last factor is linear in the five full variables on $A$. Modulo $p$ each summand is a polynomial of degree at most two in the three bits because $u,v$ reduce to homomorphisms. The alternating sum modulo $p$ is therefore zero for all values of the variables. Each coefficient modulo $n$ is divisible by $p$, proving exactly the character property. The complementary higher digits only affect the scalar from $R$.

Apply §2 to $d'$ with this twist, invoking induction for $U_1$. The common skew form on $U_1$ is now a global phase, as the $A$ lower digits are a quotient. Any remaining large term has private linear characters $e_L(\alpha_{a'b'}\cdot a_A+\beta_{a'b'}\cdot b_A)$, outer weights and the twist. For its alternating product, orthogonality on the five full $A$ variables implies the three face equations of §3 for
$$
               P=p\alpha_{a'b'}-v(b'),\qquad Q=p\beta_{a'b'}+u(a')
                                  \pmod n.                           \tag{9}
$$
In this step the multiplier is $p$, since $e_L=e_n(p\,\cdot)$. It need not equal $L$ in (5). By (3) the map
$$
                  a'\longmapsto 2K\bar a_B+\psi_A(a_W)               \tag{10}
$$
has bounded image. If the starting norm in (7) is bounded below, at least one such large linear term occurs by the triangle inequality and bounded approximation lengths, with bounds independent of the chosen summand.

Take $A$ to be a totally isotropic subspace of a nondegenerate part of $S$ of dimension at least $\lfloor(\operatorname{rk}S-1)/2\rfloor$ (use zero for rank zero). Such a subspace exists by splitting hyperbolic planes. In a diagonal ternary nonsingular subform $ax^2+by^2+cz^2$, the two sets $a\{x^2\}$ and $-c-b\{y^2\}$ each have size $(p+1)/2$, hence intersect. Pair a nonzero isotropic vector with a vector evaluating to one and adjust the latter by a multiple of the former to make it isotropic. Continue on the orthogonal complement. With any complement $B$ of $A$ in the full space, the block $K$ has full row rank, by nondegeneracy on the chosen part and $S_{AA}=0$. Thus (10) bounds the rank of $S$. Next take $A$ to be the whole radical of $S$, so $K=0$. This bounds the projection of $\psi$ onto the dual of the radical, and therefore its total rank since the complementary dimension is bounded. Trivial summands give the corresponding bounds directly.

This proves that a term (7) above the chosen tolerance has both matrices of bounded rank. Otherwise discard it. Fourier-expand the bounded-rank term using boundedly many characters of the linear coordinates of $\bar a,a_W$ and $y$. These are unaries of $X$ or $Y$, regardless of whether the digit maps are homomorphisms. For the remaining weight on $V^2$ use induction. Its norm upstairs equals its quotient norm. This completes the prime-power induction.

## 7. Other primes and scope

Peel one full primary summand $U$ at a time, with $V$ the product of the other prime parts. Apply the split argument of §2 without twist, now using the prime-power result. In (6) values lie in $U^*$. The cyclic grid argument of coprime box §5 gives a constant $R$ on a positive fraction, since $\exp V$ acts invertibly on $U^*$. Induct on the remaining primary summands for the outer weight. This proves (1) at fixed odd exponent, subject to the cited inputs and the hand arguments. The ordinary $U^3$ result used throughout already covers bounded torsion. Our additional argument concerns the three specified directions. It gives no quantitative uniformity for unbounded torsion.

For the cyclic grid step the precise deduction from the partite removal lemma is recalled in [central sampling §2](../central-sampling.md). The shifts $(ih,jh)$ are homomorphisms from $V$ to $V^2$ and the list length is bounded by the fixed exponent squared.

This is an inverse result. It does not by itself transfer the squarefree chart theorem to central prime powers. The new requirements there include a common restriction preserving the selected readings and suitable finite patterns at the higher modulus.

## 8. Finite tests

[Checker](check_power_box.py), seed 11571156. It tested $p=3,5,7$ and $\ell=2,3,4$ in all nine combinations. The first face pullbacks passed 13,500 comparisons, the second passed 6,750, the splitting identity of (8) passed 18,000 and the descent of the cube character to the lower digits passed 11,250. Ignoring the first carries failed 3,049 times. Changing the sign on $X_A\cdot v$ failed 15,712 times. Using $L$ in place of $p$ in (9) failed 4,250 times, all at $\ell>2$. These are algebra checks. They do not verify the density extraction, inverse inputs or limiting norm estimates.
