# Two positive directions on the same short triangle

[PROOF, provisional, priority independent review] We combine the matching partitions with the restricted discrepancy argument of [ordered tips §§2–4](../ordered-tips.md). The essential extra restriction is that the **same** set of first letters works when two different pivots charge an inversion. The proof uses the actual matchings at both pivots.

## 1. Result

Use the hypotheses of [matching partitions §1](matching-partitions.md), now with initial partitions into at most $m$ classes of diameter at most $D$ on **all three** axes. Write $h=n/m\to\infty$. Prescribe arbitrary strict linear orders on the vertices of each axis. Then $\gg_\delta n^2 h$ distinct missing triples $(x,y,z)$ have owners
$$
      (a,y,z),\qquad (x,b,z),\qquad (x,y,c)
$$
in the mark $E$, same-part distances at most $(D+2) C_\delta(1+\log m)^{C_\delta}$, and at least two of
$$
                        x<a,\qquad y<b,\qquad z<c .                \tag{1}
$$
In fact all three unsigned rank gaps can be required to be $\gg_\delta h$ in the given orders. As before the positive pair can depend on the input. The bounded owner weights, repeated tip pairs and disjoint family conclusions persist. There is also a version for the uniformly partitionable tournaments of ordered tips §4, omitting ranks.

In particular under [matching partitions §§6–7](matching-partitions.md) the same direction statement holds with $\gg_\delta n^3/R$ targets at polylogarithmic word length, including the three separate comparison prohibitions and gaps on scale $n/R$. This does not yield a fourth actual entry.

## 2. Three linked coarsenings

Use $F(x,y)$ and $G(x,z)$ for the two shadows at $X$. Choose a small $\tau>0$. At each round perform the following steps:

1. With current classes $i$ on $Y$ and $k$ on $Z$, coarsen $X$ to classes $j$ using **both** matching graphs, for $i$ at fixed $z$ and for $k$ at fixed $y$.
2. Coarsen $Y$ to classes $I$ using $j$ at fixed $z$ and the old $k$ at fixed $x$. Independently coarsen $Z$ to classes $K$ using $j$ at fixed $y$ and the old $i$ at fixed $x$.

Here $K$ is a class, not the ordinary cube statistic. Use the sum of the two graph weights and cut fraction $\tau^2/2$ in [matching partitions §2](matching-partitions.md), so each ordered cut is at most $\tau^2 n^2$. The new diameter of each class costs at most a factor $O_\tau(1+\log m)$ on the old diameter plus two. In the second step use a common upper bound for all current diameters. At each of the six comparisons first discard groups with fewer than $\tau$ times the size of the starting class in arms, then discard nonpreferred endpoints. Also discard groups whose preferred endpoint class carries fewer than $\tau/2$ times the size of the starting class. This last loss costs at most another $\tau n^2$: on a nonlight group in this case at least half the arms are nonpreferred, so the remaining preferred arms cost no more than those discarded.

Thus at cost at most $18\tau n^2$ the entries obey all of
$$
 \begin{split}
 j&=j(i,z)=j(k,y),\\
 I&=I(j,z)=I(k,x),\\
 K&=K(j,y)=K(i,x).
 \end{split}                                                       \tag{2}
$$
All preferences are fixed in the full round before discarding any entries. In particular at fixed $i,j$ the possible $z$ with retained entries form a set $Z_{ij}$ of size at most $2|j|/\tau$. Indeed each such $z$ had at least $(\tau/2)|i|$ arms in $j\times i$ and this block has at most $|j||i|$ entries. Define $Y_{kj}$ similarly.

There are bounded lists of relevant third classes. For each $i,j$ retain only $K$ such that at least $\tau|j|$ letters $x\in j$ have $K(i,x)=K$. At fixed $y\in i,j$ the entry must have $K=K(j,y)$, so dropping all other $K$ costs at most $\tau |j|$ entries for this $y,j$. Likewise, for $k,j$ retain only $I$ with at least $\tau |j|$ letters giving $I(k,x)=I$. The further loss is at most $2\tau n^2$. Write $\mathcal K_{ij},\mathcal I_{kj}$ for these lists of size at most $1/\tau$.

Use the sum of the two four-corner energies of $F,G$ in matching partitions §4, bounded by two. They are nonincreasing at both steps. For any prescribed $\xi>0$, within at most $\lceil 2/(\tau\xi^2)\rceil+1$ rounds there is a second step with total energy decrease below $\tau\xi^2$. Take that round. Its Gram identity gives, outside blocks of total area at most $\tau n^2$ in the two shadows together,
$$
        \|K_i^F-K_I^F\|_2\le\xi,\qquad
        \|K_k^G-K_K^G\|_2\le\xi.                                  \tag{3}
$$
The first condition is on $i,j$, the second on $k,j$. The kernels are on the common set $j$, using the notation of matching partitions §3 with $X$ as its column axis. Drop any entry in a failing block.

## 3. A mate-restricted refinement on the common axis

For $B\subseteq j$, $p_B(y)=|B|^{-1}\sum_{x\in B} F(x,y)$. For $z\in Z_{ij}$ let $D_z(B,i)$ be the set of mates in $i$ of letters of $B$ at $z$ in the original $E$. Define
$$
   e_F(B,i)=\frac{1}{|B|^2|i|}\sum_{z\in Z_{ij}}
        \max_{S\subseteq B,\ U\subseteq D_z(B,i)}
              \left|\sum_{x\in S,\ y\in U}(F(x,y)-p_B(y))\right|.
$$
Define $e_G(B,k)$ with $Y$ and $Z$ exchanged, using $Y_{kj}$ and $g_B(z)$.

Given $\tau,\gamma>0$ we can choose $\xi>0$ and $M<\infty$ in advance so that for **each** triple $I,j,K$ there is a partition of $j$ into at most $M$ cells $B$ with the following property. Outside cells of total size at most $\tau |j|$,
$$
       e_F(B,i)\le\gamma,\qquad e_G(B,k)\le\gamma                   \tag{4}
$$
simultaneously for all $i\subset I$ and $k\subset K$ passing (3). Only the respective shadow test in (3) is needed. The partition may depend on $I,j,K$, but not further on $i,k$.

Here are the details. Suppose $e_F(B,i)>\gamma$. For every symbol in $Z_{ij}$ choose a signed product attaining the maximum with nonnegative signed discrepancy. Draw $l=\lceil |Z_{ij}|/|B|\rceil$ independent uniform symbols from that set. Let $W$ be the sum of their signed products on $B\times i$. The symbol set is nonempty in this case. Then, in counting inner products,
$$
       \mathbb E\langle F-p_B,W\rangle>\gamma |B||i|,
       \qquad \mathbb E\|W\|_2^2\le6 |B||i|.
$$
Indeed at any $y$ at most $|B|$ symbols have it as a mate by pair uniqueness. The number of covering samples has mean at most two and second moment at most six, also when the set has fewer than $|B|$ symbols. Refine $B$ by the sampled row subsets $S$. With $p'$ the refined means, $\langle p'-p_B,W\rangle=\langle F-p_B,W\rangle$ because $W$ is constant on each refined cell at fixed $y$. Cauchy in the samples and cells gives some refinement with gain at least $g=\gamma^2/6$ in mean square on $B\times i$. The same statement holds on $B\times k$ for $G$.

For a current partition of $j$ of size $b$, ignore cells smaller than $\tau|j|/(2b)$, of total size at most $\tau |j|/2$. For the others the refinement just proved uses at most
$$
                 N_b=2^{\lceil4b/\tau^2\rceil}
$$
subcells, by the bound on $|Z_{ij}|$ or $|Y_{kj}|$. For a failing cell choose a single violating fine class and shadow. The increase in its column projection energy normalized over $j$ is at least $g |B|/|j|$. Transferring this gain to $I$ or $K$ costs at most $\sqrt{N_b}\xi$ by (3), using the trace of the projection difference supported on $B$. Choose $\xi$ small enough that this is at most $g\tau/(4b)$, hence at most half the increase.

If the nonignored failing cells cover more than $\tau|j|/2$, perform all the chosen refinements at once. The two coarse projection energies sum to at most two, and increase by at least $g\tau/4$ since the changed cells are disjoint and no other gain is negative. Thus at most $\lceil8/(g\tau)\rceil+1$ rounds are needed. Starting at $b=1$ the recursion $b\mapsto bN_b$ gives a finite bound $M$ on all sizes. Choose the stated $\xi$ for every $b\le M$. At stopping, the ignored and failing cells together have the desired size. This proves (4).


## 4. A single weight for the two pivots

At an entry still under consideration select its cell $B$ of the partition for $I,j,K$ from §3. Drop the exceptional cells in (4), and also cells of size below $\tau h/M$. These losses are at most $2\tau n^2$: at fixed $y,j$ the two classes $I,K$ are determined by $y$ and $K(j,y)$ respectively, and for the small cells use $\sum_j\tau h\le\tau n$. Require $p_B(y),g_B(z)\ge\tau$, losing at most another $2\tau n^2$. For the first use the same fixed $y,j$ argument, for the second use fixed $z,j$ with $I=I(j,z)$. Denote the retained family by $S$. We have
$$
      |E\setminus S|\le25\tau n^2,\qquad
      |B|\ge\kappa h,\qquad \kappa=\tau/M .                       \tag{5}
$$
In particular at either fixed $y,j$ or fixed $z,j$ there is exactly one relevant partition of $j$ for all retained entries there, whenever there are any. This is the reason for requiring both preferred classes.

Consider pairs of distinct arms at $z$ in $S$ with first letters in one cell $B$ of that partition, weighted by $1/|B|$. The following three types of sums admit replacement of $F(x,y)$ by $p_B(y)$, with total error in absolute value at most $\lambda_0 n^2$ for arbitrarily small fixed $\lambda_0>0$ if $\gamma$ was chosen sufficiently small:
* The query row $x$ belongs to one arm and the column $y$ to the other.
* Either sign of the comparison between the two first letters can be imposed, and either sign or no comparison between the second letters.
* The two arms may be separately restricted to arbitrary sublists at each $z,j,B$.

As usual the same bound holds at $y$ with $G$ and $g_B$. To see this in the linear-order case divide each list of $r$ arms before imposing any restrictions at $z,j,B$ into $L_0$ consecutive bins for each order. Pairs tied in a bin cost at most $2r^2/L_0+2r$ per list for a kernel bounded by one. Sum with weights, using $r\le |B|$, (5) and the total list size at most $n^2$. For all remaining pairs there are at most $L_0^4$ products of arm sets. Split only the column side further by its $i$. Its columns lie in $D_z(B,i)$. The involved partition is from $I(i),j,K$ with $K\in\mathcal K_{ij}$ by §2. Thus for each fixed $i,j,K,B$ the absolute discrepancy summed over the needed $z$ is at most $L_0^4\gamma|B|^2|i|$ by (4). Dividing by $|B|$, summing the cells and using the bounded lists gives total error at most
$$
       \big(2/L_0+2/(\kappa h)+L_0^4\gamma/\tau\big)n^2.
$$
Choose $L_0$ large, then $\gamma$ small at fixed $\tau$, then use the resulting fixed $\kappa$ at large $h$. For tournaments with the uniform induced-subgraph partition property of [ordered tips §4](../ordered-tips.md), replace the two binning steps by the two predicting partitions, using singleton classes on bounded lists. The errors on all lists sum with weights as above. Exclude the diagonal at cost at most $n^2/(\kappa h)$. This uses the prediction property on arbitrary subsets, not cut convergence of comparisons.

## 5. The simultaneous directions

Use
$$
       t=\delta/8,\qquad \tau=\delta^3/65536,\qquad
       \lambda_0=\tau^2/10.
$$
At $z$ start with arms in $S$ also satisfying $p_B(y)\ge t$, at least $\delta n^2/2$ in total by the same light-column count as in §4. In each list at $z,j,B$ take two arms $(a,y,z),(x,b,z)$ and require $a<x$. Their weight is $1/|B|$. Since the sum of the denominators over the lists is at most $n^2$, Cauchy and (5) give total weight at least
$$
              \frac{n^2}{2}\left(\delta^2/4-1/(\kappa h)\right).
$$
The orientation selects exactly one ordered pair for each unordered pair. Testing $F(x,y)=1$ therefore gives weight at least $(t\delta^2/10-\lambda_0)n^2$ for large $h$, by §4. Require the third entry $(x,y,c)$ to be in $S$ as well. Each deleted entry costs at most one in weight: at fixed $x,y$ the initial arm at $y$ determines the partition by $j(x),y$, and the cell must contain $x$. There are at most $|B|$ choices for $a$, which fixes $z,b$. By (5) this leaves weight at least
$$
                  (t\delta^2/10-\lambda_0-25\tau)n^2 .             \tag{6}
$$

Let $P$ be the sum of the weights of the following three lists of positive triangles, allowing a bounded multiplicity between lists.

* Count those of (6) with $y<b$ and $z<c$.
* For every inversion at $z$ between two arms of $S$ in the same $B$, count the hit of the earlier cross $F(a,b)$ when $a<x$ and $b<y$.
* At $y$ use the corresponding hit of $G(a,c)$ for arms $(a,y,z),(x,y,c)$ with $a<x$ and $c<z$, again from $S$ and in one $B$.

The last two hit tests do not require the entry on the new cross to belong to $S$. Each successful cross gives positive directions at its two earlier letters. Since the densities being tested are at least $\tau$ on the appropriate arms of $S$, the total weight of each full inversion list before testing is at most $(P+\lambda_0n^2)/\tau$ by §4. Every case of (6) outside the first list charges an inversion at $z$ or at $y$. For the pivot change to $y$, $(a,y,z)$ and $(x,y,c)$ use the **same cell** by (2), since both belong to $S$ with the same $j,y$. In particular the weight is unchanged. At either pivot the two arms recover the initial triangle. Therefore
$$
        (t\delta^2/10-\lambda_0-25\tau)n^2
                 \le P+2(P+\lambda_0n^2)/\tau .
$$
This gives $P\gg_\delta n^2$. In the tournament version the comparison signs throughout denote the indicated arrows.

Within each list a target determines its two arms and occurs at most once. At any owner in an arm role there are at most $|B|$ opposite arms and the cell is fixed. At an owner on the tested cross its first letter fixes $j$ and its other tested letter fixes the partition, since that letter comes from an arm in $S$ with this $j$. For example at $F(a,b)$ the arm carrying $b$ determines the partition via $b,j(a)$. Choosing the other first letter within $B$ determines the pivot and both arms. Thus the per-entry weight is bounded by an absolute constant, even for cross entries outside $S$. Each target has weight at most $3/(\kappa h)$. In each list the first letters lie in $j$, so (1) of matching partitions bounds the other two distances by the diameter of $j$ plus two, using the common pivot and then the owner sharing a second letter. More explicitly for the original triangle, $d_Y(b,y)\le 2+d_X(x,a)$ by the arms at $z$, and $d_Z(z,c)\le 2+d_X(x,a)$ by the arms at $y$. Rotate for the new crosses.

For linear orders, on any specified part the number of possible triangles with rank gap at most $\beta h$ is at most $2\beta n^2 h$ by fixing the two compared letters and one further letter. Choose $\beta$ small after $\kappa$ and the weight lower bound. This proves §1 after the same tip-pair peeling and greedy packing as in matching partitions §5.

## 6. Avoidance and scope

If the diameter bound divided by $h$ tends to zero, the separate prohibitions follow by the fixed-pair charge of matching partitions §6. Otherwise repeat its two-scale proof with the present metric statement in both cases, using the present exponent at density $\eta/6$ in the choice of cutoff. In Case 1 all three initial partitions are available. In Case 2 use the induced orders in each piece and one class per part. Rank gaps within a piece are lower bounds for the original rank gaps. The same choice of constants and weight summation applies, also for the tournaments under the hereditary prediction assumption.

This proves the assertion for the word application by matching partitions §7. No prescribed positive pair is asserted, nor do we obtain the hit at the later cross. The count here is on scale $n^3/R$, so an $o(n^3)$ bound alone cannot be used to discard all four-edge witnesses in this family when $R$ diverges.

