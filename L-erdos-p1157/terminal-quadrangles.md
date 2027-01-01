# Completing every occupied cell by the quadrangle criterion

[PROOF, provisional hand proof] We distinguish two issues. A partial Latin table satisfying the quadrangle criterion need not come from a group in general. Here we have a near-full part and linear access from **each** vertex to pairs of vertices there. The extension to exceptional vertices and exceptional cells is exact.

## 1. Statement

Let $B$ be a sequence of partial Latin tables on $X,Y,Z$. Use the following three properties.

1. In a pair of complete rectangles on any two parts, agreement of the four outputs at three corresponding positions implies agreement at the fourth. All inputs and outputs are names in $B$. The rectangles need not share physical input coordinates.
2. There are lists $X_0,Y_0,Z_0$ of sizes $(1+o(1))m$ each such that the induced table has $(1-o(1))m^2$ entries.
3. For each vertex on any part there are at least $c m$ entries with both other vertices in the corresponding lists for a fixed $c>0$.

Then for all sufficiently late terms there is a group $G$ of order $(1+o(1))m$ and there are injections of the **entire** three vertex sets into it with
$$
                              A_x B_y=C_z                         \tag{1}
$$
on **every** entry. The group is isomorphic to the group presented by the table with any two pins in different parts. For bounded $m$, after passing to fixed list sizes the lists already give a full Latin table and (3) and Latin uniqueness forbid outsiders. We prove the growing case.

## 2. First fit on the large lists

Use the Hamming argument of [rectangle completion §§2–3](rectangle-completion.md). We spell out why no preliminary group labelling is needed. Trim or pad the three lists to common order $m$ up to $o(m)$ changes, losing $o(m^2)$ entries and $o(m)$ partners per vertex. Complete the rows to permutations $R_i$ from columns to symbols. For typical rows $i,j$, $D_{ij}=R_i R_j^{-1}$ sends a symbol on row $j$ to that on row $i$ at the same column, except on $o(m)$ symbols. The exceptional sizes can be taken uniform over the typical rows by discarding $o(m)$ rows.

For almost every $i,j,k,t$ fit $l$ and $v$ from
$$
             B(j,v)=B(k,t),\qquad B(i,v)=B(l,t).
$$
All four are actual entries and $i,j,k,l$ are typical, by the injective counting at (4) there. For each common input symbol $w$ to $D_{ij},D_{lk}$ with the four needed cells present, compare the rectangle on $i,j$ using $v,R_j^{-1}w$ with the one on $l,k$ using $t,R_k^{-1}w$. Property 1 forces the same fourth output. Thus $D_{ij}$ and $D_{lk}$ have Hamming distance $o(1)$ and $D_{ij}R_k$ is $o(1)$ from $R_l$. This is precisely (3) of rectangle completion.

For clarity, the group step uses a symmetric dense list of pairs $(i,j)$ for which $D_{ij}$ acts up to $o(1)$ on all but $o(m)$ typical rows, with uniform errors. The partial action is injective since different typical rows have distance $1-o(1)$. Discard another $o(m)$ rows so each retained one has all but $o(m)$ partners on the list. Each word of at most twelve such permutations still acts approximately on almost the whole retained row list. Two such words are at distance $o(1)$ or $1-o(1)$ by comparing them on a common row. Each is $o(1)$ from a word of length at most two, by using a single fitted row comparison and splitting the resulting difference through a common partner. As in §3 there, identify words of length at most two at distance below $1/2$ and multiply by reducing concatenations. The preceding gap and bi-invariance give well-defined multiplication, associativity and inverses. The order is at most $(1+o(1))m$ by disjointness of the approximate actions on ordered row pairs for different classes.

Fix a typical row $o$. The classes $A_i=[R_i R_o^{-1}]$ are all distinct, using the common-partner splitting even for unlisted pairs. Choose a column $t_0$ on which almost all of these rows are defined, so that for almost all $(i,t)$ the two symbols $B(o,t), B(i,t)$ occur in column $t_0$ on typical rows $k,l$, respectively. We may also require the four cells to be actual and $o$ itself to have negligible holes. Indeed the images of both symbols over uniform $t$ are uniform before excluding holes, and the losses at $t_0$ are $o(m)$. The same quadrangle comparison now gives $R_i R_o^{-1}\simeq R_l R_k^{-1}$. Naming a symbol in column $t_0$ by its row class, and a column $t$ by the name of $B(o,t)$, gives three injections with (1) on almost all positions. This proves the claimed initial fit.

Trim further to lists $X_*,Y_*,Z_*$ using only original vertices, with all but $o(m)$ members retained on each axis. We can require the correct-entry relation on these three lists to miss only $o(m)$ positions at **each** retained vertex relative to the group table, uniformly. Use the total error $o(m^2)$ and delete vertices with excessive incident error on any axis. Linear access to pairs in the lists persists by Latin uniqueness.

## 3. Every vertex has a unique name

Use cyclic labels $A_x,B_y,C_z^{-1}$ so a cell has product one, and call the group values of vertices in cyclic order $x,y,z$ for this paragraph. On the board of the last two axes the first output value is $z^{-1}y^{-1}$. For an arbitrary first-axis vertex $s$, take **any** incident pair from $Y_*,Z_*$. Denote their values by $y,z$ and propose $x=z^{-1}y^{-1}$ for $s$.

For independent uniform group values $a,u$, with probability $1-o(1)$ there is a rectangle on the last two axes having outputs
$$
                 \begin{pmatrix}s & a\\ u & b\end{pmatrix},
                 \qquad b=a x^{-1}u,                              \tag{2}
$$
where the other three outputs denote the corresponding named vertices of $X_*$. Indeed place $a$ at $(y,z_2)$ and $u$ at $(y_2,z)$. In the group table $z_2,y_2$ are independent uniform, so the two individual line bounds and the overall missing fraction suffice. The fourth value is $z_2^{-1}y_2^{-1}=a(yz)u$. All three cells besides the given one belong to the correct-entry relation. The error is uniform over the starting incidence.

Two proposals for the same $s$ allow the same $a,u$ in (2). The quadrangle criterion at $b$ forces equal proposed values. Two vertices with the same proposal have the same $a,u,b$ on some such rectangles, so the quadrangle criterion at the first corner forces the vertices to coincide. Existing typical names are unchanged because each typical vertex has correct incidences. Use all three cyclic orders. We now have injections on the entire vertex sets and the equation on all entries with at least two typical vertices.

## 4. Even an entirely exceptional entry

Start with any actual entry $(s,y,z)$, now using letters for vertices, and let $x_0$ be the value proposed for $s$ by the group values of this particular pair. The vertex $y$ supplies $\Omega(m)$ choices of a typical $z_2$ with typical output $a$ and $z$ supplies $\Omega(m)$ choices of a typical $y_2$ with typical output $u$. Both adjacent equations are correct by §3. Choose these two entries independently and uniformly. Each of $a,u,y_2,z_2$ has point probabilities $O(1/m)$ by Latin uniqueness. The opposite pair $(y_2,z_2)$ is therefore correct in the typical region with probability $1-o(1)$ and gives value $a x_0^{-1}u$.

Also the pair $(a,u)$ is dominated by a constant times uniform on $G^2$. Apply (2) to $s$ at one of its original typical incidences and to these same $a,u$. With probability $1-o(1)$ that rectangle exists as well. The two rectangles agree at $s,a,u$. Agreement at the fourth corner gives $x_0=x$, the established value of $s$. This handles **every** entry separately without a union bound, since the argument supplies a completion for each one.

## 5. The presented group

Return to convention (1) with third labels inverted back. Identify each axis with its group subset. Choose any pins with input group values $a_0,b_0$. Replace the three lists of values by $a_0^{-1}a,b b_0^{-1},a_0^{-1}c b_0^{-1}$. The normalized universal presentation $U$ then has a homomorphism to $G$. Its image contains almost every group element, hence is the whole group.

In $U$ denote the actual generators by $A_a,B_b,C_c$ using these normalized indices. For typical rows $a,a'$ the element $A_a A_{a'}^{-1}$ depends only on $g=a(a')^{-1}$. Indeed at almost every common column their difference is $C_{gw} C_w^{-1}$ with $w=a'b$. Any two presentations of the same $g$ thus have a common such $w$. Every $g$ is represented since the typical row list is almost full. Denote the element by $\phi(g)$. To multiply $\phi(g)\phi(h)$ choose $t$ so that $ght,ht,t$ are all typical rows. Telescoping gives $\phi(gh)$. The map back to $G$ sends $\phi(g)$ to $g$.

It follows that $A_a=\phi(a)P$ for a fixed $P$ on typical rows. For typical columns and symbols we have
$$
                    \phi(c)^{-1} C_c=\phi(b)^{-1}P B_b
$$
when the corresponding typical cell is present. Every typical column has all but $o(m)$ typical symbols as neighbours, and conversely. This bipartite graph is connected, giving a common value $Q$. Thus $B_b=P^{-1}\phi(b)Q$ and $C_c=\phi(c)Q$ on those lists. The formulas on all three parts extend to every vertex using one incidence with typical partners. The two pins imply $P=Q=1$. Hence $\phi$ generates $U$ and is inverse to its map to $G$. For different pins or a cyclic change of axes use the cyclic convention and normalize the corresponding two inputs.

## 6. Consequence at an unknown positive extremum

Take free tables extremal for positive fixed weights as in [extremal names §1](extremal-names.md), with positive limiting normalized density. Pass to the linear minimum-degree core of §2 there, allowing also the negligible deletions specified there that preserve a fixed linear degree floor. Let $K=\mathcal N/n^4$ in the starting table. Suppose $K=o(n)$. This last assertion in the free setting follows conditionally from [ordinary scarcity §1](ordinary-scarcity.md) with its stated inputs. The following reduction with $K=o(n)$ as input is separate from those results.

Apply [bounded octahedra §1](bounded-octahedra.md) regardless of the growth of $K$. With $M=\lceil K\delta^{-16}\rceil$ for the current degree floor $\delta n$, the terminal table has at most $M=o(n)$ names per part. Hence a random physical vertex has a diverging fibre size in probability, since fibres of size at most $l$ together cost at most $lM$ vertices. By [extremal names §4](extremal-names.md) there are lists of typical names of sizes $(1+o(1))m$ with a near-full induced table. They contain all but $o(n)$ physical vertices per part and have individual sizes $(1+o(1))|i|/m$ uniformly on part $i$. This gives property 2, and the merging rule gives property 1.

For **each** terminal name, use a single physical vertex with this name. At least $\delta n-o(n)$ of its incident entries have both partners typical. A fixed typical name on the first partner axis costs at most $(1+o(1))n/m$ entries, by linearity. Thus at least $c m$ different name entries have both partners typical. This proves property 3 even for a class of one physical vertex. There is no need to assume that all name classes were typical or to choose a growing random sample simultaneously covering all names.

It follows that for all sufficiently late terms:

* The terminal classes are precisely the same-part equality classes of the group presentation. Equal pairs have **unpinned** proof cost at most $D_*$ in [bounded octahedra (1)](bounded-octahedra.md), hence at most $\exp(O_\delta(1+K))$. Unequal classes are separated by an exact group reading, so the cost between them is infinite. This also proves independence of all merge choices.
* The normalized group has order $(1+o(1))m=O_\delta(K)$, and each physical vertex law and pair law on entries are asymptotically uniform on the respective group or group square. This follows by the typical-class conclusions above and (5) of extremal names. In particular every generator equality can be found by finite tests. Detect distance eight by comparing pages, distance ten by (2) of [eight-ten](eight-ten.md), and then perform the two closure operations. The running time for these partitions is polynomial in the table size by explicit listing. The length bound can be much larger than the running time for equality detection.

The same applies to the near-half regime of [scale dichotomy](scale-dichotomy.md) with minimum degree $\delta n$ and $K(1+N/n^2)=o(n)$ for $N$ witnesses. Indeed the sublinear-alphabet condition in that result then provides property 2 and the same typical-class estimates. In particular this covers $N=O(n^2)$ at half density using ordinary scarcity. If first passing to a core, one may equalize the parts by discarding $o(n)$ further vertices while retaining a fixed degree floor.

## 7. A simultaneous deletion range

At either extremum in §6 one may apply [robust ten](robust-ten.md) with $\epsilon=\epsilon_n\to0$, keeping its fixed lower degree parameter. Apply §§1–5 here to its terminal table from §4, using the same volume argument on $T_0$ as in §6. This time **all** the further deletions there give the very same terminal presentation and the very same equality classes on the remaining vertices. No repetition of the limiting argument over choices of further deletions is needed. A proof length bound is given there, still $\exp(O_\delta(1+K))$.

For instance if $K=o(\log n/\log\log n)$, take $\epsilon_n=1/\log n$ for large $n$. Formula (1) of robust ten gives $\rho=n^{-o(1)}$. Thus, after preliminary negligible losses, the partition simultaneously persists under $n^{2-o(1)}$ further entry deletions and $n^{1-o(1)}$ further vertex deletions in the indicated budgets, provided the retained minimum degree is large enough. Every same-class pair has $n^{1-o(1)}$ entry-disjoint proofs by the greedy deletion argument in [bounded octahedra §4](bounded-octahedra.md). No such growth rate for $K$ follows from the qualitative scarcity input.

The use of the quadrangle criterion supplies a procedure for the whole equality relation. Merely knowing that the pinned group is finite, as in [extremal presentations](extremal-presentations.md), does not by itself give these bounds for word proofs. Neither argument rules out the trivial group.
