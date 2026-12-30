# Two active tests force full spectral concentration at the tip scale

[PROOF, provisional hand proof] This strengthens [adaptive triangles (3)](adaptive-triangles.md) from a lower bound involving the scalar comparison to a bound on the **entire** spectral tail. The hypotheses on the triangle list are unchanged. The insertion needed in §4 is [moving glue §§1,3](ramsey/moving-glue.md). No smallness condition on an adjacent singular head is made.

## 1. Statement

Use the half regime $|E|=(1/2+o(1))n^2$, $N=o(n^3)$ of [reverse words](reverse-words.md). Take any list of distinct triangles
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0.                       \tag{1}
$$
Write $P_b:A_b\to B_b$ for the actual matching with inverse $T_b$. Use the indicator shadows $F,G,H$ and their signs $f,g,h$ in the usual order $XY,XZ,YZ$. We use full denominators throughout. For each triangle include a test edge $(p,b,z)$, $z=P_b p$. Denote integration on these records of four edges by $\int$, summing with denominator $n^4$. On them set
$$
 F_s=F(p,s),\quad H_s=H(s,z),\quad f_s=2F_s-1,\quad h_s=2H_s-1,
 \qquad U_1=U(p,c),\quad U_2=U(a,z)
$$
for any matrix $U$ on $X\times Z$. Assume
$$
                    \int(F_s+H_s)1_{\{g_1\ne g_2\}}=o(1).        \tag{2}
$$
Let $m=m(a,b,c)$ be the multiplicity **in the list**, let $\lambda_i=\sigma_i(g/n)$ in descending order, and $B_g(r)=\sum_{i\le\lceil r\rceil}\lambda_i^2$, padding with zeros. Then for **every** $A=A_n\to\infty$,
$$
             \boxed{\quad n^{-3}\sum_{\text{list}}
                              (1-B_g(A m))=o(1).\quad}           \tag{3}
$$
One consequence is that a positive-mass list with maximum multiplicity $M$ gives $B_g(A M)\to1$. With the same conclusion one can take $M=n^{-3}\sum m^2$ by trimming to a fixed multiple of this quantity, summing over tips. The assertion holds equally after interchanging rows and symbols.

## 2. A separated projection

It suffices first to treat a list of mass $\delta_n\ge\delta>0$ with maximum multiplicity $M$ and a rank $k$ with
$$
                  M/k\to0,\qquad k\lambda_{k+1}^2=o(1).
$$
We will prove $B_g(k)\to1$. Write $D$ for the first $k$ singular terms of $g$ in entry scale, $R=g-D$, and $e=1-B_g(k)$. Use probability norms, so $\|R\|_{\rm op}=\lambda_{k+1}$. The normalized row and column norms of $R,D$ are at most one by projection on the other axis.

For any mask $L$ on the entries of the test with $|L|\le1$ depending only on $b,s,p$, we have
$$
                       \int L D_i R_j=o(1)
                           \qquad(i,j\in\{1,2\}).                 \tag{4}
$$
In fact at fixed $b,s$ the allowed triangles have injective $a$ and injective $c$, since either determines the whole triangle. Likewise $p\mapsto z$ is injective. On the matrix with one axis indexing these triangles and one indexing $p$, pad with zeros to order $n$. Either $R_j$ has operator norm at most $\lambda_{k+1}$, and $LD_i$ has normalized Frobenius norm at most one and rank at most $k$. Here the mask on this matrix is just a coordinate weight on the $p$ axis. Thus the cost is at most $\sqrt k\lambda_{k+1}$ at each pair. The arbitrary restriction to the given list is already part of the choice of triangle axis.

Using (2) and Cauchy, then (4) with $L=F_s$ or $H_s$, gives
$$
  \int L(D_1-D_2)^2
    =\int L(D_1-D_2)(g_1-g_2)+o(1)=o(1).
$$
Subtract this agreement from (2) in squared norm to get
$$
              \int (F_s+H_s)(R_1-R_2)^2=o(1).                    \tag{5}
$$
For the **unmasked** pairing we have instead
$$
                             \int R_1 R_2=o(1).                   \tag{6}
$$
Indeed at fixed $a,b$ test the columns of $R$ against the vector $v=1_{A_b}R(a,P_b\cdot)$, of norm at most one. Then
$$
         \frac1n\sum_c m(a,b,c)|\langle R(\cdot,c),v\rangle|^2
                                 \le M\lambda_{k+1}^2=o(1).
$$
Average over $a,b$ and use Cauchy. This is the only use of the maximum multiplicity in §§2–4.

## 3. Complementary signs for the residual

For $L=F_s$ or $H_s$ we have
$$
                 \int (2L-1)R_i^2=o(1),\qquad i=1,2.             \tag{7}
$$
Replace $R_i^2$ by $R_i g_i$ by (4). For $i=1$ fix $b,c$ and take the set of all $s$ occurring there, with no repetitions by (1). For $i=2$ fix $a,b$ in the same way. The other vector on $p\in A_b$ has normalized norm at most one by the row and column bounds. Thus the cost is bounded by the probability operator norm of $f$ for the $F_s$ test and of $h$ for the $H_s$ test, reindexing by $z=P_b p$ in the latter. Both norms vanish by the cut bounds. This argument uses a bounded $g_i$ in the product and does not assume the squared residuals are uniformly bounded.

Now for $L=F_s$ or $H_s$ separately,
$$
\begin{split}
 \int (R_1-(2L-1)R_2)^2
   &=2\int L(R_1-R_2)^2
        +\int(1-2L)(R_1^2+R_2^2)+2\int R_1R_2\\
   &=o(1)
\end{split}                                                       \tag{8}
$$
by (5)–(7). The first equality is an identity of integrands. Subtract the two approximations. The same residual must satisfy both signs, hence
$$
                     \int 1_{\{F_s\ne H_s\}}R_2^2=o(1).          \tag{9}
$$
The two equalities in (8) use the same list and rank.

## 4. Removing the mixed test

At each $a,b$ write $S_{ab}$ for its internal labels from (1). Each occurs once. We claim that on this list
$$
                            \int |R_2|=o(1).                      \tag{10}
$$
If not, $\int R_2^2\le1$ gives, for some fixed $\xi>0$, positive mass with $|R(a,z)|\ge\xi$ on a subsequence. At each $a$ take the position mark consisting of those actual positions $(b,z)$ with $|R(a,z)|\ge\xi$ and use labels $s\in S_{ab}$. The original positive mass is exactly the mass of these choices in units of $n^4$, since $p=T_b z$. We may take a sequence of $a$ with positive mass in units of $n^3$ and vanishing mass of the mixed event by (9) and averaging. At this $a$, by cut discrepancy of $H$ at each $b$ against the indicated $z$ and $S_{ab}$, the restriction $H(s,z)=1$ retains half the mass up to $o(1)$. Now use the partial Latin table $(b,z)\mapsto T_b z$, test $s$, the position mark, the mask on $b,s$ and the mask $H(s,z)$ on $z,s$. Moving glue inserts $F(T_b z,s)=0$ on positive mass. This contradicts (9). Only the implication from positive test mass to positive negative-sign mass is needed here.

Consequently $\int R_2^2=\int R_2 g_2+o(1)=o(1)$ by (4), avoiding any passage from convergence in measure to convergence of squares without a test. But
$$
                      \int R_2^2=\delta_n e/2+o(1).               \tag{11}
$$
Indeed the mean over $a,b$ of the absolute error in $n^{-1}\sum_{z\in B_b}R(a,z)^2=e/2+o(1)$ vanishes. This follows by subtraction of the separated restricted energy of $D$ from that of $g$, using [adaptive triangles (5)](adaptive-triangles.md) and the mask version of (4) on the full $a,z$ matrix at fixed $b$ with arbitrary signs on $a$. Equivalently replace $R^2$ by $Rg$ in that mean by rank versus operator norm, apply the cut of $H$ to the bounded-norm rows of $Rg$, and use the full row energy spread for $D$. Each $a,b$ has at most $n$ occurrences. This proves (11), so $e=o(1)$.

## 5. Adaptive conclusion

If (3) fails, there is a positive-mass sublist with $1-B_g(A m)$ bounded below by a fixed positive number. Let $M$ be the largest original $m$ on this sublist. Then even $B_g(A M)$ stays below one by the same amount, and $A M<n$. The own multiplicities are at most $M$. By [adaptive triangles (6)](adaptive-triangles.md), choose a dyadic $k$ between $\sqrt A M$ and $A M$ with $k\lambda_{k+1}^2=o(1)$. There are a diverging number of dyadic choices and their summed costs are bounded. Apply §§2–4 to the sublist, contradicting $B_g(A M)\ge B_g(k)\to1$. The hypothesis (2) passes to sublists without any change of the error denominator.

For any fixed $\epsilon>0$ put $r_g(\epsilon)=\min\{k:B_g(k)\ge1-\epsilon\}$. In particular $r_g(\epsilon)/m$ is tight in occurrence measure, by a slow diagonal in (3). Neither this tightness nor (3) is a bound on $m$ from above.

## 6. Positive mass on a given spectral interval

The proof also detects a separated band in the triangle comparison itself. Take a head, tail or interval $W=D_l-D_k$ of $g$, $0\le k< l\le n$, with both endpoints separated in the sense of §2 (allowing $0,n$). Assume $\|W\|_2^2\ge\epsilon>0$. No bound on multiplicity is needed for
$$
       \liminf_n\ \int W_1 W_2>0                                 \tag{12}
$$
on every list of mass bounded below satisfying (2). In particular $2\mathbb E_p1_{A_b}(p)W_1W_2$ stays away from zero in measure on each such list, by restricting to possible lower-level sets.

In fact the agreements (5) for $W$ follow by subtracting the two projected agreements. In weighted energy tests we may replace $W^2$ by $Wg$ as in (4): in the pairing with $D_k$ put $D_k$ on the low-rank side and $W$ on the small-operator side, and in the pairing with $g-D_l$ reverse these roles. Thus (7) and (11) hold with $W,\|W\|_2^2$ in place of $R,e$. With $J_{00}=1_{\{F_s=H_s=0\}}$ and $J_{\ne}=1_{\{F_s\ne H_s\}}$ the identity is
$$
  2\int W_1 W_2
   = \int J_{\ne}(W_1^2+W_2^2)+\int J_{00}(W_1+W_2)^2+o(1).
                                                                    \tag{13}
$$
To see this expand the square, use agreement off $00$ and use $1-2J_{00}=F_s+H_s-1+J_{\ne}$ with (7). The first term cannot approach zero by §4 and the stipulated energy. This proves (12).

Here is a simultaneous form. Let $\mathcal J_n\subseteq\{0,\ldots,n\}$ satisfy $\sup_{j\in\mathcal J_n}j\lambda_{j+1}^2=o(1)$, including $0,n$ if desired. Set
$$
     Q_{kl}(\tau)=2\mathbb E_{p\in X}1_{A_b}(p)W_1W_2,
     \qquad W=D_l-D_k .
$$
For each fixed $\epsilon>0$,
$$
 \lim_{\eta\downarrow0}\limsup_n n^{-3}
  \#\left\{\tau:\min_{\substack{k,l\in\mathcal J_n,\ k<l\\
                         B_g(l)-B_g(k)\ge\epsilon}} Q_{kl}(\tau)
                                  \le\eta\right\}=0,               \tag{14}
$$
where an empty minimum is $+\infty$. The menu may grow arbitrarily.

First, the negative part of $Q_{kl}$ has vanishing list mean by (13) on its negative sublist, even for an interval of vanishing energy. Second, for $k\le j\le l$,
$$
                 Q_{kl}=Q_{kj}+Q_{jl}+o_{L^1}(1),                 \tag{15}
$$
with $Q_{kk}=0$. Both cross terms after expansion have mean absolute error $o(1)$ **after** the average in $p$. Indeed choose the sign of that average per triangle. At fixed $b,s$ this is a weighting of the triangle axis in (4). The earlier interval has rank at most $j$ and the later one has operator norm at most $\lambda_{j+1}$. These two conclusions hold simultaneously for any fixed finite number of choices by summing errors.

They also hold with the maximum of the errors over the entire menu inside the list mean. To see this, bin the values $B_g(j)$ at a fixed mesh $\gamma$ and keep the first and last rank of each occupied bin. On any row the squared distance between any two prefixes in one bin is bounded by the squared distance between the bin endpoints, by orthogonality. The mean over rows of the **largest** such squared distance over bins is at most $\gamma+o_\gamma(1)$ by the endpoint energy spread in §2 of adaptive triangles. The column version holds as well. Both $a,c$ have diffuse marginals, and restricting to $A_b,B_b$ only decreases squared distances. Cauchy and the row and column norm bounds therefore give a mean error $O(\sqrt\gamma)+o_\gamma(1)$ for replacing the endpoints in $Q$ by their lower bin representatives, uniformly even when they depend on the triangle. First let $n$ grow and then decrease $\gamma$.

Finally take a **fixed** coarser mesh $\epsilon/8$. Every interval in (14) contains a core formed by moving the lower endpoint to the last allowable rank of its bin and the upper endpoint to the first of its bin. The core energy is at least $3\epsilon/4$. There are boundedly many cores, so (12) on arbitrary sublists gives the lower tail for their minimum. By (15) twice and nonnegativity in mean negative part, the original interval has response at least its core response up to a single nonnegative error of vanishing list mean. This gives (14) without comparing the removal constant to a mesh error.

## 7. A subcubic maximum-cut consequence

Suppose along a sequence that for some fixed finite $L$,
$$
            \liminf_n\ \sum_{j:\,\sigma_j(g)\le L\sqrt n}
                              \sigma_j(g/n)^2>0.                  \tag{16}
$$
This only needs a positive fraction of the energy at bounded scale. On **every** list satisfying (2), $m/n$ stays away from zero in occurrence measure. Otherwise on a positive sublist $m\le M=o(n)$ and (3) gives $B_g(A M)\to1$ with $A\to\infty$ sufficiently slow that $A M=o(n)$. This contradicts (16), since those first ranks can capture at most $\lceil A M\rceil L^2/n$ of the indicated energy. The same proof works if (16) is known for a restriction to any set of rows or columns, zero-padded with the same normalization. A full sublinear-rank approximation restricts to one of at most the same rank and error.

Use the symmetric kernel $K_3(b,s)$ of [pair centres §1](ramsey/pair-centres.md). In the half regime under (16), for every $t_n\downarrow0$ the graph of distinct pairs with $K_3(b,s)\le t_n$ becomes bipartite on deleting $o(n^2)$ edges. Indeed on all triangles with those labels (2) holds by [adaptive triangles §7](adaptive-triangles.md). Their own multiplicities are at most the unrestricted ones. Hence the equal-sign list of [universal switching (10)](universal-switching.md) has negligible mass there, by splitting at a small fixed fraction of $n$ and then decreasing it. At a common symbol exactly one of the two orders contributes a triangle apart from the ordinary flip exceptions. Thus (9) of that note gives vanishing minimum uncut mass. This is the first assertion of [prism clusters §5](prism-clusters.md) under the weaker hypothesis (16). Its array assertion still uses further hypotheses.

Equivalently, given $\delta>0$, any symmetric weights $D\in[0,1]$ of minimum uncut mass at least $\delta$ have $\liminf\mathbb E DK_3>0$, uniformly in those weights. On a contrary subsequence choose $t_n\downarrow0$ with $\mathbb E DK_3/t_n\to0$. The weight above the threshold is negligible and below it the preceding cut applies. In particular every square $S^2$ of density bounded below has positive lower limit of its reversal count under (16). Conversely, on a sequence where some such square has vanishing count, $g$ admits rank $o(n)$ approximation to normalized error $o(1)$. One may also see this directly from (3) on the equal-sign triangle list, which has positive mass by universal switching (9) and sublinear multiplicities after trimming by (10).

This gives neither a fixed numerical factor relating the two masses nor control on every bipartite selection. The hypotheses here do not imply a bound on the occupancy strictly below one half.

## 8. Finite accounting

[DATA] [Integer tests](code/check_codex_residual_masks.py) checked 900 scalar quadruples for (8) and the exact expansion underlying (13), including the correction $(F_s+H_s-1)(W_1^2+W_2^2)-1_{F_s\vee H_s}(W_1-W_2)^2$ to its right side. There were 2,992 residual Bessel and 2,992 reindexed cross-term tests with Walsh columns of unequal multiplicity, and 10,044 core interval checks. The incidence tests on 240 partial Latin systems included 8,451 triangles, 72,476 tests and 27,710 mixed tests. These check arithmetic and injectivity. They do not prove the limiting hypotheses or removal statements.

The parallel [residual profiles](ramsey/residual-profiles.md) uses (3) and shared-symbol tests to control the input rank globally in terms of the exceptional row pairs. Its common-hole argument uses the full symbol graph.
