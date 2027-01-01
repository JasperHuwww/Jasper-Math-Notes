# Quadratic tests chosen separately at each row

[PROOF, provisional hand proof] The new inputs are the [linear expansions and seven-factor test](quadratic-fibres.md) and [quadratic changes on the matched diagonal](quadratic-diagonal.md). We use the [private phase theorem](private-phases.md) for the constant class.

## 1. Statement

Let an order-$n$ partial Latin table have density tending to half and $o(n^3)$ witnesses of four entries on at most seven vertices. Let $F$ be the occupied board on $X,Y$, $f=2F-1$. Suppose names in a varying elementary binary space $V$ satisfy
$$
                  \bar x+\bar y=\bar z
$$
on all but $o(n^2)$ occupied entries, with uniform marginals up to $o(1)$ in total variation. Then
$$
     \boxed{\quad\sup_{|v|\le1}\mathbb E_x\max_{\deg P\le2}
          \left|\mathbb E_y f(x,y)v(y)(-1)^{P(\bar y)}\right|=o(1).\quad} \tag{1}
$$
The polynomial is an ordinary binary polynomial chosen separately at each physical row, after choosing a common arbitrary multiplier. The conclusion also holds on exchanging the axes. The proof uses the three cuts and the flip (1) of [phase transport](phase-transport.md) at the designated pivot, together with the linear case of (1). We can delete all defective entries first by the original normalizations. Use $P_z$ for the matching at $z$.

In fact the marginal assumption can be dropped. By [exact names §1](exact-names.md) the name laws are asymptotically uniform on cosets $a+L,b+L,a+b+L$ of a common finite subgroup. Replace exceptional names arbitrarily by names there and remove the two origins. This preserves the equation up to $o(n^2)$ exceptions and changes (1) by $o(1)$. Quadratics restrict to quadratics in linear coordinates on $L$.

## 2. Selecting the two lists

Take a contrary sequence, with the ultralimit conventions in quadratic fibres §1. For a row quadratic family $D(x,y)=(-1)^{P_x(\bar y)}$ put
$$
     h_D=\operatorname{proj}_{\mathcal L_R}(fD),\qquad
                   w_D(x)=\mathbb E_y |h_D(x,y)|^2 .
$$
Use bounded representatives. On the agreement set of two families from quadratic fibres §3 their projections $D h_D,D'h_{D'}$ coincide, since the quotient is a sign in the linear algebra there. In particular their weights agree. Off the agreement set their supported modules are orthogonal. The trivial family has zero weight by [private phases (1)](private-phases.md) applied to private linear characters and all common multipliers, then closure. This assertion requires all generators, including the products of unary functions.

By the supremum construction of [adaptive characters §3](adaptive-characters.md) select a countable list $D_i$ with unary supports $S_i\subseteq\{w_i>0\}$, pairwise inequivalent on simultaneous supports, covering the positive weights of every family up to agreement. Explicitly maximize the sum of supported energies over finite such lists, concatenate approximating lists discarding previously covered parts, and truncate if any uncovered positive mass could be added. Bessel on each unary restriction gives $\sum 1_{S_i} w_i\le1$ almost everywhere. Use an independent list in the column orientation with the same properties.

For each listed $h_i$ choose an expansion from quadratic fibres §2 and the corresponding test $g_i$ from §5 there. At a positive common continuity threshold $\tau$ of all weights put
$$
       T_R=\sum_{i\text{ row}}1_{S_i}1_{\{w_i>\tau\}}D_i g_i,
       \qquad
       T_C=\sum_{i\text{ column}}1_{S_i}1_{\{w_i>\tau\}}D_i g_i .
$$
There are at most $1/\tau$ active indices at an input almost everywhere. The sums have bounded representatives and the sums of the support measures of the tails tend to zero. Since $g_i$ belongs to the corresponding linear algebra, each term of $T_R$ satisfies
$$
       \langle F,1_{S_i^\tau}D_i g_i\rangle
                =\tfrac12\langle 1_{S_i^\tau}h_i,g_i\rangle\ge0, \qquad
                         S_i^\tau=S_i\cap\{w_i>\tau\}.           \tag{2}
$$
Indeed the constant term vanishes by orthogonality to the trivial family on these supports. The last inner product is positive whenever the support has positive measure by quadratic fibres (9) applied with the corresponding unary restriction. This applies also to $T_C$. A failure of (1) gives a family of positive energy by testing $fD$ against a unary product. Thus for some threshold the sum of these two inner products with $F$ is strictly positive.

## 3. Transport

Choose a typical pivot sequence as in quadratic diagonal §2 for both lists. Require vanishing active flip error, the diagonal tail conditions for $T_R,T_C$ as in adaptive characters §5, and
$$
         \mathbb E_x\left|\mathbb E_y
               (1_{Y_z}(y)-1/2)|h_i(x,y)|^2\right|=o(1)         \tag{3}
$$
for every row term and the exchanged conditions for columns. Each error in (3) vanishes in pivot average by the corresponding incidence cut, holding $x$ fixed. The diagonal tails use disjointness of matching graphs and an increasing sequence of prefix lengths with summable exceptional fractions. This selection can begin inside any sets of pivots of positive lower density. As in adaptive characters §4, (3) now holds even for a newly chosen quadratic family, by coverage of all positive weights, equality of moduli on agreement, and truncation of the covering pieces.

On active $x$ write $y=P_z x$. Transport any row polynomial $P_x$ to the column polynomial at $y$ given by $u_0\mapsto P_x(u_0+\bar z)$, extending arbitrarily elsewhere. Denote the transported family by $D'$. The two readings agree literally at $(x,P_z u)$ and $(u,P_z x)$ for active $x,u$. Moreover the row linear algebra on that active square is mapped onto the column linear algebra. A generating linear frequency is transferred by translation of its argument with just a unary sign at the indexing input, and compact factors transport by separate partial permutations. The inverse works in the same way. Hence
$$
                    h_D(x,P_z u)=-h_{D'}(u,P_z x)                \tag{4}
$$
in active product mean by projecting the flip. To justify restriction before projection, the active rectangle indicator is a bounded member of both transported algebras and the restricted spaces extend by zero. The change of variables preserves the full-denominator measures. In particular the bounded representatives of both projections in (4) agree with the indicated sign in $L^2$ on the active square.

Taking conditional squared norms in (4) and using (3) shows $w_D(x)=w_{D'}(P_z x)$ almost everywhere on the active domain. Agreement is preserved in both directions there by quadratic fibres §3. Therefore at almost every active $x$ the retained row and column terms are in bijection. The transport of each retained term has a listed representative there of the same weight. Two distinct simultaneously active terms cannot have the same representative by transitivity, and the inverse argument gives surjectivity.

## 4. Diagonal conclusion

Fix a paired row term $i$ and column term $j$. Split the corresponding unary domain into countably many pieces of bounded rank difference modulo a fixed quadratic as in quadratic fibres (2). On one such piece take the exact representation of that difference, extending the maps elsewhere. Since $h_{D'}=D'D_j h_j$ on agreement, (4) gives
$$
            h_i(x,P_z u)=\gamma(x,u)h_j(u,P_z x),\qquad
            \gamma(x,u)=-D_i(x,P_z u)D_j(u,P_z x)
$$
in product mean there with $u$ unrestricted on the active set. The expression for $\gamma$ is a fixed unary sign times a quadratic in boundedly many private linear maps of $\bar u$, including a possible affine term. This identity for the multiplier holds **literally on the diagonal** by (1) of quadratic diagonal and the representative choice on the rank piece. Apply (2) of that note. On this piece in diagonal mean,
$$
                     D_i(x,y)g_i(x,y)=-D_j(x,y)g_j(x,y).
$$
Sum using the countable pairing, the fixed bound on active multiplicity and the diagonal tails for the two original sums. The diagonal mean of $|T_R+T_C|$ vanishes. If its pivot average were positive one could have selected the sequence inside sets where this failed. Thus $\mathbb E F|T_R+T_C|=o(1)$ by disjointness and coverage of the actual entries. This contradicts (2) and proves (1).

The use of the dual $g_i$ avoids any need to sum a general square-summable Walsh expansion pointwise on the moving diagonal. This result rules out private quadratic correlations. No inverse theorem giving a large such correlation from a large second moment alone is valid for general functions.

## 5. Third uniformity and splitting into three summands

Here use the additional external input [Samorodnitsky's inverse theorem as stated by Green and Tao, Theorem 1.7, pp. 3–4](https://arxiv.org/pdf/0906.3100#page=4). Keep the near-uniform name laws. With zero on missing fibres, for $|v|\le1$ let
$$
          r_x^v(t)=\mathbb E_{y:\bar y=t} f(x,y)v(y).
$$
Then
$$
                   \sup_v\mathbb E_x\|r_x^v\|_{U^3(V)}=o(1).      \tag{5}
$$
Indeed, a positive failure gives a fixed norm threshold on a positive fraction of rows. These functions have supremum norm at most one. The inverse theorem supplies a quadratic correlation bounded below on each such row in uniform measure on $V$. Changing back to physical names costs $o(1)$ uniformly in the chosen polynomials, contradicting (1). For complex $v$ one may apply the real result to the two parts. No quantitative dependence in the inverse theorem is needed.

For $p,q$ independent uniform on $V$, write $r=\bar y-p-q$. Even with arbitrary unit-bounded factors one has
$$
 \mathbb E_{x,y,p,q} f(x,y)
       A(x,q,r)B(x,p,r)C(x,p,q)W(y,p,q)=o(1).                   \tag{6}
$$
Cauchy in $y,p,q$ removes $W$. Freeze the second row $x'$ and use (5) with $v=f(x',\cdot)$. In the resulting inner test on $p,q,r$ one can replace the name law by uniform with error $o(1)$, retaining the conditional law of $y$. This leaves $r_x^v(p+q+r)$ times three pair tests, each missing one variable. Three applications of Cauchy give the $U^3$ bound because the starting sum and three independent differences are jointly uniform. Average over $x,x'$. This also proves (6) for the universal binary quotient in [binary reduction §6](binary-reduction.md) with its physical law.

Conversely, an ordinary quadratic evaluated at $p+q+r$ is a sum of three polynomials on the respective pairs, by expansion into terms of degree at most two. The signs in (1), including the optimizing row sign, can therefore be put into $A,B,C$ and the common multiplier into $W$. Thus (6) implies (1). The near-uniform assumption for (5)–(6) can be replaced by normalizing the three cosets and sampling within the resulting common subgroup as in §1. Without that normalization we do not infer (5) under the uniform measure of an arbitrary larger target.

## 6. Scope on the free binary quotient

On the core of [exact names §2](exact-names.md) use the normalized binary map in [binary reduction §6](binary-reduction.md). Every exact binary chart factors through it by affine maps. Thus even a different such chart and quadratic at each input are covered by (1), with a single common physical multiplier. For $v=1$, the conditional degree remaining after (6) of binary reduction has vanishing mean third uniformity. This excludes the flat quadratic example from §5 there as a model for those physical conditional degrees. It does not exclude arbitrary higher-complexity functions of the binary coordinates or imply vanishing mean square.
