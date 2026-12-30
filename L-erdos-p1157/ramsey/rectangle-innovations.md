# A power lower tail for actual rectangle multiplicity

[PROOF, provisional hand proof] This combines the two ways of activating a rectangle from p1157 [rectangle residuals §§2–4](../rectangle-residuals.md) with the prediction argument of [innovation walks §§2–3](innovation-walks.md). The probes here are **symbols**, so that their earlier values carry no dependence on the first row. The terminal prediction can depend on that row. We use no hypothesis about the cut of a restricted projection.

## 1. Statement

Use the half regime, $N=o(n^3)$, $v=n/(1+N/n^2)$, $m=\lfloor\log v\rfloor$ and the conventions of [innovation walks §1](innovation-walks.md). Suppose $J,I\subseteq Y$ have densities bounded below, with
$$
                   \mathbb E_{j,e}1_J(j)1_I(e)K_3(j,e)=o(1).
$$
Choose any list $\mathcal L$ of rectangles
$$
             \begin{array}{c|cc}
                     &u&w\\\hline
                  j  &x&a\\
                  o  &y&r
             \end{array}
      \qquad j,o\in J,\quad
      P_j x=P_o y=u,\quad P_j a=P_o r=w .
$$
Each $(j,o,u,w)$ can occur at most once. Write $q(x,a,y,r)$ for the number of occurrences of this entry tuple on this list. All occurrence integrals use denominator $n^4$, and extra uniform variables use their full denominators. Repetitions within a tuple are allowed. For every $\delta>0$ there is $c>0$ depending only on $\delta$ and a lower bound for $|I|/n$ such that, for all large orders,
$$
          \boxed{\quad n^{-4}\#\{L\in\mathcal L:q(x,a,y,r)\le v^c\}
                                          <\delta .\quad}              \tag{1}
$$
This holds uniformly over lists. In particular any moving $v^{o(1)}$ cutoff captures negligible occurrence mass. The hypotheses allow disjoint $J,I$. Interchange $X,Z$ for the transposed assertion. The statement concerns the multiplicity of the **four entries** rather than a count of BES witnesses.

## 2. A prediction with an independent test symbol

It suffices to work on any list of mass $d=|\mathcal L|/n^4\ge\delta$ and prove $\max q\ge v^{2c}$. Indeed the light occurrences in (1) form such a list if (1) fails, and their multiplicities cannot increase.

Draw $z_1,\ldots,z_m$ independently uniformly from $Z$. With the tuple fixed define on uniform $a\in X$
$$
    X_i=g(a,z_i),\qquad \mu_i=\mathbb E_a[X_i\mid X_1,\ldots,X_{i-1}],
                   \qquad b_i=X_i-\mu_i.
$$
Write $e=e(x,z_i)$ for the label at $(x,z_i)$, so $P_e x=z_i$ if defined. The proposed response is
$$
                     Y_i=1_I(e)F(y,e)g(r,P_e y),
$$
with value zero when undefined. At fixed $x,y,r,\mathbf z$ it has no dependence on $a$. We will show that for every $i$ and every fixed prefix of probe symbols,
$$
                  \int_{\mathcal L}\mathbb E_{z_i} b_iY_i\ge\gamma>0,     \tag{2}
$$
uniformly for large orders. Constants may depend on the parameters of (1). When $z_i=z$ varies, the indicator $A(a,z)$ of a mistake by the sign of $\mu_i$ (ties positive) is a function only of $a,z$ at this prefix. In particular it has no $x$ input. We have $0\le b_i X_i\le2$ and $b_iX_i\ge A(a,z_i)$.

## 3. Two ways to see the same sign

In the integral change $z_i$ to $e$ on the active domain by partial injectivity. Write
$$
   C=1_I(e)F(x,e)F(y,e),\quad X=g(a,P_e x),\quad V=g(r,P_e y),
                \quad h(e,w)=2H(e,w)-1 .
$$
On $C=1$ the following two conditions each force $X=V$ up to $o(1)$ full mass.
* If $H(e,w)=1$, both signs equal $-g(T_e w,u)$ by [synchronized support (1)](../synchronized-support.md).
* If $F(a,e)F(r,e)H(e,u)=1$, exchange the two tracks. The same swaps give $g(x,P_e a)=g(y,P_e r)$. By the two angular flips at $e$ these signs are $-X,-V$, respectively.

A swap error has at most $n$ lifts by choosing the other rectangle label. An angular error in three variables has at most $n^2$ lifts by choosing both labels. Thus the restrictions and these bounded tests cost $o(1)$ regardless of the prefix. Since $|b_i|=b_iX$ on this domain,
$$
  \int_{\mathcal L}\mathbb E_{z_i} b_iY_i
   \ \ge\ \int_{\mathcal L}\mathbb E_e C b_i X h(e,w)
       +2\int_{\mathcal L}\mathbb E_e
              C A(a,P_e x) (1-H(e,w))H(e,u)F(a,e)F(r,e)-o(1).          \tag{3}
$$
In the first term $b_i$ is evaluated at $z_i=P_e x$. That entire term is $o(1)$ by the cut of $H$. Indeed fix $x,a,y$. Then $w$ determines $j$ through $a$, then $u$, then $o$ through $y$, and finally $r$. The list gives just a weight on $w$. The other weight $C b_i X$ depends only on $e$ at these fixed values. This uses full normalization and allows arbitrary list selection.

## 4. The extra agreement sees positive mistake mass

Put $W(x,a)=n^{-2}\#\{L\in\mathcal L:\text{first row }(x,a)\}$, with $0\le W\le1$ and mean $d$. For all but $o(n)$ values of $x$ the strip $\{P_e x:e\in I,F(x,e)=1\}$ has size at least $|I|/4$ by cut. The predictions as $z_i$ varies give at most $2^{i-1}$ sign strings on $Z$. By [innovation walks §2](innovation-walks.md), uniformly for such $x$, all but $o(n)$ rows $a$ make mistakes on at least $\lambda n$ places on this strip. Therefore
$$
        \mathbb E_{x,a,e} W(x,a)1_I(e)F(x,e) A(a,P_e x)
                                           \ge\lambda\delta-o(1).       \tag{4}
$$
We now use the insertion order of [rectangle residuals §4](../rectangle-residuals.md) with the two rows exchanged. Each step retains a positive lower bound. We detail the inputs because a prefix depending on $x$ would compromise the first step.

1. Restrict $W$ above a small fixed threshold. Reindex $(x,e)$ by $(x,z)$ with $z=P_e x$ and use position $(x,z)\mapsto e$ with independent test $a$ in [moving glue §§1,3](moving-glue.md). The masks are the threshold on $W(x,a)$ and the mistake $A(a,z)$. Membership in $I$ is a position restriction. Thus insert $F(a,e)=1$. Restore all rectangle choices with this $(x,a)$, retaining positive mass by the threshold.
2. At fixed $x,a$, $j\mapsto w=P_j a$ is injective. Summing out $o$ leaves a bounded weight on $j$ independent of $e$. By cut of $H$ insert $H(e,w)=0$.
3. At fixed $a$, use position $(j,x)\mapsto u=P_j x$ with test $e$. All selections involving $o$ sum to a bounded position weight. The test on $w$ uses $(j,e)$ and the mistake and $F(x,e)$ use $(x,e)$. The other masks see only $e$. Moving glue inserts $H(e,u)=1$.
4. Restore the $o$ choices. At fixed $x,a,j$ the map $o\mapsto y=T_o u$ is injective. Insert $F(y,e)=1$ by cut.
5. Freeze $j,x$ so $u$ is fixed, and change $a$ to $w=P_j a$. Use position $(o,w)\mapsto r=T_o w$ with test $e$. The condition on $y$ sees only $(o,e)$. The tests on $a,w$ and the mistake see only $(w,e)$ since $a=T_j w$. All other test masks see only $e$, and the list is a position restriction. Moving glue inserts $F(r,e)=1$.

The moving-glue implications are uniform by taking contrary sequences of fibres with positive input mass and vanishing output mass. Bounded nonnegative position weights can be thresholded first. This proves a positive lower bound on the second integral in (3), hence (2).

## 5. Converting bias to multiplicity

For fixed $0<t\le\min(1/4,\gamma/8)$, Jensen as in [innovation walks (7)](innovation-walks.md) gives
$$
 Z=\int_{\mathcal L}\mathbb E_{\mathbf z}\prod_i(1+t b_iY_i)
                             \ \ge\ d\exp(\gamma tm/2).                \tag{5}
$$
For each fixed $x,y,r,\mathbf z$ one has exactly
$$
                   \mathbb E_a\prod_i(1+t b_iY_i)=1.                   \tag{6}
$$
Indeed $Y_i$ is now fixed and $\mathbb E_a[b_i\mid X_{<i}]=0$. Remove factors from the end. Since the product is nonnegative, rewriting (5) with density $q(x,a,y,r)$ on the uniform four entries and using (6) gives $Z\le\max q$. For example take $c=\gamma t/8$ for sufficiently large orders. This proves (1).

Equivalently the normalized second-step matrix of the walk with letter set $J$ puts negligible mass on entries below $v^{o(1)}/n^2$. The assertion permits arbitrary sublists of these paths. It does not assert an exponent uniform in $\delta$, propagation along longer paths, or an arbitrary directed selector in place of a rectangle.

## 6. A gain relative to a diffuse input

The following strengthens (1). The idea of using a conditional predictor with a correlated index and the weighted packing estimate are from p1157 [relative innovations §§3–4](../relative-innovations.md). Here the index is a second endpoint sampled at the same row. The filter below avoids a high-degree approximation of the endpoint distribution.

Consider a sequence of lists with $1\le Q=\max q=o(v)$. On $\Xi=X^3$ write $\xi=(x,y,r)$ and put
$$
     T(a,\xi)=q(x,a,y,r),\qquad V_\xi(z)=1_I(e)F(y,e)g(r,P_e y),
                   \quad e=e(x,z).
$$
Use probability kernels, e.g. $(T V)(a,z)=\mathbb E_\xi T(a,\xi)V_\xi(z)$. Both marginal densities of $T$ are at most one. For fixed $a$ choose $x,j,o$. For fixed $x,y,r$ choose $o$, which determines $u,w$, then $j,a$. In particular $T$ and its adjoint are contractions in both $L^2$ and $L^\infty$.

Suppose $U(a,z)$ is any real kernel with row norms at most one and probability operator norm at most $1/\sqrt{k}$, $k\ge1$. Suppose
$$
                         \langle U,TV\rangle\ge\tau>0.                  \tag{7}
$$
Then for some $\alpha>0$ depending only on $\tau$ and the density lower bound for $I$,
$$
                     \boxed{\quad Q/k\gg (v/Q)^\alpha.\quad}           \tag{8}
$$

### 6.1. A diffuse test on a second endpoint

Set $A=TT^*$ and let $f(s)=\sum_{b=0}^{l-1}(1-s)^b$ for a fixed sufficiently large integer $l=l(\tau)$. Put $R=T^* f(A)U$ on $\Xi\times Z$. Each row of $R$ has norm at most $C_l=2^l$ by the marginal bounds and the triangle inequality. Its probability operator norm is at most $l/\sqrt k$. Moreover
$$
 \langle T R,T V\rangle
   =\langle U,TV\rangle-\langle U,(1-A)^l T V\rangle\ge\tau/2.          \tag{9}
$$
Indeed the norm of $(1-A)^l T$ is bounded by $\sup_{0\le s\le1}\sqrt{s}(1-s)^l\le1/\sqrt{2l+1}$ and both kernels on which we test have probability Hilbert-Schmidt norm at most one.

Define $D_0(i,\xi)=1_{\{\langle R_i,V_\xi\rangle\ge\tau/4\}}$ for $i,\xi\in\Xi$. By (9), boundedness and the marginal bounds,
$$
  d_0=\mathbb E_{a,i,\xi}T(a,i)T(a,\xi)D_0(i,\xi)\ge\tau/(4C_l),
       \qquad
  \sup_\xi\mathbb E_i D_0(i,\xi)\le16 l^2/(\tau^2 k).                  \tag{10}
$$
For the second inequality apply $R$ to $V_\xi$ and use Markov. The pair law of $i,\xi$ in the first estimate need not be product after averaging $a$.

### 6.2. Conditional innovations and weighted packing

Now take $m'=\lfloor\log(v/Q)\rfloor$ independent uniform symbol probes. For each fixed $i$ define $b_j$ as in §2 but using the probability law on $a$ proportional to $T(a,i)$, ignoring zero columns. In particular the predictor does **not** condition on $\xi$ or on $D_0$. Under the weight in (10), each averaged $b_jY_j$ has a positive lower bound independent of $j$, where $Y_j=V_\xi(z_j)$.

Here are details. At fixed earlier probes and typical first row $x$, take the same strip as in (4). Each $i$ offers at most $2^{m'}$ predicted strings. The $T(a,i)$-mass of rows within $\lambda n$ places of one of their strings is $o(1)$ in the joint uniform average over $a,i$. Indeed discard rows with too few occupied positions by the first marginal. For each $i$ assign remaining covered rows to strings as in [innovation walks §2](innovation-walks.md), now with weights $T(a,i)/n$. If $u$ denotes total weight per class, the same count gives $\gg n u^2$ successful weighted tests per class, with constant depending on the strip density. The charge per ordered row pair, averaged over $i$, is at most $Q/n^2$ since $\mathbb E_i T(a,i)T(a',i)\le Q$. Thus
$$
       \mathbb E_i\sum_{\rm classes}u^2\ll Q/v,\qquad
       \mathbb E_i\sum_{\rm classes}u\ll\sqrt{2^{m'}Q/v}=o(1).           \tag{11}
$$
The extra occurrence weight cannot increase this error since $\mathbb E_{y,r}T(a,(x,y,r))\le1$ at every $a,x$, by choosing $j,o$. Thus (4) holds in the joint law with weight $T(a,i)D_0(i,\xi)$ on each occurrence and with $d_0$ in place of $\delta$.

To apply §§3–4, draw a function $i(a)$ independently of the actual rectangle and probes, choosing each index with probability $T(a,i)/|\Xi|$ and a null index otherwise. Keep just occurrences with $D_0(i(a),\xi)=1$, excluding null indices. On average over the function the initial mistake mass is bounded below as just proved. A positive fraction of choices have positive initial mass uniformly. For each such choice repeat the five insertions of §4. The mistake now sees $a,z$ since $i(a)$ is fixed by $a$. The thinned list is still a position restriction at every step. The signed cut error in (3) is uniform as well, since $i(a)$ is known when $a$ is fixed. The two swap and angular error sets only shrink. On the other choices (3) still gives a lower bound $-o(1)$. Averaging proves the claimed bias. In particular no removal statement is applied with the sparse law of $a$ conditional on $i$.

### 6.3. The product test

Put $P=\prod_{j=1}^{m'}(1+t b_j V_\xi(z_j))$ with sufficiently small fixed $t>0$. By Jensen the left side below is at least $d_0\exp(\alpha m')$ for some $\alpha>0$. The exact identity (6) on each conditional law gives
$$
 \begin{split}
 \mathbb E_{a,i,\xi,\mathbf z} T(a,i)T(a,\xi)D_0(i,\xi) P
   &\le Q\,\mathbb E_{i,\xi,\mathbf z} D_0(i,\xi)\mathbb E_a T(a,i)P\\
   &=Q\,\mathbb E_{i,\xi} D_0(i,\xi)\mathbb E_a T(a,i)
        \le 16 Q l^2/(\tau^2 k).
 \end{split}                                                         \tag{12}
$$
Only $T(a,\xi)$ was bounded by its maximum. The reference weight $T(a,i)$ remains intact when integrating the product, and $D_0$ has no additional $a$ input. This proves (8).

## 7. Getting the diffuse test from signed swaps

Let $\sigma_i=\sigma_i(g/n)$ in decreasing order. Choose a separated rank $k$ so $\sqrt{k}\sigma_{k+1}=o(1)$. Write $U=g-g^{[k]}$ in entry scale. Its row and column probability norms are at most one by projection on the other side, and $\|U/n\|_{\rm op}\le1/\sqrt{k}$. Set $G_I(x,z)=1$ when $P_e x=z$ for some $e\in I$, zero otherwise. We claim that
$$
      \mathbb E_{x,a,z} W(x,a)G_I(x,z)U(a,z)^2\ \ge\ \eta>0             \tag{13}
$$
implies (7) for a fixed $\tau>0$. This implication does not require $Q=o(v)$.

Write $U_1=U(a,P_e x)$ and $U_2=U(r,P_e y)$ on $C=1$. The pairing in (7) is
$$
           \int_{\mathcal L}\mathbb E_e C U_1 g(r,P_e y)
                         =\int_{\mathcal L}\mathbb E_e C U_1U_2+o(1).   \tag{14}
$$
At each fixed $x,y$ the kernel $(a,r)\mapsto q(x,a,y,r)$ is a contraction in probability norms. Indeed either $a$ or $r$ being fixed leaves at most $n$ choices, by choosing $j$ or $o$, respectively. The two maps from $e$ to $P_e x,P_e y$ are partial injections. The head term in (14) is a pairing of an operator of norm at most $\sigma_{k+1}$ with a rank-$k$ matrix of probability Hilbert-Schmidt norm at most one, costing at most $\sqrt k\sigma_{k+1}$.

On each of the two branches of §3 we have $U_1=U_2$ with $o(1)$ integrated squared error. This uses [rectangle residuals (3)–(4)](../rectangle-residuals.md) on $J\times I$. The separated projection argument there only uses the comparison on the chosen label pairs. Explicitly at each fixed pair of labels, or at a fixed label for an angular flip, the corresponding residual sum has operator norm at most $2\sigma_{k+1}$ after the partial injections. The head sum has rank at most $2k$ and Hilbert-Schmidt norm at most two. The cross pairing is $o(1)$, so the residual sum has vanishing mean square whenever the original sum does. Lift the errors as in §3.

Both squared terms also satisfy
$$
             \int_{\mathcal L}\mathbb E_e C h(e,w) U_i^2=o(1)
                                         \qquad(i=1,2).                 \tag{15}
$$
For $i=1$ fix $x,y$. The list on $(a,w)$ is a binary mask since $a,w$ recover $j$ and hence $u,o,r$. For each $w$ replace $U_1^2$ by $U_1g(a,P_e x)$ by pairing the residual with the rank-$k$ head under separate weights in $a,e$, costing at most $\sqrt k\sigma_{k+1}$. On averaging over $w$, the mask times $h(e,w)$ has probability $L^2(a,e)$ norm $o(1)$ by the cut operator bound on $h$. The replaced term has $L^2$ norm at most one. For $i=2$ reverse the two rows.

Let $E_0=(1-H(e,w))H(e,u)F(a,e)F(r,e)$. On $C=1$, the baseline $-(U_1^2+U_2^2)/2$ is always valid, and on either active branch one has the positive half-sum less $(U_1-U_2)^2/2$. Consequently (14)–(15) give
$$
                \langle U,TV\rangle
                      \ge\int_{\mathcal L}\mathbb E_e C E_0 U_1^2-o(1).
                                                                         \tag{16}
$$
Finally (13) survives replacement of $U^2$ by $Ug$ at $o(1)$ cost by the separated rank test at each fixed $x$. This gives positive weighted $L^1$ mass of $U$, hence positive weighted mass of $|U|\ge\eta/2$ by Cauchy and the unit second moment bound. Use the five insertions of §4 with $1_{\{|U(a,z)|\ge\eta/2\}}$ in place of the mistake indicator. The right side in (16) stays positive as required.

## 8. Relative multiplicity conclusions

Fix $0<\epsilon<1$ and let $d_\epsilon$ be the least rank capturing $1-\epsilon$ of the squared singular mass of $g/n$. Put $d=d_\epsilon$ here, and suppose $v/d\to\infty$. The cut of $g$ gives $d\to\infty$. For every fixed $\delta>0$ there is $c>0$ such that
$$
                 n^{-4}\#\{L\in\mathcal L:q\le d(v/d)^c\}<\delta          \tag{17}
$$
for large orders in either of the following settings.

* $G_I-|I|/(2n)$ has cut norm $o(1)$. This includes $I=Y$.
* $I$ itself has negligible square count and limiting density $\rho$, with $1-\epsilon<\rho/\rho_*$ in the notation of [commuting residuals §1](commuting-residuals.md). In particular all fixed $\epsilon$ work at maximal admissible density. Here $J$ need only satisfy the original comparison on $J\times I$.

Indeed if no such exponent works, take a contrary diagonal of sublists of mass at least $\delta$ and $Q\le d(v/d)^{o(1)}$. Thus $Q=o(v)$. Put $s=\min(\sqrt d,\exp(\sqrt{\log(v/d)}))$. Between $d/s$ and $d-1$ choose a dyadic $k$ with $\sqrt k\sigma_{k+1}=o(1)$ by summing $k\sigma_{k+1}^2$ over these dyadic ranks. This sum is bounded by twice the total squared mass. Hence $Q/k\le(v/d)^{o(1)}$, while (8) would give at least a constant times $(v/d)^{\alpha(1-o(1))}$.

In the first setting (13) holds by [rectangle residuals (11)](../rectangle-residuals.md), which uses the cut of $G_I-|I|/(2n)$ and row spread of a separated residual. Explicitly replace $U^2$ by $Ug$ at each $x$, remove the centred projection at each $a$ by its vanishing operator norm and use the row means of $Ug$, equal to those of $U^2$ and at least $\epsilon-o_{L^1}(1)$ in the sense of mean deficit. In the second setting [commuting residuals (8),(10)](commuting-residuals.md) gives $2\mathbb E_z G_I(x,z)U(a,z)^2\ge\rho-\rho_*(1-\epsilon)-o_{L^1}(1)$ in the same sense. Either yields the contradiction.

Even with neither extra hypothesis, on the **full** list of rectangles on $J$ a positive fraction of occurrences have $q>d(v/d)^c$ for some $c>0$. Otherwise choose exponents decreasing to zero with negligible discarded mass. On the retained list $W(x,a)=(|J|/n)^2/16+o_{L^1}(1)$ by [rectangle residuals (12)](../rectangle-residuals.md). Removing that error in (13) costs $o(1)$ by the row norm bound. The column means of $G_I$ are $|I|/(2n)+o_{L^1}(1)$ by cut of $H$, so the column norm bound and residual energy yield (13) again. This last assertion is weaker than (17) for arbitrary sublists.

## 9. Finite accounting

[DATA] [Exact checks](check_innovation_walks.py), seed 1157368, on 45 partial cyclic boards counted 8,277 selected occurrences, 86,130 signed terms with the actual swap and angular defects, 4,110 extra branches, 23,527 conditional product normalizations and 180 endpoint filter identities. The endpoint test checks both marginal bounds, the contraction by integer Schur complements and the polynomial identity by integer matrix multiplication. These do not certify the limiting cut, packing or removal estimates.

For the use of this conditional product with a different endpoint space, see [tip innovations §7](tip-innovations.md).
