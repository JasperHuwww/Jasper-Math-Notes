# Seven and eight edges using cut control on only one strip

[PROOF, provisional hand proof] We localize the argument of [short extensions §§1–7](../short-extensions.md). The comparable-scale full-sign cut transfer was also obtained in that note, with a different operator trimming argument. Here the controlled strip can involve only **internal** labels. The count assumes a separate supply at the prescribed multiplicity scale. In the half regime, small global angle error in the uncontrolled orientation is sufficient.

## 1. Statement

Use the half regime, a partial Latin square of order $n$ with density tending to $1/2$ and $N=o(n^3)$ four-edge sets on at most seven points. We use its consequence that across the whole host only $o(n^3)$ pairs of edges at a pivot have equal opposite bits in either direction, including repeats. Let $S\subset Y$ have density bounded below. Put
$$
  \beta=\sup_{|u|,|v|\le1}\left|n^{-2}\sum_{x\in X,j\in S}
                                 f(x,j)u_xv_j\right|,\qquad
       w=1+n\beta+N/n^2.
$$
Here $F,G,H$ are the indicators on $XY,XZ,YZ$, and $f=2F-1$. Take any list of distinct triangles
$$
              (a,j,t),\quad (i,b,t),\quad(i,j,c)
$$
with all three outer pairs missing and $j\in S$. The outer label $b$ is unrestricted. Write $m$ for multiplicity within the list. Suppose $w=O(l)$, $l\to\infty$ and
$$
                    \sum_{m\ge\delta l}m\ge\epsilon n^3          \tag{1}
$$
where the sum is over roots, for fixed $\delta,\epsilon>0$. Then for $q=7,8$ there are $\Omega(n^3 l)$ different unordered sets of $q$ host edges on at most $q+3$ vertices containing two listed triangles at the same root. No strip restriction applies to the extra edges. The assertion holds after permuting the axes with the strip and the internal coordinate.

## 2. Two angle bounds

Mark the host edges with label in $S$ and write $G_S(x,z)$ for their indicator on $XZ$, $d_S(v)$ for the marked degree and $m_S$ for their number. Write $B_X,B_Z$ for the numbers of ordered equal-bit angles at the indicated pivots **between two marked edges**, with the opposite bits measured in the full host. Then
$$
                             B_X+B_Z=O(n^2 w).                    \tag{2}
$$
At $z$ count the ordered single positive cross by applying $F$ to the rows and labels in the marked matching at $z$. Its sum over $z$ is $\tfrac12\sum_z d_S(z)^2+O(n^3\beta)$ by the strip estimate. At row pivots the corresponding sum is
$$
   \sum_{x,z}G_S(x,z)\sum_{j\in S}F(x,j)H(j,z)
            =\tfrac12\sum_z d_S(z)^2+O(n^3\beta).
$$
Indeed at each $z$ test the strip on the rows selected by $G_S$ and labels selected by $H$. Now $\sum_x \big|2d_S(x)-|S|\big|\le n^2\beta$. Thus $\sum_x d_S(x)^2\le n|S|^2/4+O(n^3\beta)$, while $\sum_z d_S(z)^2\ge m_S^2/n\ge n|S|^2/4-O(n^3\beta)$. At either pivot axis the bad count is the total ordered count minus twice the single positive count plus twice the both-positive count. The latter is at most $n^2+12N$ on each axis. This proves (2). We have not proved the same rate at pivots in $Y$.

## 3. Trimming the strip

For any fixed $0<\eta<1$, after deleting at most $\eta n$ rows and $\eta n$ columns from $f1_S$, the ordinary operator norm is $O(n\beta/\eta)$. We give the proof to specify how much of the triangle list may be removed.

The elementary real Grothendieck estimate with $K=\pi/(4-\pi)$ suffices. For a real matrix $A$ let $V$ be the supremum of $|\sum A_{ij}\langle u_i,v_j\rangle|$ on unit-ball vectors, and $B$ the same supremum for real scalars in $[-1,1]$. Pad to unit vectors with separate orthogonal directions. Signs of their projections on one standard Gaussian vector have correlation $(2/\pi)\arcsin\langle u_i,v_j\rangle$ by uniform angle in their plane, with the collinear cases immediate. The terms of $\arcsin x-x$ have nonnegative coefficients summing to $\pi/2-1$, by integrating the binomial series and passing to one. Each odd power of the inner products is realized by tensor powers. Thus $V\le(\pi/2)B+(\pi/2-1)V$, giving $V\le KB$. This is a standard inequality, with stronger constants available in the [literature](https://arxiv.org/abs/1711.10595).

Take $A=f1_S$. While the remaining operator norm exceeds $4K n\beta/\eta$, take left and right unit vectors on the remaining matrix with positive bilinear form above that value. Extend them by zeros. On each side delete every coordinate whose cumulative squared load reaches one. Before $\lfloor\eta n\rfloor$ steps at most $\eta n$ coordinates on either side can be deleted. At any stage loads are at most two, as the last increment is at most one. Taking all the vectors as columns gives rows of norm at most $\sqrt2$, so the sum of all the selected bilinear forms is at most $2K n^2\beta$. For $n$ large, $\lfloor\eta n\rfloor>\eta n/2$, so the process must stop in time. This also proves uniform integrability of the singular squares on scale $\sqrt n$ when $\beta=O(n^{-1/2})$. The deleted entries have squared mass at most $2\eta n^2$. Above twice the remaining operator bound, project the original matrix onto the corresponding left singular vectors. Its restricted Frobenius norm is at most twice that of the deleted entries by the triangle inequality and the rank bound on the remaining part. Let $\eta$ decrease after taking the scale limit.

## 4. Finding a cross

In (1) discard triangles for which $i$ or $j$ was deleted in §3. There are at most $2\eta n^3$ since $b$ and $(i,j)$ determine a triangle. Also discard those containing a marked edge with more than $D l$ bad marked partners at its row or symbol. By (2) there are $O(n^2/D)$ such edges and each lies in at most $3n$ listed triangles. Choose $\eta$ sufficiently small and $D$ sufficiently large. Discard roots losing more than half of their occurrences. We still have $\Omega(n^3)$ occurrences on the remaining roots in (1). Split each list into disjoint chunks of $k=\lfloor\delta l/4\rfloor$, dropping the remainder. We retain $\Omega(n^3)$ occurrences as each surviving root had at least $2k$.

Suppose only $o(n^3 k)$ pairs of different occurrences in a chunk admit an occupied off-diagonal cross on any of the three internal axes, in the notation of [mixed incidence §5](mixed-incidence.md). By Markov almost every occurrence has only $o(k)$ partners with any occupied cross, and its chunk has $o(k^2)$ occupied entries, including the diagonal, on the $F$ rectangle of its inner rows and labels.

Fix an **outer arm** $(a,j_0,t_0)$ occurring at $\Omega(n)$ such good base incidences. These chunks are distinct by uniqueness of the internal label at a root. All but $o(k)$ other labels of each such chunk lie in the same set
$$
    \Lambda=\{j\in S:a\in A_j,\ H(j,t_0)=H(j_0,P_j a)=0\}.
$$
By the trimming at $a$, $|\Lambda|\le D l=O(k)$. Retain the matching of $(j,i)$ pairs in the chunk with $j\in\Lambda$. Each has size at least $k/2$ and its rectangle still has $o(k^2)$ occupied $F$ entries. Each pair $(j,i)$ occurs in only one of these matchings. Indeed at fixed $a$ use $t=P_j a$, $c=P_j i$ and then $(i,t)$ determines $b$. This is the reason for anchoring at an arm instead of at a middle edge.

Intersect $\Lambda$ with the surviving columns. For each surviving row $i$ take $v_i=f(i,\cdot)|_\Lambda$. For each of the matchings with label set $J$ and row set $I$, all but $o(k)$ rows have $\langle v_i,-1_J\rangle\ge |J|/2$. For the set $I'$ of those rows the sum of their ordered pair inner products is at least $|I'|^2 |J|/4\ge |I'|^2 k/8$ by Cauchy. Each product is at most $O(k)$. Thus $\Omega(k)$ anchors $i\in I'$ have $\Omega(k)$ partners there in the fixed set
$$
                L_i=\{r\text{ surviving}:\langle v_i,v_r\rangle\ge k/16\}.
$$
By §3, $|L_i|(k/16)^2\le O(l^2)|\Lambda|=O(k^3)$. Some anchor therefore serves $\Omega(k)$ matchings by averaging over the $n$ possible rows. Choose $\Theta(k)$ of these matchings and restrict to the $\Omega(k)$ partners in $L_i$ in each. The tripartite graph on $\Lambda,L_i$ and these matchings, using $F$ on the first two parts and incidences with the matching sets on the other two pairs of parts, has $\Omega(k^2)$ edge-disjoint triangles by the pair uniqueness. The rectangles of the matching vertices contain in total $o(k^3)$ occupied entries. This contradicts the [graph removal lemma](https://arxiv.org/abs/1006.1300). Thus $\Omega(n^3 k)$ pairs have at least one cross.

## 5. The eighth edge

Any two occupied internal crosses give two distinct new edges by mixed incidence §5. If only one cross is occupied, the following choice of comparison avoids the need for a quantitative bound on bad partners at $b$. Write the two triangles with indices $1,2$ and internal coordinates $i_u,j_u,t_u$. Swap the two indices as needed. The proposed seventh edge is in the second column, with fresh coordinate $x,z$ or $d$. Test it against the third column.

| Sole occupied cross | New edge | Old edge used | Missing cross | Required cross | Remaining old pivot |
|---|---|---|---|---|---|
| $F(i_1,j_2)$ | $(i_1,j_2,z)$ | $(a,j_2,t_2)$ | $G(i_1,t_2)$ | $G(a,z)$ | $a$ |
| $H(j_2,t_1)$ | $(x,j_2,t_1)$ | $(i_2,j_2,c)$ | $G(i_2,t_1)$ | $G(x,c)$ | $c$ |
| $G(i_1,t_2)$ | $(i_1,d,t_2)$ | $(i_1,j_1,c)$ | $H(j_1,t_2)$ | $H(d,c)$ | $c$ |

In each case if the required cross is present its edge is distinct from the seven, using the fresh vertex with another partner. Otherwise the two displayed edges specify a bad angle in the full host. There are only $o(n^3)$ such angles. At the final pivot of the table the old displayed edge has at most $D l$ possible partners, since that pair is a bad marked angle with both opposite crosses absent. Explicitly these partners are $(a,j_1,t_1)$, $(i_1,j_1,c)$ and $(i_2,j_2,c)$ respectively. In the first case $i_1,j_1,t_1$ recover $b,c$, then $i_2$ is determined by $b,t_2$. In the second, $j_1,t_1,i_1$ give $a,b$ and then $t_2=P_b i_2$. In the third, $i_2,t_2,j_2$ fix $b,a$, and then $t_1=P_b i_1$. Thus failed extensions cost $o(n^3 l)$ in total. The new edge in the last case may have $d$ outside $S$, so using the qualitative full-host estimate at this step matters. The bounded multiplicity of descriptions follows by assigning the original six edges, with their roles, inside a final set. This proves §1.

**Scope.** For $S=Y$ the full-sign version and its operator form are in [short extensions](../short-extensions.md), which can even dispense with half density under its full cut hypothesis. In the one-strip theorem the rate of the cut bound on that strip alone has not been used to deduce (1). In particular $f1_S$ for $S\subset Y$ is a different strip from $1_U f$ for $U\subset X$ in a transfer to the input sign $g$.

## 6. Combining with automatic supply on the input side

[Joint conditional consequence] The [strip supply argument §§1–4](../strip-supply.md) proves (1) with the parts permuted. To distinguish the two uses of a strip, keep output $Y$ for the centre statistics, and assume small signed cut on $1_I f$ with $I\subset X$ of density bounded below. Restrict $i\in I$, with both $b,j$ in any prescribed set $S\subset Y$ of density bounded below. The controlled **internal coordinate is $i$**. Permute $X,Y$ in §§1–5. Then the outer coordinate $a$ is unrestricted, exactly as required in the supply argument. The extra restrictions on $b,j$ only change the retained list.

Consequently at half density with $N=O(n^{5/2})$, $K_{\min}\to0$ and $\beta(1_I f)=O(n^{-1/2})$, for every fixed $e\ge6$ the number of unordered $e$-edge sets spanning at most $e+3$ vertices is
$$
                   \Omega_e\left(n^{3+(\lfloor e/3\rfloor-1)/2}\right).      \tag{3}
$$
Indeed the supplied list has $\Omega(n^3)$ incidences at $m\ge\delta\sqrt n$ and hence $M_0=\Omega(\sqrt n)$. Use §§1–5 at $l=\sqrt n$ for seven and eight and [mixed incidence §1](mixed-incidence.md) at the other sizes. All these witnesses contain a repeated root on the restricted list, and at $e=6$ and $e\ge9$ all incidences used are on that list. When $N=O(n^2)$ this still applies. By duality one may instead assume $\beta(h1_J)=O(n^{-1/2})$ on the input side $J\subset Z$. The argument uses a vanishing centre statistic, a cut rate on one strip, and an upper bound on the four-edge count. It gives no conclusion of this kind at sizes four or five.

One point in the peer supply proof is essential. For $d=D_4(1_Ig)$ the fourth moment of the **original** full $g$ need not be controlled at the strip rate by an $o(1)$ perturbation. Instead the bounded matrix
$$
            \widetilde g=-\frac4{\rho}\mathbb E_b J_b(1_Ig)^\top J_b,
              \qquad \rho=|I|/n
$$
with $J_b$ the zero-one matching, approximates $g$ in normalized Frobenius norm. Each summand is a contracted transpose, giving $D_4(\widetilde g)\le(4/\rho)^4d$. Only the second factor in the comparison needs this approximation. Its mean absolute row error costs $o(1)$ when summed over triangles with denominator $n^3$, since the input row $a$ occurs at most $n^2$ times. Thus the modified comparison retains a positive lower bound in probability on a positive part of the list and its squared sum over unweighted roots divided by $n^3$ is $O(d)$. This supplies the multiplicity threshold without restricting $a$ to $I$.

## 7. A further consequence of the supported transpose

[PROOF, provisional] In the half regime with $N=o(n^3)$, uniform integrability at the square-root scale on any single positive-density strip of a sign is equivalent to uniform integrability on that whole sign. For clarity write
$$
              T_A(L)=n^{-2}\sum_{\sigma_j(A)>L\sqrt n}\sigma_j(A)^2 .
$$
Along any sequence with $|I|\ge\rho_0 n$,
$$
       T_{1_Ig}(L)\le T_g(L),\qquad
       \sqrt{T_g(8L/\rho_0)}
           \le (8/\rho_0)\sqrt{T_{1_Ig}(L)}+o(1).                \tag{4}
$$
The first bound is singular value contraction. For the other, retain just the part up to $L\sqrt n$ of $1_I g$ in the preceding formula for $\widetilde g$. The result $A$ has operator norm at most $4L\sqrt n/\rho_0$ and normalized Frobenius distance from $g$ at most $4\sqrt{T_{1_Ig}(L)}/\rho_0+o(1)$, by the triangle inequality and contraction. Project both onto the left singular subspace of $g$ above $8L\sqrt n/\rho_0$. There the Frobenius norm of the projected $A$ is at most half that of the projected $g$ by the rank bound. This proves (4). All other choices of strip and sign follow by permuting parts. In particular [flipped activation](flipped-activation.md) for all labels needs the adjacent integrability assumption only on one strip of that sign. This argument does not imply a full-sign cut rate at order $n^{-1/2}$.

[DATA] [check_cut_extensions.py](check_cut_extensions.py) checked 456 strips on 152 finite boards with 426 exhaustive signed cut evaluations and 7,578 anchor injections. Of 783 single-cross pairs, 765 gave the eighth edge and 18 were charged to the indicated failed angle. The outer label was outside the strip 79 times and the new label 31 times. The supported transposes were checked against actual angle errors and numerical operator norm contraction. These tests do not certify the asymptotic pruning, rounding or graph removal steps.

