# Two prescribed differences can expose a hidden first-digit bias

Local countermodel, 2026-12-27. The independent collaboration thread supplied the finite parity model, the weighted integer construction below and the value of its limiting discrepancy. The construction is an obstruction to a probabilistic inference. It is not a counterexample to any extremal estimate for squarefree sums. In particular these weights are not asserted to optimize the energy, satisfy the maximizing-law inequality, or obey the occupancy condition at all primes.

> For exact optimizing laws see [the one-prime model](two-shift-exact-optimizer.md) and [the simultaneous band](two-shift-prime-band.md). For both shifts modulo a common product of good prime squares under the size hypothesis see [the positive conclusion, §7](prime-conditional-tv.md).

> Under the additional nested near-size hypothesis, [the full-pair theorem](two-full-shifts.md) now gives the starting residue law given both complete integer shifts at almost every active prime.

## 1. Which inference fails

For a nonnegative finitely supported weight $f$ on the integers, take a random additive parallelogram with probability
$$
 \Pr(x,h,k)=\mathcal C^{-1}f(x)f(x+h)f(x+k)f(x+h+k),
 \qquad \mathcal C=\mathcal E_{\mathbb Z}(f).
$$
The law of the pair of shifts is $w(h,k)$. Each marginal is $d_h=R_h^2/\mathcal C$, $R_h=\sum_x f(x)f(x+h)$. Given $h$ alone, the two starts $x,x+k$ are independent with law $\nu_h(x)=f(x)f(x+h)/R_h$. The second shift $k$ is then their difference. Sampling the two shifts independently at the outset is a different procedure.

There exist integer examples for an odd prime $p\to\infty$ with all the following properties. Total variation in this note is half the $\ell^1$ distance.

* The support modulo $p^2$ avoids its negative. Under the parallelogram law the projected four slots are within $o(1)$ in total variation of the compatible Gaussian product. In particular the first residue is asymptotically uniform.
* Averaged over the actual first shift, the starting law modulo $p^2$ is within $o(1)$ of the corresponding translated Gaussian. The joint law of the two integer shifts is within $o(1)$ of the product of its marginals.
* Nevertheless
$$
 \sum_{h,k} w(h,k)\,
 \mathrm{TV}\big(\mathcal L(x\bmod p\mid h,k),\mathrm{Unif}(\mathbb Z/p)\big)
 \longrightarrow \frac1{8\pi} . \tag{1}
$$

## 2. The integer population

Put $q=p^2$, $j_0=\lfloor q/4\rfloor$, $r_0=j_0-1$, $s=q/(4\sqrt{\log\log p})$. Take a prime $R>p^8$ and let $W=R^3$. For $|r|\le r_0$ and $|y|\le W\log W$ take the distinct positive integers
$$
 n=T+j_0+r+qy
$$
with $T$ a sufficiently large multiple of $q$. Use independent random signs $b_j$ indexed by $\mathbb Z/p$, to be fixed deterministically below. The weights on these integers are
$$
 f(n)=F(r)G(y)(1+b_{r\bmod p}\cos(2\pi y^2/R)),
 \qquad F(r)=e^{-3r^2/(4s^2)},\quad G(y)=e^{-3y^2/(4W^2)} .
$$
They are zero elsewhere. The projected support lies in $(0,q/2)$. Every actual difference has a unique representation $h=a+qu$ with $|a|\le2r_0$ because $4r_0<q$. Similarly $k=e+qv$. A parallelogram is a parallelogram in both integer coordinates, with no carry between them.

Call the model with the factor in parentheses removed the reference law and denote its probabilities by subscript $0$. The reference weights for both coordinates factor in every sum. For one coordinate of scale $s$,
$$
 r^2+(r+a)^2+(r+e)^2+(r+a+e)^2
    =4(r+(a+e)/2)^2+a^2+e^2 .
$$
Thus the reference shift pair is $o(1)$ in total variation from independent lattice Gaussians of weights proportional to $e^{-3a^2/(4s^2)}$ and $e^{-3e^2/(4s^2)}$, and similarly in $u,v$ at scale $W$. Indeed on any fixed bounded scaled range the shifted grid normalizing sums are uniformly asymptotic to the same integral times the mesh reciprocal. The cutoffs tend to infinity in scaled coordinates, and the omitted shifts have uniformly small mass as the bounded range grows by the displayed identity and Gaussian tails. Given the two shifts the reference first digit is within $o(1)$ of uniform on those ranges by the same summation with mesh $p/s=o(1)$ in each first class. The conditional one-shift Gaussian is centred at $-a/2$ in $r$ with scaled variance $1/3$.

## 3. Averaging the oscillations exactly

Let $\psi(y)=\cos(2\pi y^2/R)$. For bounded scaled shifts, averaging a bounded periodic function of $y\bmod R$ under the reference conditional $y$ weight differs from uniform residue averaging by $o(1)$ uniformly, for one or two shifts. The conditional Gaussians have scale comparable to $W$, so the translated mesh is $R/W=o(1)$ in each class. Removing cutoffs costs $o(1)$ uniformly on bounded scaled shift ranges.

For a single difference with $u\not\equiv0\bmod R$, the residue average of the two factors $1+b\psi(y)$ and $1+b'\psi(y+u)$ is $1+O(R^{-1/2})$, uniformly in both signs. For the four factors at $y,y+u,y+v,y+u+v$, outside a fixed finite collection of lines through the origin modulo $R$, the average is
$$
 1+\frac18\cos(2\pi\cdot 2uv/R)\,
 b_r b_{r+a} b_{r+e} b_{r+a+e}+O(R^{-1/2}), \tag{2}
$$
where signs have indices modulo $p$. To verify it, expand each cosine into two exponentials. With $\delta\in\{0,1,-1\}^4$ the exponent is $\sum \delta_j(y+t_j)^2$, $t=(0,u,v,u+v)$. Nonzero quadratic coefficient gives normalized sum of magnitude $R^{-1/2}$. This follows by squaring the sum and summing the linear character over $y$ for each difference of two inputs. If the quadratic coefficient vanishes, a nonzero linear term gives zero. Away from the finitely many lines of accidental vanishing the only nontrivial survivors are $\pm(1,-1,-1,1)$, with contributions $2^{-4}e^{\pm 2\pi i\cdot 2uv/R}$. This proves (2). The excluded shift lines have probability $o(1)$ by the uniform residue estimate at scale $W$ and the reference product approximation. On exceptional ranges the unnormalized perturbed weights are bounded by $16$ times the reference weights.

## 4. Fixing the signs and evaluating the discrepancy

Let $j$ be the first residue of $r$ and define $P_{a,e}(j)=b_j b_{j+a} b_{j+e} b_{j+a+e}$. Let $\lambda_{a,e}$ be the reference law of $j$ given $a,e$. Except for $a=0$, $e=0$ or $a=\pm e$ modulo $p$ (that is, the union of the four lines), the four sign indices are distinct for each $j$. For any fixed $j$, the product shares an index with at most 16 other products including itself. Hence
$$
 \mathbb E_b\left|\sum_j\lambda_{a,e}(j)P_{a,e}(j)\right|^2
       \le 16\max_j\lambda_{a,e}(j)=O(1/p)
$$
on the bounded scaled ranges. The exceptional lines have vanishing reference mass by the first-digit mesh estimate applied to the shift pair. Averaging over all $a,e$ and then removing the bounded-range restriction proves the existence of signs for each $p$ with
$$
 \mathbb E_{w_0}\left|\sum_j\lambda_{a,e}(j)P_{a,e}(j)\right|=o(1).
$$
Use such signs. Equations (2) and the uniform averaging estimates give $\mathcal C/\mathcal C_0=1+o(1)$ and $\|w-w_0\|_1=o(1)$, proving the product approximation for the true shift marginal. The single-difference calculation similarly gives mean total variation $o(1)$ for the projected single-shift kernel. For the unconditioned four-slot law in the $r$ coordinate, average (2) over the independent reference pair $u,v$. Its cosine has expectation $o(1)$ by the uniform residues and the identity $\mathbb E_{u,v\bmod R}e^{2\pi i\cdot 2uv/R}=1/R$. This proves the claimed projected four-slot approximation.

In the joint law of shifts and first digit, (2) now allows replacement in $\ell^1$ up to $o(1)$ by the array
$$
 w_0(h,k)\lambda_{a,e}(j)
       \left(1+\tfrac18\cos(2\pi\cdot 2uv/R) P_{a,e}(j)\right).
$$
The first digit of $x$ is $j+j_0$ modulo $p$, an irrelevant permutation. Replacing $\lambda_{a,e}$ by the uniform law in this array costs $o(1)$. The left side of (1) is the total variation of the joint law from $w$ times the uniform law. Replace $w$ in that comparison by $w_0$. Since $|P_{a,e}(j)|=1$, the result is $1/16$ times the mean absolute cosine plus $o(1)$. For uniform $u,v\bmod R$, $2uv$ is uniform conditional on any nonzero $u$, and $\int_0^1|\cos(2\pi x)|\,dx=2/\pi$. This proves (1).

## 5. The missing information

The one-shift collision argument uses a diagonal of **four** factors of $f$. After fixing both differences, replicating the starting point gives eight factors on the vertices of a three-dimensional cube. The construction shows why controlling only the projected four-slot law, individual shift kernels and even the near-independence of the two shifts does not supply the required estimate. An argument exploiting optimizer structure or extra control of cubes is still needed. The elementary finite parity calculation in [the kernel regression](code/check_endpoint_kernels.py) is a separate finite-group illustration.
## 6. A precise sufficient cube estimate

Return to the near-equality setting of [the full-shift theorem](full-shift-tv.md) with $d$ typical primes. Write $g_{h,k}(x)=f(x)f(x+h)f(x+k)f(x+h+k)$, $T_{h,k}=\sum_x g_{h,k}(x)$, $w=T_{h,k}/\mathcal C$ and $P_{h,k}=\pi_*(g_{h,k}/T_{h,k})$ when $T_{h,k}>0$. The collaboration thread identified the following sufficient target:
$$
 \frac{S_*}{\mathcal C}\sum_{h,k:T_{h,k}>0}
  \frac1{T_{h,k}}\sum_{\ell':\pi(\ell')=0}\sum_x
     g_{h,k}(x)g_{h,k}(x+\ell')
 \ \le\ \left(\frac3{2\pi_{\rm circ}}\right)^{d/2}+o(1).
 \tag{3}
$$
This has the exact reciprocal mass $1/T_{h,k}$, and repeated vertices are counted with multiplicity. For first digits only replace $S_*$ by $\prod_i p_i$, project modulo the primes, and use right side $1+o(1)$.

Indeed the left side equals $\mathbb E_w S_*\sum_jP_{h,k}(j)^2$. Use the grid
$$
 Q_{h,k}(j)=S_*^{-1}\psi\left(Z(j)+\frac{H(h)+H(k)}2\right),
 \qquad
 \psi(z)=(3/\pi_{\rm circ})^{d/2}e^{-3|z|^2}.
$$
The argument of $\psi$ on a random start is, up to a vanishing probability of wrap, the mean of the four normalized vertices. Under the Gaussian slot law this has covariance $I_d/6$, by projection of the vector $(1,1,1,1)/4$. Thus the scaled mixed term $\mathbb E_w S_*\sum P_{h,k}Q_{h,k}$ and the scaled pure grid term $\mathbb E_w S_*\sum Q_{h,k}^2$ both tend to $\int\psi^2=(3/(2\pi_{\rm circ}))^{d/2}$ by the same reasoning as [the one-shift proof, §3](full-shift-tv.md). Therefore (3) is equivalent to vanishing scaled mean square distance to this grid and suffices for mean total variation by tightness and truncation. For first digits the comparison is directly with the uniform distribution.

The first-digit bound is violated in the countermodel: by Cauchy–Schwarz against the sign test $P_{a,e}(j)$ centred at its uniform mean, the normalized collision minus one is at least the squared difference of the two sign expectations. On average these differences equal $\cos(2\pi\cdot 2uv/R)/8$ up to vanishing mean absolute error by §4, with the same conclusion for the second moment since they are bounded. Hence the lower limit of the normalized collision is at least $1+1/128$.
