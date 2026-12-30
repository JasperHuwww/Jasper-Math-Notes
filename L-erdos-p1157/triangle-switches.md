# Ordinary octahedra force seven switches by graph removal alone

[PROOF, provisional hand proof for independent review] This is a direct proof of [metric switches (2)](metric-switches.md) without a metric or approximate-group inverse theorem. It works with four different partial Latin relations. The inputs are [the fixed-corner reading of a cube](face-triangles.md), the [seven-step walk](seven-switches.md) and the graph version of duplication from the [independent Ramsey audit §1](ramsey/switch-duplication.md). The only external theorem used here is ordinary [triangle removal](https://arxiv.org/pdf/math/0503572v2#page=1).

## 1. Statement

All six parts have size at most $n$, and may be padded to size $n$. Consider a partial Latin table $E$ on rows $X$, columns $Y$, labels $Z$, and auxiliary partial Latin maps
$$
          A:I\times J\to X,\quad B:J\times K\to Y,\quad C:K\times I\to Z.
$$
Write $G(i,j,k)$ for the test that all entries exist and
$$
                  E(A(i,j),B(j,k))=C(k,i).
$$
Every equality of entries in this note requires them to exist. Suppose $\sum G\ge\delta n^3$ for fixed $\delta>0$. Give all $X\times Y$ positions any two colours $F$, with no restrictions at holes.

Then at least $c_\delta n^3$ ordered pairs of distinct cells of $E$ of equal label have their **two crossed positions of the same colour**, for all sufficiently large $n$. The colour need not be the same as either matched cell. In particular this follows from $\mathcal N_E\ge\delta n^5$, where $\mathcal N_E$ counts ordered pairs of ordered rectangles with all four labels equal in corresponding slots.

For the last implication, the eight cells have the incidence pattern of a cube. Its edge variables are rows, columns and labels in the three respective directions. Fix one cell. Each of its three neighbours now induces a partial bijection between the other two variables at that neighbour. Take one free input from each such pair. The three cells at distance two now give $A,B,C$ on pairs of inputs up to independent reindexing at their ends. The opposite cell is the test in $E$. There are at most $n^2$ choices for the fixed cell, so one choice works. This argument allows repeated entries.

## 2. A root with two auxiliary indices

For $h=(j_1,j_2)\in J^2$ let $\alpha:I\to I$ and $\beta:K\to K$ be the partial injections
$$
       A(i,j_1)=A(\alpha i,j_2),\qquad
       B(j_1,k)=B(j_2,\beta k).                                   \tag{1}
$$
They need only be evaluated where defined. Call $(h,p,r,j)$ a root when
$$
 \begin{split}
      &G(p,j,r),\quad G(\alpha p,j,r),\quad G(\alpha p,j,\beta r),\\
      &C(r,p)=C(\beta r,\alpha p).                                 \tag{2}
 \end{split}
$$
There are $\Omega_\delta(n^5)$ distinct roots. The mixed test $G(\alpha p,j,r)$ is important.

**Proof.** By Cauchy there are at least $\delta^2 n^4$ tuples $(i,k,j,l)$ with $G(i,j,k)G(i,l,k)=1$. Group them by $j$ and $x=A(i,l)$. In each group put triangles
$$
                       (i,k,z),\qquad z=C(k,i)
$$
in the tripartite graph on $I,K,Z$ formed by their edges. The triangles are edge-disjoint. Any edge determines $i,k,z$ by the Latin property of $C$, then $i,x$ determine $l$ by that of $A$. Thus a positive fraction of the $n^2$ groups have $\Omega_\delta(n^2)$ such triangles. By triangle removal each of those graphs has $\Omega_\delta(n^3)$ triangles in total.

Read an arbitrary graph triangle as $(i',r,z)$. Its $r,z$ edge comes from a tuple $(p,r,j,j_1)$, and its $i',z$ edge from $(i',k',j,j_2)$. In particular
$$
         A(p,j_1)=x=A(i',j_2),\qquad C(r,p)=z=C(k',i').
$$
The two tests at $j_1,j_2$ both give actual cells with row $x$ and label $z$ in $E$. Therefore $B(j_1,r)=B(j_2,k')$ by Latin uniqueness in $E$. This proves $i'=\alpha p,\ k'=\beta r$. The two originating tuples give the first and third tests at $j$ in (2). The remaining graph edge $i',r$ gives the middle one. The recovered root remembers $j,x,i',r,z$, so there is no multiplicity loss. This proves the claim.

## 3. Two faces

Fix $h$ and put $u=A(p,j)$ and $v=B(j,r)$ at a root. Any three of $p,r,u,v$ recover $j$ and the remaining variable, by Latin uniqueness in $A,B$. Thus there are at most $n^3$ roots per $h$.

For arbitrary $P,R$ require $\alpha P,\beta R$ defined and put
$$
                  t_{PR}=C(R,P)=C(\beta R,\alpha P),
             \qquad s_{PR}=C(R,\alpha P).
$$
Use this as a test on $P,R$ in both faces. On $(P,R,u)$ recover $j_u$ from $A(P,j_u)=u$ and require $G(P,j_u,R),G(\alpha P,j_u,R)$. On $(P,R,v)$ recover $j_v$ from $B(j_v,R)=v$ and require $G(\alpha P,j_v,R),G(\alpha P,j_v,\beta R)$. Undefined readings fail. The following vertices are now actual:
$$
 \begin{split}
    c_{PR}&=B(j_u,R),& a_P&=A(\alpha P,j_u),\\
    b_{PR}&=A(\alpha P,j_v),& w_R&=B(j_v,\beta R).
 \end{split}                                                       \tag{3}
$$
In particular $a_P$ is independent of $R$ and $w_R$ of $P$. The equalities in $E$ are
$$
       E(u,c_{PR})=E(b_{PR},w_R)=t_{PR},\qquad
       E(a_P,c_{PR})=E(b_{PR},v)=s_{PR}.                           \tag{4}
$$
At the root both tests pass, $j_u=j_v=j$, $c_{pr}=v$ and $a_p=b_{pr}$.

For $\Omega_\delta(n^2)$ choices of $h$ the root set gives a subprobability of mass $\Omega_\delta(1)$ on $(p,r,u,v)$ by giving each root mass $n^{-3}$. Its triple marginals are bounded by uniform product. Apply [seven switches §2.1](seven-switches.md) keeping the root and taking independent $p',r'$. Explicitly, slice first at $r$ and use the graph on $p,u,v$ with the two passing edges and the opposite edge of low fresh-$p$ degree. Triangle removal bounds the root mass of that last test. Then group $(p,p')$ as one vertex, slice there and repeat at $r$. We obtain
$$
        \Omega_\delta(n^7)\quad
          (j_1,j_2,p,p',r,r',j)                                  \tag{5}
$$
with all four choices of $(P,R)$ passing. The original identities are needed only at $(p,r)$.

## 4. Seven comparisons and their exact loads

Use (4) to move between the two crossed positions of a pair of matched cells. The table records the step, corner, label type, matching columns and the new position. The last column will be used to count backwards.

| Step | $P,R$ | Type | Columns | Position after the move | Omitted input |
|---|---|---|---|---|---|
| 0 | | | | $(a_p,v)$ | |
| 1 | $p,r$ | $t$ | $v,w_r$ | $(u,w_r)$ | $j_2$ |
| 2 | $p',r$ | $t$ | $c_{p'r},w_r$ | $(b_{p'r},c_{p'r})$ | $p$ |
| 3 | $p',r$ | $s$ | $c_{p'r},v$ | $(a_{p'},v)$ | $p$ |
| 4 | $p',r'$ | $s$ | $c_{p'r'},v$ | $(b_{p'r'},c_{p'r'})$ | $r$ |
| 5 | $p',r'$ | $t$ | $c_{p'r'},w_{r'}$ | $(u,w_{r'})$ | $j_2$ |
| 6 | $p,r'$ | $t$ | $c_{pr'},w_{r'}$ | $(b_{pr'},c_{pr'})$ | $r$ |
| 7 | $p,r'$ | $s$ | $c_{pr'},v$ | $(a_p,v)$ | $r$ |

Fix a step, its actual label and its ordered matching columns. Fix also four of $j_1,j_2,p,p',r,r'$ by leaving out $P$ and the last column of the table (formal slots, even if some values coincide). Then the whole record is determined.

* The known $R$ and label recover $P$ from $C(R,P)$ at a $t$ step, or first $\alpha P$ from $C(R,\alpha P)$ at an $s$ step and then $P$ via (1). In the second case both indices of $h$ are known. With $P,R,c_{PR}$ known, recover $j_u$ from $B$ and then $u$ from $A$.
* When $p$ or $r$ was omitted, an $s$ step gives $v$ directly. At a $t$ step recover $j_v$ from $w_R=B(j_v,\beta R)$ and then $v$. Now three of $p,r,u,v$ are known and recover the original $j$ and the remaining parameter.
* When $j_2$ was omitted, $p,r,u$ give $j,v$. Recover $j_v$ from $v=B(j_v,R)$, then $\beta R$ from $w_R=B(j_v,\beta R)$, and finally $j_2$ from $B(j_2,\beta R)=B(j_1,R)$.

Hence each step has load at most $n^4$. At most $7n^6$ records have an equal-column step. In every remaining record some step has equal crossed colours, since seven strict flips cannot close. Division by $7n^4$ proves §1. The proof uses no independence between steps.

## 5. Scope

By [half cap §1](half-cap.md), density tending to half with $o(n^3)$ marked hits at this pivot forces the position indicator to have cut discrepancy $o(1)$ from half. Thus on pairs of marked matching endpoints the two crossed indicators agree only $o(n^3)$ times, by [seven switches §5](seven-switches.md). This rules out the hypothesis of §1. It also gives every conclusion of [metric switches §6](metric-switches.md) concerning ordinary octahedra, intercalates and mixed four-table tests without the metric inverse theorem. For an ambient constraint with only one role marked, use either the direct hypothesis of §1 or the three reflections in metric switches (9).

In a group table with entry $xy^{-1}$ one can take $A(i,j)=ij^{-1}$, $B(j,k)=kj^{-1}$, $C(k,i)=ik^{-1}$. Each cell has exactly $n$ representations, so any positive-density mark satisfies the auxiliary hypothesis. The equal-colour conclusion alone at low density can leave both crossed positions unmarked. There is no arbitrary-density four-hit conclusion here.

## 6. A short metric corollary and a finite support bound

For a partial table $D$ with $m$ entries, form a matrix $L$ whose rows are ordered row pairs $(x,x')$ and whose columns are ordered label pairs $(t,s)$. An entry is one if the two rows carry the two labels respectively in a common column. Such a column is unique. Let $K=LL^\top$ and $H=|\operatorname{supp}K|$. Then
$$
          \mathcal N_D=\sum K^2,\qquad
          H\mathcal N_D\ \ge\ \left(\sum K\right)^2
                  \ \ge\ m^8/n^8 .                              \tag{6}
$$
The first sum is entrywise. Expanding it chooses two ordered label pairs shared by both row pairs, exactly the two rectangles. The total of $L$ is the sum of squared degrees of the original columns, at least $m^2/n$. Squaring and dividing by $n^2$ gives the lower bound on $\sum K$ by Cauchy. These statements also hold for empty tables.

If $D$ is a chart of [metric switches (1)](metric-switches.md) with **any** accuracy $e<1/8$, then $H\le n^3$. Indeed for $K_{(x,x'),(a,a')}>0$ a common label pair $(t,s)$ gives
$$
           d(X_x X_{x'}^{-1},Y_tY_s^{-1})\le2e,\qquad
           d(X_a X_{a'}^{-1},Y_tY_s^{-1})\le2e .
$$
Thus $X_{a'}$ is located to within $4e$ by the three other row coordinates, so there is at most one $a'$ by separation. Only row separation was used. This proof includes pseudometrics with infinite distances if the triangle inequalities and invariances hold. More generally $H\le b n^3$ for a uniform bound $b$ on the number of row coordinates in each such ball, counted with their indices.

Consequently any fixed positive-density such subtable forces the conclusion of §1, even if $e$ varies below $1/8$. The strict inequality matters in the uniqueness argument. We make no optimality claim. This replaces both the net construction of metric switches and the intermediate $1/1280$ refinement of the Ramsey audit for this corollary.

A weighted form of (6) also follows without metrics. For a list $\mathcal L$ of at most $b n^3$ ordered quadruples of rows,
$$
            \sum_{\mathcal L}K\le (b n^3\mathcal N_D)^{1/2}.
$$
Thus at $L(E,F)=o(n^3)$ as defined in metric switches §1, for **every** $D\subseteq E$ and any prediction of boundedly many fourth rows from the other three, only $o(n^4)$ occurrences of a shared label pair are predicted. The same holds for any choice of axes, by the cube description. This is a restriction on the mass of predictions, not just on the size of the support.

## 7. Quantifiers and finite checks

One can take a tripartite triangle-density threshold $\theta(a)>0$ for deletion of fewer than $a$ edges in total in normalized pair units. For $0<\delta\le1$ let $f(x)=x\theta(x/2)/2$. The group count in §2 gives root density at least $b=\delta^2\theta(\delta^2/2)/2$. Indeed at least a $\delta^2/2$ fraction of the groups have at least $\delta^2 n^2/2$ edge-disjoint triangles. At least $b/2$ of the environments have root mass at least $b/2$. Apply the mass bound of seven switches §2.1 twice with triple domination one. The number of ordered distinct pairs in §1 is at least
$$
             \left(\frac{b}{14} f(f(b/2))-\frac1n\right)n^3 .     \tag{7}
$$
Here a matching pair is ordered by the column order in the loaded step. No quantitative inverse input is used.

The [finite checker](code/check_codex_triangle_switches.py) independently projects each fixed cube corner, checks the sum of the auxiliary counts against the ordinary count and checks (6). It constructs the actual graph edges of §2 and decodes each step after deleting the specified inputs. On 24 examples including partial tables, a nonabelian table and a trade in the cyclic table of order six, 56,642 graph triangles gave distinct roots within their examples, including 43,041 triangles beyond the generating list. The checker used all 60,007 roots satisfying (2) for the corresponding projections. Of 1,133,235 passing records, 149,729 had all steps nontrivial. All 7,932,645 individual decodings agreed. On the traded full table the ordinary count is 6,240 and $H=312>6^3$, with 4,224 nontrivial records. This exercises the direct proof beyond the one-separated $e<1/8$ hypothesis on the full table. Finite tests cannot establish the density thresholds.

## 8. A packing of trails through prescribed marks

For a fixed $E$ make a simple graph on the **whole** position board. Its edges are the nontrivial switches, joining the two crossed positions of two distinct cells in $E$ with the same label. The unordered endpoints of an edge determine the two matched cells and their label by reversing the crossing. Thus there are no parallel edges.

Under §1 there is a packing of $\Omega_\delta(n^3)$ edge-disjoint closed trails of length seven in this graph. Each starts at a cell of $E$. In each trail the seven switch labels and the label of the starting cell are **eight distinct labels**. The vertices need not all be distinct. In particular removing fewer than $c'_\delta n^3$ switch edges cannot leave a bipartite graph.

To see this, discard records in (5) with coincident values among the eight formal labels $t_{PR},s_{PR}$. For a fixed two slots with different formal $R$ indices, fix all but one such index. The equality determines the missing input by the Latin property of $C$. At the same $R$ with different $P$ indices use injectivity of $\alpha$ if needed. The last case is $s_{PR}=t_{PR}$, which forces $\alpha P=P$ and hence $j_1=j_2$. Thus this costs at most $28n^6$ records in addition to the earlier $7n^6$. The remaining walks are trails since their labels differ. An unordered switch edge has load at most $14n^4$ across all steps. Greedily choosing one trail and discarding every record using any of its seven edges therefore costs at most $98n^4$ records per choice. This proves the packing.

There are also $\Omega_\delta(n^5)$ distinct ordered trails with a distinguished start. A trail specifies all eight labels, the starting column $v$ and the row $u$ after step one. Allow $p,j_1$ to be free. Recover $r$ from $t_{pr}$, $p'$ from $t_{p'r}$ and $r'$ from $t_{pr'}$. The label of the start gives $\alpha p$ from $s_{pr}$. Then (1) determines $j_2$, and $A(p,j)=u$ determines $j$. Thus the multiplicity is at most $n^2$. Both these counts can be kept after pre-deleting any $o(n^3)$ switch edges, since this costs $o(n^7)$ records by the load bound.

Here is a precise localization. Take the set $E_0$ of cells of $E$ with at least $\delta n/2$ representations in $G$. Then $|E_0|\ge\delta n^2/2$, since a cell has at most $n$ representations. For every $R\subset E_0$ with $|R|\ge\eta n^2$, repeat the proof using $R$ as the entire marked table. Its representation density is at least $\eta\delta/2$. This gives the packing and the ordered count with the start and all fourteen matched cells in $R$. In particular, given $\eta>0$, all but at most $\eta n^2$ of the cells of $E_0$ start at least $c(\delta,\eta)n^3$ distinct such ordered trails in the graph for $E$, even after the stated sparse deletion. Otherwise apply the ordered count to the set of deficient starts and take $c$ smaller than its lower bound in units of $n^5$. For a group table one may use $E_0=E$. This conclusion does not put all the *visited* positions in $R$.
