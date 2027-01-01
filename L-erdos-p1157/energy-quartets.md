# Quartets from fourth moments without an ordinary rank bound

[PROOF, provisional hand proof] The input is [three Gram matrices](three-gram.md). Work with the full table and both colours. All orders tend to infinity. Use the same notation $f,g,h,N,Q,u,R,B,S,A,D,T,U,\mathcal E$ as there.

## 1. Statement

If $N=o(n^2)$ then
$$
      \mathcal E=n^{-3}\sum_{F=f,g,h}\|FF^\top\|_F^2\le12+o(1).
$$
Suppose also $\mathcal E\ge12-o(1)$. Then outside $o(n)$ letters on each part we have common quartets with one sign coordinate per other part. After $o(n^2)$ entry deletions **each** colour consists of the eight-entry cells of [quartet equality (3)](quartet-equality.md) on a dense partial Latin table. The two tables can differ. The three boards are common to the colours and have the near-Hadamard property in trace norm. Each quotient has the exact transported average identity of [quartet transport §7](quartet-transport.md) on all retained comparisons, even through erased cells.

For the harmonic mean of the three quantities
$$
                 r_4(F)=\|F\|_F^4/\|FF^\top\|_F^2
$$
this requires only an upper bound $n/4+o(n)$, since that mean equals $3n/\mathcal E$. It follows in particular from the previous hypothesis on the arithmetic mean of the ordinary ranks by Cauchy. There is no upper bound on the number of arbitrarily small nonzero singular values in our conclusion. The claims concern sequences under the stated assumptions, without asserting existence of such a sequence.

## 2. Most opposite comparisons use almost full pairs

By (9) of the input, $S,T=o(1)$ and $B=3+o(1)$. Each pivot contributes $1+o(1)$ to $B$ by (1). From (4) we get $U=o(1)$, so $A=12+o(1)$. Now (5) and $P\le2B$ force
$$
       \sum_i\sum_{j\ne i}\sum_{s,t}
               R_i^j(s,t)\big(n-R_i^j(s,t)\big)=o(n^3).
$$
Choose $\tau\to0$ sufficiently slowly. In each of the six matrices, pairs with $R<(1-\tau)n$ carry total $o(n^2)$. There are $(1+o(1))n$ **ordered** pairs above or at that threshold per matrix.

At part $X$ put an edge of type $Z$ between $x,t$ for $R_Z^X(x,t)\ge(1-\tau)n$. Up to Hamming distance $\tau n$ in each board, the two rows have the relation
$$
                 (f_t,g_t)=(-f_x,g_x).                              \tag{1}
$$
Indeed at each counted $z$ the $g$ values agree, and at the column of $x$ on this matching the two $f$ values are opposite. These columns are distinct. An edge of type $Y$ gives the other single flip. The two edge sets are disjoint for small $\tau$.

## 3. Cleaning the graphs, including vertices of unbounded degree

Call distinct rows twins here if their two rows are within $4\tau n$ in each board **without** flips. There are $o(n)$ ordered twin pairs. On the $Z$ matchings their two signs agree at all but $4\tau n$ positions. At most $8\tau n$ further positions fail one of the two agreements at the two actual columns in $f$. Thus each twin pair costs at least $(1-12\tau)n$ in $J_Z^X$.

Delete the $o(n)$ vertices incident to a twin pair. We claim the number of edges lost is $o(n)$ even before imposing a degree bound. Fix one type. Any two neighbours of one vertex are twins by (1), so a deleted vertex has at most one surviving neighbour. In the graph induced on deleted vertices, for any vertex $x$ of positive degree $d(x)$, the set of vertices reached in two steps, allowing return, has size at least
$$
             d(x)^{-1}\sum_{y\sim x} d(y).
$$
Sum this over $x$. Each undirected edge contributes at least two by AM–GM. The left side counts at most the deleted vertices plus the ordered twin pairs. This proves the claim. It applies also with both types and with the parts permuted.

Now each vertex has at most one edge of each type, and all but $o(n)$ vertices have both. At a vertex of distance greater than four from any defect, follow four alternating edges. The endpoint must be the start by (1) and the absence of twins. This gives a four-cycle component with the four different pairs of relative signs. The bounded degree ensures that all but $o(n)$ vertices are covered. Keep the same number $m=(1+o(1))n/4$ of such components on all three parts.

## 4. Actual eight-entry cells

Label each $X$ cycle by $(x_Y,x_Z)\in\{\pm1\}^2$, making the type $Z$ move flip $x_Y$ and the type $Y$ move flip $x_Z$. Use the analogous choices on $Y,Z$. The row approximations (1) and the column approximations on $Y$ imply that on all but $o(m^2)$ rectangles
$$
                         f(x,y)=x_Y y_X A_{ij}                     \tag{2}
$$
on the entire rectangle of quartets $i,j$, for a sign $A_{ij}$. Indeed there are $o(n^2)$ pairs violating one of the prescribed moves, and in an unaffected rectangle the adjusted sign is constant by connectivity. Fill exceptional board places arbitrarily. Rotate for $g,h$.

At almost every physical entry $p=(x,y,z)$ the type $Z$ mate of $x$ really gives a two-opposite comparison on that $z$, since it does so on at least $(1-\tau)n$ lists. The same holds for the type $Z$ mate of $y$. On the other hand $\sum_p u_Z(p)=(1+o(1))n^2$. Thus almost every entry has exactly one such partner and the total multiplicity at exceptions is $o(n^2)$. The two partners must be the **same entry**. In the physical sign coordinates this says that simultaneously negating $x_Y,y_X$ while fixing all other bits gives another entry of the same colour. Rotate this statement twice.

Discard entries with a missing quartet or an exceptional rectangle. In the product of the retained letter sets the three simultaneous flips generate a free action of order eight. Discard orbits meeting a failure of any of the three moves at an actual entry. This costs $o(n^2)$ entries since all orbits have bounded size. Each remaining occupied orbit is complete and monochromatic. For a fixed quotient triple and colour the three pair constraints (2) specify precisely one such orbit. Its projection to any two parts consists of all eight pairs of that colour in the corresponding rectangle. Hence two different quotient triples of that colour cannot agree on two parts. This proves the partial Latin property. Both colours had $(1/2+o(1))n^2$ entries by $S=o(1)$, so each quotient has $(1-o(1))m^2$ entries.

## 5. Orthogonality and erased comparisons

On each board the retained same-quartet row pairs alone contribute at least $(4-o(1))n^3$ to $\|FF^\top\|_F^2$, by (1) including compositions. Thus each board has fourth moment $(4+o(1))n^3$ and the squared contribution outside those blocks is $o(n^3)$. Let $D_X$ have one column per retained quartet, equal to $x_Y/2$ on it and zero elsewhere. For $f$ this proves
$$
         \|ff^\top-4nD_XD_X^\top\|_F=o(n^{3/2}),\qquad
         \|ff^\top-4nD_XD_X^\top\|_*=o(n^2).
$$
For the second inequality use Cauchy on at most $n$ singular values. With $D_Y$ defined using $y_X$, (2) gives $\|f-4D_X A D_Y^\top\|_F=o(n)$. Factoring the difference of the two Grams, the trace norm error is $o(n^2)$ by Schatten Cauchy. Compression therefore yields $\|AA^\top-mI\|_*=o(m^2)$. Rotate for the other boards.

On each of the three matchings all but $o(n^2)$ ordered two-opposite comparisons stay within a single cell, by the multiplicity argument of §4. True hits cost $o(n^2)$ too. Thus we can delete one quotient cell per remaining comparison of equal-colour entries from different cells with **equal cross signs**. This suffices at all pivots and both colours simultaneously. For retained matched cells the two physical answers are now opposite on every comparison. The sixteen-pair bijection of [quartet transport §7](quartet-transport.md) gives, with $P$ defined there,
$$
                        P_{ij'}=-A_{ij}A_{i'j'} P_{i'j}.
$$
The two colour factors cancel also for the negative rule. In particular with both crosses retained, the four quotient signs have product $-1$. No completion of the partial quotient or choice of signs at simultaneous zero averages is required.
