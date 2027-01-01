# Repeated near-perfect matchings of endpoints inside a dense mark

[PROOF, provisional hand proof] Use [eight-count](eight-count.md), on the original entries. The finite estimate keeps the endpoint set smaller than the interior pools. The hypothesis on the ordinary count is enough on its own.

## 1. Statement

Let partial Latin tables have at least $\delta n^2$ entries on three parts of sizes at most $n$, with $\nu=\mathcal N/n^5=o(1)$. Fix any $0<\epsilon<\delta$. Delete at most $\epsilon n^2$ entries and discard isolated vertices to obtain a core with all sizes and minimum degrees $\Omega_{\delta,\epsilon}(n)$. On this **same core** take $\Omega_{\delta,\epsilon}(n)$ rounds for each of the three endpoint axes. In each round one can prescribe any subset of the chosen axis, even depending on earlier rounds, and obtain a matching of all but $o(n)$ of its vertices with both ends in that subset. Each pair is certified by an injective eight-entry diagram with those endpoints. All diagrams over **all rounds and axes** are entry-disjoint. In one round a vertex occurs in at most $O_{\delta,\epsilon}(1)$ diagrams including internal uses.

The unmatched bound is $O_{\delta,\epsilon}(n\sqrt{\nu+1/n})$ without a forbidden list. In any round one may also exclude an arbitrary prescribed list of $O(n)$ endpoint pairs, with an $o(n)$ unmatched bound. More generally the list size $b$ need only satisfy $b\sqrt\nu=o(n)$. This allows a growing number of initial rounds with no repeated pair. Entry-disjointness is unconditional in the statement, pair-disjointness across different rounds is not asserted in general.

The result applies inside every positive-density mark of a hypothetical free sequence under [ordinary scarcity §1](ordinary-scarcity.md). No linear number of arbitrary prescribed **individual** pairs is claimed for a general core. For a construction with prescribed pairs see [rigid free tables](rigid-free-tables.md).

## 2. Preparing the core

Fix a small $\xi>0$. Repeatedly remove vertices of degree below $\xi n$ or any entry for which some projected pair is in fewer than $\xi n^2$ four-cycles of its current pair shadow. Use ordinary simple four-cycles, and choose one offending projection for each removal of the latter type. The degree removals cost at most $3\xi n^2$. For a fixed projection collect just the pairs removed for that reason, with density $u$ in units of $n^2$. The graph on these pairs has at most $u\xi n^4$ simple four-cycles, charging the first removal. By Cauchy twice it has at least $(u^4 n^4-2n^3)/4$, subtracting repetitions from ordered rectangles. Hence $u\le (4\xi)^{1/3}+o(1)$ at fixed $\xi$. Choose $\xi$ small enough for the asserted total budget. This pruning needs no octahedral bound.

Allow now an additional arbitrary deletion touching at most $\gamma n$ entries at each vertex, for $\gamma$ sufficiently small depending on $\xi$. Each surviving degree is at least $\xi n/2$. For a given surviving projected edge the lost rectangles are at most $3\gamma n^2$: at either adjacent edge use the degree loss times $n$, and for the opposite edge use the total deletion count. Thus each surviving projection still supplies at least $\xi n^2/2$ cycles per edge.

## 3. A conditional two-step count

Choose the endpoint axis as rows, with the other two in cyclic order. Fix an arbitrary set $B$ of at most $\beta n$ vertices across all parts, to be avoided in all internal positions. A two-step choice from row $s$ consists of
$$
          (s,p,z'),\qquad (a,p,z),\qquad (b,q,z),\qquad(t,q,z').
$$
Require all four entries to survive and all seven positions except $s$ to be outside $B$. Even when $s\in B$, each of its entries has $\xi n^2/2$ supporting four-cycles on columns and labels, giving at least $\xi^2 n^3/4$ choices before avoiding $B$. For fixed $s$ and any one specified internal vertex at a specified position there are at most $n^2$ choices. For $p,q,z$ use the three free coordinates $p,q,z$, and $z'$ determines $p$ given $s$. For $a,b,t$ use that $a,p$ determine $z$, $b,q$ determine $z$, and $t,z'$ determine $q$. Thus for $\beta$ small enough there are still at least $c n^3$ choices per $s$, $c=\xi^2/8$.

Let $S$ be any available set of endpoints, including possibly vertices of $B$. Sum these choices over $S$ and group by $(a,b,t)$. Taking the square of each count and summing gives at least $c^2 |S|^2 n^3$ ordered cycle-path diagrams by Cauchy. This is precisely (2) of eight-count, with the second half backwards. The two outer path endpoints are required in $S$, the middle row $t$ is unrestricted outside $B$. Thus the bound survives small internal pools being exhausted even when $S$ itself is small.

All the losses can be paid in the original host. Collisions cost at most $\nu n^5+14n^4$ by eight-count §3. A specified list of $b$ forbidden ordered pairs costs at most $b n^4\sqrt\nu$ by (3) there. Consequently a legal diagram exists whenever
$$
             |S|>c^{-1}n\sqrt{\nu+14/n+b\sqrt\nu/n}.                \tag{1}
$$
This remains true with arbitrary adaptive choices of the low-degree deletions, $B,S$ and the forbidden list. Count both orders when forbidding an unordered pair.

## 4. Scheduling

At the start of a round reset the per-vertex usage counters. After each diagram delete its eight entries permanently and retire its two endpoints from $S$ for this round. Put vertices that have appeared in at least $L$ diagrams of the round into $B$ for future internal uses. Since a round uses at most $n/2$ diagrams, taking $L\ge13/\beta$ keeps the size of $B$ below $\beta n$. A vertex can appear at most $L+1$ times before the round ends, since it can still be an endpoint once after reaching the cap. A vertex in one diagram is incident to at most two of its entries.

Take $\lfloor\gamma n/(12(L+1))\rfloor$ rounds per axis, in any order. The total load at any vertex stays below $\gamma n$, as required in §2. Use (1) at each step. This proves §1. For instance during the first $r_n\to\infty$ rounds on an axis one may forbid all previous endpoint pairs if $r_n\sqrt\nu\to0$, keeping the unmatched bound sublinear.
