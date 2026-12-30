# The minimum covered count in dense hosts

[PROOF, provisional hand proof] Compare [covered span §1](covered-span.md). Write $T_{=}(k,k+3)$ and $T(k,k+3)$ for the numbers of internally loose-triangle-covered $k$-block sets on exactly and at most $k+3$ vertices. All counts are of actual unordered block sets. Put $S=k/\log^2 k$. We use $n$ for the Latin order or the number of vertices of a triple system, and $c,C$ for positive constants which can change.

## 1. Statement

At every sufficiently large Latin order there exists a full Latin square for which, simultaneously at all $C\log n\le k\le n/2$,
$$
                        T(k,k+3)\le (C S)^k.                     \tag{1}
$$
This is an upper bound on the uncoloured host, hence on every colour class. At fixed positive cell density in a partial Latin table of order $n$, in **every** fixed finite colouring, one colour satisfies
$$
                     T_{=}(k,k+3)\ge (c S)^k                     \tag{2}
$$
simultaneously throughout $n^\gamma\le k\le c_1 n$ for any fixed $0<\gamma<1$. Indeed take a densest colour and use [star growth (8)](star-growth.md) with graph triangle removal. In any dense linear triple system on $n$ vertices, including every Steiner triple system, the same lower bound follows by first restricting to a tripartite subfamily retaining a constant fraction of that colour and padding the three parts. All constants may depend on the fixed density, colour count and $\gamma$. For $C\log^2 n\le k\le c_1 n$ the same argument gives the lower bound $(c k/\log^2 n)^k$.

In the common range the logarithm of the **minimum** count over Latin squares is therefore
$$
                       k\log k-2k\log\log k+O(k) .                \tag{3}
$$
This holds for either exact or at-most span and also after minimizing over fixed finite colourings and counting the most numerous colour for that size. The same holds for partial Latin tables above a fixed positive density floor. For the Steiner system case of (1) see §4.

By contrast the **maximum** has log value $k\log\max(S,\sqrt{RS})+O(k)$, $R=n/k^{1/3}$, by covered span. In particular at $k=n^{\alpha+o(1)}$ for fixed $0<\alpha<3/4$ the two leading coefficients of $k\log n$ are $\alpha$ and $1/2+\alpha/3$, respectively. Exact span and internal coverage are compatible with this distinction. Neither formula is about the number of all subfamilies without internal triangle coverage.

## 2. Enumerate on an arbitrary fixed set of $k+3$ vertices

The number of possible **linear** covered systems of $k$ triples on that set, allowing unused vertices, is at most
$$
                         (C k S)^k .                             \tag{4}
$$
Here all triples are candidates. We use linearity only on selected triples. Use the single threshold $k^{2/3}$, the sets $H,P$ and the three-stage packing of [covered span §§2–3](covered-span.md). There are at most $3k^{1/3}$ heavy vertices, and the set of them costs $\exp(o(k))$. As before the base at each stage is the candidate count divided by $k$, up to constants to power $k$. Two old triples meeting at a specified point now have $O(k)$ possible completions by a triple, since one chooses the two intersection points and an arbitrary last vertex.

* For $H$ we have base $O(k^{1/3}k^2/k)=O(k^{4/3})$. For $P$ it is $O(h^2)$ where $h=|H|$. In units of $k S$ per triple these give at most $C^k k^{-h/3}(h\log k/k)^{2|P|}\le C_1^k$.
* For a triangle bringing three new triples the base is $O(k^6/k)=O(k^5)$, at most $C(kS)^3$. For two new triples with an old third triple it is $O(k\cdot k^3/k)=O(k^3)$, at most $C(kS)^2$. In the second case the old triple is chosen from the pool of at most $k$ selected triples. Three more vertices suffice.
* For one new triple use two old ones meeting at a light point, of which there are $O(k^{5/3})$ pairs by selected degrees. The base is $O(k^{5/3} k/k)=O(k^{5/3})$, at most $CkS$.

The candidate bounds overcount when actual choices would violate linearity. Within each stage all orders are permitted by the same packing argument. This proves (4).

## 3. Spread input and the first moment

Suppose a random host on at most $3n$ vertices satisfies for every prescribed $k$-set $F$ of distinct triples
$$
                         \Pr(F\subseteq E)\le (D/n)^k            \tag{5}
$$
with fixed $D$. It suffices that this hold for the relevant covered linear sets. This is a joint bound, with no independence assumption. For each size in (1), restricting to a set of $k+3$ vertices, then using (4) and (5), gives
$$
   \mathbb E T(k,k+3)
     \le \binom{3n}{k+3}(CkS)^k(D/n)^k
     \le (C' S)^k (n/k)^3 .
$$
For $k\ge C\log n$ the polynomial factor is absorbed by another constant to power $k$. Markov with a factor $2^k$ and the geometric sum show that (1) holds simultaneously with probability tending to one under this distribution.

Apply [Keevash, *The optimal edge-colouring threshold*, Theorem 1.1 and §1.2](https://arxiv.org/pdf/2212.04397#page=2) to $K_{n,n}$, regular of degree $n$ and $(\delta,1)$-uniform for any fixed $0<\delta<1$. A prescribed set of cells corresponds to specified sets of bipartite edges in the ordered perfect matchings of the indicated symbols. The spread estimate in that theorem is exactly (5). This is an existence result for a distribution. We make **no uniform random Latin square assertion**.

## 4. The Steiner system input

The same argument gives (1) at every sufficiently large admissible Steiner order if a distribution satisfying (5) is available. The [Jain–Pham introduction](https://arxiv.org/pdf/2212.06109#page=2) describes an optimal spread conclusion. Their Theorem 3 is formulated for bipartite decompositions. The [Kang–Kelly–Kühn–Methuku–Osthus reduction, Theorem 1.6](https://arxiv.org/pdf/2206.14472#page=4) is formulated for a binomial host at probability of order $\log n/n$. Using only that threshold would lose a factor $\log n$ in the base of (1). A separate transfer is therefore worth checking. In particular, containment with high probability in the binomial model does not itself give the joint $D/n$ estimate.

[PROOF, provisional transfer] [Steiner spread §§1–7](steiner-spread.md) gives a separate proof of (5) for Steiner triple systems at all sufficiently large $n\equiv1,3\bmod6$ using Keevash's bipartite theorem. With that input the same argument as §3 proves (1), hence (3) and the minimum versus maximum comparison at these orders as well. This case depends on the new hand transfer, especially the reserve step, the centre assignments and their conditional spread. The Latin case uses only the bipartite theorem directly. Neither case assumes that uniform random systems satisfy (5).

## 5. Growing-size Steiner link consequence

For a fixed finite colouring of a positive-density partial $S(t,r,n)$ with fixed $2\le t<r$, exactly as in [star growth §5](star-growth.md), there is a single colour giving
$$
          \Omega(n^{t-2}) (c_\gamma k/\log^2 k)^k
$$
sets of $k$ distinct blocks spanning at most $(r-t)k+t+1$ points for $n^\gamma\le k\le c_1n$. They have exactly $t-2$ common points and are covered internally in the link. At $r=t+1$ the span is exact. Use star growth (7) for the corresponding bound with $\log^2 n$ from $C\log^2 n$. Only the lower bound here uses arbitrary fixed $t,r$. A spread upper bound for triples does not imply the simultaneous joint probabilities required in a higher design.
