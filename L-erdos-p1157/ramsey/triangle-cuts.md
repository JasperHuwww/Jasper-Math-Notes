# An explicit gap below five eighths via transitions between two rows

[PROOF modulo the tetrahedron input to triangle moves, provisional hand proof] We refine [triangle moves §6](triangle-moves.md) by counting helper intersections on the **actual two-step law** of [odd cliques §2](odd-cliques.md). This addresses the whole host. The five-eighths bound on all fixed positive-density restrictions remains separate.

## 1. Statement

Let partial Latin tables have orders $m\to\infty$ and $H=o(m^2)$ ordinary holes. Let $I$ be the number of intercalates. Suppose there is one sign array $F$ of the row-column positions with negative product on every fully occupied nontrivial matched rectangle in this projection. Then
$$
                   \limsup 4I/m^3 < 247/400 = 0.6175.            \tag{1}
$$
With odd signs in at least two projections we obtain
$$
                   \limsup 4I/m^3 < 1223/2000 = 0.6115 .           \tag{2}
$$
These are whole-host bounds. The upper restrictions do not give nonexistence of such signings.

## 2. A cut with small deficiency

Let $G$ be the high graph on the symbols as in [triangle moves §6](triangle-moves.md), $h$ its ordered density, and $f$ the row fraction on transpositions at a symbol pair. It has $o(m^3)$ ordered triangles. All but $o(m^2)$ pairs outside $G$ have $f\le1/4+o(1)$. Work along a subsequence realizing limiting values of the quantities used below and denote these limits by the same symbols. In particular
$$
                      \lim 4I/m^3\le1/4+3h/4.                    \tag{3}
$$

Remove $o(m)$ vertices with more than $o(m^2)$ incident triangles, choosing a suitably slow tolerance by averaging. In the remaining graph choose a vertex of maximum degree and let $A$ be its remaining neighbourhood. Write $B$ for the entire complement and $\alpha,\beta=1-\alpha$ for their proportions. The graph internal to $A$ has $o(m^2)$ edges. Define $D$ as the number of missing high pairs from $A$ to $B$ divided by $m^2$, counting just that order. Then
$$
                  0\le D\le 2\alpha\beta-h.                       \tag{4}
$$
Indeed, the normalized sum of degrees on $A$ is $\alpha\beta-D$ in the limit. On $B$ it is at most $\alpha\beta$, since apart from the removed vertices every degree is at most $|A|+o(m)$.

## 3. Oriented row pairs and a common charge

Given ordered rows $x,k$, use the partial injection $p=p_{xk}$ on symbols defined by
$$
                     M_b x=M_{p(b)} k
$$
on the common occupied columns, where $M_b$ sends a row to the column of its $b$ entry. Its image and domain each have size at least $m-H_x-H_k$ with $H_x,H_k$ the row missing degrees. We ignore $x=k$ at cost $O(1/m)$ in averages. For a symbol $b$ with $a=p(b)$ and $c=p^{-1}(b)$, the actual path $bab$ from $x$ ends at $M_c x$. It is a nonreturn when $a\ne c$. These are exactly the records used in odd cliques §2, with $x_0=x$, $x_1=k$.

Let $g(x,k)$ be the number of $b$ with $a,b,c\in A$ and $a\ne c$ divided by $m$. Let $T_A(x,k),T_B(x,k)$ denote the fractions of all columns carrying a label from the indicated set at both rows. For example $m T_B$ counts symbols $r\in B$ with $p(r)\in B$. Then
$$
             g\le T_A,\qquad \bar g=\lim\mathbb E_{x,k}g(x,k)
                                           \ge 3\alpha^2/4-D.     \tag{5}
$$
Indeed start with arbitrary $x,a,b$ with $a,b\in A$. Apart from $O(mH+m^2)$ exceptions the three-step path and the chord exist with distinct $a,b$, by [odd short (1)](odd-short.md). The returns cost at most $\alpha^2/4+o(1)$ in the full denominator, by the sparse high graph inside $A$. For a nonreturn with $c\in B$, the pair $b,c$ does not return at $x$. The map to $(x,b,c)$ is injective. This costs at most $D+o(1)$ since high pairs have vanishing total nonreturn fraction. Changing variables to $x,k,b$ preserves the count by Latin uniqueness.

The common upper charge is
$$
                    \limsup\mathbb E_{x,k} g(x,k)T_B(x,k)
                                          \le 6\alpha D .         \tag{6}
$$
In the product on the left each pair of labels $r,p(r)$ counted by $T_B$ supplies exactly the equality $M_r x=M_{p(r)} k$ required for transport. If both are high to all three of $a,b,c$, there are only $o(m^4)$ such quadruples $(x,k,b,r)$. Indeed the eight interchanges and two star holes in [odd cliques §2](odd-cliques.md) give this conclusion directly, without a lower bound on the number of helpers per record. Each failure at one helper costs $o(m^4)$ using diffuseness of the vertex and letter tested before the helper move. The other helper is determined by the common image. A missing star costs $O(mH)$ path records times at most $m$ helpers. If all tests pass, the odd three-by-three pattern there is impossible.

For clarity, let $d_j$ be the number of non-high neighbours of $j\in A$ in $B$ divided by $m$. At fixed $x,k,b$ the exceptional $r$ from any one of the six pair tests occupy a fraction at most $d_a,d_b$ or $d_c$ as appropriate, by partial injectivity of $p$. Each fixed $a$ or $b$ belongs to at most $m|A|$ records by the $(x,a,b)$ description. Each fixed $c$ has the same bound by the $(x,b,c)$ injection. Summing and using $\sum_{j\in A}d_j=mD$ gives (6).

## 4. One signing

Up to an error vanishing in mean over the rows, complementation gives $T_B=1-2\alpha+T_A$. Indeed row densities of $A$ differ from $\alpha$ in mean absolute value at most $H/m^2$, and holes also affect the complements by at most that order. Thus by (5), Cauchy and (6),
$$
                \bar g(1-2\alpha+\bar g)\le6\alpha D.             \tag{7}
$$
This step allows small helper intersections even though the row pair used is not sampled independently of the two-step path.

Suppose $h\ge49/100$. Put $z=\alpha-1/2$. By (4), $D\le D_0=1/100-2z^2$, so $|z|\le 2/25$. Now $\bar g\ge g_0=71/400+3z/4+11z^2/4$ and both $g_0$ and $g_0-2z$ are positive. Subtracting the right side from the left in (7) gives at least
$$
 g_0(g_0-2z)-6(1/2+z)D_0
    =\frac{241}{160000}-\frac{119}{800}z+
              \frac{4831}{800}z^2+\frac{85}{8}z^3+\frac{121}{16}z^4
    \ \ge\ \frac{241}{160000}-\frac{119}{800}z+5z^2>0.
$$
This is impossible. Equation (3) then gives (1).

## 5. Two signings

Transpose the first projection if needed so that the second one uses the rows as labels. For each distinct row pair the fraction of $b$ in transpositions of $p_{xk}$ equals the fraction $f_X(x,k)$ of intercalates at that pair in the second projection. By [odd row sums §5](odd-row-sums.md) there, apart from $o(m^2)$ pairs, either $f_X\le1/4+o(1)$ or $f_X\ge1-o(1)$. In the second case $g=o(1)$ since every record counted in $g$ is a nonreturn.

Let $J(x,k)$ be the number divided by $m$ of transitions $b\mapsto p(b)$ from $A$ to $B$ that are not in transpositions. The mean is at most $D+o(1)$ by counting $x,b,p(b)$ as in (5), now allowing paths without a chord. For the other row pairs with $f_X\le1/4+o(1)$ we have
$$
                    T_B(x,k)\ge \beta-1/8-J(x,k)-o(1)
$$
in mean negative excess. In fact each cross transposition contributes only one transition from $A$ to $B$, and the image of $p$ misses at most $H_x+H_k$ symbols. Consequently, since $g\le\alpha$,
$$
                     (7/8-\alpha)\bar g\le 7\alpha D.             \tag{8}
$$
Here no independence of either signed projection from the other is used.

Suppose $h\ge241/500$. Then $|z|\le1/10$ and $D\le D_1=9/500-2z^2$. Substitute $g_1=339/2000+3z/4+11z^2/4\le\bar g$ into (8) to obtain the necessary condition
$$
                     (3/8-z)g_1-7(1/2+z)D_1\le0.                \tag{9}
$$
But the left side in (9) is
$$
          \frac9{16000}-\frac{57}{4000}z+\frac{233}{32}z^2
                  +\frac{45}{4}z^3
           \ \ge\ \frac9{16000}-\frac{57}{4000}z+6z^2>0,
$$
a contradiction. This proves (2) by (3).

## Verification and later comparison

[DATA] [Finite checker](check_triangle_cuts.py) passed 105 full signed covers, 2,172 cuts and 143,424 nonreturn records. [Lean 4.36](TriangleCuts.lean) checks four scalar steps here and the relative mass estimate in [triangle moves](triangle-moves.md) with only the permitted axioms. The graph and transport estimates are hand arguments.

[UPDATE] The whole-host numerical bounds here are superseded by [local triangles §§1–5](../local-triangles.md), which gives the hereditary upper bound $1/2+o(1)$ without the near-fullness assumption. The cut inequalities concern joint events and may be useful separately.

