# Certificates on two short strips of the endpoint grid

[PROOF, provisional independent argument] Failure of the one-step condition has a short certificate of concentration on the actual **three-coordinate** support. For a dense family with subcubic four-count this concentration covers almost the entire family separately in every orientation. The proof uses a sampled submatching, with both its endpoint sets shared across all labels. We give the quantitative conclusion before using any compactness.

## 1. Sampling a matched dual test

Take any partial Latin table on $X,Y,Z$ of order $n$, with partial matching $M_s:X\to Y$ at each $s\in Z$. Use real arrays $f,g$ on $X\times Y$ bounded by one and signs or zeros $w_s(u)$ supported on that matching. Put
$$
          D_s(x,y)=\frac1n\sum_{u:\,M_su\ {\rm defined}}
                       w_s(u) f(x,M_su)g(u,y).                     \tag{1}
$$
This is a test of a proposed matched triple $(x,y,s)$, defined on all $n^3$ possibilities. For each fixed $s$,
$$
      \mathbb E_{x,y}|D_s(x,y)|^2
             \le \min\{\|f\|_{\rm op}^2,\|g\|_{\rm op}^2\},        \tag{2}
$$
where kernels act with uniform measure. Indeed the middle partial matching with weights is a contraction, and either outer factor has Hilbert–Schmidt norm at most one. A matrix with normalized box fourth power $b$ has squared operator norm at most $\sqrt b$.

For $0<\epsilon<1$ take
$$
   p=\sqrt{C\log(2n)/n}/\epsilon\le1
$$
with a sufficiently large absolute $C$. There are $U\subset X,V\subset Y$ of sizes at most $2pn$ and lists of at most $2p^2 n$ signed edges per $s$, all within $U\times V$, such that the following holds simultaneously on **every** proposed triple:
$$
           \left|D_s(x,y)-\frac1{np^2}
               \sum_{(u,v,\pm)\text{ in list }s}
                         (\pm1) f(x,v)g(u,y)\right|\le\epsilon.   \tag{3}
$$
Choose $U,V$ by independent Bernoulli vertex selections of probability $p$. Keep all nonzero terms of (1) with both endpoints selected. For fixed $s$, distinct matching terms use disjoint vertices. Thus their inclusion indicators are independent of mean $p^2$. The centred sum has variance at most $np^2$ and summands bounded by one. The two tails at $\epsilon np^2$ are bounded by $2\exp(-c\epsilon^2 np^2)$ by exponentiating at parameter $\pm\epsilon/2$ and using $e^x\le1+x+x^2$ for $|x|\le1$. The same estimates give the size bounds. A union bound proves (3). The proof works also for any fixed bounded number of arrays on the same lists, with the same simultaneous error.

The evaluator uses only $f$ on $X\times V$, $g$ on $U\times Y$ and the signed lists. Quantizing the arrays to within $\epsilon$ in $[-1,1]$ costs another $4\epsilon$ at most. In particular with $\epsilon=1/\log(2n)$, one fixed deterministic dictionary of
$$
                         \exp(O(n^{3/2}\log^3(2n)))                \tag{4}
$$
tests approximates all such evaluations to $o(1)$ in supremum norm, for every table and all the data. Include level sets at arbitrary thresholds, one-sided or absolute, without changing (4), since each test gives at most $2(n^3+1)$ such sets of each kind. For example the description costs $O(pn^2\log(2/\epsilon)+p^2n^2\log(2n)+n)$ bits by listing the two strips and the edges. This dictionary is independent of the actual Latin host. For signs no quantization cost is needed.

## 2. A criterion for (H)

If (H) fails on a sequence of partial tables in the specified orientation, some sets $B_n$ in (4) on a subsequence have
$$
        \max_s |B_n(s)|/n^2=o(1),\qquad |B_n\cap T|\ge c n^2       \tag{5}
$$
for a constant $c>0$, where $T$ is the actual table and $B_n(s)$ its candidate set at $s$. In particular excluding these supports suffices for (H).

By [one-step signs, Theorem B](one-step-signs.md) on a further subsequence there are cut-small balanced signs $f$ with $\mathbb E_s b(f f_s)\ge\eta>0$. Here $f_s(x,y)=f(M_s^{-1}y,M_s x)$ with zero extension. The box average $b(h)$ for $|h|\le1$ is bounded above by the supremum of its signed rectangular pairings: freeze the other row and column in the four-corner integral. Hence choose signs $a_s(x),b_s(y)$ so that
$$
    \eta\le \mathbb E_{s,x,y}
             a_s(x)b_s(y)f(x,y)f(M_s^{-1}y,M_s x)
         =\frac1{n^2}\sum_{(x,y,s)\in T}a_s(x)D_s(x,y),             \tag{6}
$$
where on the right $g=f$ and $w_s(u)=b_s(M_s u)$. This follows by reindexing the free column on the left as $M_s u$ and setting the new column to $M_s x$. Thus at least $\eta n^2/2$ actual triples have $|D_s|\ge\eta/2$. Apply (3) at $\epsilon<\eta/8$ with the sign strips, and threshold the absolute value at $\eta/4$. The support fraction on every slice is at most $64\sqrt{b(f)}/\eta^2$ by (2). The cut assumption implies $b(f)\to0$. This proves (5). The same proof works from a direct violation of (C) by using two different cross arrays and optimizing the arm tests by signs.

## 3. Covering almost every cell when the four-count is small

Suppose $A$ is a partial Latin table, possibly just a submark of another table. Write $F$ for its occupancy on $XY$ and use **its own** matching $M_s$. Suppose
$$
              n^{-3}\sum_{s,x,u}F(x,M_su)F(u,M_sx)=o(1)            \tag{7}
$$
with undefined terms omitted. This follows from $N(A)=o(n^3)$, and (7) alone suffices. Then one can take $B_n$ as in (4), allowing also differences of two tests, with
$$
            \max_s|B_n(s)|/n^2=o(1),\qquad |A\setminus B_n|=o(n^2).
                                                                    \tag{8}
$$
The lists on each label may be taken to be exactly the cells of $A$ in the sampled subgrid at that label. Both strips use only the occupancy $F$ and its step predictor $P$ below. At subcubic total count do this in all three orientations and intersect the resulting three candidate sets. The single intersection then has every two-dimensional slice small on **each** axis and still misses only $o(n^2)$ cells of $A$.

To prove (8) pass to a subsequence with a slowly refined $[0,1]$-valued predictor $P$ of $F$ as in [pattern compression §2](pattern-compression.md). Thus $R=F-P$ has cut norm $o(1)$ and at any fixed $L^1$ accuracy $P$ is approximable by step functions on bounded partitions. For $D^F,D^P$ use (1) with the two factors respectively both $F$ or both $P$, and weights one on the matching. Hypothesis (7) says $D^F=o(1)$ in mean over the cells of $A$, using denominator $n^2$. We claim
$$
        \lim_{\theta\downarrow0}\limsup_n
           n^{-2}\#\{(x,y,s)\in A:D_s^P(x,y)\le\theta\}=0.        \tag{9}
$$

Here is the detail for small degrees. Otherwise take a sublist $E\subseteq A$ of density at least a fixed $\alpha>0$ on which $D^P$ tends uniformly to zero. At most $(2t+o(1))n^2$ cells of $A$ have $P\le t$, for any fixed $t>0$. In fact use a continuous cutoff equal to one up to $t$ and zero past $2t$, replace $F$ by $P$ in pairing with it by bounded step approximation, then use $P\le2t$ on its support. Take $t=\alpha/8$. Thus at least $\alpha n^2/2$ cells of $E$ have $P>t$. At least $\alpha n/4$ rows each contain at least $\alpha n/4$ such cells, for large $n$.

For any small fixed $\epsilon>0$ find a set $I$ of a positive fraction of those rows and a common profile $p(y)$ within mean absolute error $\epsilon$ of each of their $P$ rows, using step approximation and discarding a small fraction of rows. Put $J=\{p\ge t/2\}$. Every row in $I$ has at least $\alpha n/8$ cells of $E$ in $J$ if $2\epsilon/t\le\alpha/8$. Also at most $4\epsilon n/t$ entries in $J$ have $P<t/4$ on that row.

Now restrict **both** arms to $E$ in $I\times J$. The number of ordered pairs at a common label is at least $(\alpha/8)^2|I|^2 n$ by Cauchy. Bad first crosses cost at most $(4\epsilon/t)|I|^2 n$: choose a row, a bad column on that row and the other row, determining the common label and hence both cells. The other cross has the same bound. Choose $\epsilon$ so small in terms of $\alpha,t$ that a fixed positive fraction survives, before the size of $I$ is known. Each survivor contributes at least $(t/4)^2$ to the sum of the unnormalized predictor products on $E$. Since $|I|\gg n$, this contradicts uniform vanishing of $D^P$ on $E$, proving (9).

Finally $D^P-D^F$ is a sum of two terms of the form (1) with one factor $R$ up to sign, so (2) bounds the second moment in every slice by $4\|R\|_{\rm op}^2=o(1)$. Choose a positive threshold tending to zero slowly enough for (9), (7), the slice bound after division by the squared threshold and the uniform approximation errors of §1. Use (3) on the same grid for $D^P,D^F$ with the quantized predictor, and keep the terms where the computed difference is above this threshold. This proves (8) along the subsequence. Minimizing the sum of the two errors in (8) over the deterministic dictionary gives the full sequence by the subsequence principle.

## 4. Entropy deficit of order $n^2$ is allowed

For any family of order-$n$ partial Latin tables such that the probability of hitting any fixed set of slice densities at most $\beta$ in at least $c n^2$ entries is at most
$$
                 \exp\big((C+c\log\beta)n^2\big)                 \tag{10}
$$
for fixed $c>0$ and all fixed small $\beta>0$, with $C$ depending on $c$ but not on $\beta$, (4) and a union bound exclude (5) with high probability. More precisely choose $\beta(c)$ so the exponent is strictly negative. Exclude these events simultaneously for every fixed positive rational $c$ by slow diagonalization. Any deterministic sequence in the resulting high-probability classes satisfies (H) in every orientation. In particular every fixed positive density gives cubic supersaturation by [one-part counting](one-part-counting.md), or directly by (8). This does not require the product discrepancy (4) of [uniform transports](uniform-transports.md).

For example let $\mathcal F_n$ be any family of partial Latin tables with a fixed number $m$ of cells, and
$$
                       |\mathcal F_n|\ge n^m e^{-C_0 n^2}.
$$
Use the uniform law on this family. For any prescribed support of slice density at most $\beta$, fix the occupied positions in $XY$ and the subset of them which will hit the support, with $2^{2n^2}$ choices sufficient. To count the assignments to the $l=\lceil c n^2\rceil$ selected positions put $b_{xy}=|\{s:(x,y,s)\in B\}|$. Then $\sum b_{xy}\le\beta n^3$ and the number of choices at the selected positions is at most $(\beta n^3/l)^l$ by the arithmetic-geometric mean inequality. The other positions have at most $n^{m-l}$ assignments. This proves (10) for $\beta<c$ with a change of $C$. We did not need all slice bounds for this application, only their average.

It follows, for instance, that if $m/n^2$ is bounded below, the number of partial tables of size $m$ with $N\le a_n n^3$, $a_n\to0$, is at most $n^m\exp(-\omega(n^2))$. For full Latin squares, for every fixed $\delta>0$ and $a_n\to0$, the fraction with a marked subset of density $\ge\delta$ with even **one** oriented count at most $a_n n^3$ is at most $\exp(-\omega(n^2))$, by the same reasoning or by (8) and the standard enumeration lower bound. Equivalently for each $C_1>0$ some fixed positive count threshold depending on $\delta,C_1$ makes the exception at most $\exp(-C_1 n^2)$ for all sufficiently large $n$. These statements concern small *positive* normalized counts as well as exact avoidance.

More generally if a law on size-$m$ tables has entropy at least $m\log n-O(n^2)$, one obtains tightness of the (H) estimates. To see this first note that there are at most $2^{n^2} n^m$ such tables, so the relative entropy from the uniform law on these tables is $O(n^2)$. Alternatively split the entropy according to the event of hitting some dictionary member as above. The upper count gives probability $O_c(1/\log(1/\beta))$ in the limit. To obtain high-probability sequential classes one needs care: a fixed exceptional probability, however small, need not vanish for a fixed choice of $\beta(c)$. Under this Shannon bound the conclusion is instead **tightness**: for each fixed $\zeta>0$ there are classes of lower probability at least $1-\zeta$ all of whose deterministic sequences satisfy (H). Choose the tail budgets summably over $c$ and the three axes. For the stronger high-probability conclusion under (10) there is no such loss. In particular the Shannon condition excludes with probability $1-o(1)$ a mark of fixed positive density at any threshold $a_n\to0$.
