# Many disjoint integral proofs at the minimum of five

[PROOF conditional on graph triangle removal, provisional hand proof] The question about gluing two integral grids came from the parallel ladder work. The supply needed for this gluing follows already from [five crosses §1](five-crosses.md), on two centers with three of the five crosses. We give an ordinary triangle removal argument in place of the tetrahedron input there. The second moments are [five and seven §2](five-seven.md).

## 1. The five-slot supply

Write $F,G,H$ for the three Boolean projections on $XY,XZ,YZ$. Let a partial Latin table $T$ of order $n$ have size at least $\delta n^2$, $\delta>0$ fixed. For $q=(x,y,z)$ count
$$
     (a,b,c),\quad(d,e,f),\quad(x,b,f),\quad(d,y,c),\quad(a,e,z)    \tag{1}
$$
by $W(q)$, allowing repetitions. Then $\sum W(q)\gg_\delta n^4$.

For an elementary reduction use the tripartite graph on $a,e,(b,d)$ with edges
* $F(a,e)=1$,
* $(a,b,c)$ present with $G(d,c)=1$ for some $c$,
* $(d,e,f)$ present with $H(b,f)=1$ for some $f$.

Triangles correspond exactly to (1). There are $\gg n^3$ triangles with $c=f$. Indeed the ordinary shadow graph on $a,e,c$ has that many triangles by graph triangle removal from the edge-disjoint triangles of $T$. For these three letters use the owners at $a,c$ and $e,c$ to determine $b,d$. At fixed $a,e$ there are at most $n$ such choices. At fixed $a,(b,d)$ or $e,(b,d)$ there is at most one by pair uniqueness. Blow up $a,e$ each by $n$ copies, keeping all graph edges between copies. Now there are $\gg n^5$ diagonal triangles and each edge occurs in at most $n$ of them. Thus removing all triangles costs $\gg n^4$ edges on parts of size $n^2$. A second graph triangle removal gives $\gg n^6$ triangles in the blowup. Division by $n^2$ proves the assertion.

## 2. A simultaneous multiplicity cutoff

Assume in addition $K=\mathcal N/n^4=o(n)$. We have
$$
        \sum_q W(q)^2\le K n^5,\qquad
        \sum_{q,j,u} W_j(q,u)^2\le6 K n^4,                        \tag{2}
$$
where $W_j$ fixes the value $u$ at one of the six center positions. The first is [five and seven (2)](five-seven.md). For the second, that proof fixes $a$ and cyclic rotations give $b,c$. To see the other three choices, interchange the centers and reverse the cyclic order of the axes. This leaves the incidence rule in (1) unchanged up to naming the roots, and permuting the axes preserves the ordinary cube count.

Actual targets carry at most $n\sqrt{Kn^5}=o(n^4)$ mass. On missing targets all nine vertices are distinct, by the pair-uniqueness argument in five and seven §2. Keep the missing targets satisfying
$$
     W(q)\ge c n,\quad W(q)\le C K n,\quad
                       \sum_{j,u} W_j(q,u)^2\le C K W(q).         \tag{3}
$$
For small $c$ and large $C$ depending on $\delta$, they carry $\gg n^4$ mass by (2). In particular there are $\gg n^3/K$ distinct such targets. An individual internal vertex in a specified part occurs at two possible center roles. Thus the sum of the squares of the internal vertex loads at $q$ is at most $2 C K W(q)$. The number of ordered pairs of intersecting interiors is at most this sum. The usual greedy bound via random ordering of the conflict graph gives an independent sublist of size $\gg W(q)/K$ by keeping each element first in its closed neighborhood and applying Cauchy. These $\gg n/K$ integral proofs of exactly five are internally vertex-disjoint. The minimum follows from [missing triples §1](missing-triples.md). Greedy selection over targets also gives $\gg n$ vertex-disjoint targets since a fixed root value is used in at most $n^3$ assignments (specify its spoke and one incidence at each end of that spoke).

More generally the largest load of any internal vertex is $O(\sqrt{K W(q)})=o(W(q))$ uniformly on (3). For any fixed $t$ one may glue $t$ ordered copies of (1) at a common target, all their interiors disjoint, in $\gg_{\delta,t}n^{t+3}$ ways. Indeed there are $(1-o(1))W(q)^t$ choices at each retained target. This includes $t=2$, giving a clean ten-entry integral dependence. Its coefficients are the three spokes minus the two centers in one copy and their negatives in the other.

## 3. Private prohibitions for nine-slot replacements

At every actual entry in a fixed positive-density mark specify $o(n/K)$ forbidden vertices off that entry, uniformly. Every such mark contains a ten-entry dependence of §2 in which a designated first center avoids its own prohibitions on all the other vertices of the pattern. Use $K$ from the original table throughout. Indeed fixing the first center leaves at most $n^2$ choices for the second. For any one forbidden vertex, a second center containing it has at most $n$ choices, and prescribing a root vertex determines one coordinate of the second center, again leaving at most $n$ choices. This loses $o(n^4)$ total first copies. In the second copy avoid the six center vertices of the first and the forbidden list. Its large internally disjoint family permits this. Alternatively the load estimate in (3) and Cauchy show that at most $O(\sqrt{(6+r)K W(q)})=o(W(q))$ copies are lost with $r$ prohibitions.

Consequently for any $\epsilon>0$, all but $\epsilon n^2$ actual entries each admit $\gg_{\delta,\epsilon} n/K$ nine-slot integral replacements disjoint outside the entry. Otherwise make the exceptional entries the mark. For each of them forbid the vertices of a maximal small collection away from that entry, as in [clean ladders §1](clean-ladders.md). The argument just given allows a sufficiently small fixed multiple of $n/K$ in place of $o(n/K)$, with the constants chosen for density $\epsilon$.

## 4. Infinite word cost is possible simultaneously

For every fixed deletion allowance $\epsilon n^2$, in a single subtable there are $\gg n^3/K$ originally missing targets with integral cost five, $\gg n$ injective proofs each, $\gg n/K$ internally vertex-disjoint proofs each and **infinite word cost**. Use the nine distinct vertex roles of (1) as names. Independently at each vertex give each of the three names on its axis probability $\rho$, and use the blank name otherwise. Keep all-blank triples and triples whose names are exactly a slot of (1). A given injective assignment survives with its required names with probability $\rho^9$. There are at most $\epsilon n^2$ deletions except with exponentially small probability for small fixed $\rho$, since at most $\epsilon n$ vertices across the parts need be nonblank. Thus some choice within budget preserves $\gg n^4$ mass from (3). Discard targets retaining less than a sufficiently small fixed proportion of their mass. All the upper load bounds in (3) persist with adjusted constants.

To check the word obstruction map the names into a nonabelian group. Set $x=z=1$, choose noncommuting $e,b$, and set
$$
        d=b e^{-1},\quad a=e^{-1},\quad c=b^{-1}e,\quad
        f=b^{-1},\quad y=e b^{-1} e^{-1} b .
$$
Each word in (1) is the identity whereas $xyz=y\ne1$. Blanks map to the identity. This also shows that the ten-slot dependence of §2 cannot in general be used as a word replacement at its first center. In its copy take $a=b=d=e=f=1,c=y^{-1}$, using the same $x,y,z$ and the other copy as above. All slots except that center are satisfied. These statements do not impose an owner at any pair of the target.
