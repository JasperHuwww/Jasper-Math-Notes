# A three-column inequality for arbitrary partial Latin rectangles

[PROOF, provisional hand proof] The following uses only one mark, with arbitrary holes, independently of any completion. A pure-death process on subsets replaces the bit flips of [rectangle stability](rectangle-stability.md). The reference measure may be signed. This matters when degrees of the columns are unequal.

## 1. Statement

Let $m\ge3$ columns be partial matchings between $n$ rows $X$ and $n$ symbols $Z$. In particular these may be the entries of any partial Latin rectangle, with no restriction on the other part sizes after padding. We even allow a pair $(x,z)$ to occur in several matchings. At a uniform vertex $v$ of $X\sqcup Z$ let $B_v\subseteq[m]$ be the set of active columns and let $\mu$ be the law of $B_v$. Write $d_i$ for the size of matching $i$ divided by $n$ and $d=\sum_i d_i/m$. For $k=|B_v|$ and falling factorials put
$$
          a=\mathbb E (k)_2/(m)_2,\qquad b=\mathbb E (k)_3/(m)_3 .
$$
Thus $a,b$ count simultaneous activity of two and three distinct columns, with the two sides equally weighted. For $i\in B_v$ write $v_i$ for the opposite end of the edge and $D_i=B_{v_i}$. Let $P$ be the probability over $v$ and a uniform distinct pair $i,j$ that
$$
                 i,j\in B_v,\qquad j\in D_i,\qquad i\in D_j .
$$
In a partial Latin table these are matched squares at the two large parts. We prove
$$
    \boxed{\quad \Gamma:=\tfrac92 d-6a-b+4P\ge0.\quad}            \tag{1}
$$
In fact, for $w=\lceil80\log_2(2n)\rceil$,
$$
             m\ge w\quad\Longrightarrow\quad
                    \Gamma\ge d/(200w^2).                        \tag{2}
$$
The same inequality (2) holds if the statistics on the left use independent column draws with **arbitrary** common weights, allowing repetitions in all events. In that case the active mass replaces $k/m$ and its ordinary second and third moments replace $a,b$. This version does not require $m\ge w$.

The coefficient $9/2$ at $P=0$ is sharp without a width assumption. Take either colour of [extreme rectangles](extreme-rectangles.md), giving $d=1/2,\ a=1/3,\ b=1/4$. The same equality holds under dilution by isolated vertices. The bound concerns a linear combination of moments. It does not exclude regular examples of density half by itself.

## 2. A local loss and the price of sorting

Use
$$
                h(s)=s^2+(2m-7)s .
$$
For $1\le s<m$ its increment $h(s+1)-h(s)$ is between $2m-4$ and $4m-8$. At a fixed $v$ define
$$
    L_v=\sum_{j=0}^{k-1}h(m-j)-\sum_{i\in B_v}h(|D_i|).
$$
Let $c_v$ count unordered successful pairs in the event defining $P$. The ideal lists $D_i'$ have the following form. Order $B_v$, take the suffix of this order beginning at $i$, and adjoin **all** of $B_v^c$. We claim the lists can be made ideal using at most
$$
                           L_v+(4m-7)c_v                         \tag{3}
$$
individual bit changes. Only positions $j\ne i$ are altered in $D_i$. The original incidence sets $B_v$ are kept fixed. These edits are local comparisons, with no requirement of agreement between edited vertices.

First for each successful pair remove one of the two reciprocal occurrences. This costs $c_v$ changes and increases the loss by at most $(4m-8)c_v$. Add all missing outside labels, and when both reciprocal occurrences of an active pair are absent add one. Let $e_v$ be this number of additions. The loss decreases by at least $(2m-4)e_v$ since $i\in D_i$ stays present. The missing bits inside $B_v$ now form a tournament. With outdegrees $r_i$ its lists have sizes $m-r_i$. Their loss is twice the number $\tau_v$ of cyclic triples. Indeed the constant and linear terms sum as for a transitive tournament, and $\sum\binom{r_i}2$ counts exactly the transitive triples. A tournament can be sorted in at most $\tau_v$ arc reversals by recursively placing the in-neighbours and out-neighbours on opposite sides of a chosen vertex. Each incorrect arc across these two lists accounts for one cyclic triple at that vertex. This argument includes groups of size at most two. Each reversal needs two bit changes. Hence
$$
  (2m-4)e_v+2\tau_v\le L_v+(4m-8)c_v,\qquad
  c_v+e_v+2\tau_v\le L_v+(4m-7)c_v .
$$
After sorting, the tournament defines the required suffixes, choosing the order with the earlier indices missing at $i$.

Every edge occurs once from each end, so the mean of the second sum in $L_v$ equals $\mathbb E k h(k)$. The identity
$$
 \sum_{j=0}^{k-1}h(m-j)-k h(k)
       =3(m-1)(m-2)k-4(m-2)(k)_2-\tfrac23(k)_3
$$
gives
$$
        \mathbb E L_v=\tfrac23(m)_3(\tfrac92d-6a-b).
$$
The mean of $c_v$ is $\binom m2 P$ and $(4m-7)\binom m2<\tfrac83(m)_3$ for $m\ge3$. Consequently the mean edit count $e$ satisfies
$$
                       e\le\tfrac23(m)_3\Gamma .                 \tag{4}
$$
This proves (1). When $\Gamma=0$, $P=0$ and all lists are already ideal. Conversely ideal lists have zero loss and no successful pair.

## 3. A recursion and its reference measure

Write $J$ for complementation on measures and $\delta_S$ for a point mass. Let $T_i$ flip coordinate $i$ and $\Delta_i=I-T_i$. Use the operator
$$
              A\delta_S=\sum_{i\in S}\Delta_i\delta_S .
$$
At a vertex $v$ the corrected suffixes give the telescoping sum
$$
             \sum_{i\in B_v}\Delta_i\delta_{D_i'}
                            =\delta_{[m]}-\delta_{B_v^c}.
$$
With the original $D_i$ the mean on the left is $A\mu$ by edge reversal. Thus
$$
                    (A+J)\mu=\delta_{[m]}+E,                     \tag{5}
$$
where $E$ is a sum of mixed differences $\Delta_i\Delta_j\delta_S$, $i\ne j$, with sum of absolute coefficients at most $e$. Indeed each edit in a list flips a bit other than its distinguished column.

The signed measure $\lambda_{\mathbf d}$ of mass one with
$$
 \begin{split}
 \lambda_{\mathbf d}(\varnothing)&=1-2md/(m+1),\\
 \lambda_{\mathbf d}(S)&=
      \frac{2}{(m+1)\binom m k}
          \left((m+1)\frac{\sum_{i\in S}d_i}{k}-md\right)
                                \qquad(k=|S|\ge1)                \tag{6}
 \end{split}
$$
solves (5) with zero error and the same individual marginals as $\mu$. Here is a verification. To $\delta_\varnothing$ add, for each $i$, the integral from zero to one of $2d_i(1-t)$ times the difference of the two laws with bit $i$ fixed to one and zero respectively and all other bits independent of mean $t$. Integrating the elementary monomials gives (6). For every nonempty $U$ of size $r$ the resulting moment of $1_{U\subseteq S}$ is
$$
                        \frac{2\sum_{i\in U}d_i}{r(r+1)} .        \tag{7}
$$
Indeed only $i\in U$ contributes. Against this test $A$ multiplies the moment by $r$. On the complemented measure the moment is $1-2\sum_{i\in U}d_i\int_0^1(1-t)^r\,dt$. Their sum is one. The empty test checks total mass. These moments determine the measure by inclusion-exclusion. More generally (5) and the first moments determine it uniquely because the coefficient of an order-$r$ moment in the test on the left is $r+(-1)^r\ne0$ for $r\ge2$ and all other terms have smaller order.

In particular, at exact equality and positive density, (6) must be nonnegative and supported on at most $2n$ sets. It implies $d\le(m+1)/(2m)$ and $d_i\ge md/(m+1)$ for each column. Put $u_i=(m+1)d_i-md$, so $u_i\ge0$ and $\sum u_i=md>0$. Every set containing an index with $u_i>0$ has positive mass. Thus $n\ge2^{m-2}$ already for this one-mark case, with no balance hypothesis.

## 4. Inversion by random deletion

For $0\le t\le1$ let $S_t$ independently retain each present member of a set with probability $t$. On the span of mixed differences put
$$
                        T=\int_0^1 S_t\,\frac{dt}{t}.
$$
This has the following concrete meaning. On $\Delta_i\Delta_j\delta_S$, the two coordinates $i,j$ contribute $t^2$, and the other coordinates give a probability mixture of mixed differences on the same pair. Thus any representation of coefficient cost $b$ gives one of cost at most $b/2$ after applying $T$. Complementation preserves this cost bound. The operator $AT$ is the identity here, since each nonempty inclusion moment of order $r$ is multiplied by $t^r$ by $S_t$ and by $r$ by $A$, and the total mass vanishes.

Now
$$
             \mu-\lambda_{\mathbf d}
                    =\sum_{j\ge0}(-TJ)^jTE .                    \tag{8}
$$
In fact the series has a representation of cost at most $e$, converging absolutely in total mass norm since each mixed difference has norm at most four. Multiplying by $A+J$ gives $E$, and every term has zero mass and first moments. Apply uniqueness from §3. Hence
$$
       \|\mu-\lambda_{\mathbf d}\|_1\le4e,\qquad
       |\mathbb E_\mu g-\lambda_{\mathbf d}(g)|\le 2e/m          \tag{9}
$$
if flipping a single bit changes $g$ by at most $1/m$.

There is also a separate law on each side. The two equations before averaging are $A\mu_X+J\mu_Z=\delta_{[m]}+E_Z$ and its transpose, with mean error cost at most $e$. On the half-difference use $A-J$ and the same series with positive signs. The coefficient $r-(-1)^r$ is nonzero for every $r\ge1$ and the mass is already zero. Thus both separate laws obey (9) with twice the right sides. In particular at equality both agree exactly with (6), and $n\ge2^{m-1}$ if $d>0$.

## 5. Proof of the finite width loss

First take $m=w$. Let $g(S)$ be the minimum of
$$
 \frac1{32},\quad
 \left(\frac{|S|}{m}-\frac14\right)_+,\quad
 \left(\frac34-\frac{|S|}{m}\right)_+,\quad
 \frac1m\min_{U\in\operatorname{supp}\mu}|S\triangle U|.
$$
It is an admissible test in (9) and vanishes on the actual distribution. Write $g_0$ for the minimum of just the first three terms. On every nonempty size layer the total signed mass from (6) is $2d/(m+1)$. At least $(m+1)/5$ layers lie between $3m/8$ and $5m/8$ since $m\ge80$. Consequently $\lambda_{\mathbf d}(g_0)\ge 2d/(5\cdot32)$.

On each layer $m/4\le k\le 3m/4$, the positive part of the density in (6) relative to uniform size and uniform set given size is at most $8md$, using $\sum_{i\in S}d_i\le md$. On such a layer a Hamming ball of radius $m/32$ has relative mass at most $4\cdot2^{-m/4}$. Indeed its absolute size on the whole cube is at most $16^{m/32}(17/16)^m\le2^{m/4}$. The layer size is at least $\binom{m}{\lfloor m/4\rfloor}\ge4^{\lfloor m/4\rfloor}$. This proves
$$
  \lambda_{\mathbf d}(g)
   \ge\frac{2d}{5\cdot32}
       -\frac{64 n m\,2^{-m/4}}{32}d
   \ge d/100.
$$
For the last step use $n\le 2^{m/80}/2$ and $m\ge80$. This comparison does not assume positivity of the reference measure. Equations (4) and (9) now yield (2). For $m\ge w$ take a uniform sublist without replacement of width $w$. The expectations of $d,a,b,P$ are precisely the original ones. For arbitrary probability weights take $w$ independent columns with these weights. The statistics on distinct sample slots then give the claimed independent-draw version.

## 6. All possible degree vectors at equality

The necessary conditions in §3 are sufficient, at some finite height, for every rational vector of column densities in $[0,1]$. Each example has no configuration at any pivot. Indeed for any actual equality case the third test is impossible. At a row where $i$ and $j$ are active, $D_i$ and $D_j$ are strictly nested. If $D_j$ contains $i$, it strictly contains $D_i$. In a successful square at column $i$, with rows $x,x'$ and symbols $z,z'$, this would force $B_{z'}$ to strictly contain $B_z$ at row $x$ and vice versa at row $x'$.

To construct the examples, first prescribe a distinguished column $i$ of density one and all others of density half. On $m-1$ columns take the positive entries of the construction of [extreme rectangles §5](extreme-rectangles.md), including its balanced version for width two. Their positive sets on either side are uniform given size with uniform size, by the construction. At a vertex of positive set $B$ their opposite positive sets for columns in $B$ are exactly the suffixes within $B$ with all its complement adjoined. Match each row by the new column $i$ to a symbol with complementary old positive set. The counts agree, so such bijections exist. The pair is unused since no old label is active at both ends. In the new list place $i$ last among the active labels. Every old opposite set gains $i$ and the new port sees just $i$ and the old complement. Hence every list is ideal on both sides.

Finally the given vector is the convex combination of these distinguished-column vectors with weights $2u_i/(m+1)$ and the zero vector with weight $1-2md/(m+1)$. The weights are nonnegative by §3. The $i$th component is $(md+u_i)/(m+1)=d_i$. Use disjoint row and symbol sets of the appropriate rational proportions, scaling by a common denominator and using copies of the basic construction. Ideal lists persist. These constructions describe the possible degree vectors only. No classification of all bijections producing the vectors is needed.

[DATA] [Local checker](code/check_codex_one_mark_chains.py) tested 6686 local states, 11776 order-three partial Latin squares, 300 general matching systems and 57132 entries in the distinguished-column constructions. The checks include the signed reference law, local repairs, separate distributions and third-pivot exclusions at equality.

[Weighted version](triangle-coupling.md). An independent sorted-interval argument yields a triangular distribution at near equality on actual matched edges, and a logarithmic loss for a second choice of the degree polynomial.
