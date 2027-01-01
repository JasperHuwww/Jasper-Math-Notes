# A reduction of BES to tables with uniformly short group identities

[PROOF, provisional hand proof] The result is a two-way reduction. It proves no existence of a dense free sequence. The only probabilistic input is the permutation estimate in [eight relators](eight-relators.md). It is independent of the extremal, geometric and inverse-theorem arguments.

## 1. Statement

Failure of BES(7,4) is equivalent to existence of a sequence of free partial Latin tables $M$ with the following simultaneous properties. Use $N$ for the largest side, tending to infinity. All sizes are comparable to $N$, each vertex has degree at least $\kappa N$ for some fixed $\kappa>0$, and $|M|=\Theta(N^2)$.

* In the free group on the physical vertices, every difference of two generators **in the same part** is a product of at most **24** conjugates of cyclic cell words $xyz$ and their inverses. Thus with one pin on each of the first two parts the universal group is trivial. The integer columns of the three-part sum with the two unit pins span the full integer module. In the equation $A_x B_y=C_z$ use the inverse generator on the third part.
* For every bi-invariant group distance, every system of vertex labels and every $u>0$,
$$
  \max_i\Pr_{v,w\in i}\big(d(g_v,g_w)>24u\big)
           \le C\Pr_{xyz\in M}\big(d(g_x g_y g_z,1)>u\big).          \tag{1}
$$
The probabilities use uniform independent vertices of the indicated part and a uniform actual entry. The same holds at $u=0$. The constant is independent of the group, the labels and $N$. For every fixed $p>0$, the corresponding $p$-moment inequality holds with factor $24^p C$ by integration.
* If all distinct values on just one part are one-separated, cyclic error at most $e<1/8$ except on $o(N^2)$ entries forces a **single value** on all but $o(N)$ vertices of that part, even for varying $e$. If all equations pass this test, that part is exactly constant.
* After arbitrary $o(N^2)$ entry deletions preserving a positive linear degree floor, the normalized presentation is still trivial. The bound for arbitrary pairs after these deletions is 50, as proved in §5. Without the degree assumption one can first discard $o(N)$ vertices in each part.

For example with real labels and the three part means individually zero, (1) at the second moment gives
$$
     \sum_i \mathbb E_{v\in i}|g_v|^2
             \ \le\ \tfrac32\,24^2 C\,
                      \mathbb E_{xyz\in M}|g_x+g_y+g_z|^2.         \tag{2}
$$
This is an unweighted incidence bound. The same works for Hilbert space labels. Unlike the estimate on [extremal cores](extremal-spectrum.md), it concerns a deliberately constructed sequence, with a fixed loss in density.

## 2. A fixed outer table

We construct a finite linear tripartite triple system with no loose triangle. In each part of size $m=k^3$, $k=10^6$, label the vertices by words of length three in an alphabet of size $k$. Use an auxiliary simple undirected graph joining each word $abc$ to all words $bcd$, omitting loops. There are at most $km$ edges and maximum degree at most $2k$. Its diameter is at most three by appending the three symbols of a desired word, ignoring stationary moves.

For each auxiliary edge in each part embed a new copy of [eight relators §1](eight-relators.md) with the prescribed vertices as path endpoints. Use that part first in the cyclic order. The remaining eleven vertices of a copy are chosen as follows.

At most $3km$ copies will be used. The sum of degrees in any part at any time is at most $24km$. Require each new auxiliary vertex to have current degree less than $60k$ at selection, and to have distance greater than two in the current pair shadow from both endpoints and all other vertices already chosen for this copy. Old endpoints have no distance restriction from each other. Throughout, the maximum degree in triples is at most $60k+2+2k$: a selection as an auxiliary vertex adds at most two and all prescribed endpoint uses together add at most $2k$. Thus shadow degree is at most $126k$. The size of one forbidden two-neighborhood is at most $1+(126k)^2$. At most $2m/5$ vertices of a part fail the degree test and
$$
                         13(1+(126k)^2)<3m/5 .
$$
Choose the vertices before inserting the copy's entries.

Every new pair within an entry has at least one new auxiliary choice, so linearity persists. A loose triangle with two old triples would join two vertices of a new entry by a shadow path of length two. With one old triple it would join two vertices of the copy by an old shadow edge, which is impossible even for the two prescribed endpoints since they lie in the same part. The new copy itself is triangle-free. This proves the construction. All vertices occur since the auxiliary graphs have no isolates. The very large fixed $m$ serves only to keep the greedy inequalities elementary.

## 3. Substitution without creating any witnesses

Given failure of BES, first take a dense free sequence on three comparable parts by [extremal names §1](extremal-names.md) or by pair-disjoint selection and a tripartition. Delete below a sufficiently small fixed multiple of the original maximum side $n$ successively. Fewer than $3n$ vertices can be deleted, so a fixed fraction of entries remains. Thus all three sizes and all remaining degrees lie between $\xi n$ and $n$ for a fixed $\xi>0$.

Replace each outer vertex by a fibre of its corresponding part size. On every outer triple put a copy of the trimmed table using independent uniform incidence bijections. The resulting table is partial Latin. Two actual entries meeting at a pivot either project to the same outer triple, in which case any cross completions must be in that very block, or project to distinct outer triples. In the latter case even one covered cross would give a loose triangle outside. Thus all nontrivial matched rectangles in any of the three orientations are excluded. This proves freeness, since in a linear tripartite four-set on at most seven vertices one of those orientations must occur. Indeed the three part sizes of its support are at least two by pair uniqueness and the span bound. Two of them must equal two, so all four cells of that projection occur and the remaining part has a repeated value, necessarily on a diagonal.

The new sizes are comparable to $N$ and the new degree floor is linear since $m$ is fixed. Apply [eight relators §2](eight-relators.md) to every prescribed diagram. The number of diagrams is fixed, so all conclusions hold simultaneously for some relabelling for every sufficiently late table. Fix these choices before imposing any labels or deletions.

## 4. All pairs and all target groups

Every prescribed auxiliary edge supports at least $c_\xi n^3$ realizations at **each** physical endpoint pair across its two fibres. Thus (2) of eight relators proves the eight-word bound there. Concatenate along an auxiliary path of length at most three, using arbitrary physical intermediate vertices. For two endpoints in the same fibre use a two-step walk through a neighbor. This proves the first assertion. In particular no nontrivial normal form or residual finiteness assumption enters.

Let $B$ be the set of actual entries with cyclic error greater than $u$. In one diagram, every endpoint pair with distance greater than $8u$ must have all its realizations hit $B$. Each entry supports at most $n^3$ realizations there. Consequently at most $|B|/c_\xi$ endpoint pairs fail in that diagram, a fraction at most $|B|/(c_\xi\xi^2 n^2)$. Along a fixed auxiliary walk use independent uniform physical points at all positions, including repeated fibres. Apply the union bound on its at most three edges and average over the endpoint fibres. This proves (1), including $u=0$, since $|M|\le m^2 n^2$.

For a one-separated list on one part at $u=e<1/8$, the good comparisons at each auxiliary edge already give equality. Thus globally the probability of unequal values on that part is at most the same right side of (1). Its largest atom is at least the collision probability. This proves the third assertion at the stronger tolerance without replacing $8$ by $24$ there.

## 5. Erasures

Suppose $o(N^2)$ entries are removed. A missing vertex can also be handled by removing its incident entries. If needed, discard vertices that lost at least $\kappa N/2$ incident entries, only $o(N)$ of them in each part. This costs a further $o(N^2)$ entries, and all remaining degrees are at least $\kappa N/2-o(N)$ by linearity. Alternatively use any surviving fixed positive linear degree floor as given.

There is a direct proof of the word-length bound **on all but a negligible set of endpoint pairs**. For a prescribed auxiliary edge, all but $o(n^2)$ endpoint pairs have a surviving eight-entry realization by the same load calculation. Thus all but $o(N^2)$ same-part ordered pairs have a representation of length at most 24 by the auxiliary walks, even if the group relations are now generated by the surviving entries alone. Now fix any two surviving vertices of the same part. Choose one surviving incident entry at each, independently and uniformly. Each resulting ordered pair of opposite vertices on a given other part has law bounded by a fixed constant times uniform on that part squared, by the minimum degree and linearity. Thus for some choice both opposite pairs have length at most 24. Comparing these two cyclic equations costs at most $24+24+2=50$ for the original pair. The normalized presentation is therefore still trivial.
