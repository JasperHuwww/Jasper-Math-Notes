# Exact colouring with simultaneous linear tests

[PROOF, provisional hand proof] The applications use scale $n$ for a degree, $n^2$ for a colour class and $n^3$ for the ground set. All tests are fixed before the choice of colouring. We give first a direct bounded-degree proof with no small-codegree condition. A sharper hypergraph version follows below.

## 1. Graph bound

Let $G$ have $O(n^3)$ vertices and maximum degree $D=O(n)$. Let $J=\Theta(n)$ and $J\ge D+\epsilon n$ for fixed $\epsilon>0$. Given $\exp(o(n^2))$ functions $\phi:V(G)\to[-1,1]$, there exists a proper colouring by $[J]$ such that
$$
   \max_{j,\phi}\left|\sum_{v:\,c(v)=j}\phi(v)
                   -J^{-1}\sum_{v}\phi(v)\right|=o(n^2).            \tag{1}
$$
In particular all vertices receive colours. One may take $\epsilon\downarrow0$ sufficiently slowly when $D=\Theta(n)$.

Partition into a bounded number $b$ of blocks with internal maximum degree at most $q/4$, $q=\epsilon n$. Minimize the number of internal edges for $b\ge 4D/q+1$ blocks. Each vertex has at most its average number of neighbours per block inside its own block by single-vertex changes. Process the blocks successively, with any fixed order inside each. At each step choose uniformly among the available colours. There are at least $q$ of them. The expectation of each sum in (1) is exact by symmetry.

To see concentration, fix a target colour $j$ and compare two possible choices at a vertex $v$ given the same preceding history. Couple later choices by a fresh common uniform permutation of colours at each vertex, taking the first available in each process. Write $a_u$ for the probability of a disagreement at $u$ and $b_u$ for the probability that exactly one choice there is $j$. For $u$ later than $v$, writing $w\prec u$ for earlier neighbours,
$$
 a_u\le 2\sum_{w\prec u}a_w/q,\qquad
 b_u\le \sum_{w\prec u} b_w/q+2\sum_{w\prec u}a_w/q^2 .           \tag{2}
$$
For (2) condition on the two pasts. The symmetric difference of available sets has size at most twice the number of earlier neighbour disagreements. The first element of their union is uniform. If $j$ is available in just one process, some neighbour has a $j$ disagreement and the conditional probability of choosing $j$ is at most $1/q$. If available in both, the first element must be in the symmetric difference and the other process must subsequently choose $j$, with conditional probability at most $1/q$.

Sum (2) in each block. The internal contribution to the first sum is at most half the same block sum, and the earlier block contribution is at most $2D/q$ times their cumulative sum. Starting with $a_v\le1$ gives $\sum a_u=O(1)$. The second recursion now gives $\sum b_u=O(b_v+1/q)$ by the same finite induction. All constants are uniform in the pasts. The two conditional expected final test sums therefore differ by $O(1)$ in general and $O(1/n)$ when neither current choice is $j$.

The exposure martingale has bounded increments and conditional variances $O(1/n)$, since the special choice has probability at most $1/q$. The total variance budget is $O(n^2)$. For clarity, if a centred increment $Z$ is bounded by $L$, its conditional exponential moment at $|\theta|\le 1/L$ is at most $\exp(2\theta^2\mathbb E[Z^2\mid{\rm past}])$ by Taylor's inequality. Iterating and taking sufficiently small fixed $\theta$ of either sign bounds the probability of an error above $\eta n^2$ by $2\exp(-c_\eta n^2)$ at each fixed $\eta>0$. A union bound and diagonalization give (1).

## 2. Application with no discrepancy hypothesis

Take **all** admissible records in [crossing six §1](crossing-six.md). Two records conflict if they share an actual entry in any roles or repeat a negative pair. An actual entry occurs in at most $3(n-1)$ records. A negative pair occurs in at most $n$, by fixing the pivot value at its reversal. Hence $D\le12n$ and we may take $J=(12+o(1))n$ from §1 directly. At each colour the [Pasch switches](crossing-switch.md) are disjoint on all pairs.

Use the catalogue tests on the four new roles pulled back along their injections. At each colour the **switched part** has (2) of [crossing switch](crossing-switch.md) with $4/(3\delta^2)$ replaced by $4n/J$, since each reference is $n/J$ times the indicator of the image of the admissible records. The test error is uniform over all colours. The same holds for any choice of roles with the corresponding numerator. No assertion about (H) on a large unswitched remainder is made here.

For a hypothetical dense free sequence the records are all of $S$, with $|S|\gg_\delta n^3$ by the ordinary triangle removal lemma applied to the three projections containing $|M|$ edge-disjoint triangles. Thus every colour supplies a positive-density switched table. One can retain only the old triples used in that colour and get exactly three quarters of its old side inside the original table. Prescribed bounded tests on the six names in (1) of [crossing six](crossing-six.md) are allowed, for example indicators of any previously specified subset of the actual entries in an indicated role.

The degree constant can always be replaced by the actual maximum conflict degree divided by $n$ with an arbitrarily small fixed additive slack. For the switch at a single occupied entry $(u,v,w)$, its three role degrees are at most the three incident pair codegrees minus one. For each of these three codegrees one may use the smaller of the degrees of the corresponding vertices. This gives another direct input to (1).

## 3. Local tests in fractional matching

We need the following refinement of [crossing catalogue §1](crossing-catalogue.md). Take any fixed uniformity $d$, polynomially many vertices, a nonnegative fractional matching $w$ with maximum pair load $\xi=o(1)$ and $d\ge2$. Allow simultaneously two scales $R=n,n^2$. At each scale prescribe $\exp(o(R))$ tests of absolute value at most one on the edges, each supported on a family $A$ of weight $O(R)$, uniformly. There is a matching giving every test its weighted sum to $o(R)$ at its own scale.

Here are details to justify the change of scale. Run the fixed-round scheme of that reference with fixed small proposal parameter $\alpha$ and $q=1-\alpha$. In a round use independent Bernoulli proposals of means $\alpha w_e$, and independent vertex coins so every vertex survives with probability $q$. Vertices hit by any proposal die. Add just the isolated proposals. Multiply surviving weights by $q^{1-d}$, then trim loads to one. For a fixed number of rounds the pair bound remains $o(1)$ and the total weight on each initial $A$ is still $O(R)$ by deterministic rescaling. In what follows condition on the past, using current weights and supports.

Write $L_v=\sum_{e\ni v}w_e$, $a_v=\sum_{e\in A:e\ni v}w_e$, and $L_{uv}=\sum_{e\supset\{u,v\}}w_e$, including $L_{vv}=L_v$. Then $a_v\le1$, $\sum a_v=O(R)$ and $\sum_u L_{uv}\le d$. Whenever toggling a vertex coin at $v$ changes a function by at most $c_v$ and toggling a proposal at $e$ by at most $\sum_{v\in e} c_v$, where $c_v=O(1)$ and $\sum_v c_v=O(R)$, the probability of deviation by $\eta R$ is at most $2\exp(-c_\eta R)$. Indeed the variance budget in the exposure argument of §1 is bounded by
$$
      \sum_v c_v^2 + \sum_e \alpha w_e d\sum_{v\in e}c_v^2=O(R).
$$
All uses are simultaneous by union bounds.

The rescaled surviving test mass before trimming has this property with $c_v=q^{1-d}a_v$. Its expectation is $q$ times its old mass plus $o(R)$ by the joint survival formula of [crossing catalogue §3](crossing-catalogue.md). For trimming, denote by $\widetilde L_v$ the rescaled untrimmed load (zero for dead vertices). Bound the cost to the test by
$$
                  q^{1-d}\sum_v a_v(\widetilde L_v-1)_+ .
$$
This has expectation $o(R)$ since conditional on survival at $v$ the rescaled load has mean $L_v+o(1)$ and variance $o(1)$ uniformly, by the pair-load estimate in that same argument. It has the stated concentration with $c_u=q^{2-2d}\sum_v a_v L_{uv}$. Hence the trimmed mass is $q$ times the initial mass of the round up to $o(R)$.

For the matching increment first expose only the proposals outside $A$. The conditional expected isolated test sum is a sum on $A$ of terms of size at most $\alpha w_e$ times indicators of no outside blocker. The same concentration holds with $c_v=\alpha a_v$. Next expose the proposals in $A$. One toggle changes the isolated sum by at most $d+1$, since affected isolated proposals other than this one are disjoint and meet the toggled edge. Now the total proposal mean is $O(R)$, giving the same exponential tail. The unconditional expectation for the round is $\alpha$ times the current test mass with absolute error at most $d\alpha^2 w(A)$, by the union bound on conflicts. Include $1_A$ in the transported tests, so over $T$ rounds the error from conflicts sums to $O_d(\alpha)w_{\rm initial}(A)+o(R)$ by the geometric series. The missing tail costs at most $q^T w_{\rm initial}(A)$. Take $\alpha$ small and then $T$ large for each accuracy, then diagonalize. This proves the refinement. In particular it uses no lower bound on the rate at which $\xi$ vanishes.

## 4. Hypergraph bound at the maximum degree

Let $\mathcal H$ have bounded uniformity $d\ge2$, $O(n^2)$ vertices, maximum degree $\Delta=O(n)$ and maximum codegree $o(n)$. Edge identities distinguish parallel edges. For $J=\Theta(n)$, $J\ge\Delta+\epsilon n$, there is a proper edge colouring by $[J]$ satisfying (1) on its edges for any $\exp(o(n^2))$ prescribed tests. If $\Delta=\Theta(n)$ one may take $J=\Delta+o(n)$. The extra reserve in the proof is needed to colour **every** edge.

Independently reserve each vertex-colour pair with a small fixed probability $u>0$ such that $J(1-u)>\Delta+\epsilon n/2$. For every edge there are at least $u^d J/2$ colours reserved at all its vertices and $(1-u)^d J+o(n)$ colours free at all of them, uniformly by concentration. Write $a=(1-u)^d$. For every test $\phi$ and colour $j$,
$$
        \sum_{e:\,j\ {\rm free\ on}\ e} \phi(e)
             =a\sum_e\phi(e)+o(n^3).                              \tag{3}
$$
Indeed at fixed colour there are $O(n^2)$ independent bits, with differences at most $\Delta$. The tails at fixed positive tolerance times $n^3$ are exponentially small on scale $n^2$.

At a fixed vertex $v$ and colour $j$, the number of incident edges free at all **other** vertices has mean $(1-u)^{d-1}\deg(v)$ and variance $o(n^2)$ uniformly, since only pairs meeting also outside $v$ can be dependent. Exponential tails in $n$ here would require more than the codegree hypothesis. Instead choose a fixed small $\gamma>0$ with
$$
             (1-u)^{d-1}\Delta+\gamma n<aJ-\gamma n
$$
and forbid $j$ at $v$ when this count exceeds $(1-u)^{d-1}\Delta+\gamma n$. The probability is $o(1)$ uniformly. For each vertex these events are independent across colours. Thus only $o(n)$ extra colours are forbidden at every vertex simultaneously by a binomial tail. To preserve (3) **also by colour**, a further choice of the reservation is needed, given next.

For each $j$ sum the positive parts of these counts minus their means minus $\gamma n/2$ over all $v$. The expectation is $o(n^3)$ by the variance bound. A change at one vertex affects the sum by at most $(d-1)\Delta$, by counting through incident edges. As for (3), this sum is $o(n^3)$ uniformly in $j$, so at each colour only $o(n^2)$ vertices have this extra prohibition. This proves that (3) remains true on the reduced free lists. Fix such a reservation.

Use a vertex for each original edge and a vertex for each vertex-colour pair. A possible assignment of a colour from the reduced free list takes the edge vertex and its $d$ vertex-colour pairs. Weight it by the reciprocal of the reduced list size, uniformly $(1+o(1))/(aJ)$. The edge vertex has load one and the other loads are at most one by the extra prohibitions. A pair involving an edge vertex has load $O(1/n)$. Two distinct vertex-colour vertices require a common colour and have joint load $o(1)$ by the codegree bound.

Apply §3. For each vertex, the test counting coloured incident edges has initial weight its degree and scale $n$. Thus the remaining uncoloured maximum degree is $o(n)$. For each colour the tests on assigned edges have scale $n^2$, and their predicted sums equal $J^{-1}\sum_e\phi(e)+o(n^2)$ by (3). The total number of uncoloured edges is $o(n^3)$. Colour them greedily using colours reserved at all their vertices. At every step at least $u^d J/2-o(n)$ options remain. Always choose a colour with the fewest assignments **in this last stage** among the options. This keeps additions to every colour at $o(n^2)$ by the total leftover bound. Reservation and the first assignment lists are disjoint at each vertex. This finishes the proof including (1).
