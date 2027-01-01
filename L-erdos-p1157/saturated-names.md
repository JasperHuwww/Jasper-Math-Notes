# Finite group quotients near the half-density cap

[PROOF, provisional hand proof] We combine the two pinned charts with a count of **actual** rectangles over almost all choices of four base vertices. This avoids error accumulation from replacing every vertex in a fibre by a representative. The main dependencies are [unequal names](unequal-names.md), [pin profiles](pin-profiles.md) and [rectangle completion](rectangle-completion.md).

## 1. Statement

Let $T$ be a partial Latin table on three $n$-sets with $(1/2+o(1))n^2$ entries and $o(n^3)$ ordered occupied squares in **each** of the three orientations. In particular these hypotheses hold at that density with $o(n^3)$ unordered four-sets spanning at most seven vertices. Suppose in some possibly infinite group with bi-invariant distance we have
$$
                       d(a_x b_y,c_z)\le e<1/8                   \tag{1}
$$
apart from $o(n^2)$ actual entries, and any two distinct values of $c$ are at distance at least one. All quantities including $e$ may vary. There is no separation assumption on $a,b$.

After discarding $o(n)$ vertices per axis, the two relations of distance at most $4e$ on the first two axes are equivalences. On the third axis take equality of values. There is a finite group $L$ of order $m_*=o(n)$ and injections from these three sets of classes into $L$, giving new names $a'_x,b'_y,c'_z$ with
$$
                  a'_x b'_y=c'_z
                   \quad\text{on all but }o(n^2)\text{ entries}. \tag{2}
$$
Each retained class has size $(1+o(1))n/m_*$ uniformly, and all but $o(m_*)$ group elements are used on each axis. If the original group is abelian, $L$ can be taken abelian. We assert approximation in the incidence table. No embedding of $L$ as a subgroup of the metric target is required here.

For $e=0$ see [exact names](exact-names.md) for a subgroup and a statement about the universal presentation. At positive error a one-separated output **on actual vertices** contradicts $m_*=o(n)$. This special case strengthens the tolerance in [metric compression](metric-compression.md) in the subcubic half setting. The argument here uses all three subcubic counts.

## 2. Balancing all three sizes

Remove the errors, the exceptional vertices and the rounding losses in [pin profiles §§1–5](pin-profiles.md). In the resulting classes the triples lie above a partial Latin relation $B$. Write $u_i,v_j,w_k$ for class sizes, $M_{ijk}$ for the number of triples above an entry of $B$. All classes are nonempty. Every pair of names determines at most one third name.

By (4) of [unequal names](unequal-names.md) on each projection, with full restrictions, the mass law $2M_{ijk}/n^2$ has all three pair projections at unhalved $\ell^1$ distance $o(1)$ from the product of the two physical name laws. We may use masses $u_i/n$, etc., completing the negligible missing masses arbitrarily. In particular
$$
    \sum_{(i,j,k)\in B} |2M_{ijk}-u_i v_j|=o(n^2),               \tag{3}
$$
and similarly for the other two products. Pairs without a completion have total product mass $o(1)$ on each projection.

Under the normalized actual triple law, each of $u_i v_j,u_i w_k,v_j w_k$ divided by $2M_{ijk}$ tends to one in probability by (3). Thus $u_i/v_j\to1$ and likewise on the other axes. These statements compare just two names and so remain true under the **independent** physical name laws. There is a common $b$ with $u_i/b,v_j/b,w_k/b\to1$ in physical probability. For instance choose a slowly vanishing tolerance in the comparisons and fix a typical first name whose size works for both other axes. The remaining assertion for the first axis follows by comparison with the second.

Discard exceptional classes of total size $o(n)$ to obtain uniform relative errors $o(1)$ at size $b$. There are now $(1+o(1))n/b$ names per axis. In fact $b\to\infty$ by the last argument of [unequal names §7](unequal-names.md) applied to (4), since bounded fibres would allow testing individual positions. Pad the name sets to common size $m=(1+o(1))n/b$ with unused names. The induced table of represented name triples, again denoted by $B$, is missing $o(m^2)$ positions by (3), since deleting these vertices costs $o(n^2)$ physical triples. All three relative cut estimates persist, with the original physical scale. In particular $m=o(n)$. If $m$ stays bounded, a vanishing fraction of exceptions among names or among base cells means no exceptions eventually.

## 3. Testing whole rectangles of the names

For independent uniform $i,i',j,j'$ from the padded name parts, choose uniform physical vertices $x,x',y,y'$ independently from the corresponding classes. Empty names may contribute zero. Use $F$ for the remaining occupancy. We claim
$$
 \mathbb E_{i,i',j,j'}\left|
    \mathbb E_{x,x',y,y'\mid i,i',j,j'}
        F(x,y)F(x,y')F(x',y)F(x',y')-1/16\right|=o(1).           \tag{4}
$$
Indeed, the mixed law obtained by first choosing a uniform name then a uniform vertex is within total variation $o(1)$ of uniform on that axis by §2. Use the sign of the conditional error as a function of the four names and telescope each factor to $1/2$. When changing $F(x,y)$ freeze $x',y'$. All other factors are then separated unary tests in $x,y$ and the scalar sign depends only on their names. Apply (4) of unequal names, including its uniformity over the restrictions. The other changes are identical. Repeated names are allowed.

In particular almost every ordered rectangle of names has a realization on just two actual rows and two actual columns with **all four incidences present**. With the convention of [rectangle completion](rectangle-completion.md), on such a rectangle both $D_{ii'}(j)$ and $D_{ii'}(j')$ are at distance at most $2e$ from $a_x a_{x'}^{-1}$ by cancellation of the corresponding physical column coordinate. This gives (1) there with $h=4e$. The one-separated points used for that test are the third names themselves. Rectangle completion therefore proves (2) here, with $m_*=(1+o(1))m$. Each deletion of $o(m)$ names costs only $o(n)$ physical vertices and the $o(m^2)$ exceptional positions cost only $o(n^2)$ entries. This completes the proof.

## 4. A converse on the size scale

The restriction $m_*=o(n)$ by itself cannot be replaced by boundedness. For instance take the construction of [three stars](three-stars.md) at a growing group base. Any further product by an uncontrolled full Latin factor on internal coordinates preserves the scale of the upper count when matched endpoints over distinct base cells have differently coloured crosses. This witnesses the possibility of growing group quotients at the subcubic cap. The conclusion does not assert that a nontrivial quotient must be present.
