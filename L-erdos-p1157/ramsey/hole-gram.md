# Active and missing columns in the same Gram test

[PROOF, provisional hand proof] Use [centre split §1](../centre-split.md) with $N=o(n^3)$ and one vanishing $K_\sigma$ at output $Y$. Parts $X,Y,Z$ have size $n$. Keep the notation $F,G,H$ for the three occupied shadows and $f,g,h$ for their signs. The Latin matching at $b$ is $P_b:A_b\to B_b$ with inverse $T_b$. All expectations use independent uniform coordinates on the full parts unless a different law is indicated. Products with undefined entries are zero.

## 1. A conditional moment identity with any fixed number of probes

At $b,s$ let $I=A_b\cap A_s$, and on $p\in I$ put
$$
          Z_p(x)=g(x,P_b p)g(x,P_s p).
$$
For each fixed $k\ge1$ and $\mathbf p=(p_1,\ldots,p_k)\in I^k$ use the four signed masses
$$
     L_{uv}(b,s,\mathbf p)=
        \mathbb E_x1_{F(x,b)=u,\ F(x,s)=v}\prod_{l=1}^k Z_{p_l}(x),
          \qquad u,v\in\{0,1\}.
$$
Set all four to zero off this domain. Then
$$
    \boxed{\quad L_{11}=(-1)^k L_{01}+o_{L^1}(1)
                       =(-1)^k L_{10}+o_{L^1}(1).\quad}             \tag{1}
$$
The mean absolute errors are in $b,s,\mathbf p$ jointly. This includes arbitrary marks on this entire tuple, even if they do not factor. The same holds after interchanging $X,Z$. For $k=2$ these are the four $g$ tests on the entries of an actual Latin rectangle, probed at a fresh row $x$. The mass with $F(x,b)=F(x,s)=0$ is absent from (1).

### 1.1. A cut at the first positive type

Take $r,p\in I$ with $H(s,P_b r)=1$ and put
$$
 t=P_b r,\quad c=P_s r,\quad a=T_s t,\qquad
 A=g(p,t),\quad B=g(p,c),\quad C=g(a,P_b p).
$$
Here $F(a,b)=0$ up to the flip at $t$. The actual centre at $(p,t)$ has the two crosses $C$ and $g(r,P_s p)=-B$ by the flip at $s$. Thus $A=\sigma$ forces $B=C$ except on $o(n^4)$ choices. This uses the complemented comparison of [centre split §2](../centre-split.md), which counts the double-negative as well as the double-positive crosses. Consequently
$$
                  A(B-C)=-\sigma(B-C)                              \tag{2}
$$
up to the same errors. For every $b,s$ the right side is a difference of two separately reindexed submatrices of $g$, since $r\mapsto P_s r,T_sP_b r$ and $p\mapsto p,P_b p$ are injections on the prescribed sets. Thus the left side with the domain indicator has vanishing mean signed cut in $r,p$ by the cut of $g$.

Replace $AB$ by $AC$ at each of the $k$ probes, keeping $r$ the same throughout. In each replacement freeze the other probes and $b,s$. The rest of the product is a function of $r$ alone. One may also insert any bounded test of $\mathbf p,b,s$ since, on this fibre, it uses only the one free probe. This proves
$$
 \mathbb E_r 1_{r\in I}H(s,P_b r)\prod_l A_l B_l
  =\mathbb E_r 1_{r\in I}H(s,P_b r)\prod_l A_l C_l+o_{L^1(b,s,\mathbf p)}(1)
                                                                    \tag{3}
$$
with the common domain $\mathbf p\in I^k$. Each fixed flip defect has at most $n$ extensions in the four original indices and at most $n^{k-1}$ further probe extensions. No activation of all probes simultaneously has been assumed.

### 1.2. Removing the symbol restriction in cut

Write $\chi_b(\mathbf p)=\prod_l F(p_l,b)$ and
$$
 R_b(x)=\chi_b F(x,b)\prod_l g(p_l,P_b x),\qquad
 S_b(x)=\chi_b (1-F(x,b))\prod_l g(x,P_b p_l).
$$
The left side of (3) is $\mathbb E_r H(s,P_b r) R_b(r) R_s(r)$. On the right change $r$ to $a=T_sP_b r$. The inverse is $r=T_bP_s a$ on $F(a,s)H(b,P_s a)=1$ with $F(a,b)=0$ up to the flip at the common symbol. Thus the right side is $\mathbb E_a H(b,P_s a) S_b(a)R_s(a)$ up to negligible mean error.

For each fixed $r,\mathbf p$ replace $H(s,P_b r)$ by $1/2$ against arbitrary separate tests of $b,s$. This is allowed by the cut bound on $H$ and injectivity in $b$. At fixed $a,\mathbf p$ make the other replacement using injectivity in $s$. Separate tests here may depend on the entire probe tuple. Therefore the matrix
$$
        D_{bs}(\mathbf p)=\mathbb E_x (R_b(x)-S_b(x))R_s(x)
$$
has vanishing mean signed cut in $b,s$ over $\mathbf p$. It has **vanishing mean absolute value** as well. Indeed
$$
  \mathbb E_{bs} D_{bs}^2
     =\mathbb E_x\mathbb E_{bs}D_{bs}(R_b(x)-S_b(x))R_s(x)
     \le \nu_{bs}(D)
$$
because $R_b,S_b$ have disjoint support and modulus at most one. This step upgrades the *difference*, not the two individual replacements of $H$. It avoids a rate assumption on any of the cuts.

Finally on $F(x,b)=1$ each probe factor in $R_b(x)$ equals $-g(x,P_b p_l)$ by the angle flip at $b$, outside an exceptional set of negligible integrated mass. Applying this also at $s$ gives $D_{bs}=L_{11}-(-1)^kL_{01}+o_{L^1}(1)$. Swap the two labels for the last equality of (1).

## 2. A positive remainder and the actual rectangle statistic

Keep $\chi_b$ and define two column functions on $x$ for every $\mathbf p$,
$$
 B_b(x)=\chi_b f(x,b)^k\prod_l g(x,P_b p_l),\qquad
 D_b(x)=f(x,b)B_b(x).
$$
Use the normalized inner product over $x$. Then
$$
      \langle B_b,B_s\rangle =
        4 L_{11}(b,s,\mathbf p)+\langle D_b,D_s\rangle
                                    +o_{L^1(b,s,\mathbf p)}(1).      \tag{4}
$$
In fact the two equal-bit terms cancel on taking the difference, leaving $2(-1)^k(L_{10}+L_{01})$. Both $L_{11}$ and the displayed remainder are positive semidefinite as kernels in $b,s$ for each fixed tuple. This gives a lower bound against *any* weight $w(b,\mathbf p)w(s,\mathbf p)$ of modulus at most one by dropping the remainder after averaging. The error in (4) is even small against arbitrary bounded joint marks. Dropping the remainder against arbitrary such marks is not justified.

At $k=2$ let $\lambda=(P_b p,P_s p,P_b q,P_s q)$ be the entries of a real rectangle. Let $r_\lambda$ count its representations on the full table in this order and let
$$
     c(\lambda)=\mathbb E_x\prod_{l=1}^4 g(x,\lambda_l),\qquad
     \mathcal N=\sum_\lambda r_\lambda^2,\qquad
     \Gamma=\mathbb E_{x,x'}\left(\mathbb E_z g(x,z)g(x',z)\right)^4.
$$
This $\Gamma$ is a fourth power of a row inner product averaged over two rows, distinct from $D_4$ of centre split. All repeated coordinates are included.

For $x$ with $F(x,b)=1$ write $u_{xb}(p)=f(p,b)g(p,P_b x)$, and for occupied $b,s$ at $x$ put $C_x(b,s)=\langle u_{xb},u_{xs}\rangle_p$. Define
$$
        A_X=4\mathbb E_{xbs}F(x,b)F(x,s) C_x(b,s)^2,\quad
        R_X=16\mathbb E_{p,q,x}(\mathbb E_b D_b(x))^2.
$$
The second quantity uses the tuple $(p,q)$ in the definition of $D_b$. We have
$$
 \boxed{\quad A_X+R_X
       =\frac{16}{n^4}\sum_\lambda r_\lambda c(\lambda)+o(1)
       \le 16\sqrt{\mathcal N\Gamma/n^4}+o(1).\quad}               \tag{5}
$$
In particular at $K_+=o(1)$ we may replace $A_X$ by $e_X=\mathbb E_{x,p}m_x(p)^2$ of [angle Gram (6)](angle-gram.md), since its comparison is at an occupied centre. For either bit $A_X\ge e_X^2-o(1)$ by Jensen, using the first Gram moment and normalization $4\mathbb E F(x,b)F(x,s)=1+o(1)$. Both statements have their dual versions.

To prove (5), average (4). On its left the result is $n^{-4}\sum_\lambda r_\lambda c(\lambda)$. On the right
$$
  \mathbb E_{p,q,b,s}L_{11}
    =\mathbb E_{xbs}F(x,b)F(x,s)
         \left(\mathbb E_pF(p,b)F(p,s)g(p,P_b x)g(p,P_s x)\right)^2
            +o(1)
    =A_X/64+o(1).
$$
The first equality uses the two flips. For the second, expand the two $F$ masks. After multiplication by four only the term $C_x(b,s)$ survives in mean absolute error. In each other term the distinct endpoint indices in use among $b,s,P_b x,P_s x$ number at most three with bounded load against uniform product. Indeed any three determine $x,b,s$ by Latin uniqueness. The cut of $g$ in $p$ and a free symbol applies after fixing the other endpoints. The same argument applies before squaring because all terms are bounded. This proves the identity. Finally $\sum_\lambda c(\lambda)^2=n^4\Gamma$ by an independent pair of rows, giving the inequality by Cauchy.

If $A_X$ has positive lower limit, (5) forces $\Omega(n^4)$ actual ordered rectangles simultaneously with **positive** $c(\lambda)$ bounded below and with $r_\lambda\gg1/\Gamma$. Indeed if $A_X\ge\eta>0$, pass to sufficiently large orders, so the signed sum divided by $n^4$ is at least $\eta/32$. Entries with $c(\lambda)\le\eta/64$ contribute at most $\eta/64$. At most $(64/\eta)^2 n^4\Gamma$ tuples have $c(\lambda)>\eta/64$, so removing those of multiplicity below $\eta^3/(128\cdot64^2\Gamma)$ costs at most $\eta n^4/128$. Since $|c|\le1$, at least $\eta n^4/128$ rectangles remain. The $O(n^3)$ rectangles with a repeated row, label or entry may be dropped. The scale $1/\Gamma$ diverges by the cut of $g$. Together with [octahedron diamonds (1)](octahedron-diamonds.md), a positive lower limit for $A_X$ forces $n\Gamma\to\infty$.

## 3. Comparing an occupied Gram entry with a missing column

For $F(a,b)=0$ define
$$
          y_{ab}(p)=2F(p,b)g(a,P_b p)
$$
using zero off the matching. For a triangle $(a,s,t),(r,b,t),(r,s,c)$ with three outer holes, put
$$
       C_{\rm hole}(a;b,s)=\langle y_{ab},u_{as}\rangle_p .
$$
For either vanishing bit we have, in mean absolute error over the full triangle law,
$$
  C_{\rm hole}(a;b,s)=C_r(b,s)+o_{L^1}(1).
                                                                    \tag{6}
$$
At $K_+=o(1)$ this common quantity is $m_a(r)+o_{L^1}(1)$ by [angle Gram (2)](angle-gram.md).

Indeed (2) also gives the equality of the two averages over $p\in I$ at fixed $b,s,r$ in mean absolute error. On the right with product $AC$, multiply by four and expand $2F(p,s)$. The term containing $f(p,s)$ gives exactly $C_{\rm hole}$. The term with no such factor vanishes in mean absolute error by freezing $a,b$ and applying the cut of $g(p,P_s a)$ as $s$ varies, since $P_s a$ is injective. On the left with product $AB$ use the same expansion as in (5). This proves (6).

### 3.1. The opposite tilt

Assume $K_+=o(1)$. For any fixed bounded Lipschitz $\psi$ on $[-2,2]$, the following laws hold in mean absolute error over the indicated active $(a,s)$ or inactive $(a,b)$ respectively,
$$
 \begin{split}
  2\mathbb E_b(1-F(a,b))\psi(C_{\rm hole}(a;b,s))
   &=\mathbb E_r(1+u_{as}(r))\psi(m_a(r))+o_{L^1}(1),\\
  2\mathbb E_s F(a,s)\psi(C_{\rm hole}(a;b,s))
   &=\mathbb E_r (1+y_{ab}(r))\psi(m_a(r))+o_{L^1}(1).
 \end{split}                                                       \tag{7}
$$
The right side in the second line uses an integrated signed weight. It can equivalently use the nonnegative weight $4F(r,b)G(a,P_b r)$ by the cut of $F$ after fixing $a$. Averaging either formula over its indicated pairs at fixed $a$ with normalized weights gives
$$
     4\mathbb E_{bs}(1-F(a,b))F(a,s)\psi(C_{\rm hole}(a;b,s))
       =\mathbb E_r(1+m_a(r))\psi(m_a(r))+o_{L^1(a)}(1).             \tag{8}
$$
Compare [angle Gram (4)–(5)](angle-gram.md), where the corresponding sign is $-m$ and the weight is $1-m$.

Here are the mask details. Insert $2H(b,P_s a)$ on both left sides of (7). To justify this even against a test choosing the sign of the error at the fixed pair, first approximate $\psi$ uniformly by a fixed polynomial on the bounded interval. A power of $C_{\rm hole}$ is an average over independent probes of products separated in $b,s$ at fixed $a$. Freeze all probes. Now apply the cut of $H$ using the injection $s\mapsto P_s a$. The other left-side factors are separate. Take the approximation error to zero after the limit. The inserted mask gives the triangles up to negligible angle errors. Replace $C_{\rm hole}$ by $m_a(r)$ using (6). In the first sum at fixed $a,s$, the eligible $b$ correspond to $r$ with $G(r,t)F(r,s)=1$ by the flip at $t=P_s a$. The resulting weight $4G(r,t)F(r,s)$ equals $1+u_{as}(r)$ after discarding its two linear terms in the integrated sense, by the cuts of $F,G$ at fixed $a$. In the second sum at fixed $a,b$, the eligible $s$ correspond to $r$ with $F(r,b)G(a,P_b r)=1$ up to the same angle losses. The weight reduces as stated above. Formula (8) follows from the first line by the definition $m_a=2\mathbb E_s F(a,s)u_{as}$ and the typical degrees.

As a sign check, averaging (8) and the occupied formula over $a$ gives the same law globally by skew of $m_a(r)$. Thus the opposite signs in (7) are consistent with the earlier global even moments. The derivation of the mixed column law requires the triangle sign comparison, in addition to the result on occupied columns.

## 4. Checks and application

[DATA] [Checks](check_hole_gram.py) on 106 boards in the two input orientations, seed 1157477, kept the exceptions in 148,080 moment and mask expansions and 5,948 mixed column expansions. There were 97,066 actual ordered rectangles in the signed word comparisons, 530 Gram contractions and 350 exact cut comparisons. The boards need not have vanishing centre counts. These computations test the finite changes of variables and the placement of error terms.

[Application] [Square baselines §4](square-baselines.md) uses the signed actual rectangle statistic in (5) as a sufficient test for the polynomial multiplicity statement with arbitrary deletion of one quarter under $K_+=o(1)$. Equation (4) retains a positive semidefinite remainder and gives no basis for setting that remainder to zero.

## 5. All columns on a high-bias row set

[PROOF, provisional hand proof] The extra input here is [moving glue §1](moving-glue.md). Assume $K_+=o(1)$ as in §3.1. Extend $y_{ab}$ to **every** $b$ by the same formula
$$
     W_a(p,b)=2F(p,b)g(a,P_b p),\qquad
     Z_a(b,s)=\langle W_a(\cdot,b),u_{as}\rangle\quad(F(a,s)=1).
$$
For each fixed Lipschitz $\psi$ on $[-2,2]$, on the entire product of $a,b$ one has
$$
 \boxed{\quad
     2\mathbb E_s F(a,s)\psi(Z_a(b,s))
      =4\mathbb E_r F(r,b)G(a,P_b r)\psi(m_a(r))
                                +o_{L^1(a,b)}(1).\quad}            \tag{9}
$$
The second line of (7) already proves this on holes. On $F(a,b)=1$ the flip gives $W_a(p,b)=-u_{ab}(p)-g(p,P_b a)$ up to negligible integrated errors. The last term has negligible inner product with $u_{as}$ in mean absolute error over $a,b,s$ by the cut of $g$ in $p,P_b a$ for fixed $a,s$. Thus use [angle Gram (4)](angle-gram.md) on $-C_a(b,s)$. Its weight $1-u_{ab}(r)$ can be replaced by $4F(r,b)G(a,P_b r)$ in (9). Indeed apply the same flip on $F(r,b)=1$ and remove the two separate linear factors by the cuts in $r,b$ and $r,P_b a$ at fixed $a$. The formula concerns only a fixed Lipschitz test at a time.

Put $e(a)=\mathbb E_r m_a(r)^2$ and let $A_\delta=\{a:e(a)\ge\delta\}$ for fixed $0<\delta<1$. For either sign $\epsilon$, set
$$
          \pi_\epsilon(a,b)=\mathbb E_s F(a,s)
                            1_{\{\epsilon Z_a(b,s)>\delta/16\}}.
$$
Then
$$
    \lim_{\eta\downarrow0}\limsup_n
        \mathbb E_{ab}1_{A_\delta}(a)
               1_{\{\min(\pi_+,\pi_-)(a,b)\le\eta\}}=0.            \tag{10}
$$
In particular this distinguishes arbitrary dense selections of the *columns* on high-bias rows, including selections of holes only.

For typical $a$, $\sup_r|m_a(r)|\le1+o(1)$ by degree concentration and $\mathbb E_r m_a(r)=o(1)$ by the column means of $u_{as}$. The latter follows since $\mathbb E_r f(r,s)g(r,t)$ has negligible absolute mean over independent $s,t$ by cut discrepancy, and each actual pair $(s,t)$ has only one $a$. Thus at such $a\in A_\delta$ each set $I_\epsilon(a)=\{r:\epsilon m_a(r)\ge\delta/8\}$ has density at least $\delta/4$ for large orders. If (10) fails, pass to one sign and a positive-density mark $D(a,b)$ on these typical pairs with the indicated probability tending uniformly to zero. At fixed $a$ the cut of $F$ gives positive mass to
$$
                      D(a,b)1_{I_\epsilon(a)}(r) F(r,b)
$$
after averaging over $a$. The Latin inputs $r,b$ and free test $a$ now allow the two masks in moving glue. Thus $G(a,P_b r)=1$ retains positive mass. In (9) take $\psi(v)=(\epsilon v-\delta/16)_+$ and integrate on $D$. The right side stays positive and the left tends to zero, a contradiction.

### 5.1. Prescribing a label set and a row set of probes

Assume $I\subseteq A_\delta$ and $S\subseteq Y$ have positive lower densities. With $r_{S,\lambda}$ counting ordered rectangles whose two labels belong to $S$, define
$$
 c_I(\lambda)=\mathbb E_a1_I(a)\prod_l g(a,\lambda_l),\qquad
 \Gamma_I=\mathbb E_{a,a'}1_I(a)1_I(a')
                           \left(\mathbb E_z g(a,z)g(a',z)\right)^4.
$$
Then
$$
           \liminf_n n^{-4}\sum_\lambda r_{S,\lambda}c_I(\lambda)>0.
                                                                    \tag{11}
$$
In particular $\Omega(n^4)$ actual rectangles using labels in $S$ have $c_I(\lambda)$ bounded below positively and $r_{S,\lambda}\gg1/\Gamma_I$. The constants can depend on $\delta$ and the density floors. These are counts inside $S$ itself. The row set $I$ prescribes **probes** in the sign average, not either physical row of the rectangle.

Indeed the matrix $U_a(p,s)=F(a,s)u_{as}(p)$ and $W_a1_S$ on probability spaces satisfy
$$
 \mathbb E_{b,s}1_S(b)F(a,s)Z_a(b,s)^2
    =\|(W_a1_S)^* U_a\|_{\rm HS}^2
    \le \sqrt{\mathcal D_4(W_a1_S)\mathcal D_4(U_a)} ,
$$
where $\mathcal D_4$ denotes the sum of fourth powers of singular values with probability normalization. This follows by the Hilbert–Schmidt inner product of the two left covariance matrices. The second fourth sum is at most one. By (10), integrating the left side over $a\in I$ gives positive mass, so $\mathbb E_a1_I(a)\mathcal D_4(W_a1_S)$ has positive lower limit. Expanding it gives exactly 16 times the sum normalized in (11). The previous argument after (5) with $\sum_\lambda c_I^2=n^4\Gamma_I$ gives the simultaneous multiplicity assertion. Cauchy also gives $\mathcal N_S\Gamma_I\gg n^4$ where $\mathcal N_S=\sum_\lambda r_{S,\lambda}^2=o(n^5)$.

In the same proof a completely arbitrary dense mark $D(a,b)$ on $A_\delta\times Y$ forces $\mathbb E_a\mathcal D_4(W_a1_{D(a,\cdot)})$ bounded below. For that version the two label masks may depend on the probe row and cannot simply be pulled outside the signed sum as in (11).

If the first quarter-deletion conclusion of [square baselines §4.2](square-baselines.md) fails, one orientation on a subsequence has $e_X>1.6\cdot10^{-7}$ in lower limit. In that orientation $A_{10^{-7}}$ has positive lower density, and (11) applies for every prescribed dense $S$ and every dense subset of those high-bias probes. This strengthens the unrestricted rectangle consequence of (5).

[DATA] The [same script](check_hole_gram.py) checked 1,039 marked covariance inequalities and 318 signed word expansions with prescribed probes and labels, using the exact factor 16.
