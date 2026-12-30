# Small intervals and small cyclic images under the quartet inequality

Local research draft. This addresses the single newly dependent coordinate in the collaboration thread's sequential graph proposal. The reviewer independently proposed a proof using iteration on binned labels. Here §2 instead tilts on just one interval before averaging the changes in three conditional entropies. Only the four-slot inequality and an exact additive coordinate are needed. We use entropy with natural logarithms.

## 1. Statements

Let $\Pi$ be a law on ordered quadruples with a common marginal $\mu$ of finite support $B$. Suppose
$$
 \mathbb E_\Pi \prod_i f_i(X_i)\le
 \prod_i(\mathbb E_\mu f_i^{1/\alpha})^\alpha,\qquad
 \alpha=(3-\beta)/4,\qquad \beta\to0^+ \tag{1}
$$
for nonnegative functions. Additivity here means $W_1+W_2=W_3+W_4$ almost surely. Take any $b\to\infty$ with $\beta b\to0$.

* For any nonconstant real additive $W$ of standard deviation $\sigma$, an interval of length $\sigma e^{-b}$ cannot have mass $\exp(-o(b))$.
* For any additive $W$ into an abelian group, if any atom has mass $\exp(-o(b))$, then all of $W(B)$ lies in a coset of a finite subgroup of order $\exp(o(b))$.

The point in the first assertion is an exponentially small interval at a prescribed intermediate scale, even when the law has no isolated large atoms and there are no bounds on the denominators. Both assertions are uniform in the sequential sense. In §4 we state the resulting rank-loss test.

We will use two elementary consequences of (1). For $P\ll\Pi$ with marginals $\nu_i$, one has
$$
 D(P\Vert\Pi)\ge\alpha\sum_i D(\nu_i\Vert\mu).
$$
Use the entropy variational inequality with the product of $(d\nu_i/d\mu)^\alpha$ and (1). In particular, if $Z$ is a deterministic function of the quartet, apply this to $P$ conditioned on $Z$ and average. This gives
$$
 D(P\Vert\Pi)+H_P(Z)\ge\alpha\sum_i\big(D(\nu_i\Vert\mu)+I_P(X_i;Z)\big). \tag{2}
$$
Also any coset of an additive coordinate having mass $t>0.7$ contains the entire image. Indeed any three successes imply the fourth. Hence $4t\le2+2t^{3-\beta}$ by (1), which excludes $0.7<t<1$ for small $\beta$ by convexity.

## 2. Intervals

Normalize $W$ to mean zero and variance one. The [scalar tail proof, §2](freiman-information.md) uses just (1) and the equation. It gives a uniform fourth moment bound. Write $m(h)$ for the maximum probability of a closed interval of length $h$. Suppose $m(e^{-b})=\exp(-o(b))$.

**An interval of scales.** There are $h>0$ and integers $R\to\infty$ with
$$
 e^{-b}\le h,\quad 2^R h\le e^{-b/2},\qquad
 D=-\log m(h)=o(b),\qquad \log m(2^R h)-\log m(h)=o(1).
$$
Indeed, the total increase of the log mass along the dyadic grid from $e^{-b}$ to $e^{-b/2}$ is $o(b)$. Partition into disjoint consecutive runs of length $R$ growing sufficiently slowly and take one whose total increase is at most the average.

Let $P$ be $\Pi$ conditioned on $W_1$ lying in a maximizing interval of length $h$. Thus $D(P\Vert\Pi)=D(\nu_1\Vert\mu)=D$. At level $l\in\{0,\ldots,R\}$ write $Z_i(l)=\lfloor W_i/(2^l h)\rfloor$ for $i=2,3,4$. Put $H_i(l)=H_P(Z_i(l))$ and $D_i=D(\nu_i\Vert\mu)$. Data processing for $D_i$ and the largest $\mu$-mass of a bin give
$$
 H_i(l)+D_i\ge D-o(1) \tag{3}
$$
uniformly. Given two of the three bins at a common level, the other has at most five possibilities by the equation and the restriction on $W_1$. With $Z(l)$ the three bins together, this gives
$$
 H_P(Z(l))\le\tfrac23\sum_i H_i(l)+\log 5.
$$
Here and below sums over bins run over $i=2,3,4$. Inequality (2) gives
$$
 (\alpha-2/3)\sum_i (H_i(l)+D_i)+\tfrac23\sum_i D_i
 \le (1-\alpha)D+\log 5.
$$
Since $1-\alpha-3(\alpha-2/3)=\beta$, $\beta D=o(1)$ and $\alpha-2/3$ stays positive, (3) implies
$$
 \sum_i D_i=O(1),\qquad H_i(l)=D+O(1).
$$

**Removing the bounded rounding error.** Dyadic bins are nested. The last display shows that the total drop of all three entropies is bounded across the $R$ levels. We seek bins $Z_i$ at a common fine level such that $H_P(Z_k\mid Z_i,Z_j)=o(1)$ for any permutation $i,j,k$ of $2,3,4$. A fixed grid can have mass on its boundaries. To avoid a boundary cost, use **translated grids from the start** as follows.

Choose a translation $u$ uniform in $[0,2^R h)$, common to all grids, and take bins $\lfloor(W_i-u)/(2^l h)\rfloor$. The estimates through (3) and the bounded total entropy drop hold for each $u$. For a vanishing boundary probability also let the run length $r\to\infty$ with $r=o(R)$. Averaging over disjoint runs and $u$ makes the expected sum of the three fine-given-coarse entropies $O(r/R)$. At the coarser level the expected $P$-mass within $3\cdot2^l h$ of any grid boundary is at most $6\cdot 2^{-r}$ for each slot, since $P$ is independent of the translation. Fix a run and translation making both sums $o(1)$. Now the two fine bins determine a candidate interval of length at most $3\cdot2^l h$ for the third coordinate. If this crosses a coarse boundary then every possible value lies within that distance of a boundary, so this occurs with probability $o(1)$. There are at most two coarse bins in any case. The conditional entropy of the third coarse bin is $o(1)$, and its own remaining fine entropy given the coarse bin is $o(1)$. This proves the claim at the selected translated level.

Consequently
$$
 H_P(Z)\le\tfrac23\sum_i H_i-\tfrac13\sum_{i<j}I_P(Z_i;Z_j)+o(1).
$$
Combining with (2) and (3) again gives
$$
 \tfrac23\sum_i D_i+\tfrac13\sum_{i<j}I_P(Z_i;Z_j)\le\beta D+o(1)=o(1). \tag{4}
$$
In particular all three binned pairs are $o(1)$ in total variation from two independent copies of the original binned marginal. The normalization, bounded fourth moments and (4) allow a weakly convergent subsequence of the original $W$, with limiting variance one. The triple under $P$ is tight by (4). Since the fine mesh tends to zero, its limiting pairs are independent copies of this same law. But $W_3+W_4-W_2$ is in an interval of length $h\to0$. Its centre stays bounded along the subsequence by tightness, and after another subsequence this combination is a constant in the limit. Its variance is three by pairwise independence, a contradiction.

## 3. Atoms modulo a group

Let $\eta$ be the image law and $m=\max\eta$, so $m^\beta=1-o(1)$. Fix a largest atom $b_0$. On $b_0+x=y+z$ define three probability arrays by the three pairwise products of $\eta(x),\eta(y),\eta(z)$, using that two variables determine the third. Denote their geometric mean by $w=(\eta(x)\eta(y)\eta(z))^{2/3}$. Applying (1) to atom indicators gives
$$
 m^\beta\le\sum w\,\left(\frac{\eta(x)\eta(y)\eta(z)}{m^3}\right)^{\alpha-2/3}
 \le\sum w\le1 .
$$
Thus the three arrays are pairwise $o(1)$ apart in $\ell^1$, by Hölder bounding $\sum w$ by any pair affinity to the power $2/3$, then Cauchy. The geometric mean is also close to each array since it lies between their minimum and maximum. As $\alpha-2/3$ stays positive, the set $A_0=\{x:\eta(x)\ge0.9m\}$ has mass $1-o(1)$.

Comparison of the arrays for $(x,y)$ and $(x,z)$ gives
$\mathbb E_{x\sim\eta}\mathrm{TV}(\eta,R_{b_0+x}\eta)=o(1)$, with $R_a$ reflection about $a/2$, i.e. $y\mapsto a-y$. On some $S\subseteq A_0$ of mass $1-o(1)$ the reflection errors are uniformly $o(1)$. Each $t\in S-S$ is a difference of two such centres, whence $\mathrm{TV}(\eta,\tau_t\eta)=o(1)$ uniformly there. In particular
$$
 (1-o(1))|S-S|\le\sum_{t\in S-S}\eta(S+t)\le |S|,
$$
by summing over all translations with nonzero contribution. Thus $|S-S|<3|S|/2$. For $t=x-y$ in the difference set, the intersection of $S-x$ and $S-y$ has size $>|S|/2$, since both are contained in $S-S$. It follows that $|S\cap(S+t)|>|S|/2$. For any two differences $t,u$, the two intersections inside $S$ overlap, giving $t-u\in S-S$. Hence $S-S$ is a subgroup. Its order is $O(1/m)=\exp(o(b))$ and the coset containing $S$ contains the whole support by §1.

## 4. A dependent new lift

Let $p$ be a prime with $\log p\gg b$, and let $X$ be an integer-valued additive coordinate. Let $V$ be the span, including constants, of a collection of real additive coordinates of the old law. Suppose on a subset of old mass $\exp(-o(b))$ the centred residue $Y=[aX-c]_{p^2}$, $p\nmid a$, equals the restriction of some $W\in V$. Suppose $X$ is nonconstant modulo $p$ on the old support. Apply §3 to $W-aX+c$ modulo $p^2$ in $\mathbb R/p^2\mathbb Z$, using additivity of $X$. Its support contains zero. Thus some positive integer $m=\exp(o(b))$, coprime to $p$, satisfies
$$
 mW\equiv maX-mc\pmod{p^2}
$$
on the entire old support. In particular $mW$ is integer valued. The congruence and nonconstant $X$ modulo $p$ now exclude constant $W$. The same subset has $|W|\le p^2/2$. By §2, $\operatorname{sd}(W)\le p^2\exp(o(b))$, since a violation along a subsequence permits applying it at a fixed positive multiple of $b$. Hence the old span already has an integer representative with unit multiplier and standard deviation $\le p^2\exp(o(b))$.

In particular, if representatives up to $p^2 e^b$ are allowed and none exists, any restriction where the new lift is linearly dependent on the old span has old mass $\le e^{-c b}$ for some absolute $c>0$ eventually. Otherwise pass to a sequence with log loss $o(b)$. The proof uses no simultaneous independence of the prime labels.

## 5. Loss of old dimensions

Here is the collaboration thread's shorter argument for several **exact** equations. Suppose $|B|\le N$, $L=\log(2N)$, $\ell=\log L$, $\beta\asymp1/\ell$, and an additive vector $W$ has $r$ independent real components modulo constants, with $\beta\log(r+1)=O(1)$. Then
$$
 \max_w\Pr(W=w)\le \exp(-c r\ell) \tag{5}
$$
for $r\ge1$ with a constant depending only on the indicated bounds.

Write $\eta$ for the image law. First $H(\eta)\gg r\ell$. For $r\to\infty$ the pushed quartet has three-slot total correlation $\gg r$ by [the additive information theorem](sharp-freiman-information.md) applied to the labels themselves. Its four-slot entropy is at least $(3-\beta)H(\eta)$ by (1) on atom indicators, and three slots determine the fourth, giving the result. For bounded positive $r$ one can instead use the scalar atom argument of [§4 here](freiman-information.md) in one nonconstant real component. Its strict three-input proof by quantiles is unchanged on the real line. Alternatively §3 above rules out a largest mass $\exp(-o(\ell))$, by choosing $b=o(\ell)$ tending to infinity and dominating its log loss, since the additive group of the reals has no nontrivial finite subgroup.

To upgrade the entropy to (5), take any label law $\nu$ supported on $\operatorname{supp}\eta$ and tilt the pushed quartet by $\nu(W_1)/\eta(W_1)$. Denote by $\nu^+$ the average of the other three marginals. Put $D_\nu=D(\nu\Vert\eta)$ and $L_\nu=H(\nu)+D_\nu$. Entropy duality for (1) and convexity give
$$
 D_{\nu^+}\le ((1/\alpha)-1)D_\nu/3\le D_\nu/5 .
$$
The tilted law has entropy at most $H(\nu)+2H(\nu^+)$ by omitting each of the last three slots in turn and using concavity. Its cross entropy against the original quartet is at least $\alpha(L_\nu+3L_{\nu^+})$ by atom tests. Their difference is $D_\nu$, whence
$$
 \alpha(L_\nu+3L_{\nu^+})\le L_\nu+2H(\nu^+),
 \qquad L_{\nu^+}\le\frac{1-\alpha}{3\alpha-2}L_\nu=(1+O(\beta))L_\nu .
$$
Start with a point mass at a largest atom, so $D_0=L_0\le L$. After $\lceil 5\ell\rceil$ steps the divergence is at most $L^{-5}$ and $L_\nu=O(L_0)$. Total variation is $O(L^{-5/2})$, and the entropy difference from $\eta$ is $o(1)$ by coupling and the bound of $N$ labels. Thus $H(\eta)\le O(L_0)+o(1)$ as required.

In particular, if restricting to a nonempty subset loses $r$ dimensions of a space of real additive functions modulo constants, apply (5) to a basis of the kernel of restriction. The subset is contained in a single atom of this vector and costs at least $c r\ell$ in negative log mass. This estimate concerns the old law before restriction.
