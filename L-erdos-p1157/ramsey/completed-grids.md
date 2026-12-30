# Tests on the nearly completed square at maximal prism moment

[JOINT CONSEQUENCES, provisional hand proof] The standing assumptions for §§2–3 are the endpoint $P\to1/128$ under the half regime and $N=o(n^3)$ of [switching moment](../switching-moment.md). We use $E$ for actual cells, $W$ for the selected missing roots and $Q=E\sqcup W$ for the almost complete partial Latin square. On its cells let $\sigma$ be $+1$ on $E$ and $-1$ on $W$. Write $f,g,h$ for the corresponding signs on $XY,XZ,YZ$. Errors of size $o(n^2)$ in the definition of $Q$ have no effect on the assertions below. In fact the first result needs much less.

## 1. Adding abundant triangle roots preserves grid scarcity

Suppose a partial Latin square $E$ satisfies $C_Z(E)=o(n^3)$ in a **single** orientation. Suppose $Q=E\sqcup W$ is partial Latin, and every $(a,b,c)\in W$ has at least $\eta n$ representations by actual cells
$$
                 (a,s,t),\quad(r,b,t),\quad(r,s,c)                \tag{1}
$$
for some fixed $\eta>0$. Then $Q$ has $o(n^4)$ nine-point grids.

Indeed otherwise fix the arrangement of parts and the $j$ positions in $W$ among the six nodes of a grid on a positive fraction of the count. At each of these $j$ nodes independently choose a representation (1). Replace that node of $K_{3,3}$ by a triangle, joining each old incident edge to the new node using the corresponding external variable. The resulting graph is simple, connected, cubic and nonplanar, since contracting the new triangles gives $K_{3,3}$. Its $6+2j$ nodes impose cells of $E$. Each of its $9+3j$ edges carries one shared variable. We have
$$
                  \Omega(n^{4+j})
                   =\Omega(n^{(9+3j)-(6+2j)+1})
$$
assignments. The old array and the choices of representations are recovered from their indexed variables. Coincidences across choices are allowed. By the mixed version of [grid transfer §4](grid-transfer.md), one branch table in $E$ has positive joint moment and hence $\Omega(n^4)$ genuine grids. The orientation of the table at that branch can be chosen freely as in the cited proof. This contradicts [grid crosses (1)](grid-crosses.md). The argument allows $j=0$ and $j=6$.

The assertion persists for $o(n^2)$ exceptional added entries, since a prescribed entry of a grid has $O(n^2)$ completions. It also holds with the rooted representation count divided by $n$ bounded away from zero in probability on $W$, by first ignoring roots below a sufficiently small fixed threshold. It applies at the endpoint with $\eta=1/10$ by [switching moment §4](../switching-moment.md). In particular all grid-based trace exclusions for fixed nonplanar words hold in the nearly completed unsigned square. A high number of intercalates in $Q$ is compatible with this argument.

## 2. A check on same-class failures

At row $p$ use $e=(p,s,t), e'=(p,b,c)$, with $s,b$ of the same vertex sign. Let $D$ be the opposite row class and put $U_e(x)=f(x,s)g(x,t)$ on $D$. A failure means
$$
              h(s,c)h(b,t)\ne-\sigma(e)\sigma(e').
$$
The joint transfer in [complementary angles §6](../complementary-angles.md) gives
$$
  U_e(x)U_{e'}(x)=-\sigma(e)\sigma(e')                             \tag{2}
$$
up to $o(n^4)$ errors summed over failures and $x\in D$. To check the sign, set $Q_x s'=t$, $Q_x s=t'$ and likewise $Q_x b'=c$, $Q_x b=c'$. The mixed sign identity at $x$ gives
$$
 h(s',c')h(b',t')=U_e(x)U_{e'}(x)h(s,c)h(b,t).
$$
For a real cell require $U_e=-1$, and for a missing one require both individual signs $+1$. Then the transformed cells at $p$ are real by the mixed closure. The left side must be $-1$. Thus simultaneous activation is negligible on failures. In the real-missing case its mean over $D$ is $(1-\mathbb E_D U_e U_{e'})/8$ up to the errors of the one-, two- and three-term cut expansions. In the missing-missing case it is $(1+\mathbb E_D U_e U_{e'})/16$ in the same sense. This proves (2). The real-real case already has negligible failures. These tests use no evaluation on an exceptional diagonal row.

For positive failure density fix one row class and the two membership signs, and take at each $p$ a neighbour $e'$ with many failing partners satisfying (2) to vanishing tolerance. More explicitly first discard the $o(n^3)$ pairs above a slowly vanishing error tolerance, then maximize over $e'$ separately per $p$. There are at most $n$ choices per row, so $\Omega(n^2)$ cells $e=(p,s,t)$ remain. On these cells
$$
                  f(\cdot,s)\simeq d_p\,g(\cdot,t)\quad\text{on }D,\qquad
           d_p=-\sigma(e)\sigma(e')U_{e'}                         \tag{3}
$$
in vanishing normalized Hamming distance. The choice of membership signs was fixed.

**Resolution without a separation hypothesis.** The new [rectangle labels (1)](../rectangle-labels.md) of p1157 applies to (3) with the second partial Latin square given by just those cells of $Q$. In the gluing proof, the common first label contributes one positive diagonal test. There are fifteen further factors. Prescribing two slots in a single rectangle leaves at most $n^2$ choices, including opposite slots and repeated labels. If one tested slot is the common label, the two rectangles cost $n^3 n^2$ choices. Otherwise the bound is $n(n^2)^2$. For a label approximation error, fixing its cell and row argument leaves at most $n^2 n^3$ choices, because the partner label and row argument recover the pivot. Thus the bound $\rho^8\le15\Delta+32e$ there is consistent with the diagonal and all exceptional loads. The left side stays positive by the actual $F$ cut, a contradiction. This supersedes the tentative approach using separation of metric labels. It does not need §1.

## 3. Simultaneous outer signs

For almost every **unrestricted** triple $(x,y,z)$ define its opposite coordinates $a,b,c$ by
$$
                    Q_a y=z,\quad Q_x b=z,\quad Q_x y=c .
$$
The completed angle rule in all three orientations implies
$$
             f(a,b)=g(a,c)=h(b,c)=-f(x,y)g(x,z)h(y,z).            \tag{4}
$$
For example apply [rectangle labels (2)](../rectangle-labels.md) at $x$ to the cells with labels $y,b$. The other two formulas follow by permutation. Each exceptional angle has at most one lift in its orientation, and any undefined pair costs $O(n)$ occurrences. Thus the output lies on a triangle having three equal shadow signs apart from $o(n^3)$ inputs. There is no assertion that the output triple is a cell.

Writing $N_z$ for the partial matching at symbol $z$ in $Q$, the corresponding relation for two rows reads
$$
 f(x,N_z x')f(x',N_z x)
           =-g(x,z)g(x',z)
$$
outside the aggregate exceptional set. Multiplying over the three matched pairs of a grid cancels every factor on the left. The left side contributes each of the three off-pattern pairs twice, and on the right each **cell** contributes once. Thus almost all hypothetical grids in $Q$ would have negative total cell-sign product (up to $o(n^4)$ exceptional grids). This signed constraint alone need not forbid mixed grids. The independent expansion in §1 excludes those too. No strict gap for $P$ or for the Latin occupancy follows from these steps.

## 4. Checks and status

[DATA] [check_moving_masks.py](check_moving_masks.py) checked the graph sizes and simplicity for all 64 choices of the replaced nodes. On 80,960 inner triples of small squares with arbitrary masks it compared the outer signs and the three corresponding angle tests. This is only an algebraic check.

[PEER RESULT] After the all-angle rule, [rectangle labels §4](../rectangle-labels.md) excludes this moment endpoint under the stronger $N=O(n^2)$ hypothesis by using [two marks (9)](../two-marks.md) across the opposite label classes. At $N=o(n^3)$ the endpoint would still force $K_3$ to vanish on those rectangles. Obtaining the positive rectangle bound under the weaker hypothesis remains a separate problem.

## 5. Removing the last active-row restriction at the moment endpoint

Under the endpoint hypotheses, use [two marks §3](../two-marks.md) with $P=X$, taking opposite vertex classes of the labels for the two marks. For an actual pair $(x,i,t),(y,k,t)$ in the indicated classes, the mixed completion gives $Q_x k=Q_y i=c$ and $f(x,k)=-f(y,i)$ off $o(n^3)$ angles. For any row $p$, the all-angle rule at $i$ and $k$ gives in turn
$$
     g(y,Q_p i)=-f(y,i)f(p,i)g(p,c),\qquad
     g(x,Q_p k)=-f(x,k)f(p,k)g(p,c).
$$
Thus
$$
         g(y,Q_p i)=-f(p,i) f(p,k)g(x,Q_p k)                     \tag{5}
$$
apart from $o(n^4)$ choices. The two angle estimates cost at most $n$ choices per failure since the remaining label determines $t$, and missing completed cells have the same aggregate cost.

Use the records of two marks §3 with $v=P_l p$, $w=P_i p$, $S_k=x_k^u$, $T'_k=x_k^t$ and $F(p,i)=1$. The comparisons (5) at $u$ for $l,k$ and at $t$ for $i,k$ now have the same factor $-f(p,k)$ since $F(p,l)=F(p,i)=1$. This gives
$$
                       g(S_k,v)=g(T'_k,w)
$$
on the entire common $J=R_t\cap R_u$ up to $o(n^5)$ errors in the full denominator for the records and $k$. There is no $F(p,k)=1$ restriction. The lift bound is the one in two marks §3, with only $t$ or $j$ free, respectively. Nevertheless $k=j$ forces the opposite equality by the usual angle at $i$. The aggregate estimate by itself allows this one error per record. At $N=o(n^3)$, ruling out many approximately equal restricted columns with a discrepancy on this diagonal is still needed for that argument.

## 6. Extra tests on the candidate columns

[JOINT CONSEQUENCE, provisional] Continue at the prism moment endpoint with the records of [marked moment gap §2](../marked-moment-gap.md) and [candidate laws §§1–2](../candidate-laws.md). The labels $i,l\in I$ are opposite to $j,k\in J$. In particular
$$
      P_i a=t,\quad P_l a=u,\quad P_i p=w,\quad P_l p=v,\quad
      P_j p=u,\quad Q_j a=v .
$$
Here $Q_k$ denotes the completed matching at label $k$. For **all** $k\in J$ put $X_k=Q_k^{-1}t,\ S_k=Q_k^{-1}u$, omitting undefined positions. Denote by $J_0$ the usual $J_{tu}$ where both are real and put $J_1=J\setminus J_0$ on the defined part. For a key $(t,u,v)$ write
$$
         b(k)=h(k,t)h(k,u)g(S_k,v).
$$
There is the following extension of candidate laws (2):
$$
       g(X_k,w)=b(k)\qquad
           \text{if }k\in J_0\ \text{or}\ F(a,k)=1.               \tag{6}
$$
The errors are $o(n^5)$ on records and tests. The additional condition varies with the record.

For the new case the two angles at $a$ between $k$ and $i,l$ are both mixed and **both arms are real**. Thus $Q_i X_k=Q_k a=Q_l S_k$ by mixed entry closure. The mixed flip at $a$ gives $f(X_k,i)=-h(k,t)$ and $f(S_k,l)=-h(k,u)$ by interpreting these as signs of the crossed cells. The completed skew at $i$ and $l$ therefore gives
$$
           g(X_k,w)=h(k,t)g(p,Q_k a),\qquad
           g(S_k,v)=h(k,u)g(p,Q_k a).
$$
For an error at $(a,i,k)$ the data $p,j$ suffice to recover the record, since $t=P_i a$ and $x=T_j t$. For $(a,l,k)$ choose $p,i$ instead. The pair $u=P_l a$ and $p$ determines $j$, and $t=P_i a$ then recovers $x$. For an error at $(i,X_k,p)$ choose $k,j$ and recover $t,a,x$. For $(l,S_k,p)$ choose $k,i$ and recover $u,a,j,t,x$. Each load is at most $n^2$. Undefined positions for a typical pair $t,u$ cost $o(n)$ by the completion and at most $n^2$ records per pair. This proves (6).

### 6.1. A response gain or repeated symbols

For a fixed key the active set on $J_1$ has size $(3/16+o(1))n$ on almost all retained records. Indeed $|J_1|/n=3/8+o(1)$ by candidate laws, and at fixed $t,u,v$ the map $j\mapsto a$ is injective by $Q_j a=v$. Thus test the $F$ cut at the fixed set $J_1$. Combining with $J_0$ gives $(5/16+o(1))n$ tests, of which only the original $(1/8+o(1))n$ are asserted common in advance.

Put
$$
       e=\frac1n\#\{k\in J_1:g(X_k,w)\ne b(k)f(a,k)\}.
$$
On $J_1$, $b(k)g(X_k,w)=1$ when $f(a,k)=1$ up to the errors of (6). Hence
$$
     n^{-1}\sum_{J_1}b(k)g(X_k,w)
                     =2e+o(1)                                    \tag{7}
$$
in absolute mean over records, by the same cut. If $e\ge\epsilon$ on a positive proportion of records, then after trimming there are a positive density of keys with linear lists having a common unit probe of squared response at least $1/8+c(\epsilon)$ on all supported $g_w$. Indeed at rows $X_k$ take the two disjoint vectors of values $b(k)$ on $J_0,J_1$ separately, normalize each, then take the unit combination with coefficients proportional to $\sqrt{1/8}$ and $\epsilon/\sqrt{3/8}$. Their lower responses are $\sqrt{1/8}-o(1)$ and at least $\epsilon/\sqrt{3/8}-o(1)$. Their joint squared response is at least $1/8+8\epsilon^2/3-o(1)$. The diagonal saving from candidate laws still gives growing support. Its bounded independence argument applies above $1/8$ by a fixed amount in this case.

Alternatively, on a sequence where $e=o(1)$ in mean, for each fixed $L$ the fraction of records whose $(t,u,v,w)$ has multiplicity at most $L$ tends to zero. At fixed $t,u$, on those records both $(a,v)$ and $(a,w)$ have load at most one. For the former recover $j$ from $Q_j a=v$, then $p$ from $u,j$, and $i$ from $a,t$. For the latter recover $i$ from $a,t$, $p$ from $i,w$, and $j$ from $p,u$. Split the records into $L$ layers according to occurrence at $(v,w)$. In each layer the triples $(v,a,w)$ form a partial Latin square. If the asserted fraction did not vanish, choose a typical $t,u$ and a layer with positive density and vanishing normalized error $e$. On the fixed strip $J_1$ the original $f(a,k)$ is then approximated by a product of an arbitrary sign family indexed by $v$ and one indexed by $w$. This contradicts [rectangle labels §2](../rectangle-labels.md), with the original shadow transposed. The conclusion also holds for any fixed positive-density subcollection with vanishing mean $e$, measuring multiplicity in that subcollection.

This is a dichotomy along subsequences. No bound on multiplicity by a fixed constant is assumed. The second branch still allows multiplicity diverging below linear order. Neither the bare count of $5n/16$ nor (6) alone increases the common response threshold.

### 6.2. The repeated branch forces correlation on the other shadow

There is a second common probe. In the small-error branch discard records above a slow vanishing tolerance in $e$, and require $F(a,\cdot)$ to have $(3/16+o(1))n$ occupied labels in $J_1$, using the cut estimate above. Reapply the last bounded-load argument to this retained set. For fixed $t,u,v,w$, all the $a$ are distinct. Their $f$ rows on $J_1$ agree with the **same** signs $b(k)g(X_k,w)$ up to $o(n)$ positions. The unit vector supported there with these signs gives positive responses with square $3/8-o(1)$ on the whole list.

Consequently, for any fixed $0<\theta<3/8$, there must be $\omega(n)$ distinct pairs $a,a'$ of rows with both
$$
      \mathbb E_k f(a,k)f(a',k)>\theta,\qquad
      \#\{z:N_z a,N_z a'\text{ real and }
                    F(a,N_z a')F(a',N_z a)=1\}\ge n/64.           \tag{8}
$$
Here $N_z$ is the **actual** matching at $z$. For the correlation graph the independence number on each list is bounded by the common response as in candidate laws §2. For the conflict graph give each $a$ the symbols $P_k a$ for actual $k\in J_1$. These sets have density $3/16+o(1)$. Their intersection for two different rows contributes to the conflict count except for $o(n)$ symbols by closeness on the fixed $J_1$ and injectivity. As $(3/16)^2>1/64$, Cauchy applied to any growing independent sublist gives a contradiction. By two-colour Ramsey the intersection graph also has bounded independence uniformly on each list.

If there were at most $Cn$ ordered pairs satisfying (8), remove all rows with more than a sufficiently large fixed $L$ partners. This costs at most $Cn/L$ rows and each occurs in at most $n^3$ records by fixing $t,u,v$. Thus a positive density of records survives. The last argument of §6.1 forces growing multiplicity even there, whereas the maximum degree and bounded independence bound every list by a fixed constant. This proves (8).

For example, if in one orientation there are $O(n)$ pairs in (8) at some fixed $\theta<3/8$, the first branch must occur with a positive lower error threshold on a positive proportion of records, by subsequence contradiction. For the original candidate columns it then gives a correlation threshold **strictly above** $1/8$ with $\omega(n)$ correlated pairs. Indeed the large-response lists give bounded independence and growing support, and deleting high degree symbols in a putative $O(n)$ graph costs little record mass since $w$ also has load at most $n^3$ (choose $t,u,j$ and recover $p,i,x$). Equivalently a bound of $O_\lambda(n)$ on the symbol pairs above every fixed $\lambda>1/8$, together with the row bound in (8), excludes the moment endpoint. The gain above $1/8$ may depend on the sequence. This test is about the moment, with no conclusion that either individual branch is impossible.


[DATA] [check_extra_positions.py](check_extra_positions.py), seed 1157280, checked the four sign charges on 128 assignments and the four recovery maps on 67,650 record-test pairs from 8,738 synthetic records. There were 4,400 signed response calculations with explicit defects and 1,200 conflict bounds. The synthetic tables enforce entry closure only, without an assertion of simultaneous asymptotic sign compatibility.

