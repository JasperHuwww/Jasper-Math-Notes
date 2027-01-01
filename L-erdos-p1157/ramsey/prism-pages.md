# Two-tip pages and short binary certificates at actual loose triangles

[PROOF mod triangle removal and the stated local inputs, provisional, priority independent review] We apply the two-law argument of [short triangles §2](../short-triangles.md) to a different comparison. It has six slots as in [binary six §1](../binary-six.md). Its endpoint square sum is bounded by the ordinary cube statistic without the square-root loss from the prism count alone. We work over the field of two elements here.

## 1. Statement

Let $T$ be a partial Latin table with parts of size $n$, $d=|T|/n^2$, and $K=\mathcal N/n^4$ the ordinary ordered cube statistic including repetitions. The **binary cost** of a triple is the minimum number of entries whose incidence vectors sum to its incidence vector modulo two, with infinity allowed. For the two parts prescribed as shift axes let $R$ be the larger of the two squared Frobenius norms in (2) below. Suppose
$$
          \liminf [d^2(1-d)^2-d(1-2d)]>0,\qquad R=o(n).             \tag{1}
$$
In particular $d\ge .43016$ and $K=o(n)$ suffice. There is one common $l\in\{7,13\}$ such that $\gg n^3/R$ distinct missing targets have three actual pair owners and each has $\gg n^{(l-3)/2}$ ordered injective binary certificates of length $l$. A subfamily of $\gg n$ targets has vertex-disjoint six-point loose triangles.

For any fixed $\epsilon>0$ the same conclusion holds, with constants allowed to depend also on $\epsilon$, at **minimum binary cost exactly $l$** in one subtable obtained by deleting at most $\epsilon n^2$ entries. Each of these targets then has **infinite integral and word costs** in that same subtable. We do not infer any upper bound on the integral cost there. In the original table the assertion is just the binary upper bound with its certificate supply. The two orientations of a single shift are allowed in the alternative.

## 2. A reshaping estimate

Write $T$ also for the indicator. On $X$ the key is $(b,c)\in Y\times Z$, and the page at $x$ is
$$
           (x,j,u),\qquad (a,b,u),\qquad(a,j,c).
$$
Its multiplicity is $M_{x,(b,c)}=\sum_{a,j,u}T(x,j,u)T(a,b,u)T(a,j,c)$. The three slots sum modulo two to the triple at the tips $(x,b,c)$. At a fixed key there are at most $n$ pages by choosing $a$. Given $x$ there are at most $n^2$ by choosing $j,a$. Two pages at one key give a binary difference of the two outputs. Call this split prism the branch. With $J=MM^\top$ and $A=J/n^3$,
$$
        \boxed{\quad r_X=\operatorname{tr}A^2
               =n^{-6}\|J\|_F^2\le K .\quad}                       \tag{2}
$$
Indeed $A$ is symmetric positive semidefinite and substochastic. Put $D_{x,(j,u)}=T(x,j,u)$, whose operator norm is at most $\sqrt n$ by disjoint row supports. Write $J=D C D^\top$ with
$$
 C_{(j,u),(j',u')}=\sum_{a,a'}\left(\sum_b T(a,b,u)T(a',b,u')\right)
                             \left(\sum_c T(a,j,c)T(a',j',c)\right).
$$
On regrouping the four indices of $C$ into $(j,j')$ and $(u,u')$, its entries form $L^\top V$ from [prism overlap §1](../prism-overlap.md), with $X$ the label part. The Frobenius norm is unchanged. For clarity $L_{(a,a'),(j,j')}$ is the second bracket, and $V_{(a,a'),(u,u')}$ the first. Then
$$
   \|C\|_F^2=\langle LL^\top,VV^\top\rangle
             \le\|LL^\top\|_F\|VV^\top\|_F=\mathcal N .
$$
Each squared norm at the right counts pairs of rectangles with identical ordered corner entries, using respectively the two ways of pairing equal outputs or equal inputs along two row pairs. This also follows by expanding the two bracket products. Multiplication on the two sides by $D,D^\top$ gives $\|J\|_F^2\le n^2\mathcal N$ as claimed. The trace bound by itself is only $\operatorname{tr}A\le\sqrt{nr_X}$. All these steps allow repeated coordinates.

## 3. Uniform marginals before trimming

Here are details of the change to the proof of [short triangles §§3–4](../short-triangles.md). Let $h_x=\sum_{b,c}M_{x,(b,c)}$. For each fixed $\xi>0$, some $\gamma>0$ makes the entries incident to $h_x<\gamma n^2$ number at most $\xi n^2$ for all large $n$. Otherwise the subtable on those rows has at least $\xi n^2$ edge-disjoint triangles in its tripartite pair shadow. By the [graph removal lemma applied to triangles](https://arxiv.org/abs/1006.1300) it contains $\gg_\xi n^3$ shadow triangles. Each triangle on $(a,j,u)$ gives a page by taking the actual owners of the three pairs, with $x$ in the low rows. These pages number at most $\gamma n^3$, a contradiction for sufficiently small $\gamma$. This also shows $r_X\gg1$ in the range (1), by Cauchy first on the $n^2$ keys in $\sum J$ and then on the $n^2$ endpoint pairs. Apply the same arguments on $Y$.

Take a uniform $x$, choosing a uniform page there if the row is high, a private key otherwise. Given its key choose an independent copy of the output and page from this conditional law. The two outputs are thus iid given the key with uniform unconditional single marginals. Use independent copies on $X$ and $Y$. For the occupied base $(x,y,z)$ let $s,t$ be the other outputs. The three tests are
* $F(s,y)G(s,z)=1$,
* $F(x,t)H(t,z)=1$,
* $F(s,y)=F(x,t)=0$ and $F(s,t)G(s,z)H(t,z)=1$,

where $F,G,H$ are the respective shadows on $XY,XZ,YZ$. The probabilities include base occupancy. The sum of half the first two probabilities and the full third is at least the expression in (1), by [short triangles (7a)](../short-triangles.md). The hypotheses just verified are exactly the exchangeable independent-mixture hypotheses there. In a one-shift test integrate out the entire unused comparison first, keeping the uniform base coordinate.

On a used axis discard private keys and nonprivate keys of probability below $\tau/n^2$. The lost mass per test and axis is at most $\xi+\tau$. Each ordered pair of pages at a surviving key $k$ has mass
$$
           1/(n^2 h_x h_s\Pr(k))\le C/n^4,\qquad C=1/(\gamma^2\tau).
$$
Discard endpoint pairs with $A(x,s)>Lr_X/n$, losing at most
$C\sum_{\rm discarded}A(x,s)/n\le C/L$. Thus each remaining pair has mass at most $CLr_X/n^2$. Choose $\xi,\tau$ small and then $L$ large for the margin in (1). Perform these deletions after the untrimmed probability inequality. A positive constant mass remains in one test. No new marginal uniformity is asserted.

## 4. Physical certificates and both kinds of costs

In a one-shift test the target is $(s,y,z)$ or $(x,t,z)$. In the third it is $(s,t,z)$. Their atom masses are $O(R/n^3)$ since the base matching at $z$ is injective, and the unused coordinate or the other branch endpoint has marginal dominated by uniform. For instance in the third test bound the $(x,s)$ mass by its cap and sum the $(y,t)$ mass over the matching. Actual targets cost $O(R/n)=o(1)$. Each pair of target vertices has mass at most $1/n^2$ by the same matching and the two marginal bounds. The single-shift branch and additional free letter have weight $O(n^{-5})$ per diagram. Two branches give $O(n^{-8})$ per diagram. Adding the base to the branch or branches gives a certificate because the shifted endpoints cancel in the binary sum.

We detail the injectivity costs. A page is described by $(a,j,u)$, with its outputs $x,b,c$ given by pairs of these. Degeneracy in a page forces all three entries equal, costing at most $n^2$ pages before choosing their partners in at most $n$ ways. For two pages at common $b,c$, equality of their $a$'s, $j$'s or $u$'s forces them identical. Equal outputs cost $O(R/n)$ under the endpoint cap. An equality of $x$ on the first with $a$ on the second fixes that entire page after the first, costing $O(n^3)$ branch choices. The reversed equality has the same cost. This leaves ten distinct names on each branch. Every prescribed name has mass $O(1/n)$ at any fixed value, by the three free inputs of its own page and at most $n$ partners. This controls all collisions between independent branches.

For one shift, fix the branch, then vary the uniform base coordinate $y$ at $x$. Its $z$ and the tips $p,w$ at $(s,p,z),(s,y,w)$ are injective in $y$, so avoiding the branch names costs $O(1/n)$. The missingness and the shifted endpoints ensure the other required separations. For two shifts the four extra names $z,p,u,w$ at the base and the three owners $(s,p,z),(u,t,z),(s,t,w)$ are handled as in [page blocks §7](page-blocks.md). In particular when $p$ is specified by the $Y$ branch, each $x$ admits at most one $s$, so this costs $O(R/n)$ by the endpoint cap. The two absent crosses keep the owner and base names separate. We retain positive mass with all required distinctness.

Use the finite patterns consisting of the indicated names and slots. Each split prism has connected internal adjacency graph, consisting of two triangles joined at the two shared tips. Each internal name occurs twice, so over the binary field all six coefficients are equal. The extra tips force the owner coefficients to be zero, apart from the base itself in a one-shift test. The base must have coefficient one, and each used comparison must carry one unit. This proves binary minimum $1+6$ or $1+6+6$. Over the integers the coefficients in each triangle would alternate around an odd cycle, forcing every branch coefficient to vanish. Hence no integral proof of the shifted target exists on the pattern, even with repeated slots and negative signs, and abelianization precludes a word proof as well.

For the simultaneous version use the name labelling of [letter exact §3](../letter-exact.md). Each assigned pattern name has a fixed small probability on its part, the remaining mass blank. Retain all-blank entries and those mapping to a pattern entry. The expected surviving prescribed mass on injective occurrences is a positive fixed fraction, and boundedness gives a fixed positive probability of retaining half that expectation. The total nonblank count is at most $\epsilon n$ with probability tending to one given sufficiently small name probabilities. Thus at most $\epsilon n^2$ entries are deleted. Collapsing blanks to zero sends any binary or integral proof on the subtable to one on the finite pattern, with binary cancellations allowed, proving the asserted lower bounds and impossibilities together.

Finally in either table discard targets with fewer than $c n^{(l-3)/2}$ retained certificates for sufficiently small $c$. The individual diagram bounds and $n^3$ possible targets give a loss $O(c)$. Each ordered certificate determines all extra owners by Latin uniqueness. The remaining atom bound implies the stated count, and a greedy deletion of at most $36/n$ mass per triangle gives the disjoint conclusion as in page blocks §7. This argument concerns binary certificates. It leaves the general integer analogue at thirteen open.

## 5. A seven-slot coefficient and a nine-slot alternative

For this section use all three shifts. Put
$$
 \lambda_{bc}(x)=M_{x,(b,c)}/n,\quad b_{bc}=\sum_x\lambda_{bc}(x),
 \quad a_x=n\mathbb E_{b,c}\lambda_{bc}(x)=h_x/n^2.
$$
Write $D=n^{-3}\sum_{x,b,c}M_{x,(b,c)}^2=\operatorname{tr}A$ and $R_*=\max_X r_X$. The trace is independent of the output axis since the three slots are the three owners of a triangle and changing the output axis just permutes its tips. Let $L=\log_2(2+D)$, $\Delta=(1/2-d)_+$, $w=\max_X\mathbb E_x|d_x-1/2|$ for normalized degrees $d_x$. Write $B_0(X)=\mathbb E_{b,c} S_X(\lambda_{bc})$ in the notation of [transported degree §1](../transported-degree.md), $B_0$ its maximum and $B_1$ the corresponding maximum after one independent matching transport. Thus the raw tests, including repeats, have lengths seven and nine. We have
$$
    w\ll \Delta+B_0+B_1,\qquad
    1\ll L(\Delta+B_0+B_1),\qquad 1\ll L(w+B_0(X)).                \tag{3}
$$
Under $N=o(n^3)$, $d\to1/2$, $D\to\infty$ and $wL\to0$, a more precise estimate on **each** axis is
$$
                 \liminf L B_0(X)\ge 1/128.                        \tag{4}
$$
This coefficient is for prism pages only. We do not claim it is sharp.

**Proof of (3).** The last inequality follows by the argument of [letter pages §2](../letter-pages.md), using $D$ for the mean squared-law parameter. If $w=o(1)$, the mean mass is bounded below by the shadow triangle count by removal as in §3. Hence a fixed positive fraction of keys have mass bounded below, $n\sum\lambda^2=O(D)$ and weighted mean absolute degree error $o(1)$. On these keys the entropy or the finite prediction estimate of [letter pin §§1–3](../letter-pin.md) gives mean disagreement $\gg1/L$. Its full expectation is at most $2B_0(X)+w$. If $w$ is bounded below the inequality is immediate.

We provide the changes needed for the degree bound because these keys may have zero mass on a positive proportion. On a sequence with $\Delta+B_0=o(1)$ the normalization of §3 gives mixtures with uniform marginals and mean success at most $\xi+\tau+B_0/(\gamma^2\tau)$ on each axis. Using the equal-argument signed degree identity [transported degree (2)](../transported-degree.md), Jensen bounds the global mean squared degree errors on the other parts by this expression plus $\Delta$. Let $n$ tend to infinity and then $\xi,\tau$ tend to zero to get $w=o(1)$. Restrict both draws of each law to an arbitrary subset of outputs. The same signed bound costs at most the uncut success plus $w$, yielding uniform cut convergence of all shadows to half by Jensen and Cauchy. It follows that
$$
               \mathbb E_x|a_x-1/8|=o(1).                         \tag{5}
$$
Indeed $a_x=n^{-2}\sum_{j,u} T(x,j,u)\sum_a F(a,j)G(a,u)$. The inner sum divided by $n$ is $1/4+o_{L^1}(1)$ over $j,u$. For each $u$ first average $F-1/2$ against the fixed $G(\cdot,u)$ and sum absolute values over $j$ by splitting signs in the cut bound. Use degree convergence for the remaining term. The matching entries through different $x$ use disjoint pairs, proving (5).

Now suppose $\Delta+B_0+B_1=o(w)$ with $w>0$. Transport the law from $Y$ to a maximizing part $X$ by a uniform $z$, obtaining $\mu$ of mass $p$ from an initial mass $b$. With $\delta_x=d_x-1/2$, for $\psi=\delta$ or $\delta_+$ the fresh letter gives
$$
 \mathbb E(p-b/2)^2\le B_0+w,\qquad
 \mathbb E\sum_x\mu(x)\psi(x)
      =\mathbb E_{x,y} F(x,y)a_y\psi(x)
      =\tfrac18\mathbb E_x d_x\psi(x)+o(w).
$$
The first estimate is the signed identity on the starting law. The second uses (5) with error at most $w\mathbb E_y|a_y-1/8|$. The signed expression is at least $-o(w)$ and the positive one at least $(w-\Delta)/32-o(w)$. Inserting $p/\max(p,\epsilon)$ costs $O(\epsilon^{1/3} w)$ for fixed small $\epsilon$. For $b<\epsilon^{1/3}$ use the independent letter before conditioning, paying at most $bw$ per starting law by injectivity. Otherwise $p<\epsilon$ has probability $O(w/\epsilon^{2/3})$ and the integrand is at most $\epsilon/2$ there.

For explicitness let $\mathcal L$ be the signed degree vector in the cited identity, $c=1/\max(p,\epsilon)$ and $\sigma=\mu 1_{\{\delta>0\}}$. The two equal-argument applications give $\mathbb E c\|\mathcal L\mu\|^2\le B_1/\epsilon+O(\epsilon^{1/3}w)+o(w)$ and $\mathbb E c\|\mathcal L\sigma\|^2\le B_1/\epsilon$. Thus the mixed application gives $\mathbb E cp\sum\mu(x)(\delta_x)_+\le B_1/\epsilon+o(w)$ by Cauchy for fixed $\epsilon$. This contradicts the positive lower bound after taking $\epsilon$ small. The middle inequality in (3) follows from the other two.

**Proof of (4).** The half-regime shadow cut estimate follows from [half cap §1](../half-cap.md), so $\mathbb E b_{bc}\to1/8$ by triangle counting. In fact
$$
                  b_{bc}=\tfrac14(1-H(b,c))+o_{L^1}(1).
$$
We have $b_{bc}\le n^{-1}\sum_a F(a,b)G(a,c)=1/4+o_{L^1}(1)$ by the preceding cut argument. The mass on $H=1$ is $o(1)$, since nondegenerate pages there consist of a loose triangle with two tips paired, charged to an actual four-set with bounded multiplicity, and the degenerate pages have mass at most $1/n$. The two total masses now give the assertion. In particular $\mathbb E b_{bc}^2\to1/32$.

On keys of mass at least a fixed $\epsilon>0$ discard $n\sum\lambda^2>DL$ and $\sum\lambda(x)|\delta_x|$ above a slowly vanishing multiple of $1/L$, with $o(1)$ loss by Markov. For their normalized laws the mutual information is at most $L+o(L)$ by [letter pin §1](../letter-pin.md) and the degree error is $o(1/L)$. Apply [letter entropy (2b)](../letter-entropy.md) as in its §6. Uniformly $L S_X(\lambda/b)\ge1/4-o(1)$, since a violating subsequence would have success and hence disagreement tending to zero. Multiplying by $b^2$, averaging and letting $\epsilon\downarrow0$ proves (4).

## 6. Counting the shorter certificates

If $\Delta L=o(1)$ and $DL=o(n)$, in the conclusion of §1 replace the alternative by $l\in\{7,9\}$, the number of targets by $\gg n^3/(R_*L^2)$, the per-target supply by $\gg n^{(l-3)/2}/L$ and the disjoint count by $\gg n/L$. Only these new hypotheses are needed. Under $wL=o(1)$ and $DL=o(n)$ take seven on a prescribed axis with its own $r_X$ replacing $R_*$. The subtable conclusion includes the infinite integral and word costs.

Indeed take a raw test of mass $\gg1/L$ by (3). Each ordered pair of pages before the base step has probability $n^{-4}$, giving output weight $A(x,s)/n$. Equal outputs cost $D/n$, the other branch coincidences cost $O(1/n)$ as in §4. In a transport at a fresh letter, all additional coincidences cost $O(1/n)$ by Latin uniqueness, and distinct endpoints stay distinct. The independent base step and its two extra owners have the same $O(1/n)$ loss as in §4. For length nine the pattern now uses the branch between $u,v$ and the new entries $(x,u,a),(s,v,a)$, with the length-seven base and owners at $x,s$. The branch difference gives the difference between $x,s$ through those two entries. Conversely their coefficients must both be one in a binary proof. The internal triangle obstruction over the integers persists.

The squared sum of the target masses is at most $r_X/n^3$ for a branch initially on $X$. Its output matrix after any fixed fresh letter is a partial injective reindexing of $A$, and averaging cannot increase its Frobenius norm. Each base coordinate contributes $1/n$ and the two unshifted target coordinates determine the base entry. This proves the claimed squared sum. Retain the pattern by independent labelling as in §4 and remove low-supply targets at cost a sufficiently small multiple of $1/L$. Cauchy and the same pair-marginal bounds finish the proof. In particular $K(\log n)^2=o(n)$ is sufficient for the condition on $D$ by (2), although it need not be necessary.

## 7. Exact checks

[DATA] [Integer and rational checker](check_prism_pages.py) compared both reshaped Grams and the page formula on 1,632 orientations from 544 partial tables. Inequality (2) was strict on 1,629. It also checked the three finite patterns by enumeration of all 68,096 binary subsets in total. The designated solution was unique for each pattern, and appending the target increased the rational ranks from $9,11,16$ to $10,12,17$ respectively at lengths $7,9,13$. These checks concern the linear algebra, not the limiting arguments.
