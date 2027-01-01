# Bounded returns close almost all alternating paths

[PROOF, provisional hand proof] The following concerns the near-full odd boards from [quartet transport §7](quartet-transport.md). Its new input is the finite window of [flat words](flat-words.md). A return of positive mass, even at a single bounded length, removes the open-path error of [relative paths §3](relative-paths.md).

## 1. Words and completions

Let $P$ have order $m\to\infty$, entries of modulus at most one, and
$\|PP^\top-mI\|_*=o(m^2)$. Take a family of matchings missing $o(m)$ letters each, uniformly in the family. On each matching $a$ the matched signs are real units. For all but $o(m^2)$ ordered pairs of distinct edges $(i,j),(i',j')$ of that matching assume
$$
                         P_{ij'}=-P_{ij}P_{i'j'}P_{i'j}.          \tag{1}
$$
Complete each arbitrarily to a signed permutation matrix $M_a$ with the matched signs on the actual edges, using rows for the first part. Then
$$
                  PM_a^\top+M_aP^\top=2I+E_a,\qquad
                  \|E_a\|_F=o(m).
$$
Indeed only pairs involving the added edges and the stated exceptions need contribute. Conjugation by $M_a$ gives the corresponding column identity with the same error norm. Thus
$$
   M_a M_b^\top P-PM_a^\top M_b
           =2(M_a-M_b)+M_a M_b^\top E_b M_b-E_a M_b .           \tag{2}
$$
Consequently for any bounded number of ordered pairs $(a_i,b_i)$ the two products
$$
   W=\prod_i (M_{a_i} M_{b_i}^\top),\qquad
   V=\prod_i (M_{a_i}^\top M_{b_i})
$$
satisfy (1) of flat words by telescoping in the same order. No hypothesis on distinctness within the word is needed. Changing arbitrary completions changes the action of any such word on $o(m)$ letters. The bound also holds when the relation (1) here is only known at rectangles with all four positions occupied, provided there are $o(m^2)$ holes. Indeed either cross is injective as a function of the ordered edge pair within a matching.

## 2. Two disjoint lists with exact (1)

Now take two disjoint matchings and assume (1) on **every** pair of different edges within either, including erased crosses. In their union let $l$ be half the number of edges in a closed cycle containing a uniform row, or $\infty$ if the row is off closed cycles. The same finite masses occur for a uniform column. Pass to a subsequence where $p_j=\lim\Pr(l=j)$ exists for every fixed $j$. If any $p_j>0$, then
* $\sum p_j=1$, the support is finite and its maximum $L$ is a multiple of all supported lengths.
* All supported lengths have the same 2-part. For $S$ the odd prime divisors of $L$,
$$
 p_L\ge \prod_{p\in S}(1-1/p),
 \quad\text{improved by a factor }(1-1/(\min S)^2)^{-1}
                  \quad\text{if }S\ne\varnothing .               \tag{3}
$$
* For any divisor $d\mid L$ with the same 2-part,
$$
       \sum_j p_j\left(\frac{\gcd(j,d)}j\right)^2\le d/L,\qquad
       \sum_{j\mid d}p_j\le d/(L+d) \quad (d<L).                 \tag{4}
$$
* In particular, if a fixed $j$ carries limiting mass $\delta>0$, then $L=j$ or $L\le j(1-\delta)/\delta$. If any fixed $j$ has mass strictly above $1/4$, then $L=j$. For $j=2$ disjointness therefore gives $p_2=1$ or $p_2\le 1/4$.

**Proof.** The underlying relative permutation of the completed lists has the true closed cycles of half-length $l$ as cycles of length $l$. A cycle of bounded length using a new edge costs at least one of $o(m)$ new edges, so such cycles cover $o(m)$ letters at each fixed bound. This applies on both parts, and the two underlying permutations are conjugate up to inversion. Flat words now supplies tightness and finite support, so even the **total** mass off true closed cycles tends to zero. This argument up to finite support only needs the approximate hypothesis in §1.

For true cycles, [relative paths §1](relative-paths.md) gives product $(-1)^{j-1}$ of the matching signs. Thus, for bounded supported types, disjoint spectral supports at different 2-parts contradict the flat projection test (4) of flat words with all frequencies on one such type. This gives a common 2-part. The signed order from that note is then either $L$ or $2L$ according as the lengths are odd or even, and its attainment gives attainment of $L$. For the odd primes alone the same projection test gives the first bound of (3).

For completeness the arithmetic improvements from [relative order §§2–3](relative-order.md) still hold in this limit. Restrict to all true row cycles of length $L$. Switch signs within each to leave only the possible negative closing step. Use also switches on the columns to normalize the first list, and label row and column cycles by the same components. Between distinct cycles the exact relation is $M_L A=A M_j^{-1}$ in the notation of that note. Thus each column of a length $j$ has on these rows signed period $j$, meaning shift by $j$ with the prescribed closing sign is multiplication by $(-1)^{j-1}$. On its own length $L$ component this condition is automatic. We can ignore all pairs of row and column cycles where an entry is not a unit up to any fixed tolerance, since the total defect $\sum(1-|P_{xy}|^2)=o(m^2)$ and the sizes in use are bounded. Equivalently round signs on the nonzero blocks with every entry nonzero, at total squared error $o(m^2)$, and discard blocks containing a zero at the same negligible mass cost. This rounding preserves signed periods.

The projection on signed period $d$ on each length $L$ row block has rank $d$. For a contributing sign column the signed average on each residue modulo $d$ is an average over $j/\gcd(j,d)$ signs with equal repetitions, by the common 2-part. Its absolute value is at least $\gcd(j,d)/j$. The trace-norm hypothesis evaluates the total squared projected mass as $m$ times the total rank up to $o(m^2)$. Dividing by $m^2p_L$ gives (4), the second inequality following since each summand off the divisor set has factor at least $(d/L)^2$. For the improved (3), take the projection onto frequencies attaining every odd prime exponent of $L$. This is orthogonal to the signed period $L/\min S$ space. On every relevant column the latter space takes at least $1/(\min S)^2$ of the squared norm. Only length $L$ can contribute to the first projection. This proves the improvement.

Finally if $j<L$ has positive mass then $L/j$ is an odd integer at least three. Apply (4) with $d=j$. A length carrying more than one quarter must be the maximum, and when that length is two there is no smaller supported type. This proves the claims.

## 3. Quantifiers for near-full Latin tables

In the setting of [quartet transport §§7–8](quartet-transport.md), retain on each axis all but $o(m)$ lists with $o(m)$ holes uniformly. For either colour and any two distinct such lists on one axis let $t$ be the fraction of all rows in their intercalates. Uniformly in all these pairs,
$$
                    \min\{(t-1/4)_+,1-t\}=o(1).                  \tag{5}
$$
If $\Pr(l=j)\ge\delta>0$ for fixed $j$, there are only $o(m)$ rows on open paths or cycles of half-length greater than $j/\delta$, uniformly. Both statements follow by extracting a violating sequence. With a second odd orientation all true closed cycles have even half-length, since on two adjacent edges of the relative walk the two comparisons on the other board alternate as in [odd matching cycles §3](odd-matching-cycles.md). This uses only positions of the cycle.

This is an obstruction on the reduced tables, subject to the reconstruction hypotheses. The estimates allow all bounded cycle masses to vanish. They do not give a four-entry witness from an arbitrary partial Latin table.
