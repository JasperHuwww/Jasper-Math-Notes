# Intercalate links with half the positions marked

[PROOF, provisional hand proof] We apply [local triangles §§1–6](local-triangles.md) to the ambient table with one marked cell at the centre of a local triangle. This gives a structural alternative at the half threshold. The final density consequence in [four charts](four-charts.md) uses the separate group theorem. No group theorem is used in this note.

## 1. Statement

Let $T$ be an arbitrary partial Latin table on three sets of order $m$. Let $I$ be its number of intercalates. Suppose $E\subseteq T$ has density $1/2+o(1)$ in units of $m^2$, and the number $N(E)$ of four-element subsets spanning at most seven points is $o(m^3)$. Then
$$
                        \limsup 4I/m^3\le1/2.                      \tag{1}
$$
In the case of equality along a subsequence realizing this limit, the following conclusions hold there.

* The host has $m^2-o(m^2)$ occupied cells.
* Each part splits into two parts of size $(1/2+o(1))m$. Outside $o(m^2)$ cells the three class bits sum to zero modulo two.
* In each choice of a label part, almost all pairs of labels in opposite classes interchange on almost all starts in either of the other two parts. In the same class almost all pairs interchange on only $o(m)$ starts.

For the input on $E$ we use [half cap §§1,7](half-cap.md). All three marked shadows have vanishing cut discrepancy from half. In particular almost every vertex has marked degree $(1/2+o(1))m$. A nontrivial matched rectangle in any projection gives one of the counted four-sets, with bounded multiplicity. Applying the marked local triangle theorem to each choice of roles, the mean ordered triangle density touching a marked label in the local graph at the chosen vertex tends to zero. This last assertion needs only one marked incidence on the central vertex. Unmarked vertices of a local graph include labels absent at that vertex.

## 2. A marked extremal graph estimate

In a graph with vertex weights of total one, let $M$ have mass $1/2$ and let $U$ be the complement. Suppose no triangle touches $M$. Write $d$ for the ordered edge mass and $t_U$ for the ordered triangle mass on $U$ with full denominators. Then
$$
                         d+(2/9)t_U^2\le 1/2 .                    \tag{2}
$$
Indeed, transfer weight between two nonadjacent positive vertices of $M$ to eliminate one of them without decreasing $d$. This preserves $t_U$. Repeat to leave at most two vertices, of masses $a,b$ with $a+b=1/2$ (allow one zero). Their neighbourhoods in $U$ are disjoint independent sets, of masses $c,e$. Use the empty set for an unused vertex. With $r=1/2-c-e$,
$$
 d\le 2ab+2ac+2be+1/4-c^2-e^2
       =1/2-(a-c)^2-(b-e)^2
       \le 1/2-r^2/2 .
$$
Every remaining triangle has a vertex in the residual set of mass $r$. In particular $t_U\le3r$, proving (2). The bound is deliberately rounded down.

For a sequence of uniform graphs with marked fraction $1/2+o(1)$ and ordered triangle density touching the mark $o(1)$, (2) holds up to $o(1)$. Sample $k$ marked and $k$ unmarked vertices independently with replacement. Give each sampled position weight $1/(2k)$ and use the pulled-back graph, allowing no loops. For fixed $k$ the hypothesis of (2) holds with probability tending to one. The expected ordered masses are within $O(1/k)+o(1)$ of the original masses, by separating tuples of distinct sample indices. Use Jensen for the square, then send $k$ to infinity. This argument also applies in mean over the central vertex, since the abnormal marked fractions cost $o(1)$.

## 3. Balanced bipartitions on each link

For a fixed label axis let $G_t$ be the local intercalate graph on labels at vertex $t$ in one of the other parts. Mark its label $i$ precisely if the cell given by $t,i$ belongs to $E$. Use full denominators, even when the vertex has holes. Its ordered edge density averages to $4I/m^3$. Thus (2) gives (1). If the limit is $1/2$, the mean total ordered triangle density is $o(1)$, since the triangles meeting the mark already cost $o(1)$. Almost every graph has edge density $1/2+o(1)$. Indeed positive excess above $1/2$ tends to zero in mean by the triangle bound $2d^2-d$.

Each typical graph differs on $o(m^2)$ pairs from a complete balanced bipartition. Here is a direct proof. Delete $o(m)$ vertices with more than $o(m^2)$ incident triangles, using a slow tolerance. The neighbourhood of a remaining maximum-degree vertex has $o(m^2)$ internal edges. If that neighbourhood has size $\lambda m$, the number of edges across is at most $\lambda(1-\lambda)m^2$ and the sum of degrees on its complement at most the same quantity up to $o(m^2)$. The ordered count forces $\lambda=1/2+o(1)$ and both estimates tight. This gives the claim, assigning deleted vertices arbitrarily. All but $o(m)$ vertices of a typical graph have positive degree and must correspond to occupied incidences. This proves near-fullness of the host.

## 4. Agreement between different links

Take labels in $Z$ and use the local graphs on $Z$ indexed by both rows and columns. For any actual cell $(x,y,s)$ the star of $s$ in $G_x$ is **identical** to its star in $G_y$. Interchanging $s,i$ at one end of the actual $s$-edge is equivalent to interchanging them at the other end.

For a uniform pair $x,y$ this is an actual edge except with probability $o(1)$. Both stars differ from their respective ideal stars in $o(m)$ entries except with probability $o(1)$: the maps to $(x,s)$ and $(y,s)$ are injective and §3 gives $o(m^3)$ total star errors. An ideal complete bipartition is determined by the two classes consisting of an ideal star and its complement. Hence the two ideal graphs at $x,y$ have distance $o(1)$ in mean normalized Hamming distance. Averaging over one typical column gives a single balanced bipartition of $Z$ which approximates almost all row graphs. The triangle inequality gives the same conclusion for column graphs. Repeat for $X$ and $Y$. This proves the third conclusion of §1, by averaging first over the starting vertex.

## 5. The common table on two labels

Write $i(x),j(y),k(s)$ for the bits just obtained. For two actual entries $(x,y,s),(x',y,s')$ in one column, the local relation on the two rows is identical to that on their two labels. Both ask whether the two cells belong to one intercalate. Consequently
$$
                 i(x)+i(x')=k(s)+k(s')\pmod2
$$
except for $o(m^3)$ choices of $x,x',y$. For the label-side error use the injection $(x,x',y)\mapsto(s,s',y)$. It follows by taking a majority in each column that $i(x)+k(s)=j'(y)$ outside $o(m^2)$ cells. The row version gives $j(y)+k(s)=i'(x)$ with the same error scale. Thus $i(x)+i'(x)=j(y)+j'(y)$ on almost all row-column pairs, forcing both sides to agree with one constant off $o(m)$ exceptions. Changing a global choice of bit gives $i+j+k=0$ on all but $o(m^2)$ cells.

These arguments also apply to any fixed colouring of the whole host with subcubic monochromatic count in all projections. In that case the unmarked triangle theorem directly gives the negligible total local triangle mass and the graph bound, without the marked half condition of §2.
