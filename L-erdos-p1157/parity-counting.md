# (H) is equivalent to one-sided counting at a single density

[PROOF, local draft] This concerns **full Latin squares** unless explicitly stated otherwise. The equivalence includes a signed parity test, an upper test, and a lower test. The tests on marked sets are at *one* prescribed density, which can for example be one half. They require agreement with the random-density benchmark to vanishing additive error on the cubic scale. They are stronger than positive-density supersaturation.

## 1. Statement

Let $L_n:X\times Y\to Z$ be a sequence of full Latin squares of orders tending to infinity. Use $Z$ as the pivot orientation and $X,Y$ as row and column coordinates. An ordered nontrivial box is a grid rectangle with coincident antidiagonal letters. For a real array $f$ let
$$
Q_Z(f)=n^{-3}\sum_{\text{ordered nontrivial }Z\text{-boxes}}\prod_{\text{four cells }e} f(e).
$$
The total mass $Q_Z(1)$ is $1-1/n$. The $n^2$ trivial boxes, if included, change all bounded statistics here by $O(1/n)$. A mark $S$ of density parameter $\alpha$ is **uniform in a projection** if the normalized cut norm of $1_S-\alpha$ in that projection tends to zero. A colouring or a mark is transferred to each pair of parts using the unique edge determined by the pair. A sign is called uniform if it has cut norm tending to zero. For bounded real arrays, vanishing normalized cut norm is equivalent to vanishing normalized box norm by the two Cauchy–Schwarz bounds recalled in [centred returns](centred-returns.md).

**Theorem.** Fix any $0<\alpha<1$. The following properties are equivalent. All sequential quantifiers include passage to subsequences.

1. The host satisfies (H) in orientation $Z$, as in [one-step signs](one-step-signs.md).
2. Every mark uniform at $\alpha$ in the $XY$ projection satisfies $Q_Z(1_S)\ge\alpha^4-o(1)$.
3. The lower bound in 2 holds for marks uniform at $\alpha$ in all three projections.
4. Every mark uniform at $\alpha$ in all three projections satisfies $Q_Z(1_S)\le\alpha^4+o(1)$.
5. Every sign $\varepsilon$ uniform in all three projections satisfies $Q_Z(\varepsilon)\ge-o(1)$.
6. Every such sign satisfies $Q_Z(\varepsilon)\le o(1)$.

In 3–6 it suffices to test marks with exactly $\lfloor\alpha n^2\rfloor$ cells or signs with total sum of absolute value at most one, respectively. If (H) fails, there is a subsequence with a fixed positive deficit and on that **same** subsequence a fixed positive excess, using two different uniform marks. In particular at one half the lower benchmark is $1/16$, and one is allowed to demand cut uniformity in all three projections. Section 7 gives the version for the sum of orientations and for actual unordered four-edge configurations.

## 2. Forward implications

Put $R=1_S$ and $z=R-\alpha$ on $XY$. Under (H) the diagonal-slot estimate (C) of [one-part counting](one-part-counting.md) follows by Cauchy–Schwarz. Replace both diagonal factors $R$ by $\alpha$ for $o(1)$ cost when $z$ is cut-small. With $d_S(s)=n^{-1}|S\cap M_s|$ the relative marked degree in the matching of $s$,
$$
Q_Z(R)=\alpha^2\mathbb E_s d_S(s)^2+o(1)\ge\alpha^4-o(1).
\tag{1}
$$
This uses only uniformity on $XY$. If also uniform on $XZ$ or $YZ$, testing the sign of the degree discrepancy in that projection gives $\mathbb E_s|d_S(s)-\alpha|=o(1)$, proving the upper bound. For sign tests the same diagonal estimate on just one slot gives $Q_Z(\varepsilon)=o(1)$. Clearly 2 implies 3.

## 3. From failure of (H) to a weighted correlation on matching arms

Assume (H) fails. By Theorem B of [one-step signs](one-step-signs.md), on a subsequence there are balanced cell signs $f$ with $\|f\|_\square=o(1)$ and
$$
\mathbb E_s b(f f_s)\ge\eta>0,
\quad f_s(i,j)=f(M_s^{-1}j,M_s i),\quad b(u)=\|u\|_\square^4 .
$$
Here $M_s i$ is the column of $s$ in row $i$. For a real unit-bounded array $K$, $b(K)$ is at most the maximum absolute bilinear average of $K$ against two signs. Indeed fix the second row and column in the four-corner product, and use the two adjacent factors as bounded single-vertex tests. Parametrize the free column by $M_s I$. We obtain signs $u_s(i),v_s(I)$ on the arms of each matching such that
$$
B=\mathbb E_{s,i,I} u_s(i)v_s(I)
           f(i,M_s I) f(I,M_s i)\ge\eta .
\tag{2}
$$
The signs can be chosen separately for every $s$, and one may flip a whole test to get the required sign. In particular this recovers the implication from the diagonal-slot condition (C) to (H). Only the same diagonal test on both slots was needed.

We shall turn (2) into an unweighted parity bias of either sign. An intercalate is a rectangle with **both** pairs of opposite symbols equal. Write $\iota$ for the mass of ordered nontrivial intercalates normalized by $n^3$ in the indicated orientation. This number is the same in all three orientations since each intercalate has four orderings in each orientation, two per choice of matched letter.

## 4. Few intercalates

Take independent fair bits $r_i,c_j$ on the rows and columns. Take independent fair signs $\tau_s$ on the symbols. Fix $0<\lambda\le1$ and a desired sign $\sigma=\pm1$. Define a random array $a$ on each cell $(i,j)$, $s=L_n(i,j)$, by the table
$$
\begin{array}{c|cc}
 & c_j=0&c_j=1\\ \hline
r_i=0 &\tau_s u_s(i)&\lambda f(i,j)\\
r_i=1 &\sigma\lambda f(i,j)&\tau_s v_s(i)
\end{array}.
\tag{3}
$$
Consider a nontrivial box whose two matched arms $(i,M_s i),(I,M_s I)$ have symbol $s$. If it is not an intercalate, its remaining two symbols are different from $s$ and from each other. Averaging over the $\tau$ signs therefore leaves precisely the following cases.

* All four cells are off the bit diagonal. Their absolute contribution is at most $\lambda^4$.
* The two matched cells are on the bit diagonal and the other two off it. This requires the matched bit pairs to be $00,11$ or $11,00$. Each assignment has probability $1/16$. Their contributions are respectively $\sigma\lambda^2$ times the two orderings of the summand in (2). Swapping the two arms preserves the box measure.

Thus
$$
\sigma\mathbb E Q_Z(a)\ \ge\
\lambda^2(\eta-\iota-1/n)/8-\lambda^4-\iota .
\tag{4}
$$
For example take $\lambda^2=\eta/32$ and consider $\iota<\eta^2/4096$. The right side has a positive lower bound depending only on $\eta$ for large $n$. The same lower bound up to the loss of another $\iota$ holds if intercalate terms are removed or reweighted by any factor in $[0,1]$.

With probability tending to one the array $a$ has vanishing normalized box norm on $XY$. The two off-bit-diagonal terms are rectangle restrictions of $f$ times bounded scalars. Each has box norm at most $\|f\|_\square$ by contraction of row and column projections in the Schatten four norm. For the other part of $a$, condition on the bits. A uniform grid rectangle has repeated symbols among the four positions with probability $O(1/n)$ by the Latin property, including the repeated-side cases. Indeed across a diagonal, fixing three of the four row and column choices determines the fourth for an equality. On the other rectangles the product of the $\tau$ signs has expectation zero. The expected fourth power of the box norm of this part is $O(1/n)$, proving the assertion by Markov and the triangle inequality.

Since $|\sigma Q_Z(a)|\le1$, we can choose outcomes with a fixed positive bias in the requested direction and box norm tending to zero. In fact (4) and the deterministic bound $\iota$ on all the intercalate terms allow the same choice for both the original and the reweighted count. We record the reweighting only for later use.

## 5. Many intercalates

Suppose now $\iota\ge\eta^2/4096$. For a positive bias use $a(i,j)=\tau_{L_n(i,j)}$ alone. The expectation of the product is one on intercalates and zero on other nontrivial boxes.

For a **negative** bias use the following real order-four orthogonal matrices. Let $A_0,A_1,A_2,A_3$ be left multiplication by the unit quaternions $1,\mathrm i,\mathrm j,\mathrm k$ in the orthonormal basis $1,\mathrm i,\mathrm j,\mathrm k$ of the quaternions over $\mathbb R$. These are signed permutation matrices with $A_p A_q^t$ skew-symmetric and squaring to $-I$ for $p\ne q$. Let $H$ be the four by four sign matrix with entries $(-1)^{x\cdot y}$ for $x,y\in\mathbb F_2^2$ in a fixed order. Put $B_p=A_p H$. Each is a sign matrix, and $B_p B_q^t=4 A_p A_q^t$.

Give each row an independent uniform index $R_i\in[4]$, each column an independent uniform index $C_j\in[4]$, and each symbol an independent uniform index $P_s\in\{0,1,2,3\}$. With the same kind of independent fair signs on symbols let
$$
a(i,j)=\tau_s (B_{P_s})_{R_i,C_j},\qquad s=L_n(i,j).
$$
For an intercalate with distinct symbols $s,t$, condition on their matrix indices $p,q$. Average over its independent endpoint indices. The four-factor mean is
$$
4^{-4}\sum_{a,b,c,d}
 (B_p)_{a c}(B_q)_{b c}(B_p)_{b d}(B_q)_{a d}
=4^{-4}\operatorname{tr}((B_p B_q^t)^2)
=\begin{cases}1/4&p=q,\\-1/4&p\ne q.\end{cases}
$$
Since $p,q$ agree with probability $1/4$, the mean is $-1/8$. Thus $\mathbb E Q_Z(a)=-\iota/8$. Every nonintercalate contributes zero in expectation over the $\tau$ signs. Multiplying the intercalate terms by any fixed positive factor would still give a fixed negative expectation. In both constructions the expected fourth box norm is $O(1/n)$ by the same repeated-symbol argument as in §4. Hence one can realize the requested bias with box norm tending to zero. This argument needs no structural assumption on the set of intercalates.

## 6. Other projections, signs and fixed-density marks

In either regime we have a deterministic $|a|\le1$ with $b(a)=o(1)$ and signed box bias bounded away from zero. The two regimes may alternate with $n$, since their positive constants have a common lower bound. Multiply by fresh independent fair row and column signs to obtain $a'(i,j)=r_i c_j a(i,j)$. The bias $Q_Z$ and the box norm on $XY$ are unchanged. In the $XZ$ projection the signs from the $Y$-coordinates are now random symbol signs, so the expected fourth box norm on $XZ$ is $O(1/n)$ by the Latin repeated-symbol argument. On $YZ$ use the random signs from $X$. All three projections therefore have vanishing box norm with probability tending to one, in the sense that their norms are at most a deterministic $o(1)$ on events of probability tending to one.

For signs, round each value of $a'$ independently to an actual sign with that expectation. The product at each nontrivial box has the prescribed expectation since its four cells are distinct. In each projection the new expected fourth box norm differs from the old by $O(1/n)$ since only repetitions matter. This gives a sign with the requested parity bias and all three projections cut-small, by boundedness and selection. Its total sum is $o(n^2)$, so flipping $o(n^2)$ entries suffices for exact balance. Each cell belongs to at most $4n$ ordered boxes per orientation, so the cost is $o(1)$ after normalization. This disproves both 5 and 6 on failure of (H).

For marks, let each cell independently be red with probability $\alpha+\gamma a'(i,j)$ given the signs, with $\gamma=\min(\alpha,1-\alpha)>0$. After averaging over the row and column signs as well,
$$
\mathbb E Q_Z(1_S)=\alpha^4 Q_Z(1)+\gamma^4 Q_Z(a).
\tag{5}
$$
Indeed any proper nonempty subset of the four corners has an odd row or column multiplicity. In each projection the expected fourth box norm of $1_S-\alpha$ tends to zero by the same independence calculation. We can therefore realize the indicated direction of the bias relative to $\alpha^4$ by a fixed amount while preserving all three cut bounds. Adjusting $o(n^2)$ marks gives the prescribed cardinality. This disproves 3 and 4 and finishes the equivalences.

## 7. Sum over orientations and unordered configurations

One may replace 3 and 4 by the analogous lower and upper tests for the sum of the three orientations, with benchmark $3\alpha^4$. Each test is then equivalent to **all three** (H) assumptions. One may also count unordered configurations of four distinct edges on at most seven vertices. If $N(S)$ counts them, either of the two one-sided tests with benchmark $\alpha^4 N(L_n)+o(n^3)$ is equivalent to the same three (H) assumptions, interpreting the additive $o(n^3)$ with the appropriate sign for upper and lower bounds.

Here are the multiplicity details. Each nonintercalate ordered box has one pair of disjoint edges and five intersecting pairs among the four edges. Its matched pair is the unique pair of degree-three vertices in the intersection graph. Thus it occurs in one orientation with two orderings. An intercalate occurs in every orientation with four orderings each. Either opposite pair can serve as the matched pair, in either order. Thus its total multiplicity is twelve. Every four-edge configuration in the tripartite linear system is of one of these forms, as in [mixed-lifts §10.3](mixed-lifts.md). Hence $n^{-3}N(S)$ is half the sum of the three ordered counts after giving intercalates weight $1/6$ in each count.

For the converse direction, suppose (H) fails in orientation $Z$. Use §§4–6. Proper nonempty subsets of **any** four-edge configuration have odd degree at some vertex of $X$ or $Y$: their $XY$ projections are at most three distinct edges of a simple bipartite graph. The product of all four row and column signs survives only for a four-cycle on $XY$. For a box in either other orientation this requires an intercalate. Consequently the expected excess for the sum of orientations, divided by $\gamma^4$, is the nonintercalate part of $Q_Z(a)$ plus **three** times its intercalate part. For the normalized unordered count the excess divided by $\gamma^4$ is half the nonintercalate part of $Q_Z(a)$ plus one quarter of its intercalate part. This amounts to reweighting the latter by $1/2$ before dividing the whole expression by two. The many-intercalate constructions work with either positive multiplier. In the few-intercalate case the lower bound (4) remains positive with the final $-\iota$ replaced by $-3\iota$, for the stated choices of constants. Select an outcome for the desired statistic as in §6.

For the forward direction, (1) applies to each orientation for marks uniform in all three projections. For unordered configurations one also has to control the intercalate correction separately. Under (H) in even one orientation, $\iota=o(1)$ by the random symbol sign test of §5 and the implication 1 to 5–6 (or the diagonal estimate directly on $XY$). Thus the correction is $o(1)$ for every subset. This proves the claimed forward implications.

## 8. Limits

At $\alpha=1/2$ the existence of a fixed deficit below $1/16$ in one orientation characterizes failure of (H). It need not drive the count to zero. Group tables can fail (H) and still have positive-density supersaturation. The proof of the equivalences for marks uses full hosts: arbitrary cell values, including the off-bit-diagonal test in (3), must be available as marks. For partial hosts [one-step signs](one-step-signs.md) still gives a characterization on the complete cell grid, and [return covariance](return-covariance.md) is a sufficient criterion for actual marked subsets.


## 9. Precisely what the sign test detects on partial hosts

**Update.** [Commuting overlap](commuting-overlap.md) gives a different obstruction using only transitions whose two endpoints are occupied. The auxiliary permutations can be chosen separately for a single anchor.

On a partial host let $F$ be the occupied cell indicator, and restrict $Q_Z$ to boxes whose four cells are present. A sign on actual edges is extended by zero to the missing cells in each projection. For these hosts the following three properties are equivalent, with the same subsequence convention.

* For real $|f|\le F$ with $\|f\|_\square=o(1)$ on $XY$, one has $L(f,f)=o(1)$ in the notation of [one-step signs](one-step-signs.md).
* All signs on actual edges that are cut-small in all three projections have $Q_Z(\varepsilon)\ge-o(1)$.
* All such signs have $Q_Z(\varepsilon)\le o(1)$.

Indeed for supported $f$ the product $f f_s$ is zero unless both diagonal cells are present. Testing it on the two matched arm signs and applying the box norm bound and Jensen gives $|Q_Z(f)|\le L(f,f)^{1/4}+1/n$. Conversely failure of the first property gives (2) of this note with $|f|\le F$, using zero outside matching domains. The contribution with any absent diagonal is already zero. Use (3) on the occupied cells only, setting the others to zero. In (4) only actual boxes are counted, so all terms and lower bounds remain valid. The many-intercalate signs work on the same restricted set. The repeated-symbol estimates hold for partially occupied rectangles by the same uniqueness argument. Round only on actual edges, using the row and column signs there. This proves both contrapositives. The sign witnesses may again be balanced on the occupied set by changing $o(n^2)$ entries.

In particular failure of the first property produces actual red sets $S$ with $1_S-\alpha F$ cut-small in every projection and a fixed deficit or a fixed excess relative to $\alpha^4 Q_Z(F)$, by (5) with the same restriction. The forward red-count comparison in §2 used constant diagonals on a full host and is not asserted here. For an almost box-free partial host the first property holds trivially since $\mathbb E_s b(f f_s)\le \mathbb E_{s,i,j}|f(i,j)f_s(i,j)|=o(1)$ on supported tests. In contrast unrestricted (H) **must fail** if this host has positive density. Missing cells in the test space therefore carry essential information for general BES.


## 10. Quantitative comparison in full hosts

Here are explicit powers, with absolute multiplicative constants suppressed. For a full host and $0\le t\le1$ let
$$
K(t)=\sup_{|f|\le1,\ b(f)\le t}\|W h_f\|_2^2
$$
using complex tests. Let $D_\alpha^\pm(d)$ be the maximum positive part of $\pm(Q_Z(1_S)-\alpha^4)$ over marks with exactly $\lfloor\alpha n^2\rfloor$ cells and normalized cut discrepancy at most $d$ in each projection. An empty maximum is taken as zero. For $b(f)$ of a complex test we use the off-diagonal conjugations. With $\gamma=\min(\alpha,1-\alpha)$ there are absolute positive constants $c,C$ such that
$$
\begin{aligned}
D_\alpha^\pm(d)&\le 2K(\min(4d,1))^{1/8}+C(d+n^{-1}),\\
D_\alpha^\pm\big(C(t^{1/4}+n^{-1/8})\big)
 &\ge c\gamma^4 K(t)^2-C n^{-1/8}.
\end{aligned}
\tag{6}
$$
In the first line use $b(1_S-\alpha)\le4d$ from the signed cut estimate and the diagonal bound $|N|^8/n^{24}\le \|W h_{1_S-\alpha}\|_2^2$. The remaining term in (1) costs $O(d+1/n)$ by the degree estimate. This proves the first line.

For the other direction the real reduction in [one-step signs §4](one-step-signs.md) gives a real test with box fourth power at most $t$ and squared image norm at least a constant times $K(t)$. Equations (8) and (3) there give a balanced sign $f$ with $b(f)\le t+C/n$ and $L(f,f)\ge c K(t)-C/n$. Use this lower bound, or zero if it is negative, as $\eta$ in (2). The arguments in §§4–5 give an expected bias in either desired direction of size at least $c\eta^2-C/n$. For the few-intercalate case this follows directly from (4) with $\lambda^2=\eta/32$, and for the other case from $\iota/8$. The zero bound is harmless by taking $a=0$. One may keep the full randomness of the construction through (5).

To verify the cut tolerances, in the $XY$ projection the off-bit-diagonal terms have total box norm at most $2(t+C/n)^{1/4}$, and the random symbol part has expected box fourth power $O(1/n)$. After the fresh row and column signs both remaining projections have expected box fourth power $O(1/n)$. The final independent mark rounding has centred noise of expected box fourth power $O(1/n)$ in each projection. In each of these finitely many estimates the random error exceeds $n^{-1/8}$ in box norm with probability $O(n^{-1/2})$. Additionally the total mass of $\gamma a'$ differs from zero by at most $n^{2-1/8}$ except with probability $O(n^{-7/4})$, by the second moment of the new row and column signs. The same second-moment bound holds for the sum of the rounding noise. Thus the loss in expected bias from the bad outcomes is $O(n^{-1/2})$, and on good outcomes at most $O(n^{2-1/8})$ entries need adjustment for exact cardinality. The normalized cut and count costs are both $O(n^{-1/8})$. Select a good outcome attaining at least the conditional expected bias and use the cut bound by the box norm. This proves (6).

For instance in a full host a positive fraction $\iota$ of ordered intercalates always permits asymptotically uniform marks at any fixed $\alpha$ with a deficit of at least $\gamma^4\iota/8-o(1)$ in the chosen orientation, directly by §5 without the bit split. This is a fixed deficit, not a vanishing-count assertion.

