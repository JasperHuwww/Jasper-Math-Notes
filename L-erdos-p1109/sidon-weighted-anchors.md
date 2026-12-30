# Common anchors by weighted prime matchings

> **Stronger global form.** Under the full hypothesis including doubles, [the odd-prime surplus](sidon-odd-surplus.md) allows the dyadic population parameter to be the size of the whole set throughout, with adjusted absolute constants.

Local proof. This strengthens the anchor conclusions of [the original private graph](sidon-private-primes.md) and [the later character estimates §5](sidon-private-characters.md). The improvement is to select with weights before isolating the witnesses. It uses no GRH, no Sidon assumption and no model for the residue distributions.

## 1. Statement

Let $A\subseteq[1,N]$ have squarefree sums, including doubles, and put $L=\log(2N)$. Take $m$ elements in a dyadic interval. For fixed $b\ge1$ assume $m\ge C_b L^b$. There are distinct anchors $C_1,\ldots,C_b$ among those elements and a set of other vertices $V$ such that
$$
 |V|\gg_b m/L^b. \tag{1}
$$
Each $x+C_j$ for $x\in V$ has a prime $p_{xj}>c_0m$ of exponent one dividing none of the following:

* any other marked sum, any difference between a row and an anchor, any double,
* any sum or nonzero difference between anchors.

For the **same anchors**, possibly with a different choice of rows, one may impose privacy also against all sums and nonzero differences of two non-anchor rows and keep
$$
 |V|\gg_b \sqrt{m/L^b}. \tag{2}
$$
In particular for $|A|=M\ge C'_b L^{b+1}$ the sizes in (1)–(2) are at least constant multiples of $M/L^{b+1}$ and $\sqrt{M/L^{b+1}}$ by choosing a largest dyadic block.

The primes provide independent parity coordinates for the marked integer sums, even modulo the other listed factors and $-1,2$. When $b\ge2$ they give at least $(b-1)(|V|-1)$ independent rectangle products on the selected rows and anchors by fixing a base row and anchor. The independent coordinates for these rectangles are the marked entries away from the base row and column.

## 2. Selecting matchings with local size control

Use $S_p,D_p$ from [the pair comparison](sidon-private-primes.md). At each odd prime the contribution from a pair of nonzero opposite residues of sizes $a,b'$ is
$$
 \frac{a+b'-(a-b')^2}{2}\le\min(a,b').
$$
The sum of these contributions over all primes, weighted by $\log p$, is at least $\binom m2\log 3$. Exclude primes $p\le c_0m$ as in [the weighted walk argument](sidon-walk-rank.md). Their total positive contribution is at most $(m/2)\sum_{p\le c_0m}\log p$, so $c_0>0$ may be taken sufficiently small.

For a large fixed $K$ discard primes with $D_p>K m L$ or $n_{p,0}>K L$, where $n_{p,r}$ counts the vertices in a residue modulo $p$. Their total logarithmic weight is $O(m/K)$ since
$$
 \sum_p D_p\log p\le\binom m2 L,\qquad
 \sum_p n_{p,0}\log p\le m L.
$$
This loses $O(m^2/K)$ in positive contributions. Discard also any opposite pair with $h=a+b'>K L$: its positive contribution is at most $h/2$, and the same two classes contribute at least $h^2/4-h/2$ to $D_p$. Thus this costs another $O(m^2/K)$ in total. These estimates concern the largest possible loss; discarding negative contributions can only help.

In each remaining opposite pair take a matching of size $\min(a,b')$ and orient it both ways. A directed choice $(x,C,p)$ has weight $\log p$. All choices together have weight $\gg m^2$. For a fixed $p$ every vertex is paired with at most one other. The total weight on any one ordered vertex pair is at most $\log(x+C)\le L$. Retain the rows whose total outgoing weight $d_x$ is at least $c m$, for sufficiently small absolute $c>0$. This leaves total weight $\gg m^2$.

## 3. Finding one anchor list

Independently choose $b$ outgoing marked edges on a retained row $x$, with replacement and probabilities $\log p/d_x$. For each chosen $(x,C_j,p_j)$ require that the other anchors avoid the classes $0,\pm x$ modulo $p_j$. The failure probability over all ordered pairs of slots is $O_b(L^2/m)$, since the total size of those classes is at most $2K L$ and any vertex has selection probability at most $L/d_x$. This condition in particular makes the anchors distinct. It disposes of sums and differences of $C_j$ with another anchor, and the witness misses $x-C_j$ automatically.

For each $j$ and two other slots require that their anchors be neither equal nor opposite modulo $p_j$. Conditional on slot $j$, the number of ordered pairs in violation is $O_K(mL)$ since $D_{p_j}\le K m L$ and $S_{p_j}\le D_{p_j}+m/2$. Thus the total failure probability is $O_b(L^3/m)$. The first test is needed only for $b\ge2$, and the second only for $b\ge3$. Consequently the hypothesis $m\ge C_b L^b$ suffices for success probability at least $1/2$, including $b=1$ where both tests are vacuous.

By convexity $\sum_x d_x^b\gg_b m^{b+1}$, with zero weights on discarded rows. Sum the product weights $\prod_j\log p_j$ over successful choices and pigeonhole over the at most $m^b$ anchor lists. There is one **fixed** ordered anchor list with weight $W\gg_b m$ of successful row choices, counting the marked tuples on each row separately.

## 4. Isolation after the anchors have been fixed

Draw a tagged row $(x,p_1,\ldots,p_b)$ with its product weight divided by $W$. Every row, including all its possible tags, has probability at most $L^b/W$. More importantly, for every fixed nonzero integer $|n|\le2N$ we have
$$
 \Pr(\text{some selected }p_j\mid n)\le b L^b/W . \tag{3}
$$
Indeed, for each fixed $j$ and prime $p\mid n$, at most one row can be paired to $C_j$ by the matching at $p$. That row accounts for weight at most $(\log p)L^{b-1}$ with $p_j=p$. Sum over the **distinct** prime divisors, using $\sum_{p\mid n}\log p\le L$. This is where ordinary unweighted counting could lose another power of the logarithm.

Draw $t$ tagged rows independently. Charge a pair conflict for any repetition, and for any witness of one row that divides a double, marked sum or anchor difference belonging to another row. Conditional on the other row, (3) bounds the probability by $O_b(L^b/W)$. The within-row exclusions and anchor-only checks already hold. For the stronger conclusion also charge a triple conflict for a witness dividing a sum or nonzero difference of two other rows. Apply (3) after conditioning on those two rows. A witness dividing a sum or difference involving its own row $x$ and another row $x'$ is already caught by the pair conflicts, because $x\equiv-C_j\bmod p_j$ implies $x'\equiv\pm C_j$ in that event.

The expected number of conflicts is $O_b(t^2L^b/W)$ for the first conclusion and $O_b((t^2+t^3)L^b/W)$ for the second. Take $t$ a sufficiently small fixed multiple of $W/L^b$ or $\sqrt{W/L^b}$ respectively, rounding down. With $C_b$ large enough the expected loss is below $t/2$. Delete at most one row per conflict to prove (1)–(2). No independence of prime events on the underlying integer set has been assumed.

## 5. Conditional corollary

The conditional character word argument of [§2 here](sidon-private-characters.md) now uses (1) and has no exceptional row pairs. Its conclusions (2)–(3) hold as soon as $M/L^{b+1}\to\infty$ at fixed $b$ and prime band $L^k$ for fixed $k>2$, under the same quadratic GRH. The frequency of opposite regular words includes possible fixed words. Those words still do not detect the two actual digits of a residue modulo the test prime square.

## 6. Prescribed comparison columns and base row

One may first fix the $b$ anchors as in §3. Next prescribe any fixed number $a$ of additional distinct columns in $[1,N]$ disjoint from these anchors, and one base row $u\in[1,N]$ (possibly an anchor). The same conclusions (1)–(2) hold with constants now depending on $a,b$ and with a sufficiently large $C_{a,b}$. The witnesses also miss all other sums and nonzero differences involving the additional columns or $u$ within the selected population. The choice of rows and witnesses is made after seeing the comparison data.

To see this, add the new integers, counting duplicates only once, to the anchor set to form $T$. Drop tagged rows for which any witness divides any sum or nonzero difference inside $T$, including doubles. By (3) the weight removed is $O_{a,b}(L^b)$, leaving $\gg_b m$. This excludes rows $x$ lying in $T$, since then their marked sums would have been tested. On a remaining row, $x\equiv-C_j\bmod p_j$ ensures that $p_j$ misses all $x\pm t$ with $t\in T$, except $x+C_j$ itself. Indeed the only identically zero comparison is $t-C_j$ for $t=C_j$. In the sampling proof of §4 include all the extra row-to-$T$ factors in the pair conflicts. Their number per row is still bounded in terms of $a,b$. This proves both versions.

In particular for **any** one prescribed comparison column $c$ distinct from the original anchors and any base row $u$, the
$$
     (x+C_j)(x+c)(u+C_j)(u+c),\qquad x\in V,\quad 1\le j\le b ,
$$
have $b|V|$ independent parity vectors, witnessed by distinct primes larger than $c_0m$. This includes $b=1$. The more general low-dimensional estimate [in the walk note §6](sidon-walk-rank.md) uses only one marked column and gives a direct bound without sampling.


## 7. A single set of tagged rows for all comparison data

The independent audit session suggested the following improvement in quantifier order, at a size cost. With the anchors and $W$ from §3 fixed, put $R=W/L^b$. Assume $a,b$ fixed. In (1), if $R\ge C_{a,b} L$, one may select $\gg_{a,b}R$ **tagged rows including all witnesses before seeing the comparison data**. They have the original privacy in (1). For each choice of up to $a$ extra columns and one base row as in §6, discard at most half the selected rows. All the remaining tagged rows, with the original primes, then have the extra privacy of §6. In (2) one may likewise select $\gg_{a,b}\sqrt R$ rows with full privacy and the same guarantee if $\sqrt R\log R\ge C_{a,b}L$. Sufficient versions with $m/L^b$ in place of $R$ follow by adjusting constants.

For the proof draw $t$ tagged rows independently as in §4. Use $t=\lfloor cR\rfloor$ for (1) or $t=\lfloor c\sqrt R\rfloor$ for (2), where $c>0$ is sufficiently small depending on $a,b$. The expected number of internal conflicts of the relevant type is at most $t/16$ by §4, so with probability at least $3/4$ at most $t/4$ draws need to be removed for those conflicts.

Fix a set $T$ of the comparison data and original anchors as in §6. Call a draw $i$ spoiled if at least one of its witnesses divides a sum or nonzero difference inside $T$, or a nonzero $x_j\pm v$ for some other draw $j$ and $v\in T$. The checks with its own $x_i$ follow from those inside $T$ as in §6, apart from the intended marked sums. A row inside $T$ is automatically spoiled.

If at least $t/4$ draws are spoiled, choose one offending integer for each. Colour the draws red and blue independently with equal probability. Each spoiled draw has probability at least $1/4$ to be red with its chosen target either inside $T$ or involving a blue draw. Some colouring therefore has at least $t/16$ such red draws. For a fixed colouring, condition on all the blue draws. The red events of hitting **any** of these allowable targets are independent. There are $O_{a,b}(1+t)$ targets and (3) bounds each red probability by $K_{a,b}(1+t)/R$. Summing over colourings and subsets of red draws shows that the probability of at least $t/4$ spoiled draws for this fixed $T$ is at most
$$
     4^t \left(K_{a,b}(1+t)/R\right)^{\lceil t/16\rceil}.
$$
For (1) this is $\exp(-\Omega_{a,b}(t))$ by choosing $c$ small. For (2) it is $\exp(-\Omega_{a,b}(t\log R))$ for large $R$. There are at most $(a+1)N^{a+1}$ choices of the extra data. The stated thresholds make the union bound less than $1/4$ for a large enough constant. Thus a single draw satisfies both the internal conflict estimate and all the spoilage estimates.

After internal deletions at least $3t/4$ tagged rows remain. At most $t/4$ further deletions suffice for each comparison, with no change of witnesses. This proves the claim. The deleted subsets can vary with the comparisons. The conclusion does not demand that even one row work without exception for all possible comparison columns.
