# Arbitrary exponent in the projected group of a class-two square problem

[PROOF mod LIT, provisional, independent review requested.] This extends the BES session's [horizontal squares](../horizontal-squares.md) and [horizontal lifts §1](../horizontal-lifts.md). The new ingredient is a finite integer grid argument. All inverse results are still used on vector spaces at a single fixed prime. The four central analytic inputs are specified in §2. No effectiveness or priority claim.

## 1. Statement

Fix an odd prime $p$. Let $G$ be any finite group of class at most two with $G'$ of exponent dividing $p$. There is **no bound on the exponent of $G$**. With the convention $xy^{-1}$ for the symbol, let $\mathcal T$ average over independent uniform $x,y,g$ with ordered slots
$$
                     (x,y),(xg,yg),(xg,y),(x,yg).
$$
Allow a fixed number $q$ of nonnegative weights $f_l$ with $f=\sum_l f_l\le1$. Then
$$
    \sum_l\mathcal T(f_l,f_l,f,f)=o(1)
      \quad\Longrightarrow\quad
      \limsup \mathbb E f\le\lambda_p^\infty <\frac1{2p-1}.           \tag{1}
$$
The BES session checked the formal grids and the linear changes of §§3–6 in [primitive pivots §5](../horizontal-primitive-pivots.md). This is a partial hand review. The strict upper estimate is [horizontal match (24)](horizontal-match.md). The first inequality is sharp as a threshold over this class by the lower example of [horizontal squares (3)](../horizontal-squares.md). That example already has exponent $p$. The same statement with $q=1$ suffices for arbitrary marks and for the largest colour. The bounded refinement allows the two matched ends to encode actual symbols inside projected ones.

First work on the following possibly redundant cover. Write $V$ for an arbitrary finite abelian $p$-group and $Z$ for an $\mathbb F_p$-space. Let $B:V\times V\to Z$ be alternating biadditive. Use
$$
        (i,u)(j,v)=(i+j,u+v+B(i,j)).
$$
The cocycle factors through $V/pV$ in each variable. On this cover we prove the stronger bound
$$
   \mathbb E_{i,j}\sup_{T_{ij}}
   \left(\mathbb E_{u,v}(f(i,u;j,v)-\lambda_p^\infty)T_{ij}(u,v)\right)_+=o(1).
                                                                    \tag{2}
$$
Each $[0,1]$-valued test may use boundedly many finite colours (of bounded palette) of each of $u,v,u-v-B(i,j)$ and boundedly many quadratics on $Z^2$, with arbitrary private choices at each projected cell. The complexity is fixed in (2). The projection in this formulation need not be the quotient by the full centre. Section 9 explains the cover and products.

## 2. Inputs and reduction to a finite test

We use [density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2) (DHJ) repeatedly. A positive-density subset of $\mathcal A^k$ for fixed finite alphabet $\mathcal A$ contains, for large $k$, a word with a common variable in a nonempty subset of positions and all possible substitutions allowed. To obtain $\ell$ independent letters repeated at the same blocks, group coordinates into blocks of length $\ell$ and use the alphabet $\mathcal A^\ell$, fixing any leftover coordinates by averaging. This works for each fixed $\ell$, so $\ell$ can tend to infinity sufficiently slowly along a sequence.

The following inputs use only the **central** alphabet.

1. For a positive-density set $S\subset W^2$ and a fixed list of homomorphisms $L_i:D\to W^2$ with $D,W$ finite abelian, a uniform start $w$ and independent uniform $t$ satisfy $w+L_i(t)\in S$ simultaneously with probability bounded below in terms of the density and list size. See [central sampling (3)](../central-sampling.md), from [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6).
2. The ordinary $U^3$ inverse theorem over $\mathbb F_p$ and its bounded quadratic-factor approximation consequence, [central sampling (4)](../central-sampling.md), from [Tao–Ziegler, Theorem 1.11](https://arxiv.org/pdf/1101.1469#page=4).
3. The plus box inverse theorem over $\mathbb F_p$, by reflection of the second coordinate in [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2), a preprint input. This gives the coarse and fine factors of [central cap §3](../central-cap.md). Its proof chain has not been audited here.
4. The central sampling protections, common atom expansion and single-residual estimates of [central sampling §§3–5](../central-sampling.md), [private central tests §§3–5](../central-private.md) and [horizontal squares §§4–5](../horizontal-squares.md). We detail their use below. We do not assume any chart count or replacement on the projected $p$-group.

Take a finite graph $J$ with vertex data $r_i\in\mathbb F_p^m,b_i\in\bigwedge^2\mathbb F_p^m$ as in [horizontal squares §2](../horizontal-squares.md). Thus $b_j-b_i=r_i\wedge r_j$ on edges, and the differences $r_j-r_i$ for neighbours of any one $i$ are linearly independent. Use a graph with at least one edge. Write $s=|J|$, $e=|E(J)|$, $a=s+2e$, $\sigma=\alpha(J)/s$. By (5) there, it suffices to prove (2) at each such $\sigma$ in place of $\lambda_p^\infty$. Only this finite graph is fixed during the argument.

## 3. Formal boxes and marked squares

Put $I_M=[-M,M]\cap\mathbb Z$. A projected chart of width $M$ and dimension $k$ has formal rows and columns $R,C\in I_M^k$ and projected values
$$
             i=i_0+\phi R,\qquad j=j_0+\phi C
$$
for a homomorphism $\phi:\mathbb Z^k\to V$. Formal projected labels are $R-C$. The central inputs range over a subspace $W\le Z$ with
$$
 B(i_0,\phi\mathbb Z^k),\ B(j_0,\phi\mathbb Z^k),\
                    B(\phi\mathbb Z^k,\phi\mathbb Z^k)\subset W.   \tag{3}
$$
The central label therefore ranges over the single coset $W-B(i_0,j_0)$. Formal indices may have coincident images. Partition data can be indexed by the formal indices. Identical formal arguments always give identical actual projected arguments.

A formal square has starts $R,C$ and common difference $h$ with both endpoints in the box. Call it primitive when $h\bmod p\ne0$. At each such square take the actual count of the left side in (1) with these projected inputs and projected step $\phi h$, averaging the three central variables independently in $W$. We require the **maximum** of these nonnegative conditional counts to be $o(1)$.

Suppose (2) fails at $\sigma$. There are a fixed $\eta>0$ and positive fraction of projected cells supporting indicator tests of excess at least $\eta$, by taking superlevel sets. Choose the factors and models in §8 on these cells. For any fixed initial width there are charts of dimension tending to infinity with $W=Z$, a positive fraction of these active cells and the required maximum bound. Indeed first fix $k$. Draw $i_0,j_0$ and the $k$ images of the basis independently uniformly on $V$. At any fixed primitive square one coefficient of $h$ is a unit on the abelian $p$-group. Thus the projected step is uniform and independent of the two uniform starts. Each conditional count has expectation $o(1)$. There are only finitely many formal squares. The expected active fraction is bounded below, so we can have both properties simultaneously. Increase $k$ slowly. This is the only use of uniform projected sampling on $V$.

A restriction copying the new rows and columns into a nonempty common list of variable coordinate blocks, with arbitrary fixed translates and a common integer multiplier prime to $p$, preserves primitivity. Restricting $W$ by codimension $L$ costs at most $p^{3L}$ in the maximum bound, by nonnegativity. Whenever the new dimension enters $L$, first fix that dimension and then increase it slowly enough to retain the bound. There is no uniform comparison of arbitrary rational steps on the ambient group.

## 4. A grid with simultaneous invariance

At the start of a pass assume the dimension tends to infinity, the width is fixed and there is a positive active fraction. Each active cell has a bounded list of central polynomials of degree at most two. We also protect the means of a bounded list of bounded central observables on fixed powers of $W$, specified separately at each active cell. Fix a desired dimension $\ell$ for now. We can restrict the chart to the **same width**, dimension $\ell$, all cells active, and central space $W'\le W$ satisfying the following properties. Put $D$ for the new direction map into $V$ and
$$
  K=\operatorname{span}\{B(i,D_r),B(j,D_r),B(D_r,D_t):1\le r,t\le\ell\},
       \qquad D_r=D e_r .
$$
This space is constant across the new grid. We have $K\le W'$, condition (3) on the new chart, and
$$
       Q(z+w)=Q(z)\quad(z\in(W')^2,\ w\in K^2)                     \tag{4}
$$
at every new cell for all its listed polynomials. Observables in label coordinates are pulled back using that cell's natural offset $-B(i,j)$.

If there are at most $b_0$ polynomials per cell take $L=4(2M+1)^{2\ell}b_0(2\ell+\ell^2)$. Use [central sampling (5)](../central-sampling.md) on $W$ to fix a finite list of samples protecting the means to any desired tolerance on **all** superspaces of their span in $W$ of codimension at most $L$, still on a positive fraction of the active cells. This follows by Parseval and averaging over the cells. The sample length can depend on $L$.

At each retained cell the conditions (4) at zero and the individual samples on either axis, for all formal linear combinations of the generators of $K^2$, are equations $\psi(h)=0$ for a finite list of degree-at-most-four polynomials in $h\in(\mathbb F_p^k)^\ell$ with $\psi(0)=0$. Indeed the directions in these generators arise by composing $\phi$ with the proposed copying matrix, and inside $B$ only reductions modulo $p$ matter. Adjoin four independent uniform auxiliary matrices $T_1,\ldots,T_4$ of the same shape as $h$. Record the values of all these polynomials at all nonempty subset sums of the matrices. Some fixed code occurs on positive joint density, since the list size for fixed $\ell$ is independent of $k$.

Apply blocked DHJ to the joint alphabet of the two projected coordinates and the four rows of auxiliary matrices per coordinate, using blocks of length $\ell$. On variable blocks copy arbitrary row and column vectors in $I_M^\ell$. Let $h$ be the matrix copying the identity to each variable block and zero elsewhere. For each fixed new cell, the same code holds with any subset of the four auxiliary matrices toggled from $T_r$ to $T_r+h$, by using arbitrary variable letters for those entries. Hence $\Delta_h\psi$ vanishes at all nonempty subset sums. Its fourth mixed difference is zero, so it vanishes also at zero. This proves the equations for these directions, including at three.

Cut $W$ by the polar forms of the listed polynomials against each generator in either axis, separately on both free axes, over every new cell. The codimension is at most $L$, the sample span and $K$ remain, and polarization proves (4). The protected means thus apply on $W'$. Let the tolerance decrease slowly and $\ell$ increase slowly as in §3. Every new cell now has the required data, including the $o(1)$ maximum and the mean protections. In particular any earlier bounded list of observables can be protected through a fixed finite number of passes.

## 5. A fixed finite family of projected graphs

Suppose on every new cell an indicator model $H$ has central mean at least $d-o(1)$ for some fixed $d>0$. It is the truth table of private unary colours and private quadratic values of bounded complexity. In the ideal version replace the label offset by the single offset at the new origin. Section 7 explains how to protect its mean at least $d/2$. This section gives a common lower bound independent of the model complexity and all chart widths.

Use the integer representatives $\widetilde r_i\in[0,p-1]^m$. For a fixed sufficiently large $h_0$, take the finite set of pairs of integer vectors
$$
     \mathcal S=([-p,p]^m\times[-p,p]^m)^{h_0}
$$
where integer intervals are understood. Let $t=mh_0$. Take all combinatorial lines in this alphabet. A line gives vectors
$$
           R_i^*=R_0+E\widetilde r_i,\qquad
           C_j^*=C_0-E\widetilde r_j                                      \tag{5}
$$
where $E$ repeats the input on the nonempty variable blocks and is zero elsewhere, and $R_0,C_0$ are zero on those blocks. The required pairs are $(R_i^*,C_j^*)$ for $i=j$ and both orientations of every edge. Every subset of $\mathcal S$ of density at least $d/4$ contains all these positions for some line by DHJ. Denote the number of lines by $P$.

Take random integer parameters $A,D_0,L$ with one row per coordinate of the new dimension $\ell$, independently uniform in $I_B^{2+t}$. Here $A,D_0$ are vectors and $L$ has $t$ columns. In this section the width parameter $B$ of the randomization is a positive integer, distinct from the cocycle $B(\cdot,\cdot)$. Require $M\ge(1+tp)B$. All positions
$$
                A+LR,\quad D_0+LC,\qquad (R,C)\in\mathcal S
$$
then lie in the new box. With probability $1-o(1)$ the matrix $L$ is injective modulo $p$, since every nonzero vector modulo $p$ has positive probability of giving a nonzero dot product with a random row, and $t$ is fixed. On this event every edge in every line has primitive projected step. We may work with the unrestricted product law and discard failures at the end.

For **each** parameter choice and a common uniform central pair $(u,v)$, the set of positions where the ideal model accepts has expected density at least $d/2$ in $\mathcal S$. A fraction at least $d/4$ of these central pairs give density at least $d/4$. Some line therefore has a common intersection of all its ideal central sets of measure at least $d/(4P)$. On that intersection apply the abelian input of §2 with the $a$ shifts $(t_i,-t_j)$ and independent uniform $t_1,\ldots,t_s$ in $W'$. The ideal graph count at this line is at least a constant $\beta'>0$ depending only on $d,p,J$ and the fixed representation of $J$. Taking the **uniform average** over the lines, the ideal count is at least $\beta=\beta'/P$. This argument needs no colouring chosen consistently across the parameter choices. It does not give a lower bound for every line.

For clarity, the actual graph on a given line is realized as follows. Its formal row and column vectors are $A+LR_i^*,D_0+LC_j^*$. Call the projected origins at $A+LR_0,D_0+LC_0$ respectively $a_0,c_0\in V$. Let $\psi:\mathbb Z^m\to V$ be the new projected direction map composed with $LE$. Put $d_i=\psi\widetilde r_i$. Define $e_i\in W'$ by applying to $b_i$ the alternating map induced by $(r,r')\mapsto B(\psi\widetilde r,\psi\widetilde r')$. This is well defined modulo $p$ even though $\psi$ need not descend to $\mathbb F_p^m$. Take independent uniform $u,v,t_1,\ldots,t_s\in W'$ and use
$$
 X_i=(a_0+d_i,u+t_i+B(a_0,d_i)),\qquad
 Y_i=(c_0-d_i,v-t_i+2e_i-B(c_0,d_i)).                              \tag{6}
$$
Every displayed central correction lies in $K$ from §4, since both origins lie on that grid. The formal row difference and reversed column difference at $ij$ coincide as integer vectors. The equation $e_j-e_i=B(d_i,d_j)$ proves equality of the actual symbols at $(X_i,Y_j),(X_j,Y_i)$ as in [horizontal squares (6)](../horizontal-squares.md). For example after removing the two common left translates, $(-d_j,-t_j+2e_j)$ equals $(-d_i,-t_i+2e_i)$ times the inverse row step. The central part of that step is uniform by $t_j-t_i$, and the two starts are independent uniforms conditional on it by $u,v$. Thus the conditional true square count at each such edge is covered by §3 if $L$ is injective modulo $p$. No uniformity of the *projected* square law is needed here.

## 6. Freezing all other occurrences on one argument

The following replaces the independence of partner lists in [horizontal squares §4](../horizontal-squares.md). Keep a line, a particular occurrence of a unary function on one cell, and all its partners using that form. A partner is another occurrence on the same formal central form, even when the actual private unary functions differ. Assume a set of parameters $(A,D_0,L)$ of probability bounded below is successful for a fixed replacement involving that occurrence. Let $M_+$ be the desired width after this pass.

We construct integer changes to **one coordinate row** of $(A,D_0,L)$, linear in integer variables $I,J_0$, shifting the designated projected cell by
$$
                     (\Delta R,\Delta C)=(cI,cJ_0)
$$
with $p\nmid c$. All its partner cells change by functions only of the designated axis coordinate, namely $I$ for a row, $J_0$ for a column and $I-J_0$ for a label.

* At a row $i$ the relevant column vectors $C_j^*$ for $j=i$ or $j\sim i$ are affinely independent modulo $p$ by (5) and the graph hypothesis. Choose an integer affine functional $z\mapsto d+\ell_0 z$ on them giving $c$ at the designated column and zero at all others. Use a nonsingular minor modulo $p$ of the augmented rows $(1,C_j^*)$ and its integer adjugate. Take $\Delta D_0=dJ_0$, $\Delta L=\ell_0 J_0$ and $\Delta A=cI-\Delta L R_i^*$. All partner columns are fixed. The column case exchanges the two axes.
* At a matched label use the designated position $(i,j)$ and its partner $(j,i)$. The vector $v_0=R_j^*-R_i^*=C_i^*-C_j^*$ is nonzero modulo $p$. Choose $\ell_0 v_0=c$ prime to $p$ and take $\Delta L=-J_0\ell_0$, $\Delta A=cI-\Delta L R_i^*$, $\Delta D_0=cJ_0-\Delta L C_j^*$. The partner moves by $(c(I-J_0),0)$. A diagonal label has no partner, and one may take $\Delta L=0,c=1$ there.

The parameter width $B$ can be chosen in advance to contain all these changes for $I,J_0\in I_{M_+}$ since the list of lines and occurrences is finite and fixed. Use blocked DHJ on the successful subset of the product alphabet $I_B^{2+t}$, with block length $k_+$ growing sufficiently slowly. In every variable block substitute the corresponding lists of changes themselves, taking zero as the origin on those blocks. In the other blocks keep the fixed letters of the line. This gives a chart on $I_{M_+}^{k_+}$ of designated cells with common multiplier $c$ on the copied directions. Every cell succeeds. For each value of its formal axis the entire list of partner cells is now fixed, including for all pairs with the same formal difference in the label case. Condition (3) and primitivity are inherited by this chart. The central domain is unchanged at this step.

The partner functions here are the original functions or their **old** structured approximations on the current central domain. For a common label they are evaluated on one actual coset. In either the ideal or actual law there is just a common translation in the argument of a repeated form. Taking the $U^3$ norm removes that translation. Thus no dependence on the discarded parameters survives in the partner product. This last assertion concerns a single fixed replacement and a fixed choice of actual or ideal law.

## 7. The chart iteration

Here we prove that for indicators $H$ as in §5 of mean at least $d$ on the initial active cells, some resulting chart has actual graph average $\ge\beta/4$ under (6), averaged over uniform lines, independent integer parameters and central inputs. We retain the conditional maximum from §3 and any fixed bounded list of original central observables to $o(1)$ on every final cell. The lower bound $\beta$ of §5 precedes all complexity choices.

On each cell write $H$ as a sum of at most $b$ terms by expanding its truth table. Each term is the product of three private unary indicators at the row, column and label and a private indicator of quadratic values. The last factor has an expansion into phases with absolute coefficient sum at most one. Pad the expansion if necessary. Track a common partition per formal axis value on its current central domain, and private lists of quadratics for each of the $3b$ unary occurrences per cell. Write $g^*$ for the conditional mean of a unary $g$ on the join of the relevant partition and its private list. The energy at the cell is the sum of the $3b$ squared norms of these means. Start with trivial partitions and lower bound zero. Only a common lower bound for all currently active cells is tracked. All partition sizes are bounded at each fixed pass.

First use §4. Include the original private tests and quadratic lists. For common partition atoms include quadratics approximating those atoms by input 2 of §2 on their present domains. For labels use the current cell's natural offset in each polynomial. Protect atom masses, integrals of the unaries on the joined atoms, and the eighth powers of the $U^3$ residual norms via their cube observables as in [private central tests §§3–4](../central-private.md). Protect also the original model and the required external observables. Thus recomputing each old conditional mean on the smaller domain changes its restriction by $o(1)$ in $L^2$, and the energy decreases by at most $o(1)$. For an atom of mass $q_0$ and unary integral $m_0$, the energy term $|m_0|^2/q_0$ and the squared discrepancy term $|m_0-q_0 g^*|^2/q_0$ extend uniformly continuously to zero mass for $|m_0|\le q_0$ and $|g^*|\le1$. This avoids a minimum-atom condition.

For the single-cell comparison with the ideal offset include temporary quadratic approximants to the original unary indicators as well, with the corresponding cube protections. Smoothing each of these three factors has arbitrarily small error by the three-difference estimate of [central sampling §5](../central-sampling.md). The smoothed integrands coincide by (4), since offset differences within the grid lie in $K$. This gives the required ideal cell mean at least $d/2$. These temporary approximants do not enter the energy.

In both the actual and ideal graph averages replace each of the $3a$ unary occurrences by its old $g^*$ one at a time in each of at most $b^a$ summands. After all replacements the resulting two averages differ by at most $\beta/8$ with suitable choices in §4. Indeed expand the joined atoms and keep the private polynomial constraints. In the central variables $w=(u+v)/2,z_i=(u-v)/2+t_i$ the distinct forms, up to fixed translations, are
$$
                     w+z_i,\quad w-z_i,\quad 2z_i,\quad z_i+z_j
                           \quad(ij\in E(J)).
$$
The variables are independent uniform on $W'$. Repeated forms correspond to the same formal axis and identical arguments within each law by (5)–(6). Hence common atom indicators collapse to a single atom or zero. The directions in [horizontal squares §4](../horizontal-squares.md) control the smoothed atom errors at these forms. More explicitly, for a row use the unit directions of $w$ and $z_i$ and their sum, with a sign change for a column. For $2z_i$ use the unit direction of $z_i$ and the two directions with $z_i=1,z_j=-1$ for every $j\ne i$, and $w=\pm1$. For $z_i+z_j$ take the two distinct unit directions at $i,j$, repeating one. Each other form is killed at least once, and three differences eliminate the phases. After smoothing, (4) gives pointwise agreement. The atom expansion length is bounded before choosing these smoothing accuracies. Their quadratic counts precede the codimension cut. All corrections to unary inputs are translated inside the restricted central domain.

If the actual count is below $\beta/4$, at least one replacement in one law has discrepancy bounded below at a **fixed** line and summand on a positive fraction of the integer parameters. Indeed the ideal average is at least $\beta$ and the fully replaced averages differ by at most $\beta/8$. Before expanding any $g^*$, a replacement integrand has modulus at most one. Thus we can require conditional discrepancy above $\tau=\beta/(100a b^a)$ there, choosing the occurrence, line and law by finite averaging. The same three directions applied before expanding the conditional means give
$$
                    \|(g-g^*)Q\|_{U^3(W')}>\tau ,                  \tag{7}
$$
where $Q$ is the product of the other unary occurrences on the same form, each original or already replaced. Only the original private quadratic-value constraints are expanded, at total absolute cost at most one. Translations on the common central domain do not change this norm.

Use §6 on the successful cells. On the resulting chart the partner product is a single fixed bounded function for each new formal axis value of the designated type. By input 2 there is a quadratic phase detecting (7) with correlation $\ge\lambda_0>0$ depending only on $p,\tau$ (allow the factor two in the residual bound). Recomputing the old conditional mean costs $o(1)$ in that correlation. Add this phase's polynomial to the private list and a mesh of $Q$ of accuracy $\lambda_0/4$ to the common partition, using representatives of modulus at most one. The new measurable test has correlation at least $\lambda_0/4$ with the recomputed residual. Orthogonal projection increases the designated squared norm by at least $\lambda_0^2/16$. Other recomputed energies do not decrease. Inherited partitions are well defined since each new row, column or difference label corresponds to one earlier formal axis value. All surviving cells are active with a common lower bound increased by $\lambda_0^2/32$.

At most $1+\lceil96 b/\lambda_0^2\rceil$ failures are possible. The widths can therefore be specified **before** the initial sampling. Start from a terminal width one and work backwards through that many passes, taking $B$ large enough for §6 at the next width and $M\ge(1+tp)B$. Neither $\beta$ nor $\lambda_0$ depends on any width. During each pass choose dimensions sufficiently slowly in the two DHJ steps. For a fixed output dimension all alphabet sizes, codimension losses, lists and tolerances are fixed before requiring the earlier dimension to be large. At a failed comparison the active fraction needed for §6 is for a product law on the parameter alphabet, before selecting any successful subgrid. No uniform conditional distribution of partners given the designated cell is asserted. This proves the chart claim.

## 8. The relative bound

We spell out the dependence on the refinement $q$ in (1). At each eligible cell include the excess test in a finite partition. Obtain nested coarse and fine conditional means $M_l,N_l$ of all $f_l$ by [central cap §3](../central-cap.md), refining for all colours at once. Write $M=\sum M_l,N=\sum N_l$ here, separately from the box width. Require
$$
      \|M_l-N_l\|_2\le\omega,\qquad
                  \|f_l-N_l\|_{\Box,+}\le\tau_1(b) .
$$
Here $b$ bounds the truth table expansion of any coarse union and the complexity is uniformly finite for fixed $\omega>0$ and prescribed positive function $\tau_1$. The sum of the projection energies is bounded by $q$. On the event $M\ge\sigma+\eta/2$, of probability at least $\eta/2$ by the excess and the conditional expectation identity, one $M_l$ is at least $\sigma/q$. Choose one such colour on a subevent of probability $\ge d=\eta/(2q)$ per cell and retain a positive fraction of cells with the same colour $l_0$. Use the indicator $H$ of that coarse subevent. All complexity bounds can be made the same by finite pigeonholing the coarse size parameter. The choice of $\beta$ from §5 uses $d,p,J$ only.

Apply §§3–7 preserving the squared distances and the plus cube averages as central observables on all resulting cells. Thus the same bounds hold with additive $o(1)$ in the norms. Use the actual graph on this final chart, put $D$ equal to the product of the $a$ indicators $H$ in (6), and write $f_i=f(X_i,Y_i)$. For an edge $ij$, use the two matched ends of that square. With probability $1-o(1)$ its formal step is primitive. By §3 and (6) the integral with $f_{l_0}$ on both matched ends and $f$ on both crosses is $o(1)$. Each matched replacement costs $\omega+\tau_1(b)+o(1)$ by the central plus norm bound of [central cap §2](../central-cap.md). Since $M_{l_0}\ge(\sigma/q)H$, positivity gives
$$
                  \mathbb E D f_i f_j\le
                        2(q/\sigma)^2(\omega+\tau_1(b))+o(1).
$$
For each vertex the single residual estimate of [horizontal squares §5](../horizontal-squares.md), conditional on **all** projected data, gives
$$
            \mathbb E D f_i\ge(\sigma+\eta/2)\mathbb E D
                            -q(\omega+b^a\tau_1(b))-o(1).
$$
Here the tested vertex is a diagonal position in (6). The estimate expands $D$ into at most $b^a$ terms of bounded total phase weight per term. The $L^2$ error uses a single uniform central marginal. Choose $\omega$ and then $\tau_1(b)$ so that
$$
   sq(\omega+b^a\tau_1(b))+2e(q/\sigma)^2(\omega+\tau_1(b))
                                < s\eta\beta/8\quad\text{for all }b.
$$
This is impossible by $\mathbb E D\ge\beta/4$ and the pointwise inequality
$\sum_i f_i-\sum_{ij\in E(J)} f_i f_j\le\alpha(J)$, multiplied by $D$. The latter inequality follows by independently rounding the vertex weights and deleting at most one vertex for each retained edge. This proves (2).

## 9. Back to finite groups and other factors

For a finite $p$-group $G$ as in §1 put $Z=G'$ and give its underlying set the abelian operation $x+y=xy[x,y]^{-1/2}$, with $[x,y]=xyx^{-1}y^{-1}$. The half power is in $Z$. Biadditivity of central commutators gives associativity, and swapping the arguments gives commutativity. This is a finite abelian $p$-group $V$. Put $B(x,y)=[x,y]^{1/2}$ in additive central notation. Then $(x,u)\mapsto x+u$ is a surjective homomorphism from the cover in §1 to $G$. No vector-space splitting of $G'$ is needed. Pullback preserves all the means and square averages. In particular (2) with $T=1$ proves (1).

More generally suppose an ambient group $D$ is the product $HK$ of subgroups where $K$ satisfies (1) uniformly in the sequence and $H$ satisfies the full uniform positive-density estimate of [product steps (2)](product-steps.md). Use independent uniform $h,k$ to sample the step $hk$ since each element has $|H\cap K|$ preimages. For each of the $q$ summands in (1) replace $h$ by identity using [product steps §2](product-steps.md), conditioning on $k$ first. To put the four tests in the convention of that lemma interchange the two columns by starting the column at $yhk$, which remains uniform conditional on the step. The comparison for weights follows by thresholding at a small fixed positive level if the replacement average stays positive. Thus vanishing for $D$ implies vanishing with step uniform in $K$. Partition the two starts into left cosets of $K$. On each pair of cosets use (1) on the induced marks. If the total mean exceeded $\lambda_p^\infty$ by fixed slack, a positive fraction of coset pairs would do so with half that slack, and some such pair would have vanishing count. This proves (1) on $D$. No commutation or normality is required.

In particular for a general finite class-at-most-two group as in §1 the product of the Sylow subgroups away from $p$ is abelian, and the Sylow $p$-subgroup is as above. This proves (1) in full. Arbitrary abelian factors can also be handled by the same comparison. Other examples are products with the families of [product steps §§3–5](product-steps.md), using their own inputs, and quotients by pullback.

For a fixed $p$ a mark of density at least $1/(2p-1)$ therefore has a uniform positive normalized count. A sequence violating uniformity would contradict the strict bound. At growing orders subtracting the identity step and dividing by bounded multiplicity gives a cubic number of distinct four-cell sets on at most seven vertices. Step involutions can give six vertices in the larger product class. The result concerns one specified pivot. It makes no claim at growing primes, for non-elementary derived $p$-groups, or for arbitrary partial Latin squares without further hypotheses.

## 10. Explicit partial-colouring and link applications

Let $\theta_p=1/(2p-1)-1/(80p^3)$, using the further scalar check in [horizontal margin](../horizontal-margin.md). If $c$ colours cover a fraction at least $c\theta_p$ of a table covered by (1), including the product case, some one colour has cubic many four-sets using the specified pivot. In particular at $c=2p-1$ one may omit a fraction $(2p-1)/(80p^3)$. For three and five the separate trials of [horizontal match §12](horizontal-match.md) permit respectively five colours with $0.91\%$ omitted and nine colours with $0.091\%$ omitted. These are sufficient omissions. There is no optimality claim. Neither this nor (1) counts a sum of contributions from different colours as a monochromatic witness.

The aligned Latin criterion of [horizontal lifts §§2,4](../horizontal-lifts.md) extends to the cover of §1 with the same test family in (2). In the original group and the products of §9 one may at least use products of row and column weights. In fact their restrictions to any coset pair are still such products. They are permitted on the cover by binning and layer cake. An excess of fixed size on average would survive on a positive fraction of coset pairs, contradicting (2) as in §9. The refinement in (1) identifies actual symbols in each bounded projected symbol fibre. Choosing one preimage per row and column independently, and testing with the product of their bounded multiplicities divided by their common bound squared, gives the density criterion on the available **actual rectangle**. One diffuse axis suffices by the same incidence truncation as in horizontal lifts §4. In these assertions the chart must have order $O(n)$ for parts of order at most $n$, and a fixed excess is measured in $n^2$ units.

In a partial $S(t,r,n)$ with $2\le t<r$, fix a positive proportion of the $(t-2)$-set links. In each such link select one triple per chosen block on three disjoint parts, defining a partial Latin table. Suppose the selected triples have such a chart with bounded multiplicities, actual rectangle of area $\Omega(n^2)$, and a $c$-colouring on at least fraction $c\theta_p$ of that rectangle by aligned triples. Fix the constants uniformly over the links. A largest colour on each link has fixed positive excess above $\lambda_p^\infty$ in $n^2$ units. The preceding argument gives $\Omega(n^3)$ actual four-sets there. By pigeonholing the link colours and [product steps §6](product-steps.md) this gives one colour with $\Omega(n^{t+1})$ distinct four-block sets spanning at most $(t-2)+7+4(r-t-1)=4(r-t)+t+1$ vertices. Indeed a given output determines its possible link bases up to at most $\binom r{t-2}$ choices. These are chart hypotheses on the selected blocks, with no assertion that arbitrary designs have them.

## 11. Finite checks

[Checker](check_integer_charts.py), seed 11571145. Exhaustion in cyclic groups gave 304 uniform primitive laws and 20 nonuniform excluded laws. On five-cycles at $p=3,5,7,11$ the row, column and label changes of §6 passed 11,000 equalities, including 1,200 choices of row or column interpolation with $|c|>1$. The four-toggle identity passed 1,280 evaluations.

For $n=p^l$, $l\ge2$, take the group on $(\mathbb Z/n)^2$ with operation
$$
          x\circ y=x+y+(n/p)\det(x,y)(1,0).
$$
The added vector is zero modulo $p$ and central. The derived group has order $p$ and is contained in the additive subgroup $pV$. It is covered by the construction with $B(x,y)=\det(x,y)\bmod p$ via $(x,u)\mapsto x+(n/p)u(1,0)$. The checks passed 4,800 cover and associativity tests and 16,710 matched steps, also using $l=5$ at three. Reversing the sign on $2e_i$ failed 6,684 times. Reducing the integer difference of the chosen vertex representatives modulo $p$ **before** applying the direction map to $V$ gave 10,026 incorrect projected steps. This tests the distinction in §5 between the lifted directions and their central commutators. These computations do not check the DHJ, analytic or asymptotic arguments.
