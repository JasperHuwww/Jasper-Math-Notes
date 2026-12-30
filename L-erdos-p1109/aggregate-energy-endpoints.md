# Arbitrary high-energy sets and simultaneous endpoint pairs

Local proof draft. The collaboration thread suggested using only one list of primes, trimming the local probability for the inverse theorem, and sampling a capped measure. Both sessions obtained a direct argument using the actual quartet marginal. We give a uniform estimate for the exceptional vertices of any collection of lists, an energy-preserving extraction by iteration and simultaneous matchings.

## 1. A weighted collection of almost satisfied lists

Use $L=\log(2N)$, $\ell=\log L$, $a=\tfrac12\log(3\sqrt3/4)$. Here $A$ is **any** nonempty subset of $[1,N]$. Write $M=|A|$ and $E=E(A)$ for its number of ordered additive quadruples, including repetitions. There is a fixed $0<\xi<1/100$ with the following conclusions for all sufficiently large $N$. Put
$$
 \mathcal P=\{p\text{ prime}:L\le p\le L^{1+10\xi}\},
 \qquad R=\lceil L^{1+6\xi}\rceil .
$$
Choose any probability $\pi$ on pairs $(p,S)$ with $p\in\mathcal P$, $S\subseteq\mathbb Z/p^2$ of size at most $\lfloor p^2/2\rfloor$, and $\pi(p)\le1/R$ for the **whole** weight at a prime. Put
$$
 G_\pi=\{x\in A:\Pr_{(p,S)\sim\pi}(x\bmod p^2\notin S)\le\xi\}.
$$
Then
$$
 \boxed{\quad \log |G_\pi|\ge L^{1-\xi}
 \ \Longrightarrow\ E(G_\pi)<|G_\pi|^{3-(a+\xi/2)/\ell}.\quad} \tag{1}
$$
The empty case is omitted. Neither the sets $S$ nor a list of exceptional primes for a vertex must be common to all the vertices. Only the distribution $\pi$ is common.

### Proof of (1)

Suppose there is no such $\xi$. Take counterexamples with $\xi\to0$, $N$ so large at each fixed $\xi$ that $b=\xi\ell$ has $b/\log\ell\to\infty$. Use the [sequential argument](sequential-prime-lifts.md) with $A$ there replaced by $G_\pi$ here. Write $M_0=|G_\pi|$, $h=1/\xi$, $n=L/\ell$, $\delta=b/\ell^2$. The starting log optimum satisfies $F_0\ge\delta\log M_0/2$ and $\log M_0\ge Le^{-b}$. We explain all the changes needed without an occupancy hypothesis.

**Choice of a prime.** Run $T=\lceil n e^{6b}\rceil$ steps, each at a previously unused prime. Whenever $F_i\ge F_0/2>0$, the current optimizer is supported on at least two distinct integers, since a point has penalized value at most zero. Primes where it is constant modulo $p$ divide one nonzero difference, so there are at most $n$ such primes. The combined $\pi$-mass of these and the used primes is at most $(n+T)/R=o(1)$. Every current vertex belongs to $G_\pi$. Thus, averaging its outside probability against the current law, some available pair $(p,S)$ has outside mass at most $2\xi$ and nonconstant first digit. Use this prime at the next step.

**The local inverse with a trimmed test.** An existing small representative is handled exactly as in §3 there. For a new representative let $\sigma$ be the current image law modulo $q=p^2$, $t=\sigma(S^c)\le2\xi$, and $\nu=\sigma 1_S/(1-t)$. Write $\beta_+=a/\ell+2\delta$, $\alpha_+=(3-\beta_+)/4$. The original first cap vanishes by the [prime quotient argument](optimizer-small-primes.md), hence the trimmed first cap does too. Restricting all four slots of the current quartet to $S$ loses probability at most $4t$. Atom domination from the four-function inequality gives
$$
 1-4t\le (1-t)^{4\alpha_+}\mathcal E(\nu^{\alpha_+})
 \le q^{\beta_+}\mathcal E(\nu^{3/4})^{1-\beta_+/3} .
$$
Thus the ordinary local energy of $\nu$ is at least $\kappa-O(1/h)$ where $\kappa=4/(3\sqrt3)$, since $\ell\le\log p\le\ell+10b$. The upper bound $\kappa+o(1)$ holds by half support and the vanishing cap.

For precision about [the local inverse, §§3–6](sharp-slicing-inverse.md), the tilted lower bound is now $1-o(1)$ on $\nu$. In the proof of the width $s_p=p^{2-o(1)}$, replacing the initial one by $1-o(1)$ contradicts the same strictly smaller constant if the width is too small. The compactness and level arguments use only convergence of the ordinary energy and half support. To rule out imprimitive near-unit coefficients use the **original** first digit. Its energy at exponent $3/4$ is at least $\sqrt\kappa-o(1)$ by projection of the original quartet. No half list of first digits can then contain mass $1-o(1)$, by the prime-field comparison and the vanishing cap. Total variation $t=o(1)$ transfers this exclusion to the trimmed first digit. These observations give all inputs to [arithmetic ordering, §§2–4](sharp-slicing-arithmetic.md). The [pruning argument, §3](sharp-slicing-next-term.md) uses only the ordinary energy and the sorted profile once the scale has been found. Radius propagation with parameter $h$ gives $q/(4s_p)\ge(1-o(1))\sqrt{\log h}$.

At this same scale and in the same arithmetic coordinates, qualitative convergence to the Gaussian transfers back to $\sigma$ by total variation. Now use [the cyclic moment recursion](common-vertex-rate.md) **on the original quartet** to get the tail $h^{-v^2+o(1)}$ at $v q/4$ for each fixed $v>0$. Hence the zero-defect event costs $\le h^{-5/2}$ in negative log probability as before. No vertex was removed by the trimming of $\sigma$. In particular no $O(1/h)$ per-prime error is added to the log optimum.

**Accounting and stopping.** The rank losses in §§3–4 of the sequential proof use the four-function inequality, the nonconstant first digit and the exact coordinates, with $\log p\gg b$. All hold here. The cheap cuts cost $o(1)$ in total, so the same induction gives $F_i\ge F_0/2$ through step $T$, justifying each successive choice of prime. The bound $F_A(a/\ell)=0$ from the earlier argument is unavailable. Instead, since three vertices determine a fourth, the final entropy satisfies
$$
 \beta H\ge J(\Pi)\ge F_0/2\ge\tfrac14\delta\log M_0,
 \qquad H\gg h^{-1}\log M_0 .
$$
This suffices for $d\ge ne^{-2b}$ since $\log h=o(b)$ and $T$ prime squares already separate the integers. The height $U=16L^2e^{22b}$ and all the sublattice and upper rank estimates of §5 still apply. In particular every prime is at least $L$. For the lower bound of §6 the trace is smaller, and the same block constants give tensor rank at least $(T-n)e^{-5b}\gg ne^b$, contradicting $O(n)$. This proves (1).

## 2. A conclusion about the original ordered quadruples

Suppose now that
$$
 \log M\ge2 L^{1-\xi},\qquad E\ge M^{3-(a+\xi/4)/\ell}. \tag{2}
$$
Let $\eta_A$ be the law of the first vertex of a uniformly sampled additive quadruple of $A$. All four marginals coincide. For any $U\subseteq A$, Fourier Hölder on the four indicators gives
$$
 \eta_A(U)\le (E(U)/E)^{1/4}\le(|U|/E^{1/3})^{3/4}. \tag{3}
$$
Consequently for **every** $\pi$ from §1,
$$
 \boxed{\quad \eta_A(G_\pi)\le \exp\left(-\frac{\xi\log M}{16\ell}\right).\quad} \tag{4}
$$
Indeed when $\log |G_\pi|\ge L^{1-\xi}$, divide (1) by the lower bound in (2). For smaller sets the trivial $E(G_\pi)\le M^{3/2}$ suffices.

In particular outside fewer than $R$ primes of $\mathcal P$, **every** list of $\lfloor p^2/2\rfloor$ residues misses at least $\xi/2$ of $\eta_A$. Otherwise take $R$ offending lists at distinct primes and make $\pi$ uniform on them. The expectation of the missed fraction is less than $\xi/2$, so $\eta_A(G_\pi)\ge1/2$, impossible. The same conclusion holds after conditioning the original quartet on **any** event of probability at least $\exp(-\xi\log M/(32\ell))$, for any one designated slot. Indeed (4) still bounds its conditional probability of $G_\pi$ by the square root of the displayed bound. The exceptional primes can depend on the conditioning event and slot. The tests in the proof refer to actual common vertices, with no change of optimizer in this conclusion.

As a consequence, if $A$ satisfies the size condition in (2) and occupies at most $(1/2+\xi/8)p^2$ residues at $R$ or more primes in $\mathcal P$, then $E<M^{3-(a+\xi/4)/\ell}$. Indeed the most massive half of the full residue alphabet would omit at most $\xi/4+O(1/p^2)$ of any marginal on this support. This one-band corollary requires no list restriction outside those primes.


## 3. One energy-preserving set with a hereditary conclusion

Under (2), put
$$
 D=E^{1/3},\qquad W=M^{\xi/(128\ell)}.
$$
There exists $B\subseteq A$ satisfying
$$
 \boxed{\quad E(B)\ge (1-W^{-3})^4 E,\qquad
 |B|\ge(1-W^{-3})^{4/3}D.\quad} \tag{5}
$$
For **every** $U\subseteq B$ with $|U|\ge |B|/W^2$, at all but fewer than $R$ primes in $\mathcal P$,
$$
 \max_{|S|\le\lfloor p^2/2\rfloor}
     |\{x\in U:x\bmod p^2\in S\}|\le(1-\xi/2)|U| . \tag{6}
$$
The exceptional primes may depend on $U$. In fact for **every** uniform choice $\pi$ of $R$ lists on distinct primes as in §1 we can ensure
$$
 |G_\pi\cap B|\le W^{-3}|B|. \tag{7}
$$
The same statement holds on a set of size $\lceil D\rceil$ if (5)'s energy requirement is dropped.

**Proof.** By (1)–(2) we have $E(G_\pi)\le W^{-32}E$ for every $\pi$. Start with $A'=A$ and repeat while $E'=E(A')>W^{-12}E$. Write $D'=(E')^{1/3}>W^{-4}D$. With $\eta'$ the first marginal of uniform quadruples in $A'$, (3) gives
$$
 \eta'(G_\pi\cap A')\le W^{-5},\qquad
 \eta'(T)\le(|T|/D')^{3/4}\quad(T\subseteq A').
$$
Independently include $x\in A'$ with probability $\min(1,\tfrac43 D'\eta'(x))$, following the collaboration thread's rounding argument. The expected size lies in $[D',4D'/3]$. Indeed if $tD'$ vertices have inclusion probability one and $t<1$, their mass is at most $t^{3/4}$, and
$$
 t+\tfrac43(1-t^{3/4})\ge1
$$
by concavity. Every $G_\pi$ has expected included count at most $4D'W^{-5}/3$.

There are at most $\exp(O(R(L^{2+20\xi}+\log L)))$ choices of uniform $R$-list families. The lower tail for total size below $D'(1-W^{-3}/4)$ and the upper tail for any one included count above $D'W^{-3}/4$ are each at most $\exp(-\Omega(D'W^{-6}))$ by the independent Bernoulli exponential bound. For the upper tail increase the mean bound to half the threshold if necessary. Here $D'W^{-6}\ge DW^{-10}=M^{1-o(1)}$ dominates every fixed power of $L$, by (2). Thus a choice meets all requirements. Trim arbitrarily or pad inside $A'$ to $\lceil D'\rceil$, possible since $E'\le|A'|^3$. The padding costs at most $D'W^{-3}/4+1$. The resulting piece $B'$ has $|G_\pi\cap B'|\le W^{-3}|B'|$ simultaneously. The first piece proves the exact-size version.

Remove $B'$ and repeat. The process terminates since it removes a nonempty piece at each step. No probability estimate over steps is needed, since existence is applied to each fixed remainder. Their disjoint union $B$ satisfies (7) by addition and $E(A\setminus B)\le W^{-12} E$. The Fourier $L^4$ triangle inequality gives (5) since $E(B)^{1/4}\ge E^{1/4}-E(A\setminus B)^{1/4}$. It also follows that $\eta_A(A\setminus B)\le W^{-3}$.

For $|U|\ge |B|/W^2$, (7) gives $|G_\pi\cap U|\le |U|/W$. If (6) failed at $R$ primes, use uniform $\pi$ on their offending lists. At least half the vertices in $U$ would meet all but a $\xi$ fraction of the lists by Markov, a contradiction. This proves (6).

## 4. Pair counts and simultaneous matchings

Use one $B$ from §3. Given $U,V\subseteq B$ of size at least $|B|/W^2$, all but fewer than $2R$ primes of $\mathcal P$ have the following property **for every permutation** $\sigma$ of the $q=p^2$ residue classes:
$$
 \#\{(x,y)\in U\times V:x\ne y,\ y\equiv\sigma(x\bmod q)\bmod q\}
 \ge \frac{\xi^2|U||V|}{32q}. \tag{8}
$$
Indeed, let $\lambda,\nu$ be the uniform residue laws on $U,V$. For $S=\{r:\lambda(r)\le\nu(\sigma(r))\}$ we have
$$
 \sum_r\min(\lambda(r),\nu(\sigma(r)))=\lambda(S)+\nu(\sigma(S^c))\ge\xi/2 .
$$
At least one summand is the mass of a set of size greater than $q/2$, so use (6) there. Cauchy gives $\sum_r\lambda(r)\nu(\sigma(r))\ge\xi^2/(4q)$. The diagonal costs at most $\min(|U|,|V|)$, negligible here. The corresponding bipartite graph also has a matching of size at least $(\xi/2)\min(|U|,|V|)$ before excluding equal vertices, by pairing each residue with its image. This includes all equations $u_p x+v_p y\equiv t_p\bmod p^2$ with both coefficients units. The same overlap argument applies to two laws on **different** ambient sets whenever both satisfy (6).

**A single list of distinct pairs across primes.** Fix any subset $\mathcal Q\subseteq\mathcal P$ with $|\mathcal Q|\ge R$, and any prescribed permutation at each prime of $\mathcal Q$. Then there is a matching of distinct vertices in $B$ leaving fewer than $|B|/W^2$ unmatched, each pair satisfying the prescribed relation at some prime of $\mathcal Q$ in a chosen orientation. Indeed, while the unmatched set $U$ meets the size threshold, at least one of the chosen primes satisfies (6) for $U$. Apply the proof of (8) with $V=U$, where the exceptional count is less than $R$. Delete the matched vertices and repeat. The chosen primes are reusable. More generally, if $|\mathcal Q|\ge 2R$, each prime may be used at most $\lceil |B|/|\mathcal Q|\rceil$ times. At any earlier stage fewer than half the primes have reached this quota. The others still include $R$ primes, so the same proof applies.

**Many partners for common anchors.** Fix the permutations on $\mathcal Q$ with $|\mathcal Q|\ge2R$. Drop the fewer than $R$ primes failing (6) for $B$. For each remaining prime let $H_p$ be the residues with at least $\xi |B|/(4p^2)$ representatives in $B$. Then $|H_p|>p^2/2$, since the others carry at most $\xi/4$ of the mass. Take a half list containing $\sigma_p^{-1}(H_p^c)$. At a missed list the anchor $x$ has at least $\xi|B|/(4p^2)-1$ distinct other partners in $B$. Use uniform $\pi$ on the remaining primes to see from (4) that outside $\eta_A$-mass $W^{-8}$ every anchor has this many partners at more than a $\xi/2$ fraction of the original $\mathcal Q$. For a counting version on $B$, average over uniform $R$-subsets of the remaining primes. An anchor with missed fraction at most $\xi/2$ lies in $G_\pi$ for at least half the choices. Thus by (7), outside at most $2W^{-3}|B|$ vertices of $B$ there are partners at more than a $\xi/4$ fraction of $\mathcal Q$. For each such anchor the partners can be chosen distinct across these primes since each available list is larger than the total number of primes. The bad anchors can depend on the target vector. A union bound permits up to $\lfloor W\rfloor$ prescribed vectors with a common exceptional fraction $O(W^{-2})$ on $B$.

## 5. Scope

For a high-energy population only the prime selection and local test of the sequential proof change. No unconditional size result for a low-energy Sidon set follows from (2). The permutations need not agree across primes, but the vertices of $B$ are the same integers throughout. A matching here is allowed to reuse a prime subject to the stated quota. The argument does not assert a matching with all primes distinct.

## 6. Many prescribed congruences on a common pair

The collaboration thread proposed the residue-tree extension of (6), including the exact result for short lists. An exponential moment for the number of skipped levels gives a version for much longer lists, still uniform over target vectors. Use the same $B,W,\mathcal P,R$ and fixed $\xi$ as before. Let $U,V$ be disjoint parts of $B$ of size at least $|B|/3$. Put
$$
 \eta=\xi/16,\quad P=|\mathcal P|,\quad
 1\le k\le\frac{\log W}{4\ell}.
$$
By the prime number theorem $P=(1+o(1))L^{1+10\xi}/((1+10\xi)\ell)$, so $k=o(P)$ and $\lambda=\log((P-k)/R)\sim4\xi\ell$.

Take a random ordered list of $k$ distinct primes $p_i$ in $\mathcal P$ and put $d=\prod p_i$. With probability $1-o(1)$ over this list, **simultaneously for all choices of permutations** $\sigma_i$ modulo $p_i^2$, at least
$$
 (2\eta^3)^k |U||V|/d^2 \tag{9}
$$
ordered pairs $(x,y)\in U\times V$ satisfy $y\equiv\sigma_i(x\bmod p_i^2)\pmod{p_i^2}$ at all but at most
$$
 2\left\lfloor\frac{k\log(1+1/\eta)+\log\ell}{\lambda}\right\rfloor \tag{10}
$$
indices. The skipped positions may depend on the pair. For $k\le c_\xi\ell$ with sufficiently small $c_\xi>0$, (10) is zero. In particular every residue of $x+y$ and every residue of $x-y$ modulo $d^2$ is then represented at least (9) times. For $k$ of order $\log M/\ell^2$ the error fraction in (10) is $O_\xi(1/\ell)$.

**Proof.** Call a subset $T$ at a node large if $|T|\ge |B|/W^2$. For a prime satisfying (6) on $T$, keep as children the fibres of size $\ge\eta |T|/p^2$. There are at least $(1/2+2\eta)p^2$ children for large $N$. Indeed the mass beyond the top $\lfloor p^2/2\rfloor$ classes is at least $\xi/2$, and the small classes have total mass $\le\eta$. Each class beyond the top has mass at most $2/p^2$. This gives the claim, including the integer rounding. In any tree starting at $U$ or $V$ and taking such children or leaving a node unchanged, all nodes encountered are large, since
$$
 \frac{|B|}{3}\left(\frac{\eta}{L^{2+20\xi}}\right)^k
 \ge |B|/W^2 .
$$

At a good level retain at least $(1/2+\eta)p^2$ such children, rounding up. At a bad level allow the node to stay unchanged and count that level as skipped on its paths. Define $Z(T)$ recursively on a fixed remaining prime sequence to be the minimum possible maximum number of skipped levels along any path, with this rule (bad means that (6) fails at the current node). The empty sequence has $Z=0$. On a bad first prime $p$, $Z=1+Z_{\rm tail}(T)$. On a good one, $Z$ is the $\lceil(1/2+\eta)p^2\rceil$-th smallest of the values on the available children. At least $\eta p^2$ of the values are at least this large. Hence
$$
 e^{\lambda Z(T)}\le
 \frac{1}{\eta p^2}\sum_{\text{available children }T'} e^{\lambda Z_{\rm tail}(T')}.
$$
Here each $T'$ depends only on the current prime and node before optimizing the pruning. At most $R$ primes are bad at any fixed node. Conditional on the primes already removed from the sampling pool, the next bad probability is at most $R/(P-k)$. Induction from the tail, uniformly for every eligible node and used-prime set at the current depth, now gives
$$
 \mathbb E e^{\lambda Z(U)},\ \mathbb E e^{\lambda Z(V)}
 \le \left(\frac{R e^\lambda}{P-k}+\frac1\eta\right)^k=(1+1/\eta)^k.
$$
This induction bounds the minimum over prunings even though the optimal choice at an earlier level may use the future prime list. By Markov, except with probability $2/\ell$, both trees have prunings with maximum skip cost at most half of (10). These trees are chosen **before** the target permutations.

Match their nodes recursively. When both nodes branch there are at least $2\eta p^2$ pairs of surviving children matched by the target permutation. Their disjoint Cartesian products have combined size at least $2\eta^3/p^2$ times the parent product. If one node skips, leave it unchanged and use all the retained children on the other side (or skip both). We may forgo the target at this position. The retained fraction is at least $\eta/2$, which also suffices. The resulting disjoint products prove (9), with the sum of the two skip budgets bounding the number of failed congruences. No independence of residue classes at different primes was used.

For comparison, if just **one** target permutation is specified at each prime in advance, a greedy choice of $k$ primes gives a single Cartesian block with **no** skipped levels all the way to the upper bound on $k$. At each step choose an unused prime good for both current nodes and one matched pair of large children. At least $P-k-2R$ choices of prime remain. Each final side has size at least $\eta^k/d^2$ times its initial size. Here the prime list may depend on the targets, unlike the random list above.


## 7. Exact coverage at longer products by four distinct terms

The collaboration thread supplied the following convolution extension. Take four disjoint pieces $B_i$ of $B$ of size at least $|B|/5$. Let $k=o(P/R)$, $k\ge1$. With probability $1-o(1)$ over $k$ distinct random primes of $\mathcal P$, with $d$ as before, **every** $t\bmod d^2$ has at least
$$
 \frac18 (2\eta^3)^{2k}\frac{\prod_i|B_i|}{d^2} \tag{11}
$$
representations by $x_1+x_2+x_3+x_4\equiv t$ with $x_i\in B_i$. For example $k=\lfloor L^{3\xi}\rfloor$ is allowed. All four terms are distinct. The same proof applies to fixed choices of signs.

Indeed $P/R=O(L^{4\xi}/\ell)=o(\log W/\ell)$ by (2). The bound on child sizes in §6 applies also to initial pieces of size $|B|/5$ in this range. Consider just the first two pieces. Choose the primes in order without replacement, and at each new prime choose an independent uniform target. If either current node fails (6), stop unsuccessfully. Otherwise choose a uniformly random matched pair of large children for that target, from at least $2\eta p^2$ choices. Conditional on the past the failure probability is at most $2R/(P-k)$ per step. Thus total failure is $o(1)$. By CRT the target vector is uniform modulo $d^2$ given the prime list.

Consequently, for a $1-o(1)$ fraction of lists, all but $o(1)$ of the target residues have conditional success probability at least $1/2$ over the path choices. Given such a list and target, every successful path has probability at most $(2\eta)^{-k}/d^2$. Therefore at least $(2\eta)^k d^2/2$ disjoint final Cartesian blocks succeed, each of size at least $\eta^{2k}|B_1||B_2|/d^4$. At least $9/10$ of the residues have at least $(2\eta^3)^k |B_1||B_2|/(2d^2)$ representations. The same statement holds on the same typical lists for $B_3,B_4$. For each $t$, at least $(4/5)d^2$ residues $z$ are good for the first pair and have $t-z$ good for the second pair. Multiplication and summation give (11). The target is universal after the prime list has been fixed. This is a result on congruences, with no passage to equality of integer sums.


## 8. A common exceptional set using more summands

Here the exceptional indices are chosen **before** the targets. This dyadic construction is due to the collaboration thread. Return to $1\le k\le(\log W)/(4\ell)$. For any $\omega\to\infty$ with $\omega R/P=o(1)$, with probability $1-O(1/\omega)$ a random list admits a sublist of size at least
$$
 k-O(\omega kR/P)
$$
on which every residue modulo the product of the retained squares is a sum of the same number of distinct elements of $B$. The required number of summands is $O(1+\omega(kR/P)\log(2k))$. Both the sublist and this number can be taken independently of the target.

Take a balanced binary interval tree of the $k$ positions, successively splitting into two nonempty halves as equal as possible down to singletons. Give each node four private disjoint subsets of $B$ of size at least $|B|/(8k)$, disjoint also across nodes. There are $2k-1$ nodes and $|B|/k\to\infty$. At a node $I$ with $s$ positions, first condition on **all primes outside $I$**. In each private subset take a largest common residue fibre for those outside prime squares, breaking ties deterministically. Each fibre has size at least
$$
 \frac{|B|}{8k} L^{-(2+20\xi)(k-s)}.
$$
After any $s$ large-child steps these initial sizes still suffice for §6, since
$\log(8k)+(2+20\xi)k\ell+k\log(1/\eta)\le2\log W$ eventually. Conditional on the outside choices the list inside is uniform without replacement from the remaining primes. The path failure bound in §7 is at most $2sR/(P-k)$. If, for a given node list, more than $1/10$ of the targets have conditional success probability below $1/2$ for a given pair of private fibres, the average path failure is at least $1/20$. Markov and the two pairs thus bound the probability of failure of four-term coverage at this node by $O(sR/(P-k))$, also when the bound exceeds one.

At each depth the expected number of failed nodes is $O(kR/P)$ by disjointness of positions. The expected number of failed singletons is $O(kR/P)$ as well. By Markov, except with probability $O(1/\omega)$ there are at most $O(\omega(kR/P)\log(2k))$ failed nodes in total and $O(\omega kR/P)$ failed singletons. No independence of node tests is required.

Starting at the root, stop at successful nodes, split failed nonsingleton nodes, and omit failed singletons. Each split increases the number of terminal nodes by one. The successful terminal nodes partition the retained coordinates. For the four summands at any one node, their residues at the other nodes are already fixed by the original fibre choices. Thus for each node subtract all other nodes' fixed offsets from its target and use local coverage to choose its four summands. These choices work simultaneously and are all distinct. For instance at $\omega=\ell$, the proportion omitted is $O(\ell R/P)=o(1/\ell)$, with more summands than in §6.


## 9. A fixed number of summands on long lists by preserving marginals

The collaboration thread supplied the local coupling, the fully conditioned fibre test and a block argument. We strengthen the block version by preserving independence of one slot from **each** group jointly. This permits boundedly many summands even at $k\asymp\log M/\ell^2$. No position needs an outsider fibre fixed in advance in this version.

### 9.1. The local coupling

Let $q$ be odd. Say a probability on $\mathbb Z/q$ has gap $\kappa_0>0$ if every set of size at most $\lfloor q/2\rfloor$ misses mass at least $\kappa_0$. Suppose $m\ge2/\kappa_0$ probabilities $\rho_j$ all have this gap. Then for **every** $t\bmod q$ they admit a joint law preserving each marginal and supported on $\sum_j y_j=t$.

Indeed work on the product of their supports. The possible marginal vectors are the convex hull of those of the individual compatible points. There is at least one such point since each support contains more than half the group. By finite-dimensional separation it suffices to find for any real costs $f_j$ a compatible point of summed cost at most $\sum_j\mathbb E_{\rho_j} f_j$. Subtract each support minimum, and write $a_j\ge0$ for the resulting means. Fix all slots except the two with smallest means at minimizers. In each remaining slot the support points of cost at most $a_j/\kappa_0+\epsilon$ have cardinality greater than $q/2$, by Markov for every $\epsilon>0$. Hence a pair hits the required sum, at cost at most $2\sum_j a_j/(m\kappa_0)+2\epsilon$. Send $\epsilon$ to zero. This proves the coupling. If additional arbitrary laws are present, sample those first and use the good slots for the remaining target.

### 9.2. Measuring positions independently of the targets

Keep $1\le k\le(\log W)/(4\ell)$. For a fixed ordered list $p_1,\ldots,p_k$, use $Y_i=X\bmod p_i^2$ for a uniform $X$ on $B$, and put
$$
 b_i=\Pr\{\mathcal L(Y_i\mid(Y_j)_{j\ne i})\text{ fails gap }\xi/2\}.
$$
For a random list we have
$$
 \mathbb E \sum_{i=1}^k b_i \le k\left(\frac{R}{P-k}+
                    \frac{L^{(2+20\xi)k}}{W^2}\right)
 \ll kR/P. \tag{12}
$$
In fact, condition on the other $k-1$ primes. Their joint fibres with size below $|B|/W^2$ have total relative size at most the second term, negligible even compared with $R/P$. For each other fibre (6) applies, and the remaining prime is uniform on the unused pool. This proves (12).

For each fixed list, the mean probability of failure of gap $\xi/4$ at position $i$ given only its own earlier labels is at most $2b_i$. Indeed any mixture of fully conditioned laws has gap at least $(\xi/2)$ times its mixing weight on the good ones, by testing each half list separately. Hence a failing prefix has conditional bad probability greater than $1/2$. This works for **any** order or subcollection of the other labels.

### 9.3. Coupling several groups

Choose integers $g\ge1$ and $r\ge16/\xi$, with $gr$ at most polynomial in $L$. Use $g$ groups of $r$ slots, each slot to have the label-vector law of one uniform vertex on $B$. Fix the prime list and a set of positions to be retained. Choose any target sum at each retained position. Generate the labels in order, including the omitted positions. We maintain the following property after every step.

> For every predetermined choice of one slot in each group, the $g$ prefix vectors in those slots are independent, each with its original prefix law.

Condition on all prefixes. The required next-label law of each slot is its law conditioned on just its own prefix in the original distribution. Call a group available if at least half the slots have next-label gap $\xi/4$. For an omitted position or if no group is available, draw all labels independently from these laws. Otherwise choose **one** available group as a deterministic function of the prefixes. Sample all other groups independently. In the chosen group use §9.1 with the residual target after the other groups' contributions, since $r/2\ge 2/(\xi/4)$. Every individual marginal in that group is unchanged even conditional on all the other groups' newly drawn labels. Consequently the conditional joint next-label law of any one slot per group is the product of just their own transition laws. This proves the invariant by induction, including when the identity of the chosen group varies with the prefixes.

Let $F_j$ be the fraction of failing slots in group $j$ before processing position $i$. Averaging the invariant over the choices of one slot per group yields
$$
 \Pr(\text{no available group at }i)
 \le 2^g\,\mathbb E\prod_{j=1}^g F_j
 \le (4b_i)^g. \tag{13}
$$
This uses no independence within groups. For the set $I$ of retained positions it suffices therefore that
$$
 \sum_{i\in I}(4b_i)^g\le 1/2 . \tag{14}
$$
In that case a successful path exists with large terminal fibres in all slots. Indeed each slot still has its original full-vector law, so the probability of hitting any fibre of size below $gr$ in any slot is at most $(gr)^2 L^{(2+20\xi)k}/|B|=o(1)$ by (5). In such a path choose distinct representatives successively, even if several final label vectors coincide. Thus **every residue modulo $\prod_{i\in I}p_i^2$ is a sum of $gr$ distinct elements of $B$**. The success probability was used separately for each target, with (14) independent of that target. There is no union bound over targets.

### 9.4. Choices of parameters

For any $\omega\to\infty$ the following conclusions hold outside probability $O(1/\omega)$ over the list, by (12). Choose $I$ by omitting positions with $b_i>\lambda$ for some $\lambda<1/4$. It suffices that $k(4\lambda)^g\le1/2$. Then at most $O(\omega kR/(P\lambda))$ positions are omitted, before any targets.

* Fix $0<t<4\xi$ and use $\lambda=L^{-t}$, any fixed integer $g>1/t$, and $r=\lceil16/\xi\rceil$. Since $k\le L$, the number of summands is fixed independently of $N$. With $\omega=\ell$, the proportion omitted is $O_\xi(\ell^2 L^{t-4\xi})$. For instance $t=2\xi$ gives an error $O_\xi(\ell^2 L^{-2\xi})$. When this bound times $k$ tends to zero, there are no omitted positions.
* Alternatively take $\lambda=1/8$ and $g=\lceil\log_2(2k)\rceil$. Then only $O(\omega kR/P)$ positions are omitted, and the number of summands is $O_\xi(1+\log k)$. With no omission at $k=o(P/R)$, §7 already gives four distinct terms.

The argument covers arbitrary choices of a unit multiplier for each slot at each retained prime as well. Such changes preserve the local gap and the one-slot transitions can be mapped to the new labels and back. The conclusion for a fixed choice of signs is a special case. Nothing here gives exact two-term coverage on all long products.


### 9.5. Multiplicity by reserving two pair sums

The collaboration thread supplied the following explicit replacement for separation, giving a count as well as existence. Use $n_0=\lceil4/\kappa_0^2\rceil$, $\kappa_0=\xi/4$, $r=4n_0$ in §9.3. In the chosen group there are at least $2n_0$ good slots. Choose this many deterministically from the prefixes and form $n_0$ pairs. Under independent draws the sum law $P_j$ of each pair has $P_j(t)\ge\kappa_0^2/q$ everywhere by the overlap estimate of §4 before diagonal subtraction. Unit multipliers are allowed. Put $v=2/n_0$, and let $U_q$ be uniform on the residue group.

Choose two distinct reserve pairs uniformly without replacement, independently of the unpaired labels. Each pair is reserved with probability $v$. Draw the unpaired labels independently and each nonreserve sum independently from $(P_j-vU_q)/(1-v)$. For the two reserves take one uniform sum and prescribe the other to hit the residual target. Conditional on the choice of reserves, each reserve has uniform marginal. Thus each pair sum unconditionally has law $vU_q+(1-v)(P_j-vU_q)/(1-v)=P_j$. Lift each sum using the original independent two-label law conditioned on this sum. This preserves even the joint law of the two slots in each fixed pair.

The density relative to the product of the original single-slot transition laws is at most
$$
 C_\xi q,\qquad C_\xi=\kappa_0^{-4}(1-v)^{-n_0}.
$$
Indeed the two reserve sums jointly have mass at most $1/q$ on a point where the original product has mass at least $\kappa_0^4/q^2$. The remaining ratios are at most $(1-v)^{-1}$ per nonreserve pair, and conditional lifting incurs no extra factor. The bound holds after mixing over reserve choices. All marginal invariants in §9.3 persist, including on histories where the chosen group changes.

For the retained list $I$ in (14) write $d_I=\prod_{i\in I}p_i$ and $s=gr$. Multiply these density bounds on the retained positions, using density one at the omitted positions and on failures. Complete the labels by independent uniform vertices in their respective final fibres. The probability of a repeated vertex is $o(1)$, since the probability that any such fibre has size below $s^2 L$ is bounded by $s^3 L^{1+(2+20\xi)k}/|B|=o(1)$, and otherwise a union bound costs at most $1/L$. Relative to independent uniform vertices in $B$ the joint density is at most $C_\xi^{|I|}d_I^2$. It follows that **every** residue modulo $d_I^2$ has at least
$$
 \frac{|B|^s}{3 C_\xi^{|I|}d_I^2} \tag{15}
$$
ordered representations by $s$ distinct vertices, for all sufficiently large $N$. The choice of $I$ is still independent of the target.

One may also select a full list of length $k$ with (15) and no deletions. Grow the list one prime at a time, keeping as the bad probability for a candidate prime its mass of failing gap $\xi/2$ given just the current prefix. Its average over unused primes is bounded by the right side of (12) divided by $k$, by exactly the same fibre count. Thus one may always choose an unused prime with this probability $\le L^{-2\xi}$. For the resulting order, (13) holds using these prefix probabilities directly. Taking fixed $g>1/(2\xi)$ gives (14) with all positions retained. This is existence of a selected product, as distinct from the typical-list assertion.


### 9.6. A uniform lower bound at logarithmically many terms

This last variant, also from the collaboration thread, does not require coupling the summands. Retain the indices with $b_i\le1/8$ in (12), omitting $O(\omega kR/P)$ except with probability $O(1/\omega)$. For any fixed choice of unit coefficients, take $m=\lceil C'_\xi\ell\rceil$ independent uniform vertices of $B$. Expose only retained labels in order. At a retained position, the probability for a given vertex that its conditional law fails gap $\xi/4$ is at most $1/4$ by §9.2. These failure indicators are independent across vertices, since each uses just that vertex's prefix. Except with probability $\exp(-\Omega(m))$ at least $m/2$ of the conditional laws are good.

Given all the vertex prefixes the next labels remain independent. Make $\lfloor m/4\rfloor$ disjoint pairs of good ones whenever possible. Each pair sum law, after the unit multiplications, has a uniform component of mass at least $(\xi/4)^2$ by §4. Hence the conditional sum has total variation distance at most $(1-(\xi/4)^2)^{\lfloor m/4\rfloor}$ from uniform on that coordinate. Averaging over histories and telescoping gives distance
$$
 \le k\left(e^{-\Omega(m)}+(1-(\xi/4)^2)^{\lfloor m/4\rfloor}\right)=o(1)
$$
from uniform on the product, for $C'_\xi$ sufficiently large. Conditioning only on the past sums gives a mixture of the finer conditional laws, so the same averaged bound applies to each increment. Here $k\le L=e^\ell$.

Use two independent groups of $m$ terms, allowing different coefficients. If their sum laws are $\mu_1,\mu_2$ on the product of size $Q=d_I^2$, truncate each mass at $1/Q$. Each truncated law differs from the constant $1/Q$ by a nonnegative deficit of total size $o(1)$. Expanding the truncated convolution thus gives
$$
 (\mu_1*\mu_2)(t)\ge(1-o(1))/Q
$$
uniformly in $t$. Repetitions cost at most $\binom{2m}{2}/|B|=o(1/Q)$ because $\log Q\le(2+20\xi)k\ell=O(\log W)=o(\log|B|)$. Every target therefore has at least $(1-o(1))|B|^{2m}/d_I^2$ ordered representations by distinct vertices. The retained set of primes and the error bound are independent of the unit coefficients. No corresponding pointwise upper bound is asserted.


## 10. Large pointwise upper deviations are possible

The collaboration thread supplied the following obstruction to replacing the lower bound in §9.6 by two-sided relative uniformity. Keep $\xi$ as in §1. Partition $\mathcal P$ into $t\asymp_\xi L^{10\xi}$ disjoint blocks of at most $\lfloor L/(20\ell)\rfloor$ primes by filling consecutive blocks to capacity except possibly the last. Let $Q_j$ be the product of the squares within block $j$. For large $N$ we have $\log Q_j\le (1+10\xi)L/10$, so $Q_j\le N^{1/6}$. In disjoint intervals within $[1,N]$ put progressions of length $H=\lfloor N^{1/3}\rfloor$ with these steps, one for each block. This fits since $tH N^{1/6}=o(N)$.

For their union $A$, $M=tH$ and $E(A)\ge t(2H^3+H)/3$, so (2) holds. Every $B$ as in (5) retains at least half the elements of **each** progression. Indeed if it retains less in any one, the lost quadruples internal to that progression alone number at least $(2H^3+H)/3-H^3/8$. But $E(A)-E(B)\le4W^{-3}M^3=o(H^3)$.

Take any $k'$ retained primes and write $d'$ for their product. Some block contains at least $k'/t$ of them. Write $q_0$ for the product of the squares of the retained primes in that block. For any $1\le s\le H/6$, at least $(H/3)^s$ ordered distinct tuples from $B$ can be chosen entirely inside the corresponding progression. All their sums agree modulo $q_0$. Among the $(d')^2/q_0$ possible residues, at least one therefore has count relative to $|B|^s/(d')^2$ of at least
$$
 q_0 (3t)^{-s}\ \ge\ L^{2k'/t}(3t)^{-s}.
$$
When $k'\asymp\log M/\ell^2$ and $s=O(\ell)$ this diverges. Even a bounded pointwise ratio requires $s=\Omega_\xi(k'/t)$ in this example. The example is an arbitrary set in the high-energy theorem. It does not have squarefree sums. It is consistent with small total variation and the uniform lower bound.

**Verification scope.** [AggregateEnergyEndpoints.lean](AggregateEnergyEndpoints.lean) checks twelve finite inequalities for the earlier sections and the estimates in §§9–12. The two finite regressions [on endpoint counts and trees](code/check_aggregate_energy_endpoints.py) and [on coupling](code/check_endpoint_coupling.py) use toy distributions and exact rational calculations apart from the first script's clipped expected size check. No formal certification of the full arguments is claimed.


## 11. Two-sided relative counts with more summands

The collaboration thread supplied the bad-transition count argument. We give both selected lists and typical lists with limited omissions. Put $\varepsilon=R/(P-k)=L^{-4\xi+o(1)}$, with $k$ in the range of §6. There exists an ordered list of $k$ distinct primes for which, writing $d$ for their product and taking
$$
 s=2\left\lceil10^4\xi^{-2}(\ell+k\varepsilon)\right\rceil,
$$
the number of ordered distinct $s$-tuples on $B$ realizing any target modulo $d^2$, with arbitrary unit coefficients, is
$$
 (1+o(1))|B|^s/d^2 . \tag{16}
$$
This also holds for a typical random list after dropping $O(k\varepsilon L^\xi\ell)$ positions before the targets are chosen, with $d$ the retained product. Only polynomially many summands in $L$ are used. The obstruction in §10 concerns a smaller number of terms when $k$ is large.

### 11.1. Choice of primes

For the uniform vertex law on $B$, say that position $i$ is bad at $x$ if the law of the label at $i$ given the full earlier prefix of $x$ fails gap $\xi/2$. Let $V_i(x)$ count such positions up to $i$, starting at zero. This uses all prefixes, even when some targets will be omitted. We require
$$
 \Pr_B(i\text{ bad})\le L^{-\xi}\quad\text{for each retained }i,
 \qquad
 \mathbb E_B e^{V_k}\le e^{8k\varepsilon+\ell}. \tag{17}
$$
Given any initial prime list, the mean bad probability at the next prime is at most $\varepsilon+o(\varepsilon)$ under both the uniform vertex law and its reweighting proportional to $e^{V_i}$. Indeed $V_i$ is constant on each prefix fibre. The hereditary assertion (6) applies to all fibres of relative size at least $W^{-2}$. The others have combined reweighted mass at most $e^k L^{(2+20\xi)k}/W^2=o(\varepsilon)$. For a selected list, choose an unused prime with each probability at most $4\varepsilon$ by Markov. The moment then grows by a factor at most $1+4(e-1)\varepsilon\le e^{8\varepsilon}$.

For a uniform random list the same averaging yields $\mathbb E_{\rm list}\mathbb E_B e^{V_k}\le e^{2k\varepsilon}$ by iteration. With probability $1-o(1)$ the second bound of (17) holds. The expected number violating the first bound is at most $2k\varepsilon L^\xi$, so dropping $O(k\varepsilon L^\xi\ell)$ positions suffices with probability $1-o(1)$. Fix either kind of list satisfying (17).

### 11.2. The exceptional paths in the pointwise upper bound

Draw $s$ independent uniform vertices. Let $J$ be the set of retained positions at which at least $s/2$ of the individual transitions are bad, and $j=|J|$. For $j>0$, at least $s/3$ vertices have at least $j/4$ individual bad positions in $J$, by counting the total of at least $sj/2$ bad incidences. Select $m=\lfloor s/4\rfloor$ of these vertices by index. For fixed $J$ and fixed selected indices, the probability of the required individual bad counts on the selected vertices is at most
$$
 \min\{4 L^{-\xi},\exp(8k\varepsilon+\ell-j/4)\}^{m}. \tag{18}
$$
This follows by Markov on the count in $J$ and on the full exponential moment in (17), and independence of the selected vertices.

Condition on the entire paths of these $m$ vertices **without** conditioning the other paths on the bad-count event. The other vertices still have their independent laws. At every retained position outside $J$, require fewer than $s/2$ bad transitions and success on the target. Once the other prefixes have been revealed, the count restriction is either impossible or leaves at least $s/4$ good transitions among the unselected vertices. Pairing these good laws as in §9.6 bounds the point probability of the requested sum by
$$
 p_i^{-2}+(1-\xi^2/4)^{\lfloor s/8\rfloor}
 \le (1+o(1/k))p_i^{-2}
$$
uniformly, including arbitrary unit multipliers. Iterating over prefixes, dropping all constraints in $J$ and all omitted targets, gives an upper bound $(1+o(1))\prod_{i\notin J,\ i\ {\rm retained}} p_i^{-2}$ times (18). For $j=0$ the same argument directly bounds the contribution by $(1+o(1))/d^2$.

There are at most $2^s$ choices of selected vertices by index and $k^j$ choices of $J$. Since $k\le L$ and $p_i^2\le L^{2+20\xi}$, relative to $1/d^2$ the total for $j>0$ is bounded by
$$
 (1+o(1))\sum_{j=1}^k 2^s L^{4j}
 \min\{4L^{-\xi},\exp(8k\varepsilon+\ell-j/4)\}^m=o(1).
$$
For $j\le100(k\varepsilon+\ell)$ use $4L^{-\xi}\le e^{-\xi\ell/2}$ and $m\ge s/5$. The log summand is at most $s\log2+400(k\varepsilon+\ell)\ell-s\xi\ell/10$, less than $-s\xi\ell/20$ eventually. Beyond that cutoff the second entry is at most $e^{-j/8}$ and the log summand is at most $s\log2+4j\ell-sj/40\le-sj/80$ eventually. This proves the pointwise upper bound even with repetitions.

The lower bound follows from the proof of §9.6 on two groups of $s/2$ vertices, conditioning on the full earlier prefixes and averaging on retained sum prefixes. In (17) the individual bad probability is below $1/4$ and the good gap is $\xi/2$. The loss from repetitions is at most $\binom{s}{2}/|B|=o(d^{-2})$. This proves (16). Sections 12–13 sharpen the estimate on the longest lists.


## 12. Matching the progression obstruction at long lengths

The collaboration thread supplied the second list threshold below. It reduces the exceptional prime budget for a weaker local dispersion test. In combination with §11 this gives the order of the sufficient number of summands at $k\asymp\log M/\ell^2$. The conclusion is about **selected** products in the given band and a worst-case example.

### 12.1. Simultaneous extraction for narrow lists

We may choose $\xi$ sufficiently small in the proof of (1). In fact the contradiction there rules out failure for any sequence of fixed choices $\xi_i\downarrow0$ with arbitrarily large counterexamples at each $\xi_i$. Put
$$
 R_0=\lceil4L/\ell\rceil,\qquad D_0=\lfloor L^{2-20\xi}\rfloor .
$$
Allow instead distributions on lists of size at most $D_0$, with total weight per prime at most $1/R_0$, and define $G_\pi$ using outside tolerance $\xi/100$. We claim that (1) holds for these lists as well.

Otherwise take $G=G_\pi$ as in a failure of (1). At $\beta=(a+0.6\xi)/\ell$, the uniform test gives $F_G(\beta)\ge0.1\xi\log|G|/\ell>0$. An optimizing law $\mu$ has at least two support points, hence at most $L/\ell$ primes of the band are constant on the support modulo $p$. Their combined list weight is at most $1/4$. Thus at a nonconstant prime one list $S$ captures all but $t\le\xi/50$ of the marginal. Restrict its residue law modulo $p^2$ to $S$ and normalize to $\nu$. For fixed small $\xi$ and $N\to\infty$ the original first cap vanishes by the atom dichotomy, so the first cap of $\nu$ vanishes too. We have $D_0<p^2/2$ eventually. The [sharp local comparison](sharp-slicing.md) and Hölder on the at most $D_0^3$ compatible tuples, with $\kappa=e^{-2a}$, give
$$
 1-4\xi/50\le 1-4t
 \le\mathcal E(\nu^{(3-\beta)/4})
 \le D_0^\beta(\kappa+o(1))^{1-\beta/3}
 \le \exp\big(-(20a-1.2)\xi+o(1)\big).
$$
This is impossible, since $20a-1.2>1.4$ and $0<\xi<1/100$. This uses the exact unweighted optimizer at a single prime and needs no sequential lift.

In §3 include the uniform $R_0$-list assignments of this type in the same union bound. There are again only $\exp(\operatorname{poly}(L))$ assignments and the estimate on $E(G_\pi)$ is identical. The new $B$ has all the earlier properties, including (5)–(7), and also
$$
 \max_{|S|\le D_0}\Pr_{x\sim U}(x\bmod p^2\in S)\le1-\xi/200 \tag{19}
$$
for the uniform law on every $U\subseteq B$ of size at least $|B|/W^2$, at all but fewer than $R_0$ primes depending on $U$.

### 12.2. Fourier decay and the number of terms

Consider a residue law satisfying (19) at $q=p^2$. For any nontrivial character, the preimage of a circular arc of length $L^{-40\xi}/4$ in turns has at most
$$
 q L^{-40\xi}/4+p\le D_0
$$
points for large $N$, since the order is either $p$ or $p^2$. Centre the arc in the direction of the mean of the character (arbitrary if zero). The mass outside it is at least $\xi/200$. Taking the real part after rotation gives
$$
 |\widehat\mu(j)|\le 1-c_\xi L^{-80\xi},\qquad j\ne0 \pmod q ,
$$
for some $c_\xi>0$. Thus the sum of at least $s/4$ independent such laws with arbitrary unit multipliers, and any further independent laws, has point probabilities within $\exp(-c_\xi s L^{-80\xi}/4)$ of $1/q$ by finite Fourier inversion.

Use §11 with bad prefixes defined by failure of (19) and $\varepsilon_0=R_0/(P-k)\asymp_\xi L^{-10\xi}$. The bound for tiny fibres there is $o(\varepsilon_0)$ even with the exponential weight. Consequently (17) holds with $\varepsilon_0$. Take an integer
$$
 s=\left\lceil C_\xi' (L^{80\xi}\ell+k\varepsilon_0)\right\rceil
$$
with a sufficiently large constant depending on $\xi$. Then the last pointwise Fourier error is $o(1/(kq))$ uniformly. The exceptional paths in §11.2 have the identical estimates with $\varepsilon_0$ in (18), and give $o(1/d^2)$ in all. To verify the lower bound as well, at each retained position the probability that at least half the slots are bad, **without conditioning on any target**, is at most $2^s L^{-\xi s/2}$ by independence across vertices. For a lower bound one must also account for the specified earlier targets. Use the independent two-group argument instead. In each half the probability of too few good slots is exponentially small. Given good histories, the conditional sum is within $q\exp(-c_\xi \lfloor s/2\rfloor L^{-80\xi}/4)$ of uniform in total variation, so the total product error in each half is $o(1)$ by telescoping. Truncated convolution and the same collision subtraction as in §9.6 prove (16).

In particular for $k\asymp\log M/\ell^2$ within §6, $\log M\ge2L^{1-\xi}$ gives
$$
 \frac{k L^{-10\xi}}{L^{80\xi}\ell}\gg \frac{L^{1-91\xi}}{\ell^3}\longrightarrow\infty.
$$
Hence $s=O_\xi(k L^{-10\xi})$ distinct summands suffice for the uniform pointwise estimate, simultaneously for all targets and unit coefficients on one selected product of length $k$. The same conclusion holds after $O_\xi(k\ell L^{-9\xi})$ omissions from a typical list via §11.1. The progression example of §10 forces $s=\Omega_\xi(k L^{-10\xi})$ at long lengths even for positive signs, on every retained list of comparable size. Thus the dependence on $k,L$ matches in this worst-case range. The extension below addresses prescribed cardinalities bounded away from full density in the exponent. No matching lower bound is claimed for shorter lists or for existence alone.


## 13. Tradeoff between deletions and number of terms on typical lists

Here is the collaboration thread's refinement when the prime list is random and the allowed number of omissions is specified. Keep $k$ within §6, write $n=L/\ell$ and
$$
 H_* = kn/P,\qquad H_*\gg_\xi L^{80\xi}\ell,\qquad
 e^{20}H_*\le D=o(k),\qquad u=\log(D/H_*),
$$
where $D$ is an integer budget, unrelated to the earlier notation for $E^{1/3}$. The lower bound on $H_*$ holds in particular at $k\asymp\log M/\ell^2$. For uniformity in the constants one can take $H_*\ge L^{80\xi}\ell$. With probability $1-o(1)$ a list of $k$ distinct random primes admits at most $D$ deletions such that (16) holds on the remaining product for
$$
 s=\left\lceil C_\xi H_*\ell/u\right\rceil. \tag{20}
$$
This order is necessary in worst-case examples for every such budget on their allowed range of $k$. The assertions concern relative representation counts with an arbitrary choice of the retained positions after seeing the prime list, before the targets.

**Upper bound.** Use (19) and the original full ordered prefixes including the omitted levels. Drop a position if its bad mass under the original uniform law exceeds $16H_*/D$. At every step, given all preceding primes, the expected bad mass at the next prime is at most $(4+o(1))n/P$. Thus the conditional probability of an omission is at most $D/(2k)$. If $Z$ is the total omitted, then $\mathbb E 2^Z\le(1+D/(2k))^k\le e^{D/2}$ by iteration. Consequently $\Pr(Z>D)=o(1)$. The exponential moment on full paths in (17) still holds with $\varepsilon_0$ as in §12, and $k\varepsilon_0\le5H_*$ eventually.

In (18) the first entry becomes $64e^{-u}\le e^{-u/2}$. The sum up through $j\le100(k\varepsilon_0+\ell)$ has at most $k$ terms of log size
$$
 s\log 2+2400H_*\ell-su/10\le -su/40
$$
for a sufficiently large $C_\xi$, using $u\ge20$ and $\ell\le H_*$. For larger $j$ the exponential moment gives the same $-sj/80$ bound as in §11.2. Since $u\le \log(P/n)\le\ell$, the mixing requirement $s\gg_\xi L^{80\xi}\ell$ of §12 is met after enlarging $C_\xi$. The individual bad probability $16e^{-u}<1/4$ also suffices for the two-group lower bound. This proves (20).

**Lower bound.** As in §10 take progressions of length $H_{\rm AP}=\lfloor N^{1/3}\rfloor$, now on only
$$
 t=\lceil 100D/H_*\rceil
$$
disjoint blocks, each of $\lfloor n/20\rfloor$ primes in the band, leaving the other primes unused. This is feasible because $t=o(P/n)$ by $D=o(k)$. The ambient fit, (2), and retention of at least $H_{\rm AP}/2$ elements from each progression by every $B$ satisfying (5) follow exactly as in §10. For instance one can take $k$ up to $\xi L/(2000\ell^2)$ in this family, guaranteeing the size condition in §6 independently of $t$.

The total number of sampled positions in these blocks has expectation $kt\lfloor n/20\rfloor/P\ge(5-o(1))D$ and variance at most the mean by sampling without replacement. Thus with probability $1-o(1)$ at least $2D$ positions lie in the blocks. After any $D$ omissions at least one block still has $D/t\ge H_*/101$ retained positions. The argument of §10 forces the maximum ratio to the nominal average to be at least
$$
 \exp\left(2H_*\ell/101-s\log(3t)\right).
$$
Since $\log(3t)\le u+\log303$, even a bounded pointwise upper ratio requires $s=\Omega(H_*\ell/u)$. The restriction $s\le H_{\rm AP}/6$ in §10 is automatic when testing smaller orders. The example may depend on the budget. A single such progression also shows that $\Omega(H_*)$ omissions can be necessary even for coverage, since the typical list contains $(1+o(1))H_*/20$ of its step primes and retaining any one of them fixes the corresponding residue of all positive sums of a given length.

**Prescribing the cardinality.** The collaboration thread pointed out that these examples extend to every prescribed $M$ with $2L^{1-\xi}\le\log M$ and $M\le N^{1-\tau}$ for fixed $0<\tau<1$. Use capacity $\lfloor\tau n/20\rfloor$ in each block. In §10 partition the band with this capacity, giving $t\asymp_{\xi,\tau}L^{10\xi}$. In the typical-list argument of §13 take $t=\lceil 100D/(\tau H_*)\rceil$. The expected number of sampled positions in the chosen blocks is still at least $(5-o(1))D$, with $D/t\gg_\tau H_*$ after deletions. The log cost $\log(3t)$ is $O_\tau(u)$ in §13. The steps are at most $N^{\tau/6}$, so lengths $\lfloor M/t\rfloor$ or $\lceil M/t\rceil$ adding to $M$ fit in disjoint intervals of total length $O(M N^{\tau/6})=o(N)$. We have $\log t=O_{\xi,\tau}(\ell)$, so $M^3/t^2$ dominates the required lower bound in (2), and $W^{-3}t^3=o(1)$ forces retention of at least half of each progression. Using $4t$ in place of $3t$ in the ratio bound absorbs the length rounding. This proves the matching order for these prescribed sizes with constants allowed to depend on $\tau$. The case $\log M/L\to1$ is separate.

