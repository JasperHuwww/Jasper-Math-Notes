# Seven and eight edges from roots with at least square-root multiplicity

[PROOF, provisional hand proof for independent audit] This fills two sizes not given by the repeated-root construction of [mixed incidence](ramsey/mixed-incidence.md), under an extra operator bound and a supply assumption. The proof uses the ordinary graph triangle removal lemma in the form used in [prism overlaps §3](prism-overlap.md). There is no assumption on a centre statistic in the counting lemma.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$. Write $F,G,H$ for its three shadow indicators on $XY,XZ,YZ$ and $f=2F-1$. Suppose
$$
          \|f\|_{\rm op}\le L\sqrt n,\qquad N=O(n^{5/2}),          \tag{1}
$$
where the operator norm is the ordinary one and $N$ counts four-edge sets on at most seven points. The operator bound may instead hold on either of the other two signs by permuting parts.

Keep any list of distinct triangles
$$
                    (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all three outer pairs $ab,ac,bc$ missing. Let $m(\omega)$ be the number kept at the root $\omega=(a,b,c)$. Suppose for some constants $\epsilon,\delta>0$,
$$
      \sum_{\omega:\ m(\omega)\ge\delta\sqrt n}m(\omega)
                                     \ge\epsilon n^3.             \tag{2}
$$
Then for each $e=7,8$ there are $\Omega(n^{7/2})$ distinct $e$-sets of edges spanning at most $e+3$ vertices. They all contain two retained triangles on the same root. The added edges need only belong to the host. Constants may depend on the constants in (1)–(2).

At half density with $N=O(n^2)$ and a vanishing centre sign, the operator bound on an adjacent sign supplies (2), as explained in §6. This is a conditional conclusion about larger sets. The proof does not give a four-edge witness.

## 2. All three kinds of angle failures are sparse

At a pivot take an ordered pair of distinct incident edges. The crosses are the two off-diagonal pairs between their remaining endpoints, in the two different parts. Call the angle bad if the two bits agree. Under (1) the sum of the three bad counts is $O(n^{5/2})$.

Indeed set $m_0=|E|$, let $d_v$ be the degree of a vertex in the partial square, and let $T$ count triangles of the three shadows, including the original edges. At any pivot part $V$, both-positive ordered counts are at most $12N+n^2$ including repeats. The number of both-negative ordered pairs is exactly
$$
           \sum_{v\in V}d_v^2-2T+\#\{\text{both positive at }V\}.
$$
Each choice with the specified cross positive is a shadow triangle, using uniqueness of the two incident edges. Now
$$
       \left|2T-\sum_{z\in Z}d_z^2\right|
       =\left|\sum_z G(\cdot,z)^\top f H(\cdot,z)\right|
       \le L\sqrt n\,m_0 .
$$
Also $2m_0=n^2+O(n^{3/2})$ by testing on constants. In parts $X,Y$ the sums of squared degree deviations from $n/2$ are $O(n^2)$ by the same norm bound. Hence each of their degree square sums is $n^3/4+O(n^{5/2})$, and the $Z$ sum is at least $m_0^2/n=n^3/4-O(n^{5/2})$. This proves the claimed upper bounds for all bad counts.

Discard from the **list** all triangles using any edge that has more than $D\sqrt n$ bad partners at any of its vertices. There are $O(n^2/D)$ such edges and each belongs to at most $3n$ listed triangles, since in each position one further coordinate determines the triangle. Take $D$ sufficiently large. Starting from the roots counted in (2), keep those retaining at least half their triangles. Split their remaining lists into disjoint chunks of
$$
                          l=\lfloor\delta\sqrt n/4\rfloor
$$
incidences, dropping the remainder at each root. There are still $\Omega(n^3)$ incidences. No edges are deleted from $E$. Each chunk is a matching of size $l$ between the rows $r_i$ and labels $s_i$, and its symbols $t_i$ are distinct. These facts follow since any one internal coordinate fixes a representation at a root.

## 3. If all internal crosses are sparse, many chunks live on few rows

Two different incidences $i,j$ of a chunk give six distinct edges on nine vertices,
$$
       (a,s_i,t_i),\quad(r_i,b,t_i),\quad(r_i,s_i,c)
                  \quad\text{and the three with }j .
$$
The possible internal crosses are the ordered $F(r_i,s_j)$, $G(r_i,t_j)$ and $H(s_i,t_j)$ and their reverses. Each occupied such pair has a completing edge outside the six.

We claim that $\Omega(n^3 l)$ ordered pairs from the chunks have some occupied cross. Suppose instead, along a subsequence, only $o(n^3 l)$ do. Then after discarding a vanishing fraction of incidences we can require the following two properties of a base incidence $i$ and its chunk:
* All but $o(l)$ other incidences $j$ in that chunk have both $G$ crosses with $i$ missing.
* The whole $l\times l$ array of $F(r_j,s_k)$ in the chunk has $o(l^2)$ ones, including its diagonal.

Both follow from Markov with slow vanishing thresholds, since chunks have equal size. Fix a middle edge $(r,b,t)$ supporting $\Omega(n)$ such base incidences. The corresponding chunks are distinct, since a middle edge occurs at most once in a chunk and no incidence was reused. All but $o(l)$ rows of each of these chunks belong to
$$
             \Lambda=\{r'\in A_b:\ G(r',t)=G(r,P_b r')=0\}.
$$
By §2, $|\Lambda|\le D\sqrt n=O(l)$. In each selected chunk keep the matching on these rows. There are $\Omega(n)$ matchings with sizes at least $l/2$, and their corresponding rectangles still have $o(l^2)$ ones. Each pair $(r',s')$ occurs in at most one matching, because for fixed $b$ it determines the whole incidence via $t'=P_b r'$, $a'=T_{s'}t'$, $c'=P_{s'}r'$. In particular a label $s'$ is used at most $|\Lambda|=O(l)$ times.

## 4. A common set of few columns

For each label $s$ put $v_s=f(\cdot,s)|_\Lambda$ with ordinary Euclidean norm. Let $R,S$ be the row and label sets of one of the retained matchings. All but $o(l)$ columns $s\in S$ have
$$
                     \langle v_s,-1_R\rangle\ge |R|/2 ,
$$
since the number of positive entries on $R\times S$ is $o(l^2)$. Write $S'$ for these columns. By Cauchy,
$$
     \sum_{s,d\in S'}\langle v_s,v_d\rangle
                \ge |S'|^2 |R|/4\ge |S'|^2 l/8 .
$$
Each product is at most $|\Lambda|=O(l)$. Thus $\Omega(l)$ possible anchors $s\in S'$ have $\Omega(l)$ partners in $S'$ in their global list
$$
                    L_s=\{d:\langle v_s,v_d\rangle\ge l/16\}.
$$
Every such list has $O(l)$ members. Indeed
$$
           |L_s|(l/16)^2\le\|f^\top(1_\Lambda f_s)\|_2^2
                     \le L^2 n|\Lambda|=O(l^3),
$$
using $n=O(l^2)$ and padding the restricted column by zero. Averaging the $\Omega(nl)$ anchor choices over the $n$ labels gives one anchor serving $\Omega(l)$ matchings. Choose a fixed small constant times $l$ of these matchings. Restrict each to its labels in $L_s$, keeping $\Omega(l)$ edges in each.

Now take a tripartite graph on $\Lambda,L_s$ and the selected matchings as its third part. Join each matching to its remaining rows and labels, using the original $F$ between the first two parts. It has $O(l)$ vertices and $\Omega(l^2)$ **edge-disjoint** triangles from the matching edges, by the pair uniqueness of §3. Yet each matching vertex belongs to only $o(l^2)$ triangles by the rectangle bound, so the total is $o(l^3)$. This contradicts graph triangle removal. The claim of §3 follows.

## 5. From a single cross to two new edges

If two distinct internal crosses are occupied their completing edges are distinct. Indeed an edge completing both would be on three internal coordinates each of index $i$ or $j$. Two indices must agree and their pair is already covered by one of the six edges. This is impossible by linearity.

For a pair with just one occupied cross we may permute the parts and rename $i,j$ so that this cross is $F(r_i,s_j)$. Write its completing edge as $(r_i,s_j,z)$. In particular $z$ is different from $c,t_i,t_j$ by the already covered pairs. At the pivot $r_i$ compare this edge with $(r_i,b,t_i)$. Since $H(s_j,t_i)=0$, a good angle implies $H(b,z)=1$. This gives a second new edge, distinct from all seven since $z$ is new and the edge at $z$ already present uses $s_j\ne b$.

Each bad ordered angle in this argument has only $O(l)$ extensions to such pairs. Given the angle, $(r_i,b,t_i)$ and $(r_i,s_j,z)$ are specified. The two missing $G$ crosses imply that $(r_j,b,t_j)$ is a bad partner of $(r_i,b,t_i)$ at $b$, leaving at most $D\sqrt n$ choices by §2. Now $(r_j,s_j)$ determines $c$, $(s_j,t_j)$ determines $a$, and $(r_i,c)$ determines $s_i$. The role permutations cost a fixed factor. Hence all bad angles together cost $O(n^{5/2} l)=O(n^3)=o(n^3 l)$, as required.

Every surviving ordered pair supplies seven and eight edges on at most ten and eleven vertices respectively. Each resulting set has boundedly many descriptions because the six original edges, their positions and orientations can be read in boundedly many ways. The chunks did not reuse incidences. This proves §1.

## 6. Application to the centre problem

Assume now the half regime, $N=O(n^2)$, and $K_\sigma\to0$ for one sign with output $Y$. Suppose either adjacent sign has ordinary operator norm $O(\sqrt n)$, for example $f$. By [one flat side §§4–6](one-flat-side.md), a positive triangle mass has $Q_\tau\ge 1/2-o(1)$ on the favourable orders $d_{bs}\ge-\eta_n$ for slow $\eta_n\downarrow0$. This also works within any dense set of output labels. On the full array of roots [centre split (3a)](centre-split.md) and [strip transfer (1)](strip-transfer.md) give
$$
                      n^{-3}\sum_\omega Q_\omega^2
                           \le4D_4(g)=O(n^{-1/2}).
$$
Hence on roots with retained multiplicity $<\delta\sqrt n$ the triangle mass with $Q_\tau\ge1/3$ is $O(\delta)$, by the squared sum. Choose $\delta$ sufficiently small. This proves (2), even restricting both labels to any fixed positive fraction of the output part. The added edges in §5 are not required to have those labels.

For $e=6$ and each fixed $e\ge9$, the [parallel mixed-incidence count](ramsey/mixed-incidence.md) then gives $\Omega_e(n^{3+(\lfloor e/3\rfloor-1)/2})$ sets on exactly $e+3$ vertices since $M_0=\Omega(\sqrt n)$. The present argument therefore supplies the two intermediate sizes in this conditional setting. No implication for $e=4,5$ is claimed.


## 7. A cut hypothesis and arbitrary multiplicity scales

The parallel Ramsey review and this thread obtained the cut version independently. The following proof uses a diagonal domination of the bilinear form. It also treats scales through linear multiplicity.

For a real matrix $f$ put
$$
     \beta(f)=n^{-2}\max_{|u_i|,|v_j|\le1}|u^\top f v|,
     \qquad w=n\beta(f)+1+N/n^2.
$$
Assume $w=o(n)$ for **one** of the signs, with the axes permuted to take it as $f$. Let $\ell\le n$ satisfy $w=O(\ell)$, and replace $\delta\sqrt n$ in (2) by $\delta\ell$. Then
$$
       \boxed{\quad N_e^\triangle\ \ge\ \Omega(n^3\ell)
                            \qquad(e=7,8).\quad}                  \tag{3}
$$
Here we only count sets containing two retained triangles at one missing root. This is a sufficient condition for a count on larger supports. The general upper limit on the density of a $(7,4)$-free partial square does not provide the required multiplicities.

First, the cut hypothesis gives $O(n^2w)$ bad angles in total. In §2 the comparison of $2T$ to the sum of squared degrees in $Z$ now costs at most $n^3\beta(f)$ by testing each $z$ separately. For $X$ and for $Y$ we have $\sum_v|2d_v-n|\le n^2\beta(f)$ by taking the sign of each deviation. Thus their squared degree sums are $n^3/4+O(n^2w)$, while in $Z$ the sum is at least $|E|^2/n\ge n^3/4-O(n^2w)$. The identities of §2 give the assertion. Also $n\beta(f)\ge\sqrt{n/3}$ for a sign matrix. For independent fair signs on the columns each row sum $S$ has second moment $n$ and fourth moment $3n^2-2n$. Hence $\mathbb E|S|\ge\sqrt{n/3}$ by interpolation, and the row signs can be optimized afterwards.

We give the finite trimming fact used below. Write $B=n^2\beta(f)$, $c=\log(1+\sqrt2)$ and $K=\pi/(2c)$. For any real Hilbert unit-ball vectors $u_i,v_j$,
$$
            \left|\sum f_{ij}\langle u_i,v_j\rangle\right|\le K B.    \tag{4}
$$
Pad the two families to unit vectors in mutually orthogonal extra spaces. Replace $u$ by the direct sum over $t\ge0$ of
$\sqrt{c^{2t+1}/(2t+1)!}\,u^{\otimes(2t+1)}$ and do the same for $v$ with the extra sign $(-1)^t$. The new vectors are unit since $\sinh c=1$ and their pairings are $\sin(c\langle u,v\rangle)$. On their finite-dimensional span take scalar products with one standard Gaussian and use the signs. For two unit vectors with angle $\theta$, the probability of opposite signs is $\theta/\pi$ by the uniform direction in their plane, with coincident and opposite vectors immediate. Thus the expected sign product is $2c\langle u,v\rangle/\pi$ since $c<\pi/2$. This proves (4).

There exist probability vectors $\lambda,\mu$ on the rows and columns such that simultaneously for all real $x,y$
$$
           2x^\top f y\le K B\left(\sum_i\lambda_i x_i^2+
                                           \sum_j\mu_j y_j^2\right). \tag{5}
$$
Otherwise compactness gives finitely many incompatible inequalities. Their left sides minus right sides, as a vector over the tests, have compact convex image disjoint from the nonpositive orthant. Strict separation gives a nonnegative linear combination strictly positive for every $\lambda,\mu$. Take $u_i,v_j$ with coordinates given by the test entries at $i,j$ times the square roots of these weights. Taking $\lambda,\mu$ concentrated at respective maximum norms gives
$$
        2\sum f_{ij}\langle u_i,v_j\rangle>
                   K B(\max_i\|u_i\|^2+\max_j\|v_j\|^2),
$$
contradicting (4) by rescaling and the arithmetic-geometric mean inequality. The case of a zero family is immediate.

Delete the indices with weight above $1/(\eta n)$ for any fixed $\eta>0$. At most $\eta n$ rows and $\eta n$ columns are deleted. Testing (5) with unit vectors on the remainder gives ordinary operator norm at most $Kn\beta(f)/\eta$. In the counting proof discard from the input list all incidences using a deleted internal row or label. Each fixed internal coordinate has at most $n^2$ occurrences, by choosing its incident pair of edges. Choose $\eta$ small compared with $\epsilon$. Also discard as in §2 for $Dw$ bad partners, with $D$ sufficiently large. The host remains unchanged.

Use chunks of length $l=\lfloor\delta\ell/4\rfloor$ at the roots retaining at least half the original occurrences. We still have $\Omega(n^3)$ incidences. In §3 intersect $\Lambda$ with the retained row set. It has size at most $Dw=O(l)$. In §4 take all label lists within the retained columns. Thus
$$
                  |L_s|(l/16)^2\le(Kw/\eta)^2|\Lambda|=O(l^3).
$$
All the matching and removal arguments apply. Finally a charged failure in §5 has $O(w)$ possibilities for the old partner, so the total cost is $O(n^2 w^2)=o(n^3\ell)$, also if $\ell$ is linear. This proves (3).

## 8. The centre application up to $N=O(n^{5/2})$

Suppose $\beta(f)=O(n^{-1/2})$ or the same bound holds on $h$, $N=O(n^{5/2})$ and $K_\sigma=o(1)$ for one sign with output $Y$. The half density follows by testing the signed matrix on constants. Then (3) holds with $\ell=\sqrt n$ even if both labels of every starting triangle must lie in an arbitrary $S\subset Y$ of density bounded below. For $e=6$ and each fixed $e\ge9$ the lower bound in §6 applies as well.

Indeed take $f$ as the controlled sign. The square-root cut estimate implies (1) of [one flat side](one-flat-side.md). To see this, project onto the left singular directions above $L\sqrt n$, of rank at most $n/L^2$. The deleted entries in the trimming proof cost at most $\sqrt{2\eta}\,n$ in Frobenius norm. The retained matrix padded by zeros costs at most $\sqrt n\,Kn\beta(f)/(\eta L)$ after projection. Divide by $n$, send $L$ to infinity and then $\eta$ to zero.

Only the **lower** comparison of [one flat side §4](one-flat-side.md) is needed. Its (6) uses uniform integrability on growing lists. The two baseline tests and the cut estimate (7) require just $N=o(n^3)$ and the vanishing bit. In particular no pair of symbols sampled in §3 of that note is needed here. By [root incidence §4](root-incidence.md) the favourable orders $d_{bs}\ge-\eta_n$ for slow $\eta_n\downarrow0$ have positive mass with both labels in $S$, escaping every fixed bound on the **restricted** multiplicity. On this positive mass we therefore have $Q_\tau\ge1/2-o(1)$ in probability. Finally [strip transfer (1)](strip-transfer.md) gives $D_4(g)=O(n^{-1/2})$ including the $N/n^3$ term. Apply the last counting argument of §6. This also proves the conditional bound for a minimum of the two bits tending to zero, by passing to fixed-sign subsequences.

