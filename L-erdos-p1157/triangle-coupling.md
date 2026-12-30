# A triangle law for weighted partial matchings

[PROOF, provisional hand proof] This argument gives a continuous counterpart to the set recursion in [one-mark chains](one-mark-chains.md). It uses just a local bound on the largest opposite degrees. There are no assumptions about a colouring of the unmarked entries, regularity, or ambient completion.

## 1. Quantities

Take two sets of $n$ vertices with partial matchings indexed by $i$ and an arbitrary probability distribution $\pi$ on the indices. At a uniform vertex $v$ on a uniform side let $B_v$ be its active indices, $r(v)=\sum_{i\in B_v}\pi_i$, and $v_i$ its neighbour at active $i$. Use
$$
      d=\mathbb E r>0,\quad a=\mathbb E r^2,\quad b=\mathbb E r^3 .
$$
Choose $i,j$ independently from $\pi$ and let $P$ be the probability at $v$ that both are active and $j\in B_{v_i}$ and $i\in B_{v_j}$. This includes repetitions, whose contribution is $\sum_i\pi_i^2 d_i$ for the individual normalized matching sizes $d_i$.

On choosing $v$ uniformly and $i\sim\pi$ independently, condition on $i\in B_v$. Let $X=r(v), Y=r(v_i)$ in this experiment. Their joint law is symmetric by reversing the edge, with common marginal $\nu(dr)=r\mu(dr)/d$ for the ambient law $\mu$ of $r$. We prove
$$
             \delta:=d-a-\tfrac23 b+P\ge0.                       \tag{1}
$$
In the root mean square transport distance $W_2$ with Euclidean cost,
$$
 \begin{split}
         W_2(\nu,2t\,dt)&\le \frac{1}{1-1/\sqrt3}
                                \sqrt{\delta/d},\\
 W_2\big(\mathcal L(X,Y),2\,1_{\{s+t\ge1\}}\,ds\,dt\big)
           &\le (2+\sqrt3)\sqrt{\delta/d}.                       \tag{2}
 \end{split}
$$
All laws on the right have coordinates in $[0,1]$. Here $W_2$ is the infimum of the square root of the mean squared distance over couplings. Its triangle inequality follows by taking conditionally independent endpoints given the common middle variable and applying the $L^2$ triangle inequality.

In particular $\delta/d\to0$ forces the joint endpoint law to approach uniform measure on the upper triangle. Given the first endpoint $s$ in this law, the second is uniform on the interval $[1-s,1]$.

## 2. A sorted interval at each vertex

At a fixed vertex write $u_i=r(v_i)$ for $i\in B_v$, and let $P_v$ be the conditional success probability. For any sublist $S\subseteq B_v$ of total weight $w$,
$$
       \sum_{i\in S}\pi_i(1-u_i)\ \ge\ (w^2-P_v)/2.
$$
Indeed, apart from successes, each ordered pair in the list lacks at least one of the opposite incidences. Use the two union bound charges and interchange the indices. Thus
$$
              \sum_{i\in S}\pi_i u_i
                   \le\int_{1-w}^1 t\,dt+P_v/2.                 \tag{3}
$$
Order the active indices by decreasing $u_i$, giving them consecutive intervals $J_i$ from the top of $[1-r(v),1]$ downwards with lengths $\pi_i$. Integrate (3) on the superlevel sets $S=\{i:u_i>y\}$ for $0\le y\le1$. This gives
$$
          \sum_{i\in B_v}\pi_i u_i^2
               \le\sum_{i\in B_v}\int_{J_i}u_i t\,dt+P_v/2.
$$
Consequently
$$
        \sum_{i\in B_v}\int_{J_i}(u_i-t)^2dt
           \le\int_{1-r(v)}^1t^2dt-\sum_{i\in B_v}\pi_i u_i^2+P_v. \tag{4}
$$
Averaging, the integral gives $d-a+b/3$ and the middle sum gives $b$ by edge reversal. This proves (1).

In the edge experiment sample $T$ uniformly on the selected interval. Its conditional law given $v$ is uniform on $[1-X,1]$, and (4) gives $\|Y-T\|_2\le\sqrt{\delta/d}$. This coupling retains the actual first vertex. In particular for every bounded Lipschitz test on the second coordinate the averaged conditional deviation is controlled by its Lipschitz constant times $\sqrt{\delta/d}$, even allowing a different test at every first vertex.

## 3. Contraction of one random affine map

The operation on a distribution $\nu$ of drawing $X\sim\nu$ and returning $1-U X$ with an independent uniform $U\in[0,1]$ is a contraction in $W_2$ by the factor $1/\sqrt3$. Couple using a common $U$ and use $\mathbb E U^2=1/3$. Its fixed law is $2t\,dt$, since the resulting pair has joint density two on the upper triangle. The conditional sampling of $T$ in §2 implements exactly this operation. Since $Y$ has law $\nu$, its distance from one update is at most $\sqrt{\delta/d}$. The triangle inequality gives the first line of (2). The joint law of $(X,T)$ has distance to the uniform triangle bounded by $\sqrt{1+1/3}$ times that marginal distance, using the common $U$ again. Adding $\|Y-T\|_2$ gives the second line because $1+(2/\sqrt3)/(1-1/\sqrt3)=2+\sqrt3$.

There is also a version starting at a prescribed side. Let $\nu_X,\nu_Z$ be the two edge marginals of the degree, and write $\delta_X,\delta_Z$ for the averages of the right side in (4) on each side. Both are nonnegative and their mean is $\delta$. Then
$$
       W_2(\nu_Z,2t\,dt)\le \sqrt{\delta_X/d}
                                      +W_2(\nu_X,2t\,dt)/\sqrt3
$$
and conversely with the roles exchanged. Thus both prescribed-side versions of (2) hold with an extra factor of $\sqrt2$, by taking the larger marginal distance. No density ratio between the two sides is needed, since the total weighted incidences agree exactly.

## 4. Consequences and the relation to the discrete inequality

For $d\to d_0>0$ and $\delta\to0$, the degree profile on each whole side converges weakly to
$$
                      (1-2d_0)\delta_0+2d_0\,dt.                \tag{5}
$$
Indeed all positive moments follow from (2) and the mass is one, determining the measure by polynomial approximation. In particular $d_0\le1/2$. For the two-colour construction in [extreme rectangles §5](extreme-rectangles.md), take the positive entries and uniform weights. There $d=1/2$, the degrees are uniform on the grid, $P=1/(2m)$, and
$$
                 \delta=1/(6m).
$$
Hence (1) is sharp in the limit even with exact avoidance of nonrepeated hits at every pivot. The setup allows sparse lists but does not exhibit any dense balanced zero-count system.

The first-moment version of (3) with $S=B_v$ gives $d-3a/2+P/2\ge0$. Thus the independent-draw defect of one-mark chains satisfies
$$
     \tfrac23(\tfrac92d-6a-b+4P)
           =\delta+2(d-3a/2+P/2)+\tfrac23P .
$$
Consequently the discrete near-equality hypothesis implies (2). Conversely (2) at small $\delta/d$ itself gives $|a/d-2/3|\le (1-1/\sqrt3)^{-1}\sqrt{\delta/d}$. The next argument gives a logarithmic obstruction on $\delta$ itself.

## 5. A width-independent lower bound on the coupling defect

For every finite weighted system as in §1 put $w=\lceil80\log_2(2n)\rceil$. Then
$$
                        \boxed{\quad\delta\ge
                                 d/(3000w)^2.\quad}              \tag{6}
$$
This includes systems with arbitrarily many coinciding partial matchings and arbitrary sampling probabilities.

Take $w$ independent indices according to $\pi$ and keep them at distinct sample positions, whether or not they coincide. Repeat [one-mark chains §§2–5](one-mark-chains.md) at this width with $h(s)=s^2$. The loss $L_v$ in that proof now uses the new $h$. In the local edit argument each removal reduces a square by at most $2w-1$, while each addition increases it by at least three. Thus the mean required edits $e$ are at most the mean of $L_v+2w c_v$. With $k$ the number of active positions,
$$
     \sum_{j=0}^{k-1}(w-j)^2-k^3
        =(w^2-1)k-(w+5/2)(k)_2-\tfrac23(k)_3 .
$$
Averaging also over the sampled indices and using the moments on distinct positions gives
$$
       \mathbb E e\le (w)_2\big(w\delta+\tfrac52(2d/3-a)
                                      -\tfrac43(d/2-b)\big).      \tag{7}
$$
Indeed the normalized terms before collecting are $(w+1)d-(w+5/2)a-2(w-2)b/3+wP$.

Apply (2) to $t$ and $t^2$, of Lipschitz constants one and two. The last two terms in brackets together are at most $13\sqrt{d\delta}$, using $(5/2+8/3)/(1-1/\sqrt3)<13$. On the other hand (9) and the support test in §5 of one-mark chains give $2e/w\ge d_{\rm sample}/100$ for each realization, including the zero-density case. Averaging proves
$$
                  d/100\le 2w^2\delta+26w\sqrt{d\delta}.
$$
If $w\sqrt{\delta/d}\le1/3000$ this is impossible, proving (6).

In particular, for a partial Latin square with column law $\pi$, a sufficient condition for a genuine witness is
$$
       a+\tfrac23b>
               d\left(1-\frac1{(3000w)^2}\right)
                          +\sum_i\pi_i^2d_i .
$$
Only successes at the two large parts are used. This condition makes explicit the diagonal cost that has to be removed from (6). The criterion does not hold automatically even at half density with nearly constant degrees.

[DATA] [Local checker](code/check_codex_triangle_coupling.py) passed 36368 weighted matching systems and 31620 cases of the loss polynomial. Only the finite inequalities and scalar comparisons are tested in the script.
