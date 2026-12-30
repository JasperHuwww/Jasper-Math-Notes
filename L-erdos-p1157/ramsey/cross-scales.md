# Three spectral scales for the joint law of cross signs

[JOINT PROOF, provisional hand proof] This extends p1157 [uniform crosses §§1–4](../uniform-crosses.md), using its one-slot tests, [matching scales §§2–4](../matching-scales.md) and [centre bands §§3,5](../centre-bands.md). We separate the full six-sign monomial from all proper monomials. The scale test for the full monomial uses four bands selected on the **same** weighted two-edge count.

## 1. Statement

In the half regime, let $E\subset X\times Y\times Z$ have size $(1/2+o(1))n^2$ and $N=o(n^3)$. Use signs $f,g,h$ on $XY,XZ,YZ$, and $\lambda_j(J)=\sigma_j(J/n)$. Let $\nu=n^{-5}\sum_\lambda m_\lambda^2$ count Latin octahedra as in [isolated arcs §5](isolated-arcs.md), allowing repeated values. This count is unchanged by permuting the parts. Use the labels in $Y$ after any fixed permutation of the parts. For two independent edges
$$
          e=(p,b,t),\qquad e'=(x,s,z),
$$
write the six slots in the order
$$
 A=f(p,s),\quad B=h(s,t),\quad C=g(x,t),\quad D=g(p,z),
                   \quad J=f(x,b),\quad L=h(b,z).                 \tag{1}
$$
All expectations over this pair use denominator $n^4$. Allow a weight $U(e)V(e')w(b,s)$ with each factor of absolute value at most one. For each nonempty subset of the six slots consider the weighted mean of their product. A nonvanishing absolute mean forces the following on a subsequence, with fixed positive constants in every bound.

* For a **proper subset**, two distinct signs $M,M'$ among $f,g,h$ must have a common rank $r\to\infty$ with $r=O(1+n\nu)$ and $\sqrt r\min(\lambda_r(M),\lambda_r(M'))\gg1$.
* For **all six**, there must be three ranks $r_M\to\infty$, $M=f,g,h$, on this same subsequence, such that
$$
 \boxed{\quad r_M=O(1+n\nu),\qquad \sqrt{r_M}\lambda_{r_M}(M)\gg1,
      \qquad r_M=O(r_{M'}r_{M''})
            \quad (\{M,M',M''\}=\{f,g,h\}).\quad}                \tag{2}
$$
No coincidence of the three ranks is asserted. For **each** contributing band of a selected slot in the proof below, there are $\Omega(n^4)$ ordered rectangles of multiplicity at least a constant times its rank in the corresponding source edge mark's support. Here support is $\{U\ne0\}$ or $\{V\ne0\}$, as appropriate.

Thus if there is no common rank for any pair, every prescription missing at least one of the six slots has asymptotically uniform frequency. With all six prescribed the only possible correction is the prescribed product times the full signed mean, divided by $64$. If in addition (2) is excluded, the conclusion of uniform crosses (2) holds for the entire law, with any fixed number of independent edges, arbitrary separate edge weights, and one arbitrary joint label weight. Indeed expand indicators. For any nonempty monomial freeze all edges except two sharing a cross in the monomial. Every remaining weight has the required form, and a failure on average supplies a contrary sequence of frozen choices. This also proves uniformity when every pair uses a proper subset and the first exclusion holds alone. The tests may vary with the entire label tuple by a finite split. In particular typical label tuples have the asserted conditional counts in the full denominator with $L^1$ error tending to zero, by choosing the joint label weight to be the sign of the error.

For example, the sufficient exclusions allow three distinct isolated concentration scales growing as $n^{a+o(1)}, n^{b+o(1)}, n^{c+o(1)}$ with $0<a<b<c$ and $a+b<c$, provided all ranks of nonnegligible $\sqrt r\,\lambda_r$ in range lie at their respective scales. This is a comparison of hypotheses. No claim is made that such spectra are realized in the half regime. There is no assumption on a vanishing centre count or $K(S)$.

## 2. A one-slot fact, including a fixed band

A band with start rank $r=2^i$ consists of indices $r\le j<2r$ in a fixed singular decomposition, in the original entry units. A union of bands of a sign has row and column probability $L^2$ norms at most one. This follows by orthogonal projection on the other axis. The normalized operator norm of a single band is at most $1/\sqrt r$.

For a signed cross in (1), allow all other slots to be arbitrary bounded functions of the same two arguments as before. Consider the mean with the tested sign replaced by any union of its bands. The following consequences of uniform crosses §2 will be used.

1. If the maximum individual squared entry $L^2$ norm among those bands tends to zero, the mean tends to zero.
2. If the mean with one band stays bounded away from zero in absolute value, its start rank is $O(1+n\nu)$, with the rectangle assertion of §1 on the source support.

For $A,B,D$ take $e$ as source, and for $C$ exchange the edges in the row for $D$. Here are the three factorizations. A row gives the vertex frozen at the other edge, the independent test, and the factors in the position, first mask and second mask. Include the source weight in the position and the target weight and valid domain in a mask. Factors absent from the monomial are set to one.
$$
\begin{array}{c|c|c|c|c|c}
 \text{slot}&\text{frozen}&\text{test}&\text{position}&
                  \text{first mask}&\text{second mask}\\\hline
 A & z & s,\ x=T_s z & D & BC & wJL\\
 B & x & s,\ z=P_s x & C & AD & wJL\\
 D & s & z,\ x=T_s z & AB & C & wJL
\end{array}                                                       \tag{3}
$$
In each case this is a trilinear test on a source edge and one independent vertex. In the first row $BC$ uses $t,s$ and $wJL$ uses $b,s$, in the second $AD$ uses $p,s$ and $wJL$ uses $b,s$, and in the third $C$ uses $t,z$ and $wJL$ uses $b,z$. The $T_s,P_s$ are the partial inverse and forward maps at label $s$.

For the first consequence, a failure would give a failing frozen choice. Apply [matching scales (7)](../matching-scales.md) to the retained bands of the tested sign and the other two matrices. This gives many original columns with a large norm in some retained band. The quantile argument in matching scales §3 on the full sign, using angular spread (9) there, forces one of these retained bands to have positive squared norm on a subsequence, exactly as in [centre bands (5)](../centre-bands.md). For the second consequence take the fixed band as entry matrix in the clipping and two Cauchy estimates of [escaping bands §7](escaping-bands.md). The other two factors and position weights are bounded. The four source support indicators survive the estimates, and $m_\lambda\gg r$ on positive rectangle mass gives $r=O(n\nu)$ with the full table count. This argument uses the norm bound $1/\sqrt r$ for the band that actually contributes. No new band is selected for this bound.

## 3. Proper monomials

If exactly one of $C,D$ occurs, fix $b,s$ and use the small cut norm of $g$ on the two matching variables. Every other factor separates. If neither occurs, sum out one edge at fixed $b,s$, keeping a side with at least one incident sign as the source. A single incident sign has vanishing mean by cut after freezing its source label. With two, the pair case of uniform crosses §2 forces a common rank for $f,h$.

Suppose both $C,D$ occur. At least one of the pairs $A,B$ or $J,L$ is incomplete. Exchange the edges if necessary to make $A,B$ incomplete. If both are absent, fix $z,b$. Use $t,s$ as variables, $p=T_b t,x=T_s z$. The factor $C=g(T_s z,t)$ then faces separate weights, including $D$ which now depends only on $t$. Cut suffices. If $A$ alone of the two is present use the first row of (3). Its first mask is just $C=g(T_s z,t)$, so uniform crosses §2 in the pair case supplies a common rank for $f,g$. The reindexing is injective and the target weight belongs in the second mask. For $B$ alone the second row gives the same conclusion for $h,g$. This exhausts the proper subsets.

## 4. Localizing four slots on one count

Keep $J,L$ and the three weights bounded by one. Allow $A,B,C,D$ to be any matrices on the indicated axes with all row and column probability norms at most one. These include the signs themselves, individual bands, and arbitrary unions of bands. Clipping any one of these four at $\pm a$ changes the mean by at most $1/a$, even if the remaining three are unbounded.

Indeed fix the second edge $(x,s,z)$. Drop the bounded weights, retain absolute values and use the injective projection of the first edge onto $(p,t)$. This gives the bound
$$
     \left(\mathbb E_p |A(p,s)D(p,z)|\right)
     \left(\mathbb E_t |B(s,t)C(x,t)|\right).                    \tag{4}
$$
In the group containing the clipped slot take its absolute clipping error in place of its absolute value. The other group costs at most one by Cauchy. Average over the second edge, which projects injectively onto both $(s,z)$ and $(s,x)$. Drop the domain there. The remaining partner of the clipped slot now has absolute mean at most one at each first-edge coordinate. The mean absolute clipping error is at most $1/a$ by the entry second moment. With the full absolute value in place of the clipping error the very same proof bounds the original mean by the entry $L^1$ norm of any of the four factors separately. The argument also allows any bounded extra restrictions already in the three weights.

Now assume the full monomial has a nonvanishing absolute mean. Localize $A,B,C,D$ one after another, passing to further subsequences. At any stage the other three factors have the norm bounds used in (4). A union of bands of the new slot with maximum individual squared norm tending to zero contributes $o(1)$. Indeed first clip the other factors at any fixed $a$, use §2 on this union, then let $a$ grow. If the maximum individual absolute **contribution** were $\gamma=o(1)$, discard the bands of energy above $\sqrt\gamma+1/n$. Their combined contribution is at most $\gamma/(\sqrt\gamma+1/n)=o(1)$ by linearity in this slot. The remaining union has negligible maximum band energy and has just been treated. This contradicts the retained positive absolute contribution. Hence one single band can be fixed with the count still bounded away from zero in absolute value. This selection is for the original unbounded factors and has no dependence on choosing a large enough clipping level beforehand.

At the end write $a,b_0,c,d$ for the four start ranks of $A,B,C,D$. Each corresponding band has entry $L^1$ norm bounded below, hence bounded positive squared energy, by (4). The rank bound gives $\sqrt a\,\lambda_a(f)\gg1$, and similarly for the other three. All four ranks diverge because of the shadow cuts. To bound any one from above, now clip the other three at a sufficiently large fixed level, keeping a positive absolute contribution. Apply the second consequence in §2. Thus all four ranks are $O(1+n\nu)$.

## 5. Comparing the selected ranks

At fixed $b,s$ use $p,x$ as the two matching variables. Clip $A,B$ at a large fixed level. Other than $C,D$ all factors separate on the two variables and are bounded. The two reindexed matrices $C,D$ have normalized entry $L^2$ norm at most one, rank at most $c,d$, and operator norm at most $1/\sqrt c,1/\sqrt d$, respectively. Applying the rank times operator estimate in both orders shows that the absolute mean is bounded by a fixed multiple of
$\min(\sqrt{c/d},\sqrt{d/c})$. Therefore $c\asymp d$.

We record the precise trilinear estimate for the three remaining comparisons. Use an edge $(y_1,y_2,y_3)$, independent test $v$, and factors $P(y_1,v), Q(y_2,v), T(y_3,v)$ with a bounded edge weight of absolute bound $M$. If $|T|\le M$ as well, then the absolute mean is at most
$$
              M^2\,\lambda_1(P)\sqrt{\operatorname{rank} Q}\,
                          \|Q\|_2 .                               \tag{5}
$$
Freeze $y_3$, reindex $Q$ along the partial matching, apply the weights on rows and columns, and test against $P$ by nuclear norm duality. Here $\|Q\|_2$ is the probability norm of its entries. If the whole expression depends on another frozen variable we can use this estimate in mean, bounding the mean square of that norm.

* For $A$ freeze $z$ as in (3). Clip $D$ at a sufficiently large fixed level. Use $P=A$ and $Q(t,s)=B(s,t)C(T_s z,t)$ on its domain. The rank of $Q$ is at most $b_0c$ by the pointwise product decomposition. Its squared entry norm averaged over $z$ is at most one, since $z\mapsto T_s z$ is injective at fixed $s$ and the average of $C(x,t)^2$ over $x$ is at most one. Thus $a=O(b_0 c)$.
* For $B$ freeze $x$, clip $C$ and use $Q(p,s)=A(p,s)D(p,P_s x)$ with rank at most $ad$. The same mean norm bound uses $x\mapsto P_s x$. Hence $b_0=O(ad)$.
* For $C$ freeze $b$ and use $t$ as the test on the source $(x,s,z)$. Clip $D$. Now $P=C$ and $Q(s,t)=A(T_b t,s) B(s,t)$ has rank at most $ab_0$. The domain $T_b t$ is built into $Q$ by zero padding. The factors $J,L$ are source weights, $D(T_b t,z)$ is on $z,t$, and $w(b,s),V(e')$ are source weights. The edge weight $U(e)$ depends only on $t$ at this frozen $b$. Average the squared norm over $b$ using injectivity $b\mapsto T_b t$. This gives $c=O(ab_0)$.

In the last bullet the estimate $C$ uses $t$ as an independent test and the **second** edge as source. Using the first edge as source instead would place the desired product on the position, where its rank would yield no gain. Each bullet uses a separate clipping of the same four-band contribution and does not change the selected ranks. Taking $(r_f,r_h,r_g)=(a,b_0,c)$ proves (2).

## 6. Consequences inside the two edge supports

Apply [activated bands §§5–9](activated-bands.md) after §4. In (3) the other slots have been clipped at a fixed level and the single selected band contributes on some frozen value. We can retain the original source support even if the bounded position factor vanishes on part of it. The band is reindexed at most by restriction of the test domain, which is included in a bounded mask. Thus we get the three additional marked positions and either value of the fourth host condition, in each orientation, on $\{U\ne0\}$ at scale $\max(a,b_0,d)$ and on $\{V\ne0\}$ at scale $c\asymp d$. At these scales in the respective supports we also get the local alternatives for unsigned reversals and double holes of activated bands §8. One can repeat the entire proof with supports exchanged, but the new choices of ranks then need not coincide. No claim is made of a common rectangle supported on both marks.


## 7. Finite checks

[DATA] [Integer checks](check_cross_scales.py), seed 1157354, split the 62 proper nonempty monomials into 32 with one of $C,D$, 15 with neither and 15 with both. On 18 partial or complete tables of orders 4, 8 and 16, integer Walsh factors gave 297,443 edge pairs, 144 clipping checks (37 nonzero costs), 504 explicit separable product expansions after zero padding, and 54 squared mean bounds. These checks cover the bookkeeping of §§3–5. The singular selection and asymptotic statements are hand proofs.

