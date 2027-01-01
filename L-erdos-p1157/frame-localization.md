# Equality in the positive proportion at small excess

[PROOF, provisional hand proof] We classify the location of the perturbation in [frame excess (7)](frame-excess.md) for real signs, and recover the sharp **density** ranges for attaining that proportion at sufficiently small fixed positive $t$. This result uses neither the single-test exclusion at zero slack nor the repeated-profile lemmas.

## 1. Statement

Use the matrices and minimum positive degree $\kappa n$ of [shadow frames §1](shadow-frames.md), on a subsequence with the indicated limits. Give each part its marginal measure on a uniform actual entry. Suppose $E=3+3t^2$ and the real-sign weighted positive proportion on loose triangles tends to
$$
                   \frac14-\frac{3t^3}{4(1-t^3)}.                 \tag{1}
$$
There is a $t_*(\kappa)>0$ such that the following holds for fixed $0<t<t_*(\kappa)$. We may take subsequences throughout.

* There are four classes on each part, of limiting marginal mass $1/4$ each, indexed by $V=\mathbb F_2^2$. The actual entries obey $i+j+k=0$ up to $o(n^2)$ exceptions. Up to individual vertex signs, the edge signs are the arrays $a_{ij}=(-1)^{[i,j]+Q(j)}$ and their cyclic versions from [signed tip stability](signed-tip-stability.md), with $o(n^2)$ errors.
* There are uniformly bounded real functions $f_X,f_Y,f_Z$ of marginal mean zero and squared norm one up to $o(1)$. Each is supported on just one of the classes, and the three selected indices are compatible. With $p$ denoting the letter marginals, in operator norm we have
$$
     P_{xy}=\sqrt{p_xp_y}\left(1-t f_X(x)f_Y(y)\right)+o_{\rm op}(1) \tag{2}
$$
and cyclically. In particular the perturbations in all three pairs are confined to one compatible triple of classes. The assertion allows nonbinary values within the classes.

At asymptotic regularity the sharp maximum density for (1) is $1/(1+4t)$, or $1/(2(1+4t))$ with subcubic four-entry counts. In this application use a regular core as in [frame gap §1](frame-gap.md). The smallness constant can be absolute in the two maximum-density claims, as any sequence exceeding a proposed maximum has density bounded below by $1/3$ when $t$ is sufficiently small. Attainment is by [frame excess §6](frame-excess.md).

## 2. Equality forces two simultaneous decompositions

Take $t<1/1000$. Equality in the proportion forces both trace equalities
$$
          \operatorname{tr} ABC\to-1/2-t^3,\qquad
          \operatorname{tr} PQR\to 1-t^3 .
$$
For the unsigned matrices subtract the stationary outer products. In the proof of [frame excess §4](frame-excess.md), each remaining macroscopic squared energy must be $t^2$ by equality of the arithmetic and geometric means. Use the operator norm of the first factor and the two Frobenius norms of the other **leading truncations** in the absolute trace bound. Thus its first singular value tends to $t$, and the second tends to zero. This applies cyclically. The three leading directions align at each part by their triple trace, with overall negative sign. By choosing orientations we obtain (2) before the localization of the functions. The boundedness of these functions for fixed $t,\kappa$ follows from the singular equations and the row and column norm bounds after dividing by $\sqrt{p_x}$. Their means vanish by stationarity.

For the signed matrices use the slow diagonal compressions with error $o(1)$ in operator norm and squared Frobenius sum at most $3+3t^2+o(1)$. In the notation of [frame excess §§2–3,7](frame-excess.md), the full penalty $H$ tends to zero since it retains a fixed positive coefficient after absorption. Thus the leading spaces align, their four singular values each tend to $1/2$, and the signed trace on them tends to $-1/2$. Consequently there are orthonormal four-column lists $U,V',W$ on the three sides giving leading terms $-U(V')^\top/2,-V' W^\top/2,-WU^\top/2$ up to $o(1)$ in Frobenius norm. Indeed choose the first pair with the minus sign, then (2) of that note aligns $CU$ with $B^\top V'$ and both have Gram tending to $I/4$. The traces with a mixture of leading and remaining blocks are $o(1)$ since at an interface of the two kinds the spaces are asymptotically orthogonal. The remaining triple therefore has trace tending to $-t^3$ with squared norms summing to at most $3t^2+o(1)$. As on the unsigned side each remaining block has one singular value tending to $t$, the other squared sum tends to zero and the three directions align with overall negative sign. The same leading and extra terms describe the full matrices up to $o_{\rm op}(1)$. All lists can be made bounded after scaling by the inverse square roots of the letter marginals by substituting the full matrices into their singular equations, at cost $o(1)$ in column norms.

Pass to the joint limiting law of all vertex data and actual signs on a uniform actual entry. Use $u=U_x/(2\sqrt{p_x})$ and similarly $v,w$, and denote the extra signed unit coordinates after marginal scaling by $h_X,h_Y,h_Z$. In marginal measure
$$
   \mathbb E uu^\top=I/4,\qquad
   \mathbb E u h_X=0,\qquad
   \mathbb E h_X^2=\mathbb E f_X^2=1,\quad \mathbb E f_X=0.
$$
The pair laws relative to products of the vertex-data marginals, unsigned and signed, have densities
$$
    P=1-t f_X f_Y,\qquad A=-2\langle u,v\rangle-t h_X h_Y           \tag{3}
$$
and cyclic versions, by the operator convergences tested against continuous products as in [shadow frames §3](shadow-frames.md). From now on the capital letters in (3) denote limiting densities. In particular $0\le P\le C=\kappa^{-2}$ by the actual entry bound, and $|A|\le P$. Both squared integrals equal $1+t^2$, hence $|A|=P$ almost everywhere. The actual signs are determined by these signed densities almost surely. With $a,b,c$ the actual signs,
$$
                   u+a v+c w=0\quad\text{almost surely}.          \tag{4}
$$
Indeed the mean squared norm on the left is zero by (3), the orthogonality to $h$, and $ac=b$. This uses the **leading four** directions only.

## 3. Uniform control of exceptional vertices

We show that for $t$ sufficiently small the limiting laws just obtained have the exact form in §1. Otherwise take a sequence of these laws with $t\downarrow0$ and the same $C$. All little-oh estimates through §4 refer to this auxiliary sequence. From (3) and $|A|=P$, for almost every first vertex
$$
                \|u\|^2+t^2 h_X^2=\int P^2\,d\mu_Y\le C           \tag{5}
$$
where $\mu_Y$ denotes the second marginal. Thus $u$ and $t h_X$ are uniformly bounded, and likewise on the other parts.

Take weak limits of the three bounded vectors and the actual signs. The three vector pair laws become products since $\|P-1\|_2=t$. Also $2|\langle u,v\rangle|\to1$ in product $L^2$, by (3) and the unit norms of the two $h$ functions. The signed pair law tends to density $-2\langle u,v\rangle$ against the product. Therefore by [signed tip stability §§3–5](signed-tip-stability.md), using (4), the limit consists of four orthogonal unit lines per part of equal mass. Choose unit representatives $u_i^0,v_j^0,w_k^0$ of these lines. On each pair
$$
           a^0_{ij}=-2\langle u_i^0,v_j^0\rangle
$$
and likewise $b^0,c^0$. Choose indices and signs as in the statement so these are the displayed four-class arrays. In particular signs give positive product exactly on the compatible triples.

Orient the vectors at each stage towards their nearest limiting representatives, using a vertex sign on each incident edge and on $h$ at the same vertex. Equations (3),(4) persist with the transformed signs. Initially the distances to the representative lists tend to zero in mean square. We claim the same in **essential supremum**. We may choose typical sets on each part of measure $1-o(1)$ on which the distances are uniformly $o(1)$. For almost every first vertex there is a completion at a pair of typical vertices on the other parts by the bound $C$ on both conditional densities. Thus (4) places $u$ within $o(1)$ of a vector $\pm v_j^0\pm w_k^0$ uniformly. These possibilities have squared length one or three. In the first case this is the completing line in the first part, by the compatible triple with those indices.

The second case is impossible. Indeed for any limiting class $Y_l$ of nearest labels,
$$
        \int_{Y_l} h_Y\,d\mu_Y=o(1)
$$
by $\mathbb E v h_Y=0$, unit $L^2$ norm and the orthonormal basis $v_l^0$. Thus by (3),(5), uniformly almost everywhere in the first vertex,
$$
       1=\int |A|\,d\mu_Y\ge
          \sum_l\left|\int_{Y_l} A\,d\mu_Y\right|
            =\tfrac12\sum_l|\langle u,v_l^0\rangle|+o(1).
$$
A candidate of squared length three has one coefficient of magnitude $3/2$ and three of magnitude $1/2$, giving $3/2$ on the right. This proves the claimed uniformity on all three parts.

It follows that (4) and $abc=1$ force **exact** compatibility and the prescribed actual signs almost surely for all sufficiently late laws. There are finitely many signed combinations of limiting representatives, all nonzero sums bounded away from zero. The same integral estimate now gives
$$
          \int_{Y_l} P\,d\mu_Y=1/4+o(1)                           \tag{6}
$$
uniformly almost everywhere, since on each class the absolute integral of $A$ is at least $1/4-o(1)$ and the four $P$ integrals sum to one. All rotations hold.

## 4. No variation of the leading vectors within a class

Condition the actual law on any compatible index triple, of mass $1/16+o(1)$. Each pair law is exactly the corresponding restriction to the two classes, normalized, since those two indices determine the third. Measured against the product of the original class-conditional marginals its density is $1+o_{L^2}(1)$ by $\|P-1\|_2=t$. The separate new marginal densities are uniformly $1+o(1)$ by (6). Hence measured against the product of its **own** two new marginals the conditional pair density is also $1+o_{L^2}(1)$.

Subtract the three conditional means in (4). For any pair of centered vectors the absolute mean inner product under this conditional law is bounded by $o(1)$ times the product of their root mean squared lengths, by Cauchy against the difference of the density from one. The signs in (4) are constant under this conditioning. Squaring the centered equation gives zero at least $(1-o(1))$ times the sum of the three variances. Thus all three variances vanish exactly. Since the conditioned vertex marginals are equivalent to the original class marginals by (6), each vector is constant on its whole class almost surely.

Write the resulting vectors as $u_i,v_j,w_k$. Each part is an orthogonal basis by isotropy on four vectors. We include the calculation forcing **equal** lengths. Fix $l$ and use
$$
              w_k=-c^0_{ki}u_i-b^0_{jk}v_j,\qquad j=i+k .
$$
For $l\ne j$ take the dot product with $v_l$ and use $a^0_{il}b^0_{lk}c^0_{ki}=-1$. This gives
$$
  \langle w_k,v_l\rangle/b^0_{lk}=\langle u_i,v_l\rangle/a^0_{il}.
$$
The graph of these equalities in $i,k$ is a complete bipartite graph minus a perfect matching, hence connected. Write their common value $-D_l$. At $l=j$ the positive product identity then gives $2D_l=\|v_l\|^2$. Consequently $u_i=-\sum_l a^0_{il}v_l/2$, so all $u_i$ have the same squared length. It is one by the trace. Rotating proves the same on every part, and the masses are all $1/4$.

## 5. Localization of the remaining coordinate

In the chosen orientations we now have $-2\langle u_i,v_j\rangle=a^0_{ij}$. Since the signed density equals $a^0_{ij} P$ on this block, (3) gives for product-almost every pair
$$
                     h_X h_Y=a^0_{ij} f_X f_Y                    \tag{7}
$$
and cyclically, using $t>0$. By squaring and integrating over one part, $|h_X|=|f_X|$ almost surely, and likewise for the others. Multiply (7) around an independent triple of vertices with nonzero $f$ on all three. Its indices must be compatible. As the three sets of indices supporting positive mass of nonzero values are nonempty and their Cartesian product lies in the four-element Latin relation, each set is a singleton. This proves the claim at the level of limiting laws, contradicting the putative sequence of exceptions.

For fixed small $t$, pass back from such a subsequential law by rounding to the corresponding nearest oriented lines. The limiting lines are separated. The rounded vectors have vanishing mean squared error, and the finite sign and compatibility failures have probability $o(1)$ on a uniform actual entry. Cutting $f$ to the selected class costs $o(1)$ in marginal $L^2$ by the fixed-$t$ bounds and the limiting support property. This proves the statement on physical letters. All arguments allow a further subsequence of any initial subsequence with the prescribed limits.

## 6. Density and ranges within the selected classes

On the selected class of part $X$, $f_X$ has conditional mean zero and conditional second moment four in the limit. Write $M_X>0,-m_X<0$ for its essential extremes. We have $M_Xm_X\ge4$ by averaging $(M_X-f_X)(f_X+m_X)\ge0$. Therefore
$$
       \operatorname*{ess\,sup} P
         =1+t\max(M_Xm_Y,m_X M_Y)\ge1+4t .
$$
At regular density $d$, the trivial physical rectangle bound gives $P\le1/d$, and [half cap §1](half-cap.md) gives $P\le1/(2d)$ with subcubic counts. Apply these to rectangles where the respective letter values approach their essential extremes. This proves §1. At the maximum density, $M_Xm_X=4$ on each part and the two values $M_X,-m_X$ are the only ones in the selected class. The extremes agree across parts because $M_Xm_Y=m_X M_Y=4$ cyclically. The proof does not require the two masses to be equal.
