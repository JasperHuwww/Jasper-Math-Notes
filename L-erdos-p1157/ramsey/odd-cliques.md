# Chord transport and an explicit gap below three quarters

[PROOF, provisional hand proof] This combines the joint investigations in [five swaps](../five-swaps.md), [odd row sums](odd-row-sums.md) and [odd short](odd-short.md). The global bound here supersedes the application of [odd collisions](odd-collisions.md) to odd tables. The separate graph result there works without an odd signing on all matched rectangles. The strict result of five swaps §7 on arbitrary positive-density subsets uses a different final obstruction, [three moves](../three-moves.md). Our argument gives an explicit constant on the **whole table** and does not use a removal theorem.

## 1. Statement

Let partial Latin tables have orders $m\to\infty$ and $H=o(m^2)$ ordinary holes. Suppose **one** sign array $F$ on row-column entries has product $-1$ on every fully occupied nontrivial matched rectangle in that orientation. For distinct symbols $a,b$ let $f(a,b)$ be the fraction of all rows in intercalates between $a,b$, and set $f(a,a)=0$. Write $I$ for the number of intercalates. Then
$$
          \limsup \frac{4I}{m^3}
              =\limsup\mathbb E_{a,b} f(a,b)
              \ \le\ \frac{239}{320}=0.746875.                   \tag{1}
$$
This is an upper bound on the intercalate fraction under the signing hypothesis. It supplies neither a lower bound nor a contradiction for all such tables.

## 2. A local obstruction on three labels

Call a pair high if $f\ge1-\theta_m$, with $\theta_m\downarrow0$ sufficiently slowly. Write $N(a)$ for the high neighbours of $a$. A letter $a$ acts in either direction by its actual matching $M_a$ from rows to columns. Words are in traversal order. Two distinct letters may interchange at a vertex if it lies on an intercalate between them. The paths in both orders then exist and have the same endpoint. For high pairs this fails at most $\theta_m m$ times on either part.

Use ordered records $(x,a,b)$ of a row and two different symbols. For a path $bab$ starting at $x=x_0$ write its successive vertices as
$$
                       x_0,\ y_1,\ x_1,\ y_2.
$$
When present, let $c$ be the **actual** label at $(x_0,y_2)$. Apart from $O(mH)$ records all these entries are present. Each missing step costs at most $mH$ by fixing both labels and inverting the prefix at fixed labels, then summing over the missing incidences of the tested label. For the endpoint hole use [odd short (1)](odd-short.md), or note that the hole and $b$ determine the first and last edges and hence the middle label $a$.

The case $c=a$ is precisely an intercalate return for $a,b$ at $x_0$, and $c=b$ is impossible. In the nonreturn case the pair $b,c$ also fails to return at $x_0$. Indeed the $b$-edge to $y_2$ comes from $x_1$, so a return for $b,c$ would force $c$ on the $a$-entry $(x_1,y_1)$. The map
$$
                 (x_0,b,a)\longmapsto (x_0,b,c)                   \tag{2}
$$
is injective on the records in question. Given the right side, recover $y_2$, then $x_1$ by the inverse $b$-match, and read $a$ at $(x_1,M_bx_0)$. Thus **both** the original nonreturns with high $a,b$ and those with high $b,c$ cost $o(m^3)$ records. No assertion about $a,c$ is needed.

For every fixed $\xi>0$, all but $o(m^3)$ of these nonreturn records satisfy
$$
              |N(a)\cap N(b)\cap N(c)|\le (1/2+\xi)m .            \tag{3}
$$
Here is the proof. If the intersection $S$ is larger, seek $r,h\in S$ with
$$
                        M_r x_0=M_h x_1=z .
$$
We want to transport the equality of endpoints of $bab$ and $c$ from $x_0$ to $z$ by $r$, and compare with the paths from $x_1$ by $h$. For each of the two starting rows, require a helper letter to interchange successively past the three letters of $bab$ and also separately past $c$. The starting vertices of these tests are along the original word, **before** the helper is applied.

To check all exceptional counts, discard $O(mH)$ records so $bab$ exists also from $x_1$, writing its next three vertices $y_2,x_2,y_3$. For fixed $a,b$ every prefix of the alternating path is injective on its domain. Hence each tested vertex and its tested letter from $a,b$ have at most $m$ preimages among the records. The same holds for $(x_0,c)$ by (2), and for $(x_1,c)$ because given also $b$ one recovers $y_2=M_bx_1$, $x_0=M_c^{-1}y_2$ and then $a$. On either part the total number of failed interchanges for high pairs is at most $\theta_m m^3$. Thus over all records the total number of unusable helper choices in $S$ in the eight tests is $O(\theta_m m^4)$. Outside $o(m^3)$ records each starting row has more than $m/2$ good choices when (3) fails. The required images intersect by injectivity at each row. This avoids conditioning on a single rare equality of two helper images.

For a good helper $r$, moving $r$ from the beginning of $r\,bab$ to its end gives $bab$ at $z$ ending at the $r$-image of the original endpoint. Likewise for $c$. The two endpoints at $z$ therefore agree. Apply the same swaps from $x_1$ with $h$ and use injectivity of $h$. We conclude that $c$ occurs also at $(x_1,y_3)$. This gives the array
$$
 \begin{array}{c|ccc}
       &y_1&y_2&y_3\\\hline
   x_0 & b & c & *\\
   x_1 & a & b & c\\
   x_2 & * & a & b
 \end{array}                                                       \tag{4}
$$
with rows and columns each distinct. For instance $x_2=x_0$ would give $a=c$ at $y_2$. Distinct columns follow from the $b$ matching.

Both stars are present off $O(mH)$ records. The bottom left one uses the three-edge path $aba$ from $x_2$ through $y_2,x_1$ to $y_1$. Its endpoints and $a$ recover $b$ and also the original record by inverting the prefix. The top right one uses **$cbc$** from $x_0$ through $y_2,x_1$ to $y_3$. Its endpoints and $c$ recover $b$ and then $a$ by (2). In particular no five-edge endpoint bound is being assumed.

Normalize the three column signs to put $+1$ on the diagonal. The three off-diagonal pairs are skew by $b$. Write the three upper entries in positions $01,12,02$ as $u,v,w$. The $c$ test gives $uvw=-1$ while the $a$ test gives $(-u)(-v)(-w)=-1$. This contradiction proves (3).

## 3. Shared graph inputs and the non-strict bound

For convenience we give the input checks used below. Choose the high threshold slowly enough using [odd row sums (7)](odd-row-sums.md). All but $o(m^2)$ pairs are high or have $f\le1/4+o(1)$, with uniform errors. Also all but $o(m^5)$ ordered five-tuples of distinct labels have sum of their ten weights at most $9+o(1)$, by [five swaps (1)](../five-swaps.md).

For the latter claim, independently sample five labels and a row. Trace the doubled word $12345\,12345$ after completing each matching individually. Pair off the copies in order by ten swaps, each required to be on an original intercalate. Since each prefix is a bijection, conditional on the letters the union bound gives success probability at least one minus the sum of the ten swap failure fractions, truncated at zero. Success gives a closed walk of positive sign. Every initial step is actual since every cancelled pair has at least one occurrence involved in a previous successful swap, and all unchanged steps retain their edges. The five matched rectangle tests on corresponding edges of the halves would instead give negative sign by cancellation of the five antipodal factors. For each missing antipodal pair the five-step path uses **five separate formal labels**, so the hole and first four labels recover the last and the start, costing at most $Hm^4$ records. Coincident matching edges require a four-step return with separate formal labels, costing at most $m^5$ records per position. This checks the mean positive excess bound $5H/m^2+5/m$ in five swaps. In particular nine high edges force the tenth weight to be $o(1)$ outside the exceptional tuples.

Every induced subset of linear size has ordered mean weight at most $3/4+o(1)$. Here is an alternative verification of [five swaps §6](../five-swaps.md). Sample $k$ distinct vertices in that subset for fixed $k$. With probability tending to one all the pair and five-vertex bounds hold. On this sample maximize the weighted ordered edge sum over probability vectors on the vertices, with no loops. All vertices of positive mass have weighted degrees equal to the maximum by first variation. If the support contains a high four-clique, the sum of its four degrees is at most $3+o(1)$, by testing all fifth vertices and bounding the internal sums individually by three. Otherwise the high edges have ordered mass at most $2/3$. Indeed on the high graph alone one may transfer all mass of one nonadjacent positive vertex to another without decreasing the objective, stopping on a clique of size at most three. It follows that the original objective is at most $1/4+(3/4)(2/3)+o(1)$. Apply this to uniform sample weights, average and send $k$ to infinity. The same sampling argument gives high density at most $1/2+o(1)$ on a linear subset with $o(m^3)$ high triangles.

## 4. Trimming and anchors

Suppose along a subsequence the global mean exceeds $239/320$ in the limit. Repeatedly remove a vertex of current weighted degree below $(59/80)l$ where $l$ is the current size. The process must stop with a set $U$ of size $l\ge(43/50)m$. Otherwise apply §3 at size $\lfloor(43/50)m\rfloor$. Adding the ordered weights removed gives an upper limit at most
$$
     \frac{59}{80}\big(1-(43/50)^2\big)+\frac34(43/50)^2
                  =0.746745<239/320.
$$
Write $u=l/m$. On $U$ every weighted degree is at least $(59/80)l$, so apart from $o(l)$ vertices each high degree is at least $(13/20-o(1))l$, since $59/80=1/4+(3/4)(13/20)$. Call a vertex typical if it has this bound and only $o(l)$ exceptional pairs in §3. Choose uniform errors by averaging. Pass to a further subsequence for the following alternatives.

**Case A.** There are $\Omega(l^4)$ high four-cliques. Choose one on typical vertices such that its five-vertex estimate holds with all but $o(l)$ extra vertices and on each of its four triangles with all but $o(l^2)$ further pairs. Averaging the exceptional five-tuples permits this. Almost every outside vertex has at most three high neighbours on the clique. The sum of the four weights is at most $3+o(1)$ and at most $5/2+o(1)$ if it has at most two high neighbours, outside the pair exceptions. The mean is at least $4(59/80)=2.95$. Thus at least a fraction $9/10-o(1)$ has exactly three high neighbours. Split those vertices according to the omitted member and take the largest class $C$, of relative size $\lambda=|C|/l\ge9/40-o(1)$. Two members together with their three common high anchors have nine high edges. Hence the mean internal weight of $C$ is $o(1)$.

Almost all members of $C$ have internal weighted degree $o(l)$ and are typical. For such a vertex its missing high neighbours **outside** $C$ in $U$ have count at most $(r+o(1))l$, where
$$
              r=\tfrac43(21/80-\lambda)\le1/20+o(1).
$$
Indeed each such nonexceptional miss loses at least $3/4-o(1)$ from the potential weight $(1-\lambda)l$ outside. Any three of these typical members therefore have common high neighbourhood of size at least
$$
            (1-\lambda-3r-o(1))l
                       \ge (5/8-o(1))l .                           \tag{5}
$$
This uses the same $\lambda$ in both terms, with $1-\lambda-3r=3\lambda-1/20$.

**Case B.** There are $o(l^4)$ high four-cliques. There are $\Omega(l^3)$ high triangles by the high degree bound, or by the last assertion of §3. Choose a triangle of typical vertices with $o(l)$ common high neighbours and with each of its edges in $o(l^2)$ high four-cliques. This is possible by averaging. Almost every vertex is high to at most two anchors. The mean number of such neighbours is at least $3(13/20)-o(1)=1.95-o(1)$. Thus a fraction at least $19/20-o(1)$ has exactly two. Split by the omitted member and take a largest class $C$. Here $\lambda\ge19/60-o(1)$ and only $o(l^2)$ pairs in $C$ are high since they would complete a high four-clique on the other two anchors. Hence the mean internal weight is at most $1/4+o(1)$.

Almost all members of $C$ are typical with internal high degree $o(l)$. Each has at most $(r+o(1))l$ non-high neighbours outside $C$ in $U$, where
$$
                       r=7/20-\lambda\le1/30+o(1).
$$
This uses the lower bound on high degree. Any three of these members have common high neighbourhood of size at least
$$
             (1-\lambda-3r-o(1))l
                        \ge(7/12-o(1))l .                          \tag{6}
$$
Indeed $1-\lambda-3r=2\lambda-1/20$. Even in (6) the relative size in the whole label set is at least $301/600-o(1)>1/2$.

## 5. Counting the chords in the largest class

In either case take the good members of $C$ from §4, excluding $o(l)$ exceptions. Let $w=0$ in A and $w=1/4$ in B. On the full denominator $m^3$, the records of §2 with $a,b$ good members and $a,b$ not returning at $x_0$ have mass at least
$$
                      (u\lambda)^2(1-w)-o(1).
$$
Diagonal pairs and missing paths or chords cost $o(1)$. Except for $o(1)$ additional mass, the chord label $c$ is non-high to $b$ by (2). For each good $b$ the number of such labels that are not good members of $C$ is bounded by $m-l+(r+o(1))l$. Thus by (2) the remaining mass with all three good is at least
$$
           u\lambda\,\big[u\lambda(1-w)-(1-u)-u r\big]-o(1).
$$
The bracket is bounded away from zero in both cases. In A it is at least $(43/50)(9/40)-7/50-1/20-o(1)=7/2000-o(1)$. In B it is at least $(43/50)(19/60)(3/4)-7/50-1/30-o(1)>3/100$ for large orders. By (5) or (6) these records violate (3) with, for example, $\xi=1/1200$. This proves (1).

The argument excludes a near-extremal **whole** table. On a smaller initial subset the helper images in §2 may be disjoint even for a common neighbourhood of positive relative density in the subset. The separate argument in five swaps §7 addresses such subsets.

## 6. Checks and scope

[Lean 4.36.0](OddCliques.lean) checks the trimming cost, the two anchor averages, the high degree threshold and the two final estimates simultaneously for the helper intersection and the surviving chord mass. All six declarations report only propext, Classical.choice and Quot.sound. These are limiting scalar inequalities. The combinatorial reductions are hand arguments.

[Finite checker](check_odd_cliques.py), seed 1157951, tests the paths on 259 full and damaged Latin boards, including an order-six noncommutative group table. It found 52,260 nonreturns with a present chord, 2,096 good helper pairs at 1,280 transported records, and 77 missing positions of each of the two star types. It checks injectivity of (2) and the hole charges separately. Among all 512 sign assignments on the completed three-by-three pattern, the number of the five tests satisfied was zero, two or four with frequencies 32, 320 and 160. The unsigned boards test the transport mechanism without assuming odd signs.
