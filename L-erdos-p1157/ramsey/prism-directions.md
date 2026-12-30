# Large multiplicity with subcubic prism extensions

[PROOF, provisional hand proof] The following replaces the sparse tiles of [prism obstruction §8](prism-obstruction.md). All occurrences at three holes are kept. The use of a sphere in a digit box is the classical Behrend method, as in the background on the Ruzsa–Szemerédi construction in [Conlon, Gishboliner, Levanzov and Shapira, §1](https://www.research-collection.ethz.ch/server/api/core/bitstreams/dad1ccc6-44ee-411c-b084-f2ff224bd09e/content#page=5). The simultaneous small-coefficient version needed here is proved below.

## 1. Statement

In the notation of [prism containers §1](prism-containers.md), there are partial Latin tables of order $n$ with **every degree exactly $n/2$** and
$$
      P=\Omega(1),\qquad M=n^{1/2-o(1)},\qquad
      B=o(n^3),\qquad A_7+A_8=o(n^3).                             \tag{1}
$$
In the last bound we may include smaller spans and need not require the added cells to lie in triangles. The sets counted must contain two distinct triangles with the same three outer holes. The tables have $\Theta(n^3)$ four-cell sets on at most seven points. The conclusion is an obstruction for prism extensions, with no subcubic four-cell hypothesis.

More precisely let $q$ run through large powers of two, $h=2q$, $l=2qh=4q^2$ and $n=6l$. There is an absolute $C$ such that, with any integer
$$
   1\le s\le q\exp(-C\sqrt{\log q}),\qquad p=s/q,
$$
the construction gives
$$
 P=\Omega(1),\quad M=\Theta(1+p^2 q),\quad B=O(p n^3),\qquad
                    A_7+A_8=O(p n^3).                           \tag{2}
$$
One may take $s$ at the upper end for (1).

## 2. A table with just the designated triangles

Choose $s$ distinct integers $D\subset[1,q/20]$ such that
$$
    u d+v d'=(u+v)d'',\qquad 1\le u,v\le 3,\qquad d,d',d''\in D
       \quad\Longrightarrow\quad d=d'=d'' .                       \tag{3}
$$
For completeness let $k=\lfloor\sqrt{\log q}\rfloor$, $b=\lfloor(q/40)^{1/k}\rfloor$ and take $k$ digits in base $b$, each from $0$ to $\lfloor(b-1)/7\rfloor$. One squared Euclidean norm occurs for at least $(b/7)^k/(1+kb^2)$ digit vectors. Translate the encoded integers by one. There is no carry in (3) after removing this translation, so the vector equation holds. Strict convexity of squared norm forces equality. The displayed cardinality is at least $q\exp(-C\sqrt{\log q})$ for large absolute $C$. All comparisons below involving (3) are valid modulo $q$ since the differences of the two integer sides have absolute value less than $q$.

In each part take two disjoint copies of $\mathbb Z/q\mathbb Z$, called outer and inner. For $a$ in this group and $d\in D$ write
$$
              i=a+d,\quad j=a+2d,\quad t=a+3d
$$
in the inner copies. Put in the three cells
$$
          (a,j,t),\qquad(i,a,t),\qquad(i,j,a),                    \tag{4}
$$
where each $a$ is outer in its own part. There are three arm types according to the outer part. In a given type the three coefficients of $d$ are distinct among $0,1,2,3$, so any two coordinates determine $d$ by taking the difference, then $a$. Here multiplication by $2$ need only be injective on the short interval. Different types have at most one common part with the same role. This is a partial Latin table with outer degrees $s$ and inner degrees $2s$.

Its only loose triangles are the displayed ones.

* With all arms of one type, sort the coefficients as $0<u<v$. The three pair differences on the internal vertices would require $u d_1+(v-u)d_2=v d_3$. Thus the differences come from one value of $d$. The three cells coincide, which is impossible.
* With two arms of one type and the third of a different type, the third could meet both only in the same part. That is not a loose triangle.
* For three different types the intersections must be inner. Now $t-j=d_1$, $t-i=2d_2$, $j-i=d_3$ yield $d_1+d_3=2d_2$. Hence all three differences agree and the three outer indices are the same.

At fixed $a$, two different parameters $d,d'$ have **no** occupied cross between the two inner triples. For any two roles with coefficients $1\le u<v\le3$, occupancy would require
$$
        v d'-u d=(v-u)d'' \pmod q
$$
for $d''\in D$. This is excluded by (3), also with $d,d'$ reversed. This uses all six crosses, including those from unequal gaps in the coefficients.

## 3. Binary lift and exact count

Replace each point by $h$ points indexed by a binary vector space $H$ of order $h$. Replace each cell of (4) by the full addition table on $H$, with the same coordinate system throughout. The new tile has side $l$ and degrees $sh$ and $2sh$ on the two roles. Every pair of fibres used by the tile has full shadow.

Any loose triangle projects either to a loose triangle of (4) or to a single cell. Indeed two identical projected cells force all three identical by uniqueness at the other two intersections. In the single-cell case no outer hole is possible. In the other case all three outer pairs are absent. Over each triangle of (4) the possible lifted outer points have fibre indices $(x,y,x+y)$. For each of these $h^2$ choices there are exactly $h$ lifted incidences, by allowing the internal symbol freely and solving the binary equations in the other two variables. Thus in one tile there are exactly
$$
           qh^2\text{ tips of multiplicity }sh,\qquad
           \sum r_3=qs h^3,\qquad \sum r_3^2=qs^2 h^4,             \tag{5}
$$
where $r_3$ is the pure new multiplicity. Distinct parameters cannot interact by §2. For a common parameter and distinct fibre choices all six crosses are occupied. The exact ordered active count in this tile is therefore
$$
                          qh^2 s h(h-1).                          \tag{6}
$$
It is $O(p l^3)$ since $h=2q$. The square sum divided by $l^3$ is $s^2 h/(8q^2)=p^2 q/4$. The same-parameter records have two active planes and indeed give $\Omega(p l^3)$ distinct sets of each size, by bounded descriptions. These are the unavoidable costs of using full addition tables in this lift.

## 4. Fitting the unequal degrees at exact half

Use the eighteen old tables and six new positions of [prism obstruction §§2, 8.1](prism-obstruction.md). Recall that the old offsets in $\mathbb Z/6\mathbb Z$ are $(0,0),(1,3),(3,2)$, with laws $z=Ax+y$ in $G=(\mathbb Z/(2q)\mathbb Z)^2$, respectively $A=I,J,J^2$ for the matrix $J$ in that note. At every new position $(x,x+2,x+5)$ insert one tile of §3. These positions form a matching and have all their template pairs absent in the old table. It remains to delete exactly the newly added degrees from offset-zero old tables.

Partition every old fibre into four equal classes according to the two parity bits in $G$. On the first two parts let first bit zero designate the outer role, and on the third part let first bit one designate that role. Thus each role has $l/2=qh$ points. At each offset-zero table and each pair of parity classes of the first two parts, the symbol class is their sum. The subtable is an isotopic copy of addition on $(\mathbb Z/q\mathbb Z)^2$. It has $q^2$ disjoint transversals by the index $Jx+y$, since $J$ and $J-I$ are invertible. Delete in this subtable the following number of disjoint transversals, according to the two first bits:
$$
               \frac{sh}{4}
                      \begin{pmatrix}1&1\\1&3\end{pmatrix}.       \tag{7}
$$
These are integers for large $q$ and at most $q^2$ since $s=o(q)$. A fixed row or label sees two classes for each opposite first bit, giving losses $sh,2sh$. A fixed symbol of first bit zero receives two contributions each of weights $1,3$ and of first bit one two each of weights $1,1$. Its losses are $2sh,sh$ respectively. This is exactly the required compensation. The final table has degree $n/2$ at every point.

## 5. All remaining incidences

Independently permute the two roles separately in each of the three parts of each new tile, preserving (5)–(7). Write $r_0,r_1,r_3$ for the entirely old, one-new and entirely new multiplicities. There is no two-new case and $r_1r_3=0$, by the matching property of the new template positions as in prism obstruction §8.3.

The old lift calculation (7) of that note is unchanged. The multiplicity $r_0$ is bounded at every tip and at most one over an old template hole triple. There are $O(pl^2)$ deleted cells and hence $O(pl^3)$ tips with at least one pair lost by deletion. Thus $\sum r_0(r_0-1)=O(pl^3)$. For the one-new case condition on the two old arms as in §8.2 there. At a fixed outer vertex a prescribed pair in the new star occurs with probability $O(sh/l^2)$. Two prescribed disjoint pairs occur with probability $O((sh)^2/l^4)$. In detail, fix the preimage of the outer vertex and choose one or two of the at most $2sh$ incident cells in order. Their other endpoints are distinct in each part. In each role class a uniform permutation on $l/2$ points maps these to the prescribed endpoints with probabilities bounded by $O(1/l)$ or $O(1/l^2)$ per part, independently between parts. Impossible role patterns cost zero. At most $l$ candidates per template choice are tested and distinct candidates use distinct endpoints in both parts. Hence $\mathbb E\sum r_1^2=O(pl^3)$, and fix permutations attaining this bound up to constants.

The mixed count with one entirely old incidence is $O(\sum r_1^2+\sum r_3)=O(pl^3)$ by (5) and $r_0=O(1)$. All records except pure new pairs therefore contribute $O(pl^3)$. The positive first moment survives the $O(pl^2)$ cell edits, each costing $O(l)$ old incidences. The negative angle count is $O(pl^3)$ by the same edit bound, starting from zero. The unchanged old full tables still give cubic four-cell count. Equations (5)–(6) and [the support argument](prism-obstruction.md#5-the-old-tables-and-completion) finish (2), and actually $A_7,A_8=\Theta(p n^3)$. In particular the large $M$ in (1) comes from an $O(p)$ share of the occurrences. The first moment lower bound does not impose any uniformity at high multiplicity.

## 6. Finite tests

[DATA] [Checker](check_prism_directions.py) verified 136,064 blocked and 97,280 active ordered pairs, 1,382 tips of the macro or lifted tiles, 42,240 triangles inside a single projected cell excluded by the holes, and 4,272 vertex losses in the parity construction. Three full edited boards had 4,437,928 tips with at least one incidence. These are checks on specific small parameters. In the first test run some tiny sets failed the stronger modular condition (3) for $u+v=4$ due to wraparound. The table argument uses only $u+v\le3$, and the small boards below $q=64$ check these exact needed coefficients and the actual triangles. The $q=64$ test checks the full coefficient range. The asymptotic construction uses the short interval and satisfies the stronger condition.

