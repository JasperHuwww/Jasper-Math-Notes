# Simultaneous balanced packings of actual loose triangles

[PROOF, provisional hand proof] We apply [rooted triangle chains §§1–3](rooted-triangle-chains.md) and give a direct rounding argument. The extra rows on the same pair may coincide unless the additional assumption in §4 there is available. The triangles in a packet are distinct even with that coincidence.

## 1. Statement

Let $A$ be a partial Latin table on three $n$-sets. An unordered loose triangle has one meeting point on each axis. Write these as $(p,b,z)$. Its three cells are recovered from their pairs. The cell on $b,z$ is its root for the first axis, and likewise on the other axes. Thus the same set of triangles can be used as the list of flags in any order.

Use an arbitrary list $\mathcal L$ of these triangles, an arbitrary colouring in a bounded palette and a prescribed family $\mathcal F$ of $\exp(o(n^3))$ real functions of modulus at most one on the list. Fix $h\ge2$ and $d=h^2$. Make a fixed positive number $m$ of passes in any prescribed orders of axes. In each pass there is a packing of the list by disjoint monochromatic blocks of $d$ triangles, leaving $o(n^3)$ unpacked. In the notation of rooted triangle chains a block has the following positions:
$$
\begin{array}{c|c|c}
 \text{position}&\text{three meeting points}&\text{opposite pair at the first point}\\ \hline
 i &(p_i,b,z)&(s_i,t_i)\\
 ij,+ &(p_i,b,z_{ij}) &(s_j,t_i)\\
 ij,- &(p_j,b_{ij},z)&(s_j,t_i) \qquad(i<j).
\end{array}                                                       \tag{1}
$$
In the last column the opposite pair joins the two points in the other parts on the arms through the indicated first point. The two extra flags for a given pair have different first points. All the indicated triangle positions are different by the distinctness in the chain theorem. In particular every first point in a block occurs exactly $h$ times among the meetings in that part.

For prescribed positions $i_1,\ldots,i_m$ in the respective passes let $\mathcal L(i_1,\ldots,i_m)$ be the triangles assigned those positions in all the passes. Uniformly for $g\in\mathcal F$ and all choices of positions,
$$
      \sum_{\mathcal L(i_1,\ldots,i_m)}g
                 =d^{-m}\sum_{\mathcal L}g+o(n^3).               \tag{2}
$$
At the same time the bipartite graph of triangles against selected blocks in all passes, with edges for membership, has girth at least $c(h,m)\log n$. No cycles are ruled out in the original Latin table by this condition.

One may include in the palette the three bits recording whether each opposite pair is occupied in a fixed containing table $E$. Hence for a given block and the active axis the whole triangle of positions $(s_j,t_i)$, $i\le j$, has the same occupancy bit in $E$. Under $N(E)=o(n^3)$ we may discard $o(n^3)$ triangles and use only blocks where all three bits are zero, also requiring the two reverse holes per pair of rooted triangle chains (2). In an actually free host no discarding is necessary for the hole tests. The packing itself can still leave $o(n^3)$ triangles.

## 2. Bounded pair loads and girth

For any two distinct prescribed triangles there are $O_h(n^{h-2})$ candidate blocks containing both, counting their ordered descriptions. Fix their positions. Once $b,z$ are known a main position fixes its index value $p_i$ and an extra position fixes both $p_i,p_j$. For example at $ij,+$ the meeting point $p_i$ and the label $z_{ij}$ recover $s_j$ by the rule at $(p_i,z_{ij})$, then $p_j$ by $z$. At $ij,-$ the point $p_j$ and column $b_{ij}$ give $t_i$, then $p_i$ by $b$.

With a main position or two extras of opposite signs, $b,z$ are known and at least two index values are fixed. Two different extras of equal sign specify at least three indices, leaving at most $n$ choices of the missing root coordinate before using those three. This proves the bound, including $h=2$.

During all passes the graph of triangles against previously selected blocks has maximum degree at most $D=\max(m,d,2)$. Take $L=\lfloor\log n/(3\log D)\rfloor$. Forbid a candidate when two of its triangles have distance at most $L$ in that graph. A new cycle of length at most $L$ would have used such a pair in its last added block. At any one time the number of forbidden candidates is at most
$$
                 O_{h,m}(n^3 D^L n^{h-2})=o(n^{h+2}).
$$
Every remaining list of size at least a fixed $\epsilon n^3$ still contains an allowed block for large $n$, even after dividing it into any fixed number of classes and asking for a single class. Indeed the largest class has positive density in the original $n^3$ denominator, so the count of rooted triangle chains in it beats the exclusion. In the scarce case the reverse-hole exclusion works by the same uniform argument. All these estimates permit choices depending on the entire previous history.

## 3. Balancing all the positions directly

First perform just one pass. For each profile $g$ and position $i$ track a discrepancy $S_{g,i}$, initially zero. A new ordered block with triangles $v_j$ contributes
$$
                  a_{g,i}=g(v_i)-d^{-1}\sum_j g(v_j).
$$
Include negatives and the constant one in the test list. Fix $0<\lambda<1/4$. Use the potential $\sum_{g,i}\exp(\lambda S_{g,i})$ and let $w_{g,i}$ be the normalized current summands. At each step colour the remaining triangles further, by binning the $d$ quantities
$$
                      c_i(v)=\sum_g w_{g,i}g(v)
$$
into intervals of width $\lambda/d$ in $[-1,1]$. This uses a bounded number of new colours. Select a monochromatic allowed block if at least $\epsilon n^3$ triangles remain. The weighted mean $\sum_{g,i} w_{g,i}a_{g,i}$ is at most $\lambda$, by comparing each $c_i(v_i)$ with the block average of $c_i$. Since $|a_{g,i}|\le2$, Taylor's bound $e^u\le1+u+u^2$ for $|u|\le1/2$ gives potential growth at most $1+5\lambda^2$.

After at most $n^3$ steps every absolute discrepancy is at most $\lambda^{-1}\log(2d(|\mathcal F|+1))+5\lambda n^3$. Uncovered triangles cost another $\epsilon n^3$. Use fixed $\epsilon,\lambda$ first, then a slow diagonal to zero. This proves (2) for one pass, simultaneously with the short-cycle exclusion. For the next pass multiply each test also by all position indicators of earlier passes and their joint indicators. This only multiplies list size by a constant. Iteration proves (2).

## 4. What the balance controls

In particular one may ask for the full marginal in total variation, in $n^3$ units, on **any** of the finitely many single cells of a loose triangle or any pair of its meeting points. Include all sign tests on that marginal. There are at most $2^{O(n^2)}$ such tests per choice, and taking the supremum gives the unhalved $\ell^1$ error. Arbitrary products of a bounded number of such tests are allowed, as are tests on one of the opposite pairs. A partition into joint positions can therefore look uniform on all these marginals, in the presence of the exact duplicate opposite pairs in (1). There is no comparable assertion against all subsets of the triangles after seeing the packing.

With the three bits in §1 this division keeps track of actual counts. For $A=E$ the sum of the three active-axis bits over the full triangle list equals $12P+2D_7$ for unordered Pasches $P$ and seven-point four-sets $D_7$, by [three root tests (8)](three-root-tests.md). In a single pass in the corresponding orientation the sum of that bit over its triangles is $h^2$ times the number of its occupied blocks, up to the number of uncovered triangles. At zero witnesses all three resolutions consist solely of blocks carrying upper triangular hole patterns. This reduction is at fixed positive losses. It cannot certify a single witness by ignoring the uncovered triangles.
