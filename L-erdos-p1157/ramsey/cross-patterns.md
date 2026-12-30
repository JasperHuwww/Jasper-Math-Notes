# Full support of six cross signs, including fixed-pair tests

[PROOF, provisional hand proof] Throughout, $E\subset X\times Y\times Z$ is a partial Latin square in the half regime, with $N=o(n^3)$ as in [six signs §1](six-signs.md). Use $P_b:A_b\to B_b$ with inverse $T_b$ for a matching at $b\in Y$. The two directions of [moving glue §§1,3](moving-glue.md) apply in every part order. We use them in the following form. If a positive mass of positions of a partial Latin table and a free test point passes two masks, each seeing one input and the test point, then either prescribed value of the tested shadow on the output and test point retains positive mass. Positions can be thinned arbitrarily. All mass assertions below are unconditioned unless otherwise specified.

## 1. Independent marked edges

Take a fixed number $h$ of independent edges $e_j=(x_j,b_j,z_j)$ of $E$. Use full denominator $n^{2h}$. Apply a separate arbitrary mark to each edge and also any joint mark on $(b_1,\ldots,b_h)$. Suppose the surviving mass is bounded below. For every $j\ne l$ prescribe any values of the three signs
$$
                     f(x_j,b_l),\qquad h_0(b_j,z_l),\qquad g(x_j,z_l),
$$
where $h_0=2H-1$. Then the joint mass stays bounded below. In fact one can prescribe all $3h(h-1)$ bits. The lower constant depends on the initial mass and $h$, with no rate asserted. The choice of $Y$ for the global mark is arbitrary but must stay fixed.

**Proof.** Impose the signs one by one. For a given sign choose its output endpoint in a part different from $Y$. This is possible since the two parts differ. Call its cell the first edge, and use the endpoint on the second edge as the test. Freeze the other $h-2$ edges. On the second edge freeze its vertex in the third part, different from both endpoint parts. The second edge is now determined, when defined, by the test. The first edge supplies a partial Latin table from its two remaining coordinates to its output.

Any previous sign involving the output and the second edge now uses the frozen third vertex. Indeed the only other possibility would use the test itself, which is the new sign. Hence such previous signs are position marks. Every other cross between these two edges uses one input coordinate and a function of the test. The joint mark on $Y$ is also allowed since the first $Y$ vertex is an input and the second is fixed or a function of the test. All signs against the other frozen edges and the separate edge marks are allowed as well. In particular any condition on the second edge alone can be included in the test masks.

For precision, in an order where the old mass is positive and the new mass tends to zero, average over the frozen variables in full denominators. Each remaining contribution uses $n^3$ as denominator, the two Latin inputs and one test. Each frozen edge costs $n^2$, and the extra frozen vertex costs $n$. Thus one can select fibres with old mass bounded below and vanishing new mass, contradicting moving glue. This proves the induction. Part coincidences between distinct edges cost $O_h(1/n)$ by Latin uniqueness and can be discarded.

Here is the concrete two-edge example of [six signs](six-signs.md). For $e=(i,b,t)$ and $e'=(k,s,u)$ write
$$
 A=f(i,s),\quad C=f(k,b),\quad B=h_0(s,t),\quad D=h_0(b,u),
 \quad L=g(k,t),\quad R=g(i,u).
$$
To prescribe $A$, freeze $u$ and use $(b,t)\mapsto i$ with test $s$. Now $k=T_su$. The signs $B,L$ are masks on $(t,s)$, $C$ on $(b,s)$, and $D,R$ are position marks. Even an arbitrary graph of allowed $(b,s)$ is a mask.

## 2. Consequences for all six signs

Each of the 64 patterns has positive lower mass. More precisely, for each fixed $h$ and prescribed pattern, define its frequency at $(b_1,\ldots,b_h)$ using all cells at those labels with denominator $n^h$. Then this frequency $q$ is bounded away from zero in probability,
$$
          \lim_{\epsilon\downarrow0}\limsup_n
                  \Pr_{b_1,\ldots,b_h}(q\le\epsilon)=0.            \tag{1}
$$
Otherwise take the positive-density joint mark on those sublevel sets along a subsequence with thresholds tending to zero. Concentration of each label degree about $n/2$ gives positive initial mass, contrary to §1. The conclusion holds simultaneously for the finitely many patterns. This does not assert independent uniform bits.

For $h=2$ put $P_F=AC,P_H=BD,P_G=LR$ and $T=\mathbb E P_F P_H P_G$ on independent uniform actual edges. Write $e_X,e_Y,e_Z$ for the three square biases of [six signs (1)](six-signs.md). The sign expansion there gives the probabilities that all three products are respectively positive or all negative as
$$
                   \frac{1-e_X-e_Y-e_Z\ \pm T}{8}+o(1).
$$
Both are bounded below. Thus there is an absolute $\eta>0$ such that
$$
           \limsup_n\big(e_X+e_Y+e_Z+|T|\big)\le1-\eta.            \tag{2}
$$
Uniformity follows by choosing a diagonal sequence of increasing orders with the half and subcubic errors tending to zero if there were no such constant. In particular $D_{\rm mix}$ in [diamond transfer §5](diamond-transfer.md) has positive lower limit by [six signs (5)](six-signs.md). This does not bound $|T|$ from below. The earlier implication of a nonzero $T$ for both centre bits does not finish the problem.

## 3. Two crossed tests on arbitrary rectangles at a pair

There is more uniformity for $L,R$. For each $b,s$ let $I_{bs}\subseteq A_s$, $J_{bs}\subseteq B_b$ be completely arbitrary. The sets may depend on **both** labels. Use
$$
       (i,b,t)=(T_bt,b,t),\qquad (p,s,u)=(p,s,P_s p).
$$
Suppose $\mathbb E_{b,s}|I_{bs}||J_{bs}|/n^2$ stays positive. Then for each $\sigma,\tau\in\{-1,1\}$ a positive mass survives both tests
$$
                 g(p,t)=\sigma,\qquad
                 g(T_b t,P_s p)=\tau.                            \tag{3}
$$
The first test alone takes half the rectangle mass up to $o(1)$ by cut discrepancy at each $b,s$. For the second, freeze $s$ and use the Latin table $(b,t)\mapsto i$ and free test $u$. Its inverse $p=T_su$ is a function of $u$ on this fibre. The restriction on $t$ is a position mark, the restriction on $p$ a $(b,u)$ mask, and the first test a $(t,u)$ mask. Apply moving glue. Conversely one can force the first test last by freezing $b$ and using $(s,u)\mapsto p$ with test $t$.

Equivalently, for any fixed $\delta>0$ the minimum mass of each sign pair over rectangles of side sizes at least $\delta n$ in this domain is bounded away from zero in probability over $b,s$, with empty minima set to one. Indeed choose minimizing sets on bad pairs and empty sets elsewhere. In particular one may take both sides in the common domains $A_b\cap A_s,B_b\cap B_s$ and prescribe $X_0$ and one ordered cross of [pair centres §1](pair-centres.md). One may also impose arbitrary incident types by restricting the sides.

This conclusion extends to any fixed finite rectangular array of tests (3) at the same pair $b,s$, allowing arbitrary separate joint marks on the whole row tuple and on the whole column tuple, provided the initial mass in full normalization is positive. Add the array positions one by one. Freeze the other rows and columns. The previously imposed signs then restrict the current row and column separately, and the two tuple marks have this property too. Apply (3) on the remaining rectangle, selecting frozen coordinates by the same averaging argument as in §1. This gives a positive lower mass for all prescribed finite patterns. It applies also with the transpose orientation.

There is a specific missing joint test. In the common domains the other sign is $g(T_s t,P_b p)$. With $s$ frozen this would test $g(T_s t,P_b T_su)$, which can inspect **both** Latin inputs $b,t$ and the free test $u$. It is not an allowed mask in this argument. Thus neither (3) nor the array statement proves positive lower mass of actual unsigned reversals, much less either centre bit separately.

## 4. All tournaments in a Latin rectangle at once

Fix $a,d\ge1$. Draw independent uniform rows $x_1,\ldots,x_a$ and labels $b_1,\ldots,b_d$. Apply arbitrary separate marks to each pair of these $a+d$ variables, and arbitrary joint marks to the whole row tuple and to the whole label tuple. Suppose the marked law of **occupied** rectangles, i.e. $z_{ij}=P_{b_j}x_i$ defined at every position, has mass bounded below in denominator $n^{a+d}$. Then every pattern of all
$$
 \begin{split}
  &g(x_l,z_{ij}) \qquad (l<i,\ 1\le j\le d),\\
  &h_0(b_m,z_{ij}) \qquad (m<j,\ 1\le i\le a)
 \end{split}                                                     \tag{4}
$$
has mass bounded below. Only one orientation of each pair occurs. The reverse orientations are opposite up to $o(1)$ in this denominator by the angular flips. This gives arbitrary prescribed tournaments at all the indicated row and label matchings simultaneously.

Indeed, to add the first test use $(x_i,b_j)\mapsto z_{ij}$ with test point $x_l$. Freeze all other variables. The two tuple marks see at most the two rows together or the label alone. The pair marks and all cell requirements are allowed. The only other term of (4) which could depend on all three free variables would be the reversed test on the same pair of rows in this column, and it was omitted. Every remaining condition involving the two inputs but no test point is a position mark. Any condition involving the test sees at most one input. Thus both values can be imposed by moving glue. Use $(x_i,b_j)\mapsto z_{ij}$ with test point $b_m$ in the second case. The same fibre selection as before applies at every step. Repeated row or label values and repeated entries at distinct positions cost $o(1)$ in the full denominator, the latter by Latin uniqueness. The simultaneous assertion does not make the three arrays of [synchronized arrays](../synchronized-arrays.md) independent. Those arrays have a different normalization and additional equalities between entries.

Without marks the initial mass is $2^{-ad}+o(1)$ by the shadow cut, replacing each factor $F$ after fixing the other coordinates. A positive joint mark on the rows and a positive joint mark on the labels give the same estimate times their densities, since the two marks separate in each replacement. It follows as in (1) that, on almost every tuple of rows in the lower-tail sense, every prescribed pattern occurs with positive conditional frequency over the labels. This also holds with the two roles interchanged. In particular at $d=1$ the ordinary tournament on the rows can be prescribed before any switching of vertex signs. The conclusion coexists with possible symmetry under switching and reversal in [diamond transfer §3](diamond-transfer.md).

A variant allows each position $(i,j)$ to use an independent choice of **table**, fixed before drawing the indices. For an output at $(i,j)$ tested at another row or label, use any half-regime shadow on these axes. An occupied base domain of positive mass is still required. One can select at most one test per three-element subset of free indices, because a different function of the same three might not be an allowed mask. Opposite orientations need not be complementary for different tables.

## 5. A related test at the bounded end of triangle multiplicities

Use a sublist of the distinct triangles $(a,s,t),(r,b,t),(r,s,c)$ of [adaptive triangles §1](../adaptive-triangles.md). Suppose its multiplicity at each $(a,b,c)$ is at most a fixed $M$. At each $b$ use free coordinates $(a,s)$, retaining the positions of the sublist, and output $c$. Indeed $t=P_s a$, $r=T_b t$ and $c=P_s r$ are determined. Given $a$, the output has atom at most $M/n$ in the subprobability law. Given $s$, the atom is at most $1/n$ since the three maps in the formula are injective. Thus moving glue §4 applies to the tested bit $G(p,c)$ with arbitrary masks on $(b,a,p)$ and $(b,s,p)$, by selecting $b$ first.

In particular on a list of mass bounded below it is impossible to have just
$$
        F(p,s)=1,\quad p\in A_b
             \quad\Longrightarrow\quad g(p,c)=g(a,P_b p)          \tag{5}
$$
outside $o(n^4)$ errors. The test domain is positive by common neighbourhoods at $b,s$, which have multiplicity at most $n$ on the list. Split by the proposed sign on $(b,a,p)$ and apply the two-sided implication. This is a direct proof at bounded multiplicity using **one** active test. A subsequence argument therefore excludes any positive mass of occurrences with bounded own multiplicity under (5). The projection approach to growing multiplicities in [adaptive triangles](../adaptive-triangles.md) and [tip predictor](../tip-predictor.md) is not replaced by this argument.

## 6. Checks

[Scope and fibre checks](check_cross_patterns.py), seed 1157298, gave 80,976 two-cell scope checks on families of up to eight edges and 609,560 scope checks for rectangles through seven rows and seven labels. On 180 partial Latin examples the two enumeration orders agreed on 218,467 jointly marked pairs and 202,073 moving rectangle records. The inverse formula at bounded tips was checked on 913 triangles including 33 repeated tips. These are tests of the finite encodings.
