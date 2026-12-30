# Five cells from abundant grids

[PROOF, provisional hand proof for independent audit] We extend [grid crosses](grid-crosses.md) from four to five cells. The extra incidence is obtained by five-partite hypergraph removal. Keeping the parameter of a row pair in the construction is important for the deletion count.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$ containing at least $\delta n^4$ six-edge grids. For each fixed finite palette, some colour contains $\Omega(n^3)$ sets of five distinct cells on at most eight vertices. In fact one can choose the same colour for this conclusion, [grid crosses (1)](grid-crosses.md) and [grid transfer (2)](grid-transfer.md) for all fixed sizes $k\ge6$. The constants can depend on the palette, $\delta$ and $k$.

Use the hereditary set of grid transfer §3 as in grid crosses §1. Fix its largest colour class $A$. It has positive lower density and every subset of $A$ of any fixed positive lower density has $\Omega(n^4)$ grids. Consequently every such subset also has $\Omega(n^3)$ **ordered** pairs of distinct equal-symbol cells with both crosses occupied, by grid crosses. All evaluations below use $A$ unless restricted explicitly. Write $L(x,e)$ for the symbol of a cell, $N_v(x)=e$ and $T_v(e)=x$ for the partial matching at $v$ and its inverse. Use $F,G$ for the $XY,XZ$ shadows.

## 2. Two families of partial maps

Whenever $B\subseteq A$ has fixed positive lower density, there is a family of at most $n^3$ indices $b$ with partial injections $f_b,h_b,g_b$ of $X,Y,Z$ into themselves and sets $S_b\subseteq B$ satisfying
$$
 \begin{split}
   (X_0,D,W)\in S_b\quad\Longrightarrow\quad
     &(f_b X_0,D,g_b W),\quad (X_0,h_b D,g_b W)\in B,\\
                 &\sum_b|S_b|\gg n^5.                             \tag{1}
 \end{split}
$$
In the implication both displayed cells belong to $B$. Each prescription $f_b x=c$ or $g_b v=w$ costs at most $n^2$ indices. These are [joint box labels (9)–(10)](joint-box-labels.md) on $B$, using $J(B)\gg1$ by grid transfer. For the $f$ bound, the anchor column $(u,z)$ must satisfy $L(x,i)=u,L(c,i)=z$ for some $i$, leaving at most $n$ choices, and at most $n$ choices of the other anchor endpoint. The analogous count with an anchor row proves the $g$ bound. Extra empty indices can be used to make the index set have size exactly $n^3$. All constants below are fixed before taking large orders.

### 2.1. A list of bounded size

Apply (1) first to $A$. Discard the indices with $|S_b|<s n^2$ for a sufficiently small fixed $s>0$. We may shrink the supports to $S'_b$ with $\sum_b|S'_b|\gg n^5$ such that there are lists $\mathcal Y(x,e,c)\subseteq Y$ of bounded size with
$$
   \begin{gathered}
     x\text{ in the row projection of }S'_b,\quad
     e\text{ in its label projection},\quad f_b x=c
          \quad\Longrightarrow\quad h_b e\in\mathcal Y(x,e,c).
                                                                    \tag{2}
   \end{gathered}
$$
In particular $(x,e)$ need not be a cell of $S_b$.

To see this consider the bipartite graph of the projection of $S_b$ onto $X,Y$. For every retained row $x$ and label $e$ we arrange at least $\lambda n^2$ walks $x,j,p,e$ of length three in the **original** graph, for a fixed $\lambda>0$. Keep rows of degree at least $sn/2$. Let $U$ be the neighbours among them of a uniform label. Its expected size is at least $sn/2$, so $\Pr(|U|\ge sn/4)\ge s/4$. The expected number of ordered pairs in $U$ with original codegree below $\xi n$ is at most $\xi n^2$. Choose a label with $|U|\ge sn/4$ and at most $8\xi n^2/s$ such ordered pairs. Discard rows with more than $s^2n/128$ bad partners in $U$. For $\xi=s^4/32768$ this leaves at least $sn/8$ rows. Retain the labels with at least $s^2 n/32$ neighbours among the remaining rows. Their induced edges number at least $s^2 n^2/32$. For any retained row and label there are at least $(s^2/32-s^2/128)n$ good choices of $p$ and at least $\xi n$ choices of $j$ per such $p$. Take these induced edges for $S'_b$.

Along each walk the three values
$$
         h_b j=N_{L(c,j)}x,\quad
         f_b p=T_{L(p,h_b j)}j,\quad
         h_b e=N_{L(f_b p,e)}p
$$
follow from (1). For fixed $x,e,c$, try all $n^2$ pairs $j,p$ in the ambient square, skipping undefined evaluations, and retain every output occurring at least $\lambda n^2$ times. The list has size at most $1/\lambda$ and works for every index at once.

### 2.2. Popular symbol images and the second family

For a cell $\beta=(x',D,W)$ and symbol $z$ put
$$
       \ell(\beta,z)=\#\{b:\beta\in S'_b,\ g_b W=z\}.
$$
Each value is at most $n^2$ and the total is $\Omega(n^5)$. Thus for some $\eta>0$ the set $R$ of cells having $\ell(\beta,z)\ge\eta n^2$ for at least $\eta n$ different $z$ has size $\Omega(n^2)$. This uses the upper bound per entry and two successive average estimates. Apply (1) **again**, this time to $R$. Denote the new indices by $\Delta$ and their supports by $T_\Delta$. For at least $\Omega(n^3)$ choices of $\Delta$, $T_\Delta$ has size $\Omega(n^2)$. In particular each $(r,e,t)\in T_\Delta$ has
$$
          (f_\Delta r,e,g_\Delta t),\quad(r,h_\Delta e,g_\Delta t)
                      \quad\text{in }R .                           \tag{3}
$$
The new indices are separate from those of (2).

## 3. Generating many diagonal assignments

Fix a large $T_\Delta$. For a symbol $z$ and each symbol $m$ choose one uniform index $b_m$ with $g_{b_m}m=z$, or choose an empty index if there is none. For the estimate first draw $z$ uniformly. Keep a cell of $T_\Delta$ if its **first** image $\beta$ of (3), with symbol $m$, satisfies
$$
              \ell(\beta,z)\ge\eta n^2,\qquad \beta\in S'_{b_m}.       \tag{4}
$$
Each cell has probability at least $\eta^2$ of surviving. Indeed the first test succeeds for at least an $\eta$ fraction of $z$, and at most $n^2$ indices are available in the second choice. Thus for $\Omega(n)$ values of $z$ one can fix the choices of the indices so the retained set has $\Omega(n^2)$ cells. Fix one such choice for each successful $(\Delta,z)$. Independence between the cells has not been used.

By §1 the retained set contains $\Omega(n^3)$ ordered occupied rectangles with the two off-diagonal symbols equal. Use rows $r,r'$ and labels $e,D$, and put $x=f_\Delta r$, $x'=f_\Delta r'$. Taking the first images gives
$$
 \begin{array}{c|cc}
     &e&D\\\hline
   x &a&m\\
   x'&m&W
 \end{array}                                                       \tag{5}
$$
in $R$. The second images give the identical symbol array on rows $r,r'$ and labels $h_\Delta e,h_\Delta D$. The original array on $r,r'$ and $e,D$ has equal off-diagonal symbols as well. Thus, with $d=(r,r')$ and partial injections
$$
          K_d(v)=L(r',N_v r),\qquad J_d(e)=N_{L(r',e)}r,
$$
we have
$$
                D=J_d(e),\qquad W=K_d^2(a),\qquad x'=T_W D.      \tag{6}
$$
The formula for $D$ uses the original array, and that for $W$ uses the second image array. It is not necessary to iterate $g_\Delta$ on the same input.

The two off-diagonal cells of (5) use the **same** index $b_m$ in (4). Put
$$
               c=f_{b_m}x,\qquad y=h_{b_m}e .
$$
By (1),
$$
              L(c,D)=L(x',y)=z,\qquad y\in\mathcal Y(x,e,c),      \tag{7}
$$
where the last membership uses (2) on the two different off-diagonal cells. The lower right cell $\beta=(x',D,W)$ satisfies the first test of (4). Take any of at least $\eta n^2$ indices $b$ witnessing $\ell(\beta,z)$. Necessarily
$$
               f_b x'=c,\qquad h_b D=y,\qquad g_b W=z             \tag{8}
$$
by (1), (7) and Latin uniqueness. The final index $b$ can be different from $b_m$.

There are $\Omega(n^9)$ records $(\Delta,z,r,r',e,D,b)$. The multiplicity of the five parameters
$$
                             (a,b,c,d,e)                            \tag{9}
$$
is at most $n^2$. In fact (6) recovers $D,W,x'$, then $z=g_b W$ is fixed, and $x=T_a e$ fixes the condition $f_\Delta r=x$. There are at most $n^2$ such $\Delta$. The choices used in (4) were fixed. There are therefore $\Omega(n^7)$ **distinct** assignments (9).

For each $(a,e,c)$ choose one value $Y_{a,e}(c)$ from the list $\mathcal Y(T_a e,e,c)$ that keeps as many of these distinct assignments as possible with $h_b D=Y_{a,e}(c)$. Use undefined values for empty lists. The count remains $\Omega(n^7)$ by (2). Freeze these choices. It is important that the chosen value has no dependence on $d$ or $b$.

## 4. Five faces

Use independent vertex parts of sizes $n,n^3,n,n^2,n$ for the parameters in (9). For evaluating the faces write
$$
 \begin{aligned}
    D&=J_d(e), & W&=K_d^2(a), &
    X_1&=f_b^{-1}c, & X_2&=T_W D,\\
    Y_1&=h_b D, & Y_2&=Y_{a,e}(c),&
    v&=L(c,D), & u&=g_b W .
 \end{aligned}
$$
Take the following faces. Require definedness of just the variables used by the indicated test and their evaluations. The middle column also indicates why the test does not depend on the omitted parameter.

| Omitted parameter | Test | Maximum number of designated completions |
| --- | --- | ---: |
| $a$ | $L(X_1,Y_1)=v$ | $1$ |
| $b$ | $L(X_2,Y_2)=v$ | $n^2$ |
| $c$ | $L(X_2,Y_1)=u$ | $1$ |
| $d$ | $F(X_1,Y_2)=1$ | $n$ |
| $e$ | $G(X_1,u)=1$ | $1$ |

The assignments retained in §3 are designated simplices. Indeed $X_1=X_2=x'$, $Y_1=Y_2=y$, $u=v=z$. For the face loads, omitting $a$ the equality $X_2=X_1$ determines $W$ and hence $a$ by injectivity of $K_d^2$. Omitting $b$ use $f_b X_2=c$. Omitting $c$ use $c=f_b X_2$. Omitting $d$ use (5), which holds on the designated assignments. The known rows $x=T_a e$ and $x'=X_1$ give $m=L(x',e)$ and $D=N_m x$. The condition $L(r,D)=L(r',e)$ leaves at most $n$ choices of $r,r'$. Omitting $e$ use $D=N_W X_1$ and injectivity of $J_d$. The estimate for the missing row pair uses more than output coincidence alone.

Every load is at most the missing part size divided by $n$. Deleting $o(1)$ of each face space can therefore erase only $o(n^7)$ designated simplices. By [partite hypergraph removal, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6) with five parts and all four-element faces, there are $\Omega(n^8)$ simplices. Of all assignments with $X_1=X_2$, there are at most $n^7$ by uniqueness of $c$ with the other parameters given. On remaining simplices $Y_1\ne Y_2$ and $u\ne v$ by the Latin property.

Each ordered output $(X_1,X_2,Y_1,Y_2,v,u)$ has at most $n^5$ preimages. Choose $b,d$ freely. Then $c=f_bX_1$, $D=h_b^{-1}Y_1$, $W=g_b^{-1}u$, and (6) determines $e,a$. The $\Omega(n^3)$ distinct outputs use
$$
 (X_1,Y_1,v),\quad (X_2,Y_2,v),\quad
 (X_2,Y_1,u),\quad (X_1,Y_2,w),\quad (X_1,j,u),
$$
where the last two cells are supplied by the last two faces. If $w\ne u$, these are five different cells on at most eight vertices with bounded multiplicity as five-sets. If instead a positive proportion has $w=u$, there are $\Omega(n^3)$ intercalates on six vertices. Each can be extended by a fifth cell meeting a row, at a cost of at most two new vertices. To check availability, intercalates using a row of degree at most two number only $O(n)$ since the two cells there force the other row by a Latin lookup. The multiplicity of the extension is bounded by the number of ways to select four cells and order them. This proves §1.

## 5. Scope

This proof requires the positive grid hypothesis. It uses no global cut discrepancy, angle sign rule or group coordinatization. The guaranteed order $n^3$ is sharp. For example in the cyclic addition table of odd order there is no intercalate, since a nonzero row difference cannot equal its own negative. There are $\Omega(n^4)$ grids by §2 of grid crosses (the anchor equation for $s$ given $v,x,y,r$ is $s=r+v-x-y$, with only the stated degeneracies). The five-cell upper bound in [joint box labels §9](joint-box-labels.md) is $O(n^3+nI)$ where $I$ counts intercalates, so it is $O(n^3)$ here. Other squares can have order $n^4$ such five-sets. In the addition table of an elementary abelian 2-group, every two rows and one column determine an intercalate, with $\Theta(n)$ choices for an extra cell on the first row and bounded multiplicity. All conclusions are asymptotic. The tests of §4 use the original square even when the restrictions used to supply diagonal assignments are much smaller.

## 6. Checks

[DATA] [check_grid_five.py](check_grid_five.py), seed 1157270, used 25 small tables including restrictions of cyclic isotopes and the symmetric group of degree three. For these finite tests the two map families were produced by explicit shifts with supports checked directly, and the positive thresholds for the input samples were replaced by finite nonemptiness or degree tests. The pruning test used $s=|S_b|/n^2$ per nonempty support. It checked the displayed walk lower bound for 16,271 pruned endpoint pairs. Among 278,200 original walks there were 3,478 with missing endpoint cell in the support. The trial lists had maximum size one for the queried occupied endpoints, so they do not test a tie in the voting step.

There were 155,326 image squares, 3,579,801 records before identifying parameters and 160,477 designated assignments. The five face tests were built separately without their omitted parameters. All 525,904 loaded faces met their bounds. Among successful assignments the test found 272,337 on the output diagonal, 784,801 off it producing five cells and 108,468 off it producing intercalates. These are counts with multiplicity. There were 680 distinct ordered outputs summed over the examples. The enumeration does not certify the limiting argument or assert uniform lower bounds at these small orders.
