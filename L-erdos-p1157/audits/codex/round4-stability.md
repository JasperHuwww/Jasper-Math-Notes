# A9. From the two-shadow bound to symmetric stability

Independent hand check of [linear stability §§1–5](../../linear-stability.md), 2026-12-29. I find the deduction sound given the one-shadow and paired estimates reviewed [here](round4-thin.md), including the comparable-size variant. This is a quantitative approach to the symmetric threshold. It leaves equality in the limit open. In the normalization of that note $d=6|\mathcal H|/n^2$, so the threshold is $1/3$, corresponding to $|\mathcal H|/n^2=1/18$.

## 1. Qualitative entry and choice of scale

Write $s=\sigma+\Delta+(d-1/3)_+$, $\partial=(1/3-d)_+$, $t=\log^* v$, $v=n/(1+N/n^2)$. If no pair of constants works, choose a failure at $C=j,c=1/j$. Then $s>j\partial$ and $\sqrt t>j\log(j/s)$, so $t\to\infty$ and $\log^2(1/s)=o(t)$ because $s$ is bounded. In particular $N=o(n^3)$. Once $s\to0$, $1/v=o(s^A)$ for every fixed positive $A$. One may take a decreasing subsequence for the error parameter in the paired estimate.

Here is a check of the qualitative input from [half cap §§2–3,6](../../half-cap.md). In the symmetric table any two distinct triples through a label leave disjoint pairs, hence reciprocal crosses have distinct completions. A single underlying triple contributes only boundedly many repeated records. This bounds the ordered reciprocal count by $O(n^2+N)$ even on a rectangle with overlapping row and column sets. For link angles with two occupied joins sharing a vertex, using the same completing triple would reuse the two vertices of a link edge. For disjoint joins a common completion is impossible by size. Every excess join is thus charged with bounded multiplicity to a counted four-set. This gives
$$
3(n^3T_F/6-|\mathcal H|)\le\sum_x\binom{\deg_{\mathcal H}(x)}2+O(N),
\qquad T_F\le D/4+o(1)
$$
where $D=E_x(d_F(x))^2$ uses normalized shadow degrees.

The one-shadow estimate at each fixed tolerance gives the positive rectangle cap. Refine both sides of any bad rectangle in one common partition, with a fixed energy gain per step. Truncation of the finitely many block averages at $1/2$ costs $o(1)$ in normalized mass. Taking tolerances slowly to zero yields a symmetric model $W$ between zero and $1/2$. Replacing one edge at a time against the other two at a frozen vertex preserves the triangle and path densities up to $o(1)$. Thus
$$
0\le E W_{12}(1/2-W_{13})(1/2-W_{23})
  \le (d-3D)/4+o(1).
$$
Since $D\ge d^2$ and $\partial=o(s)$, necessarily $d\to1/3$ and $D-d^2\to0$.

For $B=1-2W$ the induced path density $E B_{12}B_{13}(1-B_{23})$ is $o(1)$. Inserting $1=B_{23}+(1-B_{23})$ bounds $E B_{12}B_{13}(1-B_{13})$ by the sum of two permuted path densities. Averaging over vertex 2 and using degree concentration gives $E B(1-B)=o(1)$, justifying rounding. A typical neighbourhood has size $(1/3+o(1))n$, negligible missing internal mass and negligible boundary by the two roles of a vertex in an induced path. Take one such neighbourhood, then a second such pivot outside it with negligible overlap by the first boundary bound. The remaining third is almost complete by degree concentration. In the true shadow each part has negligible internal mass by cut approximation. Hence some partition loses $o(n^2)$ triples and a maximizing one does too. For its largest excess over $n/3$ equal to $hn$, the smaller parts have product at most $(1/3-h/2)^2n^2$. The positive half cap and crossing mass force $h=o(1)$, whence $\Delta\le 2h=o(1)$. This establishes $s\to0$ without asserting uniqueness of the partition.

## 2. Errors at scale s

The crossing mass is $n^2(1/18+O(s))$. For each of the three shadows apply paired refinement to the crossing table with the appropriate row part. The other incident shadow also has density at least $1/2-O(s)$. The upper model error is $o(sn^2)$ in cut norm. Its total deficit from $1/2$ is $O(sn^2)$, which gives the weaker two-sided approximation by the constant. Taking the rows with positive degree excess first, then using the signed total, proves (3). In particular only $O(sn)$ vertices can miss the fixed regularity threshold.

If at least $c_0sn$ vertices have more than $.17n$ neighbours in one part, the corresponding full-shadow rectangle has density at least $.505$ eventually, since $.17/(1/3)=.51$. Take that set as the whole row set for [one shadow §3](../../one-shadow-splits.md) with $a\ge c_0sn$, $b\sim n/3$, $c=n$, and fixed $\delta=.005$. Its initial partition has one part. The normalized count is $O(1/(s^2v))$ but the reciprocal of the positive lower bound has iterated logarithm $O(1+\log^*(1/s))=o(t)$, since the number of stages stays bounded. These bounds conflict. Taking the finite union over parts proves (4). A version with the width in the number of stages would require a new check.

## 3. Paying for the exceptional vertices

Take the ordered contrary list of size $D_0\ge c_0 sn^2$ from §3 of the source. It gives zero-one masks on each of $(x,u)$ and $(x,v)$ by linearity. In the product of crossing rows at $x,u$, freeze $u$ for the first replacement and $x$ for the second. The other factor and the list mask separate, so the cost is $o(sn^3)$ even though the list is chosen using the host. For $p,q\in[0,1/2]$, $pq\ge(p+q)/2-1/4$. The two parts together contribute at least
$$
 k_x+k_u-(n-|X_i|)/4\ge k_x-2\tau n
$$
per list entry in the summed bound, up to the integrated error. For the other endpoint use $pw\ge w/2+p-1/2$ for $w\in[0,1]$ and freeze $v$. Its contribution is at least
$$
 .01n+2k_x-(n-|X_i|)/2\ge (.01-3\tau)n.
$$
Both estimates hold eventually since $\Delta=o(1)$ and $\tau=10^{-4}$ is fixed. The excess $(.01-5\tau)nD_0$ exceeds the allowable $o(sn^3)$, proving (5). By (4), outside a further $o(sn^2)$ triples, the third vertex then has full shadow degree at most $.19n$. Its triple degree is at most $.095n$.

At one exceptional pivot with two distinct large types of link edges, each of the three different-part joins contributes at least half the product of the type sizes minus $O(sn^2)$ by the constant cut approximation. The endpoint sets are actual sets because the link is a matching. Thus two types of size at least $\eta n$ force excess at least $\eta^2n^2/4$ for large $n$. Summation permits only $o(sn)$ such pivots for fixed $\eta$. At the remaining $O(sn)$ exceptional pivots the discarded types cost at most $2\eta n$ each. Sending $\eta$ to zero justifies moving vertices according to their largest type. Edges with two exceptional vertices cost $O(s^2n^2)$ by linearity.

## 4. Closing the estimates

After deleting the $b=O(sn)$ low-degree vertices, the new crossing table has comparable sides and both requisite densities in every orientation. The original $N$ remains an upper bound. Reapply the paired estimate, now to the smallest two sides, and use the deletion price to obtain
$$
 (1/18-o(s))n^2\le |\mathcal H|
 \le n^2/18-(1/9-.095)nb+b^2/18+o(sn^2).
$$
The strict margin $1/9-.095=29/1800$ forces $b=o(sn)$. Reinsertion and maximality give $\sigma=o(s)$, and the same estimate bounds the positive density excess by $o(s)$. Returning to the original two smaller parts gives
$$
 1/18-o(s)\le \tfrac12(1/3-\Delta/4)^2+o(s)
              =1/18-\Delta/12+\Delta^2/32+o(s).
$$
This contradicts the definition of $s$. Adding the largest normalized crossing cut discrepancy to $s$ in the initial contradiction is legitimate. Qualitative convergence remains valid. The paired estimate controls the positive discrepancy, and the just-proved mass and size estimates control the negative discrepancy at the same scale.

The argument obtains existence of absolute constants for the claimed rate. It does not evaluate them or give a positive gap below the threshold.
