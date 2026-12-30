# How many orientation bits must be seen together?

Local proof draft, 2026-12-27. No external review or formal verification. The graph and polytope $P_{h,t}$ are defined in [Explicit orientations](lsplus-orientations.md), §1. The random hashes are those of [Theorem R](thmR-randommodel.md). The example in §4 is motivated by [the shifted-square construction](sp-attack.md). All logs are natural.

## 1. Statement

Fix $k>1$ and $c>0$. Put $y=(\log N)^k$, let $P_*$ consist of the odd primes up to $y$, and take
$$
m=|P_*|,\qquad t=\lfloor c\log N/\log\log N\rfloor,\qquad 2\le h=N^{o(1)}.
$$
For the open ranges it suffices to have $m=(\log N)^{k+o(1)}$. Indeed the upper bound is trivial and the lower follows from $\binom{2n}n\ge 4^n/(2n+1)$, since each prime divides it to an exponent at most $\lfloor\log(2n)/\log p\rfloor$ by summing floor differences. Thus $\pi(2n)\log(2n)\gg n$.

**Width theorem (base polytope).**

* Below the threshold $c<2/(k-1)$, on **any** labelled graph with $N^{1-o(1)}$ vertices the optimum of $P_{h,t}$ is at least $N^{1-c(k-1)/2-o(1)}$. This includes the integers and, with high probability, the hash graph.
* In the independent hash model the optimum is at most $O((\log N)^{3k})$ with high probability when $c>2/(k-1)$. Below the threshold its exponent is exactly $1-c(k-1)/2+o(1)$ with high probability.

The threshold here is for $P_{h,t}$ **before** lift rounds. Above the threshold the upper bound holds after any rounds by nesting. The lower bound after many rounds in the companion note uses smaller widths. At equality $c=2/(k-1)$ the same polylogarithmic model upper bound holds at least for all $k\ge3$, as shown below.

**Obstruction in the integers.** The nonnegative symmetric polynomial used in the upper bound fails in the integer problem. In fact *every* nonnegative score depending polynomially on just the number of matches, with degree $o(\log N)$ and value at least 1 for a perfect match, has worst-case sum at least $N^{1/2-o(1)}$ on $W$. This statement permits a different such polynomial at every vertex, chosen before the orientation. Section 9 extends this to any bounded number of vertex-dependent match counts. Fully general coefficients and joint vertex tests remain open.

## 2. A local law giving the lower bound

A vertex $i$ requires $m$ distinct bits to equal prescribed signs. We construct a law on these bits agreeing with the independent fair law on any $t$ of them and assigning probability at least
$$
\rho\ge \exp(-O(t+\log m))(t/m)^{t/2} \tag{1}
$$
to the prescribed word. Bits outside the list stay independently fair. Thus every $z_f$ in (1) of the companion paper agrees with the global fair expectation, regardless of $i$.

Let $B$ be the binomial $(m,1/2)$ law of the number of matches. It suffices to match the first $t$ moments of $B$ and make the bits exchangeable in their **match indicators**. Indeed, conditional on exactly $j$ matches, a specified pattern of $a$ matches and $b$ disagreements has probability $(j)_a(m-j)_b/(m)_{a+b}$ for falling factorials. This is a polynomial of degree at most $a+b$.

Choose $t+1$ integers $j_\ell=\lfloor m/2\rfloor+(\ell-\lfloor t/2\rfloor)\lfloor\sqrt{m/t}\rfloor$, $0\le\ell\le t$. For large $N$, $t=o(m)$, and all are interior at distance $O(\sqrt{mt})$ from the centre. The central binomial mass is at least $1/(m+1)$, and multiplying ratios of consecutive masses gives $B(j_\ell)\ge \exp(-O(t))/(m+1)$: the log loss at distance $a$ is $O(\sum_{u=1}^{a+1}u/m)$.

Write $L_\ell$ for the Lagrange basis at these nodes. Then
$$
\sum_\ell |L_\ell(m)|\le
\left({m\over \lfloor\sqrt{m/t}\rfloor}\right)^t{2^t\over t!}
\le (C\sqrt{m/t})^t
$$
by $t!\ge(t/e)^t$. By interpolation the signed measure
$\delta_m-\sum_\ell L_\ell(m)\delta_{j_\ell}$ annihilates all polynomials of degree at most $t$. Add $\rho$ times this signed measure to $B$, taking $\rho=\min_\ell B(j_\ell)/(1+\sum_\ell |L_\ell(m)|)$. This is a probability law satisfying (1). Choose the set of matches uniformly given its size.

For any $I$ of size at most $h$ mix the vertex laws with coefficient $1/h$ per $i\in I$, filling the remaining weight with fair signs and the empty set. In component $i$ select $i$ alone on an event of probability exactly $\rho$ contained in the event of complete agreement, using an independent coin if needed. The vertex expectations on $I$ are all $\rho/h$. All components have identical test means. This proves membership in (1) of the companion note, including when $I$ is a clique. Since $\log(m/t)=(k-1+o(1))\log\log N$, summing over vertices gives the claimed exponent. This argument relies on allowing a separate law at each $I$.

## 3. A global orientation inequality and its model value

For a fixed orientation $u$ let $s_{ip}(u)\in\{\pm1\}$ be $+1$ for agreement with vertex $i$ at $p$ and $-1$ otherwise, and $j_i(u)$ the number of agreements. Let $a=\lfloor t/2\rfloor$,
$$
K=\sum_{l=0}^a\binom ml,\qquad
P(j_i(u))=\left({1\over K}\sum_{\substack{A\subseteq P_*\\|A|\le a}}
\prod_{p\in A}s_{ip}(u)\right)^2. \tag{2}
$$
For each $l$ the inner degree-$l$ sum is $\sum_{b=0}^l(-1)^b\binom{m-j}{b}\binom{j}{l-b}$, so $P$ has degree at most $t$ in $j$. It takes values in $[0,1]$ on the grid, with $P(m)=1$.

Every feasible point of $P_{h,t}$ satisfies
$$
 \sum_i x_i\ \le\ \max_u\sum_i P(j_i(u)). \tag{3}
$$
Indeed $[i\in S]\le P(j_i(u))$ for legal outcomes. The expectation of the right side for one vertex is linear in the listed tests by expanding (2): each monomial uses at most $t$ bits, and a sign is twice its positive event minus one. Thus one may add all the inequalities on the **same** $z$. There is at least one true distribution realizing this $z$ by the projection constraint with $I=\varnothing$, so its expectation of the sum is bounded by the maximum. No common law for all $x_i$ was used.

In the random model, conditional on the surviving vertex set, for each fixed $u$ all match signs are independent fair across primes and vertices. Distinct sign monomials are orthogonal, so $\mathbb E P=1/K$. Let $B_*=\sum_{p\in P_*}(p^2-1)/2=O((\log N)^{3k})$. By independence, $e^x\le1+(e-1)x$ on $[0,1]$, and a union bound over $2^{B_*}$ strings, with probability at least $1-N^{-2}$,
$$
\max_u\sum_i P(j_i(u))\le(e-1)N/K+B_*\log 2+2\log N. \tag{4}
$$
The elementary binomial estimates $(m/a)^a\le\binom ma\le K\le(em/a)^a$ give $K=N^{c(k-1)/2+o(1)}$. This finishes the model proof.

## 4. A single distribution on orientations defeats all symmetric low-degree scores

Take $W$ as in the finite lift. For each $i\in W$ let $P_i$ be a polynomial of degree at most $t=o(\log N)$, with $P_i(j)\ge0$ on $0,\ldots,m$ and $P_i(m)\ge1$. We show
$$
\max_u\sum_{i\in W}P_i(j_i(u))\ \ge\ N^{1/2-o(1)}. \tag{5}
$$
No boundedness above or square representation is needed.

**A biased starting orientation.** Put $i=x^2+1$ with $x$ even, $1\le x\le R=\lfloor\sqrt{N-1}\rfloor$. For each odd prime $p$, first work modulo $p$. For the image of $x^2+1$, select a side in each nonzero pair $\{a,-a\}$: if only one member is in the image select it, otherwise select either. Count an output zero as a loss. The fraction of residues $x$ giving agreement is $3/4+O(1/p)$, uniformly in those choices. To see it, the image has $(p+1)/2$ elements, each with two preimages except 1. The intersection with its negative has size $p/4+O(1)$ because
$$
\#\{(x,y):x^2+y^2=-2\}=p-\chi(-1).
$$
Here $\chi$ is the quadratic character with $\chi(0)=0$: counting $(x,z)$ with $z^2=x^2+2$ via $(z-x)(z+x)=2$ gives $\sum_x\chi(x^2+2)=-1$. The intersection count follows by dividing the displayed count by four up to the two exceptional values. Among nonzero image elements one loses one per double-covered pair, hence the stated fraction. Lift the selections to pairs modulo $p^2$ by reduction modulo $p$, choosing arbitrarily on nonzero multiples of $p$.

Across even $x\le R$, the sum of the $m$ lower agreement indicators (zero output modulo $p$ always scored zero) has mean $(3/4+o(1))m$ and variance $O(m)+O(m^2 y^2/R)=o(m^2)$. This follows from class counting with error $O(p/R)$ for a single prime and $O(pp'/R)$ for two distinct primes by CRT, since 2 is invertible. Thus all but $o(R)$ even $x$ have at least $0.7m$ agreements whenever the labels are defined.

There are $\gg R$ even $x$ with $x^2+1$ squarefree. Each odd prime contributes at most two roots modulo $p^2$ by lifting, hence excludes at most $R/p^2+2$ even $x$. Sum over $p\le R+1$, using $\pi(R+1)=o(R)$ as proved in the companion note and $\sum_{p\ge3}p^{-2}\le\sum_{n\ge3}n^{-2}<1/2$. Such $i$ are in $W$ and distinct. Fix the lifted orientation $u_0$. We have found $\gg\sqrt N$ vertices with $l_i=j_i(u_0)\ge0.7m$.

**Spread the bias over a grid.** Use a single random experiment for all vertices. Choose a flip probability uniformly from $\{0,1/m,\ldots,1\}$ and independently flip each orientation bit of $u_0$ with this probability. For any one of the indicated vertices and any integer $j\in[0.55m,0.65m]$,
$$ \Pr(j_i(u)=j)\ \ge\ m^{-C} \tag{6}$$
for some absolute $C$ and large $N$. Indeed choose the grid point $p'$ nearest $(l_i-j)/(2l_i-m)$, which lies in a fixed compact subinterval of $(0,1)$, and costs $1/(m+1)$ in probability. The resulting number of matches is $l_i-U+V$, where $U,V$ are independent binomials of sizes $l_i,m-l_i$ and bias $p'$. Take $V$ at a mode and $U=l_i+V-j$. The requested $U$ is within 3 of its mean and is in range for large $m$. The mode probability of each binomial is at least $1/(m+1)$ and a bounded number of steps near the mean for $U$ costs at most an absolute factor by consecutive probability ratios. The case $m-l_i=0$ uses $V=0$. This proves (6).

**Interpolation.** Choose $t+1$ equally spaced integers in the last interval with spacing $\gg m/t$ for $t\ge1$. The same Lagrange calculation as in §2 bounds the sum of the absolute basis values at $m$ by $C_1^t$. Each $P_i$ therefore takes a value at least $C_1^{-t}$ at one of these nodes. For $t=0$ this is immediate. Using (6) and nonnegativity, the expected sum over the indicated vertices is at least $\gg\sqrt N m^{-C} C_1^{-t}=N^{1/2-o(1)}$. This proves (5).

This obstruction applies to the bound (3) and its stated generalization. It does **not** give a feasible point of $P_{h,t}$ at the larger widths, nor a large stable set. The biased family only has partial agreement.

## 5. The remaining integrality question

An orientation test that controls only how many primes match cannot solve the integer problem at these degrees. A candidate replacement can use coefficients depending on the prime subset and the vertex, or a genuine joint condition on a set of vertices. One initial proposal, ruled out in §9, was the following. On a specified vertex family $U$ one may score only those $p$ at which the opposite label is also represented in $U$. This discards the free agreements of the shifted-square example. To use it globally requires controlling the exceptional subfamilies after *each* restriction. In particular it remains to exclude an adaptively chosen family of polylogarithmically many mutually compatible vertices. No such estimate follows from (4).


## 6. The endpoint for $k\ge3$

Let $L=\log N$ and assume $c=2/(k-1)$. Now $a=L/((k-1)\log L)+O(1)$. Taking $n=\lfloor y/2\rfloor$ in the central binomial argument in §1 gives
$$
m\ge(\log 2-o(1))L^k/(k\log L).
$$
Since $a=o(m)$, elementary integral bounds on $\log(a!)$ and summation of $\log(1-j/m)$ for $0\le j<a$ give
$$
\log K\ \ge\ a(\log(m/a)+1)-O(\log(2a)+a^2/m)
\ \ge\ L+a(1+\log((\log 2)(k-1)/k)-o(1)).
$$
The term from rounding $a$ is $O(\log L)=o(a)$. For $k\ge3$, $e(\log 2)(k-1)/k>1$, so $N/K=o(1)$ and (4) proves the endpoint bound. This uses the specified natural-log cutoff; a larger set of primes can always be restricted to these.

## 7. Exact dual formulation of the missing estimate

For the version of (1) in the orientation note with **one** vertex per projection ($h=1$, dropping edge constraints unless separately imposed), define $E_i$ to be the cylinder of orientations satisfying all tested requirements of vertex $i$. Let $V_t$ be the space of real multilinear polynomials of degree at most $t$ in *all* orientation signs, restricted to the Boolean cube. Then the optimum is exactly
$$
\min_{\substack{Q_i\in V_t\\Q_i(u)\ge[ u\in E_i]\ \forall i,u}}
\ \max_{u}\ \sum_i Q_i(u). \tag{7}
$$
This formulation permits dependence on unrequired bits. A family of such polynomials also upper bounds every stronger relaxation in the orientation note and the true stable number.

**Proof.** Write $v(u)$ for the vector of all nonconstant squarefree sign monomials through degree $t$. Equality of their expectations is equivalent to equality of all listed test expectations by Boolean expansion. Use a probability vector $\nu$ on orientations and for each $i$ another $\nu_i$ subject to $\mathbb E_{\nu_i}v=\mathbb E_\nu v$. The maximum objective at fixed laws is $\sum_i\nu_i(E_i)$, since in the single-vertex projection one may select $i$ exactly on $E_i$. Dualize the equality constraints with vectors $b_i$ multiplying $\mathbb E_\nu v-\mathbb E_{\nu_i}v$. The finite LP is feasible and bounded. Its dual minimum is
$$
\min_{b_i}\left[\max_u\sum_i b_i\cdot v(u)
+\sum_i \max_w\big([w\in E_i]-b_i\cdot v(w)\big)\right].
$$
The second maxima are the smallest allowed constants of the $Q_i$ with coefficients $b_i$, giving (7). Equivalently this is the finite LP with one nonnegative mass variable per orientation for each law. $\square$

The direction suggested by (5) and (7) is to ask for a **non-symmetric** orientation certificate. Searching only the scores from (2) discards precisely the arithmetic identity of the primes. Even (7) at full width sees only tested primes. Lower bounds on this dual alone need not apply to the graph with further edges.


## 8. Splitting primes into a fixed number of large blocks is still insufficient

Let $P_*$ be partitioned, independently of the vertex, into $b$ blocks of sizes $m_j$ where $b$ is fixed, $\min_j m_j\to\infty$ and $t=o(\min_j m_j)$ as well as $t=o(\log N)$. Scores may now be vertex-dependent nonnegative polynomials on the product grid of block agreement counts, of degree at most $t$ in each count, and at least 1 at the all-match endpoint. The lower bound (5) still holds.

Indeed the mean and variance in §4 hold within each block with $m$ replaced by $m_j$: the average of $1/p$ tends to zero on any growing set of distinct primes. Only $o(R)$ even $x$ fail the $0.7m_j$ condition in any block by a finite union. Draw flip probabilities independently per block as in §4. For each of the retained vertices the probability of every grid point in the product of the intervals $[0.55m_j,0.65m_j]$ is then at least $m^{-O(b)}$. Tensoring the univariate Lagrange evaluations shows that the sum of absolute coefficients at the all-match endpoint is at most $C_1^{bt}$. The expected value of each score under this one global distribution is therefore at least $m^{-O(b)}C_1^{-bt}=N^{-o(1)}$. This proves the assertion. Section 9 treats partitions chosen separately for each vertex.


## 9. Arbitrary vertex-dependent partitions: shifting the square family

This strengthens §§4 and 8. In particular it closes the proposed count-only test in §5 where the set of primes with a conflict is determined in advance for each vertex.

**Theorem B.** For *each* $i\in W$ separately partition any subset of $P_*$ into at most $b$ disjoint groups, where $b$ is fixed. Groups may be empty or small and may depend on the entire vertex and graph. The score for $i$ is a real polynomial $Q_i$ in the match counts of those groups with degree at most $t=o(\log N)$ in each variable, nonnegative on the product grid of integer counts and at least 1 at the all-match endpoint. Then
$$
\max_u\sum_{i\in W} Q_i(\text{group counts at }i,u)\ \ge\ N^{1/2-o(1)}. \tag{8}
$$
In particular this holds if each vertex uses only its selected conflict primes, or any two complementary groups. Coefficients and partitions are fixed before $u$ is chosen. We allow all choices of $u$, without imposing the presence of any vertex.

**Step 1. A common shift.** Use $i\in W\cap[N/2,N]$, a set of size $\gg N$ by the same elementary sieve as in the finite lift. For each such $i$ and $1\le z\le Z=\lfloor\sqrt N/2\rfloor$ set $C=i-z^2$, so $1\le C\le N$. For any fixed $C$ define a random initial orientation. At a pair $\{a,-a\}\bmod p^2$ favour the unique side, if there is one, whose reduction modulo $p$ minus $C$ is a nonzero square. In a tie of either kind toss a fair coin. Use independent coins on all pairs and primes.

Fix $i$ first, vary $z$ uniformly, and use the orientation at the corresponding $C$. At $p\nmid i$, the required side minus $C$ equals $z^2$ and the other equals $z^2-2i$ modulo $p$. For uniform $z\bmod p$ the probability of agreement is $3/4+O(1/p)$, uniformly in $i$. Indeed $\sum_z\chi(z^2-2i)=-1$ by $(z-a)(z+a)=2i$, and $z=0$ and the roots of $z^2=2i$ contribute $O(1/p)$. Away from these exceptions a nonsquare on the other side gives agreement and a square gives a tie. For two distinct primes the ideal joint means factor by CRT and independent tie coins. The joint error on the actual interval for $z$ is $O(y^2/Z)$ by class counting.

Delete primes dividing $i$ temporarily from its groups. Their total number is $o(\log N)$ uniformly, since $i\ge\omega(i)!$. For any remaining group of size $n\ge1$ the mean count is $3n/4+O(\log(2n)+ny/Z)$ by the harmonic sum over distinct primes, and its variance is $O(n+n^2 y^2/Z)$. By Chebyshev and a union bound, with probability at least $1/2$ over $z$ and the coins, **every** remaining group has count $l$ satisfying
$$ |l-3n/4|\le C_b\sqrt n. \tag{9} $$
Here $C_b$ is a fixed constant; no uniformity over all possible partitions at once is needed.

Sum this probability over the $\gg NZ$ pairs $(i,z)$, grouping them by $C$. Choose one $C$ and one outcome of its tie coins with $\gg Z$ good pairs. For a fixed $C$ these pairs have distinct $i=C+z^2$. Thus one orientation $u_0$ serves $\gg\sqrt N$ vertices with their respective partitions. Squarefreeness was imposed on $i$ before changing variables, so no estimate for squarefree values at a specified shift is needed.

**Step 2. Simultaneous noise.** Choose a number $v$ uniformly from $bt+1$ equally spaced nodes in $[0.55,0.65]$ (one midpoint for $t=0$). Independently flip every bit of $u_0$ with the *same* probability $p'=2(0.75-v)\in[0.2,0.4]$. This is a common law, even for incompatible partitions.

Fix one good vertex. Within its groups require all deleted primes to match. Also require all primes in groups of remaining size $n\le C'_b(t+1)$ to match, taking $C'_b$ a large constant depending only on $b$. This costs a factor at least $0.2^{\omega(i)+b C'_b(t+1)}=N^{-o(1)}$ for each node. In every larger group the new remaining count is $l-U+V$, where $U,V$ are independent binomials of sizes $l,n-l$ and bias $p'$. Its mean is $vn+O_b(\sqrt n)$ by (9).

For each such group take $t+1$ consecutive integers beginning at $\lfloor vn\rfloor$. They lie in $[0,n]$. Each has probability at least
$$ (n+1)^{-2}\exp(-O_b(1+t^2/n)) \tag{10} $$
conditional on the node. To see this take $V$ at a mode and set $U$ to realize that integer. The requested $U$ lies within $O_b(\sqrt n+t)$ of $lp'$ and stays in the interior at distance $\gg n$ from its endpoints for large enough $C'_b$. Along the path from the mode of $U$, the log loss at distance $a$ per step is $O((a+1)/n)$ by the binomial mass ratios. The two mode probabilities each exceed or equal $1/(n+1)$. This proves (10). All these choices for one vertex involve disjoint bits, so every grid point in the product of the selected nodes, with the forced matches included, has probability at least $N^{-o(1)}$ at this $v$. The bound is uniform since $b$ is fixed and $n\le(\log N)^k$.

**Step 3. Two interpolations.** In $Q_i$ put the small groups at the all-match endpoint and set each remaining variable to its number of deleted primes plus $vn$. This gives a polynomial $R_i(v)$ of degree at most $bt$, with $R_i(1)\ge1$. The Lagrange estimate in §4 gives $|R_i(v)|\ge\exp(-O_b(t))$ for some global node. Although this value is at real arguments, local interpolation on the consecutive integers from Step 2 costs at most $(t+1)^t 2^t/t!\le\exp(O(t))$ per nonconstant variable, using coefficient sum 1 when $t=0$. Hence some point on the integer product grid has score at least $\exp(-O_b(t))$, using nonnegativity on that grid. Combining (10), the forced matches and the choice of global node, every good vertex has expected score at least $N^{-o(1)}$ under the same experiment. Summation gives (8). $\square$

The proof still works on any predetermined subset of $W\cap[N/2,N]$ of cardinality $N^{1-o(1)}$. Vertex-dependent partitions with a bounded number of groups therefore cannot remove this obstruction by first trimming a small exceptional set. Genuinely different coefficients at many primes, orientation-dependent choices of groups, or constraints on simultaneous vertex selections remain outside the conclusion.


**Corollary (arbitrary positive sums).** The score at each vertex may be any finite sum of nonnegative scores of the preceding kind, with a different grouping for every summand, provided the sum at the all-match endpoint is at least 1. The number of summands is unrestricted. Here $b$ and the degree bounds are uniform.

Indeed draw $C$ uniformly from $1,\ldots,N$, then the tie coins and the common noise of Steps 2–3. For each fixed $i\in W\cap[N/2,N]$ and each fixed grouping the probability that $C=i-z^2$ for some $1\le z\le Z$ and that (9) holds is at least $Z/(2N)$, since the shifts are distinct for that $i$. Conditional on this event the rest of the proof gives expected value at least $N^{-o(1)}$ times the individual endpoint value (a zero endpoint needs only nonnegativity). This is one law independent of the grouping. Summing expectations first over summands and then over vertices proves (8). No simultaneous success event for all groupings is required.

In particular, nonnegative combinations of low-width conjunctions alone cannot furnish the desired bound by (7). The obstruction is stronger than one for a single symmetric test, but arbitrary nonnegative low-degree polynomials need not be given in this decomposed form.

