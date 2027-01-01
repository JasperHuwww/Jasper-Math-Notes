# A single pair preserving the zero test

[PROOF, provisional hand proof] We package the two lists of [crossing reservoir](crossing-reservoir.md) into one pair of tables of order $O_\delta(n^2)$. The return statistic on this pair counts exactly the original unordered witnesses. The product table has additional witnesses in the positive case. Its freeness is equivalent to that of the original.

## 1. Statement

Let $M$ have at least $\delta n^2$ entries and $Q_Z^\circ(M)=0$. Write $N(M)$ for the number of unordered sets of four triples spanning at most seven points. Use the common $M^*$ of crossing reservoir §§1–6, without the optional passive blocks. Add one further pair, indexed by $\varnothing$, made by exactly the same random completion with **no** prescribed pairs. Include this in the common tests. Then $A_\varnothing,B_\varnothing,M^*$ have pairwise disjoint boards since all its cycles join three distinct blocks.

Put $R=M^*\times M^*$. For any positive integers $l_n=o(n)$ there exist partial Latin tables $A,B$ on the same parts as $R$ with the following simultaneous properties.
* $R,A,B$ have identical domains and ranges at each label. There, $A=R\pi$, $B=R\pi^{-1}$ and $R=AB^{-1}A$ for a permutation $\pi$ consisting of three-cycles. The board of $B$ misses those of $A$ and $R$. Every partial Latin subtable of $A\cup B$ satisfies the linear (H) bound at all three orientations with a fixed constant.
* $Q_Z^\circ(R)=0$, and $R$ is free if and only if $M$ is free. For the wholly good transpositions in any completion of the common-cell map between $A$ and $R$,
$$
                       g_X+g_Y=l_n N(M).                          \tag{1}
$$
In particular, on this subclass $R$ has a witness **if and only if** one of these two permutations has a good transposition. The construction uses all potential one-cross queries without assuming any two-cross success.
* The boards of $A$ and $R$ agree at only $O_\delta(l_n n^3)$ positions, out of order $n^4$. Thus (1) concerns a sparse set of special positions inside the product. It does not assert that a positive density of the positions carries this information.

## 2. Construction

At the outer factor use the empty pair. Its arms partition into triples at their respective labels. Mark enough entire outer triples to assign a different outer **arm** to each index of the two lists, $l_n$ times each. There are $O_\delta(l_n n)=o(n^2)$ such arms, whereas the number available is $\Omega_\delta(n^2)$. Use the empty index on at most two surplus arms. Neither interactions between indices nor any alignment of distinct outer labels are necessary.

At an unmarked triple of outer arms use the product shifts of the empty pair on both factors. In detail the row motion at a pair of labels is the product of the two three-cycle permutations. It has only three-cycles, and its inverse gives the negative shift. Alternatively one may use any one inner index throughout that outer triple. At a marked outer arm $e$ assigned index $j$, keep the outer arm fixed and use its assigned inner shifts $A_j,B_j$. Here too the row motion has only three-cycles, now from the inner factor alone. Taking entire outer triples for the change ensures the common domains and ranges are preserved.

Each of the two outer tables of positions after this modification is Latin. The changed positions are a subset of the original outer board and the unchanged ones avoid it. At a label the remaining outer row and column sets are disjoint between changed and unchanged orbits. Substitution of the inner tables therefore gives Latin tables $A,B$. Their boards are disjoint over unchanged outer positions. Over changed positions the outer entries of both are identical and the assigned inner boards are disjoint. The same argument for $B,R$ uses disjointness of each $B_j$ from $M^*$. This proves the claimed matching and support assertions.

For the comparison property use [crossing substitution §§1–3](crossing-substitution.md) on the unmodified systems with an inner choice per outer orbit. The altered entries on either table number at most $O_\delta(l_n n^3)=o(n^4)$, so stability applies. The comparison for the joint family gives the assertion on any partial Latin subtable of the union.

## 3. Recovering all good transpositions

Outside the marked outer arms there is no common position with $R$. At a marked arm every good step, on either axis and in either direction, stays over that very outer arm. Indeed the outer shifted triple is unchanged there, so all three maps matching pairs of coordinates preserve that outer triple wherever the common-cell match is genuine. Thus the good transpositions are precisely disjoint copies of the corresponding inner good transpositions. The empty system contributes none. Equation (1) follows from [crossing reservoir (3)](crossing-reservoir.md), including the exact multiplicity.

For any pivot $i$, if $m=|M^*|$ and $q_i=Q_i^\circ(M^*)$, then
$$
                 Q_i^\circ(R)=(m+q_i)^2-m^2=2m q_i+q_i^2.         \tag{2}
$$
The ordered count with repetitions multiplies under products by independence of the two coordinate conditions. The only repeated pairs in the product repeat in both coordinates. By the disjoint-block construction the $q_i$ are the respective original counts times the number of copies. This proves both the zero assertion and the positive direction of the equivalence. There are no Pasches in either table $M,R$ because of the zero count at $Z$.

Consequently, via the usual reduction to dense partial Latin tables, it suffices to force one good transposition for pairs **constructed as above**. If all three orientations already have zero count, the construction is available and the forced return would contradict (1). Conversely the unrestricted existence statement forces (1) to be positive on these inputs. Simply requesting the algebraic identities and (H) while dropping the designated query construction would allow the empty pair alone. The transfer to the positive conclusion is open.

## 4. Why the distinguished fibres occupy vanishing mass

Use [crossing substitution (4)](crossing-substitution.md) on any shifted system satisfying that comparison property, with the three projections to the outer coordinate of $R=M^*\times M^*$. The target $M^*$ has $Q_Z^\circ=0$ and all coordinate masses are $1/\operatorname{ord}(M^*)$. Thus **every** subtable of the shifted system projecting to actual triples of $M^*$ has vanishing normalized mass. In particular selecting a fixed positive fraction of the outer arms to keep their outer entries unchanged throughout their fibres is impossible under the same comparison property. The construction realizes every $l_n=o(n)$, which can tend to the linear scale up to any prescribed diverging divisor. This is a restriction on projection to actual entries. Agreement of the two outer endpoint positions alone does not force the projected label.
