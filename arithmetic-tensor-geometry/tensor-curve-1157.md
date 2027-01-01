# Joint measurements for Erdős 1157

[Tensor curve](tensor-curve-guide.md) · [gln comparison](tensor-curve-gln.md) · [Finite checks](check_curve_1157.py) · [Local snapshot](../L-erdos-p1157/PUBLICATION-HANDOFF-2026-12-31.md)

**Scope.** BES through §12.836 and the [subsequent square-profile draft](../L-erdos-p1157/crossing-profiles.md), Ramsey through [item 1208](../L-erdos-p1157/ramsey/progress.md). These are provisional hand deductions. The only imported mathematics below is identified by local references. No RH, Langlands or tensor-price assumption enters. No priority claim or Lean verification.

| Question suggested by the two readings | Finite answer | Limitation |
|---|---|---|
| Can one common sample carry all shifts? | A single packing can preserve the joint law of **two entire orbits**, even after separate orbit selections. | Requires the uniform-shadow hypotheses and $o(n^3)$ reciprocal crossings at the tested pivot. |
| What does reversing a marked measurement detect? | A product operator has eigenvalues $(-\delta/(1-\delta))^d$. Maximal one-sided rules avoiding a reverse hit must select one coordinate for $0<\delta<1/2$. | At half density higher odd degrees tie. A test seeing both directions escapes the conclusion. |
| How can the same input support several tests? | A common affine row sample with independent central translates yields a quadratic edge bound at the one-coordinate degree scale. | It is an auxiliary graph estimate. Constants depend on a dense affine-subspace input. |
| How much of signed rank is visible from cyclic traces? | On a sequence of density tending to one half, every signing has full rank but (7) certifies a vanishing fraction at every fixed degree. | The obstruction concerns a single global polynomial. Splitting into invariant pieces recovers a constant fraction. |

**How the sources enter.** Sections 1–2 combine the common nonzero test in [guide p. 9](tensor-curve-guide.md) with the distinction between the joint image and its projections in [gln](tensor-curve-gln.md). Section 3 applies the earlier [fibre-normalized projection idea](../gln-reading/1157-transfer.md) to the same affine row space with independent auxiliary placements. Section 4 tests what remains of Paper IV's all-length reconstruction when the cycle length is bounded. Its lower bound on the moment matrix uses sign characters before taking the scalar trace. The finite proofs below require none of the arithmetic conclusions.

## 1. Two full orbits on one pivot

**[PROOF conditional on the local packing lemmas]** Use [crossing uniform §§1–4](../L-erdos-p1157/crossing-uniform.md) and [crossing catalogue §1](../L-erdos-p1157/crossing-catalogue.md). Fix an odd-order group $\Gamma$ of size $k\ge3$ and the tournament directions of [crossing groups §1](../L-erdos-p1157/crossing-groups.md). Let $M$ be a partial Latin table on three $n$-sets with board $F(x,y)\in\{0,1\}$, pivot matchings $M_s$ and domains $D_s$ of size $d_s$. Assume the three conditions (1) of crossing uniform with $0<\delta$ fixed. In particular $F$ has normalized cut discrepancy $o(1)$ from $\delta$ and $d_s/n\to\delta$ in mean absolute error. Write
$$
 J_s(x,u)=F(x,M_s u)\quad(x,u\in D_s),\qquad
 Q^\circ=\sum_s\sum_{x\ne u\in D_s}J_s(x,u)J_s(u,x).
$$
Here $J_s(x,u)$ denotes the adjacency entry on the domain $D_s$. Assume $Q^\circ=o(n^3)$. This allows a nonzero number of witnesses.

**Claim.** One can make the choices of crossing uniform with the following additional property. At a given $s$, let $\mathcal P_s$ consist of the selected ordered tournament copies. A copy $a$ lists its arms as $(a_i)_{i\in\Gamma}$. For two copies $a,b$ read
$$
 U_{ij}=J_s(a_i,b_j),\qquad V_{ij}=J_s(b_j,a_i).
$$
Reverse indices have already been aligned. For every pattern $w$ of the $k^2$ ordered pairs $(U_{ij},V_{ij})$, put
$$
 \lambda(10)=\lambda(01)=\delta,\qquad
 \lambda(00)=1-2\delta,\qquad \lambda(11)=0,\qquad
 p_w=\prod_{i,j}\lambda(w_{ij}).
$$
Necessarily $\delta\le1/2$. With all the original packing requirements still in force,
$$
 \boxed{\quad
 \frac1{n^3}\sum_s
 \max_{A,B\subseteq\mathcal P_s}
 \left|\sum_{a\in A,\,b\in B}
 \big(1_{\{(U,V)=w\}}-p_w\big)\right|=o(1).\quad}                 \tag{1}
$$
This is cut control on the selected copies. It allows arbitrary separate selection after rounding, including finitely many colours of a whole copy. It gives a conditional probability statement only for sufficiently large sampling mass. The equal-copy pairs cost $O(n^2)$ in the sum. In general (1) is an existence result about the choice of packing.

### 1.1. The fractional calculation

For all but $o(n)$ labels, $d_s=(\delta+o(1))n$ and the number of ordered distinct reciprocal pairs is $o(n^2)$, with uniform errors by a slowly decreasing threshold. Selecting and renaming rows and columns preserves the $o(n^2)$ cut error of $F$. Thus the four matrices giving individual states of $(J_s(x,u),J_s(u,x))$ have cut discrepancies $o(n^2)$ from the four constants $\lambda$. Indeed the 11 matrix has small total mass including the $O(n)$ loops. Subtract it from each marginal and use the complement for 00. This proves $\delta\le1/2$.

For independent uniform arms at a good label any fixed list of required states on **different unordered pairs** now has the product probability up to $o(1)$. Telescope one pair at a time. Fixing every other vertex leaves two separate endpoint weights of modulus at most one. Repeated vertices cost $O_k(1/n)$. Internal tournament arcs have marginal $\delta$.

Use the initial constant weights of crossing uniform §3 on all ordered admissible copies, with per-label measure
$$
 \mu_s(a)=w_a/n,\qquad
 w_a=\frac1{k\delta^{\binom{k}{2}}(\delta n)^{k-1}} .
$$
Each mass is $O_{k,\delta}(1)$, and the total variation change averaged over $s$ in trimming and removing bad reverse arcs is $o(1)$. Retain the notation $\mu_s$ for the trimmed measure. For a fixed $w$ put $H_s(a,b)=1_{\{(U,V)=w\}}-p_w$. The unnormalized box moment
$$
 B_s(\mu)=\int H_s(a,b)H_s(a',b)H_s(a,b')H_s(a',b')
       \,d\mu_s(a)d\mu_s(a')d\mu_s(b)d\mu_s(b')
$$
is nonnegative by squaring. Its average is $o(1)$. Before trimming, expand the centered factors in four independent ordered tuples. Each tuple has its own internal tournament. Each of the four cross patterns uses a disjoint list of unordered arm pairs, up to collisions of total cost $o(1)$. The preceding product calculation makes the alternating expansion vanish to leading order. Trimming costs $o(1)$ by telescoping the four measures and using bounded masses.

### 1.2. Why a linear rounding theorem suffices for the quartic test

Write $\sigma_s=n^{-1}\sum_{a\in\mathcal P_s}\delta_a$ for the selected measure. Both measures have mass bounded by a fixed $C$. Replace the four measures in $B_s$ one at a time. For one replacement the test on the remaining variable is a completion integral against three measures, each of which might already depend on the unknown matching.

Before rounding, list for **each label** all empirical means of $t=\lceil(\log(n+2))^3\rceil$ triples of candidate tuples, permitting an extra zero outcome. For any three measures of mass at most $C$, sample the triple from their product divided by $C^3$ with the remaining probability on zero. Multiply the empirical mean of the integrand by $C^3$. For that label there are at most $n^k$ possible free tuples. The bounded-sample concentration inequality and a union bound give simultaneous sup error $O_{k,C}(\sqrt{\log(n+2)/t})=o(1)$. This is an existence argument for an approximant in the predeclared list, valid even for the realized matching.

Choosing one list element per label gives at most $\exp(O_k(nt\log(n+2)))=\exp(o(n^2))$ global linear tests. Include all four placements and all $w$, a fixed number, alongside the old catalogue. Divide by $C^3$ when applying the rounding lemma. Its $o(n^2)$ error, divided by $n^2$, is precisely $o(1)$ for the label average of the replacement because each measure carries $1/n$. This proves $\mathbb E_s B_s(\sigma)=o(1)$. Two Cauchy–Schwarz applications bound the cut of $H_s$ in $\sigma_s^2$ by $\sigma_s(1) B_s(\sigma)^{1/4}$. Average and use Hölder to obtain (1).

This argument extends the catalogue on the **original candidate tuples**. Applying separate comparisons to $T_g$ after rounding would lose which entries share an orbit. The group multiplication law is needed for the original packing. The extra calculation only uses the bounded number of marked slots.

## 2. A sharp test for local rules

**[PROOF]** In the product law of (1), flatten the $k^2$ aligned positions into $r$ coordinates. Each of $U,V$ separately has Bernoulli$(\delta)$ product law. First assume $0<\delta<1/2$. Set $\rho=\delta/(1-\delta)$, $\chi_i(u)=(u_i-\delta)/\sqrt{\delta(1-\delta)}$ and $\chi_S=\prod_{i\in S}\chi_i$. The conditional expectation from $V$ to $U$ is diagonal,
$$
 \mathbb E(\chi_S(V)\mid U)=(-\rho)^{|S|}\chi_S(U).
$$
Indeed $V_i=0$ when $U_i=1$ and the chance of $V_i=1$ given $U_i=0$ is $\rho$. The pairs at distinct positions are independent. For Boolean forward and reverse rules $f,g$ of means $p,q$ this gives
$$
 \Pr(f(U)=g(V)=1)=pq+\sum_{S\ne\varnothing}(-\rho)^{|S|}\widehat f(S)\widehat g(S)
 \ \ge\ pq-\rho\sqrt{p(1-p)q(1-q)}.                            \tag{2}
$$
When the output arrays are naturally transposed, compose the reverse rule with that transpose first. By (1), the unnormalized counting version of (2) holds on separate orbit subsets with $o(n^3)$ total error, even for one rule pair chosen per label since $k$ is fixed.

If $p,q\ge\delta$ and the joint hit vanishes, both means must equal $\delta$. Equality in the norm bound forces both centered functions into level one with proportional coefficients. Variances agree and the correlation is negative, so the coefficients coincide. A Boolean affine function on a full cube depends on at most one bit. Indeed the square of the function would otherwise have a nonzero mixed quadratic coefficient while $f^2=f$. The complement of a bit has the wrong mean. Thus the two rules must read the **same single position**.

### 2.1. A uniform gap for a direction-independent rule

Suppose the same rule is used on both aligned arrays and is invariant under a transitive group of coordinate permutations. Independent changes of origin in the two ordered orbits give such a group. If $\mathbb E f(U)f(V)=0$ and $r\ge2$, then
$$
 p\le\delta-c_\delta,\qquad
 c_\delta=\frac{\delta^2(1-\rho)}{8(3+\sqrt{5+2\kappa^2})^2},\qquad
 \kappa=\frac{1-2\delta}{\sqrt{\delta(1-\delta)}}.                 \tag{3}
$$
The gap is independent of $r$. The packing errors in (1) still use fixed $k$ first. For rules invariant under independent changes of origin but sensitive to swapping the two axes, apply the same proof to $g=f\circ\text{transpose}$, since transposition preserves level energies.

To prove (3), write $X=f-p$, $S=r^{-1/2}\sum\chi_i$, $Z=\binom r2^{-1/2}\sum_{i<j}\chi_i\chi_j$. Transitivity gives first-level part $L=aS$. Write $W=\|X-L\|_2^2$, $v=p(1-p)=a^2+W$. From $X^2=(1-2p)X+v$,
$$
 a^2\sqrt{2(r-1)/r}=\langle L^2,Z\rangle
 \ \le\ \sqrt W\,(2+\|SZ\|_2).
$$
Indeed $\langle X,Z\rangle=\langle X-L,Z\rangle$ and $X^2-L^2=(X-L)(X+L)$ with $|X|\le1,\ |a|\le1$. Using $\chi_i^2=1+\kappa\chi_i$ gives
$$
 \|SZ\|_2^2=2(r-1)/r+4\kappa^2/r+3(r-2)/r\le5+2\kappa^2
$$
from levels one, two and three. Since $W\le1$, we obtain $v\le(3+\sqrt{5+2\kappa^2})\sqrt W$. Separating the first level in (2) gives
$$
 0\ge p^2-\rho(v-W)-\rho^2W,\qquad
 (1+\rho)p(\delta-p)\ge\rho(1-\rho)W .
$$
For $p\ge\delta/2$, (2) gives $p\le\delta$, so $v\ge p/2$. Substituting proves (3). Smaller $p$ satisfies it directly.

**Boundary and interpretation.** At $\delta=1/2$, $V=1-U$ and majority on an odd number of positions attains density $1/2$ with zero reciprocal hit. At smaller density, averaging out all the slot markings in a transitive rule costs a fixed density if one forbids reciprocal hits. This tests a proposed reduction from individual arms to entire orbits. A rule choosing a root, reading both directions or using an arbitrary function of the pair of orbits need not obey (3). In particular the actual occupied board retains the roots.

### 2.2. What the missing original square looks like

**[DEDUCTION]** For fixed $i,j$ and shifts $g,h$ read $U_{i,hj}$ and $V_{gi,j}$, where multiplication acts on the left. These are precisely the crossed cells for the arms $a_i,b_j$ with their columns shifted by $g,h$. Under (1) their joint mean is zero at $(1,1)$ and $\delta^2$ elsewhere. Their centered covariance is $-\delta^2 1_{\{g=h=1\}}$. The unnormalized group Fourier transform of this last function on $\Gamma^2$ is $-\delta^2 I$ in **every** irreducible type. Erasing nontrivial types loses the location of the exceptional pair. Summing over ordered arm pairs recovers the scale $\delta^4 n^3+o(n^3)$ away from the identity pair, since the total arm-pair mass is $\delta^2 n^3+o(n^3)$. Within-orbit pairs contribute $O_k(n^2)$.

This agrees with [crossing profiles §1](../L-erdos-p1157/crossing-profiles.md) where both estimates apply. Here the missing pair is supplied by the **assumed** small $Q^\circ$, and both crossed slots read the original board. There is no derivation of small or large $Q^\circ$ from the other slots. A model allowing $o(n^3)$ witnesses cannot decide existence by these leading terms. A finer test could count overlaps of two orbit pairs at *different* pivot labels reconstructing the same actual triple. The proof of (1) samples one label at a time and supplies no such independence.

## 3. Ramsey 1208 and a common affine row sample

**[PROOF conditional on a one-copy independence bound]** This develops the suggestion in the [paused handoff after 1208](../L-erdos-p1157/ramsey/progress.md) for the prime-field case of [horizontal copies §1](../L-erdos-p1157/horizontal-copies.md). The additional step is to average the surviving support on each row over the central translate, and use a clipped geometric-mean estimate. This avoids having to bound the maximum row of an independent set.

Let $V=\mathbb F_p^m$, $Z=\bigwedge^2 V$, $j\ge1$ and $0\le f\le1$ on $V\times Z^j$, of mean $x$. Choose a uniform row $r$, uniform independent centers, a uniform $h\in[j]$, and a uniform $s\ne r$. Keep $z'_h=z_h+r\wedge s$ and refresh all other centers independently. Let $\nu$ be the expected product at the endpoints. Use **nonloop** normalization. For $U_h(r,z)=\mathbb E(f\mid r,z_h=z)$ the exact identity is
$$
 \nu=\frac1j\sum_h\nu_h,\qquad
 \nu_h=\mathbb E_{r,s\ne r,z} U_h(r,z)U_h(s,z+r\wedge s).
$$
A walk resampling the row with replacement has the additional diagonal contribution $p^{-m}j^{-1}\sum_h\mathbb E U_h^2$ and multiplies the displayed nonloop term by $1-p^{-m}$.

Suppose the one-center graph in dimension $M\le m$ has independence fraction at most $b$. Write $D=p^M-1$. Given $\beta>b^j$, let $P$ be the probability that a uniform affine $M$-space is contained in the high row set
$$
 H=\{r:\mathbb E(f\mid r)\ge\beta\}.
$$
For $\beta\le1$ we have
$$
 \boxed{\quad \nu\ \ge\
 \frac{2P}{Dj^2}\left[\beta(1-b/\beta^{1/j})\right]^2
 \ \ge\ \frac{2P}{Dj^4}(\beta-b^j)^2 .\quad}                     \tag{4}
$$
In particular the degree cost has no factor $|\bigwedge^2\mathbb F_p^M|^{j-1}$. A lower bound on $P$ is necessary for this argument.

**Proof.** Write $W=\mathbb F_p^M$. Choose a uniform injection of vector spaces $L:W\to V$ and uniform $d\in V$. For each $h$ use an independent uniform translate $c_h\in Z$. The one-coordinate embedding is
$$
 (u,z)\longmapsto
 (d+Lu,\ c_h+d\wedge Lu+(\bigwedge^2 L)z).
$$
The two images of adjacent vertices have central difference $(d+Lu)\wedge(d+Lv)$. Before conditioning, a uniform directed nonloop edge maps to a uniform directed nonloop edge since $L(v-u)$ is uniform nonzero and $d,c_h$ randomize the starting vertex. All coordinates use the **same** $d,L$.

On the sampled one-coordinate graph, for each edge with two positive $U_h$ values mark its cheaper endpoint for deletion, breaking ties by a fixed rule. Delete the union of the marks. A vertex deleted several times is charged once. The average squared deleted value is at most the sum of edge products divided by the number of vertices. Its unconditional expectation is at most $D\nu_h/2$. The support left over is independent. This works for fractional values without a threshold loss.

Now fix $d,L$. For a row $u$ let $a_h(u)$ be the surviving positive fraction on that row averaged over $c_h$. Let $l_h(u)$ be the row mean of the deleted $U_h$, also averaged over $c_h$. Then $\mathbb E_u a_h\le b$ and
$$
 \mathbb E(f\mid d+Lu)\le\prod_h a_h(u)+\sum_h l_h(u).             \tag{5}
$$
Indeed, sample the central inputs in the $j$ copies independently and average over independent translates. On simultaneous survival use $f\le1$. On deletion in copy $h$ integrate the other centers first, yielding exactly $U_h$. A zero $U_h$ gives no contribution by nonnegativity. The deletion decision in copy $h$ uses only that copy's translate and the full, precomputed conditional mean. Recomputing $U_h$ on the small sample could introduce dependence and invalidate (5).

On the high-space event clip $\prod_h a_h$ at $\beta$. For $t\ge0$, $\min(t,\beta)\le\beta^{1-1/j}t^{1/j}$. Averaging (5) with this clipping and then applying arithmetic–geometric mean gives
$$
 \mathbb E_u\sum_h l_h(u)\ge \beta-\beta^{1-1/j}b .
$$
Cauchy–Schwarz bounds the square of this loss by $j$ times the sum of the mean squared deleted values, with the same averages over translates. Multiply by the event indicator and average over $d,L$. Using the unconditional bounds gives $P(\beta-\beta^{1-1/j}b)^2\le Dj^2\nu/2$. Finally $1-z^j\le j(1-z)$ for $0\le z\le1$. If $P=0$ the assertion is vacuous.

**How to make it finite.** Choose $0<\epsilon<x-b^j$, $\beta=x-\epsilon$. Then $|H|/|V|\ge\epsilon$ since $f\le1$. Suppose every density-$\epsilon/2$ subset in dimension $l\ge M$ contains an affine $M$-space. If $m\ge l$, a uniform affine $l$-space has density at least $\epsilon/2$ in $H$ with probability at least $\epsilon/2$ by its expected density. A uniform affine $M$-space inside it is globally uniform. There are at most $p^{l(M+1)}$ choices by specifying an origin and $M$ basis vectors. Hence
$$
 P\ge(\epsilon/2)p^{-l(M+1)},\qquad
 \nu\ge\frac{\epsilon\,p^{-l(M+1)}}{(p^M-1)j^4}
             (x-\epsilon-b^j)^2 .                              \tag{6}
$$
The quadratic dependence is for fixed slack $\epsilon$ and fixed sampling dimensions. Allowing $\epsilon$ to shrink changes $l$.

At prime $p\ge10^7$, [horizontal finite §6](../L-erdos-p1157/ramsey/horizontal-finite.md) proposes $x_0=1/(2p)-.0049/p^2$, an enormous $M$ and $Q=p^{M(M+1)/2}$ with $b=(\lceil Qx_0\rceil-1)/Q<x_0$. Conditional on that independent-set estimate, use its blocked density Hales–Jewett argument again with starting density $\epsilon/2$ to choose $l$. The threshold in (6) is then $b^j+\epsilon$. The dimension-48 edge-or-pencil alternative by itself gives no such $b$. This is a prime-field application only. Other rings require their own sampling law and control of primitive directions. Transferring (6) to actual marked squares is a further problem.

## 4. A cyclic trace diagnostic for the deletion problem

**[PROOF]** Use the actual occupied partial permutations $A_s$ on the common triple space from [crossing rank removal](../L-erdos-p1157/crossing-rank-removal.md). For $m=|E|>0$ put $B=\sum_s\epsilon_s A_s$ with one independent fair sign per pivot across all three orientations. Let $X$ have the distribution of a uniformly sampled squared eigenvalue of $B$ under this sign law. Put $\mu_i=\mathbb E X^i$, $b_i=\mu_i$, $H_{ij}=\mu_{i+j}$ for $1\le i,j\le d$. With the Moore–Penrose inverse,
$$
  \frac{\bar r}{m}=\Pr(X>0)\ \ge\ b^{\mathsf T}H^\dagger b
     =\max_{c\in\mathbb R^d}(2c^{\mathsf T}b-c^{\mathsf T}Hc).     \tag{7}
$$
This is the squared projection of $1_{\{X>0\}}$ onto $X,\ldots,X^d$. For $q=\sum c_i X^i$ use $q(0)=0$ and expand $\mathbb E(1_{X>0}-q)^2$. If $Hc=0$ then $q=0$ almost surely and $c^{\mathsf T}b=0$, so singular matrices cause no problem. The bound increases with $d$ and becomes exact once $d$ reaches the number of distinct positive atoms, by interpolation with $q(0)=0$. An all-zero board gives bound zero. Each $m\mu_i$ counts closed labelled walks of length $2i$ in which **each pivot** occurs evenly. No independent sign per crossing edge is permitted. For $d=1$ the result is the familiar second/fourth-trace bound.

### 4.1. A dense limitation with all three orientations

**[PROOF conditional on the explicit three-stars construction]** There is a sequence of partial Latin tables of density tending to $1/2$ with $o(n^3)$ witnesses for which **every signing on all three parts has full occupied rank**, yet the right side of (7) tends to zero for every fixed $d$. Quantitatively the fraction certified is $O_d((\log n)^{-2/3})$. This concerns the single global polynomial test (7). It leaves open adaptive weights, separated sectors and other uses of the same moments.

**Binary pieces.** For a full addition table of order $t=2^a\ge2$ write $B_t$ for the sum at all three orientations with signs on its actual vertices. Its indices are triples $(x,y,z)$ with $z=x+y$. On a fixed $z$ block the symbol pivot $s\ne z$ translates $x$ by $z+s$, and $s=z$ gives zero. Hence the unsigned symbol sum on that block is the complete graph without loops. The other orientations have the same description. If $J_X,J_Y,J_Z$ are the all-ones matrices within the respective equal-coordinate blocks, then modulo two
$$
 B_t\equiv J_X+J_Y+J_Z-3I,\qquad B_t^2\equiv I .
$$
Indeed $J_X^2=tJ_X$ and any two different block matrices multiply in either order to the all-ones matrix because two coordinates determine one cell. All signs reduce to one. Thus $B_t$ is invertible over the reals for every signing.

**A uniform lower bound on the moment matrix of one large piece.** Write $Y_t=B_t^2/t$ and use the Gram inner product $\mathbb E\operatorname{tr}(C^{\mathsf T}D)/t^2$. For fixed $d$, the Gram matrix $H_t$ of $Y_t,\dots,Y_t^d$ satisfies $H_t\succeq c_d I$ for all sufficiently large $t$. Its diagonal entries and all fixed normalized moments of $Y_t$ are bounded above. For the upper bound, a surviving word of length $2i$ has a pairing of identical pivots and hence at most $(2i-1)!!(3t)^i$ choices. Each word is a partial permutation with trace at most $t^2$.

For the lower bound project $Y_t^i$ onto products of **$2i$ distinct symbol signs**, retaining the matrix coefficient of each product. This projection annihilates all lower powers. For a set $S$ of $2i$ symbols, the coefficient on a block $z\notin S$ is $(2i)!\,t^{-i}$ times the translation by $\sum_{s\in S}s$. All orderings agree there and it vanishes on the other blocks. No row or column sign can enter a word of length $2i$ with that product. Orthogonality of sign monomials gives squared norm of the projection
$$
 \binom{t}{2i}\frac{((2i)!)^2}{t^{2i}}\left(1-\frac{2i}{t}\right)
 \ \longrightarrow\ (2i)! .
$$
This bounds each squared Gram–Schmidt residual below. Their product bounds the determinant below, and the bounded trace gives the required least eigenvalue. No independence between different binary pieces is needed.

**Two sizes on one dense table.** Take one colour from [three stars §§1, 4–5](../L-erdos-p1157/three-stars.md) at base order $a\to\infty$, with $h=2^{3(a-1)}$ and $N=4ah$. Its $N^2/2$ occupied triples split into binary pieces of order $h$. The local argument in §5 there confines every occupied crossing to one piece at every orientation. Conversely each internal crossing is present. Pieces may share pivot vertices but have disjoint triple spaces. Compare the single-orientation calculation of [opposite lifts §6](../L-erdos-p1157/opposite-lifts.md).

Adjoin on fresh parts a full binary table of order $q$, the largest power of two at most $N/a^{1/3}$. Now $n=N+q$ and
$$
 m=N^2/2+q^2,\qquad w=q^2/m\asymp a^{-2/3},\qquad h/q\asymp a^{-2/3}.
$$
The parts of the adjoined table are completely separate. No move connects the two components. The witness count is $O(N^3/a+q^3)=o(n^3)$, while $m/n^2\to1/2$. Invertibility holds blockwise for every signing by the parity calculation. A repeated pivot sign across pieces does not change any expected trace of a direct sum.

**Why the bound vanishes.** Replace $X$ by $X/q$ in (7), leaving the polynomial span unchanged. Call the resulting vector and matrix $b',H'$. The $q$ piece contributes $wH_q$ to $H'$ and all other contributions are positive semidefinite. For fixed $i=1,\ldots,d$, the moment bound gives
$$
 H'\succeq wc_d I,\qquad b'_i=O_d\left(w+(h/q)^i\right)=O_d(w).
$$
Consequently $(b')^{\mathsf T}(H')^{-1}b'=O_d(w)$, proving the assertion since $a\asymp\log n$. Even making the best polynomial depend on the table at fixed degree cannot avoid this loss.

### 4.2. What a marked test recovers

Use (7) at $d=1$ separately on each invariant binary piece. Its normalized second moment for $B_t$ is $3(t-1)$ by counting allowed pivots per cell and its fourth is at most $27t^2$ by the pairing bound. Thus one recovers at least $1/12$ of the total rank uniformly for $t\ge2$. The full rank here follows from parity. Arbitrary diagonal compressions can have ranks summing above full rank. The separation argument uses actual invariant sectors.

The [paired-sign estimate](../L-erdos-p1157/ramsey/paired-sign-rank.md) gives $\Delta\le\tau\le2\bar r$. A lower bound in (7) of fixed positive size on every dense table would meet [P1](../L-erdos-p1157/PUBLICATION-HANDOFF-2026-12-31.md) via the global extremal reformulation. It would not give a lower bound on $\Delta$ by reversing the cover inequality. No such uniform moment bound is proved here.

## 5. Checks and priorities

[Exact small checks](check_curve_1157.py) use only the Python standard library. The following ran locally with exact arithmetic.

* For two cyclic orbits of size 3, all 19,683 limiting patterns at $\delta=1/3$ and 512 at $1/2$ gave the predicted shifted hit counts. Majority had masses $2851/19683$ and $1/2$, respectively.
* On three bits at $\delta=1/3$ the 65,536 ordered Boolean rule pairs gave exactly three equality pairs with both means at least $1/3$ and no joint hit. The three select the same coordinate on both sides. The norm in §2.1 was checked for 2–11 bits.
* At $p=3,m=2,M=1,j=2$, seven deterministic marks were checked on all 12 affine lines with all central translates. All seven had a nonempty high-space event at $\beta=4/9$. The direct walk, projected walk and deletion estimates agreed with §3.
* At binary orders 2, 4 and 8, actual moves in the three orientations gave the identity on squaring modulo two. A sign-parity expansion from one start verified the top symbol coefficients through length four at order 8. Separate enumeration of symbol-only signs recovered full rank by interpolation at all three orders.

These are checks of finite identities. They do not test the asymptotic packing lemma, the large-prime geometry or the source manuscripts.

**[INSTINCT]** For BES the most useful next observable is a shared actual triple under two pivots. Within one pivot, (1) already explains how a product of two-bit laws can carry a missing original square. A proof using one-pivot leading terms must explain how it can distinguish zero witnesses from a subcubic positive count. For the auxiliary Ramsey estimate the concrete next issue is whether one can control high rows without the second large affine-subspace dimension. Improving that step would affect (6) directly.
