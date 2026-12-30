# Universal switching from grid scarcity in a mark

[PROOF, provisional hand proof] This strengthens [universal switching §§1–5](universal-switching.md) in the hypothesis, and permits arbitrary ambient moves. It also recovers the marked two-class argument of [marked moves](marked-moves.md) for all moves at once. The additional ingredient is the six-line implication of [three brackets §§1–4](three-brackets.md).

## 1. Statement

Let $E\subseteq T$ be a mark in a partial Latin table of order $m$. Assume there are $o(m^4)$ grids in $E$. Use any one part as labels. A move of type $+$ or $-$ sends positions to positions by
$$
          (a,d)\mapsto(f(a),g(d)),\qquad
          (a,d)\mapsto(f(d),g(a)),
$$
respectively, with partial injections in both coordinates, restricted to an arbitrary subdomain of actual cells of $T$ on which the image is actual with the **same label**. Moves can be chosen knowing the mark. The two formulas are treated as different types even if they agree on the restricted domain.

There is a partition of the cells of $T$ into $+,-,R$, with every cell of $E$ outside $R$, and a symmetric exceptional list of $o(m^3)$ ordered pairs of cells of common label, such that uniformly over single moves only $o(m^2)$ further arcs violate this rule.

* Both ends are in $R$, or both ends are signed and the product of their signs is the type of the move.

In particular for any law on moves with probability at most $C/m$ of each specified input-output cell pair, the expected number of violations is $o(m^2)$, with the same partition for all such laws at fixed $C$. The partitions for the three choices of label part can all be used. When $T=E$ the residual class is empty.

## 2. A negative walk supplies six lines

Take a list of at most $C m$ moves, including their inverses, of bounded multiplicity on ordered pairs of cells. Make the signed graph of these arcs on every label matching separately. For any fixed $\ell\ge2$ the total count of closed walks with $\ell$ signed steps, product negative, **starting at a marked cell**, is $o(m^{\ell+1})$. A signed arc need only be counted once regardless of how many moves witness it. Loops can be deleted at a total cost of $O_\ell(m^\ell)$ walks.

Otherwise follow the first $\ell-1$ moves or the inverse of the last. They send the marked start $(a,d,v)$ to the same actual end $(x,i,v)$ with opposite types. Fix the two types and all moves in the longer path except its last by averaging. This leaves $\Omega(m^3)$ records. In the case of length two there is nothing to fix. Denote the free move indices on the positive and negative paths by $b,c$ respectively. Each index together with the frozen prefix, if present, specifies two partial injections into the two output parts. Thus the records obey
$$
 \begin{array}{lll}
       (a,d,v), &(a,b,x), &(d,b,i),\\
       (x,i,v), &(d,c,x), &(a,c,i).
 \end{array}                                                       \tag{1}
$$
The first and fourth triples are actual, the first marked. For fixed $b$ or $c$ each auxiliary relation is a matching. Each input and output **cell pair** supports at most $O_C(1)$ records. Indeed either path has only its last move free and its penultimate cell fixed by the start. In counting the walks one may choose a witness move per signed step, as the start and the ordered moves determine every intermediate cell.

The needed pair codegrees in (1) do not follow from injectivity alone. For any prescribed one input coordinate and one output coordinate, e.g. $a,x$, the common label $v$ completes both cells uniquely if possible. Hence there are at most $O_C(m)$ records at this pair. For any one of the four auxiliary relations discard records whose input coordinate and free move index occur together fewer than $\sigma m$ times on the original list. The total loss is $O_C(\sigma m^3)$, so take $\sigma$ small and fixed. Each remaining input-output coordinate pair now has at most $O_C(1/\sigma)$ corresponding free indices. This gives bounded codegrees in all pairs for all six relations. The first and fourth cells and indices recover the records up to bounded multiplicity. There are still $\Omega(m^3)$ distinct assignments.

The four degree-three vertices are $a,d,x,i$, with their three opposite pairings using $v,b,c$. This is precisely the six-line configuration of three brackets. It gives $\Omega(m^4)$ grids using only cells in the first role, contrary to grid scarcity of $E$. The conclusion would not follow merely from tetrahedron removal on these walks, which gives occupied crosses.

## 3. Reaching the mark

For each label we need consistency on the accessible part of its signed graph. We give details for a single sequence of graphs on at most $m$ vertices, with $o(m^\ell)$ negative walks of every fixed length rooted in a given set. At a fixed tolerance $\theta>0$ start with this set and repeatedly add vertices with at least $\theta m$ distinct neighbours in the preceding set. At any fixed stage negative walk counts rooted there remain negligible. Indeed at positive density of new bad walks, fix all but the first vertex of the closed walk and keep the sign pattern and one sign from the first vertex to a neighbour in the preceding set. Count all such choices before fixing the neighbour. Duplication by Cauchy over the other $\ell-1$ vertices and the neighbour supplies $\Omega(m^{\ell+2})$ walks of length $\ell+2$ rooted at that neighbour set. The two copies of the old first vertex supply the first and last incidences to the fixed path. The new two edges have the same sign, so the resulting walk is negative. This contradicts the preceding stage. For length two the path between the two copies consists of the common second vertex, and the argument also applies.

Within $\lceil 2/\theta\rceil$ rounds there is a step adding at most $\theta m$ vertices. The old set has at most $2\theta m^2$ unordered edges to the complement. On its induced graph use [universal switching §3](universal-switching.md) to sign all vertices with $o(m^2)$ errors. Leave the complement residual and let $\theta$ decrease. Minimizing error separately at each matching proves $o(m^3)$ total errors, since otherwise one could select a sequence of positive error density with all fixed negative rooted counts negligible by §2 and a slow diagonal.

## 4. Arbitrary moves

For a fixed tolerance $\eta$ successively record only new signed arcs of a move whenever at least $\eta m^2$ are still uncovered in it. There are at most $2m^3$ signed ordered pairs. Include inverse restrictions in applying §§2–3. The list has size $O_\eta(m)$ and bounded pair load. Declare the violating covered pairs and the diagonal exceptional, including inverses. Each move contributes at most $\eta m^2$ further errors. Choose $\eta\downarrow0$ slowly to get §1. The probability assertion follows by charging the exceptional list at $C/m$ per pair.

## 5. Inner and outer prism constraints

For a representation as in [two pivot prisms (1)](two-pivot-prisms.md) and a second representation with letters $h$, internal row $r'$ and internal column $t'$, the two arms meeting at $a$ are related by a negative move. Fix the index $(r',t')$ which gives $b=T(r',t')$. On input $(x,t)$ the output $(r,y)$ is obtained by solving
$$
                T(r,t)=b,\qquad T(r',y)=T(x,t').
$$
These are partial injections separately in $t,x$. Require the equal label and all actual cells. At fixed first pair of arms $b$ is determined, leaving at most $m$ indices. Conversely input and index recover the record. For the two arms at the **outer** label $b$ take the positive move indexed by $(a,h)$, sending $(r,t)$ to $(r',t')$ using
$$
             P_h P_a r=r',\qquad P_h P_a t=t',
$$
where $P_j$ swaps the two endpoints of every cell of label $j$. For specified input and output the choice of $a$ gives $y$ and hence $h$ if possible. Both laws use the full $m^2$ indices, with empty moves allowed. Thus among ordered representation pairs only $o(m^4)$ violate either rule of §1. Repeat in every part.

We may therefore work with opposite signs at internal intersections and equal signs at outer intersections in each matching, always allowing residual-residual pairs in either test. This second, positive rule supplies information beyond the two angular tests of two pivot prisms. The statements concern aggregate prism mass. They do not assert pointwise agreement at every tip.

[DATA] [Checker](code/check_codex_grid_switching.py) tested 131,232 negative walks of lengths two through five, 737,784 trims and 194,304 ordered prism records across all six choices of coordinate order. Each walk test uses two paths with at most one free move apiece. These are finite checks of the codegrees and maps only.
