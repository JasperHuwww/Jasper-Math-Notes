# Resolving the false triangles on all six pair positions

[PROOF, provisional hand proof] We work on the original three parts. The rounding input is [crossing catalogue §1](crossing-catalogue.md). The ordered extension calculation is [crossing uniform §§2–3](crossing-uniform.md).

## 1. Records and hypotheses

Let $M$ be partial Latin on three $n$-sets with projections $F(x,y),G(x,z),H(y,z)$. Put
$$
 S=\{p=(x,y,z):FGH=1,\ p\notin M\}.
$$
The three actual entries and four new triples associated to $p$ are
$$
\begin{array}{lll}
 e_X=(a,y,z),&e_Y=(x,b,z),&e_Z=(x,y,c),\\
 r_X=(x,b,c),&r_Y=(a,y,c),&r_Z=(a,b,z),\\
 o=(a,b,c).
\end{array}                                                       \tag{1}
$$
Call $p$ admissible if $ab,ac,bc$ are all holes in their respective projections. In particular all three pairs of names on the axes are distinct. Each map $p\mapsto r_i$ is injective, since it is a matching reversal on the other two axes at $i$. For example at $z$ it sends $(x,y)$ to $(M_z^{-1}y,M_z x)$, with $M_z$ mapping rows to columns. An occupied pair among $ab,ac,bc$ gives a nonloop success in the corresponding orientation. Thus if $N(M)=o(n^3)$ unordered four-sets on at most seven points, only $o(n^3)$ records fail admissibility. In the free case there are none.

Suppose that $|M|=(\delta+o(1))n^2$ for fixed $\delta>0$, any two of $F,G,H$ have normalized cut discrepancy $o(1)$ from $\delta$, and
$$
 |S\setminus S_{\rm adm}|=o(n^3),\qquad
 \sum_{a,b,c}m(a,b,c)^2=o(n^4),\qquad
 m(a,b,c)=|\{p\in S_{\rm adm}:o(p)=(a,b,c)\}| .                   \tag{2}
$$
The last condition follows from ordinary octahedron count $o(n^5)$ by [prism overlap (2)](prism-overlap.md), hence at $O(n^2)$ witnesses subject to the inputs of [ordinary scarcity §1](ordinary-scarcity.md). We do not infer it from subcubic count alone. The discrepancy hypothesis holds at limiting density $1/2$ and subcubic count by the three half caps. The use of (2) below is to discard $o(n^3)$ records to have $\max m=o(n)$, by a slowly decreasing cutoff times $n$.

## 2. A resolution

There is a list of $(\delta^2+o(1))n$ classes partitioning all but $o(n^3)$ records of $S$. They are admissible. In each class all six lists
$$
                       xy,\ xz,\ yz,\ ab,\ ac,\ bc                 \tag{3}
$$
are separately repetition-free. Each class contains $|M|-o(n^2)$ records, uniformly after discarding exceptional classes. The leading number of classes is best possible.

Indeed all vertex degrees are $\delta n+o_{L^1}(n)$ by testing the uniform shadows against a full side and using equality of the two projections' degrees at each vertex. At any pair position the number of common neighbours in the other two projections is $\delta^2 n+o_{L^1}(n)$. At least one of the two projections is uniform, and one tests it against the fixed neighbourhood in the other as in [crossing uniform §1](crossing-uniform.md). On a positive site in (3) the multiplicity in $S$ is this codegree minus one. On a negative site the multiplicity is at most that codegree by the reversal bijection. In particular $|S|=\delta^3 n^3+o(n^3)$. Each class uses at most $|M|$ sites per positive role.

Give each remaining record one global vertex and make $J=\lceil\delta^2 n\rceil$ copies of the six site classes. For every choice of index and record use an edge of weight $1/J$ on its global vertex and six sites in this copy. The total load excess above one is $o(n^3)$, so reduce incident weights successively at overloaded vertices at this total cost or less. Two distinct positive sites determine the record if compatible. A positive and negative site do too. For example fixing $xy$ leaves $z$ free, and both $a,b$ are separately injective as $z$ varies. Every negative site reads at least one of them. Two different negative sites in a record determine $o$ and have codegree $o(n)$ by trimming (2). Pair loads involving the global vertex are at most $1/J$. Thus all pair loads are $o(1)$ and rounding applies at scale $n^3$. It preserves total weight to $o(n^3)$, proving the assertion by deleting $o(n)$ classes with excessive deficits.

## 3. What each class supplies

Use $P,O,R_i$ for the five sets of outputs $p,o,r_i$ on one class. All five are partial Latin. For example the $ab$ projection of $R_Z$ is clear, and its $az,bz$ projections are obtained from the positive $yz,xz$ lists by the actual matching. The same proof works cyclically. Both $M\cup O$ and $P\cup O$ are partial Latin, and at $\delta=1/2$ each misses $o(n^2)$ sites on every projection. At every pivot $i$ there is the simultaneous partial-map equality
$$
                         R_i=M_i P_i^{-1} M_i .                   \tag{4}
$$
Here the equality is label by label on the natural domain of the composition. At $Z$ it applies $a\mapsto y\mapsto x\mapsto b$.

Each new $o$ gives one designated Pasch with the three actual entries in (1). Each actual entry is used at most once in each of the three roles, so all but $o(n^2)$ are used exactly three times. The opposite side of this Pasch trade consists of $p,r_X,r_Y,r_Z$. Distinct records may share actual entries in different roles, so a simultaneous switch requires extra constraints.

### Uniform tests

For any prescribed $\exp(o(n^2))$ unit-bounded tests $\phi$ on records one can require in every retained class $I$
$$
 \sup_\phi\left|n^{-2}\sum_{p\in I}\phi(p)
       -\delta^{-2}n^{-3}\sum_{p\in S}\phi(p)\right|=o(1).          \tag{5}
$$
Use all independent choices of a test and a sign per index, summed on their own edges. This is $\exp(o(n^3))$ tests of bounded size. Real and imaginary parts suffice. Thus the sum of the suprema of unnormalized errors is $o(n^3)$, and one discards $o(n)$ indices. The trimmings and the ceiling in $J$ have this same total error.

For $P,R_X,R_Y,R_Z$, (5) gives the [star integral](crossing-integrals.md) comparisons in every orientation with reference bounded by $\delta^{-2}$ per table, by pulling back the catalogues along the four injections. They include the linear (H) bound on every Latin sublist of their union. The outer $O$ has reference $\delta^{-2}m$ up to negligible mass. Condition (2) alone gives no uniform constant for this last reference.

## 4. Simultaneous odd-group structure at one pivot

Take $F$ to be one of the two uniform projections, renaming axes if necessary. Let $\Gamma$ be a fixed group of odd order $k\ge3$, $D$ one representative from each inverse pair away from the identity, $l=|D|$, $t=kl$. One can group the classes of §2 into $(\delta^2/l+o(1))n$ assemblies, each with a common system of [group shifts](crossing-groups.md). At $z$ an assembly keeps some arms of $M_z$ and acts freely on their row endpoints by $\rho_z$. On that system let $T_{g,z}=M_z\rho_z(g)$. For every $g\in D$, a separate class of §2 has
$$
                        P=T_g,\qquad R_Z=T_{g^{-1}}.              \tag{6}
$$
In particular all $T_{g,z}$ have common domain and range and $T_aT_b^{-1}T_c=T_{ab^{-1}c}$ at this pivot. For $k=3$ each class has a three-cycle structure, and $P R_Z^{-1}P$ is the actual retained matching. The other two reversals still satisfy (4). Their shifts need not have order three.

Use $J=\lceil\delta^2 n/l\rceil$ indices. At each $z$ form ordered injections $i\mapsto(x_i,y_i,z)\in M$ indexed by $\Gamma$ with each tournament arc $i\to gi$ requiring $F(x_i,y_{gi})=1$. The record on an arc $i\to j$ is
$$
               p=(x_i,y_j,z),\qquad o=(x_j,y_i,c),
               \quad (x_i,y_j,c)\in M .
$$
Make one edge for each index and ordered injection. Its $k+5t$ vertices are

* one global vertex per arc record $p$, irrespective of index or direction,
* one actual arm vertex per tuple position at that index,
* the four sites $xy,ab,ac,bc$ for each arc, separate by site type, index and direction $g$.

Remove injections with any record excluded in §1. Within an injection global records are distinct. At fixed $g$ the $x_i$ and $y_j$ are separately distinct, as are $x_j$ and $y_i$, so all local sites of each type are distinct. Across injections, the arm constraint ensures both remaining positive positions $xz,yz$ for each $g$.

Give each injection at each index weight
$$
                   w=(k\delta^t(\delta n)^{k-1})^{-1}.
$$
Before deletion, at a fixed index the arm loads are $1+o_{L^1}(1)$ over actual entries, and at each $g$ the weight at $p$ is
$$
                     (\delta^2 n)^{-1}1_S(p)+o_{L^1}(1/n)
$$
over all triples. These are precisely the one-pin and two-pin estimates of [crossing uniform (3)](crossing-uniform.md). The weight at any specified $p$ is $O_{\Gamma,\delta}(1/n)$ by pinning both arms at a fixed label. The deletions therefore cost $o(n^2)$ per index. Since $Jl=\delta^2 n+O(1)$, the sum of global excesses is $o(n^3)$. For local sites sum the two-pin bound using the positive and negative site counts from §2. Again the sum of excesses is $o(n^3)$ and we trim.

For the pair loads use the following details.

* At fixed $z$ and fixed arc, each local site pins both arms. For $ac$ one knows $x_j=a$, hence $y_j$, and recovers $x_i$ by matching at $c$. The $bc$ case uses $y_i=b$ in the same way.
* Two sites on distinct arcs force at least three pins at fixed $z$, since the tournament uses no reversed pair. Summing over $z$ costs a factor $n$, giving load $O(1/n)$. On the same arc two sites recover $p$ or $o$, hence allow $o(n)$ records by (2), each of weight $O(1/n)$ at the given index.
* Two distinct arm vertices fix the index, label and two pins when compatible. An arm and site fix at least as much. A global record and any local vertex fix the index and give at least two pins at the record's label.
* Two distinct global records require distinct arcs at a fixed label. Three pins then give load $O(1/n)$ even summed over all indices.

All counts include only a bounded factor for assigning roles. Round on scale $n^3$ as before. Each selected injection covers $t$ global vertices, and the total uncovered is $o(n^3)$. Use (5) with separate tests per index and direction, summing over the arcs of that injection and scaling by $1/t$. Discard the whole index whenever one direction is exceptional. This proves (6) and preserves all the stated test conclusions. The separate row and column rotation tests of [crossing integrals §5](crossing-integrals.md) can also be retained by reading their pairs from $p$ and its actual arms.
