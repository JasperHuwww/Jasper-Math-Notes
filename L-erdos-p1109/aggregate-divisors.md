# Cross-list aggregates of overlapping square divisors

Local research draft, 2026-12-27. Unreviewed. This addresses large systems of shared pair statistics for [the list-local population relaxation](joint-lift-paths.md), §7. The [Helly obstruction](aggregate-helly.md) allows general kernels with few shared expectations. Here an entire array of mixed moments, including many signed linear combinations, can be matched on overlapping orientation sublists.

## 1. Precise statement

Use $L=\log N$, $l=\log L$, fixed $k\ge3$, $y=L^k$, $0<\epsilon<1$. As before $W$ consists of squarefree $i\le N$ congruent to 1 modulo 4. Use orientation bits at every odd prime through $y$. For every list $S$ of these primes with $\prod_{p\in S}p^2\le N^{1-\epsilon}$ there is a separate size-$M$ population $A_S\subset W$. It must agree with the orientation on $S$. Use the common orientation law and all the singleton consistency conditions of [paths §7](joint-lift-paths.md).

We test pairs at the primes in
$$ P=\{p:y/l^2<p\le y\},\qquad m=|P|,\qquad
 1\le d\le {\epsilon L\over100k l}.$$
Here and below $d$ is integral. Put $D_p=p^2-1$ and let $r$ be the maximum size of $S\cap P$, so $r=O(L/l)$. Partition $P$ into any number of disjoint blocks $B$, each of size at least $r+d$. For a uniformly sampled ordered pair of distinct members $i,j$ of $A_S$ define the conflict counts
$$
 C_B(i,j)=\sum_{p\in B}[p^2\mid i+j].
$$
These count violations on the entire block, including primes outside $S$.

**Theorem M.** For all sufficiently large $N$ the relaxation is feasible with
$$ M\ \ge\ N^{1-o(1)}y^{-2d} \tag{1}$$
and with the following additional property. Conditional on $u_S$, **all** mixed factorial moments of the block counts through total degree $d$ agree with those of independent binomials of sizes $|B|$ and one common parameter $\tau=2/\min_{p\in P}D_p$. More precisely
$$
\mathbb E\left[\prod_B \binom{C_B}{j_B}\ \middle|\ u_S\right]
 =\prod_B \binom{|B|}{j_B}\tau^{j_B}
 \qquad\left(\sum_B j_B\le d\right). \tag{2}
$$
This is equality of expectations over the population and the uniform pair. Conditional expectations given any orientation sublist $u_T$, $T\subseteq S$, also agree. One common seed can be included in all populations, and every vertex has marginal $M/|W|$.

For $d=o(L/l)$ the attainable population has size $N^{1-o(1)}$. At a fixed positive multiple $d=cL/l$ in the stated range one retains exponent $1-2kc$ up to $o(1)$. The constraints include all mixed **polynomials** of these counts through degree $d$, with arbitrary real signs. They permit repeated primes after reducing the Boolean indicators. They do not impose equality of the entire distributions, or specify an external value of zero. Nor do they require agreement of the products of counts measured on **different** sampled pairs.

For comparison, if an entire block is contained in an allowed list, sharing its first count expectation forces that block's violations to vanish in every population. The condition $|B|\ge r+d$ ensures that even the top factorial moment has available supports in every list. The intermediate case of fewer than $d$ available primes is discussed below.

## 2. A local family of attainable pair laws

Fix $S,u_S$, and write $V=V_S(u_S)$ for the agreeing part of $W$. Write $P'=P\setminus S$. For $U\subseteq P'$ with $|U|\le d$, set
$$
 F_U(A)={1\over M(M-1)}
 \sum_{i\ne j\in A}\ \prod_{p\in U}D_p[p^2\mid i+j],\qquad F_\varnothing=1 .
$$
We take $M\ge2$ in this argument. Only the primes of $P'$ can contribute nonzero products. We will realize a prescribed expectation vector $(f_U)$ by distributions on $M$-subsets of $V$ having exactly uniform one-vertex marginals $M/|V|$.

### 2.1. Uniformity on the finite interval

Put $\alpha=d\log y/L\le\epsilon/100$. For at most $2d$ primes $R\subseteq P'$, and a prescribed nonzero residue at each $p^2$, $p\in R$, the count in $V$ is
$$
 {w_0\,2^{-|S|}\over\prod_{p\in R}D_p}
 \left(1+O(N^{-\epsilon/4})\right),
 \quad w_0={N\over4}\prod_{p>2}(1-1/p^2). \tag{3}
$$
The product in $w_0$ is over all odd primes. To see the estimate, before sieving at other primes the density is
$$ {1\over4}2^{-|S|}\prod_{p\in S}(1-1/p^2)\prod_{p\in R}p^{-2}. $$
Use the squarefree expansion over $a$ coprime to $2\prod_{p\in S\cup R}p$. For $a\le N^{\epsilon/3}$ the CRT error per term is at most the number of allowed residue classes modulo $4\prod_{p\in S\cup R}p^2$, in particular $O(N^{1-\epsilon+4\alpha})$. The larger $a$ cost $O(N^{1-\epsilon/3})$ both in the count and in the completed density. The total main term is $\gg N^{1-4\alpha-o(1)}$ since $|S|=O(L/l)$. This proves (3). Its relative error is uniform and also holds for any union of the specified cells by adding counts.

### 2.2. A basis of distributions

For $R\subseteq P'$ of size at most $d$, partition $V$ into cells by the **unordered** pairs $\{\pm i\bmod p^2\}$ for all $p\in R$. Pick a cell with probability proportional to its cardinality. From that cell take a uniform $M$-subset. By (3), a single choice of $M$ as in (1) fits all cells for all $S,u_S,R$ (for instance use the minimum of the cell sizes). Vertex marginals in $V$ are exactly $M/|V|$. Put
$$
 h_p=D_p/2,\qquad H_R(U)=\prod_{p\in U\cap R}h_p .
$$
For this distribution,
$$
 |\mathbb E_R F_U-H_R(U)|\le N^{-\epsilon/5}\qquad(|U|\le d). \tag{4}
$$
Indeed, conditional on the cell, the two vertices are uniform distinct members. For independent draws with replacement, (3) on $U\cup R$ gives the ideal joint label law to relative error $O(N^{-\epsilon/4})$. At $p\in U\cap R$ the chance of opposition is $1/2$, and at $p\in U\setminus R$ it is $1/D_p$. In the ideal law the labels are independent across primes. For $U\ne\varnothing$ there are no diagonal hits since all labels are nonzero and the moduli are odd. Removing the diagonal multiplies the probability by the cell size divided by one less than that size. The normalized ideal value is at most $y^{2d}=N^{2\alpha}$. This proves (4), with the empty case exact.

### 2.3. An exact inclusion criterion

For a target $f_\varnothing=1$ define the alternating differences
$$
 z_T=\sum_{U\subseteq T}(-1)^{|T|-|U|} f_U,\qquad
 b_T={z_T\over \prod_{p\in T}(h_p-1)}\qquad(|T|\le d).
$$
Suppose $z_T\ge1$ throughout, and uniformly over $T$ of size less than $d$,
$$
 \sum_{p\in P'\setminus T} b_{T\cup\{p\}}=o(b_T). \tag{5}
$$
Then the target is exactly attainable for large $N$.

First replace the true columns in (4) by their ideal values. In difference coordinates the column $R$ has entry $[T\subseteq R]\prod_{p\in T}(h_p-1)$. Thus the desired mixture requires $\Pr(R\supseteq T)=b_T$, realized by the masses
$$
 \pi_R=\sum_{\substack{T\supseteq R\\ |T|\le d}}(-1)^{|T|-|R|} b_T .
$$
By (5) the sum of all strict extensions is $o(b_R)$ uniformly, by iteration and a geometric sum. Consequently the masses are positive and sum to $b_\varnothing=1$. The argument stays valid if each nonempty $z_T$ is independently perturbed by up to $1/2$ in absolute value, because it then changes by a factor between $1/2$ and $3/2$. This gives a whole cube around the target in ideal difference coordinates.

For the actual columns, the coordinate errors after differencing are at most $2^d N^{-\epsilon/5}=o(1)$. If a linear functional with coefficients $c_T$ on nonempty coordinates separated the target from the actual convex hull, take the ideal mixture for the perturbation $\operatorname{sgn}(c_T)/2$. Its value exceeds the target by $\frac12\sum|c_T|$. Using those same probabilities on the actual columns loses at most $o(1)\sum|c_T|$, a contradiction. Separation here follows, for example, by taking a closest point of the finite convex hull. Hence the true target belongs to that hull. No power of the dimension of the moment vector is lost. All mixtures preserve the uniform marginals exactly.


## 3. Restoring erased primes in all mixed factorial moments

Write $m_B=|B|$, $s_B=|S\cap B|$ and $n_B=m_B-s_B\ge d$. For each block take an auxiliary variable $Y_B$ independent of the others. If $s_B=0$ let $Y_B=1$. Otherwise give it density proportional to $x^{n_B}(1-x)^{s_B-1}$ on $(0,1)$. The beta integral (by repeated integration by parts) gives
$$
 \mathbb E Y_B^{-j}={\binom{m_B}{j}\over\binom{n_B}{j}}
 \qquad(0\le j\le d).
$$
These are numerical devices to define targets. The population sampling is the finite convex mixture in §2. Put $\lambda_p=\tau D_p\ge2$ and let
$$
 f_U=\mathbb E\prod_{p\in U}{\lambda_p\over Y_{B(p)}} .
$$
Thus $z_T=\mathbb E\prod_{p\in T}(\lambda_p/Y_{B(p)}-1)\ge1$.

To check (5), take $p\notin T$ in a block with $t=|T\cap B|$. The ratio $z_{T\cup\{p\}}/z_T$ is bounded by $\lambda_p$ times the mean of $1/Y_B$ after tilting by the $t$ factors in this block. For $s_B>0$, expand
$$
 \prod_{q\in T\cap B}(\lambda_q-x)
 =\prod_{q\in T\cap B}((\lambda_q-1)+(1-x)).
$$
The tilted density is a positive mixture proportional termwise to $x^{n_B-t}(1-x)^{s_B-1+j}$ for $0\le j\le t$. Its inverse mean in each component is $(m_B-t+j)/(n_B-t)\le 1+s_B+t$, since $n_B-t\ge1$. The deterministic case $s_B=0$ satisfies the same bound. Therefore
$$
 \sum_{p\in P'\setminus T}{b_{T\cup\{p\}}\over b_T}
 \ll (1+r+d)\tau m\le L^{1-k+o(1)}=o(1).
$$
The criterion of §2 applies.

For any multi-index of total order $\le d$, expand the left side of (2) over subsets of unlisted primes with exactly $j_B$ members of each block. Listed primes contribute zero. Each term after dividing by its normalization $\prod_{p\in U}D_p$ is $\tau^{|U|}\prod_B\binom{m_B}{j_B}/\binom{n_B}{j_B}$. Multiplying by the number of such subsets gives (2).

To preserve the full orientation law of paths §7, choose the uniform seed $I\in W$ and pin its required bits, drawing the others independently fair. Given $u_S$ the seed is uniform on $V$. Mark a uniform member of the local population of §2. Its law given $u_S$ is also uniform on $V$ because of the one-vertex marginals. Draw $A_S$ from that population law conditional on the mark being the actual $I$, using only $I,u_S$. Averaging over the mark recovers the required law given $u_S$. Thus $\Pr(i\in A_S\mid u_S)=M\Pr(I=i\mid u_S)$ and all singleton overlap constraints hold. Different lists may be sampled conditionally independently given $I,u$. This proves Theorem M. $\square$

## 4. More general signed arrays

The criterion works for overlapping supports that do not form blocks. Here is one convenient sufficient condition. For each order $1\le j\le d$ let $W_j$ be an arbitrary real matrix with columns indexed by the $j$-subsets $U$ of $P$. The corresponding statistics are the rows acting on the vector of normalized $F_U$. The number of rows is unrestricted. Fix a constant $0<\kappa<1$. Suppose for each $j$ there is a vector $t_j$ such that, for every list $S$, the equation
$$ W_j x^{S,j}=t_j $$
has a solution zero at columns intersecting $S$ and in $[\kappa,1]$ at all other columns. Then all these statistics can be matched exactly, even conditional on the corresponding list orientations, at the population size in (1).

Indeed let $U_j=j! C^j$ with $U_0=1$, choosing a constant $C$ so large that $e^{1/C}-1\le\kappa/2$ and $\kappa C/2\ge1$. On surviving columns use targets $f_U=U_j x^{S,j}_U$. The lower-order contribution to the difference $z_T$ at size $j$ has absolute value at most
$$ \sum_{i<j}\binom ji U_i\le U_j(e^{1/C}-1). $$
Thus $\kappa U_j/2\le z_T\le2U_j$ on nonempty sets. The extension sum (5) relative to $b_T$ is $O_\kappa((d+1)\sum_{p\in P}(h_p-1)^{-1})=o(1)$. Apply §2 to meet the targets $U_j t_j$ and the marking argument of §3. These shared targets are constant in $u_S$.

A testable matrix condition is available. Replace $W_j$ by a matrix $V_j$ with orthonormal rows spanning its row space. Let $E$ be the erased columns (those intersecting $S$), $R$ the others. Suppress $j$ from notation and put $\ell=\max_U\|V_{\cdot U}\|_2^2$. If $|E|\ell\le1/4$ for every list, use $x_E=0$ and
$$
 x_R=\tfrac12\left(\mathbf1_R+
 V_R^{\mathsf T}(V_R V_R^{\mathsf T})^{-1}V_E\mathbf1_E\right).
$$
The inverse has norm $\le4/3$ by $V_RV_R^{\mathsf T}=I-V_EV_E^{\mathsf T}$. Each correction inside the parentheses is at most $(4/3)|E|\ell\le1/3$ in absolute value. Thus $x_R\in[1/3,2/3]^R$ and $Vx=V\mathbf1/2$. This gives the preceding hypothesis with $\kappa=1/3$. For example, on $m$ primes a first-order signed system with all squared column norms in the orthonormalized matrix bounded by $1/(4r)$ is covered even with rank of order $m/r$. The zero-row-space case needs no inverse.

## 5. Boundaries

If there is a list leaving fewer than $j$ members of a block untested, the nonnegative moment $\binom{C_B}j$ is identically zero there. Sharing its expectation forces $C_B<j$ for every pair almost surely on every list, by finite nonnegativity. At $j=1$ the whole block then has true legality. The positive targets in (2) are impossible in that case, though this need not rule out other targets for $j>1$. More generally any nonnegative combination supported on columns erased by one list yields a genuine common exclusion on its positive coefficients.

The law realizing (2) uses occasional populations with high local concentration in a few residue pairs. The natural next test is to control the spread of counts **between different sampled pairs** or to compare conflicts to equalities at the very same prime. This is different from increasing the factorial order on one sampled pair. No assertion here concerns arbitrary unsigned or signed constraints with given right-hand sides.


## 6. Joint sums and differences on the same pair

The obstruction persists for tests which distinguish the two signs at each prime before aggregating. Let
$$
 O_p=[p^2\mid i+j],\quad E_p=[p^2\mid i-j],\quad
 U_p=O_p,\quad V_p=E_p-O_p .
$$
Here $i,j$ are distinct. These two events are disjoint on $W$. Write $D_*=\min_{p\in P}D_p$.

**Theorem M±.** Under the same size, partition and list hypotheses as Theorem M, there are populations of size (1) with all the singleton overlap laws, such that conditional on $u_S$ all coefficients through total degree $d$ in
$$
 \mathbb E\prod_B\prod_{p\in B}
     (1+x_B U_p+y_B V_p)
 =\prod_B (1+\tau x_B+\tau y_B)^{|B|},
 \qquad \tau=1000d/D_* \tag{6}
$$
agree exactly. The expectation includes uniform sampling of an ordered pair. This is a new choice of target and population. Equivalently, on substituting $x_B=z_B+w_B$, $y_B=w_B$, the sampled counts of oppositions and equalities in each block have the mixed moments through degree $d$ of independent blocks of multinomial trials with respective probabilities $\tau,2\tau,1-3\tau$. In particular **all** signed polynomials of total degree $\le d$ in the two counts per block are covered. These statistics concern the same sampled pair throughout.

### 6.1. Three local choices

Fix $S,u_S$ again. On the unlisted primes allow three types of cell restrictions, called $0,1,2$ respectively. Type 0 imposes no extra restriction, type 1 specifies an unordered pair of residues as in §2, and type 2 specifies one exact nonzero residue. Use at most $d$ nonzero types. As before, choose a cell proportionally to size and sample a uniform $M$-subset of it. Equation (3) still ensures (1) simultaneously, even with exact residues rather than pairs. All these distributions preserve the required uniform inclusion probabilities.

For distinct sampled vertices the ideal prime means of $(U_p,V_p)$ at $p$ are
$$
\begin{array}{c|cc}
 & U_p&V_p\\\hline
 p\in S             &0&2/D_p\\
 p\notin S,\ 0 &1/D_p&0\\
 p\notin S,\ 1 &1/2&0\\
 p\notin S,\ 2 &0&1
\end{array} \tag{7}
$$
For listed primes the two independently sampled residues are uniform on the chosen half, which explains the equality probability $2/D_p$. In the ideal calculation means multiply over distinct primes. For the actual calculation, (3) needs a small extension for **listed** primes. In counting a joint label cell, fix the exact allowed residue at each listed prime that occurs in the product. This only thins the allowed list classes, with the same CRT error as before. In a product of degree at most $d$ together with the cell restrictions, at most $2d$ primes in total incur a cost of specifying exact labels. The lower bound on the density used in §2.1 remains valid. Thus the product of means in (7) approximates each monomial expectation with additive error $O(N^{-\epsilon/4})$, by total variation on the joint labels and the negligible correction for sampling without replacement. This applies also to signed products with zero main term. A coefficient in (6) sums at most $(2m)^d=N^{\alpha+o(1)}$ terms. Its error is $O(N^{-\epsilon/4+\alpha+o(1)})$ uniformly in the chosen types.

### 6.2. Inverting the listed factors

All polynomial operations below are truncated at total degree $d$. Divide the right side of (6) by
$$ G=\prod_B\prod_{p\in S\cap B} (1+(2/D_p)y_B). $$
For each coefficient with orders $(a_B,b_B)$ in $(x_B,y_B)$ put $j_B=a_B+b_B$. Assign to every product of $U,V$ on distinct unlisted primes of that profile the same target mean given by this coefficient of the quotient divided by
$$ \prod_B \binom{n_B}{a_B,b_B,n_B-j_B}. $$
This choice exactly restores (6) in the ideal calculation if these targets are realizable. Write $T$ for the support of such a product. All the target means $f$ so specified satisfy
$$
 |f-g_T|\le 0.01 g_T,\qquad
 g_T=\tau^{|T|}\prod_B{\binom{m_B}{j_B}\over\binom{n_B}{j_B}} . \tag{8}
$$

To see this, before division the normalized coefficient is $g_T$. For one block write $m_0=m_B$, $s=s_B$, $b=b_B$, $j=j_B$. The absolute contribution of inverse degree $h\ge1$ relative to the original coefficient is at most
$$
 \left({2s\over D_*\tau}\right)^h
 {b(b-1)\cdots(b-h+1)\over (m_0-j+1)\cdots(m_0-j+h)}
 \le (2b/(1000d))^h.
$$
Indeed the inverse coefficient is bounded by the $h$th power of the sum of the $s$ positive parameters, and $s\le m_0-j+1$. The sum of absolute contributions from choices with at least one positive inverse degree is bounded by
$\prod_B(1-2b_B/(1000d))^{-1}-1<0.01$
since $\sum b_B\le d$. This proves (8).

### 6.3. Inverting the three types

In the ideal table (7), the following affine functions of the two means give exactly the indicators of types 1 and 2 at an unlisted prime,
$$
 P_p={2\over1-2/D_p}\left(U_p+V_p/D_p-1/D_p\right),\qquad Q_p=V_p .
$$
Here we evaluate affine combinations on means, and products across distinct primes by linearity from the target array. For each partial assignment $a$ of nonzero types on $T$, let $b_a$ be the resulting target for the product of $P_p$ at type 1 and $Q_p$ at type 2. Thus $b_\varnothing=1$. If $u$ entries have type 1, then uniformly
$$
 0.9\cdot 2^u g_T\ \le b_a\le\ 1.1\cdot 2^u g_T . \tag{9}
$$
Indeed the leading term after factoring out $2^u\prod_{a_p=1}(1-2/D_p)^{-1}$ is within 1% of $g_T$. Replacing a leading $U_p$ by $V_p/D_p$ costs at most $1/D_*$ in the relative bound before the common 1% loss. Replacing it by $-1/D_p$ deletes a support element, costing at most $1/(D_*\tau)$ since $g_{T\setminus\{p\}}/g_T\le1/\tau$. The sum of all nonleading terms is bounded by
$$
 1.01 g_T\big((1+1/D_*+1/(D_*\tau))^u-1\big)<0.01 g_T
$$
for large $N$. The product of denominator corrections is $1+o(1)$ as well.

Adding a prime to $T$ multiplies $g_T$ by at most $\tau(1+r)$, since the block factor increases by $(m_B-j_B)/(n_B-j_B)\le 1+s_B$. Consequently the sum of the $b_{a'}$ over all extensions by one position, allowing both types, is at most
$$ O(m\tau(1+r)) b_a=o(b_a), $$
using $k\ge3$ and $d,r=O(L/l)$. A partial type assignment is ordered by extension. Every interval below a fixed assignment is a Boolean lattice. The same inversion as §2.3 therefore yields a distribution on assignments of size at most $d$ with the required probabilities $b_a$ of extending each $a$. The functions $1,P_p,Q_p$ span $1,U_p,V_p$ on the unlisted means, so this recovers all of the specified target moments by multilinearity. It gives (6) in the ideal model.

### 6.4. Exactness for the integer problem on each list

Perturb the nonconstant aggregate coefficients in (6) independently by at most $\eta=N^{-\epsilon/10}$. The sum of absolute coefficients of $1/G$ is at most $\prod_{p\in P}(1-2/D_p)^{-1}=1+o(1)$. Thus the targets in (8) change by at most $2\eta$ each. The affine substitutions in §6.3 amplify this by at most $4^d=N^{o(1)}$. This is $o(\tau^d)$ since $\tau^d\ge N^{-2\alpha}$ and $\alpha\le\epsilon/100$. So the strict positivity and extension bounds needed for inversion still hold, e.g. with 0.8 and 1.2 in (9). Every such perturbation is in the ideal convex hull. The actual column errors from §6.1 are $o(\eta)$ independently of the dimension. The separating-functional argument of §2.3 now gives (6) **exactly** with the actual cells. Mark and condition as in §3 to preserve the same global orientation and singleton overlap laws. This completes the proof. $\square$

A test using both signs on one sampled pair can therefore fail even if it reads all moments up to a constant multiple of $L/l$. The construction uses fluctuations of the *population* counts. Its consequences for a statistic measured simultaneously on two or more sampled pairs require another argument.

