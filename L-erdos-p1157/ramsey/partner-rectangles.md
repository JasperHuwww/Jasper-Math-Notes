# Conditional information and the two ends of a comparison

[PROOF, provisional hand proof for independent audit] We use [diffuse rows §§1,4,6](../diffuse-rows.md) and [flipped activation §1](flipped-activation.md). Sample both endpoints of a high comparison conditionally on a third vertex. Reducing the support of one endpoint by an event of positive probability bounds their conditional mutual information. Revealing a small number of coordinate signs then allows the two means to be tested separately.

## 1. Statement

Use the half regime of [centre split §1](../centre-split.md) with $Y$ the output. Write $F,G,H$ for the indicators on $XY,XZ,YZ$, $f,g,h$ for their signs, $P_b:A_b\to B_b$ for the actual matching and $T_b$ for its inverse. The letter $N$ counts four-edge sets on at most seven points. Put $R=1+N/n^2$ and assume $R=O(\sqrt n)$. Assume that **one** adjacent sign, say $f$, has uniformly integrable squared singular values on the square-root scale,
$$
        \lim_{L\to\infty}\limsup_n n^{-2}
                \sum_{\sigma_i(f)>L\sqrt n}\sigma_i(f)^2=0.
$$
It suffices to assume this on a single positive-density strip on either axis by [strip supply §§2,5](../strip-supply.md). Exchange $X,Z$ for the other sign.

Take any family of distinct triangles
$$
     (a,s,t),\ (r,b,t),\ (r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0,
$$
with multiplicity $m_0(a,b,c)$ in that family. Put
$$
              Q(a,b,c)=\frac2n\sum_{p\in A_b}g(a,P_b p)g(p,c).
$$
For real $0\le\delta<1/2$ and $0<\kappa<1/2-\delta$, assume
$$
                   R\,n^{-1/2+\delta+\kappa}=o(1).
$$
For any fixed $C>0$ the following holds with negligible unconditional exceptions (at each fixed positive excess, only $o(n^3)$ occurrences in the indicated range):
$$
 \boxed{\quad m_0\le Cn^{1/2+\delta}\quad\Longrightarrow\quad
      |Q|\le 15/32+\sqrt{2(\ln 2)\delta/\kappa}+o(1).\quad}        \tag{1}
$$
This upper comparison requires no centre assumption. For $\delta=0$, the same bound $15/32+o(1)$ holds even at $R=o(\sqrt n)$ by using a fixed number of reveals as described in §5. At $R=O(1)$ one may replace $\kappa$ in (1) by $1/2-\delta$ by taking a limit from below. In particular at $N=O(n^2)$ and $\delta=1/4000$ the right side is strictly below $1/2$.

Assuming also that one centre statistic $K_\sigma$ vanishes, almost all triangles on the favourable orders of [strip supply §3](../strip-supply.md) escape this multiplicity range, with both labels in any dense subset of $Y$. See §6 for the precise count, including a power gain for larger configurations. This does not prove a half-density gap.

## 2. A strict bound for diffuse signs

All vector integrals use denominator $n$ on the whole part. Sample either rows $x$ of $g$ or columns $x$ of $g$ according to a conditional law $\pi$ given random data $D$. Write $u_x$ for the corresponding sign vector on the opposite part and $v=\mathbb E(u_x\mid D)$. Assume unconditional atom bounds $O(1/n)$ on $x$ and a uniform conditional bound $\max_x\pi(x)\le u$ with $uR=o(1)$. Then
$$
                         \mathbb E\int v^2\le 15/32+o(1).          \tag{2}
$$
Indeed [flipped activation (2),(4)](flipped-activation.md) gives, with $y=v_+$ and $x_-=(-v)_+$,
$$
 \mathbb E\int (y+y^2)\le 1/2+o(1),\qquad
 \mathbb E\int(1+x_-)(x_--3/4)_+\le1/16+o(1).
$$
Here the parameters of (4) are $r=1/2,s=1/4$. The proof there extends from $R=O(1)$ to $uR=o(1)$. The direct ordered pair cost is $O(uR)$ including coincidences. For the flipped test discard activation weight below $\sqrt{uR}$ instead of $\sqrt u$. The retained conditional atoms are at most $u/\sqrt{uR}$, and the weighted marginal bound is unchanged. The new pair cost is $O(\sqrt{uR})$. All other angle uses in that argument have a fresh independent label and only one sample, so qualitative errors suffice.

The degree estimate gives $\mathbb E\int v=o(1)$. For $0\le x,y\le1$,
$$
 x^2\le(3/4)x+(1+x)(x-3/4)_+/2,\qquad
 y^2+(3/4)y\le(7/8)(y+y^2).
$$
Combine and use the two bounds above to obtain $7/16+1/32=15/32$. This test applies to arbitrary data, including any selection of fixed positive probability satisfying the atom conditions.

## 3. Restriction to the actual matching

Assume in addition that $D$ includes $b$, and that $(b,x)$ has joint atoms $O(1/n^2)$. Put $J_b=B_b$ for row samples and $J_b=A_b$ for column samples. We claim
$$
                     2\mathbb E\int_{J_b}v^2\le15/32+o(1).        \tag{3}
$$
The data can encode vertices besides $b$, and the conditional sample need only have vanishing atoms if $R=O(1)$.

For any fixed positive threshold and arbitrarily small fixed deletion fraction, after deleting that fraction of sample vertices, every unit-ball vector has at most $O(\sqrt n)$ remaining $u_x$ with absolute inner product above the threshold. This is [diffuse rows §§4,6](../diffuse-rows.md), taking both signs. The same holds for the mask signs $j_b=2\,1_{J_b}-1$ after deleting a small fraction of labels. For $h(b,\cdot)$ apply §4 there with source $f^\top$ and common sampled part $Y$. For $f(\cdot,b)$ use its own singular truncation. Delete columns with normalized residual norm above half the threshold, then use Bessel on the truncation, giving even a constant partner bound. We charge exceptional samples to these deletion sets without modifying the data.

Fix a small constant $\eta>0$. At each datum partition its conditional distribution by successive binary splits, until apart from probability at most $\eta$ the leaf distributions have centred covariance operator norm at most $\eta$. All nonempty leaves can be required to have conditional mass at least a constant $c_\eta>0$. Indeed if variance along a unit vector exceeds $\eta$, split the projection at its mean. Each side has mass at least $\eta/8$ since centred projections have magnitude at most two and their two signed first moments are at least $\eta/4$ in magnitude. The expected increase of the squared norm of the mean is at least $\eta^2/4$ by projecting the two shifts and using Jensen. The norm is at most one. After $\lceil 4/\eta^3\rceil$ rounds splitting all unfinished leaves, the remaining unfinished mass is at most $\eta$, since unfinished mass decreases. The extra leaf index enlarges the data, with sampling in the leaf using its original conditional weights. Marginals are unchanged and conditional atoms at most $u/c_\eta$.

Let $w$ be the new conditional mean. Jensen gives $\mathbb E\int_{J_b} v^2\le\mathbb E\int_{J_b}w^2$. On a finished leaf with $\int w^2\ge 1/5$, two independent draws $x,x'$ have
$$
                 \Pr\big(\langle u_x,u_{x'}\rangle<1/10\big)
                                                \le400\eta .
$$
Indeed subtract $\|w\|^2$ by centring one factor and then the other. The expected squared error is at most $4\eta$ by conditioning and the covariance bound. Outside this pair exception and the sample deletions, there are $O(n^{3/2})$ possible ordered pairs. For each of them at most $O(\sqrt n)$ retained labels have
$|\langle j_b,u_x u_{x'}\rangle|>\eta$.
The triple atoms are $O_\eta(u/n^2)=o(n^{-2})$ by the joint marginal of $(b,x)$ and the bound for $x'$ given the enlarged data. Therefore, on these high-energy finished leaves,
$$
           \mathbb E\left|\int j_b w^2\right|\le O(\eta)+o_\eta(1)            \tag{4}
$$
with the indicator of the leaves understood in the expectation. Take deletion fractions at most $\eta$ before the limit, with implied constants in the exceptional mass depending only on the original marginal bounds. On the high-energy leaves use (2), rescaling by their probability if bounded below along a subsequence. If their probability vanishes their contribution is negligible. On the other finished leaves $2\int_{J_b}w^2<2/5$, strictly below $15/32$. Unfinished leaves cost at most $2\eta$. Letting $\eta$ decrease gives (3).

## 4. Paying only for the excess exponent

Suppose on a subsequence that a positive mass at $m_0\le Cn^{1/2+\delta}$ has $\lambda Q\ge q>0$ for a fixed sign $\lambda$. Work with that family. At each $b$ use a bipartite graph on $a,c$ weighted by the number of retained occurrences there. All weighted degrees are at most $n$, since $s$ determines the triangle at either pair $a,b$ or $b,c$. Each original $a$ or $c$ has total incidence at most $n^2$. By the degree estimates discard exceptional $b$ so $d_b=|A_b|/n=1/2+o(1)$ uniformly. Delete a sufficiently small fixed fraction of rows as in §3 so every unit-ball direction has only $O_q(\sqrt n)$ remaining high partners at threshold $q^2/8$. Now iteratively delete vertices in each bipartite graph with remaining weighted degree below $\alpha n$. There are at most $2n^2$ vertices over all graphs so we retain $\Omega(n^3)$ total weight for $\alpha>0$ sufficiently small.

Sample a uniform remaining occurrence, recording $b,c,a$. Given $b,c$, draw a further independent row $a'$ from the same weighted conditional law. The two edge marginals coincide. Put $u_{ba}(p)=g(a,P_b p)$ on $A_b$, and $v_c(p)=\lambda g(p,c)$. Use probability inner product on $A_b$ in this section only. The edge condition is
$$
                 \langle u_{ba},v_c\rangle_{A_b}
                                  \ge q/(2d_b)=q-o(1).
$$
Hence at fixed $b,c$ the expected inner product $\langle u_{ba},u_{ba'}\rangle_{A_b}$ is at least $q^2-o(1)$, by the squared norm of the mean. Retain the event $E$ that this inner product is at least $q^2/2$. Its probability is bounded below. Given $b,a$ on $E$, there are only $O_q(\sqrt n)$ possible $a'$ by the partner bound, testing against $1_{B_b}g(a,\cdot)$ on the full part. Here the factor $d_b$ leaves a threshold at least $q^2/8$. We do not need an analogous support restriction on $c$.

In the law conditioned on $E$ put $D=(b,a)$, $U=a'$ and $V=c$. Entropies are in bits. Then
$$
                I(U;V\mid D)\le\delta\log_2 n+O(1).               \tag{5}
$$
In fact $H(U\mid D)\le\tfrac12\log_2 n+O(1)$. Before restricting to $E$, the conditional atoms of $U$ given $D,V$ are at most $u_0=(C/\alpha)n^{-1/2+\delta}$ by the minimum degree. After restricting, at a fixed $D,V$ this bound becomes $u_0/e(D,V)$ with $e(D,V)$ the conditional probability of $E$ in the original law. Consequently
$$
 H(U\mid D,V)\ge\log_2(1/u_0)
    -\mathbb E_{\rm old}\big[e(D,V)\log_2(1/e(D,V))\big]/\Pr_{\rm old}(E).
$$
Use $0\log(1/0)=0$ and boundedness of the numerator for (5). This is an averaged entropy estimate. We have made no uniform lower probability assertion at individual pairs.

## 5. Sampling coordinates until the conditional covariance is small

Use $L=\lfloor\kappa\log_2 n\rfloor$. Given $D$, take $L$ independent uniform coordinates $p_i$ in $A_b$, independent of $U,V$. Reveal $p_i$ and then $W_i=u_{bU}(p_i)$ in order. Let $D_j$ consist of $D$ and the first $j$ coordinates and bits. The chain rule and the fact that the bits are functions of $D,U$ and the coordinates give
$$
          \sum_{j=0}^{L-1} I(W_{j+1};V\mid D_j,p_{j+1})
                                         \le I(U;V\mid D).
$$
Indeed at each step the independent coordinate costs zero information and the bit reduces the remaining conditional information by exactly the indicated summand. Choose a deterministic $j<L$ at which the summand is at most the right side divided by $L$. Let
$$
       \bar u(p)=\mathbb E[u_{bU}(p)\mid D_j],\qquad
       \bar v(p)=\mathbb E[v_V(p)\mid D_j].
$$
Then
$$
 q-o(1)\le\mathbb E\langle \bar u,\bar v\rangle_{A_b}
                  +\sqrt{2(\ln2)(\delta\log_2 n+O(1))/L}.        \tag{6}
$$
To verify the error, at the fresh coordinate $p$ subtract the two conditional expectations of the sign $W=u_{bU}(p)$ with and without $V$, test by $v_V(p)$ and use Cauchy. The squared difference is at most $2\ln2$ times the relative entropy in bits of the two Bernoulli laws. For success probabilities $s,t$ the relative entropy in natural units as a function of $s$ has second derivative $1/s+1/(1-s)\ge4$ and minimum zero at $t$, giving the inequality including endpoints by limits. Average to get the information summand. The conditional coordinate average uses the same $A_b$ on both sides.

The original conditional atoms of **each** of $U,V$ given $D$ are at most $u_0$ before $E$. For $U$ average the bound given $D,V$, and for $V$ use the other minimum degree. Given $D$ and the first $j$ coordinates in the original law, discard transcripts for which the probability of $E$ together with the recorded bits is below $\xi\,2^{-j}$. There are at most $2^j$ bit strings, so the cost under the conditioned law is at most $\xi/\Pr_{\rm old}(E)$. On the rest the conditional atoms are bounded by $2^j u_0/\xi$. Choose $\xi=\xi_n\downarrow0$ slowly enough that this bound times $R$ tends to zero. Discarding whole transcripts keeps both conditional means unchanged on the remaining data. The pairs $(b,U)$ and $(b,V)$ still have unconditional atoms $O(1/n^2)$ by the original edge marginals and the bounded conditioning cost.

Apply (3) to the conditional distribution of $U$ and to that of $V$. For $U$ push the integral on $A_b$ to $B_b$ by $P_b$. For $V$ the global sign $\lambda$ makes no difference to the square. Since $d_b=1/2+o(1)$ uniformly and the discarded probability is negligible,
$$
     \mathbb E\langle\bar u,\bar v\rangle_{A_b}
       \le \tfrac12\mathbb E\big(\|\bar u\|_{A_b}^2+\|\bar v\|_{A_b}^2\big)
       \le 15/32+o(1).
$$
This proves (1) by (6). At $\delta=0$ and $R=o(\sqrt n)$ take any fixed $L$ in the same proof, then let $L$ grow. The entropy bound in (5) is a constant independent of $L$, so the error vanishes in this order.

## 6. Consequences for a vanishing centre sign

Assume $N=O(n^2)$, one adjacent sign as in §1 and $K_\sigma=o(1)$ for either sign. Keep both $b,s$ in an arbitrary set $S$ of density bounded below. In this paragraph take the full input parts and the multiplicity $m_S$ within this restriction. Write
$$
              d_{bs}=\frac2n\sum_{p\in A_b}f(p,s)h(s,P_b p).
$$
By [strip supply §3](../strip-supply.md) with $I=X$, for sufficiently slowly vanishing $\eta_n>0$ the orders $d_{bs}\ge-\eta_n$ carry $\Omega(n^3)$ triangles. The restricted multiplicity escapes every bounded range on them. Then [one flat side §§4,6](../one-flat-side.md) gives $Q\ge1/2-o(1)$ outside negligible mass there. These inputs also use only $N=o(n^3)$ for the lower comparison and bounded-list exclusion. We use no upper estimate from those notes.

By (1), at every fixed $\delta\ge0$ satisfying
$$
              \frac{2(\ln2)\delta}{1/2-\delta}<\frac1{32^2},      \tag{7}
$$
all but $o(n^3)$ of these favourable occurrences have $m_S>Cn^{1/2+\delta}$ for every fixed $C$. In particular $\delta=1/4000$ works since $\ln 2<7/10$. For $M_S=n^{-3}\sum m_S^2$ this gives
$$
   M_S/n^{1/2+\delta}\longrightarrow\infty .
$$
Thus for $e=6$ or any fixed $e\ge9$, the number of distinct unordered $e$-sets on at most $e+3$ vertices divided by
$$
                     n^{3+(1/2+\delta)(\lfloor e/3\rfloor-1)}
$$
tends to infinity, by [mixed incidence §1](mixed-incidence.md). For $e=7,8$ the same conclusion holds if in addition the signed cut of $f$ on the whole square or on either positive strip is $O(n^{-1/2})$. For an output strip apply [cut extensions §§1–5](cut-extensions.md) at $l=\lfloor Cn^{1/2+\delta}\rfloor$, using that strip as $S$. To obtain divergence with constants independent of $C$, take one slowly increasing $C_n$ by diagonal selection and apply the counting lemma once at $l=\lfloor C_n n^{1/2+\delta}\rfloor\le n$. For an input strip $I$ we explain the necessary localization below.


Take $S=Y$ for the input strip and put $\rho=|I|/n$, with a positive lower bound. Let $d^I_{bs}$ be the restricted sum defining $d_{bs}$ with $p\in I$, keeping denominator $n$. By [agreement cover §2 (5)](agreement-cover.md) for $P=I$ and the quadrant counts [strip supply (5)](../strip-supply.md), the quantity
$$
     x_{bs}=\frac{2}{|I|}\#\{p\in I\cap A_b:f(p,s)=h(s,P_b p)\}
                 =\frac{\rho+d^I_{bs}}{2\rho}+o_{L^1}(1)
$$
satisfies $\liminf\mathbb E x_{bs}(1-x_{bs})>0$. This input uses the six-cycle argument of [product columns §1](../product-columns.md), without a centre assumption. Consequently for a positive fraction of unordered pairs both orders have $\rho+d^I_{bs}$ bounded below by a positive constant, since $d^I_{bs}+d^I_{sb}=o_{L^1}(1)$. Choose the order favourable for the **unrestricted** $d$ on each of them, using the analogous skew bound there. The number of triangles with $r\in I$ at that order is $n(\rho+d^I_{bs})/8+o_{L^1}(n)$, giving $\Omega(n^3)$ such triangles. These inherit $Q\ge1/2-o(1)$ from the full-list conclusion. Apply (1) to the list with $r\in I$ to get the required mass at its **own** multiplicity exceeding $Cn^{1/2+\delta}$. This use of (1) does not assume that a root of large full multiplicity retains a fixed proportion of its list. Now permute $X,Y$ in [cut extensions §§1–5](cut-extensions.md) and use the same diagonal choice of scale.

All powers here concern larger configurations under the stated assumptions. They do not address sizes four and five, or the possibility of supercritical multiplicity in a half-density host.

## 7. A stronger constant from all thresholds and two directions

One can improve (2) and (3) from $15/32$ to
$$
      d_*=-\frac7{18}+\frac13\ln2+\frac{10}3\ln(6/5)
                         <\frac9{20}.                             \tag{8}
$$
In (1) one can then use the upper bound
$$
       \max_{0\le a\le d_*}
          \left(a+\sqrt{(1-a)\,2(\ln2)\delta/\kappa}\right)+o(1).
                                                                    \tag{9}
$$
In particular all conclusions of §6 hold with
$$
            \boxed{\quad\delta=1/625,\qquad 1/2+\delta=0.5016 .\quad}        \tag{10}
$$
We provide the details separately so the finite-threshold proof can be checked independently.

### 7.1. Integrate the activation constraints

Use the law of §2. For $0\le t\le1$, [flipped activation (4)](flipped-activation.md) gives
$$
 \mathbb E\int(1+v)(v-t)_+\le (1-t)^2/2+o(1),\qquad
 \mathbb E\int(1-v)(-v-t)_+\le (1-t)^2+o(1).
$$
The extension to $uR=o(1)$ is as in §2. For any convex nondecreasing function $\phi$ on $[0,1]$ with $\phi(0)=0$ and finite endpoint slopes, it follows that
$$
 \mathbb E\int(1+v)\phi(v_+)\le\int_0^1\phi(s)\,ds+o(1),\qquad
 \mathbb E\int(1-v)\phi((-v)_+)\le2\int_0^1\phi(s)\,ds+o(1).
$$
Indeed use piecewise linear interpolation with nonnegative hinge coefficients, including the hinge at zero. Each right side follows by integrating the hinge on $[0,1]$. Take the limit at fixed interpolation first, then refine uniformly.

For $\ell=2/3$ use respectively
$$
        \phi_+(s)=\frac{s(s+\ell)}{1+s},\qquad
        \phi_-(s)=\frac{s(s-\ell)_+}{1+s}.
$$
Their second derivatives on the positive pieces are $2(1-\ell)/(1+s)^3$ and $2(1+\ell)/(1+s)^3$ respectively, with an upward derivative jump at the second threshold. The sum of the two left integrands is at least $v^2+\ell v$ pointwise. Since $\mathbb E\int v=o(1)$ the desired bound is
$$
 \begin{split}
 \int_0^1\phi_+(s)\,ds+2\int_0^1\phi_-(s)\,ds
 &= -1/2+\ell+(1-\ell)\ln2\\
 &\quad +2\left((1-\ell^2)/2-(1+\ell)(1-\ell)
                     +(1+\ell)\ln(2/(1+\ell))\right)=d_* .
 \end{split}
$$
This proves (8) for (2). The proof of (3) applies verbatim because $d_*>2/5$. For rational verification of both endpoint comparisons, use the first six terms of
$\ln x=2\sum_{j\ge0} t^{2j+1}/(2j+1)$ for $t=(x-1)/(x+1)$, with the remaining sum at most $2t^{13}/(13(1-t^2))$ for each of $x=2,6/5$. This series follows by integrating the geometric series on $[0,t]$.

### 7.2. Reveal either endpoint

Modify §5. At each step also sample an independent fair coin. At the sampled position reveal **one** bit, the row sign of $U$ on heads or the signed column sign of $V$ on tails. Incorporate the coin in the transcript. For each fixed coin and coordinate the drop in the conditional mutual information between the endpoints equals the information the bit carries about the opposite endpoint, by the chain rule, since it is a deterministic function of the selected endpoint given the current public data. The sum of the expected drops is still bounded by (5). Choose $j$ as before. Conditioned on all sampled coordinates and coins there are still at most $2^j$ bit strings, so the transcript deletion and both marginal bounds are unchanged.

At step $j+1$ denote by $W,Z$ the revealed and unrevealed sign at that coordinate, and by $\bar W,\bar Z$ their means given the transcript so far, the new coordinate and the coin. Write $T$ for the opposite endpoint to the one revealed. In the covariance estimate replace the test $Z$ by $Z-\bar Z$, which is exact since the conditional shift in $\mathbb E[W\mid T]$ has mean zero. Put
$$
     a_n=\tfrac12\mathbb E(\|\bar u\|_{A_b}^2+\|\bar v\|_{A_b}^2).
$$
By the fair coin, $\mathbb E(Z-\bar Z)^2=1-a_n$. Consequently, by the same Bernoulli bound as before,
$$
     q-o(1)\le a_n+\sqrt{(1-a_n)2(\ln2)(\delta\log_2 n+O(1))/L}.
$$
By (3) as improved above, $a_n\le d_*+o(1)$, proving (9). At quadratic count take $\kappa\uparrow1/2-\delta$. For $\delta=1/625$, $2\ln2\cdot\delta/(1/2-\delta)<(7/5)(2/623)$. With this last larger coefficient the function in (9) is increasing on $[0,9/20]$, and
$$
                   (11/20)(7/5)(2/623)<(1/20)^2.
$$
This gives a strict upper bound below $1/2$ and hence (10). The same proof for $N=o(n^{5/2})$ at $\delta=0$ gives $|Q|\le d_*+o(1)$ at $m_0\le C\sqrt n$.


## 8. Count revealed bits separately at each endpoint

This improves the allowable length in §7.2. In (9) we may use **any fixed** $\kappa>0$ such that, for some $\epsilon>0$,
$$
                   R\,n^{-1/2+2\delta+\kappa/2+\epsilon}=o(1).    \tag{11}
$$
In particular at $N=O(n^2)$, take $\kappa\uparrow 1-4\delta$ when $\delta<1/4$. The conclusions of §6 now hold for
$$
     \boxed{\quad \delta=1/320,\qquad 1/2+\delta=161/320.\quad}   \tag{12}
$$
The allowable length is larger because if one endpoint is held fixed, the signs revealed at that endpoint are predetermined.

Here are the changes in the atom estimate. Take the deterministic $j<L$ chosen by §7.2 and expose only the first $j$ public coins and coordinates. Except on probability $o(1)$ each endpoint was chosen at most $(\kappa/2+\epsilon)\log_2 n$ times by Chebyshev. This exception is measurable at the current transcript and does not use any future coin. Write $k_U,k_V$ for these counts. Given the public choices and $D$ write $P(u,v)$ for the joint law **before** $E$, and $T(u,v)$ for the string of bits. Set
$$
           M(u,v)=P(u,v)1_E(u,v),\qquad
           M_t=\sum_{T(u,v)=t}M(u,v).
$$
A conditional maximum atom multiplied by the probability of its transcript is a maximum of unnormalized probabilities. For $U$ its sum over the strings is
$$
 \begin{split}
 \sum_t\max_u\sum_{v:T(u,v)=t}M(u,v)
   &\le\sum_v \sum_t\max_{u:T(u,v)=t} M(u,v)\\
   &\le 2^{k_U}\sum_v \max_u P(u,v)\le 2^{k_U}u_0 .
 \end{split}
$$
An empty maximum is zero. Indeed at fixed $v$ only bits at $U$ can vary, and $P(u\mid v)\le u_0$ when defined. For $V$ the estimate is
$$
 \sum_t\max_v\sum_{u:T(u,v)=t}M(u,v)
     \le 2^{k_V}\sum_{u:\exists v\ M(u,v)>0}\max_v M(u,v)
     \le O_q(\sqrt n)\,2^{k_V}u_0^2.
$$
This uses the restricted support in §4 and $P(u,v)\le u_0^2$ by the two transitions. It makes no claim that the reverse transition given both row endpoints has small atoms pointwise.

Average these inequalities over the original data and public choices on the retained coin counts and divide by $\Pr_{\rm old}(E)$ to get bounds on the expected maximum conditional atoms under $E$. By (11) both expectations times $R$ tend to zero. Discarding $o(1)$ more probability in whole transcripts by Markov at slowly decreasing thresholds gives the required uniform conditional bounds. The endpoint marginals still satisfy the joint bounds with $b$. As in §5 all information estimates are made **before** this deletion. This proves (9) with the length (11). Finally at $\delta=1/320$ we have $\delta/(1-4\delta)=1/316$ and
$$
                     (11/20)(7/5)/316<(1/20)^2,
$$
proving (12). For example one can already take $\kappa=0.98$ and $\epsilon=0.001$ at this exponent and $R=O(1)$. The upper comparison is then bounded strictly below $1/2$.


[DATA] [check_partner_rectangles.py](check_partner_rectangles.py) checked 142 weighted bipartite graphs with 612 anchors, 29,775 information steps in the two directions (3,343 with strictly positive information above numerical tolerance), 40,796 transcript families and 81,592 posterior bounds. It also checked the logarithm bounds and exponent inequalities by rational arithmetic. The graph calculations use numerical tolerances. The finite checks do not prove the asymptotic transfer or positive-mass selection.

[Continuation] [Wider scales](wider-scales.md) gives the agreement-energy argument for positive comparisons with weaker spectral assumptions. The peer [noisy anchors](../noisy-anchors.md) improves §7.1 by allowing a positive intercept in the majorization and changes the observation rule. [Two-phase anchors](two-phase-anchors.md) uses both endpoints with that rule.

