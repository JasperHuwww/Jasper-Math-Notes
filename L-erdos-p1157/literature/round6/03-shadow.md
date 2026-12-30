# A path distribution that carries its own moment test

2026-12-30. [DEDUCTION, provisional] Sample an ordinary two-edge shadow path, choose one of its arms fairly, then choose an endpoint fairly. For **every** resulting law in a free linear triple system,
$$
                       \Gamma/d>10^{-9}.                           \tag{A}
$$
This avoids the three specified-column estimates for this family. It gives a quadratic bound in the deletion mass for arbitrary laws and a version with actual cross counts. The linear bound in the [shadow audit §6](../../audits/codex/round6-shadow.md) remains stronger at very small deletion mass. No dense-system extraction theorem is assumed.

## 1. Sources and target

[SOURCE] The [2011 weighted vertex-cover paper, abstract only, TCS 412, 7044–7048](https://doi.org/10.1016/j.tcs.2011.09.013) reports a primal-dual factor two for deleting vertices so that no three-vertex path remains. A factor two relative to the integer optimum need not be a factor two gap for the basic LP. On a clique of order $m\ge3$ the equal-weight integral and fractional costs are $m-2$ and $m/3$ before normalization. [Bock et al., v1, 18 Feb 2022, abstract](https://arxiv.org/abs/2202.09190) lower-bound the unweighted dissociation number using edges, components and induced cycles. The direction is an upper bound on deletion, with no sampled cubic moment. [Šámal, v3, 23 Nov 2015, pp. 1–2](https://arxiv.org/pdf/0911.2589v3#page=1) defines fractional covering by cuts via a uniform edge coverage requirement. Even a star has cut-covering number one and can carry many ordinary paths.

[CONDITIONAL] Use [one-mark chains (1)](../../one-mark-chains.md), [weighted shadow (4),(6)](../../weighted-shadow.md), [triangle coupling (2)](../../triangle-coupling.md) and the prediction idea of [pinned columns §5](../../pinned-columns.md). Work on the single ground set of size $n$. Use its full symmetric pair shadow $S$, with $F_i(x)=S_{ix}$ and uniform vertex average $\langle\cdot\rangle$. Write $x_i$ for the other end in the link matching at $i$ and use zero for tests with an undefined opposite vertex. Set
$$
 c_{ij}=\langle F_iF_j\rangle,\quad
 L_{ij}=\langle F_iF_j(F_j(x_i)+F_i(x_j))\rangle,\quad
 Q_{ij}=\langle F_iF_j F_j(x_i)F_i(x_j)\rangle.
$$
For independent $i,j\sim\pi$ put $P=\mathbb E Q_{ij}$, $d_i=\langle F_i\rangle$, $s=r=S\pi$, $(d,a,b)=\langle(s,s^2,s^3)\rangle$ and
$$
 \kappa=d-3a/2+P/2,\quad \delta=d-a-2b/3+P,\quad
 \Gamma=3\kappa+3\delta/2+P=9d/2-6a-b+4P .
$$
Each summand in the first expression for $\Gamma$ is nonnegative. Put $R_{ij}=3c_{ij}-d_i-d_j$. The inputs give $\mathbb E_{\pi^2}|R_{ij}|\le2\kappa+P\le\Gamma$ and $R_{ij}\le Q_{ij}$. Under zero witnesses, $Q_{ij}=0$ off the diagonal, $P=\sum\pi_i^2d_i$, and $L_{ij}=0$ on covered pairs. Both vanishing properties use linear triple structure.

## 2. A finite alternative, including nonzero budgets

[DEDUCTION] Take a random path $(j,i,k)$ with distinct vertices and $S_{ij}=S_{ik}=1$. The endpoints may be adjacent. Denote the centre law by $m$, the law of a uniformly chosen leaf by $e$, and **set $\pi=(m+e)/2$**. Write $\bar L=\mathbb E (L_{ij}+L_{ik})/2$, $\bar Q=\mathbb E Q_{jk}$, and $g=\Gamma/d$. The claim with errors is
$$
 g\le10^{-9}\quad\Longrightarrow\quad
          \bar L+\bar Q/300>2\cdot10^{-5}d.                       \tag{B}
$$
The expectation in $P$ still uses independent samples. The correlated path measures $\bar L,\bar Q$ and determines $\pi$.

**An averaged predictor.** Denote a uniformly oriented random arm by $(u,v)$, so both marginals are $\pi$. Put $t=r(x_u)$ on $F_u=1$, $J=1_{s\ge1/2}$ and $D_u=1-F_u+F_u1_{s>t}$. The error $E_{uv}=\langle J|F_v-D_u|\rangle$ obeys, for $0<\epsilon<1$,
$$
 \epsilon E_{uv}\le
 \langle F_u[\max(s,t)+(\epsilon-|s-t|)_+]\rangle
       -2\langle sJ(F_u+F_v-1)\rangle+L_{uv}.                    \tag{1}
$$
Indeed on active $u$ the error weighted by $|s-t|$ is $(s-t)_+-F_v(s-t)$. Edge reversal bounds $\langle F_uF_v t\rangle$ by $\langle s F_u(1-F_v)\rangle+L_{uv}$. Lower-bound $F_uF_v$ on the high half by $F_u+F_v-1+(1-F_u)(1-F_v)$. The last term with coefficient $2sJ$ pays for errors on inactive $u$. The tent pays the difference between $\epsilon$ and $|s-t|$.

Divide the averaged (1) by $d$ and condition on an active incidence. Its endpoint law $(s,t)$ is symmetric. The first two terms become the mean of
$$
 H(s,t)=\max(s,t)+(\epsilon-|s-t|)_+-(2s-1)_+-(2t-1)_+ .
$$
This uses *both* marginals of the arm. The piecewise affine function $H$ is $2\sqrt2$-Lipschitz. On the uniform upper triangle $s+t\ge1$, the mean of the maximum is $5/6$, each hinge has mean $5/12$, and the absolute difference has density $2(1-z)$ on $[0,1]$. Thus the remaining mean is $\epsilon^2-\epsilon^3/3$. The joint Wasserstein bound $(2+\sqrt3)\sqrt{\delta/d}$ gives
$$
 \mathbb E E_{uv}/d\le\epsilon+11\sqrt g/\epsilon+\bar L/(d\epsilon). \tag{2}
$$

**The leaves must disagree.** Put $z_i=e_i/\pi_i-1$ on the support. Then $|z_i|\le1$ and $\mathbb E_\pi z=0$. For $U=\mathbb E_\pi z_i F_i$, double cancellation gives $\langle U^2\rangle\le\Gamma/3$. Also
$\mathbb E_\pi z_i d_i=3\langle sU\rangle-\mathbb E_{\pi^2}z_iR_{ij}$.
Since $(J-2s)^2\le2s$,
$$
 \mathbb E_{j\sim e}(\langle JF_j\rangle-2d_j/3)
 \ge \langle Js\rangle-2d/3-\sqrt{2d\Gamma/3}-2\Gamma/3.          \tag{3}
$$
The size-biased marginal of $s$ is within $W_2\le(5/2)\sqrt g$ of $2s\,ds$. Comparing at $1/2+h$ costs at most $2h+25g/(4h^2)$ in probability. Hence $\langle Js\rangle/d\ge3/4-2h-25g/(4h^2)$.

On the other hand $3c_{jk}\le d_j+d_k+Q_{jk}$. The excess on the left of (3) is at most $\bar Q/3+\mathbb E\langle J|F_j-F_k|\rangle/2$. The common centre predictor bounds the second term by the mean centre-to-leaf error, at most twice the oriented average in (2). Take $h=1/500,\ \epsilon=1/50$. With $g\le10^{-9}$ the lower bound divided by $d$ exceeds $0.07773$. If (B) fails the upper bound is at most
$2(\epsilon+11\cdot0.000031623/\epsilon)+0.002<0.07679$.
This proves (B) and hence (A).

**Counting interpretation.** Let $M$ be the larger of the largest ordered atom of the oriented arm and the largest ordered atom of the randomly oriented leaf pair. A witness can be charged by at most $2\cdot7^3$ ordered arm tests and $7^3$ ordered leaf tests, by fixing the two labels, the common neighbour and, for $L$, the cross orientation. The [weighted shadow proof of (5)](../../weighted-shadow.md) covers the common-neighbour degeneracy. Consequently (B) forces $N_4>2\cdot10^{-5}nd/(687M)$. This requires both **pair** spreads. A small maximum individual vertex mass need not suffice.

## 3. Packings for an arbitrary ambient law

[DEDUCTION] Now fix any $\pi$ with $d>0$ under zero witnesses. Suppose a path distribution produces the arm-endpoint law $\sigma$ with $\rho\sigma\le\pi$ for some $0<\rho\le1$. Then
$$
           \Gamma(\pi)/d(\pi)>\rho^2/(1.5\cdot10^{10}).           \tag{4}
$$
Indeed $d\le2d_i+\mathbb E_j|R_{ij}|$ since $c_{ij}\le d_i$, so $d(\sigma)\ge(d-\Gamma/\rho)/2$. The directional derivative of $\Gamma$ at $\pi$ toward $\sigma$ is $3(\mathbb E_\sigma G_i-\Gamma)$ for the nonnegative three-position costs in [pinned columns §1](../../pinned-columns.md). The negative second and third moment terms are concave. The only possible positive remainder beyond the tangent is $4\sum d_i(\sigma_i-\pi_i)^2\le4P/\rho^2$. Thus $\Gamma(\sigma)\le7\Gamma/\rho^2$. Apply (A) to $\sigma$ and rearrange.

Let $p$ be the maximum total fractional packing of ordinary three-vertex paths with vertex capacities $\pi_i$ and $\tau$ the minimum deletion mass leaving maximum degree one. The LP dual is a nonnegative vertex cover with weight sum at least one on each path. Rounding at $1/3$ gives $p\le\tau\le3p$. A normalized nonempty packing gives $\rho=2p$ because no position has coefficient above $1/2$ in the arm law. A deletion set also meets every sampled path at a vertex of coefficient at least $1/4$. Thus the largest feasible $\rho$ is at most $4\tau$. In particular
$$
 \tau\le\min\left(8\cdot10^{20}g,\ \tfrac32\sqrt{1.5\cdot10^{10}g}\right).
$$
The first bound is from the separate [audit](../../audits/codex/round6-shadow.md). Neither argument finds a law by changing the vertex weights for the packing while leaving the moments fixed.

## 4. A cut test and an optimization problem

[SOURCE] Gale, [A theorem on flows in networks, 1957, Feasibility Theorem and Minimum Cut Theorem, pp. 1075–76](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-s.pdf#page=4), statements and reduction checked. In a finite capacitated directed network with supplies balancing demands, every set's net demand must be at most its incoming capacity, and these inequalities suffice.

[DEDUCTION] A sufficient condition for $\rho=1$ is
$$
  \pi(A)\le\sum_i\pi_i\min(1,|N_S(i)\cap A|/2)
                         \quad\text{for all }A.                  \tag{5}
$$
Send supply $\pi_i$ from left vertices to right copies demanding $\pi_j$, with capacity $\pi_i/2$ on each shadow arc $ij$. Minimizing over the left side of a cut for fixed right targets gives (5). Each normalized nonzero row has entries at most $1/2$, so is a mixture of uniform measures on distinct pairs. Indeed the polytope after doubling is $0\le x_j\le1,\sum x_j=2$ and fractional coordinates can be perturbed in pairs. Sample the centre with law $\pi$ and these two leaves. This gives $m=e=\pi$. For a regular shadow of degree at least two the uniform law works using the uniform neighbour kernel. For irregular graphs the degree-biased law works on components of minimum degree two. Neither operation guarantees a small moment loss.

If the maximum deficit in (5) is $D$, the flow of total $1-D$ has per-row output $a_i\le\pi_i$. Retain $b_i=(2a_i-\pi_i)_+$ in row $i$ with individual caps $b_i/2$. This is possible because truncating its largest entry or entries leaves at least $b_i$ (if only one is truncated use $a_i-\pi_i/2=b_i/2$ when $b_i>0$). The retained centre and leaf marginals are each bounded by $\pi$. Hence $\rho\ge(1-2D)_+$. At small $g$ a free system must exhibit a cut with deficit at least $(1-\sqrt{1.5\cdot10^{10}g})/2$. The independent list in [extreme transfer §5](../../extreme-transfer.md) has $D=1$. The perfect matching in [matching shadow](../../matching-shadow.md) admits no path and fails (5) on its entire support.

[CONDITIONAL] To search for a different law, fix $d_*>0$ and a path coverage floor $\rho_*>0$. Require $d\ge d_*$ and nonnegative path weights of sum $\rho_*$ whose arm-endpoint mass is coordinatewise at most $\pi$. For $f(s)=6s^2+s^3$, any fixed vector $y\in[0,1]^n$ gives a convex quadratic upper certificate for $\Gamma-\eta d$ at zero count,
$$
 4\sum_i d_i\pi_i^2+(9/2-\eta)d
       -\langle f(y)+f'(y)(S\pi-y)\rangle.                       \tag{6}
$$
It is exact at $y=S\pi$. A negative value for $\eta=\rho_*^2/(1.5\cdot10^{10})$ certifies a witness using the diagonal-only proxy. Searching all $y$ remains nonconvex. For a regular shadow of degree $qn$ with uniform $\pi$, $g=9/2-6q-q^2+4/n$. Even a large path packing at small $q$ then gives no useful upper bound on $g$.

## 5. A barrier specific to sampling actual blocks

[OBSTRUCTION] If $\pi$ is the law of a uniformly chosen endpoint of an arbitrarily sampled true block, then $r(x)\le2/3$ for every $x$ in a free system. A point seeing the whole block would complete a sail, as in [ambient profile §2](../../ambient-profile.md). More generally if $\pi$ contains a submeasure of mass $t$ of this form, put $u=t/3$. Its size-biased profile is supported below or at $1-u$. The first Wasserstein bound in §2 forces
$$
 g\ge\tfrac32(1-1/\sqrt3)^2\int_{1-u}^1(z-1+u)^2\,2z\,dz
    =\tfrac32(1-1/\sqrt3)^2(2u^3/3-u^4/6).
$$
At $t=1$ this exceeds $0.006$. In particular sampling the degree-biased random-walk law from all actual blocks cannot give the needed near-equality. A useful search must permit weights concentrated on incomplete pieces of blocks while still supporting paths.

[UNVERIFIED] I found no result forcing a second overlapping low-loss law from density or minimum degree alone. [The transfer audit](../../audits/codex/round6-transfer.md) permits the exact strip alongside a hypothetical dense free core, and [the ambient audit](../../audits/codex/round6-ambient.md) improves the endpoint coefficient to $97987/495000$ under the extra profile assumptions. The [star examples](../../star-results.md) can have nonzero subcubic budgets, so one must use (B) with its actual pair loads there. No zero-count exclusion for general BES follows.

## 6. A second obstruction from the external shadow bound

[SOURCE] Wu–Peng, [v3.0.0, 11 Dec 2026, Lemma 1, pp. 2–3](https://doi.org/10.5281/zenodo.25067086), statement and matching-test proof checked in the [archived text](../../ramsey/tmp/wu-v3.txt). In a sequence of linear systems with $o(n^3)$ ordered double crosses, every shadow cut limit is at most $1/2$ almost everywhere. In particular
$$
 \xi=\max_{A,B\subseteq V}n^{-2}\sum_{x\in A,i\in B}(S_{xi}-1/2)=o(1).
$$
Indeed a subsequence with a fixed positive excess would contradict the lemma on a further cut-convergent subsequence. This uses cut compactness. The claim is about the limit of rectangles, not individual entries.

[DEDUCTION] There is a concrete restriction on **every** second sampling law. Put $K\ge1$ and $t=\sum_i\min(\pi_i,K/n)$. Then
$$
              t^2\le 15\,\Gamma/d+14K\xi/d.                      \tag{7}
$$
In particular at positive limiting $d$ and $g\to0$ the law must concentrate on $o(n)$ points. Thus searching for globally bounded-density weights in this regime is obsolete. This also applies to subcubic examples with the true $P$.

To prove (7) let $\sigma_i=\min(\pi_i,K/n)/t$. Layering the weights gives $\langle(r_\sigma-1/2)_+\rangle\le K\xi/t$. Hence $a_\sigma\le d_\sigma/2+K\xi/t$ and $b_\sigma\le a_\sigma$. It follows that $\Gamma(\sigma)\ge d_\sigma-7K\xi/t$. The two comparison bounds in §3 apply with $\rho=t$ even though $\sigma$ need not arise from paths. For nonzero budgets the quadratic remainder in $4P$ is still at most $4P/t^2$ by entrywise nonnegativity of $Q$ and $|\sigma_i-\pi_i|\le\pi_i/t$. Therefore
$$
 7\Gamma/t^2\ge(d-\Gamma/t)/2-7K\xi/t,
$$
which proves (7). Choose $K\to\infty$ slowly with $K\xi/d\to0$. The vertices with $\pi_i>K/n$ number at most $n/K$ and carry mass at least $1-t$. If the minimum normalized degree is at least $\lambda>0$, any such set also has size at least $\lambda(1-t)^2/\Gamma$ by Cauchy and the diagonal cost. This is a restriction on cardinality and mass, not a way to obtain an overlapping path.

**Next test.** On a hypothetical dense free core search for a mesoscopic set supporting many paths *with its own weights*, compare (5) and (7), and use the exact tangent certificate (6). The [conditional logarithmic strip](../../extreme-transfer.md) passes the concentration requirement but has no such path. The cut estimate alone gives no upper bound for the deficit in (5) on sublinear sets.
