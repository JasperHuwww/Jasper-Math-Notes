# Endpoint atoms in the occupied diagonal argument

**Verdict — verified by local hand proof under the stated half-regime inputs.**
This addresses the open endpoint check in [Claude's round 3 audit, §3](../round3/audit-682-684.md) for [occupied-diagonal §8, (12)](../../occupied-diagonal.md#8-no-saturated-mass-in-a-typical-product-limit). I checked the dependencies that enter the endpoint step, including the two earlier counting arguments. The proof below also gives a selection argument using only scalar frequencies. The quantifier allows an arbitrarily small fixed fraction of exceptional base rows. It gives no claim about exceptional individual rows.

**Scope.** The background inputs are the three shadow cut estimates and the three angle flips of [half-cap §7](../../half-cap.md), the ordinary graph triangle removal lemma in its edge-disjoint triangles form, and standard compactness and approximation facts for bounded functions and measures. The [counting check](occupied-diagonal-counts.md) gives the finite part of the argument. This review ends at the two input estimates in [arm-quarter §2](../../ramsey/arm-quarter.md). It does not certify the other score, entropy or optimization steps of item 684, the spectral conclusions (13)–(15), or the later subcubic deletion estimates.

## 1. Statement and notation

Let $E\subset X\times Y\times Z$ be partial Latin with all three parts of size $n$, $|E|=(1/2+o(1))n^2$, $N=O(n^2)$ four-edge sets on at most seven vertices, and $K_+^Y=o(1)$ as in [centre-split §1](../../centre-split.md). Write $F,G,H$ for the three binary shadows, $f,g,h$ for their signs ($f=2F-1$, etc.), $P_b:A_b\to B_b$ for the matching at $b\in Y$, $T_b=P_b^{-1}$ and $M_t$ for the matching from $X$ to $Y$ at $t\in Z$.

At a base row $a$, consider the matrix
$$
 u_a(p,s)=f(p,s)g(p,P_s a),\qquad p\in X,\quad s\in Y_a=\{s:F(a,s)=1\}
$$
with its two uniform measures. In a typical cut limit write $v_s=u(\cdot,s)$, $w_p=u(p,\cdot)$, $m(p)=\int w_p\,d\nu$, and let $P$ denote the common distribution of $v_s$ over the row measure $\mu$. Use $M(a,b,c)$ below for the **full** number of occurrences
$$
       (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0.
$$
This avoids confusing multiplicity with $m$. At fixed $a$, either $(s,b)$ or $(s,c)$ determines an occurrence. In particular there are at most $n^2$ of them. A typical row satisfies the vanishing normalized errors in [arm-symmetry §§1 and 9](../../arm-symmetry.md), including the occupied comparison at that row. These tests hold after an $o(n)$ trim by averaging.

For every fixed $\zeta>0$, from each subsequence one can take a further subsequence and remove at most $\zeta n$ base rows at each order so that **every** convergent typical selection from those retained has
$$
 P\{1\}=P\{-1\}=0,\qquad P\text{ and the law of }m\text{ are symmetric about }0 .
$$
The assertion holds on both input axes. Nothing is assumed about $K_-^Y$ or the rate of spectral decay.

## 2. Two counting inputs

The [counting check](occupied-diagonal-counts.md) derives the following on every subsequence.

* **Local implication.** On a convergent sequence of typical base rows $a_n$, if the limiting column atom $\beta=P\{1\}$ is positive, then
  $$
  \lim_{k\to\infty}\limsup_n d_{n,k}(a_n)=0,\qquad
  d_{n,k}(a)=n^{-2}\#\{\tau\text{ at }a:M(a,b,c)\le n/k\}.       \tag{A}
  $$
  This is [occupied-diagonal (10)](../../occupied-diagonal.md#7-a-positive-atom-already-forces-the-linear-scale-without-a-spectral-rate). A bounded range of multiplicities must be excluded before either resampling is used.
* **Global obstruction.** No sets $I_n$ with $|I_n|\ge c_0 n$ for fixed $c_0>0$ satisfy
  $$
       \lim_{k\to\infty}\limsup_n n^{-1}\sum_{a\in I_n}d_{n,k}(a)=0.       \tag{B}
  $$
  This is the impossibility of [occupied-diagonal (1)](../../occupied-diagonal.md#1-statement). The normalization is $n^3$ for the original occurrences. The set $I_n$ must work simultaneously for all fixed thresholds in the iterated limit.

The sequence $1/k$ tends to zero and the counts are nonincreasing in $k$, so these formulations agree with the real cutoffs. The mass of a limiting atom need never be assumed continuous in the cut metric.

## 3. An elementary selection proof

Fix $0<\zeta<1$, the only nontrivial range. For positive integers $k,j$, extract once so that each limiting frequency below exists on the same further subsequence.
$$
 p_{k,j}=\lim_n n^{-1}|\{a:d_{n,k}(a)<1/j\}|,\qquad p_j=\sup_k p_{k,j}.
$$
The limits are nondecreasing in $k$ and nonincreasing in $j$. I claim $p_j\downarrow0$.

Suppose their infimum is $\gamma>0$. Choose nondecreasing $k_j$ with
$p_j-p_{k_j,j}<\gamma 2^{-j-3}$. For a fixed $L$, start with the rows satisfying $d_{n,k_L}<1/L$. These rows also satisfy $d_{n,k_L}<1/j$ for $j\le L$. Restoring the smaller cutoff index $k_j$ in the latter test loses at most
$p_{k_L,j}-p_{k_j,j}+o(1)$ of all rows by nesting. The fraction passing **all** $L$ tests $d_{n,k_j}<1/j$ therefore has lower limit at least
$$
 p_{k_L,L}-\sum_{j\le L}(p_{k_L,j}-p_{k_j,j})>\gamma/2 .
$$
Choose $L=L(n)\to\infty$ slowly so at least $\gamma n/3$ rows remain. For every fixed $j$, the upper limit of their contribution to (B) at $k_j$ is at most $1/j$. This contradicts (B).

Choose $j_0$ with $p_{j_0}<\zeta/4$. For each fixed $k$ the proportion with $d_{n,k}<1/j_0$ is eventually below $\zeta/2$. Choose $k(n)\to\infty$ sufficiently slowly to retain this bound. Delete these exceptional rows and the $o(n)$ atypical rows. On every remaining row,
$$
               d_{n,k(n)}(a)\ge 1/j_0.
$$
For each fixed $k$ this implies the same lower bound on $d_{n,k}$ eventually. It contradicts (A) on *any* convergent selection with $\beta>0$, including on a further subsequence. This proves positive endpoint exclusion.

**Check on the original proof.** The weak-limit proof in §8 works as written when the open-set argument is applied to finite intersections. The infinite intersection of the coordinate conditions need not be open. Its limiting probability supplies a lower bound for each finite intersection. A slow diagonal is what moves these finite tests back to the rows. The scalar proof above avoids that topological point entirely.

## 4. Checking the arm limit and recovering the other endpoint

Here are the identities needed from [arm-symmetry §§1–3, 8](../../arm-symmetry.md). The common column law is used already in (A). The argument establishing it has no multiplicity hypothesis.

**Limit coupling.** For a typical $a$ and uniform $d\in Y_a$, put $t=P_d a$. Give each arm $(x,b)$ with $b\in Y_a$ and $(x,b,t)\in E$ mass $4/n$. Both projections are injective. For two arms, $u_a(x,b')=u_a(x',b)$ apart from negligible total mass. Indeed the $f$ factors are opposite by the angle flip at $t$, and the $g$ factors by the occupied-centre comparison proved in the counting check.

The marginal tests of arm-symmetry (2) follow as follows. The label projection tests $H(b,t)$ against $b\in Y_a$. The row projection has density $4G(x,t)(1-F(x,d))$ up to the angle error. The averaged joint density is $4F(x,b)(1-G(x,P_b a))$ up to the angle error at $b$. In both expansions the two terms linear in shadow signs vanish against separated tests by the cuts and the injective map $b\mapsto P_b a$. For the row projection take absolute errors in mean over $d$ by testing with the sign of that error. The test on $x$ is fixed before $d$. Also the absolute column means of $u_a$ average to $o(1)$ on typical rows, since $\sum_{b,t}|\sum_x f(x,b)g(x,t)|=o(n^3)$ by a cut test for each $b$ and $(b,t)$ determines $a$ when occupied.

After aligning the axes for cut convergence, take a weak limit of the **joint** law of $d$ and its random arm measure $\rho$. Its mass tends to one in mean. The projection densities are bounded by four. Thus we get
$$
 \rho_X=(1-v_d)\mu,\quad \rho_Y=\nu,\quad
 \mathbb E\rho=(1-u)\mu\nu,\qquad
 u(x,b')=u(x',b)\quad \rho^{\otimes2}\text{-a.s.}               \tag{C}
$$
For the last identity test by products of continuous functions of the two arms. Replacing the finite kernel by its cut limit is valid because the crossed inputs are independent given the arm measure and the weighted marginals have bounded densities. Approximation of the limiting kernel in $L^1(\mu\nu)$ then allows weak convergence. A countable dense family of product tests gives equality of the signed measures. The random measure is retained throughout. For compactness one can use the nested step partitions of arm-symmetry §2, refining by a violating cut until the bounded energy stops increasing at each fixed tolerance.

**Common law.** Put $L=\operatorname{ess\,sup}_b\|v_b\|_2^2$. For a lifted $(x,b)$ at $d$, integrate (C) over a second arm to get
$$
 \operatorname{law}_\nu(w_x)=\operatorname{law}_{(1-v_d)\mu}(v_b),
 \qquad m(x)=-\langle v_b,v_d\rangle .
$$
Here $b,d$ are independent uniform after forgetting the row, and $x$ has law $(1-m)\mu$. By separability two independent columns have positive probability of lying arbitrarily close in a common ball near maximum norm. Thus $\operatorname{ess\,inf}m=-L$. The tilt could hide only $m=1$. The case $L=0$ is immediate.

For $x$ in $E_\epsilon=\{m<-L+\epsilon\}$, almost every lift has $\|v_b-v_d\|_2^2\le2\epsilon$ and
$\nu(w_x>1-\eta)\le2\eta+4\epsilon/\eta^2$ by splitting at $v_d=1-2\eta$. With $\eta=\epsilon^{1/3}$, almost every pair $x,x'$ there has a positive measure of $d$ with both lift weights positive. For two arms in one coupling (C) gives
$\|w_x-w_{x'}\|_2^2=\int|v_b-v_{b'}|^2(1-v_d)d\mu\le16\epsilon$ on this pair of sets. Hence these nested row sets have a common limiting row $w_*$ in $L^2$. The probability that a coupling misses $E_\epsilon$ is at most $2\eta+4\epsilon/\eta^2$ by averaging the tail bound over that set. Almost every coupling therefore sees arbitrarily small such sets. On a corresponding lift compare $v_d(p)$ with $w_*(s)$ using $v_b(p)=w_x(s)$ on the second arm. Their $L^2(\rho)$ distance is bounded by $\sqrt{2}\|v_d-v_b\|_2+\|w_x-w_*\|_2$ and tends to zero. Consequently $v_d(p)=w_*(s)$ on the coupling. The law of $v_d$ under $(1-v_d)\mu$ is the fixed law of $w_*$. Divide below 1 and recover the possible atom at 1 by total mass. This proves the common column law $P$.

**Symmetry.** First perform §3 for arbitrarily small fixed deletion tolerances. For every retained limit $\beta=0$, division of (C) by $1-w_*(b)=1-v_d(x)$ gives a probability coupling with marginals $\mu$ and $\lambda(db)=d\nu(b)/(1-w_*(b))$. For each positive odd $q$, integration of the lifted mean identity first against this coupling and then against $\lambda(dd)$ gives
$$
 \left\|\int v_b^{\otimes q}\,d\lambda(b)\right\|_2^2
             =-\int m^q\,d\mu .                                  \tag{D}
$$
This is the zero-atom specialization of arm-symmetry (14). The identity at fixed $d$ holds for $\nu$-almost every $d$ and hence also for $\lambda$-almost every $d$.

For the finite row means $m_a(p)$ we have $\mathbb E_{a,p}|m_a(p)+m_p(a)|=o(1)$. Indeed replace the normalizing degree by $n/2$ in mean, expand $f(p,s)=2F(p,s)-1$ and cancel the two common-label terms by the angle at $s$. The leftover single terms vanish by the cut of $G$ on the symbol set of each base row. Thus the global average of each odd row moment tends to zero. Its positive part also tends to zero in row average. Otherwise on a positive fraction of rows some fixed odd moment exceeds a positive constant. Use §3 with a smaller deletion fraction, then extract a convergent selection. Row means converge in $L^1$ by cut convergence, contradicting (D). Hence each moment tends to zero in mean absolute value. Trim $o(n)$ rows by a slow diagonal to make this uniform for every fixed odd degree, reserving part of the original $\zeta$ for this trim.

All retained limits now have symmetric row-mean law by polynomial approximation. If $0<L<1$, rows with $m>L-\epsilon$ have positive lifted mass, giving pairs of columns with $\|v_b+v_d\|_2^2\le2\epsilon$. Both have law $P$. Test against Lipschitz functions and send $\epsilon$ to zero to get $P=(-\mathrm{id})_*P$. At $L=1$ the mean-zero law would be equally supported on $\{-1,1\}$, impossible with $\beta=0$. At $L=0$ it is concentrated at zero. This proves (12), including the negative endpoint. Exchange $X,Z$ and extract again to obtain both orientations.

## 5. What this supplies to item 684

In (D) all right sides vanish. Testing the zero tensors on one interval and $2r$ copies of another interval, then refining finite interval partitions, gives
$\int u(x,b)|u(x',b)|\,d\lambda(b)=0$ for almost every pair. Use conditional averages before taking repeated arguments and approximate the absolute value by even polynomials. This avoids evaluating a measure-zero diagonal in an $L^2$ identity.

Take three independent draws from a single divided coupling. Transfer both factors to the opposite coordinates by (C) and integrate out the third draw. It follows that $\langle v_b,|v_d|\rangle=0$ for $\lambda^2$-almost every pair and thus for $\nu^2$-almost every pair. By the lifted law,
$$
 \int |w_x|d\nu=S=\int |t|dP(t)
$$
for $(1-m)\mu$-almost every row and hence for $\mu$-almost every row, since $\beta=0$ excludes $m=1$ on positive mass. Also
$$
 \int |m|d\mu=\int (1-m)|m|d\mu
 \le \int\left(\int|w_x|d\nu\right)^2d\mu=S^2 ,
$$
using symmetry and independent column indices in the original lift. These are precisely the flatness and absolute-mean inputs.

For the finite transfer use [rotated-arms §3, (7)](../../ramsey/rotated-arms.md#3-simultaneous-passage-to-the-row-limits). For any two partitions with at most $K$ classes each, $\|\mathbb E(u_n-u\mid\mathcal P\times\mathcal Q)\|_1\le K^2\|u_n-u\|_\square$. A fixed rectangular approximation of $u$ bounds the optimum energy below by rounding its fractional assignments independently on each axis and using convexity of squared integral divided by mass. Then take $K\to\infty$. To average these conclusions, extract empirical limits of the bounded error coordinates for each fixed $K$ on the retained rows. Each point of the limiting support is realized by a convergent row subsequence after further cut extraction. Its errors tend to zero with $K$. Bounded convergence and a sufficiently slow common diagonal give the estimates on the retained rows. Discarded rows cost $O(\zeta)$ and $\zeta$ is arbitrary. This verifies the endpoint-dependent transfer in [arm-baselines §6](../../ramsey/arm-baselines.md#6-removing-the-profile-deviation-with-the-quadratic-count).

**Boundary of the result.** At $N=o(n^3)$, $1+N/n^2$ can diverge. The resampling estimates in the companion check need conditional atom bounds small compared with its reciprocal. The proof also uses $O(N)=O(n^2)$ in the final column packing. The argument supplies no general subcubic endpoint exclusion.
