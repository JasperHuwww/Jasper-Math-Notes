# A spread transfer for Steiner triples

[PROOF, provisional hand proof for independent audit] The goal here is the precise input of [covered minimum (5)](covered-minimum.md), not a new threshold result. The introduction of [Jain and Pham](https://arxiv.org/pdf/2212.06109#page=2) describes the spread conclusion. We give the transfer explicitly since the binomial-host formulation of [Kang, Kelly, Kühn, Methuku and Osthus, Theorem 1.6](https://arxiv.org/pdf/2206.14472#page=4) alone would leave a logarithmic loss. We follow the strategy of their §§2.2,5, including a reserve, balancing centre counts and a final regular bipartite graph. Here we retain bounded inclusion probabilities at every stage, use one internal reserve and handle the two congruence classes with different target edge counts. We use [Keevash, Theorem 1.1 and §1.2](https://arxiv.org/pdf/2212.04397#page=2) for the final bipartite graph. No originality claim is made for spread or for this approach.

## 1. Target and composition

For $n\equiv1,3\bmod 6$ sufficiently large, put
$$
            n=3m+\delta,\qquad \delta\in\{0,1\}.
$$
We will construct a random decomposition of $K_n$ into triangles with
$$
             \Pr(F\subseteq\mathcal D)\le (C/n)^{|F|}             \tag{1}
$$
for every prescribed set $F$ of distinct triples, with a fixed constant $C$. The distribution is not asserted uniform.

Use a bounded number of phases. If conditionally on every possible history before a phase a prescribed $j$-set is contained in its output with probability at most $(C_i/n)^j$, the union has (1) with $C=\sum C_i$. Assign each prescribed triple to a phase, apply conditional expectation backwards, and sum. Removing triples from the output never increases the probability. Conditioning a phase on an event of conditional probability at least $1/2$ costs at most a factor two in its constant, including for all $j\ge1$ simultaneously. A single phase can contain arbitrarily many sequential choices if each prescribed triple determines which step must select it and joint bounds hold within a step. We will use this for matchings indexed by vertices.

## 2. Bijections subject to local exclusions

Take independent uniform bijections on several pairs of equally sized finite sets. A specification prescribes some compatible input-output pairs. A finite list of forbidden specifications consists of events $B$ of size one or two. Suppose the sum of their unconditional probabilities involving any fixed input or any fixed output, in its own bijection, is at most $\eta=1/100$. Then the probability of avoiding all of them is positive. Conditioned on avoidance, every specification $A$ of size $j$ has probability at most
$$
                         \exp(8\eta j)\Pr(A).                    \tag{2}
$$

To see this, force $A$ one pair at a time by swapping the image at the required input with the desired output. At each step the remaining permutation is uniform given all pairs forced so far, since every constrained permutation has the same number of preimages. Every event using inputs and outputs disjoint from $A$ which held before the swaps still holds. Indeed each swap changes only the forced input and the current preimage of its prescribed output. Neither is an input of a true disjoint event. Therefore the probability of avoiding any collection of these disjoint events given $A$ is at most its unconditional value. By Bayes, conditioning on their avoidance cannot raise $\Pr(A)$.

Induct on the number of forbidden events being avoided. Every further forbidden event $B$ has conditional probability at most $2\Pr(B)$. For the induction, first condition on avoiding the events disjoint from $B$, then divide by the probability of avoiding its neighbours under that conditioning. If there are neighbours, a union bound and the induction hypothesis give denominator at least $1-8\eta>1/2$. If there are none use the swap argument directly. Positivity of each successive avoidance event follows from the same bound since $\Pr(B)\le\eta$. Now for general $A$ avoid its neighbours one at a time after the disjoint events. The product of conditional avoidance probabilities is at least $\exp(-4\sum_{\rm neighbours}\Pr(B))\ge\exp(-8\eta j)$, proving (2).

In particular, on $b$ by $b$ bipartite vertices with at most $\eta b$ missing neighbours at every vertex, there is a distribution on perfect matchings with joint inclusion probabilities at most $(C/b)^j$. Forbid the individual missing pairs. Use $(b)_j\ge(b/\exp(1))^j$ for the falling factorial, by the geometric mean of the largest $j$ factors of $b!$ and the elementary factorial bound. On a nonbipartite graph of even order $2b$ the same conclusion holds if at most $\eta b$ neighbours per vertex are missing across an arbitrary fixed equipartition. We use only the cross edges in this case.

## 3. Approximate packing with spread

Here is the finite-round nibble used below. Fix $\zeta>0$. Consider a graph on at most $n$ vertices with a list of allowed triangles such that each edge belongs to $(1\pm\xi)D$ of them, $c n\le D\le n$, $c>0$ fixed. For sufficiently small fixed $\xi$ depending on $\zeta$, there is a distribution on edge-disjoint triangles leaving graph maximum degree at most $\zeta n$, with joint inclusion probabilities $(C_{c,\zeta}/n)^j$ as upper bounds.

We include details because keeping a logarithmic number of candidates per edge in a binomial sample would cost too much. Use a linear three-uniform hypergraph with the graph edges as vertices and the allowed triangles as hyperedges. Track the stars of the original graph, each a set of at most $n$ hypergraph vertices. In a round with degrees $(1\pm a)D_i$, independently mark each current hyperedge with probability $p=\theta/D_i$, where $\theta$ is a small positive constant. Output the marked hyperedges meeting no other marked one. Retire all vertices touched by any mark, including collisions, and continue on the induced hypergraph. Put $D_0=D$, $D_{i+1}=D_i\exp(-2\theta)$. Only a fixed number of rounds is used, so $D_i=\Theta(n)$.

The following estimates hold simultaneously with probability tending to one at a round, with uniform constants for $a,\theta\le1/10$.

* The surviving degrees are $D_{i+1}(1+O(a)+o(1))$. For each vertex $v$ count incident edges whose **other** endpoints were untouched. For each such pair of endpoints the number of marks to exclude is $(2\pm2a)D_i+O(1)$ by linearity. On survival of $v$ this count is its new degree.
* For a current star of size $s$, the number of untouched vertices is $s(\exp(-\theta)+O(a\theta))+o(n)$. The number covered by isolated marks is $s(\theta\exp(-3\theta)+O(a\theta))+o(n)$. For the latter, sum over vertices in the star and incident edges. An edge must be marked and all $(3\pm3a)D_i+O(1)$ other edges meeting it unmarked. In particular at most $O((\theta^2+a\theta)n)+o(n)$ vertices per star are retired without coverage.

Here are concentration details. A bounded-change function of $O(n^2)$ independent Bernoulli variables of probabilities $O(1/n)$ has tails $\exp(-\Omega(n^{1/2}))$ at deviation $n^{3/4}$ for fixed change bound. Indeed each revelation difference is $(X-p)b$ with predictable bounded $b$, and for $|t|\le1$ the conditional exponential moment is at most $\exp(C p t^2)$ by Taylor expansion. Multiply and use both signs of $t=c' n^{-1/4}$ with $c'$ small. This applies to the degree test since the other endpoints of edges through $v$ are disjoint, and to the untouched count. For isolated coverage first expose the $O(n^2)$ potential marks touching the star. The conditional expectation of coverage has bounded changes, as changing a mark affects at most itself and three isolated neighbours in either direction. Except with exponentially small probability only $O(n)$ such marks have occurred, by the binomial tail bound. Given this exposure only the $O(n^2)$ remaining variables touching one of these actual marks matter. Apply the same estimate again. A union bound over the stars and all vertices suffices.

Choose $t_0=\lceil \theta^{-1}\log(8/\zeta)\rceil$ rounds for $0<\zeta<1$. Choose $\theta$ so small that the total $O(t_0\theta^2)$ loss is below $\zeta/4$. The error $a$ stays below any prescribed positive constant through these finitely many rounds for sufficiently small $\xi$ and large $n$, by the first estimate. By taking that constant small, the total star losses and the final untouched population are together below $\zeta n$ at each star. Preassign independent coins to each candidate in every round, ignoring them if unavailable. The output lies in their union. In the union, membership events of distinct triangles are independent and each probability is at most $\sum_i\theta/D_i=O(1/n)$. Conditioning on success proves the assertion. This proof uses only a fixed degree tolerance at the start.

## 4. Cover down to one reserve

Take parts $A,B,C$ of sizes $m,m,m+\delta$. The third part always has odd size. Let $s=\lfloor\sigma m\rfloor$ with small fixed $\sigma>0$ and take $W\subset C$ of size $s$, $Y=C\setminus W$, $M=|Y|$. We first cover the edges inside $C$ except for a graph on $W$ with at most $\omega s$ missing neighbours per vertex there, for any sufficiently small fixed $\omega>0$. No cross-part edge is used. All phases have (1) with constants depending on the fixed parameters.

Choose a fixed $\alpha>0$ sufficiently small in terms of $\sigma,\omega$. Reserve $R\subset Y\times W$ with density $\alpha+o(1)$, all degrees $(\alpha+o(1))$ times the size of the opposite part, and all common-neighbour counts of distinct vertices in either part $(\alpha^2+o(1))$ times the opposite size. Independent choices and binomial tails give such a deterministic reserve. The complement between the two parts similarly has codegrees $((1-\alpha)^2+o(1))M$ on the $W$ side and the analogous estimate on the other side.

Use the graph consisting of all pairs on $Y$ and all $YW$ pairs outside $R$. Keep all its triangles of type $YYW$. Keep a list of triangles inside $Y$ of density
$$
                  p_0=1-\alpha-(1-\alpha)^2s/M
$$
with every $YY$ pair in $p_0 M+o(n)$ such triangles. This list again exists by independent sampling. The probability is in $(0,1)$ for small $\sigma,\alpha$. Thus every graph edge is in $(1-\alpha)M+o(n)$ listed triangles, using the complement codegrees at $YY$ pairs. Apply §3 with tolerance $\zeta$ so small that $\zeta n\ll\alpha^2 s$, leaving maximum degree at most $\zeta n$.

Cover each remaining $YY$ pair in a fixed order using a uniformly chosen common neighbour in $W$ along unused reserved edges. The following cap is convenient. Forbid a centre after $\omega s/8$ choices there, up to rounding. At all times only $O(\zeta n^2/(\omega s))$ vertices can be forbidden, below $\alpha^2 s/4$ by decreasing $\zeta$. At most $2\zeta n$ additional choices at the pair have already been used, so each choice has $\Omega(n)$ options. This proves the joint bound for this phase, since the base edge is specified by the triangle. The cap could also be omitted.

For each $y\in Y$ write $W_y$ for its remaining neighbours in $W$. Their number is even since the original degree inside $C$ was even and we removed triangles. The construction gives
$$
       \alpha s/2\le |W_y|\le 2\alpha s,\qquad
       |W_y\cap W_{y'}|\le2\alpha^2s\quad(y\ne y'),\qquad
       |\{y:w\in W_y\}|\le2\alpha M.                              \tag{3}
$$
Indeed at most $\zeta n$ edges off the reserve survive at any vertex, and at most $\zeta n$ reserved edges have been spent at any $y$. Take $\zeta$ sufficiently small and $n$ sufficiently large.

In a fixed order of $y$ take a perfect matching of $W_y$ on unused pairs, and add $y$ to its pairs. Use §2 on an arbitrary fixed equipartition each time. Stop with failure if the number of already used neighbours in $W_y$ at some vertex of $W_y$ exceeds $\eta\alpha s/8$. Before a stop the matching exists and has joint bound $(C/(\alpha s))^j$ with absolute $C$. Here $|W_y|/2\ge\alpha s/4$.

For a fixed forthcoming $y$ and $w\in W_y$, at most $2\alpha M$ earlier steps can use $w$. At each such step $y'$ the conditional probability of adding a neighbour in $W_y$ is at most $2C\alpha$ by (3). Count zero increments after a stop. The exponential moment at argument one of the resulting sum is at most $\exp(4(\exp(1)-1) C\alpha^2 M)$ by iterated conditioning. Take $\alpha$ so small that the exponent is below $\eta\alpha s/16$. A union bound over the tests then gives success with probability $1-o(1)$. The prescribed triples identify their step by $y$, so the bound before stopping and conditioning on success give (1) for this phase. At most $2\alpha M\le\omega s$ pairs per vertex of $W$ were spent by (3). All remaining internal pairs of $C$ are on $W$, as required.

## 5. Prepare three small leaves

Choose a small fixed $\lambda>0$ after $\sigma$. We require leaves of sizes
$$
      e_C=2z,\qquad e_A=e_B=2z+m\delta/2,\qquad
      z=\lambda s^2+O(1),\qquad 2z\equiv\binom{m+\delta}2\pmod3. \tag{4}
$$
Such an integer $z$ exists. The other sizes are integral since $m$ is even at $\delta=1$. The congruence also gives $2z+m\delta/2\equiv\binom m2\bmod3$, since the difference on the left from the latter binomial is congruent to $3m\delta/2$. Internal triangle removals preserve these congruences and the degree parity at each vertex.

After §4 use §3 in the remaining graph on $W$, also separately on the cliques $A,B$. Take tolerance $\zeta_0$ with $\zeta_0 n^2\ll\lambda s^2$, and the input tolerance $\omega$ in §4 sufficiently small for §3 at $\zeta_0$. This order of choices is possible because the earlier $\alpha,\zeta$ in §4 can be chosen last. In the graph on $W$ each edge has $(1\pm O(\omega))s+O(1)$ available triangles. There are now fewer than the required numbers of uncovered internal edges. In each of $W,A,B$ undo a uniformly selected subset of the last packing to obtain exactly the sizes (4), possible by the congruences and the fact that these last packings have order at least a constant times the square of their respective part sizes.

The resulting leaves can be required to have maximum degree at most $D=100\lambda s$. To see this in a part of size $b\in\{s,m\}$, the last packing has at least $b^2/10$ triangles, at most $b/2$ of them at any vertex. At most $\lambda s^2$ triangles are undone per part for large $n$. The expected number undone at a vertex is at most $5\lambda s^2/b$. A hypergeometric tail or the union bound on prescribed subsets of $\lceil 40\lambda s\rceil$ of its triangles gives exponentially small failure probability. Some choice works uniformly, and undoing triangles only deletes them from the packing. Denote the three leaves by $L_i$, $i=A,B,C$, with $L_C$ supported on $W$.

## 6. Assigning the centres

Write $V_A=A,V_B=B,V_C=C$ and $U_A=A,U_B=B,U_C=W$. Split the edges of $L_i$ into sets $E_{ij}$ for $j\ne i$, to be covered by triangles centred in $U_j$. Use the following sizes $t_{ij}$, in order $A,B,C$ on both axes:
$$
           (t_{ij})=
        \begin{pmatrix}
          0&z&z+m\delta/2\\
          z&0&z+m\delta/2\\
          z&z&0
        \end{pmatrix}.                                           \tag{5}
$$
The row sums are (4). A uniform split of each row with these sizes can be fixed so that for every $v\in U_i$ its two degrees $d_{ij}(v),d_{ik}(v)$ in the split differ by at most $n^{2/3}$. The means differ by $O(1)$ since the split sizes differ by $O(n)$ out of $\Theta(n^2)$, and the bound follows by hypergeometric concentration.

Let $a_{ji}(v)$ be the intended number of times $v\in U_i$ serves as centre for an edge from $E_{ji}$. We want the two cross degrees of $v$ equal after covering the leaves, so require
$$
 a_{ji}(v)-a_{ki}(v)
 =\big(|V_j|-|V_k|-d_{ij}(v)+d_{ik}(v)\big)/2 .                  \tag{6}
$$
The right side is integral since $d_{ij}+d_{ik}$ has the parity of $|V_i|-1$, and $n$ is odd. It sums to zero over $U_i$ by (5), including for $A,B$ when $|C|=m+1$. The two incoming totals $t_{ji},t_{ki}$ agree. Distribute one of these totals as evenly as possible over $U_i$ and define the other counts by (6). The differences are $O(n^{2/3})$ and the means have positive linear order, so all counts are nonnegative and at most $D$ for large $n$. At $C\setminus W$ both degrees stay $m$.

For each $E_{ij}$ choose a uniform bijection to slots at $U_j$ with the prescribed multiplicities $a_{ij}$. Start with six independent bijections. Forbid the following pairs of assignments by specifying both input edges and both individual slots.

* Two edges of one class sharing an endpoint use the same centre.
* An edge of $E_{ij}$ with endpoint $v$ uses centre $w$, and an edge of $E_{ji}$ with endpoint $w$ uses centre $v$.

These are precisely the possible repetitions of cross edges. To check §2, condition on **one** assignment of an edge to a slot. At most $2D$ other edges in that class share an endpoint, each with at most $D$ slots at the same centre. In the reverse class there are at most $D$ edges through the given centre and at most $2D$ slots at the two original endpoints. Thus the sum of conditional probabilities of forbidden specifications involving this assignment is at most $4D^2/(z-1)$. Summing over assignments at any given input or any given output gives the same bound unconditionally, since the individual assignment probabilities there sum to one. Choose $\lambda$ small enough that this is below $\eta$.

Condition on avoidance. For a prescribed set of $j$ triangles of this phase their base edges and assigned centres are determined by the parts. There are at most $D^j$ choices of slots. Before conditioning any prescribed compatible slot assignments have probability at most $(\exp(1)/z)^j$ by the falling factorial bound. Now (2) gives $(\exp(1+8\eta)D/z)^j=O(1/n)^j$. Thus the phase has the required spread. Each vertex loses at most $3D$ edges to either opposite part. The remaining cross graph is locally balanced by (6), and no edges between $C\setminus W$ and $A\cup B$ were spent.

## 7. Finish with a regular bipartite graph

For each $w\in W$ in turn, the two remaining neighbourhoods in $A,B$ have equal size at least $m-3D$. Match them using the unused $AB$ pairs and add $w$ to each matched pair. At any vertex the number of missing neighbours in this bipartite graph is at most $3D+s$. Choose $\sigma$ small and then $\lambda$ small enough that $3D+s<\eta(m-3D)$. Section 2 gives the joint bound, with sequential composition since each requested triangle determines $w$.

Now the unused $AB$ graph is regular of degree $d=m+\delta-s$. Indeed local balance at each vertex of $A,B$ persisted, and precisely the edges into $C\setminus W$ remain on the other side. With $\sigma$ sufficiently small this graph is $(1/4,d/m)$-uniform in the sense of Keevash §1.2. In rectangles with both sides of size at least $m/4$ the density is between $1-4s/m$ and one, which lies in $(1\pm1/4)d/m$. Also $d>m/4$. Apply [Keevash, Theorem 1.1](https://arxiv.org/pdf/2212.04397#page=2) to get an ordered one-factorization with spread $K/m$. Assign its $d$ colours to the points of $C\setminus W$ in fixed order. The resulting triangles cover all remaining edges exactly once and have the joint bound (1) conditionally on the previous choices.

Together the phases prove (1). The constant choices have no circular requirement. First choose $\sigma$, then $\lambda$, then $\zeta_0$, the tolerance $\omega$ for the reserve, the reserve density $\alpha$ and finally $\zeta$ in §4. Use sufficiently large $n$ last. The number of phases and all failure tolerances are independent of $|F|$. The use of a spread law for the last factorization is essential here. A threshold bound alone at that step would not give (1).

## 8. Finite checks

[DATA] [Checker](check_steiner_spread.py) passed 17,730 forced permutation tests with equal preimage counts over 1,059 constrained permutations and 3,000 checks of (4) and the edge totals. For synthetic leaves it checked 1,055 slot assignments against actual cross-pair collisions, including both forbidden types. On 32 successful instances, 16 per residue class, it checked 4,672 equalities of local cross degrees and completed the leaves and all cross edges using 80,944 triangles in total. The finite leaves use cycles and in one residue class an extra perfect matching, with the two degree contributions already balanced. The tests do not generate the internal packings, check the asymptotic error estimates, or prove the joint probabilities.
