# All six crosses or concentration in small vertex boxes

[PROOF, finite hand proof] This strengthens the consequence of [two probes §10](two-probes.md) to all bits on every fixed number of roles. It gives explicit complexity for the positive tests. The argument does not require the mixed lifts or a limit theorem for the marked table.

## 1. Statement

Use uniform measure on each of $X,Y,Z$, each of size $n$. Write $A$ for a partial Latin square, write $F,G,H$ for its projections, and put $a=n1_A$. For $h\ge2$ write $T_h(A)$ for $n^{-2h}$ times the number of ordered $h$-tuples of cells of $A$ for which **every** cross is occupied in $A$, allowing coincidences. Thus
$$
 T_h(A)=\mathbb E\prod_{i=1}^h a(x_i,y_i,z_i)
     \prod_{i\ne j} F(x_i,y_j)G(x_i,z_j)H(y_i,z_j).                \tag{1}
$$
All $3h$ coordinates on the right are independent. In particular $0\le T_h(A)\le1$.

Fix $0<\alpha\le1$ and $L\ge1$. Put
$$
 \begin{split}
 d&=3h(h-1),\qquad
 b_*=(\alpha/8)^{h+d}(\alpha/(2L))^{h^3},\\
 \tau&=\frac{b_*}{2(h+dL^h)},\qquad
 m=\lceil 16L/\tau^2\rceil .
 \end{split}                                                     \tag{2}
$$
At least one of the following holds.

* $T_h(A)\ge b_*/2$.
* A partition into at most $2^m$ bins per part has a union of boxes of total volume at most $n^3/L$ containing all but fewer than $\alpha n^2$ cells of $A$.

Here a box means $I\times J\times K$ on vertex sets. At a fixed density one can take $\alpha$ to be an arbitrarily small fixed fraction of that density. The number of bits per vertex in the second conclusion is polynomial in $L/\alpha$ for fixed $h$.

## 2. A finite dense approximation after deleting heavy boxes

The following argument works for any nonnegative $a$ of mean at most one. For a product partition write $s$ for its box averages of $a$. Keep the entire box if $s\le L$. Let $a'=a1_{s\le L}$ and $b=s1_{s\le L}$. One can find a partition as in §1 for which
$$
                  \|a'-b\|_{\rm box}\le\tau,                    \tag{3}
$$
where this norm is the supremum of the absolute integral on a single product of three vertex sets. The same estimate applies to a product of three $[0,1]$-valued one-coordinate functions by layer cake. This is a cut test, with no octahedral norm assumption.

Start with trivial partitions. Use the convex function $\phi(u)=u^2$ up to $2L$ continued by its tangent thereafter. The energy $\mathbb E\phi(s)$ is at most $4L$. Whenever (3) fails, split the bins on the three sides by a witnessing box and call the new averages $s'$. The energy increment is the mean of
$$
                  \phi(s')-\phi(s)-\phi'(s)(s'-s).
$$
It is nonnegative pointwise. On parents with $s\le L$ it is at least $\min(|s'-s|^2,L|s'-s|)$. Indeed when $s'>2L$, writing $u=s'-s$, $r=2L-s$, the difference is $r(2u-r)\ge Lu$. On those parents the integral of $|s'-s|$ in the full denominator exceeds $\tau$ because the witnessing box is a union of new boxes. Either the portion with $|s'-s|\le L$ contributes at least $\tau/2$, giving increment at least $\tau^2/4$ by Cauchy, or the remaining portion gives increment at least $L\tau/2$. This proves termination within (2). The cut is always taken on the **current** light boxes. The energy is taken on **all** boxes, so changes of status between levels incur no charge. The final heavy boxes have volume at most $n^3/L$.

## 3. Counting on the light boxes

For our Latin input, $a'=n1_{A'}$ for a subtable $A'$. If its mean is below $\alpha$ the second conclusion holds. Otherwise $\mathbb E b=\mathbb E a'\ge\alpha$. Write $B_{UV}$ for the two-coordinate averages of $b$. Each lies in $[0,1]$: it is the average, on the two corresponding bins, of the actual $UV$ shadow of $A'$. This uses the Latin property and the fact that the whole three-dimensional boxes were kept or dropped. From (3) the cut distance from that shadow is at most $\tau$.

In (1) for $A'$ replace the $h$ factors $a'$ by $b$ at total cost at most $h\tau$. For one replacement freeze the other roles. Every incident cross is a unary test in the free triple, and the remaining nonnegative role weights have product integral at most one. Next replace the $d$ crosses by the corresponding $B_{UV}$ at total cost at most $d L^h\tau$. Fix all but the two tested variables. No other cross uses both, and since $i\ne j$ no role factor uses both either. Bound each role weight by $L$ when applying the cut estimate.

Put $c=\alpha/8$ and let $V$ be the set where $b$ and its three projected values are all at least $c$. The $b$-mass lost to each test is at most $c$. Thus $V$ has product measure at least $\alpha/(2L)$. Independent draws of $h$ vertices per part place **all** $h^3$ triples in $V$ with probability at least $(\alpha/(2L))^{h^3}$. To see this duplicate a vertex into $h$ independent copies, conditioning on the other parts and using Jensen. Repeat once for each part. On this event the replaced integrand is at least $c^{h+d}$. Hence
$$
                  T_h(A)\ge T_h(A')\ge b_*-(h+dL^h)\tau=b_*/2 .
$$
No small-configuration bound enters this proof. In particular this implication also applies to a full host with a sparse choice of marks when the parameters in (2) are allowed to vary.

## 4. Consequences and limits

If $A$ is a fixed positive-density mark in a table $T$ satisfying [two probes (19)](two-probes.md), then $T_h(A)$ stays positive for every fixed $h$. Indeed choose $\alpha$ below one third of the density, take $\zeta=\alpha$ in (19), fix $L$ sufficiently large and only then the fixed box count $2^{3m}$. The one-box upper bound in that note suffices. More generally only a positive amount of the marked mass has to escape the box cover in §1.

If $A\subseteq E$ and $N(E)=o(n^3)$, start with all hits in $A$ and use [five crosses §3](five-crosses.md) to turn any subset into holes in $E$. Each prescribed pattern on all $6\binom h2$ crosses has positive density in the full denominator under the preceding nonconcentration hypothesis. In particular, for any fixed $k$, on a positive proportion of ordered $k$-tuples of actual probe cells in $A$ **every** one of $64^k$ response words has $\Omega(n^2)$ responding cells in $A$. Take $h=k+64^k$ and use one responding role per word. One may simultaneously prescribe arbitrary crosses on the probe tuple. Use [five crosses §2](five-crosses.md) to exclude unwanted coincidences. No uniformity in $k$ is inferred in the statement about zeros.

Conversely, if a fixed pattern fails at subcubic $N$ along a sequence, taking a subsequence of vanishing pattern count forces the second alternative of §1 at every fixed $\alpha,L$ for large $n$. This gives a necessary form of concentration for failure of the marked shattering statement, not for failure of BES alone. The six-cross configuration involves **independent** initial cells. Identifying their vertices in order to count four cells on seven points would destroy the separated cut tests in §3.
