# Arbitrary prescribed values three steps apart

[PROOF, provisional hand proof] This extends [rooted layers](rooted-layers.md) in two ways. It allows certain paths of length three. It also bounds the loads at every subtuple of every list, including assignments chosen after seeing the table. The application in [missing triples](missing-triples.md) needs both improvements.

## 1. Statement

Use an arbitrary partial Latin input $T$ on three sides of sizes between $\delta n$ and $n$, minimum degree at least $\delta n$, with $\delta>0$ fixed. As before one can trim a bounded number of points on each part first, to enforce a fixed divisibility and with negligible degree loss. Fix any finite list of finite linear tripartite systems $H$ with roots $R$ and remaining vertices $U$. For each system require the following.

1. There is no loose triangle.
2. Paths between distinct roots use at least three entries. If the roots are on the same part, they use at least four.
3. For $S\subseteq U$ let $e(S)$ count all entries in $S\cup R$ and put $a(S)=|S|-e(S)$. Require $a(S)>0$ for every nonempty $S$.

Write $u=|U|$, $e=e(U)$, $d=u-e$. We may ignore empty patterns. A path is measured by the number of entry nodes in the incidence graph path. Define
$$
             k(S)=\min_{S\subseteq L\subseteq U}a(L).
$$
Thus $k(\varnothing)=0$ and $1\le k(S)\le d$ for nonempty $S$.

There is a substitution of constant size factor depending only on the list. It consists of a fixed number of layers, each a disjoint union of copies of $T$ covering the three enlarged parts. The result is partial Latin. Every loose triangle and every four-set on at most seven physical points lies in one copy. Their counts are multiplied by the number of copies, including separate counts by part-preserving isomorphism type.

For **every** part-preserving assignment of distinct roots to distinct vertices of the result, there is a list of at least $c n^d$ injective realizations, each using a different layer at every entry. In the list at these roots, for every nonempty $S\subseteq U$ and every fixed assignment at $S$, the number extending it is at most
$$
                              n^{d-k(S)}.                         \tag{1}
$$
In particular there are $\Omega(n)$ realizations disjoint outside the roots. These requirements hold simultaneously. No induced-copy conclusion is intended. For varying $\delta=n^{-o(1)}$ one can take $c\ge c_0\delta^{C}$ with positive constants depending on the list alone.

## 2. A small digit with variable steps

Take a separate bundle for each entry of each pattern, padding to $b\ge4$ bundles. Use a digit in $\mathbb Z/9$ for every triple of bundles, active precisely there. The three digits on a slot in physical part order are constrained to
$$
                           (v,v+s,v+2s).                          \tag{2}
$$
In each bundle take **all** layers obtained by independently choosing one permitted step at every active digit. Every step belongs to $D=\{0,1,3,4\}$, which has no nonconstant three-term progression modulo nine. The choices at the three bundles of one digit have empty triple intersection.

In detail, if all three slots belong to a pattern and they connect two roots, their incidence graph is a tree consisting of a chain with three slots and the remaining leaves. The roots are in the outer slots and are on different axes. There are exactly two of them in the component. These statements follow from conditions 1 and 2, using linearity. On the route between the roots the total change in (2) is
$$
                             \alpha s+\beta t+\gamma w .
$$
Each coefficient is the difference of the outgoing and incoming axis indices in $\{0,1,2\}$. In particular they belong to $\{\pm1,\pm2\}$ and their sum is in the same set. Up to permutation and common sign they are $(1,-1,1),(1,-1,2),(1,2,-2)$ or $(2,-2,2)$. The last is twice the first and two is a unit.

After permuting to the indicated order, allow the respective steps
$$
                  A=\{0,1,3\},\quad B=\{0,4\},\quad C=\{1,3,4\}.
$$
Each of $A-B+C,\ A-B+2C,\ A+2B-2C$ is the whole group, by direct addition. This realizes **every** prescribed digit difference. It would be impossible for the coefficients $(1,1,-2)$ at difference zero under the no-progression rule. At all other digits take just the three different singleton steps $0,1,3$ in some order. Finally use one additional digit per pair of bundles active only there, with steps $0,1$ respectively. This last protection is important since $A,B,C$ overlap.

For any layer pair in different bundles the pair digit separates them. Within a bundle some coordinate has different steps for any two different layers. Any three slots in distinct bundles have a joint digit on which their steps cannot all agree. For slots from two bundles use the pair digit. For different layers within just one bundle use a digit where two steps differ. Thus at a suitable common digit any proposed mixed triangle would force a nonconstant progression, since two successive differences in the part order must add to the full difference. Linear intersections between layers follow from pair separation and invertibility of $1,2$. Copies within a layer are disjoint. The four-set assertion now follows by [eight layers §5](eight-layers.md), which uses only linearity and confinement of loose triangles.

At any prescribed roots solve separately at each digit. When a component joins two roots, select steps by the sumsets above and propagate from one root. Otherwise every component of active slots is a tree with at most one root. Propagate from the root or any initial value. This includes digits involving bundles from other patterns, where at most two of the current slots participate. Every choice extends to a genuine layer at each slot since the layer variants run over a Cartesian product. This last quantifier allows the chosen layers to depend on the root packets.

## 3. Packet sizes

There are $D_0=\binom b3+\binom b2$ digits and $h=\binom{b-1}2+b-1$ active in each layer. Take $J$ free tags, more than the maximum number of vertices of any one pattern. Use size multiplier $9^h$ and trim to divisibility by $P=J9^{D_0-h}$. Each part of original size $a$ gives packets of size $a/P$ indexed by the digits and tag. In one layer the active digits give $9^h$ triples of blocks, one per vector of initial values in (2). Every block has $P$ packets, and the blocks partition each part. Put one copy of $T$ on each triple of blocks.

As in [eight layers §5](eight-layers.md), split each part of each copy into its packets so each restriction to a triple of packets has minimum degree at least $\xi n$ for $\xi=\delta/(4P^2)$, with $\delta$ from before bounded trimming. For a fixed vertex the other two parts independently split its matching and a transposition changes the count in one packet pair by at most two. The simultaneous assertion follows by permutation concentration since $\delta^2 n=n^{1-o(1)}$. Fix the splits. The only remaining randomness is an independent permutation of the vertices of each packet for each incident layer.

For a prescribed root assignment use §2 and assign different free tags to all nonroots, avoiding the root tags. One can fix these choices before the random permutations. At each slot the chosen packets now have a restricted Latin table of minimum degree $\xi n$, and the incidence permutations are independent because all slots have different layers. We condition on all the permutation images used by the roots. All nonroot incidences are still independently uniform permutations. The next argument is uniform in the conditioning.

## 4. Simultaneous clipping by an optimization

Let $Z$ count all successful assignments in these packets, $M=\mathbb E Z$ conditionally. For a slot with a root the other two images are uniform on the two packets, and there are at least $\xi n$ matching pairs. For a slot with no root there are at least $\xi^2 n^2$ choices of triple. In both cases the success probability for any fixed assignment is between $\xi^2/n$ and $1/(\xi n)$. Thus
$$
              \xi^{u+2e} n^d\le M\le \xi^{-e} n^d .             \tag{3}
$$

For nonempty $S\subseteq U$ let $Z_{S,\alpha}$ count extensions of an assignment $\alpha$ to $S$. We have
$$
 \mathbb E\sum_\alpha Z_{S,\alpha}^2\le C_H\xi^{-C_H}n^{2d-k(S)} . \tag{4}
$$
Indeed, split the pairs by their exact agreement set $L\supseteq S$. There are at most $n^{2u-|L|}$ ordered pairs of this kind. Expose all images of the first assignment. For each slot not fully shared at least one new image is drawn without replacement, with probability at most $1/(\xi n-1)$ of completing an entry after the other images in that slot are exposed. These bounds multiply over slots. The exponent is $2u-|L|-2e+e(L)=2d-a(L)$, proving (4). The diagonal pairs are included.

Let $F$ be the **maximum** number that can be kept subject to (1). To lower bound its mean, retain successes independently with probability $\rho$ and for each constraint drop the excess over its capacity $L_S=n^{d-k(S)}$. For a retained count $t$ the excess is at most $t(t-1)/L_S$. Deletions for earlier constraints can only reduce the required later deletions. By (3) and (4),
$$
               \mathbb E F\ge \rho M-C'_H\rho^2\xi^{-C'_H} n^d
                                 \ge c_1 \xi^{C_1} n^d
$$
for a suitable $\rho$ equal to a small constant times a fixed power of $\xi$.

A transposition of a nonroot incidence permutation can destroy at most $2n^{d-1}$ members of an optimal family. Use the singleton constraints at its two arguments and $k(\{v\})\ge1$. The rest remain feasible, and interchanging the two states gives the same bound on the absolute change in $F$. Expose at most $3en$ permutation images, coupling any two possible next values by that transposition in the remaining uniform permutation. Bounded martingale differences give
$$
           \Pr(F< c_1\xi^{C_1}n^d/2)\le
                    \exp(-c_2\xi^{2C_1}n).
$$
This suffices simultaneously at the polynomial number of physical root assignments. Greedy choice using the singleton bounds gives the assertion about disjointness. No independence between different root assignments was invoked. In particular the proof does not need multiple trials with new tags.

## 5. Scope

This schedule has large fixed constants. One can include the [split cube](eight-layers.md) with its sharper loads as shown in [missing triples](missing-triples.md). The [prediction alternative](layer-predictions.md) at fixed $\delta$ also applies since every digit is inactive somewhere, each packet has independent permutations from at least three layers and the allowed packet triples still form a connected incidence system. The argument for [closed counts](layer-counts.md) applies with the new size and copy factors. No statement about all dense restrictions is made.

A distance-two path between different parts could be requested at the endpoints of an actual entry. Two distinct layers on that path would then force a mixed loose triangle, so the distance requirement cannot just be removed. A three-slot path between same-part roots with identical digit vectors would close a triangle at the separating digit. This second obstruction concerns the schedule, not all possible constructions.
