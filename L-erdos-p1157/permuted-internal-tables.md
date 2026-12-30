# Randomly permuting a list of internal tables

**Scope update.** For the count with a single mark in a same-letter lift, [extension counting §6](extension-counting.md) already suffices and needs weaker hypotheses. The relative test for different inputs is separate. See [varying column model](varying-column-model.md) and [independent internal tables](independent-internal-tables.md) for blocks that differ within a base letter.

[PROOF, provisional] One common permutation of a list suffices. No randomness is used within any table. There is also a dimension-free version for a list of quasirandom group multiplication tables with unrelated coordinate changes, in §3.

## 1. Operator estimate

On a complex Hilbert space of dimension $d$ fix arbitrary Hermitian contractions $A_{ij}$ for $1\le i,j\le m$. Write
$$
 Z=m^{-1}\sum_i (A_{i,\pi i}-\mathbb E_j A_{ij})
$$
for a uniform permutation $\pi$, with $j$ uniform in the subtracted average. For every integer $k\ge1$,
$$
       \Pr(\|Z\|_{\rm op}\ge t)\le d\left(\frac{8k}{mt^2}\right)^k. \tag{1}
$$
This has a short proof. Set $H=mZ$ and let $H'$ use the permutation obtained by exchanging two uniformly and independently drawn positions, allowing repeats. The pair is exchangeable, $\|H-H'\|\le4$, and
$\mathbb E[H-H'\mid\pi]=(2/m)H$. Consequently
$$
  \mathbb E\operatorname{tr} H^{2k}
   =\frac m4\mathbb E\operatorname{tr}
               (H-H')(H^{2k-1}-(H')^{2k-1}).
$$
For real $a,b$,
$$
 (a-b)(a^{2k-1}-b^{2k-1})
 \le \frac{2k-1}{2}(a-b)^2(a^{2k-2}+b^{2k-2}).
$$
Integrate the convex derivative on the segment. Apply the scalar inequality to pairs of eigenvalues of $H,H'$ with weights the squared absolute inner products of their eigenvectors. On the right this gives the trace of $(H-H')^2$ times $H^{2k-2}+(H')^{2k-2}$, with the displayed coefficient. Thus the moment is at most $4m(2k-1)$ times the previous moment. Starting with the ordinary trace $d$ proves (1).

## 2. Arbitrary internal tables

Use [relative row counting](relative-row-counting.md), assuming its internal lower bound at each fixed density, and either base in [all scalar assignments §1](all-scalar-assignments.md). In the second base hypothesis **omit uniform integrability**, retaining the invariant set and unweighted gap. For arbitrary prescribed $L_1,\ldots,L_m$ assign $L_{\pi s}$ at letter $s$. If $\log r=o(m)$, with probability tending to one every fixed positive density gives a uniform cubic lower bound on boxes on exactly seven vertices.

Indeed apply (1) with $A_{st}=T_s\otimes U_{L_t}$ on the full space of rectangle functions. Both factors are averages of involutions or a single involution. Take $d=(mr)^4$, $k=\lceil 2\log(2d)\rceil$, $t=4\sqrt{k/m}$. With probability $1-o(1)$,
$$
 \left\|\mathbb E_s T_s\otimes U_{L_{\pi s}}
    -(\mathbb E_s T_s)\otimes (\mathbb E_j U_{L_j})\right\|\le t=o(1).
$$
This gives (2) of [letter-dependent tables](letter-dependent-tables.md) from the independent mean directly. For group bases the unweighted estimate on the complement of the relative indices, and the variance estimate on the projection, give that mean. All estimates on the event are simultaneous in the marks. Equivalently any deterministic sequence of permutations meeting the displayed norm bound gives the conclusion, so for each fixed density the implied constant can be taken uniformly on the event by subsequence selection. The proof even works if the permutation is uniform only on each ordered list of $2k$ distinct positions, by the moment expansion up to $2k$.

## 3. More generally, dependence on the number of internal modes

In (1) one need only pay for the dimensions of the distinct common blocks of the operators being averaged. Suppose that in a single choice of coordinates
$$
    U_{L_j}=\bigoplus_{\ell}(U_{j,\ell}\otimes I_{n_\ell})
$$
with $U_{j,\ell}$ of order $r_\ell$. Then $d=m^4\sum_\ell r_\ell$ works, since shrinking every multiplicity to one preserves the norm of the centred average. One may also ignore an error of vanishing mean operator norm by contraction.

A different deterministic dimension-free case occurs if the internal tables are multiplication tables of groups of minimum nontrivial representation degree tending uniformly to infinity, in entirely unrelated row, column and letter coordinates. Here no permutation is needed. In a relative diagonal pairing condition on $s,i,I$. Each internal diagonal uses a single bounded function of $x,y$ belonging to its base cell. By [scalar extensions §4](scalar-extensions.md), the internal rectangle operator pairs these two box inputs to their means up to a uniform $o(1)$, including after relabellings. More directly, in (2) there is a uniform replacement of the internal operator by internal averaging for **each** $s,t$ even before averaging in $s$. Indeed at fixed values of all four base indices the two rectangle products consist of four possibly different bounded internal functions. The projection variance argument is unchanged. The resulting average has no dependence on $t$, and its independent mean was already bounded in §2. The internal count hypothesis holds by the one-part counting theorem applied to group tables. One can alternatively use [extension counting](extension-counting.md) for this last result, since the antidiagonal fibres over each quotient box are identical. The dimension-free assertion uses quasirandom groups, not arbitrary groups.
