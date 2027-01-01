# Bounded word proofs with clean internal vertices

[PROOF, provisional hand proof] This strengthens the length and size estimates of [word spanners](word-spanners.md) with a different argument. It also gives internal injectivity and large packings disjoint **in vertices** outside the target. No inverse or removal theorem enters the proof.

## 1. Statement

Let $T$ be an ordered partial Latin table on three alphabets of size at most $n$. Fix $k\ge3$. At each entry $e$ specify any set $D_e$ of at most $r$ vertices outside its three vertices. A ladder is the following array of $4k$ entries, indices cyclic modulo $k$:
$$
 \begin{array}{ll}
 (x_i,y_i,z_{2i}),       &(x'_i,y'_i,z_{2i}),\\
 (x_{i+1},y_i,z_{2i+1}), &(x'_{i+1},y'_i,z_{2i+1}).
 \end{array}                                                       \tag{1}
$$
Call it clean if it has all $6k$ vertices distinct. A ladder through $e$ proves $e$ from its other entries at cost $4k-1$ in the unpinned word sense of [missing triples](missing-triples.md), using each other entry just once.

If no clean ladder has its latest entry $e$ and avoids $D_e$, then
$$
                 |T|\ \ll_k\ (1+r)^{1/2} n^{3/2+1/k}.             \tag{2}
$$
All labels, the order and the prohibited lists are arbitrary. More sharply, **all but** the number in (2) of the entries are the latest entry of such a ladder, by applying (2) to the sublist of exceptions. The statement does not require the other entries of a ladder to have any fixed order.

Consequences include the following.

* There is a subtable of $O_k(n^{3/2+1/k})$ entries proving every entry of $T$ at cost at most $4k-1$. It can be found just by scanning the table and keeping an entry unless it completes a clean ladder with previously **kept** entries. Prespecified forbidden sets are allowed with the additional factor $(1+r)^{1/2}$. For arbitrary sets of triples the unqualified word bound also holds, by the preliminary ordered reduction in [word spanners §1](word-spanners.md).
* For every $\epsilon>0$, all but at most $\epsilon n^2$ entries belong individually to $\gg_{k,\epsilon} n^{1-2/k}$ clean ladders whose vertex sets off that entry are pairwise disjoint. They can all use just earlier entries for the other slots, for **any one** ordering. Indeed for each exceptional entry take a maximal collection of fewer than $c n^{1-2/k}$ such ladders and forbid all their off-entry vertices. Apply the sublist bound with $r\le 6kc n^{1-2/k}$ and choose $c$ small. The bound is asymptotic in $n$.
* For a whole sequence of tables the exceptional count is $o(n^2)$ even if each entry needs to avoid its own $o(n^{1-2/k})$ vertices, uniformly over entries. In the packing conclusion one may also prescribe $o(n^{1-2/k})$ forbidden vertices per entry, by adding them to the maximal packing's vertices.

These are results about actual entries and their word certificates. Each ladder has many more than seven vertices. The statement does not give a four-entry witness.

## 2. A closed-walk estimate with directed restrictions

Let $A$ be the adjacency matrix of a finite simple undirected graph with maximum degree $\Delta$, $N$ vertices and $H=\operatorname{tr} A^{2k}$. Assume $H>0$. Count walks with their start, direction and all repetitions. Write $H_-=\operatorname{tr} A^{2k-2}$ and
$$
            \lambda=b\Delta H_-/H\le b\Delta (N/H)^{1/k}.          \tag{3}
$$
The inequality follows by Hölder on the eigenvalues.

First take any two distinct nonopposite edge positions on this cycle, one a reference and one tested. Read the shorter interval in the direction from the reference to the test, reversing the cyclic walk if necessary. For each reference edge and each penultimate vertex of the tested step suppose at most $b$ possible last neighbors fail. Then the number of failing closed walks is at most $\sqrt\lambda H$.

Indeed these positions occur in a segment of $k$ steps ending at the test, with the reference among the first $k-1$. Let $B_{oc}$ count failing half walks from $o$ to $c$ and write $B_{ou,c}$ for the contribution with penultimate vertex $u$. Then
$$
 \begin{split}
 \sum_{o,c} B_{oc}^2
   &\le \Delta\sum_{o,u,c} B_{ou,c}^2
    \le b\Delta\sum_{o,u} ((A^{k-1})_{ou})^2=b\Delta H_- .
 \end{split}
$$
For the second inequality, any two prefixes ending at $u$ have at most $b$ common failing completions, already by the restriction of the first prefix. Pair with $A^k$ in Frobenius norm. This proof only needs the bound in the chosen direction. In particular it applies if the forbidden set depends on the reference alone and the **new** vertex is being tested.

At opposite positions suppose that for each reference edge the graph of failing test edges has maximum degree $b$. There are at most $\lambda H$ failing walks. Write the two steps as $aw,uv$ in cyclic order. Sum
$$
                   (A^{k-1})_{wu}(A^{k-1})_{va}
$$
over failing choices. For fixed $w,u$ there are at most $\Delta$ choices of $a$ and at most $b$ choices of $v$. The same count holds fixing $v,a$, and Cauchy proves the claim.

## 3. Pairs of letters

Use as graph vertices ordered pairs of distinct $X$ letters on one side and ordered pairs of distinct $Y$ letters on the other. Join $(x,x')$ to $(y,y')$ with label $z$ if
$$
                         (x,y,z),(x',y',z)\in T .
$$
There is at most one such edge per pair of graph vertices. Each edge has two associated entries. At either endpoint, prescribing its label $z$ or **either coordinate of the opposite vertex** determines the edge by pair uniqueness. The number of graph edges is
$$
                E=\sum_z d_z(d_z-1)\ \ge\ |T|^2/n-|T| .           \tag{4}
$$
Here $d_z$ counts entries at $z$.

Assume $E\ge 2n^2$, put $d=E/n^2$ and split each vertex into copies partitioning its incident edges in batches of at most $\lceil d\rceil$. Discard isolated vertices. The split graph has $N\le4n^2$, $\Delta\le 2d$, average degree at least $d/2$, and the local uniqueness properties still hold on each copy. Its trace $H$ is at least $(d/2)^{2k}$ by testing the adjacency on the constant vector. Closed walks project to closed walks without any need that their projections be simple.

We now discard the following failures in the split graph. All tests are on the original letters.

1. For a reference edge, forbid its two endpoint coordinates on each respective part, and all letters in the two lists $D_e$ of its associated entries. Test these prohibitions at each vertex position of the walk **other than the two ends of this edge**. The closer end of the reference edge reaches that vertex along the cycle in between one and $k-1$ steps. Use that direction for the nonopposite test of §2 on the last step. At most $2(2+2r)$ neighbors fail, by local uniqueness for the two coordinates.
2. At every other edge position prohibit the reference $z$ and all $Z$ letters of the two lists. At either endpoint at most $1+2r$ edges fail. This covers the opposite position too.
3. At the reference edge itself, a prohibited vertex for one entry might be in its companion. Exclude such edges **before splitting** as described below.

For item 3 a given entry can have at most $r$ companions at its $z$ meeting its list, by the matching property. Accounting for both orders, this deletes at most $2r|T|$ graph edges. Thus one should use $E_0$ for (4) and $E$ for the remaining count in the splitting argument, with
$$
                     E\ge |T|^2/n-(1+2r)|T| .                     \tag{5}
$$
If the second term on the right is at least half the first, (2) follows using $r\le3n$ without loss. If $E<2n^2$ the same conclusion follows from (5). In all other cases $d\ge |T|^2/(2n^3)$.

With the maximum list bound $b=4+4r$, (3) gives $\lambda\ll_k(1+r)n^{2/k}/d$. There are $O(k^2)$ tests. If $d$ exceeds a sufficiently large $k$-dependent multiple of $(1+r)n^{2/k}$, the sum of all failure counts is less than $H$. A surviving walk projects to (1) with all $6k$ letters distinct and avoids the prohibited set of **every** one of its entries. This proves (2). In fact the proof supplies $\gg_k d^{2k}$ ordered clean ladders under this strict density condition, since splitting projects edges injectively.

## 4. Noncommutative cost

The letter pair $(x,x')$ represents $(x')^{-1}x$ and $(y,y')$ represents $y'y^{-1}$. On one edge the difference word between these representatives is
$$
                 (x')^{-1}x y (y')^{-1}
            =(x')^{-1}(xyz)(x'y'z)^{-1}x'.
$$
Take the difference in the direction of each step, inverting when necessary. Multiplying around a closed walk telescopes the representatives. Each of the $4k$ cell relators occurs exactly once up to conjugation and inversion for a clean walk. Isolating any chosen occurrence proves the claim. This works even if a conjugating word involves letters of the target.

The pair graph is the ordinary doubled matching construction. The new use here is the directed list estimate, including tests at the two ends of the same edge and at diametrically opposite edges. No result on extremal rainbow cycles is needed.

## 5. More disjoint ladders with a moment bound

Let $K=\mathcal N/n^4$ in the ambient partial Latin table as in [eight fans](eight-fans.md). For fixed $k\ge3$ and $\epsilon>0$, all but $\epsilon n^2$ entries admit the packing of §1 with size
$$
                \gg_{\epsilon,k} \frac{n}{(1+K)^{1/(k-2)}}           \tag{6}
$$
when the right-hand scale tends to infinity. In particular at bounded $K$ one may take **linearly many** at $k=3$. The choice of $\epsilon$ is made first. There is no uniform constant as the allowance tends to zero asserted here.

Suppose a sublist of size $\epsilon n^2$ has no clean ladder avoiding the latest entry's list. As in §3 take $r\le c n$ with $c$ small enough in terms of $\epsilon$. In the graph after companion deletion and splitting, $H\gg_{\epsilon,k} n^{2k}$. Also $\operatorname{tr} A^4\le 2\mathcal N$. Indeed each projected closed four-walk from the first side is a pair of physical rectangles with equal output words, including degeneracies, and the original walk is determined by the projected edges. The other side gives the same count. Log convexity gives
$$
         H_-/H\le (\operatorname{tr} A^4/H)^{1/(k-2)}
                    \ll_{\epsilon,k} K^{1/(k-2)} n^{-2}.
$$
With $r$ a sufficiently small multiple of (6), the estimates of §3 again give a clean ladder, a contradiction. Taking maximal packings as before proves (6).

## 6. The limiting exponent cannot go below three halves

For each fixed $L\ge 7$ there are partial Latin lists of size
$$
                    \gg_L n^{3/2+3/(2L)}
$$
in which **no** entry can be proved from the others at word cost at most $L$, even by abelianizing first. In particular the infimum of exponents for uniformly bounded length, allowing the bound to depend on the exponent, is exactly $3/2$.

Select triples independently from the whole product with probability $c n^{-3/2+\beta}$, $\beta=3/(2L)$, with $c$ small depending only on $L$. The expected number selected is $c n^{3/2+\beta}$. Pairs sharing two coordinates have expectation $O(c^2 n^{1+2\beta})$. A dependence involving a target and at most $L$ other occurrences gives, after combining repeated coefficients and dropping zeros, a set of $t\le L+1$ distinct entries in which every vertex has degree at least two. The target has nonzero coefficient since it was omitted. Such sets have at most $3t/2$ vertices and thus expected count $O_L(c^t n^{t\beta})$ for each $2\le t\le L+1$. Here $t\beta\le3/2+\beta$. Delete one entry from every bad set and every conflicting pair, and use expectation. The conclusion even excludes rational dependences of support at most $L+1$. This sharpness concerns arbitrary tables and a bounded proof length, with no density floor.
