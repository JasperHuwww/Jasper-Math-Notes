# The order of the covered count at linearly many blocks

[PROOF, provisional hand proof] The lower bound is [star growth (2)](star-growth.md). The upper bound below needs neither a Latin partition nor a restriction on the span. It concerns a different count from the fixed-size unrestricted problem in [maximum.tex](maximum.tex).

## 1. Statement

Fix $a\ge3$ and $0<\alpha<A<\infty$. Let $G$ be any linear $a$-uniform hypergraph on at most $An$ vertices. A set of blocks is covered if each block belongs to some loose triangle of blocks in the set. Here a loose triangle has three distinct pairwise intersections. Write $T_e$ for the number of unordered covered sets of $e$ distinct blocks. For $\alpha n\le e\le An$,
$$
                     T_e\le (C n/\log^2 n)^e.                    \tag{1}
$$
In this note $C$ may change and depends only on the fixed parameters unless otherwise specified. All logs are natural.

The small collection of pivots in star growth is also necessary in the following counting sense. Given $\eta,\epsilon>0$ there are constants $0<c_*<C_*$ and an integer $L$ such that at most $(\eta n/\log^2 n)^e$ covered sets fail one or more of the following properties. Use degrees in the **selected set** only.

* The number $h$ of blocks incident with some vertex of degree at least $\sqrt n$ is between $c_* n/\log n$ and $C_* n/\log n$.
* Except for at most $C_* n/\log n$ further blocks, each other block completes two of those $h$ blocks to a loose triangle.
* Some at most $L$ vertices of degrees between $c_* n/\log n$ and $C_* n/\log n$ serve as pivots for at least $(1-\epsilon)e$ blocks. A pivot for a block is the intersection of the other two selected blocks of a loose triangle containing it.

For a family of covered sets of size at least $(b n/\log^2 n)^e$ with $b>0$ fixed, take $\eta=b/2$. This gives the properties with exceptional probability at most $2^{-e}$ in the uniform family. This is a counting statement and need not hold for every individual set.

## 2. A minimal cover of the remaining blocks

A vertex is heavy when it has selected degree at least $\sqrt n$. Write $H$ for the selected blocks incident with a heavy vertex. Let $P$ consist of all remaining selected blocks which complete a loose triangle with two blocks in $H$. Write $S$ for the rest, $h,p,s$ for their respective sizes. Hence $h+p+s=e$.

There are at most $ae/\sqrt n$ heavy vertices, so specifying them costs at most $\exp(O(\sqrt n\log n))$. There are at most $C n^{3/2}$ candidate blocks incident with them by linearity. Specifying $H$ thus costs at most $C^e n^{h/2}$. Indeed for fixed $q$ and $0\le j\le An$,
$$
               \binom{\lfloor Cn^q\rfloor}{j}
                         \le C_1^e n^{(q-1)j} .                  \tag{2}
$$
This follows by $\binom Nj\le(\exp(1)N/j)^j$ and $(n/j)^j\le\exp(n/\exp(1))$ for $j>0$. A pair of blocks permits at most $(a-1)^2$ possible completions, by choosing one vertex off the intersection in each and applying linearity. The cost of $P$ is consequently at most
$$
                   C^e n^p(h/n)^{2p}.                            \tag{3}
$$
Use the unit value at $p=0$, including $h=0$.

Choose an inclusion-minimal family of loose triangles of the selected set covering $S$. Each triangle has at least one private block in $S$, meaning that it occurs in just this one triangle of the chosen family. Let $u_1,u_2,u_3$ count triangles with one, two or three private blocks in $S$. The
$$
               r=s-u_1-2u_2-3u_3
$$
shared blocks in $S$ may be specified first, at cost at most $C^e n^r$ by (2). We now know the entire pool of old blocks, namely $H,P$ and those $r$ blocks. All candidates below use this **fixed** pool. In particular we need no construction order.

1. For a triangle with one private block, its two old blocks must meet at a light vertex. Otherwise both belong to $H$ and the private block would be in $P$. The number of pairs of old blocks meeting at light vertices is at most $ae\sqrt n/2$, using the sum of their degrees and the bound on each degree. This gives at most $C n^{3/2}$ candidates. An inadmissible old pool already exceeding a light degree bound can be discarded.
2. With two private blocks, choose the old block, a block meeting it, then a completion. There are at most $C e n$ candidates.
3. With three private blocks, choose a first block from the host, a second meeting it, and a completion. There are at most $C n^3$ candidates.

Use unordered choices within each type. From (2) the product of their costs is at most $C^e n^{u_1/2+u_2+2u_3}$. These data determine every selected block. The number of integer parameters costs only a polynomial. Since $s\le3(u_1+u_2+u_3)$, summing with $h,p,s$ fixed gives the upper bound
$$
                C^e n^e n^{-h/2-s/6}(h/n)^{2p}.                 \tag{4}
$$
In particular all vertices of degree $\sqrt n$ or higher have been charged, including those outside the most frequently used pivots.

## 3. Optimization and localization

Set $x=h\log n/n$, $y=s\log n/n$. After dividing (4) by $(n/\log^2 n)^e$ the remaining factor is at most
$$
          C^e \exp[-n(x/3+y/12)]\,x^{2p}.                        \tag{5}
$$
Indeed $(\log n)^{2(h+s)}$ is absorbed by the decrease from $1/2,1/6$ to $1/3,1/12$ for all large $n$. As $p\le An$, the maximum over $x\ge1$ is at most $\exp(O(n))$, and for $x\le1$ the power is at most one. Since $e\ge\alpha n$, this proves (1).

Outside a sufficiently large bounded range for $x,y$, (5) is less than any prescribed positive constant to power $e$. On that bounded range $p=e-O(n/\log n)\ge e/2$, so the same holds when $x$ is sufficiently small. This proves the first two concentration statements, leaving room by using a smaller exceptional base before summing.

Now suppose $x,y$ are bounded by $C_0$. For a threshold $\tau n/\log n$ on the degrees **within $H$**, let $V_*$ contain all vertices at or above that threshold. Its size is at most $a C_0/\tau$. The number of possible completions through intersections outside $V_*$ is at most
$$
                  C_a\,h\,\tau n/\log n
                       \le C_a C_0\tau\,n^2/\log^2 n .
$$
This uses the sum of the degrees within $H$ and the fixed pair completion bound. The total number of possible completions through all intersections is at most $C_a C_0^2 n^2/\log^2 n$. If the third assertion fails, then at least $\epsilon e/2$ members of $P$ have no completion through $V_*$ for large $n$. Indeed $h+s=o(e)$ in this range. Split the choices in (3) by these two classes, using the last two estimates as the candidate counts. The resulting replacement for (3) is at most
$$
                C_2^e (n/\log^2 n)^p\,\tau^{\epsilon e/2}
$$
for $0<\tau<1$, with $C_2$ independent of $\tau$. The other factors after division by $(n/\log^2 n)^e$ are still at most a constant to power $e$ by the same absorption as in (5). Choose $\tau$ sufficiently small. Finally a vertex of $V_*$ has selected degree at least $\tau n/\log n>\sqrt n$, so its degree within $H$ equals its actual selected degree, at most $h$. This proves the claim upon adjusting $c_*,C_*,L$.

## 4. Consequences

* In a partial Latin table satisfying the hypotheses of star growth (2), even restricting to sets covered by the prescribed list on **exactly** $e+3$ vertices, one has
$$
                    \log A_e=e\log n-2e\log\log n+O(e).          \tag{6}
$$
For instance, in the half regime this holds uniformly on each fixed interval $[\alpha n,(3-\epsilon)n]$, with no vanishing centre assumption. For a general dense table or a fixed finite colouring of it use the density-dependent linear range of one colour. The same concentration statement applies to these smaller families by the quantitative exceptions in §1.
* In the link conclusion of [star growth §5](star-growth.md), sum the upper bound over at most $\binom n{t-2}$ choices of the common set, using $a=r-t+2$. Thus the number of monochromatic families with exactly $t-2$ common points, covered after removing those points, and with span at most $(r-t)e+t+1$ has log count
$$
                 (t-2)\log n+ e\log n-2e\log\log n+O(e)
$$
in the fixed linear range of the lower bound. If $r=t+1$ the same conclusion holds with exact span. This does not give a matching upper bound on the number without internal triangle coverage.


## 5. The same logarithmic order above the three-quarter power

Take fixed $\gamma>0$ and use $k$ for the number of selected blocks. For
$$
                          n^{3/4+\gamma}\le k\le A n
$$
the proof gives $T_k\le(C_\gamma k/\log^2 k)^k$. Thus in the range of [star growth (6)](star-growth.md), above this lower endpoint, the logarithm of the exact count is
$$
                      k\log k-2k\log\log k+O_\gamma(k).           \tag{7}
$$
This includes the counts in links with the same additional factor for choices of the common set. The bounds are uniform at fixed positive density. The exponent $3/4$ here is a sufficient cutoff.

Indeed fix $0<\kappa\le1/6$ with $n\le k^{4/3-\kappa}$ and take the heavy threshold $k^{1/3}$. Now there are $O(k^{2/3})$ possible heavy vertices in the chosen set, so specifying them costs $\exp(o(k))$. With the notation of §2 the number of choices is at most
$$
 C^k k^k\,(h/k)^{2p}
       k^{-\kappa h+(2/3-2\kappa)r-(2/3)u_1-(2/3+\kappa)u_2-3\kappa u_3}.
$$
To see each factor, divide candidate counts by $k$ at constant exponential cost as in (2). For $H$ the resulting base is $O(n k^{-1/3})$, for the shared blocks $O(n^2/k)$, then for types one, two, three it is respectively $O(k^{1/3}),O(n),O(n^3/k)$. Compare with $k$ for each new block and use (3) at scale $k$ for $P$. Every shared block occurs at least twice in the minimal cover, hence
$$
                            2r\le 2u_1+u_2 .
$$
Thus the displayed exponent after the power $(h/k)^{2p}$ is at most $-\kappa h-\kappa s/3$. With $x=h\log k/k$, $y=s\log k/k$, absorption as in (5) leaves at most $C^k\exp(-\kappa k(x+y)/6)x^{2p}$ after division by $(k/\log^2 k)^k$. This proves the upper bound. The localization argument also carries over with the new heavy threshold and $k/\log k$ in place of $n/\log n$. No bound on a minimum degree of the host has entered.


## 6. Checks

[DATA] [Finite checker](check_covered_counts.py) verified the encoding on 3,309 instances in linear systems of block sizes three through five, including all nonempty covered subsets of a nine-cell table at each of three heavy thresholds. Across these cases there were 2,650, 2,291 and 949 minimal-cover triangles with one, two and three private blocks respectively. Also 382,305 rational power comparisons in §5 passed after clearing denominators. These are checks of the encoding and algebra only.


## 7. A uniform bound with two terms

The power cutoff in §5 can be sharpened. In any linear system of fixed uniformity on at most $An$ vertices, let
$$
      3\le k\le A n,\qquad
      R=n/k^{1/3},\qquad S=k/\log^2 k,\qquad W=\max(R,S).
$$
Then the **unrestricted-span** covered count satisfies
$$
                             T_k\le(CW)^k.                       \tag{8}
$$
This is also an upper bound with a span condition. In the exact range of [star growth (6)](star-growth.md) it proves (7) whenever $n\le C_0 k^{4/3}/\log^2 k$ with fixed $C_0$. Thus $k\ge c_0 n^{3/4}\log^{3/2}n$ suffices for any fixed $c_0>0$. No analogous lower bound of order $R^k$ at exact span is used.

### 7.1. Two degree thresholds

First let $n\le k^{100}$. Take heavy threshold $k^{1/3}$ and very heavy threshold $k^{2/3}$. Write $H_1$ for blocks meeting a very heavy vertex and $H_0=H\setminus H_1$. The two vertex sets cost $\exp(O(k^{2/3}\log n))=C^{O(k)}$. Split $P$ into $P_1$, completable through an intersection at a very heavy vertex, and the rest $P_0$. Use $h_i,p_i$ for the four sizes. In binomial estimates we charge a base equal to the candidate count divided by $k$, up to constants to power $k$, since $(k/j)^j\le\exp(k/\exp(1))$. All types are chosen as sets. The bases for $H_0,H_1,P_0,P_1$ respectively are at most constant multiples of
$$
          R,\qquad R/k^{1/3},\qquad k^{2/3},\qquad h_1^2/k .     \tag{9}
$$
For $P_0$ sum the degrees on the $H$ blocks times $k^{2/3}$ to bound the number of meeting pairs away from very heavy vertices. For $P_1$ both blocks must be in $H_1$. Since $n\ge k/A$, $k^{2/3}\le A R$. After dividing by $W$ per block, $H_1$ and $P_1$ cost together at most
$$
         k^{-h_1/3}\,(h_1\log k/k)^{2p_1}
        \le \exp\!\left(k\sup_{x\ge0}\{-x/3+2\log\max(1,x)\}\right)
$$
apart from constants to power $k$.

For the other blocks apply §2 at heavy threshold $k^{1/3}$. The respective bases for the $r$ shared blocks and the three private types of triangles are $n^2/k,k^{1/3},n,n^3/k$. Divide by $R$ per **block**, using $R^2,R^3$ for the last two types. The remaining product is
$$
               (n/k^{2/3})^{r-u_1-u_2}\le 1
$$
for large $k$, by $2r\le2u_1+u_2$ and $n\ge k/A$. This also bounds their cost when normalizing by $W$. This proves (8) in this range.

### 7.2. Very small numbers of blocks

For $n>k^{100}$ make a graph on the selected blocks, joining two whenever they occur together in a loose triangle of the set. Every component has at least three blocks. A component of size $j\ge4$ is generated from a first triangle in $O(n^3)$ ways followed by additions of triangles sharing one or two old blocks and bringing at least one new one. Such an order exists by connectivity. Each two-new step costs $O(kn)$ choices and each one-new step costs $O(k^2)$ by linearity. Thus specifying one such component, including the step types, costs at most
$$
                     C^j k^{2j} n^{(j+3)/2}\le C^j R^j ,
$$
since $(j-3)/2\ge j/8$. The larger components may be ordered with at most $2^k$ choices of their sizes. Take the $b$ components of size three as an unordered choice of triangles at cost at most $(C n^3)^b/b!\le C_1^k R^{3b}$ by $k^b/b!\le\exp(k)$. This proves (8) in the remaining range.

### 7.3. Where the first term is attained

For a fixed positive-density family of loose triangles in a linear system, where density means $\Omega(n^3)$ triangles on $O(n)$ vertices, there are at least $(c R)^k$ covered sets when $\log n\le k\le c_1 n$, **without a span constraint**. For uniformity three use zero, one or two five-cell adjustments from [triangle padding §2](triangle-padding.md) so the remaining count is divisible by three. More generally a fixed block is in at most $O_a(n)$ loose triangles, and a block and a vertex off it may together occur in $O_a(1)$ such triangles. To see the second bound when the vertex is the intersection of the other blocks, use two prescribed pairs into the fixed block. When it is private to one of the other blocks, that block is determined by the vertex and its meeting with the fixed block, leaving boundedly many completions. Thus a pair of triangles sharing exactly one block and otherwise disjoint in vertices exists by the same averaging as for triples.

After fixing the adjustments, take $b=(k-O(1))/3$ further vertex-disjoint triangles. There are $\Omega(n^3)$ choices at each step by the bound $O_a(n^2)$ on the vertex loads. Only their order is lost, since they are disjoint from each other and the fixed adjustments. The result is at least $(c n^3)^b/b!\ge(c' R)^k$, absorbing a polynomial in $n$ since $k\ge\log n$. The same lower bound holds down to $k=3$ if $3\mid k$. In dense linear systems the positive triangle density follows by projection to triples and tripartition followed by triangle removal, as in triangle padding §7. A fixed finite colouring permits a single dense class.

Combining this with star growth and (8) gives $\log T_k=k\log W+O(k)$ for $\log n\le k\le c_1 n$ in every fixed positive-density linear system of fixed uniformity, decreasing $c_1$ if necessary. For $S\ge R$ use the exact projected count, then restore the other points of each block. For $R>S$ the disjoint construction is only a comparison for the unrestricted-span count.


[DATA] The [checker](check_covered_counts.py) additionally compared the two cutoffs on 703 covered sets, reconstructed 708 components by 2,091 one-new and 1,800 two-new steps, and verified the two exponents in the residual product in §7.1 on all 382,305 parameter instances of §6. The small examples have few $P_0,P_1$ blocks (14 and 2). The upper bound and the asymptotic comparison are hand arguments.

[UPDATE] For triples and $n^\gamma\le k\le An$, [covered span](covered-span.md) incorporates the vertex budget in the upper bound. At $k+3$ vertices the extremal base becomes $\max(S,\sqrt{RS})$, with the matching lower bound up to constants per block for selected hosts under arbitrary fixed finite colourings. For $R>S$ this does not assert such a lower bound for each dense host.
