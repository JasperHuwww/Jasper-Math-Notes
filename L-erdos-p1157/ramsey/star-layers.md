# Sharp degree versus deficit at every size

[PROOF, provisional, high priority independent review] This completes the sharpness question left by [depth arrows §7](depth-arrows.md). In particular it handles the bounded-deficit regime at $r=t+1$ and $2\le t\le5$. All constants may depend on $t,r$. These are single-component constructions.

## 1. Statement

Use the notation of [general depth](general-depth.md) and [finite gap](depth-gap.md). Put
$$
      R=\ell(B-1),\qquad \gamma=\max(0,\log_g\rho),\qquad
      \sigma=\frac{\log(R/\rho)}{\log(g/\rho)}.
$$
Here $0<\rho<N<R<g$, $R>1$ and $\rho\ne1$. Write $\Delta=Lm-2A$ for a tight component on $m$ blocks with $A$ member angles, and $d_{\max}(K)$ for the maximum number of member angles incident with one block. The universal bounds are
$$
         \Delta\gtrsim m^\gamma,\qquad
         d_{\max}(K)\lesssim m^\sigma\Delta^{1-\sigma}.              \tag{1}
$$
For **every** integer $m\ge2$ and real $m^\gamma\le x\le m$ there exists a tight component on exactly $m$ blocks with
$$
           \Delta\asymp x,\qquad d_{\max}(K)\asymp m^\sigma x^{1-\sigma}.    \tag{2}
$$
The constants are uniform in $m,x$. This describes the joint orders of magnitude, with no assertion about exact leading constants or exact admissible deficit values. We use (1) from finite gap and depth arrows (8). It suffices to attain the upper order for the deficit and the lower order for the degree.

## 2. Parents of adjacent blocks

Work in the full construction through finitely many depths, with layers $V_i$ and a seed block $E$. Use only member angles. In each layer take the graph of its internal angles and call this adjacency. Write $\mathcal P(X)$ for the set of blocks of depth $i-1$ introducing a point of the mark of $X\in V_i$ for $i\ge2$. The set has one or two elements. If there are two, they are adjacent. Indeed at the later time the earlier fresh point can only come from the appended projected edge of the earlier parent, by general depth §§2,6.

**Horizontal rule.** If $X,Y\in V_i$ are adjacent, $i\ge2$, then
$$
       \mathcal P(X)\cap\mathcal P(Y)\ne\varnothing,\qquad
       \mathcal P(X)\cup\mathcal P(Y)\text{ is a clique of size at most two}. \tag{3}
$$
The two marks intersect in $t-1$ points, since fresh points in a layer are private within it. Their union $W$ has size $t+1$ and has a $t$-face owner by the last introduction in $W$, by the owner rule of general depth §2. An owner that early can contain points born at depth $i-1$ from at most one block of that depth, and misses only one point of $W$. This bounds the number of parents by two. With disjoint parent sets each mark would contain depth-$(i-1)$ points only in its one position off the other mark, and both such positions would be at that depth. The early owner would have to own one of the two marks, contradicting packing. For the clique assertion, if there are two parents then some mark has both by the first assertion. Apply the preceding observation.

**Lower neighbours.** Every member neighbour of $X$ at a smaller depth is either a parent, or a member neighbour of a parent. To see it choose the latest parent $G$ in a depth order. At a near mark the lower-depth possibilities besides $G$ are owners of a face of the form $(T_G\setminus\{p\})\cup\{y\}$ with $y$ in the projection at $G$. Such an owner makes a member angle with $G$ at this same outside point. At a far mark the possible lower neighbour supplies the projected edge at $G$. These are exactly the earlier-depth cases of general depth §3. A parent need not itself be a member neighbour at a far mark.

For a set of vertices in one layer write $\mathcal P$ of the set for the union of their parent sets. By (3) the parents of a clique form a clique, by considering each pair of parent vertices. Repeated parent images of a pair of adjacent or identical vertices thus remain cliques. This assertion uses pairwise adjacency only, without requiring that a whole clique have a common parent.

## 3. A buffer of radius one

Let $Z_i$ be the neighbours of $E$ in $V_i$ and $C_i$ their closed neighbourhood in the internal graph on $V_i$. Then
$$
                        |C_i|\asymp |Z_i|=s(B-1)R^{i-1}.            \tag{4}
$$
The equality is the full degree count of depth arrows §7. The internal degrees are uniformly bounded by putting a given block last in its own depth and applying finite gap §2. Each block of $Z_i$ for $i\ge2$ has a unique parent, itself in $Z_{i-1}$, since its mark has only one point outside $E$ and that point is acquired at birth in the projection at $E$.

A block at distance at most two from $Z_i$ has **all** its parents in $C_{i-1}$ for $i\ge2$. Indeed take a walk $A,B',D$ from $Z_i$ of length two allowing stationary steps. The first pair shares the unique parent of $A$ by (3), a member of $Z_{i-1}$. Every parent of $D$ is equal or adjacent to this parent by (3) for $B',D$.

For $U\subseteq V_j$ write
$$
            F(U)=\{X\in V_{j+1}:\mathcal P(X)\subseteq U\}.
$$
Iterate in consecutive layers. Fix integers $d,b\ge1$. Keep the seed and
$$
       S_i=V_i\ (1\le i\le d),\qquad
       S_{d+a}=F^d(C_a)\ (1\le a\le b).                              \tag{5}
$$
All $Z_i$ are kept by the unique parent property.

We verify that **all parents and all earlier member neighbours of every kept block are kept**. Proceed by layers. For $X\in S_{d+a}$ and $a\ge2$, let $G$ be a parent. For $Y=G$ or any internal neighbour of $G$ in $V_{d+a-1}$, take $d-1$ parent steps from the pair $\{Y,G\}$. The resulting vertices form a clique in $V_a$ containing an ancestor of $X$ in $C_a$. Thus the ancestors of $Y$ there are at distance at most two from $Z_a$. One more step puts them all in $C_{a-1}$, proving $Y\in S_{d+a-1}$. When $a=1$ the preceding layer is full. By the lower-neighbour rule every remaining earlier neighbour is a strictly earlier neighbour of a retained parent, hence retained by induction.

Consequently these choices are closed under dependencies. Place the selected blocks first after the seed in a topological order, which is possible because every use of a nonseed point retains its introducer. For the last assertion, immediate parents alone do not automatically include introducers of older points in a mark. At a near mark the older points belong to $G$ or to the earlier member neighbour supplying the projected point. At a far mark they belong to the supplying neighbour. Any such neighbour, if in the depth of $G$, was retained by the argument for $Y$, and otherwise by induction at $G$. Their own dependencies have already been retained. This proves the claimed order property. By nonmerger the resulting prefix is a tight spanning component with all its induced member angles. Its angle increments are exactly $a_i(S_i)$ computed in the full construction, by retention of the earlier neighbours. The same holds after restricting the last layer to any subset.


## 4. Counting and exact truncation

For every $U\subseteq V_j$, put $U$ first in its layer. Then $F(U)$ consists of exactly the full groups whose last time is in $U$. The boundary identity of [finite gap (6)](depth-gap.md) gives
$$
   \binom{|F(U)|}{a_{j+1}(F(U))}
     =\mathcal T\binom{|U|}{a_j(U)},\qquad
   \Delta_{j+1}(F(U))=\rho\Delta_j(U).
$$
All counts here are in the full construction. We can choose the order separately for each application. The matrix $\mathcal T$ is positive with top eigenvalue $g$ and a positive left eigenvector. Since $0\le a_j(U)\le D|U|$, taking the scalar product with that eigenvector gives $|F^d(U)|\asymp g^d|U|$ uniformly, without multiplying comparison constants at consecutive steps.

For the layers (5) the size through $d+b$ therefore satisfies $m(d,b)\asymp g^d R^b$, also at $b=0$ by full growth. The total deficit through $d+b$ satisfies
$$
          \Delta(d,b)\lesssim 1+\rho^d+\rho^d R^b.                   \tag{6}
$$
Indeed the initial complete layer deficits are geometric and $\rho\ne1$, and the subsequent ones are at most $L\rho^d |C_a|$. Sum (4).

The same upper bound holds after cutting the final layer at **any prescribed cardinality**, with a suitable order. Begin with any ordering of $C_b$ first in $V_b$. At each of the next $d$ levels order by last introduction time. The successive expansions are prefixes. A prefix of the last expansion consists of the full expansion of a prefix at the preceding level plus at most one incomplete time. The latter adds at most $LK_0$ to its deficit, with $K_0$ from depth arrows §2. Repeating gives the upper bound
$$
               L\rho^d |C_b|+LK_0\sum_{j=0}^{d-1}\rho^j
$$
for that last layer, sufficient for (6). This order only selects the last subset. The actual preceding retained layers remain as in (5), which suffices by §3. Every neighbour through depth $d+b-1$ survives, so the degree at $E$ remains at least a constant times $R^{d+b}$.

## 5. Choosing the two lengths

It suffices to treat large $m$. Let
$$
               d_*=\log_{g/\rho}(m/x).
$$
Then $0\le d_*\le\log_g m$ by $x\ge m^\gamma$. Choose $d=\max(1,\lfloor d_*\rfloor-c)$ for a fixed sufficiently large integer $c$. The full size through $d$ is less than $m$, since it is $O(g^d)$ and in the case $d=1$ it is constant. Take the least $b\ge1$ with $m(d,b)\ge m$ and truncate the last layer to reach $m$. The lower bound on $m(d,b-1)$ and upper bound on $m(d,b)$ give $m\asymp g^d R^b$. Since $d=d_*+O(1)$,
$$
            \rho^d R^b\asymp x,\qquad
            R^{d+b}\asymp m(R/g)^d\asymp m^\sigma x^{1-\sigma}.
$$
Equations (6) and (1) now give (2). The bounded initial values of $m$ are covered by increasing the constants and taking full-growth prefixes.

## 6. Checks and limits

[DATA] [Checker](check_star_layers.py). On seven full systems the checks included 76,451 adjacent pairs within layers, 31,564 lower neighbours outside the parent set, 9,883 tests of the radius contraction and 84 full boundary counts. Of 25 combined families, 12 were proper restrictions, with 267,557 induced member angles over all 25. Another 125 last-layer truncations and 277 prefix identities passed. An initial assertion that every parent was an earlier neighbour failed at $(t,s)=(3,2)$. The far case separates these requirements. The revised tests count 6,812 parent incidences outside the lower neighbours, and test the required inclusions separately. The tests are finite diagnostics. In particular (2) gives no positive-density packing construction or global extremizer.

