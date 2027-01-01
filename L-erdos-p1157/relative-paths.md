# Relative paths and partial-table order tests

[PROOF, provisional hand proof] This uses the real crossed relation of [quartet transport §7](quartet-transport.md) at a single pivot. The first conclusion applies uniformly to every pair of retained lists. The second requires control of the open paths for that pair.

## 1. Every alternating path forces a full sign submatrix

Let $P$ have entries in $[-1,1]$ on two parts of size $m$. Let two disjoint partial matchings have entries of magnitude one on $P$. For two different edges $(i,j),(i',j')$ in the same one of the matchings require
$$
                          P_{ij'}=-P_{ij}P_{i'j'} P_{i'j}.           \tag{1}
$$
This is stronger than testing only rectangles with all four positions retained. It holds for every pair of different pivot lists on each of the reduced boards of that note after its deletions.

On a component of the union with $e>0$ edges let $h=\lceil e/2\rceil$. One of the matchings supplies $h$ edges there. Take their rows and columns. Order these edges along the path or cycle so the other matching joins row $i$ to column $i+1$ for $1\le i<h$. Reverse the path order if necessary. By row and column switches take the diagonal and these $h-1$ signs positive. Then the entire restricted $h$ by $h$ matrix is
$$
         D_{ii}=1,\qquad D_{ij}=(-1)^{j-i-1},\qquad
         D_{ji}=-D_{ij}\quad(i<j).                                 \tag{2}
$$
Indeed the first list gives skewness away from the diagonal. The second gives $P_{ij}=-P_{j-1,i+1}$ when $j\ge i+2$, giving $-1$ at distance two and reducing larger distances by two. This includes erased cross positions. A closing edge if present therefore has sign $(-1)^{h-1}$.

With $M$ the signed forward cyclic shift of size $h$ with that closing sign, $D(I+M)=2M$. The eigenvalues of $M$ are the roots of $z^h=(-1)^{h-1}$ and $-1$ is absent. Hence $\|D\|_{\rm op}=\csc(\pi/(2h))$, also for a single edge.

## 2. A simultaneous length bound

Write $\mathcal E_+=\operatorname{tr}(PP^\top-mI)_+$, using the positive part of the symmetric matrix. For the components above,
$$
 \sum_C \left(\csc^2\!\frac{\pi}{2h_C}-m\right)_+\le \mathcal E_+,
 \qquad
 \max_C h_C \le \frac{\pi}{2}\sqrt{m+\mathcal E_+}.                \tag{3}
$$
Indeed the leading unit left singular vectors of (2) on the different row sets are orthonormal. Their quadratic forms on $PP^\top$ can only increase when the remaining columns are included. Apply the positive part to cover their excesses. The same proof applies to any disjoint subpaths.

In particular $\sum_{h_C\ge \pi\sqrt{m/2}}h_C^2\le(\pi^2/2)\mathcal E_+$. With the trace-norm conclusion of quartet transport this gives $\sum h_C^2=o(m^2)$ uniformly, since $\sum h_C\le m$. Every alternating path and every cycle has $o(m)$ edges. For two lists each covering $m-o(m)$ positions, the number of nonempty components therefore tends to infinity, even when the fraction of vertices on closed cycles tends to zero. This argument uses no image at an unassigned endpoint.

## 3. Spectral intersection with open paths retained as errors

Set $\mathcal E_-=\operatorname{tr}(mI-PP^\top)_+$. For $0<\epsilon<1$ retain as good those closed cycles $C$ whose $h_C$ rows have total diagonal of $(mI-PP^\top)_+$ at most $\epsilon m h_C$. Let $\delta$ be the fraction of all rows not on good cycles. Equivalently the same fraction of columns is outside their matched sets. We have
$$
        \delta\le\Pr(\text{row off closed cycles})+
                       \mathcal E_-/(\epsilon m^2).
$$
This selection can depend on the pair of lists. Let $\tau=\delta+\epsilon$.

For a nonempty collection of good cycles distinguished by requiring certain full prime powers, define maximal exponents using **only good cycles**. If $\tau<1/2$, all good cycles have the same 2-part. Moreover, if $p_1<\cdots<p_k$ are the odd primes up to a cutoff $B$ dividing some good length and $2B\tau<1$, then at least a fraction
$$
                     \prod_{j=1}^k(1-1/p_j)-\tau                  \tag{4}
$$
of all letters lie on good cycles attaining all these maximal exponents simultaneously.

To prove this, restrict to and normalize two closed cycles. Equation (1) on the two lists gives the same block relation $M_h A=A M_l^{-1}$ as in [relative order §1](relative-order.md), including real zeros. For a good cycle of size $h$, projection onto any $\alpha h$ frequencies on its rows now has squared Frobenius mass at least $(\alpha-\epsilon)mh$ by the choice using the negative part. Columns outside good cycles contribute at most $\delta mh$. Cycles with a different 2-part have disjoint signed spectra. Taking $\alpha=1$ shows that each occurring 2-part carries at least $1-\tau$ of all letters, proving uniqueness. Similarly whenever the intersection of full odd prime conditions on a subset $S$ is nonempty it has fraction at least $\prod_{p\in S}(1-1/p)-\tau$.

Insert the primes in increasing order. For a new $p$ the product over previous odd primes is at least $2/(p-1)$ by telescoping over all integers from three to $p-1$. The loss outside the new prime condition is at most $1/p+\tau$. Since $2/(p-1)-1/p>1/p>2\tau$, the intersection remains nonempty. This proves (4).

For example if the vertices off closed cycles are $o(m)$ and the trace error is $o(m^2)$, one can take $\tau=o(1)$ and a cutoff tending to infinity. The assertion then controls any fixed prime set, and can control full relative orders if all relevant primes fit the cutoff. Neither small deletion density alone nor (3) makes the open-path term small.

## 4. Application and check

For clarity, the near-Hadamard estimate in [quartet transport (1)](quartet-transport.md) is originally stated for the completed sign board $A$. The real coefficients $P$ of its §7 agree with $A$ except on $o(m^2)$ positions by the whole-rectangle conclusion. Hence $\|P-A\|_F=o(m)$ and
$$
          \|PP^\top-AA^\top\|_*
             \le(\|P\|_F+\|A\|_F)\|P-A\|_F=o(m^2).
$$
This supplies the two error estimates used here. The [finite check](code/check_codex_relative_order.py) verifies 67,964 path restrictions and 546,476 entries in the shifted matrix identities on small examples. It does not establish a quantitative rate for the Gram error.
