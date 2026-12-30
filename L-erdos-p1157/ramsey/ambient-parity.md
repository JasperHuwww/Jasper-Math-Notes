# A complementary sparse mark attaining all three ambient thresholds

[Local construction and proof, provisional, priority independent review. This answers the sharpness question after §§12.744–745.]

## 1. Statement

Fix any nonempty subset $S$ of the three axes of a Latin table, $|S|=k$. There is a sequence of **full** Latin tables $T$ of order $n\to\infty$ with a mark $E$ of density $1/2+o(1)$ having only $O(n^3/\log n)$ ordered wholly marked matched rectangles at each prescribed pivot in $S$. On the whole table, in the normalization of [ambient switches §1](../ambient-switches.md), the simultaneous limits are

| $k$ | Intercalate $J$ | Prism $P$ | Ordinary octahedron $\nu$ |
| --- | ---: | ---: | ---: |
| 1 | $1/4$ | $1/8$ | $1/16$ |
| 2 | $1/8$ | $1/32$ | $1/64$ |
| 3 | $1/8$ | $1/32$ | $1/128$ |

Every displayed limit has error $O(1/\log n)$ in this construction. In combination with the upper bounds of [ambient switches §§1–4](../ambient-switches.md), this proves sharpness with an actual complementary sparse mark. The construction proof below is independent of those upper bounds and of the seven-switch argument. We also obtain a count for every fixed connected simple properly three-edge-coloured cubic graph that stays connected upon deleting any two edges.

## 2. A shift that changes parity on all three kinds of crossing

Use $V=\mathbb F_2^m$, $M=2^m$. A base cell is an ordered triple $(x,y,z)$ with $x+y+z=0$, including possible coincidences. At each index $A\in V$ give $V/\langle A\rangle$ any fixed total order, for instance by the minimum binary representative. Let
$$
     q(x,y,z)_A\in\mathbb F_2
$$
be the inversion parity of the **ordered** list $([x],[y],[z])$ in this quotient if all three classes differ, and zero on ties. In particular
$$
                     q_x=q_y=q_z=0                                      \tag{1}
$$
where the subscripts abbreviate the corresponding coordinates. Indeed the other two entries then represent the same class. The definition at $A=0$ uses the trivial subgroup.

If two base cells $(x,y,z),(x',y',z)$ share the third slot, the base label on either cross is
$$
     A=x+y'=x'+y,\qquad x'=y+A,\qquad y'=x+A .
$$
Thus the two first classes in the quotient by $\langle A\rangle$ swap, and the third one is unchanged. We obtain
$$
                 q(x,y,z)_A+q(x',y',z)_A=1                               \tag{2}
$$
unless some one of $x,y,z$ belongs to $\{0,A\}$. This exception is precisely the tie condition by the base sum. The same proof works with either other pivot. Simultaneous translation of the three entries by $A$ in an order on $V$ would not justify (2). Passing to the quotient matters.

## 3. Completing all pairs

Use a fibre $U=\mathbb F_2^V\oplus U_*$ where $U_*$ is any auxiliary binary vector space, possibly trivial for now. Extend $q$ by an arbitrary vector $b(x,y,z)\in U_*$ depending only on the ordered base cell, and call the full shift $Q$. On the three copies of $V\times U$ use the notation $(x,u),(y,v),(z,w)$. Let $\epsilon_X,\epsilon_Y,\epsilon_Z$ be the indicators of membership in $S$. Read only the visible coordinates in
$$
                 s=\epsilon_X u_x+\epsilon_Y v_y+\epsilon_Z w_z.
$$
The table and its two classes are defined by
$$
         x+y+z=0,\qquad u+v+w=sQ(x,y,z),\qquad E=\{s=1\},\quad D=\{s=0\}.
                                                                         \tag{3}
$$
Given two vertices in different parts, the third base value is forced. Compute the third fibre first with zero shift, and read $s$. Adding $sQ$ to that fibre does not change $s$ by (1). Thus there is exactly one completion. This proves the full Latin property in all orientations, with $n=M|U|$. In particular $D$ is exactly the zero-sign part of the ordinary binary addition table on $V\times U$.

For $k=1,2$ one can take the output on an unselected axis and the other inputs uniform, so $|E|=n^2/2$. For $k=3$ each base cell except $(0,0,0)$ gives a nonzero linear form on the two free fibres. At the exceptional cell the sign is identically zero. Hence $|E|/n^2=(1-M^{-2})/2$ in this case.

Take a selected pivot, written as $(z,w)$, and the two matched ends in $E$. Use primes for the second end. The crossed signs have sum
$$
 \begin{split}
 &\epsilon_X(u_x+u'_{x'})+\epsilon_Y(v_y+v'_{y'})
                              +(u+u'+v+v')_A\\
 &\hspace{20mm}=q(x,y,z)_A+q(x',y',z)_A .
 \end{split}
$$
Here each crossed sign can use the zero-shift completion, since its selected output reads coordinate $A$. The first two terms cancel by the equal original signs and common pivot. The last term uses the two **marked** equations in (3). By (2) the two crosses cannot both be marked outside the tie set. In the full ordered denominator $n^3$ choose the pivot and both first-axis inputs independently. The base variables $x,y,A$ are independent uniform since $(x,y,A)\mapsto(z,x,x')=(x+y,x,A+y)$ is invertible. Therefore ties cost at most $6/M$ without conditioning on marked endpoints. This includes all repetitions. No such restriction on two unmarked ends is claimed.

## 4. A deterministic rule for removing marked contributions in fixed diagrams

For a fixed simple connected cubic graph $\Gamma$ with its three perfect matchings labelled $X,Y,Z$, write $l$ for its number of vertices, $a$ for its number of edges and $g=a-l+1$. Assign an actual variable to each edge from the corresponding Latin part. Each vertex of the graph asks for the three incident variables to form a cell of $T$, in the order of the axes. Counts are raw, with repetitions allowed, divided by $n^g$. Require $\Gamma$ to stay connected on deleting any two edges. This includes the properly coloured $K_4$, triangular prism and cube of §1, with $g=3,4,5$ respectively.

For an elementary simultaneous choice of the auxiliary coordinates let $r=\lfloor\sqrt m\rfloor$. On a base cell evaluate all squarefree binary monomials of degree less than $r$ in the $2m$ bits of $(x,y)$, including the constant one. This vector is $b(x,y,z)$ and $U_*$ has the corresponding dimension. The dimension is at most $r(2m)^r=2^{o(m)}=o(M)$. Thus $\log_2 n=m+M+\dim U_*=(1+o(1))M$.

Any at most $r$ distinct cells have linearly independent vectors $b$. For each chosen cell and every other selected cell, use one bit where they differ. Take that bit or its complement to equal one at the chosen cell. The product of these tests is one there and zero at all the other selected cells. It is a linear combination of the recorded monomials because repeated factors in a binary monomial can be reduced to the first power. This proves independence.

A base assignment on the graph is a binary flow with $M^g$ possibilities by choosing the edges off a spanning tree and eliminating leaves. Two distinct edges have independent uniform values because a spanning tree can be chosen avoiding both. Thus outside an $O_\Gamma(1/M)$ fraction, all base values are distinct. In particular the ordered base cells at the vertices are distinct, since two different vertices share at most one edge in a simple graph. For sufficiently large $m$ we have $r\ge l$. Sum the auxiliary equations of (3) over the graph. Every edge occurs twice, so
$$
                     \sum_{j\in V(\Gamma)} s_j b(x_j,y_j,z_j)=0.
$$
Independence forces every $s_j$ to be zero. On exceptional base assignments, each of the $2^l$ prescribed sign patterns gives at most $|U|^g$ lifts by the same tree elimination for affine equations, even after dropping the sign tests. Therefore every contribution touching $E$ is $O_\Gamma(n^g/M)$. This is an upper bound on the full count, independent of any asymptotic removal theorem.

## 5. Counting the unmarked diagrams

At each nonexceptional base assignment take the uniform fibre flow, before imposing the zero-sign restriction. Each selected graph edge reads the bit at its own base value. The read bits are independent uniform. Indeed visible coordinates carry independent binary flows, the base values are distinct, and the flow at any one edge is uniform by the spanning tree argument. Each bit appears at both endpoints of its edge. Zero signs impose exactly the incidence equations on the graph retaining the matchings in $S$. Their rank is $l-c_S$ over $\mathbb F_2$, where $c_S$ is the number of connected components after the restriction. A spanning forest gives that many independent columns, and the sum of the rows in each component is zero. Hence the ambient normalized count is
$$
                       2^{c_S-l}+O_\Gamma(1/M).                          \tag{4}
$$
With one matching $c_S=l/2$, and with all three $c_S=1$. The union of two matchings gives a four-cycle on $K_4$, a six-cycle on the prism and two four-cycles on the cube with the coordinate colouring. This yields exactly the three simultaneous limits in §1. The proof uses the ordered, tripartite representation. Forgetting the parts and treating an arbitrary permutation of a base cell as the same block would invalidate the shift rule.

## 6. Size of the sparse count, optional exact balance and finite checks

At any selected pivot the order of the marked count is $\Theta(n^3/M)$ including or excluding repetitions. For a lower bound take $x'=x$ and $x,y,z$ pairwise distinct, a base event of probability $(1-O(1/M))/M$. Conditional on this event the two free fibres $u,u'$ and the pivot fibre $w$ are independent uniform. Require the two ends marked, so in computing the two crossed signs one may substitute $v=u+w+Q$ and $v'=u'+w+Q$ at the common base cell. All four sign tests are now affine equations on the three free fibres. They are consistent by taking $u'=u$ and one marked end, which exists because the sign is nonzero as a linear form for these base values. Thus at least a $1/16$ fraction works. Repeated actual ends cost at most $n^2$. The upper bound was proved in §3. For $k=3$ this also gives order $\Theta(n^3/M)$ distinct four-edge sets on at most seven points, by the tripartite classification in [three stars §5](../three-stars.md) and bounded multiplicity.

If $k<3$, an unselected pivot has $\Omega(n^3)$ wholly marked squares. With one selected coordinate it suffices to set its two bits on the matched inputs to one. With two selected coordinates and distinct $x,y$ and $x',y'$ within each matched base cell, condition on $w$. The projected bits $u_x,v_y$ are independent uniform since $v_y=u_y+w_y$ by (1), and similarly and independently for the second end. The two row bits can agree and both column bits take the complementary value, with probability $1/8$. Thus the set of sparse pivots is exactly the prescribed set.

If exact balance is wanted for $k=3$, append $n^2/(2M^2)$ arbitrary cells of $D$ to the mark. Each cell belongs to at most $4n$ ordered matched squares for a given pivot, since in each of the four roles one further input determines the rest by Latin uniqueness. The change costs $O(n^3/M^2)$ and the ambient table is unchanged. The proofs of §§4–5 and the binary description of $D$ refer to the unpadded mark.

[Finite checker](check_ambient_parity.py) tested the quotient swaps with all three pivots up to $M=64$, giving 804,546 strict swaps and 94,230 ties. At $M=2,4$ with no auxiliary bits it constructed the 14 full tables for the seven pivot subsets, checked 87,360 pair projections and tested 972,576 ordered matched pairs of marked ends, with 880,416 ties. For each of the three diagrams it enumerated binary flows and all two-edge marginals, and checked all 21 denominators by direct sign enumeration. There were 1,100 seeded rank checks on the monomial vectors. These are finite checks only.

In view of [ambient peeling §2](ambient-peeling.md), even $U_*=0$ suffices for the limiting assertion (4) with error $o(1)$. The extra coordinates in §4 give the direct $O_\Gamma(1/M)$ argument without invoking the marked-role theorem.

