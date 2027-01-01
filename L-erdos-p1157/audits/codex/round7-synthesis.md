# Round 7 • review of the tensor notes and the new local deductions

2027-01-01 CET. Checked against Ramsey 1208 and BES §12.836. Independent hand arguments and limited exact tests. No Lean compilation or referee review. The references to arithmetic geometry motivate the choices of observables. None of the arguments below needs an arithmetic theorem.

**Main findings.** The global polynomial obstruction in [the tensor note §4](../../../arithmetic-tensor-geometry/tensor-curve-1157.md) survives review. A coordinate-dependent fourth moment certifies at least $3/7$ on its example. In [the two-arm test](../../literature/round7/04-original-arms.md) the error coefficient can be reduced from $5/2$ to $2$ with a lower bound on the number of actual witnesses. A choice of the original packing can also avoid all short good cycles. For the common-row walk we obtain two linear bounds below. Neither an unconditioned four-slot comparison nor existence in a general dense Latin host follows.

## 1. Signed rank, global moments and a local replacement

### 1.1 Audit of the obstruction

Use [occupied crossings](../../crossing-rank-removal.md) on the same set of triples in all orientations, with independent signs indexed by actual pivots. For $B=\sum_s\epsilon_s A_s$ and $X$ a uniform squared eigenvalue, including sign randomness, the variational bound (7) is projection in $L^2$ onto the span of $X,\ldots,X^d$. In particular the Moore–Penrose convention is legitimate, since a polynomial of zero squared norm has zero mean. Rescaling $X$ by a positive constant leaves this subspace unchanged.

The confinement assertion needed here really is about both occupied crosses. In [three stars §§4–5](../../three-stars.md), distinct base cells at a fixed pivot force opposite colours. In one base cell, the pivot and both same-colour crosses determine the three free bits, including the bit not fixed by the pivot. Thus each transposition, including the two original arms that witness it, stays within a single additive piece. The pieces partition triples and may share pivots. For a piece of binary order $t\ge2$ the unsigned block modulo two is $J_X+J_Y+J_Z-3I$. Its square is $I$ since each $J_i^2=tJ_i$ and the six mixed terms cancel in pairs. Reduction modulo two applies to every signing.

For $Y=B_t^2/t$ the Gram matrix of $Y,\ldots,Y^d$ in expected normalized Hilbert–Schmidt inner product has bounded trace for fixed $d$ by pairing equal pivot signs. At level $i$ project onto Walsh characters of $2i$ different symbol signs. The coefficient on a block of symbol $z$ outside this set is $(2i)!t^{-i}$ times a translation, and vanishes on the other blocks. Lower powers have zero projection. Its squared norm summed over the characters is
$$
 \binom t{2i} ((2i)!)^2 t^{-2i}(1-2i/t)\longrightarrow (2i)! .
$$
This bounds each Gram–Schmidt residual from below and hence the least eigenvalue away from zero at fixed degree for large $t$.

For base order $a$, set $h=2^{3(a-1)}$, $N=4ah$, and adjoin on disjoint parts a binary square of order $q$, the largest power of two at most $N/a^{1/3}$. Its weight $w=q^2/(N^2/2+q^2)$ and $h/q$ are both of order $a^{-2/3}$. Witnesses cannot straddle the two components. Their total is $N^2(h-1)/8+q^2(q-1)/4=o((N+q)^3)$. For $X/q$ the moment matrix dominates $c_dw I$ and the mean vector is $O_d(w)$, proving the upper bound. In fact (7) has order $\Theta_d(w)$ for every fixed $d\ge1$. The first moment is at least $3w(1-1/q)$ and the second is $O(w+(h/q)^2)$, so degree one gives the matching order. Common pivot signs across pieces cause no issue for expected traces. This only rules out this particular single global polynomial criterion.

### 1.2 New bound with no supplied partition

Let $A_s$ be any finite family of symmetric zero-one partial permutations, and let $P_t$ be the spectral projector of $|B|$ on $(t,\infty)$, $t\ge0$. At coordinate $i$ put
$$
 d_i=\sum_s\|A_s e_i\|^2,\qquad
 m_i=\mathbb E\|B^2 e_i\|^2,\qquad
 a_{ij}=\sum_s(A_s)_{ij}.
$$
With zero terms for isolated coordinates,
$$
 \boxed{\quad \mathbb E\operatorname{rank}P_t
 \ \ge\ \sum_i\frac{(d_i-t^2)_+^2}{m_i}
 \ \ge\ \sum_{i:d_i>0}
 \frac{(d_i-t^2)_+^2}{d_i^2+2\sum_j a_{ij}d_j-2d_i} .\quad}        \tag{R}
$$
Indeed $\mathbb E\langle P_t e_i,B^2e_i\rangle\ge(d_i-t^2)_+$ by the spectral theorem. Apply Cauchy–Schwarz across signs and coordinates of the two vectors at **fixed** $i$, then sum $\mathbb E\|P_te_i\|^2$. For the denominator expand $B^2e_i$ in sign characters. The constant term is $d_i e_i$. For $s<u$ the coefficient is $(A_sA_u+A_uA_s)e_i$. Bound its squared norm by twice the sum of the two squared norms. The ordered sum including equal indices is $\sum_j a_{ij}d_j$, of which the equal indices contribute $d_i$. This proves (R) even with repeated operators. The estimate uses the original matrix throughout, with no rank summation over arbitrary compressions.

**Exact binary calculation.** At any cell in an additive binary piece of order $u\ge2$, put $d=3(u-1)$. Two different pivots of one orientation active at the cell act by commuting translations, and one that is inactive there stays inactive after the other move. For different orientations the two orders of application cannot have the same nonzero output. To see this, restore the deleted loops temporarily. A symbol move sends $(x,y,z)$ to $(y+s,x+s,z)$, and the other moves are its rotations. The product of two different orientations has linear part a three-cycle and translation of coordinate sum zero. Its cube is the identity. If the two orders agree at a cell, the product and its inverse agree there, so it fixes the cell. The two involutions must then send that cell to the same image, impossible for active moves fixing different coordinates. Consequently
$$
 m_i=d^2+(d^2-d)+3(u-1)(u-2)=7d^2/3-2d .
$$
The three terms are the constant coefficient, the two squared norms per unordered pair, and the cross terms of equal orientation. At $t=0$ the first bound of (R) gives $d/(7d/3-2)>3/7$ per cell, uniformly over both sizes. Even the degree-only bound gives $d/(3d-2)>1/3$. The full rank here follows separately by parity. Recovering a positive proportion of the rank this way on **all** dense hosts still needs information on cells with occupied moves. In particular a free table has none. A lower bound on mean rank does not reverse the deletion upper bound.

**Independent check.** I enumerated all two-step words from every binary cell and accumulated squared coefficients by endpoint and parity of pivot signs. The per-cell fourth moments at orders $2,4,8,16$ were $15,171,987,4635$. Direct parity matrix squaring also passed at orders 2 and 4.

## 2. Two original arms, errors and actual counts

### 2.1 Sharpening the completion bound

Keep the notation of [original arms §§2–3](../../literature/round7/04-original-arms.md). The integer completion test there is sound. A false shadow triangle has two distinct forced summands and a true entry has the diagonal summand. In a free table the latter is the only one at that entry. This uses the integer gap before normalization.

Take $M,A$ with the common label domains and ranges and three-cycle relation of [composition §7](../../crossing-composition.md). Complete the common-cell bijection $b_Z$ arbitrarily on the $r$ errors. Write $X=b_Zb_Y^{-1}$, $Y=b_Xb_Z^{-1}$ and $Z=b_Yb_X^{-1}$ for the three permutations on $M$. In particular $YX=Z^{-1}$ consists of three-cycles. For any orbit $O$, write $r_O$ for the number of bad matches, $\chi_O=c_X+c_Y+c_Z-|O|$, and $L_O$ for the total positive excess over length three among the $X,Y$ cycles. Let $g_O$ count two-cycles of $X$ or $Y$ with both steps good. Let $N(M)$ count unordered four-sets of actual triples on at most seven points and $S$ count spherical orbits. Then
$$
 \boxed{\quad N(M)\ \ge\ \sum_O g_O
 \ \ge\ \sum_O (3\chi_O+L_O-2r_O)_+
 \ \ge\ (6S-2r)_+ .\quad}                                      \tag{B}
$$

**Charging.** Each entry $a\in A$ gives the two steps $p=b_Y(a)\to q=b_Z(a)\to u=b_X(a)$. A good step cannot be fixed. A bad match can have only one fixed step since $p\ne u$. Let $f_1,f_2$ count fixed points and two-cycles of $X,Y$ together on the orbit. Then $3\chi_O+L_O=2f_1+f_2$ by $3c_Z=|O|$. Reserve both units of each bad match with a fixed step for that fixed point.

Every two-cycle with a bad step has a bad match **without** a fixed step. Indeed if $p=q$, the $Y$ step changes the column, forcing the other $Y$ step of that two-cycle to be bad as well. If both associated $X$ steps were fixed, $YX$ would interchange these two points, impossible. If $q=u$, the $X$ step changes the row. Its return is bad, and if both associated $Y$ steps were fixed then $YX$ would again interchange the points. This proves the assertion. Charge each such two-cycle to one available nonfixed bad match. It participates in at most one two-cycle in each permutation, so $f_2-g_O\le2(r_O-f_1)$. The coefficient 2 is attained by the isolated three-arm example with $b_Z=b_Y$ in the source note.

**No multiplicity loss.** A good $X$ two-cycle has the two entries of $M$ with a common row and the two crossed column-symbol pairs in $A$. The latter are present in $M$ at unique other rows by the common shadows, yielding a four-set. Interchange row and column for $Y$. If the two other rows differ, the resulting seven-point set has a unique part of size three and a unique repeated vertex there. This reconstructs the cycle. In a six-point Pasch label its rows $x,x'$ and columns $y,y'$ with $M$ entries $s,t$ in the first row and $t,s$ in the second. A good $X$ cycle at $x$ requires the first row of $A$ to read $t,s$. A second good cycle at $x'$ or either column would require at least one of the opposite moves back for label $s$ or $t$. This would be a two-cycle of $M_s^{-1}A_s$ or $M_t^{-1}A_t$. Both are impossible. The same argument applies starting from a column. This proves injectivity and (B), including in tables that already have witnesses.

The original threshold $S>r/3$ remains unchanged. The improvement gives a count and a sharper orbit test. I tested 6,857 completions with 6,907 orbits, 2,657 of them spherical, and 3,465 good two-cycles counted across tests. The checks included the order-seven example, all choices for a second ordered triple of rows and columns on four points per side with the first fixed, and small seeded samples. I required $M,A$ Latin and the label three-cycles, and checked the charge and the injection directly. The extra disjointness of $B$ is unnecessary here.

### 2.2 A packing can avoid the entire short-cycle test

**New reduction at fixed loss.** In [composition §§3,7](../../crossing-composition.md) one can additionally insist that every all-good $X$ or $Y$ cycle has length greater than $c\log n$ for a constant $c>0$ depending on the fixed packing parameters. This holds simultaneously for every completion of $b_Z$. It does not require the input to be free for the short-cycle assertion.

Use the original input table $E$ before omitting arms. Consider a prescribed list of $\ell$ distinct cells in one row forming a possible good $X$ cycle. Each cell determines its original label. The next cell prescribes the output triple of $A$ at that label in the row. All these labels are distinct by Latinness, hence the $\ell$ supporting selected triangles are distinct. For a $Y$ cycle work in one column, using the reverse order if needed. The same reasoning applies. Each required output triple has at most $3n$ candidate triangles. By the proposal bound of composition §3 and [cycles §6](../../crossing-cycles.md), the probability for a given list is at most $(3C/n)^\ell$. This uses the unconditioned experiment. There are at most $2n^{\ell+1}$ lists. With $D=\max(2,3C)$ and $L=\lfloor\log n/(3\log D)\rfloor$, the expected number for $2\le\ell\le L$ is $O(nD^L)=O(n^{4/3})$. With probability tending to one there are at most $n^{5/3}$ such cycles. Intersect with the positive-probability size and catalogue event before making any deletions.

Remove one supporting triangle per listed cycle, including all its three arms and shifted outputs. This loses $o(n^2)$ entries and cannot create a new all-good cycle. A retained good step was already good before deletion, because both original tables were only restricted and a common cell has unique preimages. The completion on missing cells never affects good steps. Hereditary (H), support restrictions and the three-cycle identity persist. Start with a strictly smaller fixed loss than the target, as allowed by §7, to absorb this deletion into the board budget. In particular the restricted BES formulation stays equivalent with this extra condition for some fixed $c>0$. No assertion for an externally specified $c$ or a prescribed vanishing board error is needed.

For the resulting packing $g_O=0$ everywhere, even if $M$ has actual witnesses. For any completion,
$$
 \sum_O \chi_O \le -2|M|/3 + 2r + 2|M|/(L+1).
$$
Indeed at most $r$ cycles in each permutation touch a bad step, and all its other cycles have length at least $L+1$. Thus (B) cannot be forced to have a positive right side for every output of this packing theorem. A strategy seeking a specific packing with many spheres would have to bias it towards short returns. The argument does not rule out such a choice.

## 3. What the two joint sampling statements preserve

**Two orbits at one label.** In [the tensor note §§1–2](../../../arithmetic-tensor-geometry/tensor-curve-1157.md) the four state kernels have the claimed cut limits. At a typical label the full reciprocal matrix has $o(n^2)$ mass including the diagonal, by the assumed subcubic count. Subtract it from each marginal. The 00 probability forces $\delta\le1/2$. In the four-copy box expansion each unordered arm pair appears in one factor only, outside vertex coincidences of negligible total weight. Replacing a whole two-bit state by its constant is valid there. Replacing the two orientations separately would incorrectly predict $\delta^2$ for the 11 state.

The nonlinear box estimate can be rounded by [the catalogue](../../crossing-catalogue.md). Each completion against three bounded measures can be approximated uniformly on the at most $n^k$ free tuples at its label by a list of $O(\log^3 n)$ samples, including a zero outcome. All choices over all labels have logarithmic size $O_k(n\log^4 n)=o(n^2)$. This justifies using a predeclared family even for the three measures found after rounding. Telescoping the four measures and averaging the nonnegative boxes gives the claimed cut comparison under the packing hypotheses.

The disjoint product law has conditional eigenvalues $(-\delta/(1-\delta))^{|S|}$ in the biased Walsh basis. For $0<\delta<1/2$ only level one attains the nonconstant norm. If both Boolean means are at least $\delta$ and simultaneous hits vanish, both means equal $\delta$ and the centered functions must coincide on level one. Comparing mixed degree-two coefficients in $f^2=f$ then leaves exactly one input bit. The transitive-rule estimate (3) also checks out. In particular $\|SZ\|_2^2=2(r-1)/r+4\kappa^2/r+3(r-2)/r$ and the step from the level gap uses $p(1-p)\ge p/2$ for $p\le\delta$. Majority at half density survives. The hypothesis on reciprocal mass already allows positive subcubic counts, so the limiting law cannot resolve whether the original count is zero.

**Several incidences at an actual cell.** I find no blocking gap in [packing §§3–4](../../literature/round7/03-packing.md) under its assumptions. The two overload sums concern separate directed capacities. The target density is the reversed source prediction with both matched endpoints pulled back at that label. Both sums are needed in the stated argument. Two disjoint full Latin squares distinguish this condition from global uniformity, without being free.

For the joint scores the anchors must be distinct capacity vertices. Their underlying cell can coincide. A disjoint $h$-tuple of residual candidate edges survives with the joint factor $q^{rh}(1+O_{j,r}(\xi_t))$ before rescaling, because the total proposal weight touching two of the specified vertices is $O_{j,r}(\xi_t)$. After rescaling, the all-survive and exactly-one-isolated terms give $q^h+h\alpha=1+O_j(\alpha^2)$. Other terms are $O_{j,r}(\alpha^2)$ relative to the product weights. The prior accepted edges do not meet the residual support. Bounded mass per slot and anchor bounds the absolute drift by $O_{j,r,L}((\alpha^2+\xi_t)N)$. A proposal toggle can change isolation of at most $r$ other proposals, which must be disjoint when isolated. Together with the bounded total load on its vertices this yields bounded change in the edge vector in $\ell^1$. The displayed polynomial Lipschitz bound in §4 therefore gives the same exponential concentration and the same common trimming cost for the full list. With $\alpha,T$ fixed take $N$ large first, then let $T=\lceil\alpha^{-1}\log(1/\alpha)\rceil$ and $\alpha$ decrease along a diagonal. The repeated-selected-edge exception in the unfiltered sum is controlled by one additional linear test as claimed.

This and the preceding box estimate can be imposed together in the uniform regime. One controls bounded scores at a common actual cell to $o(n^2)$ aggregate error. The other controls pairs of whole orbits at one label to $o(n^3)$ error. Neither comparison detects one exceptional witness. The fixed-loss proof in §2.2 uses the separate proposal bound, without assuming vanishing overload for a free host.

## 4. Ramsey sampling with linear excess

Use [the common-row setting of (A)](round7-bottlenecks.md), [horizontal §§2–3](../../literature/round7/02-horizontal.md) and [the tensor note §3](../../../arithmetic-tensor-geometry/tensor-curve-1157.md). Let $0<b<1$ bound the independence fraction in $H_M$, let $x=\mathbb E f$, and let $\nu$ denote nonloop edge density for the $j$-centre walk. All projections $U_h$ are taken in the ambient space before sampling. The other centres are refreshed independently. Write $f_r=\mathbb E(f\mid r)$, $d_h(r)=\mathbb E_z\min(1,U_h(r,z)/q)$, and $u(r)=j^{-1}\sum_h d_h(r)$.

For any $q\in(0,1]$ the clipped-box argument gives
$$
 f_r\le\max\{\prod_h d_h(r),q\sum_h d_h(r)\}
      \le \max\{u(r)^j,jq\,u(r)\}.                               \tag{C}
$$
Indeed if $a_h$ is the fraction with $U_h\ge q$, the all-high box costs at most $\prod a_h$ and its complement costs at most $q\sum(d_h-a_h)$. Maximize this multi-affine expression over $0\le a_h\le d_h$.

### 4.1 A small-degree bound when high flats are available

For $b^j<\beta\le1$ let $P$ be the probability that a uniform affine $M$-flat lies entirely in $\{r:f_r\ge\beta\}$. Then
$$
 \boxed{\quad \nu \ge
 \frac{2P\,\beta^{2-2/j}}{j^2(p^M-1)}(\beta^{1/j}-b).\quad}       \tag{F}
$$
Take $q=\beta^{1-1/j}/j$. On each high row (C) forces $u(r)\ge\beta^{1/j}$. Sample the same affine row injection in all copies, using independent uniform central translates. Round each clipped value independently as a Bernoulli vertex and delete one endpoint per selected edge. In every copy the selected fraction is at most $b$ plus the selected edge count divided by $|H_M|$. Conditional on the affine row injection, averaging the translated selections and the copies gives exactly the average of $u$ on those rows. Multiply by the high-flat indicator, drop it on the nonnegative edge cost and average. The mean selected edge cost is at most $(p^M-1)\nu/(2q^2)$ by uniformity of each embedded directed edge. This proves (F).

The original cheaper-endpoint quadratic argument is also valid, including the conditional averaging in its (5). Formula (F) replaces $(\beta^{1/j}-b)^2$ there by $\beta^{1/j}-b$ at the same $P$ and degree. If $P$ is small the new estimate can still be weak. A universal positive value of $P$ cannot be inferred merely from $x>b^j$, as the single-row example at $m=M=1$ shows.

### 4.2 A stronger large-sample bound without $P$

Let $K\ge M$ be such that every subset of density at least $\epsilon$ in $\mathbb F_p^K$ contains an affine $M$-space, with ambient dimension $m\ge K$. Define $C_b=(1-b^j)/(1-b)$. Then
$$
 \boxed{\quad \nu \ge
 \frac{2b^{2j-2}}{j^2 C_b(p^K-1)}
       \big(x-b^j-(1-b^j)\epsilon\big)_+ .\quad}                  \tag{K}
$$
Use $q=b^{j-1}/j$ in (C). For $u\le b$ the bound is at most $b^j$. On $[b,1]$ it is $u^j$, below the chord from $(b,b^j)$ to $(1,1)$. Thus $f_r\le b^j+C_b j^{-1}\sum_h(d_h(r)-b)_+$. In any independent subset of $H_K$ the fraction of rows above $b$ is at most $\epsilon$ by the affine-flat and central-coset argument in (A). Hence its mean positive row excess is at most $(1-b)\epsilon$. The same Bernoulli selection and deletion as in (A), with Jensen over the central translate and the rounding, gives
$$
 \frac1j\sum_h \mathbb E_r(d_h(r)-b)_+
 \ \le\ (1-b)\epsilon+(p^K-1)\nu/(2q^2).
$$
Substitution gives (K). Compared with (A), $C_b\le j$ and the slack drops from $j\epsilon$ to $(1-b^j)\epsilon$. At the proposed $x_0>b$ one can take $\epsilon=(x_0^j-b^j)/(1-b^j)$ for linear excess at $x_0^j$, or half of this for positivity at equality. For $j=1$ ordinary deletion directly at $M$ remains preferable.

**Checks.** With exact integer comparisons the chord bound passed 198,948 nonempty binary row-mask and parameter tests at $(k,j)=(2,2),(3,2),(2,3),(2,4)$ and $b=1/2,2/3,3/4$, with $k$ the centre alphabet size. The high-row implication in (F) passed 190,671 cases satisfying its row hypothesis with $\beta^{1/j}$ in that same list. These are row tests only.

Both dimension reductions in [horizontal §2](../../literature/round7/02-horizontal.md) work given a density Hales–Jewett line bound. In the first one multiplication by a nonzero subsum in $\mathbb F_{p^k}$ preserves the dimension of the injected $M$-space, so there is no further factor of $M$. In the second one deleting one point per full line within each parallel slice charges more than half of the guaranteed density. Pigeonholing the directions and dividing by $p^{d-1}$ gives the stated update. The original seed of $.5002p$ in [geometry §3](../../literature/round7/01-geometry.md) suffices by the secant count. The previously [audited conic argument](round7-geometry.md) already supplies a larger seed under the same large-prime hypotheses. The smaller seed could shorten the proof. Neither this simplification nor (F) or (K) supplies the remaining [conditional record transfer](round7-transfer.md) to four actual positions.

## 5. Public interface check and scope

The [public PR #1115](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1115) showed Open and In review at inspection. The [pinned Lean file](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/3643803eea3efd6815c34cf0e5c05114793965e4/lean/GoldbachCircleToolkit/SignedRankCoverKit.lean#L1-L23) explicitly credits JasperHuwww/Jasper-Math-Notes, L-erdos-p1157/ramsey/paired-sign-rank.md §1 at threshold zero. The [two theorem statements](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/3643803eea3efd6815c34cf0e5c05114793965e4/lean/GoldbachCircleToolkit/SignedRankCoverKit.lean#L145-L176) require symmetric contractions with actual basis-vector moves. They cover the matching and common cover bounds. The pin does not certify local compilation, adoption, the positive-threshold analogue, a uniform mean-rank lower bound or the combinatorial deletion argument.

This review covers the local arguments identified above. It does not audit the arithmetic manuscripts, all external results in the five literature reports, or the printed-lemma warning about Keevash–Staden. No claim of external priority is made.
