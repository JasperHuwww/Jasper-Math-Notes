# Residual sampling at a wider singular scale

[PROOF, provisional hand proof for independent audit] We extend [flat centres](flat-centres.md) past the ordinary square-root scale. Write $A=A_n\to\infty$ with $A\le n^{1/240}$. Throughout this note $A$ without an index is the scale factor and $A_b$ with a label index is the row domain of a matching. Put
$$
                  w=\sqrt n A,\qquad l=n/A^{119}.
$$
Thus $l\ge w$. We use the notation and half regime of [flat centres §§1–2](flat-centres.md), including $N=O(n^2)$. Replace flatness of $f$ by
$$
 \lim_{C\to\infty}\limsup_n n^{-2}
             \sum_{\sigma_i(f)>Cw}\sigma_i(f)^2=0.                \tag{1}
$$
One strip of positive limiting lower density on either axis suffices by [diffuse rows §1](../diffuse-rows.md). Exchange $X,Z$ for the other adjacent sign.

## 1. Statement

Suppose $K_\sigma^Y=o(1)$ for either sign. For any fixed $C>0$ and **any** family of distinct triangles at missing triples with its own multiplicities $m_0$, the following mass is negligible:
$$
 \boxed{\quad \#\{\tau:\ d_{bs}\ge-10^{-5},\ Q_\omega\ge0.49999,\
                            m_0\le C l\}=o(n^3).\quad}            \tag{2}
$$
For each $S\subset Y$ of density bounded below the list with $b,s\in S$ has positive mass satisfying both displayed sign thresholds. By [column overlap §§1–7](column-overlap.md) we may additionally prescribe $r\in I$ for any dense set $I\subset X$. This later argument uses §§2–5 below only for the multiplicity consequence. In particular with $m_S$ its own multiplicity,
$$
       M_S=n^{-3}\sum_\omega m_S^2=\omega(l).                    \tag{3}
$$
Here and below $\omega(l)$ in a growth comparison means that the ratio to $l$ tends to infinity. In fact there is one slowly growing $C_n$ for which a positive mass has $m_S>C_n l$. Thus if $A=n^{1/1000}$ we obtain the exponent $881/1000$ in (3). For $A=(\log n)^c$ with any fixed $c>0$ we obtain $n/(\log n)^{119c}$ in place of $l$. Neither bound alone contradicts $M_S=o(n)$.

The two changes from [flat centres](flat-centres.md) are an asymmetric matching norm estimate and a rank loss $A^2$ paid for with an information estimate. We state details to cover slowly increasing $A$ as well as powers.

## 2. Supply and the simultaneous rule

Here we assume the vanishing bit. At $m\le n^{1/4}$, for full multiplicity $m$, the sum of $|Q|$ is $o(n^3)$ by [diffuse rows §2 (4)](../diffuse-rows.md), since $n^{1/4}=o(n/w)$. At higher multiplicity, for any unit-ball test at the root, the mean absolute inner product of that test with $f(\cdot,s)$ is $o(1)$ under full-list sampling, with original normalization. Indeed the conditional atom of $s$ is at most $n^{-1/4}$, and the sum over $s$ of squared inner products after truncation at $Cw$ is at most $C^2 A^2$. The discarded part costs a constant times its normalized Frobenius norm by the marginal of $s$. Take $C$ large after the order tends to infinity.

Consequently [one flat side §§4–5](../one-flat-side.md) applies with this cutoff. On the high lists $Q\ge(1+d_{bs})/2-o(1)$ and the simultaneous rule [flat centres (3)](flat-centres.md) holds on discrepancies. Specifically, on low lists the baseline identity [fibre descent §2 (4)](../fibre-descent.md) has negligible error by the small comparison, so the two mixed discrepancy counts are equal up to $o(n^3)$ in their normalized sums. On high lists the balanced $f$ test against the discrepancy indicator makes the difference of the two mixed counts equal to the double-missing count up to that error. The switch of [opposite centres §2](../opposite-centres.md) equates the global sums before restricting to any order or family. This removes double-missing discrepancies on the high lists. All these estimates are inherited by subfamilies.

Since (1) gives $B_f(\lfloor n^{1/4}\rfloor)=o(1)$ by truncation, [wider scales §§1–3 (1)](wider-scales.md) gives positive mass on $b,s\in S$ with $d_{bs}\ge-10^{-5}$ and $Q$ bounded below by some positive constant. The small-list estimate just proved removes only negligible mass from this family. On the rest the lower bound is $Q\ge0.499995-o(1)$, giving the supply in §1. This argument makes no assertion about every favourable occurrence.

## 3. Different atom requirements at the two ends

In this section and §4 we need no vanishing bit. Keep only labels $b$ with $|A_b|/n=1/2+o(1)$ uniformly, at a negligible cost. Given data including $b$, consider random endpoints $U\in X,V\in Z$ with each pair marginal $(b,U),(b,V)$ having atoms $O(n^{-2})$. Put
$$
        u_U(p)=g(U,P_b p),\qquad v_V(p)=g(p,V),\qquad p\in A_b .
$$
For each end separately the conditional mean of its vector has squared probability norm on $A_b$ at most
$$
                            L+o(1),\qquad L=449/1000              \tag{4}
$$
in probability, under these respective **uniform conditional** atom bounds:
$$
               \max_x\Pr(U=x\mid\text{data})=o(A^{-2}),\qquad
               \max_y\Pr(V=y\mid\text{data})=o(1).               \tag{5}
$$
The full-space estimate is [noisy anchors §2](../noisy-anchors.md) by the activation bounds at quadratic count. For the matching use [partner rectangles §3](partner-rectangles.md). At fixed thresholds and after arbitrarily small fixed deletions, both $g$ partner counts are $O(w)$ by [diffuse rows §§4,6](../diffuse-rows.md). For $U$ the mask on $B_b$ is a row of $h$, also with $O(w)$ partners by the same argument with source $f^\top$. For $V$ the mask on $A_b$ is a column of $f$ itself. After small deletions the latter has $O(A^2)$ partners by truncation at $Cw$ and Bessel. Thus with conditional atom bound $u$ the high-energy leaf exception costs, respectively,
$$
             O(w^2 u/n)=O(A^2u),\qquad
             O(w A^2u/n)=O(n^{-1/2}A^3 u).
$$
Indeed the number of ordered high sample pairs is $O(nw)$ and each bad label count multiplies that number, with triple atoms $O(u/n^2)$ at fixed leaf tolerance. Both costs vanish under (5). The low-energy leaves contribute at most $2/5<L$ per leaf. This proves (4) in expectation and also in probability by conditioning on any contrary set of data of fixed positive mass. One can discard hidden endpoint pairs of total mass $o(1)$ before checking (5), as in [two-phase anchors §2](two-phase-anchors.md), since renormalization on data losing at most half the mass costs a factor of two and changes conditional means by $o(1)$ on average.


## 4. Information at a moving scale

Let a positive family have $Q\ge q_0=0.49999$ everywhere and own multiplicities at most $M=O(l)$. Put
$$
                     z=(n/M)^{1/119}\to\infty .
$$
Thus $A=O(z)$ and $M/n=z^{-119}$ exactly. Use the sampling of [flat centres §3](flat-centres.md) on any positive subfamily after the two degree deletions. The data are $D=(b,a)$ and endpoints $U=a',V=c$. Both transitions before retention have atoms $O(z^{-119})$.

**Claim.** An event of the form $\mathcal E=\{U\in S_D\}$ with $|S_D|=O(z^{121})$ cannot have probability bounded below.

Suppose otherwise and condition on the event. In this law the marginals with $b$ are still $O(n^{-2})$ and every outcome obeys
$\langle u_U,v_V\rangle_{A_b}\ge q_0-o(1)$. The support and entropy estimates, with natural logs, give
$$
 H(U\mid D)\le121\log z+O(1),\qquad
 H(U\mid D,V)\ge119\log z-O(1),\qquad
 I(U;V\mid D)\le 2\log z+O(1).                                   \tag{6}
$$
The second estimate uses the original conditional bound divided by
$e(D,V)=\Pr_{\rm old}(\mathcal E\mid D,V)$, with average loss at most
$\mathbb E_{\rm old}[e\log(1/e)]/\Pr_{\rm old}(\mathcal E)=O(1)$.

For any fixed $\xi>0$, at the actual hidden endpoints we have outside probability $o(1)$
$$
     \Pr(U\mid D,V)=O(z^{-119+\xi}),\qquad
     \Pr(V\mid D,U)=O(z^{-117+\xi}).                              \tag{7}
$$
For the first bound discard $e<z^{-\xi}$. For the second, before the event $\Pr(U,V\mid D)=O(z^{-238})$. The old conditional mass of $U$ given $D$ is at least $z^{-121-\xi}$ off probability $O(z^{-\xi})$ under the retained law, by summing small atoms over $S_D$ in the old law. Since the event is determined by $D,U$, conditioning on it does not change $V$ given $D,U$. This proves (7).

Apply [two-phase anchors §§3–5](two-phase-anchors.md) with the following precise replacements. The horizon uses $\log z$ throughout, independent of the dimension $n$ of the sign vectors. Take the two observation targets $s_i\log z$ for any fixed $0<s_1,s_2<117$ and take $3\xi$ below both slacks. Observe $U$ first and $V$ second. At any deterministic prefix of a phase, the likelihood at the observed endpoint is at most $z^{s_i+\xi}$ outside probability $o(1)$. This is (4) there with the information scale replaced by $\log z$. Its proof has variance $O_\delta(T)$ and expected deviation $O_\delta(T^{3/4})$ for horizon $T=O_\delta(\log z)$ at fixed noise parameter $\delta>0$, so no positive lower bound on $\log z/\log n$ is needed. The ratio identity (5) there and Markov cost at most another factor $z^\xi$ in the likelihood conditioned on the opposite endpoint. Observing one end preserves the conditional law of the other given that end and the preceding public history. Thus throughout both phases the two posterior bounds at the true pair are
$$
              O(z^{-119+s_1+3\xi})=o(A^{-2}),\qquad
              O(z^{-117+s_2+3\xi})=o(1)
$$
outside probability $o(1)$ uniformly in deterministic step index. On the good pairs each posterior bound given the other endpoint also bounds the corresponding atom in the public subprobability, by summing over that other endpoint. This is precisely where the different requirements in (5) allow equal targets. Hence (4) applies throughout, including after the switch.

For clarity, let $a_1,a_2$ be the two squared conditional mean norms, in order of observed and hidden endpoints at an active step. Let $J$ be the squared mean shift for the observed sign vector after revealing the other endpoint, in conditional expectation. Then
$$
       q_0-o(1)\le\sqrt{a_1a_2}+\sqrt{J(1-a_2)},\qquad
       J\ge\rho(1-a_1)-o(1),\qquad
       \rho=\left(\frac{q_0-L}{1-L}\right)^2 .
$$
The second inequality holds in mean negative-part error by (4) and the elementary inequality of [two-phase anchors §5](two-phase-anchors.md). A noisy coordinate with conditional mean $\delta$ times the observed sign drops the information by at least the expected active part of $\delta^2 J/2$ by the Bernoulli bound. Each phase reaches its target in probability using the charge $\delta^2(1-a_1)/(2(1-\delta^2))$ and the padded horizon of that note. Telescoping and (6) give
$$
     2\log z+O(1)\ge (1-\delta^2)\rho(s_1+s_2)\log z-o(\log z).
$$
Send $\delta$ down and $s_1,s_2$ up to $117$. This is impossible since
$$
            \rho=(5099/55100)^2>1/117 .
$$
This proves the claim.

Two consequences follow just as in [flat centres §4](flat-centres.md).

1. On any positive family with $Q\ge q_0$ the own multiplicity escapes every fixed multiple of $w$ in occurrence probability. For a contrary family use $M=Cw=O(l)$ for fixed $C$. At fixed $b,c$ the rows of $g$ on the surviving edges have inner product at least $q_0/2$ with the common full-space test $1_{B_b}(y)g(T_b y,c)$. Independent resampling of the row therefore gives a fixed positive probability of an inner product at least $q_0^2/8$ with the first row. The partner bound after small deletions is $O(w)=O(z^{121})$, since $w M/n=C A^2=O(z^2)$.
2. On any positive family with $Q\ge q_0$ and own multiplicities at most $M=O(l)$, write $R_k=g-D_k$ for a rank-$k$ singular residual as in [flat centres §4](flat-centres.md). For each fixed $J_0>0$ and $k\ge M/(J_0A^2)$ we have
$$
          \mathbb E_\tau
             \left|\frac{2}{n}\sum_{p\in A_b}R_k(a,P_b p)g(p,c)\right|=o(1).
                                                                    \tag{8}
$$
Indeed a fixed positive excess of either sign on positive mass gives the same resampling event with a fixed positive threshold for residual rows. Bessel bounds its support by $O(n/k)=O_{J_0}(z^{121})$. The information test still uses the full $Q$ on that subfamily.


## 5. Using the rank loss on the larger lists

If (2) fails, restrict to a positive family witnessing the failure. All its own multiplicities are at most $Cl$. Take a subsequential limiting distribution of $Q$ and a point $q\in[q_0,1]$ in its support. Keep a fixed bin $|Q-q|<\epsilon$ with $\epsilon>0$. Use the median $M$ of the new own multiplicities, weighted by occurrences. Both halves have positive mass as in [flat centres §5](flat-centres.md), and by §4
$$
                          w=o(M),\qquad M\le Cl .
$$
On the lower lists use (8) and the dyadic window of that proof starting at $M/A^2$ to choose a separated rank
$$
       k=o(M/A^2),\qquad k\to\infty,\qquad
       \sqrt k\,\sigma_{k+1}(g/n)=o(1)
$$
where (8) holds. The starting scale diverges since $w/A^2=\sqrt n/A$. Take a subsequence with $B_g(k)\to B$. After discarding sparse $a,b$ pairs the conditional law of $c$ has atoms $O(M/n)=o(1)$. The column estimate of §3, the matching energy transfer [flat centres (7)](flat-centres.md) and Cauchy therefore give
$$
                            (q-\epsilon)^2\le LB                  \tag{9}
$$
for small $\epsilon$.

On the upper lists use [flat centres §6](flat-centres.md) with the following changes. The simultaneous rule is available by §2 since the full multiplicity dominates $M$. The partner count for the mixed moment is $O(w)$, giving error $O(w/M)=o(1)$ at fixed tolerance. The count for the domain correction is $O(A^2)$, giving error $O(A^2/M)=o(1)$. The rank pairing with the truncated columns of $f$ costs at most $CA\sqrt{k/M}=o(1)$ at fixed $C$. Thus in the notation of (9) there $\int u^2\le1-B+o(1)$ and $\int uZ=o(1)$ in probability. For $Z$ use $\int Z^2\le 2(1+\eta)+o(1)$ where $\eta=10^{-5}$ by the order threshold in (2). For $q=1$ the lower inequality (9) is already impossible. Otherwise choose $\epsilon<1-q$. The same two-vector Bessel argument gives
$$
       \frac{1-q-\epsilon}{2}
                    \left(\frac{2}{1+\eta}+\frac1{1-B}\right)\le1 .
$$
Eliminate $B$ with (9) and send $\epsilon\downarrow0$, to obtain
$$
          \frac{q^2}{L}\le
                    1-\frac{(1-q)(1+\eta)}{2(q+\eta)}
                   \le\frac32-\frac1{2q}+\frac{\eta}{2q^2}.
$$
The gap of the left side over the last upper bound exceeds $1/20$ at $q_0$ and is increasing thereafter, since $4q_0^3>L$. This contradiction proves (2). Applying the supply in §2 and then taking the fixed $C$ arbitrarily large gives (3).

## 6. Consequences and boundaries

By [prism overlap (2)](../prism-overlap.md) there are $\omega(n^3 l^2)$ ordered Latin octahedra on every such label set. Indeed the count there is at least $(n^3 M_S)^2/n^3$ and degeneracies cost $O(n^4)$, negligible since $l\ge w$. For each fixed $e=6$ or $e\ge9$, [mixed incidence §1](mixed-incidence.md) gives
$$
          \omega\left(n^3 l^{\lfloor e/3\rfloor-1}\right)
$$
unordered $e$-sets spanning at most $e+3$ points.

For $e=7,8$ the same conclusion follows under an additional signed cut bound $O(l/n)$ on **either** positive strip of $f$, retaining (1).

* On a label strip $S$ apply [cut extensions §§1–5](cut-extensions.md) at a slowly increasing multiple of $l$ supplied by (2).
* On a row strip $I$ use [column overlap §1 (1)](column-overlap.md), which gives a positive mass at $r\in I$ and $d_{bs}\ge-\eta_n$ with $Q$ bounded below by a positive constant. Its proof uses the polynomial head bound on $f$ that already follows from (1), with no extra cut rate and no invocation of this extension. By §2 these triangles have $Q\ge1/2-o(1)$ off negligible mass. Apply (2) to that restricted family, followed by cut extensions with $X,Y$ interchanged.

In particular a signed cut bound $O(w/n)$ on either strip supplies (1) by trimming and the needed rate on the chosen strip, since $w\le l$. The slower cut bound $O(l/n)$ alone need not supply (1) by that trimming estimate.

These statements are conditional on a vanishing centre bit and the indicated spectral or cut hypotheses. They do not prove a strict density gap or an unconditional Ramsey bound at these sizes.

[DATA] [check_near_linear.py](check_near_linear.py) verifies the two scalar margins, 3,000 exponent triples and the before-and-after conditional inequalities on 1,077 anchors with 25,792 supported pairs and 6,462 probability loss tests. Posterior atom calculations and the exponent samples use fractions, and the entropy comparison uses numerical tolerances. The positive information margin is $\rho-1/117=5966717/355213170000$. Reran [check_two_phase.py](check_two_phase.py) for the observation step, along with the agreement cover, mixed incidence and cut extension tests. None of these checks certifies the limiting arguments.
