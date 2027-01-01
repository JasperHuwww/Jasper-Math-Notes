# Two disjoint branch entries and three separate links

[PROOF, provisional hand proof] This argument uses a three-factor operator estimate for partial Latin measures and elementary triangle removal. No hypothesis on the three shadows or on (H) is needed. It gives the other branch type missing in [tag five](tag-five.md), still with five records.

## 1. Statement

Let $M\subset X\times Y\times Z$ be partial Latin, all three parts of size $n$. Denote the shadows by $F(x,y),H(y,z),G(x,z)$ and put $\mu=n1_M$ for the density relative to uniform product measure. For each $\delta>0$ there is $c_\delta>0$ such that $|M|\ge\delta n^2$ implies
$$
  L=\mathbb E_{x,y,z,x',y',z'}
         \mu(x,y,z)\mu(x',y',z') F(x,y')H(y,z')G(x',z)
                              \ \ge\ c_\delta .                    \tag{1}
$$
In particular at large $n$ there are $\Omega_\delta(n^4)$ configurations of five distinct entries with exactly the intersections of the graph $K_{2,3}$, each intersection on a different point. Here the two degree-three vertices represent **entries**. For a disjoint pair $e=(x,y,z),e'=(x',y',z')$ counted in (1), the three intervening entries are
$$
                          (x,y',u),\quad(v,y,z'),\quad(x',w,z).
$$
The partial Latin property gives $u\notin\{z,z'\}$ and likewise for $v,w$. Thus their nine points and all meetings are as claimed. Pairs with a shared coordinate cost at most $3/n$ in (1), and the branch entries and their order determine the intermediate three. The two possible derangements of the three axes are exchanged by reversing the order of the branches.

## 2. A three-factor bound

For real kernels $A,B,C$ on pairs of axes connecting two records, one pair per axis on either side, use uniform probability on all individual axes. Write $\|\cdot\|_{\rm op}$ for the operator norm with this normalization, $\|\cdot\|_2$ for the normalized Hilbert–Schmidt norm. If $|m|\le n1_M$, $|m'|\le n1_{M'}$ for two arbitrary partial Latin tables, then
$$
 \left|\mathbb E m(x_1,x_2,x_3)m'(y_1,y_2,y_3)
                    \prod_{i=1}^3 A_i(x_i,y_i)\right|
 \le \|A_1\|_{\rm op}\|A_2\|_2\|A_3\|_2 .                        \tag{2}
$$
The distinguished axis can be any of the three. Either table can be independently permuted in its axes.

Freeze $x_2,y_3$. The remaining integral is $\mathbb E_{x_1,y_1} A_1(x_1,y_1)U(x_1)V(y_1)$, where
$$
     U(x_1)=\mathbb E_{x_3} m(x_1,x_2,x_3)A_3(x_3,y_3),\qquad
     V(y_1)=\mathbb E_{y_2} m'(y_1,y_2,y_3)A_2(x_2,y_2).
$$
At the fixed coordinate the record is a partial matching, so $\|U\|_2$ is at most the $L^2$ norm of the indicated column of $A_3$, and $\|V\|_2$ is at most the norm of the row of $A_2$. Apply the operator norm and Cauchy over the frozen variables. This proves (2). In addition, for unit-bounded $A_2,A_3$ and measures restricted to arbitrary sublists of normalized masses $a,a'$, one can use
$$
                \|A_1\|_{\rm op}\sqrt{aa'}                        \tag{2a}
$$
as an upper bound. Indeed $\mathbb E_{x_2,y_3}\|U\|_2^2\le a$ and similarly for $V$.

For example, if the three shadows have vanishing operator discrepancies from their means, then $L=(|M|/n^2)^5+o(1)$ by three replacements. Even testing arbitrary restrictions on the two records costs the same errors. This argument alone gives no replacement at a **shared** coordinate. The normalized equality kernel $n1_{x=x'}$ has Hilbert–Schmidt norm $\sqrt n$ and operator norm one.

## 3. Averaging over a common coarse class

For any finite partition $\mathcal P$ of $X$ into nonempty classes of masses $\alpha_I$, put
$$
 K_{\mathcal P}(x,x')=\sum_I 1_I(x)1_I(x')/\alpha_I .
$$
Let $L_{\mathcal P}(A,B)$ be (1) with this extra factor and with $F,G$ replaced by $A,B$. Keep $H$ unchanged. For matrices with values in $[0,1]$ there are two useful bounds for changing one of $A,B$ by $E$:
$$
           |\Delta L_{\mathcal P}|
                  \le\min(\|E\|_1,\ |\mathcal P|\|E\|_{\rm op}).   \tag{3}
$$
For the first, drop the other two factors and use the single-endpoint bounds at fixed $x,x'$ to average out everything except the argument of $E$. The kernel has row and column sums one in probability normalization. For the second use (2a) with the changed factor distinguished, restricting both records to the same class $I$. Each restricted mass is at most $\alpha_I$. Thus the factor $1/\alpha_I$ cancels and summing gives (3).

Write $P F,P G$ for averaging in $x$ alone over $\mathcal P$. We claim
$$
                       L_{\mathcal P}(P F,P G)\ge c_0(\delta)>0    \tag{4}
$$
uniformly in $\mathcal P$. On a common class change $PF(x,y')$ to $PF(x',y')$ and $PG(x',z)$ to $PG(x,z)$. Define
$$
      U(x,y)=P_x\mathbb E_z \mu(x,y,z)PG(x,z),\qquad
      V(x,z)=P_x\mathbb E_y \mu(x,y,z)PF(x,y).
$$
The notation $P_x$ applies to the whole expectation. Both functions take values in $[0,1]$. The left side of (4) is precisely $\mathbb E_{x,y,z}U(x,y)V(x,z)H(y,z)$.

Put $\tau=\delta/8$. The total $\mu$-mass with $PG<\tau$ is $\mathbb E G1_{PG<\tau}=\mathbb E PG1_{PG<\tau}\le\tau$ and similarly for $PF$. Also the mass with $PG\ge\tau$ and $U<\tau^2$ is at most
$$
       \tau^{-1}\mathbb E\mu PG\,1_{U<\tau^2}
                      =\tau^{-1}\mathbb E U1_{U<\tau^2}\le\tau,
$$
by measurability on the classes in $x$. Interchange $F,G$ for $V$. At least $\delta/2$ of the original mass therefore has $U,V\ge\tau^2$. The support graph of these two thresholds and $H$ has at least $\delta n^2/2$ edge-disjoint triangles. Triangle removal gives a positive lower bound for its triangle density, so multiplying by $\tau^4$ proves (4).

## 4. Finding a common class scale

Start with the trivial partition. For each current partition of size $k$, refine to a partition with projection $P'$ satisfying
$$
  \|F-P'F\|_{\rm op},\ \|G-P'G\|_{\rm op}\le c_0/(8k).
$$
The size is bounded in terms of $k,c_0$. Here are details. A unit-bounded real matrix of operator norm $>\eta$ has a rectangle integral in absolute value $\ge\eta^3/4$. Unit singular vectors for its top singular value are bounded pointwise by $1/\eta$ on both sides by the singular equations. Rescale them to the unit interval in absolute value and decompose each as an integral of differences of two indicators. Splitting the $x$ partition by the first side of this rectangle increases $\|P'F\|_2^2$ or $\|P'G\|_2^2$ by at least $(\eta^3/4)^2$, by orthogonality and Cauchy. The residual matrices are bounded by one. The total energy is at most two.

Iterate this refinement until
$$
               \|P'F-PF\|_2^2+\|P'G-PG\|_2^2\le c_0^2/128 .
$$
There is such a consecutive pair in boundedly many steps by the energy bound. Now (3) gives a total change at most $c_0/4$ from the operator errors and $c_0/8$ from the energy differences. Thus $L_{\mathcal P}(F,G)\ge c_0/2$. The contribution from classes of mass less than $c_0/(4k)$ is at most $c_0/4$ since each contributes at most its mass. Removing the class kernel on the rest costs a factor at most $4k/c_0$, proving (1) with $c_\delta=c_0^2/(16k_{\max})$.

## 5. The same branch type on four tags

Apply the common-tag comparison of [tag profiles §§1–2](tag-profiles.md) to two slots at the same new name. The three factors of (1) are all between slots. Thus the number of ordered pairs in (1) with the **same tag**, in counting units, equals
$$
                         \frac{n^4}{J} L+o(n^3).
$$
Apart from $O(n^2)$ repetitions they are disjoint by properness. The three intervening records use three different further names. If any two used the same name they would complete a two-name four-cycle with the branches. Hence the five records have four names, with the branch name repeated.

The incidence graph on the six displayed meetings has rank two and minimum degree two. By [tag four §§5–6](tag-four.md) it is the entire core of the only component with rank at least two on those four names. The ordered pair is recovered by the prescribed cyclic direction of the axis tests. Reversing the ordered pair would require the other three intermediate records as well, impossible in that component. Thus there are $\Omega_{\delta,R}(n^3)$ **different unordered four-name sets** carrying these five-record cores. They are distinct from the four-record codes and from the five-record codes with two branch points in [tag five](tag-five.md).

In incidence-edge lengths the three paths between the two branch records here have lengths $4,4,4$. A seven-point witness uses lengths $2,4,4$ between branch records. The remaining shortening is a real constraint. In (1) the two branch records are disjoint and can have the same tag. In a witness the two branch records intersect and must have different tags. No positive lower bound on witness counts follows from (1).

## 6. Elementary removal input for (4)

Here is a self-contained version of the ordinary triangle argument needed in §3. Given three bipartite graphs on parts of equal size $n$ and $\lambda n^2$ edge-disjoint triangles, fix $\eta=\lambda/40$. Partition each part, starting trivially, and weight a pair of cells by the product of their relative sizes. Call a pair regular if subsets of relative sizes at least $\eta$ on its two sides change its edge density by at most $\eta$. Whenever the total weight of irregular pairs exceeds $\eta$ on the three boards combined, split simultaneously on one witnessing pair of subsets per irregular pair. The sum of the three squared norms of the cell-average projections increases by at least $\eta^5$. Indeed the variance increment on each such pair is at least $\eta^2$ times the squared discrepancy. This energy is at most three and each round with at most $k$ cells per part gives at most $k2^{2k}$ cells per part. Hence the final number is bounded by $k_0(\lambda)$.

Remove all edges in irregular pairs, all edges in pairs of density less than $2\eta$, and edges incident to a cell of mass less than $\eta/k_0$. This removes at most $(1+6+6)\eta n^2$ edges. Some original triangle remains. In its three cells all but at most $2\eta$ of the first cell have neighbourhood fractions at least $\eta$ in both other cells, by regularity. Between those two neighbourhoods the density is at least $\eta$. The original triangle density is at least $(1-2\eta)\eta^3(\eta/k_0)^3$. This proves the input used in §3. It also supplies the positive loose-triangle count for [tag five §2](tag-five.md) by subtracting at most $n^2$ original triangles.

## 7. The random-density lower bound is false

There are partial Latin tables with density tending to $d=1/2$ and
$$
                       L\longrightarrow (99981/100000)d^5.       \tag{5}
$$
This compares with (1), including its normalization. By tensor powers one can make $L/d^5$ arbitrarily small at suitably small fixed densities.

Here is an order-eight full Latin rule. Its three inputs have one main sign each and two auxiliary signs, one facing each of the other axes. In multiplicative signs take
$$
                X=(x,b,c),\qquad Y=(y,d_1,e),\qquad
                Z=(z,f,g)=(bd_1,cy,ex).
$$
Any two inputs determine the third. In a uniform entry the main signs $x,y,z$ are independent uniform, and conditional on them the three facing pairs $(b,d_1),(c,f),(e,g)$ are independent uniform subject to products $z,y,x$. For two independent entries the three crossed completions of §1 have **independent uniform missing signs conditional on both triples of main signs**. Each uses one different facing pair from each record, via products $bd'_1,eg',cf'$ respectively.

Take the direct product with any full Latin table of growing order. Keep each entry independently with probability $d W(x,y,z)$, where
$$
                  W=1-a(xy+yz+zx)+txyz,\qquad
                           a=1/10,\quad t=7/10 .
$$
These probabilities are in $[0,1]$ and average $d$. In (1), record pairs sharing a coordinate cost $O(1/n)$ and all other descriptions involve five different entries. Thus the expected count in the normalization of (1) is, up to $O(1/n)$,
$$
 d^5\,\mathbb E W(x,y,z) W(x',y',z')
             (1-a xy')(1-a yz')(1-a zx')
                       =d^5(1+3a^4-a^3t^2).
$$
The three pair terms each use two coefficients $-a$ from the two densities. The last term uses the two coefficients $t$. This yields (5). Density and the count concentrate by bounded differences. A given entry as one of the two branches belongs to $O(n^2)$ ordered descriptions. As an intervening record it specifies a coordinate on each branch, again leaving $O(n^2)$ possibilities. The influence on the normalized count is $O(n^{-2})$. Finally both the density and $L$ multiply exactly on direct products, giving the last assertion of the first paragraph. This refutes the proposed value $d^5$ even with an arbitrarily small uniform multiplicative constant across densities. It leaves open a polynomial bound with a larger exponent.
