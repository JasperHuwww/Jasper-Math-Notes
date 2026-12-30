# The product threshold for four actual marks

[PROOF mod LIT, provisional hand proof. Independent review requested.] This closes the last entry of [horizontal pivots (1)](horizontal-pivots.md) and its [arbitrary-exponent extension](horizontal-primitive-pivots.md), subject to the inputs below. The proof of the new restriction lemma is in [quartic sampling](quartic-sampling.md). The argument uses the one-pivot **graph count** for structured tests. The one-pivot relative bound by itself would give a weaker conclusion.

## 1. Statement

Fix $p\ge5$ prime. Take finite groups $G$ of class at most two with derived subgroup of exponent dividing $p$. Use the three axes of $ABC=1$. At pivot $C$ use $(x,y)=(A,B^{-1})$ and symbol $xy^{-1}=C^{-1}$, cyclically elsewhere. The matched pair is $(x,y),(xg,yg)$ and the crossed pair is $(xg,y),(x,yg)$, with independent uniform starts and step. Use $\mathcal T_d$ for this expectation with pivot $d$, **matched slots first**. Let $0\le f\le1$ be a mark. At each of $j$ specified pivots, $1\le j\le3$, allow a different decomposition $f=\sum_{\ell=1}^q f_{d,\ell}$ into nonnegative marks, with $q$ fixed. If
$$
          \sum_{\ell=1}^q\mathcal T_d(f_{d,\ell},f_{d,\ell},f,f)=o(1)
                      \qquad\text{for every tested }d,              \tag{1}
$$
then
$$
                  \limsup\mathbb E f\le\lambda^j,\qquad
                  \lambda=\lambda_p^\infty .                       \tag{2}
$$
Here $\lambda$ is the limiting independent fraction in the graph on $\mathbb F_p^m\oplus\bigwedge^2\mathbb F_p^m$ where $(r,z)$ and $(s,w)$ are adjacent for $r\ne s,\ w-z=r\wedge s$. It is unknown here whether $\lambda=0$.

The lower examples in [horizontal pivots §2](horizontal-pivots.md) apply with $q=1$. Thus for all these group sequences, and already at exponent $p$, the two suprema over sequences satisfy
$$
                        \Delta_j=\Gamma_j=\lambda^j.                \tag{3}
$$
These are respectively the extremal limiting densities with vanishing four-mark and two-crossed-mark averages. For $p=3$ the value at each $j$ is instead $\lambda_3^\infty$ by the earlier one-pivot theorem and the coincidence of the three crossed walks on exponent-three examples. In either case the extremal statement concerns subcubic counts. No four-set-free sequence of positive density is constructed here.

## 2. Relative formulation and analytic inputs

First work on the charts of [integer charts §§1–3](ramsey/integer-charts.md). Thus $V$ is a finite abelian $p$-group, $Z$ is elementary abelian at $p$ and
$$
           (i,u)(j,v)=(i+j,u+v+B(i,j)),\qquad B:V\times V\to Z
$$
with $B$ alternating biadditive. We reuse $j$ for a projected column when clear. The central axes at $s=(i,j)$ are $u,v,u-v-B(i,j)$. Call a **test** a $[0,1]$ function given by boundedly many finite colours of each of these three variables and boundedly many polynomials of degree at most four on $Z^2$, with no rank requirement. Fix the list and alphabet bounds only. All choices, including the output rule, can depend on $s$. We prove under (1)
$$
       \mathbb E_s\sup_{T_s}
          \left(\mathbb E_{u,v}(f_s-\lambda^j)T_s\right)_+=o(1).    \tag{4}
$$
The three actual axes change by signed permutations and the central input pair by an invertible affine map at every chart change. So this family is the same at every pivot. In contrast the three extra sums, in the coordinates at $C$, are
$$
    w_C=u+v,\qquad w_A=u-2v-B(i,j),\qquad w_B=v-2u+B(i,j).          \tag{5}
$$
They follow by changing inputs to $(B,C^{-1})$ and $(C,A^{-1})$, using the group letters in these pairs. The six linear parts (three ordinary and three extra) are pairwise nonproportional precisely in the range of odd primes above three. This is the reason for using five differences.

The external inputs are as follows.

* The abelian counting and density Hales–Jewett inputs of [integer charts §2](ramsey/integer-charts.md), from [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) and [Polymath, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2).
* [Tao–Ziegler, Theorem 1.11](https://arxiv.org/pdf/1101.1469#page=4) for $U^3$ and $U^5$. For degree $d\le4<p$ a circle polynomial is a constant plus an ordinary polynomial divided by $p$. Its $d$th difference is symmetric multiadditive of exponent $p$. Subtract the diagonal of this form divided by $d!$ in the field and induct. We use both the correlation and bounded polynomial-factor approximation by energy increment.
* The three-direction box inverse theorem [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2), a preprint input also used in [central cap §3](central-cap.md). We checked the statement for this use. Its proof is not certified here. The two norms $\Box_\pm$ on the central pair use independent increments in the directions $(1,0),(0,1),(1,\pm1)$, with the usual eighth-root normalization. Reflection gives the plus case. Large norm detects a product of three bounded unaries on $u,v,u\mp v$ times a bilinear phase.

For the last input, the only application here is approximation separately at each projected cell. At a fixed projected square the conditional four-fold average is bounded by the plus norm of a matched slot or the minus norm of a crossed slot, with the other functions bounded by one, by [private central tests §6](central-private.md). This remains true on the restricted central spaces below.

## 3. The graph count with quartic tests

Fix any one finite graph $J$ from [horizontal squares §2](horizontal-squares.md) with an edge. Its vertices carry data $(r_i,b_i)$ in a free horizontal graph, each edge satisfies $b_j-b_i=r_i\wedge r_j$, and at every vertex the differences to neighbours are linearly independent. Write $n=|J|$, $e=|E(J)|$, $a=n+2e$, $\sigma=\alpha(J)/n$. Such $\sigma$ approach $\lambda$ from above by the sparse sampling there.

We need the following consequence. On a positive fraction of projected cells let a test indicator $H$ have central mean at least $d_0>0$. Suppose (1) holds at the current pivot. There is a chart on a subsequence and a distribution on formal graph patterns as in [integer charts §§3,5–7](ramsey/integer-charts.md), with
$$
       \mathbb E D\ge\beta=\beta(p,J,d_0)>0,\qquad
       D=\prod_{(i,j)\in\mathcal P}H(X_i,Y_j),                     \tag{6}
$$
where $\mathcal P$ consists of all diagonal positions and both orientations of all edges. The constant precedes the test complexity and active fraction. Every projected position is active. The original central means of any bounded list of observables on fixed powers are preserved to $o(1)$ on every final cell. Apart from $o(1)$ of patterns in the projected law, each edge has vanishing true conditional count (1) on its central domain. For each fixed projected pattern the central inputs in an edge square have the usual three-variable law. In particular matched and crossed slots have uniform individual marginals. The matched slots are the two off-diagonal positions.

Here are the changes and a verification of (6).

1. On a fixed-width formal integer box first sample a slowly growing number of projected generators. Primitive steps, with nonzero reduction modulo $p$, map to uniform steps because a coefficient is a unit. Independent starts give the uniform projected law. At each fixed dimension there are finitely many primitive squares, so the maximum of their true conditional counts tends to zero on suitable boxes retaining a positive fraction of active cells. Use [quartic sampling §1](quartic-sampling.md) on every pass in place of the bounded-codimension cut. The extra count on $W^3$ there is exactly each summand of (1) conditioned on a primitive projected square. It is the same function restricted to the new variables. The new $K$ contains all central corrections, so all domains are valid. This replaces every use of a codimension bound.
2. Keep the integer stencil of [integer charts §5](ramsey/integer-charts.md). The finite list of lines, the ideal lower bound and the integer widths are independent of polynomial degrees. Indeed inside the finite stencil a common uniform central pair sees a dense set in expectation by the ideal single-cell bound. Some combinatorial line has common intersection of all its required sets with measure bounded below. Apply abelian counting to this intersection at the shifts $(t_i,-t_j)$ and average over the finite list of lines. This gives a positive lower bound $\beta_0(p,J,d_0)$ for the ideal graph average. The projected parameter law there has a matrix of independent bounded integer entries of growing height and fixed number of columns. It is injective modulo $p$ with probability $1-o(1)$ by the union bound on its nonzero kernel vectors. Thus all edge steps are primitive except on a set of probability $o(1)$.
3. For each pattern use [integer charts (6)](ramsey/integer-charts.md). Up to translations by elements of $K$, write the central row and column variables as $w+z_i,w-z_i$, with $w,z_1,\ldots,z_n$ independent uniform on the restricted $W'$. The label at a diagonal is $2z_i$ and at an edge $z_i+z_j$, up to the common label offset and translations in $K$. Two occurrences sharing a form have the same actual argument in each law separately. The ideal law drops all the corrections and uses the label offset at the projected origin.
4. For convenience recall the uniformity estimate. To bound a product with one distinguished unary on a linear form, take five directions each changing that form by a nonzero scalar, killing every other distinct form at least once. Successive Cauchy–Schwarz differences drop the other unaries, kill any joint phase of degree at most four, and bound by the distinguished $U^5$ norm. The [three directions of horizontal squares §4](horizontal-squares.md) work by repeating any two directions. Thus the original unaries in a single cell can be temporarily approximated by quartic factors, with errors arbitrarily small after expansion. Include the approximating polynomials and all original tests in the restriction. Their shifted values agree by (1) of quartic sampling. This gives the ideal cell bound $d_0/2$. Protect each residual norm to $o(1)$ by the product on its five-cube, one observable on six independent variables.
5. For the graph comparison expand the test in $b$ terms of unary indicators times exact polynomial value tests. Track private quartic factors for each of the $3b$ unary occurrences and common finite partitions on each formal axis. The sum of the squared norms of their joined conditional means is at most $3b$. Protect masses and unary integrals on each joined atom. As in [integer charts §7](ramsey/integer-charts.md) this loses only $o(1)$ in energy and $L^2$ on recomputation, including small atoms. Replace the unaries by these means in the two laws. Upon expanding, collapse all common partition atoms on the same form before smoothing the common atoms by quartic factors. All private polynomial constraints remain, and each exact value test has character expansion with absolute coefficient sum one. The five-direction estimate therefore works. The accuracy for the common atoms is chosen after the joined expansion size and before applying the restriction. The two fully replaced averages differ by at most $\beta_0/8$.
6. If the true graph average is below $\beta_0/4$, before expanding the conditional means one replacement on a fixed line has error at least $\beta_0/(100ab^a)$ on a positive fraction of the integer parameters. Apply the five directions with all occurrences on the target form grouped together. This gives that same lower bound for the $U^5$ norm of the residual times the product of its partners. Only the original exact polynomial tests need be expanded at this step. The affine-minor and blocked DHJ argument of [integer charts §6](ramsey/integer-charts.md) freezes the partner product per new axis value. It uses only the integer positions, independent of the degree and central dimension. A detecting quartic added to the private list and a sufficiently fine mesh of the partner product added to the common partition give a fixed positive energy increment on all surviving cells, depending only on $p,J,d_0,b$. Indeed the recomputed residual differs by $o(1)$ in $L^2$, and the mesh and recomputation can lose at most half the detecting correlation. All other recomputed energies are nondecreasing. As there the widths can be chosen backwards for this bounded number of passes. The copying and subsequent integer multiplier preserve primitive steps. The new dimensions can grow arbitrarily slowly at each pass. This proves (6) with, for example, $\beta=\beta_0/8$.

This argument uses no assertion that a single plus-box residual is small against quartic phases. Three differences would not prove such an estimate.

## 4. A separate support at each pivot

Fix $J$ and prove (4) with $\sigma^j$ in place of $\lambda^j$. Suppose it fails. By level sets and averaging we have a positive fraction of cells with indicator test $T$ giving excess at least $\eta>0$. Take $0<\eta<1$, put
$$
          \rho=\eta/100,\qquad d_0=\eta/(10qj),
$$
and take $\beta$ from (6) at $d_0$. Fix $\xi>0$ so small that
$$
                 4e(q/\rho)^2\rho^{-2}\xi
                                      < n\rho\beta/4 .             \tag{7}
$$
This choice precedes even the first regularization.

At each pivot $d$ and cell in question take a common plus partition for the $f_{d,\ell}$ and denote their conditional means by $M_{d,\ell}$. Require
$\|f_{d,\ell}-M_{d,\ell}\|_{\Box,+}\le\xi$.
Separately take a minus partition for $f$ with conditional mean $N_d$ and $\|f-N_d\|_{\Box,-}\le\xi$. Use the last input in §2 by binning the detecting unaries, refining and summing squared norms for the bounded list. Thus the plus partition has bounded complexity on the true axes and quadratics. The minus partition uses its two input axes, $w_d$ and quadratics. Here and below the choices are private to the cell. Define
$$
   S_d=1_{\{\sum_\ell M_{d,\ell}\ge\rho\}},\qquad
   W_d=1_{\{N_d\ge\rho\}} .
$$
Each discarded part has $f$-mass at most $\rho$ by conditional expectation. In particular at every excess cell
$$
       \mathbb E T\prod_{d}S_d W_d
                   \ge \sigma^j\mathbb E T+\eta-2j\rho .           \tag{8}
$$

The plus and minus choices were independent. They will be used at different positions of the **same edge**. The second choice need not approximate $f$ in the first norm.

## 5. Smoothing just the extra unary

Expand $W_d$ at its pivot into at most $b$ terms by the truth table, padding with zero. Each nonzero term has the form
$$
                    A(u)B(v)1_{\{P(u,v)=c\}}\,g(w_d),              \tag{9}
$$
using local input coordinates there, polynomial list $P$ of degree at most two and $g$ a colour atom on $Z$. Use a full product partition so that for fixed ordinary readings and polynomial values the accepted $g$ atoms are disjoint. Choose $b$ also to bound the lengths of $S_d$ and $T$ on the ordinary axes with quartic tests, uniformly at all excess cells. All those bounds now exist.

For each $d$, smooth the colour atoms on $w_d$ together. Take nested coarse and fine factors on $Z$ of polynomials of degree at most four, with coarse and fine conditional means $g_0,g_1$ satisfying
$$
        \|g_0-g_1\|_2\le\omega,\qquad
        \|g-g_1\|_{U^5}\le\epsilon(k),                             \tag{10}
$$
where $k$ is the coarse list size. This follows by the two stopping arguments in [quartic sampling (2)](quartic-sampling.md), now using $U^5$ inversion and the sum of at most $b$ projection energies. The function $\epsilon(k)>0$ can be arbitrarily small. Let $W'_d$ replace each $g$ in (9) by $g_0$. It is a test in §2 and takes values in $[0,1]$ since conditional averaging preserves the disjoint-atom sum bound. In particular a threshold of $W'_d$ has bounded test complexity. Such a threshold intersected with $M_{d,\ell}\ge\rho/q$ has an expansion on the three ordinary axes and quartics of length at most $L(k)$, a function of $k$ and the earlier fixed bounds only. This assertion requires no bound on the number of fine readings. Use a single upper bound function for the finitely many possible initial list sizes.

Choose $\omega$ and then $\epsilon(k)$ so that for every $k$
$$
   b\omega+b^{2j+2}\epsilon(k)<\rho,\qquad
   b\omega+b L(k)^a\epsilon(k)<\rho\beta/4 .                        \tag{11}
$$
In (8) replace each $W_d$ by $W'_d$ at cost less than $\rho$ per pivot. Indeed the $L^2$ term costs at most $b\omega$ before expanding any other factors. For the other term expand the product. Even an already smoothed occurrence in a different pivot is just a bounded unary on its own extra form. Thus there are only the five other linear forms in §2 and a joint phase of degree at most four. Use a direction in each of their kernels changing the target form (5). Five independent differences give the $U^5$ bound at cost at most $b^{2j+2}$. Repeated ordinary unaries on the same form may be combined, and fixed affine offsets do not matter.

Consequently
$$
       \mathbb E T\prod_d S_d W'_d
                     \ge \sigma^j\mathbb E T+\eta-3j\rho .          \tag{12}
$$
Clamping each factor $S_d W'_d$ at $\sigma$ bounds the product by $\sigma^j$ and costs at most the sum of the positive excesses. The part of this cost with $W'_d\le\sigma+\rho$ is at most $j\rho$. Since $0\le T\le1$, some $d$ and $\ell$ therefore have
$$
       H=1_{\{M_{d,\ell}\ge\rho/q,\ W'_d>\sigma+\rho\}},
                \qquad \mathbb E H\ge(\eta-4j\rho)/(jq)> d_0 .     \tag{13}
$$
Keep a positive fraction of cells with this same choice and the same $k$. Their projected coordinates at pivot $d$ are a bijective recoding. The event $H$ uses only that pivot's data, so its expansion length is bounded by the very $L(k)$ in (11).

## 6. The edge and vertex comparisons

Apply (6) at this pivot and with (13). Preserve the two box errors at this pivot to $o(1)$ by protecting their cube products. Preserve (10) as well by the squared differences and five-cubes on the extra sum variable. In current central coordinates that variable is $u+v$. On a graph vertex it is $2w$ up to translation in $K$, and the central space contains $K$, so the restricted estimates apply. All coarse and fine functions from §§4–5 here are their original restrictions, with no recomputation.

For an edge $ij$ write $W_i,W_j$ for $W_d$ at its diagonal positions. Since $D$ includes both off-diagonal $H$ indicators, nonnegativity gives
$$
 \mathbb E D W_i W_j
   \le(q/\rho)^2\rho^{-2}
     \mathbb E_{\rm pattern}\mathcal T_{\rm edge}
                    (M_{d,\ell},M_{d,\ell},N_d,N_d)
   \le(q/\rho)^2\rho^{-2}(4\xi+o(1)).                               \tag{14}
$$
The second inequality telescopes once per slot against three arbitrary bounded partners. On primitive edges the original conditional (1) is $o(1)$, and the other patterns have probability $o(1)$. No expansion of $D$ enters this estimate.

For a vertex $i$ we have
$$
      \mathbb E D W_i\ge(\sigma+\rho)\mathbb E D
                                - b\omega-b L(k)^a\epsilon(k)-o(1). \tag{15}
$$
Indeed under $D$ the smoothed value exceeds $\sigma+\rho$. For (10) the $L^2$ cost uses just the uniform single sum. For the uniformity cost expand $D$ and (9). In the central pattern variables the target is $2w$. Every other unary has linear part $w\pm z_j,2z_j$ or $z_j+z_l$. Use unit change in $w$ alone and the two changes with unit $w$ and all $z_j$ simultaneously $+1$ or simultaneously $-1$. These kill every other unary at least once. Repeat the first change twice to eliminate quartics. This proves (15) with exactly the second cost in (11). The extra readings used to define $H$ occur here only as polynomials, never as further arbitrary unaries on $2w$.

Pointwise $\sum_i W_i-\sum_{ij\in E(J)}W_iW_j\le\alpha(J)$ by deleting an endpoint of each occupied edge. Multiply by $D$ and integrate. Equations (7),(11),(14),(15) give
$$
              n\rho\beta\le n\rho\,\mathbb E D
                                   \le n\rho\beta/2+o(1),
$$
a contradiction. This proves (4) at $\sigma$ and hence at $\lambda$ by taking finite graphs with $\sigma$ arbitrarily close. If $p=3$ we make no such six-form argument.

## 7. Transfer and scope

For a finite $p$-group in §1 use the abelian operation $x+y=xy[x,y]^{-1/2}$ and the cover $V\times G'$ with $B(x,y)=[x,y]^{1/2}$ as in [integer charts §9](ramsey/integer-charts.md). Pullback by the surjective homomorphism preserves all three pivot averages simultaneously and the mean. It also permits testing by bounded colours on each of the three original group elements, since these pull back to private unary tests. Real $[0,1]$ weights on each axis are allowed by binning, or by layer cake for products.

For the other Sylow factors write $G=P\times U$ where $U$ is abelian of order prime to $p$. At each pivot apply [product steps §2](ramsey/product-steps.md) with $H=U$ to replace its step by the identity there, keeping independent starts and the uniform step in $P$. The other component of the step can be fixed first. More explicitly for the comparison interchange columns by starting the column at $yg$, so the two new changes are $g,g^{-1}$. The comparison is for four possibly different tests at the four slots. For weights one can threshold if the restricted mean stays positive. Thus the nonnegative averages (1) still vanish for the restricted steps. The projected $U$-triple is constant at all four slots for every pivot. Average over those triples. On each triple the starts are uniform on the two $P$ inputs in every chart, and the restrictions are the same mark with the specified decompositions. A positive excess on average would give a sequence of $U$-triples with positive excess and vanishing counts simultaneously. This proves (2) and the relative version, allowing separate tests on the $P$ cover for each $U$-triple.

At $j=3$ the threshold concerns all four-sets on at most seven points of a marked tripartite group table by [horizontal lifts §3](horizontal-lifts.md). For example the provisional scalar bound of [horizontal margin](horizontal-margin.md) gives the sufficient density
$$
                  \left(\frac1{2p-1}-\frac1{80p^3}\right)^j
$$
for cubic supersaturation for any of the specified $j$ pivots, at fixed $p\ge5$. Here the strict gap in that earlier bound is used. It is not necessary for (3).

The proof leaves the horizontal vanishing question, larger commutator exponents and the general partial Latin problem open.

## 8. Local checks and strengthened rule

[Finite checker](code/check_codex_horizontal_product.py) tested the five directions for each extra form over nine primes at least five and the three coincidences at three. It also checked 35,775 graph form occurrences in the vertex comparison. See [finite incidence constraints](horizontal-incidences.md) for a stronger simultaneous version including two matched or two adjacent type agreements. The checks do not certify the inverse theorems or the chart iteration.
