# From opposite types to an entire common domain

[PROOF, provisional hand proof] Use the half regime of [centre split §1](../centre-split.md) with $N=o(n^3)$, actual matchings $P_b:A_b\to B_b$ with inverse $T_b$, and full uniform denominators everywhere. There are two separate statements here. The first is a transfer for arbitrary bounded matrices supported on the common rows, using the same single-label family twice. The second supplies its hypothesis for the actual sign products at a missing centre under a small score assumption.

## 1. A four-corner transfer

For each label $b$ let $R_b(i,r)$ be an arbitrary real matrix of modulus at most one, zero unless $i,r\in A_b$. No skew or cut assumption on the individual matrices is needed. Put
$$
 I_{bs}=A_b\cap A_s,\qquad
 e_i=e_i(b,s)=h(s,P_b i)\quad(i\in I_{bs}),\qquad
 K_{bs}(i,r)=R_b(i,r)R_s(i,r).
$$
Extend $e$ arbitrarily by signs off the common rows. Write $\nu$ for the cut norm with signed tests bounded by one and denominator $n^2$. If
$$
             \mathbb E_{bs}\nu(1_{e_i\ne e_r} K_{bs}(i,r))=o(1),       \tag{1}
$$
then
$$
 \boxed{\quad \mathcal O(R)=
  \mathbb E_{bsij}\big(\mathbb E_r K_{bs}(i,r)K_{bs}(j,r)\big)^2
            =o(1),\qquad \mathbb E_{bs}\nu(K_{bs})=o(1).\quad}         \tag{2}
$$
Here $\mathcal O$ is the three-variable octahedral average with independent choices with replacement, including repeated coordinates. The second conclusion follows by two Cauchy inequalities at fixed $b,s$ and Jensen. The hypothesis only needs the two *separate* mixed cuts to vanish. Even one of them suffices if $R_b$ is skew up to negligible mean error.

Write $C_{ij}(b,s)=\mathbb E_r K_{bs}(i,r)K_{bs}(j,r)$. First,
$$
 0\le \mathbb E_{ijbs}1_{e_i\ne e_j} C_{ij}(b,s)^2
               \le 2\mathbb E_{bs}\nu(1_{e_i\ne e_r} K_{bs}(i,r)).    \tag{3}
$$
Expand the square with independent $r,u$. On $e_i\ne e_j$ exactly one of $e_i,e_j$ differs from $e_r$. When it is $e_i$, freeze $j,u$ and test the mixed matrix in $i,r$ by $K(i,u)1_{e_i\ne e_j}$ and $K(j,r)$, with scalar $K(j,u)$. The other term uses $j,r$.

The key is to read $C$ in the other order. At fixed $i,j$ it is the Gram matrix on **labels** of
$$
    v_b(r)=R_b(i,r)R_b(j,r),\qquad
    C_{ij}(b,s)=\langle v_b,v_s\rangle_{L^2(r)} .
$$
Each vector has norm at most one and is zero unless $b\in D_{ij}=\{b:i,j\in A_b\}$.

For arbitrary sets $S_{ij}\subset D_{ij}$ of positive mean square density, the mass
$$
          \mathbb E_{ijbs}1_{b,s\in S_{ij}}1_{e_i\ne e_j}             \tag{4}
$$
stays positive. Indeed apply [cross patterns §3](cross-patterns.md) with the matching labels now $i,j\in X$, the row variable $b\in S_{ij}$ at $j$, and the symbol variable $P_s i$ for $s\in S_{ij}$ at $i$. The two crossed tests are
$h(b,P_s i)$ and $h(s,P_b j)$. Prescribe both positive. The former equals $-e_i$ apart from the angle errors, the latter equals $e_j$. The change $s\mapsto P_s i$ is injective, and the total angle error is $o(n^4)$. Either ordered mismatch in (4) can be required. For each fixed lower bound on the mean square density there is a uniform positive lower bound for all sufficiently large orders, by choosing minimizing sets on a contrary subsequence.

## 2. Two spectral cutoffs

Suppose $\mathbb E C^2\ge d>0$ on a subsequence. At each $i,j$ diagonalize the covariance $\mathbb E_b v_b\otimes v_b$ on normalized $L^2(r)$, writing its decreasing eigenvalues as $\lambda_k$ with zeros appended. Then
$$
 \sum_k\lambda_k\le1,\qquad \mathbb E_{bs} C^2=\sum_k\lambda_k^2,
 \qquad \mathbb E_{bs}|\langle v_b^{>L},v_s^{>L}\rangle|^2
       =\sum_{k>L}\lambda_k^2\le 1/(L+1).
$$
Take a further subsequence where $\mathbb E_{ij}\lambda_k$ converges for each fixed $k$. The limits sum to at most one. Choose a fixed $m>8/d$ so far out that the sum of the limits after $m$ is below $d^2/1024$. In particular for **any fixed** $L>m$, eventually
$$
  \mathbb E_{ijb}\|v_b^{\le m}\|^2\ge 7d/8,\qquad
  \mathbb E_{ijb}\|v_b^{(m,L]}\|^2\le d^2/512 .
$$
The first bound uses the squared tail and $\lambda_k^2\le\lambda_k$. Thus a mass at least $d/4$ of $(i,j,b)$ has leading squared norm at least $d/2$ and intermediate squared norm at most $d/16$. Indeed the first test keeps at least $3d/8$ and the second loses at most $d/32$.

Partition the leading unit ball in dimension $m$ into $q=q(m,d)$ sets of diameter at most $\sqrt{d/4}$. At each $i,j$ choose for $S_{ij}$ the largest class among the labels just retained. Its mean square density is at least $(d/(4q))^2$. Any two vectors in that class have leading inner product at least $3d/8$ and intermediate inner product at least $-d/16$. The lower bound $\eta>0$ for (4) is independent of $L$, since $q$ is. Now choose $L$ fixed so large that $256/((L+1)d^2)<\eta/2$. Outside mass at most $\eta/2$ the final tail inner product has magnitude at most $d/16$. Therefore the left side of (3) is at least $(\eta/2)(d/4)^2$, a contradiction.

The order of choices matters. One cannot choose a single spectral truncation, take a small class in the resulting dimension and assume the tail error is smaller than the positive mass guaranteed on that class. The intermediate band above is discarded **before** choosing the class.

## 3. Application to the missing sign

Let $K_-$ denote the centre count of [centre split](../centre-split.md), distinct from the matrices $K_{bs}$, and $Q_*=n^{-3}\sum_\tau Q(\tau)$ over the full triangle list there. Assume
$$
                        K_-=o(1),\qquad Q_*=o(1).                   \tag{5}
$$
Then (2) holds for each of the arrays
$$
   R_b(i,r)=F(i,b)F(r,b)g(i,P_b r),\qquad
   R'_b(z,t)=H(b,z)H(b,t)g(T_b t,z).                               \tag{6}
$$
An undefined matching value is always padded by zero. No bound on multiplicity or spectrum is needed in addition to (5). For example $D_4M=o(1)$ suffices for the score condition by [centre split (3a)](../centre-split.md) and Cauchy.

Here is the complete sign check extending [tip costs (22)](tip-costs.md). At $b,s$ let $r$ be of type $+$ and $i$ of type $-$. Apart from $o(n^4)$ choices we obtain the two triangles
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\quad
 \rho=((k,b,u),(i,s,u),(i,b,w)),\qquad
 t=P_b r,\ a=T_s t,\ c=P_s r,\ u=P_s i,\ k=T_b u,\ w=P_b i.
$$
This uses the two endpoint flips in [diamond transfer §2](diamond-transfer.md). The remaining hole $G(a,c)=0$ follows from the angle at $s$, and $G(k,w)=0$ from the one at $b$. Each bad angle for a triangle determines its three cells by the Latin keys and leaves at most $n$ choices on the other side. Put
$$
        A=g(i,t),\quad B=g(k,t)=g(i,c),\quad C_0=g(a,w),\quad D=g(k,c).
$$
Indeed $g(r,u)=-g(i,c)=-g(k,t)$ by the angles at $s,b$ and $g(r,w)=-A$ at $b$. Each flip has at most $n$ extensions, using injectivity of $i\mapsto k$ when needed.

By [missing paths (2)](../missing-paths.md), at $p\in A_b$ the sign $g(a,P_b p)g(p,c)$ equals $f(p,s)$ if $g(p,t)=-1$ and $h(s,P_b p)$ otherwise, with $o(n^4)$ errors in the full tests. Take $p=i$. Since $F(i,s)=1$ and $h(s,w)=-1$, this says $C_0 B=-A$. There is no amplification in taking this subfamily, since the test and triangle determine the ordered pair. Consequently
$$
              K_{bs}(r,i)=g(r,w)g(r,u)=AB=-C_0.                   \tag{7}
$$
At each fixed $b,s$ the right side is a submatrix of $-g$ via separate injections $r\mapsto a$ and $i\mapsto w$. Its cut norm in the full denominator tends to zero uniformly. The padding and exceptional pairs cost $o(1)$ on average. Interchange $i,r$ by skew at both labels, or interchange $b,s$ by the angle flip at the rows. This proves (1). Interchanging $X,Z$ preserves both quantities in (5), giving the second array of (6).

In particular, for either array and arbitrary factors of modulus at most one,
$$
      |\mathbb E_{bir}R_b(i,r)\alpha(i,b)\beta(r,b)\gamma(i,r)|
                            \le\mathcal O(R)^{1/8}=o(1).           \tag{8}
$$
Apply Cauchy in the variables other than $b$ to drop $\gamma$, then the cut bound on $K_{bs}$ and Jensen. Thus all pair tests vanish on the **occupied** part. The unrestricted array $\mathcal G(i,b,r)=F(r,b)g(i,P_b r)$ of [centre descent §6](../centre-descent.md) has an extra part $F(i,b)=0$. Statement (8) alone does not remove that mask. Nor does it force either assumption of (5).

## 4. Recovering the part outside the common rows

In fact the mask in (6) can be removed under (5). More generally assume $K_\sigma=o(1)$ for either sign and (8) for the corresponding occupied array. Then
$$
 \mathcal G(a,b,p)=F(p,b)g(a,P_b p),\qquad
 \sup_{\alpha,\beta,\gamma}
  |\mathbb E_{abp}\mathcal G(a,b,p)\alpha(a,b)\beta(p,b)\gamma(a,p)|=o(1),
 \qquad\mathcal O(\mathcal G)=o(1),                                  \tag{9}
$$
where each test has modulus at most one. This extension from (8) needs no score assumption. Under (5) both (9) and the version interchanging $X,Z$ follow.

Only $F(a,b)=0$ needs work. Given $a,p$ take
$$
 S_{ap}=\{s:F(a,s)F(p,s)=1,\ g(p,P_s a)=\sigma\}.
$$
By the cut bound on $F$, $\mathbb E_s F(a,s)F(p,s)=1/4+o_{L^1(a,p)}(1)$, for example by testing against the neighbourhood of $a$ and averaging over $a$. By (8) applied to $R_s(p,a)$ against the sign of its mean in $s$, we have $|S_{ap}|/n=1/8+o_{L^1(a,p)}(1)$. The symbols $P_s a$ are distinct. Hence by the cut of $H$, uniformly for these sets before averaging over $a,p$,
$$
  L(a,b,p)=n^{-1}\sum_{s\in S_{ap}}H(b,P_s a)
                   =1/16+o_{L^1(a,b,p)}(1).                         \tag{10}
$$
This remains valid in full denominator against any bounded joint mark.

Multiply the missing part of the test in (9) by $L$. In each term write $t=P_s a,\ r=T_b t,\ z=P_b p$. We have $F(r,s)=1$ by the flip at $t$ since $F(a,b)=0$. Write $c=P_s r$. The other two outer holes follow from the flips at $s,r$. Each of these angle errors costs $o(n^4)$ as in §3. Since $F(p,s)=1$ and $g(p,t)=\sigma$, the **first** baseline in [centre split (3)](../centre-split.md) implies
$$
                      g(a,P_b p)=g(p,P_s r)                         \tag{11}
$$
except on $o(n^4)$ terms. There is no restriction on $H(s,z)$.

Freeze the symbol $t$. Now $a=T_s t$ is a function of $s$ and $b=M_t r$ is a function of $r$, where $M_t r$ is the unique label of $(r,t)$ when defined. The variables $s,r,p$ are free with full denominator. The sum after (11) has integrand
$$
 R_s(p,r)\ \cdot\
 \big[(1-F(a,b))\alpha(a,b)\big]\ \cdot\
 \big[F(p,b)\beta(p,b)\big]\ \cdot\
 \big[1_{g(p,t)=\sigma}\gamma(a,p)\big] .                            \tag{12}
$$
Set the factors to zero for undefined maps. The three brackets are functions of $(s,r),(r,p),(s,p)$ respectively. The support of $R_s$ includes both required incidences. This reindexing has multiplicity one, so (8) applies uniformly at each $t$. By (10) the original missing test is $o(1)$. To deduce the last claim in (9), expand the octahedron and fix the other copy of each of the three variables. The seven remaining factors give a product of pair tests on the first corner.

Consequently (5) forces not only (8) but vanishing of the two full $\mathcal G$ averages of [centre descent §6](../centre-descent.md). It also gives both mixed matrix estimates $\mathbb E_{ab}D(V_{ab})=o(1)$ there and the transpose overlap $J=o(1)$ in [six signs §7](six-signs.md). This uses the displayed inequalities in those notes, without changing their normalizations. The two other arrays $\mathcal H$ have different tested shadows. The argument above has made no assertion about them.

## 5. What survives without small score

[PROOF, provisional] Assume **only** $K_\sigma=o(1)$ for one sign in the same half regime. There is a linear identity for the part of $\mathcal G$ predictable on pairs. It also holds simultaneously at any fixed number of probes. This is a necessary condition even at large triangle score.

Write $L_b(a,p)$ for a model of $\mathcal G(a,b,p)$ bounded by $F(p,b)$, with residual of vanishing pair-test supremum as in (9). Require $L$ to be approximable to each fixed $L^1$ accuracy by bounded sums of bounded products of functions on the three pairs, with complexity independent of $n$ at each accuracy. Such models exist on a subsequence of every subsequence by [label product bands §2](../label-product-bands.md). For completeness start with the support as a partition of the corresponding pair. At level $m$ refine the three pair partitions by sign tests until the residual from the conditional mean has pair-test supremum at most $1/m$. Each refinement increases the squared norm by at least $1/m^2$. Extract convergence of the squared norms at every fixed level, then let the level grow slowly so that its energy tends to the supremum of the limiting energies. Orthogonality to every fixed prior level gives the approximation assertion. Any two such models differ by $o(1)$ in $L^2$, by testing their difference against a fixed-accuracy approximation to itself. In particular
$$
          F(a,b)F(p,b)\big(L_b(a,p)+L_b(p,a)\big)=o_{L^2}(1)        \tag{13}
$$
by the actual angle flip. Multiplication by a pair indicator preserves approximation and residual discrepancy.

Use the eligibility domain
$$
   \mathcal A=\{(p,t,b,s):g(p,t)=\sigma,\
                 F(p,b)F(p,s)H(b,t)H(s,t)=1\}.
$$
Then the **same** model satisfies
$$
 \boxed{\quad \mathbb E_{ptbs}1_{\mathcal A}
       \big(L_b(T_s t,p)+L_s(T_b t,p)\big)^2=o(1).\quad}             \tag{14}
$$
Here no restriction on the two other crosses is imposed. Indeed for the actual $\mathcal G$ the two values are opposite outside $o(n^4)$ terms by $K_\sigma=o(1)$ and the complemented count in [centre split §2](../centre-split.md). At each $p,t$ the two crosses have balanced marginals in the full denominator by the cut of $g$ on the two injectively reindexed copies of the eligible label set. This gives exactly the same double-negative and double-positive masses up to $o(1)$.

To prove (14), pair the actual sum with the model sum on the same domain. Fix $t$. For the first actual summand use the free axes $p,b,a=T_s t$. The other row $T_b t$ is a function of $b$ and the label $s$ a function of $a$. Both model approximations are therefore sums of products on the three pairs of these axes. Every factor of the domain is a pair or singleton mark. The integrated error of each approximation is at most its original $L^1$ error, by injectivity at fixed $t$ in either parametrization. The residual test bound now replaces the first actual summand by its model. Exchange $b,s$ for the second summand. First take the limit at fixed accuracy and then improve the accuracy. This proves (14), and gives the corresponding identity for the residual by subtraction. In particular on first-baseline triangles this gives equality of the model values $L_b(a,p)=L_s(p,r)$ via (13).

### 5.1. A weighted distributional consequence

Fix $j\ge1$ independent probes $\mathbf p=(p_1,\ldots,p_j)$, with full denominators. Write
$$
 \chi_b(\mathbf p)=\prod_l F(p_l,b),\qquad
 D(\mathbf p,x)=\mathbb E_b F(x,b)\chi_b(\mathbf p)
                       \prod_l1_{g(p_l,P_b x)=\sigma}.
$$
Let $\Phi_{\mathbf p}$ be arbitrary functions on $[-1,1]^j$ uniformly bounded by one and uniformly Lipschitz. Then
$$
\begin{split}
 &\mathbb E_{\mathbf p,x,b}D(\mathbf p,x)\chi_b(\mathbf p)F(x,b)
                   \Phi_{\mathbf p}\big((L_b(p_l,x))_l\big)\\
 &\quad=\mathbb E_{\mathbf p,x,b}D(\mathbf p,x)\chi_b(\mathbf p)(1-F(x,b))
                   \Phi_{\mathbf p}\big((L_b(x,p_l))_l\big)+o(1).     \tag{15}
\end{split}
$$
To verify this use $(t,b,s)$ with $r=T_b t,a=T_s t$ defined, $F(r,s)=1$, and all $(p_l,t,b,s)$ eligible. The condition $F(r,s)=1$ may equally be written $F(a,b)=0$ up to negligible angle error. Use (13)–(14) to equate the tests at $(L_s(p_l,r))_l$ and $(L_b(a,p_l))_l$. For the first test fix $\mathbf p,r$ and sum over $b$ with $t=P_b r$. The incident labels at $r$ satisfying $\chi_b$ and all the sign tests have density $D(\mathbf p,r)$. Only $H(s,t)$ still depends on $b$ in the remaining weight at $s$. It can be replaced by $1/2$ by the cut of $H$ and injectivity in $b$, uniformly for every $\mathbf p,r$. The first integral in (15) results with a factor $1/2$. For the other test fix $\mathbf p,a$ instead and average over $s$ at $t=P_s a$, replacing $H(b,t)$ in the same way. This gives the second integral with the same factor.

The weight $D$ is bounded away from zero in probability by [cross patterns §4](cross-patterns.md) on $j+1$ rows and one label. For any positive joint row mark the initial occupied mass is positive by the cut of $F$, and all $j$ required orientations can be prescribed. Apply this to a contrary vanishing sublevel. For $j=1$ the second moments in (15) thus vanish together, with no bound on $Q_*$. One cannot cancel $D$ in the equality of nonzero moments. The two sides of (15) sum over different roles of the row $x$.

## 6. Finite accounting

[DATA] [Checks](check_mixed_to_full.py), seed 1157468, compared the two parametrizations in both input orders on 130 partial boards. Of 39,115 candidate lifts, 26,521 survived the first required incidence. There were 13,963 valid baseline slots including 4,772 sign failures. On the mixed side the 3,199 sign checks after angle and hole tests included 585 comparison errors. On random bounded matrices there were 56,100 Gram entries and 1,668 cut inequalities with exact signed cut maxima. These finite checks keep the exceptions and make no asymptotic inference. The two spectral cutoffs and the pair approximations are hand arguments.

## 7. A dichotomy on label squares

[PROOF, provisional] Keep the half regime, $N=o(n^3)$ and just $K_\sigma=o(1)$ for either one sign. Define the directed scores with full denominators by
$$
          q_{bs}=\frac1n\sum_{\tau\text{ at }(b,s)}(Q_\tau)_+ .
$$
Here $b$ is the outer label and $s$ the internal label. Replacing the positive part by the signed score costs $o(1)$ in mean absolute error over $b,s$, by [centre split §2](../centre-split.md) and the two baseline errors. We obtain the following alternatives.

* If on **one** label square $S\times S$, $|S|=\Omega(n)$, we have $\mathbb E_{bs}1_{b,s\in S} q_{bs}=o(1)$, then (9) holds globally in **both** input orders.
* Suppose instead that at least one of the two full $\mathcal G$ octahedral averages has positive lower limit. For every sequence of dense label sets $S$, on a further extraction of every subsequence there are $T\subset S$, $|T|=\Omega(n)$, with
$$
    \lim_{\delta\downarrow0}\limsup_n
        \Pr_{b,s\in T}\{\min(q_{bs},q_{sb})\le\delta\}=0 .          \tag{16}
$$
This gives both orders, on the same square. The threshold may depend on the tolerated exceptional proportion. It does not assert a uniform positive lower bound on every pair. One can use the second statement on a subsequence where a full octahedral average stays positive.

### 7.1. Low ordered scores and the mixed cut

Let $D(b,s)$ be any zero-one mask, allowed to vary with $n$. Define $\mu_{bs}=\nu(1_{e_i\ne e_r} K_{bs}(i,r))$ for the actual occupied array $R$ in (6). Then
$$
         \mathbb E D q=o(1)\quad\Longrightarrow\quad
                    \mathbb E D\mu=o(1).                            \tag{17}
$$
In the notation of §3 use just the first triangle $\tau$. The indicator of the union of the two baseline events on its tests has mean count $n/4+o_{L^1(\tau)}(n)$, and the number of positive $W$ signs is $|A_b|/2+nQ_\tau/4$. The baseline falling outside the latter set costs $o(n^4)$ globally. Hence the symmetric difference costs $o(n^4)$ on $D$. At $p=i$ on the mixed pairs of §3, the exact baseline is $g(i,t)=\sigma$, since $F(i,s)=1$ and $H(s,w)=0$. This gives $C_0 B=\sigma A$, i.e. $K_{bs}(r,i)=\sigma C_0$, except on negligible mass on the mask. Skew at both labels covers the other row order at these **same ordered labels**. The cut of $g$ proves (17). By the row flip, $\mathbb E|\mu_{bs}-\mu_{sb}|=o(1)$, so (17) holds also for the minimum of the two scores, by splitting the mask into its two minimizing orders.

### 7.2. Propagation from one square

More generally if $\mathcal O(1_S R)=o(1)$ for one dense $S$, then (9) holds globally in that input order. Indeed (8) holds with this label restriction. In §4 restrict just the summation over $s$ to $S$, **leaving $b$ unrestricted**. The two counts $1/8,1/16$ become $|S|/(8n),|S|/(16n)$, since the mark at $s$ is included in the first two cuts and in (8). Formula (12) then uses only $1_S R$. This proves vanishing of the pair-test supremum on the whole inactive part.

On an arbitrary model extraction of §5 this forces $(1-F(a,b))L_b(a,p)=o_{L^2}(1)$ by testing against a fixed approximation to that part. Apply (15) with $j=1$ and $\Phi(x)=x^2$. The positive lower tail of $D$ gives vanishing of the occupied model in $L^2$ too. This proves (9) on every such extraction, hence on the sequence. In particular applying §§1–2 to $1_S R$ with (17) proves the first assertion of §7. The opposite input order uses the same $q_{bs}$ since each triangle and probe transpose with $b,s$ unchanged.

### 7.3. Pair masks in the Gram argument

In (4) one may additionally impose any mask $D(b,s)$, provided
$$
       \mathbb E_{ijbs}D(b,s)1_{b,s\in S_{ij}}
$$
has positive lower limit. To see this freeze $j$ and split by the sign $h(s,P_b j)$, defined on the domain. Force $h(b,P_s i)$ to equal that sign by [moving glue §§1,3](moving-glue.md), using the Latin inputs $i,s$ and free test $b$. The two side restrictions are on $(i,s)$ and $(i,b)$ since $j$ is fixed. The mask and prescribed comparison sign use $(s,b)$, so they are allowed as well. If the desired mass vanished, a sign and a fibre $j$ could be chosen with positive initial mass and vanishing final mass by averaging. This contradicts moving glue. The flip at $i$ again gives $e_i\ne e_j$ up to negligible error. This argument forces a mismatch, with no demand on its direction.

Take the orientation with positive lower octahedral limit. By §7.2, $\mathcal O(1_S R)$ has positive lower limit for every dense $S$, since otherwise a subsequence would force (9). Use the Gram matrices and the two spectral cutoffs of §2 on this restricted family. On an extraction with convergent mean eigenvalues, take fixed $m$ as there, and now let $L$ tend to infinity sufficiently slowly that the intermediate energy bound still holds. This is possible by the bound for every fixed $L$. The chosen classes $S_{ij}\subset S$ have mean square density at least $c=(d/(4q))^2>0$. On $b,s\in S_{ij}$ we have $C_{ij}(b,s)\ge d/4$ except on $o(1)$ of all quadruples, by the final tail estimate.

Consequently, for every sequence $\delta_n\downarrow0$,
$$
  \mathbb E_{ijbs}1_{b,s\in S_{ij}}
                1_{\min(q_{bs},q_{sb})\le\delta_n}=o(1).            \tag{18}
$$
Otherwise use this low-score pair mask in §7.3. A positive mass of mismatches would have $C^2\ge d^2/16$, whereas the masked (3) and (17) make that integral negligible. Equivalently (18) holds in the iterated lower-tail sense.

To obtain a single class per order, start with the positive fraction of $(i,j)$ with $|S_{ij}|/n\ge\sqrt{c/2}$. Among these pairs the mean conditional bad probability in (16) tends to zero in the iterated sense by (18). Choose decreasing positive thresholds $\delta_k\to0$ so that for all large orders the fraction of these pairs with bad probability above $2^{-k}$ at threshold $\delta_k$ is below $2^{-k-1}$. A union bound over a slowly growing initial segment gives a class satisfying all the corresponding bounds.

In particular for **each fixed** $\varepsilon>0$ there are $c_\varepsilon,\delta_\varepsilon>0$ such that at every sufficiently large order one can find $T\subseteq S$ of size at least $c_\varepsilon n$ with both directed scores above $\delta_\varepsilon$ on at least $1-\varepsilon$ of its ordered pairs. Otherwise choose a contrary subsequence with the two attempted constants tending to zero, then use (16) on a further extraction. This last assertion is uniform over $S$ at any fixed lower density, by the same selection argument. The class for this version may depend on $\varepsilon$. In (16) a single class per order works at all scales along the extraction. Its size constant can depend on the limiting spectra.

### 7.4. Deletion in both directions inside the same square

Under the second hypothesis in §7, for any fixed $0<\varepsilon<1$ choose $c,\delta>0$ and $T\subset S$ as there with $|T|\ge cn$ and at most $\varepsilon/2$ exceptional proportion for the two scores at threshold $\delta$. Decrease $\delta$ to at most one if necessary. Put
$$
          \beta=\varepsilon\delta c^2/64,\qquad
          \lambda=\beta\delta^2/16,\qquad D_4=\sum_k\sigma_k(g/n)^4.
$$
Use only triangles with $b,s\in T$. After any deletion of at most $\beta n^3$ occurrences, on at least $1-\varepsilon$ of the ordered pairs in $T^2$, **each** order has at least $\delta n/8$ surviving occurrences with
$$
            Q_\tau>\delta/2,\qquad m_{\rm rem}(\tau)>\lambda/D_4.   \tag{19}
$$
Here $m_{\rm rem}$ counts representations of the same outer triple within the remaining list on $T^2$, across all its internal labels. The threshold may be rounded down for the strict inequality. The set $T$ is chosen before deletion, and the exceptional pairs may change with the deletion.

Indeed each initial good order has more than $\delta n/4$ high-score occurrences by $Q\le2$ and the at most $n$ choices per order. The number of high-score tips is at most $16D_4 n^3/\delta^2$ by [centre split (3a)](../centre-split.md) since the score depends only on the tip. After deletion at most $16\lambda n^3/\delta^2$ high-score occurrences can be at low remaining multiplicity. This is the scored-tip cost of [tip costs §1](tip-costs.md) with the original denominator. Losing an initially good order in (19) costs at least $\delta n/8$ such losses or deletions. Charging its reverse order as well costs a factor two. Thus the additional bad ordered pairs number at most
$$
             16(\beta+16\lambda/\delta^2)n^2/\delta
                    =\varepsilon c^2 n^2/2.
$$
This gives (19). The scale $1/D_4$ diverges by the cut of $g$. No rates for $c,\delta$ are supplied by the extraction. In particular (19) does not give a specified deletion fraction such as one quarter, or a power of $n$ without further spectral information.

[DATA] The [finite checks](check_mixed_to_full.py) also compared both orderings for (15) on 780 tests with one to three probes. They counted 30,101 eligible tuples and charged 23,319 incidence flip defects on the untrimmed boards. These are indexing tests only.

## 8. Uniform signs in the other alternative

Here only (9) in the indicated input order is required. This gives a precise strengthening of [cross patterns §§1,3–4](cross-patterns.md) on that side. Neither arbitrary coincidences of Latin entries nor a joint law of all three shadows is implicit.

Choose a fixed number $a$ of independent rows $i_1,\ldots,i_a$ and $d$ independent labels $b_1,\ldots,b_d$. Write $\mathbf i,\mathbf b$ for their tuples. Select $k$ distinct slots $(\{u,v\},l)$, $u\ne v$, orient each one as $(u,v,l)$, and test
$$
                 g(i_u,P_{b_l}i_v)=\xi_{uvl}\in\{-1,1\}.
$$
Require the cell at $(v,l)$ in each of these tests to exist. Use any further mark of the form
$$
          Z=A(\mathbf i) B(\mathbf b)\prod_{u=1}^a C_u(i_u,\mathbf b)
$$
with all factors bounded by one, including the cell requirements in the $C_u$. For instance one can impose every incidence and nonincidence of the table and every available sign $h(b_m,P_{b_l}i_u)$, even tying many such tests together on the same row. Then
$$
             \mathbb E Z\prod_{\rm slots}1_{\rm test\ passes}
                       =2^{-k}\mathbb E Z+o(1).                    \tag{20}
$$
The error is uniform over these marks at fixed sizes. In an occupied rectangle the orientations omitted from (20) are determined by the flips up to negligible errors. The choice of orientations can depend on the incidence pattern, by splitting over finitely many such patterns.

Indeed expand the indicators into signs on the supported domain. In a nonconstant monomial select one sign and freeze all variables except $i_u,i_v,b_l$. All other signs and all the marks use at most two of these three variables per factor. There is only one orientation in the selected slot. Insert $F(i_v,b_l)$ at no cost and apply (9). With fixed deterministic choices of slots this even bounds the error by $(1-2^{-k})$ times the supremum in (9). Repeated values of independent variables are harmless in this calculation.

For independent occupied edges take a separate row and label index for each edge. Conditional on the specified marks the two directions of each $g$ cross are now in **different slots**. All $a(a-1)$ ordered crosses are fair and independent in (20), even retaining all the $f,h$ crosses. A probabilistic interpretation after conditioning requires that the nonnegative initial mark have mass bounded below. In particular with two independent edges this removes all moments involving a $g$ cross in [six signs §2](six-signs.md) including the last triple product. It gives no independence between the remaining paired $f,h$ signs.

There is also a fixed-label-pair version of [cross patterns (3)](cross-patterns.md). At $b,s$ use coordinates $t=P_b i$, $p\in A_s$. On the whole domain $H(b,t)F(p,s)=1$ the two signs are
$$
                   g(p,t),\qquad g(T_b t,P_s p).
$$
Their four joint indicator matrices differ from one quarter of the domain matrix by $o(1)$ in **mean signed cut over $b,s$**, with the original denominator. Single signs have uniformly vanishing cut by separate injections. For the product one may either use [six signs (12)](six-signs.md) or test (20) on two edges with the two factors $C_u$ depending arbitrarily on both labels. They can realize the cut maxima separately for each pair including the sign of the sum. In particular full support upgrades to equal proportions on arbitrary separate sides at typical label pairs. The missing third sign $g(T_s t,P_b p)$ is not an allowed row factor or a separate slot of these two independent edges. Thus (20) does not by itself count actual reversals.

[Scope] The same argument applies after interchanging $X,Z$ when the dual version of (9) holds. The first alternative of §7 supplies both. Conversely if (20) fails by a fixed positive error, then the displayed monomial bound and Cauchy force a positive lower octahedral average in this orientation. Under a vanishing centre sign this supplies precisely the hypothesis of (19).

[DATA] The [scope checks](check_mixed_to_full.py) verified 1,568 choices of the three free axes through seven rows and seven labels, 112 ordered independent-edge slots and 21,844 indicator expansions.

## 9. Paired survivors with one common successful test

[JOINT PROOF, provisional] The pairs of lists in (19) admit a stronger joint conclusion. Assume $K_\sigma=o(1)$ and positive lower limit of one of the full octahedral averages in §7. Use the input orientation with that positive lower limit. At the two triangles of §3 define the ordered pair indicator
$$
          J(\tau,\rho)=1_{\{g(i,t)=-\sigma,\ g(a,w)g(i,c)=1\}},
 \qquad j_{bs}=n^{-2}\sum_{\tau\in\mathcal M_{bs},\rho\in\mathcal M_{sb}}
                       J(\tau,\rho),                              \tag{21}
$$
where $\mathcal M_{bs}$ is the full list at the ordered pair of labels. We may and do drop pairs with any of the angle errors in §3, including $g(k,t)\ne g(i,c)$. The paired triangles have the three missing outer pairs apiece. No score threshold is imposed in (21).

The test at $i$ on $\tau$ has $F(i,s)=1$, $H(s,w)=0$. Its baseline condition is $A=\sigma$, where $A=g(i,t)$. On $\rho$ take the test at $a$, so $F(a,b)=0$, $H(b,t)=1$. Its second baseline condition is again $g(i,t)=\sigma$, since the middle row of $\rho$ is $i$ and $P_s a=t$. The two comparison products are respectively $g(a,w)g(i,c)$ and $g(a,w)g(k,t)$, hence equal. Thus $J$ records exactly one positive comparison outside the baseline on **both** triangles. For fixed $\tau$ the probes $i$ are distinct as $\rho$ varies, and for fixed $\rho$ the probes $a$ are distinct as $\tau$ varies. This is the first switch of [tip costs §7](tip-costs.md) with either sign.

For a triangle $\tau$ let $E(\tau)$ count its positive tests outside the union of the baselines. By the baseline count and $K_\sigma=o(1)$ as in §7.1,
$$
  \sum_\tau \left|E(\tau)-\tfrac n4(Q_\tau)_+\right|=o(n^4),\qquad
  \sum_\rho J(\tau,\rho)\le E(\tau),\qquad
  \sum_\tau J(\tau,\rho)\le E(\rho).                               \tag{22}
$$
In the last expression the first and second slots of (21) are kept in their indicated order. These estimates do not require distinct tips.

### 9.1. The sharper pair mask

In fact (17) holds with $j$ in place of $q$. On the mixed pairs of §3, if $A=\sigma$ then $C_0 B=1$ except for the baseline failures. If $A=-\sigma$, failure of $C_0 B=-1$ is precisely $J=1$. Thus
$$
   \mathbb E_{bs}D(b,s)\mu_{bs}
              \le 4\mathbb E_{bs}D(b,s)j_{bs}+o(1)                 \tag{23}
$$
for every zero-one mask, since each mismatch costs two on each of the two opposite row orders. As before the submatrix $\sigma C_0$ has negligible cut uniformly, and the total bad incidences, flips and baseline failures cost $o(1)$. In particular the implication holds with $\min(j_{bs},j_{sb})$ by the symmetry of $\mu$ in mean. In (18) therefore use this smaller statistic throughout. All conclusions of §7.3 hold with $j$. For clarity $j_{sb}$ tests the *other* probe on the same pair when the two lists exchange roles.

### 9.2. Retaining pairs

Fix $0<\varepsilon<1$ and a dense label set $S$. Use the last assertion of §7.3 with $j$ and tolerance $\varepsilon/4$ to find constants $c,\delta>0$ and $T\subset S$ of size at least $cn$ on which both orders have $j>\delta$ except on at most $\varepsilon/4$ of the ordered pairs. Decrease $\delta$ if necessary to at most one. Set
$$
             \beta=\varepsilon c^2\delta/64,\qquad
             \lambda=\beta\delta^2/4.                              \tag{24}
$$
Keep only the list on $T^2$ and delete up to $\beta n^3$ occurrences arbitrarily. On at least $1-\varepsilon$ of its ordered label pairs, **in each order** there are at least $\delta n^2/4$ ordered pairs of remaining triangles $(\tau,\rho)$ with
$$
 \boxed{\quad J(\tau,\rho)=1,\qquad
       \min(Q_\tau,Q_\rho)>\delta,\qquad
       \min(m_{\rm rem}(\tau),m_{\rm rem}(\rho))>\lambda/D_4 .\quad}  \tag{25}
$$
In particular each direction supplies at least $\delta n/4$ distinct triangles by the Latin keys. A greedy matching between the two lists for that order supplies at least $\delta n/8$ disjoint pairs, since each choice removes at most $2n$ pairs from consideration. Distinct triangles need not have distinct tips.

Indeed removing all pairs with at least one score at most $\delta$ costs at most $\delta n^2/2$ per ordered label pair plus an error of total size $o(n^4)$ by (22) and the two list sizes at most $n$. Deletions and high-score occurrences of insufficient remaining multiplicity cost at most $(\beta+4\lambda/\delta^2)n^3$ occurrences by [centre split (3a)](../centre-split.md). Each costs at most $n$ pairs as first triangle and $n$ as second triangle in the ordered counts. For an initially good order to drop below $\delta n^2/4$ costs at least $\delta n^2/4$ beyond the first allowance. Counting both this order and its reverse, the additional exceptional pairs are at most
$$
           16(\beta+4\lambda/\delta^2)n^2/\delta+o(n^2)
                         =\varepsilon c^2n^2/2+o(n^2).
$$
This fits the remaining allowance. The chosen square and thresholds precede the deletion. Neither the good ordered pairs nor the matching has to be fixed in advance. The two orders in (25) may use different pairs of triangles. There is no claim of two simultaneously successful probes on the very same pair.

[DATA] The [checks](check_mixed_to_full.py) verified the additional two-sided comparison signs on 3,654 tests including 1,592 common positive tests off baseline, with the baseline failures retained in the identity. All 32,768 combinations of a bipartite graph on $3+3$ positions and a vertex deletion passed the degree charge and greedy matching bounds.

## 10. Simultaneous success at both probes

[PROOF, local calculation] Here is the precise limitation of the four marginal cuts in §9. Take a sequence of product subrectangles of the opposite lists at $b,s$, with masses bounded below in full $n^2$ units at typical label pairs. We require the angle and baseline errors to have vanishing relative mass there. This is automatic outside a negligible set of label pairs for any fixed positive lower size, under $K_\sigma=o(1)$. Take any limiting law on the four normalized signs
$$
          (a_0,b_0,c_0,d_0)=\sigma(A,B,C_0,D).
$$
All four means vanish by the separate injections and the cut of $g$. By the two baselines,
$$
 a_0=1\ \Longrightarrow\ c_0=b_0,\qquad
 b_0=-1\ \Longrightarrow\ d_0=-a_0.
$$
The second uses $p=k$ at $\tau$, with $g(a,u)=-A$ and $g(r,u)=-B$. Let $J_1=J(\tau,\rho)$ and $J_2=J(\rho,\tau)$. Then
$$
   J_1=1_{\{a_0=-1,\ c_0=b_0\}},\qquad
   J_2=1_{\{b_0=1,\ d_0=-a_0\}} .
$$
The reversed law is obtained by the involution $(a_0,b_0,c_0,d_0)\mapsto(-b_0,-a_0,d_0,c_0)$. Write $\zeta=\mathbb E a_0 b_0$, the normalized signed mean of the mixed product. The four masses at $++,+-,-+,--$ are $p,q,q,p$ with $p=(1+\zeta)/4$, $q=(1-\zeta)/4$. Let $x,w$ be the respective $J_1,J_2$ masses on $-+$, and $y,z$ the $J_1$ mass on $--$ and the $J_2$ mass on $++$. The zero means of $c_0,d_0$ give
$$
               y-x=z-w=\zeta/2.
$$
Thus the sharp lower bound from this table with the two success totals fixed is
$$
   \Pr(J_1=J_2=1)\ \ge\
   \left(\frac{\mathbb E J_1+\mathbb E J_2}{2}
                         -\frac{1+\zeta}{4}\right)_+
                   \ \ge\ \left(-\frac{1+3\zeta}{4}\right)_+.        \tag{26}
$$
Indeed only $-+$ can support the intersection. Its minimum is $(x+w-q)_+$ by placing the two subsets at opposite ends of that interval. This works for every feasible choice of the totals, since on the other three classes the free bits can be assigned separately. For the last bound take $x=w=(-\zeta/2)_+$ and $y=z=(\zeta/2)_+$, which are feasible for all $\zeta\in[-1,1]$. Choose the distribution on $-+$ invariant under interchanging its two free bits. This attains the last bound even with reversal symmetry.

In particular a bias below $-1/3$ by a fixed margin on a positive subrectangle does force simultaneous success there. A nonzero mixed cut alone gives no such inference from these constraints. For example $\zeta=1/2$ allows both success totals $1/4$ with disjoint supports. This is a local sign law only. It does not construct a Latin host satisfying all the other identities.

[DATA] [Checks](check_mixed_to_full.py) covered 39,485 integral four-sign tables on populations up to 54 and verified the predicted minimum in each of 405 choices of population and bias.
