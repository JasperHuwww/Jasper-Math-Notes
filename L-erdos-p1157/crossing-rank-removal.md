# Removing all four-sets using the rank of the occupied crossing matrices

[PROOF, provisional hand proof] This finite reduction is specific to actual four-edge sets in a partial Latin table. It needs no asymptotic regularity, inverse theorem or external removal result. It uses the occupied restriction in [opposite lifts §1](opposite-lifts.md), now on the **same edge space** for all orientations.

## 1. Two rank bounds

Let $E\subset X\times Y\times Z$ be a partial Latin table with $m$ triples, and give $\mathbb R^E$ its Euclidean structure. At each pivot $s$ in any of the three parts, compute the loop-deleted crossing matrix on the other two parts, compress to their occupied positions and identify each such position with its unique triple. Call the resulting symmetric partial permutation $A_s$ on $E$. Use disjoint names for the three parts. One may also work with just a prescribed subset of the pivots, counting witnesses supplied by those pivots.

Let $G$ on $E$ have an edge for every transposition in any of the $A_s$. Write $\tau$ for its ordinary vertex cover number and $\Delta$ for the least number of triples whose deletion kills every four-set on at most seven points, with all pivots tested. Define
$$
      r=\max_{t\in\mathbb R^{X\sqcup Y\sqcup Z}}
                        \operatorname{rank}\sum_s t_s A_s,\qquad
      \bar r=\mathbb E_\epsilon\operatorname{rank}\sum_s\epsilon_s A_s
$$
over independent fair signs on the pivots. Then
$$
 \boxed{\quad \Delta\le\tau\le2\bar r,
              \qquad \bar r\le r\le 2\tau.\quad}                \tag{1}
$$
In the restricted version $\Delta$ only concerns the designated witnesses. Every maximal matching of $G$ yields a deletion list of size at most $2\bar r$ by taking both endpoints of its edges. A second list of size at most $2r$ comes from one maximum-rank matrix.

For the correspondence, a transposition exchanges two occupied crosses belonging to two different matched arms at $s$. Both rows and both columns are distinct, and the crossed labels differ from $s$. Equal crossed labels give six points, different ones give seven. Conversely a four-set on at most seven points has at least two vertices per part by linearity. Two parts have size exactly two and all four pairs between them occur. A repeated label in the third part occupies opposite corners, giving the required transposition of the complementary pair. Thus a cover suffices, even though deleting a matched arm may also destroy the witness. Restricting to a fixed cover, the complementary principal submatrix of every sum vanishes. This gives the upper rank bound $2\tau$ by splitting into the covered rows and the remaining rows supported on the covered columns.

## 2. A cover from a maximum rank sum

Choose $D=\sum t_s A_s$ of rank $r$ and let $U$ project onto its range, $V=I-U$. For every $s$,
$$
                           V A_s V=0.                          \tag{2}
$$
Indeed in the range-kernel decomposition the range block of $D+z A_s$ remains invertible at small real $z$. Its Schur complement must vanish by maximality. This complement is $z V A_s V+O(z^2)$ on the kernel. The extreme ranks zero and $m$ are immediate. Nonnegative coefficients suffice for the definition of $r$, since a nonzero maximal minor polynomial cannot vanish on an open orthant.

Put $\ell_i=\|U e_i\|^2$ for the coordinate vectors. For a graph edge $ij$ supplied by $s$ we have $A_s e_i=e_j$ and $\|A_s\|\le1$. Thus
$$
       \sqrt{1-\ell_j}=\|V A_s e_i\|
               =\|V A_s U e_i\|\le\sqrt{\ell_i}.
$$
Hence $\ell_i+\ell_j\ge1$ on every edge and $\sum_i\ell_i=r$. Taking all $\ell_i\ge1/2$ proves the first cover bound. In particular every matching has at most $r$ edges. The finite argument does not require the matrix of all positive unit weights to have maximum rank.

## 3. Signs suffice up to a constant

Take the $k$ endpoints of any nonempty matching of $G$. On these indices restrict $A_s$ to $C_s$ and let $a_{ij}=\sum_s(C_s)_{ij}$. The support has a perfect matching. We first find positive diagonal matrices $D$ such that the squared row masses of the list $H_s=D C_s D$ satisfy
$$
             d_i=\sum_{s,j} (H_s)_{ij}^2\longrightarrow1
                 \qquad(1\le i\le k).                            \tag{3}
$$
For $u>0$ minimize
$$
        \sum_{ij}a_{ij}\exp(x_i+x_j)-2\sum_i x_i+u\sum_i x_i^2 .
$$
The first two terms together are at least $k$ by keeping just the two directions of each matching edge and using $\exp(t)\ge1+t$. Thus a minimizer exists and $u\sum_i x_i^2$ is bounded independently of $u$ by comparison with zero for this finite board. Use $D_{ii}=\exp(x_i/2)$. The derivative gives $d_i=1-u x_i\to1$ as $u\downarrow0$. This proof permits some scaled edge weights to approach zero.

For $C=\sum_s\epsilon_s H_s$ the mean trace of $C^2$ is $\sum_i d_i$ and
$$
        \mathbb E \operatorname{tr} C^4
            \le 3\operatorname{tr}\big(\textstyle\sum_s H_s^2\big)^2
            =3\sum_i d_i^2 .                                     \tag{4}
$$
Indeed two of the three pairings give $\sum_{s,t}\operatorname{tr} H_s^2 H_t^2$ directly, and the third is bounded by the same sum using $\operatorname{tr}(H_s H_t)^2\le\|H_s H_t\|_{\rm HS}^2$. The words with all indices equal can be counted three times for this upper bound. Each $H_s$ is a weighted partial permutation so $\sum_s H_s^2$ is diagonal. By Cauchy first on the eigenvalues and then on the sign choices,
$$
        (\mathbb E\operatorname{tr} C^2)^2
             \le\mathbb E\operatorname{rank}(C)\,
                            \mathbb E\operatorname{tr} C^4 .
$$
Compression cannot raise rank and the diagonal scalings are invertible. Letting $u$ decrease proves $\bar r\ge k/3$. For a maximal matching the $k$ endpoints form a cover. This gives the earlier constant three in (1). The improvement to two is below.

### 3.1. Update by the parallel Ramsey session

The [paired sign argument](ramsey/paired-sign-rank.md) supersedes the scaling estimate. Here is a check including the threshold variant. Fix $0\le t<1$. Let $B=\sum\epsilon_s A_s$ and let $V$ project to $|B|\le t$. Use primes for the corresponding objects after flipping sign $s$. Since $B-B'=2\epsilon_s A_s$,
$$
                 \|V' A_s V\|\le t .
$$
For $A_s e_i=e_j$, put $a=1-V_{ii}$ and $b=1-V'_{jj}$. In $\langle V'e_j,A_s V e_i\rangle$ the main coordinates contribute $(1-a)(1-b)$. The rest has modulus at most $\sqrt{ab(1-a)(1-b)}$ by orthogonality and contraction. Thus
$\sqrt{(1-a)(1-b)}-\sqrt{ab}\le t$, also if either main coordinate vanishes. Multiply by the sum of those two square roots, at most one by Cauchy. It follows that $a+b\ge 1-t$. The two sign laws are identical, so the averaged diagonals of $(I-V)/(1-t)$ form a fractional cover. Every matching has size at most $\mathbb E\operatorname{rank}(I-V)/(1-t)$. Take $t=0$ and all endpoints of any maximal matching. This proves (1), and the same proof at $t>0$ only counts singular values above $t$.

## 4. A quantitative reformulation of the open problem

Let $f_{\rm lat}(n)$ denote the largest size of a partial Latin table on three $n$-sets free of the four-sets. Then for **every** $E$ of this order,
$$
            \bar r(E)\ge (|E|-f_{\rm lat}(n))/2,\qquad
            r(E)\ge (|E|-f_{\rm lat}(n))/2.                       \tag{5}
$$
Consequently $f_{\rm lat}(n)=o(n^2)$ is equivalent to each of the following assertions, taken separately.

* At every fixed lower density, $\bar r(E)=\Omega(n^2)$.
* At every fixed lower density, $r(E)=\Omega(n^2)$.
* At every fixed lower density, some maximal matching of the crossing graph has $\Omega(n^2)$ edges.

The forward implications follow from (5) and the cover by endpoints, and the reverse implications hold since a free table gives zero matrices and an empty graph. A uniformly positive probability of quadratic rank suffices for the first condition and is also necessary since rank is at most $n^2$. The reduction to partial Latin tables for linear triple systems uses a random tripartition and retains a fixed positive fraction. For general triple systems at most three triples may contain a given pair in a free system, and greedily retaining a triple conflicts with at most six others, so this reduction also applies there.

In particular a candidate construction with subquadratic signed rank along a dense sequence would give a genuine dense free sequence after deleting $o(n^2)$ triples. Merely bounding the number of ordered witnesses by $o(n^3)$ is inadequate. The three-star construction actually has full occupied rank at every one of its pivots taken as an orientation, by [opposite lifts §6](opposite-lifts.md).

No lower rank estimate sufficient for unrestricted BES is known here. The cover and matrix bounds are comparisons for the actual crossing graph. They do not assert that a small hitting set for the four-sets itself covers every such graph edge.

## 5. The reverse bound for the deletion number fails on individual tables

Take $k\ge1$ and the $3k+1$ triples
$$
     h=(x_0,y_0,s),\quad h_i=(x_i,y_i,s),\quad
     a_i=(x_0,y_i,t_i),\quad b_i=(x_i,y_0,u_i)
                 \qquad(1\le i\le k)
$$
using distinct named vertices in each part. The only witnesses are $\{h,h_i,a_i,b_i\}$. In the row-column shadow the only complete rectangles use rows $0,i$ and columns $0,i$. The only other possible matched labels in those two parts would require a cross joining a private $t_i$ or $u_i$ to a different row or column, which is absent. Equivalently, two different $h_i$ at $s$ miss their off-diagonal row-column positions. At $x_i$ or $y_i$ the two arms miss a private label incidence, and at $x_0$ or $y_0$ any two arms do as well. Hence $G$ is $k$ disjoint edges $a_i b_i$ and isolates. Here $\Delta=1,\ \tau=k,\ \bar r=r=2k$. This illustrates why (5) uses the global free maximum. The example has vanishing density as $k$ grows.

[Finite checker](code/check_codex_crossing_rank.py) compared all unordered four-sets with the three pivot constructions and tested the matching bounds by integer elimination, enumerating signs up to global reversal on instances with at most eleven active pivots. The first run used 888 tables, 2,570 unordered witnesses and 66,448 sign patterns. On 95 of the tested tables the rank varied with the signs. The generic rank test only uses attained lower bounds from finite evaluations. The formal Schur complement and scaling arguments remain hand proofs.
