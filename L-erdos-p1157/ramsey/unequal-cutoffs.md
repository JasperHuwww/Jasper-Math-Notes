# Unequal ranks and the upper tail of surviving multiplicity

[JOINT PROOF, provisional hand proof] The second comparison of [opposite charts §§3,5–7](opposite-charts.md) uses the same adjacent rank in the two tests. Allowing a different rank for the test of $g(p,t)$ strengthens the upper tail restriction. The key input is [two-way switch (10)–(11)](two-way-switch.md). We use the half regime, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either one sign. All fractions use the original number $M_0$ of triangles with three missing outer pairs. A deletion precedes the choice of sublist. The multiplicity $m$ counts all survivors at the tip, even outside that sublist.

## 1. Statement

Use $w_r=(B_f(r)+B_h(r))/2$, the three normalized sign spectra and $Q_\omega$ as in [typed probes](typed-probes.md). For $1\le r,L\le n$, suppose that
$$
      w_r\ge\eta>0,\qquad
           B_g(L)\le \min(1-\eta,w_r+o(1)).
$$
Uniformly over occurrence deletions, for every $c>0$, $h_n\to\infty$ and $\epsilon_n\downarrow0$,
$$
 \boxed{\quad \Pr_{\rm orig}\left(\text{survives},\
     \max\{h_n rn/L,\ c(n/L)^2\}\le m\le L/(h_n r),\
                       Q_\omega\le\epsilon_n\right)=o(1).\quad}     \tag{1}
$$
This drops the upper restriction $m\le L^2/(cn)$ from [opposite charts (5)](opposite-charts.md). Only the lower side retains the square. In particular at interior saturation in [saturation blocks (1)](saturation-blocks.md), with $D=A_n r$ and $L=J_*$ or any larger ceiling with $B_g(L)\le w_r+o(1)$,
$$
             \boxed{\qquad m=o_{\Pr}\big((n/L)^2\big),\qquad
                             D^2 m^3=o_{\Pr}(n^2).\qquad}          \tag{2}
$$
Here (2) uses the original witness, with its own surviving multiplicities. Indeed $D\max(m,n/m)\le L$ on the trimmed witness, so apply (1) with $h_n=A_n$ after removing a negligible fraction to have a uniform vanishing score upper bound. The second assertion follows from $Dm\le L$. Thus $m=o_{\Pr}((n/D)^{2/3})$ even in the exceptional single-zero case.

## 2. A larger interval of flat adjacent ranks

Suppose a contrary positive list $\mathcal S$ in (1) exists, passing to limits of its relative size and $w_r$. Put $T=\min_{\mathcal S}m$, $M=\max_{\mathcal S}m$ and
$$
                          H=LT/n .
$$
We have $rM\le L/h_n$ and $H\ge h_n r$. Taking the coefficient $D=h_n r$ gives $B_g(D\max(m,n/m))\le B_g(L)$ throughout. Thus [two-way switch (1)](two-way-switch.md) forces $w_r\le1-\eta+o(1)$, and the hypotheses of saturation blocks hold at this $D$. Obtain the translated table $\chi$ as in [typed probes §5](typed-probes.md). The outer zero rectangles are flat through $L$ by the enlarged ceiling argument of [opposite charts (4)](opposite-charts.md). No endpoint of the list has to survive the trimming.

We claim that for **every** $k\ge r$ with $k=o(H)$,
$$
                        w_k=w_r+o(1).                              \tag{3}
$$
Indeed, the common separated rank $k_0$ for the adjacent signs of [saturation blocks §2](saturation-blocks.md) may be taken between $r$ and $\lceil h_n^{1/3}r\rceil$ with $w_{k_0}=w_r+o(1)$. Choose another common separated rank $k_1\ge\max(k_0,k)$ with $k_1=o(H)$ by dyadic subdivision, possible since $H\le L\le n$. For a slowly diverging $a_n$,
$$
               a_n\max(k_0 M,k_1 n/T)\le L .
$$
If the increment in (3) were bounded below by a positive constant on a subsequence, apply the first strict comparison of [two-way switch (10)–(11)](two-way-switch.md) on $\mathcal S$ at $k_0,k_1$ with multiplier $a_n$. The outer energy on its left is at most $w_{k_0}+o(1)$ everywhere, a contradiction. This proves (3). By the restriction and tail argument in opposite charts §3, both adjacent signs have $B(k)=o(1)$ on their zero rectangles for every such $k$. The working interval now ends at $o(LT/n)$, which can extend beyond $o(D)$.

## 3. Contradiction on the two auxiliary types

Use the ordered block choices of [opposite charts §3](opposite-charts.md). For each order take the original triangle type with both labels of type $B$, outer row of type $U_d$ and test strip $P=U_{1-d}$. On this type and strip both outer tags vanish and the adjacent tags differ. Since $L\ge h_n r\sqrt n$, the common-zero exclusion before [typed probes (8)](typed-probes.md) applies. Thus $m_{\rm full}>b_n L$ outside negligible mass on these original types, for a sufficiently slow $b_n\to\infty$. The two orders have positive total strip discrepancy by [opposite charts (1)](opposite-charts.md).

More generally on these two orders the original mass of discrepancy at
$$
                       m_{\rm full}>s_n n/H                       \tag{4}
$$
is negligible for any $s_n\to\infty$. Indeed the number of tips in $\mathcal S$ is at most $n^3/T$, counting all survivors over those tips. By [central residuals (1)](central-residuals.md), both full adjacent signs have rank-$j$ approximations with negligible normalized error at $j=\lceil\sqrt{s_n} n/T\rceil$. For the tests on (4), the matrix $W$ at fixed $a,b$ has rank at most $H/s_n$, since there are at most that many distinct $c$ with multiplicity as in (4). Both products with the approximations have rank at most
$$
                    jH/s_n\le 2L/\sqrt{s_n}.
$$
Thus the high pairing of typed probes §3 against the flat outer $g(p,t)$ gives $W=1$ on $I=1$ or $J=1$ up to negligible errors. At $k=\max(r,\lceil H/s_n\rceil)=o(H)$ the flat adjacent side pairs negligibly with $W$ by (3). Subtract its unweighted mean, also negligible. Since this sign is negative wherever $W=-1$ off negligible mass, the entire discrepancy on (4) vanishes.

But $T\ge c(n/L)^2$ gives $L\ge c n/H$. Taking $s_n=c b_n$ in (4) contradicts positive total discrepancy. This proves (1).

In the original saturation setting we can also use (3)–(4) before any contradiction. For any dense sublist of the trimmed witness with surviving minimum $T$, the auxiliary positive family of [opposite charts (7)](opposite-charts.md) can be taken with upper multiplicity $C n^2/(LT)$, giving $\Omega(LT n)$ distinct tips. Here one may choose the translated types anew on the sublist. The previous $C n/D$ bound follows since $LT/n\ge D$. The constant in the new bound can depend on the positive fraction retained.


## 4. A single block removes the other asymmetry

At saturation as in (2), suppose that the translated mask of typed probes has a **nonzero** zero $B$. In this case
$$
     \boxed{\quad L^2/n=o_{\Pr}(m),\qquad D^2n=o_{\Pr}(m^3).\quad} \tag{5}
$$
This lower-tail statement can only be needed for $m<\sqrt n$ in view of (2) and $Dm\le L$. For a table whose sole zero is at $0$ the proof below does not apply.

Take $U$ with $\chi(U+B)\ne\chi(U)$. Restrict the full host to the single block $X_U,Y_B,Z_{U+B}$ with padding as in [saturation blocks §5](saturation-blocks.md). Its outer matrix is flat through $L$. One adjacent side has full approximation at rank $r$ and the other is on a zero rectangle. By [head upgrade §1](head-upgrade.md), with $r\sqrt n=O(L)$, the **unsigned** reversal count of this block vanishes and its own multiplicities divided by $L$ tend to infinity in occurrence probability. Here and below a fixed ratio between the child and parent orders is harmless. Thus on the original occurrences internal to this block, $m_{\rm full}>L$ outside negligible mass, and both active tests on the block hold. In full units the latter says $W=1$ wherever $I=1$ or $J=1$, apart from $o(n^4)$ errors. These statements follow also from (7) of typed probes and the opposite switch in (6) of [opposite centres](../opposite-centres.md), since the one available high pairing and the $11$ test make one mixed discrepancy vanish and the switch exchanges the mixed discrepancies in the same block.

If (5)'s first assertion fails, take a dense witness sublist with surviving $m\le M'\le C L^2/n$. Keeping the same table and separated rank $k_0$ as in §2, we now have $w_k=w_r+o(1)$ for every $k\ge r$ with $k=o(L/M')$. Indeed apply the **second** strict comparison of two-way switch (10)–(11) on this sublist. To check the ranks, $L/M'\ge D$ if $M'$ is its actual maximum, $\max k_0 n/m=o(L)$ there and the rank $k_1$ can now be chosen with $k_1M'=o(L)$. Thus the zero adjacent rectangle is flat through any $k=o(n/L)$, since $L/M'\ge n/(CL)$, and also through $r$.

On the child use a slowly diverging $b_n$ with $m_{\rm child}>b_n L$ off negligible mass. At fixed $a,b$ the tested matrix $W$ has rank at most $n/(b_n L)$. Pair it against the flat adjacent side to get vanishing integral, and subtract its unweighted mean. Both active tests imply that only a negligible discrepancy can remain as in opposite charts §3. This contradicts [three-input paths (1)](three-input-paths.md) on the child. Thus $L^2/(nm)\to0$ in witness probability. Since $L\ge Dn/m$, the second conclusion follows.

Combining (2) and (5), the nonexceptional tables require
$$
         (D^2 n)^{1/3}\ll m\ll (n/D)^{2/3}
$$
with divergence of both ratios in the appropriate direction in witness probability. These constraints do not themselves contradict $D=o(n^{1/4})$.


## 5. Consequences for one-sided filters

Here are two useful restatements not requiring a specified small-score witness in advance.

* In (1), additionally assume $\liminf L/n^{3/4}>0$ and the distance of $w_r$ from $\{1-2^{-d}:d=1,2,\ldots\}$ is bounded below. Then for any $h_n\to\infty$ the whole interval
$$
                      h_n rn/L\le m\le L/(h_n r)                   \tag{6}
$$
has negligible original mass at vanishing score. Indeed any contrary list gives saturation by the same fixed coefficient as in §2. The exceptional table would have exactly the forbidden value of $w$. Thus (2) and (5) both apply, impossibly since $L^2/n$ is at least a positive multiple of $(n/L)^2$. More generally a contrary list in (6) at such a ceiling forces the single-zero case and $m=o_{\Pr}((n/L)^2)$.
* For a completely multiplicity-dependent version, fix $a_n,\epsilon_n\downarrow0$ and $0<c\le1$. Use $m\ge\sqrt n$ and
$$
     r(m)=\max\{1,\lfloor a_n n/m^{3/2}\rfloor\},\qquad
                   y(m)=B_g(c n/\sqrt m).
$$
Then in original units
$$
 \Pr_{\rm orig}\big(\text{survives},\ m\ge\sqrt n,\
       w_{r(m)}\ge\eta,\ y(m)\le1-\eta,\
       y(m)\le w_{r(m)}+\epsilon_n,\ Q_\omega\le\epsilon_n\big)
           =o(1)                                                   \tag{7}
$$
Here (7) holds over **all** the indicated multiplicities, with no restriction on the number of scales. Indeed take $L=\lceil c n/\sqrt m\rceil$. Whenever $w_{r(m)}\ge\eta$ we have $r(m)\to\infty$ uniformly by the cuts. Thus $r(m)\max(m,n/m)\le a_n L/c$ and $L^2m\ge c^2n^2$. Apply the adaptive assertion below. The ranks in (7) are both decreasing in $m$, so a single minimum need not give the needed comparison across different scales.

## 6. Choosing ranks separately on every survivor

Fix $h_n\to\infty$, $\epsilon_n\downarrow0$, $0<\eta<1/2$. Allow any survivor to choose an arbitrary pair $r,L$ of integer ranks in $[1,n]$ satisfying
$$
 \begin{split}
 v=\max(m,n/m),\qquad &L\ge h_n r v,\qquad Q_\omega\le\epsilon_n,\\
                 &w_r\ge\eta,\qquad
                  B_g(L)\le\min(1-\eta,w_r+\epsilon_n).
 \end{split}                                                       \tag{8}
$$
Call these choices admissible. Put $\mathcal E=\{1-2^{-d}:d\ge1\}$. Then for every $c,\gamma>0$ the original fraction with **some** admissible choice satisfying either one of
$$
 \boxed{\quad L^2m\ge cn^2,\qquad\text{or}\qquad
           L^2\ge cnm\ \text{ and }\ \operatorname{dist}(w_r,\mathcal E)\ge\gamma\quad}
                                                                    \tag{9}
$$
tends to zero, uniformly in the deletion. Without either extra filter, the upper limit of the original fraction admitting any choice in (8) is at most $\rho_\sigma/8$, in particular $1/16$ for occupied-centre vanishing and $1/8$ for either sign. Here $\rho_\sigma$ is the supremum of possible dense small-score fractions in [saturation blocks §1](saturation-blocks.md).

**Proof.** Select one certificate per occurrence on any contrary positive list $\mathcal L$, preserving the chosen extra condition if present. Put the list in nondecreasing order of $v$, breaking ties arbitrarily. At any entry with a positive-density prefix, use the ranks of **this entry** on the entire prefix. The inequality $L\ge h_n r v$ still applies to every prefix member, and the spectral conditions are global. The two-way switch therefore gives
$$
                 w_r\le B_g(L)+o(1)\le1-\eta+o(1).
$$
After passage to a subsequence giving limits of $w_r$ and the prefix fraction, this is saturation with $D=h_n r$. If the prefix fraction has limit $\rho>0$, then [saturation blocks (9)](saturation-blocks.md) gives
$$
             qw\in\{1,\ldots,q-1\},\qquad q^3\rho\le\rho_\sigma
             \qquad(q=2^d,\ d\ge1),                              \tag{10}
$$
where $w=\lim w_r$. Applying this at the last entry gives the asserted total mass bound.

More importantly, if $|\mathcal L|\ge 2\delta M_0$, every entry of its upper half has $w_r$ within a **uniformly vanishing distance** of the finite set of fractions in (10) with $q^3\le1/\delta$. Otherwise a sequence of violating entries would have prefixes with a positive limiting fraction at least $\delta$, contradicting (10). Thus some sublist of positive original fraction has all $w_r$ converging uniformly to one value. On this sublist take the **smallest** adjacent rank and the **largest** outer rank, possibly supplied by different entries. The energy at the latter is at most the energy at the former plus $o(1)$, and (8) holds throughout up to that vanishing error. Both extra inequalities on $L$ in (9) are preserved by increasing $L$, and the distance condition on the smaller rank persists when imposed on all chosen entries.

Consequently this sublist is saturated for a common pair of ranks. Under the first condition in (9), (2) is impossible. Under the second condition the limiting table cannot have only the zero at $0$, so (5) is impossible. Applying the argument separately to each condition proves (9). In particular no union bound over moving spectral bins is required.


[DATA] [Checks](check_typed_centres.py) include 4,468 rank inequalities and 7,701 instances of merging choices on a common head level. The finite tests use exact level sets. Uniform convergence to finitely many levels in §6 and the two spectral implications are hand arguments.
