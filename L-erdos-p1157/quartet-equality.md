# Exact equality in three real shadow bounds

[PROOF, provisional hand proof] The endpoint reduces to three sign matrices on a smaller Latin square. The three matrices are allowed to be different. The reduction also applies to a single mark.

## 1. Statement

Use [matching quartets §1](matching-quartets.md), with $n>0$. Assume
$$
 M\ge n^2/2,\qquad N=0,\qquad
 r_Z\le n/4,\qquad L\ge D_Z/2                                      \tag{1}
$$
with the last two conditions at all pivots. Then $n=4r$, $M=n^2/2$, and each vertex occurs $n/2$ times. The three ranks are $r$, the three $D$ are $n^3/4$, and $L=n^3/8$.

Up to relabelling, the following construction gives **exactly** the solutions. Take a Latin table $B\subseteq [r]^3$ and sign boards $A_{XY},A_{XZ},A_{YZ}$ on the three pairs of parts. For every $k$, and distinct $(i,j,k),(i',j',k)$ of $B$, require
$$
       A_{XY}(i,j)A_{XY}(i',j')A_{XY}(i,j')A_{XY}(i',j)=-1.        \tag{2}
$$
Impose the rotated conditions using the corresponding boards. These conditions force all three boards to be Hadamard. Each letter of $B$ acquires two independent signs, one for each other part. Denote the two signs at $x$ by $x_Y,x_Z$, and similarly for the other parts. Over a base entry take every lift satisfying
$$
 x_Y y_X A_{XY}(i,j)= x_Z z_X A_{XZ}(i,k)=
                         y_Z z_Y A_{YZ}(j,k)=+1 .                \tag{3}
$$
These are eight lifts. The resulting single mark always has a complementary mark in a full Latin table with no monochromatic four-set on at most seven letters. Use the same rule with all three answers $-1$ on the same base. Different bases are possible if the same three boards work for both.

## 2. Unsigned row classes

The exact conclusions on numerical parameters follow from
$$
 M=Q_Z\ge L-D_Z/2+D_Z/(2r_Z)\ge 2M^2/n^2
$$
and equality in Cauchy. On each matching there is equality in the positive-index bound, since the nonnegative slacks sum to zero. As in [real shadow inertia §5](real-shadow-inertia.md), the symmetric part of the crossed sign matrix is a direct sum of $r$ blocks with diagonal $+1$ and off-diagonal $-1$, each of size two. In particular every entry has exactly one mate at this pivot with both crosses missing. Their rows are negatives on the whole board, as are their columns. A choice of one representative per pair gives independent rows, and independent columns, by the identity restriction of the symmetric part. This argument uses only the one-colour matching.

On $X$ group rows of $f$ up to sign. In any one $Z$ list such a class has zero or two representatives, one of each sign. Every row appears in $n/2$ lists, so each class has size two or four with equally many rows of the two signs. In a class of size two the two $g$ rows are identical. In a class of size four the two copies of each $f$ row have opposite $g$ rows, since exactly one of them occurs at every $z$. The same assertions hold with $g,f$ interchanged.

Thus every vertex lies in at least one size-four class. A size-four $f$ class is closed under the unsigned $g$ classes. Indeed each equal-$f$ pair is contained in one unsigned $g$ class. If this $g$ class has size four, the two vertices of either $g$ sign have opposite $f$ rows and are therefore in the same unsigned $f$ class. It follows that the $g$ class is exactly the original quartet. The rotated argument gives a common partition into quartets.

## 3. Orthogonality between quartets

For $x,t$ in different quartets all $h$ and $q$ terms in [matching quartets (7)](matching-quartets.md) vanish. The degrees are balanced, hence
$$
                \langle f_x,f_t\rangle=\langle g_x,g_t\rangle.
$$
Replace $x$ by its partner with one row unchanged and the other negated, which exists by §2. Both inner products must vanish. The rank bound $r$ now forces each quartet to contribute just one direction in each shadow, since there are $r$ nonempty mutually orthogonal spans. Consequently **both** unsigned classes are the entire quartet. The four combinations of signs in it occur exactly once.

Repeat on all parts. Choosing representatives identifies the boards as
$f(x,y)=x_Y y_X A_{XY}(i,j)$ and the two analogues, with $i,j$ the quartet indices. Orthogonality gives $A_{XY} A_{XY}^{\top}=rI$ and the other identities. There is a representative with both signs positive in every quartet.

## 4. All lifts and the reverse direction

Every actual entry satisfies (3). Its $Z$ mate keeps the primary indices, keeps both signs incident to $Z$ at the other two vertices by positivity of the $XZ,YZ$ shadows, and flips $x_Y,y_X$ by §2. The other mates perform the two remaining flips. Thus one entry forces all eight lifts. They use all eight positive positions in each of the three pair rectangles of their primary cell. The projection is Latin, since a repeated primary pair would reuse a physical pair, and every primary pair has eight occupied positions.

Two different primary entries matched at $k$ have physical lifts at any one fixed $z$ over $k$. The product of the opposite cross signs equals the left side of (2) by (3). If this product were positive, flipping $x_Y,y_X$ on the first lift if necessary makes both crosses positive, impossible. This proves all three conditions.

Conversely, (2) alone gives orthogonality of two rows of its board. For two fixed row indices, the two matched columns range individually over the whole column set as $k$ varies. Their values of the product of those two rows are opposite. Summing proves the claim. In (3), a positive physical pair determines the third primary letter and the two remaining signs uniquely. Equal primary entries at the same physical pivot give only one pair of distinct lifts, with both crosses missing. Unequal primary entries give opposite crosses by (2). The three-pivot criterion of [real shadow inertia §7](real-shadow-inertia.md) yields $N=0$. Each shadow has rank $r$ by the explicit factorization and orthogonality. For independent uniform letters over any primary indices, the three pair answers depend on disjoint pairs of fair signs, giving $L=n^3/8$. The negative construction works identically and uses precisely the missing pairs on each board. This proves §1.

## 5. Two colours, including stability

On a full two-coloured Latin square suppose the three opposite sign boards have ranks at most $n/4+o(n)$ and there are $o(n^2)$ monochromatic four-sets using at most seven letters. Then [matching quartets](matching-quartets.md) applies to both colours. In the exact case of ranks at most $n/4$ and no such sets, §1 applies to both and they use the same physical quartet partition. The two base tables in (3) need not be identified by the argument.

Indeed fix a pivot. Use subscripts $+,-$ for the two marks, and $Q$ for the sum of their ordered counts, including repetitions. The sum of the two $D-2L+Q_{\pm}$ terms is the alternating count $B$ of [real shadow inertia §4](real-shadow-inertia.md), so
$$
  2\sum_\pm(L_\pm-D_\pm/2)=Q-B\ge0 .
$$
With $r_0$ the rank at this pivot,
$$
 n^2+o(n^2)=Q\ge \sum_\pm D_\pm/(2r_0)
       \ge (M_+^2+M_-^2)/(2nr_0) .
$$
This forces $M_\pm=n^2/2+o(n^2)$. Each $L_\pm-D_\pm/2$ is at most $o(n^2)$ by the individual bound and $Q_\pm=M_\pm+o(n^2)$. Thus each is $o(n^2)$ in absolute value. Equality gives the exact assertions by the same calculation with zero slack. The common partition in the exact case is read directly from either sign board on a given part. One may keep the positive chart signs for the negative mark and use the minus convention in (3).

See [cycles of odd matchings](odd-matching-cycles.md) for restrictions on the smaller orders in this classification. No reduction from arbitrary half-density tables to (1) is assumed.
