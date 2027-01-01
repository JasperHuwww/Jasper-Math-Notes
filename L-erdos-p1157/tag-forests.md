# An unbiased tag on the entire original table with two-colour forests

[PROOF, provisional hand proof] We strengthen the comparison in [crossing extension §6](crossing-extension.md) at the cost of more names. The proof uses a random sequential colouring, an estimate for several blocked colours at a single entry, and one repair pass. It needs no inverse theorem or asymptotic graph colouring result.

## 1. Statement

Let $M$ be any partial Latin table on three $n$-sets. Its meeting graph has the entries as vertices, adjacent when they share an old point. Extend this graph to a graph $G$ of maximum degree $d_0=O(n)$ by arbitrary additional prohibitions. Given
$$
          J=O(n),\qquad J\ge d_0+19n,
$$
one may assign a tag $t(e)\in[J]$ to **every** entry, properly for $G$, such that the following hold.

* Any two tags induce a forest in the meeting graph.
* Given any prescribed $\exp(o(n^2))$ functions $\phi:M\times[J]\to[-1,1]$ one can simultaneously ensure
$$
   \max_\phi\left|\sum_{e\in M}\phi(e,t(e))-
                        \sum_{e\in M}\mathbb E_{a\in[J]}\phi(e,a)\right|
                       =o(n^2).                                   \tag{1}
$$

The palette can thus have $25n$ names including all the opposite-pair prohibitions of [crossing extension §6](crossing-extension.md), or $22n$ for a free table. Every witness in the original table is then rainbow in its tags. Every four records in the four-partite extension span at least eleven vertices except at original Pasches. The only possible new pattern reaching six distinct pairwise intersections without a prohibited opposite pair would use two new equalities on an old four-cycle.

For each of the three projections involving the tag, (1) compares the actual normalized incidence measure with the **exact** reference equal to the old pair shadow extended constantly along the tag axis. Here all parts are padded to $J$ and the sparse measure is $J$ times the incidence indicator. In particular the [linear (H) estimate](crossing-integrals.md) holds with cap one on all three projections at all pivots, including on arbitrary sublists. The same choice works for the catalogues on all three axes. The proof of (1) also works for complex tests by taking components.

## 2. A colouring procedure with a cutoff

Write $q=10n$. When colouring an entry $e$, make unavailable the colours of all its currently coloured $G$-neighbours. In addition forbid any colour which would close a two-coloured simple cycle in the meeting graph up to a specified length. If the remaining set is $A$, give each of its colours probability $1/\max(q,|A|)$, leaving the entry blank with the remaining probability. Only assigned entries count in prohibitions. The rule is invariant under relabelling the palette. At each attempt a specified colour has conditional probability at most $1/q$.

First take a fixed even length cutoff $K\ge4$. Process all entries in a uniform random order using the above rule. Then erase every entry on any two-coloured cycle still present. Process all blanks in a fixed order, now testing cycles of **all** lengths. Thus each entry has at most two attempts. Permit blank outcomes in both passes for the estimates.

Here is a useful counting convention. Specify some distinct entry-attempt positions and require a list of equalities among their nonblank colours. If there are $u$ positions in $c$ equality classes, the probability of realizing them all is at most $q^{-(u-c)}$. Condition on the first order and use a fixed full order of all positions in pass two, treating skipped positions as blank. The first member of each class incurs no cost. At every later member equality with the first costs at most $1/q$ conditionally. This argument allows the second pass to depend on the whole outcome of the first.

## 3. Counting cycles

In a two-coloured cycle each vertex's two neighbours share different old coordinates with it. Otherwise they would meet one another and have the same tag. For a fixed starting vertex the number of possible simple cycles of even length $l\ge4$ with this coordinate condition is at most
$$
                          \frac{2^l+2}{2}\, n^{l-2}.               \tag{2}
$$
In order around the cycle the coordinates of the intersections form a proper edge colouring by three colours. The count is $2^l+2$ by the trace of the $3$ by $3$ off-diagonal ones matrix to power $l$. After the starting entry, choose $l-2$ entries in order, at most $n$ options each. The last has two different coordinates prescribed and is unique if it exists. Divide by two for the directions. This upper bound also counts potential cycles when the starting vertex is still uncoloured and a proposed colour is legal on the graph neighbours.

In pass one the expected number of entries on surviving cycles of length greater than $K$ is at most
$$
                 |M|\sum_{l>K,\ l\ {\rm even}}
                    \frac{2^l+2}{2} (n/q)^{l-2}
                 =O(5^{-K})|M|.                                  \tag{3}
$$
Indeed the $l$ colours on such a cycle form two alternating classes. For an upper bound on the chance of **any** very long two-coloured cycle at any time in either pass, use the same test and a factor $2^l$ for choosing attempts on the cycle. This also applies to the partial trajectory between two removals. For possible obstructions while inserting a specified vertex, leave out its attempt and pay $2^{l-1}q^{-(l-3)}$ instead. By (2) and a union bound over starting vertices and lengths, with probability tending to one no graph-legal obstruction longer than $L=\lceil 20\log(2n)\rceil$ occurs. In fact the bound on their probability is $O(n^3\sum_{l>L}(4/10)^l)$. Logarithms in this proof are natural.

## 4. Many obstructions at the same vertex

We show that with probability tending to one $|A|\ge q$ whenever an entry is processed, for both passes. If $|A|<q$, more than $9n$ colours outside the graph bans are blocked by cycles. By §3 it suffices to treat obstructions of even lengths between four and $L$. In each obstruction at the entry $e$, call its required colour $a$ and the other colour $b$. On the rest of the cycle the two neighbours of $e$ have colour $b$, and there is at least one entry of colour $a$.

Set $m=\lceil C\log(2n)\rceil$ for a sufficiently large absolute constant $C$. At a failure select an ordered list of $m$ distinct obstructed colours, each outside **both** colours of every earlier cycle. Choose one certifying cycle and its actual attempt positions for each selected colour, with a deterministic tie rule. There are at least $(9n-2m)^m$ distinct such lists of certificates, since each certificate reveals its $a$ from its coloured entries. A new cycle meets previous ones away from $e$ only at positions of colour $b$, which are nonconsecutive. Repeated entries must use the same attempt, since the certificates are simultaneous.

We upper bound the expected number of these lists at fixed $e$, ignoring simultaneity and inequalities between colours after keeping the preceding intersection rule. Count equality tests via §2 on the union of the positions, with two alternating classes per added cycle. The bound can be multiplied successively by the cost for newly introduced positions. If there are no repeats outside $e$, the additional factor, summed over all choices and attempts, is at most
$$
 \sum_{l\ge4,\ l\ {\rm even}}
           \frac{2^l+2}{2}n^{l-2}2^{l-1}q^{-(l-3)}
  =4n\left(\frac{8\cdot5}{5^2-4}+\frac5{5^2-1}\right).            \tag{4}
$$
The factor $4$ comes from $2^{l-1}=4\cdot2^{l-3}$. Thus the right side is below $8.46 n$.

Suppose instead that $k\ge1$ positions apart from $e$ are reused. There are $u=l-1-k$ new positions. The $a$ positions are all new, and the $b$ class already meets a previous position. Thus the increase of $u_{\rm total}-c_{\rm total}$ is at least $u-1$, even if previous colour classes are merged. Between the fixed positions (including $e$) let $g$ count nonempty paths of new vertices. We have $g\ge\max(1,k-1)$ by nonconsecutiveness and the presence of a new $a$. For each of the $2^l+2$ coordinate strings and each prescription of the reused vertices, there are at most $n^{u-g}$ completions. Close each path on its last vertex by the two prescribed different coordinates. The previous list has at most $mL$ positions, so including choices of the places of repetition there are at most $(mL^2)^k$ prescriptions. Including the possible attempts, the total factor at $l,k$ is bounded by
$$
               (2^l+2)(mL^2)^k n^{u-g} 2^u q^{-(u-1)} .
$$
Summing this over $l\le L$ and $k\ge1$ gives $o(n)$. Indeed it is at most a constant times $(4/10)^u (2mL^2)^k n^{1-\max(1,k-1)}$ per pair, so $k=1,2$ give at most polylogarithmic growth and the rest a geometric tail.

The bound on the expected number of lists is therefore at most $(8.6n)^m$ for large $n$. This counts possible witnesses to failure in either pass on the same underlying array of attempts. Dividing by the deterministic lower bound and summing over vertices gives $o(1)$ for large enough $C$. The argument uses equality constraints on the entire list, without conditioning later choices on the existence of an earlier obstruction. Apart from an event of probability $o(1)$ no blanks occur at the first attempts and no erasure remains unfilled after repair. In particular the result has two-colour forests.

## 5. Bias and simultaneous concentration

Here we use the *bounded* cutoff $K$ in the first pass. Let two partially processed histories differ in $h$ positions, recording the current colours and treating all blanks and unprocessed positions as the same symbol. Write $A_v,A'_v$ for the sets allowed at a common future position $v$. Then
$$
                  \sum_v |A_v\triangle A'_v|\le C_K n h.           \tag{5}
$$
The constant may depend on the fixed upper bounds for $d_0/n,J/n$. Graph bans contribute at most $2d_0h$. For a difference not yet charged, a graph-legal colour at $v$ must close a short alternating cycle in one history with some changed vertex $f$ on it. Work in that history. Specify the length, the position of $v$ relative to $f$, and the second colour besides the one at $f$, in $O_K(J)$ ways. Grow both paths starting at $f$ up to the neighbours of $v$. At each step with prescribed colour there are at most three choices, by properness in that history. At the end $v$ meets two known entries on different coordinates, giving at most nine possibilities. The proposed colour is determined. Sum over $f$ and both histories. This proves (5) with no typical-history hypothesis.

The total variation between the one-step laws, including the blank, is at most $2|A_v\triangle A'_v|/q$. Indeed use the common larger denominator for the colour masses first, then account for the difference of the denominators and finally the blank. Fix $0<\tau<1$ and expose the first $m_0=\lfloor(1-\tau)|M|\rfloor$ steps one at a time, entry and outcome together. For each test take the sum of its values on coloured positions in this prefix. The exposure martingale has differences bounded in absolute value by a constant depending only on $\tau,K$ and the displayed order bounds.

To verify this last assertion, compare any two outcomes at one step after a common history. Couple the two remaining orders by transposing the two candidate entries if they are different. Currently $h\le 2$. With $r$ entries still to process, choose the next entry uniformly in the first list, and its partner in the second. A mismatched pair has probability at most $1/r$ and increases $h$ by at most two. At a common entry couple the two outcome laws maximally. By (5) the expected increase there, including its selection probability and summed over common entries, is $O_K(h/r)$. Hence the conditional expectation of $h+1$ increases by at most the factor $1+C'_K/r$. The product up to $m_0$ is bounded independently of $|M|$. At the end the scores differ by at most $2h$, proving the martingale assertion.

For a fixed tolerance $\gamma>0$ the two-sided tail at $\gamma n^2$ is thus at most $2\exp(-c_{\gamma,\tau,K}n^2)$ by bounded differences, since $m_0\le n^2$. The empty prefix causes no problem. This suffices for the prescribed list. The discarded suffix and its expectation each cost at most $\tau n^2+1$. The full first-pass expectation differs from the uniform target by $o(n^2)$, since each colour has the same probability at each entry and the probability of any blank tends to zero by §4. Taking $\tau$ arbitrarily small proves (1) in probability for the first pass at every fixed $K$.

By (3) and Markov's inequality, except with probability $O(5^{-K/2})$, erasure touches at most $5^{-K/2}n^2$ entries. Each repair changes a score by at most two per touched entry on the event in §4. First take $K$ sufficiently large and then $n$ sufficiently large. Taking $K$ to infinity sufficiently slowly yields (1) in probability together with properness, completeness and all-length acyclicity with probability tending to one. This proves §1. In particular one may intersect the successful event with other conditions of probability bounded away from zero under this procedure.

## 6. The four-record conclusion

For clarity, impose in $G$ also the disjoint opposite pairs in original seven-point systems. In a linear family of triples the deficit of four distinct entries is at most the number of meeting pairs. If there are five meetings on at most seven points, all five intersections are distinct. With six meetings the tags are already all distinct. Thus the extra degree is bounded by the number of graphs $K_4$ minus one edge rooted at a missing endpoint with the five different meetings. The two middle entries and the root form a triangle. Assign its three intersection coordinates in six ways. With the root fixed there are at most $n$ choices for the first middle entry and then at most one for the second. The other missing endpoint is determined by the unused coordinates at the two middle entries. Divide by two for the order of the middle entries. This gives $3n$ extra neighbours.

In a linear extension total deficit six requires all six pair meetings, each distinct. If a single new tag equality supplied the last meeting this would violate the additional graph ban. Two new equalities would give a two-coloured old four-cycle. This proves the claimed span and rainbow assertions. For the estimate on (H), prescribe all tests in [crossing integrals §§2–4](crossing-integrals.md), pulled back to $(e,a)$ in each of the three projections with the padded measure. The total difference in their integrals is (1) divided by $J^2$ test by test. The uniform target is exactly the claimed shadow since each old pair determines its entry. Section 4 there gives the estimate.
