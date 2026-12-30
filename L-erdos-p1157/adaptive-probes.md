# Choosing a probe by its conditional information ratio

[PROOF, provisional hand proof] We improve the power in [cycle overlaps](cycle-overlaps.md) by allowing the next probe symbol to depend on the outer label and earlier row answers. Only the terminal leaves of a finite decision tree need a cut estimate. Its depth and number of possible symbols need no asymptotic control.

## 1. Statement

Use the half regime, $R=1+N/n^2$ and $v_*=n/R$ of [square bias](square-bias.md). In particular $N=o(n^3)$, so $v_*\to\infty$. Write $P_b:A_b\to B_b$ for the matching at $b$ with inverse $T_b$. Use the three projection indicators $F,G,H$ and their signs $f,g,h$. Recall the unsigned reversal count
$$
 K(S)=n^{-4}\sum_{b,s\in S}\sum_{p\in A_b\cap A_s,\ z\in B_b\cap B_s}
                 G(T_b z,P_s p)G(T_s z,P_b p).
$$
For each fixed $\rho_0>0$ the new bound is
$$
   \boxed{\quad N=O(n^{2+1/1801})
     \quad\Longrightarrow\quad
     \liminf_n\inf_{|S|\ge\rho_0 n}K(S)>0 .\quad}                    \tag{1}
$$
This addresses the unsigned statistic at half density. It does not settle the two separate signs, arbitrary dense graphs of pairs or the strict occupancy problem.

Here is the more general estimate. Take any list of distinct triangles
$$
                      (a,s,t),\quad (x,b,t),\quad (x,s,c)
$$
of positive lower density in units $n^3$. For $z\in B_b$ put $W=g(a,z)g(T_b z,c)$. Assume that
$$
  W=1\ \text{if}\ H(s,z)=1\ \text{or}\ F(T_b z,s)=1,\qquad
                   d_{bs}\le1-e                                  \tag{2}
$$
with $0<e<1$ fixed. The sign implication allows $o(n^4)$ errors in the list times probes. The bias bound is a restriction on the list, where $d_{bs}=2\mathbb E_p F(p,b)f(p,s)h(s,P_b p)$. For the maximum own tip multiplicity $M=\max_{a,b,c}m(a,b,c)$ one has
$$
               \liminf\frac{\log M}{\log v_*}
                          \ \ge\ \frac{e^2}{8(2+\log 7)}.         \tag{3}
$$
Logs are natural. Thus for every strictly smaller positive exponent $\gamma$, all but $o(n^3)$ occurrences on the list have $m(a,b,c)>C v_*^\gamma$ for every fixed $C$. Otherwise use the low part as a new list on a subsequence. Its own multiplicities cannot increase.

## 2. A decision tree at each label

Take any $0<\alpha<1$ and $0<\gamma<e^2/[8(2+\log 7)]$. First discard labels $b$ having fewer than $\delta n^2$ occurrences, for fixed $\delta$ smaller than half the lower list density. Retain the uniform occurrence law on the remainder. Write $A,B,C$ for its random $a,b,c$. In particular
$$
 \Pr(A=a\mid B=b)\le1/(\delta n),\qquad
                  I(A;C\mid B)\le\log(M/\delta).                  \tag{4}
$$
The first bound uses the key $(a,b,s)$. For the second, conditional on $b$ the joint density of $A,C$ against uniform product is at most $M/\delta$, and its relative entropy against uniform product dominates the mutual information.

For each $b$ construct a binary tree, each node a set of possible rows with its original conditional law given $b$ restricted to those rows and normalized. A node has mass $\pi$ in the original conditional law given $b$. Only positive-mass nodes are used. Denote the current node, including $b$, by $u$. Its decision is as follows.

* Stop when $\pi\le v_*^{-\alpha}$.
* Otherwise, if some $z\in B_b$ gives a nonconstant bit $X_z=g(A,z)$ with
$$
                   I(X_z;C\mid u)\ \ge\ \gamma\,\mathsf H(X_z\mid u), \tag{5}
$$
split on that bit, taking the first such $z$ in a fixed order. Here $\mathsf H$ is Shannon entropy.
* If neither condition applies, stop at a failed leaf.

A bit split has two nonempty children, so the tree terminates. The tree is specified using the probability law, and the path of a sampled occurrence is a deterministic function of $A,B$ alone. The conditional law of $C$ on any node is the one induced by this function, with no restriction by the value of the sampled $C$.

Let $L$ be the terminal leaf index within each tree. By the chain rule, summing (5) with node probabilities as weights,
$$
  \log(M/\delta)\ge I(A;C\mid B)\ge I(L;C\mid B)
       \ge\gamma\,\mathsf H(L\mid B)
       \ge\gamma\alpha\log v_*\ \Pr(\text{not failed}).             \tag{6}
$$
For example one may pad all paths with constant bits to the maximum finite depth before applying the chain rule. The last inequality uses the surprisal $-\log\pi$ of each nonfailed leaf.

## 3. Uncertainty on the union of failed leaves

Suppose failure has positive probability on a subsequence. Condition once on all failed leaves together. This gives another uniform positive-density sublist and does not change the conditional law at any of its leaves. Let $u$ be its random leaf, $b$ the label there and $z$ an independent uniform symbol. Define
$$
        \nu=\mathbb E[g(A,z)\mid u,z],\qquad q=(1-|\nu|)/2,
             \qquad D=1_{\{z\in B_b\}} .
$$
Conditionally on a leaf the row atoms are at most $v_*^\alpha/(\delta n)=o(1/R)$. The unconditional row marginal has density $O(1)$ against uniform since the list key bounds each row load by $n^2$. Likewise the label marginal has bounded density. Consequently $p=\mathbb E D=1/2+o(1)$ and [probe gains §2, (2)](ramsey/probe-gains.md) applies with parameter $u$. For any event of $(u,z)$ contained in $D=1$, let $d$ be its conditional probability given $D=1$, $a$ the conditional integral of $q$ on it with the same denominator. Then
$$
        pd\le pa+\sqrt{6pa}+o(1),\qquad
        a\ge d^2/14-o(1).                                         \tag{7}
$$
Indeed $(pd-pa)^2\le6pa+o(1)$ implies $p^2d^2\le(6+2pd)pa+o(1)$. No uniformity of the cuts over individual tiny leaves is used.

For each fixed $0<s\le1/2$, apply (7) on $q<s$. With $U$ uniform on $[0,1/7]$ we have
$$
       \mathbb E[(s-q)_+\mid D=1]\le
                \max_{0\le d\le1}(sd-d^2/14)+o(1)
                    =\mathbb E(s-U)_++o(1).                       \tag{8}
$$
Also $\Pr(q\le\lambda\mid D=1)\le14\lambda+o(1)$ for fixed $\lambda>0$. Take $\phi_\lambda(q)=\log(1/q)$ for $q\ge\lambda$, continued by its tangent below $\lambda$. This convex decreasing function is a constant plus nonnegative weights of the functions in (8). Explicitly it is
$$
        \log 2 + 2(1/2-q)
                 +\int_\lambda^{1/2}(s-q)_+\frac{ds}{s^2}.
$$
Thus for fixed $0<\lambda<1/2$,
$$
       \mathbb E[\phi_\lambda(q)\mid D=1]
             \le\mathbb E\log(1/U)+o(1)=1+\log 7+o(1).            \tag{9}
$$
The integral uses boundedness at fixed cutoff. There is no claim of a bound on the untruncated log moment of $q$, which may have zeros.

## 4. No positive mass can fail

On active probes put $X=g(A,z)$, $Y=g(T_b z,C)$, and put $Y=0$ off activation, keeping $X$ everywhere. Use
$$
                    Z=1_{\{q\ge\lambda\}}\frac{X-\nu}{2q}
$$
with zero on the omitted part. Then $ZX\ge 1_{\{q\ge\lambda\}}$. The baseline term $\mathbb E ZX D h(s,z)$ is $o(1)$: fix $a,b$ so the leaf is fixed. Each $s$ specifies at most one retained occurrence, and the remaining factor is a bounded function of $z$ at this $a,b$. Apply the cut of $h$ with $\lambda$ fixed, then sum over $a,b$ using the positive list density.

By (2), $XY=D h(s,z)+2J$ up to vanishing full error, where $J$ indicates $D=1,H(s,z)=0,XY=1$. The $10$ matching entries in [pair charts (2)](pair-charts.md) give $\mathbb E J\ge e/8-o(1)$, since each $b,s$ has at most $n$ occurrences and the failed sublist still has positive density. It follows that
$$
                 \mathbb E ZY\ge e/4-14\lambda-o(1).               \tag{10}
$$
Indeed losing all of $J$ at $q<\lambda$ costs at most $2p(14\lambda+o(1))$. All errors here are taken after conditioning on failure, once only.

Fix an active $u,z$ with $q\ge\lambda$. Binary relative entropy, as in [cycle overlaps (9)](cycle-overlaps.md), gives
$$
  \mathbb E\big[(\mathbb E[Y\mid X,u,z]-\mathbb E[Y\mid u,z])^2
                     \mid u,z\big]\le2I(X;C\mid u,z)
                   \le 2\gamma\,\mathsf h(q),
$$
where $\mathsf h(q)=-q\log q-(1-q)\log(1-q)$. The last step holds pointwise by failure of (5). The bit is nonconstant at this cutoff. By conditional centering and $\mathbb E[Z^2\mid u,z]=(1-q)/q$, Cauchy gives
$$
 \mathbb E[ZY\mid u,z]\le\sqrt{2\gamma\,\mathsf h(q)(1-q)/q}
                     \le\sqrt{2\gamma(1+\phi_\lambda(q))}.
$$
The last inequality uses $-(1-q)\log(1-q)\le q$ and is also valid, with zero left side, on omitted active probes. Integrate with (9) and Jensen. Comparing to (10) gives
$$
              e/4-14\lambda\le\tfrac12\sqrt{2\gamma(2+\log 7)}
$$
after taking the limit. Send $\lambda$ to zero. This contradicts the choice of $\gamma$. Therefore failure has probability $o(1)$, and (6) proves (3) by letting $\alpha$ and $\gamma$ approach their respective upper limits.

## 5. From lists to the square

Take $e=.1339$. We have $(1-e)^2>3/4$ and $e^2/[8(2+\log 7)]>1/1800$ since $\log 7<2$. The hypothesis in (1) gives $R=O(v_*^{1/1800})$. If $K(S)=o(1)$ along a subsequence, both active tests in (2) hold on the directed good pairs by [pair charts §2](pair-charts.md). Formula (3) with the own sublist cutoff implies $m/R\to\infty$ in occurrence probability there. As in that section, [fresh flip (5)](fresh-flip.md) removes the activation on the good pairs. By [cycle overlaps (1)](cycle-overlaps.md) and skew, a positive fraction of $S^2$ is good in both orders. Now use [square bias §§4–5](square-bias.md) and the insertion certificate of pair charts. This proves (1).

In fact (3) needs only the key $(a,b,s)$, bounded load $O(n)$ on $(b,s)$, $W=1$ on the $H$ activation in full mean, and $\mathbb E J\ge e/8-o(1)$ on **every positive-density thinning**. The second activation and bias hypothesis supply the last property. A gain known only on the starting list would not suffice for this proof.

## 6. With a single activation, or a signed pair of columns

[JOINT CONSEQUENCE, provisional] The last observation in §5 and the two-colour separation in [probe gains §3](ramsey/probe-gains.md) give the absolute exponent
$$
                        \gamma_0=2.75\cdot10^{-16}                 \tag{11}
$$
both for [uniform tip power (2)](uniform-tip-power.md) and for [power mask removal (2)](power-mask-removal.md). In each conclusion one may take any fixed multiple of $v_*^{\gamma_0}$ in the low cutoff. The one-active-test version of (1) in uniform tip power does not include the $F$ test or impose a restriction on $d_{bs}$.

Indeed put $\sigma=1.18\cdot10^{-8}$ and take $e=8\sigma$ in the information calculation. Then
$$
             \frac{e^2}{8(2+\log 7)}>2\sigma^2
                      =2.7848\cdot10^{-16}>\gamma_0.
$$
Assume the low part at a fixed multiple has positive mass. With the one $H$ activation, the table $(a,s)\mapsto c$ at $b$ has column uniqueness and row repetition $O(v_*^{\gamma_0})=o(v_*)$. For every retained sublist of positive density, the separation applied on $A_b$ with the two factors $g(a,P_b p),h(s,P_b p)$ says that the mismatch with the baseline has mass at least $\sigma-o(1)$ in the normalized sublist times uniform probes. Here $|A_b|/n=1/2+o(1)$ except on negligible label mass. The mismatch on $H(s,z)=1$ is negligible by the one test. Thus $\mathbb E J\ge\sigma-o(1)$ on the failed leaves if their mass stays positive, exactly as required.

In the signed-pair setting use the notation $(s,a,c,\xi)$ and the fixed strip of power mask removal §1. Shrink the strip if necessary to relative size $1/2+o(1)$. Truncate both marginal densities, restrict to one scalar $\xi$ and normalize the positive low-density sublaw. These restrictions are possible by uniform integrability. Use just one tree, splitting on the bits $g(p,a)$ of the input column with $p$ in the strip. Use the other column as terminal data, with bit $\xi g(p,c)$ there. The joint density of the two columns is bounded by $O(v_*^{\gamma_0})$ against uniform product, so the information bound is $\gamma_0\log v_*+O(1)$. The truncated input marginal is bounded by a constant times uniform, so all failed leaves have atoms $o(1/R)$ as before. Use the transposed version of (7). For the baseline term $f(p,s)$, sum over $c$ first. The truncated joint density of $a,s$ is bounded, so the cut estimate at each $a$ applies even after restricting to the failed leaves. The weighted thinning in power mask removal §2 with the new separation radius gives the same positive mismatch lower bound on every positive-mass restriction, in particular on all failed leaves together. Equations (6) and (10) again contradict the information budget, taking $\gamma$ and then $\alpha$ with $\alpha\gamma>\gamma_0$.

The proof of power mask removal §3 now gives unmasked agreement on the **original** strip at $R=O(v_*^{\gamma_0})$. The possible shrinking was needed only to prove the density lower tail. Apply fresh flip on the full discrepancy sets on the original strip. The version with parameters follows by the same fibre selection after truncation. Thus the representative and signed substitution conclusions of its §§4–5 hold in this smaller range than (1), including on general symmetric pair graphs satisfying their assumptions.

## 7. Checks and limits

[DATA] [Finite checks](code/check_codex_adaptive_probes.py) used 496 nonempty random joint tables, 1,664 splits, 2,160 terminal leaves and 1,168 tests of a low information ratio. The entropy and relative entropy inequalities were checked numerically, the bit moments and conditional Cauchy bound in rational arithmetic. The 10,201 tests of the lower partial integral and its positive-part bound use exact fractions. The comparison with $\log 7$ uses the strict positive-series bound $\exp(2)>7$. No finite test proves (7) for limiting row laws or establishes the existence of a half-regime example.

The method needs positive surplus on the failed leaves. The separate centre baselines involve a third sign at a moving vertex, so the cut elimination in §4 does not follow from the same argument for one prescribed centre value.
