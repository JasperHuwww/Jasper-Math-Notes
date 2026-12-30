# One incident shadow and the two ends of the multiplicity scale

[JOINT PROOF, provisional hand proof] This uses the two tests of [centre split §2](../centre-split.md), separated projections as in [pivot transfer §1](pivot-transfer.md) and the occurrence convention of [outer residuals](outer-residuals.md). One incident approximation suffices here. The cost is a head-mass threshold on the outer spectrum. The product test in outer residuals §7 has no such threshold below one.

## 1. Statement

Use $|E|/n^2\to1/2$, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either sign. Keep any sublist of the original triangles with three outer holes
$$
      (a,s,t),\quad (i,b,t),\quad(i,s,c).
$$
Let $M_0=(1/8+o(1))n^3$ denote the original count. For a surviving occurrence use $m$ for its remaining tip multiplicity at $(a,b,c)$, counting all surviving labels. Use the actual matching $(p,b,z)$ with $z=P_b p$. As usual put $I=F(p,s),J=H(s,z)$, $W=g(p,c)g(a,z)$ and $X=\sigma g(p,t)$. With the clipped skew version of $d_{bs}$ let
$$
    \alpha=(1+d_{bs})/2,\qquad
    u=\frac4n\sum_{p\in A_b} I W,\qquad
    B_g(v)=\sum_{l\le\lceil v\rceil}\lambda_l(g)^2
$$
where $\lambda_l(g)$ are the singular values of $g/n$. Let $S\subseteq Y$ be arbitrary, possibly moving. Suppose $f1_S$ has a rank $r\ge1$ approximation with vanishing mean squared error in full units. No rank condition is put on $h$.

For **every** $A=A_n\to\infty$ define
$$
          L_m=B_g(A r m),\qquad H_m=B_g(A r n/m).
$$
Then uniformly over the deletion, on surviving occurrences with $s\in S$,
$$
 \boxed{\quad
     L_m\ \ge\ u\ \ge\
       \max\left\{\alpha,\ 1-\frac{2(1-\alpha)H_m}{1-\alpha+H_m}\right\}
             \ \ge\ \frac{1-H_m}{1+H_m} .\quad}                  \tag{1}
$$
All inequalities hold in mean positive deficit divided by $M_0$. The fraction with zero numerator and denominator is assigned zero. In particular there is no need to divide by a possibly small type size. Interchanging $X,Z$ proves the assertion with the approximation on $1_S h$ instead, and $J$ replacing $I$ in $u$. In that case the activating sign is $\sigma g(i,z)$.

A direct consequence independent of the label bias is
$$
               (1+L_m)(1+H_m)\ \ge\ 2 .                           \tag{2}
$$
If the two heads at a proposed multiplicity window are both at most a fixed $\beta<\sqrt2-1$, the window carries negligible original mass. An asymmetric version uses $(1+\beta_1)(1+\beta_2)<2$.

## 2. Restricting the norm of the head

Take $k$ with $\sqrt k\,\lambda_{k+1}(g)=o(1)$, $D=g^{[k]}$ at entry scale, $R=g-D$, and $B=B_g(k)$. We will use the three arrays
$$
              D_1=D(p,c),\qquad D_2=D(a,z),\qquad D_3=D(p,t).
$$
For each of them we have in absolute mean on the original occurrences
$$
       \frac4n\sum_{p\in A_b} I D_l^2=B+o_{L^1}(1),\qquad
       \frac4n\sum_{p\in A_b} I D_l=o_{L^1}(1).                    \tag{3}
$$
In the second comparison $I$ may be replaced by **any** mask of modulus at most one depending on $p,b,s$ only. The first is only asserted here for $I$.

To check (3), test against arbitrary signed occurrence weights of modulus at most one. At fixed $b,s$, $c,t,a$ each index the triangles there injectively. Indeed $c$ recovers $i=T_s c$, $t$ recovers $i=T_b t$, and $a$ recovers $t=P_s a$. The probe rows and symbols also correspond injectively. Thus the linear comparison follows at once from the vanishing operator norm of $D/n$. For the square replace $D_l^2$ by $D_l g_l$ with $g_l$ indexed the same way. The tested error is a rectangle pairing of the residual against a restricted head with rank at most $k$ and normalized Frobenius norm at most one, costing $O(\sqrt k\,\lambda_{k+1}(g))$.

Write $v=c,a,t$ respectively. At fixed $b,v$ we can now remove $I$ in favour of $1/2$ by the cut of $f$. Indeed the other vector on $p$ has normalized norm at most one by the row or column bound for $D$, the remaining weights are on $s$, and each $b,v,s$ is used at most once. At fixed $v$ remove the remaining matching indicator by the cut of $F$ for $l=1,3$ or $H$ for $l=2$, using $z$ as the probe coordinate for $l=2$. The total multiplicity at $(b,v)$ is at most $n$. The unrestricted average of $Dg$ on this row or column equals its head energy by projection, equal to $B$ up to vanishing absolute mean by [one product (4)](one-product.md). This proves (3) without assuming uniform integrability of $D^2$.

## 3. Small multiplicity

Consider an arbitrary selection of surviving occurrences with $s\in S$ and $m\le U$. Use $k$ as above with $rU\le k$. Then
$$
           \frac4n\sum_{p\in A_b}I(W-D_1D_2)=o_{L^1}(1)            \tag{4}
$$
in the original denominator on the selection. We justify both replacements because the second one has an unbounded weight.

Write $I_0$ for the marked approximation to $I$, obtained by adding the marked constant to the truncated $f1_S$ and dividing by two. Its rank is at most $r+1$ and the mean squared error on $S$ vanishes. For the term $R(p,c)g(a,z)$, fix $a,b$ and use columns $s$. The selected array of $R(p,c)$ has probability operator norm at most $\sqrt U\lambda_{k+1}(g)$ because the map to $c$ repeats a value at most $U$ times. The probe mask $I_0$ times $g(a,z)$, restricted to these columns and matching rows with arbitrary signed occurrence weights, has rank at most $r+1$ and bounded normalized Frobenius norm. Hence their pairing vanishes. The error replacing $I$ by $I_0$ vanishes by Cauchy since the mean of $R(p,c)^2$ is bounded, using the key $b,s,c$.

For the term $D_1R(a,z)$ fix $b,c$ and use columns $s$. The map to $a$ has the same repetition bound $U$. The test $I_0 D_1$ with column weights has rank at most $r+1$. Its mean squared norm over $b,c$ is bounded and the corresponding approximation error tends to zero. In fact for $J_0=I_0$ or $1_S I-I_0$,
$$
  n^{-4}\sum_{\tau\text{ selected}}\sum_{p\in A_b}
            J_0(p,s)^2 D(p,c)^2
       \le \mathbb E_{p,s} J_0(p,s)^2                            \tag{5}
$$
by the key $b,s,c$ and the row norm of $D$. The residual $R(a,z)$ has bounded integrated squared norm by the key $b,s,a$. Apply the same rank bound and Cauchy. This proves (4). In particular (3) and Cauchy give $|u|\le B$ in mean positive excess there.

## 4. Large multiplicity

Write $\langle V\rangle=(4/n)\sum_{p\in A_b}I V$. The mass $\langle 1\rangle$ is $1+o_{L^1}(1)$ and $\langle J\rangle=\alpha+o_{L^1}(1)$ by the cuts and the definition of $d$. On $I=1$ the baseline forces $W=1$ whenever $X=1$ or $J=1$, outside negligible error. On the mixed type $I=1,J=0$, $X$ is balanced in absolute occurrence mean with full denominator, by the cut at fixed $b,s$ as $t$ varies. Consequently
$$
  u\ge\alpha-o_{L^1}(1),\qquad
  \langle XW\rangle=1-u+o_{L^1}(1).                              \tag{6}
$$
For the second identity use $XW=1+X-W$ when $X\le W$. No assumption about the score on $00$ is needed.

Now take any selection with $s\in S$ and surviving $m\ge T$. Let $k$ be separated with $rn/T\le k$. Then
$$
                  \langle XW\rangle
                       =\sigma\langle D_3 W\rangle+o_{L^1}(1).
                                                                    \tag{7}
$$
Indeed at fixed $a,b$ the array $W$ on the selected columns $s$ has rank at most $n/T$ after zero padding, since there are at most that many distinct $c$ using the **preselection** surviving counts at $a,b$. Its entries have modulus at most one. Multiply by $I_0$ for a rank at most $(r+1)n/T$ and pair against $R(p,t)$ with $t=P_s a$ an injection. The rank bound gives a vanishing error, including with arbitrary signed column weights. The original approximation error is negligible by Cauchy.

Subtract from $W$ the constant one on $J=1$ and the best constant in $[-1,1]$ on $J=0$ within the masked law. Both subtractions cost $o_{L^1}(1)$ in (7) by the linear comparison in (3). In any limiting tuple of the bounded statistics off the exceptional errors, put $d=1-\alpha$. If $d>0$, write $v=(u-\alpha)/d\in[0,1]$. The remaining mean square is $d(1-v^2)$, since $W$ is a sign and is one on $11$. Hence (3), (6), (7) and Cauchy give
$$
                   d^2(1-v)^2\le B d(1-v^2).
$$
This gives $1-u\le2d B/(d+B)$ including $v=1$. At $d=0$ one has $u=1$ already. The result holds in mean deficit by boundedness and subsequence extraction. It is at least as strong as centering only once on $I$.

## 5. Moving scales

For the small end bin the values of $L_m$ in intervals of fixed length $\epsilon$. In each nonempty bin let $U$ be the largest surviving multiplicity among the selected occurrences. If $ArU\ge n$ then the bound by one suffices throughout the bin up to $\epsilon$. Otherwise there is a separated rank between $\lceil rU\rceil$ and $\lceil ArU\rceil$ by summing $k\lambda_{k+1}^2$ over dyadic ranks. Its head mass is at most the top of the bin. Apply §3. For the large end bin $H_m$ and take $T$ to be the smallest surviving multiplicity in the bin. Use the ranks between $\lceil rn/T\rceil$ and $\lceil Arn/T\rceil$ and §4. If the upper rank is full, the lower bound with $B=1$ follows already from $u\ge\alpha$. The expression $2dB/(d+B)$ is uniformly continuous on the closed unit square with the stated convention. Let $\epsilon$ decrease after taking limits. This proves (1), including arbitrary prior occurrence deletion and the case of small bins.


## 6. Consequences for arbitrary deletion

Take $1\le j\le n$ with $\limsup B_g(j)\le\beta<1/2$. Suppose first $S=Y$. Uniformly for the surviving list,
$$
  \boxed{\quad \lim_{\eta\downarrow0}\limsup_n
      \sup_{\mathcal L} M_0^{-1}
       \#\{\tau\in\mathcal L:m\le\eta j/r\}\le\beta.\quad}        \tag{8}
$$
Indeed on a contrary sequence $\eta\to0$ choose $A\to\infty$ with $A\eta\le1$. By (1) the exceptional occurrences have $\alpha\le\beta+\epsilon$ up to negligible mass for any sufficiently small fixed $\epsilon>0$. In the original law, $(b,s)$ has weight $2\alpha+o_{L^1}(1)$ relative to uniform pairs by [reverse words §5](../reverse-words.md). For each unordered pair the two values are $\alpha,1-\alpha$ so at most one is at most $\beta+\epsilon$. Hence the original mass of the event is at most $\beta+\epsilon+o(1)$. Send $\epsilon$ to zero. This uses the original law before deletion.

Thus if at most $\delta M_0$ occurrences are deleted, at least $(1-\beta-\delta-\epsilon)M_0$ survivors have $m>\eta j/r$ for some fixed $\eta>0$ depending on $\epsilon$ and the sequence. Equivalently, for the unscored cost at $T=\lfloor\eta j/r\rfloor$ its lower limit divided by $M_0$ tends to at least $1-\beta$ as $\eta\downarrow0$. Apply (8) after truncating all original tips to $T$, not by applying a cap to the original multiplicities inside a surviving event.

For general $S$ of density $\rho_n$, the same argument gives at least
$$
      \left(\max\{\rho_n-\beta,\ \rho_n^2(1-\beta)\}
                   -\delta-\epsilon\right)M_0                    \tag{9}
$$
survivors with $s\in S$ above the threshold. For the first bound use the uniform $s$ marginal as in [outer residuals §7](outer-residuals.md), and for the second apply the skew count inside $S^2$ of original mass $\rho_n^2+o(1)$.

For example, at $N=O(n^2)$, suppose the squared singular mass of $g/n$ at ordinary singular values of $g$ at most $L\sqrt n$ has lower limit strictly above $1/2$, for some fixed $L$. Choose $j=\lfloor c n\rfloor$ with $c>0$ small enough to give $\beta<1/2$. If **only one** adjacent sign admits a global rank $r=O(n^{1-\gamma})$ approximation with vanishing mean squared error for some fixed $\gamma>0$, then after arbitrary quarter deletion a proportion at least $3/4-\beta-\epsilon$ in the original denominator satisfies simultaneously
$$
           m>c' n^\gamma,\qquad Q_\omega>c'
$$
for some fixed $c'>0$. This uses (8) and [outer residuals (7)](outer-residuals.md), splitting the tolerance. It allows one large adjacent rank unconditionally on that side. The two-rank version there requires only positive bounded-scale mass.

A second way to include the score works at $N=o(n^3)$. On $S^2$ the original mass at $\alpha\ge1/2$ is at least $\rho_n^2/2-o(1)$ by skew. Of these, up to negligible mass the survivors have $m>\eta j/r$ for some fixed small $\eta$, by (1) in the iterated sense above (allow any fixed mass tolerance). Suppose $j/r\ge c n/v_*^\xi$ with $c>0$, $0<\xi<\log(4/3)/\log2$, $v_*=n/(1+N/n^2)$. Then [equal end reports (1)](../equal-end-reports.md) at agreement $1/2$ excludes a vanishing score on positive mass there. After a deletion of size at most $\delta M_0$, at least $(\rho_n^2/2-\delta-\epsilon)M_0$ occurrences have **both** $m>\eta j/r$ and $Q_\omega>\eta$ for a sufficiently small fixed $\eta$. This last assertion uses the separate posterior argument there and is conditional on it.

Finally if $\limsup B_g(j)<\sqrt2-1$ and $S$ is arbitrary, (2) gives
$$
  \lim_{C\to\infty}\limsup_n\sup_{\mathcal L} M_0^{-1}
  \#\{\tau\in\mathcal L:s\in S,\ C rn/j\le m\le j/(Cr)\}=0.        \tag{10}
$$
Apply (2) on a contrary subsequence with $A=C\to\infty$. This window can be empty, for example when $r\ge j/\sqrt n$. The conclusions do not prove any of the spectral hypotheses from the half regime.


## 7. Check of the posterior input to §6

[REVIEW] The part of [equal end reports §§2–4](../equal-end-reports.md) needed here survives the order of restrictions. The list entering that argument may retain only some labels from a tip. The number of selected tips under $m\ge T$ is at most $M_0/T$ because $m$ is measured before the agreement and score filters. After discarding sparse $b$, let $L$ be the resulting size and $B'$ the number of used tips. The information estimate uses the new counts $m'$ only,
$$
       I(s;\omega\mid b)\le\log n+\log\mathbb E(1/m')
                        =\log(n B'/L).
$$
It therefore does not presume a per-tip lower bound survived. At fixed $b,s$, $t$ is injective and the channel can sample exactly the selected $t$. Conditioning on a message drawn from $b,s$ preserves this conditional channel. In particular the active-probe prediction error stays negligible after restricting to an event of messages of probability bounded below.

For clarity, specialize to the $d=1/2$ input needed here. If the exponent were $\xi<\log(4/3)/\log2$, choose a penalty $\gamma$ and $0<\theta<1$ with $\xi<\theta\gamma<\gamma<\log(4/3)/\log2$. A maximizer of [posterior probes (3)](../posterior-probes.md) with $K=v_*^\theta$, $\epsilon=(\log v_*)^{-1/2}$ and bonus $2/\epsilon$ leaves a positive mass of unrewarded messages by the information bound. Splitting any one such message by a small weight of an alternative posterior proves (5) there by the chain rule, since the complementary input and output divergences are second order for each fixed finite distribution and no reward is lost. Splitting off the heavy set also proves its posterior mass is at most $\gamma\log(2)\epsilon/2$. The full posterior must be used for divergence, while the light law has maximum atom $O(v_*^\theta/n)=o(1/R_0)$ and overall label marginal $O(1/n)$. Conditioning on the light part changes probabilities by $o(1)$.

Let $q_\pm$ be the probabilities of the two equal types at an independent active probe, conditional on the unrewarded message and probe. Write $a=|q_+-q_-|$. In a limiting law the more frequent type has probability at most $((1+a)/2)^{1/\gamma}$ by conditioning the input on that type. Indeed the output bit is then deterministic up to vanishing integrated errors on type probabilities bounded below, and its original probability is $(1+a)/2$ by the conditional channel prediction. Apply the divergence bound and data processing and let the lower cutoff tend to zero. This argument only uses the more frequent type. By [probe gains (2)](probe-gains.md), $a=1$ has no limiting atom. In detail the event $a\ge1-\lambda$ together with activation has light-law minority probability for $f(p,s)$ at most $\lambda/(1-\epsilon)$. Its full-probe probability $D$ satisfies
$$
     D\le D\lambda/(1-\epsilon)+\sqrt{6D\lambda/(1-\epsilon)}+o(1).
$$
The trimmed matching degrees make the change back to active probes bounded. This verifies the endpoint step.

Put $r_0=1/\gamma$. The strictly convex function $((1+a)/2)^{r_0}-a$ is positive at zero, negative at $1/2$ and zero at one. Thus $a$ is at most its smaller root $a_0<1/2$ almost surely. By convexity $q_++q_-\le2((1+a)/2)^{r_0}-a\le\max(2^{1-r_0},a_0)<1/2$, contradicting the original agreement lower bound. That lower bound persists in the message law since the pair density is bounded and it holds on each selected pair up to integrated absolute error. This audits the threshold actually used in §6, without needing the second branch of the general exponent or the information average in §5 of the peer note.

[DATA] [Checks](check_one_mask.py), seed 556, passed 55,081 rational conditional tuples and 820 opposite-order mass bounds. On 114 finite boards the script checked 8,918 activation identities including 501 sign defects, 11,109 masked square replacements with their operator errors, 231,738 telescoping records, 8,232 first rank bounds, 8,286 weighted second rank bounds, 6,894 large-multiplicity rank bounds and 5,400 mean squared norm and error bounds. Projections are numerical Jacobi tests only. They neither certify asymptotic limits nor construct a counterexample to the unrestricted problem.

