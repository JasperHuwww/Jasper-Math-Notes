# Successive shifts at a pure power tolerance

[PROOF, provisional hand proof using the local group criterion] We remove the logarithmic loss in [polynomial tolerance](polynomial-tolerance.md) and [chart expansion](chart-expansion.md). At each step we double a **union** of successful tests, allowing any overlaps inside the union. To move a new multiplier past the old shifts in a noncommutative group we first pack their conjugates using a different sample.

## 1. Statement

Use the notation of chart expansion §1. The three lists in a group with bi-invariant distance are individually one-separated. Let $M_q$ be the table of all triples with $\operatorname{dist}(X_x Z_z,Y_i)\le q$ and let $A_\epsilon=E\cap M_\epsilon$ be the actual fine hits. For every fixed $m\ge1$ assume
$$
          0<\epsilon\le 2^{-54}3^{-m},\qquad
          R_m^*=2^{50}3^m\epsilon\le1/16 .
$$
At $N=O(n^2)$, for every three-part box $P$,
$$
               2^m |A_\epsilon\cap P|
                     \le |M_{R_m^*}\cap P|+o(n^2).               \tag{1}
$$
In particular at tolerance $1/b$, the limiting density of fine hits relative to **any** rectangle on two parts of positive size in units of $n$ is
$$
                             O(b^{-\log_3 2}).                   \tag{2}
$$
The order tends to infinity first. No rate uniform in $b$ is intended. The numerical constant here is large, so at moderate $m$ the old bound may still be better.

The proof needs only the exclusion of the short-word gap below. In particular for actual density at least $\delta$ in a rectangle of fixed positive area and $2^m\delta>1$, the tolerance above gives $N\ge n^2\exp(c\sqrt{\log n})$ for all sufficiently large $n$, at some absolute $c>0$ as in polynomial tolerance §5. No structural theorem about a general compact group is used in the improvement to the tolerance.

## 2. First sample and packing of conjugates

Start with any positive-density mark of $A_\epsilon$, of density at least $\gamma>0$. Use the construction and common left normalization of [polynomial tolerance §2](polynomial-tolerance.md). We have a one-separated row set $R$ of size $\gg_\gamma n$, $B=R\cup R^{-1}\cup\{1\}$, and for each required $j$ an $O_{\gamma,j}(n)$ cover of $B^j$ by balls of radius $48j\epsilon$. Every row in $R$ has degree at least $\gamma n/2$ on the original mark. All lengths used for these covers are at most $3200m+5$, so the radii are less than $1/2$. Write $\|x\|$ for distance to the identity.

We use the following conclusion of [polynomial tolerance §5](polynomial-tolerance.md). For any $T\subset R$ with $|T|\gg n$, setting $D=T^{-1}T$, a gap
$$
       \{g\in D^{1600}: s<\|g\|\le 2s\}=\varnothing,\qquad
                  2a\le s\le1/16,\quad a=48(3201)\epsilon         \tag{3}
$$
on a subsequence supplies the lower bound on $N$ stated at the end of §1, along that subsequence. Indeed the only radius requirements in that construction are $2a\le s$, $6\epsilon\le s$, separation after the choice of representatives, and the indicated short products with their linear size bounds. No empirical approximation is required there. Work henceforth along a contrary sequence with no such gaps, for example $N=O(n^2)$. For the quantitative version take a smaller absolute $c$ than the one in that construction and suppose $N<n^2\exp(c\sqrt{\log n})$. The size requirement on $T$ will always be a fixed positive multiple of $n$.

There is $T_0\subset R$, $|T_0|\gg n$, with $D_0=T_0^{-1}T_0$ and the following simultaneous property. Put
$$
            p_j=1600j+2,\qquad w_j=1000p_j^2\epsilon,
                           \qquad 0\le j<m .
$$
For each $j$ every subset of $D_0^{p_j}$ in the ball of radius $1/4$ about the identity separated by distances **greater** than $2w_j$ has size at most $8/\gamma$.

To check this, use the original high-degree symbol list and label list of polynomial tolerance §§2–3. Carry out its sample choice simultaneously at the finitely many lengths $p_j$. More explicitly, on the cover of $B^{2p_j+1}$ use all $2p_j$ thresholds of that proof. With a single list of $\ell$ independent symbols the expected sum of squared empirical errors on all lists of centres and thresholds is at most
$$
              \frac{n}{\ell}\sum_{j<m}2p_j C_{2p_j+1}.
$$
Require the sum to be at most twice this and take $\ell$ sufficiently large for all the mean error tests there. The common record for products of a candidate $t$ with the sampled symbols is unchanged, so there is one $T_0$ working at every length. For any $u\in D_0^{p_j}$, a proportion at least $\gamma/8$ of the original row-symbol pairs give a label hit after inserting $u$ at radius at most $w_j$. Here $w_j<1/8$ by §1. Disjointness for the indicated separated subsets follows as in polynomial tolerance §4.

In particular, given **any** finite set
$$
                  V\subset D_0^{1600j},\quad
                    1\in V,\quad \max_{v\in V}\|v\|\le1/4
$$
of bounded cardinality, we can retain $T_1\subset T_0$, $|T_1|\gg n$, such that
$$
           \operatorname{dist}(v d,d v)\le4w_j
              \quad (v\in V,\ d\in T_1^{-1}T_1).                 \tag{4}
$$
Use $D_0^0=\{1\}$. Fix $t_0\in T_0$ and write $u_t=t_0^{-1}t$. For each $v$, the conjugates $u_t v u_t^{-1}$ lie in the preceding ball and product set for $p_j$. A maximal separated list covers them at radius $2w_j$. Classify $t$ by one covering index per $v$ and retain a largest class. Two members $t,t'$ then give conjugates at distance at most $4w_j$. Multiply on the left by $u_t^{-1}$ and on the right by $u_{t'}$. The difference used is precisely $u_t^{-1}u_{t'}=t^{-1}t'$. The argument uses only the norm and length of the elements in $V$, so their earlier adaptive selection is harmless.

## 3. Second sample for a union

Use one-separated probe lists $L,Z'$ of sizes comparable to $n$ and a finite one-separated target list $Y'$. Require
$$
       LB^{3200}\ \text{covered by }O(n)\text{ balls of radius }a,
 \quad R Z'\ \text{covered by }O(n)\text{ balls of radius }b_0=146\epsilon.
                                                                    \tag{5}
$$
For a finite set $V$ as in §2 let
$$
  H_{V,q}(l)=\Pr_{z\in Z'}\{\exists v\in V:
                         \operatorname{dist}(l v z,Y')\le q\}.
$$
For any fixed accuracy $\zeta>0$ there is $T\subset T_1$ of size $\gg n$ such that all $g\in(T^{-1}T)^{1600}$ satisfy
$$
  \mathbb E_{l\in L}
       \big(H_{V,q}(l)-H_{V,q+\Delta_j}(l g)\big)_+\le \zeta,
   \qquad \Delta_j=2^{45}(j+1)^2\epsilon .                         \tag{6}
$$
This holds for the one current $V,q$ chosen before this second sample. The covering radius $a$ does **not** contain the length of the words in $V$.

Indeed set $q'_0=q$, $q'_{h+1}=q'_h+4a+2b_0+4w_j$ for $0\le h<1600$. On a net of (5) for $LB^{3200}$ use the two thresholds
$$
                    q'_h+a,\qquad q'_h+3a+2b_0+4w_j
$$
for the test with this whole union $V$. It is a single zero-one test. At one centre and threshold an empirical sample of $\ell'$ symbols of $Z'$ has expected squared error at most $1/\ell'$. As in §2 select the half or more of samples with total error sum at most twice the expectation bound. The centres chosen by $lu$ for $l\in L$ at any fixed $u\in B^{3200}$ are distinct, since $2a<1$. By Cauchy, with a large enough fixed $\ell'$ the mean absolute errors on those centres are at most $\zeta/3200$ at each threshold simultaneously for all $u$.

Use the second cover in (5) to encode the $\ell'$ products of $t\in T_1$ with a good sample. For fixed $t$ this record determines the sample since $2b_0<1$. Pigeonhole as in polynomial tolerance §3 to obtain $T$ of size $\gg n$ and a good sample $\mathbf z(t)$ per $t\in T$ with a common record. For $d=t^{-1}t'$ we have $\operatorname{dist}(z_i(t),d z_i(t'))\le2b_0$. Thus
$$
          l u v z_i(t)\ \simeq_{2b_0}\ l u v d z_i(t')
                       \ \simeq_{4w_j}\ l u d v z_i(t').          \tag{7}
$$
The second step is (4). A successful sampled test on the left transfers to the right using the very same $v$. Passing to and from the net on each side raises the radius by $2a$ on each side. This gives
$$
           \mathbb E_l
          (H_{V,q'_h}(l u)-H_{V,q'_{h+1}}(l u d))_+
                    \le\zeta/1600
$$
whenever the two partial products are in $B^{3200}$. Add over the 1600 steps and use
$1600(4a+2b_0+4w_j)\le\Delta_j$. In particular the empirical approximation is never asked to hold for every possible union chosen after the sample.

## 4. Doubling a union while allowing internal overlaps

Start with $V_0=\{1\}$ and $0\le q_0\le4\epsilon$. Define
$$
     q_{j+1}=q_j+\Delta_j,\qquad d_0=0,\qquad
                   d_{j+1}=3d_j+4q_{j+1}.
$$
At stage $j$ the current $V_j$ contains the identity, has at most $2^j$ elements, lies in $D_0^{1600j}$ and has diameter at most $d_j$. Take the subset $T$ of §3 for $V_j,q_j$ and take $g$ by the absence of (3) at
$$
                      s=d_j+2q_{j+1}.
$$
Put $V_{j+1}=V_j\cup g V_j$. Its diameter is at most $d_j+2s=d_{j+1}$ by bi-invariance. It lies in the claimed next power of $D_0$. Any $v,v'\in V_j$ satisfy
$$
                      \operatorname{dist}(v,g v')
                                \ge \|g\|-d_j>2q_{j+1}.
$$
The two unions, tested at $q_{j+1}$, therefore give disjoint successes for each $l,z$. The labels of two successes would be within $d_{j+1}+2q_{j+1}<1$, forcing equality and contradicting this separation. There is **no** disjointness requirement within either union at the new radius. Consequently, by monotonicity on the old branch and (6) on the new branch,
$$
      \mathbb E_l
         (2H_{V_j,q_j}(l)-H_{V_{j+1},q_{j+1}}(l))_+\le\zeta .    \tag{8}
$$

To check all radii, $q_i\le 2^{46} i^3\epsilon$ for $i\ge1$. Since $\sum_{i\ge1}i^3/3^i=33/8$,
$$
 d_m+q_m
   \le 5\cdot 3^m \sum_{i=1}^m 3^{-i}q_i
   \le (165/8)2^{46}3^m\epsilon .
$$
For the stated $2^{50}$ bound use the sharper $q_i\le (2^{45}+4)i^3\epsilon$, which gives $(165/8)(2^{45}+4)<2^{50}$. Thus $d_m+q_m\le R_m^*$. At every step $s\ge2a$ and $2s\le d_{j+1}\le1/16$, and all the disjointness tests above are valid.

Adding (8) with weights $2^{m-1-j}$ costs at most $(2^m-1)\zeta$. A hit in the last union is an unshifted hit within $R_m^*$ by the diameter bound. Sending $\zeta$ down after the order tends to infinity proves
$$
        \mathbb E_{l\in L}
        \big(2^m H_{\{1\},q_0}(l)-H_{\{1\},R_m^*}(l)\big)_+=o(1).
                                                                    \tag{9}
$$
For each fixed $\zeta$ all retained fractions in the argument are positive constants independent of the order. The first sample depends on the original chart. Only the later samples depend on the adaptive unions and the auxiliary tests.

## 5. Consequences and limits

Use (9) exactly as in [chart expansion §§3–5](chart-expansion.md). For clarity, if a box violates (1) with positive excess, restrict to rows individually having positive linear excess. Extract $R$ from their fine actual hits within the box and keep the original label restriction as $Y'$. In the symbol restriction keep only symbols incident to at least $\kappa |R|$ of these rows, with small fixed $\kappa>0$ preserving the total excess. Use these as $Z'$ and $L=R$. For (5) use the length $3201$ cover and the bounded list of representative symbols sharing labels within $R$, as in chart expansion §3. The lower test in (9) dominates the restricted actual hits, the upper test counts the enlarged matches. This contradicts the excess. This reasoning also applies on the contrary sequence for the quantitative growth assertion of §1.

Taking $m$ maximal subject to the condition in §1 yields (2). For any fixed $\delta>0$ the relative free-group collision budget of chart expansion §4 can now be taken to be
$$
                  b_2=2^{54}3^m,\qquad
                     m=\min\{j:2^j>2/\delta\}.
$$
In particular this is $O(\delta^{-\log_2 3})$. At quadratic count there are at least $\delta |U||V|/(2 b_2)$ cell-disjoint witnesses if the initial density on $U\times V$ is at least $\delta$ and both side sizes are positive in units of $n$. As before, separation at precision $1/b_2$ on the remaining relators would contradict (1) while the relative density remains at least $\delta/2$. The row-quotient energy estimate of chart expansion (7) holds with upper radius $R_m^*$ both for $\epsilon$ and for $4\epsilon$ as lower radius, by (9).

This does not supply a chart at the necessary density from a prescribed positive ordinary cube count. In particular an arbitrarily small positive density at every fixed precision does not contradict (2).

## 6. Finite accounting

[DATA] [Checks](code/check_codex_successive_shifts.py) include 2,000 scale steps, 1,296 conjugation tests with 648 noncommuting cases, 28,800 slot comparisons, 3,600 empirical comparisons and 9,000 union tests. In 1,925 comparisons the commutator allowance was needed. Internal overlaps occurred in 3,506 union tests. The finite checks concern the radius and error calculations, not the structural input or the order of the asymptotic limits.
