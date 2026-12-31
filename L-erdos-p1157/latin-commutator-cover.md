# A cubic count from a high-rank intermediary and small commutators

[PROOF, provisional hand proof] This is a finite statement on the actual partial Latin table. It needs no removal theorem, octahedron estimate, conditioning on weights, or lower degree on the columns or symbols. The proof uses the rank inequality in [Latin border rank (2)](latin-border-rank.md) only for the application in §5. In particular the intermediary here may be dense and need not be a matching.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin table on three $n$-sets. At each input $u\in X$ write $N_u\subset Y$ and $S_u\subset Z$ for its sets of outputs and symbols. Assume
$$
                        |S_u|=|N_u|\ge\alpha n
                    \qquad(u\in X),\qquad 0<\alpha\le1 .
$$
For each $s\in Z$ put arbitrary nonzero weights on the actual cells with label $s$ and form the $Y$ by $X$ partial monomial matrix $M_s$. Work over any field. For a matrix $K$ from $Y$ to $X$ put
$$
      R_{st}=\operatorname{rank}(M_s K M_t-M_t K M_s).
$$
Put
$$
                  \mathcal R=\sum_{s,t}R_{st},\qquad
                    c=\alpha^7/16384 .                            \tag{1}
$$
For $n\ge32/\alpha^3$, if
$$
          \operatorname{rank}K\ge(1-\alpha/4)n,\qquad
                       \mathcal R\le c n^3 ,                      \tag{2}
$$
then the table contains at least
$$
                           {\alpha^4\over128}\,n^3               \tag{3}
$$
unordered four-sets on at most seven points, with the pivot in $Y$. The pivot is the **output** of the original matrices. A transpose version interchanges inputs and outputs. A single intermediary $K$ for all pairs is important. Section 6 below treats **every** rank of $K$ in the nearly regular case.

## 2. A submatrix rank test and two choices of bases

Write $X_s=\{u:s\in S_u\}$ and $M_t(u)$ for the output position when the $t$-edge at $u$ exists, ignoring its weight. Put
$$
       C_{st}=\{M_t(u):u\in X_t\setminus X_s\}.
$$
Then
$$
                 \operatorname{rank}K[X_s,C_{st}]\le R_{st}.      \tag{4}
$$
Indeed restrict the commutator to input columns $X_t\setminus X_s$. The second product is zero and the first product on these columns is exactly the indicated submatrix up to embeddings, permutation and nonsingular row and column scaling.

Take arbitrary $L,V\subset X$, $Y_0\subset Y$. For each $u\in L$ take a row basis indexed by $B_u\subset V$ of
$K[V,N_u\cap Y_0]$. Then
$$
       \boxed{\quad\sum_{u\in L}\sum_{v\in B_u}|S_v\setminus S_u|
             \le\sqrt{|Y_0|\,|L|\,n\,\mathcal R}.\quad}            \tag{5}
$$
The choices of row bases may be completely unrelated for different $u$.

For a fixed $s$, its contribution is at most
$\sum_{u\in L\setminus X_s}\operatorname{rank}K[X_s,N_u\cap Y_0]$
by independence of the selected rows. For each $u$ in this sum choose a column basis $J_u$ of that submatrix. For $y\in Y_0$ let $m_y$ count the $J_u$ containing $y$ and let $h_y$ count rows $u\in L\setminus X_s$ incident to $y$. Then $m_y\le h_y$.
Each $y$ belongs to at least $h_y$ different $C_{st}$ as $t$ varies by Latin uniqueness at $y$. For each $u$ the columns in $J_u\cap C_{st}$ remain independent on $X_s$, so (4) gives
$$
    \sum_{y\in Y_0} m_y^2
       \le \sum_{y\in Y_0}m_y h_y
       =\sum_u\sum_{y\in J_u}h_y
       \le\sum_u\sum_t |J_u\cap C_{st}|
       \le |L|\sum_t R_{st}.
$$
Apply Cauchy to $\sum_y m_y$ and then sum over $s$ by Cauchy. This proves (5) with no sampling or uniformity assumptions.

## 3. From near inclusions to similar rows

Use $V=X,Y_0=Y$ and take $L$ to be the $\lfloor\alpha n/2\rfloor$ rows of least degree, breaking ties arbitrarily. This is at least $\alpha n/3$ rows. For each $u$, $|B_u|\ge |N_u|-\alpha n/4$ by (2). For some $u\in L$ we therefore obtain $B=B_u\setminus L$ of size $b\ge\alpha n/4$ with
$$
        \sum_{v\in B}|S_v\setminus S_u|
           \le n\sqrt{\mathcal R/|L|}
           \le \sqrt{3/16384}\,\alpha^3 n^2 .
$$
Each such $v$ has degree at least $|S_u|$. Hence
$$
       \sum_{v,w\in B}|S_v\triangle S_w|
           \le4b\sum_{v\in B}|S_v\setminus S_u|
           \le b^2\alpha^2 n/4,                                  \tag{6}
$$
using $4\sqrt{3/16384}<1/16$.

## 4. Counting actual four-sets

For two distinct rows $v,w\in B$ and a common output $y$, let $s,t$ be their two actual symbols there. If both $s\in S_w$ and $t\in S_v$, we obtain a genuine four-set with pivot $y$. Otherwise charge the failure to a symbol of $S_v\triangle S_w$. Each such symbol can be charged at most once for this ordered pair by Latin uniqueness. The number of failures per pair is thus at most $|S_v\triangle S_w|$.

By Cauchy on the output degrees the number of ordered distinct row pairs with a common output, counted with that output, is at least $b^2\alpha^2 n-bn$. As $b\ge\alpha n/4\ge8/\alpha^2$, at least $5b^2\alpha^2 n/8$ successes remain after (6). Each four-set occurs at most four times. Its two rows can be ordered in two ways and its four output incidences have at most two repeated outputs. This gives at least $5\alpha^4 n^3/512$ unordered four-sets, implying (3).

## 5. Border rank and invertible combinations

Suppose over $\mathbb C$ the weighted tensor has border rank $R$, and for that same weighting some combination $D=\sum d_s M_s$ is invertible. Then
$$
                 \operatorname{rank}(M_s D^{-1}M_t-M_t D^{-1}M_s)
                                             \le 2(R-n)          \tag{7}
$$
for every $s,t$. Indeed take the three linear slices $D,M_s,M_t$ and multiply on the left by $D^{-1}$. The first becomes the identity, and the alternating flattening in [Latin border rank §1](latin-border-rank.md) proves (7) by multiplication back on the left. The minor proof also works over any field when the tensor is in the corresponding algebraic rank closure.

Thus $R\le(1+c/2)n$ suffices for (3) under this invertibility assumption and the minimum input degree. In particular any dense sequence satisfying the minimum degree and having $o(n^3)$ witnesses at the output pivot requires $R>(1+c/2)n$ for every weighting admitting an invertible linear slice. Invertibility alone does not ensure the required rank bound. A perfect matching in the union of the supports does not by itself certify invertibility of a combination with one scalar per label.

For tables with a nearly full individual slice it is enough to restrict to its domain and image, losing at most its number of missing positions in the minimum degree. More generally the same restriction works for any large nonsingular minor with a lower bound on the retained row degrees. The rank comparison then uses the actual minor size.

In contrast to [Latin product space](latin-product-space.md), this criterion gives a cubic conclusion directly for the table satisfying the hypotheses. A subtable need not preserve (2) or (7). No assertion that a dense free sequence supplies a matrix $K$ satisfying (2) has been proved.

## 6. At nearly constant row degree every rank pays

Assume in addition that all row degrees lie in an interval of length $\alpha^2 n/16$ and all output degrees are at least $\beta n$ with $0<\beta\le1$. For $n\ge8/(\alpha^2\beta)$ the following alternative holds. Either there are at least $\alpha^2\beta^2 n^3/64$ unordered four-sets with pivot in $Y$, or **every** $K$ and every nonzero weighting obey
$$
      \boxed{\quad \sum_{s,t}\operatorname{rank}
                  (M_s K M_t-M_t K M_s)
           \ \ge\ {\alpha^4\beta^2\over1024}\,n^2
                          \operatorname{rank} K .\quad}           \tag{8}
$$
This includes rank one. In particular at subcubic count no nonzero $K$ exactly symmetrizes all these products.

To prove this, fix any $v\in X$ and form
$$
           B(v)=\{u:|S_v\setminus S_u|\le\alpha^2 n/16\}.
$$
Each member has $|S_v\triangle S_u|\le3\alpha^2 n/16$, so two members have symmetric difference at most $3\alpha^2 n/8$. If $b=|B(v)|\ge\beta n/2$, the counting argument of §4 gives at least
$$
      {1\over4}\left({5\over8}\alpha^2 b^2n-bn\right)
             \ \ge\ {3\over32}\alpha^2 b^2 n
             \ \ge\ {\alpha^2\beta^2\over64}n^3
$$
unordered four-sets, since $b\ge4/\alpha^2$. We can therefore assume $|B(v)|<\beta n/2$ for every $v$.

Take any $K$ of positive rank $r$ and an invertible $r$ by $r$ minor $K[V,Y_0]$. Apply (5) with $L=X$. In this case $|B_u|=|N_u\cap Y_0|$ by independence of all the columns of the minor, hence $\sum_u |B_u|\ge\beta nr$. Among the pairs $u,v$ counted by these bases, fewer than $\beta nr/2$ have $u\in B(v)$ since $v$ ranges over just $r$ rows. Thus
$$
                {\alpha^2\beta\over32}n^2 r
         \le\sum_u\sum_{v\in B_u}|S_v\setminus S_u|
         \le n\sqrt{r\mathcal R} .
$$
Squaring proves (8). No rank continuity or choice of a generic $K$ enters. A local variant only needs $\sum_{y\in Y_0}d_y\ge\beta nr$ on the selected minor's columns.

## 7. A boundary case without a minimum input degree

Let the two input and output parts have coordinates indexed by two disjoint $m$-sets $U,V$, on each side. Put the identity matching on all $2m$ coordinates with one new label. Fill the rectangle $U\to V$ by any partial Latin table of order $m$ using other labels. Pad the label set by isolates. With unit entries and $K=I$ all commutators vanish. Every product of two nonidentity matching matrices is zero.

All four-sets on at most seven points are entirely in the original rectangle. Indeed at the identity pivot two different coordinates cannot have both directed crosses. At a row pivot with one identity arm at $u$ and one other at $v$ the nonidentity symbol would have to occur at output $u\in U$, which is impossible. The column pivot has the transpose obstruction. At a nonidentity label pivot both matched arms are in the rectangle, and neither of their crosses can be on the identity. At a row or column pivot with two ordinary arms the two crossed symbols are ordinary too.

Using one colour of [three stars](three-stars.md) in this rectangle gives a sequence of positive density with subcubic four-set count, a full invertible slice and zero commutators. This concerns the raw commutator test. No upper estimate on border rank of the padded family is inferred.

## 8. Finite checks

[Integer tests](code/check_codex_commutator_cover.py) checked (4) on 12,728 pairs and (5) with 3,456 choices of sets including the maximal-minor rule, on 576 boards. The pivot charge was also compared with direct unordered enumeration on small inputs. These tests check the local inequalities. The large-order implications are hand proofs.
