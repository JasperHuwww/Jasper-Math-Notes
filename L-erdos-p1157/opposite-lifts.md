# Common restrictions of the two signs of the cell crossing matrix

[PROOF, provisional hand proof] This is a necessary test on the actual partial table. At zero count the two spectral lifts constructed below agree **exactly on every occupied position**. The dimension estimate uses the fourth trace. Signing the matchings makes that trace small on every board and gives a quadratic dimension. With no signs the same argument gives a different obstruction using the actual crossing spectrum.

## 1. Finite matrices

Fix one pivot on a partial Latin table $F$ of order $n$. Regard $F$ also as the occupied subset of the $n^2$ positions. Use Euclidean inner products and ordinary traces. Define $B_s$ to be the partial involution
$$
      (x,y)\longmapsto (M_s^{-1}y,M_s x)
$$
in matrix form, zero outside its domain, **with the fixed points deleted**. Those fixed points are exactly the cells of matching $s$. Take arbitrary $\epsilon_s=\pm1$ and put
$$
 B=\sum_s \epsilon_s B_s=B_+-B_-,\qquad |B|=B_++B_- .
$$
Here $B_+,B_-$ are positive semidefinite with orthogonal ranges. All $B_s$ have disjoint entry supports by Latin uniqueness. Let $P$ project onto the occupied positions, $R$ onto any subset $S\subset F$, and write
$$
 T=\operatorname{tr} B^2,\qquad
 M=\operatorname{tr} R B^2,\qquad
 Q=\|PBP\|_{\rm HS}^2,\qquad
 H=\operatorname{tr} B^4 .
$$
Only $H$ can depend on the chosen signs. We have $M\le T=\sum_s |D_s|(|D_s|-1)\le n^3$. $Q$ is the ordered nontrivial box count, including both six and seven vertices. In particular with no witnesses, $PBP=0$ for every signing. This last assertion needs absence at just the chosen pivot.

The number $M$ counts triangles in the three pair shadows with starting row-column pair in $S$, after excluding the true triples. Indeed the third vertex $s$ must be incident to both endpoints, and equality with the true label is exactly a fixed point. Thus for $|S|\ge\delta n^2$ we have $M\ge c_\delta n^3$ for all sufficiently large $n$, by ordinary triangle removal applied just to the shadows of $S$. The true triples of $S$ already give $\delta n^2$ edge-disjoint triangles, and at most $n^2$ true triples are excluded. This step uses the same triangle removal input as [joint shattering](joint-shattering.md). All subsequent finite statements can instead use the observed value of $M$ directly.

## 2. A subspace with two lifts

Suppose $M\ge c n^3$ with $0<c\le1$. Write $q=Q/n^3$ and $\theta=c^2/32$. There is a subspace $V$ supported on $S$, of dimension at least
$$
                       \frac{c^4 n^6}{64 H},                    \tag{1}
$$
and linear maps $L_\pm:V\to\operatorname{ran} B_\pm$ with
$$
\begin{split}
 &\|L_+v\|^2+\|L_-v\|^2\le\theta^{-1}\|v\|^2,\\
 & R(L_++L_-)v=2v,\qquad
 \|P(L_+-L_-)v\|\le\sqrt{q/\theta}\,\|v\| .                      \tag{2}
\end{split}
$$
In particular at $Q=0$ we have $R L_+v=R L_-v=v$ and $P L_+v=P L_-v$ even **outside** $S$ in the occupied set. At $q\le\theta$ each map is injective and its image has Rayleigh quotient of the appropriate sign with absolute value at least $\theta^{3/2}\sqrt n/8$. Thus the assertion includes a scale as well as a dimension. The subspace may depend on the signing and the selected cells.

**Proof.** Set $K=R|B|R/2$. By trace Cauchy applied to $|B|^{1/2}R|B|^{1/2}$ and $|B|$,
$$
            4\operatorname{tr}K^2\ge M^2/T\ge c^2 n^3.          \tag{3}
$$
On $\operatorname{ran} R$ take the positive eigenspace $U$ of
$$
   J=K^2-\theta\big(RB^2R+nR+q^{-1}RBPBR\big),                  \tag{4}
$$
omitting the last term at $q=0$. Each subtracted term before multiplication by $\theta$ has trace at most $n^3$, the last by $R\le P$. Hence $\operatorname{tr}J\ge c^2 n^3/8$. Since $J\le K^2$, the sum of squares of its positive eigenvalues is at most $\operatorname{tr}K^4\le H/16$ by eigenvalue monotonicity and compression. Cauchy gives (1) with room to spare.

For $w\in U$ write $v=Kw$. This change is injective by (4). Put $V=KU$ and $L_\pm v=B_\pm w$. The sum of the two squared norms is $\|Bw\|^2$, the projected sum is $2v$, and the projected difference is $PBw$. These give (2) directly. For $q\le\theta$, $\|B_\pm w\|\ge\|R B_\pm w\|\ge\|v\|/2$. By Jensen in the spectral law of $B_\pm$ at $w$,
$$
 \pm\langle L_\pm v,B L_\pm v\rangle
   =\langle w,B_\pm^3 w\rangle
   \ge \|B_\pm w\|^3/\|w\|
   \ge \sqrt{\theta n}\,\|v\|^2/8.
$$
This proves the Rayleigh assertion. In particular if one counts only directions of magnitude at least $\theta^{3/2}\sqrt n/8$, the min-max principle gives (1) on each side.

## 3. Two ways to choose the signs

For all positive signs $H$ counts closed walks in the loop-deleted crossing graph. It is at most the ordinary octahedron count $\mathcal N$ by [intercalate trace §1](intercalate-trace.md), since restoring fixed points increases the nonnegative trace and the transposed count is at most the ordinary one. Under the inputs of [ordinary scarcity §1](ordinary-scarcity.md), $Q=O(n^2)$ gives $\mathcal N=o(n^5)$, so (1) gives **superlinear** dimension for the unsigned walk at every fixed positive density of $S$.

Alternatively choose independent fair signs at the pivots. In the expansion of $\mathbb E H$ every surviving word has each index occurring evenly. There are at most $3n^2$ such words by pairing four places. Each product of four partial permutations has trace at most $n^2$. Thus
$$
                    \mathbb E H\le3 n^4.                         \tag{5}
$$
One signing has $H\le3n^4$, simultaneously for every choice of $S$ since $H$ is a host statistic. The dimension in (1) is then at least $c^4 n^2/192$. This conclusion needs no octahedron input. The original loop deletion and the signs matter separately. The matching signs are shared across the entire board, and $PBP=0$ at zero count still holds before averaging.

## 4. Logarithmically many signings on every high-degree cell

A stronger conclusion holds if the signs may range over a short list. For a position $a$ let $d(a)$ be its degree in the loop-deleted crossing graph, so for $a\in F$ this counts shadow triangles apart from the true triple. Let $d_F(a)$ be the degree inside $F$, and put it equal to zero outside $F$. For constants $0<c\le1$ and $0\le b\le1$ put
$$
          G=\{a\in F:d(a)\ge cn,\ d_F(a)\le bn\}
$$
and let $R$ be its projection. For $Q=o(n^3)$ the set $G$ can be made to contain all but an arbitrarily small fixed fraction of the $n^2$ positions of $F$, by first choosing $c$ small and then taking $b>0$ arbitrarily small. For the degree assertion use the triangles on the discarded cells as in §1. For the second deletion the cost is at most $Q/(bn)$. At $Q=0$ take $b=0$.

For $0<\rho<1$ there is a list of $O_{c,\rho}(\log(2n))$ signings, matrices $B_j$ and linear maps $L_{j,\pm}$ from the **entire** coordinate space on $G$ into the corresponding positive and negative spectral spaces. For every $v$ on $G$ they satisfy
$$
\begin{aligned}
 R\mathbb E_j(L_{j,+}+L_{j,-})v&=2v,\\
 \mathbb E_j\big(\|L_{j,+}v\|^2+\|L_{j,-}v\|^2\big)&\le 8\gamma^{-2}\|v\|^2,\\
 \mathbb E_j\|P(L_{j,+}-L_{j,-})v\|^2&\le 4\gamma^{-2}(b+\rho)\|v\|^2,
                    \qquad \gamma=c^2/32.                       \tag{6}
\end{aligned}
$$
At zero count the difference in the last line vanishes for **each** list member on **all** of $F$, so one can take $\rho=1/2$ in the list length and still have zero error. Each of the two averaged restrictions to $G$ is then the identity. Both maps use the same linear change of input for every list member. Unlike §2 the individual maps need not be injective.

**Construction.** For one random signing write $Z=B/\sqrt n$. The second moment is diagonal with entries $d(a)/n$. Similarly $\mathbb E (PZP)^2$ is diagonal with entries $d_F(a)/n$. The fourth moment has operator norm at most three by the pairing argument of (5), using contraction of each product instead of its trace. Take the positive contraction $Y=\min(|Z|,I)$ by spectral calculus. For a unit vector $w$ supported on $G$ the averaged spectral law of $Z$ at $w$ has second moment at least $c$ and fourth moment at most three. Thus $\Pr(|z|\ge\sqrt{c/2})\ge c^2/12$ by Cauchy. More directly, with $y=\min(|z|,1)$, Cauchy gives
$$
 c^2\le(\mathbb E y)(\mathbb E z^4/y)\le 4\mathbb E y
$$
using zero at the origin. Hence $R\mathbb E Y R\ge 2\gamma R$.

By §5 choose a common list such that each of $Y,Z^2,(PZP)^2$ has empirical mean within $\min(\gamma,\rho)$ of its expectation in operator norm. On the coordinate space on $G$ put
$$
       K=R\mathbb E_j |Z_j|R/2\ \ge\ (\gamma/2) I,\qquad
       L_{j,\pm}v=(Z_j)_\pm K^{-1}v .
$$
The sum identity follows by definition, the energy bound by $\|\mathbb E_j Z_j^2\|\le2$, and the difference estimate by compressing $\mathbb E_j(PZ_jP)^2$ to $G$. This proves (6).

## 5. Elementary operator sampling

Here is a moment proof for the list length, including the unbounded squares. Write $X_j$ for one centred observation, either $Y_j-\mathbb E Y_j$ or the centred square of $\sum_s \epsilon_{js} A_s/\sqrt n$, where $A_s=B_s$ or $P B_s P$. In the square case its expansion is exactly
$$
              X_j=n^{-1}\sum_{s\ne t}\epsilon_{js}\epsilon_{jt}A_s A_t .
$$
For an even integer $k$ expand the $k$-th trace moment of the average of $l\ge k$ independent samples. Index words with a singleton vanish by independence and centring. For multiplicities $m_1,\ldots,m_r\ge2$ of the distinct indices in a word, the absolute expectation of its trace is at most
$$
                    n^2\prod_{i=1}^r 2^{m_i}m_i! .
$$
For the centred contractions even $n^2$ suffices. For the squares each group of $2m_i$ letters must be paired within that group, giving at most $(2m_i-1)!!\,n^{m_i}$ choices before the normalization. Product traces cost at most $n^2$ regardless of order. Use $(2m-1)!!\le2^m m!$.

For a fixed set of indices, order them increasingly and sum over at most $2^k$ multiplicity lists. The multinomial cancels the factorials, so
$$
 \mathbb E\operatorname{tr}(\mathbb E_j X_j)^k
 \le n^2 4^k k! l^{-k}\sum_{r=1}^{k/2}\binom lr
 \le n^2 (8\sqrt{k/l})^k .                                      \tag{7}
$$
Indeed each $k! l^{-k}\binom lr\le(k/l)^{k-r}$. An even trace dominates the $k$-th power of the operator norm. Take the least even $k\ge4\log_2(2n)$ and $l\ge 256k/\min(\gamma,\rho)^2$, rounding up. Markov and a union bound give positive probability for the three claims of §4 together.

This is an existence theorem for a short list with exact common restrictions under avoidance. It does not show that the restrictions are impossible on a dense table.

## 6. The obstruction on the half-density three-star construction

There is a sharp separation at the level of the **common input** to $B_+$ and $B_-$. Use one colour of [three stars §§1–5](three-stars.md), with base order $m\ge2$, $h=2^{3(m-1)}$ and $n=4mh$. At each pivot every occupied cell has
$$
                        d(a)=n/4-1,\qquad d_F(a)=h-1 .
$$
The first identity follows since in every pivot fibre the two incidences fix one bit in each of its two independent lists, and the true label is deleted. For the second, the occupied crossing graph is a disjoint union of cliques of size $h$. Indeed every surviving crossing stays in one of the eight additive subtables per base cell. Inside each subtable use the additive coordinates on $H_0=\mathbb F_2^{3(m-1)}$. From $(x,x+d)$ the possible other occupied endpoints are precisely $(u,u+d)$ for $u\ne x$, with moving label $x+u+d$. In particular $Q=|F|(h-1)=o(n^3)$.

On the occupied coordinate space, $PBP$ is **invertible for every signing**. Modulo two each block is $J_h+I_h$, which squares to the identity for even $h$. More precisely, for a sign function $\epsilon$ on the labels of a single subtable use the unnormalized Walsh transform $\widehat\epsilon(\chi)=\sum_{s\in H_0}\epsilon(s)\chi(s)$. The eigenvalues of the $d$ block are
$$
                 \chi(d)\widehat\epsilon(\chi)-\epsilon(d) .       \tag{8}
$$
This follows by summing the character on all $u$ and deleting the diagonal. It also proves the minimum absolute eigenvalue is at least one.

For odd $m\ge3$ the maximum over signings of the least singular value of $PBP$ on the occupied space is **exactly $\sqrt h-1$**, attained at once for both colours and all three choices of pivot by one sign per actual vertex. For the upper bound, in any one subtable Parseval gives some $|\widehat\epsilon(\chi)|\le\sqrt h$. If the coefficient vanishes use any $d$. Otherwise choose $d$ with $\epsilon(d)\chi(d)$ of the sign of this coefficient. This gives the bound by (8).

For attainment, on the full internal bit vector $z$ of each vertex, omitting the fixed zero potential bit, put
$$
                     \epsilon(z)=(-1)^{\sum_{a<b} z_a z_b}.
$$
Every local label set freezes just two incident bits. The remaining $3(m-1)$ bits are sent by an invertible affine map to the additive coordinates by [three stars §3](three-stars.md). On the free coordinates the polar matrix is $J+I$ of even order, invertible over $\mathbb F_2$. Squaring any Walsh sum and grouping by the difference of the inputs gives zero contribution from each nonzero difference, by summing a nonconstant linear sign. Thus every absolute coefficient is $\sqrt h$, also after the affine change. This proves attainment.

For even $m\ge4$, keep apart three of the $m-1$ free potential bits, which are never among the two frozen coordinates. On these three bits choose the sign negative only at zero, with Walsh magnitudes $6$ and $2$. Use the previous quadratic sign on the remaining coordinates and multiply. The restricted quadratic has even dimension and the two factors have independent coordinates. This gives singular values throughout
$$
                [\sqrt{h/2}-1,\ 3\sqrt{h/2}+1].
$$
For $m=2$ the general integer lower bound one suffices.

Consequently even though (2) has a small normalized error on these examples, there is no nonzero occupied input $w$ with $P B_+w=P B_-w$, regardless of signing. For the displayed signings the difference on every unit occupied input after division by $\sqrt n$ is at least of order $1/\sqrt m$, the order of $\sqrt{Q/n^3}$. This only tests the lifts with the same input. It does not rule out common restrictions from unrelated spectral vectors.

## 7. Local checks and scope

[Opposite lifts checker](code/check_codex_opposite_lifts.py) tested 45 small boards with 360 signings, 2,364 positive directions of (4), 172 of them under exact avoidance, 56 degree restrictions and 128 scalar moment bounds. [Star spectrum checker](code/check_codex_star_spectrum.py) tested both colours and all three pivots of the order-64 example on 12,288 actual positions, all 16,384 signed size-eight clique eigenvalues and 444,672 Walsh coefficients after the two coordinate restrictions for $m=3,4,5$. These are finite checks, using floating point for the general small symmetric matrices and integers for the star calculations.

The signed operators are built from the table itself. In particular one cannot use test (2) on a free mark by retaining the ambient unmarked matching arms in $B$. Even exact agreement can be automatic for an abstract graph with a large independent set. A general BES deduction would need a further constraint from the common Latin matchings or the other two orientations.
