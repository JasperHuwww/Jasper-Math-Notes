# Fixed points of signed words across a flat matrix

[PROOF, provisional hand proof] This supplies a bounded-return criterion for [relative paths](relative-paths.md). All little-oh estimates are along orders $m\to\infty$. No rate of convergence to a Hadamard matrix is needed.

## 1. Statement

Let $P$ be real of order $m$, with entries of modulus at most one. Let $W,V$ be signed permutation matrices with underlying permutations $w,v$. Assume
$$
 \|PP^\top-mI\|_*=o(m^2),\qquad \|WP-PV\|_F=o(m).             \tag{1}
$$
Here the star norm is the sum of singular values. A cycle of length $l$ and sign product $s$ has signed order $l$ for $s=1$, and $2l$ for $s=-1$. Sample cycles by uniform **letters** throughout.

Pass to any subsequence with convergent frequencies for each fixed signed cycle type on each side. Exactly one of the following holds.

* On both sides, the mass on cycles of any bounded length tends to zero.
* Both limiting distributions have finite support and mass one. The least common multiple of the supported signed orders is the same integer $L$ on both sides. Each side assigns mass at least $\prod_{p\mid L}(1-1/p)$ to signed order $L$. For every fixed positive integer $h$,
$$
  \max\{\lim\Pr(w^h x=x),\lim\Pr(v^h y=y)\}
          \ \le\ \frac{\gcd(2h,L)}{L}.                           \tag{2}
$$

In particular a lower bound $\delta>0$ on a single limiting return probability gives $L\le 2h/\delta$. In the second case the two signed matrices raised to $L$ both equal the identity off $o(m)$ letters. The conclusion concerns the supported types. Even a single exceptional cycle can change the literal order. The underlying return probabilities can differ. The binary Walsh matrix intertwines a nonconstant diagonal character and a nonzero translation.

## 2. A finite window

Put $U=P/\sqrt m$, $\epsilon=\|UU^\top-I\|_*/m$, $\gamma=\|WU-UV\|_F/\sqrt m$. The same parameters apply to $U^\top$ with $W,V$ exchanged, by orthogonality. For the set $A$ fixed by $w^h$, put $a=|A|/m$. Let $B$ be the union of any cycles of $v$ and $b=|B|/m$. Write $D_A,D_B$ for the coordinate projections. For integers $t\ge1$ put
$$
 J_t=\frac1t\sum_{j=0}^{t-1}V^{2hj}.
$$
Since $D_A W^{2h}=D_A$, telescoping gives
$\|D_A U D_B-D_A U D_B J_t\|_F\le h(t-1)\gamma\sqrt m$.
The squared norm of the first matrix is at least $(ab-\epsilon)m$ by the entry cap and the total squared norm. For the second matrix it is at most $\|D_B J_t\|_F^2+m\epsilon$, since $\|J_t\|_{\rm op}\le1$. Both norms are at most $\sqrt m$. Therefore
$$
 ab\le \frac{\|D_B J_t\|_F^2}{m}+2\epsilon+2h(t-1)\gamma.       \tag{3}
$$
For $B$ consisting of cycles longer than $2h(t-1)$, the first term is $b/t$ by disjointness of positions in every column. If $a$ tends to $\delta>0$, any fixed $t>1/\delta$ forces this tail to vanish. In particular $v$ has some fixed length of positive limiting mass. Exchange the parts to get a finite cutoff on $w$ too. This proves the alternative up to the assertions about $L$.

## 3. Spectral tests on the finite support

Work in the second case. For any union of supported cycle types on the row side, project on those rows onto any set of frequencies $D$ in their signed spectra. If the limiting rank per letter of this projection within the chosen rows is $\alpha$ (rank divided by the number of chosen rows), and their limiting mass is positive, then
$$
 \Pr(\text{column cycle has a frequency in }D)\ \ge\ \alpha.  \tag{4}
$$
All probabilities hereafter are limiting. Indeed the projected squared Frobenius mass of $U$ is its rank up to $o(m)$. The contribution from column cycles outside the finite support is $o(m)$ by the entry bound. On the supported part the mass between distinct frequencies on opposite sides is $o(m)$ by (1), using the positive minimum separation in the fixed union of spectra, or just zero when there is no distinct pair. Each contributing column costs at most the fraction of chosen rows. This proves (4). It also holds with the roles exchanged.

In particular the two unions of spectra coincide. The order of a signed cycle is the least common multiple of its eigenvalue orders, so the two signed orders in the statement coincide. For any set $S$ of primes dividing $L$, let $E_S$ be the types attaining the full exponent of each $p\in S$ in signed order. On any such type, the fraction of eigenvalues satisfying the same conditions is at least
$\alpha_S=\prod_{p\in S}(1-1/p)$. Indeed the spectrum consists of all $l$-th roots of $s$. For $s=1$ use uniform residues and for $s=-1$ use the odd exponents modulo $2l$, all of which already attain the full 2-part. Every type outside $E_S$ contributes zero. Thus if $E_S$ occurs on one side, (4) gives mass at least $\alpha_S$ on the other, and then on both.

Each individual prime occurs by definition. Insert primes in increasing order as in [relative order §2](relative-order.md). The previous intersection has mass at least $1/(p-1)>1/p$ when the next prime is $p$. Hence it meets the next condition, proving the claimed mass on order $L$ on both sides.

Finally in (3) take $B$ to be a supported type of signed order $L$ and take $t=L$. The average on that type projects onto the fixed space of $V^{2h}$. For a positive cycle its relative rank is $\gcd(2h,L)/L$. For a negative cycle it is zero if $2h$ lacks the full 2-part of $L$, and otherwise the same fraction by counting odd residues. Divide by $b$ and exchange sides to get (2).

## 4. A single bound independent of subsequence choices

For fixed $h,\delta>0$ with $h$ integral, if $\Pr(w^h x=x)\ge\delta$ along a sequence satisfying (1), then, up to $o(m)$ letters on each side, all cycles have signed orders dividing **one** integer $L_m\le 2h/\delta$. Indeed minimize the total exceptional mass over those finitely many integers. A subsequence with minimum bounded away from zero would contradict §§1–3 after diagonal extraction. All conclusions apply uniformly to any collection with uniform errors in (1), by selecting a violating pair at each order.

In particular the two signed actions on fixed words have the same finite orders modulo agreement outside a vanishing fraction, whenever the cycle frequencies converge. If the order is infinite in this sense every nonzero power of the underlying permutation has vanishing fixed fraction. This latter assertion needs the convergence or an equivalent choice of limit.
