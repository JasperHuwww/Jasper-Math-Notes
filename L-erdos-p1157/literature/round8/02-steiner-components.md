# Arbitrary Steiner packings, shared requests and the next six-colour test

1 January 2027. Track B. The [planning brief](README.md) ends at 1488 and §12.1136. The opening readings gave Ramsey 1490 and BES §12.1138. All local inputs are provisional. The main new result here is a **conditional reduction at eighteen** to four source sizes in §5. It supplies neither an eighteen-block theorem nor a proof that a violating source is realizable.

## 1. Primary sources and overlap

Write $H$ for a partial $S(t,r,n)$, $\ell=r-t$, $s=\ell+1$, $B=\binom r{t-1}$, $M=|H|$, $d=M\binom rt/\binom nt$. The target $N_k$ counts unordered $k$-block subfamilies spanning at most $\ell k+t+1$ points. At $t=2$, $d$ is the proportion of covered pairs. Taking the largest class in a $c$-colouring of coverage $1-\eta$ gives $d\ge(1-\eta)/c$ simultaneously for every $k$.

* **[SOURCE]** [Ge–Shangguan, v3, 22 Oct 2020, Lemma 1.2 and Theorems 1.3–1.4, pp. 3–4](https://arxiv.org/pdf/1706.03306#page=4), [proof, pp. 7–8](https://arxiv.org/pdf/1706.03306#page=7). In our notation the extremal number is $o(n^t)$ for fixed $3\le k\le t+1\le r$ in general simple hosts. They obtain edge-disjoint shadow cliques, apply removal to get $\Omega(n^r)$ cliques, then choose a suitable one. In a packing, applying removal instead to the $(t+1)$-vertex simplex gives the [local exact-span $\Omega(n^{t+1})$ transfer](../../ramsey/shadow-simplex.md) for all these sizes at **any fixed positive density**. The repeated points recover the simplex on selecting at least three owners. Theorem 1.4 with parameter $i$ needs $r\ge t+i+1$ and $k\le\binom{t+i+1}t$, while allowing $i$ more points in the span. Neither $i>0$ nor an extra point is available for $S(4,5,n)$. The first uncovered size there is six.
* **[SOURCE]** [Shapira–Tyomkyn, v3, 21 Apr 2021, Theorems 1.2–1.3, p. 2](https://arxiv.org/pdf/1910.13546#page=2). For each $c$, all $r\ge r_0(c)$, fixed $k\ge3$ and sufficiently large order depending on $c,r,k$, every $c$-colouring of a **complete linear** $r$-graph has one target. For $c=2$ they give $r\ge4$. Their bowtie graph is a direct antecedent of the angle graph. In a complete $S(4,5,n)$ a fixed two-point link has uniformity three. The quoted result does not give six colours there, a common winning colour over all $k$, or a supersaturation exponent.
* **[SOURCE]** [Santos–Tyomkyn, v1, 13 Aug 2025, Theorem 1.2, p. 1](https://arxiv.org/pdf/2508.09841#page=1) gives existence for linear triples at pair density $\ge4/5+\epsilon$, fixed $k\ge4$, large $n$. [Gishboliner–Solymosi, v1, 24 Jun 2026, Theorem 1.1 and Corollary 1.2, p. 2](https://arxiv.org/pdf/2606.25931#page=2) give existence for linear $r$-graphs, $r,k\ge3$, $n\ge(r-2)(k-2)+1$, when
$$
 M\ge\frac{(k-2)n^2}{r^2((r-2)(k-2)+1)}+\frac nr.
$$
  This is asymptotic pair coverage $(r-1)(k-2)/(r((r-2)(k-2)+1))$ with $O_r(1/n)$ error uniform in admissible $k$. I checked the density-ordered component argument of Lemma 2.1, pp. 2–4. Their component selection supplies existence. [All-anchor projection §2](../../ramsey/all-anchor-projection.md) additionally keeps repeated projected entries and deletes one entry per recorded copy. That gives the $n^{t+1}$ scale at a fixed excess over $s/[B(\ell+1/(k-2))]$. Keeping a common $(t-2)$-set throughout would be a different target.
* **[SOURCE]** [Wu–Peng, Zenodo v3.0.0, text dated 11 Dec 2026, Theorem 1, pp. 1–2](https://doi.org/10.5281/zenodo.25067086). For simple triples with **zero** targets, their asymptotic upper bounds on $M/n^2$ at $k=4,5,6$ are $1/18,1/12-\epsilon_5/6,6/71$ respectively, with equality of the simple and linear limsups and $\epsilon_5>0$ in (12), p. 9. Tripartite at five gives $5/63$ on the total vertex count. At fixed $k\ge7$, $a=k-1$, the bound is $(a^2-2a+2)/(9(a^2-a+2))$, including $13/144$ at seven, improved to $4/43$ at eight by 8,019 templates. I inspected the deposited text via the [local PDF](../../ramsey/tmp/wu25067086.pdf), MD5 `a6900c7a64b492db50117802ec414439`, including the root-change charge and cyclic exceptions on pp. 5–7. I did not repeat the finite enumeration. For a linear triple link multiply these limits by six to convert to asymptotic pair coverage. The absence of all witnesses is essential to the stated extremal quantity. [The local transfer](../../ramsey/wp-transfer.md) separately tackles $o(n^3)$ witnesses. The [aiXiv index 2612.03639](https://aixiv.online/abs/2612.03639) points to this deposit. [arXiv 2612.03639](https://arxiv.org/abs/2612.03639) is an unrelated paper. The [DataCite version record](https://api.datacite.org/dois/10.5281/zenodo.25067086) confirms v3.0.0. The [repository’s latest release](https://github.com/zxcipo753/brown-erdos-sos-seven-four-below-00673/releases/latest) resolved to [v3.0.0](https://github.com/zxcipo753/brown-erdos-sos-seven-four-below-00673/releases/tag/v3.0.0) at inspection. A live Zenodo latest-version lookup returned HTTP 429 and the parent DOI query timed out, so I cannot certify the absence of a subsequent deposit.
* **[SOURCE]** [Chao–Huang–Liu, v1, 29 Sep 2026, Theorem 1.1, p. 2](https://arxiv.org/pdf/2609.38115#page=2) treats span $\ell k+t$. At even $k$ and $r\ge4$ the limiting extremal coefficient on $n^t$ is $1/(t!\binom rt)$, already full packing density, and at odd $k$ it is $2/[t!(2\binom rt-1)]$. Their theorem at one fewer point provides no useful density cutoff here.

**[CONDITIONAL] Current scale after the log update.** [Old points §§2–4](../../ramsey/old-points.md), [mark times](../../ramsey/mark-times.md) and [tree charges](../../ramsey/tree-charges.md) gave the opening bounds. [Initial faces](../../ramsey/initial-faces.md) and [path layer](../../ramsey/path-layer.md) show why optimizing each mark time independently loses information. [Depth layers](../../ramsey/depth-layers.md) and [general depth §§1,7–8](../../ramsey/general-depth.md) now give the provisional sharp uniform coefficient $L=2D_*$ for $2A\le 2+L(m-2)$ at all $r>t\ge2$. The claimed growing range is $\delta n^{t+1}\lambda^k$ copies for every $3\le k\le\delta n^t$, with fixed $1<\lambda<(1-\eta)B(\ell+1/L)/(cs)$, $n$ sufficiently large. At $(t,r)=(4,5)$ we have $L=5+\sqrt{25+40/3}$, hence the exact-host test is $c<5(1+1/L)$, still below six. The unmodified outside-pair argument would need $L<5$. Full-layer extremizers for the local coefficient need not be extremal packings at positive density. The bounded external search located no theorem giving the [six-colour result through seventeen](../../ramsey/seventeen-five.md), or its extension to eighteen. This is a scope comparison only.

## 2. Where sparsity theory transfers

**[SOURCE]** [Streinu–Theran, v1, 30 Mar 2007, Lemma 3.2 and Theorem 1.2, pp. 14–16](https://arxiv.org/pdf/math/0703921#page=15) prove intersection and union closure for tight blocks of a $(k',l')$-sparse hypergraph meeting in at least $i$ vertices when $l'\le ik'$. I checked the submodularity proof. At $\ell=1$ the desired inequality on a block family $J$ reads $|J|\le |V(J)|-(t+1)$ only for $|J|\ge2$. The putative parameters $(1,t+1)$ forbid a single edge of size $t+1$. The sum argument does apply when two tight subfamilies of a hereditarily sparse family share at least two blocks, giving tight intersection and tight union as in [donor intersections §1](../../ramsey/donor-intersections.md).

**[OBSTRUCTION] Even on a fixed packing the inherited test can violate circuit elimination.** At strength two take a Pasch $123,145,246,356$ and a second copy sharing just $123$, with $4,5,6$ replaced by $7,8,9$. This is a linear triple system. Each Pasch is a minimal violation of the lower span $|J|+3$ for $|J|\ge2$. Deleting the common triple leaves six independent blocks for this test. Within either remaining triangle of triples, selecting $1,2,3$ edges uses respectively $2,3,3$ private points and $1,2,3$ distinct points of the common triple. For positive counts on both sides, the surplus of private points over edge count is one on each nonfull side. The used common points number at least the larger count. These contributions sum to at least three. This contradicts the matroid circuit elimination axiom. Adding $t-2$ common points and $\ell-1$ private points per edge shifts each span by $(t-2)+(\ell-1)|J|$, giving the same obstruction for all parameters. This leaves adapted closure arguments available.

## 3. Flow, pooling and the whole-closure saving

**[SOURCE]** [Gale, *A theorem on flows in networks*, 1957, Feasibility Theorem, printed p. 1075](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-s.pdf#page=4) characterizes feasibility by all cuts. For the six-colour setting let $W_i=2A_i+m_i$ count used outside pairs, $D_i=(2A_i-\rho W_i)_+$, and $c_z=\rho-p_z\ge0$ on each requested key (a root and outside point together). A supplier $J$ of $j$ blocks has $p_z=\min(\rho,2A_J/W_J)$ on all its used keys. Use zero for unused or discarded keys. A network with capacities $D_i$ from the origin to sources, total demand on each eligible arc $i\to z$, and $c_z$ to the sink gives exactly
$$
  \sum_{i\in U}D_i\le\sum_{z\in N(U)} c_z\qquad\text{for all }U.
$$
For rational inputs integer scaling and a cut give a checkable failure certificate. An inclusion-minimal failing family is connected in the positive-capacity overlap graph, and each member demands more than the total capacity private to it within the family, by subtracting the cut without that member.

**[PROOF] Pooling variant for the global sum.** Replace every retained nondemanding donor's keys by one vertex of capacity $\rho W_J-2A_J$, accessible if a source requests any of its keys. Keep other free keys individually. This always allows at least the old allocations since distinct keys of $J$ each had the same credit. For the scalar global sum, charge each transfer to $J$'s unused capacity on any of its used keys, regardless of which key established the adjacency. The transfer can be split since the total capacity there is exactly the displayed surplus. This stronger cut test proves the global sum when feasible. It does not imply the original per-key Hall inequalities. No demand donor supplies a positive surplus.

**[PROOF under explicit local hypotheses] A collision discounts the whole closure.** Suppose clean sources $S,T$ of sizes $m,m'$ request $(E,z)$, have just the root $E$ in common, and $u=m+m'-1<k$. Suppose both supports are tight, the root is $b$-frequent with $u+b\ge k+1$, no retained angle belongs to a witness, and the frequency lower bound of [clean flags §1](../../ramsey/clean-flags.md) holds. Then
$$
                  |\operatorname{cl}(S)|\le k-m'.
$$
Here the closure contains the source and every successive insertion meeting the accumulated support in at least $t$ points. The support of the union has at most $\ell u+t+1$ points by sharing $E\cup\{z\}$. Frequency forces equality, so the support intersection is exactly $E\cup\{z\}$. Grow the closure of $S$ in the presence of the entire $T$. Every new distinct insertion must add exactly $\ell$ fresh points, since fewer contradicts frequency below $k$ and reaching $k$ gives a witness. Thus at each step the support on the $S$ side still meets $V(T)$ in exactly $E\cup\{z\}$. A first return to a block of $T$ other than $E$ would require it to contain $t$ points of $E\cup\{z\}$, excluded by packing and geometric absence. Counting the union proves the bound. This applies to **all** donor extensions of $S$ after just one shared key, including suppliers on unrelated keys. Take the strongest such discount, without adding them unless there is a separate union argument.

## 4. Donor packings beyond the count of pairs

Write $U_J$ for the donor blocks outside a fixed source $S$ of size $m$. Under [donor intersections §1](../../ramsey/donor-intersections.md), different requests here have different donors, $a_J=|U_J|=j-1$ and the $U_J$ form a linear family on $v\le k-1-m$ points (external **blocks**). The new bound of §3 allows $v\le k-m'-m$ when a shared key is available. Singletons can repeat.

**[SOURCE] [PROOF]** The second Johnson bound is stated in [Burgess–Danziger–Horsley–Javed, v2, 17 July 2025, p. 3](https://arxiv.org/pdf/2410.22607#page=3). Its mixed-size count here is immediate. On any $g$ chosen sets, let $\sum a_J=qv+b$, $0\le b<v$. Counting intersections by point and minimizing the convex degree sum gives
$$
                v\binom q2+bq\le\binom g2.
$$
This can be applied to every prefix of sets ordered by decreasing size. More compactly, if $x_a$ counts donors of external size $a\ge2$, each point has a profile $h=(h_a)$ with $\sum(a-1)h_a\le v-1$. This is a sunflower with disjoint petals at that point. With $y_h$ counts of profiles the integer restrictions include
$$
 \sum y_h=v,\qquad \sum h_a y_h=a x_a,\quad
 \sum\binom{h_a}2 y_h\le\binom{x_a}2,\quad
 \sum h_a h_b y_h\le x_ax_b\quad(a\ne b).
$$
All sums here range over profiles. With candidate counts fixed the constraints on $y$ are linear. The profiles are necessary even if donor prices vary. These counts retain a resource invisible to ordinary pair packing.

**[PROOF conditional on donor intersections] Another point bound.** For a point $D$ shared by two or more donors, $D$ is a first possible addition from the source for each of those donors. Indeed the intersection argument in [§1 there](../../ramsey/donor-intersections.md) gives $|D\cap V(S)|=t$, all within $E\cup\{z\}$ for the request $(E,z)$. Thus $D$ contains $z$ and $t-1$ points of $E$. Even if the angle $D,E$ would belong to a different component in isolation, it is in this donor because it uses the same $z$ at $E$ as the supplying angle. For distinct donors through $D$ the projections $E\setminus D$ are disjoint, or the two angles would be linked there. They are $s$-sets in $V(S)\setminus D$, so the **total** frequency of $D$, including singleton donors, is at most $\lfloor(\ell m+1)/s\rfloor$. A frequency of one satisfies this as well. In particular at $m=16$, $t=4,r=5$, a single external block can supply at most eight requests.

## 5. [CONDITIONAL] A four-size reduction at $k=18$

Take $t=4,r=5$, $\rho_0=204/245$ and
$$
                  \rho=5/6-1/100000.
$$
The slight increase from $\rho_0$ is intentional. Assume the local discarded-angle, closure, nonmerger and clean-request results cited above, [eleven blocks §§2–5](../../ramsey/eleven-five.md), [fourteen blocks §§1,3–4](../../ramsey/fourteen-five.md), [sixteen blocks §5](../../ramsey/sixteen-five.md) and [seventeen blocks §§2–3](../../ramsey/seventeen-five.md), including the numerical search inequalities at their actual short limits. This is a new application of those provisional inputs. No earlier exhaustive search was rerun.

Suppose $N_{18}=o(n^5)$. Use the previous deletion procedure with frequency threshold $b=7$ and demand only at $2A/(2A+m)>\rho$. Such sources have $7\le m\le17$. Take all [clean requests](../../ramsey/clean-flags.md) with short limits $4,5,5,6,7$ for $m=7,\ldots,11$ and nine for larger sources. Write $R$ for their number. We derive the original per-key Hall condition for these demands assuming the four tests in §5.4.

### 5.1. Collision rules at eighteen

Two short certificates sharing $(E,z)$ have at most $9+9-1=17$ blocks in their union. Gluing and growing as in seventeen blocks §1 forces the full union to have $u\le17$ blocks. For $u\ge12$ frequency applies since $u+7\ge19$. A common family of two or more blocks would be tight and use $z$, contradicting cleanness and nonmerger. For $u\le11$ and smaller source size $m$, at least $2m-11$ common blocks must be independent in its member graph by sixteen blocks §5. At seven the missing pairs are a matching, so three independent blocks are impossible. At $m=8,9,10,11$ the required independent family has at least $5,7,9,11$ blocks respectively, demanding $10,21,36,55$ missing pairs against at most $8,14,20,27$ by the source inequality.

Thus only the root is shared, $m+m'\le18$ and $u\ge13$. Three sources would each have size at most eleven and at most one could have size eleven. Their three short families have at most $1+6+5+5=17$ blocks in union. They glue on $E\cup\{z\}$ and their full union has at least nineteen blocks, giving a witness by growth. Thus split credit equally at a double request. The effective price $p_{\rm eff}$ is the usual price for one claimant and $(\rho+p_z)/2$ for two. If **any** request is shared, §3 bounds the external budget for that source by $11-m$.

### 5.2. Small sizes

At baseline price $p$ use the margin
$$
       \rho(2A+m+R)-2A-pR.
$$
We must bound the total excess of effective prices over baseline by this amount. At external size $a\ge1$ use $p_a\le \min(\rho,a/(a+1))$ with $p_5\le13/16$ by fourteen blocks §3. Unused and discarded keys have supplier price zero.

| $m$ | $p$ | Margin at the smaller $\rho_0$ | No key shared, upper loss | At least one shared, upper loss |
|---:|---:|---:|---:|---:|
| 7 | $3/4$ | $3/10$ | $13/72$ | $1/15$ |
| 8 | $3/4$ | $71/245$ | $1/4$ | $1/24$ |
| 9 | $5/7$ | $144/245$ | $53/140$ | $1/28$ |
| 10 | $2/3$ | $62/49$ | $7/12$ | $0$ |

I recalculated the four minimum margins over the [saved histogram](../../ramsey/eleven-five-counts.txt) with rational arithmetic. For seven, the opposite-pair restriction of [donor intersections §2](../../ramsey/donor-intersections.md) gives $\sum a\le17-7+3=13$. Every positive single surcharge is at most $a/72$. At eight, four sets of size at least four on nine points are impossible by §4, since sixteen incidences force seven pair intersections. At nine and ten the elementary upper bound uses the recurrence
$$
 F(0)=0,\qquad F(c)=\max\left(F(c-1),\max_{2\le a\le v,\ \binom a2\le c}
               (F(c-\tbinom a2)+p_a-p)\right)
$$
at $c=\binom v2$, $v=17-m$, using $5/6$ in the price cap. The shared column follows by $v\le4,3,2,1$ respectively. Even pricing every key as double, at most one set with positive surcharge fits at each size.

### 5.3. Eleven through thirteen

At eleven use $p=2/3$. A shared key leaves no donor budget and causes no surcharge. Otherwise the [fourteen-block inequality (3)](../../ramsey/fourteen-five.md) gives $R\ge\lceil(84A-2244)/40\rceil$ with $A\ge28$. Hence $R\ge 2A-53$ and the margin at $5/6$ is at least $1/3$. Lowering to $\rho$ costs at most $121/100000$, since $2A+11+R\le11^2$ by disjointness at each root.

There are at most six external blocks. A set of size four permits at most one more of size at least three. A larger set permits none. These cases cost at most $\max(2/15+1/12,1/6)$. Three triples cost at most $1/4$. Four triples are the maximum, since each point belongs to at most two triples. In the case of four, all points have frequency two and each pair of triples meets once. This is the Pasch pattern on six points. The maximum surcharge $1/3$ would cost too much. A single donor missing a member angle among its four blocks costs at most $5/7$ instead of $3/4$, saving $1/28$ and resolving the issue. If $R=4$ the displayed bound forces $A=28$ and the margin exceeds $1/3$. For $R>4$ any additional price strictly below $2/3$ saves at least $2/21$ here, since an additional set has size at most two and a three-block donor has either three angles or at most two, giving at most $4/7$ in the latter case. This saving also suffices.

**[PROOF] The remaining all-full Pasch with a full extra pair cannot occur.** Index the four triple donors by $i\in[4]$, and the six external blocks by $D_{ij}$ for $i<j$, the intersection points. Let $E_i$ request $z_i$ from donor $i$. Every $D_{ij}$ has an old four-set $T_{ij}=D_{ij}\cap V(S)$ by §4. The $T$ are distinct and every block has one fresh point, distinct from all the others by tightness of the closure. An extra two-set must join opposite edges, say $12$ and $34$, by linearity.

For each of $13,14,23,24$, the corresponding external block makes a triangle with $D_{12},D_{34}$, whose three angles belong to three distinct donors by fullness. In such a triangle all intersections coincide. Indeed if at a block the two other blocks share a point outside it, their angles link. Hence all six $T$ contain the same triple $Q$, and $T_{ij}=Q\cup\{u_{ij}\}$ with six distinct $u_{ij}$. By §4, each $T_{ij}$ incident with $i$ contains $z_i$ and its other three points belong to $E_i$. Thus $z_i\in Q$ and
$$
           E_i=(Q\setminus\{z_i\})\cup\{u_{ij}:j\ne i\}.
$$
The four distinct roots would span eight points if all $z_i$ agree, violating heredity. Otherwise they span nine, a tight subfamily containing every $z_i$. By cleanness there must be an internal member angle. [Old points §6](../../ramsey/old-points.md) then requires a spanning angle component there. Roots of different $z_i$ meet in only two points, so even the entire geometric adjacency graph is disconnected. This is impossible.

At twelve and thirteen there is no shared key. Keep $p=2/3$. The saved [seventeen-block tests (3)](../../ramsey/seventeen-five.md) give margin at least $2/15,1/12$ respectively at $\rho_0$. With five external slots now, at most two triples fit and a set of size at least four excludes all other costly sets. The loss is at most $1/6$. On four slots it is at most $2/15$. The increase in margin is at least $6m(\rho-\rho_0)$ since $2A\ge5m$ at these sizes. This exceeds $1/30$ and $1/20$ respectively.

### 5.4. Four tests still needed

For each remaining size, the following inequality on every tight source is sufficient. There is no shared key at these sizes.
$$
       2A+P_m(R)\le \rho(2A+m+R).
$$

| $m$ | Sufficient upper price sum $P_m(R)$ |
|---:|---|
| 14 | $R/2+\max\{\mathbf1_{R>0}/4,\ \min(R,3)/6\}$ |
| 15 | $R/2+\mathbf1_{R>0}/6$ |
| 16 | $\min(R,8)/2$ |
| 17 | $0$ |

For fourteen, three slots allow either one entire triple or at most three pairs, besides singletons. At fifteen only one pair is possible. At sixteen use the point bound in §4. At seventeen no slot remains. These formulas can overestimate the true cost. A violation need not refute the actual Hall condition.

Passing these four tests would place at least $D_i$ credit at each source, so **every** subset passes the original cut test by summation. The previous omission and incidence bounds would imply $5d\le\rho+o(1)$ whenever $N_{18}=o(n^5)$. Thus the conditional six-colour coverage tolerance through eighteen would be $\eta<1-6\rho/5=3/250000$. No claim is made here that the four tests pass.

### 5.5. [CONDITIONAL] Integer reduction using the previous searches

For the proposed price majorants all $6P_m(R)$ are half-integers. We have $2A+m+R\le m^2$ since at each root the $m$ outside points of the support include disjoint used positions and geometrically absent requests. Clearing the test at $\rho=5/6-10^{-5}$ now gives exactly
$$
                  2A+6P_m(R)<5(m+R).
$$
Indeed the correction $6\cdot10^{-5}(2A+m+R)$ is positive and less than $1/2$. Apply [seventeen blocks (3)](../../ramsey/seventeen-five.md) only to the same nine-block short test and demanding sources. The new rate is higher than $\rho_0$, so a demanding source here met the old ratio threshold. The old local search bounds are on such individual shapes. The transfer requires that the request filters coincide, independently of the ambient value of $k$.

* At fourteen the old inequality is $492A\le16996+384R$. At $R=0,1,2$ this gives $A\le34,35,36$, while the new requirement is $A\le34,35,35$. For $R\ge3$ the old bound is strictly below $34+R$. Thus the only possible failure is **$(R,A)=(2,36)$**. Even there the actual price must reach $4/3$ to cause trouble. A triple and a singleton cost at most $5/4$. The only remaining type consists of two different size-two external sets on three blocks, each at price $2/3$, hence two full three-block donors sharing an outside block. Any lower attainable price saves much more than the correction.
* At fifteen the old inequality is $492A\le18360+489R$. At zero this gives $A\le37$ as required. At positive $R$ only **$A=37+R$** can fail. The price must reach $R/2+1/6$. This requires exactly one full three-block donor and $R-1$ two-block donors using the same two outside blocks. Otherwise at least $2/3-4/7$ or $1/2$ of the relevant upper cost is saved, or the surcharge is absent. The point bound of §4 gives $R+1\le 2\lfloor16/2\rfloor=16$, so **$1\le R\le15$** suffices when testing the actual prices.
* At sixteen and seventeen use $2A+3\min(R,8)<80+5R$ and $2A<85+5R$, respectively. At sixteen the old inequality already pays for $R=0$.

I checked the arithmetic by ranging over all integers $R\ge0$, $A\ge0$ with $2A+m+R\le m^2$ and applying the old inequalities when available. Before the extra donor restrictions there are respectively $1,45,300,1520$ failing integer pairs. These counts deliberately omit geometric and demand filters. A violation of the majorant can be harmless after pricing feasible donors. This refines the tests at fourteen and fifteen to small boundary cases without asserting that such sources exist.

## 6. A checkable replacement for trusting a growth program

**[SOURCE]** [Anders et al., *Documentation of VeriPB and CakePB for the PB Competition 2026*, 22 June 2026, §6.2 and Fig. 2, pp. 32–33](https://jakobnordstrom.se/docs/publications/DocumentationVeriPBandCakePBforPBcompetition2026.pdf#page=32) give a HOL4-verified guarantee for the CakePB CNF checker. Subject to their execution and file-system assumptions, the success output certifies unsatisfiability of the parsed DIMACS CNF. The reduction from incidence questions to clauses still needs checking.

**[LEAD]** For each remaining $m$ use $m$ labelled sets on $m+5$ points, impose row size five, full union and pair intersection at most three. For every subset of at least two rows require span at least its size plus five by exact Boolean OR and cardinality gates. Choose a first angle and compute its component by at most $\binom m2$ rounds of Boolean reachability on the angle graph. Require every row represented. For each $(E,z)$ encode by equivalences the geometric absence, existence of a tight short subset through that root angle and point, and absence of an independent tight subset through the root and point. Count these bits as $R$ and the reachable angles as $A$. Reject a size via a checked refutation of strict violation of §5.4 after clearing denominators and splitting the finitely many price cases. One-sided request implications could let a solver suppress valid credits. Fixing the first two blocks to $01234,01256$ uses relabelling only. No unproved symmetry-breaking constraints are required.

Alternatively produce a finite directed acyclic graph of labelled prefixes. For every uncovered old four-set, a checker independently reconstructs the child with a canonical next fresh point and tests its attachment. Supply an explicit point and block permutation to a listed child representative for **each** admissible extension. Check all terminal inequalities or verify a rational pruning certificate per leaf. In [the joint insertion test](../../ramsey/sixteen-five.md) the two affine bounds in the cross count may be combined with any rational weight $\alpha\in[0,1]$ before taking the top list. The correct score is a pointwise upper bound $[\alpha a_0+(1-\alpha)b_0]+(1+\alpha)Gx$ from §3 there. For each linear price segment maximize the resulting weighted gain plus request loss as a single list using [the two-hit rule](../../ramsey/birth-labels.md). For nonlinear segments one can use any global affine majorant of the price sum, or certify the segment constraints. Checking a supplied weight only requires exact sorting and arithmetic. This route certifies coverage of the search without trusting its isomorphism test. No certificates were generated and no checker was installed.

**Audit priorities.** Verify the whole-closure saving, the Pasch-plus-pair exclusion and the four residual inequalities independently. Recheck the older search proofs before using the conditional consequence. The seven-block ratio $36/43$ already precludes a component-only rate of $5/6$. The new path construction blocks a per-time simplification even where that seven-block issue is avoided.

**Log scope.** Incorporates [Ramsey 1495](../../ramsey/progress.md). Its [finite gap estimate](../../ramsey/depth-gap.md) has exponent zero at $(4,5)$ and does not provide the exact tests in §5.5. See the [handover](HANDOVER.md) for the joint cutoffs.
