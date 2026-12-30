# Full row orbits in mixed products

[PROOF, provisional hand proof for independent audit] This extends [parallel fillings](parallel-fillings.md) from four to any fixed number of cells, permits all the bounded-order factors of [bounded products](bounded-products.md) at the same time and improves the compact span of that note. The laws here have a fixed number of slots independent of the requested number of cells.

## 1. Statement

Fix integers $b\ge3$, $q\ge1$, $k\ge4$. Each factor in a finite product can be either an arbitrary Latin table of order at most $b$ or the Steiner table of a binary projective system $P_d$ of **arbitrary** dimension. Let $n$ be the product order and put
$$
                        s=\operatorname{lcm}(1,2,\ldots,b,6).
$$
For each sufficiently large $n$, any $q$-colouring of the cells has one colour with the following simultaneous properties. Count vertices in three separate parts. If every factor is a Steiner table, the same assertions hold for any $q$-colouring of the original unordered blocks, counting points in the single vertex set.

1. For each $4\le h\le k$ there are $\Omega(n^{2+\lceil h/(2s)\rceil})$ different $h$-sets on at most $h+3$ points.
2. For each $2\le h\le k$ there are $\Omega(n^3)$ different $h$-sets on at most $3b\sqrt{h-1}+2$ points.
3. For $l\ge0$, $h+l\le k$, the sets in part 2 can be extended to $\Omega(n^{3+2l})$ different $(h+l)$-sets on at most $3b\sqrt{h-1}+2+3l$ points. At size $k$ this yields exponent $2k/3-O_b(\sqrt{k})$ at span at most $k+3$. For example take $l=\lfloor(k+1-3b\sqrt k)/3\rfloor$ and $h=k-l$ for sufficiently large fixed $k$. No connectivity is asserted in part 3.

Constants may depend on $b,q,k$. All conclusions tolerate a sufficiently small fixed proportion of missing cells or blocks depending on the same parameters. For part 1 alone no auxiliary coordinates of §4 are needed and the allowed proportion can depend just on $b,q$. The theorem is for fixed palettes. Arbitrary dense subsets remain outside the conclusion.

## 2. A full-orbit count

For two rows let $P_{x,u}$ be the column permutation defined by $B(x,P_{x,u}y)=B(u,y)$. For short write $P=P_{x,u}$. With independent uniform $x,u,y$ use the $2s$ positions
$$
                         (x,P^j y),\ (u,P^j y)
                                      \quad(0\le j<s).            \tag{1}
$$
In a binary projective factor $P^6=1$. Indeed equal rows give the identity. For unequal rows, on their three-point block $P$ is a 3-cycle by the ternary formula, and elsewhere it is translation by $x+u$ of order two. On a bounded factor every cycle length divides $s$ by construction. Thus the product permutation satisfies $P^s=1$. Every individual slot is uniform by conditioning on the rows.

**Claim.** For each fixed finite palette the probability of one colour throughout (1) is bounded below by a positive constant depending only on the palette and $b$, including repetitions.

First consider the binary factors. Use [parallel fillings §3](parallel-fillings.md) with $2q+1$ intervals for a palette of size $q$. Extend the four-word pattern to the two rows of every column in (1). In each of the three selected intervals take the two different points $a,b'$ with equal diagonal colour and write $c=B(a,b')$. Use these input rows and successive input columns, with period three.

| Interval type | Rows $x,u$ | $y,Py,P^2 y$ | Input positions which are diagonal, row numbered from zero |
| --- | --- | --- | --- |
| $A$ | $a,b'$ | $a,b',c$ | $(0,0),(1,1)$ |
| $D$ | $b',a$ | $a,c,b'$ | $(1,0),(0,2)$ |
| $C$ | $a,b'$ | $c,a,b'$ | $(0,1),(1,2)$ |

In the last line the two row values must be the two chosen points. This exchanges the roles of the second and third letters in the four-position parametrization of parallel fillings §1. The first two columns are still a valid $C$ pattern. The unmodified four-position choice need not have the chosen diagonal colour in its third column.

Every input string across the intervals has exactly one diagonal position, at a chosen point in the corresponding interval. Therefore every one of the $2s$ output words has the same colour. A fixed output letter is a constant off-diagonal cell throughout the array. Each active multiplier is induced by a linear bijection and hence respects the whole iteration of $P$. The number of positions of each of the three types remains the same fixed $h_0$, the active count from the filling.

Simplify the binary coordinate laws using the same cutoff $M$ and same three large-factor comparisons as in [parallel fillings §4](parallel-fillings.md), with one detail. At every selected large coset square in [binary factors §1](binary-factors.md), the permutation sends the first column to the second and back on the selected coset. This holds before and after the replacement. Thus the $2s$ requirements on a selected coordinate group reduce to four tests by parity of the column index. Conditioning on all outside arrays, multiply the requirements at repeated selected positions into one test per slot. The abelian comparison is still applicable to four possibly different tests. The original four-test proof for small cyclic subsquares does not directly apply to (1), since the period can exceed two. The required multi-position comparison is in §3.

For the large binary factors alone, the random substitution of parallel fillings §4 on the extended template gives the simplified law on (1). The first four cells determine the whole array. Linear injections send each chosen block to a block and preserve the iteration, and a common cell gives the constant array. At the $C$ pattern the ordered pair of distinct rows still has uniform image, which suffices for the uniform law on this type. Thus the finite union bound works with at most $|P_d|^{4sN}$ candidates, where now $P_d$ is the fixed auxiliary alphabet of points and $N$ is the template length. Transfer the resulting bound back through the three comparisons for a single chosen colour.

To avoid a circular cutoff when adjoining arbitrarily many bounded factors, proceed as follows. First separate the arbitrary nonbinary factors of order at most $b$ using [dense fillings §3, outside coordinate](dense-fillings.md) at length $2s$. Their common marginal is uniform and the equal-row event gives diagonal proportion at least $1/b$. This prescribes a new finite palette for the remaining binary factors. For binary factors **below** the cutoff chosen at this palette, use the direct reduction in §3 below. It does not increase the palette needed for the large factors. An empty product uses the single common cell convention.

## 3. Small binary factors without palette enlargement

The following replacement applies to bounded factors all of whose required local subsquares are cyclic of order two or three. It uses a higher uniformity form of the same removal step as [product steps §2](product-steps.md).

Let $J=\{0,1\}\times\{0,\ldots,s-1\}$. In an additive table labelled $B(p,q)=q-p$, the array has positions $(p+i g,q-jg)$ with $(i,j)\in J$. Given $|J|$ different tests, suppose the success probability for uniform independent $p,q$ at some prescribed step $g_0$ is at least $\delta$. Then with independent uniform $g$ it is at least a constant depending only on $\delta,s$. Indeed, take one independent uniform group variable $z_{ij}$ at each position. Define
$$
          p=-\sum i z_{ij},\quad q=\sum j z_{ij},\quad g=\sum z_{ij}.
$$
Each position omits its own variable. The three output parameters have the product uniform distribution since the columns for $(0,0),(1,0),(0,1)$ form a unimodular matrix. At $g=g_0$, the successful tuples give at least $\delta m^{|J|-1}$ face-disjoint simplices on parts of size $m$ equal to the group order. Indeed every missing coordinate is fixed by the sum. Partite simplex removal, e.g. [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6), gives $\gg_{\delta,s}m^{|J|}$ successful tuples overall. Bounded orders can also be handled by the single-step mass. Distinct indices need not give distinct group positions. They still index distinct parts of the simplex.

Averaging permits any step law independent of the two uniform starting points in place of the prescribed step. The conditional form follows by the same averaging as [product steps (4)](product-steps.md). Apply the schedule of [cyclic subsquares §§2–3](cyclic-subsquares.md) to all small binary factors at once. The $2s$-position array is a deterministic function of its original rectangle. If the rectangle lies in a selected subsquare the whole array stays in it by Latin division. All selected factors together therefore have the displayed parametrization on one abelian group, both for the uniform and for the modified step. The schedule depends only on the cutoff $M$. Eliminate these factors first by this comparison, freeze their common cells, use the large-factor palette bound on every resulting fibre, and average **over colours before choosing one**. Transfer that colour back through the comparisons. This closes the claim of §2. It also permits any abelian extra coordinate, of exponent dividing $s$, in one such round.

## 4. Finding a bounded reserve

For parts 2 and 3 we first pass to a subtable that splits as an outside table of order $N\gg_{b,q,k} n$ times a reserve of bounded order. The outside table still belongs to the class of §1. The reserve will consist of a power of one table $T$ of order $2\le a\le b$. Fix a labelling for each factor. There are finitely many labelled types at these orders.

Let $u=u(a)$ be least with $a^{2u}\ge k$. Take a Hales–Jewett length $J_a$ for $q$ colours on the alphabet of the $a^{2u}$ cells of $T^u$. The ordinary line statement suffices, for example by applying [density Hales–Jewett, Theorem 1](https://arxiv.org/pdf/1209.4986#page=1) to a largest colour class. Use $T^{uJ_a}$ as the reserve. In any colouring of this reserve a monochromatic line is a subtable isomorphic to $T^u$. Indeed the same input cell occurs in a nonempty set of positions and all other cells are fixed. The resulting row, column and symbol maps are injective on their respective axes and respect table entries. We also obtain all $T^v$, $0\le v\le u$, inside that one subtable, by fixing the other coordinates.

Here is why such a reserve is available, even when some of the binary dimensions are unbounded. For a binary factor of dimension $d\ge3$, choose a codimension-two subspace $H$ and restrict rows and columns to two different nonzero cosets of $H$. Entries lie in the third nonzero coset. By translating the axes by the two representatives and their sum one obtains precisely the addition table on $H$, a product of $d-2$ order-two tables. This costs a factor of less than four in the order. The three cosets are disjoint.

* If the sum of $d-2$ over these factors is at least $u(2)J_2$, choose at most $u(2)J_2$ of them reaching that threshold and make the restrictions there. Use exactly the required number of order-two factors as reserve, leaving any others outside.
* Otherwise those binary factors together have bounded order. All remaining nontrivial factors have orders at most $b$, including the projective system of order three. For sufficiently large $n$ one labelled table occurs at least $u(a)J_a$ times. Reserve those copies. No restriction is needed in this case.

Consequently $n/N$ is bounded independently of the original factorization. For a single Steiner vertex set, in the first case each cell of the restricted product represents a unique unordered block, since the three original axes are distinguished by a restricted factor. We may count with three disjoint parts in that case, even if some of the new binary coordinates lie in the reserve. In the second case the outside table and reserve are both Steiner tables. For part 1 alone simply take the empty reserve and $N=n$.

## 5. Using a common profile and avoiding coincidences

Colour an outside cell by its entire colour profile on the reserve, using at most $q^{A^2}$ colours for reserve order $A$. Mark an outside cell as unavailable if **any** of its lifts is missing, completing profiles arbitrarily there. A missing fraction $\epsilon$ in the original host rules out at most $\epsilon n^2$ outside cells, counting all six orientations for missing Steiner blocks if necessary. When the outside table still uses a single Steiner vertex set, rule out its $N$ diagonal cells as well. This also covers all original diagonal cells left in the product. In the disjoint-coset case none are present.

Apply §2 to the outside table. Each slot is uniform, so the loss in insisting on all available cells and $X\ne U$ is at most
$$
                  2s(\epsilon n^2/N^2+1/N)+1/N.
$$
For sufficiently small fixed $\epsilon$ and large $n$, at least a constant fraction of all triples $(X,U,Y)$ survive with one identical profile on (1). Fix one such profile occurring on $\gg N^3$ triples and one monochromatic reserve subtable from §4 within that profile, or the unique cell of the empty reserve. Keep its one colour throughout the proof. In particular there are $\gg N^2$ ordered pairs $(X,U)$ each with $\gg N$ good starting columns, by averaging. These columns form whole cycles of $P=P_{X,U}$ since $P^s=1$. No cycle has length one by Latin uniqueness. For each such pair some length $2\le r\le s$ occurs on $\gg N$ good cycles. We may fix $r$ across $\gg N^2$ pairs by pigeonholing.

Here are the additional checks on a single outside Steiner vertex set. Write $\pi_X(z)=B(X,z)$, an involution fixing only $X$. Then $P=\pi_X\pi_U$ and $\pi_X P=P^{-1}\pi_X$. If $\pi_X y=P^j y$ in a good cycle, then $\pi_X P^i y=P^{j-i}y$. For even $j$ the column at $i=j/2$ is fixed by $\pi_X$. For odd $j$ the column at $i=(j-1)/2$ is fixed by $\pi_U=P^{-1}\pi_X$. Both contradict avoidance of the diagonal. Thus a reflected cycle is different, and $\pi_X$ and $\pi_U$ send a cycle to the same reflected cycle. Thin the good cycles of length $r$ to one per reflected pair, losing at most a factor two. No two columns now used in the same row can describe the same block.

If different rows describe the same block, it contains both $X,U$ and therefore also $B(X,U)$. A column equal to either row is forbidden. A column equal to $B(X,U)$ is also impossible since $P(B(X,U))=X$. This proves distinctness of **all** the projected blocks on the retained cycles. Moreover within any one projected cell the three outside points are different. They determine the ordering of the three lifted points, so different reserve cells at that slot also give different original blocks. In the three-part version distinctness follows from injectivity on rows and columns.

## 6. Counting, augmentation and links

For part 1 fix one cell of the monochromatic reserve subtable. At each retained ordered row pair take an ordered list of
$$
                     m_h=\lceil \lceil h/2\rceil/r\rceil
$$
different retained cycles of length $r$, starting each at any one of its columns. Concatenate in cyclic order, keeping the first $\lceil h/2\rceil$ columns and both rows, with the last second-row cell omitted when $h$ is odd. There are only two rows. A full cycle contributes at most $r$ entries because the two rows are shifts. A final list of $v\le r$ columns contributes at most $v+1$ entries, or at most $v$ when its last second-row cell is omitted. Thus the span is at most $h+3$. The reserve cell is constant and does not increase this count. The ordered slots recover the two outside rows and the starting column of each selected cycle. There are $\gg N^{2+m_h}$ choices and at most $h!6^h$ ordered oriented descriptions of each final set. This gives part 1 since $m_h\ge\lceil h/(2s)\rceil$.

For part 2 use any of the $\gg N^3$ triples of the chosen profile. Take $v$ least with $a^{2v}\ge h-1$. Above $(X,Y)$ put $h-1$ distinct cells of the monochromatic $T^v$, with a fixed choice and order. Above $(U,Y)$ put one more cell with a reserve column already used. These are distinct by §5, including when $v=0$. The first group takes at most $3a^v$ points and the final cell adds at most two. This gives span at most $3b\sqrt{h-1}+2$. The ordered descriptions again recover $X,U,Y$, so we obtain $\gg n^3$ different sets. The chosen colour occurs on $\gg n^2$ blocks, for example by projecting to the first outside slot. Choose any $l$ further distinct blocks of this colour avoiding the initial set. Only $\binom{h+l}{h}$ choices of the original set are possible within the result. This proves part 3 and the exponent in §1.

**Structured links.** In a partial $S(t,R,n)$ with $R>t\ge2$, assume that on $\Omega(n^{t-2})$ links at $(t-2)$-sets there are distinct link blocks projecting onto all but an allowed small fraction of a table or Steiner system from §1, of order comparable to $n$. As in [parallel fillings §5](parallel-fillings.md), require vertex injections in three disjoint parts or one common point injection, respectively. All selected link blocks contain the three points specified by their projections. Transfer their colours to the projection. Pigeonhole one colour across the links, preserving all the simultaneous conclusions. For $h$ blocks on $w$ projected points add at most
$$
                        t-2+(R-t-1)h
$$
to the span and $t-2$ to the lower exponent of $n$ in the count. In fact a fixed output has at most $\binom{R}{t-2}$ choices of link, since its root lies in each block. Part 1 thus gives $\Omega(n^{t+\lceil h/(2s)\rceil})$ sets on at most $(R-t)h+t+1$ points. At $h=4$ the exponent is $t+1$. The link assumption is extra structure. These conclusions do not apply to general Steiner systems without it.

## 7. Density refinements and checks

[Triangle products §§1–4, 6](triangle-products.md) prove stronger statements for several of these conclusions. For $h\ge6$ the bound $\Omega(n^{2+\lfloor(h-2)/4\rfloor})$ with exact span $h+3$ holds in every fixed positive-density subset of these mixed products. Parts 2 and 3 of §1 here also extend to positive density. The five-edge density assertion there uses additional hypotheses, which do cover the pure binary projective family. To combine with §1 here use the single colour obtained in §5, which itself has positive density. The orbit argument still gives entire cycles, as well as a four-edge result in the fixed-palette setting.

[DATA] [check_row_orbits.py](check_row_orbits.py) checked the periods of 33,536 binary row-row-column triples and the diagonal partition for 1,188 ordered pairs, including the third-column issue in §2. It checked the simplex parametrization in 25 fibres with 62,640 slots and 8,760 prescribed-step faces, 5,460 coset cells and 1,981 line cells. The reflection check on the Fano and Bose fifteen-point systems and the products of orders 21 and 105 found respectively 84, 480, 2,268 and 226,380 ordered good cycles before thinning, always keeping exactly half. Checks included 25,360 lifts and 20,856 prefixes. These finite checks are independent of the large-order length and removal inputs.
