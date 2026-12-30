# Occupied prime-square residues fill the actual Gaussian arc

Local proof draft. The independent collaboration thread proposed combining the cyclic tail estimate with a variation on each deficient arithmetic block. Here we retain the block error through the induction and deduce a constraint on all shifts and reflections of the same event.

## 1. Statement

Use $L=\log(2N)$, $\ell=\log L$, $T=\log\ell$ and $n=L/\ell$. Consider an optimizing support $B$ at $b(t)$, $0<t<1/2$, under [the nested hypothesis, §1](nested-prime-laws.md) with the optimized value attaining $\Psi(b(t))$. Use the actual unit multipliers $a_p$ and centres $c_p$ there. For all but $o(n)$ primes $p\in(tL,L/2]$, put $q=p^2$ and
$$
 I_p=\{x\bmod q:|[a_p x-c_p]_q|\le q/4\}.
$$
The following estimates hold uniformly after discarding the exceptions:
$$
 \boxed{\quad |(B\bmod q)\mathbin\triangle I_p|=o(q),\qquad
 |(A\bmod q)\mathbin\triangle I_p|=o(q).\quad} \tag{1}
$$
For squarefree sums, after possibly changing the signs of both $a_p,c_p$ we have
$$
 [c_p]_q=q/4+o(q),\qquad
 |a_p(A\bmod q)\mathbin\triangle\{1,\ldots,(q-1)/2\}|=o(q). \tag{2}
$$
These are assertions about the unweighted support in the **actual** affine order. An $o(1)$ probability error at the scale $s=q/(4\sqrt T)$ would not by itself control occupation of an interval of length comparable to $q$.

## 2. Passing from cyclic to integer energy

Write $\sigma_j$ for the vertex law in the centred coordinates $j=[a_p x-c_p]_q$, zero elsewhere in $\mathbb Z$. Let $f_j=(s\sigma_j)^{3/4}$, and use the mesh measure $1/s$ on $\mathbb Z$, in particular
$$
 E_s(f)=s^{-3}\sum_{i+j=k+l}\! f_i f_j f_k f_l .
$$
By [the one-prime law, (3)](nested-prime-laws.md), $s\sigma_j$ converges in mesh $L^1$ to $g(j/s)=\pi^{-1/2}e^{-(j/s)^2}$ and is bounded by an absolute constant by [the maximum-atom estimate, §2](endpoint-kernels.md). The cyclic energy is at least $\kappa-O(\Delta)$, where $\Delta=(1+\log T)/\ell$, by the tilted lower bound and Hölder as in [the local comparison](sharp-slicing-constant.md).

For fixed $c>0$ the [cyclic exponential moment argument, §2](common-vertex-rate.md) with parameter $2c\sqrt T$ gives
$$
 \sum_{|j|\ge c s\sqrt T}\sigma_j\le\ell^{-c^2+o(1)} . \tag{3}
$$
Indeed the iteration gives log moment at most $(1/4+o(1))(2c\sqrt T)^2$. Divide $|j|/(s\sqrt T)$ into intervals of length $1/16$ in $[0,2]$. On a cyclic tuple not satisfying the integer equation the sum of these four absolute coordinates is at least $4$. Thus the lower endpoints $c_i$ of its bins satisfy $\sum c_i^2\ge(4-4/16)^2/4$. For each choice of bins, ordinary Young on the cyclic group and (3) bound the contribution by $\ell^{-(3/4)\sum c_i^2+o(1)}$, using mass one when $c_i=0$. The exponent saving exceeds two. There are boundedly many bins, so
$$
 E_s(f)\ge \kappa-O(\Delta). \tag{4}
$$

## 3. Testing holes in a block

For any indicator $h$ of a subset of a block of at most $s+1$ consecutive integers, let $J_h$ be the mixed mesh energy with $h$ in one slot and $f$ in the other three. Uniformly,
$$
 J_h\le \frac{\kappa}{s}\sum_j h_j f_j^{1/3}+O(\Delta^{1/4}). \tag{5}
$$
In fact put $\tau=\Delta^{3/4}$. For $f+\tau h$ the normalized probability proportional to its $4/3$ power has maximal atom $O(1/s)$ by boundedness and $s^{-1}\sum f^{4/3}=1$. Embed its finite support in a prime cyclic group larger than twice the diameter and twice the support size, so there are no new equations. The prime-field version of [sharp slicing, (1)](sharp-slicing.md) gives
$$
 E_s(f+\tau h)\le(\kappa+O(s^{-3/4}))
    \left(s^{-1}\sum (f_j+\tau h_j)^{4/3}\right)^3 .
$$
The embedded prime is unrelated to the tested prime. The prime-field comparison follows from the same proof with maximum fibre size one. Expand the right hand side using $(a+b)^{4/3}\le a^{4/3}+\tfrac43 a^{1/3}b+b^{4/3}$. Its linear term is $4\tau\kappa s^{-1}\sum h_j f_j^{1/3}$ and the remaining error is $O(\tau^{4/3}+s^{-3/4})$. Use positivity on the left, (4) and $s^{-3/4}=o(\Delta)$ to get (5).

Fix $0<\epsilon<1$ and choose $A_0>3/4$ with $A_0(1-\epsilon)^2/3<1/4$. Choose a constant $B_0$ with $e^{8B_0/3}>16\kappa$. For large integer $R_0>4$ define decreasing thresholds on the integer blocks $r\le |j|/s<r+1$ by
$$
 \lambda_r=\exp(-A_0(r-3)^2+B_0)\quad (r\ge R_0).
$$
Take $R_0$ so large that these are below $\tfrac12 g(r+1)^{3/4}$ and extend them to $0\le r<R_0$ by the constant $\lambda_{R_0}$. Call a site bad if $f_j<\lambda_r$. On each side of each block through $3R_0+6$ there are $o(s)$ bad sites by arithmetic mesh convergence. We claim the same uniformly through $r\le (1-\epsilon)\sqrt T$.

For a positive site $j$ of a later block, take $k,l\in[j/3,j/3+s/2]$ integral. The three sites $k,l,k+l-j$ lie in earlier blocks of index at most $r/3+2$. The ranges meet boundedly many blocks, and any one specified value in any of the three positions costs at most $s+1$ pairs. If all earlier blocks have bad fractions at most a sufficiently small fixed $\eta_0$, at least $s^2/8$ pairs avoid them all. For a negative site reflect the construction. All the surviving weights are at least $\lambda_{r/3+2}$, extending the exponential formula to real indices. Apply (5) with $h$ the bad sites on just one side of block $r$. With $M_r$ their number this gives
$$
 \frac{M_r}{s}\left(\frac18\lambda_{r/3+2}^{\,3}
               -\kappa\lambda_r^{1/3}\right)\ll\Delta^{1/4}.
$$
Since $r/3+2-3=(r-3)/3$, the parenthesis is at least $\lambda_{r/3+2}^3/16$. Consequently
$$
 M_r/s\ll\Delta^{1/4}\ell^{A_0(1-\epsilon)^2/3}=o(1).
$$
This bound is independent of the number of earlier blocks and eventually smaller than $\eta_0$, closing the induction. In particular all but $o(q)$ sites of $|j|\le(1-\epsilon)q/4$ are occupied. Letting $\epsilon\downarrow0$ and using $|B\bmod q|\le |A\bmod q|\le q/2$ proves (1).

## 4. Orientation and common translates

Two half-circle intervals with centres at cyclic distance $d\le q/2$ intersect in $q/2-d+O(1)$ places. In the squarefree-sum case $A\bmod q$ is disjoint from its negative, hence the intervals with centres $c_p,-c_p$ intersect in $o(q)$ places by (1). Thus $|[2c_p]_q|=q/2-o(q)$, proving (2).

Let $E\subseteq B$ attain the limit at $b(t)$, for instance an event of vertex mass at least $\exp(-o(L/\ell^2))$. Reoptimization on $E$ and (1) show $|E\bmod q|\ge q/2-o(q)$ outside $o(n)$ primes. By inclusion this projected set fills the **original** interval $I_p$ to $o(q)$ error. If $E+h\subseteq A$, translating its residues shows $I_p+h$ agrees with $I_p$ to $o(q)$ places. If $h-E\subseteq A$, the reflected interval similarly agrees with $I_p$. Therefore at the same good primes, simultaneously for every such $h$,
$$
 E+h\subseteq A\ \Longrightarrow\ |[a_p h]_q|=o(q),\qquad
 h-E\subseteq A\ \Longrightarrow\ |[a_p h-2c_p]_q|=o(q). \tag{6}
$$
The exceptional primes can depend on $E$ but not on the individual shifts. Compare [the common translate energy bound, §6](sumset-defects.md), which assumes inclusion in $B$. Here inclusion in $A$ suffices. No control of a single missing residue follows from (1).
