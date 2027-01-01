# Arbitrary density at small excess over the group support bound

[Provisional hand proof.] The count requirement is on the partial table being tested. The choice of mark can be arbitrary. No half-cap or inverse input is needed.

## 1. Finite comparison

Let $E$ be a partial Latin table of density $\delta$ on three axes of size $n=mh$. Give each axis balanced group names of order $m$, each name appearing $h$ times, and require $i j=l$ on actual entries. Write $k$ for the number of conjugacy classes. As before $\mathcal N$ is the ordered ordinary count including repetitions. Define
$$
      \epsilon=\frac{\mathcal N/n^4-m\delta^8}{k}\ge0,
 \qquad
         b_*=\left[3\min\left\{\epsilon+(m/k-1)\delta^8,\quad
                          (\delta^4+\sqrt\epsilon)^2-\delta^8\right\}\right]^{1/4}.
$$
For real functions $f,g$ on physical row-column positions bounded by one, set $\bar f,\bar g$ to be their averages over the $h^2$ positions at each pair of input names. Then
$$
 \left|\frac1{n^3}
 \sum_{E(x,y')=E(x',y)} f(x,y)g(x',y')
   -\delta^2\,\mathbb E_{i,j,s\in G}\bar f(i,j)\bar g(i s,s j)\right|
                  \le b_* .                                       \tag{1}
$$
The equality requires the two matched entries to be present with a common **physical** letter. All averages on $G$ are uniform independent, allowing the identity step. In particular the comparison holds for tests depending on the table.

**Proof.** Keep $N,\mathcal P,\mathcal I$ of [crossed name trace §§3,5](crossed-name-trace.md). In this balanced case $|\mathcal P|=n^4/m$ and $|\mathcal I|=kn^4/m^2$. The total rectangle count is at least $\delta^4 n^4$ by two Cauchy inequalities. Expansion gives
$$
  \|N-\delta^4 m{\bf1}_{\mathcal P}\|_2^2
       \le \mathcal N-\delta^8 mn^4=\epsilon k n^4 .               \tag{2}
$$
This proves nonnegativity. Bounding the transposed sum by the square norm on $\mathcal I$ and using (2) gives
$$
             \operatorname{tr}A^4\le(\delta^4+\sqrt\epsilon)^2 k,    \tag{3}
$$
where $A$ is now the full crossing adjacency **divided by $n$**, without a sign restriction. The factor $n^4$ has been divided out on both sides.

Write $P=(C/m)\otimes (\mathbf1\mathbf1^{\mathsf T}/h^2)$ with $C$ from crossed name trace §1 and $\mathbf1$ of length $h^2$. Then $\operatorname{tr}P^4=k$ and $P^3$ is constant $k/n^2$ on the support of $P$. The support of $A$ is contained there. Its total mass is $\sum_z d_z^2/n\ge\delta^2 n^2$, hence
$$
                      \operatorname{tr}A P^3\ge\delta^2 k.        \tag{4}
$$
Use the Schatten fourth norm $\|X\|_4=(\operatorname{tr}X^4)^{1/4}$ for symmetric real matrices. Put $B=\delta^2 P$, $Z=A-B$. One has
$$
 \operatorname{tr}A^4-\operatorname{tr}B^4-4\operatorname{tr}(B^3 Z)
                       \ \ge\ \tfrac13\operatorname{tr} Z^4 .
$$
Indeed in an orthonormal basis diagonalizing $Z$ with eigenvalues $z_i$, the quadratic terms in $B$ are $4\operatorname{tr}(B^2 Z^2)+2\operatorname{tr}(B Z B Z)$. Off-diagonal entries $B_{ij}$ for $i<j$ have coefficient $4(z_i^2+z_i z_j+z_j^2)\ge0$. At each diagonal entry $b$ the sum of the remaining terms is $6 z_i^2(b+z_i/3)^2+z_i^4/3$. Now use $\operatorname{tr}(B^3 Z)\ge0$ by (4). Taking the better of (3) and $\operatorname{tr}A^4\le\mathcal N/n^4$ proves
$$
                           \|A-B\|_4\le b_* k^{1/4}.                \tag{5}
$$
To test (5), let $F,D$ be the diagonal matrices of $f,g$. Pair $A-B$ with $F P^3 D$ in the Frobenius inner product. The common support gives **exactly $k$ times** the signed difference in (1). On the other hand the absolute pairing is at most
$$
               \|A-B\|_4\,\|F P\|_4\,\|P\|_4\,\|P D\|_4\le b_* k .
$$
For nonsymmetric factors use the singular-value fourth norm. The four-factor bound follows by Cauchy for two matrix products and $\|XY\|_{\rm F}^2\le\|X\|_4^2\|Y\|_4^2$. Left or right multiplication by a contraction cannot increase this fourth norm by the min-max principle. This proves (1). The constant-on-support property of the **third power** is essential in this proof. Direct operator norm control from (5) could lose a growing power of $k$.

## 2. Consequences for one prescribed pivot

Take $f=g=1_E$ on the projected board. Its block fractions $p(i,j)$ have mean $\delta$. With $Q$ the ordered occupied-square count including repetitions at the letter pivot, (1) gives
$$
  Q/n^3 \ \ge\ \delta^2 \mathbb E_{i,j,s}p(i,j)p(i s,s j)-b_* .     \tag{6}
$$
In an abelian group the average is a mean square on the classes of $j-i$ in additive notation, so
$$
                    Q/n^3\ \ge\ \delta^4-b_* .                    \tag{7}
$$
Thus fixed positive density and $\mathcal N/n^4=m\delta^8+o(m)$ suffice for cubic supersaturation on balanced abelian lifts. This applies at each chosen orientation by cyclically writing $i j l^{-1}=1$. The physical repetitions cost only $O(n^2)$, and each set of four distinct entries realizes only a bounded number of orders. For a finite colouring the estimate applies to every colour meeting the count and density assumptions, without any condition on the other colours.

For arbitrary finite groups write $r$ for the least dimension greater than one among the irreducible complex representations, with $1/r=0$ if none. Then
$$
           \mathbb E_{i,j,s}p(i,j)p(i s,s j)
                     \ge\delta^2-\delta(1-\delta)/r.              \tag{8}
$$
Indeed replace $j$ by $j^{-1}$ in the functions. The averaging operator is now the average of right translations by $(s,s^{-1})$. On two irreducible factors $\pi,\rho$ in the regular representations it acts by $\mathbb E_s\pi(s)\otimes\rho(s^{-1})$. In unitary bases Schur orthogonality makes this zero for inequivalent factors and the flip divided by the common dimension for equal factors. The one-dimensional blocks are nonnegative. Subtract the constant part of $p$ and use $\operatorname{Var}p\le\delta(1-\delta)$. In particular $\delta\ge1/3+c$ for fixed $c>0$, together with $\epsilon=o(1)$, suffices uniformly over **all** groups. At arbitrary fixed positive density it suffices that $r\to\infty$.

Another elementary case is a group with an abelian subgroup $H$ of index at most $J$. Retain only $s\in H$ in (6). The resulting conditional average is a mean square on the orbits of the action of $H$, giving a lower bound $\delta^2/J$ for the original average. This extends to any mixture of uniform abelian subgroups whose step law is bounded by $J$ times uniform, with an additive $o(1)$ error if the domination holds after $o(1)$ total variation correction.

## 3. Quantitative version and limits

For abelian $G$, $b_*^4\le3\epsilon$. Thus
$$
          \mathcal N/n^4\ge m\big(\delta^8+
                     (\delta^4-Q/n^3)_+^4/3\big).                 \tag{9}
$$
This has a small explicit gain at every fixed positive density. It does not need the relative cut step used to get the much larger gain at half density in [crossed name trace](crossed-name-trace.md).

For arbitrary $G$ put $\gamma=\delta^2(\delta^2-\delta(1-\delta)/r)$ or use another valid lower bound for the main term in (6). Then
$$
 \mathcal N/n^4 \ \ge\ m\delta^8+
       k\left(\sqrt{\delta^8+(\gamma-Q/n^3)_+^4/3}-\delta^4\right)^2 .
                                                                    \tag{10}
$$
This follows by solving the second branch of (1). When $G$ is arbitrary and the density is small, a sufficient further input for a positive main term is uniform positive recurrence for the two points $(x,s y),(s x,y)$ over uniform $x,y,s$. Indeed invert the first coordinate in $(i,j),(i s,s j)$ and put $x=s^{-1}i^{-1}$ and $y=j$. A bound for sets of density $\delta/2$ suffices for functions of mean $\delta$ in $[0,1]$ by passing to a superlevel set. This reduction has no central point and requires no third test. We have not proved this uniform assertion in full generality here.

The [exact comparison](check_crossed_name_mixing.py) checked 100 physical tables, including nonabelian bases, in the empty, partial and full cases. It compares 2,500 pairs of masks to the actual fourth moment of the matrix difference, and checks (2)–(5) and the coarse version of (8) by integer or rational arithmetic. It is not a classification of worst-case signs or an audit of asymptotic group recurrence.


**Update.** [The two-arm product identity](two-arm-wedge.md) improves (8) for all finite groups near one third and supplies a positive margin from density $0.3253$. [The small-representation estimate](../spectral-name-cost.md) of the parallel session gives another sufficient condition for lower densities, using the physical shadow. Both applications still require control of the excess on the actual mark.


**Further updates.** For a prescribed orientation [diagonal cost](diagonal-cost.md) reaches density $0.31771$. Averaging the three orientations on a **common** mark instead, [three volumes](three-volumes.md) reaches $0.249999$, including a largest colour of four under the actual colour excess hypothesis.

