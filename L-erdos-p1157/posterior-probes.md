# Optimizing the posterior law of a row

[JOINT CONSEQUENCE, provisional hand proof] The [rare reports](ramsey/rare-reports.md) argument suggested an infrequent binary announcement favouring the minority bit and the complementary tilt in its final paragraph. We take its infinitesimal limit using a finite optimization over all posterior decompositions. This gives a pointwise relative entropy bound, also after introducing a spectral index. All logarithms are natural.

## 1. Statements

Use the half regime and notation of [adaptive probes §1](adaptive-probes.md), in particular $R=1+N/n^2$, $v_*=n/R\to\infty$. Consider a list of distinct triangles
$$
 (a,s,t),\quad (x,b,t),\quad (x,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0
$$
of positive lower density in units $n^3$. Assume $d_{bs}\le1-e$ for fixed $0<e<1$ and both active tests in adaptive probes (2). Let $M=\max_{a,b,c}m(a,b,c)$ be the largest multiplicity on this list. Put
$$
 c_e=\frac{e^2}{8(1.668)^2},\qquad
 d=d_\epsilon=\min\{j:B_g(j)\ge1-\epsilon\},\qquad
 B_g(j)=\sum_{r\le\lceil j\rceil}\sigma_r(g/n)^2
$$
for any fixed $0<\epsilon<1$. Then
$$
 \boxed{\quad \liminf\frac{\log M}{\log v_*}\ge c_e,\qquad
 \liminf\frac{\log(M/d)}{\log(v_*/d)}\ge\frac{c_e}{1+c_e}
                 \quad\text{if }v_*/d\to\infty .\quad}             \tag{1}
$$
The condition on $d$ applies only to the second estimate. Each result gives an occurrence lower tail at any strictly smaller exponent, including any fixed multiplier, by applying it to the low sublist on a contrary subsequence.

In particular for all fixed $\rho_0>0$ the unsigned reversal count satisfies
$$
   N=O(n^{2+1/1092})\quad\Longrightarrow\quad
               \liminf_n\inf_{|S|\ge\rho_0 n}K(S)>0 .             \tag{2}
$$
We also obtain a necessary spectral condition outside this range in §6.

## 2. A finite information lemma

Let $\pi$ be a probability on a finite alphabet of inputs $A$, $W$ a channel to a second finite alphabet $C$. Discard zero prior atoms. Fix $K>1$, $0<\eta<1$, $\gamma>0$ and $B_0>\gamma\log(2)/\eta$. Choose a random message $U$ from $A$ alone, with $U$ conditionally independent of $C$ given $A$. Write $p_u$ for the posterior of $A$ given $U=u$. Call $u$ rewarded if $\pi(\operatorname{supp}p_u)\le 1/K$. Maximize
$$
              I(U;C)-\gamma I(U;A)+B_0\Pr(u\text{ rewarded}).      \tag{3}
$$
The maximum over finite messages is attained. Indeed a feasible decomposition $\pi=\sum_u w_u p_u$ is realized by the kernel $w_u p_u(a)/\pi(a)$. Each term in the objective is linear in the weights for fixed posteriors, using divergences from $\pi W$ and $\pi$. A linear dependence of more than $|\operatorname{supp}\pi|$ posteriors preserves the sum of weights as well as the barycenter. Move in a nondecreasing direction to eliminate one weight. With this fixed cardinality bound, compactness applies since the reward indicator is upper semicontinuous, being the indicator of a finite union of closed faces. Products of this indicator with nonnegative weights remain upper semicontinuous.

Use any maximizing decomposition. The constant message has objective zero. Data processing and the lower bound $\mathrm{KL}(p_u\Vert\pi)\ge\log K$ at rewarded messages give
$$
             I(A;C)\ge \gamma\log K\ \Pr(u\text{ rewarded})-B_0.   \tag{4}
$$
At an unrewarded message of positive probability write $p=p_u$. Then
$$
 \begin{split}
   H_p&=\{a:p(a)>K\pi(a)\},\qquad r=p(H_p)<\eta,\\
   \mathrm{KL}(p'W\Vert pW)&\le\gamma\,\mathrm{KL}(p'\Vert p)
                    \quad\text{for every }p'\ll p.                \tag{5}
 \end{split}
$$
Indeed the heavy set has prior mass at most $1/K$. Splitting off that set earns at least $r B_0$ conditional bonus for a cost at most $\gamma\log 2$. For the second assertion split off a small weight $\theta$ with posterior $p'$ and use $(p-\theta p')/(1-\theta)$ on the rest. The latter has divergence $O(\theta^2)$ from $p$, and its output has divergence $O(\theta^2)$ from $pW$, by Taylor expansion on the respective supports. The information increments are the averages of these divergences and the corresponding divergences of the split-off part, by the chain rule. No bonus can be lost. Divide by $\theta$ and let it go to zero at this **fixed finite law**. No uniform error in the sizes of the alphabets is needed.

At such a message write $p^0=p(\cdot\mid H_p^c)$. For a bit $X=X(A)\in\{\pm1\}$, write $\nu=\mathbb E_0 X$ and $q=(1-|\nu|)/2$, with $\mathbb E_0$ taken under $p^0$ followed by $W$. If $q>0$ choose a minority value $x_-$ of $X$ in this law, breaking ties arbitrarily. In (5) leave the heavy part unchanged, and replace the light law by $p^0(\cdot\mid X=x_-)$. This costs $(1-r)\log(1/q)$. For any $|Y(C)|\le1$ the absolute change in output expectation is exactly
$$
 (1-r)\big|\mathbb E_0[Y\mid X=x_-]-\mathbb E_0Y\big|
           =(1-r)\left|\mathbb E_0\frac{X-\nu}{2q}Y\right| .
$$
Consequently Pinsker gives
$$
        \left|\mathbb E_0\frac{X-\nu}{2q}Y\right|
                 \le\sqrt{\frac{2\gamma}{1-\eta}\log(1/q)}.       \tag{6}
$$
We can improve the right side. Keep the heavy part, and in the light law keep the conditional distributions given each sign but change the minority probability from $q$ to $t\ne q$. The input divergence becomes $(1-r)\mathrm{kl}(t\Vert q)$ for binary divergence, and the absolute change in output expectation is the previous one multiplied by $|t-q|/(1-q)$. Use $t=1-q$ for $q<1/2$, and the limit $t\to q$ when $q=1/2$. This gives
$$
 \left|\mathbb E_0\frac{X-\nu}{2q}Y\right|
   \le \sqrt{\frac{2\gamma}{1-\eta}}\,\psi(q),\qquad
 \psi(q)=(1-q)\sqrt{\frac{\log((1-q)/q)}{1-2q}},\qquad
 \psi(1/2)=1/\sqrt2 .                                              \tag{6a}
$$
This avoids a lower bound on the information of this proposal near a tie. There is no depth parameter in (5).

The expression under the square root is
$\int_0^1[(1-s)q+s(1-q)]^{-1}ds$. Its integrand is log-convex in $q$, so Hölder gives the same property for the integral, and hence for its square root. Symmetry about $1/2$ implies the square root decreases up to $1/2$. Its product with $1-q$ is convex decreasing there by the product rule. Also $\psi^2(q)\le\log(1/q)$, since
$$
  \frac{q^2}{1-2q}\log((1-q)/q)\le q\le-\log(1-q).
$$

## 3. Application with a public index

All expectations over free indices below start from uniform probability. An index $i$ may be a singleton. Consider weights on the actual triangle list of the form
$$
      L(a,i)\,D(i,b,c)\,1_{\{(i,b)\in\mathcal P\}},\qquad
           L\ge0,\quad\mathbb E_i L(a,i)\le1,\quad 0\le D\le1.    \tag{7}
$$
Average over $i$, use denominator $n^3$ on triangles, assume total mass bounded below and normalize once to a probability. Thus the marginal occurrence law is dominated by a constant times the original counting measure. Take $(i,b)$ public and apply §2 to $A=a$, $C=c$ with their actual conditional law given $(i,b)$. Denote the prior at that parameter by $\pi_{ib}$. Assume
$$
                    K\sup_{i,b,a}\pi_{ib}(a)=o(1/R)              \tag{8}
$$
on positive-mass parameters. Fix $\gamma<c_e$ positive and then $\eta$ so small that $\gamma/(1-\eta)<c_e$. We claim that all but $o(1)$ probability is rewarded.

Indeed otherwise take the union of the unrewarded messages, discarding the heavy part within each, and condition once on this event. Its mass is bounded below because $r<\eta$. Denote the resulting law by $\mu$, incorporating the public parameter in the message $u$. Its row law given $u$ is exactly $p^0$ in (6), and $C$ still uses the original channel at fixed $i,b,A$. By (5),(8) the row atoms given $u$ are $o(1/R)$. The marginal row and label atoms are $O(1/n)$ by (7) and the occurrence keys.

Use an independent uniform symbol $z$, let $D_b=H(b,z)$, $X=g(A,z)$, $Y=D_b g(T_b z,C)$ (zero off the matching), and use $q,\nu$ conditional on $u,z$ as in §2. For fixed $0<\lambda<1/2$ write $Z=1_{\{q\ge\lambda\}}(X-\nu)/(2q)$, taking zero on the omitted part. Then $\mathbb E_\mu D_b=1/2+o(1)$ by the cut of $H$. The integrated uncertainty estimate of [probe gains (2)](ramsey/probe-gains.md) applies with parameter $u$. As in [rare reports (11)](ramsey/rare-reports.md), for any subset of the active tests of conditional mass $d'$ given activation, the conditional integral of $q$ over that subset is at least $(\sqrt{3+d'}-\sqrt3)^2-o(1)$. This is $\int_0^{d'} Q(t)\,dt-o(1)$ for $Q(t)=1-\sqrt{3/(3+t)}$. Consequently
$$
 \Pr_\mu(q<\lambda\mid D_b=1)\le14\lambda+o(1),\qquad
 \mathbb E_\mu[\psi_\lambda(q)\mid D_b=1]
                 \le\int_0^1\psi(Q(t))\,dt+o(1)<1.668
$$
for large orders, where $\psi_\lambda$ is $\psi$ continued by its tangent below $\lambda$. Indeed take the subset $q<s$ to compare all expectations of $(s-q)_+$, and integrate with the nonnegative weights of this convex decreasing function at fixed cutoff. For the last strict bound see §5.

We have $\mathbb E_\mu ZX D_b h(s,z)=o(1)$. To see this with the extra index, fix $a,b,i,u$. The inner sum over $s$ uses at most one occurrence per $s$, weighted by $D(i,b,c)$ and the list restriction. The other factor $ZX D_b$ depends only on $z$ at these fixed values and is bounded by $1/\lambda$. Apply the uniform cut estimate there. The probability of the message given $a,i,b$, including both deletions, is independent of the drawn $c$ and sums to at most one over messages. The remaining factor $L(a,i)$ integrates to at most one in $i$. Thus the estimate survives both averages and normalization.

On active symbols write $J=1_{\{H(s,z)=0,\ XY=1\}}$, setting $J=0$ on inactive symbols. Then $XY=D_b h(s,z)+2J$ up to vanishing full error. By [pair charts (2)](pair-charts.md), the $10$ positions and the two tests give $\mathbb E_\mu J\ge e/8-o(1)$, using domination of the marginal occurrence law. Since $ZX\ge1$ above the cutoff and is zero below it, (6a) and the last bound give
$$
 e/4-14\lambda-o(1)\le\mathbb E_\mu ZY
       \le (1/2+o(1))\,1.668\sqrt{2\gamma/(1-\eta)}.
$$
This contradicts the choice of constants upon sending $\lambda$ down to zero after the order tends to infinity. Therefore (4) integrated over public parameters yields
$$
           I(A;C\mid i,b)\ \ge\ (1-o(1))\gamma\log K-B_0.         \tag{9}
$$

## 4. Paying for the public index

For the first part of (1) use a singleton $i$, $L=D=1$ and retain labels $b$ with list size at least $\delta n^2$, $\delta$ less than half the lower list density. Then $\pi_b(a)\le1/(\delta n)$ and $I(A;C\mid b)\le\log(M/\delta)$ by [adaptive probes (4)](adaptive-probes.md). Take $K=v_*^\alpha$ for $0<\alpha<1$ in (8)–(9). Send $\alpha$ to one and $\gamma$ to $c_e$.

For the relative statement pass to a contrary subsequence with $M\le d(v_*/d)^\beta$ for some $0<\beta<c_e/(1+c_e)$. Use the probability kernel
$$
      T(a,y)=m(a,b,c),\qquad y=(b,c),\qquad
      V_y(z)=H(b,z)g(T_b z,c).
$$
Both marginals of $T$ are at most one by the keys $(a,b,s),(b,c,s)$. In fact $\mathbb E_c T(a,(b,c))\le1$ at every $a,b$. We use the first-step estimate for tips in [return powers §2 (2)–(3)](return-powers.md). With $U=g-g^{[k]}$ the residual after a separated rank $k<d$, this gives
$$
  \langle U,TV\rangle\ge\tau>0,\quad
  \|U\|_{\rm op}\le1/\sqrt{k},\quad
  \sup_a\|U_a\|_2\le1,\quad
  d/k\le(v_*/d)^{o(1)} .                                         \tag{10}
$$
This step uses both tests, positive list mass and residual energy at least $\epsilon$. It uses no upper bound on $M$. Indeed only the rank separation is required in [residual masks (4),(5),(7)](residual-masks.md). The bound on $M$ there enters (6), which is not used in (10).

As in [rectangle innovations §6](ramsey/rectangle-innovations.md) let
$$
       P=TT^*,\qquad f(w)=\sum_{j=0}^{l-1}(1-w)^j,\qquad
       L'=T^* f(P)U.
$$
Here $l$ is a large fixed integer. The rows $L'_i$ have norms at most $2^l$ by substochasticity and the sum of absolute coefficients. The probability operator norm is at most $l/\sqrt k$. Since $TL'=(1-(1-P)^l)U$ and $\|(1-P)^lT\|_{\rm op}\le 1/\sqrt{2l+1}$, the pairing $\langle TL',TV\rangle$ is at least $\tau/2$. Consequently for
$$
   L(a,i)=T(a,i),\qquad D(i,b,c)=1_{\{\langle L'_i,V_{(b,c)}\rangle
                                                        \ge\tau/4\}}
$$
we have
$$
  \mathbb E_{i,b} Z_{ib}\gg1,\qquad
   Z_{ib}=\mathbb E_{a,c}T(a,i)T(a,(b,c))D(i,b,c)\le1,\qquad
   \sup_{b,c}\mathbb E_i D(i,b,c)\le16l^2/(\tau^2 k).
$$
For the first bound expand the pairing and use that the weights have mass at most one. For the upper bound on each $Z_{ib}$ sum over $c$ first. The last bound is Chebyshev applied to $L'V_{(b,c)}$.

Choose $\mathcal P$ by $Z_{ib}\ge\delta$ and $l_{ib}:=\mathbb E_c D(i,b,c)\le C_0/k$. First take $\delta>0$ small and then $C_0$ large. This leaves positive mass by Markov and $Z_{ib}\le1$. The conditional joint density at such $i,b$ with respect to uniform $a,c$ is
$$
     \frac{T(a,i) T(a,(b,c)) D(i,b,c)}{Z_{ib}}.
$$
The row marginal density is at most $T(a,i)/\delta\le M/\delta$. Against the product of the normalized densities $T(a,i)$ in $a$ and $D(i,b,c)$ in $c$, the likelihood ratio is at most $M l_{ib}/\delta$. Relative entropy to this product dominates the mutual information. Hence
$$
     I(A;C\mid i,b)\le\log(C_0M/(\delta k)),\qquad
                    \sup_{i,b,a}\pi_{ib}(a)\le M/(\delta n).
$$
Take $K=(v_*/M)^\alpha$, which tends to infinity and satisfies (8) for every fixed $0<\alpha<1$. Formula (9) yields
$$
        \log(M/k)+O(1)\ge(1-o(1))\gamma\alpha\log(v_*/M).
$$
After division by $\log(v_*/d)$ this requires $\beta\ge\gamma\alpha(1-\beta)$ by (10), impossible as $\alpha\uparrow1$ and $\gamma\uparrow c_e$. This proves (1).

## 5. Numerical and finite checks

The bound on the integral in §3 can be checked without numerical quadrature assumptions. The function $\psi(Q(t))$ is convex for $0<t\le1$ because $Q$ is concave increasing and $\psi$ convex decreasing. On $[0,t_1]$ use $Q(t)\ge t/8$ and $\psi(q)^2\le\log(1/q)$. By Jensen the integral there is at most $t_1\sqrt{1+\log(8/t_1)}$. Put $t_j=(j/96)^3$ for $j=1,\ldots,96$. Integrate the upper chords on the remaining intervals. The [rational check](code/check_codex_posterior_probes.py) bounds each radical in $Q$ from above to give a lower argument for $\psi$. For $\log w$ it writes $w=2^m u$, $1\le u<2$, and uses the odd power series in $(u-1)/(u+1)$ with a geometric remainder, likewise for $\log 2$. Rounding square roots outwards gives
$$
 t_1\sqrt{1+\log(8/t_1)}+
 \sum_{j=1}^{95}\frac{t_{j+1}-t_j}2
                   [\psi(Q(t_j))+\psi(Q(t_{j+1}))]<1.668 .        \tag{11}
$$

## 6. Consequences for label squares

Take $e=.14285<1/7$. Then $c_e>1/1091$. By [prism errors (1)](ramsey/prism-errors.md), $\mathbb E_{b,s\in S}|d_{bs}|\le6/7+o(1)$. Skew gives a positive density in $S^2$ of mutually allowed pairs for the filter $d_{bs}\le1-e$. The cut bound for the directed filter is [pair charts (3)](pair-charts.md). If $K(S)=o(1)$, both active tests hold. Under (2) we have $R=O(v_*^{1/1091})$, so the absolute estimate (1) gives $m/R\to\infty$ in occurrence probability on the filtered list with its own multiplicities. [Fresh flip (5)](fresh-flip.md) then gives the unmasked comparison on that list. Apply [square bias §§4–5](square-bias.md) with the new mutually allowed density, then [pair charts §§3–5](pair-charts.md), a contradiction. This proves (2). Using only [cycle overlaps (1)](cycle-overlaps.md) one may instead take $e=.1339$, $c_e>1/1242$, obtaining (2) with denominator $1243$.

More generally, on any contrary sequence $K(S)\to0$ with $R=o(v_*)$ one must have, for **every** fixed $0<\epsilon<1$,
$$
                  d_\epsilon=o\big(R(R/v_*)^{1/1091}\big).          \tag{12}
$$
Indeed, the unmasked comparison cannot hold even along a subsequence by the same path proof. Some fixed $C$ thus gives positive lower mass of filtered occurrences with $m\le CR$. Otherwise a diagonal subsequence would have $m/R\to\infty$ in measure and fresh flip would apply. On that low list $d_\epsilon=O_\epsilon(R)$ by [residual masks (3)](residual-masks.md), using a sufficiently slowly growing multiplier on any contrary subsequence with $d_\epsilon/R\to\infty$. Consequently $v_*/d_\epsilon\to\infty$. Now $c_e/(1+c_e)>1/1092$, so the relative estimate (1) forces
$$
        R/[d_\epsilon(v_*/d_\epsilon)^{1/1092}]\longrightarrow\infty .
$$
This is (12). In particular $B_g(R(R/v_*)^{1/1091})\to1$ and the argument of this head tends to infinity by the shadow cut.

Finally (6a), (11) also apply to [adaptive probes §6](adaptive-probes.md) with the single activation or the signed column test. Put $e=8(1.18\cdot10^{-8})$, so $c_e>4\cdot10^{-16}$. On an assumed low part at any fixed multiple of $v_*^{4\cdot10^{-16}}$, the separation argument there applies to every positive fractional thinning. For the single activation use (7) with a singleton index. For signed columns first truncate the two marginal densities and fix the scalar, then use a single prior, the column channel and the fixed strip of relative size $1/2+o(1)$. The message and heavy deletion depend only on the input column, preserving the cut estimate on the baseline after summation over the terminal column. In both applications the sole input needed for the gain is $\mathbb E_\mu J\ge e/8-o(1)$ under the unrewarded light law. Thus the absolute power and signed mask removal there hold at $4\cdot10^{-16}$ in $v_*$. No assertion for a prescribed centre sign or arbitrary dense bad-pair graph is made in (2).

## 7. Audit of the numerical inputs

[DATA] The integral upper certificate in (11) gives $1.667907111$ rounded up. The same script tested 894 tilts including 76 laws with ties and 367 with nonzero heavy mass, and 1,557 positive public normalizers. The posterior mean shifts and density inequalities were checked exactly, the chain rules and divergence comparisons numerically.

For an independent check of the bias input, [integer polarization](code/check_codex_bias_polar.py) works directly with three independent cells as in [prism errors §2](ramsey/prism-errors.md). For their three pairs let $m$ count exclusive-or errors, $h$ the number of cells making both directed errors, $r$ the total number of directed errors. The slack in its (5), multiplied by 98, is the expectation of
$$
     23-98\left(3m-4\binom m2+4\,1_{\{m=3\}}\right)-196h+182r .
$$
Here $\mathbb E r=2Q$ in the notation of that proof. At any of the seven nonzero endpoint choices, each of the three cell laws is affine on the ordered tetrahedron. Assign three vertices to the three laws in all six orders with repetitions allowed and sum the resulting expectations, multiplying by eight to clear denominators. These are positive multiples of the symmetric polar ordinates. Each bisection substitutes the midpoint into every argument separately, with another common factor eight. Nonnegative ordinates on every terminal simplex therefore suffice by multilinearity. Splitting a negative ordinate along one of its edges gave respectively $8,15,7,15,7,14,5$ terminal simplices in binary order, 71 in total. The all-zero endpoint is the analytic factorization in prism errors §3. The odd prism subsets have minimum slacks $0,0,0,2,0$ for sizes $1,3,5,7,9$.

The contraction for wedges in that note uses the same fixed-root estimates as [cycle overlaps §1](cycle-overlaps.md), before Jensen over the root. The alternating triple contracts to a simple triangle. For the randomized proof in rare reports, the membership cost bound follows by summing disjoint terminal yes probabilities, each at least $\eta$ times its node probability. Marginalizing the coins at fixed $a,b$ is valid before the baseline cut. Neither proof gives a rate of convergence in the limiting cuts. The finite computations certify only the indicated algebra and constants.
