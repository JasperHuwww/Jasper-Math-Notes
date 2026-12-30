# Active agreement between two prescribed blocks

[JOINT PROOF, provisional hand proof] We use the existing sign chain of [three-input paths §§2–3](three-input-paths.md), with its two rectangles based in one block and the tests based in another. The cross comparison obtained here is needed for the exceptional table in [saturation blocks §7](saturation-blocks.md). All densities refer to the half regime with $N=o(n^3)$. Sections 1–2 require no assumption on either centre count.

## 1. Comparing the two orders

Suppose we have the additive type maps of [typed probes §1](typed-probes.md), with no spectral assumptions. Let $S\subset Y_B$ have density bounded below in the full label set. Fix any two row types $U_0,U_1$, possibly equal. Call
$$
          X_{U_d},\quad S,\quad Z_{U_d+B}
$$
block $d$, for $d=0,1$. Use the actual host shadows, even if a shadow pair admits no cell on $S$. Use the triangle with three outer holes
$$
                (a,s,t_0),(i_0,b,t_0),(i_0,s,c_0)
$$
and probe $(p,b,z_0)$. Write $\Delta_{de}$ for the number in $n^4$ units with all triangle edges in block $d$, the probe edge in block $e$, and $g(p,c_0)\ne g(a,z_0)$. Then
$$
                       \boxed{\liminf(\Delta_{01}+\Delta_{10})>0.} \tag{1}
$$
For equal types this also follows from the one-block theorem by restriction. The mixed statement uses both orders.

Suppose both costs vanish. We can then use the two rules of [three-input paths (2)](three-input-paths.md) on opposite blocks, allowing $o(n^4)$ errors. For the negative swap at $p,t$ with $p$ in block $e$ and $t$ in block $d$, take the two labels $b,s\in S$ active at both. Orient the angle at $t$ so that $i_0=T_b t$ has $F(i_0,s)=1$. This gives the triangle in block $d$, tested at $p$ in block $e$. The active equality and ordinary flip at $s$ give
$$
                   g(T_b t,P_s p)=-g(T_s t,P_b p).
$$
A failed angle costs at most $n$ lifts and every edge with incorrect type at most $O(n^2)$ lifts. We may always require correct types on the fixed finite list of actual cells by first removing the $o(n^2)$ incorrect ones from the partial table used to count paths. Angle and cut tests are still made in the host, with any discrepancy in projections on the specified blocks charged by the same exceptional cell bound.

## 2. Supply of the paths and the two orders in the chain

Use the notation of [coloured paths §§2–5](coloured-paths.md) with one colour. Use only labels in $S$. Require $x\in X_{U_0}$ and $r\in X_{U_1}$. The following starting count replaces the duplication of an arbitrary arc family in that note, which could otherwise put both rows in the first block.

Take $x,j,o$ in the first block with both labels active at $x$, $u=P_j x$ and $H(o,u)=1$. There are $\Omega(n^3)$ choices by the cut on $F$, Cauchy and the angle orientation at $x$. Put $y=T_o u$. At these same $j,o$ choose $r\in X_{U_1}\cap A_o$ with $H(j,P_o r)=1$. For almost all $j,o$ there are $(1/(4q)+o(1))n$ choices, by the cut on the image of $X_{U_1}\cap A_o$ at fixed $o$, and matching sizes there by the cut of $F$. Exceptions cost $o(n^4)$ as each pair has at most $n$ choices of $x$. Thus there are $\Omega(n^4)$ slots indexed by $x,y,r,o$, recovering $j=M_{P_o y}x$.

Double $o$ at fixed $x,y,r$, calling the new choice $i$. It supplies $z=P_i y,\ d=M_z x\in S,\ t=P_i r$ and $H(d,t)=1$. We can impose $H(o,t)=1$ by cut on the two slots, since $i\mapsto t$ is injective. Cauchy gives $\Omega(n^5)$ paths with the required base restrictions. They have $t\in Z_{U_1+B}$. At fixed $x,o,t$ retain $j$ with a linear number of choices of $i$. These sets have positive total density. Pair two choices $j,k$ from the same set oriented by $H(k,P_j x)=1$ at $x$. The opposite incidence is missing by the flip. The angular exceptions at $x,j,k$ have at most $n^2$ lifts to $x,o,t,j,k$.

The rest of [coloured paths §§4–5](coloured-paths.md) applies with the initial restrictions. In detail the first moving insertion of $F(y',j)$ freezes $x,t$ and includes the restricted counts already in the masks. The two completions have $r=T_i t,\ r'=T_l t$ in the prescribed block. The following cut insertions only restrict the two paths separately before each cut. The six ordinary moving insertions preserve the restrictions, since they are unary conditions on the already computed variables, with $x,t$ frozen throughout. In [three-input paths (6)](three-input-paths.md) the frozen symbols include $t$, the two rows $r,R$ are on the position, and $x=T_j u$ depends only on the test. Thus the last three-input insertion retains $\Omega(n^7)$ records with all requirements. One may equivalently use the original table throughout with the unary conditions on $x,t$ and charge incorrect types. Each cell has full load at most $n^5$ by the projections of [coloured paths §7](coloured-paths.md) and [three-input paths §3](three-input-paths.md).

For clarity the ten positive steps in [three-input paths (7)](three-input-paths.md) use the following pairs of block indices, in its order. Capital letters denote the primed vertices there.
$$
\begin{array}{c|ccccc}
 \text{middle cell, tested row}&you,r&xju,J&Yjw,J&Yjw,I&xju,I\\ \hline
 (d,e)&01&01&01&01&01\\[2pt]
 \text{middle cell, tested row}&rit,c&aiV,c&aiV,y&xkU,K&Rlt,Y\\ \hline
 (d,e)&10&10&10&01&10
\end{array}
$$
For the five negative steps the row and symbol pairs are $(x,t),(y,t),(r,w),(a,u),(R,U)$, with respective blocks $01,01,10,10,10$. All remaining errors have the very same upper loads as in that proof since these are further restrictions. Hence the chain changes sign five times around a closed list of actual sign entries, an impossibility. This proves (1).


## 3. Excluding a range of interior saturation for every binary table

Use (1) of [saturation blocks](saturation-blocks.md), with prescribed rank $r$, diverging multiplier $A_n$ and working ceiling $L=J_*$ on the trimmed witness list there. Put $D_n=A_n r$. Then
$$
     \boxed{\quad D_n L=o(n),\qquad D_n=o(n^{1/4}),\qquad
                  D_n^2\max(m,n/m)=o_{\Pr}(n)
                       \text{ on the witness list}.\quad}        \tag{2}
$$
This strengthens (13) of that note, removes its exceptional single-zero case and retains both powers of the multiplier. It does not exclude saturation at smaller ranks. To avoid a choice of ceiling on rare outliers, the probability statement applies before trimming. In particular both $D_n^2/m$ and $D_n^2 m/n$ tend to zero in list probability, with the original surviving multiplicities.

Suppose along a subsequence $D_n L\ge c n$ for fixed $c>0$. Use the translated table $\chi$ of [typed probes §5](typed-probes.md). For **any** sequence of integers $k\ge r$ with $k=o(D_n)$ the restricted adjacent signs $f,h$ on their respective zero rectangles have $B(k)=o(1)$. Indeed apply [two-way switch (1)](two-way-switch.md) on the same small-score list at rank $k$ with multiplier $D_n/k\to\infty$. Its outer cutoff is unchanged, so $w_k-w_r=o(1)$ and the two individual head increments vanish. To justify the restricted assertion, at the separated adjacent rank $k_0$ of saturation blocks §2 the global head vanishes on the zero rectangle and $k_0\lambda_{k_0+1}^2=o(1)$. The restricted head through $k$ thus has vanishing norm there, by the energy increment also when $k<k_0$. For $k>k_0$ the tail satisfies
$$
           k\lambda_{k+1}^2
             \le k_0\lambda_{k_0+1}^2+B(k)-B(k_0)=o(1).
$$
For $k\le k_0$ simply use the restricted estimate at $k_0$. Restriction to one rectangle cannot increase the operator norm of a tail.

Choose the following blocks in (1), with $S=Y_B$ in the notation of that formula.

* If $\chi(B)=0$ for some nonzero $B$, take $U_0=U_1=U$ with $\chi(U+B)\ne\chi(U)$. Such a $U$ exists by the trivial stabilizer.
* Otherwise $\chi(0)=0$ is the only zero. Take any $B\ne0$ and $U_0=0,U_1=B$.

For either order let $A=U_d$ and $P=U_{1-d}$. On block-$d$ triangles with $[s]=[b]=B$, tested in the other block, the two outer tags in [typed probes (5)](typed-probes.md) equal $\chi(P+A+B)=0$. The adjacent tags are $\chi(P+B),\chi(P)$ and differ. Thus the triangle type lies in (7) of that note. On the full law of each of the indicated triangle types we can assume
$$
                         m_{\rm full}>b_n L
$$
outside negligible mass, for some common $b_n\to\infty$ sufficiently slow. This follows by the two exclusions before (8) there, for each fixed multiple of $L$, and diagonal extraction. Here $m_{\rm full}$ counts all original occurrences at the tip, even outside the type.

Now take $k=\max(r,\lceil n/(b_n L)\rceil)=o(D_n)$. Let $T$ be the minimum surviving multiplicity on the trimmed **witness** list. Since $L\ge D_n n/T$, [central residuals (1)](central-residuals.md) gives simultaneous full approximations of $f,h$ at $j=\lceil\sqrt{b_n}\, n/T\rceil$. Indeed the number of tips in the witness list is at most $n^3/T$ by counting all survivors over those tips. Hence
$$
              j\,n/(b_n L)\le 2n/(\sqrt{b_n}D_n)=o(L).
$$
Apply the high pairing of [typed probes §3](typed-probes.md) on each order, with these full approximations in place of the adjacent rank-$r$ ones. At fixed $a,b$ the tested matrix of $W$ has rank at most $n/(b_n L)$, as the remaining columns use only that many symbols $c_0$. Both products with the approximations have rank $O(L)$. Thus $W=1$ when $I=1$ or $J=1$, off negligible errors, by the argument of typed probes (9). The flat adjacent side through $k$ now pairs negligibly against $W$ alone. The subtraction in typed probes §8 shows that $W=1$ up to negligible mass on the entire strip. This holds for both orders, contradicting (1).

Finally $L\ge D_n\sqrt n$ and $L\ge D_n\max(m,n/m)$ for every trimmed witness. Discarding $o(n^3)$ witnesses preserves convergence in list probability. This proves (2).


## 4. Finite checks

[DATA] [Checks](check_typed_probes.py) propagate two separate block names through the 32 real cells. All 96 cell pair projections passed the five-additional-slot recovery test. All ten equality comparisons and five swaps use opposite blocks, with an odd number of sign changes. The test of the initial duplication checks recovery in both directions. The three-input and coloured path checks were also rerun. These verify the finite decoding and the order of the signs. The asymptotic count and spectral implications remain hand proofs.


## 5. A strict comparison at the surviving multiplicity

The following consequence needs **no saturation assumption**. Use only the half regime, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either one sign. An arbitrary deletion leaves multiplicities $m\ge1$ on survivors. Fix $0<\eta<1/2$, $c>0$ and positive sequences $a_n,\epsilon_n\to0$. For each survivor put
$$
     u=\min(m,n/m),\qquad R(u)=\max(1,\lfloor a_n\sqrt u\rfloor),
   \qquad x(u)=w_{R(u)},\qquad y(u)=B_g(c n/\sqrt u).
$$
Here $w_r=(B_f(r)+B_h(r))/2$. Then in original units, uniformly in the deletion,
$$
 \boxed{\quad
   \Pr_{\rm orig}\big(\text{survives},\
    x(u)\ge\eta,\ y(u)\le1-\eta,\
    y(u)\le x(u)+\epsilon_n,\ Q_\omega\le\epsilon_n\big)=o(1).
       \quad}                                                     \tag{3}
$$
This is a strict separation on the specified interior range for small-score lists, in the sense of excluding a vanishing gap on positive mass. It is not a uniform pointwise gap. Any smaller adjacent rank or larger outer cutoff may be used, even chosen per survivor, since any simultaneous violation implies one for the displayed cutoffs.

**Proof.** Suppose a positive fraction violates the assertion along a subsequence. Let $u_*$ be the least value of $u$ on the entire violating list. Use one fixed rank $r=R(u_*)$ and coefficient $D_n=c\sqrt{u_*}$ on this list. Since $w_r\ge\eta$ and the adjacent operator norms vanish, $r\to\infty$. Thus $D_n/r\to\infty$, as required by the two-way switch. At every selected occurrence,
$$
 b_*=B_g(D_n n/u)\ \le\ B_g(c n/\sqrt{u_*})
       =y(u_*)\le \min(1-\eta,w_r+\epsilon_n).
$$
Use [two-way switch (1)](two-way-switch.md) on the list to conclude $w_r\le1-\eta+o(1)$. After passing to a limit this gives precisely the interior hypothesis of [saturation blocks (1)](saturation-blocks.md).

We need one strengthening of (2) to avoid a dependence on rare outliers. Under the hypotheses of §3 let $\widehat L$ be **any** integer at least the trimmed $J_*$ with $B_g(\widehat L)\le w_r+o(1)$. Then
$$
                          D_n\widehat L=o(n).                     \tag{4}
$$
In fact the separated outer rank $l$ in [saturation blocks §7](saturation-blocks.md) has $B_g(l)=w_r+o(1)$. Thus the head increment from $l$ to $\widehat L$ is negligible and
$$
      \widehat L\lambda_{\widehat L+1}^2\le
        l\lambda_{l+1}^2+B_g(\widehat L)-B_g(l)=o(1).
$$
Consequently the outer zero rectangles are flat through $\widehat L$ by the same restriction argument. The lower bounds $\widehat L\ge D_n\sqrt n$ and $\widehat L\ge D_n n/T$ remain valid. These are all the properties of the ceiling used in §3, so its contradiction works with $\widehat L$ throughout. This enlargement uses an independent spectral upper bound and does not infer a maximum from convergence in probability.

Now set $\widehat L=\lceil c n/\sqrt{u_*}\rceil$. Even if the minimum occurrence is removed in trimming, this ceiling still dominates every remaining cutoff, and its energy was bounded at $u_*$ before trimming. But $D_n\widehat L\ge c^2n$, contradicting (4). This proves (3).

For a fixed original loss $\rho>0$ the two sequences $a_n,\epsilon_n$ in (3) may be replaced by sufficiently small positive **constants** depending on $\eta,c,\rho$, with upper limit at most $\rho$. Otherwise take a sequence of counterexamples for the constants $1/j$ and use a diagonal subsequence. In particular with $y(u)\le1-\eta$ and $x(u)\ge\eta$, outside this loss a survivor has either a fixed positive score or a fixed positive spectral gain. These alternatives assume one vanishing centre sign. Neither of the two spectral filters is automatic.


## 6. A window specified by the host alone

A different form of (4) allows an adjacent rank greater than $\sqrt u$. Fix ranks $1\le r,L\le n$ using the original host, with
$$
     w_r\ge\eta,\qquad
               B_g(L)\le\min(1-\eta,w_r+o(1)).
$$
For each $c>0$, any $h_n\to\infty$ and $\epsilon_n\downarrow0$, after arbitrary deletion,
$$
 \Pr_{\rm orig}\left(\text{survives},\
     u\ge\max\{h_n rn/L,\ c(n/L)^2\},\
                  Q_\omega\le\epsilon_n\right)=o(1).               \tag{5}
$$
Indeed on a contrary dense list let $u_*$ be its least $u$ and use $D_n=u_*L/n$. Then $D_n/r\to\infty$, all the outer cutoffs are at most $L$ and $D_n L\ge cn$. The two-way switch forces $w_r\le1-\eta+o(1)$ and the saturation hypotheses follow by subsequence extraction. Now (4) with $\widehat L=L$ is a contradiction. This argument also permits choosing the global ranks after seeing the deletion, provided they are common to the tested list.

At interior saturation, $rL=o(n)$ for the original witness ranks $r,L=J_*$. Hence the first term inside the maximum in (5) is negligible compared with the second for $h_n$ growing sufficiently slowly. Even on **new** dense small-score lists after arbitrary new deletions in the same hosts we therefore have
$$
              \min(m,n/m)=o_{\Pr}\big((n/J_*)^2\big).              \tag{6}
$$
On the original trimmed witness this combines with $u\ge D_n n/J_*$ and (2). In particular $J_*=\Omega(n^{3/4})$ would force escape from every fixed interval $[\alpha\sqrt n,\beta\sqrt n]$ on all dense small-score lists for $0<\alpha<\beta<\infty$. Neither (5) nor (6) asserts a lower bound on the number of occurrences in such a window.


## 7. A positive family away from both multiplicity extremes

Keep the interior saturation witness and the two orders chosen in §3. Use $L=J_*$ or any larger ceiling as in (4). In the **full original host** there are constants $\delta>0,C_0<\infty$ and a sequence $b_n\to\infty$ such that at least $\delta M_0$ occurrences from these two types satisfy
$$
 \boxed{\quad b_n L<m_{\rm full}\le C_0 n/D_n,\qquad
          Q_\omega\ge1/(4q)-o(1),\qquad Q_\omega^{P}\le1-\delta .
             \quad}                                               \tag{7}
$$
In each order $P$ denotes the probe row type of the other block. In particular there are $\Omega(D_n n^2)$ **different tips** here. This upper multiplicity is an assertion about a positive family, not a bound on all tips.

To prove this, by (1) a positive original fraction has strip score at most $1-\delta_0$ for some $\delta_0>0$. Indeed the strip sizes in the normalization of typed probes §4 converge to one in mean absolute error, and the total strip disagreement is positive. Each of the two orders has $m_{\rm full}>b_nL$ off negligible mass by the common-zero exclusion as in §3. Since the adjacent tags differ, (10)–(11) of [typed probes](typed-probes.md) give the full-score lower bound up to vanishing positive deficit. We can discard a vanishing fraction to make this error uniform.

On the strip-discrepant sublist $m_{\rm full}D_n/n$ is tight in original units. Otherwise pass to a positive fraction on which $m_{\rm full}>h_n n/D_n$ for $h_n\to\infty$ as slowly as necessary. At fixed $a,b$ the tested matrix of $W$ has rank at most $D_n/h_n$. Use $k=\max(r,\lceil D_n/h_n\rceil)=o(D_n)$ and $j=\lceil \sqrt{h_n}n/T\rceil$ with the witness minimum $T$ of §3. The unrestricted approximation still has $jD_n/h_n\le 2L/\sqrt{h_n}$, so §3 gives full strip agreement on this sublist. This contradicts the strip discrepancy without requiring a lower bound on $D_n L/n$. Tightness supplies $C_0$ and proves (7). Divide by the upper multiplicity to count different tips.

The **lower** multiplicity and score in (7) also persist at positive original mass after any deletion of less than $\delta M_0/2$ occurrences, reducing $b_n$ if necessary. Indeed for any new survivors of these types the two exclusions before typed probes (8) hold at each fixed multiple of $L$, and the two scores are unchanged. Uniformity and diagonal selection give the claim. The upper multiplicity is inherited directly. The argument supplies no numerical lower bound on $\delta$ in relation to a quarter.

