# A growing prime band and a power improvement to the slicing remainder

> **Update, rows 340–344.** [The sequential prime argument](sequential-prime-lifts.md) improves the coefficient of $1/\ell$ by an unspecified positive absolute amount. This excludes the earlier first-correction saturation hypothesis. See [the new handoff](HANDOFF-sequential-codex.md) for the scope of the conditional results and the checks.

Local proof draft. The independent collaboration thread proposed the robust sublist criterion, using all four event bits, and balancing on a minimum-ratio sublist. We combine these with the [power error for additive information](power-freiman-information.md) and the [leverage score argument](local-rank-amplification.md). We give the scales explicitly, including the growing degree and the increased number of prime-square wraps.

## 1. Statement

Let $A\subseteq[1,N]$ be nonempty and occupy at most half the classes modulo every odd prime square. This holds when all pair sums including doubles are squarefree. Write
$$
 L=\log(2N),\qquad \ell=\log L,\qquad n=L/\ell,\qquad \Delta=L/\ell^2,
 \quad m=8/11,\quad c_*=\log(3\sqrt3/4),\quad a=c_*/2 .
$$
There is an absolute $c>0$ such that, for sufficiently large $N$,
$$
 \boxed{\quad \frac{\log |A|}{\log N}\le
 m-\frac{4c_*}{121\ell}-\frac{c\sqrt{\log\ell}}{\ell^{3/2}}.\quad} \tag{1}
$$
This strengthens the order of the saving after the first correction in [the explicit gap](explicit-rank-gap.md). No explicit $c$ or threshold in (1) is claimed. The argument does not assume saturation at any of the earlier second-order coefficients. In particular it does not use any of the nested support, prefix entropy or full shift hypotheses.

As in [the optimizer variation](freiman-information.md), write $F_T(\beta)$ for the maximum log energy of $f=\mu^{(3-\beta)/4}$ over probabilities on a nonempty finite set $T$ in an integer lattice. Addition is in that lattice. Every maximizing quartet law, proportional to the product of the four $f$ values on $x_1+x_2=x_3+x_4$, has marginal $\mu$ in each slot, satisfies the four-linear inequality of that note and gives the subgradient $H(\mu)$ of $F_T$. The same proofs apply in every finite dimension by Fourier Hölder on the dual torus.

We prove the following useful stronger intermediate statement. Along **any** sequence with
$$
 b=\ell^{1/2+o(1)},\qquad b=o(\sqrt{\ell\log\ell}),\qquad
 \beta=\frac a\ell+\frac{ab}{\ell^2},\qquad b>0,
$$
one has, eventually,
$$
 F_A(\beta)<0.72ab\Delta . \tag{2}
$$
Only a fixed numerical gap $0.72<m$ is needed here. We have $F_A(a/\ell)=0$ for large $N$. Indeed [the forced progression, (2)–(3)](optimizer-small-primes.md) at this parameter has $w=\ell$ and progression step of log size at least $(c_0-o(1))L(\log\ell)^{1/4}>L$ for some $c_0>0$ unless the optimizer is a point. Every point test gives value zero in log units. Consequently any set $T$ projecting injectively by an additive coordinate into $A$ has $F_T(a/\ell)=0$ as well. For any law $\nu$ optimizing on such a $T$ at $\beta$, with support $B_\nu$,
$$
 \log |B_\nu|\ge H(\nu)\ge L\,\frac{F_T(\beta)}{ab\Delta}. \tag{3}
$$

To see how (2) implies (1), if (1) fails for every $c>0$, pass to a sequence with
$$
 \log|A|/\log N\ge m-4c_*/(121\ell)-o(\sqrt{\log\ell}/\ell^{3/2}).
$$
The [three-prime size bound](upper-eight-eleven.md) gives $\log|A|/L\to m$, and [the ordinary energy alternative](three-prime-energy.md) gives $\log(E(A)/|A|^3)\ge11\log|A|-8\log N-O(\ell)$. A uniform test thus gives
$$
 F_A(\beta)\ge (11+\beta)\log|A|-8\log N-O(\ell).
$$
The $1/\ell$ coefficients cancel since $11\cdot4c_*/121=ma$. Writing the size error in the lower estimate on $\log|A|/\log N$ as $-r_N$, with $r_N\ge0$, choose
$$
 D=\sqrt{\ell\log\ell},\qquad b=\sqrt{D\max(\sqrt\ell,|r_N|\ell^2)}.
$$
This has both required scale properties and $|r_N|\ell^2=o(b)$. The displayed lower bound is then at least $(m-o(1))ab\Delta$, contradicting (2).

## 2. Simultaneous integer lifts on a growing band

Assume a sequence violating (2). Let $\mu_0$ optimize on $A$ at $\beta$, with positive support $B_0$ and quartet $\Pi_0$. By (3), $|B_0|\ge\exp(0.72L)$. Put
$$
 C=\ell^{3/4},\qquad
 \mathcal P=\{CL<p\le2CL:\ p\text{ prime and }B_0\text{ nonconstant modulo }p\}.
$$
The prime number theorem and the prime divisors of one nonzero difference give $|\mathcal P|=(1+o(1))Cn$. For each such $p$ put $q=p^2$, $u=\log p=\ell+O(\log\ell)$. We require only the following one-prime assertion. There are a unit multiplier $a_p$, centre $c_p$ and scale $s_p$ such that, uniformly on this list,
$$
 Y_p=[a_p X-c_p]_q,\qquad
 Y_p/s_p\Longrightarrow g(z)\,dz,\quad g(z)=\pi^{-1/2}e^{-z^2},\qquad
 \frac q{4s_p}\ge (\sqrt{1/2}-o(1))\sqrt{\log\ell}. \tag{4}
$$
Brackets denote centred integer representatives. We detail why the earlier argument permits this growing $b$.

For the projected law $\nu$ modulo $q$, the first-residue cap vanishes by [the optimizer dichotomy](optimizer-small-primes.md), since the first digit is nonconstant. The four-indicator bound gives $\mathcal E(\nu^{(3-\beta)/4})\ge1$. Since $\beta u=a+O(b/\ell)$, Hölder on at most $q^3$ compatible tuples gives
$$
 \kappa-O(b/\ell)\le W=\mathcal E(\nu^{3/4})\le\kappa+o(1),
 \qquad \kappa=e^{-c_*},
$$
where the upper bound is [the sharp prime-square comparison](sharp-slicing.md). The qualitative inverse argument of [§§4–6 here](sharp-slicing-inverse.md) and [arithmetic ordering, §§2–4](sharp-slicing-arithmetic.md) only needs at most half occupancy, vanishing cap, $W\to\kappa$, the tilted lower bound and $\beta u\to a$. The reflection claim in the ordering note is unused. It gives the first two conclusions of (4), with $s_p=p^{2-o(1)}=o(q)$ also the sorted Gaussian scale.

The pruning estimate (6) in [the bounded remainder proof, §3](sharp-slicing-next-term.md) uses only those qualitative facts after its first display. Indeed any $p^{8/5}$ atoms have mass $o(1)$, the thresholds $p^{-7/5}u^{-12j}$ and the heavy, light and intermediate estimates are unchanged, and the comparison error is $o(1/u)$. It gives a normalized restriction converging to the same sorted profile whose real rearranged energy is at least $\kappa-O(b/\ell)$. Its scaled support is inside $[-q/(4s_p),q/(4s_p)]$. Apply [the direct radius argument, §§1–2](sharp-slicing-radius.md) with its parameter $u'=\ell/b\to\infty$ in place of $u$. Its permissible deficit $(\log\log u')/u'$ dominates $b/\ell$, and $\log u'=(1/2+o(1))\log\ell$. This proves (4). All applications are sequential, so the errors are uniform by taking a worst prime if necessary.

Apply the cyclic exponential moment proof of [the quantitative slicing estimate, §2](common-vertex-rate.md) to $|Y_p|/s_p$. At every fixed $v>0$ it gives
$$
 \Pr_{\mu_0}(|Y_p|\ge v q/4)\le\ell^{-(1/2)v^2+o(1)}.
$$
Indeed iterate the log moment bound down to fixed arguments starting at $2v\sqrt{(1/2)\log\ell}$, with $(3(r-1))^{O(\log\log\ell)}=1+o(1)$ for $r=4/(3-\beta)$. For the quartet defect $Z_p=(Y_{p,1}+Y_{p,2}-Y_{p,3}-Y_{p,4})/q\in\{-1,0,1\}$, bin each $4|Y_{p,i}|/q$ at mesh $1/100$. A nonzero defect requires sum of the four lower endpoints at least $4(1-1/100)$, hence sum of squares at least $4(0.99)^2$. By the actual four-indicator bound,
$$
 \Pr_{\Pi_0}(Z_p\ne0)\le \ell^{-1.5(0.99)^2+o(1)}.
$$
This mesh is chosen for the growing band. Subadditivity bounds the entropy of the entire defect vector by $Cn\ell^{-1.47015+o(1)}=o(b\Delta)$.

Lift $B_0$ to its graph $\mathcal G$ of all $Y_p$, retaining the original coordinate $X$. Some prescribed defect has mass $\ge\exp(-o(b\Delta))$. The Fourier integral for that translated count has absolute value at most the ordinary zero-defect graph energy of the same input. Conversely every graph equation projects to an integer equation. Therefore
$$
 F_A(\beta)-o(b\Delta)\le F_{\mathcal G}(\beta)\le F_A(\beta).
$$
Reoptimize on $\mathcal G$, obtaining $\mu$ with support $B$, entropy $H$ and quartet $\Pi$. The lift equations now hold exactly. We have $F_B=F_{\mathcal G}$ at the selected $\beta$ and $H\ge(0.72-o(1))L$ by (3). No assertion that all original integer equations survive the graph projection is needed.

## 3. The quotient lattice with variable tensor degree

Use standard deviation as the norm of an additive function modulo constants on the graph support $B$. As in [the integer length argument, §4](freiman-information.md), any nonconstant integer additive function has standard deviation at least $(1-o(1))\lambda$, where
$$
 \lambda=\frac{\exp(c_*/\beta)}{\sqrt{2\pi e}}
       \ge\frac{L^2 e^{-2b}}{\sqrt{2\pi e}}.
$$
This uses $c_*/\beta=2\ell/(1+b/\ell)\ge2\ell-2b$, with no small additive error required in this expansion. The length bound is uniform on the positive support of every optimizer at this $\beta$ on every subset of the graph, always using the current law. In particular with $H_0=e^{2.03b}$,
$$
 v_p=(Y_p-\mathbb E_\mu Y_p)/\lambda,\qquad
 \|v_p\|\le H_0 \tag{5}
$$
for large $N$ by the raw range $O(C^2L^2)$ and $\log C=o(b)$.

Let $V_0$ be the span modulo constants of the $Y_p$, of dimension $d$. It separates the vertices since $\prod_{p\in\mathcal P}p^2>N$. A basis chosen among the lifts still separates and records at most $O(C^2L^2)$ values per coordinate. Hence $d\gg n$, and $d\le|\mathcal P|$ gives $\log d\sim\ell$. Use the [power error, §5](power-freiman-information.md) with
$$
 \omega=\sqrt{\log\ell/\ell}.
$$
By the marginal identity and exact graph equation, the total correlation of the first three slots equals $\beta H-F_B(\beta)\le\beta H$. Hence
$$
 (c_*-O(\omega))d\le\beta H,\qquad
 2d\ell\le H+O(\omega L),\qquad d=O(n), \tag{6}
$$
since $b/\ell=o(\omega)$. This uses the actual entropy $H$ throughout.

Let $\Lambda$ be the full lattice of integer additive coordinates modulo constants on the graph support. Subtract the value at a base vertex to define the lattice. Put $\Lambda_0=\Lambda\cap V_0$. The Gaussian comparison of [the rank obstruction, (11)](noisy-rank-gap.md) gives log covolume $\ge H-O(n)$ for every rank-$O(n)$ sublattice whose real span separates the vertices. Indeed $\lambda^2/n\to\infty$ makes its Gaussian lattice sum $1+o(1)$ by packing. Hadamard on a basis in real span chosen from the lifts now gives
$$
 H-O(n)\le\log\operatorname{covol}(\Lambda_0)
        \le d(2\ell+O(\log\ell))\le H+O(\omega L). \tag{7}
$$
Also $X\in V_0$. Otherwise the class of $X$ modulo $\Lambda_0$ is divisible by $Q=\prod p^2$ since $Y_p-a_pX\in p^2\Lambda$ with $a_p$ a unit. Adjoining a representative of that divided class gives a separating lattice of log covolume at most $H+O(\omega L)+L-\log Q$, impossible since $\log Q=(2+o(1))CL$. The congruences therefore hold in $\Lambda_0$ by saturation.

Set
$$
 k=\lceil600 b/\log C\rceil+1,\qquad
 k\omega=o(1),\qquad k\log\ell=o(\ell),\qquad B_* = L^{2-1/(10k)} .
$$
We record the details needed for variable $k$ in [the quotient construction, §5](noisy-rank-gap.md). Minimize $\log\operatorname{covol}(D)-(\operatorname{rank}D)\log B_*$ among saturated sublattices of $\Lambda_0$, including zero. The minimum exists by discreteness of each exterior lattice. Every rank-$j$ such $D$ can be completed in real span by $d-j$ lifts, whence
$$
 \log\operatorname{covol}(D)\ge
 \log\operatorname{covol}(\Lambda_0)-(d-j)(2\ell+O(\log\ell))
 \ge 2j\ell-O(\omega L).
$$
A minimizer $D_*$ thus has rank $O(k\omega n)=o(n)$ and log covolume at most $o(L)$. Its span $V_*$ cannot contain $X$ by separation. In the orthogonal quotient lattice $\Gamma=\Lambda_0/D_*$ every rank-$j$ sublattice has volume at least $B_*^j$ by minimality. The packing and Gram matrix induction of [the rank obstruction, (13)](noisy-rank-gap.md) is exact for every integer $k$, giving shortest tensor length at least $B_*^k$.

Let $R_k$ be the span dimension of the powers $\bar Y_p^{\otimes k}$ in this quotient. Select $r\ge R_k-1$ independent powers whose span omits $\bar X^{\otimes k}\ne0$. In the tensor lattice modulo their saturated span the latter vector is divisible by the product of the $r$ corresponding prime squares. This uses the unit congruences raised to the $k$-th tensor power, still modulo each $p^2$. Use the divided vector with these $r$ independent vectors and compare volumes as in [the rank obstruction, (14)](noisy-rank-gap.md). It gives
$$
 (r+1)\big((2k-0.1)\ell-\tfrac12\log(r+1)\big)
 \le kL+kr(2\ell+O(\log\ell))-2r\ell.
$$
Here $r\le O(Cn)$, so $\log(r+1)\le\ell+O(\log\ell)$. In particular $(1.4-o(1))r\ell\le kL$, since $k\log\ell=o(\ell)$. Thus
$$
 R_k=O(kn). \tag{8}
$$

## 4. Every small sublist has many large singular values after a deletion

Let $E$ contain $V_*$ and the first $\lfloor0.0005n\rfloor$ eigenvectors of $\sum_p v_p v_p^\top$ on $V_0$ in decreasing eigenvalue order, taking just the span of their union. It has dimension at most $0.001 n$ eventually. Write $P$ for projection away from $E$ and $z_p=Pv_p$. By (5) and the eigenvalue cutoff,
$$
 \left\|\sum_p z_p z_p^\top\right\|_{\rm op}\ll C H_0^2. \tag{9}
$$
We claim that after deleting at most $0.1n$ indices, every sublist of size $j\le K=\lceil e^{13b}\rceil$ of the $z_p$ has at least $\lceil0.6j\rceil$ singular values at least $0.001$. Here $K=o(n)$.

In fact, greedily choose disjoint offending sublists until none remain or their total length $M'$ reaches $0.1n$. In the latter case $0.1n\le M'\le0.1n+K$. Enlarge $E$ by the left singular directions for singular values at least $0.001$ in each of these blocks. The enlarged subspace $E'$ has dimension
$$
 d'\le0.001 n+0.6 M'\le0.062 n.
$$
The sum of squared distances to $E'$ of the selected $v_p$ is at most $10^{-6} M'$ by the squared singular value formula applied separately to each block.

Use an orthonormal basis of $E'$ as the vector of additive coordinates $W$, and observe $T_i=W(X_i)+\sigma G_i$ in the four slots with independent-of-input matching Gaussian noises as in [the observation argument, §4](noisy-rank-gap.md). Take $\sigma=0.001/H_0$. For each selected $v_p$ predict its value in slot $i$ by the scalar product of its projection coefficients with $T_i$. The expected squared error, averaged over this list, is at most $2\cdot10^{-6}$ by the distance bound and (5). In **each** slot append the bit indicating average squared error at most $0.01$ at that vertex. Each bit passes with probability at least $0.999$ by Markov.

Write $T$ for the four observations, $Z$ for $T$ and all four bits, and $J=I(X_i;T_i)\le(d'/2)\log(1+\sigma^{-2})$. The exact matching heat inequality in [sharp information, §4](sharp-freiman-information.md) gives $I(\mathbf X;T)\le3J$ at any positive noise and in any dimension. Thus $I(\mathbf X;Z)\le3J+4\log 2$, while $I(X_i;Z)\ge J$. With $\alpha=(3-\beta)/4$, the conditional entropy comparison of [the observation argument, (8)](noisy-rank-gap.md) gives
$$
 \mathbb E\frac14\sum_i \big(F_B(\beta)-F_{\operatorname{supp}\mathcal L(X_i\mid Z)}(\beta)\big)
 \le I(\mathbf X;Z)-\alpha\sum_i I(X_i;Z)
 \le \beta J+4\log2 . \tag{10}
$$
For each realization of $Z$ the slot supports are subsets of $B$. The four losses are nonnegative. Among all passing slots and observations some nonempty passing fibre $T'$ therefore satisfies
$$
 F_{T'}(\beta)\ge F_B(\beta)-\frac{\beta J+4\log2}{0.999}.
$$
This averaging over four pass bits removes the factor four lost by a single-slot test. By (3), a new optimizer on $T'$ has support $B'$ of size satisfying
$$
 \frac{\log|B'|}{L}\ge0.72-\frac{0.062\cdot2.03}{0.999}-o(1)>0.59,
$$
since $\tfrac12\log(1+\sigma^{-2})=2.03b+O(1)$ and $\beta\ell\to a$.

At fixed observations the predictions are constants. Each selected $v_p$ which is nonconstant on $B'$ has variance at least $1-o(1)$ in the new law by the integer length bound in §3. The vertex test defining the passing fibre therefore forces at least $(0.99-o(1))M'$ lifts to be constant there. Fix any $\lfloor0.098 n\rfloor$ of them. Their unit residue conditions put the original integers in one progression of step $\exp((0.196+o(1))L)$. On reindexing this progression, [the three-prime bound](upper-eight-eleven.md) uses primes of polynomial size, coprime to this step since all its prime factors are at most $2CL$. Thus
$$
 \log|B'|\le(m(1-0.196)+o(1))L<0.59L,
$$
a contradiction. The greedy procedure must stop before reaching $0.1n$, establishing the claim.

## 5. Contradiction

On the retained list, of size $M=(1+o(1))Cn$, every $z_p$ has norm between $0.001$ and $H_0$ by the singleton case and (5). Normalize to unit vectors $u_p=z_p/\|z_p\|$. By (9) their frame bound is at most $e^{5b}$ eventually. Every sublist of length $j\le K$ still has at least $\lceil0.6j\rceil$ singular values at least $0.001/H_0\ge e^{-3b}$ by diagonal rescaling. Apply [the balanced local rank bound, (5)](local-rank-amplification.md) at the degree of §3. This gives
$$
 \dim\operatorname{span}(u_p^{\otimes k})\ge M C^{-1/4}
       =(1+o(1))\ell^{9/16}n .
$$
Since $P$ kills $V_*$, this family results from a linear projection of the tensors in (8) and nonzero rescaling. Its span has dimension at most $O(kn)=o(\ell^{9/16}n)$, since $k=o(\sqrt{\ell/\log\ell})$. This contradiction proves (2) and hence (1).

The ingredients here use half occupancy at the specified small and reindexed bands, with the forced progression also using the smaller primes. No independent distribution of the residue lists, GRH assumption or inverse theorem for the sparse case is used.

## 6. Extension to all polynomial cardinalities

The value $0.72$ in (2) was chosen to keep a direct comparison with the explicit gap proof. In fact for the same range of $b$,
$$
 \boxed{ F_A(\beta)=o(ab\Delta). } \tag{11}
$$
This part has **no three-prime size input**. We use only the forced progression at $a/\ell$ and the one-prime and information arguments of §§2–5. It is enough to rule out $F_A(\beta)\ge\xi ab\Delta$ for each fixed $0<\xi<1$.

The original and reoptimized entropy lower bounds become $\xi L$ and $(\xi-o(1))L$. Thus the graph and lattice arguments are unchanged, with $d\gg_\xi n$. In §4 take $\theta=\xi/100$ and keep the first $\lfloor\theta n/2\rfloor$ spectral directions together with $V_*$. Then $\dim E\le\theta n$ eventually. The frame estimate (9) now has a constant depending on $\xi$. Require only $\lceil\theta j\rceil$ large singular values at each small sublist. Collect disjoint offending blocks until reaching $0.52n$ selected columns, if possible. In that case $M'\le0.52n+K$ and $d'\le 2\theta n$ eventually. The four-bit estimate now yields a passing fibre satisfying
$$
 \frac{\log|B'|}{L}\ge\xi-\frac{2\theta\cdot2.03}{0.999}-o(1)>0 .
$$
On this support at least $(0.99-o(1))0.52n$ prime squares have fixed residues. The log of their product is at least $(2\cdot0.99\cdot0.52-o(1))L>L$. Two distinct integers in $[1,N]$ cannot agree at all these prime squares, contradicting the size lower bound. Thus the new local singular value assertion holds after deleting fewer than $0.52n$ columns. The frame and normalization estimates in §5 are unaffected, and the [fixed positive fraction version of (5)](local-rank-amplification.md) gives the same contradiction as before. This proves (11).

In particular for **every** fixed $0<\sigma<1$ there is $c_\sigma>0$ such that all sufficiently large $N$ and all $A$ as above with $M=|A|\ge N^\sigma$ satisfy
$$
 \boxed{\quad E(A)\le M^{3-a/\ell-c_\sigma\sqrt{\log\ell}/\ell^{3/2}} .\quad} \tag{12}
$$
Indeed, a violating sequence for every $c_\sigma$ would give
$\log(E(A)/M^3)\ge-(a/\ell+o(\sqrt{\log\ell}/\ell^{3/2}))\log M$.
Choose $b$ as in §1 dominating the absolute additional exponent error times $\ell^2$. The uniform test gives $F_A(\beta)\ge(\sigma-o(1))ab\Delta$, contradicting (11). The same estimate applies to every subset in the given cardinality range. It gives no uniform control of $c_\sigma$ as $\sigma\downarrow0$.
