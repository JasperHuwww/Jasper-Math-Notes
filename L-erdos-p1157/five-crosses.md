# Five prescribed crosses on independent cells at any positive density

[PROOF, provisional hand proof] The positive assertion has no scarcity hypothesis. The version with zeros uses only the one-sided part of [moving glue §1](ramsey/moving-glue.md). The earlier [six-cross theorem](ramsey/cross-patterns.md) imposes all bits in the half regime.

## 1. Independent cells

Write $E\subset X\times Y\times Z$ for a partial Latin square with parts of size $n$, $F,G,H$ for its projections on $XY,XZ,YZ$, and $L(x,y)$ for the third coordinate of a cell. Fix $h\ge2$ and a tournament $T$ on $[h]$. For $|E|\ge\delta n^2$, at least $c(\delta,h)n^{2h}$ ordered tuples of cells $e_i=(x_i,y_i,t_i)$ satisfy
$$
 \begin{split}
 G(x_j,t_i)=H(y_j,t_i)&=1\qquad (i\ne j),\\
 F(x_i,y_j)&=1\qquad(i\to j\text{ in }T).
 \end{split}                                                     \tag{1}
$$
This specifies five of the six crosses per pair. All the cells, including those completing these crosses, can be required in the same arbitrary dense mark by applying the theorem to that mark.

Use the $2h$ independent parts $x_i,y_i$. For every ordered $i\ne j$ put in the two triple faces
$$
                   (x_i,y_i,x_j),\qquad (x_i,y_i,y_j).          \tag{2}
$$
Require $t_i=L(x_i,y_i)$ defined on each face. On the first impose $G(x_j,t_i)$, on the second $H(y_j,t_i)$ and, if $i\to j$, also $F(x_i,y_j)$. Use the [partite hypergraph removal lemma](https://arxiv.org/pdf/math/0503572#page=6) for this fixed 3-uniform hypergraph. If there are $o(n^{2h})$ assignments one can kill them all by deleting $o(n^3)$ triples on each face.

On the diagonal $t_1=\cdots=t_h=t$, both types of faces pass their symbol tests automatically. By [oriented stars §1](oriented-stars.md) at least $c' n^{h+1}$ such assignments pass the tournament tests, with distinct arms. A fixed triple in (2) determines $t$, one whole arm, and the other arm by matching uniqueness. Thus it belongs to at most $n^{h-2}$ of these assignments. The proposed deletions cannot kill the diagonals. This proves (1).

More generally start with any family of $\Omega(n^{h+1})$ diagonal assignments and impose **membership in its projection** separately on every face in (2). The same proof gives $\Omega(n^{2h})$ assignments. One may also include any other triple face with one variable each from three distinct roles. Fixing those variables and choosing $t$ gives at most $n\cdot n^{h-3}$ diagonals. An arbitrary joint condition on two whole cells need not be preserved by this argument.

## 2. Distinctness and the size of the configuration

Coincidences of the same coordinate between two of the $h$ initial cells cost $O_h(n^{2h-1})$, since each vertex occurs in at most $n$ cells. A completion vertex agreeing with an initial vertex in the same part has the same cost if the third role is fresh. For either incident role this equality forces an initial coincidence by Latin uniqueness. For two prescribed crosses missing the same part, use the other two coordinates to parameterize each initial cell. These $2h$ variables have counting measure dominated by the full product. With one differing variable left free, equality of completion vertices permits at most one choice. This also covers reversed crosses. Different missing parts need no comparison. Thus the guaranteed pattern, counting just the prescribed completions, has
$$
               h+5\binom h2\ \text{cells on}\ 3h+5\binom h2
               \ \text{vertices}.                              \tag{3}
$$
All labels in this count have their indicated types. For a dense linear triple system a tripartition with at least a $2/9$ fraction of transversal edges follows by averaging. Padding the parts and applying (1) gives the corresponding labelled containment with the same order of count.

## 3. Zeros in a larger host

Suppose now that $E\subset E^*$, with $N(E^*)=o(n^3)$ unordered sets of four distinct cells on at most seven vertices. Each pivot orientation has $o(n^3)$ ordered pairs of arms with both crosses occupied. Indeed the four cells form such a set and each set has boundedly many descriptions. First prescribe
$F^*(x_j,y_i)=0$ whenever $i\to j$. These constraints are on the faces (2). The bad diagonals cost at most $\binom h2 o(n^3)n^{h-2}$, so (1) still holds with the extra zeros.

One can now change **any subset** of the ones in (1) into zeros in $E^*$, retaining the other ones in $E$. Here is the full fibre argument for one change. Call one endpoint of the cross the output, in part $U$, and the second the test, in part $V$. Freeze the other $h-2$ cells and the coordinate in the third part of the test cell. The test determines its cell when defined. The output cell is a partial Latin table on its two other coordinates. Any other cross using the output has its other endpoint frozen. All remaining conditions use the position alone, or the test and at most one of the inputs. Individual cell restrictions have the same form. In particular no condition on the complete pair survives that reads the output and the test jointly. Coincidences can be ignored until the end.

Before the change there is positive mass with the tested shadow of $E^*$ equal to one. If after the change the mass vanished, averaging the frozen variables in denominator $n^{2(h-2)+1}$ would give fibres with positive old mass and vanishing new mass in denominator $n^3$. This contradicts [moving glue §1, (2)](ramsey/moving-glue.md) applied to the host shadow, with the position restrictions built into the partial table. Finite iteration proves the claim. The proof of this step does not transport arbitrary additional triple predicates from §1.

For $h=2$, permuting the parts and the two roles gives **all 63 patterns other than six ones** on a positive proportion of ordered pairs in every dense mark. When all six bits are prescribed, every one is occupied in the mark and every zero is absent even in the larger host. The same holds for any fixed $h$ if the zero slots include one tournament in a common projection plane. These conclusions concern the crosses of the initial cells only.

## 4. Substitution

The following further class allows the plane to vary. Start with singleton roles. At each internal node of a finite rooted tree put a tournament on its children and choose a projection plane. For roles in different children require one zero in that plane in the direction specified by the tournament. Other bits are arbitrary. A pair receives this rule at its least common ancestor.

First ask for the maximal pattern with just those zeros. The count is hereditary under passing to any dense mark of initial and completing cells. To see the induction, take an already proved pattern and substitute another proved pattern at one role. Freeze the other roles in an assignment of the first pattern. On a positive proportion of the frozen tuples the available set of cells for the replaced role has size at least $c n^2$, by averaging. Apply the second assertion inside that very set, taking the same ambient host for the zeros. All new cells retain every prescribed cross to the frozen tuple, since those tests were made separately on each possible substitute. This proves the claimed order of count, including successive substitutions at different roles. Finally apply §3 one change at a time to impose the additional zeros.

The common-plane restriction in §3 is therefore unnecessary for these compositions. For example, two groups can use different internal planes and a third plane between the groups. This proof does not cover every assignment of one zero per pair on three roles.

## 5. A four-face lift of an arbitrary list of triangles

Write $P_s a=t$, $T_s t=a$, $M_t a=s$ for the three partial operations of $E$. Use genuine triangles
$$
                     (a,s,t),\quad(r,b,t),\quad(r,s,c)             \tag{4}
$$
with $a\ne r$. A list $\mathcal L$ is any subset of these triangles. The four variables of the diagonal in §1 for $h=2$ are $(a,s,r,b)$. Each three determine the fourth. In the independent assignment use $(a,s,p,b)$ with $t=P_s a,\ z=P_b p$. The following four requirements are simultaneous on $\Omega_\delta(n^4)$ assignments if $|\mathcal L|\ge\delta n^3$. Each row asks that the resulting (4), specified by the four displayed coordinates, be in the **same list**.
$$
\begin{array}{c|c|c}
 \text{face}&\text{four coordinates in the order }(a,s,r,b)
                              &\text{common symbol}\\ \hline
 a,s,b &(a,s,T_b t,b)&t\\
 a,p,b &(a,M_z a,p,b)&z\\
 a,s,p &(a,s,p,M_t p)&t\\
 s,p,b &(T_s z,s,p,b)&z
\end{array}                                                       \tag{5}
$$
This is §1 with just the four projection conditions. It needs no initial theorem on stars. In particular both $t,z$ are symbols of original records at the same outer pair $(a,b)$. The last two records have common outer symbol $P_s p$. Their middle cells are respectively on the $t$ and $z$ matchings. After removing $t=z$ in $O(n^3)$ assignments these four records are different. Any extra mark on the original records, including a prescribed location for $(a,b)$ or for $c$, can be imposed by restricting the list before applying (5). In the few-four-set case each of the three outer pairs in (4) can be required absent even in $E^*$, after discarding $o(n^3)$ records. A completion on any outer pair costs one four-set on at most seven vertices with a bounded number of descriptions.

For each of the four roles, all but an arbitrarily small proportion of the records have at least $\eta n$ different extensions in that role, for some $\eta>0$ depending on the loss and $\delta$. Otherwise along a subsequence some $\Omega(n^3)$ records have $o(n)$ extensions each in a fixed role. Taking just those records in (5) contradicts the lower bound. In particular the same records may be good in all four roles. This argument counts extensions inside the original list.

The count does not specify $G(T_b t,P_s p)$. This test sees all four variables of (5). The diagonal itself has $p=T_b t$ and passes the test automatically, which does not make it an admissible face condition.

## 6. Three different projection planes on three roles

Here is a pattern not supplied by §4. Write
$$
          e_1=(a,s,t),\qquad e_2=(p,b,z),\qquad e_3=(r,d,c).
$$
In the denominator $n^6$, prescribe all 18 crosses except
$$
                         F(a,b),\quad G(a,c),\quad H(b,c).        \tag{6}
$$
There are $\Omega_\delta(n^6)$ solutions. In the setting of §3 we may require all three exceptions absent from the host, then change any other ones to zeros there. We may prescribe separate marks on the three initial cells if there are $\Omega(n^3)$ starting triangles (4) with those marks in order. In the unmarked case that count follows from §1 of [oriented stars](oriented-stars.md) at $h=2$.

Start with $p=r$, $s=d$, $z=t$. This is (4), so every positive test is a projection of one of its three cells. Impose the zeros in (6) on these starting assignments when applicable. We use tetrahedron removal three times. For each of the following rows, use the four free variables displayed as the four vertices. Use the other fixed variables in that row as parameters. Each table entry lists the free variables determining a whole cell by Latin uniqueness.
$$
\begin{array}{c|c|c|c|c|c|c}
\text{split}&\text{fixed}&\text{free}&e_1&e_2&e_3&
        \text{equalities still imposed}\\ \hline
s=d &\varnothing &a,t,r,c &(a,t)&(r,t)&(r,c)& p=r,\ z=t\\
p=r &s &b,t,d,c &(t)&(b,t)&(d,c)& z=t\\
t=z &e_3&a,s,p,b &(a,s)&(p,b)&\varnothing &\varnothing
\end{array}                                                       \tag{7}
$$
Each two-variable cell is a partial Latin table. At each split the two disjoint pairs give the same output on the starting diagonal. Every triple of free variables therefore determines the fourth there. The cell predicates fit into triple faces. So does every cross. In fact only the two cells with disjoint input pairs could need all four variables, and their outputs are in the same part, so no tested cross reads both outputs. A test on a proper subset of the four variables may be attached to a containing triple face. The tests can be different at each stage as functions of the free variables, with their meanings on the three actual cells unchanged.

Starting counts in the three rows are respectively $\Omega(n^3),\Omega(n^4),\Omega(n^5)$. In each row a positive proportion of the parameter choices have $\Omega(n^3)$ starting diagonals by the same uniqueness bound. Tetrahedron removal gives $\Omega(n^4)$ solutions per such choice. Parameters and free variables are recovered from the actual cells. This proves the assertion. Initial repetitions at intermediate stages do not impair the last step. Remove final coincidences as in §2.

This works for the three missing slots on the outer vertices of (4). Independently reversing any one of these missing slots is not justified by this proof. The pattern is also available as a node in §4, since it is hereditary on dense marks.

## 7. Splitting many equalities at once

Use a simple graph $D$ on $h$ roles with edges properly coloured by the three parts. An edge $ij$ of colour $U$ asks for equality of the $U$ coordinates of cells $i,j$. Allow a fixed arbitrary predicate on each individual cell, and arbitrary tests on pairs of coordinates of **different parts**, taken from any two cells. Keep all these predicates fixed. Write $M(D)$ for the number of ordered satisfying assignments, allowing accidental equalities. Put $s(D)=2h-|D|$ with $|D|$ the number of edges. Different roles can even use different partial Latin tables.

For a proposed first colour $Z$ require the following. For every nonempty subset of $l$ edges of this colour, the $2l$ endpoints span **at most $3l-2$ edges of all colours**. Call this the boundary condition. If it holds, then
$$
          M(D)\gg n^{s(D)}
                \quad\Longrightarrow\quad M(\varnothing)\gg n^{2h}.
                                                                    \tag{8}
$$
This statement also allows different first colours for **different connected components**. All constants may depend on the fixed graph and the initial lower bound.

### 7.1. The face loads

First use the same first colour. Remove its $k$ equalities. Use one variable per remaining $X$ or $Y$ coordinate, identifying those still constrained to be equal. There are $d=s(D)+k$ variables. Each cell now has two inputs and an output in $Z$. Every required test is on at most three variables since no test uses two outputs. Only the case $k>0$ needs proof, and then $d\ge4$ by simplicity. Attach tests to triple faces, padding smaller sets arbitrarily. We may also impose that **every** triple of variables occurs somewhere in the starting family.

The $k$ discarded equations each equate two Latin outputs on four distinct variables. Any three determine the fourth on that equation. In a subsystem of $l$ equations the boundary condition allows at most $2l-2$ internal identifications of inputs. At least
$$
                         4l-2(2l-2)=4
$$
variables thus occur just once in the subsystem, even if they occur again outside it. Fix any three variables. In each nonempty remaining subsystem peel an equation with a private variable outside the fixed three, setting aside this variable. Recover the set-aside variables in reverse order. In detail, an earlier private variable never occurs in a later equation. So when recovering a variable its three partners are already available. The load of a fixed triple is at most $n^{d-3-k}=n^{s(D)-3}$.

By partite 3-uniform removal the count after the split is $\Omega(n^d)$, since deleting $o(n^3)$ triples on each face cannot kill the starting assignments. For the next colour the remaining graph has maximum degree two. For $l\ge2$ its $2l$ endpoints span at most $2l\le3l-2$ edges. For $l=1$ use simplicity. We may therefore split the second and then the third colour, proving (8).

### 7.2. Working one component at a time

If components use different orders, freeze the other components as parameters. Each component with a valid first colour has at most $n^{s(D_0)}$ assignments, by the same peeling without fixing a triple, or by the trivial estimate for isolated vertices. Consequently a positive fraction in the product of those denominators has $\Omega(n^{s(D_0)})$ starting assignments for the active component. Tests with frozen cells become individual restrictions. Split the whole component by §7.1. Its replacement by isolated vertices gives the new exponent and permits iteration. In particular no pair of active output coordinates in different parts is needed in the same split.

### 7.3. Short sufficient conditions

A connected component with $v$ vertices and at most $v+1$ edges always admits a first colour. For $l\ge3$ each induced graph on $2l$ vertices has at most $2l+1\le3l-2$ edges. Indeed a spanning tree of the component has at most two extra edges. At $l=2$ the only obstruction is four vertices spanning at least five edges, hence exactly $K_4$ minus an edge. In this case the component consists of that core with trees attached. To see it, extend a spanning tree of the core to the whole component. The two unused core edges already account for all extra edges. Thus there is no other cyclic core. The two edges out of each degree-two core vertex in the core use the two colours other than that of the edge between the degree-three core vertices. Choose this last colour first. It has only one edge in the core, so cannot cover those four vertices. This includes trees on both sides of the missing edge.

More generally if the graph has no subgraph on $2l$ vertices with $3l-1$ or more edges for $l\ge2$, any colour works. At the opposite extreme a closed cubic component violates the boundary condition in every colour. The rule does not supply starting assignments. For example $K_4$ minus an edge itself already asks for the four-cell obstruction when realized without repetitions.
