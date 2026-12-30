# Reversed quotients on unrestricted row pairs and on small blocks

[PROOF, provisional hand proof] The local orders from [translation blocks](translation-blocks.md) admit a second use of [corner maps](corner-maps.md). The first use in this note is a path extension, valid at arbitrary density. The second use controls commutation **inside a single approximate centralizer**, where the relative order of the block tends to zero. The fixed tolerance in the conclusion does not depend on the density.

## 1. Extending a prediction back to real cells

Let $A$ be partial Latin, of order at most $m$, with one-separated coordinates on each part in a bi-invariant metric group. At each cell $(j,i,v)$ let
$$
                   X_j Z_v \simeq_\eta Y_i,\qquad \eta\le1/256 .
$$
Here $\simeq_\lambda$ means distance at most $\lambda$. Suppose there are $o(m^3)$ ordered reciprocal occupied crosses in $A$ at a common label. In particular it suffices to have $o(m^3)$ unordered four-edge sets on at most seven vertices. For any two lists of group elements $U_k,V_j$ put
$$
                  P(j,k)=1_{\{X_j X_k^{-1}\simeq_\theta U_k V_j\}}.
$$
Write $W_{2a}(j,k)$ for the number of walks of length $2a$ from row $j$ to row $k$ in the row-symbol projection of $A$, allowing coincidences. For each fixed $a\ge1$ and fixed upper bounds with $\theta+2a\eta<1/12$,
$$
                   \sum_{j,k} P(j,k) W_{2a}(j,k)=o(m^{2a+1}).     \tag{1}
$$
This is uniform in the lists. The case $a=2,\theta=1/16$ is useful.

Take a walk counted on the left. Write $v$ for its first symbol and $i_1,\ldots,i_{2a}$ for its successive labels. Fix only the suffix $(i_2,\ldots,i_{2a})$. This is a partial injection between $v$ and $k$, since a step with prescribed label is a partial matching in either direction. On this domain
$$
             X_k Z_v \simeq_{(2a-1)\eta}
                    T=Y_{i_{2a}}Y_{i_{2a-1}}^{-1}\cdots
                                      Y_{i_3}^{-1}Y_{i_2}.
$$
For $a=1$ the product is $Y_{i_2}$. The formula follows by cancellation of the row and symbol coordinates along the suffix, starting at its last step. The first cell now has the two descriptions
$$
      Y_{i_1}\simeq_\eta X_j Z_v,\qquad
      Y_{i_1}\simeq_{\theta+2a\eta} U_{k(v)}(V_j T).               \tag{2}
$$
For each fixed suffix the walks inject into their first cells. If (1) fails, one of at most $m^{2a-1}$ suffixes therefore gives a fixed positive-density mark satisfying (2). The opposite-order criterion [corner maps §3](corner-maps.md) gives $\Omega(m^3)$ actual reciprocal occupied crosses, a contradiction. This proves (1).

At positive lower density, [soluble charts §2](soluble-charts.md) gives a set $J$ of $\gg m$ rows with $W_4(j,k)\gg m^3$ for **every** $j,k\in J$. The proof there uses only the row-symbol graph for this step. Thus
$$
             \sup_{U,V}\#\{j,k\in J:X_j X_k^{-1}
                               \simeq_{1/16} U_k V_j\}=o(|J|^2).    \tag{3}
$$
No domain condition on the pairs in (3) remains. The rows can be chosen before specifying the predictors. The estimate holds also on every fixed positive fraction of these rows, and on any bounded union of predictions.

## 2. Conjugation on that row set

Write $R_j=X_j X_*^{-1}$ for an arbitrary common right offset. For **any** two lists $U_k,B_j$,
$$
  \#\{j,k\in J:R_j R_k^{-1}\simeq_{1/16} U_k B_j\}=o(|J|^2)
$$
by cancellation. In particular $R_j R_k^{-1} R_j^{-1}$ cannot be predicted to this accuracy from $k$ on a positive proportion of pairs. Neither can $[R_j,R_k^{-1}]$, where $[u,v]=uvu^{-1}v^{-1}$. These assertions permit a different offset and list at every order.

For example, for independent uniform $j,k,l,h$ in $J$,
$$
       \Pr\big(\|[X_l^{-1}X_j,X_k^{-1}X_h]\|\le1/16\big)=o(1),
                   \qquad \|g\|=\operatorname{dist}(g,1).         \tag{4}
$$
Indeed, fix $l,h$, set $t_k=X_k^{-1}X_h$ and $U_k=X_l t_k X_l^{-1}$. The displayed event is $X_j t_k X_j^{-1}\simeq_{1/16} U_k$, so take $V_j=X_j X_h^{-1}$ in (3). The analogous test for outer differences follows by writing the table with the inverse rows in the first position, using $X_j^{-1}Y_i\simeq_\eta Z_v$ and the corresponding occupied-cross hypothesis. The latter choice may change the set of rows. In (4) one may also prescribe $h=l$ in advance.

## 3. Quadratic accounting in the translation blocks

Return to an ambient partial Latin host $E$ of order $n$ with $N=O(n^2)$ four-edge sets on at most seven vertices and $C_0=o(n^3)$ in the orientation of [chart corners (1)](chart-corners.md). Let $A$ be a fixed positive-density metric piece as there. Take $\eta=1/256$ or any smaller **fixed positive** tolerance. Use the classes in [chart corners §2](chart-corners.md) at centre radius $5\eta$ as in [quotient predictions §5](quotient-predictions.md), and the blocks in [translation blocks §§2–4](translation-blocks.md). Their indices include the class $d$. In each retained block $\mathcal B$ of size parameter $L$ the first cells
$$
                   (x_j,i,v),\qquad (i,j,v,w)\in\mathcal B
$$
form a partial Latin table $A_{\mathcal B}$ of order at most $L$, with $\gg L^2$ cells. In a class the blocks are disjoint in these cells, since $(j,i)$ determines a record and its two bins. Thus
$$
 \sum_{\mathcal B} L^2\asymp n^3,\qquad
 \sum_{\mathcal B} N(A_{\mathcal B}) \le \#\{d\}\,N=O(n^3).        \tag{5}
$$
For the first assertion keep the heavy keys at a sufficiently slow diverging threshold as in [negative row pairs §2](negative-row-pairs.md), so the retained mass is $\gg n^3$ and $\min L\to\infty$. The upper bound follows from density in each block and disjointness at fixed class. The same disjointness holds separately for each other cell role, by the two injections of the class. By (5) one can retain $\gg n^3$ mass with $N(A_{\mathcal B})\le C L^2$ for a common fixed $C$. Also $L/n\to0$ uniformly after a further trimming. Indeed every such block uses at most $L$ pairs $(v,w)$ as $v$ determines $w$ in the block. The sum of squared multiplicities in a block is $\gg L^3$ by Cauchy, and the sum over blocks is $o(n^4)$ by [chart corners (5)](chart-corners.md).

One can arrange that **all** three cell roles together use $O(L^2)$ four-edge sets on each retained block. For a fixed class a given cell is used by at most three blocks even when roles are allowed to change. Hence each nonempty four-set is charged at most three times there. No estimate for the double negatives on these smaller tables is implied by (5).

## 4. A necessary local property of the ambient group

For each retained block apply §1 to $A_{\mathcal B}$, taking $m=L$. This gives $\gg L$ indices $j$ with (3), uniformly as the minimum order grows. Use $X_j$ for $X_{x_j}$ from now on. In the block the quotients
$$
              d_j=X_{p_j}X_j^{-1},\qquad E_j=X_{p_j}^{-1}X_j
$$
have $d_j\simeq_{5\eta} d$ and $\operatorname{dist}(E_j,E_k)\le 4\eta$ for all $j,k$, the second by the reference symbol of the common bin. Hence for any anchor $a$ among the selected indices, putting $R_j=X_j X_a^{-1}$ gives
$$
         \|[R_j,d]\|\le 14\eta,\qquad
         \|[R_j,d_a]\|\le14\eta.                                  \tag{6}
$$
For the first inequality compare $X_j^{-1}d X_j$ and $X_a^{-1}d X_a$ through $E_j^{-1},E_a^{-1}$. For the second, the two costs $5\eta$ may be replaced by $10\eta$ and zero. These are precisely distances of the indicated commutators to the identity.

We have thus found a one-separated set $R$ of order $\gg L$ inside the $14\eta$ approximate centralizer of the actual nontrivial shift $d_a$ with (3) for its own quotients. In particular
$$
       \mathbb E_{s\in R}\ \sup_g
            \Pr_{r\in R}([r,s^{-1}]\simeq_{1/16} g)=o(1).          \tag{7}
$$
Choosing a best centre for each $s$ and multiplying it by $s^{-1}$ gives the assertion from §2. Here the suprema are over centres, and the distributions in (7) are on the selected **local** set. For all but $o(|R|)$ choices of $s$ along a slow diagonal, even covering half of this distribution needs a diverging number of such balls.

The number of distinct ordered pairs $(x_a,p_a)$ for which this holds is $\gg n^2$. Indeed these rows were selected from blocks of density bounded below. For every selected row there are at most $L$ incidences in its block, and we may use the construction of §1 with minimum row degree $\gg L$ before selecting the rows. Hence the selected incidences have total mass $\gg n^3$. At a fixed row pair the class is fixed and its record load is at most $n$. The nontriviality of the shift follows already from the missing cross and the one-separated coordinates, so $\|d_a\|\ge1$. There are also $\gg n$ mutually $1/2$-separated such shifts by taking a fixed first row with linear degree.

For any smaller fixed positive-density restriction of the original piece all steps may be repeated. Thus one sufficient exclusion criterion, **independent of the density in its tolerance**, is the following. For shifts of norm at least one, outside a family supporting $o(n^2)$ actual row pairs, suppose the commutators of elements of their $14\eta$ approximate centralizers can each be covered, for each fixed second argument, by at most a fixed number of $1/16$-balls. This contradicts (7). It is enough that each such centralizer can be partitioned into boundedly many sets whose elements commute in pairs to error $1/16$. In this case first restrict (3) to the largest such intersection with $R$ and use the exact reversed order there, with error $1/16$.

This criterion uses a property of the local centralizers. The earlier criterion in quotient predictions asks about conjugacy of arbitrary commutators in the full group. Neither the criteria nor (5) imply that an arbitrary inverse-theorem model has either property. The use of $N=O(n^2)$ in (5) would also work for $N=o(n^2\min L)$ on a given block extraction by retaining $o(L^3)$ counts instead. A growing minimum scale on its own gives no such comparison at general subcubic count.

## 5. Checks

[DATA] [Finite checks](code/check_codex_centralizer_blocks.py) on six masked permutation boards with a small real central perturbation checked the suffix identity in 10,795,839 walks in the initial run. The shorter reproducible check keeps all suffix injections and streams a sample of first cells on the larger boards, giving 512,258 walks. Both runs checked 7,344 conjugation comparisons, 26,346 anchor tests and 8,944 actual four-sets with 34,998 joint lifts. On the exact permutation component 1,370 ordered comparisons inside nonidentity centralizers failed to commute. No asymptotic incidence lower bound is inferred from this computation.
