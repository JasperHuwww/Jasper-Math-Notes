# Symmetric tables at the prism threshold

[PROOF, provisional hand proof conditional on the cited switching and grid transfers] Only [grid switching §§1,5](../grid-switching.md) is needed for the signing step. In particular there is no rounding to groups, assumption on actual closing cells, or stability input from the quarter threshold. The two counts below use respectively the inner vertices of one triangle and the outer vertices of two triangles with the same tip.

## 1. Statements

Use an order-$n$ partial Latin table $T$ in parts $X,Y,Z$. Write $m(x,y,b)$ for the number of ordered representations
$$
             (x,t,a),\quad(r,y,a),\quad(r,t,b)\ \in T,
 \qquad       P(T)=n^{-4}\sum_{x,y,b} m(x,y,b)^2 .                 \tag{1}
$$
This uses all of $T$, including repetitions. The internal vertices are $r,t,a$. A mark $E\subseteq T$ has $o(n^4)$ grids in its tripartite table. We use two alternatives, the whole case $E=T$, or the marked case with the additional hypothesis
$$
      |E_{XZ}\cap(I\times J)|\ge |I||J|/2-o(n^2)
                   \qquad(I\subseteq X,\ J\subseteq Z) .           \tag{2}
$$
Here $E_{XZ}$ denotes the shadow and the error is uniform. There is no symmetry assumption on $E$.

* If $T$ is invariant under exchange of $X,Y$ after identifying the two sets, then in either case $P(T)\le3/16+o(1)$. The cut in (2) uses the fixed part $Z$ and one exchanged part.
* For a linear triple system $\mathcal H$ take all six orderings of every block to form $T$. Then in the whole case
$$
                P(T)\le\frac{2|\mathcal H|}{3n^2}+o(1)
                          \le\frac19+o(1).                         \tag{3}
$$
  In the marked case any one cut as in (2) suffices and
$$
                         P(T)\le\frac{10}{81}+o(1).                \tag{4}
$$
  In particular the bound $1/8+o(1)$ follows even without the residual refinement of the block count.

The sharper bounds in §§7–9 supersede (3)–(4) near full density. In both symmetric alternatives the bound is at most $1/9-1/28035+o(1)$, improving to $1/9-5/16407+o(1)$ in the whole case and $1/9-5/5607+o(1)$ in the almost complete whole case. See §10 for the factor 12 in the normalization of unordered prisms. These are sufficient tests for grids if exceeded by a fixed positive amount, with the input on the ambient table. They impose no minimum number of prisms in an arbitrary design.

## 2. A transpose test on participating cells

Identify $X=Y$ and write $e^*$ for the transpose of a cell, fixing its $Z$ label. Use the partition of grid switching §1 on $T$ with $Z$ as label. In every ordered pair of representations in (1), there are two inner tests on the arms at the internal labels and one outer test at $b$. With $o(n^4)$ exceptions, an inner test requires opposite signs, an outer one equal signs. In both tests a pair of residual cells is also allowed.

We may **simultaneously** demand that every tested cell and its transpose have opposite signs or are both residual. Indeed for each of the move families of grid switching §5, postcompose with transpose. It is still a same-label move, of opposite type, with the same bound on the maximum probability for a given input-output pair. This follows by undoing transpose on the prescribed output. The same applies to precomposition, using inverse transpose on the input. Thus outside $o(n^4)$ records the original and modified tests all hold, giving the assertion at both ends. The restriction to participating cells matters. The single transpose move by itself might be contained in the exceptional list.

For clarity, the inner move indexed by $(r',t')$ in the second representation sends $(x,t)$ to $(r,y)$, solving $T(r,t)=T(r',t')$ and $T(r',y)=T(x,t')$. Fixing the arm pair fixes $T(r',t')$, leaving at most $n$ indices. The outer move indexed by $(a,h)$ for the two internal labels sends $(r,t)$ to $(r',t')$ using their two matchings. Fixing both ends and $a$ determines $h$. In each case input and index recover the record. These verifications use the full $n^2$ indices. They also work with the two representations interchanged.

For label $a$, keep the transpose pairs satisfying this demand. Off the diagonal this gives an ordinary partial matching on the common ground set. Let $S_a^+,S_a^-,R_a$ be the sets of points $u$ whose cell $(u,v,a)$ is retained and has the indicated sign or residual status. The signed edges of this matching pair the two sign sets bijectively and residual edges join two residual points. Diagonal positions may be dropped, at cost $O(n^3)$ ordered records. For example a specified cell in any role has at most $n$ first representations and $n$ choices of partner. There are at most $n$ diagonal cells. Points outside the three sets are unavailable. In particular
$$
 |S_a^+|=|S_a^-|\le n/2,\qquad
                  u\in R_a\ \Longrightarrow\ (u,a)\notin E_{XZ}.  \tag{5}
$$
Write $q_a=|R_a|/n$. Then $\mathbb E_a(q_a-1/2)_+=o(1)$ by (2), testing all rows and the set of deficient labels. In the whole case $q_a=0$.

Retain representations with the inner tests and the required transpose conditions on all indicated cells. In bounding ordered pairs keep only equal outer profiles, the list of the relevant signs or residual states on their outer cells. This loses $o(n^4)$ records in total. The retained list can be further restricted by the corresponding tests with any other part as label, when those tests are available. For the fully symmetric table **reuse the very same partition** in all three roles by a permutation of the coordinates. The tests concern the entire ambient prism law, which is invariant under this permutation. They require no new assertion about the permuted mark. The retained list has mass $M$ in units $n^3$.

## 3. Crossing the classes of a row

Use the inner tests at $Z$ and $X$. For a table symmetric just in $X,Y$, take the ordinary partition at $X$ without a transpose condition there. For fixed $r$ its matching induces the three classes $J_+,J_-,J_R$ of columns $t$ and the corresponding classes of labels $a$, of proportions $p_+,p_-,q$ on either side in units $n$. In the fully symmetric case use the transpose-restricted partition also here. The signed classes may be exchanged between the two descriptions, with the sizes indexed by the sign on the cell. The proportion $q$ is at most $1/2$ in mean positive excess by (2), or zero in the whole case.

To pass the inner test at $r$, each label $a$ in this matching requires $t$ to lie in one specified class $J=J(a)$, opposite on signs and unchanged on residuals. Missing labels admit no choices. Thus $\sum_a|J(a)|/n^2=D=2p_+p_-+q^2$. The inner test at $a$ requires that $r,t$ both belong to the same $S_a^\pm$ or both to $R_a$. Indeed the two cells read as $(x,t,a),(r,y,a)$ have opposite signs and the first one reverses under transpose.

Suppose $r\in S_a^\pm$. In each matching edge of $a$ contained in $J$ at most one endpoint can qualify. Thus the number of choices for $t$ is at most $|J|/2$ plus half the number of unordered signed matching edges of $a$ crossing from $J$ to its complement. For $r\in R_a$, sum instead over the labels with this status and the same required class $J$. By (5) and (2) their aggregate count is at most the sum of $|J|/2$ plus $o(n^2)$, uniformly in $r$. There are at most three such tests per $r$.

Every unordered ground pair crosses at most once in the signed matching count, since it has at most one label. Exclude all pairs within a single class and allow all other pairs including those involving unclassified columns. Writing $B=p_+^2+p_-^2+q^2$, the crossing count is at most $(1-B)n^2/2$. Consequently
$$
                M\le\mathbb E_r[D/2+(1-B)/4]+o(1)
                \le \mathbb E_r(1+D)/4+o(1)\le3/8+o(1).           \tag{6}
$$
Indeed $B\ge D$, and $D\le (1-q)^2/2+q^2\le1/2-q/4$ on $[0,1/2]$. At a fixed outer tip and given its $Z$ profile, the possible $r$ are in one class of size at most $n/2$ in mean positive excess over $b$. Each determines the rest by Latin uniqueness. At any fixed $b$ there are at most $n^2$ first representations, so the excess costs $o(n^4)$. This gives $P(T)\le M/2+o(1)$ and proves the first assertion.

## 4. A single unordered block in the fully symmetric table

Keep all three inner tests and the transpose conditions. Define $\rho=6|\mathcal H|/n^2$, $Q=\mathbb E q_a$ and $U=\mathbb E q_a^2$. Then
$$
      M\le \rho/3+U,\qquad
      M\le3/8-Q/16+o(1),\qquad U\le Q/2+o(1).                     \tag{7}
$$
The last two follow from §3 and (5). For the first, fix $r$ and an unordered block $B_0$. Consider unordered pairs $\{a,t\}\subset B_0$ that occur with this $r$ as the other two internal vertices. Every retained representation is counted in this way, using $B_0=\{a,t,x\}$. An unordered pair has at most two orders.

If both pairs through $a$ are used, say $\{a,t\},\{a,x\}$, both $t,x$ must belong to the same class at $a$ as $r$. But $t,x$ are matched to each other at $a$. Hence this requires $r,t,x\in R_a$. If $j$ pairs are used there are $\binom j2\ge j-1$ such double uses. For a fixed $a$ the possible $r$ number $nq_a$ and the possible matching edges $\{t,x\}$ number $nq_a/2$. Consequently there are at most
$$
                2n|\mathcal H|+2\sum_a (nq_a)(nq_a/2)
$$
ordered internal triples. This proves (7), with no division by the number of occurrences of a repeated point. Degeneracies respecting the tests do not increase the count.

The first estimate in (7) alone gives $M\le\rho/3$ in the whole case. In the marked case use weights $1/9,8/9$ on the first two bounds, respectively. This gives
$$
                     M\le 1/3+\rho/27+o(1)\le10/27+o(1).           \tag{8}
$$

## 5. The three outer classes at one tip

Fix $x,y,b$ and any one outer profile at these three vertices. In this list the maps to $a,t,r$ are each injective, since any one of them determines the rest by (1). When all three statuses are signed, the three images in the common ground set are **pairwise disjoint**. For example $a,t$ are matched at $x$ and have opposite signs there, with the sign at the first endpoint constant throughout the list. Likewise $a,r$ at $y$ and $r,t$ at $b$. Thus the list has size at most $n/3$.

If the vertex $x$ is residual, the possible $a$ lie in $R_x\cap J_y$, where $J_y$ is a prescribed one of $S_y^+,S_y^-,R_y$. For each fixed $y$ and each choice of class, uniformly,
$$
            \sum_x (|R_x\cap J_y|-|J_y|/2)_+=o(n^2).               \tag{9}
$$
Use (2) on $J_y$ and the set of positive excesses, with (5). Each $J_y$ has size at most $n/2$ in mean positive excess. Thus the list cap in the residual case is even $n/4$ in mean positive excess over $x,y$. The same proof works when $y$ or $b$ is residual. At each fixed pair of outer vertices there are at most $n$ first representations over all choices of the third outer vertex. Hence multiplying any cap excess by the number of first representations costs $o(n^4)$ after summing, also when the profile is chosen adaptively from the fixed finite list. We obtain
$$
                P(T)\le M/3-M_R/12+o(1),                         \tag{10}
$$
where $M_R$ is the mass in units $n^3$ of retained representations with at least one residual outer status. This proves (3) and (4). In particular (4) can use $1/9+\rho/81$ in place of $10/81$.

## 6. Interpretation for actual blocks

In the fully symmetric case if (3) fails by fixed slack, there are $\Omega(n^4)$ tripartite grids in $T$. Likewise if (4) fails by fixed slack and (2) holds there are that many grids in $E$. Each gives an array in [grid transfer §3](grid-transfer.md). To transfer to actual ground points one should not discard all arrays with a repeated ground point. Randomly split the points into three classes and require just the first row to use them in order. At least a fraction $1/27$ survives for some split since every actual cell has three different points. The other roles may use their original domains. Keep the first-role cells with at least $c n^2$ completions for sufficiently small fixed $c>0$. Each has at most $n^2$, so $\Omega(n^2)$ cells remain, representing distinct unordered blocks. Any fixed-positive-density subset retains $\Omega(n^4)$ arrays at this role. The mixed table transfer in [grid Ramsey §1](grid-ramsey.md) therefore yields actual grids on nine different ground points in that subset, and for **each** fixed $k\ge4$,
$$
                 \Omega_k\big(n^{2+\lfloor(k+2)/4\rfloor}\big)
  \quad\text{distinct $k$-block sets on at most $k+3$ points}.
$$
Constants can also depend on the fixed slacks and density. In a fixed finite palette choose a largest colour class of the retained family. The same choice works for every fixed $k$. The underlying family in the marked case uses only blocks with a marked ordering. This argument also shows that grid scarcity of the underlying unordered marked blocks suffices for the input hypothesis.

Separately, for arbitrary ordered marks of density at least $1/2-\epsilon$, any fixed slack over (4) forces cubic matched counts in **each** prescribed orientation for some $\epsilon>0$. A contrary sequence gives (2) in one projection via [half cap §1](../half-cap.md) and grid scarcity via [grid crosses §1](grid-crosses.md). The same holds for the $3/16$ test in the commutative case for the two directions with a shadow containing $Z$. This last assertion concerns distinct cells of a tripartite table. Its contradiction does not need to convert a single matched rectangle between copies of the ground set into distinct unordered blocks.

## 7. A weighted block count improves the marked case

The marked case actually satisfies **(3)**. Keep the tests in each role, including the outer transpose compatibility on individual cells. A usable block is one whose three incidences (one per choice of label) all satisfy transpose compatibility. For $0\le j\le3$ let $\rho_j$ be $6/n^2$ times the number of usable blocks with $j$ residual incidences. Thus $\sum_j\rho_j\le\rho$. Put $\sigma=\rho_0$.

Revisit the block of §4, with fixed pair $\{a,t\}$ and outer $x$. If $a$ is residual on this block, then the possible $r$ lie in $R_a\cap J_t$, where $J_t$ is one of the two sign sets or the residual set at $t$, prescribed by $a$. By (9) this contributes at most $n/4$ in mean positive excess. The estimate sums over these choices of block and pair because $a,t$ already determine the block, and we can sum the errors for all three possible classes. If neither endpoint of the pair is residual, the simpler cap $n/2$ holds. The partner cap is $n/4$ if the remaining point $x$ is residual on the block and $n/3$ otherwise, in the aggregate sense of §5.

Here are the resulting bounds per usable block, suppressing the factor two for ordering the pair. The middle column counts possible $r$ summed over the three pairs, in units $n$. The last column also counts the second representation, in units $n^2$. Both bounds have negligible aggregate positive excess.

| Residual incidences | First | Ordered prism |
|---|---:|---:|
| 0 | $1$ | $1/3$ |
| 1 | $1/4+1/4+1/2=1$ | $2/(4\cdot3)+1/(2\cdot4)=7/24$ |
| 2 | $3/4$ | $1/(4\cdot3)+2/16=5/24$ |
| 3 | $3/4$ | $3/16$ |

For zero residuals use the mutual exclusion of §4 for each fixed $r$. To sum the two types of errors, first replace the partner caps with their nominal bounds using the count at each **outer** pair in §5. Only then bound the first counts at each **inner** pair. Multiplying two average bounds without these load controls would not suffice. Consequently
$$
 \begin{split}
       M&\le\rho/3+o(1),\\
       P&\le\frac{\rho_0}{9}+\frac{7\rho_1}{72}
                          +\frac{5\rho_2}{72}+\frac{\rho_3}{16}+o(1),\\
       \Delta&=1/9-P\ \ge\ (1-\sigma)/72+o(1).                   \tag{11}
 \end{split}
$$

## 8. Two successful tests against three outer pairs

Here is a separate finite obstruction to equality. At every pivot $a$ put $s_a(u)=\pm1$ on its two sign sets and extend to all points. Use opposite signs across each matched pair of the original system, orienting originally unused and residual edges arbitrarily. This is possible independently at each pivot. At holes extend arbitrarily. A pivot $a$ passes on a triple $a,t,r$ when $s_a(t)=s_a(r)$.

Let $\mathcal L$ be the list of internal triples retained in §§2–5 for which the three cells all use blocks counted by $\sigma$. Its mass is $m_0=|\mathcal L|/n^3$. It is invariant under permutation of the three internal points, with the corresponding permutation of outer points. Equivalently one can take all triples satisfying the stated single-representation tests, without a partner requirement. The prism estimates discard partner violations only at the subsequent counting step. Each choice of the role whose block lies outside $\sigma$ costs at most $(\rho-\sigma)/3+o(1)$ in triangle mass by the first column of §7. By (10),
$$
                 m_0\ge3P-(\rho-\sigma)-o(1).                     \tag{12}
$$
In $\mathcal L$ all three pivots pass. For independent uniform $x,y,z$ let
$$
 C_{xy}=s_x(y)s_y(x),\qquad
 d=\Pr[s_z(x)=s_z(y),\ s_x(z)s_y(z)\ne C_{xy}].
$$
The event in $d$ says that $z$ passes and exactly one of $x,y$ passes. For a prescribed two passing pivots, covered as a pair, the block argument of §4 gives mass at most $\rho/3$ **without requiring the third test**. Indeed the extended signs are opposite across the edge at each pivot. Uncovered pairs cost at most $1-\rho$. Subtract the entire list $\mathcal L$, which passes all three tests. By symmetry
$$
                  d\le 2(\rho/3+1-\rho-m_0).                     \tag{13}
$$

Define $p_{xy}=\Pr_z[s_z(x)=s_z(y)]$ and $h_{xy}$ as $1/n$ times the number of members of $\mathcal L$ with first two outer points $x,y$. The remaining internal point $a$ determines the representation there. It passes on $x,y$ since $s_a(x)=-s_a(t)$ and $s_a(y)=-s_a(r)$. Hence $h\le p$. Also $\mathbb E p\ge1/2$ by convexity at each pivot, and $\mathbb E h=m_0$.

For a representation with outer points $x,y,b$, consider also an independent uniform $z$. If $s_z(x)=s_z(y)=s_z(b)$ then at least one of the following six triples contributes to the event defining $d$, in the given order,
$$
 (x,y,a),\ (x,b,t),\ (y,b,r),\qquad
 (x,y,z),\ (x,b,z),\ (y,b,z).
$$
Indeed each last coordinate passes on the first two. If the first three tests avoid the event, multiplying their identities gives $C_{xy}C_{xb}C_{yb}=-1$ by three sign reversals at $x,y,b$. If the last three avoid it, their identities instead multiply to $+1$. The first three exceptional counts are bounded by $d$ each in full mass since a prescribed outer pair and the common inner point recover the representation. For the other three use the bound $n$ on representations per outer pair before averaging over $z$.

Among three signs the number of equal pairs is one plus twice the indicator that all agree. Therefore
$$
                 3\mathbb E hp\le m_0+12d.                       \tag{14}
$$
For the reverse bound use $h/p=0$ at $p=0$. Since $0\le h\le p\le1$, we have $h/p\le1-p+h$. Completing a square gives
$$
    \mathbb E hp\ge (4/5)\mathbb E h-(4/25)\mathbb E(h/p)
                  \ge (16/25)m_0-2/25.
$$
This is also the tangent bound to $m_0^2/(1/2+m_0)$ at $1/3$. With (14) it gives
$$
            1/45\le (23/75)(1/3-m_0)+4d .                        \tag{15}
$$
In particular the simultaneous limits $m_0\to1/3$ and $d\to0$ are impossible.

## 9. Explicit margins

Write $b_0=1/3-m_0$ and $b_1=\rho/3+1-\rho-m_0$. By (11)–(12),
$$
     b_0\le b_1\le3\Delta+(\rho-\sigma)+2(1-\rho)/3+o(1)
                   \le75\Delta+o(1).
$$
By (13) and (15), $1/45\le623\Delta+o(1)$. Thus in both fully symmetric alternatives,
$$
                    P(T)\le\frac19-\frac1{28035}+o(1).             \tag{16}
$$
In the whole case there are no residuals. Use $\sigma\le\rho$ and the sharper $\Delta\ge(1-\sigma)/9+o(1)$ in (11). In fact every retained cell already uses a block counted in $\sigma$, so $m_0=M\ge3P-o(1)$. Thus $b_0\le3\Delta+o(1)$ and $b_1\le9\Delta+o(1)$, yielding
$$
                    P(T)\le\frac19-\frac5{16407}+o(1).             \tag{17}
$$
For a Steiner triple system, or any $\rho\to1$, the whole case has $b_1=b_0+o(1)$, so
$$
                    P(T)\le\frac19-\frac5{5607}+o(1).              \tag{18}
$$
These thresholds can be used in §6 with fixed positive slack. The constants above have not been optimized.

## 10. Normalization by actual unordered prisms

Let $\Pi(\mathcal H)$ be the number of six-block sets on nine different ground points with all degrees two and intersection graph the triangular prism. Then for the six-ordering table
$$
          0\le n^4P(T)-12\Pi(\mathcal H)\le11n^3.                 \tag{19}
$$
Within one representation the three internal points are distinct and the three outer ones are distinct, by the Latin property and the use of proper triples. A coincidence between the two sets forces the three internal points to be a block, with all three cells representing this same block. Such representations number at most $n^2$. Charge either side and allow at most $n$ partners. In the remaining pairs of representations, any coincidence between their two internal triples costs at most $9n^3$ records. Indeed the first representation and the two indices determine the second one. Now the nine different points give the desired configuration. Conversely its two triangles in the intersection graph are uniquely determined. Choose the first in two ways and order their three joining edges in six ways. This recovers all entries and is reversible. No automorphism division for the ambient host is involved.

In particular, for a full Steiner triple system, the sufficient threshold for the simultaneous fixed-palette conclusion of §6 is
$$
       \Pi(\mathcal H)/n^4\ge\frac1{12}\left(\frac19-\frac5{5607}\right)
                                      +\epsilon .
$$
Also, if this holds with a uniform slack in the triple links at a fixed positive fraction of the $(t-2)$-sets of a Steiner $S(t,t+1,n)$, then the same one-colour conclusion has exponent $t+\lfloor(k+2)/4\rfloor$ at span $k+t+1$. Apply (19) and the contradiction argument on each such link, then [grid Ramsey §1](grid-ramsey.md) with the actual grid arrays as input. For larger block sizes one can instead test systems of linear triple traces with distinct assigned blocks and use (17) on the partial systems. Neither condition on links follows from the design parameters alone.

[LITERATURE] See [Heinlein and Östergård, Figure 2 and Algorithm 7](https://arxiv.org/pdf/2110.00320#page=7) for standard configurations and exact counting on Steiner systems. Their table on [page 18](https://arxiv.org/pdf/2110.00320#page=18) gives the prism automorphism number 12. [Kwan and Pham, Lemma 2.1](https://hexagonmath.org/pdf/2611.00166v1#page=3) identify the grid and prism types in a leafless subconfiguration argument for a variational problem. The computations here concern sparse finite systems with $n^4$ normalization. No priority claim or transfer of a dense kernel extremum is made.

## 11. Checks

[DATA] [check_symmetric_prisms.py](check_symmetric_prisms.py), seed 1157982, counted 88,746 ordered records and 3,638 nondegenerate unordered prisms over 15 full and partial systems. Every actual prism had exactly 12 records. The checks of §§3–8 used 300 signings, 37,954 crossing tests, 44,300 ordered pair entries and 85,026 probes, including 21,990 constant probes. They included 6,510 signed and 14,706 residual outer profiles, with 2,820 repeated profiles across the two types. The finite computations keep the actual residual intersections and errors. They impose no asymptotic cut on a small example.

[FORMAL CHECK, partial] [SymmetricPrisms.lean](SymmetricPrisms.lean) checked nine finite reductions locally in Lean 4.36 with only the permitted axiom dependencies. These include the contradictory products from §8, a pointwise version of the tangent bound, and the constants in (16)–(18). The switching theorem, transfers, counting arguments and asymptotic errors remain hand proofs.
