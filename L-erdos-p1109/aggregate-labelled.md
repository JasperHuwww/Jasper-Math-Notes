# Keeping the same vertex positions across primes

Local research draft, 2026-12-27. Unreviewed. This continues [fixed tuple types](aggregate-tuples.md) and addresses the missing information in its §6. The agreement constraints here are on a list-local relaxation. They do not constitute a construction of a large set with globally squarefree sums.

## 1. Result

Use the notation of [both digits](aggregate-lifts.md), §§1–2. In particular $W'$ is the unit subset of the squarefree class $1\bmod4$, $L=\log N$, $l=\log L$, $k\ge3$, $y=L^k$, $P$ consists of primes in $(y/l^2,y]$, $0<\epsilon<1$, and $S$ ranges over **all** lists of odd primes through $y$ with $\prod_{p\in S}p^2\le N^{1-\epsilon}$. Let $r=\max_S|S\cap P|$. Partition $P$ into consecutive blocks of sizes between $r+d$ and $2(r+d)$ in increasing prime order. Choose integral $d\ge1$ with
$$
 d\le {\epsilon L\over1000 k^2 l},\qquad
 d^3(r+d)\,{l^2\over y}=o(1). \tag{1}
$$
For $k\ge4$ the second condition follows from the first. For $k=3$ one may take $d=\lfloor L^{2/3}/l\rfloor$ for sufficiently large $N$.

Choose a fixed $b\ge2$ and draw a uniform **ordered** tuple of $b$ distinct vertices in a population. At each prime $p\in P$ record the complete pattern $t_p$ of all four relations
$$ i_u\equiv\pm i_v\bmod p,\qquad i_u\equiv\pm i_v\bmod p^2,\qquad u<v. $$
The positions $u,v$ are retained as labels. At each block $B$ and labelled pattern $x$ put $H_{B,x}=\#\{p\in B:t_p=x\}$.

**Theorem LPA.** For all sufficiently large $N$, there are list populations of an exact common size
$$ M\ge N^{1-o(1)}y^{-2d} $$
with a common orientation law, legal on their own lists, with a common marked seed and the exact singleton overlap laws of [paths §7](joint-lift-paths.md). Vertex marginals are uniform on $W'$ and zero elsewhere. Conditional on $u_S$, the expectations of **all mixed polynomials** of total degree at most $d$ in the $H_{B,x}$ are constants independent of $S,u_S$. The population is the same for all these tests for the specified $b,d$. In particular the overlap requirements hold also conditional on any $u_T$, $T\subset S$.

Consequences include polynomials of the counts at specified pairs of positions, allowing shared endpoints. For example, take $b=4$, $d\ge2$. The measurement now distinguishes a fine collision at $(1,2)$ at both primes from one at $(1,2)$ and another at $(3,4)$. If $C_B(A)$ is the empirical mean over pairs of the number of conflicting primes in $B$, then $\mathbb E[C_B(A_S)C_{B'}(A_S)\mid u_S]$ can be shared exactly. To handle repeated vertices, split two independently sampled ordered pairs according to the equality pattern of their positions. Its probabilities depend only on $M$. Conditional on that pattern the distinct positions form a uniform ordered tuple. The same argument applies to boundedly many pairs with $b$ large enough and the stated total degree bound. Only the identity of the prime **inside a block** is still averaged out.

## 2. A reference measure on words

Write $\mathcal H$ for the alphabet of labelled nongeneric patterns on $b$ positions, and $h=|\mathcal H|$. A generic pattern has all its coarse antipodal pairs distinct. This alphabet depends only on $b$ for large primes, as explained in [tuple types §1](aggregate-tuples.md). A word in $\mathcal H^j$ assigns one pattern to each of $j$ specified primes, retaining the same $b$ positions across the word. Maps $\phi:[b]\to[b]$ act by pulling back the relations, denoted $R_\phi$. Nongeneric patterns remain nongeneric. If $\phi$ is not injective at least two positions coincide, and a permutation preserves the property.

Define a probability measure $\nu_j$ on words as follows. Choose a nonempty subalphabet $A\subseteq\mathcal H$ uniformly among the $2^h-1$ possibilities. Given $A$ of size $a$, use mass
$$
 \nu_{j,A}(w)=[\operatorname{supp}w\subseteq A]\,
       {(a-1)!\prod_{x\in A}n_x!\over(j+a-1)!} , \tag{2}
$$
where $n_x$ counts the occurrences of $x$ in $w$. Thus the weak compositions of $j$ into $a$ parts are uniform and the word within a composition is uniform. Set $\nu_0=1$. The measures are symmetric in word positions, invariant under relabelling the alphabet, and consistent under deletion of any position by summing the one-letter extensions. The following three bounds hold with constants depending only on $h$.

1. $\min_w\nu_j(w)\ge c_h h^{-j}(j+1)^{1-h}$, using the full alphabet contribution and $\binom{j}{(n_x)}\le h^j$.
2. Deleting any one letter increases the mass by at most $C_h(j+1)^2$. Indeed for an old letter, conditional on $A$ the extension ratio is $(n_x+1)/(j-1+a)$ starting with length $j-1$. If $x\notin A$, first add it to $A$. At the old word this costs the factor $a/(j-1+a)$, and appending $x$ then costs $1/(j+a)$. Each enlarged alphabet is charged at most twice. These computations establish the lower bound on the new mass relative to the old one.
3. For any deterministic letter map $R:\mathcal H\to\mathcal H$ applied to every position, $R_*\nu_j\le C_h\nu_j$ pointwise. Given $A$, let $B=R(A)$, $c=|B|$, and let $a_x\ge1$ be the fibre sizes over $x\in B$. A composition $(n_x)$ on $B$ then has probability
$$
 {\prod_{x\in B}\binom{n_x+a_x-1}{a_x-1}\over\binom{j+a-1}{a-1}} .
$$
Relative to the uniform composition probability on $B$ the ratio is bounded by $C_h(j+1)^{a-c+c-1-(a-1)}=C_h$. Conditional on counts the word stays uniform, and the mixture includes $B$ with positive constant weight. This explains the choice to mix over **all** faces, including those omitting letters.

## 3. Inverting one common resampling map

Write $K_j$ for the operator on measures that applies $R_\phi$ to the entire word with $\phi$ uniformly random over the $b^b$ maps. We use column vectors of masses. On the subspace invariant under a common permutation of the $b$ vertices this operator is invertible, and
$$
 |\eta|\le \nu_j\quad\Longrightarrow\quad
 |K_j^{-1}\eta|\le C_b\nu_j \tag{3}
$$
for invariant signed measures $\eta$. In particular $K_j\nu_j\le C_b\nu_j$ by §2.3 above (item 3 of §2).

**Invertibility.** First allow all patterns including the generic one. Fix a sufficiently large alphabet of unit labels at each prime, and take as the sampling alphabet their Cartesian product. Permutation orbits of words are joint unlabelled types of $b$ rows of this array, with a single permutation acting on every column. If a function on these orbits has zero expectation after resampling the $b$ rows of every array with replacement, its expectation polynomial in the probabilities on the sampling alphabet vanishes on the simplex grid of denominator $b$. The interpolation argument of [tuple types §2](aggregate-tuples.md) makes that polynomial identically zero. Each monomial belongs to a single orbit, and every orbit occurs by choosing the columns independently. Thus the resampling operator on the orbit space is invertible. Nongeneric-in-every-column words form a closed subset under pullback. Restriction to their orbit subspace is invertible by injectivity and finite dimension. This gives the claimed operator on invariant measures, since invariant mass on an orbit is uniform on that orbit.

**Uniform bound.** The orbit of an input word under all maps (including noninjective ones) has at most $b^b$ words and is closed under further pullbacks by composition. The inverse applied to a uniform probability on a permutation orbit is supported on this closed set, by the same restriction argument. Its individual coefficients are bounded by a constant depending only on $b$. Indeed the restricted orbit transition matrices have sizes at most $b^b$ and entries in $\{0,1/b^b,\ldots,1\}$, so only finitely many matrices occur. Writing any invariant input as a signed combination of uniform orbit probabilities, its inverse at $v$ is therefore bounded in absolute value by
$$ C_b \sum_\phi ((R_\phi)_*|\eta|)(v). $$
If any word in an input orbit can reach $v$, every word in that orbit can do so by composition with a permutation. This justifies charging the whole orbit mass. Item 3 of §2 now proves (3). The inverse also commutes with permutations of prime positions.

## 4. A cell construction realizing joint resampling

Use the balanced orientation prior of [D2 §2](aggregate-lifts.md). Fix $S,u_S$ and restrict to the agreeing vertices in $W'$. For a subset $R\subseteq P\setminus S$ with $|R|\le d$, assign any word of labelled nongeneric patterns on $R$. At each $p\in R$ realize its pattern by $b$ unit labels $v_{p,1},\ldots,v_{p,b}$ modulo $p^2$. Above each $v_{p,j}$ use a set $D_{p,j}$ of $\lfloor p/b\rfloor$ lifts modulo $p^3$, with disjoint sets for distinct positions even if their base labels coincide. There is room for all $b$ sets.

For nonempty $R$ impose the following **joint** restriction on one integer:
$$
 \bigcup_{j=1}^b\prod_{p\in R}D_{p,j} . \tag{4}
$$
Use no restriction for empty $R$. The same index $j$ must be used at every assigned prime. Translate by arbitrary independent unit multipliers in the $p^3$ coordinates. Select the translate with probability proportional to the size of its intersection with the agreeing vertices and take a uniform $M$-subset of the intersection. Equal inclusion probabilities follow from transitivity as in [tuple types §3](aggregate-tuples.md). For nonempty $R$ the reference density in the unit product is $b\prod_{p\in R}\lfloor p/b\rfloor/(p^2(p-1))$, where each denominator is inside the product. This is $\ge N^{-o(1)} y^{-2d}$. A single $M$ of the asserted size fits all choices.

For independent draws of $b$ vertices in the ideal label law, the $b$ indices in (4) are uniform independent choices from $[b]$. Thus the conditional word on the assigned primes is distributed by applying **one** common resampling map. Unassigned coordinates, including listed primes, are independent of this map and of each other under the ideal law. For functions of at most $d$ observed positions the actual conditional type moments have the same error estimates as in [tuple types §3](aggregate-tuples.md): the entire period increases by at most $y^{5d}$ and the assignments are a union of point cells, so the estimate there applies without independence of the restrictions within (4).

## 5. The shared coordinates

Let $a_{B,x}$ be the probability of labelled nongeneric pattern $x$ for independent uniform unit draws at the largest prime of block $B$. Set
$$
 Z_{p,x}=[t_p=x]-a_{B,x},\quad
 \Delta_B=\max_{p\in B}{1\over p-1}-\min_{p\in B}{1\over p-1}
             +{1\over(\min B)^2},\qquad
 \tau_B=C d^3\Delta_B .
$$
Choose $C$ sufficiently large depending only on $b$. The balanced prior and the argument of [tuple types §4](aggregate-tuples.md) give
$$
 a_{B,x}=O_b(l^2/y),\qquad
 |\mathbb E_{\rm ideal} Z_{p,x}|\le C_b\Delta_B
 \quad\text{for an unassigned prime, listed or not}. \tag{5}
$$
The proof there applies to a labelled pattern as well, or divide an unlabelled probability by its permutation orbit size. Also $\sum_B |B|\tau_B=o(1)$ by telescoping the variations and (1). Indeed it is $O_b(d^3((r+d)l^2/y+l^4/y))$.

A profile $(j_B)$ of total $j\le d$ specifies an ordered list of $j_B$ distinct primes in each block. For a fixed word $w$ of length $j$, let the aggregate be the average over all such ordered choices of the product of the $Z_{p,w_p}$, with word indices taken in the prescribed block order. The target vector in the word coordinate is
$$
 g_j K_j\nu_j,\qquad g_j=\prod_B \tau_B^{j_B}. \tag{6}
$$
Here $g_j$ depends on the entire profile. The target is independent of the list and the observed orientation. Aggregate vectors are invariant under a simultaneous permutation of the $b$ sampled positions, and also under permutations of slots within each block. For the latter, use the average over ordered choices of primes. The target has both symmetries.

These coordinates give all desired moments. To see it, expand an ordered distinct-position product of uncentred indicators in the $Z$ coordinates. Every subproduct is averaged on its own smaller profile. Such products of uncentred indicators count mixed falling factorials of the pattern counts up to known denominators. The generic count is the block size minus the nongeneric counts.

## 6. Constructing an interior before accounting for errors

First use an idealized calculation which counts a product only if all its positions are assigned, and on assigned positions uses the **uncentred** pattern indicators. Let $n_B=|B\setminus S|$, $m_B=|B|$. For each nonempty profile allow the target to be perturbed by $g_j\eta_j$, where $\eta_j$ has both symmetries and
$$ |\eta_j(w)|\le \delta_b\nu_j(w). $$
Here $\delta_b>0$ is fixed so small that $|K_j^{-1}\eta_j|\le\nu_j/4$ by (3). For every specified subset $T$ of unlisted primes of this profile prescribe the probability of assigning types extending a word $w$ on $T$ to be
$$
 c_T(w)=g_j\prod_B {\binom{m_B}{j_B}\over\binom{n_B}{j_B}}
       \big(\nu_j(w)+(K_j^{-1}\eta_j)(w)\big) . \tag{7}
$$
The empty mass is 1. As usual take a canonical order on $T$ within each block, with no ambiguity by symmetry of the profiles. For a fixed partial assignment, sum over all one-position extensions and their letters. By consistency of $\nu_j$ and the comparison between $3/4$ and $5/4$ in (7), the extension sum relative to that assignment is
$$
 \le {5\over3}\sum_B(n_B-j_B)\tau_B{m_B-j_B\over n_B-j_B}
 \le {5\over3}\sum_B m_B\tau_B=o(1). \tag{8}
$$
When $j<d$ all denominators are positive by the block sizes. The cancellation in (8) avoids a factor of the maximum list length. Iteration bounds the **entire** strict extension sum by $o(1)$ times the mass. Downward subtraction gives nonnegative probabilities for exact assignments, summing to 1. This elementary implication is checked in [AggregateMasses.lean](AggregateMasses.lean), theorem P1109.Aggregate.probability_masses. No equality of lower moments between different perturbations is required beyond nonnegative extension masses.

For every fixed unlisted support $T$, full coverage has ideal pattern measure $K_j c_T$. When averaging over prime choices only a fraction $\prod_B\binom{n_B}{j_B}/\binom{m_B}{j_B}$ are entirely unlisted. This cancels the factor in (7) and gives precisely (6) plus the perturbation.


## 7. Error control in each word and exact matching

For fixed assigned primes, use the ideal joint cell distribution of §4. On an assigned position write $Z$ as indicator plus the scalar $-a_{B,x}$. On an unassigned position take the independent ideal mean of $Z$. In either case the scalar has absolute value $\le C_b\Delta_B$ for unassigned positions, but the assigned scalar is only bounded by $C_b l^2/y$. We account separately for its assignment cost.

Fix a word and a profile. Expand by partitioning the ordered positions into $I$ (assigned, indicator taken), $J$ (assigned, scalar taken) and $H$ (unassigned). The term using only $I$ was handled in §6. For a fixed choice of the primes, ignore the requirement that $H$ be unassigned in **bounding the absolute value** after inserting the unassigned scalar bounds. The probability of covering $I\cup J$ and producing the desired resampled letters at $I$ is bounded, if these primes are unlisted, by
$$
 C_b\ g_{I\cup J}
 \prod_B {\binom{m_B}{j'_B}\over\binom{n_B}{j'_B}}\,
     \nu_{|I|}(w_I), \tag{9}
$$
where $j'_B$ counts the $I\cup J$ slots of $B$ and $g_{I\cup J}$ is the product of their $\tau_B$ factors. Indeed apply $K_{|I\cup J|}$ to (7), then marginalize to $I$. Use the bounded pushforward of §2 and consistency. If any of these primes is listed, the probability is zero. On averaging over ordered distinct choices, the binomial ratios again cancel, since the positions $I\cup J$ alone form a uniform ordered choice for the smaller profile.

By §2, $\nu_{|I|}(w_I)\le (C_b(d+1)^2)^{|J|+|H|}\nu_j(w)$. Divide the error by $g_j\nu_j(w)$. Each deleted unassigned position now costs $C_b(d+1)^2\Delta_B/\tau_B$ and each assigned scalar costs $C_b(d+1)^2 l^2/y$. Summing over the three choices per position and omitting the all-indicator term gives a bound
$$
 C_b\left[
 \left(1+{C_b(d+1)^2\over C d^3}
          +{C_b(d+1)^2 l^2\over y}\right)^d-1
 \right] . \tag{10}
$$
The constants $C_b$ here are independent of the adjustable $C$. For $k\ge3$ we have $d(d+1)^2 l^2/y=o(1)$ by the first condition of (1). Choose $C$ large enough and then $N$ large enough that (10) is less than $\delta_b/3$. Thus this calculation does not assume the perturbation error tends to zero as $N$ grows with $C$ fixed.

Finally the actual hypergeometric and interval errors are $\le N^{-\epsilon/(12k)+o(1)}$ per averaged coordinate by §4, because each $Z$ is bounded by 1. This is $o(g_j\nu_j(w))$ uniformly by the lower bound in §2 and $g_j\ge y^{-2d}$. Consequently for every symmetric perturbation allowed in §6 there is an actual mixture realizing it to error at most $(\delta_b/2)g_j\nu_j(w)$ in every word coordinate.

If the exact target were outside the convex hull of the actual columns, choose a strictly separating functional. Average it over the two symmetry groups, which preserves separation since **each** attainable aggregate vector and the target are invariant. Perturb each profile in the sign direction of its averaged coefficients by the full radius $\delta_b g_j\nu_j(w)$. This respects the symmetries and gives a strict gain even after the last error bound. This contradicts separation. Hence the exact target is attainable. All mixtures had uniform inclusion probabilities. The uniform mark construction with the balanced prior of D2 §5 gives the overlap laws and concludes the proof. $\square$

## 8. Remaining gap

The construction now retains the same labelled positions across primes, including collisions of two different prime tests on the same pair. It relies on averaging over the primes within consecutive blocks. It does not impose arbitrary weights that vary from one prime to the next within such a block, nor unboundedly many sampled vertices. The constants controlling the resampling inverse depend on $b$. The conclusion would be invalid if one prescribed zero as the common value for every violation total and then asserted feasibility independently of the integer problem. Here the right-hand sides are shared unknown expectations of the relaxation.

