# Six integral roles at quadratic count by averaging local prism bounds

[PROOF conditional on ordinary scarcity, provisional, priority independent review] This removes the additional moment restriction of [transported prisms](transported-prisms.md) at quadratic count. We pay a length cost. The argument uses the local hand proof in [ordinary scarcity §§1,3](../ordinary-scarcity.md), including its external and local dependencies, in §5 below. It does not claim independent verification of that entire input.

## 1. Statement

Use the notation of [transported pairs §1](transported-pairs.md). Suppose
$$
             |T|/n^2\to1/2,\qquad N=O(n^2),\qquad R=o(n).          \tag{1}
$$
Under ordinary scarcity the last assumption follows from the second since $R\le1+\mathcal N/n^4$ and $\mathcal N=o(n^5)$. For every fixed $\epsilon,\alpha>0$ the two six-role assignments of transported prisms §1 hold, at comparison lengths at most
$$
                               C_{\epsilon,\alpha} R^\alpha .
$$
In detail, in one version each owner and each hole role separately has no repetitions, and each covers all but $\epsilon n^2$ of its possible values. In another version take three rounds, each partitioning all but $\epsilon n^2$ actual entries into loose triangles, with no hole reused in any of the three projections even over the three rounds together. Each projection misses at most $\epsilon n^2$ holes in total. In either version obtain $\gg_{\epsilon,\alpha} n/R$ batches with no triangle used twice. The separate comparison prohibitions hold. There is no assertion of disjointness of word proofs. The threshold in $n$ can depend on the bound for $N/n^2$.

We may assume $0<\alpha<1$. The idea is to use nearly constant volumes in place of exact symmetry of the matching inputs. Uniform half degrees and near equality under the actual matchings enforce the required constancy at a suitable scale. To sum the local four-entry budgets we use a sparse form of the prism estimate in each box.

## 2. Two error levels and a common radius

Take the blocks and the induced table $T'$ of transported pairs §2, on the retained letters. Use all three estimates (3)–(5) there, and denote their error bounds in normalized units and the removed fractions by at most $\delta$. These can all be made arbitrarily small. Let $D$ bound the diameters, and let every block have size at least $n/(C R)$, with $C\ge2$ fixed after choosing $\delta$. Both $D$ and $C$ have the bounds there, so $D\le C(1+\log R)^C$ after enlargement of $C$.

On each retained axis take a representative in each block. Let $d$ between letters be the original word distance of the two representatives. This extended pseudometric is constant on block products, and comparison lengths in the original metric are at most $d+2D$. For two entries sharing one letter, the distances between their respective letters on the other two axes differ by at most
$$
                               L=4D+2
$$
when finite, and are simultaneously infinite otherwise. This follows from the two Latin distance inequalities. Let $B_s(v)$ be the closed ball **among the retained letters on that axis** and write $V_s(v)=|B_s(v)|$.

Fix a small $\tau>0$. There is $B=B(\alpha,\tau)$ independent of $\delta$ such that at a common radius $r$ the following properties hold.

1. Outside at most $\tau n$ letters in total, $V_{4r}(v)\le B V_r(v)$.
2. We have
$$
    \frac1n\sum_v \frac{V_{r+L}(v)-V_r(v)}{V_{r+L}(v)}
                                      \le \delta .                \tag{2}
$$
3. The length satisfies $r+2D\le C_{\alpha,\delta,\tau}R^\alpha$.

To prove this take $S_0\ge 2L$ a large fixed multiple of $L/\delta$ (the multiple may depend on $\alpha$), and
$$
        k=\left\lceil(\alpha/2)\log_2(CR)\right\rceil,\qquad
                  S_i=2^iS_0\quad(0\le i<k).
$$
For each letter the sum of $\log(V_{8S_i}(v)/V_{S_i}(v))$ over these indices is at most $3\log(CR)$ by telescoping. Thus for some $S=S_i$ the sum of these logs over all letters is at most $C_1 n/\alpha$ for an absolute constant $C_1$. Taking $B=\exp(C_1/(\alpha\tau))$ gives property 1 for **every** $r\in[S,2S]$. The mean over $r$ in this interval of the left side in (2) is at most $C_1L/(\alpha S)$, by bounding each relative increment by the log increment and integrating the translate difference of $\log V_s$. This proves property 2 by the initial choice of $S_0$. Finally $2S\le 2S_0(CR)^{\alpha/2}$, and the factor polynomial in $1+\log R$ is bounded by a constant times $R^{\alpha/2}$. Importantly, making $\delta$ smaller may increase $C$ and the number of scales, without increasing the required $B$.

## 3. Ball volumes concentrate

Put $V_x=V_r(x)$, with the same convention for the other axes. For each fixed $x$, since the ball is a union of blocks, (4) of transported pairs gives
$$
           \sum_b\left||B_r(x)\cap N_F(b)|-V_x/2\right|
                              \le\delta n V_x                     \tag{3}
$$
using $T'$ for all tests. The same holds for the two other axes and their permutations. For an actual entry $(x,b,z)$ of $T'$,
$$
             |B_r(x)\cap N_F(b)|
                  \le |B_r(z)\cap N_H(b)|+ V_{r+L}(z)-V_z ,       \tag{4}
$$
and conversely with $x,z$ transposed. Indeed the link at $b$ is a bijection of its domain to its image with the stated additive distortion.

Write $t=\sqrt{\delta}<1/16$. Outside $O(t n^2)$ entries in each orientation, both deviations in (3) are at most $t$ times the corresponding volume, and both shell terms are at most $2t$ times the volume at radius $r$, by (2). For instance a letter bad in (2) at threshold $t$ costs at most $n$ entries. Thus except on these entries,
$$
                       |\log V_x-\log V_z|\le C_2 t
$$
for an absolute $C_2$, by (4) and its reverse. The bad relation is a union of full block products. By (3) of transported pairs its total cardinality on the full retained product is $O(t n^2)$ as well. This works between any two axes.

It follows that there is a number $V\ge n/(CR)$ such that apart from $O(t n)$ retained letters across the three axes,
$$
                           V_x=(1+O(t))V .                         \tag{5}
$$
For example choose a typical letter on $X$ with only $O(t n)$ bad partners on the other axes, and take its volume as $V$. Typical letters on $X$ share a good $Y$ partner with the chosen letter, possibly doubling the log tolerance. All exceptional sets can be taken to be unions of blocks.

## 4. Kernels and simultaneous marginals

Call a letter good if it passes (5) and property 1 of §2. Use on each axis the kernel
$$
      K_X(a,x)=\frac{1_{\{a,x\ {\rm good}\}}1_{\{d(a,x)\le r\}}}
                                {(1+C_3t)V},                      \tag{6}
$$
taking $C_3$ sufficiently large. It is symmetric, block constant, row substochastic, and bounded by $CR/n$. Its row deficits have total
$$
                         O((\tau+Bt+\delta)n).                    \tag{7}
$$
Here are the details of excising bad endpoints. Exceptional roots cost $O((\tau+t+\delta)n)$. A good root has the required row sum up to $O(t)$ before excising neighbors. By symmetry, neighbors satisfying (5) but failing the doubling bound cost at most $O(\tau n)$ in summed row deficits. For a neighbor $w$ failing (5) but within distance $r$ of a good $v$, we have $V_w\le V_{2r}(v)\le B(1+C_3t)V$. Thus these neighbors cost $O(Btn)$. One must not multiply the doubling-exception fraction by $B$.

The total swap error of (6) at each choice of pivot is $O((\tau+Bt+\delta)n^2)$. In fact if all four letters are good and one distance is at most $r$ and the other greater, the larger is in $(r,r+L]$. Count pairs on that side first. Their total number for good roots is at most $O(B\delta n V)$ by (2) and $r+L\le4r$. Each pair occurs at at most $n$ pivots. If one side is a good pair of distance at most $r$ and an endpoint on the other side is exceptional, fix that endpoint and the pivot. They determine one letter on the good side, and summing the remaining letter costs at most one by the row bound. This costs $O((\tau+t)n^2)$ in each ordering.

Choose $\tau$ small in terms of the desired tolerances, then $\delta$ sufficiently small in terms of $B,\tau$. These estimates verify (6) of transported pairs, with the present length. Apply its §§5–6 verbatim through the comparison-pair estimate (2) there. They use only the block inputs and the kernel estimates, without the walk that originally supplied the kernels. The length is $o(n)$ for fixed $\alpha<1$, so we may again impose the three separate comparison prohibitions. Each surviving triangle has all six letters good, the three distances at most $r$, and mass at most $4/V$ in the unnormalized law.

## 5. A local estimate with the right summation budget

For any **fixed** $C_4$ let $E$ be any partial Latin table with each side at most $C_4 V$. Write $m_E$ for triangle tip multiplicity and $N_E$ for its actual four-entry count. We claim uniformly as $V\to\infty$ that
$$
      P_E=\sum_{\omega}m_E(\omega)^2
                  \le o(1)V^2 (|E|+N_E).                         \tag{8}
$$
This is where we use the prior ordinary scarcity input. First
$$
                         P_E\le C_4 V |E|^{3/2}.
$$
At a fixed tip the first meeting letter determines the triangle. The total triangle count is at most the shadow triangle count, bounded by the product of the three Frobenius norms by matrix Cauchy. These two observations give the bound. If (8) fails at a fixed positive fraction, then along a sequence $|E|\gg V^2$ and $N_E=O(V^2)$, with $P_E\gg V^4$. Pad each side to $\lceil C_4V\rceil$. This contradicts [ordinary scarcity §3 (3)](../ordinary-scarcity.md) on that sequence. This proof includes empty and sparse boxes and places no pointwise upper bound on the four-entry count in a box.

Let $\mathcal Q$ be the surviving triangle list from §4 and $m$ its unweighted tip multiplicity. Use all triples of retained letters as centers, whether good or not. At each center triple take the subtable $E$ of $T'$ on the **good letters** within $2r$ of the respective centers. Every side has size at most $2BV$, since if nonempty its entire set lies inside the $4r$ ball of any good letter in it. Thus we can take $C_4=2B$ in (8), fixed before $n$ tends to infinity.

Each ordered pair of triangles at one tip in $\mathcal Q$ belongs to at least $(V/2)^3$ of these boxes. Each center may be chosen anywhere in the $r$ ball of the corresponding tip letter, since both meeting letters on that axis are within $r$ of the same tip. Conversely, an entry belongs to at most $(2BV)^3$ boxes, as all its letters must be good and each has at most $2BV$ possible centers. This bound applies also to a four-set by fixing one of its entries. Consequently
$$
       (V/2)^3 \sum_{\omega}m(\omega)^2
          \le\sum_{\rm boxes} P_E
          \le o(1)V^2(2BV)^3 (|T|+N)=o(n^2 V^5).                  \tag{9}
$$
The limit $V\to\infty$ is guaranteed by $R=o(n)$. The upper bound on $N/n^2$ is used in the last step. Replacing it by $N=o(n^3/R)$ without a rate in (8) is not justified.

## 6. Rounding

Each triangle has mass $O(1/V)$ even after scaling the law to mass $|T|$. Equation (9) gives a sum of squares of the scaled tip masses of $o(n^2)$ for every fixed choice of the preceding tolerances. Apply the last paragraph of the proof in [transported prisms §3](transported-prisms.md), deleting heavy tip triples first. The six-role codegrees, both integral versions and the number of batches follow. More precisely the same scaled law permits $\gg_\epsilon V$ batches, since each batch removes at most $O(n^2/V)$ in weight and the tolerances are fixed. The displayed count in §1 follows from the volume floor. This establishes the conditional result.

The length conclusion here does not replace the polylogarithmic result for all six individual probability marginals. The extra cost enters through the bounded volume growth used for the localized collision count. We make no assertion about four-entry existence based solely on these assignments.

## 7. Finite tests and source scope

[DATA] [check_ball_prisms.py](check_ball_prisms.py) uses 60 masked cyclic and binary addition tables with distances perturbed separately on each axis. It checks 6,276 shell comparisons, including a separate enumeration of 1,948 ordered nonexceptional changes of ball membership. The 11,328 boxes contain 2,506 distinct induced tables when totaled separately per experiment. The comparisons involve 1,157 eligible common-tip pairs (576 off the diagonal) and 1,219 ambient four-sets. The entry and four-set totals over boxes also agree with a separate center-intersection calculation. These tests concern the finite charges. The asymptotic input (8) relies on prior work.

[DEPENDENCY] The external statement at the start of [ordinary scarcity §1](../ordinary-scarcity.md) is [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9). It gives the metric approximation from many octahedra. The local proof of the four-set count from that approximation is an additional dependency, as is the passage through ordinary scarcity §3. Only the cited statement and the use of (8) here were revisited in this step.
