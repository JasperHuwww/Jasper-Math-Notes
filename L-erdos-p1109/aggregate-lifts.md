# Pair counts on both digits of a prime-square label

Local research draft, 2026-12-27. Unreviewed. This strengthens the two-sign obstruction of [aggregate divisors §6](aggregate-divisors.md) for blocks consecutive in prime order, with a slightly smaller order cutoff and a restriction of the supporting vertices. We keep the [list-local rules](joint-lift-paths.md), §7. In particular these results do not construct a globally legal set.

## 1. Statement

Use $L=\log N$, $l=\log L$, fixed $k\ge3$, $y=L^k$, $0<\epsilon<1$, $P=\{p:y/l^2<p\le y\}$ and all tested lists $S$ of odd primes through $y$ with $\prod_{p\in S}p^2\le N^{1-\epsilon}$. Set $r=\max_S|S\cap P|$ and take
$$ 1\le d\le {\epsilon L\over1000k^2 l} . $$
Partition $P$ into consecutive blocks of sizes between $r+d$ and $2(r+d)$ in the sorted list of primes. This is possible for large $N$ since the elementary central binomial coefficient bound gives $|P|\gg y/\log y\gg r+d$. Coarser partitions obtained by merging whole blocks are allowed as well.

For one uniformly sampled ordered pair of distinct members $i,j$ of a population, define four indicators at a prime $p\in P$,
$$
 O_c=[p\mid i+j],\quad E_c=[p\mid i-j],\quad
 O_f=[p^2\mid i+j],\quad E_f=[p^2\mid i-j].
$$
Every indicator uses the actual integer labels.

**Theorem D2.** There is a common orientation law and a population $A_S$ for every list, of the same size $M\ge N^{1-o(1)}y^{-2d}$. Every $A_S$ is legal on $S$. The singleton laws with orientation sublists agree exactly. Conditional on $u_S$, the mixed moments of all four block counts
$$
 \left(\sum_{p\in B}O_c,\ \sum_{p\in B} E_c,\
        \sum_{p\in B}O_f,\ \sum_{p\in B}E_f\right)_B
$$
through total degree $d$ are constants independent of $S,u_S$. In particular this covers $p\parallel i+j$ and $p^2\mid i-j$ together on overlapping lists. The vertex marginals are equal on
$$ W'=\{i\in W:p\nmid i\text{ for every } p\in P\} $$
and zero outside it, where $W$ is the squarefree class $1\bmod4$ in $[1,N]$. We have $|W'|=(1-o(1))|W|$. No equal-marginal requirement on the excluded vertices is asserted.

## 2. Uniform counting with the extra unit conditions

Write $\alpha=d\log y/L\le\epsilon/(1000k)$. Use independent priors on the orientation vectors at the different primes. At $p\in P$, for each unordered nonzero pair modulo $p$ there are $p$ lifts to unordered pairs modulo $p^2$. Choose signs uniformly among those giving $(p-1)/2$ or $(p+1)/2$ preferences for a specified side of the coarse pair, allowing both counts. On pairs of nonzero multiples and at other primes use independent fair signs. The prior is invariant under complementation at each prime, so each bit is fair.

As in [aggregate divisors §2](aggregate-divisors.md), fix $S,u_S$. The agreeing vertices in $W'$ obey a product counting estimate with relative error $O(N^{-\epsilon/(12k)})$ when up to $2d$ additional exact labels in $P$ are specified, including further specification of already listed primes. Labels must be units at primes of $P$ and compatible with listed choices. The reference law is uniform on the allowed labels at each prime independently. Its total count before extra specifications is
$$
 {N\over4}\,2^{-|S|}
 \prod_{p\in P}(1-1/p)
 \prod_{\substack{p>2\\p\notin P}}(1-1/p^2).
$$

Here is the error check. For the primes outside $P$ expand the squarefree condition by Möbius inversion on $a^2$, omitting the primes already in the period and truncating at $N^{\epsilon/4}$. The tail costs $O(N^{1-\epsilon/4})$ in both the count and the completed density. For primes in $P$ outside the period, apply the two consecutive Bonferroni truncations around order $b=\lfloor\epsilon L/(8kl)\rfloor$ to the condition that none divides the integer. One can first apply each truncation to the nonnegative count with the full squarefree condition, then expand the latter. The discarded Möbius tail inside the truncated Bonferroni sums costs at most $O(N^{1-\epsilon/4+o(1)})$ in the count by the divisor bound on the number of subsets of prime divisors of each integer. In the main term the absolute sum of reciprocal subset products is $\le\prod_{p\in P}(1+1/p)=N^{o(1)}$. There are at most $N^{\epsilon/8+o(1)}$ terms in either truncation. For each such term and each small $a$, CRT costs at most $O(N^{1-\epsilon+4\alpha})$ from the original allowed classes. The total CRT error is thus at most $N^{1-5\epsilon/8+4\alpha+o(1)}$. The two main densities differ relative to the untruncated one by at most
$$
 N^{o(1)}
 \left(e\sum_{p\in P}p^{-1}/b\right)^b
 \le N^{-\epsilon/(8k)+o(1)} .
$$
Here even $\sum_{p\in P}1/p=O(\log l)$ suffices. For the density comparison $|W'|/|W|\to1$, the sharper bound $O(\log l/l)$ follows by dyadic subdivision and $\pi(t)\ll t/\log t$ from the central binomial coefficient. The permitted-cell main count is at least $N^{1-4\alpha-o(1)}$. Together these estimates prove the claimed error, also valid after adding any collection of disjoint exact cells on the same labels.

## 3. Five choices at an unlisted prime

Use population sampling by cell size as in [aggregate divisors §2.2](aggregate-divisors.md). At up to $d$ unlisted primes in $P$ impose one of these four nonzero restrictions. Type 1 fixes the pair modulo $p$, type 2 the exact residue modulo $p$, type 3 the pair modulo $p^2$, and type 4 the exact residue modulo $p^2$. Type 0 leaves a prime unrestricted. Choose each joint cell with probability proportional to size and then pick a uniform $M$-subset of it. One common $M$ works by §2. Every agreeing vertex has equal inclusion probability.

For $p\in B$ write $c_p=1/(p-1)$, $c_B=\min_{p\in B} c_p$, and put
$$
 \Delta_B=\max_{p\in B}c_p-c_B+1/(\min B)^2,\qquad
 \tau_B=10^6 d\,\Delta_B .
$$
Use the same four affine coordinates throughout a block,
$$
 Z_1=2(O_c-O_f-c_B),\quad
 Z_2=E_c-O_c-E_f+O_f,\quad Z_3=2O_f,\quad Z_4=E_f-O_f .
$$
Their ideal means under independent uniform labels in a cell are easy to compute. For types 1 through 4, respectively, the four rows are
$$
 \begin{pmatrix}
 1-1/p-2c_B&0&1/p&0\\
 -2c_B&1-1/p&0&1/p\\
 -2c_B&0&1&0\\
 -2c_B&0&0&1
 \end{pmatrix}. \tag{1}
$$
For type 0, $O_c,E_c$ have mean $c_p$ and $O_f,E_f$ have mean $1/(p(p-1))$. At a listed prime $O_f$ has mean zero and $E_f$ has mean $2/(p(p-1))$. Each unit coarse residue has mass $c_p\pm1/(p(p-1))$ with opposite deviations at opposite residues. Hence $E_c,O_c$ have means $c_p\pm1/(p^2(p-1))$ respectively. Both the type 0 and the listed vector have entries bounded by $10\Delta_B$. Equation (1) is within $O(l^2/y)$ of the identity in row and column sum norms. The balancing of the prior matters here. Without it the listed coarse deviation could be of order $1/p$.

## 4. Target polynomial and inverse

Use a four-variable vector $x_B$ for each block. Through degree $d$ we target
$$
 \mathbb E\prod_{B}\prod_{p\in B}(1+x_B\cdot Z(p))
   =\prod_B(1+\tau_B\textstyle\sum_{j=1}^4 x_{B,j})^{|B|}. \tag{2}
$$
The expectation is conditional on $u_S$. On the unit support the possible outcomes at a prime are precisely the five categories given by neither coarse relation, coarse opposition only, coarse equality only, fine opposition, or fine equality. The functions $1,Z_1,\ldots,Z_4$ span the five category indicators by the affine transformation above. To convert (2) to the generating function of all counts, express each local factor for the categories as a linear combination of these five functions, take out its scalar term (a polynomial with constant 1), and substitute the remaining coefficients divided by that scalar. Substitution preserves truncated equality since the substituted variables have no constant term. Equivalently the target has trial probabilities for coarse opposition, coarse equality, fine opposition and fine equality of $c_B+\tau_B,c_B+3\tau_B,\tau_B/2,3\tau_B/2$, respectively. They define nonnegative category probabilities for all sufficiently large $N$. The product gives the full mixed moments of the four counts through the stated degree.

Divide the target by the listed factors using their ideal means. For each ordered choice of distinct unlisted positions with a specified coordinate at each position, assign the coefficient of its profile divided by the number of such monomials, counting each labelled subset once. With $n_B=|B\setminus S|$, $j_B=|T\cap B|$ and $T$ the support, the resulting mean $f$ differs by at most 1% relatively from
$$
 g_T=\prod_B \tau_B^{j_B}\binom{|B|}{j_B}/\binom{n_B}{j_B}.
$$
Indeed, the sum of absolute coefficients of inverse degree $h$ in one block is at most $(40s_B\Delta_B)^h$ with $s_B=|B\cap S|$. Relative to the unmodified coefficient, deleting $h$ prescribed factors costs at most $(j_B/((|B|-j_B+1)\tau_B))^h$ by the multinomial formula. Since $|B|-j_B+1\ge s_B$, the relative sum over all nonzero inverse choices is bounded by
$\prod_B(1-40j_B/(10^6d))^{-1}-1<0.01$.

At unlisted $p$, let $v_0$ denote the type 0 vector and $R_p$ the matrix in (1) with $v_0$ subtracted from every row. The row vector $(Z-v_0)R_p^{-1}$ gives the four type indicators on means. The inverse differs from $I$ in both sum norms by $O(l^2/y)$, by the geometric series. The constant term in any type indicator is bounded by $20\Delta_B$ for large $N$. Apply this affine transformation at each position to get target partial type probabilities $b_A$ on support $T$. Then
$$ 0.9g_T\le b_A\le1.1g_T. \tag{3}$$
In detail, the identity contribution has relative error at most $0.01$. For a term involving deletions $T\setminus T'$ the ratio $g_{T'}/g_T$ is at most $\prod_{p\in T\setminus T'}\tau_{B(p)}^{-1}$. The absolute relative sum of all nonidentity terms is therefore at most
$$
 1.01\left[\left(1+O(l^2/y)+20/(10^6 d)\right)^d-1\right]<0.01
$$
for large $N$. This proves (3) without an exponential loss from changing the local basis.

Adding a position $p$ multiplies $g_T$ by at most $(1+r)\tau_{B(p)}$. The sum of one-position extensions relative to the current probability is thus
$$
 \ll (1+r)d \sum_B |B|\Delta_B
 \ll (1+r)d\left((r+d){l^2\over y}+{l^4\over y}\right)=o(1).
$$
For the second inequality, the variation of $c_p$ telescopes over consecutive blocks, each of size at most $2(r+d)$, and $|P|\le y$. At $k=3$ the first term is $O(1/l)$, so the endpoint is included. This is the reason for ordering the blocks.

The finite inversion argument of [aggregate divisors §6.3](aggregate-divisors.md) now gives a probability mixture with the desired ideal moments. The affine map is invertible, so all specified ideal moments are recovered.

## 5. Exactness and coupling

The actual column errors in (2) are at most $N^{-\epsilon/(12k)+\alpha+o(1)}$ from §2, because a product involves at most $d$ observed positions and at most $d$ restricted positions, the coordinates are absolutely bounded, and each coefficient sums at most $(4m)^d$ terms with $m=|P|$. Sampling without replacement costs at most the reciprocal of the minimum cell size times $O(1)^d$. The inverse listed polynomial has coefficient absolute sum $\le \prod_{p\in S\cap P}(1-40\Delta_{B(p)})^{-1}=1+o(1)$. Perturb every nonconstant target coefficient by at most $N^{-\epsilon/(20k)}$ independently. Dividing by profile multiplicities costs nothing, and changing the type basis costs at most $O(1)^d$. The perturbation is $o(N^{-2\alpha})=o(\min_T g_T)$, since $\tau_B\ge y^{-2}$. The inequalities used for positivity thus persist with fixed slack. The actual column errors are smaller than the perturbation radius, so the separating-functional argument of [aggregate divisors §2.3](aggregate-divisors.md) makes (2) exact on the finite interval.

Finally choose the seed uniformly in $W'$ and condition the prior of §2 on its required signs. For fixed $u_S$ the likelihood is its prior probability times $2^{|S|}$ times the indicator of agreement. Hence the seed is uniform among the agreeing vertices. Mark a uniform member of the local population, and sample conditionally on the mark being the actual seed. As in [paths §8.1](joint-lift-paths.md), this preserves all the singleton overlap laws and the conditional aggregate expectations. This proves Theorem D2. $\square$

The construction controls moments for one pair sampled from the population. It does not identify which prime has a given relation, or enforce compatibility of the endpoints of several paths. Conditional expectation on a sublist is weaker than conditioning on the whole orientation outside the list.

