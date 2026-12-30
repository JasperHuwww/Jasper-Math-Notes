# Odd divisors restrict the cycle distribution in a near-full table

[PROOF, provisional hand proof] For [checker lift §1](../checker-lift.md) and [orbit rigidity §1](../orbit-rigidity.md). We assume only the odd signing $F$ of the row-column positions. No other signing, cycle sign or internal chord is used in §§1–3. In particular this is a restriction on unsigned cycle counts imposed by **one** sign array. Use the normalization in [odd cycles §1](odd-cycles.md).

## 1. Statement

Fix two distinct symbols $s,t$ in a partial Latin table of order $m$. Let $f_e$ be the number of rows on closed alternating cycles of length $e$ in row units, divided by $m$. Open paths do not contribute. Choose **one** closed cycle $C$ of length $d$. Let $H_X,H_Y$ be the respective sums of ordinary missing degrees over its $d$ rows and its $d$ columns. A hole inside the block contributes to both sums. For any odd divisor $k$ of $d$ set
$$
          q=d/k,\qquad h_e=\gcd(k,e/\gcd(e,q)).
$$
For each cutoff $B\ge1$ we have
$$
 \boxed{\displaystyle
   \sum_{e\le B} f_e\big((k/h_e)^2-1\big)
    \le k-1+\frac{(4k-3)H_X+(k^2-1)B(H_X+H_Y)}m .}              \tag{1}
$$
In a full table take $B=m$ with zero error. In a partial table the error tends to zero for fixed $k,B$ and $H_X+H_Y=o(m)$. No bound on $d$ itself is required under this local condition. Transposition permits interchanging $H_X,H_Y$ in the first error term.

In particular let $p$ be any odd prime dividing $d$, $a=\nu_p(d)$. Then $k=p$ gives
$$
          \sum_{\substack{e\le B\\\nu_p(e)<a}}f_e
                    \le \frac1{p+1}+o(1) .                       \tag{2}
$$
Thus a single length-six cycle on typical **rows and columns** forces $f_2\le1/4+o(1)$. This is independent of the positive-cycle estimate of [odd short §4](odd-short.md). The limit in (2) uses fixed $p,B$ and the local missing-degree condition.

## 2. Proof

Fill missing entries by zero. Multiply each column belonging to a closed cycle by its $s$-matching sign, and leave the other columns unchanged. Call the resulting matrix $A$. Two different rows of missing degrees $u,v$ have inner product at most $2(u+v)$ in absolute value. Indeed match columns from the first row to columns in the second row by common symbols. The resulting partial permutation has at least $m-u-v$ arrows. The products of the two row entries at the two ends of each arrow cancel if both are nonzero, by the odd signing. At most $u+v$ arrows have just one nonzero end by injectivity and the two types of missing cross. The two complements of domain and image cost at most $2(u+v)$ in total when comparing the sum of endpoint products with twice the inner product. This proves even the bound $3(u+v)/2$.

Index $C$ cyclically. Write $r_i=A_{i,i+1}$ and $R=\prod_{i\in C} r_i$, identifying each index with its matched pair. Extend $r_i$ periodically. Use the sum of $k$ distinct signed rows
$$
           S=\sum_{j=0}^{k-1} c_j A_{jq,*},\qquad
           c_j=R^j\prod_{0\le i<jq}r_i .
$$
The coefficients are $k$-periodic since $R^{k+1}=1$. Pairwise orthogonality with the above error gives
$$
                \|S\|_2^2\le km+4(k-1)H_X.                      \tag{3}
$$
Every column except at most $H_X$ contributes at least one, since a sum of $k$ signs is odd.

On any **other** closed cycle $D$ of length $e$ with both cross blocks intact, write $r'_v$ for the successor signs and $R'$ for their product. By the two odd tests of [odd cycles (1)](odd-cycles.md),
$$
                 A_{i+1,v}=r_i r'_v A_{i,v+1},
                       \qquad i\in C,\ v\in D.                   \tag{4}
$$
Indeed the $t$ test relates $A_{i,v+1}$ and $A_{v,i+1}$, and the $s$ test negates the latter to $A_{i+1,v}$. Put $l=e/\gcd(e,q)$. For a fixed column $v$ on $D$, the summands $b_j=c_j A_{jq,v}$ in $S_v$ therefore satisfy
$$
                      b_{j+l}=R^l (R')^{lq/e} b_j.
$$
This follows by iterating (4) for $lq$ steps, a multiple of $e$. The multiplier must be positive since translation by $l$ on the $k$ residues has odd order and the summands are signs. Thus there are $h_e$ orbits, each of size $k/h_e$, with constant summands. As $h_e$ is odd, $|S_v|\ge k/h_e$.

For $D=C$ the claimed extra cost is zero because $h_d=k$. The number of columns in other length-at-most-$B$ cycles with either cross block damaged is at most $B(H_X+H_Y)$, since each damaged cycle uses a different incident hole. All undamaged columns just tested already pay their baseline one. Adding the extra costs to $m-H_X$, losing at most $(k^2-1)B(H_X+H_Y)$ from damaged cycles and comparing with (3) proves (1).

## 3. Uniform implications for the near-full regime

Let the total number of ordinary holes be $H=o(m^2)$. Uniformly for each ordered pair of symbols and each fixed $d$ with $f_d\ge\eta>0$, there is a $d$-cycle with $H_X+H_Y\le 2dH/(\eta m)$. Indeed these degrees sum to at most $2H$ across the disjoint cycles. Thus (1) applies to every such pair with $o(1)$ error for fixed $B$. For example
$$
           \sup_{s\ne t} f_6(f_2-1/4)_+ = O(H/m^2)
$$
with an absolute constant, by taking $B=2,k=3$ and using $\eta=f_6$ when positive.

Along any sequence of symbol pairs take a subsequence so each fixed $f_e$ converges to $u_e$. The possible escape into paths and growing lengths means $\sum u_e\le1$. For every $d$ with $u_d>0$ the left hand side in (1), with $u$ in place of $f$ and summed over **all fixed lengths**, is at most $k-1$, by taking limits at fixed cutoff first. In particular for every odd prime $p$ and each $a\ge1$ represented as $\nu_p(d)$ the total mass in lower valuations is at most $1/(p+1)$. If $u_2=\alpha>0$, the odd part $k$ of every supported $d$ satisfies $k=1$ or $k\le1/\alpha-1$, by applying (1) at $e=2$. This last assertion bounds **odd parts**, allowing unbounded powers of two.

## 4. A single atom eliminates escape at typical pairs

For $e\ge2$ let $\rho$ be the row fraction on $e$-cycles of a **specified** sign $R_D$. Let $k\ge2$ be any integer with $k\rho>1$ and put $L=(k-1)e+1$. Let $h_s,h_t$ be the numbers of missing incidences of the two symbols and $H$ the total ordinary hole count. Then
$$
 1-\sum_{2\le d<L} f_d
 \le \frac{2L(4(k-1)+k^2 e)H}{(k^2\rho-k)m^2}
                      +\frac{L(h_s+h_t)}m .                     \tag{5}
$$
In particular if $H=o(m^2)$ and $h_s+h_t=o(m)$, any atom $u_e>0$ in §3 forces **all** the limiting mass into bounded lengths, with no tail at all beyond some fixed cutoff. Take the more frequent of the two signs at each size and any fixed $k>2/u_e$.

To prove this, use any segment of $L$ consecutive **distinct** rows linked by $P=M_s^{-1}M_t$. Each row must have its $s$-match. The last row need not have its $t$-match. Normalize all columns on the $s$ matching as in §2. Use the rows at positions $0,e,\ldots,(k-1)e$, with coefficient at $je$ equal to the running product of $r_i$ up to that point times $(R_D)^j$. Define $H_X,H_Y$ on the entire segment and its $s$-matched columns. Every cycle of the specified type is disjoint from the segment since $L>e$. On an intact pair of cross blocks (4) applies at every step up to the last row, making all $k$ summands equal at each column in the cycle. Therefore
$$
           k^2(\rho m-e(H_X+H_Y))\le km+4(k-1)H_X.
$$
This time no parity of $k$ is needed. A segment is determined by its start row. The sums of $H_X$ and $H_Y$ over all such segments are each at most $LH$ by injectivity at each step. This bounds the fraction of valid starts by the first term of (5). A row on no short cycle failing to start such a segment must encounter a missing step. The partial permutation $P$ has at most $h_s+h_t$ missing domain elements. A failure among the first $L-1$ steps therefore costs at most $(L-1)(h_s+h_t)$ starts, and the extra demand of an initial $s$-match costs at most $h_s$. This proves (5).

For all ordered pairs except $o(m^2)$ the symbol missing-degree condition holds uniformly by averaging. Moreover for any fixed $e$ the conclusion that $f_e$ is bounded below away from zero already limits the mass on **long closed cycles** without this condition, by the first term of (5) alone. The extra term is needed for paths.

## 5. A gap above one quarter for the intercalate fraction

Assume $H=o(m^2)$. For any fixed $\epsilon>0$, all but $o(m^2)$ ordered symbol pairs satisfy
$$
                       f_2\le1/4+\epsilon\quad\text{or}\quad
                       f_2\ge 1-\epsilon .                     \tag{6}
$$
Only the $F$ signing is used. To see the single-pair mechanism choose $e=2$, negative sign (all length-two cycles are negative) and $k=4$ in (5). Whenever $f_2\ge1/4+\epsilon$, the fraction outside lengths two through six is
$$
                     O_\epsilon(H/m^2)+(7/m)(h_s+h_t).
$$
An atom at three, five or six is impossible by (2) with $p=3,5,3$ respectively. Quantitatively their fractions are $O_\epsilon(H/m^2)$ by choosing the least costly cycle at each length as in §3. Finally [odd short (2)](odd-short.md) gives $\sum_{s\ne t} f_2 f_4\le 6H$, so the length-four contribution vanishes in mean on the selected pairs. This proves (6). In fact
$$
               \sum_{s\ne t:\ f_2\ge1/4+\epsilon}(1-f_2)
                                      = O_\epsilon(H).           \tag{7}
$$
The gap is for the row fraction at a **pair**. It does not exclude a positive density of pairs with $f_2$ near one. The [dense directions](dense-directions.md) obstruction requires a suitable family with many of its **internal** pairs of this type.

## 6. An exact parity check on multiplicities in a full table

Assume a full table of order $m>2$, odd signs in the row-column orientation and **even** lengths at the chosen pair (for instance by a second signing). Then the number of cycles of **each** length is even.

For the proof let $D_s$ be the signed permutation with sign from $F$ on the $s$ matching, with rows indexed by the rows of the Latin table. The matrix $K_s=F D_s^\top-I$ is real skew symmetric by the matched test. Also $F^\top F=mI$ by §2 with no holes. Let $K(z)=K_s+zK_t$ and $U=D_s D_t^\top$. Hence
$$
 K(z)^\top K(z)=(m-1)(1+z^2)I+
                           z\big(m(U+U^\top)-2I\big).             \tag{8}
$$
The determinant of the left side is a fourth power over the real polynomials since the determinant of an even-dimensional skew matrix is the square of its Pfaffian. On a $d$-cycle the product of signs is $-1$ by [odd cycles §2](odd-cycles.md). Thus its eigenvalues under $U$ are the roots of $w^d=-1$, all nonreal since $d$ is even. Each conjugate pair contributes twice the same factor
$$
                 (m-1)(1+z^2)+z(m(w+w^{-1})-2).
$$
Different conjugate pairs have disjoint root sets. No factor has a repeated root. Indeed this would require $w+w^{-1}=2$ or $4/m-2$. The first is impossible. The second would be a rational algebraic integer, hence an integer, forcing $m=4$ since $m>2$. But then $w+w^{-1}=-1$ gives order three, impossible for a root of $w^d=-1$.

It follows that each conjugate pair occurs with even multiplicity among the cycles. For each present length $d$ choose a primitive $2d$-th root. It occurs precisely at odd multiples of $d$. Descending through the lengths proves the assertion. This argument uses exact fullness. It gives no approximate divisibility by itself.

## 7. Verification boundary

[Finite checker](check_odd_rows.py) tested 86,096 cross-block column inequalities and 61,664 segment identities at lengths through 18. It also tested the matrix identity (8) at three integer values on representatives of the observed cycle types for Paley skew sign matrices and the multiplicity constraint for compatible derangements. These derangements need not extend to an entire Latin table. The finite counts for full covers are in [odd full](odd-full.md). The arguments for near-full density and the determinant factorization are hand proofs.

[Odd collisions](odd-collisions.md) combines (7) with an independent restriction on the graph of almost entirely intercalate pairs to bound the total number of intercalates.
