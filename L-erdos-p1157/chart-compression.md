# Compressing group charts by the three shadow cuts

[PROOF, provisional hand proof] The size of an ambient group in [row images](row-images.md) need not be controlled in order to exclude double images. More generally, pairwise cut mixing alone gives a common small subgroup and convolution estimates. This part uses no four-set hypothesis.

## 1. Statement

Use parts of size $n$, dropping $o(n)$ vertices per part if necessary. Write $a_x,b_y,c_z$ for labels in a group $L$, with each map of multiplicity at most a fixed $k$. The group may vary and need not be finite. Assume $a_x b_y=c_z$ on the cells of a partial Latin table and that each shadow has cut discrepancy $o(1)$ from a constant $\lambda>0$. Then after dropping $o(n)$ vertices on each part, there are a finite subgroup $H$ and $l,r\in L$ such that
$$
     a_x\in Hl,\qquad b_y\in l^{-1}Hr,\qquad c_z\in Hr,
                   \qquad |H|=O_{k,\lambda}(n).                    \tag{1}
$$
Remove the translates so the maps have values in $H$. Each of the three empirical probability measures, acting by left convolution on $\ell^2(H)$, differs by $o(1)$ in operator norm from the projection onto constants.

If $c$ is injective then $|H|\le(1/\lambda+o(1))n$. If also either input has a positive density of values whose physical copies jointly meet almost every vertex of the opposite input part, then $|H|=(1+o(1))n$. The latter coverage is required in mean over the indicated values.

## 2. A nontrivial smooth function

Take counting measure on the group divided by $n$, also for convolution and the $L^2$ norm. Let $P,Q,R$ be the densities of the three empirical **probabilities** with respect to that measure, so they have integral one and squared norm at most $k+o(1)$. Write $U^*(g)=\overline{U(g^{-1})}$ and use juxtaposition for convolution of densities or composition of their left convolution operators. All probability densities act by contractions. We have
$$
    \|PQ-R\|_{\rm op}+\|P^*R-Q\|_{\rm op}+\|RQ^*-P\|_{\rm op}=o(1).
                                                                    \tag{2}
$$
Indeed, test $PQ$ between any two unit vectors. The integrand at $x,y$ is a scalar product of two unit fields, one translated by $b_y$ and the other by $a_x^{-1}$. Inserting the row-column shadow in place of its density costs $o(1)$ uniformly, by applying the ordinary operator estimate of that centred shadow coordinate by coordinate and Cauchy. The scalar estimate follows from the cut via the fourth moment. On the cells combine the translations. The remaining symbol degree weights can be replaced by the uniform mean by the degree cuts. Divide by $\lambda$. The other two comparisons follow in exactly the same way using $a_x^{-1}c_z=b_y$ and $c_z b_y^{-1}=a_x$. Finite supports suffice throughout.

The product $PQ$ puts at least $\lambda-o(1)$ of its mass on the at most $n$ output labels. Therefore $\|PQ\|_2\ge\lambda-o(1)$. For $V=QQ^*$ we have
$$
     (\lambda-o(1))^2\le\|PQ\|_2^2=\langle P^*P,V\rangle,
     \qquad \|V\|_2\ge (\lambda^2-o(1))/\sqrt k .
$$
The inner-product identity follows by expanding the two sums or taking the convolution coefficient at the identity. By (2), $(I-P^*P)Q$ has operator norm $o(1)$. Applying it to the vector $Q^*$ gives $\|(I-P^*P)V\|_2=o(1)$. Hence with $L_g$ denoting left translation,
$$
        \mathbb E_x\|L_{a_x}V-PV\|_2^2
             =\|V\|_2^2-\|PV\|_2^2=o(1).                         \tag{3}
$$
The extra convolution by $Q^*$ permits the passage from operator norm to a norm on densities even in a very large group.

## 3. From near periods to a subgroup

Keep rows where the norm in (3) is uniformly $o(1)$, losing $o(n)$ rows. Choose one retained label $l$ and write $U=L_l V$. Then $a_x l^{-1}$ are near periods of $U$. Let $B$ be the symmetric set formed by these elements and their inverses, and $H=\langle B\rangle$. It contains the identity and $|B|\ge (1-o(1))n/k$. For each fixed $j$, $B^j$ consists of near periods by the triangle inequality. Such periods have
$$
       \langle L_g U,U\rangle\ge \lambda^4/(2k)
$$
eventually. The sum of the left side over all $g$ is $n$, since $U$ is a probability density, and each summand is nonnegative. Thus $|B^j|\le 2kn/\lambda^4$ for each fixed $j$ eventually. A geodesic of length $3t$ in $B$ produces $t+1$ disjoint translates of $B$ in $B^{3t+1}$ by taking every third vertex. Choosing a fixed $t>4k^2/\lambda^4$ excludes that length. This proves that $H$ is finite of order $O(n)$ and that
$$
                 \sup_{h\in H}\|L_h U-U\|_2=o(1).                \tag{4}
$$
No comparison of $|B|$ with $|L|$ was used.

Every remaining cell has $Hl b_y=Hc_z$. Apply the column-symbol cut to equality of these two coset labels, a scalar product of unit coordinate vectors. Thus independent $y,z$ have equal cosets with probability $1-o(1)$. Both laws concentrate on the same single coset $Hr$, by bounding the agreement probability by each maximum atom and then comparing the maximizers. Discarding $o(n)$ vertices gives (1).

## 4. Uniform convolution estimates and the order

Change labels to $a_x l^{-1},l b_y r^{-1},c_z r^{-1}$ and again denote the densities by $P,Q,R$. They still satisfy (2). The new $QQ^*$ is the former $U$ right-translated back by $l$, up to $o(1)$ in $L^2$. Indeed removing $o(n)$ labels changes their densities by $o(1)$ in $L^2$ by bounded multiplicity, and the translations by $r$ cancel in the correlation. Thus (4) makes $QQ^*$ within $o(1)$ in $L^2$ of the uniform density $J=n1_H/|H|$, by averaging over $H$. On $H$ this implies the same in convolution operator norm by Cauchy and $|H|=O(n)$. Since $(Q-J)(Q-J)^*=QQ^*-J$, we get $\|Q-J\|_{\rm op}=o(1)$. The estimate for $R$ follows from $PQ=R+o_{\rm op}(1)$ and the one for $P$ from $RQ^*=P+o_{\rm op}(1)$.

In particular $\|PQ-J\|_2=o(1)$ by applying $P-J$ to the bounded vector $Q$. For injective $c$, the mass on its image is $(1+o(1))n/|H|$ and at least $\lambda-o(1)$ by the actual cells. This proves the first order bound. Under the joint coverage assumption on rows replace $P$ by the probability density $P_0$ of a uniform label from that positive-density set of row values. It has bounded $L^2$ norm. Then $\|P_0Q-J\|_2=o(1)$, using right convolution by $Q-J$, whose norm is the same by inversion and adjoint. This product puts $1-o(1)$ of its mass on the output labels. Thus $|H|\sim n$. The column case uses $P$ on the left. The coverage hypothesis survives the pruning since both multiplicities are bounded and the retained cells are induced after (1).

## 5. Consequences at half

Suppose we have the subcubic half setting of [row images §1](row-images.md), but **no** restriction on the size of the ambient group. As there, injectivity of the output forces each input multiplicity to be at most two after trimming. If positively many row labels are doubled along a subsequence, they satisfy the joint coverage hypothesis with $\lambda=1/2$. Thus we have reduced to group order $(1+o(1))n$. The contradiction in row images §§2–3 applies before using any group-table supersaturation. The same holds for columns. We deduce that all three maps are injective outside $o(n)$ vertices. After the compression they have images $X,Y,Z\subset H$ of common limiting density $\rho\in[1/2,1]$ after taking a subsequence. Each centred indicator has convolution operator norm $o(1)$ in group probability units by §4.

The case $\rho=1$ contradicts [group gap](group-gap.md). For $\rho<1$ the holes in the three label images need separate attention. A relative density of $1/2+o(1)$ on the physical pairs then gives only $\rho^2/2+o(1)$ on the full group table.

**Update.** [Missing pivots](missing-pivots.md) treats the remaining interval of label densities, using the convolution estimate proved above. [Metric compression](metric-compression.md) first rounds the approximate equations in a bi-invariant metric group.

[DATA] [Finite checker](code/check_codex_missing_pivots.py) checked 102 convolution and variance examples including the cancellation of the right translate in §4. The estimates via the cut norms remain hand proofs.
