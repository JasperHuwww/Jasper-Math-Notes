# Reporting a minority bit with small probability

[JOINT CONSEQUENCE, provisional hand proof] The deterministic tree and the use of all failed leaves together are from [adaptive probes §§1–5](../adaptive-probes.md), §12.276. This note uses randomized messages, pays for discovering concentrated rows, and uses the full lower partial integral for the uncertainty. All logarithms are natural. The half regime, $v_*=n/(1+N/n^2)$ and $K(S)$ are as in that note and [prism errors](prism-errors.md).

## 1. Statements

On any list satisfying adaptive probes §1 with threshold $e$, the maximum own tip multiplicity $M$ satisfies
$$
      \boxed{\liminf\frac{\log M}{\log v_*}
               \ge \frac{e^2}{8\,(1.696)^2}.}                    \tag{1}
$$
In particular, under the half-regime hypotheses,
$$
      \boxed{N=O(n^{2+1/1131})\quad\Longrightarrow\quad
      \liminf_n\inf_{|S|\ge\rho_0 n}K(S)>0
                      \qquad(\rho_0>0\ \text{fixed}).}             \tag{2}
$$
The second conclusion uses the $6/7$ absolute bias estimate in prism errors (1), including its finite polynomial certificate. With only [cycle overlaps (1)](../cycle-overlaps.md), $e=.1339$ still gives (2) with $1291$ replacing $1131$.

The proof is for the unsigned count on dense squares. No four-edge conclusion, separate centre lower bound or result on an arbitrary dense graph of bad pairs follows here.

## 2. A randomized tree with a charge for concentrated inputs

As in adaptive probes §2, take a uniform retained triangle $(a,s,t),(x,b,t),(x,s,c)$ after discarding labels $b$ with list size below $\delta n^2$ for a sufficiently small fixed $\delta>0$. Write $A,B,C$ for $a,b,c$. For the prior $\pi_b$ of $A$ given $B=b$, the key $(a,b,s)$ gives $\pi_b(a)\le1/(\delta n)$. The joint density bound at fixed $b$ gives
$$
                 I(A;C\mid B)\le\log(M/\delta).                   \tag{3}
$$
Fix $0<\alpha<1$ and $0<\gamma< e^2/[8(1.696)^2]$. Fix $\lambda\in(0,1/2)$ small enough that
$$
             e/4-14\lambda>\tfrac12\sqrt{2\gamma}\,1.696.          \tag{4}
$$
Use $\eta=1/\sqrt{\log v_*}$, $\epsilon=1/\log n$ and depth cap $\lceil(\log n)^4\rceil$ for sufficiently large $n$. All decisions at node $u$ (including $b$) are made from its conditional law. The random messages of a sampled occurrence depend only on $A,B$ and fresh independent coins. In particular at fixed $A,B$ they do not depend on $C$ or $s$.

Let $\pi_u$ be the posterior law of $A$. Put
$$
    D_u=\{a:\pi_u(a)\ge v_*^\alpha\pi_b(a),\ \pi_b(a)>0\},
       \qquad r=\pi_u(D_u),\quad l=1-r .
$$
If $r\ge\eta$, ask whether $A\in D_u$. Terminate on yes (a successful leaf), continue on no. The prior mass of the yes set is at most $v_*^{-\alpha}$. If $r<\eta$, consider the **light law** conditional on $u,A\notin D_u$.

For each active $z\in B_b$ let $X=g(A,z)$, $q$ its minority probability under the light law (break ties by a fixed sign). Only consider $q\ge\lambda$. Try the binary message $U$ with
$$
  \Pr(U=1\mid u,A)=
   \begin{cases}
     \epsilon & A\in D_u,\\
     \epsilon/q & \text{light minority},\\
     0 & \text{light majority}.
   \end{cases}                                                     \tag{5}
$$
Send the first such message satisfying
$$
                    I(U;C\mid u)\ge\gamma I(U;A\mid u)             \tag{6}
$$
and continue on either branch. If none qualifies, stop at a failed leaf. A path reaching the depth cap first is marked truncated.

The message has probability $\epsilon$ of 1 and preserves the heavy proportion on each branch. The rare branch input divergence from the posterior is $l\log(1/q)$. On the ordinary branch the density ratio is $(1-\epsilon w)/(1-\epsilon)$ with $w=\Pr(U=1\mid u,A)/\epsilon$. Since $\mathbb E_u(w-1)^2=l(1/q-1)$, the bound $\log t\le t-1$ gives
$$
 \epsilon l\log(1/q)\le I(U;A\mid u)
 \le\epsilon l\left[\log(1/q)+\frac{\epsilon}{(1-\epsilon)\lambda}\right].
                                                                    \tag{7}
$$
The rare bit therefore costs at least $\epsilon(1-\eta)\log2$ in input information.

Let $L$ be the transcript within the tree at $B$, padded by constants if necessary. By the chain rule, the expected number of messages of type (5) is at most $\log n/(\epsilon(1-\eta)\log2)$ since $I(L;A\mid B)\le\log n$. The expected number of membership questions is at most $1/\eta$ because their yes branches are disjoint terminal events. Markov's inequality gives truncation probability $o(1)$. Their total input information cost is at most $(\log2)/\eta=o(\log v_*)$.

Write $P_{\rm succ}$ for success probability. A successful posterior supported on a prior set of mass at most $v_*^{-\alpha}$ has divergence at least $\alpha\log v_*$ by grouping that set. Thus by conditional data processing, the chain rule on (6) and the posterior expression for mutual information,
$$
 \log(M/\delta)\ge I(L;C\mid B)
 \ge \gamma\left[I(L;A\mid B)-(\log2)/\eta\right]
 \ge \gamma\left[P_{\rm succ}\alpha\log v_*-(\log2)/\eta\right].    \tag{8}
$$
Here a randomized transcript can have entropy much larger than its information about $A$. The input information is the quantity charged in (6).

## 3. Failure and the light law

Suppose failure has positive probability along a subsequence. Condition once on ending at a failed leaf and being light there. This keeps positive mass as $r<\eta$ at every failed leaf. Each conditional law at the resulting parameter $u$ is exactly its light law. The conditional input atoms are at most $v_*^\alpha/[(1-\eta)\delta n]=o(1/R)$, and the averaged row and label atoms remain $O(1/n)$. The restriction gives a fractional thinning of occurrences by a weight in $[0,1]$ depending only on $(a,b)$.

Take a fresh uniform symbol $z$, let $D=1_{\{z\in B_b\}}$, and $Y=g(T_b z,C)$ on activation, zero otherwise. Here and below $q$ and $\nu$ are the minority probability and mean of $X$ in the light law at $u,z$. Put
$$
    Z=1_{\{q\ge\lambda\}}(X-\nu)/(2q)
$$
with zero on the omitted part. At fixed $u,z$ with $D=1,\ q\ge\lambda$, denote the light mean of $Y$ by $m$ and the light minority mean by $m_-$. Direct centering gives
$$
                |\mathbb E_{\rm light}(ZY\mid u,z)|=|m_- -m|.
$$
Under the **full** node law the rare branch changes the mean of $Y$ by $l(m_- -m)$. Indeed the heavy part is unchanged and the light part is conditioned on the minority. Applying binary relative entropy to the terminal bit on just this branch gives
$$
  \tfrac12\epsilon l^2 (m_- -m)^2\le I(U;C\mid u)
       <\gamma\epsilon l\left[\log(1/q)+\frac{\epsilon}{(1-\epsilon)\lambda}\right]
$$
by failure and (7). Thus on active probes with $q\ge\lambda$,
$$
    |\mathbb E_{\rm light}(ZY\mid u,z)|
                      \le\sqrt{2\gamma\log(1/q)}+o(1)              \tag{9}
$$
uniformly for fixed $\lambda$. This uses the information in the proposed split at a failed node, before discarding heavy rows.

The lower estimate from adaptive probes §4 also survives. For the baseline $\mathbb E ZX D h(s,z)$, first fix $a,b$ and sum over leaf coins. The weighted average test of $z$ is bounded at fixed $\lambda$ and independent of $s$ at this $a,b$. The $(a,b,s)$ key and the cut of $h$ give $o(1)$. With $J$ indicating $D=1,H(s,z)=0,XY=1$, the active comparisons yield $XY=D h(s,z)+2J$ up to vanishing full error and $\mathbb E J\ge e/8-o(1)$ by [pair charts (2)](../pair-charts.md) and the $n$ load on $b,s$. All estimates are in the single positive-mass restriction just made. Since $ZX\ge1$ on the retained probes and $ZX=0$ elsewhere,
$$
            \mathbb E ZY\ge e/4-2\Pr(D=1,q<\lambda)-o(1).          \tag{10}
$$

## 4. The lower partial integral

Under the failed light law put $p=\Pr(D=1)=1/2+o(1)$. For any event of $(u,z)$ inside activation let $d$ be its probability conditional on $D=1$, and $a$ the integral of $q$ on it with the same denominator. Apply [probe gains (2)](probe-gains.md) with the atom and marginal bounds in §3. It gives
$$
  pd\le pa+\sqrt{6pa}+o(1),\qquad
  a\ge(\sqrt{d+3}-\sqrt3)^2-o(1)=\int_0^d Q(t)\,dt-o(1),
  \quad Q(t)=1-\sqrt{3/(3+t)}.                                    \tag{11}
$$
In particular $a\ge d^2/14-o(1)$ by rationalizing, so $\Pr(q<\lambda\mid D=1)\le14\lambda+o(1)$. Taking the event $q<s$ in (11) gives
$$
  \mathbb E[(s-q)_+\mid D=1]\le\int_0^1(s-Q(t))_+\,dt+o(1).
$$
The function $\psi(q)=\sqrt{\log(1/q)}$ is decreasing convex on $(0,1/2]$ as its second derivative has the sign of $2\log(1/q)-1$. Extend it by its tangent below $\lambda$. This bounded extension is a constant plus nonnegative weights of $(s-q)_+$, using the endpoint slope at $1/2$ and integrating its second derivative over $[\lambda,1/2]$. Therefore the expectation of the extension on activation is at most $\int_0^1\psi(Q(t))\,dt+o(1)$. This comparison does not require integrability of the original $\psi(q)$ at a zero bit probability.

For $t>0$, $Q(t)=t/(3+t+\sqrt{3(3+t)})\ge t/(6+3t/2)$. Hence $\log(1/Q(t))\le\log(6/t)+t/4$. Jensen on $[0,1/4]$ and $[1/4,1]$ separately gives
$$
 \int_0^1\psi(Q(t))\,dt
 \le \tfrac14\sqrt{1+\log24+1/32}
       +\tfrac34\sqrt{1+\log6-(\log4)/3+5/32}
 <\tfrac14(2.052)+\tfrac34(1.577)<1.696 .                        \tag{12}
$$
Use $\log24<3.179$, $\log6<1.792$ and $\log4>1.386$, with rational tests in [the checks](check_rare_reports.py).

By (9) and (12), $\mathbb E ZY\le\tfrac12\sqrt{2\gamma}\,1.696+o(1)$ since omitted probes have zero contribution. This contradicts (4) and (10). Thus failure has vanishing probability, success has probability $1-o(1)$, and (8) proves (1) on letting $\alpha$ and $\gamma$ approach their respective upper limits.

## 5. Applications

For (2) take $e=.1428<1/7$. The right hand side of (1) exceeds $1/1130$. Apply [prism errors §5](prism-errors.md) at the larger multiplicity exponent, since $R=O(v_*^{1/1130})$ under the stated count bound. This uses precisely the two active comparisons from $K(S)=o(1)$, followed by the two orders of the matching list and the directed insertions.

More generally the proof only needs the mismatch lower bound on every positive-mass thinning relevant to (10). A uniform such bound on sublists passes to weights in $[0,1]$ by integrating level sets. Equivalently a positive weighted deficit would give a level set of positive mass with positive deficit. In [adaptive probes §6](../adaptive-probes.md), take $\sigma=1.18\cdot10^{-8}$ from [probe gains §3](probe-gains.md) and $e=8\sigma$. Then
$$
              8\sigma^2/(1.696)^2>3.87\cdot10^{-16}.
$$
Thus the one-activation and signed-column applications there admit $3.87\cdot10^{-16}$ in place of $2.75\cdot10^{-16}$. For the former the repetition limit remains $O(v_*^\gamma)=o(v_*)$. For the latter, after the same scalar restriction and marginal truncations take one tree with input column $a$, terminal column $c$ and fixed active strip of relative size $1/2+o(1)$. Use the transposed (11). The leaf-averaged test at fixed $a$ is independent of $s,c$, so the truncated $(a,s)$ density permits the baseline cut. The fractional restriction can only decrease the original weights before normalization. The strip shrinkage for the lower-tail estimate and restoration of the original strip for unmasked agreement are as in adaptive probes §6. No replacement of a forced sign by an auxiliary random sign is involved.

## 6. Finite checks and limitations

[DATA] [Checks](check_rare_reports.py) with seeds 1157397 and 1157398 used 128 trees with 518 membership questions (including deterministic yes answers), 637 accepted randomized reports and 788 terminal leaves. Another 1,037 nonconstant mixed nodes have two heavy rows and four light rows. Posterior mass recovery and the mean-shift formula are checked in rational arithmetic. The chain rule, posterior divergence bound, rare-branch inequalities and total membership information cost are numerical checks. The finite trees use small thresholds and a depth cap of five to exercise the branches. The rate tests are exact, giving $127449/143820800>1/1130$. No sampling result is used to infer a limit or certify the underlying cut estimates.

A possible further variant chooses a light-law posterior minority probability $1-q$ instead of one on the rare branch. The candidate factor replacing $\log(1/q)$ in (9) is $(1-q)^2\log((1-q)/q)/(1-2q)$. One would need a uniform lower bound on report information near $q=1/2$ or a hybrid switch, as well as a fresh integration argument. This variant is unnecessary for (1)–(2). The more substantial obstruction is still the third moving sign in the individual centre comparison. No lower bound on its mismatch on all failed leaves is assumed.
