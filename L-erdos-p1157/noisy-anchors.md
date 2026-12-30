# Conditional information from noisy coordinate observations

[PROOF, provisional hand proof] The anchor, entropy comparison and restriction to the matching are due to the parallel [partner rectangles](ramsey/partner-rectangles.md) argument. Here a sequence of weak binary observations uses an adaptive stopping rule. The amount revealed about the two endpoints can be compared on the scale of their **remaining** conditional variances. We also strengthen the two activation tests by using several thresholds.

## 1. Statement

Use the half regime of [centre split §1](centre-split.md), with output $Y$. Thus the partial Latin square $E$ has $(1/2+o(1))n^2$ edges, and $N$ counts four-edge sets on at most seven points. The signs $f,g,h$ are $2F-1,2G-1,2H-1$ on $XY,XZ,YZ$. We use the cut, degree and angle conclusions of the half regime. Suppose
$$
     R=1+N/n^2=O(n^\nu),\qquad 0\le \nu<1/2,\qquad
     \lim_{L'\to\infty}\limsup_n
          n^{-2}\sum_{\sigma_i(f)>L'\sqrt n}\sigma_i(f)^2=0.
$$
It suffices to impose the spectral hypothesis on any one strip of positive density on either axis by [strip supply §5](strip-supply.md). We can instead use $h$ by exchanging $X,Z$.

Take any family of distinct triangles
$$
       (a,s,t),\quad (r,b,t),\quad (r,s,c),\qquad
                    F(a,b)=G(a,c)=H(b,c)=0 .
$$
Let $m_0(a,b,c)$ be their multiplicity **in that family**. For the actual matching $P_b:A_b\to B_b$ put
$$
           Q(a,b,c)=\frac2n\sum_{p\in A_b}g(a,P_b p)g(p,c).
$$
For each fixed $C>0$, set $L=449/1000$. If $0\le\delta<(1/2-\nu)/2$, then
$$
 \boxed{\quad m_0\le Cn^{1/2+\delta}\quad\Longrightarrow\quad
      |Q|\le L+(1-L)\sqrt{\frac{\delta}{1/2-\nu}}+o(1).\quad}       \tag{1}
$$
Exceptions with any fixed positive excess account for $o(n^3)$ triangles. The implication uses no vanishing centre assumption. At $\delta=1/240$ and $\nu\le1/128$ the upper bound is strictly below $1/2$. We first give a proof with denominator $1/2-\delta-\nu$ valid for $0\le\delta<1/2-\nu$, then remove the loss in the stated range.

## 2. A mean-square bound for diffuse samples

Sample a row or column $x$ of $g$ given random data. Suppose the marginal atoms are $O(1/n)$, and all conditional atoms are at most $u$ with $uR=o(1)$. Write $v$ for the conditional mean of its sign vector. All integrals in this section are on the full part, divided by $n$. Then
$$
                  \mathbb E\int v^2\le L+o(1).                   \tag{2}
$$
Indeed, the marginal bound gives $\mathbb E\int v=o(1)$. For every fixed $t\in[0,1]$, [flipped activation (2),(4)](ramsey/flipped-activation.md) gives
$$
 \mathbb E\int (1+v)(v-t)_+\le (1-t)^2/2+o(1),\qquad
 \mathbb E\int (1-v)(-v-t)_+\le (1-t)^2+o(1).
$$
As in [partner rectangles §2](ramsey/partner-rectangles.md), the first activation costs $O(uR)$ for coincidence and faulty positive pairs. Before normalizing the flipped sampling, discard activation weights below $\sqrt{uR}$. The normalized maximum atom at the retained data is at most $u/\sqrt{uR}$, and the weighted marginal bound still holds by injectivity. Thus the fresh two-sample cost is $O(\sqrt{uR})$ and the one-sample cut and flip replacements are qualitative.

For $a=3/40$, $b=27/40$, use
$$
 P_{\ell,h}(x)=\frac{(x-\ell)_+(x+h)}{1+x}\quad(-1<x\le1),
 \qquad P_{\ell,h}(-1)=0.
$$
Then
$$
 (v-a)(v+b)\le (1+v)P_{a,b}(v)+(1-v)P_{b,a}(-v).
$$
There is equality outside $[-b,a]$. Both functions are convex, since the slope jump at $\ell$ is positive and the nonlinear term to its right is $(1+\ell)(1-h)/(1+x)$. Interpolate from above with eight chords at $t_j=\ell+(1-\ell)j/8$, $0\le j\le8$. Write $s_j$ for the slope on $[t_j,t_{j+1}]$, $s_{-1}=0$. The interpolant is $\sum_{j=0}^7(s_j-s_{j-1})(x-t_j)_+$ with nonnegative coefficients. Put $D(\ell,h)=\sum_{j=0}^7(s_j-s_{j-1})(1-t_j)^2$. Integrate the displayed comparison and use
$$
 ab+\tfrac12D(a,b)+D(b,a)
 =\frac{7775581754078185991607948476693}{17321911408688719578527344640000}
 <L .
$$

Suppose now that the data contain a label $b$ with $|A_b|/n=1/2+o(1)$ uniformly, and $(b,x)$ has joint atoms $O(n^{-2})$. For rows take $J_b=B_b$, for columns take $J_b=A_b$. Then, **in probability over the data**,
$$
                     \frac1{|J_b|}\sum_{p\in J_b}v(p)^2
                                         \le L+o(1).              \tag{3}
$$
Here and below the assertion in probability bounds positive excess. We recall the restriction argument of [partner rectangles §3](ramsey/partner-rectangles.md) to specify the uniformity needed for stopping.

* For any fixed $\eta>0$ remove at most $\eta n$ samples and $\eta n$ labels so that any fixed unit-ball test has at most $O_\eta(\sqrt n)$ remaining partners above threshold $\eta$ in absolute full inner product. This applies both to the sampled sign vectors and the mask signs $2\,1_{J_b}-1$. Use [diffuse rows §§4,6](diffuse-rows.md) for either axis of $g$ and §4 there with $f^\top$ for rows of $h$. For columns of $f$ itself use the singular truncation and Bessel after dropping columns with large residual. Keep the original laws and charge deletions by their marginals.
* Refine each datum by binary splits of its sample distribution until outside mass $\eta$ the conditional covariance operator has norm at most $\eta$. Split a unit projection of variance $>\eta$ at its mean. Each side has mass at least $\eta/8$ since centred projections have magnitude at most two and both signed first moments have magnitude at least $\eta/4$. The weighted squared norm of the mean increases by at least $\eta^2/4$ on that distribution. After $\lceil4/\eta^3\rceil$ rounds the unfinished mass is at most $\eta$, by summing the gains. The conditional atoms on leaves are $O_\eta(u)$ and the marginals are unchanged.
* The restricted squared norm increases in mean under refinement. On a finished leaf of full squared mean norm below $1/5$ the restricted norm squared is at most $2/5+o(1)$. On a higher leaf with mean $w$, two independent draws have inner product at least $1/10$ except with probability at most $400\eta$, by centring one factor and then the other and using the variance bound. Outside deletions there are $O_\eta(n^{3/2})$ possible such pairs. For each, the product of their two vectors has mask correlation above $\eta$ in magnitude for at most $O_\eta(\sqrt n)$ remaining labels. The triple atom bound $O_\eta(u/n^2)$ makes the total exception $o_\eta(1)$. Expanding $w^2$ using these independent draws therefore replaces its restricted average by its full average in mean absolute error $O(\eta)+o_\eta(1)$ on the higher leaves.
* Apply (2) conditional on those higher finished leaves if they have nonvanishing mass, and use boundedness otherwise. Send $\eta$ down to zero. This proves the bound in expectation. Conditioning initially on any contrary set of data of fixed positive mass proves (3), since the conditional law at each such datum is unchanged.

When deleting exceptional pairs of a datum and a sample with total mass $o(1)$, discard first the data losing over half their conditional mass. Renormalization on all other data costs at most a factor two in the conditional atom bounds, preserves marginal bounds up to constants and changes the conditional means by $o(1)$ in averaged norm. Thus it suffices to have the small atom bounds for the remaining subprobabilities.

## 3. The anchor and the entropy upper bound

Suppose $\lambda Q\ge q>L$ on $\Omega(n^3)$ occurrences in the indicated range, for a fixed sign $\lambda$ and a fixed $q<1$. Set
$$
                          t=1/2-\delta.
$$
This use of $t$ as an exponent is local to the argument. As in [partner rectangles §4](ramsey/partner-rectangles.md), form graphs at $b$ with edge $a,c$ weighted by the number of these occurrences there. All weighted degrees are at most $n$, since $s$ determines the occurrence given either $a,b$ or $b,c$. Discard the exceptional $b$ so that $|A_b|/n=1/2+o(1)$ uniformly, and a sufficiently small fixed fraction of rows to obtain the partner bound at $q^2/8$ from §2. Iteratively drop vertices of weighted degree less than $\alpha n$ in each graph. At most $2n^2$ vertices can be dropped, so for sufficiently small fixed $\alpha>0$ the remaining weight is $\Omega(n^3)$.

Choose a uniform surviving occurrence, recording $b,c,a$. Resample $a'$ independently given $b,c$ from the same weighted law. Put $D=(b,a)$, $U=a'$, $V=c$. Use the probability Hilbert space on $A_b$ with vectors
$$
      u_i(p)=g(i,P_b p),\qquad v_j(p)=\lambda g(p,j).
$$
Thus $\langle u_U,v_V\rangle\ge q-o(1)$ uniformly on the support. The same holds for $u_a$ in place of $u_U$. The conditional expected inner product of $u_a,u_U$ given $b,c$ is at least $q^2-o(1)$ by taking the squared norm of their common mean. The event
$$
                   \mathcal E=\{\langle u_a,u_U\rangle\ge q^2/2\}
$$
has probability bounded below. On this event at each $D$ there are only $O_q(\sqrt n)$ possibilities for $U$, by the partner bound with test $1_{B_b}g(a,\cdot)$. Condition on $\mathcal E$ and retain only $D$ at which its original conditional probability is at least a sufficiently small positive constant. The total cost factor is bounded. Both pairs $(b,U),(b,V)$ have atoms $O(n^{-2})$ by the original edge marginals.

Originally $V$ given $D$, and $U$ given $D,V$, have atoms $O(n^{-t})$ by minimum degree and maximum edge weight. Thus after conditioning, uniformly at the retained $D$,
$$
 \max_i\Pr(U=i\mid D),\ \max_j\Pr(V=j\mid D)=O(n^{-t}),\qquad
 \max_{i,j}\Pr(U=i,V=j\mid D)=O(n^{-2t}).                         \tag{4}
$$
Moreover the conditional mutual information in natural units satisfies
$$
                   I(U;V\mid D)\le\delta\log n+O(1).              \tag{5}
$$
Indeed $H(U\mid D)\le \frac12\log n+O(1)$. To lower-bound $H(U\mid D,V)$, the original point mass bound $O(n^{-t})$ must be divided by the conditional probability $e(D,V)$ of the retention event given $D,V$. The resulting loss in mean entropy is bounded by the original expectation of $e\log(1/e)$ divided by the retention probability, hence is $O(1)$. In particular no pointwise lower bound on $e(D,V)$ is used.

## 4. Weak observations and the posterior atom estimate

Fix $0<\epsilon<1/2$. We observe $U$ through random coordinates with independent noise. We give the argument with a stopping target $\tau\log n$ for any fixed $0<\tau<t-\nu$ initially. Given the history $\mathcal H$ including $D$, let
$$
  \bar u=\mathbb E(u_U\mid\mathcal H),\quad
  \bar v=\mathbb E(v_V\mid\mathcal H),\quad
  A=\|\bar u\|^2,\quad B=\|\bar v\|^2,\quad
  c_\epsilon=\frac{\epsilon^2}{2(1-\epsilon^2)} .
$$
If active, take a fresh uniform $p\in A_b$ and then report $z\in\{-1,1\}$ with probabilities
$$
            \Pr(z\mid U,V,\mathcal H,p)=(1+\epsilon z u_U(p))/2 .
$$
Both $p,z$ enter the history. Charge the predictable amount $c_\epsilon(1-A)$ at each active step. Stop once the total charge reaches $\tau\log n$ or after
$$
                  T=\left\lceil\frac{2\tau\log n}
                                      {c_\epsilon(1-L)}\right\rceil
$$
steps. Use dummy observations after stopping.

For each prefix write $\Lambda_i$ for the likelihood of its observations given $D,U=i$ divided by their likelihood given $D$. Then
$$
  \Pr\big(\max_{\text{prefixes}}\log\Lambda_U>
                  (\tau+\kappa)\log n\big)=o(1)
                          \qquad(\kappa>0\text{ fixed}).            \tag{6}
$$
To prove it, expose the actual $U$ at the start for the probabilistic analysis only. The log increment on an active step is
$$
                 \log\frac{1+\epsilon z u_U(p)}
                               {1+\epsilon z\bar u(p)} .
$$
Its conditional expectation given $\mathcal H,U$ is at most
$$
     c_\epsilon\|u_U-\bar u\|^2
       = c_\epsilon(1-A)+2c_\epsilon(A-\langle u_U,\bar u\rangle).
$$
Indeed the Bernoulli relative entropy in its first **mean sign** argument has second derivative $1/(1-x^2)$, bounded above by $1/(1-\epsilon^2)$ here. The increments are bounded, so the centred martingale has expected squared maximum $O_\epsilon(T)$ by the martingale maximal inequality.

To control the last term let $\Sigma$ be the conditional covariance operator of $u_U$ in the probability Hilbert space, with kernel $C(p',p)$. By Bayes' formula the change in $\bar u(p')$ is exactly
$$
                       \frac{\epsilon z C(p',p)}{1+\epsilon z\bar u(p)} .
$$
Averaging its squared norm over $z$ and $p$ gives at least $\epsilon^2\|\Sigma\|_{\rm HS}^2$, since the factor after averaging $z$ is $1/(1-\epsilon^2\bar u(p)^2)$. The posterior mean is a bounded Hilbert-space martingale given the public history. Summing its squared increments gives
$$
       \sum_{j<T}\mathbb E[1_{\rm active}\|\Sigma_j\|_{\rm HS}^2]
                                                      \le\epsilon^{-2}.
$$
At each history,
$\mathbb E(|\langle u_U-\bar u,\bar u\rangle|\mid\mathcal H)
\le\|\Sigma\|_{\rm HS}^{1/2}$ by the variance formula. Thus the sum of the expected absolute errors before multiplying by $2c_\epsilon$ is at most $T^{3/4}\epsilon^{-1/2}=o(\log n)$. The total charge overshoots by at most $c_\epsilon$. This proves (6).

Choose $\kappa$ so small that $\tau+\kappa<t-\nu$. At each prefix remove pairs with $\Lambda_U>n^{\tau+\kappa}$. By (6) the removed mass is $o(1)$ uniformly in the step index. On the remaining subprobability, given the history, both endpoint atoms are $O(n^{-t+\tau+\kappa})$. For $V$ this follows by summing the initial joint mass times $\Lambda_i$ over retained $i$, since the likelihood depends only on $D,U$. The pair marginals with $b$ remain diffuse after trimming as at the end of §2. Apply (3), transporting $u$ to $B_b$ by $P_b$ and ignoring the constant sign of $v$. It follows that
$$
                       A,B\le L+o(1)\quad\text{in probability}    \tag{7}
$$
for the original histories, uniformly over deterministic step indices. Uniformity follows by choosing a contrary sequence of indices. No simultaneous assertion over all histories is necessary.

## 5. Information gained about the other endpoint

Write $\rho=((q-L)/(1-L))^2$. For any active history, the information gained about $V$ from the next observation is at least
$$
           \frac{\epsilon^2}{2}\,
           \mathbb E\big(\|\mathbb E(u_U\mid V,\mathcal H)-\bar u\|^2
                                             \mid\mathcal H\big).
$$
Use the same Bernoulli relative entropy, now with the lower bound one on the second derivative in the first mean argument, and average over the fresh $p$. The conditional expectation on the right, denoted by $J$, satisfies
$$
                   q-o(1)\le \sqrt{AB}+\sqrt{J(1-B)}
$$
by centring $v_V$ and using Cauchy on the conditional covariance. Since
$$
 \sqrt{AB}+\sqrt{\rho(1-A)(1-B)}
      \le \sqrt\rho+(1-\sqrt\rho)(A+B)/2 ,
$$
(7) gives $J\ge \rho(1-A)-o(1)$ in mean negative-part error uniformly at active steps (with the active indicator inside the expectation). More explicitly, on $A,B\le L+\eta$ the loss is $O(\eta)+o(1)$ for small fixed $\eta$, as $1-B$ is bounded below. Elsewhere use boundedness and (7).

The expected total charge is at least $\tau\log n-o(\log n)$. Indeed a history failing to reach the target by step $T$ must have used every step, with $\sum_{j<T}(A_j-L)_+\ge T(1-L)/2$. This event has probability $o(1)$ by (7). The chain rule sums the information gains, and the transcript is conditionally independent of $V$ given $D,U$. Hence
$$
 I(U;V\mid D)\ge (1-\epsilon^2)\rho\,\tau\log n-o(\log n).
                                                                    \tag{8}
$$
With (5), sending $\epsilon$ to zero and $\tau$ up to $t-\nu$ proves $\delta\ge\rho(t-\nu)$, the first version of (1). When $\delta=0$, $R=o(\sqrt n)$ suffices for $|Q|\le L+o(1)$ by the fixed-number argument in [partner rectangles §5](ramsey/partner-rectangles.md), replacing its bound (2) by ours.

## 6. A refinement by initial atom sizes

Assume $2t>1/2+\nu$, as in (1). In the law of §3 let $\pi_i(D)=\Pr(U=i\mid D)$. Fix a small constant $\zeta>0$. Values below $n^{-1/2-\zeta}$ have negligible total probability by the support bound. Partition the remaining values into a bounded number of bins
$$
                   n^{-h-\zeta}\le\pi_i(D)\le n^{-h},
                   \qquad t-O(\zeta)\le h\le1/2+\zeta .
$$
Use disjoint endpoints and fixed mesh $\zeta$, taking a last bin starting at $1/2$ if necessary. On a subsequence some bin has probability bounded below. Condition on this bin and on data $D$ where its conditional mass is at least a sufficiently small fixed positive constant. The new marginal bounds and (4) still hold up to constants. Now the support size at each $D$ is at most $n^{h+\zeta}$ and every remaining atom of $U$ is at least $n^{-h-\zeta}$. The entropy proof of §3 applies to the combined event from the original law, giving
$$
                    I(U;V\mid D)\le(h+\zeta-t)\log n+O_\zeta(1).
$$

Run the same channel at any $\tau<h-\nu$. The atom of $U$ after likelihood trimming is at most $O_\zeta(n^{-h+\tau+\kappa})$, with $\kappa<h-\nu-\tau$. For $V$ no likelihood cutoff is needed. Given $D,U=i$ every atom of $V$ is at most
$$
                    O_\zeta(n^{-2t+h+\zeta})
$$
by (4) and the lower atom bound. This remains true given any observations and after mixing over $U$. It is $o(1/R)$ for sufficiently small $\zeta$ by $2t>1/2+\nu$. Thus (7) and (8) hold. Sending $\epsilon$ down and $\tau$ up gives
$$
                \rho\le\frac{h+\zeta-t}{h-\nu}
                     \le\frac{1/2-t}{1/2-\nu}+O_{t,\nu}(\zeta).
$$
Here $h-\nu$ is bounded below and $(h-t)/(h-\nu)$ is increasing. Send $\zeta$ down. Taking any $q$ strictly between a putative larger comparison and the bound in (1) gives a contradiction. This proves (1).

## 7. Consequences under a vanishing centre statistic

Suppose $K_\sigma=o(1)$ for either sign, and keep both output labels $b,s$ in an arbitrary dense subset $S\subset Y$. Put
$$
  d_{bs}=\frac2n\sum_{p\in A_b}f(p,s)h(s,P_b p),\qquad
  M_S=n^{-3}\sum_{a,b,c}m_S(a,b,c)^2
$$
for the multiplicity with this restriction. By [strip supply §3](strip-supply.md) with $I=X$ the orders $d_{bs}\ge-\eta_n$ carry $\Omega(n^3)$ occurrences for sufficiently slowly vanishing $\eta_n>0$, almost all at growing multiplicity. On those occurrences [one flat side §4](one-flat-side.md) gives $Q\ge(1+d_{bs})/2-o(1)$. The lower bound uses the flatness hypothesis and only subcubic $N$. For any $\delta$ in the range of (1) with
$$
           \delta<(1/2-\nu)\left(\frac{1/2-L}{1-L}\right)^2,      \tag{9}
$$
the mass on those orders with $m_S\le Cn^{1/2+\delta}$ is $o(n^3)$ for each fixed $C$. On $d_{bs}\ge\gamma\ge0$ one may replace $1/2$ in the numerator on the right of (9) by $(1+\gamma)/2$. In particular $\delta=1/240$ satisfies (9) at $\nu=1/128$, and $\delta=1/234$ works at $\nu=0$.

Consequently $M_S=\omega(n^{1/2+\delta})$. By [prism overlap (2)](prism-overlap.md) in the subhost on the labels $S$, the number of ordered Latin octahedra is $\omega(n^{4+2\delta})$, even requiring four distinct vertices in each part since degeneracies cost $O(n^4)$. A bound of order $O(n^{4+2\delta})$ on any such subhost thus suffices for positive lower limits of both centre signs under the hypotheses of §1 and (9).

For $e=6$ or any fixed $e\ge9$, [mixed incidence §1](ramsey/mixed-incidence.md) gives
$$
              \omega\left(n^{3+(1/2+\delta)(\lfloor e/3\rfloor-1)}\right)
$$
distinct $e$-sets spanning at most $e+3$ vertices. For $e=7,8$ the same conclusion follows with a signed cut bound $O(n^{-1/2})$ on either strip of the adjacent sign, by [cut extensions](ramsey/cut-extensions.md) at a slowly diverging multiple of $n^{1/2+\delta}$. For an output strip use it as $S$. For an input strip $I$ use [partner rectangles §6](ramsey/partner-rectangles.md): [agreement cover (5)](ramsey/agreement-cover.md) ensures positive density of unordered pairs with $\Omega(n)$ triangles having $r\in I$ in both orders. Choose the globally favourable order on each, apply the full-list lower bound there, then (1) to the family with $r\in I$ using its **own** multiplicity. A slow diagonal choice of the multiple precedes the single use of the counting lemma, so its constants need not be uniform in a sequence of separate applications.

These are restrictions under a vanishing centre statistic. They do not prove a strict half gap or force a four-edge set at arbitrary density.


## 8. Finite checks

[DATA] [check_codex_noisy_anchors.py](code/check_codex_noisy_anchors.py) checks the chord sum and both rational exponent choices exactly. On 50 small weighted laws, 3,064 observation steps, 22,006 branches and 18,992 terminal histories it checks the posterior mean updates, covariance gain, entropy bounds and telescoping numerically. These tests do not establish the asymptotic atom estimates.
