# Independent signs between many lists drawn from page keys

[PROOF, provisional, 2027-01-01 UTC] This combines the hereditary estimate of [short triangle parity §2](../short-triangle-parity.md), the raw four-corner comparison of [transported overlap §2](../transported-overlap.md) and the two-shift experiment of [short triangle reversal](../short-triangle-reversal.md). We give a joint conditional statement and a consequence at a typical actual base entry. The final sparsity conclusion uses a separate upper bound on the number of genuine witnesses.

## 1. Hypotheses and the law

Use a partial Latin table on three $n$-sets with $\Delta=(1/2-d)_+$, and put
$$
     v=\Delta+S_0+S_1,\qquad u=S_2+S_*,\qquad \rho=\sqrt v+u .
$$
Here $S_*$ is the **shifted puncture**, distinct from the genuine hit weight $H_*$ of [shared pin](shared-pin.md). Assume $\rho=o(1)$. This applies, in particular, at $d\ge1/2-o(1)$ and $K=o(n)$ if every fixed spherical diagram with fewer than seventeen slots in [clock diagrams](clock-diagrams.md) has $o(1)$ normalized missing-target count. Indeed the four sampling tests have lengths $9,11,13,15$. They use a split cube attached to an entry, up to two simultaneous matching transports along the attachment, or a split cube attached to a punctured cube. Each additional transport replaces an edge by two slots joined on the matching and one other edge, keeping the pairing spherical. All choices of the raw free letters count assignments with denominator $n^{(l+3)/2}$ and actual targets cost $O(K/n)$ by [pin logarithm (3)](../pin-logarithm.md).

Take independent uniform keys on prescribed parts, possibly several keys on a part. For key $D$ write $\lambda_D$ for its raw page law, $b_D$ for its mass. Given the keys, sample an independent list at each key, with independent draws in the list from $\sigma_D=\lambda_D/b_D$ on positive masses. Designate its first draw as the anchor and call the other draws additional letters. For zero mass use any probability law. Let $f(x,y)=2F(x,y)-1$ on a shadow, with the other parts treated identically. Compare only lists on **different** parts.

The local inputs we use are
$$
 \begin{split}
   w&=\max_U\mathbb E_{x\in U}|d_x-1/2|\ll v,\\
   \mathbb E(b_D-1/16)^2&\ll\sqrt v,\qquad
   \Pr(b_D<1/32)\ll\sqrt v,\qquad
   \eta\ll\rho .
 \end{split}                                                     \tag{1}
$$
The first is [transported degree (1)](../transported-degree.md), the second is [letter pages (4)](../letter-pages.md), and the last bound is on the raw negative four-corner mass in each orientation by [transported overlap §2](../transported-overlap.md). The single-draw raw marginal is at most uniform. Discarding keys of mass less than $1/32$ and using $\sigma_D$ on the rest multiplies a nonnegative estimate on any fixed number $s$ of draws by at most $32^s$. No estimate below pays this price for the entire array.

## 2. A joint conditional law

Keep the actual keys and anchors. On the block between lists $D,E$ the anchor sign is $f(x_D,x_E)$. For every additional letter $a$ of $D$ use a fresh independent fair sign $\epsilon_{a,E}$ for each opposite key group $E$. Use $\epsilon_{x_D,E}=1$ for the anchor. All these random signs are independent of the original keys and anchors. The comparison array on the two lists is
$$
                f(x_D,x_E)\epsilon_{a,E}\epsilon_{b,D}.             \tag{2}
$$
We compare the **signs** at the sampled positions. We do not retain the identities of the additional letters in the independent model.

Write $k$ for the number of lists, $k_D$ for the number opposite $D$, $r_D$ for its number of additional letters. Write $D\sim E$ for opposite lists and use unordered pairs in sums. The expectation over the keys and anchors of the conditional total variation distance between the array of actual signs and (2) is
$$
       O\left(k\sqrt v+
              \sum_D r_D\sqrt{2^{k_D}v}
              +\rho\sum_{D\sim E}r_D r_E\right).                   \tag{3}
$$
For the array of just anchor signs the mean conditional total variation distance given the keys from independent fair signs is at most
$$
                 O\left(k\sqrt v+\sum_D\sqrt{2^{k_D}v}\right).      \tag{4}
$$
In particular all fixed arrays have the indicated limit. The simultaneous assertion concerns each ordering, without imposing any relation on different keys that happen to have a shared physical vertex.

**Proof.** Call a key good if $b_D\ge1/32$. For any weight $a(x)\in[-1,1]$ the raw signed degree bound gives
$$
 \mathbb E_D\sup_a\mathbb E_y
     \left|\sum_x a(x)\lambda_D(x) f(x,y)\right|^2
                 \le 16(S_0+w).                                  \tag{5}
$$
Indeed use the two nonnegative parts of $a\lambda_D$, dominated by $\lambda_D$, in [transported degree (2)](../transported-degree.md). The pointwise bound on a nonnegative part uses only the full one-shift success and $\sum_x\lambda_D(x)|d_x-1/2|$ before averaging over the key. Thus the supremum is permitted inside the outer expectation.

For one additional letter of $D$, test its signs against all opposite anchors. For any nonempty subset of anchors, the conditional moment is a weighted degree as in (5), using as $a$ the product of the other anchor signs on that subset. Retain one anchor as the $y$ in (5). This anchor is independent of $D$ and the other anchors before conditioning. With the good-key indicator its marginal is bounded by $32$ times uniform. Hence the mean square of the conditional moment on all good keys is $O(v)$, independently of the size of the subset. Multiplying each answer by its anchor baseline sign has no effect on this estimate. By expanding the squared density relative to uniform on the binary cube in the orthogonal parity basis, the mean total variation distance for this one vector is $O(\sqrt{2^{k_D}v})$. Conditional on keys and anchors the additional letters are independent. The sum of their individual errors controls their product law.

For each pair of additional letters on different parts, the fourth sign is determined by the two anchor comparisons and the anchor sign except on a negative four-corner event. Its total error on good keys is at most $32^4\eta$ by (1). A union bound and the bad-key probability give (3). For (4) expose anchor vertices in any fixed order, comparing signs only to earlier opposite anchors. The same moment bound applies at each step. A sequential coupling needs only the error averaged under the original earlier draws: assign the fresh comparison vector a uniform reference conditional law at every history, then sample the actual vertex conditionally on its true vector. This gives independent reference vectors conditional on the keys and proves (4).

## 3. The seventeen-slot mass, including a rooted limit

Take independent keys $D,E$ on $X,Y$, anchors $x,y$ and their first additional letters $s,t$ respectively. For an occupied $(x,y)$ write $z$ for its owner. In the following equations a test involving $z$ is imposed only on an occupied base. Except on probability $o(1)$,
$$
      G(s,z)=1-F(s,y),\qquad H(t,z)=1-F(x,t)                       \tag{6}
$$
there. To see the first identity on the raw measure the probability of two ones costs $S_0$. The signed mass of $F(s,y)+G(s,z)-1$ on the base, using uniform $y$ before restrictions, is at least $-w$ by [transported degree (2)](../transported-degree.md) with equal arguments. Thus the equality error has mass at most $2S_0+w$. Dropping the independent $Y$ law by marginal domination and using the good-key conversion proves the assertion. Exchange the parts for the second equality.

Consequently, conditional on the two keys and both anchors, the probability of three owners at $(s,t,z)$ equals $1/4+o_{L^1}(1)$ on the occupied base. In (2) both alternative signs relative to the anchor must be negative and this suffices. The two crosses $F(s,y),F(x,t)$ then vanish. With $K=o(n)$ the target itself is actual with probability $o(1)$ in the original average, as checked below. Thus the missing-target probability has the same limit. These statements on the base use an indicator of occupancy multiplying the absolute error.

In the original ordered double-split-cube diagram the normalization is $n^{10}$, with the two keys and four page starts free. Each key supplies a factor $b_D^2$ or $b_E^2$. The base is occupied with probability $1/2+o(1)$ by (4). Therefore, at $K=o(n)$,
$$
                   p_{17}=2^{-19}+o(1) .                          \tag{7}
$$
In fact let $L(x,y)$ be the number of successful assignments at a prescribed actual base entry, in this ordering. Then
$$
         \mathbb E_{x,y}F(x,y)\big|L(x,y)/n^8-2^{-18}\big|=o(1).   \tag{8}
$$
To justify the stronger assertion, multiply the conditional $L^1$ estimate by any signed test of the base of absolute value at most one. Under the raw double draws its projected base measure before occupancy has density $w_X(x)w_Y(y)$ relative to uniform, with $w_X(x)=n\mathbb E_D b_D\lambda_D(x)$. By (1) its $L^1$ distance to $a_x/16$ is at most $\mathbb E_D b_D|b_D-1/16|=o(1)$, where $a_x=n\mathbb E_D\lambda_D(x)$. Here $a_x\to 1/16$ in uniform $L^1$ by [transported degree (3)](../transported-degree.md), and the same holds on $Y$. The unnormalized probability per assignment is $n^{-10}$. Taking the sign of the desired error proves (8).

For the actual-target error let $A,B$ be the raw substochastic pair matrices on the two parts ($A/n,B/n$ the two pair measures). At a fixed $z$ restrict $A,B$ to the rows and columns of its matching, respectively, indexed by the same matched entries. Write these restrictions as $A_z,B_z$. The total actual-target mass in the raw experiment is
$$
                 n^{-2}\sum_z\operatorname{tr}(A_z B_z)
                 \ \le\ \sqrt{r_X r_Y}/n\le K/n ,
$$
by Cauchy, with $r_X=\sum A^2$ and $r_Y=\sum B^2$ entrywise. This proves the claimed error, also in the normalized experiment after good-key conversion.

## 4. Two lists on almost every actual matching

[PROOF, provisional] Keep the hypotheses of §1, assume $K=o(n)$, put $r=\min(r_X,r_Y)$ for the chosen two directions, and suppose
$$
                              rN=o(n^3)                           \tag{9}
$$
where $N$ counts unordered distinct four-entry sets on at most seven vertices. The exact free case satisfies (9). The condition is stronger than vanishing cubic count when $r$ grows.

For a base entry $(x,y,z)$ and endpoints in the matching of $z$, denote the entries by $(s,p_s,z)$ and $(u_t,t,z)$. Define lists
$$
 \begin{split}
 \mathcal S&=\{s:G(s,z)=1,\ F(s,y)=F(x,p_s)=0\},\\
 \mathcal T&=\{t:H(t,z)=1,\ F(x,t)=F(u_t,y)=0\}.
 \end{split}
$$
We will retain sublists of these. Write $R_x=n\sum_s A(x,s)^2,\ R_y=n\sum_t B(y,t)^2$, of uniform means $r_X,r_Y$. For all but $o(n^2)$ actual bases there are subsets $S\subset\mathcal S$ and $T'\subset\mathcal T$ with
$$
                 |S|\gg n/R_x,\qquad |T'|\gg n/R_y               \tag{10}
$$
such that on a $1-o(1)$ fraction of $S\times T'$ the following all hold:

1. $F(s,t)=1$ with actual owner $w=w_{st}\ne z$.
2. The meeting triple $(s,t,z)$ has missing tip pairs
$$
                   F(u_t,p_s)=G(u_t,w)=H(p_s,w)=0 .                \tag{11}
$$
3. The second meeting triple $(x,y,w)$ also has three actual owners, and all three pairs of its tips are missing.

Here the two meeting triples have the double-split-cube certificates using the very same two branches with opposite orientations. The bounds in (10) can be required to tend to infinity outside the exceptional bases. In particular for each fixed $\epsilon>0$ the two sizes can be required to be $\gg_\epsilon n/r_X,n/r_Y$ outside at most $\epsilon n^2$ bases. The action on a whole rectangle of physical letters is important. Individually chosen triangles at unconnected bases would not imply it.

**Proof.** Use the raw pair laws before conditioning on an occupied base. In the $A$ row above $x$, the mass $\sum_{s\in\mathcal S}A(x,s)$ tends to $1/512$ in mean absolute error on actual bases. Indeed the full row mass tends to $1/256$ by §3. Also
$$
  \mathbb E_{x,y}\left|\sum_s A(x,s) f(s,y)\right|
       \le \mathbb E_{D,y} b_D \left|\sum_s\lambda_D(s) f(s,y)\right|
       =o(1)
$$
by (5). The change on insisting $G(s,z)=1$ when $F(s,y)=0$ costs $o(1)$ by (6). The further loss $F(x,p_s)=1$ costs at most $S_0$ by exchanging the two endpoints and using $z$ as the pivot in the uniform denominator. The same proof applies to $\mathcal T$.

In the product measure on the two lists the failure of $F(s,t)=1$ costs $o(1)$ by the negative four-corner estimate. The $w=z$ case costs $O(K/n)$ by §3. When $w$ exists, the absence of either $G(x,w)$ or $H(y,w)$ has mass $o(1)$ by (6) on exchanging $x,s$ and $y,t$ simultaneously. Both crosses remain absent under this exchange.

For the tip-pair assertions the projected raw mass at a fixed $(s,t,z)$ is
$$
                 n^{-2}\sum_{x,y:(x,y,z)\in T} A(x,s) B(y,t)
$$
before restrictions. Its squared sum over all targets is at most $r/n^3$. Indeed at each $z$ the inner matrix is $A^\top M_z B$ for the partial matching $M_z$, and its Frobenius norm is at most the smaller of those of $A,B$ by the contraction bounds. The projected measure at $(x,y,w)$ satisfies the same estimate by symmetry. A missing triple with all three owners is a loose triangle. If any two of its three tips are paired, those owners together with the additional entry give a genuine four-set. At most four meeting triples can be charged to each four-set, by choosing its three owners. Hence the total failure of the two tip tests is at most $4\sqrt{rN/n^3}$ by Cauchy. This proves an $o(1)$ bound for the mean weighted error on bases. In particular it uses the smaller squared Frobenius parameter, without a cutoff at the maximum diagonal.

It remains to pass from weights to sets. Outside $o(n^2)$ bases, both masses exceed $1/1024$, the weighted joint error is $o(1)$ and $R_x,R_y=o(n)$ by (1), (6), the estimates above and $r_X,r_Y\le K$. Delete from $\mathcal S$ weights over $4096 R_x/n$, losing at most $1/4096$ by the square sum, and do the same on the other side. Select each remaining letter independently with probability its weight divided by the cutoff. The expected sizes are of orders $n/R_x,n/R_y$ and tend to infinity. The expected number of bad pairs is $o(1)$ times the product of those means. Chebyshev and Markov yield (10) and the desired error fraction, with every selected weight positive. The assertion for a prescribed exceptional fraction follows by Markov on $R_x,R_y$.

## 5. A version with the same keys throughout

The previous lists need not come from one pair of keys. There is a second version at a possibly smaller scale. With $K=o(n)$ and (9), for each fixed $\epsilon>0$ all but at most $\epsilon n^2$ actual bases admit two single keys $D,E$ and subsets of their physical output supports such that the two sizes are $\gg_\epsilon n/K$, (11) and all the conclusions 1–3 hold on a $1-o(1)$ fraction of the product, and
$$
    \frac1{|S|^2}\sum_{s,s'\in S} F(s,p_{s'})
       +\frac1{|T'|^2}\sum_{t,t'\in T'} F(u_t,t')=o(1).           \tag{12}
$$
All entries above $S$ and $T'$ share the base label $z$. In the order of the single base, the $S$ matches, then the $T'$ matches, the shadow on matched rows and columns therefore has its diagonal occupied and just the $S$-by-$T'$ off-diagonal block dense, with the errors measured within each individual block. This last assertion concerns the restricted matching only.

For the proof draw $D,E$ and the anchors as in §2. The projection of this experiment on the two anchors is within $o(1)$ in total variation of uniform, by $b_D\to1/16$ in $L^1$ and $a_x\to1/16$ in $L^1$ (compare a normalized draw to $16\lambda_D$). On the occupied base the conditional masses of $\mathcal S,\mathcal T$ tend to $1/2$ in $L^1$ by (3), (6) and the exchanged one-shift errors of §4. The conditional weighted failure from 1–3 tends to zero by the preceding estimates, converted on good keys.

For (12) take two additional draws $s,s'$ at $D$. Given $(D,x,s,s')$, the independent anchor $y$ at a good key has averaged marginal dominated by $32$ times uniform. At fixed $x$, its image $z$ on the actual base is therefore dominated by the same upper bound by injectivity. Requiring $(s',p_{s'},z)$ and both $G(s,z)=F(s,p_{s'})=1$ is precisely a one-shift success in this larger measure. Drop the unused anchor restriction on $x$ and pass to raw weights on $s,s'$, at total cost bounded by $32^3 S_0$. This tends to zero. The same argument applies on the other side.

Finally $\mathbb E_D n\sum_s\lambda_D(s)^2=K$. After an exceptional probability as small as desired, the normalized conditional lists have $n$ times their square sums $O_\epsilon(K)$. Project to the anchors and retain a good key pair witnessing all these conclusions at each remaining occupied base. Apply the same independent selection as in §4 using a sufficiently large multiple of $K/n$ as cutoff. For the new diagonal terms in (12), the number of selected diagonal pairs equals the list size, which is negligible against its square. If a match occurs on both lists, randomly partition the matches into two sides and keep only those on the indicated side of each list. With positive probability both sizes retain at least a third of their order and the error fractions increase by only a constant factor. The same separation can be applied in §4. This proves (12).

For any fixed $a,b$ we can therefore find an exact restricted matching of this form with $a$ and $b$ off-base letters and no exceptions on distinct pairs, by sampling without replacement from the two lists. The $ab$ labels $w_{st}$ can also be taken distinct: different cells sharing one coordinate have distinct labels, and for disjoint cells any fourth coordinate is determined by the other three and label equality, at probability $o(1)$. The matches across the two lists can be made distinct by the $w=z$ exclusion and Latin uniqueness. The base is already separate by the list definitions. These finite conclusions do not force a fourth entry. In particular (9) is an extra hypothesis for the list shape, and no universal lower bound on $N$ is deduced here.

## 6. Repetitions of an induced target force actual crosses

[PROOF, provisional, priority independent review] A direct two-copy argument gives a quantitative improvement for the number of **different** targets. It uses independent four-corner tests before imposing the common label. In this section $A,B$ may be any symmetric nonnegative substochastic matrices. Write $r_X=\operatorname{tr}A^2$, $r_Y=\operatorname{tr}B^2$, $r=\min(r_X,r_Y)$, $R=\max(r_X,r_Y)$, and
$$
 \eta(A,B)=n^{-2}\sum_{x,s,y,t} A(x,s)B(y,t)
          1_{\{f(x,y)f(s,y)f(x,t)f(s,t)=-1\}} .
$$
Let $q$ count ordered pairs of **distinct** actual entries $(x,y,z),(x',y',z)$ with $F(x',y)=F(x,y')=1$. Then $q\le 12N$ since the two crosses give two more entries and the ordered base entries determine them.

Fix $L>0$. Delete individual weights above $Lr_X/n$ in $A$, and above $Lr_Y/n$ in $B$, giving $A',B'$ without rescaling. This costs at most $2/L$ in the experiment with weights $n^{-2}A(x,s)B(y,t)$, by the square sums and substochasticity. At zero square sum the corresponding matrix is zero. Retain any submeasure on actual bases satisfying
$$
                     F(s,y)=F(x,t)=0.
$$
Write $m(s,t,z)$ for its projection from weights $n^{-2}A'(x,s)B'(y,t)$. There is no need yet to require a missing target or any owner. Then
$$
 \boxed{\quad n^3\sum_{s,t,z}m(s,t,z)^2
 \le \min\left\{r,\ 4Lr\,\eta(A,B)
        +L^2 r_Xr_Y\frac{q+|T|}{n^3}\right\} .\quad}              \tag{13}
$$
In the second bound one may use the smaller of $2Lr_Y\eta(A^2,B)$ and $2Lr_X\eta(A,B^2)$ in place of $4Lr\eta(A,B)$.

**Proof.** The first bound is the projection estimate of §4. For the second, expand the left side over pairs of actual bases $(x,y,z),(x',y',z)$ at the same target. The summands are bounded by
$$
          n^{-1} A'(x,s)A'(x',s)B'(y,t)B'(y',t).
$$
If $F(x',y)=0$, then the rectangle on $x,x'$ and $y,t$ is negative. Its other three values are $1,0,0$ since **both** bases have the absent cross through the very same $t$. Bound $B'(y',t)$ by $Lr_Y/n$. Given $x,y,x'$, both $z$ and $y'$ are determined whenever they exist. Drop the second matching requirement, sum over $s$ at cost $A^2(x,x')$, and restore $B(y,t)$. The contribution is at most $Lr_Y\eta(A^2,B)$. Interchange the two bases to pay for $F(x,y')=0$. Alternatively interchange $X,Y$ throughout using the common $s$ to get the other bound. The two unit rectangles along a two-step path multiply to the outer rectangle. If the latter is negative, one unit is negative. Dropping the extra step by a row or column sum proves $\eta(A^2,B),\eta(A,B^2)\le2\eta(A,B)$ as in [transported fourth (3)](../transported-fourth.md).

The remaining ordered base pairs number at most $q+|T|$, including the diagonal. For each of them sum the two row factors over $s$ at cost at most $Lr_X/n$, and the column factors over $t$ at cost at most $Lr_Y/n$. This proves (13). The argument would fail for two bases without the absent-cross restrictions. It does not impose any independence on the pair of bases after their targets coincide.

## 7. More distinct targets at exact length after one deletion

Return to raw pages with $K=o(n)$ and $\rho=o(1)$ as in §§1–3. In the original table there are
$$
 \boxed{\qquad
   \gg \frac{n^3}{r\min\{1,\ \eta(A,B)+R/n+Rq/n^3\}}
 \qquad}                                                         \tag{14}
$$
distinct missing triples with three owners and at least a constant times $n^7$ injective ordered certificates of length seventeen each. The two unpinned costs (integral incidence and conjugated cyclic word) are at most seventeen. For every fixed $\epsilon>0$ the same conclusion holds, with constants depending on $\epsilon$, at **both minimum costs exactly seventeen** in one subtable obtained by deleting at most $\epsilon n^2$ entries. One can retain $\gg_\epsilon n$ vertex-disjoint loose triangles among these targets, with the degree guarantees of [letter exact §1](../letter-exact.md). Each conclusion is for a prescribed pair of axes. We have $r_X,r_Y\gg 1$ by the mass limits and Cauchy.

In particular, at $rN=o(n^3)$ the count in (14) is $\omega(n^3/R)$, since the denominator divided by $R$ is at most $(r/R)\eta+r/n+12rN/n^3=o(1)$. At $RN=o(n^3)$ it is $\omega(n^3/r)$. Choosing the two axes with the smallest square sums permits the median for $R$. These gains are relative to the inverse square-sum scales, not a constant fraction of $n^3$ in general. One may replace $q$ by the actual ordered hit count in just the pivot orientation used here, as already displayed.

**Proof.** The raw induced mass tends to $2^{-19}$ by §3. Choose $L=2^{24}$ in (13), leaving mass bounded below. We check the extra injectivity conditions for the finite pattern of [letter exact §2](../letter-exact.md). Each branch consists of a split cube with thirteen names. The two independent branches use the names $x,s$ and $y,t$ respectively. Each branch has total denominator $n^5$. Its internal coincidence loss is $O((K+1)/n)$ by [eight count §3](../eight-count.md). Any fixed name on a branch has mass at most $1/n$ at a prescribed value, since its own page is a rectangle with four free inputs, a fixed name costs one choice by Latin uniqueness, and its partner page has at most $n$ choices at the same key. Thus cross-branch name collisions cost $O(1/n)$.

The remaining four names are $z,p_s,u_t,w$ in the notation of §4. The owner conditions and the absent crosses force their required separations among the base and the three owners, including $w\ne z$ since the target is missing. For a prescribed $z$ or $w$ supplied by one branch, the other branch has one endpoint determined, costing at most $1/n$ after fixing the first branch. If $p_s$ is prescribed by the $X$ branch then $s,p_s$ determine $z$, hence $x,z$ determine $y$, with the same bound. If it is prescribed by the $Y$ branch, fix that branch. Each $x$ gives at most one $z$ and hence one $s$. Under the capped first branch this costs at most $Lr_X/n$ in total, since its mass at an endpoint pair is $A'(x,s)/n$. Interchange sides for $u_t$. All the excluded mass is $o(1)$.

For the cost assertion, the three extra owner names $w,p_s,u_t$ each occur on just one owner. In the finite pattern their coefficients in an integral proof force all three owner coefficients to vanish. Consequently the base coefficient must be one. On each split cube the internal names force alternating coefficients of unit magnitude, since its internal adjacency graph is connected bipartite and the endpoints must transport one unit. This costs $1+8+8=17$. The word upper bound uses the two split-cube comparisons to substitute at the base. Abelianization gives the lower bound for words. To enforce the finite lower bounds in the subtable use the independent name labelling in [letter exact §3](../letter-exact.md) on this same injective list. Each of the thirty names on its own part has a fixed small probability per vertex, with all remaining probability blank. Retain all-blank entries and the entries mapping to the pattern. Blanks map to zero or the identity, so every proof projects to a proof on the pattern. The expected retained prescribed mass is a fixed positive fraction of the original by injectivity. Boundedness gives a fixed positive chance of retaining at least half that expectation, simultaneously with the high-probability degree and deletion bounds there.

In either table discard targets with fewer than $c n^7$ retained injective ordered assignments. Each assignment weighs $n^{-10}$ and the owners are uniquely determined, so the loss is at most $c$ over all targets. Choose $c$ sufficiently small. Apply Cauchy to the remaining positive mass using (13), which is monotone under restriction of the weights. This proves (14). Finally each pair among $s,t,z$ has mass at most $1/n^2$ by the row and column sums and the matching through $z$. Each root or tip therefore has mass at most $1/n$, and choosing a loose triangle excludes at most $36/n$ mass. This proves the disjoint conclusion. The cost lower bounds are only asserted after deletion. Neither the disjoint family nor the cost lower bounds imply a fourth entry in the original table.

## 8. Finite checks

[DATA] [Integer checker](check_page_blocks.py) verifies the unrestricted matching projection identities, pair marginal bounds, power comparisons and the two separate charges in (13) on 544 tables, 3,264 matrix pairs and 9,792 cap choices. It uses both actual page weights and the independent uniform transition. There were 2,040 nontrivial trims and 516 instances with nonzero negative-corner charge. It does not test the asymptotic conditional convergence.
