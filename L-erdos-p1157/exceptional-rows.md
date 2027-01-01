# Exceptional rows at distance ten

[PROOF, provisional hand proof] The bounds of [eight-ten](eight-ten.md) are sharp up to absolute factors for partial Latin tables at a fixed positive degree floor. Here $K=\mathcal N/n^4$ includes the repeated-coordinate families. These examples do not assert freeness.

## 1. Parameters

Take integers $m,l\ge2$ and $N=ml$. There is a partial Latin table on parts of sizes between $cN$ and $3N$ with all degrees at least $cN$, satisfying
$$
          K=\Theta(1+m/l^2),\qquad P_8\ge c m .                    \tag{1}
$$
The constants are absolute. We use $n$ equal to the largest actual part. Thus $m=l^2$ gives $P_8=\Omega(n^{2/3})$ even at $K=O(1)$. For $m\ge l^2$ this gives $P_8=\Theta((Kn^2)^{1/3})$ throughout the corresponding range. The lower bound for $K$ follows from [eight-ten (1)](eight-ten.md) and the trivial lower bound from the shadow rectangles. We prove the upper bound and the separation together.

## 2. Layout

Write $U=[l]\times\mathbb Z_m$ with elements $(v,j)$, and $W=[N]$. The two axes on which rectangles are drawn are
$$
                 Y=U_0\sqcup W_1,\qquad Z=W_0\sqcup U_1,
$$
using copies. Use the same auxiliary board on $U_0\times W_0$ and, transposed, on $W_1\times U_1$, with **disjoint** output alphabets. Its output at $((v,j),w)$ is
$$
                \big(j+f(v,w),\,g(v,j,w)\big)
                        \ \in\ \mathbb Z_m\times[l].              \tag{2}
$$
Keep only some cells to ensure the Latin condition. Leave $W_1\times W_0$ empty. On $U_0\times U_1$ put a third disjoint alphabet $S=\mathbb Z_m$ and take
$$
                  ((v,j),(v,k))\longmapsto j-k.                   \tag{3}
$$
This block is already partial Latin. Disjoint output alphabets ensure linearity across blocks.

Every rectangle meeting (3) lies entirely in it, or has one whole side in (3) and the parallel side in exactly one of the other blocks. Indeed both input blocks at a given occupied corner are read from its output. For a rectangle rooted at an output in (3), the other three output types force that fourth type since the two adjacent ones give the required row and column blocks. Inside (3) use the alternating sum identity. In a mixed rectangle the two positions of (3) share a coordinate, so their two nonshared $U$ coordinates have the same $v$. The difference of their tag readings $j$ is read from the two first components on the parallel side by (2). The sign for (3) is fixed by the side in use. Thus **any** three outputs determine the missing one when the latter belongs to $S$, even against a comparison rectangle with unknown fourth type. This includes repetitions. By eight-ten §2 the retained members of $S$ are pairwise at distance greater than eight.

## 3. Random partial Latin board

Sample $f(v,w)$ and $g(v,j,w)$ independently and uniformly on their respective alphabets for all the arguments, using the same sample on the two copies. Delete any cell of (2) having a duplicate in its row or column. At a fixed cell the probability of survival is
$$
                (1-1/N)^{N-1}(1-1/l)^{l-1}\ge 1/16 .
$$
Condition on its output. Along its $U$ row all other $W$ entries are independent uniform outputs. In its $W$ column, at each other $v'$ exactly one $j'$ competes on the first component and that cell matches the second with probability $1/l$. These tests use disjoint variables from the other $W$ entries. Thus the probability of retaining at least $N^2/32$ cells in the auxiliary board is at least $1/32$.

We bound the expected number of pairs of rectangles with identical ordered output words. All upper bounds below are in units of counts. In any fixed Latin outcome, all pairs sharing a physical $Y$ or $Z$ vertex contribute $O(N^4)$. Given the first rectangle, the position of one known input vertex and the four outputs force the second by propagation. Two choices of position on each side suffice, regardless of which vertices coincide. Nonsimple rectangles also cost $O(N^4)$ since there are $O(N^3)$ of them, with $O(N)$ possible partners per word. For the other pairs we may drop deletion tests to bound the probability of the required output agreements.

* Inside a single copy of (2) the four used $W$ coordinates are distinct by disjointness and simplicity. The second components agree with probability $l^{-4}$. For the first components, unless **both** rectangles repeat their own $v$ coordinate, the probability is $m^{-4}$ by exposing the side with independent shifts last. In the exceptional case the two $j$ differences must agree. There are at most $l^2 m^3 N^4$ assignments meeting this requirement, and the two remaining first-component conditions have probability $m^{-2}$. The resulting bound is
$$
                   N^8 l^{-4}m^{-4}+l^2 m^3 N^4 m^{-2}l^{-4}
                                   =N^4(1+m/l^2).
$$
* For a mixed rectangle with fixed layout and two prescribed consecutive $S$ outputs there are at most $N^2$ choices. Choose the shared $U$ input and the parallel $W$ input. In the comparison pair the two $W$ inputs are distinct. Matching the two first components costs probability at most $1/m$ and the two independent second components cost $1/l^2$. Thus the bound per layout is $m^2 N^4/(ml^2)$.
* Entirely inside (3) there are at most $l m^4$ rectangles, and each has at most $N$ partners by one input and propagation. This costs $N^4 m/l^2$.

The output types force the same layout in both rectangles. Linearity of expectation does not require independence between copies. Summing and applying Markov with enough slack gives a choice satisfying both the size requirement and $\mathcal N=O(N^4(1+m/l^2))$.

## 4. Minimum degrees

In the chosen auxiliary partial table successively discard vertices of current degree below $N/192$ on any of its three axes. At most $N^2/64$ entries are lost, so at least $N^2/64$ remain. Keep the two identical copies of this restriction. Let $U'$ be its remaining $U$ part. For $h\in S$ the degree retained in (3) is
$$
               d_h=\#\{(v,j)\in U':(v,j-h)\in U'\}.
$$
Hence $\sum_h d_h\ge |U'|^2/l\ge mN/64^2$. Keep only $h$ with $d_h\ge N/(2\cdot64^2)$. There are at least $m/(2\cdot64^2)$ of them since $d_h\le N$. All other vertices already have the required degree in one of the two main blocks. Deletion preserves separation and can only reduce the unnormalized count. This proves (1).

For $l\to\infty$ with $m\ge l^2$ the packing bound alone does not determine the fraction of all exceptional pairs at distance ten. By [eight-ten §5](eight-ten.md) there are $\Omega(m^2/K)$ such pairs. Greedily matching edges of distance at most ten within this set pairs all but $O(K)$ vertices at exactly ten.

## 5. The other scale

The product example of [eight fans §5](eight-fans.md) gives $P_{10}=\Omega(K)$ by choosing one endpoint per addition-coordinate value. Indeed **all** relations preserve this value by the projection to the addition group, so distinct values have infinite distance. To ensure the degree floor, first prune the prime-order factor at a sufficiently small fixed degree threshold as in §4 and discard isolated vertices. The ordinary count cannot increase, and all addition-coordinate values still occur. With group factor of order $M$ and prime factor of order $l$ one has $K=\Theta(M)$ by multiplication or by the upper bound in eight-ten. Thus the second order in (1) of eight-ten is sharp separately.
