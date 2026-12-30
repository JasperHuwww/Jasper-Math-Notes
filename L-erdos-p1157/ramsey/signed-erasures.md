# A second representation reports a partially determined centre sign

[JOINT CONSEQUENCE, provisional hand proof] The finite decomposition is [posterior probes §2](../posterior-probes.md), §12.277. The two centre tests are [centre split §2](../centre-split.md) and [fibre descent §2](../fibre-descent.md). The new channel takes the entire inner pair as input and only one label from another representation as output. This puts a polynomial upper bound on the multiplicity at small correlation, with no decay hypothesis on singular values. It works for either centre.

## 1. Statement

Use the half regime of [half cap §7](../half-cap.md). An order $n$ partial Latin square has $(1/2+o(1))n^2$ cells and $N=o(n^3)$ four-cell sets spanning at most seven vertices. Write $F,G,H$ for its projections on $XY,XZ,YZ$, lower case for signs and $P_b:A_b\to B_b$ with inverse $T_b$ for the matching at $b\in Y$. Put $R=1+N/n^2$ and $v_*=n/R$. Let $\tau$ run over the triangles
$$
     (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $\omega=(a,b,c)$, $m=m(\omega)$ for its full multiplicity, and for $p\in A_b$ put $z=P_b p$. Let
$$
 \begin{split}
 W_\omega(p)&=g(a,z)g(p,c),\qquad Q_\omega=(2/n)\sum_{p\in A_b}W_\omega(p),\\
 d_{bs}&=(2/n)\sum_{p\in A_b} f(p,s)h(s,z),\\
 X_\tau(p)&=\begin{cases}
 f(p,s)&g(p,t)=\sigma,\\
 h(s,z)&g(p,t)=-\sigma.
 \end{cases}
 \end{split}
$$
In this note $X_\tau$ denotes a sign, while $X$ by itself is the row part. Assume $K_\sigma=o(1)$ for one fixed $\sigma=\pm1$ in the normalization of centre split §1. For any fixed $0<\delta\le1$ and $C>0$,
$$
 \boxed{n^{-3}\#\{\tau:1+d_{bs}\ge\delta,\quad Q_\omega\le\delta^2/10000,
                    \quad m\ge C n/v_*^{.08\delta}\}=o(1).}       \tag{1}
$$
At the smaller tolerance $\delta^2/100000$ one may replace $.08\delta$ by $.11\delta$. If the tolerance is $o(1)$ one may take any exponent strictly below $\delta/(4\cdot1.83)$. The last conclusion follows also with a sufficiently small positive constant tolerance depending on the exponent and $\delta$.

In (1), $d_{bs}$ may be restricted using just the input labels of each triangle even though $m$ counts the full fibre. The estimate improves the qualitative sublinearity on the first line of fibre descent (1) at its tolerance. It gives no upper bound for a positive intermediate $Q_\omega$ beyond the specified range. In particular it does not prove positivity of either centre sign.

## 2. A report, with an erasure if two tests differ

Use full denominators for $p$ and assign zero mass to tests off $A_b$. By the disjoint baselines, [fibre descent (4)](../fibre-descent.md), uniformly off $o(n^3)$ exceptional triangles after slow trimming,
$$
 \begin{split}
  |A_b|/n&=1/2+o(1),\\
  n^{-1}\#\{p\in A_b:X_\tau(p)\ne W_\omega(p)\}&=Q_\omega/4+o(1),\\
  n^{-1}\#\{p\in A_b:f(p,s)=h(s,z)\}&=(1+d_{bs})/4+o(1).
 \end{split}                                                       \tag{2}
$$
For the middle identity the selected positive set has size $n/4+o(n)$ and is contained up to $o(n)$ errors in $\{W_\omega=1\}$. This uses the angle flip at $b$ for the second centre test, where the sign is reversed. The positive $W_\omega$ set has size $n/4+nQ_\omega/4+o(n)$.

Fix a tolerance $\kappa$ and exponent $\beta<1$. Suppose the set in (1), with $\kappa,\beta$ in place of its two constants, has positive lower density along a subsequence. Delete the exceptional triangles of (2). Remove labels $b$ with fewer than $\rho n^2$ remaining occurrences for small fixed $\rho>0$. At each retained label discard fibres with fewer than $\rho m/2$ surviving representations. This removes at most $\rho n^2/2$ occurrences at any such $b$ by the $(b,s,t)$ key. Positive total density remains, every retained label has at least $\rho n^2/2$ occurrences and each retained fibre has size at least $(\rho C/2)n/v_*^\beta$.

Take a uniform remaining triangle. Make $b$ public, take $A=(s,t)$ as input and independently sample a representation $\tau'$ uniformly on the same retained fibre given $\omega$. Use only its inner label $S'=s'$ as channel output. At fixed $b$, $(s,t)$ determines $\tau$ by $a=T_s t,r=T_b t,c=P_s r$. At fixed $\omega$ the label $s'$ determines $\tau'$ since $t'=P_{s'}a$. Thus
$$
 \sup_{s,t,b}\Pr(A=(s,t)\mid b)\le 2/(\rho n^2),\qquad
 I(A;S'\mid b)\le\beta\log v_*+O(1).                              \tag{3}
$$
Indeed output entropy is at most $\log n$ and its conditional entropy given the input is the mean log retained fibre size.

At $p\in A_b$ the report is $Y=(f(p,S')+h(S',z))/2$. A zero is an erasure. Otherwise $Y=X_{\tau'}(p)$ irrespective of the centre test on $\tau'$. By (2), for **every** retained pair $(\tau,\tau')$,
$$
 \Pr_p(Y\ne0)\ge\delta/4-o(1),\qquad
 \Pr_p(Y=-X_\tau(p))\le\kappa/2+o(1).                             \tag{4}
$$
Both estimates hold after any probability weighting of the retained pairs independent of $p$. We deliberately trim the second representation before defining the channel.

## 3. Uncertainty of the selected sign

Take $\beta<\alpha\gamma$, $0<\alpha<1$, and use [posterior probes (3)–(5)](../posterior-probes.md) separately at each $b$ with reward threshold $K=v_*^\alpha$, penalty $\gamma$, and a fixed small heavy-mass tolerance $\eta$. Use any fixed bonus $B_0>\gamma\log(2)/\eta$. In that lemma the constant message shows nonnegative optimum. A rewarded posterior has divergence at least $\log K$. Thus (3) and posterior probes (4) leave a probability bounded below of unrewarded messages. Condition once on these and their light input part. Denote by $u$ the public label and message, by $\pi$ the full posterior at this message and by $\pi^0$ its light law. The light mass $l$ satisfies $l\ge1-\eta$. Each $\pi^0$ has pair atoms at most $O(v_*^\alpha/n^2)$. The channel to $S'$ is unchanged given $u,A$. All probes $p$ below are fresh and uniform.

For $p\in A_b$ write $q=q(u,p)=\min_\pm\Pr_{\pi^0}(X_\tau(p)=\pm1)$. For any event of $(u,p)$ inside activation let $d$ denote its full probability and $a_0$ the integral of $q$ on it. We have
$$
             d\le a_0+\sqrt{12a_0}+o(1),\qquad
             a_0\ge d^2/13-o(1).                                  \tag{5}
$$
To prove this, condition further on $t$ before revealing $p$. Omit slices with $\Pr_{\pi^0}(t)< v_*^{-(1-\alpha)/2}/n$, losing $o(1)$ in total. The conditional atoms of $s$ on the retained slices are
$$
         O(v_*^{(1+\alpha)/2}/n)=o(1/R).
$$
The unconditional $s$ marginal remains $O(1/n)$ by the original key, positive mass conditioning and the fact that the slice loss is negligible. These checks are needed because the conditioning can concentrate a single coordinate much more than its original marginal.

Apply [probe gains (2)](probe-gains.md) with parameter $(u,t)$ and input $s$, first to the $f$ test on $g(p,t)=\sigma$, then to $h$ on the other part. For the latter use a uniform symbol and pull the full event through $p=T_b z$ on $B_b$. The two masks are now fixed functions of the parameter and the probe. Summing the two inequalities and using Cauchy gives the coefficient $\sqrt{12}$. The sum of the two error integrals is at most $a_0+o(1)$ by concavity of the binary minority probability before the extra conditioning. Finally $(d-a_0)^2\le12a_0+o(1)$ and $d\le1/2+o(1)$ give (5).

Here are two integrated consequences for fixed $0<\lambda<1/2$,
$$
 \begin{split}
  \Pr(p\in A_b,q<\lambda)&\le13\lambda+o(1),\\
  \mathbb E 1_{\{p\in A_b,q\ge\lambda\}}\log(1/[q(1-q)])&\le1.83+o(1).
 \end{split}                                                       \tag{6}
$$
The first follows using $a_0\le\lambda d$. For the second apply (5) on $q<s$. The integral of $(s-q)_+$ on activation is at most
$$
             \max_{0\le d\le1/2}(sd-d^2/13)+o(1)
                  =\int_0^{1/2}(s-2t/13)_+\,dt+o(1).
$$
The function $-\log(q(1-q))$ is positive, decreasing and convex up to $1/2$. Continue it by its tangent below $\lambda$ and integrate the positive-part bounds against its second derivative on $[\lambda,1/2]$, with the constant term at $1/2$ using (2). Its integral is bounded by the uncontinued comparison integral, at most
$$
             \tfrac12(1+\log13+\log(13/12))<1.83 .
$$
No estimate on the untruncated logarithm at a zero input probability is used.

## 4. Information charged to a wrong report

Work at a fixed unrewarded $u$ and active $p$ with $q\ge\lambda$. For $\tau_0=\pm1$ put
$$
   x=\Pr_0(X_\tau=-\tau_0),\quad
   y=\Pr_0(Y=\tau_0),\quad e=\Pr_0(Y=\tau_0\mid X_\tau=-\tau_0),
$$
where subscript zero indicates the light law followed by the same output channel. Change only the light posterior by conditioning on $X_\tau=-\tau_0$, keeping its weight $l$. The input divergence from the original full posterior is $l\log(1/x)$. In the original and modified output laws the probabilities of $Y=\tau_0$ are respectively $ly+(1-l)y_H$ and $le+(1-l)y_H$, where $y_H$ is the unchanged heavy probability. By [posterior probes (5)](../posterior-probes.md), data processing and the binary test of this event with score $-c_0$ for fixed $c_0>0$,
$$
 \gamma l\log(1/x)
 \ge (1-\exp(-c_0))[ly+(1-l)y_H]-c_0[le+(1-l)y_H].
$$
Indeed $\mathrm{kl}(a\Vert b)\ge -c_0 a-\log(1-b+b\exp(-c_0))\ge (1-\exp(-c_0))b-c_0a$, by tilting a Bernoulli law and using nonnegative divergence. Divide by $l$, then sum over the two signs. The two conditional mistakes sum to at most $\Pr_0(Y=-X_\tau)/\lambda$. The total heavy penalty is at most $c_0\eta/(1-\eta)$.

Integrate and use (4) and (6). The laws may vary with $\eta$, but the resulting constants do not. Send $n\to\infty$ at fixed $\eta$ and then $\eta\downarrow0$ to obtain
$$
   (1-\exp(-c_0))(\delta/4-13\lambda)
                 \le 1.83\gamma+c_0\kappa/(2\lambda).
$$
This holds for all $\gamma>\beta$ by first taking $\alpha$ sufficiently close to one. In particular any positive mass requires
$$
 \boxed{1.83\beta\ \ge\
          (1-\exp(-c_0))(\delta/4-13\lambda)-c_0\kappa/(2\lambda).} \tag{7}
$$
Take $(c_0,\lambda)=(3,\delta/300)$ and $\kappa=\delta^2/10000$ to contradict $\beta=.08\delta$, using $\exp(3)>20$. At $\kappa=\delta^2/100000$ use $(4,\delta/800)$ and $\exp(4)>50$ to contradict $\beta=.11\delta$. For vanishing tolerance take $\lambda\downarrow0$ and $c_0\to\infty$ after the order tends to infinity. This proves §1.

## 5. At the other end of the multiplicity range, two common tests

Assume the same half regime and $K_\sigma=o(1)$. Fix $0<k\le1$ and $C>0$. Use the moving product
$$
     D_\tau(p)=\tfrac12\sigma g(p,t)(f(p,s)-h(s,P_b p))
           \quad(p\in A_b).
$$
Extend $D_\tau$ and $X_\tau$ by zero. In this section $D_\tau$ is the product part of the selected sign, distinct from the indicator in [centre descent (1)](../centre-descent.md). For
$$
     \mathcal L=\{\tau:Q_\omega\ge k,\ m\le C v_*^{.16 k^2}\},
        \qquad h_0=k^2/(2\cdot10^6),
$$
there are sets $P_{ab},P'_{bc}\subseteq A_b$ such that outside $o(n^3)$ occurrences in $\mathcal L$,
$$
  \boxed{\quad \int_P X_\tau\ge h_0/5,\qquad
                \int_P D_\tau\ge h_0/6
      \qquad\text{for both }P=P_{ab},P'_{bc}.\quad}              \tag{8}
$$
Integrals always divide by $n$. In particular these sets may depend on the outside pair, but one set works for almost every retained column in that block in the full counting measure. The two sets need not coincide. The power is used on the occurrence window only. There is no separate bound on $R$.

### 5.1. A weighted obstruction on one arrangement

Write $i$ for the input outside coordinate ($a$ or $c$), $j$ for the other. The blocks are $b,i$. Take any weights $w_\tau\in[0,1]$ supported on $\mathcal L$ of total mass $\Omega(n^3)$. We claim they cannot satisfy in every nonempty block
$$
               \int\left|\frac{\sum_{\tau\text{ in block}}w_\tau X_\tau}
                                {\sum_{\tau\text{ in block}}w_\tau}\right|
                         \le h_0.                                 \tag{9}
$$
First keep $b$ with mass at least $\rho n^2$ for suitably small fixed $\rho>0$. Normalize the weighted list at the end of this restriction. Each input at $b$ has atom at most $1/(\rho n)$, since $b,i,s$ determine the occurrence. The joint density of $i,j$ given $b$ against the uniform product is bounded by $C v_*^{.16 k^2}/\rho$. Thus the information between input and output given $b$ is at most $.16 k^2\log v_*+O(1)$.

Use [posterior probes §2](../posterior-probes.md) with $K=v_*^{.999}$, $\gamma=.161 k^2$, $\eta=.001$ and any allowed fixed bonus. Since $.999\gamma>.16k^2$, the unrewarded light part has positive mass. Condition once as in §3. Given $b,i$, the original distribution of the occurrence inside the block is unchanged even on specifying its message $u$. This is precisely where (9) is used. Each conditional input law at $u$ has atoms $O(v_*^{.999}/n)=o(1/R)$, and the averaged input marginal has atoms $O(1/n)$.

On the fresh active probe $p\in A_b$, put
$$
 (L,Y)=
 \begin{cases}
 (g(a,P_b p),g(p,c)) & i=a,\\
 (g(p,c),g(a,P_b p)) & i=c.
 \end{cases}
$$
Thus $LY=W_\omega$. In the first case transport through $z=P_b p$ to apply the input uncertainty estimate on uniform symbols. In the second apply it on rows directly. Let $\nu$ be the light mean of $L$ at $u,p$, $q=(1-|\nu|)/2$, $\lambda=k/5000$, and $Z=1_{\{q\ge\lambda\}}(L-\nu)/(2q)$, zero on omitted or inactive probes.

For every event inside activation of mass $d$, the integral $a_0$ of $q$ there satisfies $d\le a_0+\sqrt{6a_0}+o(1)$ by [probe gains (2)](probe-gains.md). Hence $a_0\ge d^2/7-o(1)$ by $d\le1/2+o(1)$. As in §3 this gives $\Pr(p\in A_b,q<\lambda)\le7\lambda+o(1)$ and
$$
 \mathbb E 1_{\{p\in A_b,q\ge\lambda\}}\log(1/q)
          \le\int_0^{1/2}\log(7/(2t))\,dt+o(1)
          =\tfrac12(1+\log7)+o(1)<1.5+o(1).
$$
By [posterior probes (6)](../posterior-probes.md) applied to the terminal bit $Y$ and Cauchy with active mass $1/2+o(1)$,
$$
                       \mathbb E ZY\le\sqrt{1.5\gamma/(1-\eta)}+o(1).
                                                                    \tag{10}
$$

For the reverse inequality use
$$
                 ZY=ZL X_\tau+ ZL(W_\omega-X_\tau).
$$
The first term has mean at least $-h_0/\lambda$ by (9), since $ZL$ reads only $i,b,u,p$ and has magnitude at most $1/\lambda$. The second difference is nonnegative apart from $o(1)$ full mass by the selected centre tests. Its integral is at least $k/2-o(1)$ in occurrence mean by (2) and the zero mean of $X_\tau$ up to vanishing errors. This remains true under the conditioned law by bounded density against the original list. Since $ZL\ge1$ above the cutoff and $ZL=0$ below it,
$$
        \mathbb E ZY\ge k/2-14\lambda-h_0/\lambda-o(1)
                   =.4947k-o(1)>\sqrt{1.5\gamma/(1-\eta)}-o(1).
$$
This contradicts (10) and proves the claim on (9). The calculation can be run in each arrangement separately. No dual approximation of the individual columns is needed.

### 5.2. A single set per block

For each fixed $\theta>0$ allow the minimizing player to use any weights $0\le w_\tau\le1$ on $\mathcal L$ summing to $\theta n^3$. If the set is empty the desired exception bound already holds. The maximizing player chooses a real test $T_{bi}(p)\in[-1,1]$ per block, with payoff the weighted mean of $\int T_{bi}X_\tau$. The best response to the weights gives the weighted average of the norms in (9). Eventually this is at least $h_0/2$ uniformly, since otherwise blocks satisfying (9) retain at least half the mass and deleting all other blocks contradicts §5.1. By finite minimax some tests achieve at least this payoff against every such weighting. Fewer than $\theta n^3$ columns can then have individual score below $h_0/2$. Let $\theta$ tend to zero sufficiently slowly.

Independently include $p\in A_b$ with probability $(1+T_{bi}(p))/2$ in the block set. The expected column integral is at least $h_0/4-o(1)$ outside $o(n^3)$ columns by (2), and its variance is at most $1/(4n)$. A deterministic realization gives the $X_\tau$ assertion in (8) by the expected number of exceptions. Finally
$$
               X_\tau-D_\tau=\tfrac12(f(p,s)+h(s,P_b p))
                         \qquad(p\in A_b).
$$
For each block the map from occurrences to $s$ is injective. For any of the chosen sets the sum of absolute integrals on the right over all columns of the block is $o(n)$ uniformly, by the cuts of $f,h$ and the matching injection. This proves (8) on intersecting the two conclusions.

### 5.3. Spectral interpretation

For each of $X_\tau,D_\tau$, form the matrices with these columns in each block, indexed by $s$ and zero padded. For either arrangement and any sequence $\epsilon_n\downarrow0$, restore the part above singular threshold $\epsilon_n$ on the matrix divided by $n$ to original scaling. Its normalized column norm is at least $h_0/7$ off $o(n^3)$ occurrences in $\mathcal L$. Indeed the mean square pairing of the low part with the chosen set in any block is at most $\epsilon_n^2$ by the operator bound. On the high part use Cauchy. These conclusions hold simultaneously on both sides, over the smaller multiplicity range specified here. In particular for the occupied sign compare [centre descent (3)](../centre-descent.md), which treats a broader multiplicity range at quadratic configuration count and excludes joint smallness at two different thresholds.

The estimates (1) and (8) address opposite ends of the multiplicity range and different ranges of $Q$. They leave intermediate multiplicities, and they do not exclude the simultaneous existence of the two test sets.

## 6. A full-list cancellation and a consequence at positive centres

The arbitrary weights in §5 are useful for individual columns. A different estimate is possible if we sum initially over a whole family of triangles. Keep the notation
$$
 U_a(p,s)=F(a,s) f(p,s)g(p,P_s a),\qquad
 U'_z(t,b)=H(b,z) h(b,t)g(T_b z,t).
$$
Use $\nu$ for the cut norm with signed tests of magnitude at most one and full probability denominators. Suppose
$$
                \mathbb E_a\nu(U_a)+\mathbb E_z\nu(U'_z)=o(1).   \tag{11}
$$
Under $K_+=o(1)$ it suffices to assume that the two input bias second moments tend to zero,
$$
   \mathbb E_{a,p}(2\mathbb E_s U_a(p,s))^2+
   \mathbb E_{z,t}(2\mathbb E_b U'_z(t,b))^2=o(1).
                                                                    \tag{12}
$$
Indeed [angle Gram (2),(6)](angle-gram.md) and its transpose give vanishing mean fourth singular sums for the two families. Their sole reversal input is the transitive comparison (3) there, in which $G(i,t)=1$ as well as $F(i,y)=1$. Thus [centre split (3)](../centre-split.md) with the occupied sign suffices, as also observed in [diamond endpoints §1](diamond-endpoints.md). Taking fourth roots bounds the cut norms. Neither (11) nor (12) is assumed automatic.

### 6.1. Mark the first arm freely

Take an arbitrary mark $D\subset E$ and label set $S\subset Y$. Use all triangles with first arm $(a,s,t)\in D$ and $b\in S$, writing $\mathcal T$ for this family. Under (11), for either choice of the sign in $X_\tau$,
$$
 \boxed{n^{-3}\sum_{a,b}\int_p
      \left|\sum_{\tau\in\mathcal T:\,a,b} X_\tau(p)\right|=o(1).} \tag{13}
$$
No smallness of $K_\sigma$ is needed here. To see the normalization, each inner sum has at most $n$ terms. Test it against an arbitrary $|L(a,b,p)|\le1$.

The $f,h$ part vanishes by the last argument in §5.2. For the two remaining terms use $M_t a=s$ if $(a,s,t)$ is real, and $D(a,t)=1$ if this edge is marked. Up to $o(n^3)$ triangle indices, the restrictions for the list are exactly
$$
         D(a,t)=1,\quad b\in S,\quad F(a,b)=0,\quad H(b,t)=1.
$$
Indeed the angle at $t$ gives $F(T_b t,s)=1$, supplying the third cell. Each of the remaining two angles gives one of the other missing outer pairs, and its two cells determine all of the triangle. Thus the usual exceptional counts suffice.

In the $g(p,t)f(p,s)$ term the full weight is $D(a,t)H(b,t)$ times a bounded function of $a,b,p$, which incorporates $F(a,b)=0$, $b\in S$ and $p\in A_b$. At fixed $a,p$ replace $H(b,t)$ by $1/2$ by its cut. The remaining sum at fixed $a,b$ is a cut of $U_a$ after using the injection $t\mapsto s$ and the mark on $s$. This is $o(1)$ in mean.

In the $g(p,t)h(s,z)$ term split $2H(b,t)=1+h(b,t)$. In the constant term fix $a,p$. The maps $t\mapsto s$ and $b\mapsto z=P_b p$ are injections, and the other weights separate, so the cut of $h$ applies. In the signed term change variables from $p,b$ to $z,b$, giving $p=T_b z$. Now fix $a,z$. The matrix indexed by $t,b$ is exactly $U'_z(t,b)$ with a test $D(a,t)h(M_t a,z)$ on $t$ and the original bounded function at $a,b,T_b z$ on $b$. This is $o(1)$ by (11), finishing (13). A general extra mark on the middle arm could join $b,t$ and invalidate this last calculation.

### 6.2. Large multiplicity under the occupied-centre assumption

Assume $K_+=o(1)$ and (11). Write $m_{\mathcal T}$ for the multiplicity **inside the marked list**. The following two conclusions hold at $N=o(n^3)$.

* For any $|S|\ge\rho_0 n$ with $0<\rho_0\le1$, mark all cells of labels in $S$. For every fixed $C>0$ a positive fraction of triangles with $b,s\in S$ have
$$
                     m_{\mathcal T}> C v_*^{.0008\rho_0^3}.          \tag{14}
$$
* More generally let $D$ be arbitrary with labels in $S$ and $|D|\ge d_0 n^2$, $0<d_0\le1/2$. For the list of §6.1, the analogous bound is
$$
                     m_{\mathcal T}> C v_*^{.0064d_0^6}.            \tag{15}
$$
Only the first arm must be in $D$ in (15). In particular $M=n^{-3}\sum_\omega m(\omega)^2$ satisfies $M/v_*^{.001}\to\infty$ in the unmarked case. This follows from the information proof with Jensen below.

Here is the count. Pass to subsequences so $\rho=|S|/n$ and $d=|D|/n^2$ converge and use the same letters for their limits. The list has size $(d\rho/4+o(1))n^3$ from the parametrization in §6.1. For example, first replace $H(b,t)$ by $1/2$ against separated $b,t$ weights at fixed $a$, then apply the cut of $F$. For (14) we have $d=\rho/2$. The marked cycle estimate [centre split (2)](../centre-split.md) gives
$$
 \mathbb E_{\mathcal T}Q_\omega\ge
    \begin{cases}
       \rho/3-o(1)&\text{for (14)},\\
       2d^2/(3\rho)-o(1)&\text{for (15)}.
    \end{cases}                                                     \tag{16}
$$
Indeed at the common symbol $t$ use cycles with all three arms marked. Their ordered count is at least $(d^3/8-o(1))n^4$ by cut and Jensen on the marked degrees. In (14) the transposed count also gives this lower bound, since the mark only reads the label. For (15) use only the first orientation.

In either case let $r=\rho_0$ or $r=2d_0^2$, respectively. Then $0<r\le1$ and the right side is at least $r/3-o(1)$. Set $\beta=.0008r^3$, with the improved choice $\beta=.001$ allowed when $r=1$. Suppose the tail above $C v_*^{\beta}$ has negligible mass along a subsequence. Use the full list and delete that tail, then discard labels $b$ with mass below $\xi n^2$ for a sufficiently small fixed $\xi>0$. This last deletion can be made so small that the remaining mean of $Q$ is at least $.33r-o(1)$. Estimate (13) is preserved because the first deletion costs $o(1)$ and the second discards whole blocks. Now
$$
                   I(a;c\mid b)\le \beta\log v_*+O(1)
$$
by the same density bound as in §5.1. Alternatively, if $M=O(v_*^{\beta})$ one can omit the tail deletion altogether. The relative entropy against uniform product is bounded in average by $\mathbb E\log m+\log(1/\xi)\le\log M+O(1)$ by Jensen and the retained positive mass.

Use the same finite posterior argument with input $a$, output $c$, $K=v_*^{.999}$, $\gamma=.01r^2$, and heavy tolerance $\eta=.001r$. The rewarded mass is at most $\beta/(.999\gamma)+o(1)$. Thus the total discarded mass $w$, including heavy rows on unrewarded messages, is at most $.082r+o(1)$ in the general choice, or $.102+o(1)$ for the improved choice at $r=1$. Since $Q\le1+o(1)$ in positive excess on the original list, the mean in the remaining light law is at least
$$
     \frac{.33r-w}{1-w}-o(1)\ \ge\ .248r-o(1).
$$
For the improved choice use $(.33-.102)/(1-.102)>.248$. Estimate (13) pays the entire baseline at $o(1)$ cost for every fixed $\lambda$, by averaging the message probabilities at fixed $a,b,p$ before taking the absolute value. In particular this use of (13) allows the test to depend on the posterior.

The two bounds of §5.1 applied to this law, followed by $\lambda\downarrow0$, give
$$
              .124r\le\sqrt{1.5\gamma/(1-\eta)}<.123r,
$$
a contradiction. This proves (14)–(15) and the stated bound on $M$.

## 7. A signed first moment without a centring hypothesis

Here assume only the half regime, with neither (11) nor any smallness of a centre count. Sum over the **full** triangle family. Write $\langle\cdot\rangle$ for $n^{-4}\sum_{\tau,p\in A_b}$, $L=g(a,z)$ and $Y=g(p,c)$ so that $W=LY$. Write $m_a(p)=2\mathbb E_s U_a(p,s)$, $m'_z(t)=2\mathbb E_b U'_z(t,b)$ for the two input biases, and $e_X,e_Z$ for their mean squares. In this section $m$ with two input indices denotes a bias, distinct from the three-index multiplicity. Then
$$
          \boxed{\quad\langle L X_\tau\rangle
                      =\frac{\sigma}{32}(e_X+e_Z)+o(1).\quad}     \tag{17}
$$

To see this take the full mark and $S=Y$ (the label part) in the parametrization of §6.1. The two linear terms again vanish, now against $L$. For the term with $g(p,t)f(p,s)$ the cut of $H$ again permits the factor $1/2$. Consequently
$$
 \begin{split}
 \langle Lg(p,t)f(p,s)\rangle
    &=\tfrac14\mathbb E_{a,p}m_a(p)
         \mathbb E_b F(p,b)(1-F(a,b))g(a,P_b p)+o(1)\\
    &=-\tfrac1{16}\mathbb E_{a,p}m_a(p)m_p(a)+o(1)
      =e_X/16+o(1).
 \end{split}
$$
In the second line the single sum with $F(p,b)$ alone is small by the cut of $g$ on the symbol set at $p$ averaged over $a$. The last step is the skew of the input bias [angle Gram (1)](angle-gram.md), needing only the angular flips.

For the other term use $p=T_b z$. At fixed $t,z$, the factor $1-F(a,b)$ now separates from all remaining weights by the cut of $F$, so it can be replaced by $1/2$. The full mark is important for the following evaluation:
$$
 \begin{split}
 \langle Lg(p,t)h(s,z)\rangle
   &= \tfrac12\mathbb E_{z,t}
      \left(\mathbb E_a G(a,t)g(a,z)h(M_t a,z)\right)
      \left(\mathbb E_b H(b,z)H(b,t)g(T_b z,t)\right)+o(1)\\
   &=\tfrac1{16}\mathbb E_{z,t}m'_t(z)m'_z(t)+o(1)
      =-e_Z/16+o(1).
 \end{split}
$$
Indeed the two parentheses give $m'_t(z)/2$ exactly and $m'_z(t)/4$ up to vanishing absolute mean error by the cut of $g$. Their difference from the first calculation, multiplied by $\sigma/2$, proves (17).

For $r=\pm1$ put
$$
 P_r=\langle 1_{\{W=1,X_\tau=-1,L=r\}}\rangle,\qquad
 N_r=\langle 1_{\{W=-1,X_\tau=1,L=r\}}\rangle,\qquad
 Q_*=n^{-3}\sum_\tau Q_\omega .
$$
Here $N_r$ is a test mass, unrelated to the four-edge count. By the cut of $g$ on $A_b$ and the $(b,c)$ load, $\langle LW\rangle=\langle Y\rangle=o(1)$. The selected baseline has mean $o(1)$ by the two disjoint test sizes. Since $\langle W\rangle=Q_*/2$, the two moment equations give
$$
 \boxed{ P_r-N_r=Q_*/8-r\sigma(e_X+e_Z)/128+o(1). }             \tag{18}
$$
Also $N_++N_-=2K_\sigma+o(1)$ by centre split (3). Nonnegativity at $r=\sigma$ gives
$$
                  e_X+e_Z\le16Q_*+256K_\sigma+o(1)
$$
for either sign. For the missing sign [missing paths (1)](../missing-paths.md) already controls the larger absolute first moments. Equation (18) keeps the two classes of surplus separate. In particular vanishing centre count by itself does not allow one to centre the moving term against all input tests when the input biases have nonnegligible second moment.

## 8. Hiding the middle label in the output

Suppose $K_\sigma=o(1)$ for either fixed sign. For the uniform full triangle law write
$$
          \bar Q=\mathbb E_\tau Q_\omega,\qquad
          A=\mathbb E_{a,p}|m_a(p)|+\mathbb E_{z,t}|m'_z(t)|,\qquad
          \theta=\frac{\mathbb E_\tau\log m(\omega)}{\log v_*}.
$$
Along any subsequence on which these quantities have limits, using the same letters for the limits, we have
$$
          \boxed{\quad \bar Q\le3(2.4\theta)^{1/3}+4\sqrt{2A} .\quad} \tag{19}
$$
This argument needs no product-norm hypothesis or moment bound on $g$. In particular, if $\mathbb E_\tau\log m=o(\log v_*)$ and $K_-=o(1)$, the following properties are equivalent:
* the two input biases tend to zero in absolute mean,
* $Q_\omega\to0$ in triangle probability,
* the two input product families in (11) have vanishing mean cut norms.

Indeed (19) and the negligible negative part in (2) give the first implication by subsequence extraction. Then use [missing paths (1)](../missing-paths.md), and finally test each product matrix by all ones on the label side and the sign of its row mean on the other. The small logarithmic moment follows, for example, if $\log(1+M)=o(\log v_*)$. For the occupied centre, (16) with $S=Y$ forces $\bar Q\ge1/3$, giving a quantitative alternative in (19).

### 8.1. A conditional mean with only two free coordinates

For every test $|T(a,z)|\le1$ the computation of (17) gives
$$
                    |\langle T X_\tau\rangle|\le A/32+o(1).        \tag{20}
$$
Indeed in the first product term the inner $b$ average in §7 with $T(a,P_b p)$ in place of $g(a,P_b p)$ is bounded by $1/4+o_{L^1(a,p)}(1)$, using $\mathbb E_b F(p,b)(1-F(a,b))$ and the cut of $F$. Thus this term costs at most $\mathbb E|m_a(p)|/16+o(1)$. In the second term the first parenthesis with $T(a,z)$ instead of $g(a,z)$ has magnitude at most $1/2+o_{L^1(t)}(1)$ by the degree of $t$. The second parenthesis is unchanged. The two linear terms still vanish by cut, and the two product terms have coefficients of absolute value $1/2$. This proves (20) uniformly. The restriction that $T$ cannot read $b$ is essential for the second replacement.

### 8.2. The information estimate

Use $a$ as input and $(b,c)$ as terminal data without a public index. Pass to the uniform triangle list after discarding rows $a$ with fewer than $\xi n^2$ occurrences, for fixed small $\xi>0$. This deletes $O(\xi)$ of the mass since the full size is $(1/8+o(1))n^3$. Write $d_\xi$ for the surviving probability. The information budget is
$$
    I(a;(b,c))\le\mathbb E_{\rm retained}\log m+O_\xi(1)
                  \le\theta_n\log v_*/d_\xi+O_\xi(1)
$$
by relative entropy against uniform product. Take $K=v_*^\alpha$ with $0<\alpha<1$, fixed $\gamma>0$ and small fixed heavy tolerance $\eta$ as before. Let $w$ be the total probability removed from the original law, counting the row trim, rewarded messages and heavy inputs on unrewarded messages. Then
$$
                     w\le O(\xi)+\theta_n/(\alpha\gamma)+\eta+o(1).
$$
If the remaining mass tends to zero, $\bar Q\le1$ already supplies the bound below before optimization. Otherwise pass to a subsequence where that mass has positive lower limit and condition on the light part as in §3. Since input prior atoms are $O(1/n)$ and the light conditional atoms are $o(1/R)$, the uncertainty estimate applies to a fresh uniform $z$, with bit $L=g(a,z)$, light-law mean $\nu$ at $u,z$ and minority probability $q$. As in §3, now over the full probe space, $d\le a_0+\sqrt{6a_0}+o(1)$ implies $a_0\ge d^2/8-o(1)$. Thus
$$
   \Pr(q<\lambda)\le8\lambda+o(1),\qquad
   \mathbb E1_{\{q\ge\lambda\}}\log(1/q)\le1+\log4+o(1)<2.4+o(1).
$$

Set $Z=1_{\{q\ge\lambda\}}(L-\nu)/(2q)$ with zero on omitted probes. The output bit $Y=g(T_b z,c)$ is now set to zero when $H(b,z)=0$. Write $\chi=H(b,z)$. Given any retained row $a$, the law of $b$ has atom cap $1/(\xi n)$ by the $(a,b,s)$ key. Therefore
$$
         \sup_{a\ {\rm retained}}\mathbb E_z
           |\mathbb E(\chi\mid a,z)-1/2|=o_\xi(1)
$$
by the cut of $H$. This is an averaged assertion over $z$. It remains valid in mean absolute error over $u,z$ for the original posterior and for the posterior tilted on the light minority as in [posterior probes (6)](../posterior-probes.md) at $q\ge\lambda$. For the latter, compare the input weights with the original posterior at cost at most $1/\lambda$, then integrate $z$. The channel at fixed $a$ is unchanged. The same assertion holds for the light law by bounded domination.

For clarity, let $d_0,d_1$ be activation probabilities under the original and the tilted full posterior, and $y_0,y_1$ the respective active conditional means of $Y$, set to zero at null conditioning events. Use the chain rule on activation and then the active sign. By posterior probes (5), with light mass $l\ge1-\eta$ at the message, on the retained probes
$$
    d_1(y_1-y_0)^2/2\le\gamma l\log(1/q),\qquad
    l|\mathbb E_0 ZY|=|d_1y_1-d_0y_0|
            \le\sqrt{2d_1\gamma l\log(1/q)}+|d_1-d_0|.
$$
Here the expectation with subscript zero denotes the light law conditional on this message and probe. Since $\mathbb E 1_{\{q\ge\lambda\}}d_1\le1/2+o(1)$ and the integrated difference is negligible, Cauchy yields
$$
                      \mathbb E ZY\le\sqrt{2.4\gamma/(1-\eta)}+o(1).
$$

On the other hand, on activation $ZY=ZL[X_\tau+(W-X_\tau)]$ as in §5.1. Multiply by $1-w$ to restore full probabilities. The baseline uses (20) with the average over the message given $a$ of the survival indicator times $ZL$. This test reads only $a,z$ and costs at most $1/\lambda$. Changing from brackets to triangle probability costs $8+o(1)$, so the loss is at most $A_n/(4\lambda)+o(1)$. The mean integral of $W-X_\tau$ on the original list is $\bar Q_n/2+o(1)$ and each removed triangle contributes at most $1/2+o(1)$ in mean by (2). The $q$ cutoff loses at most $2\Pr(\chi=1,q<\lambda)\le8\lambda+o(1)$ in the remaining law by the activation estimate. Consequently
$$
       \bar Q_n/2-w/2-8\lambda-A_n/(4\lambda)
                          \le\sqrt{2.4\gamma/(1-\eta)}+o(1).
$$
First take limits in the order, then let $\xi,\eta$ decrease to zero and $\alpha$ increase to one. This gives
$$
       \bar Q\le\theta/\gamma+2\sqrt{2.4\gamma}
                           +16\lambda+A/(2\lambda).
$$
Optimize with $\gamma=(\theta/\sqrt{2.4})^{2/3}$ and $\lambda=\sqrt{A/32}$, using limits at zero. This proves (19).

## 9. Finite checks

[DATA] [check_signed_erasures.py](check_signed_erasures.py) uses seeds 1157401 through 1157405. The checks of (7) have rational margins $37/7500$ and $471/40000$ after the stated elementary exponential bounds. There were 10,201 partial-integral comparisons, 1,442 two-sided tilts (1,266 with a heavy part), 256 sign assignments and 2,428 paired sign tests over 900 Latin triangles, including 628 with distinct representations. The block checks use 200 signed support functions and rational arithmetic for the rates. The marked changes of variables use 90 boards with 33,525 active tests, 67,050 sign expansions, 13,303 first-angle exclusions and 16,584 other exclusions. The first-moment check on 72 boards has 38,231 records and 1,152 sign splits, keeping the finite cut and skew residuals.

The hidden-label test samples a channel to a label and terminal bit before choosing the probe. It checks the tilted mean identity, both divergence comparisons and the averaged activation error bound on 1,431 probes above cutoff. These include 1,048 cases with heavy mass, 165 null tilted activations, 72 ties and 1,238 changes in activation probability. Probabilities and algebraic identities are rational. Logarithms and the inequalities involving them are checked numerically. These tests do not certify the asymptotic arguments, including the posterior optimizer or the cut estimates.
