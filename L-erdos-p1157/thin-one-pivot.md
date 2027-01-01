# Unequal costs of the two thin tests

[PROOF, provisional hand proof] For partial Latin tables on $a,n,n$ let
$$
 \alpha=1/a+(2/3-d)_++Q_Z^\circ/(a^2 n),\quad
 \beta=\alpha+Q_Y^\circ/(a^2 n),\quad L_*=\alpha\beta n/a.
$$
The choice of $Z$ is arbitrary. It is most useful to let it be the cheaper of the two tests. We have the following.

1. We always have $L_*\gg1$. In particular $\alpha\gg a/n$ without a condition on $Q_Y^\circ$.
2. As $\beta\to0$, (1) of [thin iteration](thin-iteration.md) holds with $L_*$ in place of $L$ and $t=\log(1/\beta)$.

Thus a single zero count $Q_Z^\circ=0$ at $d\ge 2/3-O(1/a)$ forces $n\gg a^2$. At such density with $Q_Z^\circ=O(an)$ and $Q_Y^\circ=O(a^{2-\theta}n)$, $0<\theta\le1$ fixed, we need $n=\omega(a^{2+\theta}(\log a)^A)$ for every fixed $A>0$. Both claims use the original ambient missing sets.

## 1. Two scales in the initial walk

Keep $P,M,F,g_z$ from [thin caps](thin-caps.md). The single identity [thin tables (3)](thin-tables.md) gives
$$
 \sum_{v\in Y\sqcup Z}(d_v-2a/3)^2+U+B_Z+Q_Z^\circ\ll\alpha a^2 n.
$$
In detail one can expand $Q_Z^\circ$ as $2\sum_Y d_y^2+\sum_Z d_z^2-(2a+1)|E|+2U+B_Z$. The constant and linear terms after centering are $2a^2n(d-2/3)-|E|$.

For any zero-sum label vector $c$ with $|c_i|\le1$, use just the $Z$ equation of [thin deficit (4)](thin-deficit.md), including diagonal terms separately. This gives
$$
 \sum_z\left(\sum_{i\in S_z}c_i\right)^2+
 2\sum_y\left(\sum_{i\in C_y}c_i\right)^2
 \le 2U+B_Z+Q_Z^\circ+an .
$$
Indeed the matrix $d_i+d_j$ has zero quadratic form here. The diagonal error is $3d_i-2d_i=d_i$. Both Gram terms have the same sign. Centering the missing set of each root as in thin deficit §1 now gives
$$
             \sup_z\sum_v g_z(v)^2\ll\alpha n.
$$
The fourth trace estimate in thin caps (2) still uses $\beta$, so $\operatorname{tr}P^4\ll\beta n/a$.

Discard vertices of fourth return above $\Lambda=C\beta/a$ and vertices with incident common absences plus their own $Z$ reciprocal count (zero charge on $Y$) above $C\alpha a^2$. For the second assertion also trim $Y$ counts above $C\beta a^2$. Taking $C$ large makes the discarded fraction arbitrarily small. The estimate $|\langle F,PF\rangle|\gg1$ after these deletions still holds for sufficiently small $\alpha$, by the ordered edge computation in thin caps §2 using the first display above. For the restricted matrix $R$ padded by zero rows, Cauchy gives
$$
 1\ll\|RF\|_2^2
    =\mathbb E_z\sum_v (R^2)_{zv}g_z(v)
    \le \left(\frac{\operatorname{tr}R^4}{2n}\sup_z\sum_v g_z(v)^2\right)^{1/2}
    \ll\sqrt{L_*}.
$$
If $\alpha$ is bounded below the assertion is immediate. Since $\beta$ is bounded above absolutely, this also proves the one-test claim.

For the second assertion apply the first restriction in [thin iteration §2](thin-iteration.md). It uses the two separate inputs only in the combination $T/r=O(\alpha\beta n/a)$, since $T=2n\Lambda$ and $r\gg1/\alpha$. All subsequent steps use the $\beta$ budget and the same $\Lambda$. This proves assertion 2.

## 2. Unequal long parts, only one boundary needs to be approached

Use $a,b,c$ for the three sizes, $N=b+c$ in this section only, $m$ for the number of cells, $p=m/(ab)$ and $q=m/(ac)$. Fix $\gamma>0$ and assume $p,q\in[\gamma,1-\gamma]$. In the notation of [unequal thin tables](unequal-thin.md) consider the boundary $2p+q=2$. Put
$$
     \alpha=1/a+(2-2p-q)_++Q_Z^\circ/(a^2 N),\qquad
     \beta=\alpha+Q_Y^\circ/(a^2 N),\qquad L_*=\alpha\beta N/a .
$$
Again $L_*\gg_\gamma1$ and as $\beta\to0$ we have [thin iteration (1)](thin-iteration.md) with $L_*$ and $t=\log(1/\beta)$. The other boundary is available by interchanging $Y,Z$. In particular at $2p+q\ge2-O(1/a)$ with $Q_Y^\circ+Q_Z^\circ=O(aN)$ we require
$$
              N=\omega\big(a^3(\log a)^A\big)
$$
for each fixed $A>0$ as $a\to\infty$, even when $p+2q$ stays strictly below two.

Here are the changes in the proof. The exact centered identity is
$$
 Q_Z^\circ=2\sum_Y(d_y-ap)^2+\sum_Z(d_z-aq)^2
            +(a(2p+q-2)-1)m+2U+B_Z .
$$
This follows by expanding the same uncentered squares as in §1. In particular there is no need to estimate $B_Y$. The single Gram equation with zero-sum $c_i$ holds unchanged, since the total degree of label $i$ is still $d_i$ on either side. Center the missing indicators at $1-p$ on $Y$ and $1-q$ on $Z$. For any $|h_i|\le1$,
$$
 \sum_v\langle F_v,h\rangle^2\ll \alpha N.
$$
Indeed use $c_i=(h_i-\bar h)/2$ on the centered part, and the degree variance for the constant part. This gives the root variance bound. The ordered edge calculation yields
$$
             \langle F,PF\rangle
            =-\frac{2m}{aN}(1-p)(1-q)+O(\sqrt\alpha).
$$
Here $m/(aN)=pq/(p+q)$, so the magnitude stays bounded below in terms of $\gamma$ for small $\alpha$. The codegree argument of [thin caps §1](thin-caps.md) only uses $Q_Y^\circ+Q_Z^\circ,U$ and the degree bound $a$, giving $\operatorname{tr}P^4\ll\beta N/a$. Trim with a sufficiently large constant depending on $\gamma$. This verifies every input in §1 and in the iteration, where fixed multiplicative constants have no effect on the liminf.

## 3. Limitation of the one-test argument

In a set $D$ of size $s$, the $Y$ rows of $P$ restricted only on their starting side have fourth singular moment at most $s\Lambda$ after trimming. This alone does not give the needed approximation to the global columns of $PM$ on those rows. The input columns can have squared norm of order $N$ while the target error is measured in units of $s$. Restricting the input too changes the neighborhood averages. The local argument in [thin neighbours](thin-neighbours.md) uses the reciprocal budget at **both** endpoints to work entirely with the induced operator. We have no logarithmic gain here for a single vanishing test with the other unrestricted.
