# Bounded commutator images after an adaptive choice of the quotient

[PROOF mod partite removal, provisional hand proof] The starting point is [primitive steps](primitive-steps.md) and the concurrent [primitive squares §§1–8](../primitive-squares.md). The new point is a choice of homomorphism **after** reading the full abelian data, with unbounded rank allowed on both sides. The derived image of each additional test has bounded order. The protocol is finite but may have arbitrarily many branches.

## 1. Statement

Use $B_l,T(m,l),a_m$ and $\alpha=\inf_m a_m$ of [primitive steps §1](primitive-steps.md). Let $G$ range over finite groups satisfying the identities of some $B_l$ at the fixed prime and permutation model. Suppose $A\subseteq G^2$ has $Q_G(A)=o(1)$. Fix $b,D,s\ge1$. On uniform independent $x,y$ allow the following observations.

1. Read any abelian quotient of exponent dividing $b$ on both inputs.
2. In each of at most $s$ further rounds choose, using all previous outcomes, a homomorphism $\rho:G\to F$ to a finite group of exponent dividing $b$ with $|F'|\le D$, and read $\rho(x),\rho(y)$.

Take the whole transcript $\mathcal T$, including the choice at each stage. Uniformly over these observations,
$$
     \mathbb E\big(\mathbb E[1_A\mid\mathcal T]-\alpha\big)_+=o(1).
                                                                    \tag{1}
$$
In particular at saturation $d(A)\to\alpha$ the conditional densities tend in $L^1$ to $\alpha$. The number of queries is fixed independently of the count hypothesis. Two different maps on the two inputs cost at most two queries. A fixed number of bounded-order maps or bounded-order characters of an abelian quotient can also be grouped by taking the joint map. None of the allowed observations requires the same target at distinct nodes. The statement includes an adaptive choice of an arbitrarily high rank extraspecial group of fixed exponent.

We prove the exact primitive-free case on $T(m,l)$ first, with $m\to\infty$ and unrestricted $l$. The only use of a global count hypothesis will then be the transfer in §5. In that case the precise obstruction to enlarging $b$ in one of the methods is described in [adaptive digits](../adaptive-digits.md).

## 2. Selecting commuting images simultaneously

Let $G=T(m,l)$. Refine the first observation to a surjection $\eta:G\to C$ onto an abelian group of exponent dividing $b$, including the full Frattini coordinates $\pi$. We can first replace $b$ by $\mathrm{lcm}(b,p)$. For $z\in C^2$ let $\rho_z:G\to F_z$ be the next homomorphism. Suppose $E\subseteq C^2$ has density at least $\zeta>0$. Fix $k\ge1$ independently of $m,l$.

For all sufficiently large $m$ there exist $z_0\in C^2$ and $g_1,\ldots,g_k\in G$ with independent $\pi g_i$ such that, with $h_i=\eta g_i$,
$$
   z=z_0+\left(\sum_i r_i h_i,\sum_i u_i h_i\right)\in E
                 \qquad(r,u\in(\mathbb Z/b)^k),                    \tag{2}
$$
and for **every** $z$ in (2) the images $\rho_z(g_i)$ commute pairwise. The points in (2) can have multiplicities. We require no prescribed readings for the starts.

Choose an arbitrary set section $\sigma:C\to G$. At $z\in E$ put $L_z=C_{F_z}(F_z')$. Its index is bounded by $D!$ by the conjugation action on the derived group. Commutators in $L_z$ are central in $L_z$. Choose representatives of its left cosets. At $(z,t)\in E\times C^k$ write
$$
      \rho_z(\sigma(t_i))=r_{z,i} c_{z,i},\qquad c_{z,i}\in L_z,
$$
and record the coset indices of the $r_{z,i}$ and the codes of all $[c_{z,i},c_{z,j}]\in F_z'$ for $i<j$. Use any fixed injection at each $z$ into the corresponding common finite code set. The total alphabet size is at most $(D!)^k D^{\binom{k}{2}}$. Thus one code occurs on a set of positive density in $C^2\times C^k$ depending only on the fixed parameters.

Apply the homomorphism counting lemma of [primitive squares §6 (4)](../primitive-squares.md) to that set, using all the slots
$$
 \left(z_0+(r\cdot h,u\cdot h),\ (t_i+e_i h_i)_{i=1}^k\right),
 \quad r,u\in(\mathbb Z/b)^k,\quad e\in\{0,1\}^k.                \tag{3}
$$
The joint probability for independent uniform $z_0,t,h$ is bounded below. For completeness, with $N$ slots $a+L_i h$ on an abelian group and $h$ in an abelian parameter group, write $h=\sum w_i$, $a=v-\sum L_i w_i$ using independent uniform $v,w_1,\ldots,w_N$. The $i$th test omits $w_i$. At fixed $v$ all successful tuples with $h=0$ are face-disjoint. Their mean count over $v$ is the density times the size of one face space. Apply [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6) on a positive fraction of $v$ to obtain the asserted lower bound. The $L_i$ in (3) are additively linear. The images of uniform independent $h_i$ in $\mathbb F_p^m$ fail independence with probability at most $\sum_{j=0}^{k-1}p^{j-m}$. Thus the desired choice exists.

Now take
$$
                  g_i=\sigma(t_i)^{-1}\sigma(t_i+h_i).
$$
At each fixed $z$ in (2), equality of the representative indices gives $\rho_z(g_i)=(c_i^0)^{-1}c_i^1$, using superscripts for the two choices at coordinate $i$. For $i\ne j$ all four commutators $[c_i^a,c_j^d]$ are equal by the independent toggles in (3). Centrality makes the commutator of the two differences the alternating product of these four values, hence trivial. This proves the assertion. It would be insufficient to use only the two masks consisting of all zeroes and all ones. If the orders $|F_z|$ themselves are bounded we can instead code the full readings and make the lifted steps lie in all the kernels.

## 3. Initial abelian observations

For $s=0$ the exact case of (1) follows from [primitive squares §6](../primitive-squares.md). Here is a direct proof. If there is a positive-density upper tail at height $\alpha+\epsilon$ on $C^2$, choose $k$ with $a_k<\alpha+\epsilon$. Apply §2 to that tail with trivial additional maps. Map $T(k,l)$ to $G$ by $t_i\mapsto g_i$ and denote this map by $\phi$. Independent Frattini images ensure that primitive steps stay primitive, so every translated pullback to $T(k,l)^2$ is primitive-free.

Take independent uniform starts $X,Y$ on the fibres given by $z_0$ and use the pullback $(a,c)\mapsto(X\phi(a),Y\phi(c))$. Each slot is uniform over its particular pair of $\eta$-fibres in (2) by right translation. The expected pulled-back density is at least $\alpha+\epsilon$, whereas every realization has density at most $a_k$. This proves the base case.

## 4. Induction on the number of further observations

Suppose (1) is known in the exact case for $s-1$ with every fixed choice of bounds. For a transcript with $s$ further rounds, let
$$
             Y=1_{\{\mathbb E[1_A\mid\mathcal T]>\alpha\}},\qquad
             U(z)=\mathbb E[(1_A-\alpha)Y\mid (\eta x,\eta y)=z].
$$
Then $U(z)\ge0$ and its mean is the left side in (1). We may include $\pi$ in the first observation by refinement and conditional Jensen, or keep the same output test if the first observation has already been refined. In the latter case one uses just the positive upper tail of $U$, without needing pointwise nonnegativity.

If the conclusion fails, there is some fixed $\epsilon>0$ with $E=\{U\ge\epsilon\}$ of density at least $\epsilon$ along a subsequence. Choose $k$ so large that the inductive bound on every primitive-free mark on $T(k,l)^2$ is below $\epsilon/2$, uniformly in $l$. Use §2 on this $E$ and the maps of the first further round. Pull back as in §3.

For each **fixed** pair $X,Y_0$ of translating elements in the specified fibres, read first the full abelianization modulo $b$ on the two arguments of $T(k,l)$. This determines their translated $\eta$ values. Therefore it also determines $z$ and the choice of $\rho_z$. On the whole restricted subgroup $\rho_z\circ\phi$ is abelian of exponent dividing $b$ by §2. Hence this **same initial abelian reading** determines the translated $\rho_z$ outcomes. Every subsequent query is still a homomorphism on $T(k,l)$ followed by multiplication by fixed elements depending on the node and the two starts. The pulled-back indicator $Y^*$ is measurable with $s-1$ further rounds. The uniform inductive bound gives
$$
              \mathbb E_{a,c}(1_{A^*}-\alpha)Y^*
                                \le\epsilon/2.                    \tag{4}
$$
Average this inequality over $X,Y_0$. For fixed $a,c$ the actual translated cell is uniform on its pair of fibres, with the original transcript evaluated there. Its expected contribution is $U(z)\ge\epsilon$ by (2). This contradicts (4). In particular there is no need to find translations that work for all tests separately.

## 5. Passing to arbitrary marks with vanishing counts

Pull back the entire protocol by the random map and independent translations of [primitive steps §2](primitive-steps.md) at fixed rank $m$ and the precision $l$ of the ambient identities. For each fixed realization all observed values are obtained from allowed homomorphisms by fixed relabellings on the left. The expected primitive count on the pullback tends to zero. By [primitive steps §3](primitive-steps.md) delete all primitive squares with expected cell loss $o(1)$ at this fixed $m$, using Markov and the trivial bound one on bad realizations.

Test against the pullback of the **original** positive-excess event, without recomputing it after deletion. For every cleaned mark its correlation with $1_{A^*}-\alpha$ after cleaning is at most the exact bound at $m$. Restoring the lost cells costs their density. Taking expectations gives the same upper bound plus $o(1)$ for the original excess, since the two translations make each fixed cell uniform. Let $m$ increase last. This proves (1).

The argument also allows an initial bounded-cost decision tree of [primitive squares §8](../primitive-squares.md) before this protocol. In the exact case, on a leaf the remaining subgroup has Frattini image dimension at least $m$ minus the cost. Partition the two cosets into pairs of cosets of the same subgroup on that many independent lifts. Each pair is a translated copy of a smaller evaluation group, with primitive steps preserved. Apply (1) there with the subsequent observations pulled back, and average with the leaf probabilities. The same transfer then works with fixed initial cost. The bounded-exponent requirement for queries **after** unrestricted abelian data remains in place.

## 6. The binary endpoint and conditional Fourier coefficients

Use the binary endpoint $W=V\times Z$ of [word flows (6)](../word-flows.md), with product
$$
     (v,z)(v',z')=(v+v',z+z'+B(v,v')) .
$$
Here $Z$ is an elementary abelian central subgroup and $W$ has exponent dividing four. Let $G$ have the identities as above at $p=2$ and map onto $W$. Write
$$
 f_{a,c}(z,w)=\mathbb E[1_A-\alpha\mid
               x\mapsto(a,z),\ y\mapsto(c,w)] .
$$
Conditional on $a,c$ the coordinates $z,w$ are independent uniform on $Z$. If $Q_G(A)=o(1)$ and $d(A)\to\alpha$, then
$$
  \mathbb E_{a,c}\max_{\lambda,\mu\in Z^*}
    \left|\mathbb E_{z,w} f_{a,c}(z,w)(-1)^{\lambda(z)+\mu(w)}\right|
                            =o(1).                                \tag{5}
$$
Indeed after reading $a,c$ choose maximizing forms (ties arbitrary). Read the homomorphism
$$
         W\to W/(\ker\lambda\cap\ker\mu)
$$
on the two inputs, taking both kernels inside $Z$. The target has exponent dividing four and derived group of order at most four, since $W'\le Z$. The two evaluations and the sign of the coefficient are functions of this transcript. Apply (1) at saturation to bound the correlation. In particular the mean fourth-power Fourier sum on those fibres is $o(1)$ by Parseval. The same proof works with any central elementary abelian kernel over an abelian quotient of bounded exponent, using complex phases at odd primes.

Equation (5) controls a maximum, even with separate frequencies at every base point. It gives no direct bound on the total nonconstant Fourier mass. For example on $Z=\mathbb F_2^j$ the bounded function $(-1)^{z\cdot w}$ on $Z^2$ has all normalized Fourier coefficients of modulus $2^{-j}$ and mean square one. This example concerns Fourier information alone. No construction of an avoiding mark is asserted.

## 7. A larger class of targets

The proof of §§1–5 only used boundedly many cosets and boundedly many possible commutator values within the chosen subgroup. Thus it suffices that each $F$ have exponent dividing $b$ and **some** subgroup $L$ of uniformly bounded index with $|L'|$ uniformly bounded. Pass to $C_L(L')$ of bounded index to use the same code. Neither subgroup has to be normal. In particular any bounded-index abelian subgroup qualifies, even when the derived group of the full target is large. The proof with an outer tree uses this extension only after restricting the maps by precomposition, so the original target may be kept.

For multiple successive rounds this does not impose a common abelian subgroup on the original list of targets. The subgroup selected in §2 only has to make the images in the *first* remaining round commute. Later maps depend on the finer information available after taking the pullback. This is the reason for using the uniform induction over all protocols.

## 8. Finite checks

[DATA] [Checker](check_adaptive_fibres.py) used 1,682 triples and 944 slot cells to check the complete face lifts of [primitive steps §3](primitive-steps.md) including the trivial cyclic group. The commutator division in §2 passed on all 4,096 and 531,441 ordered quadruples of the upper unitriangular groups of degree three at two and three, and on 60,000 common-coset samples in degree four at two, with seed 11571009. The four equal commutator tests passed on 1,216, 53,217 and 60,000 quadruples respectively. Keeping only the two simultaneous endpoints falsely predicted commutation on 768 and 104,976 quadruples in degree three. For instance take the two endpoint pairs $(1,y),(x,1)$ for noncommuting $x,y$ there. The final test verified the flat transform in §6 at all 1,364 frequencies for dimensions one through five. These are local identity checks. No asymptotic counting theorem or induction is certified by the finite tests.
