# Summing short cycle costs across all symbol pairs

[PROOF and obstruction, provisional] Use [odd cycles](odd-cycles.md) and the notation of [checker lift §1](../checker-lift.md). Let $H$ count the missing row-column positions in a partial Latin table of order $m$. The symbols have matchings $M_s$ mapping rows to columns. Missing positions in this note are **ordinary holes**, independent of the two prescribed symbol labels. Sum over ordered distinct labels. Lengths count rows of a closed alternating cycle.

## 1. Three-edge endpoints

For each $s,t$ use $P=M_s^{-1}M_t$, a partial injection on rows. On a closed cycle write $x_i$ for the rows in forward order and $y_i=M_s x_i$ for the columns. For an offset $a$ let a marked position be $(x_i,y_{i+a})$. For offsets $2,-1$ the following bound holds separately, even with no parity assumptions:
$$
     \sum_{s\ne t}\sum_{\text{all cycles}}\sum_{i}
               1_{(x_i,y_{i+a})\ {\rm missing}} \ \le\ mH.       \tag{1}
$$
Indeed, for $a=2$, fix a missing position $(x,y)$ and the symbol $t$. Then the three-edge path from $x$ to $y$ with successive labels $t,s,t$ has its first and last edges determined. The middle position is prescribed, hence determines $s$ if occupied. The start row on the cycle is also fixed. For $a=-1$ reverse the roles of the symbols. Equivalently the two sums in (1) are equal after reversing the traversal. Neither estimate requires a completion of the partial table.

For each fixed $s,t$ let $a_d$ be the number of rows on cycles of length $d$. Assuming the one orientation of signs $F$, let $b_d$ count those rows on cycles where the sign product $R_C$ is positive. For $d=2$ we have $b_2=0$. For $d=4$ the two offsets in (1) cover every nonmatching position of the block. Each positive length-four cycle needs four holes by odd cycles (3). Therefore
$$
             \sum_{s\ne t} b_4\le 2m H,\qquad
             \sum_{s\ne t} a_2 a_4\le 6m^2 H .                   \tag{2}
$$
For the second inequality a negative length-four cycle and a length-two cycle require two holes between them, disjoint at this pair of labels. Hence $a_2(a_4-b_4)\le4H$ at each pair, and $a_2 b_4\le m b_4$. In particular when $H=o(m^2)$, typical pairs cannot simultaneously have positive fractions of rows on length-two and length-four cycles. The statement concerns the same pair and does not prohibit different behaviours at different pairs.

## 2. A five-edge obstruction for arbitrary Latin tables

In contrast the two further offsets $3,-2$ of a length-six cycle can simultaneously be missing on almost every such cycle at vanishing total hole fraction. This phenomenon uses no sign hypothesis. Take the following six matching permutations, in image-list convention on $0,\ldots,5$:
$$
 012345,\quad103254,\quad234501,\quad345012,\quad450123,\quad521430 .
$$
Each row of their superposition uses each column once. For uniform independent $x,s,t$ in this complete table and $P=M_s^{-1}M_t$, finite enumeration gives
$$
 \Pr(P^2x=x)=1/3,\quad\Pr(P^3x=x)=1/2,\quad P^6=1.
$$
The endpoint $M_sP^3 x$ equals $x$ with probability $1/3$, whereas a uniform independent column agrees with $x$ with probability $1/6$. In fact for each starting row the 36 ordered choices of $(s,t)$ give the six endpoint counts $12,6,6,6,3,3$ with 12 at that row. The endpoint at $-2$ has the same joint law with $x$ by exchanging $s,t$. Offsets $0,1,2,-1$ all have uniform joint law with $x$, the last two by the exact three-edge parametrization.

In the $k$th direct power delete the positions at which the two words agree on at least $k/4$ coordinates. This has vanishing density by the law of large numbers. In the original product sample uniform $x,s,t$. With probability $1-o(1)$ the cycle has length six, since shorter periods divide two or three and cost at most $(1/3)^k+(1/2)^k$. Each of its six rows can be taken as start without changing the joint law, by permutation at fixed $s,t$. For all six starts simultaneously the offsets $3,-2$ are deleted whereas $0,1,2,-1$ survive, by the law of large numbers and a finite union bound. In particular these cycles remain **actual closed cycles after deletion**, and on almost every one every internal antidiagonal is broken. The total multiplicity at the missing five-edge endpoints is $(1-o(1))m^3$ even though $H=o(m^2)$.

This disproves any general bound of order $O(mH)$ at these offsets, or even uniform absolute continuity at that scale. It does not construct an odd table. Indeed an unchanged direct power at fixed positive density is within the bounded Latin product regime. Also this base has some odd cycles. The obstruction is specific to arguments dropping the parity information.

## 3. What is required for a positive length-six cycle

For $d=6$ and a positive cycle, every antidiagonal is broken. The internal nonmatching positions have offsets $-1,2,3,-2$. By (1), apart from $O(mH)$ ordered choices of $(s,t,x)$ on length-six cycles, none of the six starts of the cycle has a missing endpoint at offsets $-1,2$. On a remaining positive cycle, at offsets $3,-2$ each of the three opposite unordered pairs of rows must have at least one of the corresponding two cross positions missing **in each matching**. Indeed on a fixed antidiagonal the offset $3$ for the $s$-indexing, or offset $-2$ for the $s$-indexing which is antipodal for the $t$-indexing, occurs just twice, with starting rows three apart. This proves the assertion. If a positive fraction of the rows for one pair lie on such positive cycles then that pair also has negligible mass in negative cycles of any fixed bounded lengths by odd cycles (3) and evenness of all lengths under the second orientation. Every even length has 2-adic valuation at least that of six, so (2) there fails with each of these negative cycles.

## 4. A square-root scale for actual six-cycles

Let $h_i$ be the missing degree of row $i$. For a pair of rows $i,k$ let $S_{ik}$ be the symbols present in both rows with at least one of the two cross positions missing. By injectivity
$$
                          |S_{ik}|\le h_i+h_k.
$$
Here and below identify the cyclic row indices with the actual rows when counting. On positive length-six cycles not exceptional in §3, the row opposite $i$ is $k=P^3 i$ and **both** $s,t$ belong to $S_{ik}$. In the row-symbol projection with odd signs $G$, consecutive rows have opposite products of their $s,t$ signs. Thus
$$
                 G(i,s)G(k,s)=-G(i,t)G(k,t).
$$
For fixed $i,k$ there are at most $|S_{ik}|^2/2$ ordered pairs with opposite signs in this comparison. Each determines at most one start record at $i$. Consequently
$$
           \sum_{s\ne t} b_6 \le
                  12mH+m\sum_i h_i^2+H^2 .                       \tag{3}
$$
Under just the first sign orientation double the last two terms. Indeed the exceptional cycles cost at most six times the sum in (1) over the two offsets, and $\frac12\sum_{i,k}(h_i+h_k)^2=m\sum h_i^2+H^2$. The column version follows by transposing.

One can also discard any row of degree of missingness greater than $L$, for start and opposite roles only. Each such row costs at most $2m^2$ records. The remaining squared sum of degrees is bounded by $LH$. At $L=\sqrt m$ this gives
$$
          \sum_{s\ne t} b_6\le12mH+3m^{3/2}H+H^2.                \tag{4}
$$
In particular for $H=o(m^{3/2})$ almost all length-six records must be negative, on the full cubic denominator. In this range the length-four and length-six row fractions have vanishing mean product over pairs by (2) of odd cycles, (2) here and (4). These conclusions use actual sign tests. The two-hole constraint used here is automatic on every cycle having all its antidiagonals broken and its three-edge endpoints present, independently of assigned signs. The construction in §2 only has $H=o(m^2)$ and does not contradict (4).
