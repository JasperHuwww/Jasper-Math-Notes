# Packing crossed positions while covering both matched arms

[PROOF, provisional hand proof] This strengthens [crossing Hall](crossing-hall.md) by imposing two additional matching constraints. We give both the price argument and the rounding proof. It uses no ordinary-octahedron hypothesis.

## 1. Four roles and the conclusion

Let $E\subset X\times Y$ be the occupied board of a partial Latin table of order $n$, with partial matchings $M_s$ of the labels $s$. Use any colouring of the occupied cells by at most $k$ colours, with $k$ fixed. A record is
$$
     \underbrace{(x,y)}_{\text{source}},\qquad
     \underbrace{(x,v)}_{\text{row arm}},\qquad
     \underbrace{(u,y)}_{\text{column arm}},\qquad
     \underbrace{(u,v)}_{\text{target}},                            \tag{1}
$$
where $x\ne u$, $y\ne v$, the first three cells are occupied and the arms have the same label $s$ and the same colour. The target may be any cell. Only the two arms are required to agree in colour.

For every fixed $\epsilon>0$ there is $c=c(\epsilon,k)>0$ with the following property, for all sufficiently large $n$. Delete any at most $cn^3$ records. At least
$$
                           |E|-\epsilon n^2                         \tag{2}
$$
remaining records can be chosen with no cell repeated **within any one of the four roles**. The different roles are separate copies of the board. In particular at $o(n^3)$ ordered occupied crossings all targets may be required to be holes, by deleting the records with occupied target. This statement does not require the table to be close to half density.

## 2. Pricing a record

Put arbitrary prices $a,b,c'$ on the three copies of $E$, and $q$ on the target board. Use nonnegative prices. Write $\Pi$ for the sum of all prices. We show that if
$$
                   \Pi\le |E|-\delta n^2,\qquad 0<\delta<1,         \tag{3}
$$
then the sum over records of
$$
     (1-a(x,y)-b(x,v)-c'(u,y)-q(u,v))_+                             \tag{4}
$$
is at least $\kappa n^3$ for a constant $\kappa=\kappa(\delta,k)>0$ and all sufficiently large $n$.

Clipping prices at one cannot increase their total and leaves every expression (4) unchanged. On the board put
$$
        g=(1-a-b-c')_+1_E,\qquad F=g-q .
$$
Here $g$ is zero outside $E$ and uses the three prices at the **same cell**. Then $\sum F\ge\delta n^2$. The remaining task is to place the two arm prices at their actual cells.

Take $h=\delta/2$, $\omega=h/32$. Partition $E$ by colour and by the two integer parts $\lfloor b/\omega\rfloor,\lfloor c'/\omega\rfloor$. Order the resulting classes by nondecreasing sum of their price bin indices, breaking ties arbitrarily. Write $I_1,\ldots,I_l$ for their indicators, retaining empty classes if necessary, with $l=k(1+\lfloor1/\omega\rfloor)^2$. If the two arms lie in class $i$ and the source lies in class $j\ge i$, then
$$
                   b(x,v)+c'(u,y)\le b(x,y)+c'(x,y)+2\omega .      \tag{5}
$$
We will make the source exception $j<i$ inexpensive while using a positive fraction of cells of class $i$ as arms.

## 3. A common class on many columns

Write
$$
 \gamma=h/(8l),\qquad \rho=\gamma h/(2l),\qquad
                         \tau=h\rho^2/64.
$$
Use the row partition argument of [crossing Hall §2](crossing-hall.md) simultaneously on $F,I_1,\ldots,I_l$. Write $P_J,P'_J$ for the two successive row averages of $J$, separately at every column. We can ensure
$$
  \sum_J\|P_J-P'_J\|_1\le(\tau\delta/8)n^2,\qquad
  \max_J\|J-P'_J\|_{\rm cut}
              \le \frac{\tau}{l+1}\left(\frac{\delta}{4m}\right)^2 n^2,
                                                                    \tag{6}
$$
where the starting number $m$ of classes is bounded solely in terms of $\delta,k$. Indeed use the sum of the $l+1$ energies, at most $l+1$. A cut failure raises it by at least the squared normalized cut tolerance. A failed stage costs at least $(\tau\delta/8)^2/(l+1)$ by Cauchy. As in that argument, some starting row class $U$ of size $r\ge\delta n/(4m)$ satisfies
$$
           \sum_{U\times Y}F\ge hrn,\qquad
           \sum_J\sum_{U\times Y}|P_J-P'_J|\le \tau rn.
$$

On at least $hn/2$ columns $P_F$ on $U$ is at least $h/2$. For each such column the sum of the $P_{I_j}$ is at least $h/2$. Choose the first index $i$ with $P_{I_i}\ge\gamma$. All earlier classes have total column average at most $l\gamma=h/8$. Keep a common choice $i$ on a set $V$ of at least $hn/(2l)$ columns. Use the actual label matchings restricted to cells of class $i$ in $U\times V$, writing $A_s,C_s$ for their endpoints. Thus
$$
   \sum_s |A_s|\ge\rho rn,\qquad T=\sum_s |A_s||C_s|\ge\rho^2 r^2 n .
$$

## 4. Paying the arm prices

For each $s$ sum over the permuted rectangle $A_s\times C_s$. For a source there let the target be its crossing by $s$. Give weight zero if the source is unoccupied or the move is a loop. For other moves take (4). In every case this weight is at least
$$
 g(x,y)-\sum_{j<i}I_j(x,y)-2\omega-q(u,v)-1_{\text{loop}} .
$$
For an earlier source class or unoccupied cell the right side is nonpositive. Otherwise apply (5). The $q$ term sums over exactly the same rectangle by permutation. Hence the total weight is at least
$$
 \sum_s\sum_{A_s\times C_s}\left(F-\sum_{j<i} I_j-2\omega\right)-n^2
       \ \ge\ (h/2-h/8-2\omega)T-2\tau r^2n-n^2.                  \tag{7}
$$
Indeed the $l+1$ cut errors over $n$ labels cost at most $\tau r^2 n$ by (6), and each column appears in at most $r$ of the $C_s$, giving the other error bound. Every nonloop, occupied-source move used here is an actual record with the prescribed arm colour condition. The right side exceeds $h\rho^2 r^2 n/4$ for large $n$. This proves the claimed positive lower bound $\kappa n^3$.

## 5. A bounded fractional packing

Regard the four roles as vertices in four separate classes. The hypergraph of records is linear. Any two specified vertices in different classes determine at most one record. For example source and target specify all coordinates. Specifying an arm gives the label, and one other cell then gives the missing endpoint by that matching. Its number of vertices is at most $4n^2$.

After deleting at most $\kappa n^3/2$ records the sum of the deficits (4) still exceeds or equals $\kappa n^3/2$ whenever (3) holds. There are weights $w_e\in[0,2/(\kappa n)]$ on the remaining records with
$$
                 \sum_{e\ni v}w_e\le1,\qquad
                 \sum_e w_e\ge |E|-\delta n^2 .                    \tag{8}
$$
Here $v$ is a vertex of the four-partite hypergraph. Indeed, by finite linear programming duality the maximum total weight equals the infimum over vertex prices of
$$
      \Pi+\frac{2}{\kappa n}\sum_{e}
                     \left(1-\sum_{v\in e}p_v\right)_+ .
$$
The second term is obtained by buying each weight upper bound separately at the cheapest remaining price. If (3) holds this term alone is at least $n^2$. Otherwise the first term suffices. This proves (8).

For a direct justification of the duality step, let $A$ be the vertex-edge incidence matrix, $K=2/(\kappa n)$ and consider the compact convex image $(Aw,\sum w_e)$ of the box $0\le w\le K$. If the desired total $L$ is unattainable, separate this image strictly from $\{(u,t):u\le1,\ t\ge L\}$ by the line of closest approach. The separating functional maximizing on the image has the form $-p\cdot u+\alpha t$ with $p\ge0,\alpha\ge0$ by unboundedness of the second set. Necessarily $\alpha>0$ by testing the origin in the image. Normalize it to one and maximize over the box to obtain the displayed price expression strictly below $L$, impossible.

## 6. Rounding for a linear uniform hypergraph

Here is a short rounding argument adequate for (8). Fix the uniformity $d$. In a linear $d$-uniform hypergraph on $N$ vertices let the vertex loads be at most one, the weight sum $W$ and the largest weight $\xi=o(1)$. For every fixed $\eta>0$ a matching of size at least $W-\eta N$ exists for sufficiently small $\xi$.

Choose $0<\alpha<1/(2d)$ and write $q_0=1-\alpha$. In a round, independently propose each current edge $e$ with probability $\alpha w_e$. Keep every proposal disjoint from all other proposals. Conditional on proposing $e$, its probability of conflict is at most $d\alpha$ by the load bound. Remove **all** vertices of proposed edges. Each vertex initially survives with probability at least $q_0$. Use independent extra coins at the vertices to reduce this survival probability to exactly $q_0$.

For any set $S$ of at most $2d$ vertices its joint survival probability is
$$
     q_0^{|S|}\prod_{e:\,|e\cap S|\ge2}
                (1-\alpha w_e)^{1-|e\cap S|}
        =q_0^{|S|}(1+O_d(\xi)).
$$
The equality follows by counting shared proposal tests only once. At most $\binom{2d}2$ factors occur by linearity, and the product is at least one. Multiply every surviving edge weight by $q_0^{1-d}$. The expected new total is at least $q_0 W$ before trimming.

Conditional on survival of $v$, the new load at $v$ has mean at most $1+O_d(\xi)$ and variance $O_d(\xi)$. Indeed each incident edge survives conditionally with probability $q_0^{d-1}(1+O_d(\xi))$. Two different incident edges share only $v$, so their conditional covariance is $O_d(\xi)$ by the same formula on their union. The diagonal terms cost $O_d(\sum_{e\ni v}w_e^2)=O_d(\xi)$. Consequently the expected sum of overloads is $O_d(N\sqrt\xi)$. At overloaded vertices successively reduce incident weights just enough to restore the bound of one. No load increases. This loses at most the initial sum of overloads.

The expected surviving weight after a round is therefore at least $q_0 W-O_d(N\sqrt\xi)$ and the expected matching increment at least $\alpha(1-d\alpha)W$. For a fixed number $T$ of rounds the largest weight never exceeds $q_0^{(1-d)T}\xi$, so iteration gives expected matching size at least
$$
             (1-d\alpha)(1-q_0^T)W-O_{d,\alpha,T}(N\sqrt\xi).
$$
Choose $\alpha$ small and then $T$ large depending on $\eta,d$. Some outcome suffices. Applying this with $d=4$, $\delta=\epsilon/2$ in (8) and $\eta=\epsilon/8$ proves (2). It also gives $\Omega_{\epsilon,k}(n)$ pairwise record-disjoint such lists, by successive deletion using the initial budget. Vertices can be reused between different lists.

## 7. A simultaneous relabelling on the occupied cells and the holes

Assume $Q^\circ=o(n^3)$ at the given pivot. The conclusion has a description using partial Latin tables. For every fixed $\epsilon>0$ and all large $n$, put the arm label $s$ at each selected source and also at its target, in two new partial tables $E_1,E_2$. Their supports are respectively within the original cells and within the holes. They have the same size, at least $|E|-\epsilon n^2$. Both row-label and column-label shadows of **each** new table are subsets of the original corresponding shadows.

Indeed the source row-label pair comes from the row arm and the column-label pair from the column arm. For the target the arms are interchanged. Within each arm role there is no repetition. Hence the new entries obey Latin uniqueness and the asserted shadow inclusions. The source label always differs from the original one by uniqueness in the row. At each label this can be written as two inverse partial bijections. On $D_s=\operatorname{dom}M_s$ define $\pi_s(x)=u$ for each record with that label. It is an injection on its domain by the two arm conditions. Then the two matchings are the graphs of
$$
                  M_s\pi_s,\qquad M_s\pi_s^{-1},
$$
where the second is defined on the image of the first partial bijection $\pi_s$. There are no fixed points or two-cycles in $\pi_s$, the latter because the two supports are disjoint. The total domain deficit $\sum_s(|D_s|-|\operatorname{dom}\pi_s|)$ is at most $\epsilon n^2$. The map $x\mapsto u$ preserves any prescribed bounded colouring of $(x,M_s x)$ within each label. For example one can prescribe separate bounded partitions of both endpoint sets at each label and take the pair of class indices as colour.

These are simultaneous constraints on a single choice of partial bijections. They do not say that the new tables are free or extendible to full Latin tables. In particular (2) concerns the four separate roles. The same actual triple can be used once in each of the first three roles.
