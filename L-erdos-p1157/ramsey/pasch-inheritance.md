# Restricting the two Pasch comparisons and completing the restriction

[PROOF, provisional hand proof using a published triangle decomposition result] This is a consequence of [missing incidences](missing-incidences.md). Fix the palette size $q$. Suppose a sequence of linear triple systems has $24P/n^3\to8/39$ and a $q$-colouring of all blocks with only $o(n^3)$ monochromatic four-block sets on at most seven points. Then there is a sequence of **complete Steiner triple systems** with the same palette bound, the same subcubic property and $24P/[m(m-1)(m-3)]\to5/26$. We can take $m=(1/9+o(1))n$. Thus any strict improvement of the full-system threshold at this palette would yield a strict improvement of the partial one as well, without a quantitative transfer of the gap claimed here.

The first part is also a hereditary stability statement. It does not by itself produce a counterexample sequence or exclude one.

## 1. Localizing the two deficits

Use the notation of [missing incidences §2](missing-incidences.md) and any family of good Pasches. At a block and outside point $(C,s)$ off the selected triangles let $G$ on $C$ record its selected square pairs and let $j$ count missing letters. A letter $x$ is isolated when it lies on no edge of $G$. Give the flag the following two nonnegative deficits.

* Count the isolated letters that are not missing and subtract the number of groups of leaf preimages, grouped by the letter as in [Fano roots §11](fano-roots.md). Each group has exactly two preimages. Indeed across the selected square the edge of the leaf colour preserves its status as a leaf. Both endpoints give the same target and distinguished letter.
* If $G$ is empty use capacity $3-j$, and if $G$ has one edge use capacity $2-j$. Otherwise use zero. Subtract the number of incoming arcs from [Fano roots §10](fano-roots.md). The arc argument in missing incidences proves nonnegativity. We use the weaker capacity including the loss of just $j$ here.

On selected triangles set both deficits to zero. Write $D_1,D_2$ for the sums. Both are bounded by three per flag. The exact identities are
$$
   D_1=3n_0-n_2-Z,\qquad D_2=3n_0+2n_1-2n_2-Z,\qquad Z=L-4r,
$$
$$
               3D_1+2D_2=15M+18n_3-312p+64r-5L.                  \tag{1}
$$
In the setting of the statement take all good Pasches. The omitted ones are $o(n^3)$ by [Fano roots §§1,5](fano-roots.md), and $n_3=o(n^3)$ by §7 there. Using [missing incidences (12)](missing-incidences.md) gives
$$
          (M,L,r,p)/n^3\ \longrightarrow\
               (4/27,\ 4/81,\ 7/648,\ 1/117).
$$
The limit of the right side in (1) divided by $n^3$ is zero, so both global deficits are $o(n^3)$.

## 2. A finite restriction estimate

Take any subset $U$ of $m$ vertices, and let $\ell$ count ordered pairs $a,b\in U$ whose actual third point exists but is outside $U$. On the system induced on $U$ select exactly those originally selected Pasches lying wholly inside $U$. They remain good. Write $D_i(U)$ for the deficits in this system. Then
$$
                    D_i(U)\le D_i+150m\ell\quad (i=1,2).           \tag{2}
$$

To see this, compare the state at each flag with $C\cup\{s\}\subseteq U$, recording missing letters, selected triangles and selected squares. A change requires at least one edge leaving $U$ in the outside graph of $C$, incident to $s$ or to a neighbour of $s$ inside $U$. Indeed from a vertex of a triangle or square every point of that cycle is at distance at most two, and its block description then uses only vertices of $C$ and of that cycle. Each exit starts at a point $b$ with $a\in C$ and $a*b\notin U$, an ordered pair counted by $\ell$. It has at most $m$ choices of block containing $a$ and at most four choices of the original start $s$ by maximum degree three. Thus the number of changed states is at most $4m\ell$.

A deficit may also change through an incoming leaf or arc. For fixed $C,s$ and proposed letter $x\in C$, the source block would be $B=\{x,s,x*s\}$. An exit here costs at most $m\ell$ targets in total by choosing $C$ through $x$. Otherwise every candidate source flag is inside $U$, since its outside point is one of the two remaining letters of $C$. Its state determines the leaf and arc tests. A changed source state affects at most six targets, by choosing the ordered leaf and its neighbour in $B$, then using the source outside point to recover $C$. At most $29m\ell$ flags can therefore change either deficit. The bound (2) follows even with $87$ in place of $150$. This uses the original selection throughout and does not infer uniformity for a conditioning event of small probability.

## 3. Heredity

If $m=\Omega(n)$ and the induced system covers all but $o(n^2)$ pairs of $U$, then $\ell=o(n^2)$, $L(U)=o(n^3)$ and $r(U)=o(n^3)$. For the last bound each uncovered opposite pair allows at most $m$ Pasches, since choosing a further vertex determines the alternating square. The three-square count cannot increase under this restriction. Equation (1) on $U$ and (2) now give
$$
               312p(U)=15M(U)+o(n^3)=\tfrac52 m^3+o(n^3).
$$
All unselected Pasches inside $U$ are unselected in the whole system and contribute only $o(n^3)$. Thus $24P(U)/m^3\to5/26$. This works for **every** such sequence of subsets. It also applies directly in a full host at $5/26$ saturation, since (1) again has subcubic right side.

In the original partial sequence we can take $U=N_H(w)$ for all but $o(n)$ points $w$ by [missing incidences §8](missing-incidences.md). Intersections of any fixed number of the typical sets with size bounded below by a positive multiple of $n$ qualify as well. A missing pair or a product leaving the intersection costs at most the sum of the corresponding errors in the sets. The inherited colouring still has subcubic count because we only removed blocks.

## 4. Editing an almost complete system to an exact one

Here the only structural hypothesis is a linear triple system on $m$ points with $o(m^2)$ uncovered pairs. There is a subset of $m'=m-o(m)$ points of order $1$ or $3$ modulo six on which one can change $o(m^2)$ blocks and obtain a complete Steiner triple system. We allow both deletions and additions.

First remove $o(m)$ vertices with more than $o(m)$ uncovered neighbours by a slow tolerance, then at most five further vertices to make $m'$ admissible. Every remaining vertex has uncovered degree $o(m')$ after restriction, since each deleted vertex can cost at most one block at it. All estimates are uniform at the retained vertices.

Fix $0<\delta<1$ and independently release each remaining block with probability $\delta$. Let $J$ be the graph of uncovered pairs and edges of released triangles. Its degrees are even and its number of edges is divisible by three, since it is an admissible complete graph minus edge-disjoint triangles. With probability tending to one its degrees are all $\delta m'+o(m')$ and the common neighbourhoods of distinct vertices all have size $\delta^2 m'+o(m')$. For a fixed pair $x,y$, apart from $o(m')$ choices of $z$ with a missing pair and at most one with $xyz$ an original block, the two edges to $z$ use distinct independent release variables. This gives the expectation estimate. For concentration of one degree or common-neighbour count only $O(m')$ independent variables are relevant, each changing the count by at most four. The bounded differences inequality with deviation $(m')^{2/3}$ and a union bound give the simultaneous estimates.

The density is $\delta+o(1)$. For fixed $\delta$ this graph satisfies the typicality, density and divisibility conditions in [Keevash, Counting designs, Theorem 2.1 and the preceding definition](https://arxiv.org/pdf/1504.02909#page=2) for sufficiently large orders, since its relative typicality error tends to zero. Decompose $J$ into triangles by that theorem and add the resulting blocks to the unreleased ones. The changes cost $O(\delta(m')^2)+o((m')^2)$, with an absolute constant in the first term. Applying the fixed-$\delta$ result successively to $\delta=1/j$ for $j\ge2$ by a slow diagonal gives the asserted edit bound. No uniformity of the decomposition threshold over varying $\delta$ is required.

## 5. Effect of edits

In a linear triple system on $m$ vertices each specified block occurs in $O(m)$ four-block sets on at most seven points. Indeed there must be a second block meeting it, since the union of any other three has size at least six. Choose the second in $O(m)$ ways, giving a union of size five. Of the remaining two blocks at least one meets this union in at least two points. Otherwise both use at least two of the at most two new points and share a pair. This next block has at most ten choices by linearity. Three blocks already use at least six points, so the last uses at least two old points and has at most 21 choices. This proves the claimed bound, including for Pasches.

Deleting $o(m)$ vertices or editing $o(m^2)$ blocks therefore changes $P$ by $o(m^3)$. Keep every available old colour and use any of the same $q$ colours on the new blocks. Monochromatic counts can increase by only $o(m^3)$ by the same estimate in the new system. Applying this to §3 gives the complete systems claimed at the start. In particular any conditional contradiction derived at complete-system saturation suffices. No inference of existence of an extremizing sequence is made.


## 6. A quantitative transfer for arbitrary fixed block size

The same editing argument has the following useful general form. Fix $l\ge3$. There are constants $\nu_l>0$, $C_l$ depending only on $l$ such that a linear $l$-uniform system on $n$ points missing at most $\epsilon\binom n2$ pairs, for sufficiently small $\epsilon$ and large $n$, can be changed to an $S(2,l,n')$ on a subset of its vertices with
$$
     n-n'\le C_l(\sqrt{\epsilon}\,n+1),\qquad
     |\mathcal B\mathbin{\triangle}\mathcal B'|
               \le C_l(\epsilon^{\nu_l}+n^{-\nu_l})n^2 .          \tag{3}
$$
This permits removing old blocks. Exact preservation of the old partial system can be a different embedding question.

Use the graph case of [Keevash, The existence of designs, Definitions 1.2–1.3 and Theorem 1.4](https://arxiv.org/pdf/1401.3665#page=2) with clique size $l$. Denote its constants by $h,\alpha,c_0$, increasing $h$ to at least two if necessary. Trim vertices of missing degree greater than $\sqrt\epsilon\,n$ and at most $l(l-1)$ further vertices to obtain $n'\equiv1\bmod l(l-1)$. The complete graph on the survivors is $K_l$-divisible. Each removed vertex can destroy at most one block through a particular survivor, so the new maximum missing degree is $O_l(\sqrt\epsilon\,n+1)$.

Set $g=\max(\sqrt\epsilon,n^{-1/4})$ and independently release the remaining blocks with probability $\delta=g^\gamma$, where
$$
             0<\gamma<\min\{\alpha,1/(h^2+h)\}.
$$
For each set of $j$ vertices, $1\le j\le h$, all but $O_l( j g n+j^2l)$ possible common neighbours require $j$ different release variables. Indeed a coincidence places the candidate in the unique block covering a pair of the $j$ vertices. The same bounded differences argument as in §4 applies with $O_l(hn)$ relevant variables and bounded changes $O_l(h)$ for each, even with holes. Simultaneously for all the tests the new graph has common-neighbour counts $\delta^j n'+O_{l,h}(gn')$ and density $d=\delta+O_{l,h}(g)$. Thus the relative typicality parameter is at most $O_{l,h}(g/\delta^h)=o(d^{h^2})$ as $g\to0$, and $d>(n')^{-\alpha}$ for large $n$. The divisibility is unchanged by subtracting the unreleased cliques. The cited theorem supplies the required $K_l$-decomposition. The edits cost $O_l(\delta n^2)$ including all losses from trimming. One may take $\nu_l=\gamma/4$ in (3).

For a fixed $l$-block in any linear system, the number of four-block sets through it on at most $4l-5$ points is $O_l(n)$. A second incident block is necessary since three blocks alone use at least $3l-3$ points. The resulting union has $2l-1$ points. If each remaining block met it in at most one point they would add at least $2l-3$ points, exceeding the allowed $2l-4$. Thus the third can be chosen by one of a bounded number of pairs and the last uses at least two old points by the same $3l-3$ bound. This proves the claimed load, with no restriction on the colours or identities of the remaining blocks.

Consequently any fixed-palette cubic lower bound in all complete $S(2,l,n)$ at this span, or at a smaller span, persists with some positive cubic constant when a sufficiently small fixed fraction of pairs is missing. To apply the statement, colour the new blocks arbitrarily and use (3) and the load to discard all outputs containing any new block. Conversely the near-complete statement implies the complete one. More quantitatively, if $c(n')$ is the available normalized lower bound at order $n'$, the surviving count is at least
$$
               c(n')(n')^3-O_l\big((\epsilon^{\nu_l}
                                     +n^{-\nu_l})n^3\big).
$$
A mere existence theorem without a count does not automatically transfer by this argument.

For fixed $2\le t<r$ take $l=r-t+2$. In any partial $S(t,r,n)$ missing a sufficiently small fixed fraction of $t$-sets, the mean missing pair fraction over all $(t-2)$-links equals that fraction, by double counting. Hence the complete $S(2,l)$ cubic hypothesis gives $\Omega(n^{t+1})$ monochromatic four-block sets on at most $4(r-t)+t+1$ points, retaining any fixed saving in the input span. The number of roots contributing to any one output is bounded by $\binom{r}{t-2}$. This needs no simultaneous completion of the links. It is a conditional transfer for a given palette and $l$, with the complete-system input still required.

## 7. Checks

[DATA] [Finite checker](check_pasch_inheritance.py) passed 26,352 restrictions including 4,536 with no exits. The 109,368 inspected flags included 39,950 state changes and 38,813 changes of the two-deficit vector under restriction. It verified the per-block recovery argument for all 16,720 rooted choices on 4,180 small outputs in the tests. This is separate from the asymptotic design decomposition input.

