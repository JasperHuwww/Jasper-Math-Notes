# A direct lower bound for loss on a label rectangle

[JOINT PROOF, provisional hand proof] This is the preferred proof for the rectangular application. It avoids rank selection and the density Hales–Jewett number. It uses the parity test of [weighted glue §1](weighted-glue.md), inspired by p1157 [rectangle labels](../rectangle-labels.md). The additional step is to bound the number of extensions of each position in the **activated** table, retaining the actual degree factor for each free vertex.

## 1. Statement and earlier bound

In the half regime with $N=o(n^3)$ use the notation of [two-class loss §1](two-class-loss.md). The sets $B,L\subseteq Y$ have densities $\beta,\lambda$ bounded below by any positive constants. They may overlap. On each cell $e=(i,b,t)$ with $b\in B$, try to predict the sign $f(i,x)$ for $x\in L$ by
$$
                 \sigma_e u_b(x)v_t(x),
$$
with all three families arbitrary signs. Write $E_0$ for the number of errors divided by $n^3$, and set $a=\lambda/4$. We obtain
$$
                 \boxed{ E_0 \ge \beta^3 a^2/36-o(1). }             \tag{1}
$$
In particular for the clipped skew bias of two-class loss,
$$
 \boxed{\quad\mathbb E_{B,L}(1-d_{bx}^2)
      \ \ge\ 1-\mathbb E_{B,L}|d_{bx}|
      \ \ge\ \frac{\beta\lambda\max(\beta,\lambda)}{144}-o(1).\quad} \tag{2}
$$
Indeed take $\sigma=1,u_b(x)=\operatorname{sign}d_{bx}$ and $v_t(x)=h(x,t)$, so $E_0=\beta a(1-\mathbb E|d|)+o(1)$ by the cell degrees and sign expansion. The sign of a tie is immaterial. Exchange the classes for the second bound, using skew symmetry. There is no centre hypothesis.

**Earlier direct consequence overlooked in the first rank argument.** Interchange $X,Y$ in the test host of weighted glue §2. Use $D=L$ and the real second table $(b,t)\mapsto i$ restricted to $b\in B$. Its density is $\beta/2+o(1)$. The previous result already gives $E_0\ge(\beta/2)(\lambda/2)^6/36-o(1)$, hence $1-\mathbb E|d|\ge\max(\beta,\lambda)^5/1152-o(1)$ by reversal. Both lower bounds remain available. At equal halves (2) gives $1/1152$, a factor 32 over this earlier direct estimate. Statements about general second tables with no relation to the host still use weighted glue. The median scale implication in [two-class rank](two-class-rank.md) has an impossible small-loss premise at these densities, by the earlier direct estimate alone.

## 2. Simultaneous test at one symbol

At $z\in Z$ put $I_z=\{i:(i,x,z)\in E\text{ for some }x\in L\}$ and write $x_z(i)$ for that label. Both the map and its inverse are partial injections. Take the bipartite graph $M_z$ on $B\times Z$ of cells $(i,b,t)$ whose output $i$ belongs to $I_z$. Retain the output on each edge. The following facts all use full $n$ denominators.

* $|I_z|=2an+o(n)$ in absolute mean by the $H$ cut on $L$.
* Except for $o(n^2)$ edges in mean over $z$, one may arrange that the maximum degree on **either** side of $M_z$ is at most $(a+o(1))n$. Indeed the degree at $b$ is $\sum_{i\in I_z} F(i,b)$, and the degree at $t$ is at most $\sum_{i\in I_z} G(i,t)$. Both sums divided by $n$ are $a+o(1)$ in mean absolute error over the corresponding full parts and $z$, by uniform cuts. Discard incident edges at atypical vertices, choosing a threshold tending to zero sufficiently slowly. Write $M_z'$ for the graph left. Its size divided by $n^2$ is $\beta a+o(1)$ in mean.
* For $i\in X,x\in L$ put $U_{ix}=\#\{z:i\in I_z,\ H(x,z)=1\}$. Then $U_{ix}/n=a+o(1)$ in absolute mean over $i,x$. At fixed $i$ the first condition picks $|L|/2+o(n)$ symbols in mean over $i$ by the $F$ cut, with no repetitions by Latin uniqueness. The $H$ cut against that set gives the result. In particular any error list of triples $(e,x)$ may be summed against this estimate since there are at most $n$ cells with output $i$.

Use all homomorphisms of a six-cycle in $M_z'$, with its three indexed vertices on each side, allowing coincidences. Divide the count summed over $z$ by $n^7$. It is at least
$$
                    \beta^3 a^6-o(1).                             \tag{3}
$$
Indeed in probability normalization on the two parts the sixth singular sum dominates the sixth power of the edge density, by the constant test vectors. Restoring full units and averaging gives (3).

## 3. Counting erroneous tests

At a cycle with edges $e_j=(i_j,b_j,t_j)$ use the six arguments $x_z(i_j)$. The six diagonal signs equal one. The fifteen comparisons
$$
               f(i_j,x_z(i_k)) f(i_k,x_z(i_j)),\qquad j<k,
$$
are all negative except on a total of $o(n^7)$ cycles. The angle flip with output $z$ has $o(n^3)$ exceptional triples $(z,i_j,i_k)$ including repeats. For each such triple the two specified slots have at most $n^4$ extensions by Latin uniqueness, whether adjacent or disjoint. In the first case choose their common endpoint, which fixes the other two endpoints, then the remaining three. In the second case each position has at most $n$ choices, and two vertices remain.

On every other cycle the product of the 36 signs is negative. If all predictions were correct it would be positive. Indeed at each argument the three $u$ factors and the three $v$ factors each occur twice. The remaining product of the $\sigma_e$ is used six times. Consequently at least one of the 36 predictions fails.

For one fixed diagonal slot and a fixed error $(e,x)$ the test symbol is unique if it exists. Four vertices remain after fixing the edge. Traverse from one of its endpoints and bound the choices of each next new vertex by $(a+o(1))n$, dropping the last closure condition. Thus a diagonal slot costs at most $(a^4+o(1))E_0$ in (3).

For a fixed ordered pair of different slots fix the error $(e,x)$ at the first one. Write $i$ for its output. The symbols $z$ available are counted by $U_{ix}$, since the supplier of the argument has to have some output $j$ with $(j,x,z)\in E$. For each choice of $z$ this $j$ is unique. Start with the fixed edge and traverse the remaining five edges as a path between its endpoints, in the direction in which the supplier is among the first three steps. Four new vertices would be needed. At the supplier step the current endpoint and $j$ force the next vertex by Latin uniqueness, leaving just **three** factors $(a+o(1))n$. This counts adjacent, distance-two and opposite slots with the same bound. By the last bullet of §2 the normalized cost is at most $a^4 E_0+o(1)$, since the extra factor $a$ is recovered in the sum of $U_{ix}/n$ over the original errors. There is no assumption of independence between prediction errors and activations.

Summing the 36 bounds gives $\beta^3 a^6\le36a^4 E_0+o(1)$, proving (1).

## 4. Two additional occupancy tests

Retaining the closure and the existence of the supplier improves (1) and (2) to
$$
 E_0 \ge 2\beta^3 a^2/21-o(1),\qquad
 \boxed{\quad 1-\mathbb E_{B,L}|d_{bx}|
         \ \ge\ \frac{\beta\lambda\max(\beta,\lambda)}{42}-o(1).\quad} \tag{4}
$$
In (3) the diagonal charge has coefficient $1/2$ per slot and the other charge $1/4$, in units of $a^4 E_0$. Their sum is $6/2+30/4=21/2$.

Here are the details. For each fixed starting edge and test $z$, denote the path of five remaining steps by
$$
             v_0\to v_1\to v_2\to v_3\to v_4\to v_5,
$$
where $v_0,v_5$ are the endpoints of that edge. Vertices alternate between $B$ and $Z$. Use unnormalized counts and let $D$ bound all degrees of $M_z'$. Let $\zeta n^2$ bound each of the three cut discrepancies from density $1/2$ on the full host.

* On a diagonal error, choose $v_1,v_2$ in at most $D^2$ ways. For $v_3\in N(v_2)$ and $v_4\in N(v_5)$ use the cut of $H$ to require their incidence, costing at most $D^2/2+\zeta n^2$ pairs. Here $N$ refers to $M_z'$.
* For other slots let $p\in\{1,2,3\}$ be the step supplying the argument. Write $j=T_z x$ for the unique supplier output with $(j,x,z)\in E$. At step $p$ the map $v_{p-1}\mapsto v_p$ is a partial injection on the endpoints allowing output $j$. For $p=1$ the first endpoint is known. Its availability requires $F(j,v_0)$ if $v_0\in B$ and $G(j,v_0)$ otherwise. Given availability, choose $v_2$ after the forced step, then use the same closing cut as on a diagonal. The cost is at most $D(D^2/2+\zeta n^2)$ times that indicator.
* For $p=2$ let $S=N(v_0)$ and restrict its $v_1$ to those allowing output $j$, still using only the necessary $F$ or $G$ indicator. The endpoint $v_2$ is determined if it exists. Each such $v_1$ costs at most $D^2/2+\zeta n^2$ by the closing cut. For $p=3$ choose $v_1$, take $S=N(v_1)$ and restrict $v_2$ in the same manner. The possible $v_3$ form a set of size at most the restricted size of $S$ by the partial injection. Apply the closing cut to this image and $N(v_5)$. This costs at most $D/2$ times the restricted size plus $\zeta n^2$ per $v_1$.

It remains to justify the extra factor $1/2$ from supplier availability. For $p=2,3$ fix $e,z$ and the prefix up to the vertex defining $S$. Sum over erroneous arguments $x$ with $H(x,z)=1$ and $i\in I_z$. They give **distinct** outputs $j$. The sum of the restricted sizes of $S$ is at most half the unrestricted sum plus $\zeta n^2$ by the cut of $F$ or $G$. No restriction from the supplier is needed to choose $S$. Requiring $i\in I_z$ in place of survival of the initial edge is an upper bound. For $p=1$ use a different order. Fix $i,x$ and vary $z$ over the $U_{ix}$ choices, so $j$ again varies injectively. Vary $e$ over all original errors at $i,x$, giving distinct initial endpoints $v_0$ by the matching at $i$. Use the same cut on this product. In this case too we relax the survival of the first edge, after bounding the path by the uniform degree cap.

More explicitly, with $U=\sum_{(e,x)\ {\rm error}} U_{ix}$ and $R=E_0 n^3$, the four unnormalized bounds for the charges of a single ordered slot test are
$$
\begin{array}{c|l}
 \text{diagonal} & R D^2(D^2/2+\zeta n^2)\\
 p=1 &(U/2+\zeta n^4)D(D^2/2+\zeta n^2)\\
 p=2 &(DU/2+\zeta n^5)(D^2/2+\zeta n^2)\\
 p=3 &(D^2 U/2+\zeta n^5D)D/2+\zeta n^2DU .
\end{array}                                                        \tag{5}
$$
For $p=3$ the added closing error uses at most $D$ prefixes per term of $U$. In the second and third off-diagonal rows the availability errors use at most $n^3$ choices of $e,z$ and at most $D$ prefixes in the last case. As $U/n^4=a E_0+o(1)$ and $D/n\le a+o(1)$, dividing by $n^7$ proves the claimed coefficients and (4).

## 5. Original retained score and second moment

In [two-class loss §5](two-class-loss.md), if $w<1/50000$ the resulting partition satisfies $\beta\lambda\ge .249$, $\max(\beta,\lambda)\ge1/2$, and $\delta\le17\cdot99w$. From (4),
$$
              w\ \ge\ \frac{.249}{84\cdot17\cdot99}>1/570000 .
$$
For the other range the last bound is automatic. With $D_{\rm om}$ any fractional omission on original occurrences, $e=\mathbb E D_{\rm om}$, this gives
$$
   \boxed{\ \mathbb E(1-D_{\rm om})\bar q+(e-1/4)_+
              \ge 1/12+570000^{-4}-o(1) .\ }                      \tag{6}
$$
As in [opposite cuts §7](opposite-cuts.md), subtract the actual retained failure count, at most $64K_+^Y+o(1)$, to pass to $Q$. Under $K_+^Y=o(1)$ and $e\le1/4$ this gives
$\liminf\sqrt{D_4M_R}\ge 1/192+570000^{-4}/16$
by the same Cauchy estimate, with $M_R$ computed **after** omission. This is a quantitative improvement on an earlier qualitative strict inequality. It is not a power lower bound on remaining multiplicity, nor does it exclude the half-density regime.


## 6. Finite checks and provenance

[DATA] [Integer checks](check_active_six_cycles.py), seed 617, tested all 36 ordered slot bounds in (5) and the original degree-only bounds on 115 boards, including 57 with overlapping sets. All 4,140 comparisons passed. There were 97,393 indexed cycles. Six from the planted test had all fifteen flips correct. The script computes exact cut discrepancies and keeps repetitions and all failed flips. The initial test of Jensen on the total marked count missed a factor $n^3$ in the denominator. The corrected test is $\#\mathrm{cycles}\cdot n^8|B|^3\ge(\sum_z |M'_z|)^6$, since each symbol has denominator $(n|B|)^3$ and Jensen over symbols costs another $n^5$. This is precisely (3). These finite checks test the accounting and do not verify limiting hypotheses.

For the score application the independent contributions are the cut stability of [common cut rates](common-cut-rates.md), the opposite-pair charge of [two-class loss §5](two-class-loss.md) and (4). The earlier [weighted glue](weighted-glue.md) already made a positive effective score increment possible once that opposite charge was in place. The stronger coefficient above uses that the two projections determining degrees are the host projections and the third one controls closure. It should not be used for an arbitrary second table.

