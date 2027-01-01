# Bounded ordinary fourth moment and short proofs on every generator

[PROOF, provisional hand proof] This uses [eight-ten](eight-ten.md) and, for the extremal assertion, only the finite-volume inequality in [extremal names](extremal-names.md) or the rectangle bound in [half cap](half-cap.md). There is no inverse-theorem input. As in those notes, the existence of a positive extremal value is conditional.

## 1. Compressing a finite presentation

Let $T$ be partial Latin with parts of size at most $n$, minimum degree $\delta n$ and $K=\mathcal N_T/n^4$. Set $M=\lceil K\delta^{-16}\rceil$. Use cyclic cell words on the three axes. For each axis join pairs of word distance at most ten and take connected components. Their total number is at most $3M$. Within each component the word diameter is at most $20M$. Indeed every second vertex along a shortest graph path gives a ten-separated set. This uses all the vertices of the original table.

Collapse these components on each axis. As long as two represented triples with two identical coordinates have different third coordinates, merge the conflicting classes. The resulting table is partial Latin. One further operation will be useful. In the current table look for two complete rectangles with three matching outputs at corresponding corners and a discrepancy at the remaining corner, on any output axis. Merge the two discrepant classes. Iterate both operations until neither applies.

Each class along this process has bounded **original** word diameter. If the preceding maximum was $D$, the comparison of two represented cell words costs at most $2+2D$ between the chosen outputs at a Latin conflict. In a rectangle comparison use one physical entry per represented corner. Replace each of its three vertices by the chosen representative of its class at cost at most $3D$ per entry. Then [eight relators](eight-relators.md) gives distance at most $8(1+3D)$ between representatives of the discrepant classes. Allow $2D$ more to reach any two members. Both operations are therefore covered by
$$
          D_0=20M,\qquad D_{i+1}=26D_i+8,\qquad D_*=D_{3M}.       \tag{1}
$$
In particular all merged vertices are equal in the physical presentation. Identifying them in that presentation changes nothing. Conversely the remaining relations, after identification, are exactly the cell words of the terminal table. This proves an isomorphism of presentations at the level of groups, compatible with every generator. The same holds with any two pins on different axes.

This argument works even with unbounded $K$, though the cost is then large. One does not solve the word problem in the terminal partial presentation. When $K$ stays bounded, even without extremality only a finite number of presentations can arise at fixed $\delta$.

## 2. When the terminal table is full

Consider either of the following sequences, with $K$ bounded and minimum degrees at least $\delta n$.

1. Free tables extremal for positive fixed weights in [extremal names (1)](extremal-names.md) with limiting ratio $d>0$.
2. Tables on three $n$-sets of density tending to half with $o(n^3)$ witnesses. Here one may discard $o(n)$ vertices per part and $o(n^2)$ entries to achieve the stated degree floor. Keep the original $n$ for normalization.

The terminal partial table is full on all three projections for all sufficiently late terms. Indeed pass to any subsequence with the terminal incidence pattern fixed and class masses convergent, using uniform physical vertices on each part. In case 1 let $p_i$ denote the mass of the selected class in part $i$. For a terminal cell the limiting relative entry mass is at most
$$
           \prod_i p_i^{1-\lambda_i}
              =\prod_i(p_jp_k)^{\lambda_i}
              \le\sum_i\lambda_i p_jp_k,\qquad \{i,j,k\}=\{1,2,3\}.
$$
The first bound is the extremal volume inequality. The upper bounds sum to at most one by the three Latin projections, while the entry masses sum to one. Hence all positive-mass pairs occur and their completions have positive mass. In case 2 each relative entry mass is at most each of the three pair products by the one-sided half cap on each projection. Summing on a projection gives the same conclusion. In both cases all three limiting class masses on each positive cell are equal. A zero-mass class is impossible. A vertex in it has a linear number of entries and only $o(n)$ vertices lie in zero-mass classes of the two opposite parts. It must meet a pair of positive classes, contrary to uniqueness. Thus all classes have limiting mass $1/m$ and all cell proportions tend to $1/m^2$ for the common terminal order $m$. No lower bound uniform in unbounded $m$ is used.

A full terminal table is a group table up to separate bijections. To see it, identify the two input sets with the output set via the column and row at two chosen pins, making a loop with identity $1$. Write its product as $a*b$. The two rectangles on rows $(1,a)$ and $(b,a*b)$, respectively, and columns $(b,b*c)$ and $(1,c)$ have the same first three corners. They give $a*(b*c)=(a*b)*c$. A loop is Latin, so this is a group. Repeated inputs are allowed, or the identity cases can be read separately.

Using the convention $A_x B_y=C_z$ and pins $A_{x_0}=B_{y_0}=1$, all three copies of each loop element become the same generator by its identity row and column. The remaining relations are precisely its multiplication table. Thus this group is the normalized universal group, and the terminal classes are exactly the same-axis equality classes, even before pinning. Every within-class pair has **unpinned** word cost at most $D_*$ from (1). Across two classes on the same axis the cost is infinite by the group labelling. The conclusions and bound are independent of merge choices.

## 3. Stabilizing under deletions

The following subsequential improvement is useful when the error sets depend on the target. On a subsequence in §2 one may first remove $o(n)$ vertices and $o(n^2)$ entries to obtain a core $T_0$ with a degree floor $\delta n/2$, and a fixed terminal group order $m$. There is a constant $\rho>0$ such that **every** further restriction deleting at most $\rho n$ vertices on each side and $\rho n^2$ additional entries, and retaining minimum degree $\delta n/4$, has the very same equality classes restricted to its vertices. Within these classes the unpinned word bound is (1) with $\delta/4$ in place of $\delta$ and the original upper bound on $K$.

To prove this choose, over all subsequences and negligible deletions with degree floor $\delta n/4$, the largest terminal order occurring along an infinite subsequence. There is a finite bound by §1. The input of §2 persists after such losses. Remove any vertices with remaining degree below $\delta n/2$ from the chosen terms, charging their $o(n)$ number to the losses at the original degree floor. More precisely remove simultaneously those of degree below $3\delta n/4$, so the stated floor holds after their removal. Every old class survives by its linear size. The original group reading on surviving vertices continues to satisfy all relations. Hence further deletion can only refine the surviving classes, and maximality gives the same partition eventually. Call this new sequence $T_0$.

If the uniform assertion fails for all $\rho>0$, pass to a diagonal subsequence of contrary deletions with $\rho\to0$. Section 2 applies to that sequence. Every class again survives, and any strict refinement increases the order. The diameter bound for the surviving equalities also follows from §§1–2 on this sequence. Both conclusions contradict failure. The argument proves the existence of a fixed $\rho$ and does not compute it.

## 4. A quantitative metric consequence

Write $D$ for the bound just obtained and fix any labelling of the vertices of $T_0$ into a group with bi-invariant distance. For a common threshold $u\ge0$, let $b$ entries have cyclic error greater than $u$. If $b\le c_0n^2$, with $c_0$ a sufficiently small fixed constant, discard all vertices incident to more than $\delta n/8$ bad entries. Their number on each side is at most $8b/(\delta n)$. Remove the remaining bad entries. Each surviving vertex loses at most $\delta n/8+16b/(\delta n)$ entries, so §3 applies. In particular any two surviving vertices in one original class have image distance at most $Du$.

Since all classes have linear size, for uniform independent vertices of any prescribed common class the probability of distance greater than $Du$ is at most $C b/|T_0|$ with a fixed constant also covering larger $b$. For any $p>0$ integration yields
$$
   \mathbb E_{\rm class} d(g_v,g_{v'})^p
        \le CD^p\,\mathbb E_{xyz\in T_0}d(g_x g_y g_z,1)^p.         \tag{2}
$$
The tail bound itself uses a common core for all thresholds, label groups and metrics. It does not assert that an approximate homomorphism of the finite terminal group into a target is close to an exact homomorphism in that target.

Every pair of vertices in one class also has $\Omega(n)$ proofs with pairwise disjoint entry supports in the core. Greedily delete the at most $D$ used entries per proof. Up to a sufficiently small multiple of $n$ proofs the total degree loss at every vertex is below $\delta n/4$, so §3 continues to apply. Only the entries used as relators count in the support.

These conclusions concern the original extremal sequence after the stated small losses and a subsequence. [Rigid free tables](rigid-free-tables.md) treats a constructed sequence without assuming bounded $K$ or extremality. Nothing above asserts the boundedness of $K$ from a small witness budget.
