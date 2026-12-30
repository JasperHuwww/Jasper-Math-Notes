# Two colours with subcubic counts at all three Latin pivots

[PROOF, provisional hand proof] The following construction gives density exactly half with $o(n^3)$ four-edge sets on at most seven vertices. It works above any Latin base. It disproves the unrestricted **cubic** strengthening in these notes, including at the half-density threshold, and the cubic two-colour assertion for arbitrary full Latin tables. It leaves the original Brown–Erdős–Sós existence problem open. In fact every four-edge set counted here is a Pasch and their number is superquadratic.

## 1. Statement

Let $B$ be any full Latin table with parts $X_0,Y_0,Z_0$ of order $m$. Let
$$
          h=2^{3(m-1)},\qquad b=4h=2^{3m-1},\qquad n=mb .
$$
There is a full Latin table on three parts $X,Y,Z$ of order $n$ above $B$, and a colouring of its entries with two colours $0,1$, with the following properties.

* Each colour has $n^2/2$ triples. Its projected graph on each two parts is regular of degree $n/2$, and the degree into each individual opposite fibre is $b/2$.
* For every pivot, if two triples have a common actual pivot vertex and lie above **different** base cells, the two crosses have **different colours**, irrespective of the colours of the original two entries.
* For a given colour the ordered occupied-square count including repetitions at each pivot is exactly
$$
                         \frac{n^3}{8m}.                         \tag{1}
$$
The number of unordered four-edge sets of this colour on at most seven points is
$$
                 N=P=\frac{n^2(h-1)}8=\frac{n^3}{32m}-\frac{n^2}8,
                                                                  \tag{2}
$$
all on six points. In particular no monochromatic four-set spans exactly seven points.

The distinction between two different ambient triples and two different **base** triples is essential. The remaining counts come entirely from the latter coincidences. At $m=1$ the count (2) is zero. At $m\to\infty$ the ratio $N/n^3$ tends to zero while $N/n^2$ tends to infinity.

## 2. Three incident pairs and three families of stars

Identify all three base index sets with $[m]$, retaining their part names. All additions of bits below are in $\mathbb F_2$. Over a row $i$, a column $j$ and a label $s$ write the internal points as
$$
 \begin{array}{c|c|c|c}
          &\text{first list}&\text{second list}&\text{potential}\\ \hline
   x & (x^Y_l)_{l\in Y_0} & (x^Z_r)_{r\in Z_0} & (x^O_l)_{l\in Y_0}\\
   y & (y^Z_r)_{r\in Z_0} & (y^X_k)_{k\in X_0} & (y^O_r)_{r\in Z_0}\\
   z & (z^X_k)_{k\in X_0} & (z^Y_l)_{l\in Y_0} & (z^O_k)_{k\in X_0}.
 \end{array}
$$
The two incident lists are unrestricted. Each potential has its last bit zero. This gives $b$ possibilities at each vertex. For a potential $p$ and distinct indices put
$$
                     S_p(a,c)=p_a+p_c+[a<c].
$$
Then $S_p(a,c)+S_p(c,a)=1$. At each fixed $a$, the star $(S_p(a,c))_{c\ne a}$ is an arbitrary length-$(m-1)$ binary list and determines $p$ uniquely. Indeed removing the comparison bits gives all differences from $a$, with the common additive bit fixed by the last coordinate. This also covers $a=m$ and the empty star at $m=1$.

Only use base cells $(i,j,s)$ with $B(i,j)=s$. Put a triple of colour $t$ above such a cell precisely under the following equations:
$$
        x^Y_j+y^X_i = y^Z_s+z^Y_j = z^X_i+x^Z_s = t.             \tag{3}
$$
For each of the following three lines impose all $m-1$ tests in its indicated range:
$$
 \begin{array}{lll}
 x^Y_l+y^X_k=S_{z^O}(i,k)
                 & k\ne i, & B(k,l)=s,\\
 y^Z_r+z^Y_l=S_{x^O}(j,l)
                 & l\ne j, & B(i,l)=r,\\
 z^X_k+x^Z_r=S_{y^O}(s,r)
                 & r\ne s, & B(k,j)=r .
 \end{array}                                                     \tag{4}
$$
Every auxiliary index in a given line is determined within that line. In particular the $k$ in the first line and the $k$ in the last line need not be the same in a test. Different lines of (4) use disjoint incident lists. In a single line the prescribed star is read at the third vertex of the corresponding pair.

## 3. Every pair has a unique completion

Given $x$ above $i$ and $y$ above $j$, the base determines $s$ and (3) determines $t$, $z^Y_j$ and $z^X_i$. The first line of (4) gives the complete star determining $z^O$. The second determines each $z^Y_l$ for $l\ne j$. The third determines each $z^X_k$ for $k\ne i$, since $k\mapsto B(k,j)$ is bijective. Thus there is exactly one $z$. The definitions are cyclic on the three axes so this argument applies to every specified pair. In particular the resulting table is full Latin. Each of the three two-part readings gives its colour from just the corresponding sum in (3). Each colour has exactly half of each internal row and column in each reading.

Equivalently, at a fixed base triple the six selected incident bits in (3) implement a four-point Latin table, coloured with two colours. After replacing each potential by the coordinates of the appropriate star, (4) is a list of $3(m-1)$ unconstrained three-bit parity equations. Each of the three internal points supplies exactly one independent coordinate to each equation. This is a second proof of unique completion.

## 4. Opposite crosses in all three orientations

Fix an actual label $(s,z)$. Consider two triples over $(i,j,s),(k,l,s)$, $i\ne k$, with the other actual inputs $(x,y)$ and $(x',y')$ in the indicated fibres. The crossed positions have colours $x^Y_l+(y')^X_i$ and $(x')^Y_j+y^X_k$. Their sum is
$$
       \big(x^Y_l+y^X_k\big)+\big((x')^Y_j+(y')^X_i\big)
           = S_{z^O}(i,k)+S_{z^O}(k,i)=1.                        \tag{5}
$$
Here the same potential is used because the actual label is common. The other pivots use the second and third lines of (4) in exactly this way. The argument does not restrict $t$ for either initial entry. In particular both colours separately have no occupied square involving two different base cells at the matched pair.

## 5. All remaining witnesses

Fix one base cell and a colour $t$. Separate the triples according to the three free bits
$$
                      x^Y_j,\qquad y^Z_s,\qquad z^X_i .
$$
They determine the other three bits in (3). For each of the eight choices the remaining subtable is the additive table of $\mathbb F_2^{3(m-1)}$ on three internal sets of size $h$, in the independent coordinates described at the end of §3. These subtables can share vertices. They partition the triples.

Any occupied square of this colour with both matched ends in the base cell stays in **one** of these eight subtables. For the $Z$ pivot the fixed label and (3) fix $y^Z_s$ and $z^X_i$. Both crosses have colour $t$ if and only if the two $x^Y_j$ bits agree, which fixes all three free bits. Completion at the crosses still uses the same base triple, and its other edge bits are fixed by (3). The other pivots follow by rotation.

In a binary additive table of order $h$, each of $h^3$ ordered matched pairs succeeds, repetitions included. If distinct, the opposite two labels coincide because the same group difference is its own negative. This gives exactly $h^2(h-1)/4$ unordered Pasches, dividing the nonrepeated ordered pairs by two orders and two diagonals at one pivot.

For completeness any four distinct linear triples in three separate parts spanning at most seven vertices must use at least two vertices per part. If one part supplied just one vertex, linearity would require four vertices in each other part. Therefore two parts supply exactly two vertices each, and their four pairs are all present by linearity. In the remaining part some label repeats, necessarily on a diagonal. This is an occupied square. By §4 and the preceding argument all four lie in one subtable of §5 and form a Pasch. Conversely each such Pasch counts, without duplication since the subtables partition the triples. Multiplying the two local counts by $8m^2$ proves (1) and (2).

## 6. Consequences in the different normalizations

Along the exact orders $n=m2^{3m-1}$, $\log_2 n=3m-1+\log_2 m$. For each colour the number of four-sets in (2) is asymptotic to
$$
                          \frac{3n^3}{32\log_2 n}.
$$
Thus the following claims fail.

1. An arbitrary fixed positive density forces $\Omega(n^3)$ four-sets on at most seven points in arbitrary partial Latin squares or arbitrary linear triple systems.
2. Every two-colouring of every full Latin square gives that many monochromatic four-sets, even summing all three orientations.
3. There is a uniform strict gap below half for the tripartite density along all sequences with subcubic count.
4. There is a uniform strict gap below one third for the single-set linear density $3|E|/\binom{v}{2}$ along all sequences with subcubic count.

For the last statement take one colour on the disjoint union of the three parts, so $v=3n$ and $|E|=n^2/2=v^2/18$. Each pair of vertices is used at most once. Its linear density is $n/(3n-1)\to1/3$. The upper limits half and one third in [half cap](half-cap.md) are therefore both sharp for **vanishing cubic count**. This gives no equality case for the zero-count problem. Thinning one colour gives examples at every smaller fixed positive density. In fact (1) shows failure of the adjacent comparison (L) on arbitrary full Latin tables. Use one colour as both matched indicators and its occupancy sign on both crosses in [odd walks §3](odd-walks.md). The uniform absolute error vanishes by (5), and the identity absolute mean is one.

The asymptotic lower examples for the density thresholds can use every sufficiently large part size $N$. Put $L=\log_2 N$, $d=\lfloor\log_2(8N/L)\rfloor$ and $m=\lfloor N/2^d\rfloor$. Then $L/8-1\le m\le L/4$ and $d\ge 3m-1$ eventually. Use (3)–(4) with $d-(3m-1)$ extra bits on each point, imposing that each corresponding triple of extra bits sums to zero. This changes $h$ to $2^{d-2}$ and $b$ to $2^d$. Nothing else changes in the proof. Add isolated vertices in each part to go from $n=m2^d$ to $N$. The unused proportion is $O(1/\log N)$ and the number of configurations is $O(N^3/\log N)$. The padded table is partial. For arbitrary ground order $v$ do this with $N=\lfloor v/3\rfloor$ and pad at most two further points.

## 7. Inside an actual Steiner triple system

The one-third example can also be taken inside full Steiner triple systems. Use $m\equiv4\pmod6$. Then $n=m2^{3m-1}\equiv2\pmod6$. On each part of size $n$ together with the **same** point $\infty$ put a Steiner triple system of order $n+1$. The three systems overlap only at $\infty$. Add the crossing triples of the entire Latin table. Every pair in different ordinary parts occurs exactly once by the Latin property and all other pairs are covered exactly once by an internal system. This gives a Steiner triple system of order $3n+1$.

Here is an explicit choice of each internal system. Write $n+1=3q$ with $q$ odd and use $\mathbb Z/q\times\mathbb Z/3$ as the vertices. Use the three vertices over each first coordinate as a block. For $a\ne b$ unordered and each $i\in\mathbb Z/3$, add
$$
             \{(a,i),(b,i),((a+b)/2,i+1)\}.
$$
A same-level pair is covered by its prescribed block. For consecutive levels the same first coordinate gives the vertical block, and otherwise $(a,i),(c,i+1)$ determine $b=2c-a\ne a$. This verifies the pair condition directly.

Mark just one colour of the crossing table. It has $n^2/2$ of the $(3n+1)(3n)/6$ blocks, a proportion $n/(3n+1)$. Counts **within the mark** remain exactly (2). This is not a two-colouring of the whole Steiner triple system with a subcubic monochromatic count. The internal systems have not been coloured.

## 8. Why the degree restrictions do not give a contradiction

At every base cell in each shadow, the sign is a product of two balanced signs by (3). The signed degree variances in [lift reflections](lift-reflections.md) and [lift covariance](lift-covariance.md) are all exactly zero. In the notation of [lift rank](lift-rank.md) the **occupancy** is the union of two equal disjoint rectangles, with normalized singular values $1/2,1/2$. Consequently $R=1/4$ and $H=1/8$ in every cell. The sign itself has rank one. Thus one cannot change occupancy rank to sign rank in the strict-gap consequence of that note. These examples work even with an odd cyclic base.

The $m-1$ unused coordinates per incident list in a fixed cell are used by its neighbours. This makes the cell operations dependent across the base. In particular uniform positive-density results for independent random choices of internal operations do not apply.

## 9. Checks

[DATA] [Checker](code/check_codex_three_stars.py) constructs from the two input points by solving for the third, checks Latin uniqueness in rows, columns and labels, then counts by the actual three readings of the resulting array. For orders $4,64,768$ the numbers of ordered tests over the three pivots were respectively $192,786432,1358954496$. The monochromatic counts including repeats were $48,98304,113246208$. At order 64, explicit four-set deduplication gave 3584 Pasches and no exact seven in each colour. At order 4 the code also inspected every four-subset. Another 6000 triple completions checked all the defining equations including the switched base of order eight and orders up to thirty. These are finite checks of the local proof.
