# Hiding a label and testing both signs of a posterior

[JOINT CONSEQUENCE, provisional hand proof] This combines the individual centre comparisons in [centre split](../centre-split.md), the finite optimizer of [posterior probes §2](../posterior-probes.md), the two activation bounds of [flipped activation §1](flipped-activation.md), the simultaneous bipartition from [diamond transfer §4](diamond-transfer.md) and the two replacements of [signed erasures §§7–8](signed-erasures.md). The point of keeping the middle label on the output side is that the selected sign has a conditional mean bounded by **two vertex weights**. The posterior minimum-probability test can use these weights even when the matching products have nonzero cut norms.

## 1. Statement

Use the half regime of [half cap §7](../half-cap.md). An order $n$ partial Latin square $E\subset X\times Y\times Z$ has $(1/2+o(1))n^2$ cells and $N=o(n^3)$ sets of four cells on at most seven vertices. Use the shadows $F,G,H$ on $XY,XZ,YZ$, lower case for signs and $P_b:A_b\to B_b$ with inverse $T_b$ for the matching at $b\in Y$. Put $M_t a=s$ when $(a,s,t)$ is a cell. Write $R=1+N/n^2$, $v_*=n/R\to\infty$.

Use the **full** list of triangles
$$
     (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $m=m(a,b,c)$ for the number of representations of this outer triple. Use the uniform occurrence law on the list, and put
$$
  Q_\tau=\frac2n\sum_{p\in A_b}g(a,P_b p)g(p,c),\quad
  \bar Q_n=\mathbb E_\tau Q_\tau,\quad
  \theta_n=\mathbb E_\tau\log m\,/\,\log v_* .
$$
For either fixed $\sigma=\pm1$ suppose $K_\sigma=o(1)$ as in [centre split §1](../centre-split.md). With this output part the centre is $(p,t)$ and its sign is $g(p,t)$. On any subsequence with $\bar Q_n\to\bar Q$ and $\theta_n\to\theta<\infty$,
$$
       \boxed{\quad \bar Q\le .3275+3(2.4\theta)^{1/3}.\quad}        \tag{1}
$$
This remains true with $\theta_n$ computed **after omitting any $o(1)$ probability** of occurrences, using full multiplicities and keeping the original denominator. The mean $\bar Q_n$ is unchanged throughout.

Consequently, if $K_+=o(1)$, then for every fixed $C>0$ and every fixed
$$
  0\le\beta<\beta_0=\frac{(7/3600)^3}{2.4}>3\cdot10^{-9}
$$
we have
$$
  \boxed{\quad \liminf_n\Pr_\tau(m>Cv_*^\beta)>0 .\quad}             \tag{2}
$$
Indeed [centre split (1)](../centre-split.md) gives $\bar Q_n\ge1/3-o(1)$ since the full list has size $(1/8+o(1))n^3$. The gap $1/3-.3275=7/1200$ gives the stated threshold. A contrary subsequence allows omitting just the upper tail and extracting a limit $\theta\le\beta$. In particular $M=n^{-3}\sum_{a,b,c}m^2$ satisfies $M/v_*^\beta\to\infty$ for every $\beta<\beta_0$, by applying (2) at a larger exponent below $\beta_0$.

Thus even subpolynomial $M$ in $v_*$ suffices for $\liminf K_+>0$. No decay rate of a shadow spectrum or product norm is assumed. The larger exponents in signed erasures §6 use additional assumptions. Equation (1) at a missing centre has no accompanying lower bound of $1/3$. These are restrictions on six-edge reversals and their relation to prisms. They do not prove a strict density gap or a four-edge lower bound.

## 2. A pointwise bound in mean absolute error

Write
$$
 m_a(p)=2\mathbb E_s F(a,s)f(p,s)g(p,P_s a),\qquad
 m'_z(t)=2\mathbb E_b H(b,z)h(b,t)g(T_b z,t).
$$
These biases are distinct from the multiplicity. Define
$$
 D_a=\mathbb E_p\min(1,|m_a(p)|),\qquad
 D'_z=\mathbb E_t\min(1,|m'_z(t)|).
$$
All expectations on individual free coordinates are uniform. Clipping costs $o(1)$ in mean by degree concentration. On a fresh uniform symbol $z$ put $\chi=H(b,z)$, $p=T_b z$ on activation, and
$$
 L=g(a,z),\qquad Y_0=\chi g(p,c),\qquad
 X_\tau(p)=\begin{cases}f(p,s)&g(p,t)=\sigma,\\
                         h(s,z)&g(p,t)=-\sigma.\end{cases}
$$
Undefined summands carry zero weight. The first and second tests of [centre split (3)](../centre-split.md), with the angle at $b$, give $LY_0\ge\chi X_\tau$ up to vanishing positive-part error in the triangle and probe average.

We claim that the row law is uniform up to $o(1)$ total variation and that
$$
 B(a,z)=2\mathbb E_{\tau\mid a}\chi X_\tau(T_b z),\qquad
      \left[\,|B(a,z)|-\frac{D_a+D'_z}{2}\,\right]_+=o_{L^1(a,z)}(1).   \tag{3}
$$
Use zero on empty rows. In this step the conditional law is on the full list. The estimate itself only uses the half regime.

Indeed the list may be parametrized by $a,t,b$ with weight $G(a,t)(1-F(a,b))H(b,t)$ up to $o(n^3)$ exceptions, as in [signed erasures §6.1](signed-erasures.md). The angle at $t$ gives the third cell, and either of the other angle failures recovers its triangle. At fixed $a$ the cut of $H$ replaces $H(b,t)$ by $1/2$ in counting rows. Thus the count at $a$ divided by $n^2$ is $1/8+o_{L^1(a)}(1)$ by the other two degrees. We may therefore compute $B$ as $16$ times the sum over triangles at $a$ divided by $n^2$, including the activation and sign, up to $o_{L^1(a,z)}(1)$.

For clarity, the following calculations give an alternative operator formula. For a table $\phi$ on $X^2$ or $Z^2$ respectively define
$$
 \begin{split}
   (J_X\phi)(a,z)&=2\mathbb E_b H(b,z) f(a,b)\phi(a,T_b z),\\
   (J_Z\phi)(a,z)&=2\mathbb E_t G(a,t) h(M_t a,z)\phi(z,t).
 \end{split}
$$
Then in full $L^1(a,z)$,
$$
         B=-\tfrac{\sigma}{2}(J_X m+J_Z m')+o(1)
           =\tfrac{\sigma}{2}(J_X J_X^*+J_Z J_Z^*)g+o(1).            \tag{4}
$$
Here $m,m'$ on the right denote only the two bias tables. For the adjoints in uniform spaces, $J_X^*g(a,p)=m_p(a)$ and $J_Z^*g(z,t)=m'_t(z)$ exactly by relabelling actual cells. Thus the second equality uses just the two skew relations of [angle Gram (1)](angle-gram.md) and bounded $L^1$ operator norms.

To verify the first equality test against any function of $a,z$ of modulus at most one. Expand $2X_\tau=f+h+\sigma g(p,t)(f-h)$. Both linear terms vanish in mean absolute error after summation. For each $a,b$ the labels $s$ occur at most once and $p\mapsto z$ is injective, so these pairings are cuts of $f,h$.

In the first mixed term replace $H(b,t)$ by $1/2$ at fixed $a,p$. Indeed after putting $z=P_b p$ all other weights separate between $b$ and $t$. This leaves
$$
 2\sigma\mathbb E_b H(b,z)(1-F(a,b))m_a(T_b z).
$$
The term from $2(1-F)=1-f$ with coefficient $+1$ is $\sigma\mathbb E_p G(p,z)m_a(p)=o_{L^1(a,z)}(1)$. Use the cut of $G$ at fixed $a$ and $\mathbb E_p m_a(p)=o_{L^1(a)}(1)$. The last assertion follows by averaging the absolute column means of $f(p,s)g(p,t)$ over actual $(a,s,t)$, bounded by the unrestricted sum over $s,t$ by injectivity and small by the cut of $f$. This leaves $-\sigma J_X m/2$.

In the second mixed term keep $p=T_b z$ and replace $1-F(a,b)$ by $1/2$ at fixed $t,z$, since the other weights separate between $a,b$. The result is
$$
 -4\sigma\mathbb E_t G(a,t) h(M_t a,z)
           \mathbb E_b H(b,z)H(b,t)g(T_b z,t).
$$
The inner mean is $m'_z(t)/4+o_{L^1(z,t)}(1)$ by expanding $2H(b,t)=1+h(b,t)$ and using the cut of $g$ on the rows incident with $z$. This gives $-\sigma J_Z m'/2$, proving (4). Finally
$$
 |J_Xm|(a,z)\le2\mathbb E_p G(p,z)|m_a(p)|=D_a+o_{L^1(a,z)}(1)
$$
by the cut at fixed $a$. The dual calculation bounds $|J_Zm'|$ by $D'_z$ up to the same type of error. This proves (3). No pointwise bound on a selected sparse subset of the grid is asserted.

## 3. Absolute posterior means on the full probe space

Let $u$ specify a law on $a$ whose conditional atoms are uniformly $o(1/R)$ and whose averaged atoms are $O(1/n)$. Draw an independent uniform $z$, and put
$$
     \nu(u,z)=\mathbb E[g(a,z)\mid u,z],\qquad q=(1-|\nu|)/2.
$$
For any event of $(u,z)$ of probability $t$ we have, uniformly,
$$
  \mathbb E|\nu|\le .648+o(1),\qquad
  \mathbb E 1_{\rm event}|\nu|\le f_6(t)+o(1),\qquad
  f_c(t)=t(c-t)/(c+t).                                               \tag{5}
$$
In particular the first estimate applies on conditioning on **any positive-mass set of messages**. The second permits events depending on the probe even when their mass is not bounded below.

For the proof put $\vartheta=(1+\nu)/2$. For any such event $U$,
$$
 \left(\mathbb E 1_U\vartheta\right)^2
    \le 2\mathbb E1_U\vartheta(1-\vartheta)+o(1),\qquad
 \left(\mathbb E 1_U(1-\vartheta)\right)^2
    \le 4\mathbb E1_U\vartheta(1-\vartheta)+o(1).                   \tag{6}
$$
These are the two inequalities of [flipped activation (2)](flipped-activation.md) with one more Jensen step. We detail why the second still holds at this count. Write $u_*$ for the maximum atom. For the first bound, given $u$, at a fresh uniform matching $j$ activate a sampled row if its matched symbol lies in $U_u$. The chance of two independent activations is at least the square of the mean. Except for coincidences and the two-positive angle cost $O(Ru_*)=o(1)$ by [fresh flip (3)](../fresh-flip.md), one of the opposite crosses is missing. In each order drop the activation of the row missing that symbol and sum over $j$, giving the integral on the right without its coefficient.

For the second, again use a fresh $j$ and push the row weights through $P_j$ to a measure on symbols with mass $b_j$ (depending also on $u$). Normalize within the measure and weight $(u,j)$ by $b_j$. Let $\phi(p)$ be the resulting probability of a positive sign at row $p$, and $J=T_j(U_u\cap B_j)$. Omit $b_j<\sqrt{Ru_*}$ before normalization. The normalized atoms are $o(1/R)$ and the weighted symbol marginal is $O(1/n)$ by matching uniqueness. Apply the first two-draw argument conditionally before averaging the square, then restore the omitted part at $o(1)$ cost. With full probe denominators this gives
$$
   \mathbb E b_j\left(\int_J\phi\right)^2
                 \le 2\mathbb E b_j\int_J \phi(1-\phi)+o(1).
$$
Here $\mathbb E b_j=1/2+o(1)$. At fixed $u,z$ average in $j$, putting
$$
   B_*=\mathbb E_j b_j H(j,z),\qquad
   A_*=\mathbb E_j b_j H(j,z)\phi(T_j z).
$$
Then $B_*=1/4+o_{L^1}(1)$ and $A_*=(1-\vartheta)/4+o_{L^1}(1)$. Indeed expand $b_j$ via the original row law, use $G(T_j z,P_j a)=1-G(a,z)$ on defined pairs by the angle flip, and replace $\mathbb E_j F(a,j)H(j,z)$ by $1/4$ in mean absolute error. Both errors use only the unconditional row cap and the independent symbol. Cauchy on the left gives a lower bound $(\mathbb E1_U A_*)^2/\mathbb E b_j$. Concavity on the right gives the upper bound $2\mathbb E1_U(A_*-A_*^2/B_*)+o(1)$ with zero at $B_*=0$. This proves (6).

On a subset of $\nu\ge0$ of mass $d$, put $s=\mathbb E1_U|\nu|$. By (6) and Cauchy, $(d+s)^2\le2(d-s^2/d)+o(1)$ if $d$ stays positive. Thus $s\le f_2(d)+o(1)$. On a subset of $\nu<0$ the second inequality gives $s\le f_4(d)+o(1)$. These statements hold also at vanishing mass by boundedness. The functions $f_c$ are concave and $f_c(t)=cf_1(t/c)$, so summing on the two parts of an arbitrary event gives the second bound of (5). For the first, the mean of $\nu$ is $o(1)$ by degrees and the marginal assumption. Thus with $d=\Pr(\nu\ge0)$,
$$
 \mathbb E|\nu|\le 2\min(f_2(d),f_4(1-d))+o(1).
$$
For $d\le .605$ use the increasing $f_2$ up to that point. For $d\ge .605$ use the increasing $f_4$ up to $.395$. The resulting bounds are $33759/52100$ and $56959/87900$, both strictly below $.648$.

For later use the second part of (5) gives on every event of mass $d$ an integral of $q$ at least $d^2/(6+d)-o(1)\ge d^2/7-o(1)$. In particular for fixed $0<\lambda<1/2$,
$$
 \Pr(q<\lambda)\le7\lambda+o(1),\qquad
 \mathbb E 1_{\{q\ge\lambda\}}\log(1/q)\le 1+\log(7/2)+o(1)<2.4+o(1). \tag{7}
$$
Indeed on $q<s$ the bound gives $\mathbb E(s-q)_+\le \max_{0\le d\le1}(sd-d^2/7)+o(1)=\int_0^1(s-2x/7)_+\,dx+o(1)$. Use $-\log q$ continued by its tangent below $\lambda$, a positive convex decreasing function on $[0,1/2]$. It is a constant plus nonnegative multiples of $(s-q)_+$ integrated over $s\in[\lambda,1/2]$, allowing a mass at $1/2$. Integrate the comparison and then bound by the uncontinued logarithm on $2x/7$.

## 4. A weighted use of the diamond comparison

Suppose $K_\sigma=o(1)$ and set $w_z=\mathbb E_u|\nu(u,z)|$ for any law as in §3. We claim
$$
           \mathbb E_a D_a\le 1/2+o(1),\qquad
           \mathbb E_z w_z D'_z\le .331+o(1).                      \tag{8}
$$
The first is [diamond transfer (7)](diamond-transfer.md). The second requires the stronger simultaneous conclusion (6) there on the symbol part. For every fixed $h$ and a typical independent uniform tuple $z_1,\ldots,z_h$, there is one law on cuts of the tuple such that for each $i\ne j$,
$$
   \min(1,|m'_{z_i}(z_j)|)
               \le\Pr(i,j\text{ separated})+o(1).
$$
This follows by coupling two switching classes of the actual tournaments to be reversals. The input is [centre split §5](../centre-split.md) for either sign, used on even-degree graphs of odd size in diamond transfer §§2–4. In particular we need neither independent switches for distinct pairs nor a law on a full host of increasing order.

Multiply by $w_{z_i}$ and sum over **ordered** distinct indices with denominator $h^2$. The left side has expectation $(1-1/h)\mathbb E w_zD'_z$. For each cut write $t\le1/2$ for the smaller side fraction, $\overline w$ for the tuple mean and $w_{\rm small}$ for the sum on this side divided by $h$. The right side before averaging over cuts is
$$
                 t\overline w+(1-2t)w_{\rm small}.
$$
Use the tangent to $f_6$ at $t_0=.432$ with slope $k=6647/8978$ and intercept $b_0=243/4489$. By (5) on the set $w_z>k$,
$$
     \mathbb E_z(w_z-k)_+\le b_0+o(1),\qquad
     \mathbb E_z w_z\le .648+o(1).
$$
Every side, even if chosen after seeing all weights, has $w_{\rm small}\le kt+h^{-1}\sum_i(w_{z_i}-k)_+$. The expected absolute deviations of these two empirical means from their population means are $O(h^{-1/2})$ by independence. Therefore after sending $n$ and then $h$ to infinity the upper bound is at most
$$
 \max_{0\le t\le1/2}\{.648t+(1-2t)(kt+b_0)\}
     \le b_0+\frac{(.648+k-2b_0)^2}{8k}
     =\frac{2467604697649}{7459595750000}<.331 .
$$
This proves (8). A bound on the unweighted average alone would not justify the second estimate.

## 5. The hidden output and the minority conditional mean

Allow any initial deletion of $o(1)$ triangle probability as in §1. Fix a mesh $\epsilon>0$ and partition the rows into finitely many bins of $D_a$ of length at most $\epsilon$. Remove rows with fewer than $n^2/16$ occurrences after the initial deletion. These rows have mass $o(1)$ by the row count in §2. Pass to a subsequence so that bin masses converge and discard bins with zero limiting mass. Let $d_n=1-o(1)$ be the total remaining probability. On the retained list, (3) continues to hold in mean over its row law and the uniform probe. In fact deleting mass $\delta$ from a joint law changes conditional expectations of functions bounded by two by at most $4\delta$ in absolute mean with the **unnormalized surviving marginal**, by comparing the retained and deleted averages at each row. Neither the baseline nor the law of $b,c$ need be unchanged on every row.

Make the bin $i$ public and choose input $a$ and terminal output $(b,c)$. At these stages $z$ is still unsampled. The input prior at fixed bin has atoms $O_\epsilon(1/n)$ with constants also depending on the limiting bin masses. Since $i$ is a function of $a$, relative entropy against uniform product gives on the retained list
$$
 I(a;b,c\mid i)\le I(a;b,c)
   \le \mathbb E_{\rm retained}\log m+O(1)
   \le d_n^{-1}\theta_n\log v_*+O(1).                               \tag{9}
$$
Indeed the empirical density of the triple against uniform product is at most $(8+o(1))m$ by the full count and $d_n\to1$.

Apply [posterior probes (3)–(5)](../posterior-probes.md) separately in each bin with $K=v_*^\alpha$, $0<\alpha<1$, penalty $\gamma>0$, heavy tolerance $\eta>0$ and a fixed bonus exceeding $\gamma\log(2)/\eta$. The message is drawn from $a$ alone. The optimizer bounds the total probability of rewarded messages by $(I(a;b,c\mid i)+\text{bonus})/(\gamma\log K)$. At any remaining message the heavy input mass is below $\eta$, and any tilt of that posterior contracts relative entropy to the terminal alphabet by a factor at most $\gamma$. Discard the rewarded messages and the heavy part at unrewarded ones. The total discarded mass $w$ in original probability, including the preceding deletions, satisfies
$$
                       w\le\theta_n/(\alpha\gamma)+\eta+o(1).        \tag{10}
$$
If the remaining mass tends to zero the bound $\bar Q\le1$ suffices for the estimate before optimization. Otherwise pass to a subsequence where $1-w$ stays positive and use the law conditioned once on survival, denoted by $\mathbb E_0$. Include the public bin in the message $u$. Its conditional row atoms are $O(v_*^\alpha/n)=o(1/R)$ and its averaged row atoms are $O(1/n)$. Thus §§3–4 apply. At fixed retained row survival does not alter the conditional triangle law since every subsequent message and deletion depends only on that row and the message randomness.

At a fixed $u,z$ let $y_-$ denote the mean of $Y=2Y_0$ in the light law conditioned further on the **minority** value of $L$, of probability $q$. Break ties arbitrarily. Put $Z_0=(L-\nu)/(2q)$ on $q\ge\lambda$. We have there the signed identity
$$
                 \mathbb E_0[LY\mid u,z]=\nu y_-+\mathbb E_0[Z_0Y\mid u,z].
                                                                         \tag{11}
$$
Indeed on writing the two conditional means in majority and minority order, the last summand is the majority sign times $1-q$ times their difference. This also applies at a tie.

Write $D_i^+$ for the upper endpoint of the public bin. Let $y(a,z)$ be the conditional mean of $Y$ at the retained row and probe. The comparison in §2 and (3) on the retained law give
$$
        L y(a,z)\ge -(D_i^++D'_z)/2-\operatorname{err}(a,z),
           \qquad \mathbb E_{\rm retained,z}\operatorname{err}=o(1)      \tag{12}
$$
for nonnegative errors. If $\nu>0$ the minority sign is negative, so (12) gives an upper bound on the minority mean. If $\nu<0$ it gives a lower bound. Passing to the light law and conditioning on the minority at $q\ge\lambda$ amplifies integrated error by at most $1/((1-w)\lambda)$ up to a bounded factor. Thus on the retained probes
$$
             \nu y_-\le |\nu|(D_i^++D'_z)/2
                              +o_{L^1(\text{light }u,z)}(1).        \tag{13}
$$
The bin is needed here. A minority conditional distribution of $a$ could otherwise give extra weight to large $D_a$.

Multiply by $1-w$ when integrating. The contribution from $D_i^+$ before the factor $1/2$ is at most $.648(1/2+\epsilon)+o(1)$ by (5) within each bin of nonvanishing light mass and (8) on the original rows. Indeed $(1-w)\mathbb E_0 D_i^+\le\mathbb E_\tau D_a+\epsilon$ and the original row law is asymptotically uniform. There are finitely many bins, so subsequences of vanishing light mass cost $o(1)$. The contribution from $D'_z$ before the factor $1/2$ is at most $.331+o(1)$ by (8) with $w_z=\mathbb E_0|\nu(u,z)|$, dropping the cutoff in both nonnegative bounds. Consequently
$$
       (1-w)\mathbb E_0 1_{\{q\ge\lambda\}}\nu y_-
                    \le .3275+.324\epsilon+o(1).                    \tag{14}
$$

## 6. Cost of the centred summand

We give details including the varying activation in (11). Conditional on $a$, the terminal label $b$ has atom cap $16/n$ on the retained list by the key $a,b,s$. Uniformly for these rows, the cut of $H$ gives
$$
            \mathbb E_z|\Pr(\chi=1\mid a,z)-1/2|=o(1).
$$
The same property holds in mean over $u,z$ for the original full posterior at an unrewarded message and for the light law. For $q\ge\lambda$ it also holds after tilting only the light part onto the minority sign, retaining its original mass $l\ge1-\eta$ and the unaltered heavy part. Indeed the tilted law of $a$ is bounded by $1/\lambda$ times the original posterior pointwise. Apply this bound to the absolute row error before averaging in $z$.

Let $d_0,d_1$ be activation probabilities in the original and modified full posteriors at $u,z$, and $y_0,y_1$ the corresponding active means of $Y_0$, defined as zero at null events. The input divergence is $l\log(1/q)$. By the optimizer's contraction, data processing to the ternary output $Y_0$ and binary Pinsker on the active part,
$$
  \tfrac12 d_1(y_1-y_0)^2\le\gamma l\log(1/q),\qquad
  l|\mathbb E_0[Z_0Y\mid u,z]|=2|d_1y_1-d_0y_0|
        \le2\sqrt{2d_1\gamma l\log(1/q)}+2|d_1-d_0|.
$$
The identity uses the difference of the minority conditional mean and the light mean. The absolute value removes the majority sign. On the cutoff probes the integral of $|d_1-d_0|$ is $o(1)$ and that of $d_1$ is at most $1/2+o(1)$. Thus (7) and Cauchy give
$$
       \mathbb E_0 1_{\{q\ge\lambda\}} Z_0Y
                    \le2\sqrt{2.4\gamma/(1-\eta)}+o(1).            \tag{15}
$$
Here and in (14) the measure on $u$ is the light-survival message law. The estimates on activation are uniform in the averaging law on messages.

On the original triangle law $\mathbb E LY=\bar Q_n$ exactly. The discarded mass contributes at most $w+o(1)$ since its selection precedes the fresh probe and $2|B_b|/n=1+o(1)$ in triangle absolute mean. The omitted light probes cost at most $14\lambda+o(1)$ by (7) and $|Y|\le2$. Combining (10), (11), (14) and (15), and letting first $n$ increase, then $\lambda,\epsilon,\eta$ decrease to zero and $\alpha$ increase to one, gives
$$
                \bar Q\le .3275+\theta/\gamma+2\sqrt{2.4\gamma}.
$$
The same inequality covers a subsequence of vanishing light mass by (10) before the parameter limits. Taking $\gamma=(\theta/\sqrt{2.4})^{2/3}$, with a limit at zero, gives (1).

The ingredient using only one of the two signs is (12). The diamond comparison for (8) is shared by the signs. The extra lower bound from cycles is specific to the occupied sign.

## 7. Checks and limits of the inference

[DATA] [check_hidden_centres.py](check_hidden_centres.py) checks (3)–(4) before dropping either cut error, the degree-dependent terms or the difference between the parametrized and actual lists. It used 84 partial boards, 42,576 raw records, 37,793 excluded records, 11,602 signed grid entries and 168 adjoint tests. These are deliberately irregular boards, with no expectation of asymptotic smallness. It also checked 5,151 concavity comparisons, 5,985 ordered cut scores, 1,280 minority identities including 32 ties, and the rational constants in (2), (5) and (8). The threshold $\beta_0$ is $343/111974400000$. The activation and divergence checks are in [signed erasures §9](signed-erasures.md).

The computations test finite identities and numerical margins. They do not prove the limit exchanges, the cuts or the cited hand proofs. In particular (2) is a positive lower tail at a small power. It does not say that most occurrences have this multiplicity, nor does it combine with the upper tail of signed erasures (1) to cover the intermediate powers.
