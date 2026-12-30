# A pair of missing triangles forces overlaps in both directions

**Update.** The [octahedron estimate](ramsey/octahedron-diamonds.md) with [scale transfer](scale-transfer.md) now rules out the simultaneous assumptions of a vanishing bit and uniform integrability in the half regime, even at subcubic count. The conditional implications below predate that step.

[PROOF, provisional hand proof] This is a finite transfer valid at arbitrary density. It gives a stronger localization of the octahedron requirement of [opposite centres §5](opposite-centres.md) under the hypotheses of [reverse masks §4](reverse-masks.md). It uses no signed correlations or spectral estimates after one has obtained the multiplicity input. The ordered Latin octahedron convention is the one in [the parallel count §§5–6](ramsey/isolated-arcs.md).

**Continuation.** [Synchronized arrays](synchronized-arrays.md) gives simultaneous grids with any fixed side sizes and any fixed number of copies, preserving the three array outputs.

## 1. The finite inequality

Let $D\subset X\times Y\times Z$ be any partial Latin square, each part of size $n$. Define $P_s$ from $X$ to $Z$ by its entries of label $s\in Y$ in $D$. All equations involving these partial maps require definedness. Let $m_D(a,b,c)$ count the representations
$$
          (a,s,t),\quad (r,b,t),\quad (r,s,c)                     \tag{1}
$$
in $D$. One may restrict to any sublist of these, for example by requiring the three outer pairs missing in a larger host. Repeated indices are allowed in the upper bound. Let $\mathcal N_D$ be the number of ordered pairs of ordered rectangles of $D$ with identical ordered entries. First allow repetitions everywhere. With $d_b$ the number of triples with label $b$,
$$
 \boxed{\quad \left(\sum_{a,b,c}m_D(a,b,c)^2\right)^2
                  \le \left(\sum_b d_b^2\right)\mathcal N_D
                  \le n^3\mathcal N_D . \quad}                    \tag{2}
$$
The first coefficient could be decreased to the size of the support of $W$ below. For the complete addition table of a binary vector space, without the hole or distinctness requirements, both inequalities are equalities.

Use three sets of ordered pairs, writing $d=(s,j)$ of labels, $e=(r,r')$ of rows and $v=(t,u)$ of entries. Define zero-one matrices by
$$
 \begin{split}
       L_{de}&=1_{\{P_s r=P_j r'\}},\\
       V_{dv}&=1_{\{\exists a:P_s a=t,\ P_j a=u\}},\\
       W_{ev}&=1_{\{\exists b:P_b r=t,\ P_b r'=u\}} .
 \end{split}
$$
Each row and column of each matrix has at most $n$ ones by linearity. In the last matrix there are exactly $\sum_b d_b^2$ ones since $r,t$ determine $b$.

A pair at a common outer triple consists of (1) and $(a,j,u),(r',b,u),(r',j,c)$. Hence its data give $L_{de}V_{dv}W_{ev}=1$, with the omitted $c,a,b$ uniquely recovered. Without any restrictions this is a bijection. Thus, writing $\langle\cdot,\cdot\rangle$ and $\|\cdot\|_F$ for the ordinary unnormalized Frobenius pairing and norm,
$$
 \begin{split}
   \sum m_D^2 &\le \langle W,L^\top V\rangle,\\
   \|L^\top V\|_F^2
       &=\langle LL^\top,VV^\top\rangle
             \le\|LL^\top\|_F\|VV^\top\|_F=\mathcal N_D .          \tag{3}
 \end{split}
$$
For the last equality, squaring $(LL^\top)_{(s,j),(k,l)}$ selects two ordered row pairs $(r_i,r'_i)$ with $P_s r_i=P_j r'_i$ and $P_k r_i=P_l r'_i$, giving the rectangles on columns $(s,k)$ and $(j,l)$ respectively. Squaring the analogous entry for $V$ gives two row pairs $(a_i,a'_i)$ with $P_s a_i=P_k a'_i$ and $P_j a_i=P_l a'_i$, giving rectangles on columns $(s,j)$ and $(k,l)$. Both count exactly the same ordered statistic with different roles of the four label indices. Apply Cauchy–Schwarz in the first line to prove (2).

The proof gives more than large overlap in either ordering separately. There must be many choices of **the same four labels** for which both cross comparisons allow large lists. The count $\|L^\top V\|_F^2$ in (3) should be kept separate from either ordinary octahedron count.

## 2. A local statement for the six specified edges

Write $P=\sum m_D^2$. For a given counted pair at $d,e,v$, call $d'=(k,l)$ an alternative if
$$
 L_{d'e}V_{d'v}=1,\qquad
             (LL^\top)_{dd'}\ge\theta n,\quad
             (VV^\top)_{dd'}\ge\theta n.                          \tag{4}
$$
If desired require the new six edges with $d'$ in place of $d$ to form another counted pair under the same restriction. In particular its two outer vertices $a',c'$ can change and the middle label $b$ stays fixed.

For $0<\theta\le1$ the number of counted pairs with fewer than $\theta n$ such alternatives is at most
$$
                             3\sqrt{\theta}\, n^4.                \tag{5}
$$
To prove this, restrict to this set of bad pairs, of size $P_0$. Square the number of bad choices at each $e,v$ and sum. There are at most $n^3$ such keys, hence at least $P_0^2/n^3$ ordered pairs of bad choices in the resulting sum. Among them the choices passing both overlap tests contribute at most $\theta n P_0$. The rest contribute at most
$$
        \theta n \sum_{d,d'} \big((LL^\top)_{dd'}+(VV^\top)_{dd'}\big)
                                       \le 2\theta n^5 ,
$$
since the sum of each Gram matrix is a sum of squares of at most $n^2$ degrees of size at most $n$. Also $P_0\le n^4$ by (3), or by counting $d$ at each $e,v$. This proves (5), even with $\sqrt3$ in place of three.

One can discard choices with repeated labels among $s,j,k,l$ at a cost of at most four alternatives per pair with $s\ne j$. Indeed prescribing either $k$ or $l$ fixes the other at fixed $e,v$. The exception $k=l$ would force $r=r'$ and $t=u$, already impossible at $s\ne j$. The pairs $s=j$ number at most $n^3$. For labels all distinct, each large overlap yields ordinary octahedra using the original pair of rows in that overlap and a second independent row pair. If we require four distinct rows and four distinct output entries in each such octahedron, only $O(1)$ row pairs are lost. Each prescribed row or output in the second row pair occurs with bounded multiplicity, since all four labels are fixed and each row in the overlap determines its partner. In particular (4) gives linear-sized choices of both types through the original data. It does not force the two additional row pairs from the two types to be the same.

For the unrestricted octahedron count in (2), repetitions of a row or column or of two entries in one rectangle, or a shared row or column between rectangles, contribute $O(n^4)$ as in [opposite centres §5](opposite-centres.md). Thus $P=\Omega(n^4)$ gives $\Omega(n^5)$ ordinary octahedra with all four distinct rows, all four distinct labels and all four distinct entries. Separately, by (3) and the overlap bound on bad choices, $\Omega(n^3)$ ordered label quadruples have both overlaps $\Omega(n)$.

## 3. Application to the half regime

Assume (3) of [reverse masks](reverse-masks.md), namely tightness of $n/m$ in the full triangle law. At this step the half regime and $N=o(n^3)$ suffice. For any $D$ of size at least $\delta n^2$ inside the actual square, use $m_D$ requiring all three edges of each triangle in $D$ and all three outer pairs missing in the full square. Then
$$
      \sum m_D^2=\Omega_\delta(n^4),\qquad
                  \mathcal N_D=\Omega_\delta(n^5).                \tag{6}
$$
Indeed, the graph of the three shadows of $D$ has $|D|$ edge-disjoint triangles. By the graph triangle removal lemma in its usual contrapositive form there are $\Omega_\delta(n^3)$ graph triangles, with only $O(n^2)$ coming from single hyperedges. Each remaining graph triangle gives three different members of $D$ arranged as (1). Failure of an outer hole would give an angle in the host with both crosses positive, hence only $O(N)$ losses, since that angle and the choice of its joining cross determine the triangle. Thus the restricted representation count is $\Omega_\delta(n^3)$. For the first bound of (6), keep at least half the representations above a fixed small cutoff on $m/n$ using tightness in the **host**. There are $O_\delta(n^2)$ remaining roots. Apply Cauchy–Schwarz and then (2). The implicit constants can depend on the tightness bound along the sequence.

In fact for a uniform restricted representation, the reciprocal of the number of partners divided by $n$ is tight, in the sense that the fraction with fewer than $\epsilon n$ partners tends to zero as $\epsilon\downarrow0$ after taking upper limits in $n$. This is the restricted multiplicity property in reverse masks §6. The same holds for the number of *good* partners with at least $\theta n$ alternatives in (4), with $\theta$ chosen sufficiently small after $\epsilon$. Indeed by (5) there are at most $6\sqrt\theta\,n^3/\epsilon$ representations losing more than $\epsilon n/2$ partners. This is stronger than just counting octahedra somewhere in $D$.

In particular, at half density with $N=O(n^2)$ and uniform integrability of the squared $\sqrt n$-rescaled singular values of $g/n$, the existence of even one sequence of dense **edge subsets** $D$ with $\mathcal N_D=o(n^5)$ gives $\liminf\min(K_+,K_-)>0$. For if $K_-$ tends to zero on a subsequence, [reverse masks §4](reverse-masks.md) gives tightness there, contradicting (6). The occupied sign follows from [occupied diagonal §9](occupied-diagonal.md). This extends the dense label set test, since one can take all real edges in a prescribed positive-density set of labels. Vanishing of the normalized simultaneous count $\langle LL^\top,VV^\top\rangle/n^5$ also suffices by (3). These statements give necessary structured configurations if a centre bit disappears. They do not prove any implication from abundance of octahedra to a four-edge configuration.

[DATA] [check_codex_prism_overlap.py](code/check_codex_prism_overlap.py) compared independent ordered rectangle and unrestricted prism counts, both Gram squared norms, the mixed norm and the support pairing on 11,917 partial squares. It checked 47,828 bounds of the form (5) with integer cutoffs, including restrictions to marked pairs with all outer pairs missing. Five complete binary addition tables through order 16 attained equality in (2) without restrictions.
