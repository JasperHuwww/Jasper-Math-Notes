# Explicit orientations and exact local integer hulls

Local proof draft, 2026-12-27. Self-audit only. Depends on the [finite lift](lsplus-fibres.md) and [integer variance estimate](lsplus-transfer.md).

## 1. Which additional information is being tested?

Consider the labelled independent set problem of §1 of the finite lift. Pick a set $P_*$ of the primes. Introduce one bit for each unordered nonzero antipodal pair $\{a,-a\}$ at each $p\in P_*$. A bit chooses one member of its pair. Call the entire string $u$. A legal integral assignment consists of a stable set $S$ and bits $u$ selecting the labels of every member of $S$. Every stable set extends to such an assignment.

Fix $t\ge1$ and $h\ge2$. For **every** Boolean function $f$ of **any** at most $t$ of the bits introduce a coordinate $z_f=f(u)$, including individual bits. Repeated primes are allowed among the queried bits. The vertex coordinates are $x_i=[i\in S]$. Define the following polytope $P_{h,t}$ in these coordinates. For every set $I$ of at most $h$ vertices, require
$$
(x_I,z)\ \in\ \operatorname{conv}\{(( [i\in S])_{i\in I},(f(u))_f):\ (S,u)\text{ legal}\}. \tag{1}
$$
In each constraint the entire $z$ vector is present, with arbitrary linear inequalities available on that projection. The realizing distributions may depend on $I$. Only the coordinates displayed in (1) are shared. The base implies the edge LP, and its Boolean points are legal. We apply $N_+$ to **all** coordinates, including the $z_f$. The objective remains $\sum_i x_i$. No polynomial size assertion is intended.

**Theorem O.** In the integer problem, take $P_*$ to be all odd primes through $(\log N)^k$ for fixed $k>1$ and take $h=\lfloor N^\delta\rfloor$, $t=\lfloor c\log N/\log\log N\rfloor$ with
$$
c,\delta>0,\qquad \delta+c(k-1)<1/10.
$$
For $r\le\lfloor\log N\rfloor$,
$$
\max_{(x,z)\in N_+^r(P_{h,t})}\sum_i x_i\ \ge\ N^{2/5-o(1)}. \tag{2}
$$
Here we may work on $W$ or on the full graph, ignoring 2 in the orientation bits. Set all vertices outside $W$ to zero in the construction. All edges on $W$ are represented by odd primes. In the independent hash model the analogous value is at least $N^{1/2-o(1)}$ with high probability for $h=N^{o(1)}$ and $t=o(\log N/\log\log N)$, with $2\le h$, $1\le t$.

Thus even exact feasibility of every indicated projection, together with these Boolean tests and this many lift rounds, leaves a polynomial objective. (1) does not impose a common distribution on the whole vertex set. The result gives no obstruction to adding global cuts linking many vertex coordinates, imposing further joint moments, or using the arithmetic of the labels in other ways.

## 2. Parameters and pinned assignments

Write $P$ for all odd primes used. Use the retained vertices from the corresponding theorem. Put $H=\sqrt N,X=N^{3/5}$ in the integer case and $H=X=\sqrt N$ in the random case. Write $T_q$ for the omitted equality bound from (2) of the finite lift. In either case $A_q(i)$ and $J_0 T_q$ are bounded by $C_N X/q$, $C_N=N^{o(1)}$ uniformly for $q\le H$, where $J_0$ is defined below. Indeed for integers $T_q=0$, since a different vertex cannot match modulo a square larger than $N$. For $N^{2/5}<q\le\sqrt N$ use $A_q(i)\le 1+ N^{o(1)} N/q^2$ by counting witnesses and their square divisors, giving the required extension of Theorem II. In the random case $J_0=N^{o(1)}$. For the integer result one may instead keep an arbitrarily small fixed power loss in $C_N$ until the end.

Pin all orientation bits at $p\le w=\log N$ in $P_*$, retaining only compatible vertices. Uniform random pins retain in expectation at least $2^{-\pi(w)}$ of the vertices, so fix one such outcome. This loses $N^{o(1)}$: the primes in $(n,2n]$ divide $\binom{2n}n\le4^n$, giving $\pi(w)\ll w/\log w$ by dyadic summation. The retained set $V_0$ has size $N^{1-o(1)}$. If needed, take $N$ large enough that $w$ is below the test cutoff. Each remaining free bit has prime $>w$.

Put $K=\sum_{j=0}^t\binom{|P_*|}{j}$ (out-of-range terms zero) and choose a power of two $J_0$ with $K<J_0\le 2K$. We use
$$
h J_0\ \le\ N^{o(1)}X/H,\qquad 2^t=N^{o(1)}.
$$
For the integer parameters $K\le N^{c(k-1)+o(1)}$ follows from $\sum_{j\le t}\binom nj\le(en/t)^t$ for $t\le n$ by the binomial theorem, using $n=\lceil(\log N)^k\rceil$. For the random parameters $K=N^{o(1)}$.

A state consists of the following data.
* A partial pinning extending the initial pins. All free bits have independent fair means, with $z$ the expectation vector of all tests under the independent fair law on free bits.
* A fixed stable set $S$ of vertices with coordinates 1, all its test labels pinned correctly. A set $U\subset V_0\setminus S$ of active vertices avoiding all neighbours of $S$ and compatible with the pins. Every other vertex has coordinate zero.
* A squarefree $q\le H$ supported on $P$ such that $U$ is contained in a single $q$-fibre. At primes dividing $q$ in $P_*$ the labels of all members of $U$ must be pinned. We allow $U=\varnothing$.

We will prove that at level $m$ all such states are feasible with any active coordinates between 0 and $1/D_m(q)$, keeping $z$ unchanged. It suffices to show feasibility at the constant upper value, since states with subsets of $U$ active have the same $z$ and the box is the convex hull of its corners.

Take $L(q)=C'_N X/q$ sufficiently large that
$$L(q)\ge 4h J_0+4K+4C_N X/q+ 2^t(J_0+C_N X/q)+2.$$
One can choose $C'_N=N^{o(1)}$ up to the preceding fixed power loss. Define
$$
D_0=L,\qquad D_m=L+\lambda F D_{m-1},\qquad \lambda=\exp(t/w),
$$
with $F$ from the finite lift. In particular $D_m(q)\ge D_{m-1}(q)+J_0$. For $q\mid k$,
$$ D_m(k)\le(q/k)D_m(q). \tag{3}$$
Indeed $D_m=\sum_{j=0}^m\lambda^j F^j L$, and for each $j$ the relative extensions of $k$ in formula (4) of the finite lift form a subset of those of $q$. Also $\lambda^r=\exp(O(t))=N^{o(1)}$. The same product estimate as in that formula gives $D_r(1)\le XN^{o(1)}$.

## 3. A small distribution for a prescribed vertex

For active $i$, denote by $z_i^+$ the test expectations after pinning its remaining required bits and leaving other free bits fair. There is a feasible expectation vector $w_i$ of tests under the current pins such that
$$ z=J_0^{-1} z_i^++(1-J_0^{-1})w_i. \tag{4}$$
The required bits involve at most one per prime. On these bits only, choose a uniform binary seed of length $\log_2 J_0$ and use one linear form per required bit, translated so seed zero gives the required assignment. There exist forms with every at most $t$ of them independent. Indeed for random forms each nonempty subset of size at most $t$ has zero sum with probability $1/J_0$, and there are at most $K-1$ subsets. Take all other free bits independent fair, independent of the seed. This law agrees on every test with the original fair law. Conditioning on zero or nonzero seed proves (4), also when there are no required free bits.

At level zero, for each $I$ in (1) use a mixture over $i\in I\cap U$ with coefficient $J_0/D_0(q)$ each. In component $i$ use the preceding law and add just $i$ to $S$ when the seed is zero. In the remaining mass select $S$ alone with the fair law. Each component has the required test means, and the vertex means on $I$ are correct. The total mass used is at most 1. This proves the base.

## 4. A single PSD matrix coupling all tests to the active vertices

For $i\in U$ let $g_i$ be the density of the law pinning its remaining required bits relative to the free fair law. With the bits encoded as independent signs $u_b$, it is
$$ g_i(u)=\prod_{b\ {\rm required\ and\ free\ at}\ i}(1+\sigma_{ib}u_b) $$
where $\sigma_{ib}$ is the required sign. Let $g_i^{\le t}$ be its expansion in sign monomials restricted to degree at most $t$. Inner products with every test and the constant agree with those of $g_i$, since a function of $t$ bits has degree at most $t$ on the Boolean cube.

Form the product kernel on $U$ of §1 of the finite lift, with the following changes. Omit primes dividing $q$. For $p\in P_*$ zero the signed basis vector at a vertex when the corresponding bit is pinned, so that $M_p$ then has a zero row and column there. For supports contained in $P_*$ of size at most $t$, retain the whole matrix $Y_a$, including its diagonal (the empty support gives the all-ones matrix). On other supports prune isolated diagonal entries as before. Call the result $X_U$.

The sum of the retained small test supports is exactly $\operatorname{Gram}((g_i^{\le t})_{i\in U})$. Each shared free bit gives the signed product of the required signs, and each monomial uses at most one bit per prime in a given $g_i$. Thus $X_U\succeq\operatorname{Gram}((g_i^{\le t})_{i\in U})$, its diagonal is at most $K+A_q(i)$, and it has nonnegative off-diagonal entries. Opposite labels between active vertices cannot occur on a pinned bit or a prime of $q$, so entries on edges are zero. Elsewhere the off-diagonal formula counts those equality extensions of $q$ where the new equalities occur only at untested primes or free bits. This is bounded by the unrestricted formula (1) of the finite lift.

Pad the diagonal to $D=D_m(q)$ giving $Z$. Use a Gram matrix of the constant 1, every test $f$, and the active vectors $g_i^{\le t}/D$ augmented in an orthogonal space by vectors realizing $(Z-\operatorname{Gram}((g_i^{\le t})_{i\in U}))/D^2$. The inactive vertices have zero vectors and pinned vertices in $S$ use the constant vector. Its active block is $Z/D^2$, active-test entries are $(z_i^+)_f/D$, and row zero equals the diagonal since $f^2=f$. This specifies a joint PSD lift even for tests involving multiple bits of a single prime.

## 5. All normalized columns at level $m\ge1$

Write $D'=D_{m-1}$. The full vector itself is feasible at the preceding level by the induction hypothesis. This handles fixed coordinates and constant tests. Zero first-coordinate columns are zero by PSD. We check both normalized branches for every other column.

**Vertex selected.** Pin the test labels of $i$, add it to $S$, and restrict to $U'=U\setminus N[i]$. The new test vector is $z_i^+$. For each extension $q\mid k$, $k\le H$, use the inductive point on $U'\cap\{j:i\equiv_k j\}$ with coefficient $D'(k)/D$. Each newly required bit for $k$ is pinned by $i$. For each equality term beyond $H$ at $j$, include a component of weight $J_0/D$. This is a true distribution: use the law of §3 for $j$ **under the new pins**, adding $j$ to $S\cup\{i\}$ only on seed zero. It has test means $z_i^+$ and conditional marginal $1/J_0$ at $j$. Legal integral points survive every level by the rank-one lift. In particular these components need $J_0$ times the cost of the edge-only singleton construction. This is why the integer recursion was extended to $\sqrt N$.

The total weight is bounded by $((FD')(q)+J_0 T_q)/D\le1$. Fill with the legal set $S\cup\{i\}$ alone at the new test means. The active coordinates dominate $Z_{ij}/D$ off $i$ by the kernel comparison in §4. Excess at an individual coordinate may be removed by decreasing that coordinate in each component, using the inductive box or deleting $j$ from integral outcomes. This preserves $z_i^+$ and the fixed vertices.

**Vertex excluded.** The desired test means are
$$
(Dz-z_i^+)/(D-1)
=\frac{D-J_0}{D-1}\,z+\frac{J_0-1}{D-1}\,w_i.
$$
Use the original state without $i$ at the previous level for the first component and $S$ alone with the test law of $w_i$ for the second. The available marginal at every other active $j$ is at least $1/(D-1)$ by $D-J_0\ge D'(q)$. The requested $(D-Z_{ij})/(D(D-1))$ is nonnegative by the two-by-two minors, and at most $1/(D-1)$. Again use the box.

**Test or its complement.** Take either event of positive probability under the free fair law. The normalized test coordinates are the conditional means of all tests by the common Gram matrix. Decompose the event into assignments to the at most $t$ queried free bits, with their conditional probabilities. On an assignment, pin those bits and discard incompatible active vertices. For each compatible $j$ the required active coordinate for this component is $2^{a_j}/D$, where $a_j$ counts the queried free bits required by $j$. This follows by conditioning the fair law on the required bits of $j$, or equivalently taking the mean of $g_j$ on this assignment. The low-degree truncation gives the same answer because the assignment indicator has degree at most $t$.

Expand $2^{a_j}$ over subsets of the matching queried bits. For each subset $R$ of queried bits with distinct primes, take the compatible vertices requiring all its bits with the assigned signs. If nonempty they form a subset of a single $k$-fibre for $k=qe$, $e=\prod_{b\in R}p_b$: queried bits at primes of $q$ cannot be required since those labels are pinned. For $k\le H$ use the induction point on this subset with coefficient $D'(k)/D$, keeping all newly assigned test bits pinned. By (3) the sum of these coefficients, including the empty subset, is at most
$$
{D'(q)\over D}\prod_{b\ {\rm queried\ free}}(1+1/p_b)
 \le {\lambda D'(q)\over D}.
$$
Repeated primes in the query cause no problem: subsets with two distinct bits at the same prime have empty vertex intersection.

For $k>H$, each nonempty subset of vertices just constructed has size at most $1+T_q$. Pick one member and count all others by the omitted equality at $k$ in its row. Use the legal seed component of §3 for each vertex separately with weight $J_0/D$ under the new pins. The total additional coefficient is at most $2^t(J_0+C_N X/q)/D$. Thus the mass budget holds by the choice of $L$. Fill unused mass with $S$ alone at the newly pinned law. Summing over assignments realizes the entire normalized column, including complements of nonmonotone tests.

This proves the induction. Start with $S=\varnothing$, $U=V_0$, the initial pins and $q=1$. The objective $|V_0|/D_r(1)$ proves (2) and the model assertion. $\square$

## 6. Consequence for attempts at the original problem

One may impose any valid inequality involving the full set of these test coordinates together with at most $h$ vertex coordinates at the base, including inequalities using the integrality of each such local projection. The proof still applies. The gap indicates a specific missing requirement: different local distributions need to agree on a much larger object than the listed expectations. In particular $P_{h,t}$ does **not** encode the Sidon property, a common law for all the vertex variables, or feasibility of a globally specified population size. No impossibility statement for such strengthenings follows.


### Model extension at constant times the width scale

The same proof in the model allows $t=\lfloor c\log N/\log\log N\rfloor$ with $c>0$ fixed and $h=N^{o(1)}$, if one accepts
$$\max\sum_i x_i\ \ge\ N^{1/2-c(k-1)-o(1)}$$
through $\lfloor\log N\rfloor$ rounds. Indeed take $H=\sqrt N$ and **increase** $X$ to $N^{1/2+c(k-1)}$. The bound for $A_q(i)$ from the model proof remains available at its original scale, while $J_0 T_q$ and $h J_0$ fit the enlarged scale since $J_0\le N^{c(k-1)+o(1)}$. The factor $\lambda^r$ remains subpower. Thus for $c<1/(2(k-1))$ the objective is still polynomial. Together with [the base upper bound](orientation-width.md) this pins down the order of the width needed in this model after these rounds. The leading constant for the lifted polytope is open.

