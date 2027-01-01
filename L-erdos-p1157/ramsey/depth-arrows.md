# A uniform host gain beyond the sharp tight-component coefficient

[PROOF, provisional, high priority independent review] Uses [general depth](general-depth.md), [finite gap](depth-gap.md) and [closure forest](closure-forest.md). The fixed-point version of [Round 8 depth (A)](../audits/codex/round8-depth.md) is useful here. The argument works for every fixed $r>t\ge2$ and all $k$. It supplies a strict but potentially very small gain. There is no claim of an optimal packing threshold.

## 1. Statement

Use $M$ blocks of a partial $S(t,r,n)$ on $n\ge r$ points, $d=M\binom rt/\binom nt$, $\ell=r-t$, $s=\ell+1$, $B=\binom r{t-1}$. Write $N_k$ for the number of unordered sets of $k$ distinct blocks spanning at most $\ell k+t+1$ points. Let $L=2D_*$ be the sharp uniform tight-component coefficient in [general depth (1)–(2)](general-depth.md).

There exists a constant $L'<L$, depending only on $t,r$, such that for every $k\ge3$, with $a=\binom{k-1}2$,
$$
 3a\binom{k}2N_k\ \ge\
 M\left[
 B\left(\frac{(n-t+1)d}{s}-1\right)
 -\frac{n-r}{\ell+1/L'}-\frac52(k-2)
 \right].                                                         \tag{1}
$$
In particular for $d\ge d_0>0$ and $1<\lambda<d_0 B(\ell+1/L')/s$ there is $\delta>0$ such that for all sufficiently large $n$,
$$
          N_k\ge \delta n^{t+1}\lambda^k
              \qquad(3\le k\le\delta n^t).                          \tag{2}
$$
The largest colour class of a host of coverage at least $1-\xi$ works throughout this range if the number of colours is strictly below $(1-\xi)B(\ell+1/L')/s$, using $d_0$ equal to the coverage floor divided by that number. This strengthens the real threshold and the available exponential base. It need not change the integer palette.

## 2. A loss at an incomplete base

Fix a tight component $K$, with $m$ represented blocks and $A$ member angles. Use the seed pair, depth layers $V_h$, base projection trees and near groups of general depth §§2–6. Put
$$
 \Delta=Lm-2A=2L-2+\sum_{h\ge1}\Delta_h(V_h),\qquad
 \Delta_h(U)=L|U|-2a_h(U).
$$
All summands are nonnegative by the hereditary depth bound. Here $a_h(U)$ counts angles inside $U$ and from it to smaller depths. All parameters below use $D=D_*$, $\beta=\ell D/(1+\ell D)$, $P=\ell(t-1)$, $N=B-t$, $F=N-P$. Write
$$
 d_{\max}=3+(t-1)(1+3\ell),\quad K_0=N+\ell(N+F)d_{\max},\quad
 g=N+\ell(N+F)D,\quad \alpha=ws\ell(1-\beta)/4>0
$$
with $w$ from the depth weights. At $s=2$ use [depth layers §§4–5](depth-layers.md).

Test $S\subseteq V_{h+1}$ for $h\ge1$. At each block $G$ of depth $h$ let $M_G$ be the maximum first-level omitted-letter multiplicity on its base vertices, computed for the target subset $S$. Use the order of parents by decreasing $M_G$. Call $G$ used if some mark in $S$ has last introduction time $G$. Call it full for $S$ if **every near mark at every base vertex** is present in $S$. These marks have just one introducing block at depth $h$, so fullness is independent of the order. Fullness implies $M_G=P$ and use. Set $U=\{G:M_G=P\}$, write $f(S)$ for the number of full parents, and let $b(S)$ count used parents that are not full.

There is an $\eta>0$ depending only on $t,r$ such that
$$
 \Delta_{h+1}(S)\ge\alpha\Delta_h(U)+\eta b(S),\qquad
 |S|\le g f(S)+K_0 b(S),\qquad |S|\le g|U|+K_0 b(S).               \tag{3}
$$
For the first inequality start with [finite gap (4)](depth-gap.md), retaining the predecessor deficit for the top level $P$. The losses there include all used parents with $M_G<P$, even zero. At a parent with $M_G=P$ but an incomplete base, a nonempty proper group has a fixed positive cut loss by the strict transfers of finite gap §3. An empty base group costs at least $ws(1-\beta)/2$, by retaining
$$
       \frac{ws(1-\beta)}{2}\sum_{y\text{ in the base}}(M_G-M_y)
$$
in the rooted base calculation of general depth §6. Indeed every nonroot base point receives $s/2$ from the base, and the root is maximal. This is the general form of the second term of Round 8 depth (A). All these losses are additive across parents. One can take the minimum of the cited positive lower bounds and one, ignoring vacuous cases.

For the size estimates each time accounts for at most $K_0$ marks by finite gap §2. The prefix $U$ accounts for at most $N|U|+\ell(N+F)a_h(U)\le g|U|$. To obtain the stronger second inequality **break ties at weight $P$ by putting full parents first**. The full parents themselves now form a prefix with the same estimate, and all other used parents cost at most $K_0$ each. Use this tie rule throughout. No test needs the same parent order as a different test.

## 3. Two successive tests produce actual arms

Take $h\ge2$, $S=V_{h+1}$, and apply (3) again to the subset $U\subseteq V_h$ from the first test. Every parent $B_0=X\cup Z$ of depth $h-1$ full for $U$ gives at least
$$
                            a_0=s\ell(t-1)
$$
distinct blocks $G\in U$ as follows. Here $X$ is its $t$-point mark and $Z$ its $\ell$ fresh points. Choose one base edge $e$ with earlier neighbour $H=(X\setminus\{p\})\cup e$ at depth below $h-1$. For every $q\in X\setminus\{p\}$, $z\in Z$, $y\in e$, put $Q=X\setminus\{p,q\}$. By fullness for $U$ the near mark $Q\cup\{z,y\}$ has a block
$$
                         G=Q\cup\{z,y\}\cup Z_G\quad\text{in }U .
$$
These choices are distinct, also across parents because of the unique highest-depth introducer on the mark.

The three blocks $B_0,H,G$ form a triangle of $K$ with crossing points $q,z,y$. Indeed $B_0,H$ are member neighbours and share the required links to $G$ through $z,y$ and $q$. Their three leaf sets, in order, are
$$
          \{p\}\cup(Z\setminus\{z\}),\qquad e\setminus\{y\},\qquad Z_G .
$$
If $G$ is full for $S$, **all $\ell^3$ choices of one leaf per block are decorated**. For leaves $u,v,w'$ in these sets respectively, $u,v$ are base vertices at $G$, since $B_0,H$ have smaller depth. Thus both $Q\cup\{w',u\}$ and $Q\cup\{w',v\}$ occur as near marks at $G$ in $S$. Their blocks are the two arms. This requires neither a lower-time owner outside the tested subsets nor an assumption about the ordering of same-depth neighbours.

Let $W_h$ count all decorations of member triangles whose unique deepest block has depth $h$. The triangle just obtained determines $G$ by depth and the parent $B_0$ as the second deepest block. Each selected $G$ belongs to $U$ and is therefore used for $S$. At most $b(S)$ can fail the second fullness test. Hence
$$
             a_0 f(U)\le W_h/\ell^3+b(S).
$$
Substituting twice in (3) gives
$$
 |V_{h+1}|\le
 \frac{g^2}{a_0\ell^3}W_h+
 \frac{g^2/a_0+K_0+gK_0/\alpha}{\eta}\Delta_{h+1}(V_{h+1}).         \tag{4}
$$
In particular the argument uses a predecessor **subset** with a controlled hereditary deficit. Merely knowing a good ratio for the whole preceding layer would not ensure the chosen parents participate in the next layer.

## 4. Paying for the arrows

Let $W_K$ count all decorations of member triangles with both arms in $K$, using zero if four or fewer blocks cover the member angles. There exists $C_0=C_0(t,r)\ge1$ such that
$$
                        m\le C_0(\Delta+W_K).                        \tag{5}
$$
In the absence of a small cover, sum (4) over $h\ge2$. The first three layers including the seed cost at most
$$
                         m_0=2+(1+K_0)\binom{2r}{t},
$$
using the number of available seed marks and the time bound at depth one. Absorb this by $\Delta\ge2L-2$. If four blocks cover the angles, at most $\binom{4r}{t}$ blocks outside the cover have member degree at least two. Indeed their connected projected list has two meeting entries. The corresponding two neighbours lie in the cover and use distinct $(t-1)$-faces of the outside block by packing. Thus this block owns a $t$-set inside the cover support. All outside degrees are at most four, whence
$$
          2A\le 2m+12+6\binom{4r}{t}.
$$
Since $L>2$, this too gives (5). For example take $C_0$ to be the sum of one, both coefficients in (4), $m_0/(2L-2)$ and $(1+(12+6\binom{4r}{t})/(2L-2))/(L-2)$.

Use [closure forest §§3–4](closure-forest.md) and its $X,Y$. Sum (5) over clean components of tight clusters. Their number is at most $\sum\Delta/(2L-2)$ and their total $W_K$ is at most this number plus $X$ by the forest lemma. Put
$
      C=C_0(1+1/(2L-2)),\qquad L_0=L-1/C.
$$
It follows that $\sum 2A\le L_0\sum m+X$. Every retained component consumes exactly $m+2\ell A$ distinct outside pairs, disjoint across components by [old points §§2,7](old-points.md). Therefore
$$
          (1+\ell L_0)\sum 2A\le L_0(n-r)M+X.
$$
The discarded components contain at most $X+Y$ unordered angles. The full ordered angle count is at least $BM((n-t+1)d/s-1)$ by Cauchy on the $(t-1)$-degrees. Combining and bounding the error by $3X+2Y$ gives the preliminary version of (1) with $L_0$ and the larger subtraction $a(k-2)(3/2+2(2k-5))$. To keep the range in (2) we improve the error next.

## 5. A single block has small degree near the optimal slope

For every $\theta>0$ there is $C_\theta$ depending only on $\theta,t,r$ such that at **every** represented block $E$,
$$
                     d_K(E)\le\theta m+C_\theta\Delta .              \tag{6}
$$
This is a stability statement for individual tight components. Choose $E$ as one block of the seed angle. In a layer subset $S$ write $d_E(S)$ for its number of member neighbours of $E$. Use $U$ and the tie convention in (3). Put
$$
          R_0=\ell(B-1),\qquad g_0=N(1+\ell D).
$$
We have $R_0<g_0$, since $sN-R_0=F\ge0$ and $D>1$.

Two facts for the test $S\subseteq V_{h+1}$, $h\ge1$, are
$$
 \begin{split}
 d_E(S)&\le R_0 d_E(U)+O_{t,r}(\Delta_{h+1}(S)),\\
 g_0 |U|&\le |S|+O_{t,r}(\Delta_{h+1}(S)).                           \tag{7}
 \end{split}
$$
For the first, the mark of a neighbour in $S$ uses a $(t-1)$-face of $E$ and one outside point of depth $h$. This point was introduced into the member projection at $E$ at its birth by [nonmerger and connected projections](old-points.md). Its introducing block is thus a member neighbour of $E$ and the last time of the mark. Each of the $\ell$ fresh points of this parent can be used with at most $B-1$ faces of $E$, since the parent already covers one face with that point. Used parents outside $U$ cost at most $R_0 b(S)$.

For the second, count the near groups at **all** projected points of parents in $U$, including appended leaves in the chosen order. Apart from $O_{t,r}(\Delta_{h+1}(S))$ parents they are all full. Indeed (3) pays for incomplete bases. With a full base, every nonempty proper appended near group has a positive cut loss by finite gap §3. An empty appended group on an edge of letter $p$ leaves an unmatched first-level index omitting $p$ at the old endpoint. It loses at least $s(1-\beta)>0$ from the external near contact, using the old endpoint's weight $s(1-\beta)/2$. The full base group uses every letter equally, so this is a loss also in the estimate with its maximum multiplicity. These are local slacks before summing the prefix deficits, and at least one such loss can be kept for every offending parent. Each parent accounts for at most $K_0$ marks. Since $U$ is a prefix, the potential number of near marks there is
$$
             N\sum_{G\in U}(1+\ell d_G)
        =g_0|U|-\ell N\Delta_h(U)/2 .
$$
Use (3) for the final error. This proves (7). The appended groups ensure strict growth even at $t=2$, where $sN=R_0$.

For each fixed $j\ge0$, iteration of (7) gives
$$
     d_E(S)\le (R_0/g_0)^j|S|+C_j\Delta_{h+1}(S)
$$
whenever the depth of $S$ is at least $j+1$. The induction uses $\Delta_h(U)\le\Delta_{h+1}(S)/\alpha$ and begins with $d_E(S)\le |S|$. Choose $j$ so that $(R_0/g_0)^j\le\theta$. The first $j$ depths have bounded total size by §2 and the initial mark bound. Sum over deeper whole layers and absorb the shallow terms and seed neighbour by $\Delta\ge2L-2$. This proves (6).

## 6. Preserving the count after one deletion

Use [closure forest §5](closure-forest.md), with
$$
         X_0=a\binom{k}2N_k+(k-2)M/2,\qquad Y_0=(k-2)M/2.
$$
Keep the clean vertices of the clusters of excess at most one. For each such cluster fix its deletion $D_{\rm del}$, if needed. In a source containing that block take it as a seed endpoint. For all other sources choose any seed. Count **only** the decorations explicitly constructed in §3, still using zero when the angles have a four-block cover. Inequality (5) holds for this smaller count, because its derivation from (4) only needed those decorations.

If the deleted seed endpoint occurs in a constructed five-block family it must be $H$ in §3, since the four other blocks have positive depth. The angle $\{H,G\}$ determines at most one of the selected triangles, by the unique highest-depth introducer on the mark of $G$ and the choice of one base edge for that parent. Thus at most $\ell^3 d_K(D_{\rm del})$ selected decorations are lost. Each surviving decoration has its arms represented in the surviving triangle component. At root $G$ the first arm links directly to the angle with $B_0$ through the leaf $u$, and the second to the angle with $H$ through $v$. Both intersections with $G$ are the $(t-1)$-set $Q\cup\{w'\}$. Thus the five blocks themselves witness all the required links, independent of other deletions.

Write $J=2sB+\ell^3$. By (9) of closure forest the total selected count before deletion is bounded by
$$
              \sum_K(1+Jd_K(D_{\rm del}))+X_0 ,
$$
where degrees are zero if the block is absent or not needed. Take $\theta=1/(2C_0J)$ in (6). From (5) and $1\le\Delta/(2L-2)$ we obtain
$$
    \sum_K m\le C'\left(\sum_K\Delta + X_0\right),\qquad
    C'=2C_0(1+1/(2L-2)+J C_\theta).
$$
Hence $L'=L-1/C'>0$ satisfies $\sum_K 2A\le L'\sum_K m+X_0$. Apply the outside-pair calculation of §4 with $X_0,Y_0$ in place of $X,Y$. The error $3X_0+2Y_0$ gives precisely (1).

For (2) choose $\lambda'>\lambda$ below the same upper endpoint and retain blocks independently with probability $1/\lambda'$. With probability tending to one the retained density is above $s/[B(\ell+1/L')]$ by a fixed margin. For $k\le c n$, with $c>0$ small enough, (1) gives at least a constant times $n^{t+1}/k^4$ witnesses there. Taking expectations gives the extra factor $(\lambda')^k$ in the original host. The infimum of $(\lambda'/\lambda)^k/k^4$ over integers $k\ge3$ is positive.

For $k>cn$, averaging over subsets of $\lfloor cn/2\rfloor$ points gives one containing at least $\zeta n^t$ blocks for some fixed $\zeta>0$. Every $k$ of those blocks satisfy the span bound. For $k\le\zeta n^t/(2\lambda)$ there are at least $(2\lambda)^k$ choices, enough for (2) at all sufficiently large $n$. Decrease $\delta$ for both ranges.


## 7. A power bound, sharp for single-layer tests

[PROOF, provisional] The degree estimate (6) has a power form. Let $\rho$ be the smaller eigenvalue from [finite gap §1](depth-gap.md), so $\rho=P\alpha=N-(bN+Pt)/(2D)$, with $b=2+s(t-1)$. Put
$$
     \sigma=\frac{\log(R_0/\rho)}{\log(g/\rho)}.
$$
Since $0<\rho<N<R_0<g$, we have $0<\sigma<1$. For any nonempty layer subset $S\subseteq V_h$ with $h\ge1$ and seed endpoint $E$,
$$
        d_E(S)\le C_{t,r}|S|^\sigma\Delta_h(S)^{1-\sigma},\qquad
        \max_E d_K(E)\le C'_{t,r}m^\sigma\Delta^{1-\sigma}.           \tag{8}
$$
In the second estimate one chooses the seed separately at each tested block. The exponent is best possible in the first estimate. It is also best possible in the second when $\rho>1$.

Here are two improvements to the iteration of §5.

* For the prefix $U$ there we can count all potential far marks as well. If a parent has every near group full, any missing far group costs positive slack. Indeed $t\ge3$ whenever there are far groups. A nonempty proper group has a strict cut loss. In an empty group take a second-level index and one of its near contacts with orientation weight at least $1/2$ on the near end. The missing mixed charge is at least $\epsilon/2>0$. This is a genuine loss at the full near group. For $s=2$ positivity is explicit in [depth layers (5)](depth-layers.md). For $s\ge3$ it follows from strict increase of $c$ up to the endpoint in [general depth §5](general-depth.md) and $\beta<1$. Together with §5 above this gives $g|U|\le |S|+O(\Delta_h(S))$ when testing depth $h\ge2$, by counting $N+\ell(N+F)d_G$ potential marks for every parent in $U$.
* In the preceding layer let $U_i=\{G:M_G\ge i\}$ for $1\le i\le P$. Take $S'$ among these sets minimizing $\Delta_{h-1}$. By finite gap (4) we have $\Delta_{h-1}(S')\le\Delta_h(S)/\rho$. Also $U\subseteq S'$ and $|S'\setminus U|\le b(S)$ since positive weight implies use. Thus
$$
     d_E(S)\le R_0 d_E(S')+O(\Delta_h(S)),\qquad
     g|S'|\le |S|+O(\Delta_h(S)).
$$
The constants are independent of depth, and the empty subset can be continued by empty subsets.

Write $u=|S|$, $x=\Delta_h(S)>0$. Iteration for $0\le j\le h-1$ gives
$$
 d_E(S)\le (R_0/g)^j u+C(R_0/\rho)^j x.                              \tag{9}
$$
Indeed the $j$th predecessor has size at most $g^{-j}u+O(\rho^{-j}x)$ by a geometric sum, and the accumulated degree error is $O((R_0/\rho)^j x)$. At $j=h-1$ one may omit the first term after increasing $C$, since the initial layer size of that predecessor is bounded by its deficit divided by $L-2D_1>0$. If $u\le x$ the first bound of (8) is trivial. Otherwise take $j=\min(h-1,\lfloor\log_{g/\rho}(u/x)\rfloor)$, omitting the first term when stopped at depth one. This proves the layer bound. Sum it by Hölder over whole layers, absorbing the seed neighbour into the constant, to get the second inequality.

For sharpness take the full construction. At the first depth $E$ has $s(B-1)$ neighbours there. Every later neighbour uses a face of $E$ and one outside point born at the preceding depth. Conversely every one of the $\ell$ fresh points of a preceding neighbour gives $B-1$ new marks with $E$, eligible on birth and still uncovered at the end of that round. Each yields a member angle by its common outside point. Therefore
$$
                 d_E(V_h)=s(B-1)R_0^{h-1}.
$$
The full layers have size $\Theta(g^h)$ and deficit $\Theta(\rho^h)$, giving sharpness in (8) for the layer. The same orders hold for the sums through depth $h$ if $\rho>1$. If $\rho<1$ the whole-component deficit stays bounded and this last comparison does not imply sharpness for the second estimate. The subsequent [star layers](star-layers.md) argument attains the whole-component exponent for all parameters and every size.

## 8. Diagnostics

[DATA] [Block-based tests](check_depth_arrows.py), seed 1497. The forest test enumerated 3,957 decorations in 133 sparse families with 49,197 angle components, including 478 triangles with multiple choices and 15 sources having decorations at different cores. For 1,028 arrows the test identified equal closures before checking acyclicity. The two-depth checks counted 3,058 selected decorations in 153 tests, with 88 failures of the second fullness test among the candidate blocks. They checked 12,869 predecessor incidences at seed endpoints and five full degree formulas. On the smaller families the code recomputed components after deleting a seed, including 283 surviving pairs of arms. It checked the sparse lower bound on 53,689 subfamilies after one deletion in 53 traversals with simultaneous steps. Counts include repeated tests of different root choices. Large families were used only for the indicated local tests. These diagnostics do not certify the proofs or the global constants. No formal verification or priority claim.
