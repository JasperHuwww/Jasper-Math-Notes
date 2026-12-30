# Three ways to combine three inputs force grids

[PROOF, provisional hand proof] The argument for the conversion below uses graph triangle removal and the mixed grid transfer. The fixed-colour four-cell conclusion additionally uses tetrahedron removal. The three equalities below allow unrelated Latin operations.

## 1. Statement

Use sets of size at most $m$ and the six partial Latin tables in the expressions
$$
          E(F(a,b),c)=M(H(a,c),b)=L(G(b,c),a).                    \tag{1}
$$
Call a triple successful if all evaluations are defined and give the indicated equality. Further arbitrary restrictions on the triple are allowed. Assume at least $\delta m^3$ successful triples for a fixed $\delta>0$.

**Conclusion.** Each of the six tables, restricted to entries seen in these successes, has $\Omega_\delta(m^4)$ different six-cell grids on nine vertices (intersection graph $K_{3,3}$). The same holds for one colour in any fixed colouring of the desired table. There is also a subtable of positive density in which every fixed positive-density subset has positive grid density. In particular for each fixed palette one colour has cubic matched-rectangle counts on all three axes by [grid crosses §§1–3](ramsey/grid-crosses.md). That last application uses the partite removal input. A table here may be an ordered projection of a linear triple system on one vertex set, as explained in §4.

The hypothesis can equivalently be given by $\Omega(m^3)$ assignments to all seven variables $a,b,c,F,H,G,z$ with a fixed bound on the pair codegrees of all six ternary relations. In each relation split into a bounded number of partial Latin tables by greedily colouring its triples, with a conflict on any two common roles. Keep one combination with a positive fraction of the assignments. On this combination the three inputs determine the entire assignment.

## 2. A crossed pair at a fixed output

Write $s=F(d,b)$ and $t=H(d,c)$ for a success $(d,b,c)$, with common output $z$. At each fixed $z$ build a tripartite graph with parts
$$
              (s,c)\in E^{-1}(z),\qquad (t,b)\in M^{-1}(z),
                       \qquad d .
$$
Each part has size at most $m$. Put a graph triangle on these vertices per success. These generating triangles are edge-disjoint. The first two vertices recover $d$ from $s,b$. The first and last recover $b$ from $s,d$, and the second and last similarly recover $c$.

Each $z$ receives at most $m^2$ generators. On $\Omega_\delta(m)$ choices it receives $\Omega_\delta(m^2)$. By graph triangle removal, e.g. [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) with $d=2$ in the reference, the total number of graph triangles is $\Omega_\delta(m^4)$. For such a triangle keep the generator $(d,b,c)$ for its first-two edge. Call its actual third graph vertex $a_0$. The other two edges supply successes
$$
        (a_0,b',c),\qquad (a_0,b,c'),\qquad
        F(a_0,b')=F(d,b),\quad H(a_0,c')=H(d,c).                 \tag{2}
$$
Both new successes have output $z$. By the $L$ equality at $a_0$,
$$
                              G(b',c)=G(b,c').                    \tag{3}
$$
The graph triangle including its output is recovered from $a_0,b,c,b',c'$. Indeed the first equality of (2) recovers $d$, after which $s,t,z$ are determined. These conclusions also hold for generating triangles.

## 3. A fourth independent input

There are at most $m^3$ choices of $\omega=(b,c,b',c')$ satisfying (3), since $b,c,b'$ determine $c'$. For each such choice let $D_\omega$ consist of the vertices $a_0$ retained in §2. Cauchy gives
$$
            \sum_\omega |D_\omega|^2\gg_\delta m^5 .
$$
Choose $a_0,a\in D_\omega$ in order. Retain the $d$ for $a_0$, allowing $a$ its own unrelated generator. The successes at $a$ give
$$
                E(F(a,b),c')=M(H(a,c),b')                       \tag{4}
$$
by (3) and their $L$ equalities. Fix $a_0$ by averaging. Then $b'$ is a partial Latin function $B(d,b)$ given by $F(a_0,b')=F(d,b)$. Likewise $c'=C(d,c)$ via $H(a_0,c')=H(d,c)$. We obtain $\Omega_\delta(m^4)$ **distinct** $(a,b,c,d)$ satisfying
$$
               E(F(a,b),C(d,c))=M(H(a,c),B(d,b)).               \tag{5}
$$
Indeed $b',c'$ are recovered from those four inputs and the fixed $a_0$.

This is precisely the mixed grid relation. Use the array
$$
            \begin{array}{ccc}
              a& b &F(a,b)\\
              c& d &C(d,c)\\
              H(a,c)& B(d,b)&z'
            \end{array}
$$
with $z'$ given by (5). By [grid transfer §2](ramsey/grid-transfer.md) followed by [joint box labels §2](ramsey/joint-box-labels.md), each of the roles $E,F,M,H$ gives the asserted count in its own table. All these entries were used in the original successful triples. Permuting the three inputs to (1) gives the other roles too. The graph removal steps here use a positive fraction of the full four-input count, so arbitrary additional restrictions on the successful triples do not need to persist upon recombination.

Each cell in a specified role of the mixed array occurs at most $m^2$ times, by choosing two free positions on a parallel line. Retain the cells of load at least $\rho m^2$ for a sufficiently small fixed $\rho>0$. Any fixed positive-density subset of these retains positive array density with just that role restricted. Applying the same transfer to the restricted role proves the hereditary assertion.

## 4. Original vertices and marks

If one role of (1) consists of ordered readings of blocks in a linear triple system, use separate copies of the vertex set for its three positions. One can first randomly split the ground set into three parts and retain just the assignments having this role in its prescribed parts, losing only a constant factor since that triple has distinct entries. Applying §§2–3 to the resulting list gives actual grids on nine distinct points. This works also after selecting one mark or one colour at the desired role before the argument.

In particular, a partial Steiner triple system with a positive cubic count of Fano planes minus a line, even with just one of the six blocks required in a specified mark, has a positive fourth-power grid count in the mark. Indeed take the ordered six relations
$$
          (a,b,s),\ (a,c,t),\ (b,c,u),\
                   (s,c,z),\ (t,b,z),\ (u,a,z).
$$
They give (1), and the ordered roles of a marked block may be fixed by pigeonholing. The same holds for six different bounded-codegree relations when one is an actual marked role. This strengthens the four-block output of the six-line test in [Fano roots](ramsey/fano-roots.md) at the level of grids.

## 5. Rich cyclic shifts

In [cyclic load §2](cyclic-load.md) the two path readings coincide with the closing cell on $\Omega(m^3)$ triples $(x,A,K)$ after freezing one letter and a list slot. In (1) take
$$
 \begin{array}{lll}
       a=x,& b=A,& c=K,\\
       F(x,A)=U_A x,& H(x,K)=V_K x,&G(A,K)=s(A,K),\\
       E(p,K)=P_K p,&M(d,A)=P_A d,& L(s,x)=P_s x .
 \end{array}
$$
Each two-step prefix has one fixed and one variable label, making $F,H$ partial Latin. The list graph has bounded pair codegrees: with any three of $a,h,k,s$ from the path notation specified, the fourth has at most $2/\eta$ choices in the rich list by (2) of cyclic load and its symmetric versions. This holds also when the first label and not the second is fixed. Apply §§1–3 to the $L$ role, which is an actual orientation of the original table.

Thus the **same absolute** $\epsilon$ as in cyclic load works for
$$
           P\ge1/2-\epsilon\quad\Longrightarrow\quad
                      \Omega(m^4)\text{ actual grids}.            \tag{6}
$$
In particular this improves [prism third](prism-third.md) without requiring box tip transfer. The direct tetrahedron argument of cyclic load still avoids the mixed grid theorem when only one prescribed orientation is needed.

## 6. Local intercalate triangles, including a single marked incidence

At the end of [local triangles §4](local-triangles.md) take $a=t$, $b=a_2$, $c=k$. The two intermediate functions are $F(t,b)=V_b t$ and $H(t,c)=U_c t$. The outer functions are $E(p,c)=U_c p$, $M(d,b)=V_b d$, and $L(s,t)=P_hP_s t$. These are partial Latin by the same two-step rule. The closing label $G(b,c)$ is obtained on the row part by
$$
                        P_s y=P_h U_c V_b y
$$
with $y,h,a_1,i$ fixed as there. This is partial Latin too, since varying either free letter with the other fixed changes the endpoint injectively. The original cell for $L$ is $(P_h L(s,t),t,s)$, recovered by fixed partial permutations within the roles. Under the mark condition of local triangles §6 this is exactly the required marked cell.

Consequently any positive mean local triangle density, even weighted by the mark of a single incident position as there, forces $\Omega(m^4)$ grids inside that mark. It gives the same conclusion for one colour under any fixed colouring of the mark, and the same colour can supply cubic matched counts for all three choices of pivot. In particular $o(m^4)$ grids imply the hereditary $1/2+o(1)$ intercalate bound of local triangles (2).

The proof gives no converse from an arbitrary fixed positive prism density. No near-fullness of the partial Latin table is required.

## 7. A criterion using ternary functions

Here is a version that does not assume any Latin condition on the **auxiliary** functions. Fix a partial Latin table $T$ of order $m$. The following three conditions are quantitatively equivalent at positive density along a sequence. All constants are fixed before $m$ grows.

1. $T$ has $\Omega(m^4)$ grids.
2. There are $\Omega(m^3)$ triples $(a,b,c)$ with each input ranging over a set of size $m$, on which
$$
          Z(a,b,c)=T(F(a,b),c)=M(H(a,c),b)=L(G(b,c),a)           \tag{7}
$$
for arbitrary partial functions. The intermediate values have alphabets of size at most $C m$. On the specified triples fixing two inputs and the output leaves at most $C$ possibilities for the remaining input. This last condition is automatic in the $c$ direction.
3. There are $\Omega(m^3)$ triples $(a,b,c)$ with
$$
           T(f_a b,c)=T(b,h_a c)=g_a T(b,c)                     \tag{8}
$$
for partial injections $f_a,h_a,g_a$ on the respective axes, at most $m$ choices of $a$, and at most $C$ choices of $a$ per prescribed input and output of $g_a$.

The assertion remains true for a given mark by replacing $T$ everywhere by that mark. Only one of the three outer functions of (7) needs to be actual. All other functions may be chosen after the table is given. One can equivalently specify the two auxiliary decompositions by listing at most $C m$ candidate unary functions in each remaining direction. Each pair of fixed inputs selects a function, whose values need only be correct on the retained triples. The statement concerns one **common** set of successes. Separate large sets need not intersect.

### From arbitrary functions to Latin relations

For the implication $2\Rightarrow1$, write $\delta m^3$ for a lower bound on the number of successes. First drop all successes at any fixed pair of inputs with fewer than $\rho m$ extensions, taking $\rho>0$ small in terms of $\delta,C$. Do this simultaneously on the original list. The total loss is at most $3\rho m^3$. For example, fix $a,p$. Over all original successful readings of $F(a,b)=p$ there are at most $Cm$ triples, since at each $c$ the output $T(p,c)$ is determined and at most $C$ choices of $b$ work. Hence at most $C/\rho$ values of $b$ survive with $a,p$ prescribed. The same holds for $b,p$. This argument works for each inner function with its own outside evaluation. Thus on the surviving input pairs each inner relation has bounded pair codegrees, and each intermediate value has at most $(C/\rho)m$ producing pairs.

Next trim the three outer functions at all input pairs with fewer than $\sigma m$ remaining uses, losing at most $3C\sigma m^3$. At any fixed outside input $c$ and output $z$ there are at most $Cm$ surviving triples by fixing $a$ as well. At fixed intermediate value $p$ and output $z$ there are at most $C(C/\rho)m$ triples by first choosing a producing pair and then recovering the outside input up to $C$ choices. This proves bounded pair codegrees for the remaining outer relations too. Take $\rho,\sigma$ small enough to leave a positive fraction. Apply §1. The proof also covers any orientation in which one given table is an inner function.

### From grids to synchronized injections

For $1\Rightarrow3$, apply [grid transfer §§2–3](ramsey/grid-transfer.md) up to its (6), choosing $T$ in the first role. In detail the ordered grid uses six functions on the rows and columns of the mixed array. Choose a fixed role ordering supporting positive density. Fix the two first outputs in the last row, and count the graph corners with equal entries on the two arms as in (4) there. The change of one input of the corner at fixed output induces $f_i$ on rows or $h_i$ on columns. Both arms have the same entry $B'$, giving the common output change $g_i$ by inverting the last column. This supplies at most $m^3$ indices $i$ and $\Omega(m^5)$ pairs of an index and an original cell satisfying (8). Each $g_i$ is a partial injection and prescribing $g_i z=z'$ leaves at most $m^2$ indices. These are precisely the conclusions of (5)–(6) there, before the return to actual boxes.

Pad to $m^3$ indices with empty maps. Sample $m$ indices independently with replacement. For each $(z,z')$, keep only its first occurrence among the sampled maps and delete it from later maps, discarding all corresponding successes. A specific original index with this pair has probability at least
$$
       \frac1{m^3}\sum_{l=0}^{m-1}(1-1/m)^l
                        \ \ge\ (1-e^{-1})/m^2
$$
of being the first at that pair. Each success uses one such pair, so by expectation some sample retains $\Omega(m^3)$ successes. This gives (8) even with $C=1$. Finally (8) implies (7) by using $F(a,b)=f_a b$, $H(a,c)=h_a c$, $G(b,c)=T(b,c)$ and the displayed outer functions of (8), in the appropriate argument order. The first two readings give uniqueness along $c$ and $b$, and the third bounds the possible $a$.

The equivalence has a direct elementary variant for the four-cell output alone. In (7), the proper input condition and the two trimming steps let one use the four faces of [cyclic load §2](cyclic-load.md) after splitting into Latin pieces. For the actual table in another role, the six-line diagram admits a relabelling. Its three pairs of lines through one of the three vertices of degree two correspond to the three partitions of the four degree-three vertices into pairs. Permuting these four vertices acts transitively on the lines.

### A consequence for missed inputs

Suppose (7) is required on a fixed set of $\delta m^3$ triples with $T$ used only on the indicated actual positions, including any chosen mark. Suppose the line multiplicity condition holds there. For each of the other directions, let a pair of fixed inputs specify a probability distribution on at most $C m$ available functions from its dictionary of size $C m$. On every one of the triples suppose each distribution gives the required output with probability at least $\kappa>0$. Choose functions independently for the pairs and directions. The mean number of simultaneous successes is at least $\kappa^2\delta m^3$, so (7) still forces grids. The same proof works with only a positive lower bound on the *mean of the products* of the two success probabilities. It does not allow an unbounded total dictionary merely because each individual list is short.

[DATA] [Checker](code/check_codex_three_brackets.py) tested 55,405 successes in 76 systems with independently relabelled additive tables and ordered binary Fano inputs restricted at each role in turn. It verified 480,721 graph triangles, 4,125,511 mixed arrays, and 7,406 reverse roots from sampled indices on additive tables. These are finite recovery and counting checks. The removal and limiting implications are provisional hand proofs.
