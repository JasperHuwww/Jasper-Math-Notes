# Finite size error in the angle coefficient

[PROOF, provisional, high priority independent review] This uses [general depth](general-depth.md) and its notation throughout. It concerns a single tight component in a partial $S(t,r,n)$ without a bound on $n$. All constants below may depend on $t,r$.

## 1. Statement

Let $A_{\max}(m)$ be the largest possible number of member angles in a tight component on exactly $m$ blocks. Put $D=D_*$, $L=2D$ and define
$$
 \mathcal T=
 \begin{pmatrix}
  N & \ell(N+F)\\
  (bN+Pt)/2 & \ell\{b(N+F)+P[t+s(t-1)]\}/2
 \end{pmatrix},\qquad
 g=N+\ell(N+F)D,\quad \rho=\operatorname{tr}\mathcal T-g .
$$
Here $g,\rho$ are the two eigenvalues of the full-round matrix (9) in general depth. Then
$$
 Lm-2A_{\max}(m)=\Theta_{t,r}(m^\gamma),
 \qquad
 \gamma=\max\{0,\log(\rho)/\log(g)\}.                               \tag{1}
$$
This is for every integer $m\ge2$. The cases with $\gamma=0$ are exactly $s=2$ with $2\le t\le5$ and $t=2$ with $2\le s\le4$. Recall $s=r-t+1$.

Indeed $(1,D)$ is a positive eigenvector of $\mathcal T$ with eigenvalue $g>1$, and the matrix is strictly positive with determinant $\ell P[s(t-1)N-tF]/2>0$. Hence $0<\rho<g$. To compare $\rho$ to one, expand
$$
 2(1-g)(1-\rho)=
 2+N[\ell(P^2-3P-2t-2)-2]+\ell P(tP-t+2).                           \tag{2}
$$
For $P\ge6$ the coefficient of $N$ is nonnegative since $t\le P+1$. For $P\le5$ the pairs $(t,s)$ are $(2,2),(2,3),(3,2),(2,4),(4,2),(2,5),(3,3),(5,2),(2,6),(6,2)$, with right sides $-6,-18,-24,-4,-40,90,20,-30,342,42$. In particular there is no logarithmic borderline case.

## 2. Bounded times

Each nonseed block $G$ produces $\ell$ fresh points. Its **base degree** is its number of member neighbours in strictly smaller depths. This degree is at most three. For depth one there are just the seeds available. Otherwise order the preceding depth with an introducer of a latest point of $T_G$ last and place $G$ first in its own depth. In the prefix before that introducer there are at most two hits by [birth labels (1)](birth-labels.md), and there is at most one more at the introducer. The set of smaller-depth neighbours is independent of the order.

In any depth order each same-depth predecessor neighbour attaches an edge at an old projected point of the base tree as in [general depth §6](general-depth.md). At most $t$ projected edges can contain that point since their letters must be distinct. At least one edge through it is a base edge. Thus the number of earlier neighbours at insertion satisfies
$$
 d_G\le d_{\max}=3+(t-1)(1+3\ell).
$$
In a target subset at most
$$
                  K=N+\ell(N+F)d_{\max}                             \tag{3}
$$
marks have last time $G$, by the enumeration of general depth §2.

## 3. A strict loss at incomplete parents

Use the proof of general depth §§3–6 with the fixed point $D$ throughout. At $s=2$ the same formulas apply with $\ell=1$, no second fresh point, and only first near and second far levels. In this case $k=\beta w/t=1-\epsilon<1$ in the notation of general depth §4. Write
$$
          \Delta_h(S)=L|S|-2a_h(S)
$$
for a subset in depth $h$. Let $S$ now be a tested subset at depth $h+1$. Choose the order of the preceding depth by nonincreasing $M_G$ as there. Let $U_j$ be the set of preceding blocks with $M_G\ge j$, for $1\le j\le P$. A parent is called used if it is the last time of some block in $S$. A positive weight implies use. Let $B_0$ count used parents with $M_G<P$, **including** those of weight zero.

There is a constant $\eta>0$ depending only on the parameters such that
$$
        \Delta_{h+1}(S)\ge
              \frac{\rho}{P}\sum_{j=1}^P\Delta_h(U_j)+\eta B_0 .     \tag{4}
$$
First omit the last term. Sum (7) of general depth and apply its §6 calculation before using the prefix inequalities. Summation by levels gives
$$
 \Delta_{h+1}(S)\ge
 \frac{w s\ell(1-\beta)}{4}
             \sum_{j=1}^P\Delta_h(U_j).
$$
To identify the factor use $k=\beta s w/(2t)$ and $Pt(1+k)=(2D-b)N$. Thus
$$
   \frac{P w s\ell(1-\beta)}4=
   \frac{Pt k}{2D}=N-\frac{bN+Pt}{2D}=\rho.
$$
The final identity uses the second row of the eigenvector equation or the trace. Equivalently, on full rounds the weighting inequalities are equalities and $(L,-2)$ is a left eigenvector for $\rho$.

Here are the strict losses giving the last term in (4).

* Every nonempty proper group of near or far indices loses a fixed positive amount in (7) of general depth. The corresponding swap graphs are connected. From any vertex one can decrease its level to the lowest allowed one, where swaps in either coordinate connect that level. All internal transfer capacities can be made strictly smaller than one in absolute value. Indeed $\beta<1$, so for $s,t\ge3$ the nonzero upward transfers and $u_1+q$ are strictly below the endpoint bounds in §5 there, and $2q<1$. If the direct transfer equals one, move a sufficiently small positive part to the existing paths through a second fresh point, retaining both strict bounds $u_1+q<1$ and $u_1-2q>-1$. At $s=2$ use $k<1$ above. At $t=2$ the surplus is already constant. The minimum slack on a cut edge is therefore positive. The argument applies also to a singleton graph, which has no nonempty proper subset.
* If $0<M_G<P$, some base near group is nonempty and proper. If $M_G=0$ every nonempty base near group is proper as well. Hence for a used parent of weight zero it remains to consider only the case of empty base groups with all other groups full or empty.
* If an appended point has a full near group, its projected edge has an old base vertex with empty near group. At least one first-level index at the appended point omits the letter of that edge. The possible near partner at the old vertex is absent. This loses at least $2[1-s(1-\beta)/2]>0$ in (4) of general depth. The estimate applies because a full group has the same number of indices omitting each letter. If no near group is present, a full far group is needed for use. Its level-two vertices have no near partners, so the positive allowance $8-2\epsilon$ for their mixed contacts is entirely unused.

All these losses are on contributions assigned to this parent. They are additive across parents. Taking a positive minimum proves (4).

## 4. Lower bound on the deficit

Every member of $U_P$ is used and these parents come first. By (3) and the prefix inequality for $U_P$,
$$
     |S|\le N|U_P|+\ell(N+F)a_h(U_P)+KB_0\le g|U_P|+KB_0.             \tag{5}
$$
If $\rho>1$ then $0<\gamma<1$. We claim $\Delta_h(S)\ge c|S|^\gamma$ for all depths and subsets, with
$$
                      c=\min\{L-2D_1,\eta/K^\gamma\}>0 .
$$
Depth one uses (3) in general depth and integrality. In the induction, all $U_j$ have size at least $|U_P|$. By (4) and $g^\gamma=\rho$,
$$
  \Delta_{h+1}(S)\ge c(g|U_P|)^\gamma+\eta B_0
                                  \ge c|S|^\gamma .
$$
This uses subadditivity and $B_0^\gamma\le B_0$. Summing over depths and adding the seed deficit $2L-2$ gives the lower side of (1). When $\rho<1$ the seed deficit alone suffices.

## 5. Matching construction at every size

Take the full construction of general depth §7, ordering each new round by nondecreasing last time of its marks. Any prefix is a tight component for its induced member angles. In a complete round the sum of incoming and internal angles counts the newly added angles. Earlier angles cannot become members later by nonmerger.

For a prefix $U$ of a depth $h$ round, let $S(U)$ in the next round consist of the entire time groups with last time in $U$. Then
$$
               \begin{pmatrix}|S(U)|\\a_{h+1}(S(U))\end{pmatrix}
                  =\mathcal T\begin{pmatrix}|U|\\a_h(U)\end{pmatrix}.                     \tag{6}
$$
Indeed the full enumeration at time $G$ uses only earlier depths, partners at earlier times, and the same time group. A partner at a later time would be charged at that later time and is not included in the partial angle count. The ordering by last time ensures that all required earlier partners are present. The formula follows by summing the per-time terms of general depth §7 over $U$. In particular $\Delta_{h+1}(S(U))=\rho\Delta_h(U)$.

Every prefix of the new round adds at most one incomplete time group to such an $S(U)$. Its extra deficit is at most $LK$ by (3). Thus the largest prefix deficit of a single round is $O(\rho^h)$ when $\rho>1$, and $O(1)$ otherwise. The deficits of the complete rounds are exactly geometric with ratio $\rho$. The size of a complete round is $\Theta(g^h)$ by the two eigenvalues of $\mathcal T$ and the positive first vector. Truncating at any $m$ gives total deficit $O(m^\gamma)$, including the bounded case. This proves (1).

## 6. Consequence and tests

The best upper bound based only on the maximum of $2A/m$ for $m\le k-1$ now has the form $L-\Theta(k^{\gamma-1})$. The same order of improvement over the limiting coefficient holds in the outside-pair factor of [mark times (6)](mark-times.md). Further improvements of the host threshold could use restrictions beyond tightness.

[DATA] [Gap checks](check_depth_gap.py) checked 841 parameter pairs, 1,056 complete time boundaries, 34,560 prefix sizes including seed extensions, and 302 direct recomputations of small prefixes. The augmented [subset check](check_general_weights.py) verifies the extra positive loss at 2,447 incomplete parents including 992 of weight zero, at the finite depth parameters. These are diagnostic checks. The proof at the fixed point is by hand and has not been formally verified.
