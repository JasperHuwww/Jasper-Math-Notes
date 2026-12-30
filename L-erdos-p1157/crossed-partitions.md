# Crossed partitions with only one Latin table

[PROOF, provisional hand proof, 2026-12-29] This gives a variant of the ordinary octahedron criterion from [mixed four-table tests §1](mixed-four-tables.md) and [face triangles §1](face-triangles.md). It requires a bound on loads on the **successful** quadruples. The other three tables need not be partial Latin. The argument also allows lists at all three other positions.

## 1. Statement

Use four sets of sizes at most $n$, with respective variables $a,b,c,d$. Fix a partial Latin table $U(a,b)$ with entries in a fifth set of size at most $n$ and ordinary octahedron density $\nu_U=\mathcal N_U/n^5$. Give each $(c,d)$ a list $V(c,d)$ of at most $L$ possible entries. Consider any subset $S$ of the quadruples with
$$
                         U(a,b)\in V(c,d).
$$
All displayed evaluations must be defined. Impose just the following two loads on $S$. At fixed $a,b,c$ there are at most $K$ choices of $d$, and at fixed $a,b,d$ at most $K$ choices of $c$.

View $S$ as a bipartite graph from $(a,c)$ to $(b,d)$. Partition its edges into any number of colours $i$, and put
$$
 p_i=|S_i|/n^3,\quad
 A_i=|\operatorname{proj}_{a,c}S_i|/n^2,\quad
 B_i=|\operatorname{proj}_{b,d}S_i|/n^2,\quad
 A=\sum_i A_i,\quad B=\sum_i B_i.
$$
Write $p=\sum_i p_i$. We have
$$
 \boxed{\quad
   \sum_i\frac{p_i^4}{A_i^2 B_i^2}\le n L^2\sqrt{K^3\nu_U},
   \qquad
   \left(\sum_i p_i^{4/5}\right)^5\le n A^2B^2 L^2\sqrt{K^3\nu_U}.
 \quad}                                                        \tag{1}
$$
Omit empty classes. In particular, if every colour occurs on at most $M n^2$ edges, then
$$
                 p^{10}\le M^2 A^4 B^4 L^4 K^3\nu_U.             \tag{2}
$$
One may take the connected components as colours, giving $A,B\le1$. The same bounds on $A,B$ apply if an arbitrary function on each side predicts exactly the same colour on every edge. Predicting from lists of mean sizes at most $A_0,B_0$ gives $A\le A_0,\ B\le B_0$ upon selecting one common colour per edge. A cap on the number of successes **admitting** each colour suffices for the cap on $|S_i|$.

## 2. Proof

Let $m_U(\lambda)$ count ordered rectangles on $a,b$ with ordered entries $\lambda$. Define $m_V(\lambda)$ by requiring membership in the four corresponding lists on $c,d$. Repeated coordinates are included and each occurrence of a list is tested separately. Then $\sum_\lambda m_V(\lambda)\le L^4 n^4$.

An ordered bipartite four-cycle in $S$, allowing repetitions, gives a pair of these rectangles with a common word. For each fixed first rectangle choose $c_1$ in at most $n$ ways. The two edges with row $(a_1,c_1)$ allow at most $K$ choices each for $d_1,d_2$. The edge with column $(b_1,d_1)$ and first coordinate $a_2$ then allows at most $K$ choices for $c_2$. Thus the raw number of cycles satisfies
$$
\begin{aligned}
 \operatorname{hom}(C_4,S)
   &\le\sum_\lambda m_U(\lambda)\min(m_V(\lambda),nK^3)\\
   &\le(\mathcal N_U\, nK^3 L^4 n^4)^{1/2}
    = n^5 L^2\sqrt{K^3\nu_U}.                                  \tag{3}
\end{aligned}
$$
In particular this estimate does not require the entries of $V$ to be equidistributed, even in a single row. The load bound applies to each of the four positions in an actual cycle. It would be invalid to assume the same bound on the unfiltered table $V$.

The cycles wholly within a colour are disjoint between colours, even for repeated vertices. Two Cauchy applications on the two endpoint sets give
$$
 \operatorname{hom}(C_4,S_i)\ \ge\
                \frac{(p_i n^3)^4}{(A_i n^2)^2(B_i n^2)^2}.
$$
Summing proves the first inequality of (1). Apply Hölder with exponents $5,5/2,5/2$ to $(p_i^4/(A_i^2 B_i^2))^{1/5} A_i^{2/5}B_i^{2/5}$. Finally, $\sum p_i^{4/5}\ge p(n/M)^{1/5}$ proves (2). All exponents refer to full denominators.

## 3. Equivalence and consequences

Let $\pi(U)$ be the largest density $p$ subject to $K=L=M=1$ and $A,B\le1$, with the colour read by separate single-valued functions on the two pairs. Then
$$
                         \nu_U\le\pi(U)\le\nu_U^{1/10}.           \tag{4}
$$
For the lower bound use [face triangles (1)](face-triangles.md). In the resulting four-table test on the vertices of $K_4$, name the table opposite the two slots $a,b$ at $U$ by $V$. More precisely $U,V$ share the value $U(a,b)=V(c,d)$ and the two remaining tables impose $W(a,c)=Z(b,d)$. Use this latter value as the colour. Any three inputs determine the fourth. At fixed colour the two remaining tables allow at most $n$ choices on each side, so the colour class has at most $n^2$ edges. All four tables in this lower bound are partial Latin. The elementary upper bound (2) also works when all three auxiliary operations have large fibres.

For a fixed $p>0$, a positive ordinary octahedron density forces $\omega(n^2)$ four-sets in the host by [ordinary scarcity §1](ordinary-scarcity.md), subject to the metric argument there. Thus for $N(U)=O(n^2)$ and fixed $K,L,A,B$, deletion of arbitrary edges and then assignment of such colours cannot leave positive density across colours carrying only $O(n^2)$ edges each. In fact for a further arbitrary restriction of $S$ to classes of size at most $Mn^2$, (2) applies with the same upper bounds, so their total mass tends to zero whenever $M^2\nu_U=o(1)$. The estimate also controls the number of large classes since $p\le K$.

Here is one form which does not require choosing a colour cap. Under the uniform law on a nonempty $S$, the entropy of its colour satisfies
$$
 H(i)\le 5\log\sum_i(p_i/p)^{4/5}
 \le\log n+\log\!\left(\frac{A^2B^2 L^2\sqrt{K^3\nu_U}}{p^4}\right).
$$
The first step is Jensen applied to the inverse fifth root of the sampled colour probability. In particular a positive-density family with bounded loads and lists and colour entropy at least $\log n-O(1)$ gives a positive octahedron density, even if a few colours are heavy.

## 4. Conditional form for a projection lift

Suppose there are $k+1$ terminal positions, any $k$ of which identify the old assignment uniquely. Designate four different positions $a,b,c,d$. Freeze the other $k-3$ values. Suppose on a positive subfamily two common values admit the descriptions
$$
       X=U(a,b)\in V(c,d),\qquad Y=W(a,c)=Z(b,d).
$$
Allow all the maps to depend on the frozen parameters. If $U$ is always a restriction of a reindexed copy of the host by partial injections in all three coordinates, its octahedron count is at most that of the host. This includes any completion tree in which $a,b$ each occur once and all other leaves are frozen. Below their first join the two live paths are partial injections, as is the path after the join. The two loads in §1 are automatic with $K=1$ by uniqueness on any $k$ terminals. One may fix extra independent parameters too, in their own full denominators.

When the host has $\nu=o(1)$, $L=O(1)$, (2) now gives a uniform conclusion over all four choices and all frozen data. For each fixed $M$, assignments at which the value of $Y$ occurs at most $Mn^2$ times **in that fibre** have total size $o(n^k)$. Equivalently, almost all assignment mass admits a list of $o(n)$ values for $Y$ depending on the frozen coordinates alone, by choosing $M\to\infty$ slowly and retaining the heavier classes. There is no conclusion of bounded list size, and a diffuse marginal of $Y$ before freezing need not be diffuse afterwards.

## 5. A repeated diagonal with arbitrary side functions

The diagonal column of the following test can be any partial Latin table. Let $E$ be the target partial Latin table on the values $x,y,z$. For a family $S$ of $p n^3$ quadruples $(a,b,c,d)$ require
$$
 \begin{split}
       x&=F(a,b)=G(c,d),\qquad y=H(a,c)=I(b,d),\\
       z&=J(a,d),\qquad (x,y,z)\in E .
 \end{split}                                                     \tag{5}
$$
All variable sets have size at most $n$. The five functions can be partial. At first assume only that $a,b,d$ and $a,c,d$ are keys on $S$. If $J$ is partial Latin then
$$
                          \boxed{p^{16}\le\nu_E\nu_J.}             \tag{6}
$$
No injectivity, degree or output distribution hypothesis is imposed on $F,G,H,I$. The two keys refer to the simultaneous sample, so even these conditions are weaker than requiring the four maps to be Latin.

For each $(a,d,x,y)$ let $m$ count its appearances. We have
$$
                              \sum m^2\le n^3 .
$$
Indeed, in an ordered pair of appearances give $a$, the first $b$ and the second $c$. They recover $x$ from $F$ and $y$ from $H$. Next $E$ recovers $z$ and $J$ recovers $d$. The two keys finish the recovery. Cauchy therefore leaves at least $p^2 n^3$ distinct quadruples $(a,d,x,y)$.

Use these as edges of a graph from $(a,x)$ to $(d,y)$. Choose one witness $b$ per edge. Each $b$ has at most $n$ endpoints on each side because they are $(a,F(a,b))$ and $(d,I(b,d))$. Thus the number of ordered four-cycles is at least
$$
       \sum_b |S'_b|^4/n^4\ge (p^2 n^3)^4/n^7=p^8 n^5
$$
where $S'_b$ is this colour class of edges. Every cycle gives a rectangle of $E$ with entries equal in order to those of a rectangle of $J$. Consequently Cauchy on the words bounds the count by $n^5\sqrt{\nu_E\nu_J}$. This proves (6). In particular $p^{16}\le\nu_E$ since $\nu_J\le1$. For a restriction of a reindexed target table as $J$, $p^8\le\nu_E$.

There are two useful variants.

* If the two keys have loads at most $K$ and $d$ has load at most $R$ given $a,z$ in $J$, the ordered pair bound becomes $K^2 R n^3$. For any partial function $J$ this gives $p^{16}\le (K^2R)^8\nu_E\nu_J$, with the very same raw definition of $\nu_J$ even if it exceeds one.
* Instead of assuming anything about $J$, suppose all four triples are keys and **any one** of $F,G,H,I$ is partial Latin. Then $p^{10}$ is at most the ordinary octahedron density of that function. For $F$ use (2) with $U=F,\ V=G$ and colour $y$. For fixed $a,d,y$, $J$ gives $z$, $E$ gives $x$, $F$ gives $b$ and the key gives $c$. Hence each colour occurs on at most $n^2$ edges. For $G$ use the same fixed $a,d,y$ and recover $c$ first. For $H,I$ use $a,d,x$ instead and take colour $x$. Interchange the order of either input pair when necessary.

A repeated diagonal in a lift has the form (5). Name four different omitted positions by $a,b,c,d$. The two row classes of faces are $\{c,d\},\{a,b\}$ and the two column classes $\{b,d\},\{a,c\}$. The diagonal pair of faces $\{b,c\}$ shares the entry. Freeze all remaining values. When each agreement is derived from the two common inputs and the frozen data, the old assignment has precisely the five functional descriptions of (5). All four triple keys hold. Thus if even one of the five recoveries has an expression using each of its two live variables just once, the old density in the natural denominator is $o(1)$ for $\nu_E=o(1)$. For the diagonal itself an arbitrary partial Latin recovery suffices. This statement concerns the original family supplying the projections, before the faces are split.

## 6. Agreements obtained through other faces

The four side agreements in the diagonal estimate (6) may even be transitive consequences. Here is a thinning argument to avoid asserting a pointwise functional dependence in this case.

Start with $\gamma n^k$ assignments with any $k$ of $k+1$ terminal positions as keys. Say $i,j$ are linked for an old value if this value on the old assignments is a function of all positions except $i,j$. Suppose $i,l$ and $l,j$ are linked, with distinct indices. Fix the $k-2$ positions outside the three. On this fibre the value is both a function of $i$ alone and a function of $j$ alone. The projected pairs of values of $i,j$ have multiplicity at most one by the key omitting $l$.

Write $m_y$ for the number of pairs of value $y$ in this fibre. If $s_y,t_y$ count the individual indices of value $y$ on the two sides, then
$$
       \sum_y\sqrt{m_y}\le\sum_y\sqrt{s_y t_y}\le n .
$$
Thus the largest $m_y$ is at least $(\sum_y m_y)^2/n^2$. Keep that class on each fibre and apply Cauchy across the fixed positions. This retains at least $\gamma^2 n^k$ assignments on which the old value is determined even without all three positions. In particular $i,j$ are linked after thinning.

Repeat a fixed number of times to realize the needed links of every transitive chain on a common positive subfamily. All earlier functional recoveries are preserved by restriction. Fixed auxiliary parameters work by the same Cauchy argument including them in the frozen tuple. For the consequence of §5 one must still have one appropriate direct recovery, since the functions manufactured by thinning need not be Latin. There is no general claim for arbitrary identifications on the lifted tuples alone.

## 7. Further tests

[Diagonal spread](diagonal-spread.md) gives another way to use the thinned descriptions when **none** of the maps is known to be Latin. It suffices that a single output has entropy $\log n-O(1)$ after freezing, on a positive subfamily with the key property.

[Finite checks for §§1–3](code/check_codex_crossed_partitions.py) cover seven cyclic equality cases and 140 list tests with both $K,L>1$, counting 868,595 ordered cycles in the latter. [Additional checks](code/check_codex_diagonal_spread.py) cover §§5–6, including raw counts with non-Latin diagonal maps and 340 trials of thinning through an intermediate face.
