# A common four-letter partition at the real rank threshold

[PROOF, provisional hand proof] This is a stability result on the actual partial Latin table. The witness budget here is subquadratic. The count of shadow triangles has an additional lower hypothesis at quadratic precision.

## 1. Statement

Use parts $X,Y,Z$ each of size $n$. Let $T$ be a partial Latin table with $M$ entries and $N$ unordered four-sets using at most seven letters. For any one pivot, say $Z$, let $F$ be the opposite $XY$ indicator, $f=2F-1$, $D_Z=\sum_z |T_z|^2$, and $Q_Z$ the ordered reciprocal count including repetitions. Define $G,g$ on $XZ$ and use the same conventions on $YZ$. Let $L$ count all triangles of the three shadows, including the actual entries. Suppose
$$
 \begin{split}
    &M\ge n^2/2-o(n^2),\qquad N=o(n^2),\\
    &r_Z=\operatorname{rank}_{\mathbb R} f\le n/4+o(n),
        \qquad L\ge D_Z/2-o(n^2),                                  \tag{1}
 \end{split}
$$
where the second line is required at each of the three pivots. These are ranks of the actual sign matrices. In the rank hypothesis one may even allow $o(n)$ **entries** of each matrix to be changed arbitrarily to reach the given rank, since this changes rank by $o(n)$.

Then on each part all but $o(n)$ letters can be partitioned into quartets. Up to deletion of $o(n^2)$ entries the table projects to a partial Latin table on these classes with $(1-o(1))(n/4)^2$ cells. Every retained cell carries exactly eight actual entries on the three quartets, using every letter twice. Each of the three pair rectangles of that cell has exactly the eight indicated pairs in the **original** shadow. Within each cell the two entries at every letter have both crossed pairs absent from the original table.

There is a further restriction between cells. Except on $o(n^3)$ ordered pairs of entries sharing a pivot and in different retained cells, **exactly one** of the two opposite crosses occurs in the original mark. This also holds in the retained mark with the same error. Thus almost all pairs of occupied quotient cells meeting at a pivot have the property for every common lifted pivot and every choice of the two lifted entries there. No assertion of a fourth entry in the original mark follows from these assumptions.

The intermediate estimates specify which pivots they use. See [quartet equality](quartet-equality.md) for the exact structure and the two-colour specialization. Under (1), [two physical outputs](quartet-frequencies.md) and [quartet transport](quartet-transport.md) further force one sign direction per quartet on each incident board, and a dense partial Latin quotient with all complete oddness tests exact after small deletion.

## 2. Most occupied edges have one partner with two holes

At any pivot satisfying the second line, [real shadow inertia (4)](real-shadow-inertia.md) gives
$$
          M+o(n^2)=Q_Z\ge L-D_Z/2+D_Z/(2r_Z).
$$
Here $M\le Q_Z\le M+4N$. Since $D_Z\ge M^2/n$, we have $M=(1/2+o(1))n^2$, $r_Z=(1/4+o(1))n$, $D_Z=(1/4+o(1))n^3$ and $L=D_Z/2+o(n^2)$. In particular the pivot degrees are $(1/2+o(1))n$ apart from $o(n)$ exceptions.

Join two distinct entries of the matching at $z$ if both crosses are **holes**. The resulting graphs have in total
$$
               \sum_z 2e_z = D_Z-2L+Q_Z=M+o(n^2)                 \tag{2}
$$
ordered edges, where $e_z$ counts unordered edges. Remove from each list every entry involved in any distinct reciprocal hit. This costs $o(n^2)$ entries over the lists. On a remaining list of size $m_z$ use the principal crossed sign matrix $V=(f(x_i,y_j))$. Its symmetric part is $I-A$, with $A$ the adjacency of the remaining hole graph. Its independence number is at most $r_Z$ by the identity restriction and the positive-index bound. Write $a_z$ for its edge count. Then $a_z\ge m_z-r_Z$. Summation and (2) give
$$
     \sum_z(e_z-a_z)=o(n^2),\qquad \sum_z(a_z-m_z+r_Z)=o(n^2).
$$
In a graph with $m$ vertices, $a$ edges and independence number at most $r$, let $t$ be the size of a maximal collection of edge-disjoint two-edge paths. Use their middle vertices and an endpoint of each unused edge as a cover. This gives $t\le a-m+r$. The unused edges form a matching. At most $3t$ of them meet vertices of those paths, so all but at most $5t$ edges are isolated edges. Thus on each remaining list we may take the isolated edges as a pairing $P_z$ with $b_z$ pairs, where
$$
        \sum_z (r_Z-b_z)=o(n^2),\qquad
        \sum_z (|T_z|-2b_z)=o(n^2),\qquad
        \sum_z (e_z-b_z)=o(n^2).                                   \tag{3}
$$
Here $b_z\le r_Z$ because representatives of the pairs form an independent set.

## 3. Row vectors, and why different pivot lists can be combined

Identify the pairs $P_z$ also with a matching on the rows. On the $2b_z$ selected positions the symmetric part of $V$ is a direct sum of matrices
$\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$.
The original rows of $f$ chosen by one representative of each pair are linearly independent by restricting to their matched columns. The span of the **sums of the two whole rows** in each pair has dimension at most $2(r_Z-b_z)$.

Indeed split the input coordinate space of $V^\top$ on this restriction into pair differences and pair sums. The kernel lies in pair sums by the quadratic form, so the images of the two spaces are disjoint, and the difference space has image dimension $b_z$. The restricted row sums span dimension at most $r_Z-b_z$. Extending to the full columns can add at most $r_Z-b_z$ dimensions since the selected columns already have rank at least $b_z$. This proves the assertion. Columns admit the identical proof.

Here is a general observation on an arbitrary graph $\Gamma$ on $X$. Write $W$ for the span of $f_x+f_{x'}$ over its edges, where $f_x$ is a whole row. Modulo $W$, rows on a connected component agree up to alternating sign and vanish on a nonbipartite component. For any union $S$ of components, at each $z$ the number of row vertices in $S$ covered by $P_z$ is at most
$$
          2\big(\dim W+\#\{\text{bipartite components in } S\}\big).
                                                                    \tag{4}
$$
Choose one representative in $S$ from each pair meeting $S$. They are independent before quotienting, even when their mates are outside $S$.

Suppose the $X$ degrees are $n/2+o(n)$ in mean absolute deviation. In our application this follows from §2 for the $X$ pivot. Define
$$
   \Delta=\frac1n\sum_x\left|\frac{|\{z:x\text{ is covered by }P_z\}|}{n}
                                   -\frac12\right|=o(1).
$$
Taking $S$ to consist of all nonbipartite components and all components of size at least five, (4) gives
$$
                         |S|\le 20\dim W+10n\Delta,                \tag{5}
$$
by averaging in $z$ and using at most $|S|/5$ bipartite components.

## 4. A single graph for all the pivots of this part

Write $p_{xa}=\Pr_z[xa\in P_z]$ for uniform $z$. With three independent pivots use their union as $\Gamma$. By §3 and (3), $\mathbb E\dim W=o(n)$, hence $\mathbb E|S|=o(n)$ by (5). A degree-three vertex of a four-vertex bipartite component can still occur in a star. To account for it, in **any** union of the sampled matchings a star with three leaves can cover at most one leaf per matching. We need the same restriction on other matchings too, so we argue as follows.

In a four-vertex star component let $a$ be its center. In a further independent matching $P_z$, if two of its vertices lie in distinct pairs, the representatives in this component can be chosen from those two pairs. A pair may occur in two components. Greedily choose components with two witnessing pairs, excluding at most two other components per choice. By independence and quotienting, each choice loses at least one dimension. Thus at most $3\dim W$ components are exceptional at any $z$.

Outside these exceptions a component with two vertices covered must have them paired to each other. In a four-vertex component the mean coverage is two up to the summed $n\Delta$ error. More explicitly, the expected sum over four-vertex components of the positive excess of the coverage over two is at most $6\dim W$. The expected number with coverage below two is therefore at most $6\dim W+n\Delta$. In particular this accounts for single external matches of a leaf. Outside these exceptions exactly one internal edge is used. Moreover an edge between two leaves in such a component contributes a row sum equal to twice a representative up to sign modulo $W$. Apply (5) to the union with this further $P_z$ to see that only $o(n)$ components in mean can acquire such an edge. A star would therefore require the center to be covered on almost all further pivots, contrary to its mean coverage $1/2$. In detail, the total expected leaf coverage over the stars is $3/2$ times the number of stars up to $n\Delta$, and the expectation at centers is half that number up to $n\Delta$. Their difference is at most four times the expected counts of the exceptional components just bounded. The expected number of stars is $o(n)$. This proves that a uniformly sampled letter has three different mates in three independent samples with probability $o(1)$.

For all rows with coverage probability at least $1/4$, let $t_x$ be the total mate probability outside the two largest atoms. The chance of three different mates is at least $(1/4)t_x^2$ by exposing them in order. Thus $\sum_x t_x=o(n)$. Choose $\theta\downarrow0$ sufficiently slowly and form the deterministic graph $\Gamma$ of pairs with $p_{xa}\ge\theta$. It misses only $o(n)$ in total probability. Its row-sum span satisfies
$$
                       \dim W\le\frac{2\sum_z(r_Z-b_z)}{n\theta}=o(n) .
                                                                    \tag{6}
$$
Indeed select a basis from the edge sums. Each member occurs with probability at least $\theta$ in a random $P_z$, where their number is bounded by the dimension estimate of §3. Apply (5). On the remaining components the two bipartition sides must have equal cardinalities with $o(n)$ letter exceptions. To see this sum the coverage probabilities on each side. Their difference in absolute value, summed over components, is at most the total missed endpoint mass, whereas each vertex contributes $1/2$ up to summed $n\Delta$. Hence the remaining components are pairs and balanced bipartite quartets.

On a pair almost every $z$ activates both or neither of the rows, with $1/2+o(1)$ activating both. On a quartet almost every $z$ activates exactly two rows, one from each side. Here and below the assertions hold in aggregate, or uniformly after dropping $o(n)$ further components. For the quartet use (4) or the representative argument above to exclude two pairs on the same component, then the mean coverage of two. By (3) the assertions remain true for the original $G(\cdot,z)$ activations. All but $o(n^2)$ of the ordered two-hole comparisons lie inside these components.

## 5. The common-neighbor identity

For distinct rows $x,t$ put $c_F(x,t)=\sum_y F(x,y)F(t,y)$ and define $c_G$ similarly. Let $h_Z(x,t)$ count $z$ where the two actual matched entries at $x,t$ have both crosses holes. Write $q_Z(x,t)$ for the corresponding two occupied crosses. At pivot $Y$ define $h_Y,q_Y$ in the same manner. Then exactly
$$
                  c_F-h_Y+q_Y=c_G-h_Z+q_Z .                       \tag{7}
$$
Indeed either expression counts the entries $(x,y,z)$ with $F(t,y)G(t,z)=1$ plus the same count with $x,t$ reversed. At a shared pivot each occupied cross contributes one. The total $q$-terms over distinct rows are $o(n^2)$.

In particular, on the four-vertex components from §4, the $F$ columns also activate **exactly two** vertices for almost all columns, and the $Y$-pairing is internal up to $o(n^2)$ errors. Sum (7) over ordered distinct vertices within these components. For $G$ the sum of $c_G$ is $2n$ per component up to aggregate $o(n^2)$ by §4, as is the sum of $h_Z$. For $F$ the sum of $c_F$ is at least $2n$ per component up to the same error, by convexity of $j(j-1)$ and the mean of two. The total available $h_Y$ from vertices of these components is just $2n$ per component up to $o(n^2)$ by (3) at $Y$ and the degrees. This forces equality to the same precision in both comparisons. In particular the summed squared deviations of the $F$ activation counts from two are $o(n^2)$.

On a two-vertex component $x,t$ from §4 the $G$ rows agree outside $o(n)$ positions. Thus $h_Y(x,t)=o(n)$, since an actual $Y$ pair giving two holes requires a position where the $G$ rows differ and the matching is injective. Since $c_G(x,t)-h_Z(x,t)=o(n)$, (7) yields $c_F(x,t)=o(n)$ and the $F$ rows are complementary outside $o(n)$ positions. These estimates are in aggregate before any exceptional pairs are dropped.

## 6. Combining the two partitions of one part

Take the $Z$ partition of $X$ from §4 first. Then apply the same proof at $Y$, choosing its threshold to tend to zero so slowly that the number of its threshold edges leaving the union of any individual $Z$ quartets, **summed over those quartets**, is $o(n)$. This is possible by §5, dividing the summed normalized boundary mass by the threshold. Thus except for $o(n)$ letters the $Y$ components meeting a $Z$ quartet stay inside it. Retain the $Z$ quartets. On the remaining letters retain the $Y$ quartets. By §5 with roles reversed all but $o(n)$ of these are unions of $Z$ pairs, since a split $Z$ pair would contribute $(1/2+o(1))n$ boundary comparisons. All exceptional components in these arguments have bounded size after the exceptions in §4 have been set aside. A component meeting a discarded letter can simply be charged to that letter.

The remaining $Z$ and $Y$ pairs form alternating cycles up to $o(n)$ unmatched letters. Consider consecutive pairs $x,t$ at $Z$, $t,a$ at $Y$, $a,b$ at $Z$. They exist except at $o(n)$ starting letters. The pairs cannot coincide by §5, since the $F$ rows agree on a $Y$ pair and are complementary on a $Z$ pair. The $F$ rows at $x,b$ therefore agree to $o(n)$ and the $G$ rows are complementary to $o(n)$. Equation (7) gives $h_Y(x,b)\ge n/2-o(n)$ using only nonnegativity of $h_Z$ and the negligible $q$ errors. Thus $x,b$ form a $Y$ pair apart from $o(n)$ starting letters by the total mass missed in §4. This yields alternating four-cycles. They have two activations on both sides for almost every opposite letter. We have obtained a common partition into quartets with both pairings internal up to $o(n^2)$ errors. Apply this to all three parts.

## 7. Actual eight-entry cells

For all but $o(n^2)$ pairs of quartets their $4$ by $4$ shadow matrix has every row and column of sum two. Indeed the assertion of two activations in §6 has only $o(n^2)$ exceptional choices of quartet and opposite letter. Discard triples involving leftover letters and all triples on exceptional pair rectangles. This costs $o(n^2)$ entries. Also flag every original entry without its three companions, one partner in each pivot matching using two holes and the same two other quartets. The number of flags is $o(n^2)$ by (3) and §6. Discard **whole** triples of quartets having an exceptional pair, a leftover, or a flag in the original table. For counting this loss, every affected occupied triple of full quartets contains at least one offending entry and has at most 64 entries. A pair rectangle not itself used by any entry in a given triple of quartets need not be checked.

Within each remaining nonempty triple of quartets, every active letter has degree two. It has at least two by its partner, and at most two by the pair rectangle. If there are $k$ active letters on each side there are $2k$ entries. Each pair of active sets exhausts the two neighbors per active letter. Hence $k\ne3$, since the remaining single letter on a side cannot have degree two on the remaining singleton. Also $k\ne1$, and $k=2$ would give full pair coverage on the active two-by-two rectangles, contradicting the two holes. Thus $k=4$. Every pair rectangle is exhausted, giving Latin uniqueness of the projected table. Its density follows by division by eight. The assertion on different cells follows by (3) and $N=o(n^2)$, since every selected two-hole pair stays inside a single cell. Losing $o(n^2)$ crossed positions can affect only $o(n^3)$ matched descriptions by Latin uniqueness. This proves §1.
