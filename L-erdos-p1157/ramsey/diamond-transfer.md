# Sign products on common rows and common symbols

[PROOF, provisional] This continues [diamond links §§1–2](diamond-links.md) and [centre split §5](../centre-split.md) in the subcubic half regime. Sections 1–5 use $N=o(n^3)$. Sections 6–7 require the quadratic refinement. The two centre statistics $K_+,K_-$ refer to the fixed output part $Y$. Put $K_{\min}=\min(K_+,K_-)$. This is a sufficient test for positive mass at both centre signs, without a claim about a strict half gap.

**Update.** [Diamond endpoints](diamond-endpoints.md) proves the strict second-moment bound of §7 for either sign already at $N=o(n^3)$, with explicit constants. The centre-free rectangle exclusion in §6 retains its quadratic hypothesis.

## 1. Statement

In a partial Latin square $E\subset X\times Y\times Z$, all parts of size $n$, label $b\in Y$ induces a bijection $P_b:A_b\to B_b$ with inverse $T_b$. Write $g=2G-1$ on $X\times Z$, where $G$ is the indicator of the projected pairs. Define two matrices for each $b$,
$$
        U_b(i,k)=g(i,P_b k),\qquad V_b(t,u)=g(T_b t,u)
$$
on the row and symbol domains $A_b,B_b$ respectively. On the domain itself $V_b(P_b i,P_b k)=U_b(i,k)$. Both are skew tournament signs off the diagonal apart from $o(n^3)$ entries across all labels by the half-regime flip.

Let $H$ have $h$ vertices and an odd number $e$ of edges, each vertex of even degree. Take a fixed orientation of the edges, with no loops. Write
$$
 R_b(\mathbf i)=1_{\{\mathbf i\in A_b^h\}}
           \prod_{(v,w)\in H} U_b(i_v,i_w),\qquad
 C_b(\mathbf t)=1_{\{\mathbf t\in B_b^h\}}
           \prod_{(v,w)\in H} V_b(t_v,t_w),
$$
extending by zero. Averages are uniform, over the whole part including absent entries. For any real weights $|w_b|\le1$,
$$
 \boxed{\quad
   \mathbb E_{\mathbf i}\left(\mathbb E_b w_b R_b(\mathbf i)\right)^2+
   \mathbb E_{\mathbf t}\left(\mathbb E_b w_b C_b(\mathbf t)\right)^2
                  \le 8e K_{\min}+o_H(1).
       \quad}                                                     \tag{1}
$$
In particular, for a triangle take $e=3$ and the constant is 24. If either centre sign tends to zero, then for any positive-density subset of matching labels, for almost every triple of rows the two cyclic products have asymptotically equal counts among its common labels in the subset. The same holds for triples of symbols. The exceptional tuples may depend on the subset. Indeed the count of common labels in that subset is its size times $1/8+o(1)$ in normalized mean absolute error, by cut discrepancy of the shadow and the two moments of a star (or $K_{3,2}$ with the two labels restricted). More generally use $2^{-h}$ for $h$ vertices.

## 2. The bijection on an overlay

Take two labels $b,s$. On the common rows $I=A_b\cap A_s$ keep only rows $i$ where **exactly one** of $P_b i,P_s i$ is in the common symbols $J=B_b\cap B_s$. Map $i$ to this one, denoting it by $M(i)$ and writing $\varepsilon_i=1$ for the $b$ choice, $-1$ for the $s$ choice. Dually retain only symbols $t\in J$ where exactly one of $T_b t,T_s t$ is in $I$. Keep an assignment only when both endpoint tests succeed. This gives a partial bijection between $I,J$ missing $o(n^3)$ points in total over $b,s$. Indeed these are precisely the two angle flips at a row or symbol. Each failed endpoint spoils at most two other incidences. The case $b=s$ costs $O(n^2)$ points.

For a pair of kept rows write
$$
     B=U_b(i,k),\quad A=U_s(i,k),\qquad
     B'=V_b(M(i),M(k)),\quad A'=V_s(M(i),M(k)).
$$
The following table holds outside the errors specified below.
$$
\begin{array}{c|c}
  (\varepsilon_i,\varepsilon_k)&(B',A')\\ \hline
  (+,+)&(B,-A)\\
  (-,-)&(-B,A)\\
  (+,-),(-,+)&(A,B)
\end{array}                                                       \tag{2}
$$

For $(+,+)$, $B'=B$ directly. At the $s$-matching the two pairs are arcs $i\to T_s P_b i$ and $k\to T_s P_b k$ of colour $b$, so equation (7) of centre split gives $A'=-A$. Interchange $b,s$ for $(-,-)$. For $(+,-)$ we have $B'=g(i,P_s k)=A$ and $A'=-g(k,P_b i)=B$ by skew first at $s$ and then at $b$. For $(-,+)$ exchange the two labels or the two rows.

Every discarded arc, exception to skew, or collision of the two arcs at the common matching has only $O(n)$ extensions when the offending angle is fixed. For mixed signs, for example, fixing $s,T_sP_b i,k$ leaves at most $n$ choices of $b$ and determines $i$ given $b$. These errors contribute $o(n^4)$ ordered pairs overall. In the first line the number failing the additional diamond test is at most $2K_{\min}n^4+o(n^4)$ by centre split (8), using ordered arcs. In the second line the same records may be used again with the two labels interchanged. Thus (2) fails on at most $4K_{\min} n^4+o(n^4)$ choices of $b,s,i,k$. This accounts explicitly for both uses of each matching.

In particular
$$
 V_b(M(i),M(k))V_s(M(i),M(k))
       =-\varepsilon_i\varepsilon_k U_b(i,k)U_s(i,k).               \tag{3}
$$
Apply (3) on each edge. Every switch occurs an even number of times, so the two products on $H$ are opposite. For each fixed $b,s$ the change of variables from common rows to common symbols has no multiplicities. Lost vertices contribute $o(n^{h+2})$ in total, and failed edge tests have at most $e n^{h-2}$ extensions each. Multiply by $w_b w_s$, sum, charge two per failure and divide by $n^{h+2}$. The two terms are the two squares in (1). Both use the same label weights. Choosing unrelated weights after changing variables would not give the argument.

## 3. Restriction, correlations, and reversal of switching classes

For a fixed $H$, substitute the weights $w_b=R_b(\mathbf j)$ and average over $\mathbf j$. The result, after dropping the symbol term, is
$$
  \mathbb E_{b,s}\left(\mathbb E_{\mathbf i}
                  R_b(\mathbf i)R_s(\mathbf i)\right)^2
               \le 8e K_{\min}+o_H(1).                            \tag{4}
$$
Use weights $C_b(\mathbf u)$ to obtain the dual. In particular for typical pairs of labels in the vanishing case the two tournaments have row-product kernel $U_b U_s$ on their common domain with signed $H$ density tending to zero. This applies to every fixed odd cycle, as well as disconnected graphs of odd total size and even degrees. The error in (1) is uniform in the weights, so any other factor depending only on the matching label and an **independently sampled** auxiliary tuple can also be used and then averaged.

Here is an equivalent description of the simultaneous qualitative restrictions in (1) on one part. Fix $h$ and a positive-density set of labels. For a typical $h$-tuple of rows take a uniform common label in the set and record its tournament on these rows. Ignore the negligible non-skew and diagonal cases. Switch signs by independent fair vertex signs, multiplying each edge sign by the two endpoint signs. The resulting law has total variation distance $o(1)$ from its global sign reversal, in tuple mean. To see it, expand the probabilities in the finitely many monomials of the upper-triangular signs. A monomial with a vertex of odd degree vanishes by the switches, and a monomial of even size does not change under reversal. Every remaining coefficient has mean absolute value $o(1)$ by (1) and the concentration of the common domain size. Conversely the assertion for all fixed sizes and positive-density label sets forces the row conclusion at vanishing error by testing the same monomials. Bounded signed weights follow by level sets. No claim of independent orientations or full uniformity is made.

## 4. A cut bound on both input biases

Write
$$
   d^X_{ik}=\frac2n\sum_{b\in Y_i} f(k,b)g(k,P_b i),
       \qquad Y_i=\{b:i\in A_b\}.
$$
Use $d^Z$ with the inputs interchanged and $d^Y$ as in [centre split §6](../centre-split.md). Write $e_L=\mathbb E(d^L)^2$ for the square mean in each part $L$. These are the overlay biases, and $d^X_{ik}$ is also the finite version of $m_i(k)$ in [arm symmetry](../arm-symmetry.md). The degree and cut bounds give
$$
      d^X_{ik}=-4\mathbb E_b 1_{\{i,k\in A_b\}} U_b(i,k)
                      +o_{L^1(i,k)}(1).                          \tag{5}
$$
Indeed expand $f=2F-1$. The row sum of $g(k,\cdot)$ on $\{P_b i:b\in Y_i\}$ costs $o(n)$ in mean by cut discrepancy, and the skew at $b$ gives the sign. Thus $|d^X|\le1$ up to vanishing mean excess.

Suppose $K_{\min}=o(1)$. For any fixed $h$ and a typical $h$-tuple $i_1,\ldots,i_h$, there is a distribution on bipartitions of $[h]$ with
$$
       |d^X_{i_v i_w}|\le\Pr(v,w\text{ separated})+o(1)
                          \qquad (v\ne w).                        \tag{6}
$$
In particular for **any** nonnegative edge weights of total one on this tuple, the weighted sum of the absolute biases is bounded by the maximum cut weight plus $o(1)$. The weights can be chosen after the tuple is known.

To check the conditional means, averaging $U_b(i_v,i_w)$ over common labels of the whole tuple gives $-d^X_{i_v i_w}+o(1)$. Start with (5), and for each extra row multiply the summand by $1_{\{i_j\in A_b\}}$. The change from one half of the preceding average is negligible in absolute mean by the cut estimate on $F$, freezing all earlier rows and using their bounded signed summand as a label test. The denominator concentrates at $2^{-h}$. This argument works also within any fixed positive-density label marks if the right side is defined using the **marked** pair mean.

Use the last paragraph of §3 on the finite switching-class quotient. Couple two samples $T,T'$ of the original tournament on this tuple with the same marginal so that, except with probability $o(1)$,
$T'_{vw}=-r_v r_w T_{vw}$ for suitable signs $r_v$. Indeed match the mass of each class to its reversed class, then draw from the conditional original laws in those classes. Taking half the sum of the two signs gives (6) with the partition by $r$. This conclusion does not require the two labels of the coupling to be independent.

For example $|d^X_{ij}|+|d^X_{jk}|+|d^X_{ki}|\le2+o(1)$ on typical triples. Taking all edges of a large fixed tuple with equal weight, averaging and then sending $h$ to infinity gives
$$
  \boxed{\quad e_X\le\mathbb E|d^X|+o(1)\le1/2+o(1),\qquad
               e_Z\le\mathbb E|d^Z|+o(1)\le1/2+o(1).\quad}        \tag{7}
$$
Indeed a cut of $K_h$ has at most $\lfloor h^2/4\rfloor$ edges. One can restrict the average to pairs within any vertex set of fixed positive density by sampling the tuple there. No counterpart for $e_Y$ alone follows from (6).

## 5. A joint inequality and the mixed pairs

For $b,s$ let $I$ and $J$ have their original common-domain meanings. On the retained part of $I$ write $Y_{ik}=U_b(i,k)U_s(i,k)$. This local sign is unrelated to the name of the label part. Let $D_{\rm mix}$ be the number of ordered $b,s,i,k$ with both rows retained, $\varepsilon_i\ne\varepsilon_k$ and $Y_{ik}=-1$, divided by $n^4$. Then without assuming $K_{\min}$ small,
$$
        \boxed{\quad |e_X+e_Z+e_Y-1+64D_{\rm mix}|
                             \le128K_{\min}+o(1).\quad}           \tag{8}
$$

To see this, (5) squared gives $e_X=16 n^{-4}\sum_{bs}\sum_{i,k\in I}Y_{ik}+o(1)$ and the dual uses the product of $V$ signs over $J$. Align the sums by §2. By (3) they cancel on equal types and give $2Y_{ik}$ on opposite types up to $32\cdot4K_{\min}+o(1)$ absolute error after normalization. The number of mixed ordered pairs at $b,s$ is $(|I_{\rm kept}|^2-(\sum_i\varepsilon_i)^2)/2$. The common domain has size $n/4+o_{L^1}(n)$ and $\sum_i\varepsilon_i=n d^Y_{bs}/4+o_{L^1}(n)$ by the central-edge formula of centre split §6: the two type counts are $(1\pm d^Y_{bs})n/8+o_{L^1}(n)$. This gives the term $1-e_Y$ if all mixed signs were positive, and $-64 D_{\rm mix}$ is the loss.

**Correction.** [Six signs §§1–3](six-signs.md) show that the three square means already sum to at most one up to vanishing error without a centre assumption. A proposed test using their sum alone exceeding one is therefore vacuous. The quantity inside the absolute value in (8) equals the mean product of all six cross signs up to vanishing error. A fixed deviation in either direction still forces both centre bits and in fact does so for all three choices of output.

## 6. Excluding a rectangle of near-unit absolute bias

Assume now $N=O(n^2)$. In the half regime, even **without** an assumption on either centre bit, there cannot exist sets $A,B\subset X$, both of size at least $\delta n$ for fixed $\delta>0$, with
$$
                  \mathbb E_{i\in A,j\in B}|d^X_{ij}|=1-o(1).      \tag{9}
$$
This uses the approximate binary-label criterion of [the other thread §§1–4,7](../binary-labels.md), in particular the version requiring separation in one part only. That criterion uses density Hales–Jewett as stated there. The conclusion applies in all part orders.

Suppose (9) holds. Label $i\in A$, $b\in Y$ and $t\in Z$ by the respective sign vectors
$$
             D_i(j)=\operatorname{sign}d^X_{ij},\qquad f(j,b),
                        \qquad g(j,t),\qquad j\in B
$$
in the exponent-two group under coordinatewise multiplication, with normalized Hamming distance. Use either sign at a zero. Averaged over the actual edges $(i,b,t)$ with $i\in A$ and $j\in B$, the mismatch between $D_i(j)$ and $f(j,b)g(j,t)$ tends to zero by definition and degree concentration at $i$. Delete $o(n^2)$ edges to make the Hamming error $o(1)$ uniformly, leaving at least $\delta n^2/3$ edges eventually.

It remains to separate some positive-density portion of the labels in $Y$ **on $B$ alone**. For different $b,b'$ let $e(b,b')$ count common input symbols $t$ at which both opposite pairs are occupied, that is, $F(T_b t,b')F(T_{b'} t,b)=1$. By linearity their sum is $O(N)$: the two edges at $t$ and the two completing edges are distinct, use at most seven points and recover the original record up to a bounded choice. Trim labels with total conflict degree above $Ln$ for a sufficiently large fixed $L=L(\delta,\sup N/n^2)$, and those with $|A_b\cap B|<\delta n/3$. The latter are $o(n)$ by the cut estimate on $F$. Thus at least $\delta n^2/6$ edges remain.

Put $J_b=P_b(A_b\cap B)$. In a ball of Hamming radius $\eta=\delta^2/1000$ in the restricted label space, any two labels disagree on at most $2\eta n$ points of $B$. Therefore
$$
                     |J_b\cap J_{b'}|\le e(b,b')+4\eta n.
$$
Indeed for a common symbol each missing cross uses a disagreement row and each such row is used at most once in either orientation. A greedy sublist with every $e(b,b')\le\eta n$ retains at least a $1/(1+L/\eta)$ fraction by the trimming. If its size is $k$, the mean of $|J_b\cap J_{b'}|/n$ with two independent choices is at least $\delta^2/9$ by Cauchy–Schwarz and at most $1/k+5\eta$. Thus every ball has bounded occupancy. Colour the remaining labels with boundedly many colours separating vectors within distance $\eta$, and keep a densest colour. This preserves a positive constant times $n^2$ edges.

We now have a dense partial Latin square with a uniform approximate binary law and one part separated. The cited criterion gives $\Omega(n^3)$ intercalates, each a four-edge set on six points with bounded multiplicity, a contradiction. This reasoning requires a fixed positive-density *common coordinate set* $B$. A positive measure of individually saturated pairs need not provide such a set.

## 7. A strict square-mean bound at quadratic count

For each fixed bound on $N/n^2$, if $K_{\min}=o(1)$, then
$$
                       \limsup e_X<1/2,\qquad \limsup e_Z<1/2.    \tag{10}
$$
There is a gap depending only on the count bound by diagonal selection. We do not obtain its value.

Suppose $e_X\to1/2$ on a subsequence. By (7), the symmetrized absolute biases $a_{ij}$, clipped at one, satisfy $\mathbb E a_{ij}(1-a_{ij})=o(1)$ and have mean $1/2+o(1)$. The changes cost $o(1)$ by (5) and skew. On unordered distinct vertex pairs form a graph with $a_{ij}>3/4$. Its indicator is $o(1)$ away from $a$ in mean absolute error. It has $n^2/4+o(n^2)$ edges and $o(n^3)$ triangles by the triple inequality of §4.

For completeness let $D_i$ now be its degrees. Summing $D_i+D_j\le n+|\Gamma(i)\cap\Gamma(j)|$ over edges shows $\sum_i D_i^2\le n^3/4+o(n^3)$. Therefore almost all degrees are $n/2+o(n)$. Pick such a vertex lying in $o(n^2)$ triangles. Its neighbourhood $A$ has $o(n^2)$ internal edges, and degree sum $n^2/4+o(n^2)$. With $B$ the complement, all but $o(n^2)$ pairs across $A,B$ are edges. This contradicts §6. The proof for $Z$ is identical.

These are restrictions under the stated count and vanishing hypotheses. In particular very small biases are still permitted by (7)–(10).

## 8. Finite checks and scope

[DATA] [check_diamond_transfer.py](check_diamond_transfer.py) ran on all six permutations of the eleven companion boards and sixty seeded partial addition tables. The run covered 126 boards, 8,884 ordered overlays, 60,620 ordered pairs of retained rows, 26,320 mixed pairs, 222 marked square identities and 16,928 pairs of switching-related sign samples. In the order-eight model all distinct-label assignments were complete and (2) held on all distinct retained rows. On arbitrary boards count $B$ failures of (3) on ordered retained pairs including the diagonal, and $L=|I|+|J|-2|\mathrm{dom}(M)|$. For each label pair the two raw product sums together differ from $2\#\mathrm{mixed}-4\#\mathrm{mixed\ negative}$ on the retained sets by at most $2B$. The absolute sum for the two full signed cycle counts at length $h$ is at most $hLn^{h-1}+2hBn^{h-2}$. The script checks the unnormalized identities and bounds before passing to any asymptotic estimates. In particular it charges $b=s$ and repeated rows. It does not show convergence of either centre statistic.

For comparison, [occupied diagonal §8](../occupied-diagonal.md) already excludes endpoint atoms of the typical product limit in the **occupied** vanishing case at quadratic count. In that case this gives more local information than the exclusion in §6. The proof in §6 does not use a vanishing hypothesis at all and (10) also deals with the **missing** vanishing case. The power of $n$ in the packing step is important. At a merely subcubic count one would only get a sublinear ball occupancy, insufficient for a positive-density separated subfamily by colouring.
