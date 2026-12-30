# Alternation of the odd sign extension

[PROOF, local research handoff, unrefereed] In the half-density regime assume just $K_5(X,Z;Y)=o(1)$. Use the extension $Z_p(x,y)$ of [odd extension](../odd-extension.md), and $V_p(x,y)=-f(x,y)Z_p(x,y)$, where $f,g$ are the signs of $F,G$. Let
$$
 R=\mathbb E_{(x,y,u)\in E,\,p} V_p(x,y)g(p,u),\qquad
 b(x,p,y)=1_{\{Z_p(x,y)=Z_x(p,y)\}} .
$$
Define $B=\mathbb E_{x,p,y}(1-F(x,y))(1-F(p,y))b(x,p,y)$, the unconditioned mass of failure of skew symmetry on two holes. With $e_{xp},q_{xp}$ as in [triangle correlation §3](../triangle-correlation.md),
$$
 B=\tfrac14\mathbb E_{x,p}(1-q_{xp})(1-e_{xp})+o(1),\qquad
 \frac{(1-R)^2}4-o(1)\le B\le \frac{1-R^2}4+o(1).
 \tag{1}
$$
In particular, $R=1-o(1)$ is equivalent to skew symmetry on almost all pairs of holes, or to skew symmetry on the whole grid, up to $o(n^3)$ errors. It forces alternation in all three indices of the tensor $T(i,j,k)=Z_{x_i}(x_j,y_k)$ on typical original matchings. Here and below $y_i=M_t x_i$. This observation does not require the second Latin square or separation of columns in $G$.

## Proof

On two occupied positions $b=0$ up to the usual errors by the angle flip at the column. On mixed positions with $F(x,y)=1$ and $F(p,y)=0$, failure $b=1$ means $V_p(x,y)\ne g(p,L(x,y))$ by the prescribed extension at the occupied position. For fixed $x,p$ this occurs at $(1-e_{xp})n/4+o(n)$ columns in mean absolute error. In particular
$$
 \mathbb E b=B+(1-R)/2+o(1).
 \tag{2}
$$

On one matching with three distinct indices let $b_k=b(x_i,x_j,y_k)$, cyclically. The identity
$$
 b_i+b_j+b_k=0\pmod2
 \tag{3}
$$
holds outside $o(n^4)$ choices. Multiply the six tensor entries in the six orders of the indices. Pairing by swapping the last two gives $-1$ by reversal on a diagonal move. Pairing by swapping the first two gives $(-1)^{3-b_i-b_j-b_k}$. The exceptions have the right total cost since a move and a test row specify the three indices on its matching.

Orient $i\to j$ if $F(x_i,y_j)=1$. Errors in the tournament condition cost $o(n^4)$. On a transitive triple the sink has zero defect, so the defect at the source (two holes) equals that at the middle (mixed). On a cycle all three targets are mixed. In the case $R=1-o(1)$ this already proves the asserted alternation on matchings, using the two generating transpositions. The following counting verifies the transfer to the whole grid and (1).

For uniform ordered triples of indices with their matching (uniform on the collection, of size $(1/8+o(1))n^4$), the marginal $(x_i,x_j,y_k)$ is uniform up to $o(1)$ in total variation. Indeed its multiplicity is the number of $t$ with $G(x_i,t)=G(x_j,t)=H(y_k,t)=1$, up to coincidences costing $O(n^3)$ in total. The normalized multiplicity tends to $1/8$ in mean absolute error by its first two moments, counting the corresponding simple bipartite graphs via cut discrepancy. Thus $B$ is also the probability of a defect at index $k$ when it is a source, without conditioning on that event. By (3) and symmetry this equals the probability of a defect at $k$ when it is the middle.

For order $i\to k\to j$ and $i\to j$, set $x=x_i,p=x_j,y=y_k$. We need the mixed defect at $(x,p,y)$, and $t$ in
$$
 \{t:G(x,t)=G(p,t)=1,\ F(x,M_t p)=1\}
$$
with $H(y,t)=1$. The displayed set has size $(1-q_{xp})n/8+o(n)$ in mean by the flip and the definition of $q$. The condition $k\to j$ follows from the mixed condition and the flip. For fixed $x,p$ the cut bound on $H$ counts these choices with factor $1/2$ and uniform additive error $o(n^2)$. Doubling for the reverse order of $i,j$ and dividing by $n^4/8$ gives exactly (1). The inequalities follow from $|q_{xp}|\le e_{xp}+o_{L^1}(1)$, $\mathbb E e_{xp}=R+o(1)$ and Jensen.

## Conditional implications

The estimates in [odd extension §§3–4](../odd-extension.md) and [triangle correlation §7](../triangle-correlation.md) imply $R=1-o(1)$ if distinct columns of $f$ have upper inner product $o(1)$ uniformly, or if $n\gamma_F^2\gamma_G^2=o(1)$ for the normalized operator norms. Indeed $Z_p(a,b)$ on the blue endpoint of a triangle agrees with $g(p,c)$ there for almost all tests, and $V$ is invariant along the step to its red central edge $(r,s,c)$. The distribution of that red edge is asymptotically uniform by the common-neighbour estimate and the flip. There is no assumption here that distinct $g$ columns are separated.

If the second labelling $C$ of [even relations §6](../even-relations.md) exists then $V_p(x,y)=v_{C(x,y)}(p)$ in mean Hamming distance, where $v_s(p)=f(p,P_s p)$ with $P_s$ the matching of $C$ at $s$. Thus (2) counts the even-parity fraction at column pivots of the full signed second square, since the four-sign product is
$$
 f(x,y)f(p,y)v_{C(x,y)}(p)v_{C(p,y)}(x).
$$
The unlabelled positions and all extensions of the partial matchings cost $o(n^3)$ exceptions. Under $R=1-o(1)$ almost every such product equals $-1$. Exchanging the two parts gives the row statement with the dual assumptions. This gives no direct parity test at a pivot of the new colour part.

Finally for $R=1-o(1)$, at almost all original matched pairs $x\ne p$ at $t$, and almost every $r\in D_t$ in the joint count, if $F(x,M_t p)=1$ and $u=L(x,M_t p)$ then
$$
 Z_p(x,M_t r)=g(r,u).
 \tag{4}
$$
Indeed $T(p,x,r)=-T(r,x,p)$ by alternation, and on a red cell $Z_r(x,M_t p)=-g(r,u)$ by saturation. Each exceptional red cell with test $r$ costs at most $n$ choices of $t$.

