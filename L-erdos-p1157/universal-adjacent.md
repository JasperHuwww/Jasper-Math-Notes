# Adjacent comparison on every finite group and on the represented cells of a partial table

[PROOF, provisional hand proof] This replaces the group restrictions in the absolute comparison [adjacent transfer (2)](adjacent-transfer.md). The only removal input in §§1–3 is ordinary [triangle removal](https://arxiv.org/pdf/math/0503572v2#page=1), via [triangle switches §§1–4,8](triangle-switches.md). The argument also localizes the conclusion of [triangle lift cap §7](triangle-lift-cap.md).

## 1. The error on the diagonal

Take the partial Latin convention of [odd walks §3](odd-walks.md), order $m$. Let
$$
 A=(i,j),\quad B=(k,l),\quad D=(i,l),\quad D'=(k,j),
$$
where $A,B$ are filled with the same label. The ordered measure has denominator $m^3$, with repetitions included. The two crossed positions are unrestricted. Write
$$
 L=P(a(A),b(B),d(D))+R(a(A),b(B),d'(D')), \qquad
 H(C)=P(a(C),b(C),d(C))+R(a(C),b(C),d'(C)).
$$
Suppose the mean of $|L|$ tends to zero. The two matched fields $a,b$ have tight one-cell laws. Require bounded real $P,R$ uniformly continuous in the two matched arguments, uniformly in the last argument. No tightness or metric is needed for either cross reading. The functions may vary with the table with a common bound and modulus.

For each fixed $\epsilon>0$ form the **partial subtable**
$$
                    E=\{C\text{ filled}: |H(C)|\ge\epsilon\}.
$$
For all triples of auxiliary partial Latin maps $A_0,B_0,C_0$ of orders at most $m$,
$$
  \#\{(p,j,r): E(A_0(p,j),B_0(j,r))=C_0(r,p)\}=o(m^3) .          \tag{1}
$$
All entries in this count must exist. The little-oh is uniform over the auxiliary maps. In particular every fixed-corner reading of an ambient cube with the opposite cell in $E$ has this bound, so all cubes touching $E$ have count $o(m^5)$. More generally a count on the edges of a $K_4$ with **any** three auxiliary Latin tables is covered directly.

Suppose (1) fails with a lower bound $\delta m^3$. Each cell has at most $m$ representations, since fixing the middle index recovers the other two. Trim a set of fewer than $\delta m^2/2$ exceptional cells, then bin the two matched readings jointly into a bounded number $K$ of sets so small that freezing the two arguments in each set changes either summand by at most $\epsilon/28$. Some one bin $E_1$ retains at least $\delta m^3/(2K)$ representations. The case of bounded $m$ follows immediately from the repeated pairs in $L$, so let $m$ tend to infinity.

By triangle switches §8 there are $\gg_{\delta,K}m^3$ edge-disjoint closed trails
$$
             D_0,D_1,\ldots,D_7=D_0
$$
of switches with $D_0\in E_1$ and both matched endpoints of **every** switch in $E_1$. Freeze at the readings at $D_0$. Write $U(C)=P(a(D_0),b(D_0),d(C))$ and $V(C)=R(a(D_0),b(D_0),d'(C))$. Read each odd step in the order giving $U(D_{j-1})+V(D_j)$, each even step in the order giving $U(D_j)+V(D_{j-1})$. Their alternating sum is exactly $H(D_0)$. Thus the sum of absolute original errors on these seven ordered pairs is at least $\epsilon-14\epsilon/28=\epsilon/2$. Distinct trails use disjoint pairs, which contradicts the mean error hypothesis. This also proves a tail statement. At least one ordered pair per trail has error at least $\epsilon/14$. The proof uses no sign assumption on the initial errors.

Alternatively [three switches (1)](three-switches.md) gives the same conclusion after separating the sign of the initial violation in each bin. Read both orders on each of three steps. The endpoint values of $U+V$ have the same sign and magnitude at least $\epsilon-\epsilon/14$. This variant uses tetrahedron removal.

## 2. Uniform step replacement

For every finite group use $xy^{-1}$ as label. With $A_0(p,j)=pj^{-1}$, $B_0(j,r)=rj^{-1}$ and $C_0(r,p)=pr^{-1}$ every cell has exactly $m$ representations. Thus (1) implies $\mathbb E |H|=o(1)$. For any fixed step $g_0$, possibly varying with the group, put
$$
 b_0(x,y)=b(xg_0,yg_0),\qquad d_0(x,y)=d(x,yg_0),\qquad
 d'_0(x,y)=d'(xg_0,y).
$$
Keep $a$ unchanged. With these fields and $B=(xh,yh)$ the expression is exactly the original one with $g=hg_0$. Uniform $h$ gives the original mean, and $h=1$ gives the desired step. Tightness of the matched fields is preserved. Taking a maximizing step proves
$$
            \mathbb E_{x,y,g}|L|=o(1)
            \quad\Longrightarrow\quad
            \sup_\mu\mathbb E_{x,y,\ g\sim\mu}|L|=o(1)           \tag{2}
$$
for arbitrary step laws independent of the two uniform starts. This proves (L) on **all finite groups**. It applies to each orientation, since permuting the three entries of a group table gives an isotope of a group table by inversions and possibly the opposite law.

The same identity comparison holds on every family of partial Latin tables in which every fixed positive-density subtable has a positive normalized ordinary octahedron count. This includes the separated metric charts in [triangle switches §6](triangle-switches.md) with $e<1/8$ and uniformly bounded ball occupancy there. The implication uses those assumptions on every positive-density subtable. Many octahedra in the full ambient table alone would not give that implication.

## 3. Positive excess in an arbitrary lift

Let $n=mb$ with three partitions of actual vertices into $m$ equal fibres of size $b$. The base $B_0$ is now **any partial Latin table**. Let $F$ be the occupied board of a partial Latin table on the actual vertices. Keep in $C\subseteq F$ only triples whose three base indices form an entry of $B_0$. Suppose that on $o(n^3)$ ordered pairs from $C$ having the same actual label the two crossed indicators of $F$ agree. In particular this follows from density of $F$ tending to half and $o(n^3)$ wholly occupied pairs with both crosses occupied at the given pivot, by [triangle lift cap §2](triangle-lift-cap.md). For arbitrary row and column restrictions $R,S$ on the actual board, put
$$
 e_{ij}=\mathbb E_{x\in X_i,y\in Y_j}1_R(x)1_S(y)(C+F-1)(x,y).
$$

For every $\epsilon>0$ the base cells with $e_{ij}\ge\epsilon$ satisfy (1). Equivalently, if $w_{ij}$ is the number of representations of base cell $(i,j)$ by any one auxiliary triple divided by $m$, then
$$
                      \mathbb E_{i,j} w_{ij}(e_{ij})_+=o(1)       \tag{3}
$$
uniformly in $R,S$ and the auxiliary triple. This is a weighted bound using a single choice of restrictions and auxiliary triple before taking the positive parts.

**Proof.** Otherwise there is a subtable $U$ where $e_{ij}\ge\delta$ with at least $\delta m^3$ representations, for a fixed sufficiently small $\delta>0$. Follow [triangle lift cap §§2–5,7](triangle-lift-cap.md) with $W=2F-1$ and $V=C+F-1$. Use $V$ for selecting rectangles, $W$ for measuring the crosses. Missing base cells never have positive excess. For each fixed submark of $C$, the sum of the two normalized triangle products in (3) of that note has vanishing absolute mean on ordered base pairs, by the hypothesis on actual pairs and the full denominator $m^3b^3$. The partial base causes no loss in the projection estimate. Extend the other two shadow fields by zero where unavailable. Each summand is indexed by a subset of the full $(i,s,l)$ product, where $s$ is the matched label, or by the reversed triple. One can put zero for missing triples in the scalar sign multiplying the third field in the proof of (5). The two incident operators are still defined on whole parts. Thus the same $6\xi$ error estimate holds.

Use the nested partitions and slow diagonal sequence there. For each fixed submark the two projected shadow fields are tight in Hilbert-Schmidt norm, by the nested energy bound in §4. The contraction against any projected $W$ is uniformly Lipschitz in these two fields on their unit balls. Section 1 therefore gives (1) for the base cells where the absolute identity sum for this fixed submark exceeds any fixed tolerance.

For clarity, choose the fixed stage $t$ in (7) of that note with $\kappa=\delta^5/2048$. The cells failing the internal approximation threshold $\kappa\delta/8$ have density at most $\delta/4$, so they carry at most $\delta m^3/4$ representations. In each remaining cell of $U$, (8)–(9) of that note give one of at most $k_t$ fixed submarks with identity sum at least $2\kappa(\delta/(8k_t))^2$. The factor two counts both orders at identity. The union of these finitely many exceptional sets carries $o(m^3)$ representations by §1, a contradiction. This proves (3). No estimate of the original unprojected product at identity has been assumed.

In particular on a group base take $w=1$. The positive-part conclusion of triangle lift cap (10) holds at saturation on all such bases. For fully aligned tables, the global cut estimate then yields
$$
             \sup_{R,S}\mathbb E_{ij}
             \left|\mathbb E_{X_i,Y_j}1_R1_S(2F-1)\right|=o(1).
$$
Consequently the two-pivot bound of [lift covariance (2)](lift-covariance.md) applies over every group base. At all three pivots [lift reflections (4)](lift-reflections.md) gives the individual degree conclusion on every odd-order group base. These assertions are for arbitrary internal partial Latin tables. The absolute-error hypothesis is essential to this proof. No one-sided adjacent comparison below saturation, or positive-density square theorem (D), is deduced here.
