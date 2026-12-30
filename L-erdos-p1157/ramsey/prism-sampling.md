# Sparse samples for completing all dense old-cell sets

[PROOF, provisional hand proof] The sampling statements below are finite and use no half-regime input. The final applications use [prism loads §§4–5](prism-loads.md). Compared with [prism colours](prism-colours.md), the sampling probabilities may tend to zero. The main new observation is that the **first** cell of an extension rule occurs at most once in the entire matrix at one tip. The second need only be injective within each row and each column.

## 1. Simultaneous lower bounds for every list

Let $E$ be any partial Latin table of order $n$, with the full triangle list at the three original holes as in [prism colours §1](prism-colours.md). An ordered record consists of distinct incidences $\alpha=(i,j,t)$ and $\beta=(i',j',u)$ at $\omega=(a,b,c)$, with the first giving cells $(a,j,t),(i,b,t),(i,j,c)$. Use the at most 72 rules from that note, with one first cross and a second cell giving exact span eleven on eight cells and internal triangle coverage. The seven-cell prefix has exact span ten and internal triangle coverage. For any sublist $\mathcal L$ let $H(\mathcal L)$ count all its valid ordered descriptions of eight-sets, using the full host for both new cells. Write $H_{P,Q}(\mathcal L)$ for the count with first new cell in $P$ and second in $Q$. For seven use only the six choices for the first cross, writing $H_7$ and $H_{7,P}$. Multiplicities of these descriptions per output set are bounded by absolute constants. Put
$$
     s=s(\omega)=m_{\rm full}(\omega),\qquad
     m=m_{\mathcal L}(\omega),\qquad
     T=\sum m\le\sum s\le n^3 .
$$
Let $P,Q$ be independent samples of cells, with independent indicators of respective probabilities $p,q$. For fixed $0<\theta<1$ there is $C_\theta$ such that with probability tending to one **simultaneously for all sublists**, even chosen after the samples,
$$
 \begin{split}
   H_{7,P}(\mathcal L)
       &\ge(1-\theta)p H_7(\mathcal L)-C_\theta n^3,\\
   H_{P,Q}(\mathcal L)
       &\ge(1-\theta)pq H(\mathcal L)
          - C_\theta\big(n^3+pT(\sqrt{qn\log n}+\log n)\big).
 \end{split}                                                       \tag{1}
$$
Neither the sublist nor the six old cells are required to be disjoint from the samples. The same proof allows nonconstant probabilities bounded below by $p,q$, by coupling to independent uniform thinnings. It also applies to any deterministic subset of the rules, with the estimates simultaneous for all choices among the 72 rules. No factor for the number of possible **global** retained lists is needed.

## 2. Exposure at one tip

For any fixed rule and tip, the matrix of valid entries on the $s$ incidences is deterministic. Its first cell at $ij'$ is determined by the two crossed coordinates. Conversely, fixing the cell fixes $i,j'$, and at this tip these specify both incidences. Thus even when $\alpha,\beta$ both vary the first role is injective. For the second role use [prism colours §1](prism-colours.md). Each cell appears at most once in each row and in each column. For a secondary rule using $z$ from the first cross this follows since $z$ varies injectively in either incidence when the other is fixed.

Expose $Q$ first. For each rule use the matrix with entry $1_Q(e_2)-q$ on valid positions and zero elsewhere. Here $e_2$ is the second cell. By §3 below all these matrices simultaneously have ordinary operator norm at most
$$
                          R=C(\sqrt{qn\log n}+\log n)               \tag{2}
$$
except with probability $o(1)$. Thus for any subset of $m$ incidences at this tip, if $h$ is its valid count for this rule, then $u$, the count passing the second test, satisfies $u\ge qh-Rm$.

Conditionally on the entire second sample, **for a fixed subset** the number $v$ passing both tests has law $\operatorname{Bin}(u,p)$. For any $A>0$ the lower-tail estimate gives
$$
       \Pr\big(v<(1-\theta)pu-A s\mid Q\big)
           \le \exp(-\theta A s/2).
$$
Indeed the event is empty if the right threshold is nonpositive. Otherwise use the additive deficit $\theta pu+As$ and $(\theta pu+As)^2/(2pu)\ge\theta As$. The binomial estimate follows by Markov on $\exp(-t v)$ with $t$ equal to the relative deficit, using $e^{-t}\le1-t+t^2/2$ for $t\ge0$. Take $A=30/\theta^2$ and union over the $2^s$ subsets, the bounded rules and the at most $n^3$ tips with $s\ge\log n$. The total error probability tends to zero uniformly in $Q$. This also works for seven without a second test.

Sum over the large tips. The losses $As$ cost at most $A n^3$ **per rule**, since the full incidences are counted once. This use of the separate full sizes is important when $m$ varies greatly. On smaller tips the untested contribution $pq h$ is bounded by $pq(\log n)s$. This is absorbed by the second error in (1) using $h\le m^2\le m\log n$. For seven, to avoid a logarithmic loss on small tips, use the expected total of the positive excess errors there instead of a union bound, as detailed next.

For either test let $Z$ be the maximum positive part of $(1-\theta)pu-v$ over subsets for one rule at a small tip. Its tail beyond $x$ is at most $\min(1,2^s e^{-\theta x/2})$ by the same calculation. Section 4 controls the sum of these errors for all $p$. In the applications to sparse seven-samples $p\log n=O(1)$, the direct small-tip bound already suffices.

## 3. A trace estimate for the second role

Write $Z$ for one matrix in (2). For $k\ge1$ expand $\mathbb E\operatorname{tr}((ZZ^\top)^k)$ in closed walks of length $2k$ alternating between rows and columns. A cell used exactly once gives zero. With $r$ distinct cells, all used at least twice, $1\le r\le k$ and the product expectation has absolute value at most $q^r$, since the variables are bounded by one and have second moment at most $q$.

There are at most $s$ choices of starting row. Choose the $r$ steps introducing a new cell. At each such step there are at most $s$ choices of next vertex. At an old step there are at most $r$ choices of the old cell, which determines the next vertex by row and column injectivity. Ignoring the closing condition only enlarges the count. Hence
$$
 \mathbb E\|Z\|_{\rm op}^{2k}
 \le s\sum_{r=1}^k {2k\choose r}(qs)^r k^{2k-r}
 \le s\,4^k\max\{k,\sqrt{kqs}\}^{2k}.                            \tag{3}
$$
Take $k=\lceil 6\log n\rceil$ for $n\ge2$ and the threshold $8\max\{k,\sqrt{kqn}\}$. Markov and the union bound prove (2). This uses independence among at most $2k$ second-role variables. The first test in §2 uses stronger independence.

## 4. Small tips for the one-cell estimate

It suffices to prove a high-probability bound on the sum of the maxima $Z$ of §2 for the six single-cross rules over $s<\log n$. The tail estimate gives $\mathbb E Z\le C_\theta s$ for $s\ge1$ by integration. Each cell indicator in $P$ affects the sum by at most the number $b_e$ of its uses in these rules. The fixed-cross bound in [prism colours §1](prism-colours.md) gives $\max b_e\le6n^2$. Also $\sum b_e\le6\sum_{s<\log n}s^2\le6 n^3\log n$. Thus $\sum b_e^2=O(n^5\log n)=o(n^6)$. Expose indicators successively. Each martingale increment in the conditional expectation of the sum has magnitude at most $b_e$, and the increments are orthogonal. Chebyshev gives the required bound. The argument does not require independence between different tips.

## 5. A universal set of possible new cells

Suppose a family of candidate lists, possibly selected after the sampling, satisfies
$$
           H(\mathcal L)\ge b n^3 L,\qquad
           L\to\infty,\quad L\le n,\qquad b>0\ \text{fixed}.          \tag{4}
$$
This also gives $H_7\ge H/12$ by forgetting the second rule. The same applications at seven only need $H_7\ge b' n^3 L$. For a single independent Bernoulli sample $R$ of probability $\tau$, the following guarantees hold with probability tending to one uniformly over the lists.

* If $\tau\ge C_b/L$, at least $c_b\tau n^3 L$ covered seven-sets use a listed prism and a seventh cell in $R$.
* If $L\gg n^{3/4}$ and $\tau\ge C_b/\sqrt L$, at least $c_b\tau^2 n^3 L$ covered eight-sets use a listed prism and **both** new cells in $R$.

Here and below $\gg$ means bounded below by a positive constant times the displayed quantity. Take $\theta=1/2$ in (1). For eight couple $R$ to contain the union of two independent samples with $p=q=\tau/2$, possible since $1-(1-\tau/2)^2\le\tau$. The term $C_\theta n^3$ is absorbed by choosing $C_b$ sufficiently large. The other relative cost is
$$
              O_b\left(\frac{\sqrt{qn\log n}+\log n}{q L}\right)=o(1)
$$
since $q\gg_b L^{-1/2}$ and $n\log n=o(L^{3/2})$. The latter relation alone suffices in place of $L\gg n^{3/4}$. Use bounded description multiplicity to finish. The coupling is on one enlarged probability space for the entire simultaneous assertion. No independence of a test list from $R$ is needed.

### 5.1. Avoiding adversarially forbidden cells

In the second assertion one can forbid an arbitrary set of at most $\gamma_b\tau nL$ cells in the two new roles, for a sufficiently small fixed $\gamma_b>0$. In the first assertion the same allowance works for the one new role, using the corresponding $\tau$. The count lower bounds persist with smaller constants. If the old list also avoids the forbidden cells this gives sets entirely outside them.

For seven, a fixed new cell appears at most $6n^2$ times. For eight, fix a rule and one new cell in a specified role. Over all tips and records the number of possible descriptions is at most $n^2$ by [prism colours §1](prism-colours.md). For each **specified pair** of new cells there are at most $n$ descriptions for this rule. Indeed take first cross $ij'$ with fresh symbol $z$. Specifying $a$ or $b$ leaves at most $n$ choices, since $i,j',a,b$ determine the record. A different-plane second cross specifies $t$ or $u$, hence $b$ at $i,t$ or $a$ at $j',u$. The opposite cross gives $i',j$. For a secondary using $z$ with $i'$ or $j$, the single point $i'$ or $j$ suffices to find $c$ and the other point via the cells at $i',j'$ and $i,j$. Then choose $t$, obtaining $a,b$. The other secondary cases use $a$ or $b$ directly.

For the specified new cell count descriptions whose other cell belongs to $R$. This is a weighted sum of independent Bernoulli indicators with maximum weight $n$ and total weight at most $n^2$. With probability tending to one all these sums are at most $4\tau n^2$. Indeed divide the weights by $n$ and bound the exponential moment at one by $\exp((\exp(1)-1)\tau n)$ using convexity on $[0,1]$. The upper-tail bound at $4\tau n$ permits a union over all cells and roles since $\tau n\gg\sqrt n$ in the second assertion. Sum these capacities over the forbidden set. A sufficiently small $\gamma_b$ suffices. This argument uses the sample $R$ itself and holds irrespective of how the forbidden set is chosen.

## 6. Conditional Ramsey consequences

Take the partial Latin half regime with output $Y$ and $XZ$ sign $g$, and assume
$$
          K_+^Y=o(1),\qquad d=D_4(g)=O(n^{-3/4}),\qquad
                             N=o(n^{23/8}).                         \tag{5}
$$
For each fixed $\delta>0$, take the family of lists of all triangles in $D$ at original holes, over **all** $D\subseteq E$ of size at least $\delta n^2$. By [prism loads §§4–5](prism-loads.md), (4) holds at $L=1/d$ with a constant depending on $\delta$ and the fixed host bounds. This uses the all-marked comparison of [centre split §7](../centre-split.md) before the Cauchy step. One can instead use all sublists satisfying [prism loads (11)](prism-loads.md) at a prescribed positive lower bound. If a sequence of lists violated uniformity, that sequence itself would contradict the cited implication.

Consequently there exists a single set of $O_\delta(n^2\sqrt d)$ cells supplying the two new cells of $\Omega_\delta(n^3)$ exact covered eight-sets **for each** such $D$. For seven the set may have only $O_\delta(n^2 d)$ cells for the same count scale. These sizes follow by taking the smallest allowed sampling probabilities up to the fixed factors and using simple binomial concentration. In particular at the endpoint $d=O(n^{-3/4})$ the two upper orders are $n^{13/8}$ and $n^{5/4}$. This assertion places only the original six cells in $D$.

Now take any fixed palette and **any initial colouring**. At each cell independently resample the colour uniformly with probability $r_n$. The event that a cell is resampled to colour $j_0$ is an independent sample for this colour with $\tau=r_n/k$, where $k$ is the palette size. A union bound suffices across colours, without requiring the samples to be mutually independent. For $r_n\ge C_{\delta,k}\sqrt d$, with probability tending to one the following holds simultaneously even after up to $\gamma_{\delta,k} r_n n/d$ arbitrary additional colour changes. For every final colour class and every $D$ of at least $\delta n^2$ cells in it, there are at least
$$
         c_{\delta,k}\,r_n n^3/d\ \text{monochromatic seven-sets},
       \qquad
         c_{\delta,k}\,r_n^2 n^3/d\ \text{monochromatic eight-sets}. \tag{6}
$$
All have exact span and internal triangle coverage, with the old prism entirely in $D$. The additional cells have the final class colour but need not be in $D$. Simply use §5.1 to forbid the changed cells as new cells. The old list can use changed cells in $D$, since the old-cell selection in (1) is unrestricted. Seven alone needs only $r_n\ge C_{\delta,k} d$ with the corresponding allowance. This is a sparse perturbation result using independent trials across cells. The bounded-independence assertion of [prism colours §4](prism-colours.md) was for a fixed positive marginal floor.

One can also take $D$ to be a largest final colour class. At fixed $k$ its density is at least $1/(3k)$ for large $n$. Thus the class in (6) exists even when $r_n$ tends to zero. At $d=O(n^{-3/4})$ the rate $r_n=C n^{-3/8}$ suffices for both sizes, with a large enough fixed constant. Arbitrary initial colouring does not imply the conclusion for that colouring before the perturbation.

## 7. A positive fraction of extendible records at any diverging scale

[PROOF, provisional hand proof] The following removes the power threshold of §5 when a positive fraction of the squared count is extendible. Put $W=\sum m^2$. For fixed $b>0$, any $L\to\infty$ with $L\le n$, and a single independent sample $R$ of probability $\tau\ge C_b/\sqrt L$, with probability tending to one the following holds simultaneously:
$$
        W\ge n^3 L,\qquad H(\mathcal L)\ge b W
        \quad\Longrightarrow\quad
        H_{R,R}(\mathcal L)\ \ge\ c_b\tau^2 W .                   \tag{7}
$$
This supplies the same order of distinct covered sets by §1. The conclusion persists if up to a sufficiently small fixed multiple of $\tau nL$ cells are forbidden in the new roles, by §5.1. The proof uses two estimates according to the ratio of the full size $s$ of a tip to $L$. There is no assumption comparing $\log n$ to $L$.

### 7.1. Detection by small subrectangles

Consider an $s$ by $s$ board of valid positions with a cell name at each valid entry, no name repeated within any row or column. Include each name independently with probability $q$. Fix $0<\eta<1$. Except with probability $O_\eta(s^{-6})$, for every pair of $m$-element row and column sets with
$$
          q\sqrt m\ge C_\eta\log(2s)
$$
and at least $\eta m^2$ valid entries between them, at least $(\eta/16)q m^2$ entries between them have included names.

Indeed, suppose such a pair has fewer included entries. Choose independently uniform $k$-subsets on each side inside it, for $k=\lfloor\sqrt{\eta m/8}\rfloor$. We may take $C_\eta$ large enough that $k\ge2$ and $k\ge\sqrt{\eta m/32}$. Write $D$ for the number of distinct valid names seen and $V$ for the number of included entries in this smaller rectangle. The expected number of valid entries is at least $\eta k^2$. There are at most $m^3/2$ unordered pairs of different positions with a common name in the original rectangle. They use distinct rows and columns, so their probability of inclusion in the small rectangle is at most $(k/m)^4$. Subtracting these collisions gives
$$
       \mathbb E D\ge\eta k^2-k^4/(2m)\ge 15\eta k^2/16,
                 \qquad \mathbb E V<\eta q k^2/16 .
$$
Here expectations are only over the subrectangle choice for the given realization of names included. Some rectangle thus has $D-2V/q\ge 13\eta k^2/16$. In particular $D\ge \eta k^2/2$ and fewer than $qD/2$ of its distinct names were included. For any **fixed** small rectangle this event costs at most $\exp(-q\eta k^2/16)$ by the binomial lower tail. There are at most $s^{2k}$ choices per $k$. Taking $C_\eta$ large enough that $q k\eta/16\ge 12\log(2s)$, sum over $k$ to get the claimed error. The large row and column sets never enter the union bound.

### 7.2. Using both estimates

Take $0<\eta<\min(1,b/300)$, use independent $P,Q$ as in §5 with $p=q=\tau/2$, and call a rule at a tip eligible for a sublist if
$$
              h\ge\eta m^2,\qquad m^2\ge\eta Ls,\qquad s>0 ,
$$
where $h$ is the number of valid entries on the retained square. Ineligible rules cost at most $72\eta(W+Ln^3)\le144\eta W$ in total. For every eligible rule $s\ge\eta L$. We show with failure probability $O_\eta(s^{-6})$ per rule at a tip that **every** eligible square has at least $\eta q m^2/16$ entries passing the second test.

If $s\le L^2$, apply (3) with $k=\lceil 6\log(2s)\rceil$ and threshold $8\max\{k,\sqrt{kqs}\}$. Uniformly for the stated $m$,
$$
     \frac{\sqrt{kqs}}{qm}\le\sqrt{\frac{k}{\eta q L}}=o(1),
       \qquad \frac{k}{qm}\le\frac{k}{\eta q L}=o(1).
$$
The second bound uses $m\ge\eta L$. Thus the operator error costs $o(qm^2)$. If $s>L^2$, then
$$
     q\sqrt m\ \ge\ (C_b/2)\eta^{1/4}(s/L)^{1/4}
                       \ \ge\ (C_b/2)\eta^{1/4}s^{1/8},
$$
so §7.1 applies. These two ranges overlap in the sense required for the limiting constants, even for arbitrarily slow divergence of $L$.

Condition on $Q$ and apply the primary binomial estimate on the eligible squares. The conditional expectation on each such square passing the second bound is at least
$$
      (\eta/16)pq m^2\ \ge\ (\eta^2/64) C_b^2 s .
$$
For $C_b$ sufficiently large a union over all $2^s$ subsets costs $O_\eta(s^{-6})$ for retaining less than half that expectation. We have now only a failure probability for each tip and rule. To aggregate without a rate on $L$, charge a bad rule its whole $s^2$. The total expected charge over $s\ge\eta L$ is
$$
             O_\eta\left(\sum_{s(\omega)\ge\eta L}s(\omega)^{-4}\right)
                 \le O_\eta(n^3/L^5)=o(n^3 L).
$$
By Markov the charge is $o(n^3 L)$ with high probability. Hence good eligible squares account for at least $bW/2$ valid entries for every list in (7) for large orders. On each, at least $(\eta/32)pq m^2$ entries pass both tests. This proves (7).

For example, the [prism containers theorem](prism-containers.md) supplies $H\gg W$ whenever $W/n^3\to\infty$ and the host has $B=O(W/n)$ ordered negative angles. For fixed $C$, all lists in any host satisfying $B\le C n^2 L$, $W\ge n^3 L$ therefore have the conclusion (7) with constants depending on $C$. No half-regime or sign hypothesis is needed here.

## 8. The sampling orders for arbitrary retained occurrence lists

Here there is an obstruction at small constants, even with ample original supply. It concerns a random sample required to work on **all occurrence lists**. It does not imply a lower bound for deterministic samples, for the case of all triangles in one dense subtable, or for Ramsey counts without a prescribed prism.

Consider a fixed old list with $W\le C n^3 L$ and $L\to\infty$. For any fixed $\epsilon>0$ the following holds with high probability. If $\tau\le c_{\epsilon,C}/L$, it is possible to delete at most $\epsilon n^3$ occurrences so that no remaining record has a seventh cell in $R$. For $\tau\le c_{\epsilon,C}/\sqrt L$, it is possible to delete at most $\epsilon n^3$ occurrences so that no remaining record has two new cells in $R$ in a valid eight-extension. These are separate assertions.

The means of the numbers of successful descriptions are at most $6\tau W$ and $72\tau^2 W$. Choose the small constants to put the corresponding mean below $\epsilon n^3/2$. For seven the variance is $O(\tau n^2 W)$ by the fixed-cell capacity. For eight it is
$$
                  O\big((\tau^2 n+\tau^3 n^2)W\big).
$$
Indeed, for each first description there are only $O(n)$ descriptions with the same unordered pair of new cells and $O(n^2)$ meeting it in one new cell by §5.1. Descriptions using disjoint new-cell sets are independent. Both variance bounds are $o(n^6)$ at the stated probabilities. Delete the first occurrence of every successful description. No new description arises since the host is unchanged.

For an example take $A=\mathbb F_2^j\times\mathbb Z/u\mathbb Z$ with $u$ odd, $l=|A|$, $r=2^j\to\infty$. Split each part of size $n=2l$ into two copies indexed by bits. Use all triples satisfying $x+y=z$ on the fibres in each of the three bit patterns $011,101,110$. This is a partial Latin table by pair uniqueness of the bit patterns. Use tips of pattern $000$ and internal points of pattern $111$. Each internal triple $i,j,t$ gives $a=t-j,b=t-i,c=i+j$. Conversely $2t=a+b+c$ determines the possible $t$, and $i,j$ are then fixed. Every nonempty tip in this list has multiplicity $r$, so
$$
                       T=l^3,\qquad W=l^3r .
$$
Every internal cross of any record is occupied, and two crosses in different planes always give the required eight-extension. Even after arbitrary deletion of at most $n^3/32$ occurrences, $W_{\rm kept}\ge(3/4)^2 l^3r$ by Cauchy on the original $l^3/r$ tips and $H_{\rm kept}\gg W_{\rm kept}$. Consequently (7) and the upper assertion at seven apply uniformly to those surviving lists at a large constant times $1/\sqrt r$ and $1/r$ respectively. The small-constant obstructions apply to the very same family by taking $\epsilon=1/32$. The ratio of $r$ to $n$ can be arbitrarily small. The example is not in the half regime.

## 9. Finite checks

[DATA] [check_prism_colours.py](check_prism_colours.py) passed on 182 boards with 80,818 descriptions, including the primary injectivity test and 75,134 ordered pair load checks with 4,446 instances of reuse. [check_prism_sampling.py](check_prism_sampling.py) checked 144 trace bounds by explicit walks with 50,208 surviving terms, 84 rectangle trials with 18,768 subrectangles, and seven product examples with 167,392 records at 2,608 tips. The finite deletion test uses a two-plane subfamily. The proof in §8 deletes against the entire list of rules. These tests are separate from the asymptotic probability estimates.

