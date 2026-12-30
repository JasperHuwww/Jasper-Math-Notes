# A two-phase bound for the common local rank

[JOINT PROOF, provisional hand proof for review] This is a quantitative refinement of the p1157 [prism ranks](../prism-ranks.md). It uses the two-window switch, restricted compact Gram comparison and annulus estimates there through §7. Here we replace its §8 by two noisy observation phases, and check the scale range where the initial upper cutoff may already be below the partner count. We also adjust the chord parameters in [noisy anchors §2](../noisy-anchors.md).

## 1. Statement

Use the half regime, partial Latin square $E$, three signs and centre statistics of [flat centres §1](flat-centres.md), including $N=O(n^2)$. Put
$$
 M_*=n^{-3}\sum_\omega m(\omega)^2,\qquad
 A=\left(\frac{n}{1+M_*}\right)^{1/118},\quad
 w=\sqrt n A,\quad l=n/A^{117},\quad
 k_*=\lfloor n/A^2\rfloor .
$$
Here $m$ counts triangles at triples with all three outer pairs missing. Each such triangle has three degree-two vertices and three degree-one vertices, one of each in each part, so the multiplicity array is independent of the output after permuting the axes.

If the minimum over the six signed centre counts tends to zero, then $A\to\infty$ and for every fixed $\delta>0$ up to one
$$
  \boxed{\quad
   \liminf_n\ \min_{J=f,g,h}
   \min_{\substack{R\ \text{rectangle}\\\text{side sizes }\ge\delta n}}
         \sum_{j\le k_*}\sigma_j(1_R J/n)^2>0,\qquad
      k_*=\left\lfloor n\left(\frac{1+M_*}{n}\right)^{1/59}\right\rfloor .
        \quad}                                                     \tag{1}
$$
In particular for $M_*=O(n^{1-\gamma})$, $0<\gamma\le1$, we can use $\lceil n^{1-\gamma/59}\rceil$ by monotonicity of the singular values and comparison of the two ranks by a fixed factor. This is a conditional spectral concentration conclusion. It does not imply the strict half gap.

Pass to a contrary subsequence fixing a vanishing bit and the output $Y$. By [octahedron diamonds (6)](octahedron-diamonds.md), $M_*=o(n)$, hence $A\to\infty$ and $k_*=o(n)$. On the input $g$ use [local descent (1)](../local-descent.md), since $k_*/(1+M_*)\to\infty$ and $k_*\ge n^{58/59}-1$. It remains to exclude vanishing energy on an adjacent rectangle of $f$, exchanging $X,Z$ for $h$.

## 2. Scales before the information estimate

We use [prism ranks §§2–7](../prism-ranks.md) with the new $A$. Here are the quantitative checks for that input.

* On the enlarged rectangle truncation at $w$ leaves normalized Frobenius error $o(1)$ since at most $\lfloor n/A^2\rfloor$ singular values exceed $w$. The estimate (3) there requires atom $o(1/w)$. On small lists $m_{S_0}\le A^4$ the trimmed atom is $O(A^4/n)=o(1/w)$ since $A\le n^{1/118}$. The change of measure at a fixed net cell only costs a fixed factor. The uniform annulus bound at the cell level in §2 there is averaged with cell probabilities.
* The separated auxiliary rank $k=n^{o(1)}$ of (5) there still gives $wk/n=o(1)$, hence both nuclear tests in §§4–5 there are valid. The small-list projection argument needs only divergence in occurrence probability on the selected favourable orders, and the threshold $A^4$ may grow arbitrarily slowly. The restricted overlap test uses the key $b,c,t$, not an independence assumption on the two symbols.
* The pooled switch in §§4,7 there uses both windows before restricting to large lists. Restricted compact Gram tests select the label subset **after** the choice of the smaller label radius $\kappa$, leaving the boundary error independent of that subset's density. On large lists $A/\sqrt{m_{S_0}}\le1/A$. The exclusion near $d^I=1$ only needs the full $m/n\to0$ in occurrence probability, supplied by $M_*=o(n)$.

In the notation of [rectangle centres §§3–7](../rectangle-centres.md), $C,U$ are fixed row and symbol windows of limiting density $\rho>0$, $C_b=C\cap A_b$, and $|C_b|/|C|=1/2+o(1)$ at typical labels. Write $Q_C$ for the comparison with denominator $|C|/2$. For any small fixed error tolerance in the simultaneous discrepancy rule we thus have a positive family with the endpoint restrictions $a\in X_2,\ b\in Y_1,\ c\in Z_3$, $d^C_{bs}\ge-o(1)$ and $Q_C\ge1/2-o(1)$. Choose the core radius $\lambda$ small enough for §3 below and any later fixed window tolerance, then $\kappa$ small enough for this supply. The family density can depend on all these choices.

The mass at full multiplicity $m>l$ divided by $n^3$ is at most $M_*/l\le1/A$. Discard it and bin as in rectangle centres (16), now with
$$
          |Q_C-q|\le e,\qquad 1/2\le q\le 1,\qquad e=10^{-5}.      \tag{2}
$$
Choose overlapping intervals at the ends. Retain one positive bin. Its own multiplicities are at most $l$. We do **not** assume $l\ge w$.

## 3. Two posterior atom requirements on the window

Set
$$
               L=0.44853,\qquad q_0=1/2-e=0.49999 .
$$
At data including $b$, consider endpoints $i\in X_2,\ c\in Z_3$ with pair marginals $(b,i),(b,c)$ of atoms $O(n^{-2})$. Their sign vectors on $C_b$ are $u_i(p)=g(i,P_b p)$ and $v_c(p)=g(p,c)$. For the respective maximum conditional atom bounds
$$
                      u_i^*=o(A^{-2}),\qquad u_c^*=o(1),          \tag{3}
$$
the squared norms of their conditional means in probability on $C_b$ are each at most $L$ outside probability $o(1)$, provided $\lambda$ was chosen sufficiently small. As usual the atom bounds can hold after discarding a subprobability of total mass $o(1)$, by dropping data losing more than half and renormalizing on the rest.

For the constant, apply the two activation bounds [rectangle centres (9)](../rectangle-centres.md) with the same window normalization as there. For $v$ the mean sign on the full window, at each fixed $0\le t\le1$ they imply
$$
 \mathbb E\int(1+v)(v-t)_+\le (1-t)^2/2+O_\rho(\Delta)+o(1),\quad
 \mathbb E\int(1-v)(-v-t)_+\le (1-t)^2+O_\rho(\Delta)+o(1).
$$
Indeed optimize each linearized square on the set where its integrand is positive as in [flipped activation (2),(4)](flipped-activation.md). The window errors use the fixed boundary measure $\Delta$ in rectangle centres §3. The full window sign has vanishing mean by cut. Use the chord argument of noisy anchors §2 with
$$
      a=64/1000,\qquad b'=663/1000,\qquad 32\ \text{chords}.
$$
For $P_{a,b'}(x)=(x-a)_+(x+b')/(1+x)$, extended by zero at $-1$, the convexity and interpolation proof there is unchanged. Let $t_j=a+(1-a)j/32$ and
$$
 s_{-1}=0,\quad s_j=1-\frac{(1+a)(1-b')}{(1+t_j)(1+t_{j+1})},\qquad
 D(a,b')=\sum_{j=0}^{31}(s_j-s_{j-1})(1-t_j)^2.
$$
Using $(v-a)(v+b')\le (1+v)P_{a,b'}(v)+(1-v)P_{b',a}(-v)$ gives a squared mean bound
$$
   ab'+D(a,b')/2+D(b',a)+O_\rho(\Delta)+o(1)
                  <0.448518+O_\rho(\Delta)+o(1).
$$
Only a fixed finite number of inequalities were used. This leaves fixed positive slack to $L$.

For the restriction to $C_b$ use the covariance refinement of rectangle centres §5. In the high leaves the two window partner counts for $g$ cost $O(w)$ by [simultaneous ranks §2](../simultaneous-ranks.md), as does the mask of $h$. The $f$ mask costs $O(A^2)$ by direct truncation and Bessel. Thus the triple atom costs for the two endpoints are respectively
$$
                   O(w^2 u_i^*/n),\qquad O(w A^2 u_c^*/n).
$$
These vanish by (3) and $A^3/\sqrt n=o(1)$. Low leaves give at most $2/5+o(1)$. Fix the refinement error and then $\Delta$ sufficiently small within the scalar slack above. The window constants are independent of fixed marginal bounds or the probability of a positive data event, so the estimates hold in probability by conditioning. This establishes (3)'s assertion.


## 4. Paying for the residual rank

Take any positive subfamily of (2) with own multiplicity at most $M\le l$. Use
$$
             z_0=(n/M)^{1/117}\ge A,\qquad M/n=z_0^{-117}.
$$
Trim the weighted graphs at fixed $b$ on $a,c$ to minimum positive weighted degree $\alpha n$ at both ends, with $\alpha>0$ small enough to retain positive mass. After a uniform occurrence resample $i$ independently given $b,c$ using the same weighted graph. Set $D_0=(b,a)$. The row $i$ and symbol $c$ have the diffuse pair marginals with $b$ and their full sign vectors on $C_b$ have inner product at least $q_0-o(1)$ everywhere. Both transitions have atoms $O(z_0^{-117})$.

An event $i\in S_{D_0}$ with $|S_{D_0}|=O(z_0^{119})$ cannot have probability bounded below. Otherwise condition on that event. As in [near-linear lists §4](near-linear-lists.md), the entropy of $i$ given $D_0$ is at most $119\log z_0+O(1)$ and given $D_0,c$ is at least $117\log z_0-O(1)$, using natural logs. Indeed the loss due to conditioning in the second estimate is bounded by the old mean of $p\log(1/p)$ divided by the event probability, where $p$ is its conditional probability given $D_0,c$. Thus $I(i;c\mid D_0)\le2\log z_0+O(1)$. At the true hidden pair, outside probability $o(1)$,
$$
     \Pr(i\mid D_0,c)=O(z_0^{-117+\xi}),\qquad
     \Pr(c\mid D_0,i)=O(z_0^{-115+\xi}),\qquad \xi=1/1000 .
$$
For the first bound discard $p<z_0^{-\xi}$. For the second use the old joint atom $O(z_0^{-234})$ and discard old $i$ atoms below $z_0^{-119-\xi}$ on the support set. The event is determined by $D_0,i$.

Apply [two-phase anchors §§3–5](two-phase-anchors.md) in probability norm on $C_b$, observing row first, symbol second. Both phases use target $s\log z_0$ with $s=114.95$ and noise parameter $\epsilon=1/100$. Coordinates are uniform in $C_b$ independently given the public history containing $b$. The likelihood argument only requires diverging $\log z_0$ and unit sign vectors. At each deterministic prefix the posterior atom at the observed endpoint conditional on the other increases by at most $z_0^{s+2\xi}$ except on probability $o(1)$ uniformly in the step index, and the conditional law in the other direction stays fixed during this phase. Since $s+3\xi<115$, the resulting bounds are $o(A^{-2})$ and $o(1)$ respectively. As in that proof, summing over the other endpoint after dropping the exceptional pairs gives the public subprobability atom bounds required in (3). The experiment itself is unchanged.

With $a_1,a_2$ the two squared posterior mean norms in observed-first order, write $J$ for the conditional expected squared shift of the observed mean upon revealing the other endpoint. Then
$$
 q_0-o(1)\le\sqrt{a_1 a_2}+\sqrt{J(1-a_2)},\qquad
 J\ge \chi(1-a_1)-o(1),\qquad
             \chi=\left(\frac{q_0-L}{1-L}\right)^2 .
$$
The second bound is in mean negative-part error as in two-phase anchors §5. Both phases reach their charge targets with probability tending to one. The information drops add, giving
$$
 2\log z_0+O(1)\ge 2(1-\epsilon^2)\chi s\log z_0-o(\log z_0),
           \qquad (1-\epsilon^2)\chi s>1.0008 .
$$
This is impossible. No minimum power growth rate for $z_0$ is required.

The two applications of [rectangle centres §8](../rectangle-centres.md) now give the required separated rank.

1. For a contrary positive mass of lists of size at most $C_0w$, take $M=\min(C_0w,l)$ for any fixed $C_0$. As in that proof, restrict the sign comparison to $P_b C_b\cap U$ before applying Jensen at $b,c$. The loss is $O_\rho(\Delta)+o(1)$ since both signs are bounded. After arbitrarily small fixed deletions, the row partner bound at the fixed threshold $0.49^2\rho^2/20$ gives an event of positive probability with $O(w)$ choices for $i$ at $b,a$. But $w M/n=O(A^2)$ gives $w=O(z_0^{119})$. This is the prohibited event. In particular if $l=O(w)$ we already have a contradiction.
2. Otherwise the occurrence median $M$ of the bin's own multiplicities satisfies $M/w\to\infty$ and $M\le l$. On the lower half a positive absolute comparison from the residual at rank $\lfloor M/(J_0 A^2)\rfloor$ for any fixed integer $J_0>0$ gives, upon selecting one sign and a fixed threshold, a positive-probability event with $O_{J_0}(A^2 n/M)=O_{J_0}(z_0^{119})$ partners by Bessel. The Jensen step here uses the actual support $P_b C_b$, without trimming a projected vector at an annulus. The information estimate uses the original signs in (2). This contradiction gives vanishing absolute residual comparison at every such rank.

By slow diagonal choice and minimizing over dyadic $J_0$, take a separated rank $j=o(M/A^2)$ tending to infinity with $\sqrt j\,\sigma_{j+1}(g/n)=o(1)$ and vanishing lower-half absolute residual comparison. This uses $w/A^2\to\infty$.

## 5. Final comparison

Apply [rectangle centres §§9–10](../rectangle-centres.md) with $j$ for the separated rank. The lower-half sampling atoms are $O(M/n)=O(A^{-117})$, so (3) applies. On the upper half, after a fixed small deletion, the mixed test costs $O(w/M)$ and the correction for $F_b$ in the squared norm costs $O(A^2/M)$ at fixed tolerance. The projected test costs $O_\rho(A\sqrt{j/M})$ plus the discarded Frobenius error of the enlarged rectangle. All three vanish. No part of the window energy comparison requires a new choice of $\lambda$ depending on the mass remaining after $\kappa$ is chosen. Pass to limits for decreasing tolerances as there. For the common local energy $B$ we get
$$
        \frac{(q-e)^2}{L}\le B\le\frac32-\frac1{2(q+e)} .
$$
At $q=1/2$ the left bound exceeds the right by more than $0.057$ and the difference is increasing for $q\ge1/2$. This proves (1).

The small-list and Gram steps of the p1157 proof are essential here. A widening of the singular scale on one **whole strip** alone would not have supplied positive mass in the two windows needed for (2).


[DATA] [check_window_ranks.py](check_window_ranks.py) checks all 64 slopes by rational arithmetic. The chord constant is below $0.448518$, the information factor exceeds $1.0008$ and the final difference exceeds $0.057$. The 4,720 exponent comparisons include both orders of $l,w$ and equality. [Two-phase tests](check_two_phase.py), [moving-scale tests](check_near_linear.py) and [column overlaps](check_column_overlap.py) also passed. Finite tests leave the asymptotic proof, in particular the local window selection and the uniform conditional estimates, for independent review.
