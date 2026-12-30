# Extending the exact covering thresholds by sieving and marginal correction

Local research draft, 2026-12-27. Unreviewed. This strengthens [Theorem C](aggregate-cover.md) for the full band of fine labels. We sieve simultaneously against a growing prefix of an ordered tuple, then correct the small residual bias in the one-vertex marginals. The correction uses the square of a centred two-point averaging operator.

## 1. Statement

Use all the notation and hypotheses of [Theorem C](aggregate-cover.md), with $P=(y/l^2,y]\cap\mathbb P$, $y=L^k$, fixed $k\ge3$, $0<\epsilon<1$, $H=\sum_{p\in P}(p^2-1)^{-1}$. Let
$$ B=\left\lfloor{\epsilon L\over100 k l}\right\rfloor . $$
**Theorem C+.** All conclusions of Theorem C and its linear criterion (3) for the fine array hold throughout
$$
 3\le M\le {B\over1000H}. \tag{1}
$$
In particular this reaches $M\gg_{\epsilon,k} L^{k+1}/l^2$ at the upper end. The exact inclusion probabilities are on all of $W$. As in Theorem C this is a result about forcing legality at the band primes by equality of unknown expectations, without prescribing external zeros.

It suffices to realize arrays $R_0,R_p$ from §3 there. For $R_0$ use one class $V_1=V$, the agreeing vertices given $S,u_S$, with quota $M$. For $R_p$ work within one cell of opposite labels modulo $p^2$ at $p\notin S$, with two classes $V_+,V_-$ and fixed quotas as in that proof. Use $Q=P$ in the first case and $Q=P\setminus\{p\}$ in the second. Within a class no other restrictions have been imposed. Write $n_a=|V_a|$ and $k_a$ for its quota. We seek a law on ordered tuples with the specified class of each slot, having **exactly uniform** marginal in its own class at each slot, with no equal or opposite labels at any prime in $Q$. All classes have size $N^{1-o(1)}$ uniformly.

At $q'\in Q$ use the label $\{\pm i\bmod(q')^2\}$ of a vertex $i$. To simplify notation write $z$ for such a prime and
$$ D_z=z^2-1,\qquad h_z=2/D_z,\qquad H_2=\sum_{z\in Q} h_z^2. $$
The ideal label probabilities are $h_z$ even when $z\in S$, since there is one allowed residue per opposite pair in that case. Put $h_*=\max_{z\in Q}h_z$. We have
$$
 H\asymp l/y,\qquad h_*\ll l^4/y^2,\qquad
 MH=O(B),\qquad Mh_*=o(1),\qquad M^2 H_2=o(1). \tag{2}
$$
Indeed $H_2\le2h_*H$, and the last bound follows from $B^2 h_*/H\ll L^2 l/y=o(1)$. For the lower bound on $H$, use the elementary Chebyshev bounds $c t/\log t\le\pi(t)\le C t/\log t$ on an interval $(y/l^2,C' y/l^2]$ for sufficiently large fixed $C'$. The upper bound follows by dyadic subdivision. In particular $M$ is at most a fixed power of $L$.

## 2. Uniform counting against a prefix

For any class $V_a$ impose forbidden sets of at most $M$ unordered labels at each $z\in Q$, with sizes $t_z$. Uniformly the fraction of $V_a$ avoiding all of them is
$$
 (1+O(e^{-c B}))\prod_{z\in Q}(1-t_z h_z), \tag{3}
$$
where $c>0$ is fixed. Here and below a fixed power of $L$ multiplying such an error is absorbed by reducing $c$.

To check (3), take any set of at most $B+1$ primes in $Q$ and specify one unordered label at each. A further exact signed label at the active prime may be imposed by the class. The relative error of the product estimate is $O(N^{-\epsilon/5})$. Indeed the additional period multiplier is at most $y^{2(B+2)}\le N^{\epsilon/40}$ for large $N$. With Möbius truncation at $N^{\epsilon/3}$, the CRT error is $O(N^{1-\epsilon+\epsilon/40+\epsilon/3})$, the squarefree tail $O(N^{1-\epsilon/3})$, and every specified main count is at least $N^{1-\epsilon/40-o(1)}$. This is the count of [aggregate divisors §§2.1, 6.1](aggregate-divisors.md), including listed primes. Summing disjoint choices gives the same relative estimate for each intersection of forbidden events.

Use Bonferroni at the two consecutive orders $B,B+1$. The sum of the absolute main terms in either truncation is at most $e^\mu$, with $\mu=\sum_z t_z h_z\le2MH\le B/500$. The difference of the two ideal truncations is at most $(e\mu/(B+1))^{B+1}$. The ideal survival probability is at least $e^{-2\mu}$ since $M h_*=o(1)$. These facts give (3). No independence of the forbidden sets from other, previously chosen vertices is needed once the sets have been fixed.

A prefix of $t$ compatible vertices forbids exactly $t$ unordered labels at every prime in $Q$. Hence the number of choices of the next slot in class $a$ always equals
$$ n_a F_t(1+O(e^{-cB})),\qquad
 F_t=\prod_{z\in Q}(1-t h_z). \tag{4}$$
There is at least one choice. The primes of $Q$ are nonempty, so repeated vertices are automatically excluded. For **any** order of the slots and any compatible starting prefix, multiply the upper and lower bounds on the branching numbers in (4) to count completions. The relative error is still exponentially small in $B$. Therefore for a uniformly sampled compatible tuple $(X_1,\ldots,X_M)$ with fixed slot classes $a_i$, writing $K(x,y)$ for the indicator of compatibility at every prime in $Q$, we have
$$
 n_{a_i}\Pr(X_i=x)=1+O(e^{-cB}),\qquad
 n_{a_i}n_{a_j}\Pr(X_i=x,X_j=y)
 ={K(x,y)\over F_1}(1+O(e^{-cB}))\quad(i\ne j). \tag{5}
$$
For the second formula enumerate those two slots first. The estimate holds across and within classes. Here $F_1=1-O(H)$.

## 3. Two steps of the centred compatibility operator

For class indices $a,b$ let $T_{ab}$ average a function on $V_b$ against the kernel $K(x,y)/F_1-1$, with the uniform probability measure on $V_b$. All operator norms in this proof are for the supremum norm. We have
$$
 \|T_{ab}\|\ll H+e^{-cB},\qquad
 \|T_{ab}T_{bf}\|\ll H_2+e^{-cB} . \tag{6}
$$
The first estimate follows from (3) with one forbidden label per prime, and the bound on $1-F_1$. For the second, fix $x\in V_a$, $w\in V_f$, average in $V_b$, and let $J_z(x,w)$ indicate that their unordered labels coincide at $z$. The product kernel, by (3) with one or two forbidden labels, is
$$
 {\prod_z (1-2h_z+h_z J_z(x,w))\over F_1^2}-1+O(e^{-cB}).
$$
Every factor after division by $(1-h_z)^2$ differs from 1 by $O(h_z^2+h_zJ_z(x,w))$. The sum of these errors is $O(H)=o(1)$, so the absolute value of the kernel is bounded by a constant times
$$ H_2+\sum_z h_z J_z(x,w)+e^{-cB} . $$
For uniform $w\in V_f$, $\Pr(J_z(x,w)=1)\le 2h_z$ by the single-prime estimate. Averaging proves (6).

Write $P_a$ for subtraction of the uniform mean on $V_a$. It has norm at most 2. The operators $U_{ab}=P_a T_{ab}P_b$ satisfy the same two estimates (6). Indeed each row and column mean of the kernel of $T_{ab}$ is $O(e^{-cB})$ by (3), so $\|U_{ab}-T_{ab}\|=O(e^{-cB})$.

## 4. Correcting all marginals exactly

Work on arrays of functions $f_i$ of zero uniform mean on $V_{a_i}$, with the maximum of their supremum norms. Let
$$
 v_i(x)=n_{a_i}\Pr(X_i=x)-1,\qquad
 Y_f=\sum_{i=1}^M f_i(X_i).
$$
Perturb the uniform law of compatible tuples by the multiplier $1+Y_f-\mathbb E Y_f$. The change in marginal densities relative to their uniform measures is the linear map
$$
 (\mathcal D f)_i(x)
 =n_{a_i}\mathbb E\big[ \mathbf 1_{\{X_i=x\}}(Y_f-\mathbb E Y_f)\big].
$$
The output has zero mean at each slot. On the specified spaces (5) gives
$$
 \mathcal D=I+\mathcal A+\mathcal E,\qquad
 (\mathcal A f)_i=\sum_{j\ne i}U_{a_i a_j}f_j,\qquad
 \|\mathcal E\|\ll M e^{-cB}. \tag{7}
$$
In detail, apply $P_{a_i}$ to the output, which leaves it unchanged. The diagonal block before this projection is multiplication by $1+v_i$, up to the subtraction of the product of means. The off-diagonal kernels before projection are $K/F_1+O(e^{-cB})$. The constant part acts by zero on $f_j$, and the subtracted product of means contributes $O(e^{-cB})$ per block since $\mathbb E f_j(X_j)=O(e^{-cB})\|f_j\|_\infty$. This proves (7) also when two slots use the same class.

The first estimate of (6) only gives $\|\mathcal A\|\ll MH+o(1)=O(B)$. But its **square** has norm $O(M^2(H_2+e^{-cB}))=o(1)$ by the second estimate. Thus
$$
 (I+\mathcal A)^{-1}=(I-\mathcal A)(I-\mathcal A^2)^{-1}
$$
has norm $O(1+B)$ by a convergent geometric series. The last term in (7) is small enough that $\mathcal D$ too is invertible with inverse norm $O(1+B)$. Take $f=-\mathcal D^{-1}v$. The multiplier is positive because $2M\|f\|_\infty=O(M(1+B)e^{-cB})=o(1)$. It has expectation 1, all resulting marginal densities are exactly 1, and its support consists only of compatible tuples.

For the active prime mix the two possible quotas as in [Theorem C §3](aggregate-cover.md) and weight each cell by size. Uniform slot marginals give precisely the needed uniform inclusion probabilities. The common mark, Helly intersection, and the upper and lower bounds of that theorem now apply unchanged. This proves C+. $\square$

## 5. What this gains

The extra factor $B$ comes from counting avoidance of the entire prefix and inverting a small **two-step** correlation. A maximum-degree packing argument alone only gives a constant times $1/H$. The method still needs (3) uniformly for every compatible prefix, down to ideal densities $e^{-O(B)}$. It gives no construction in the near-linear regime of [S1–S2](aggregate-signed.md). Conversely those signed high-rank examples do not decide whether every system below the covering threshold admits populations with a conflict in each sample.

## 6. Both digits on the unit support

The coarse extension of [Theorem C §6](aggregate-cover.md) also has a growing-prefix version. Use $W'$ and the orientation prior of [D2](aggregate-lifts.md), with
$$
 B_c=\left\lfloor{\epsilon L\over2000 k^2 l}\right\rfloor,\qquad
 H_c=\sum_{z\in P}{1\over z-1}.
$$
Allow the array to include all equalities and oppositions modulo $z$ as well as modulo $z^2$. The same thresholds $q-1,q$ hold for $3\le M\le B_c/(1000H_c)$, with uniform marginals on $W'$ and excluded vertices of marginal zero. The upper endpoint is $\gg_{\epsilon,k} L/\log l$.

Indeed work with unordered **coarse** labels at all $z\in Q$ and take $h_z=2/(z-1)$. Their ideal distribution is exactly uniform. Even on a listed prime, each coarse unordered pair has $z$ allowed lifts out of $z(z-1)/2$ allowed units. At the active prime retain the two exact opposite fine labels, which are also opposite and distinct modulo that prime. The uniform relative product estimate on $B_c+1$ specified coarse labels and up to one further fine label follows by summing disjoint point cells in D2 §2, taking its degree parameter $d=B_c$. Its error $O(N^{-\epsilon/(12k)})$ suffices for (3) after the change of parameters. We have $1/l\ll H_c\ll\log l/l$ by the Chebyshev bounds and dyadic subdivision, and $h_*\ll l^2/y$. Thus $B_c^2 h_*/H_c\ll L^2 l/y=o(1)$. All estimates of §§2–4 now apply with $B_c,H_c$. All pairs at inactive primes have no relation even at the coarse level, so the resulting array at an active prime is still unique up to permutation. The covering argument is unchanged.

