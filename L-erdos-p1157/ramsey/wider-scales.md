# Positive comparisons on nearly favourable orders and weaker strip hypotheses

[PROOF, provisional hand proof for independent audit] We combine the signed agreement calculation of [one product §6](one-product.md) with a lower bound for the energy in that rectangle. This yields a comparison with **both labels restricted** at a polynomial head cutoff on just one adjacent sign. The result is used below with the information argument of [partner rectangles](partner-rectangles.md).

## 1. Positive comparisons

Assume the half regime of [centre split §1](../centre-split.md), $N=O(n^2)$ and $K_\sigma=o(1)$ for one sign with output $Y$. Use the actual matching $P_b:A_b\to B_b$, the three pair signs $f,g,h$ on $XY,XZ,YZ$, and the triangles, multiplicity and comparison of [partner rectangles §1](partner-rectangles.md). Write
$$
      B_M(l)=\sum_{j\le l}\sigma_j(M/n)^2,\qquad
      d_{bs}=\frac2n\sum_{p\in A_b} f(p,s)h(s,P_b p).
$$
Suppose $B_f(\lfloor n^\alpha\rfloor)=o(1)$ for some fixed $\alpha>0$, or the same for $h$ by duality. For **every** fixed $\epsilon>0$ and sequence $S\subset Y$ of density bounded below, there is some $\gamma>0$ such that
$$
   \boxed{\quad \#\{\tau:b,s\in S,\ d_{bs}\ge-\epsilon,\ Q_\tau\ge\gamma\}
                                     \ge \gamma n^3 .\quad}        \tag{1}
$$
This is a positive-mass result. It does not assert that every favourable occurrence has high comparison.

If (1) fails, pass to a subsequence on which the set $\mathcal L$ of all triangles in the two label restrictions and $d_{bs}\ge-\epsilon$ satisfies
$n^{-3}\sum_{\tau\in\mathcal L}|Q_\tau|=o(1)$. Use a diagonal subsequence for the positive part. The negative part is negligible by [fibre descent §2 (4)](../fibre-descent.md). We can assume $\epsilon<1/2$. This list has positive mass by skew of $d$ and the counts $|\mathcal T_{bs}|/n=(1+d_{bs})/8+o_{L^1}(1)$, where $\mathcal T_{bs}$ is the whole list at $b,s$.

Recall the input from [fibre descent §§1,5](../fibre-descent.md). On a positive mass of this list with $d_{bs}\ge-\eta_n$ for sufficiently slowly vanishing $\eta_n$, the **full** multiplicities escape every fixed bound by (14). Thus by its (1), at each fixed $\zeta>0$ the spectral part of $g/n$ above $n^{-\zeta}$ has squared energy bounded below by a positive constant independent of $\zeta$. Indeed $(m/n)^\zeta\ge n^{-\zeta}$, $1+d_{bs}\ge1/2$ there, the tolerance is independent of the exponent, and the internal symbol $t$ appears at most $n^2$ times. This is the argument for (15), and uses no spectral hypothesis on $g$. Take $\zeta$ down slowly and enlarge the rank $\lceil n^{2\zeta}\rceil$ by a subpolynomial dyadic factor to obtain $l=n^{o(1)}$ with
$$
          B=B_g(l)\ge \beta>0,\qquad
          \sqrt l\,\sigma_{l+1}(g/n)=o(1).
$$
The enlargement uses the disjoint blocks of singular squares as in [one product §2](one-product.md). Let $D$ be the first $l$ terms of $g$ restored to entry scale.

## 2. A lower bound in the agreement rectangle

Write $J_{ij}$ for the rows $p\in A_b$ with $F(p,s)=i$, $H(s,P_b p)=j$, and put $\Gamma_{bs}=J_{11}\cup J_{00}$. Let $C_{bs}$ be the symbols $c$ of the triangles at $b,s$, with each $c$ used at most once. Put $Z_{bs}=B_s\setminus B_b$, so $C_{bs}\subset Z_{bs}$. For a rectangle let
$$
           E(P,C)=n^{-2}\sum_{p\in P,c\in C}D(p,c)^2.
$$
The agreement upper estimate is
$$
       \mathbb E_{b,s}1_{\{b,s\in S,\ d_{bs}\ge-\epsilon\}}
                         E(\Gamma_{bs},C_{bs})=o(1).              \tag{2}
$$
To see this, use $D_1=D(p,c),D_2=D(a,P_b p)$ with a triangle $(a,s,t),(r,b,t),(r,s,c)$ and a test $p\in A_b$. With $n^{-4}$ counting measure on the two-label list and tests, [one product §6 (17)](one-product.md) gives
$$
                    \int_{00}(D_1-D_2)^2=o(1).
$$
All its hypotheses in that calculation hold. At the final test against $f$, split at $n^\alpha$ instead of $\sqrt n$, so the head costs $o(1)$ by hypothesis and the remainder $O(\sqrt{l/n^\alpha})$. The opposite switch is applied on the **whole** list with $b,s\in S$. It is not applied on the one-sided order restriction. On $\mathcal L$ the signs $g(p,c),g(a,P_b p)$ are opposite on $00$ except for $o(n^4)$ tests by the baseline in fibre descent (4). The same restricted rank test as for [one product (18)](one-product.md) gives $\int_{\mathcal L,00}(D_1+D_2)^2=o(1)$. Thus $\int_{\mathcal L,00}D_1^2=o(1)$.

The difference $\int_{\mathcal L,11}D_1^2-\int_{\mathcal L,00}D_1^2$ is negligible. On each rectangle replace $D^2$ by $Dg$ with error at most $\sqrt l\,\sigma_{l+1}(g/n)$ by testing the residual against the restricted projection. The difference of row masks is $1_{A_b}(p)(f(p,s)+h(s,P_bp))/2$, a kernel on $p,s$ with vanishing normalized operator norm uniformly in $b$ by the cut bounds. Compose with the kernel of $C_{bs}$ on $s,c$ including the order selection, whose normalized Frobenius norm is at most one. Pair with $Dg$, also of norm at most one. This proves (2).

The new lower estimate, with an error tending to zero in mean absolute value over pairs, is
$$
                     E(\Gamma_{bs},C_{bs})\ge B\,d_{bs}/8-o_{L^1}(1).
                                                                    \tag{3}
$$
Indeed, by nonnegativity this energy is at least
$$
      E(\Gamma_{bs},Z_{bs})+E(A_b,C_{bs})-E(A_b,Z_{bs}).
$$
The three quantities respectively are
$$
         \frac{B(1+d_{bs})}{16},\qquad
         \frac{B(1+d_{bs})}{16},\qquad
         \frac B8
$$
up to mean absolute errors tending to zero. Here are details that allow the row and column selections to depend on both labels. In each rectangle first replace $D^2$ by $Dg$ as above. For each column $c$ the scaled sum of $Dg$ on $A_b$ differs from half its whole sum by $o(1)$ in mean over $b$ uniformly in $c$, since $\|D(\cdot,c)g(\cdot,c)\|_2\le1$ and $f/n$ has vanishing operator norm. The whole sums are $B+o_{L^1(c)}(1)$ by [one product (4)](one-product.md). This proves the last two evaluations using $|Z_{bs}|/n=1/4+o_{L^1}(1)$ and the triangle count. For the first evaluation use the row version on $Z_{bs}$. At fixed $p,b$ remove $H(s,c)$ at cost $o(1)$ in mean over $s$ by testing $h$ on the row multiplied by $1-H(b,c)$. Then remove $1-H(b,c)$ in mean over $b$. The row sum of $Dg$ is $B+o_{L^1(p)}(1)$, and $|\Gamma_{bs}|/n=(1+d_{bs})/4+o_{L^1}(1)$. All these absolute errors were taken before keeping the selected rows or columns.

By (2) and (3), the positive part of $d$ has vanishing mean on $S^2$. Skew gives the negative part as well. Since $\epsilon$ is fixed, the restriction $d_{bs}\ge-\epsilon$ can be dropped in (2), as each rectangle energy is at most one.

## 3. Finishing with a restricted cover

For $L_S(p,c)=\mathbb E_{b,s\in S}1_{\Gamma_{bs}}(p)1_{C_{bs}}(c)$ we need
$$
   \lim_{u\downarrow0}\limsup_n \Pr_{p,c}(L_S(p,c)\le u)=0.       \tag{4}
$$
This is [agreement cover §2](agreement-cover.md) with the following restriction checks.

* For any dense $P\subset X,C\subset Z$ the variables $x=2|P\cap\Gamma_{bs}|/|P|$ and $y=4|C\cap C_{bs}|/|C|$ still have mean $1/2+o(1)$ and negligible positive excess over one. For $x$ use the average over $s\in S$ of $f(p,s)h(s,z)$, small in absolute mean on actual edges by injectivity and the cut bounds. For $y$ sum over real $(r,s,c)$ with $s\in S,c\in C$. The number of $b\in S$ with $F(r,b)=1,H(b,c)=0$ is $|S|/4+o(n)$ in edge mean by the same argument. The number of these real edges is $|S||C|/2+o(n^2)$. The angle errors remain $o(n^3)$.
* The lower bound on $\mathbb E x(1-x)$ still depends only on the two lower densities of $P,S$. Otherwise the real edges $(p,b,z)$ with $p\in P,b\in S$ give a dense family for which their products $f(p,s)h(s,z)$ are almost determined by $b$ on $s\in S$. The proof of [product columns §1](../product-columns.md) uses only values at labels of other edges in that family. All of them belong to $S$, so the same six-cycle contradiction applies.
* The remaining rectangle inequality and bounded sampling argument of agreement cover §2 are unchanged, sampling pairs from $S^2$. In particular the rectangle lower bound is independent of the fixed positive density of $C$, as needed in the sampling argument.

We have $\mathbb E L_S D^2=o(1)$. To handle a possibly unbounded $D$, replace $D^2$ on the defining rectangles by $Dg$. More directly, (4) and Cauchy give
$$
 B=\mathbb E Dg
 \le \Pr(L_S\le u)^{1/2}+\big(\mathbb E L_S D^2/u\big)^{1/2}.
$$
First take $n$ to infinity, then $u$ to zero. This contradicts $B\ge\beta$ and proves (1).


## 4. A range of exponents

Keep the half regime and $N=O(n^2)$. Replace the head assumption by
$$
      w=n^{1/2+\psi},\qquad 0\le\psi<1/6,\qquad
      \lim_{L\to\infty}\limsup_n
           n^{-2}\sum_{\sigma_j(f)>Lw}\sigma_j(f)^2=0.            \tag{5}
$$
This gives $B_f(n^\alpha)=o(1)$ for every $0<\alpha<1-2\psi$ by a fixed truncation. As before a dense strip of either adjacent sign suffices, using [diffuse rows §1](../diffuse-rows.md). Put
$$
             0<\tau<1/2-\psi,\qquad
             l=n^{1/2-\psi+\tau},\qquad
             0<\kappa<1-2\psi-4\tau .
$$
For every fixed $C>0$, any retained family at its own multiplicities $m_0\le Cl$ satisfies
$$
  |Q|\le\max_{0\le a\le9/20}
       \big(a+\sqrt{(1-a)2(\ln2)\tau/\kappa}\big)+o(1)            \tag{6}
$$
outside negligible unconditional exceptions. No assumption on the centre signs is needed for (6).

Here are all changes to [partner rectangles §§2–5,7–8](partner-rectangles.md). The full squared-mean bound (8) there still holds. In the restricted test §3 require conditional atoms $u$ satisfying $un^{2\psi}=o(1)$. Both partner bounds are $O(w)$ by [diffuse rows §§4,6](../diffuse-rows.md). For the mask using $f$ itself apply Bessel to the truncation at $Lw$ after deleting large residual columns. This gives $O_L(w^2/n)=O_L(w)$ for fixed threshold. There are $O(nw)$ good pairs and $O(w)$ bad labels per pair, so the exceptional cost is
$$
                           O(nw^2 u/n^2)=o(1)
$$
at fixed auxiliary parameters. This is the only change needed in the restriction argument.

The anchor in §4 has $O(w)$ possible rows $U$ on the retained event. The two original transitions have atom bounds $u_0=O(n^{-1/2-\psi+\tau})$ by the new multiplicity threshold. Thus (5) there becomes $I(U;V\mid D)\le\tau\log_2 n+O(1)$. Use the coin reveal argument with $\lfloor\kappa\log_2 n\rfloor$ steps as in §§7–8. The two bounds on the expected maximum conditional atoms on typical coin strings become
$$
          O\big(n^{\kappa/2+\xi}u_0\big),\qquad
          O\big(n^{\kappa/2+\xi} w u_0^2\big)
$$
for arbitrarily small fixed $\xi>0$. Both are $o(n^{-2\psi})$ because the larger exponent after multiplication by $n^{2\psi}$ is
$-1/2+\psi+2\tau+\kappa/2+\xi<0$ for small enough $\xi$. This gives the required atom hypothesis after deletion of negligible probability. The information-to-covariance calculation yields (6).

## 5. Multiplicity and extension consequences

Assume one vanishing centre sign in addition to (5), and suppose
$$
              (11/20)\,2(\ln2)\tau/\kappa < 1/400.                \tag{7}
$$
Then the upper bound in (6) is strictly below $1/2$, since the displayed function there is increasing up to $9/20$ under (7). For each dense $S\subset Y$ there are $\Omega(n^3)$ occurrences on the list $b,s\in S$ at its **own** multiplicities $m_S$ with $m_S/l\to\infty$ in the following sense. There is a sequence $C_n\to\infty$ for which a fixed positive mass has $m_S>C_n l$.

Choose $\epsilon>0$ small enough that $(1-\epsilon)/2$ is strictly above the bound in (6). Keep the positive mass in (1). These occurrences, except for $o(n^3)$, satisfy $m_S\ge n^\theta$ for any fixed $2\psi<\theta<1/2-\psi$, by [diffuse rows §2 (4)](../diffuse-rows.md) since $n^\theta=o(n/w)$. The interval for $\theta$ is why $\psi<1/6$ is used. Sample **all** the occurrences at these heavy roots within $S$, before imposing any order or comparison restriction. Then the test of $f(\cdot,s)$ against the discrepancy set at the root has vanishing mean absolute error. In detail the conditional atoms of $s$ are at most $n^{-\theta}$, its marginal atoms are $O(1/n)$, and for each fixed test vector of normalized norm at most one the sum of squared inner products against the truncated columns is at most $L^2 w^2/n$. The weighted squared loss is $O_L(n^{2\psi-\theta})$, and the discarded part is controlled by the marginal and (5). This proves [one flat side (6)](../one-flat-side.md) here.

The two baseline tests and cut estimates of that note §4 consequently give $Q\ge(1+d_{bs})/2-o(1)$ on these roots, outside negligible exceptions. On our retained occurrences this exceeds the upper comparison of (6) by a fixed margin. Thus for every fixed $C$, all but $o(n^3)$ of them have $m_S>Cl$. Diagonal selection gives the assertion.

As a result, for $e=6$ and fixed $e\ge9$ the number of $e$-sets spanning at most $e+3$ vertices is
$$
               \omega_e\big(n^3 l^{\lfloor e/3\rfloor-1}\big)    \tag{8}
$$
by [mixed incidence §1](mixed-incidence.md). Here $\omega_e$ means divergence of the ratio for each fixed $e$. For example one can take $\tau=(1-2\psi)/320$ and $\kappa=0.98(1-2\psi)$ since $\ln 2<7/10$ and $(11/20)(7/5)/(320\cdot0.98)<1/400$.

## 6. A weaker sufficient cut rate for all sizes from six

Take
$$
            \psi=1/650,\qquad \tau=2/650,\qquad \kappa=0.98 .
$$
Then $\kappa<1-2\psi-4\tau$ and (7) holds by $(11/20)(7/5)(2/650)/0.98<1/400$. Here $l=w=n^{1/2+1/650}$. Suppose the signed cut norm of $f$ on either positive strip is $O(n^{-1/2+1/650})$. By [cut extensions §3](cut-extensions.md), the same trimming proof at scale $w$ gives (5) on that strip, hence on the full sign. The $1+n\beta+N/n^2$ of that note is $O(l)$.

For an output strip $S$, the conclusion of §5 gives the needed supply there. Thus [cut extensions §§1–5](cut-extensions.md) at a slowly increasing multiple of $l$ proves (8) for $e=7,8$ too. For an input strip $I$ we give the localization separately. By [strip transfer (1)](../strip-transfer.md),
$D_4(1_Ig)=O(n^{-1/2+1/650})$. By the supported transpose estimate of [strip supply §5](../strip-supply.md), this implies $B_g(n^{1/4})=o(1)$ since the same bound on the restricted head follows by Cauchy. By [fibre descent §5 (15)](../fibre-descent.md), almost every favourable triangle with $d_{bs}\ge-\eta_n$ has $Q$ bounded below by an absolute positive constant, using the full list and $\eta_n\to0$ sufficiently slowly. Only polynomial head decay, in the sense $B_g(n^{1/4})=o(1)$, is needed in that proof. By [partner rectangles §6](partner-rectangles.md), the input rows $r\in I$ meet these favourable orders in positive mass. These triangles therefore have $m\ge n^\theta$ and $Q\ge1/2-o(1)$ outside negligible exceptions by the full-list argument of §5. Apply (6) with the restricted multiplicity for $r\in I$. This gives the required supply with $r\in I$, so the transposed version of cut extensions applies.

The conclusion for all fixed $e\ge6$ at this cut rate still assumes $N=O(n^2)$ and a vanishing bit in the half regime. There is no unconditional existence conclusion for four-edge or five-edge sets here.


[Continuation] For stronger parameters under (5), use [two-phase anchors](two-phase-anchors.md), in particular the second case of §6. [check_two_phase.py](check_two_phase.py) checked 4,560 agreement rectangles with nonnegative integer weights, including the containment and the inclusion-exclusion step of (3). The transfer of the sign norms and the asymptotic cover are hand arguments.

