# Five cells in two rows of a bounded Latin product

[PROOF, provisional, priority independent review] For fixed $b,\delta>0$, any subset of at least $\delta n^2$ cells of a product of Latin tables of orders at most $b$ has $\Omega_{b,\delta}(n^3)$ distinct five-sets on exactly eight vertices, for sufficiently large product order $n$. The single-set version holds for a positive fraction of unordered blocks in products of bounded Steiner triple systems. In particular a fixed finite palette on a dense subset suffices. This uses a **specific five-projection lift**, not a general five-position hitting theorem.

The inputs include [Belhia, Theorem 2 and the colouring lemma on pp. 4–5](https://hexagonmath.org/pdf/2612.06077v1#page=4), [Costa v2, Lemma 3.1 and Proposition 3.2](https://arxiv.org/pdf/2612.39308v2#page=6), and the method in the [round 5 four-position argument](../literature/round5/01-four-positions.md). The last source is a local deduction. The rational step in §2 below is a separate argument. The groups in §§1–3 are auxiliary groups for finite letter maps. The Latin law itself need not come from a group.

## 1. The five slots and their kernels

For a finite Latin table $B$ of order $m$ choose $x,u,y$ independently uniformly and put
$$
          B(x,v)=B(u,y),\qquad B(x,w)=B(u,v).
$$
Use the five cell letters
$$
              (x,y),\quad (x,w),\quad (u,v),\quad (u,y),
                    \qquad (x,v).                               \tag{1}
$$
Call the last one the target. Each is uniform by the Latin property. Equal rows give a positive diagonal at every letter. A clause means one choice of $(x,u,y)$, with the five projections (1).

Point the clause set at one equal-row clause. Let $D$ be free on the remaining clauses, treating that clause as the identity. Similarly let $F$ be free on cells with the common base cell erased. Denote the five projections by $p_0,p_2,p_C,p_S,p:D\to F$, and their first four kernels by $N_0,N_2,N_C,N_S$. In $F$ use $R,C,S$ for the kernels of the maps to the pointed free groups of **rows, columns, symbols** respectively. Then
$$
 p(N_0)=p(N_2)=R,\qquad p(N_C)=C,\qquad p(N_S)=S.               \tag{2}
$$
Indeed at the target, either endpoint in row $x$ ranges over every column as $u$ varies. For the left endpoint solve $B(u,y)=B(x,v)$, and for the right endpoint solve $B(u,v)=B(x,w)$. The third cell shares the column and the fourth shares the symbol with the target, again with all possible choices. Equality of a given projected letter therefore gives every generating difference in that fibre. Images are normal by surjectivity of $p$. Conversely the shared letter forces the containment. Each pair of $R,C,S$ has product $F$ because every two of the three coordinates can be prescribed. Each single quotient is free.

Put $T=p(N_0\cap N_2)$. We claim
$$
               [R,R]\le T\le R,\qquad r^m\in T\quad(r\in R).
                                                                    \tag{3}
$$
The commutator containment follows by lifting the two entries separately in (2). For the powers fix a row $x$ and two target columns $v_1,v_2$. Give weight $+1$ to the $m$ clauses with that row and target column $v_1$, and $-1$ to those with $v_2$, using each $u$ once in each list. The left column $y$ runs over every label in both lists, and so does the right column $w$. Thus the signed edges in the bipartite graph on left and right columns split into alternating cycles. Orient positive edges left to right and negative ones right to left, then decompose the balanced directed graph into circuits. Read each circuit from a positive edge with its indicated signs. Both endpoint words cancel freely, one by consecutive pairs and the other also using the wraparound pair. In the target the word is a power of $(x,v_1)(x,v_2)^{-1}$ in cell generators. Across the circuits the total is its $m$th power. This survives erasure at the base. By normality and abelianness of $R/T$ this proves (3).

We also need
$$
                       F/(R(C\cap S))\ \text{finite}.             \tag{4}
$$
It is abelian since $C,S$ both surject modulo $R$ and $[C,S]\le C\cap S$. In the pointed row group modulo the image of $C\cap S$, every row difference has $m$th power trivial. Indeed take all cells on the first row positively and those on the second negatively as edges between their column and symbol labels. Both margins cancel. The same circuit construction gives a word trivial in columns and symbols with exactly the indicated row image. Thus (4) follows by finite generation.

## 2. A rational comparison for three normal subgroups

Write $[a,b]=aba^{-1}b^{-1}$ and $\,{}^a b=aba^{-1}$. For normal subgroups define
$$
       J(A,B,C)=[[A,B],C]\,[[B,C],A]\,[[C,A],B].
$$
Assume (3), (4) and $CS=F$ for normal $T,R,C,S$ in $F$. Put $J=J(R,C,S)$, $J_0=J(T,C,S)$. We prove the following statement for **any normal** $H$ with $J_0\le H\le F$:
$$
        \text{the image of } H\cap J
                 \text{ in } H/(J_0[F,H]) \text{ is torsion}.     \tag{5}
$$
The fact that $H$ may fail to contain $J$ is important. Taking coinvariants of an arbitrary infinite group is not left exact.

Pass throughout the proof of (5) to $F/J_0$, keeping the same names for images. Now $T$ centralizes $W=[C,S]$, $[T,C]$ centralizes $S$, and $[T,S]$ centralizes $C$. Put $U=R\cap W$ in this quotient. We have $J\le U$. The group $U$ is of class at most two because $[U,U]\le T\cap W$ is central in $W$. Every commutator in $U$ has order dividing $m$, since $u^m$ is central in $W$ for every $u\in U$. Thus $[U,U]$ is torsion. For any subgroup of $U$ its rational abelianization embeds in
$$
                         V=U_{\rm ab}\otimes\mathbb Q.
$$
Indeed the kernel before tensoring is a quotient of a subgroup of $[U,U]$.

Write $V_R$ for coinvariants under conjugation by $R$, with its remaining $F$ action. On $V$ the $R$ action factors through the locally finite group $R/T$, abelian of exponent dividing $m$. Therefore passing to $R$ coinvariants preserves the injections of invariant subspaces in this case. Explicitly any expression in the span of differences $rv-v$ is killed by averaging over the finite group generated by the finitely many acting images used. For a vector of an invariant subspace this same averaging displays it as a sum of differences inside the subspace. We will apply this to $H\cap J$.

For $u\in U$ let $\langle u\rangle$ be its image in $V_R$. Use the pairing
$$
       B(v,w)=\langle[v,w]\rangle,\qquad
                  v\in R\cap C,\quad w\in R\cap S .
$$
It is additive separately by the commutator identities and the trivial $R$ action. It is equivariant for simultaneous conjugation by $F$. Moreover
$$
       B({}^c v,w)=B(v,w),\qquad B(v,{}^s w)=B(v,w)
                     \quad(c\in C,\ s\in S).                      \tag{6}
$$
For the first identity $[c,v^m]\in[C,T]$ centralizes $S$. Pair this commutator with $w$, use additivity and divide by $m$. The other identity uses $[S,T]$ in the same way. Hence the span $P$ of the values of $B$ is an invariant subspace acted on through a **finite group** by (4), since $C\cap S$ fixes both entries in the sense of (6).

We next prove that the image of $J$ in $V_R$ lies in $P$ and has zero average under this finite action. The term $[W,R]$ maps to zero. For $r\in R,w\in W$ the commutator $[r,w]$ is in $U$, and $[r^m,w]=1$ is a product of $m$ conjugates by powers of $r$ of $[r,w]$.

For the other terms put $d=[r,c]$ with $r\in R,c\in C$, and
$$
            A(d,s)=\langle[d,s]\rangle,\qquad s\in S.
$$
This is defined for all $d\in R\cap C$, and additive in $d$ for fixed $s$. For every multiple $k>0$ of $m$ the element $[r^k,c]$ centralizes $S$, so
$$
 \begin{aligned}
 0 &=\sum_{i=0}^{k-1} A({}^{r^i}d,s)
   =\sum_{i=0}^{k-1} A(d,{}^{r^{-i}}s)\\
   &= k A(d,s)+\sum_{i=0}^{k-1}B(d,[r^{-i},s]).
 \end{aligned}                                                    \tag{7}
$$
For the last equality use $\,{}^{r^{-i}}s=[r^{-i},s]s$ with the first factor in $R\cap S$. This proves $A(d,s)\in P$. To average (7) denote the finite averaging projection of $P$ by a bar. The averaged pairing is invariant under **separate** conjugation of the second input by $F=CS$. Indeed for $c'\in C$ move the conjugation of the second entry to inverse conjugation of the first by simultaneous invariance of the average and apply (6). Invariance under $S$ already holds. Thus
$$
       0=k\overline{A(d,s)}
              +\binom{k}{2}\overline{B(d,[r^{-1},s])}.
$$
The second term uses the expansion of $[r^{-i},s]$ as a product of $i$ conjugates by powers of $r^{-1}$. Taking $k=m,2m$ gives $\overline{A(d,s)}=0$. Swapping $C,S$ proves the assertion for the other term, since swapping the pairing entries just negates its value. The ordinary commutator generators suffice since their sets are closed under conjugation by $F$, and product expansions use only conjugation by elements of $R$ when expanding the inner commutator subgroup in the first entry.

Finally the rational abelianization of $H\cap J$ injects into $V$, and its $R$ coinvariants inject into $V_R$ as just verified. Their image lies in $P$ with zero finite average. Taking the remaining $F$ coinvariants gives zero by averaging within this invariant subspace. Thus the rational image in $H/[F,H]$ vanishes. Undoing the quotient by $J_0\le H\cap J$ proves (5).

## 3. Lifting the five projections

Take any integer count vector $v$ on clauses with zero margins at all five projections. By [Belhia, Theorem 2](https://hexagonmath.org/pdf/2612.06077v1#page=3) applied to the first four projections, some word of vector $2v$ cancels freely on those four. For clarity, in an arbitrary word of vector $v$ each projection has zero abelianization. Replacing a word $a$ by $a^4\phi(a)^{-1}$ with the endomorphism squaring each generator sends those projections to $\gamma_3$ and doubles the vector, since on $\gamma_2/\gamma_3$ the endomorphism acts by four. This gives membership of $2v$ in Belhia's $O_2$ and his theorem supplies the freely cancelling word. Erase the base clause and project into the pointed groups. Use the same squaring construction **once more**, now to put the target projection in $\gamma_3 F$ while keeping the other four identities. Call the word $a$ in $D$ and its target $z=p(a)$. The counts away from the base are now $4v$.

Put $N=N_0\cap N_2\cap N_C\cap N_S$, $H=p(N)$. We have
$$
      J_0[F,H]\le p(N\cap[D,D]),\qquad z\in H\cap J.             \tag{8}
$$
In fact the entries of each generating triple commutator of $J_0$ lift from $N_0\cap N_2$, $N_C$, $N_S$ respectively. It vanishes under all four nontarget projections and has zero counts. The same holds for $[F,H]$ by lifting one input in $N$. Also $z\in R\cap C\cap S\cap\gamma_3 F$. This intersection is $J$ by the **colouring lemma** [Belhia, pp. 4–5](https://hexagonmath.org/pdf/2612.06077v1#page=4), since the three normal subgroups have pairwise product $F$ and each single quotient is free of finite rank. These are the three coordinate kernels of §1, not the four original clause kernels.

By (5) and (8) some positive power $z^q$ lifts from $N\cap[D,D]$. Divide $a^q$ by this lift. This gives simultaneous pointed cancellation with vector $4qv$ off the base. Undo pointing by substituting $e o^{-1}$ for each surviving clause generator $e$, where $o$ is the base clause. In each letter group this is compatible with replacing a surviving generator $l$ by $l l_0^{-1}$ and the erased one by the identity. The count at the base is correct by total sum zero. Thus every integer direction with all margins zero has a positive multiple realized by a word with all five projections freely trivial. Real spanning follows by rational elimination. The multiple need not be uniform.

## 4. Counting actual sets

Use [the analytic transfer](pinned-transfer.md) at five positions. For a fixed order bound there are finitely many labelled full Latin laws. To see the required signed direction for a product of the laws, telescope from the product diagonal to the joint product, changing one factor at a time. In each summand freeze an atom of every unchanged factor and append its five letters in the respective positions to each clause of a cancelling word in the changing factor. Each projected free cancellation survives, since this just relabels its letters. This gives the needed real span on the common finite product source. Use an independent source column for each factor of the given table, retaining the desired component of that column. Pullback preserves density. Consequently at every fixed positive density there are $\gg n^3$ ordered successes of (1). The argument is uniform over all multiplicities of the finite list.

First prune the marked three-part table of order $n$ by deleting vertices of current positive degree less than $\delta n/6$ until there are none. Retain the full ambient table for sampling. This costs at most $\delta n^2/2$ cells. Apply the result above at density $\delta/2$. Lose at most $n^2$ choices with $x=u$. For $x\ne u$ the permutation $P$ defined by $B(x,Py)=B(u,y)$ is fixed-point-free and $v=Py,w=P^2y$.

* If $w\ne y$, all five cells are distinct. Their two rows, three columns and three distinct symbols $B(x,y),B(x,v),B(x,w)$ give **exactly eight** vertices. The ordered roles recover the three parameters.
* If $w=y$, the four distinct cells form an intercalate on six vertices. Its four edges use every possible pair between its three two-point classes. Any further edge in the pruned set through one of these vertices meets exactly one old vertex by Latin uniqueness. At any one vertex at least $\delta n/6-2$ such edges are available. Even choosing just one gives exactly eight vertices. A final five-set has at most five intercalate subsets and any such subset has at most $4!$ possible ordered descriptions.

Thus the possibly large two-cycle mass does not invalidate the count. The same proof works in each chosen Latin orientation. For unordered Steiner blocks first randomly assign each point one of three roles independently, keep one prescribed ordering of each marked block when it respects the roles, and fix a partition attaining at least the expectation $1/27$ times the marked count. The product table gives the correct entries also when particular factor projections are diagonal. All three global roles are disjoint, so the five cells obtained give distinct **unordered** blocks and the eight vertices remain distinct. This argument also transfers the four-position count. Fixed palettes use a largest colour in the given set.

Combine with [triangle products §§1–4](triangle-products.md) for all $h\ge6$ and the four-position conclusion for $h=4$. For each fixed upper size, one largest colour in a fixed colouring of a positive fraction of a bounded product supplies all these lower bounds. At size four the assertion is on **at most** seven points. Neither this argument nor the five-projection lift gives a uniform result for growing arbitrary factor orders.


## 5. Mixed factors and link transfer

The five-edge conclusion also holds uniformly if, in addition to the bounded Latin factors, we allow an arbitrary number of binary projective Steiner factors of **unbounded orders**. This combines §4 with the intercalate argument of [triangle products §6](triangle-products.md). Here is a short check. For density $\delta$ choose a fixed length $d_0$ by density Hales–Jewett on the four cells of the order-two table at density $\delta/4$. If all binary factors have bounded dimension, specifically below the threshold chosen next, §4 suffices with the enlarged order bound.

Otherwise take just one binary factor of dimension $d\ge d_0+2$ with $1/(2^d-1)<\delta/4$, setting the threshold to ensure both conditions. Use the uniformly sampled two distinct nonzero cosets of a codimension-two subspace for the row and column of this factor as in [binary factors §1](binary-factors.md). The induced single cell is uniform off the factor diagonal by linear transitivity, so a restriction retains density at least $\delta/2$. This gives a product table of comparable order with $d_0$ order-two coordinates available. Deleting low positive degrees as in §4 with a small enough threshold leaves density at least $\delta/3$. A positive fraction of outside cells have fibre density at least $\delta/4$ on these $d_0$ coordinates. Each such fibre contains a marked intercalate by a combinatorial line. This supplies $\Omega(n^2)$ distinct intercalates. Each has $\Omega(n)$ extensions by the retained minimum degree, of bounded multiplicity as in §4. Use the initial point partition of §4 first in the single-set version, adjusting the density floor. This mixed argument alone gives no arbitrary-density four-edge theorem for growing binary factors.

For a partial $S(t,r,n)$ consider $\Omega(n^{t-2})$ links at $(t-2)$-sets. Suppose each admits $\Omega(n^2)$ distinct blocks with one projected triple per block embedded injectively by parts in a table above of order $O(n)$, with uniform constants. If coloured, assume the supply on these links is in the coloured set. For fixed palette size, choose a large colour in each link then retain a positive fraction of links with the same choice. The projected order is $\Omega(n)$ by the cell count. The five-sets lift to span at most
$$
          (t-2)+8+5(r-t-1)=5(r-t)+t+1 .
$$
Each output has at most $\binom{r}{t-2}$ possible link sets by using any of its blocks. Thus the original count is $\Omega(n^{t+1})$. At four use the analogous bounded-factor input for the bound $4(r-t)+t+1$. There is no assertion that arbitrary designs have the required link projections.

[DATA] [check_five_lift.py](check_five_lift.py), seed 1157830, tested nine Latin tables including nonassociative, noncommutative, Steiner and product examples. It checked the two alternating circuit constructions on 147,570 circuits with 652,392 signed letters, including 17,944 target differences. There were 12,340 ordered path samples, 5,604 two-cycles with extensions and 13,200 Steiner samples with disjoint roles. The same checker exercised 576 finite pin tests and 144 mixture comparisons at four and five slots, including signed parameters. The general normal subgroup calculation (5), the uniform holomorphic bounds and the limiting argument are hand proofs, not certified by these tests.

