# Gluing repeated roots along two resources

[PROOF, provisional hand proof] This combines the two counts in [root incidence](../root-incidence.md) and [shared output arrays §5](shared-output-arrays.md). We give a finite argument in an arbitrary partial Latin square. A third gluing uses one label and one central edge belonging to different incidences. It adds five edges and five vertices. All three gluing rules can be used repeatedly, in any prescribed order.

## 1. Statement

Use parts of size $n$ and an arbitrary list of distinct triangles
$$
     (a,j,t),\quad (i,b,t),\quad (i,j,c),
                      \qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $m=m(a,b,c)$ for the number of retained triangles at the indicated root,
$$
     P=n^{-3}\sum m\le1,\qquad M_0=n^{-3}\sum m^2 .
$$
For each fixed $e\ge9$, if $M_0\to\infty$ then there are
$$
   \boxed{\quad \Omega_e\big(n^3 M_0^{\lfloor e/3\rfloor-1}\big)
                \text{ distinct sets of $e$ edges on exactly $e+3$ vertices}.\quad}  \tag{1}
$$
This also holds for $e=6$. The configurations have the following prescribed construction. Begin with two triangles on one root. Subsequent pairs can have the same pair of internal labels as an earlier pair, the same pair of central edges, or a label of one and a central edge of the other. The last case uses distinct incidences on both sides. One can also add individual new triangles at any root already used. The lower bound (1) chooses the increments economically. We give counts for more general fixed patterns below. The unqualified term "root" always keeps $b$ as one of its coordinates.

In the half regime, $N=o(n^3)$ and vanishing of one centre sign suffice for $M_0\to\infty$ on the list with both labels in any prescribed fixed-density set by [root incidence §4](../root-incidence.md). That implication depends on the earlier column-mask argument. The finite count here needs no half or centre hypothesis, and does not address $7$ or $8$ edges. In particular (1) under $M_0\to\infty$ is not an unconditional BES theorem.

## 2. Simultaneous pruning

At fixed $b$, use two disjoint sets of indices. An index of type $J$ is an internal label $j$. An index of type $I$ is a central edge, represented by $i$ since $t=P_b i$. Each incidence at a root is an edge $(j,i)$ of a matching. Two elementary injectivity properties will be used.

* At a fixed $b$, the pair $(j,i)$ determines the root since $a=T_j P_b i$ and $c=P_j i$.
* At fixed $b$ and **either** one index, each of $a,c$ separately determines the incidence. For $j$ this is column injectivity of the triangle table. For $i$ the label $j$ is recovered at $(a,t)$ or at $(i,c)$. Thus each of $a,c$ and the other index separately varies injectively as the root varies at that fixed index.

Keep roots with $m\ge M_0/2$. A record is such a root and an unordered pair of its incidences $(j_1,i_1),(j_2,i_2)$. There are at least
$$
 \frac12\left(n^3 M_0-\frac{M_0}2\sum m-\sum m\right)
                    \ \ge\ n^3 M_0/8                             \tag{2}
$$
records for $M_0\ge4$. Each record uses exactly four slots, all including $b$:
$$
        \{j_1,j_2\},\quad \{i_1,i_2\},\quad
                    (j_1,i_2),\quad(j_2,i_1).                     \tag{3}
$$
Type tags are implicit. At one slot a fixed root gives at most one record by the matching property. The mixed slot does **not** prescribe an incidence $(j,i)$, which would determine a unique root.

There are at most $2n^3$ slots. While some slot of positive remaining degree less than $M_0/64$ exists, delete every record there, updating all slot degrees. Each slot pays for deletion at most once. Thus at least $3n^3 M_0/32$ records remain, and at every slot of every remaining record there are at least $M_0/64$ choices, necessarily at distinct roots. This step permits recursion through new records, not just gluing to the first one.

## 3. Adding a record or a single triangle

Begin with any remaining record. The two central edges are distinct, the two labels differ, and the two inputs and symbols internal to the triangles are separated from the outer vertices by the holes at $b$. There are six distinct edges on nine vertices.

For the next pair of triangles choose a slot of any already selected record according to a prescribed pattern. Select another remaining record through it with a new $a,c$, and with every index off that slot new. To see the cost, each used $a$ or $c$ forbids at most one record by fixing a slot index. Each used $J$ index to be avoided rules out at most two records for the new $J$ incidences, by fixing their $I$ partners in the slot. There are no new $J$ incidences in a slot of two labels. The dual rule applies for avoiding previous $I$ indices. These statements also hold for a mixed slot because each new index there is partnered to one of the two fixed indices. Thus only $O(e)$ choices are forbidden when targeting $e$ edges. The holes at $b$ automatically separate all outer inputs and symbols from all central edge endpoints. The fixed $b$ is never an internal label. New arms are distinct from old arms of the same kind by $a,c$ and from those of the opposite kind by the separation.

Let $d$ be the number of fixed $I$ indices of the slot. Both new triangles contribute their arms. They add $2-d$ new central edges. The new vertices are $a,c$, the $d$ new labels and both endpoints of each new central edge. Hence both increments are $6-d$:

| Shared indices | New edges | New vertices |
|---|---:|---:|
| Two labels | 6 | 6 |
| Label and central edge | 5 | 5 |
| Two central edges | 4 | 4 |

An individual triangle can be added at any selected root with both indices fresh, choosing among all its original retained incidences. Each used index forbids at most one, leaving at least $M_0/2-O(e)$ choices. This adds three edges and three vertices. The extra triangle need not belong to a surviving record. Further prescribed slot choices refer only to actual selected records from the pruning step.

Thus for any fixed construction with $r$ new records and $q$ single additions we get
$$
       \Omega_{r,q}(n^3 M_0^{1+r+q})
$$
distinct edge sets. For example, each step after the first has at least $M_0/128$ choices once $M_0$ is sufficiently large relative to the pattern. A fixed edge set gives boundedly many ordered descriptions since all construction data are recovered by assigning its edges, including any repeated middle edges, to the bounded list of positions. The greedy construction also gives one realization of a prescribed sequence with $o(M_0)$ steps, without asserting a uniform count of descriptions for growing sizes.

To deduce (1), write $e=3h+s$ with $s=0,1,2$. When $s=0$, use $h-2$ single additions. When $s=1$ or $2$, use one new record giving $3+s$ new edges and then $h-3$ single additions. These are allowed for $h\ge3$. The count of choices has exponent $h-1$ in all three cases.

## 4. Why these examples do not give a four-edge contradiction

In fact the edge sets selected by this rule alone are $(7,4)$-free. On the abstract incidence triples $(\omega,j,i)$, with $\omega$ carrying the pair $a,c$, the system is linear by §2. There is no loose triangle of incidence triples. To verify this invariant, the four slots of each selected record are pairs of indices from distinct incidences of the record. Any mixed slot $(j,i)$ of that record has no incidence edge $(j,i)$ in the selected system. At creation this holds because the new off-slot indices are fresh and the one possible old mixed slot was already vacant by induction. All later additions use at least one fresh index per incidence. A new loose triangle with exactly one new incidence is impossible since that incidence uses a new root and a fresh index, or two fresh indices for a single addition. With two new incidences their meeting is at the new root and an old incidence would have to contain both fixed indices. That is impossible for a same-type pair, and is forbidden by the vacancy invariant for mixed slots.

Now consider loose triangles of actual edges. Two middle edges cannot occur, since an arm meets just its own middle edge. With one middle edge the two arms must come from the same incidence. Indeed its two endpoints require arms of opposite kinds, which must share their label, fixing the incidence. Without middle edges, three arms of the same kind would give a loose triangle of incidence triples. In a mixture the single arm of the minority kind could meet the other two only at its label, which is not a loose triangle. Thus the only loose triangles are the individual cells. A fourth selected edge meets the six vertices of a cell in at most one vertex by linearity of the incidence triples and the separations above. Every linear four-edge set on at most seven vertices has a loose triangle, as explained after [shared output arrays (8)](shared-output-arrays.md). This proves the assertion. Additional edges of the host are not restricted by this abstract check.


## 5. A different sufficient condition for seven or eight edges

There is a direct estimate when large multiplicity dominates an operator norm. It uses completions in the ambient square, even if they are outside the list. Write $s_1\le s_2\le s_3$ for the three **ordinary**, unnormalized operator norms of the signs $f,g,h$ in increasing order. Write $N_q^\triangle$ for unordered sets of $q$ host edges on at most $q+3$ vertices containing a loose triangle. Then, without any centre assumption,
$$
 \begin{split}
   7N_7^\triangle&\ge \tfrac12 n^3
             \max_{1\le l\le3}\left[l M_0-(2l+\textstyle\sum_{d\le l}s_d)P\right]_+,\\
   28N_8^\triangle&\ge \tfrac12 n^3
             \max_{2\le l\le3}\left[(l-1)M_0-(2l-1+\textstyle\sum_{d\le l}s_d)P\right]_+ .
 \end{split}                                                       \tag{4}
$$
In the first inequality we simply count completions, so using all three shadows may help. To count configurations with **exactly** eight edges on eleven vertices one may use two different shadows, as discussed below.

For an unordered pair of representations at a root, the six distinct edges determine their root and the two representations uniquely. Indeed the only two loose triangles are the two cells, as in §4 and [Wu–Peng map §4](wp-map.md), and the vertices shared between the two triangles are their three outer vertices. There are $n^3(M_0-P)/2$ such prisms. For each, consider the six potential extra pairs
$$
       (i_u,j_v),\qquad (j_u,t_v),\qquad(i_u,t_v)
                   \qquad(u,v\in\{1,2\},\quad u\ne v).
$$
Every occupied pair gives a new edge with third vertex outside the prism. For example $(i_1,j_2)$ cannot be completed by $t_1,t_2,c$ by uniqueness at $(i_1,t_1),(j_2,t_2),(i_1,c)$ respectively. The other cases use the same three exclusions with axes permuted. The completions are all distinct, since their two old vertices recover the chosen pair.

At a fixed root the two index sets in any of the three shadows have size $m$ each. The diagonal $m$ entries are occupied. The total off-diagonal count is therefore at least
$$
                    (m^2-s_d m)/2-m
$$
by testing the sign against the two incidence vectors. Sum over roots and the $l$ chosen shadows. Each off-diagonal entry contributes one completion at one unordered prism. If there are $r$ completions there, one obtains $r$ sets of size seven and $\binom r2\ge r-1$ of size eight. The two new vertices need not be distinct when using the same shadow. A fixed final set can be counted at most $\binom q6$ times by selecting its original prism. This proves (4).

If $N=O(n^2)$ and $M_0\to\infty$, the error of requiring different shadows for the second count is $O(n^3)$. For the two crosses in one shadow to be simultaneously occupied is a both-positive angle at the corresponding **outer** vertex of the prism. At most $12N$ ordered angle records occur per axis, and each allows at most $n$ choices of a remaining outer vertex, fixing both cells. For example, for the two $F$ crosses at $c$, the records give $c,i_1,j_1,i_2,j_2$. Choose $b$ and then $t_u=P_b i_u$, $a=T_{j_1}t_1$. Thus the number of prisms with any such pair is $O(nN)$. Taking different shadows gives two new vertices in different parts, hence exactly eleven vertices. For seven the vertex count is always ten. In particular $s_1 P=o(M_0)$ gives $\Omega(n^3 M_0)$ seven-edge sets, and $s_2P=o(M_0)$ gives the same order for eight, when $M_0\to\infty$. The bounds in (4) alone use neither an asymptotic count nor removal of exceptional angles. The conditions on the norms are additional assumptions. Multiplicity divergence by itself does not verify them.


## 6. Finite checks

[DATA] [check_mixed_incidence.py](check_mixed_incidence.py) performed 1,428 pruning tests on 476 host and list combinations, including auxiliary thresholds two and three to exercise nontrivial removals. It checked the required injections at 3,777 pairs of central edges, 4,235 pairs of labels and 8,099 mixed pairs, including 821 mixed pairs used by more than one record. The separate abstract check built 122 constructions including all sizes from 9 to 30 and several recursive gluings. All 1,492,059 four-edge subsets in these tests had at least eight vertices.

[DATA] [check_prism_completions.py](check_prism_completions.py) checked 4,766 prisms on 124 boards. It recorded 14,146 seven-edge sets, 16,214 eight-edge sets and 14,065 two-completion choices on distinct axes, checking the third vertices and the multiplicity factors directly. Ten tests planted all representations at the zero root in randomly thinned binary addition tables of orders 16 and 32. The comparison used 2,745 numerical operator tests, with 30 positive lower bounds for seven and 15 for eight across the possible values of $l$. The spectral values use numerical Jacobi rotation. The counting inequalities in the text are exact.

