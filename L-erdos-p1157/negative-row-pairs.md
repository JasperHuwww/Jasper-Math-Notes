# Row pairs with linearly many double negatives

[PROOF, provisional hand proof] We refine [translation blocks](translation-blocks.md) by weighting each retained triangle inversely to the size of its second bin. This localizes an actual angle error and gives a restriction on conjugation in the metric piece.

## 1. Statement

Assume a dense metric piece $A$ as in [chart corners](chart-corners.md) with $C_1=O(n^2)$ and $C_0=o(n^3)$ in its notation. For ordered row pairs write
$$
      e_-(p,x)=\#\{i:P_i p,\ P_i x\ \text{defined and}\
                          G(p,P_i x)=G(x,P_i p)=0\}.
$$
Count this on the **host**. Define the following statistic of the one-separated row coordinates of the piece, restricting all rows in the definition to those of $A$:
$$
 \begin{split}
   y_{px}&=X_p X_x^{-1},\\
   m(p,x)&=\#\{u:\operatorname{dist}(X_u^{-1}y_{px} X_u,
                                        X_x^{-1}X_p)\le1/4\}.
 \end{split}                                                       \tag{1}
$$
This counts conjugators with approximately the same answer as $x$. In the exact discrete case at a full group row set this is the centralizer size of $y_{px}$.

For every fixed $\delta>0$ the following holds for **every** $A'\subseteq A$ with $|A'|\ge\delta n^2$. There are constants $\alpha,c>0$ and $H_n,L_n\to\infty$ such that at least $c n^2$ ordered pairs $(p,u)$ of rows used by $A'$ satisfy
$$
 m(p,u)\ge H_n,\qquad
 \#\{x\text{ used by }A': e_-(p,x)\ge\alpha n,\
                 m(p,x)\ge L_n m(p,u)\}\ \ge\ c\,m(p,u).         \tag{2}
$$
Here $m$ can be computed on the original piece throughout. The constants and rates can be chosen uniformly over the restrictions. The hypotheses allow, for example, the half regime with quadratic four-edge count. In this case the result applies in each orientation by permuting the equation of the piece, with the appropriate coordinates and actual negative test.

The set of pairs with $e_-\ge\alpha n$ has size $o(n^2)$ by hypothesis. Nevertheless on each such restriction $\Omega(n)$ rows have **diverging degree** in this graph within the rows of the restriction. In particular its size is $\omega(n)$. More generally a hypothesis that every fixed threshold permits bounded average degree on the rows after deleting $o(n)$ vertices precludes a dense piece. No rate of divergence independent of the host sequence is asserted.

## 2. Weighted counts

Form the dense list of corners of $A'$ by chart corners §§1–2. Retain the global missing test $G(x,w)=0$ and make the assignment to centres only once per row pair. There are at most $K n$ classes $d$, for fixed $K=K(\delta)$. In each use $x_j=j$, $p_j=p_d(j)$, and
$$
                  d_j=X_{p_j}X_{x_j}^{-1},\qquad
                  E_j=X_{p_j}^{-1}X_{x_j}.
$$
Then $\operatorname{dist}(d_j,d)\le 1/16$. By the lower tail of chart corners (5), some $H_n\to\infty$ keeps positive mass in units of $n^3$ in output pairs of multiplicity at least $H_n$ within their class. All constants here and below can be taken uniformly for $|A'|\ge\delta n^2$, by choosing a contrary sequence if necessary and taking a slow diagonal at the multiplicity threshold.

In each of $\gg n$ classes with $\gg n^2$ retained occurrences, use the reference symbols and the blocks of translation blocks §§2–3 on exactly these heavy keys. Use $r=2\eta=1/128$ in its metric tests. The second bins partition the assigned $j$ in this class into sets $J_b$ of sizes $t_b\ge H_n$. Retain the block triangles in §3 there, counting each with weight $1/t_b$. Their total weight is $\gg n^3$. Indeed a retained block of maximum side length $L$ supplies $\gg L^3$ triangles and $L\ge t_b$, hence contributes at least a constant times its original record count.

Index a triangle by $d,j,k,i$ where $j,k$ are in the same $J_b$ and $j$ is the generating colour at $(i,v)$. This indexing is injective by the record keys. A triangle falling into the $C_1$ charge of chart corners (4) has total weight over all such triangles at most $n C_1/H_n=o(n^3)$. Every remaining triangle gives a double negative at $(i,p_j,x_k)$. In particular $p_j\ne x_k$.

Those with $e_-(p_j,x_k)<\alpha n$ have total weight at most
$$
              \sum_{d,b}\frac{t_b^2}{t_b}\,\alpha n
                                 \le K\alpha n^3 .                \tag{3}
$$
Indeed $d,j,k$ are fixed before counting the free label $i$. Choose $\alpha$ small. The remaining positive weight forces
$$
       \sum_{d,b}\frac1{t_b}
          \#\{j,k\in J_b:e_-(p_j,x_k)\ge\alpha n\}\gg n^2,      \tag{4}
$$
since $i$ has at most $n$ choices.

## 3. Comparing conjugator counts

On each $J_b$ the values $E_j$ have diameter at most $2r$, with distance to a different bin at least $1-2r$. For $j,k\in J_b$,
$$
 \operatorname{dist}(X_{x_k}^{-1}d_j X_{x_k},E_j^{-1})
                        \le 1/8+2r<1/4                          \tag{5}
$$
by replacing $d_j$ by $d_k$. It follows that
$$
           m(p_j,x_j)\ge t_b,\qquad
           x_j\text{ is counted in }m(p_j,x_k).                  \tag{6}
$$
For the second assertion use $y_{p_j x_k}=d_j X_{x_j}X_{x_k}^{-1}$. In the two conjugations by $X_{x_j}$ and $X_{x_k}$ respectively the second factor becomes the same element $X_{x_k}^{-1}X_{x_j}$. Thus the distance is that in (5).

For fixed $d$ the sets of possible conjugators counted in $m(p_j,x_j)$ are contained in **disjoint sets across bins**. Indeed for representative $j_b$ of each bin, any such conjugator satisfies
$$
  \operatorname{dist}(X_u^{-1}d X_u,E_{j_b}^{-1})
                          \le 1/4+1/16+2r .
$$
Twice this radius is less than $1-2r$. Hence, discarding bins with $\max_{j\in J_b}m(p_j,x_j)>C t_b$ costs at most $n/C$ in (4) per class. Choose $C$ sufficiently large.

Write $B_n=\#\{(p,x):e_-(p,x)\ge\alpha n\}=o(n^2)$ and take $L_n\to\infty$ so slowly that $L_n B_n=o(n^2)$. For a fixed exceptional $(p,x)=(p_j,x_k)$, every contributing index $(d,j,k)$ has a **different** $x_j$ since $x_j,p_j$ determine the class, and $x_k$ determines $k$ there. Thus (6) bounds their number by $m(p,x)$. On contributions with $m(p,x)<L_n m(p_j,x_j)$ the weight $1/t_b$ is at most $C L_n/m(p,x)$. Discarding these contributions costs at most $C L_n B_n=o(n^2)$ in (4).

Every $(p_j,x_j)$ is used once as an initial pair and has at most $t_b$ possible partners, hence weight at most one. A positive fraction of the $n^2$ initial pairs must each have $\gg t_b$ surviving partners. The partners are distinct and $t_b\le m(p_j,x_j)\le C t_b$. This proves (2).

## 4. Scope of the test

For example, (2) excludes a uniform upper cap $M_n$ on $m$ if
$$
 \lim_{\epsilon\downarrow0}\limsup_n
        n^{-2}\#\{(p,u):m(p,u)<\epsilon M_n\}=0                 \tag{7}
$$
on the used rows. One may ignore the diagonal in the upper cap, since the partners in (2) are off-diagonal. It suffices to have the upper cap only at the pairs with $e_-\ge\alpha n$, or even outside $O(n)$ such pairs by (2). The point of the hypothesis is the comparison to **typical** counts. A bound on the number of very large conjugator sets with no relation to the host negative tests is insufficient for the proof.

In the quadratic half regime, a sufficient host-only condition for the unsigned conclusion (7) of translation blocks in all label parts is the following. In just one orientation, at every $\alpha>0$, one can remove $o(n)$ rows so that the graph $e_-\ge\alpha n$ has $O_\alpha(n)$ edges. Otherwise the ordinary octahedron inverse route there would give a dense piece. For its fixed $\delta$ and corresponding $\alpha$, deleting these rows leaves a dense restriction of the piece and contradicts (2). This condition does not follow from $C_0=o(n^3)$ alone.

## 5. Checks

[DATA] [Finite accounting](code/check_codex_negative_row_pairs.py) on 48 masked permutation tables verified the conjugator inclusions, pair loads and weighted charge bounds. The checks include 962 negative star contributions above the selected threshold and 487 strict increases among 2,933 charged pairs. They retain the actual positive and negative error terms.
