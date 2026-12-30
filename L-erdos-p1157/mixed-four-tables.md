# Mixed four-table tests and subdivisions

[PROOF, provisional hand proof] The following criterion applies at
arbitrary density. It combines a finite mixed prism inequality with
the absolute-accuracy theorem. It parallels the subdivision argument of
[grid transfer §4](ramsey/grid-transfer.md), with a different minor and
a different counting conclusion. All repetition counts below are raw.

## 1. Four independent partial Latin constraints

Put one variable on each edge of $K_4$, in a set of size at most $n$.
At each vertex put a partial Latin table on the three incident variables,
with any choice of input and output slots. Call the number of simultaneous
assignments $Q$. For any one of the four tables $A$ let $\mathcal N_A$
count ordered pairs of ordered rectangles with matching entries, with
repetitions. Then
$$
                      (Q/n^3)^8\le\mathcal N_A/n^5 .               \tag{1}
$$
In particular $\Omega(n^3)$ successes can involve three auxiliary
tables unrelated to the host. This includes a test such as
$F(G(x,y),z)=H(x,J(y,z))$ with all expressions defined.

Choose notation in which the fourth vertex, different from the chosen
one, carries $B(x_1,x_2,x_3)$. Around the opposite triangle put
$A_i(y_{i-1},y_i)=x_i$ with cyclic indices. Take $A_1=A$. Let
$W(x_1,x_2,x_3)$ count the inner $y$ assignments. Since $|B|\le n^2$,
$$
            Q^2\le n^2\sum_x W(x)^2=n^2\operatorname{tr}(L_1 L_2 L_3)
$$
where $L_i((u,u'),(v,v'))$ indicates that $A_i(u,v)=A_i(u',v')$
with both defined. Each row or column has at most $n$ ones and
$\|L_i\|_F^2\le n^3$. Also
$$
       \|L_i L_i^\top\|_F^2=\|L_i^\top L_i\|_F^2=\mathcal N_{A_i}.
$$
Indeed expand at two pairs of rows and two pairs of columns. Reading
the first coordinates makes one rectangle, the second makes its
entry-matched copy. Consequently
$$
 \operatorname{tr}(L_1 L_2 L_3)^2
 \le n^3 \|L_1 L_2\|_F^2
 \le n^3\sqrt{\mathcal N_{A_1}\mathcal N_{A_2}} .
$$
Use $\mathcal N_{A_2}\le n^5$ by propagation around a rectangle from
one input of the second copy. This proves (1). The orientation of
$\mathcal N_A$ can be taken to match the proof. In fact changing it
permutes the three edge colours in the cube of eight constraints.

Each fixed cell in the chosen role allows at most $n$ extensions.
The other three constraints form a cycle and one free variable on it
suffices. Thus if $Q\ge\delta n^3$ the chosen role has $\Omega_\delta(n^2)$
cells of load at least $\delta n/2$. Every positive-density subset
of those cells has positive ordinary octahedron density by (1)
applied with that role restricted. Alternatively apply Gowers–Long
to this role once to obtain a chart of fixed positive density.

## 2. A connected diagram

More generally use $e$ ternary constraints, $v$ variables, each variable
occurring once or twice. At each node the three slots are distinct.
The edges of the connected intersection graph are the shared variables,
private variables being left implicit. Let the graph contain a
subdivision of $K_4$. If there are $\Omega(n^{v-e+1})$ simultaneous
assignments, then the table at any specified branch node of this
subdivision has $\Omega(n^5)$ ordinary octahedra. One may require
arbitrary additional restrictions on the counted successes.

For the counting upper bound fix the variables outside a spanning
tree and recover its edges from the leaves towards the root. This
uses only one choice per step. In the subdivision let $l$ be the
number of internal nodes. There are $6+l$ path edges and $4+l$
nodes. Contract it to a point and take a spanning tree after contraction.
Freeze the variables outside the specified paths and outside the
new tree, including private variables and any extra chord. Their
number is
$$
               v-(6+l)-(e-(4+l))=v-e-2 .                          \tag{2}
$$
For each choice the vertices outside the subdivision determine the
new tree edges by leaf elimination. Thus some fixed choice leaves
$\Omega(n^3)$ successes on the paths. Each internal path node now
has a fixed third input and gives a partial bijection between the
two path variables. Compose down each path, keeping the variable
at the chosen branch end on paths incident to it. Reindexing the
other tables by partial bijections preserves Latin uniqueness.
The specified branch role need not change coordinates. Every success
gives a distinct four-table assignment since the six path variables
recover all internal evaluations. Apply §1.

Any fixed bound on the number of completions of two slots at each
node is allowed, with the conclusion on a partial Latin layer of
the chosen node. Indeed colour the entries of each role separately
by the greedy conflict colouring for two common coordinates. A
bound $C$ gives maximum conflict degree at most $3(C-1)$.
Averaging selects one tuple of layers with positive normalized count.
No disjointness between roles is required.

## 3. Every connected simple cubic graph qualifies

Here is a direct proof. Take a cycle maximizing the size of the
largest component $B$ of its complement after its vertices have
been deleted. This size is positive, since a shortest cycle is
chordless and cannot span a cubic simple graph. Choose a vertex
of the cycle adjacent to $B$.

There can be no chord. Its two endpoints use all three incident
edges and are distinct from the chosen vertex. The chord and the
arc avoiding the chosen vertex would give a cycle whose complement
contains $B$ and the chosen vertex together. The same applies to
a path joining two distinct cycle vertices through another component
of the complement. Such a component, if present, must therefore
attach by just one edge, by simplicity of the cycle and cubic degree.
Its internal degree sum is three times its size minus one, so it
contains a cycle. Using that cycle instead leaves $B$ connected to
the entire original cycle, a contradiction.

Thus the cycle is induced and its complement connected. Use a tree
in that complement together with three edges to distinct cycle
vertices. The minimal subtree joining those vertices has three
leaves and one branching point, giving the required subdivision.
In particular a fixed connected linear triple pattern in which
each vertex has degree two has this kind of intersection graph.
For $e$ triples the counting scale in §2 is $n^{e/2+1}$.

## 4. Consequences for one host

If the designated role is a partial Latin host, a positive normalized
count in §2 implies the chart and rooted conclusions of
[ordinary scarcity](ordinary-scarcity.md), [signed boards](signed-boards.md)
and [small difference tables](small-difference-tables.md). In particular
one colour in every fixed finite colouring contains $\omega(n^2)$
sets of $k$ cells on at most $k+3$ vertices for every fixed $k\ge4$.
If $N=O(n^2)$ then the mixed count must be $o(n^{v-e+1})$ uniformly
over the other roles of fixed bounded load. For example all mixed
four-table tests of §1 have $o(n^3)$ successes in this case.

For an arbitrary linear triple system, to apply this to injective
copies of a pattern, randomly partition its ground set into $v$
named classes and keep copies respecting the classes at each variable.
This costs the fixed factor $v^{-v}$ in expectation. Each node
now uses an actual partial Latin table. Thus at quadratic count
every fixed connected linear pattern with vertex degrees at most
two and with a $K_4$ subdivision in its intersection graph has
$o(n^{v-e+1})$ injective copies. This includes every connected
linear pattern with **all** vertex degrees two, including planar
intersection graphs. The conclusion uses the maximum counting
scale. A lower bound of order $n^2$ for such patterns alone would
not give it.

## 5. Bounded-codegree links

Here is a link consequence in the conventions of
[grid Ramsey §1](ramsey/grid-ramsey.md). Fix $2\le t<r$ and an
$r$-uniform host on $n$ points with bounded $t$-codegree. For each
$(t-2)$-set $R$ use the same fixed diagram from §2. At one branch
node require an ordered triple of distinct points of a block
outside $R$, with the block containing $R$. The remaining roles
may vary freely with $R$ with bounded two-slot loads. Write $Q_R$
for the count. Suppose
$$
                       \sum_R Q_R=\Omega(n^{t+v-e-1}).
$$
Then in any fixed colouring of blocks one colour gives
$\omega(n^t)$ sets of $k$ distinct blocks on at most
$(r-t)k+t+1$ points for every fixed $k\ge4$.

Indeed each $Q_R=O(n^{v-e+1})$ by the spanning tree bound with
bounded loads, giving $\Omega(n^{t-2})$ qualifying links. At each
such link assign one containing block per ordered triple and split
the first role into boundedly many partial Latin layers as in §2,
additionally requiring a random three-part partition of the points
in the indicated order, and separating uses of the same block.
The partition retains a $1/27$ fraction in expectation. The extra
conflict degree is bounded by $r(r-1)(r-2)$ and the two-slot load
by the $t$-codegree times $r-t$. Keep a tuple of layers preserving
the order of the count. §§1–2 and the fixed-accuracy chart theorem
give a chart of uniform positive density in that link on cells
corresponding to distinct blocks.

Take a largest colour class of each chart, then one colour occurring
at $\Omega(n^{t-2})$ such links. By signed boards there are
$\omega(n^2)$ sets in each, uniformly by the sequence formulation.
The total point count is at most
$$
                (t-2)+(k+3)+(r-t-1)k=(r-t)k+t+1.
$$
Every set of blocks specifies at most $\binom r{t-2}$ possible
roots, and within a fixed link chart the cell-to-block assignment
is injective. This proves the claimed count, with the colour chosen
before $k$. No assertion for unrestricted links is used.

## 6. Mixed word counts at arbitrary length

The trace estimate in §1 also gives a length-uniform assertion.
For $h\ge3$ let $A_i(y_{i-1},y_i)=x_i$ be partial Latin tables on
a cycle, and let $q(x_1,\ldots,x_h)$ count realizations on the $y$
variables. Numbering cyclically, write $\nu_i=\mathcal N_{A_i}/n^5$.
Then for distinct $i,j$,
$$
       \frac{\sum_x q(x)^2}{n^{h+1}}\le(\nu_i\nu_j)^{1/4}.
                                                               \tag{3}
$$
In fact for $h\ge4$ we may replace the right side by the fourth
root of the product of **any four** of the $\nu_i$.

To see this put $D_i=L_i/n$. As rectangular operators they are
contractions by the row and column sums. We have
$\|D_i\|_F^2\le n$ and $\|D_i\|_{S_4}^4=n\nu_i$.
The left side is $\operatorname{tr}(D_1\cdots D_h)/n$.
For (3) apply Schatten Hölder with exponents $4,4,2$ on the two
chosen slots and a third slot, and $\infty$ elsewhere. For the
stronger version use $4$ on four slots. Equivalently group the
four selected contractions with the intervening factors in cyclic
order, use Frobenius Cauchy on the two halves, and apply the last
Cauchy estimate of §1 to each half. Unselected factors do not
increase any singular value. The same proof gives (1) with
$\mathcal N_A/n^5$ replaced by $\nu_i\nu_j$ for **any two** roles,
choosing the outer vertex off those roles.

Thus if just one slot is the actual host or one of its submarks
at $N=O(n^2)$, (3) tends to zero uniformly in $h\ge3$ and in all
other tables. If at least four slots are such marks the upper
bound is $\mathcal N_E/n^5$. Any further restrictions on the
assignments can only decrease the left side. For every fixed
$\epsilon>0$ this gives
$$
          n^{-h}\sum_{x:q(x)\ge\epsilon n}q(x)=o(1).
$$
The denominator is the full number of formal walks. When $h$ grows
the actual walks need not have positive density in that denominator.
For even $h\ge4$ on one table this is the upper-tail counterpart
of the conditional [word repetition test](word-repetitions.md).
Length two admits no such conclusion, since one can take the second
table to be the input transpose of the first and both outputs agree
on every allowed walk. A dense table then gives $\sum q^2\gg n^3$
by Cauchy.

## 7. Checks

[DATA] [Finite checks](code/check_codex_mixed_four_tables.py)
passed on 329 systems with 240 positive counts, 1,974 orientation
tests and 594 longer walk comparisons. Four binary vector spaces
attained equality. The nonseparating cycle argument and the number
of frozen variables were checked at 755 maximizing cycles on 331
cubic graphs, including a bridge example and the Petersen graph.
These calculations concern the finite inequalities and graph steps.
They do not test the asymptotic inverse theorem.
