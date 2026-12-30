# Exact selected lifts on many primes and square products on closed walks

Local proof draft. The [single-prime test](sidon-lift-windows.md) is weak on a matching of singleton residue classes. Here the graph collects selected lifts from many primes. Its marked edges have an **actual** prime dividing the sum. When the forbidden square-divisibility condition holds, that prime has valuation one. No private-prime condition, no distinctness of the primes on a walk and no Sidon property are required.

The square-walk count, detection criterion and statements about abstract quadratic signs below are unconditional. Testing at actual small primes uses quadratic GRH in §4. The endpoint selections are common across the marked primes. The digit profile is chosen before the second-prime test.

## 1. General marked multigraph

Take two copies of $A\subseteq [1,N]$, $M=|A|>0$. Use a bipartite multigraph with a marked prime $p_e$ at each edge $e=(x,z)$, satisfying $p_e\mid n_e=x+z$. Degrees on both sides are at most $D$, and degrees at any one vertex with the **same mark** at most $J$. Parallel edges count throughout. Let $B$ be the maximum, over the edges, of the number of distinct primes from the set of possible marks dividing $n_e$. For a band $(y/2,y]$ one can take $B\le L/\log(y/2)$ with $L=\log(2N)$. A bad edge has $p_e^2\mid n_e$. Use $b$ for the number of bad edges. Put $n=2M$ and assume $D\ge1$.

Write $Z_{2s}$ for the number of rooted oriented closed walks of length $2s$ whose edge labels $n_e$, counted with their multiplicities on the walk, have square product. Let $U$ be the maximum edge multiplicity across all marks. For fixed $s\ge2$ and $U\le J$,
$$
 \boxed{Z_{2s}\ \ll_s\
 n J D^{2s-1} \left(\frac{BJ}{D}\right)^{s-1}
       + b J D^{2s-2}.} \tag{1}
$$
In general replace the two **outer** factors $J$ in (1) by $U$. The bound for any multiplicity is
$$
 Z_{2s}\ll_s n U D^{2s-1}(BJ/D)^{s-1}+b U D^{2s-2}.
 \tag{2}
$$
Here $U\le BJ$ since every mark must divide $n_e$. Alternatively, replacing the whole family of parallel edges at a pair by one chosen marked edge gives $U=1$ for the resulting graph only.

**Proof.** First count walks without bad edges. If the product is a square, for each position $i$ there is some *different* position $f(i)$ whose label is divisible by $p_{e_i}$. Indeed the marked position contributes exactly one to that valuation. This remains true for repeated edges. Fix one of the at most $(2s-1)^{2s}$ possible maps $f$. It has no loops. Cut the cycle at a position of indegree at most one, reserving that edge for closure. After deleting this position there are at least $2s-2$ arrows between the other positions. In one of the two linear orders along the remaining path at least $s-1$ arrows point from a later position to an earlier one. These have distinct tails. Pick $s-1$ such tails.

Expose the remaining path in that order. There are $n$ choices of starting vertex and at most $D$ choices at each unrestricted step. At a selected tail the marked prime must divide the already known label at the head of its arrow. Hence there are at most $BJ$ choices of edge there. The reserved closing edge has at most $U$ choices because its endpoints are now fixed. The original root and orientation can be restored at bounded cost. This proves the first term of (2). For a walk involving a bad edge, start at a specified such position. There are $2b$ oriented choices, at most $D^{2s-2}$ continuations before closure, and at most $U$ closing choices. Sum over the $2s$ positions. This proves the second term.

Thus, for example, if
$$
 \frac{nU}{D}\left(\frac{BJ}{D}\right)^{s-1}=o(1)
 \quad\text{and}\quad Z_{2s}\ge cD^{2s}, \tag{3}
$$
there must be $\gg_{c,s}D^2/U$ incidences of actual $p^2\mid x+z$. This sufficient condition concerns the **joint** event. No lower bound of the size in (3) follows from the graph size by itself.

## 2. Open paths with prescribed endpoints

For each ordered vertex pair $i,j$ write $P_{ij}$ for the number of length-$s$ walks from $i$ to $j$. For any positive integer $m$ write $[m]$ for its rational square class. Count the paths of each product class by $P_{ij}(a)$, so $\sum_aP_{ij}(a)=P_{ij}$. Concatenating a path and the reversal of a second gives
$$
 \sum_{i,j,a} P_{ij}(a)^2=Z_{2s},\qquad
 \sum_{i,j}P_{ij}\le nD^s. \tag{4}
$$
In particular for **any** one proposed square class $a_{ij}$ per endpoint pair the fraction on the scale $nD^s$ correctly predicted is at most
$$
 \frac{\sum_{ij}P_{ij}(a_{ij})}{nD^s}
 \le \frac{\sqrt{Z_{2s}}}{D^s}. \tag{5}
$$
More generally lists of at most $h$ classes cost $\sqrt h$ on the right. When there are $\gg nD^s$ paths, $Z_{2s}=o(D^{2s})$ rules out any bounded list covering a positive fraction. This includes, for instance, a prescribed product of functions of the two endpoints modulo squares.

## 3. Signs with a pairwise mean estimate

Suppose a random completely multiplicative sign test $\psi$ of absolute value at most one, real-valued, satisfies
$$
 |\mathbb E\psi(m)|\le\epsilon
 \quad\text{for nonsquares }m\le(2N)^{2s}.
 \tag{6}
$$
Use fixed complex edge weights $g_e$ of modulus at most one. For **even** $s$,
$$
 \boxed{
 \frac1{nD}\mathbb E\sup_{|\alpha|,|\beta|\le1}
 \left|\sum_e g_e\alpha(x_e)\beta(z_e)\psi(n_e)\right|
 \le \left(\frac{\sqrt{Z_{2s}}}{D^s}+\sqrt\epsilon\right)^{1/s}.
 }\tag{7}
$$
To prove it, form the Hermitian matrix $H$ with upper-right block given by the sums of $g_e\psi(n_e)$ over the parallel edges and the adjoint as lower-left block. Other entries vanish. Let $u,v$ be the endpoint vectors on the two disjoint copies with entries conjugated as needed. By Cauchy–Schwarz and the spectral theorem applied to $v$,
$$
 |u^*Hv|\le\sqrt n\|Hv\|_2
 \le n^{1-1/s}(v^*H^s v)^{1/s}
 \le n^{1-1/s}\left(\sum_{ij}|(H^s)_{ij}|\right)^{1/s}.
$$
For each pair the squared path sum has expectation at most $\sum_aP_{ij}(a)^2+\epsilon P_{ij}^2$ by (6) and the edge weight bound. Taking the square root **before summing pairs**, using Cauchy–Schwarz on the first term only and (4), gives
$$
 \mathbb E\sum_{ij}|(H^s)_{ij}|
 \le n\sqrt{Z_{2s}}+\sqrt\epsilon\,nD^s .
$$
Jensen proves (7). This order of summation avoids an extra factor of $n/D$ on the small-prime error, which a direct trace estimate could lose.

Independent fair signs on the primes up to $2N$, extended multiplicatively, give the needed averages on all products of the edge labels with zero error. To meet (6) literally, take signs on all primes up to $(2N)^{2s}$. No arithmetic distribution assumption is needed for this version.

## 4. Application to exact lift graphs, including the Sidon scale

Take $y=L^k$ for fixed $k>2$ and $P\asymp y/\log y$ marked primes in $(y/2,y]$. Take $M\ge y^2$, put $W=M/y^2$ and suppose for each $p$ there is a selected $A_p\subseteq A$ with occupancy $\le C W$ per class modulo $p^2$. The subsets can vary with $p$ and no lower bound for their sizes is needed for an absolute error. At each $p$ and each $r\bmod p$ fix a digit $t_{p,r}$. Draw a marked edge for every ordered pair $x,z\in A_p$ with
$$
 x\equiv r\bmod p,\qquad x+z\equiv p\,t_{p,r}\bmod p^2 .
 \tag{8}
$$
This is one **exact** lift digit, even when $M\asymp y^2$. We may take arbitrary subgraphs. There is only one possible class for the partner on either side at each mark, so take $J=C' W$ with $C'=\max(1,C)$ and $D=PJ$. Here $U\le B$ as there is at most one edge per mark for a fixed pair. For $s=4$ the good-edge term in (2), divided by $D^8$, is
$$
 \ll \frac{M B}{P W}(B/P)^3\ll\frac{L^4}{y^2}=o(1).
 \tag{9}
$$
The choice $s=4$ permits all fixed $k>2$ even with parallel incidences. No independence of the marks on the same pair is assumed.

If all sums in $A$ are squarefree there are no bad edges. The same holds even without squarefreeness when all digits tested are nonzero. Taking $q$ uniformly on $(Q/2,Q]$, $Q=L^\ell$ for any fixed $\ell>2$, [the quadratic GRH test](sidon-private-characters.md) gives (6) with $\epsilon\ll_\ell L\log Q/\sqrt Q$ for the Legendre symbol $\chi_q$. Thus
$$
 \frac1{MPW}\mathbb E_q\sup_{\alpha,\beta}
 \left|\sum_{p}\sum_{(x,z)\ {\rm in}\ (8)}
             g_{p,x,z}\alpha(x)\beta(z)\chi_q(x+z)\right|
 \ll_{k,\ell,C}
 \left(\frac{L^2}y+\sqrt{\frac{L\log Q}{\sqrt Q}}\right)^{1/4}=o(1).
 \tag{10}
$$
The weights have the bounds of (7). The markings, digits, subgraphs and edge weights are fixed outside the $q$ average. The endpoint weights may depend on $q$ but are the **same across the marked primes**. In particular $Q=y$ is allowed. Edges with $p=q$ contribute zero then. The average contribution of edges with $q\mid x+z$ to the unsigned total is $O((L/Q)MPW)$ by the difference-budget argument applied to the nonzero sum.

If the graph has $\gg MPW$ edges, a positive fraction of the $nD^4$ possible length-four walks really occur. Indeed for its unweighted symmetric adjacency matrix $U_0$ with parallel multiplicities, $\mathbf1^\top U_0^4\mathbf1/n\ge(\mathbf1^\top U_0\mathbf1/n)^4$ by convexity on its spectral measure. Thus (5) and (9) give an **unconditional** nonprediction result on the actual walks, including endpoint-dependent lists of $o(y^2/L^4)$ square classes. If this conclusion fails on a fixed positive fraction of paths for a bounded list, (2) forces $\gg D^2/U$ incidences of actual $p^2\mid x+z$ in the chosen graph. In particular the implication can be applied to a mixed choice of zero and nonzero digits without assuming the desired exclusion.

## 5. When is a nonempty family of digits available?

For a chosen $A_p$ let $m_p(r)$ count the first residues. The number of ordered pairs in the coarse graph at $p$ is $\sum_r m_p(r)m_p(-r)$. If this is $\gg M^2/p$ on a positive proportion of the marked primes, then some choice of digits has $\gg MPW$ edges by averaging over the $p$ possible digits at each prime. Under the original squarefree-sum condition the zero digit contributes nothing, so the choices can all be nonzero. In fact one can choose a **common integer digit** $t\in\{1,\ldots,\lfloor y\rfloor\}$ and use it reduced modulo each marked prime, omitting primes dividing $t$. Each nonzero local digit occurs at least once. This gives the same order of magnitude across the whole band. This counting argument is compatible with (10), as it chooses the common digit independently of $q$.

The lower bound on coarse incidences need not hold on a prescribed subband, as in [the quartic obstruction](sidon-quartic-obstruction.md). In the absence of that bound (2) and (7) are still valid but may be vacuous. The marked walk criterion does not prove that the zero digit has positive mass. It says precisely what a failure of square-class dispersion on populated selected lifts would force.
## 6. Unconditional arithmetic tests with a varying multiplicative character

A different test is available **without GRH**, still using the actual integers and both digits. Let $Q/L\to\infty$ and choose $q$ uniformly from the primes of $(Q/2,Q]$. For any $a\ge1$ put
$$
 u_q(m)=m/q^{v_q(m)},\qquad \psi_{q,\chi}(m)=\chi(u_q(m)\bmod q^a)
$$
for a uniform multiplicative character of $(\mathbb Z/q^a)^\times$. The unit part is important here, since it is defined and nonzero even on multiples of $q$. For $a=2$ this includes testing $(x+z)/q$ at an actual sum of valuation one. The following unconditional estimate holds for every fixed even $s$:
$$
 \frac1{nD}\mathbb E_{q,\chi}\sup_{\alpha,\beta}
   \left|\sum_e g_{q,e}\alpha(x_e)\beta(z_e)\psi_{q,\chi}(n_e)\right|
 \le\left(\frac{\sqrt{Z_{2s}}}{D^s}
              +O_s\big(\sqrt{L/Q}\big)\right)^{1/s}. \tag{11}
$$
Now $|g_{q,e}|\le1$ may depend on $q$ in **any** way, including a prescribed joint condition on the two endpoint digits at $q$. Only the graph for (2) and the upper bounds on weights must be fixed in advance. The endpoint vectors can depend on both $q$ and $\chi$. All graph normalizations in (11) refer to the full marked graph. A mask that keeps too few edges may be smaller than the error.

For the proof use the Hermitian dilation from §3, taking the complex conjugate in the reverse direction. For a pair of walks with the same endpoints the product of path phases, conjugating the second path, equals
$$
 \chi(u_q(R))\overline{\chi(u_q(S))},
$$
where $R,S$ are the alternating products on their concatenated closed walk. They are positive integers at most $(2N)^s$. The averaged phase vanishes unless $u_q(R)\equiv u_q(S)\bmod q^a$. If $R\ne S$, this requires $q$ to divide the nonzero integer $RS(R-S)$, so it occurs for at most an $O_s(L/Q)$ fraction of the primes. The possibly $q$-dependent weights do not interfere since they are fixed before the character. If $R=S$, the total product $RS$ is a square. Thus the proof of (7) applies with error $O_s(L/Q)$. In fact $Z_{2s}$ can be replaced in (11) by the possibly much smaller count of walks with equal alternating products. The equality forces each marked prime on an edge to divide a label on the opposite parity side even if the edge is bad. Consequently one can **omit the bad-edge term** of (2) when using this equality count, by exactly the same arrow proof, without any restriction on the valuation of the mark.

The case $a=2$ further permits a prescribed character $\xi_q$ modulo $q^2$ multiplied by a uniformly random character lifted from modulo $q$. The latter alone forces the congruence modulo $q$ used in the proof. Thus the restriction of the character to $1+q\mathbb Z\bmod q^2$ can be specified in advance, including a nontrivial restriction giving only primitive characters. The same estimate holds for ordinary characters extended by zero on nonunits, by putting $1_{q\nmid n_e}$ into the edge weights.

For the lift graphs of §4 this gives a right side $\ll_{k,C}(L^2/y+\sqrt{L/Q})^{1/4}$ after normalizing by $MPW$. The conclusion applies to mixed digit choices even without the squarefree-sum hypothesis. It is an average over multiplicative characters. It does **not** by itself imply the corresponding estimate for a single prescribed character such as the quadratic character.

