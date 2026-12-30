# Finite costs for the all-crosses alternative

[PROOF, provisional hand proof] The alternative and the counting strategy are those of [box concentration §§1–3](../box-concentration.md), §12.509 of the BES session. I checked the light-box energy, the two telescopes and the Jensen step there. The result below gives different finite parameters. The inputs specific to this version are symmetrizing the matching before Jensen, a two-role Hilbert space estimate, and freezing deleted boxes while tracking a second energy.

## 1. Parameters

Let $A$ be any partial Latin table on three sets of order $n$. Use uniform means, $a=n1_A$, and $F,G,H$ its projections on $XY,XZ,YZ$. Let $T_h$ be the count in units $n^{2h}$ of ordered $h$-tuples of cells with all $d=3h(h-1)$ crosses in the mark, allowing repetitions. More generally, for a nonnegative function $b(x,y,z)$ use $F_b,G_b,H_b$ for its pair averages and write
$$
     T_h(b)=\mathbb E\prod_i b(x_i,y_i,z_i)
           \prod_{i\ne j} F_b(x_i,y_j)G_b(x_i,z_j)H_b(y_i,z_j).
$$
All $3h$ draws are independent. In particular $T_h(a)=T_h$. Set
$$
  B=\alpha^{h^3+d} L^{-(h^3-h)},\quad
  \tau=B/(4h),\quad \sigma=B/(32d\sqrt L),\qquad
  M=\left\lceil L/\tau^2+9/\sigma^2\right\rceil,                   \tag{1}
$$
where $h\ge2$ is integral and $0<\alpha\le1\le L$. One of these statements holds:

* $T_h\ge B/2$.
* A partition with at most $2^M$ parts per axis has a union of boxes of total volume at most $n^3/L$ containing all but fewer than $\alpha n^2$ cells of $A$.

In particular the number of bits per vertex is $O_h(L^{2(h^3-h)+1}/\alpha^{2(h^3+d)})$. These parameters are intended for the positive tests. No quantitative transfer from hits to holes is asserted here.

## 2. Symmetrizing the matching

For all $b\ge0$ on finite spaces we have
$$
 T_h(b)\ \ge\
 \left(\mathbb E b^{1/h^2}(F_bG_bH_b)^{(h-1)/h^2}\right)^{h^3}.    \tag{2}
$$
Take the geometric mean of the defining integrands over independent permutations of the lists in the three parts, pointwise in the $3h$ draws. Each permuted integrand has mean $T_h(b)$. A fixed triple occurs on the matching with frequency $1/h^2$. A fixed pair is crossed with frequency $(h-1)/h$. Thus the geometric mean is exactly the product over **all** $h^3$ triples of the function inside the mean in (2). Arithmetic-geometric mean works also at zeros. Duplicating one variable at a time by Jensen gives (2). In detail, duplicating one vertex $h$ times takes a conditional expectation of its incident product to its $h$-th power. In the successive duplications starting from a single edge every current edge is incident to the next unduplicated vertex. Thus each stage gives at least the preceding integral to power $h$.

Write $m=\mathbb E b>0$ and use the law of density $b/m$. Jensen for the exponential in (2) gives
$$
 \log T_h(b)\ge
 h^3\log m-(h^3-h)\mathbb E_{b/m}\log b
     + h(h-1)\sum_{P=F_b,G_b,H_b}\mathbb E_{b/m}\log P .           \tag{3}
$$
All factors are positive on the support. Each last mean is $\mathbb E[P\log P]/m\ge\log m$. In particular $b\le L$ implies
$$
             T_h(b)\ge m^{h^3+d}/L^{h^3-h}.
$$
Equivalently (3) bounds the loss from the constant model $m^{h+d}$ by the exponential of $-(h^3-h)$ times the relative entropy of the model law against the uniform product, with nonnegative corrections from the three pair entropies.

## 3. Two roles suffice for the cut cost

Take $a'=n1_{A'}$ for a submark. Let $0\le b\le L$ have mass at most one and every pair average at most one. Suppose the three-variable cut discrepancy between $a'$ and $b$ is at most $\tau$, and the ordinary cut discrepancies of their three pair averages are at most $\sigma$. Cut norms here test products of indicators, with the full probability denominator. Then
$$
            |T_h(a')-T_h(b)|\le h\tau+8d\sqrt L\,\sigma.           \tag{4}
$$
Replace the role factors first. Upon freezing all but one role, every incident cross sees one of its variables. The $[0,1]$ version of the cut test follows by level sets. Every other role factor integrates independently with mean at most one once the other crosses are dropped. Thus this step costs $h\tau$ as in §12.509.

For the cross from $x=x_i$ to $y=y_j$ fix every other role and **both $z_i,z_j$**. With $u=y_i$ and $v=x_j$, the only other cross between two of the four remaining variables is the opposite one on $v,u$. Apart from nonincident weights the test on the discrepancy is
$$
          K(x,y)=\mathbb E_{u,v}
             b(x,u,z_i)P(x,u)\ b(v,y,z_j)Q(y,v)\ R(u,v).           \tag{5}
$$
All three multipliers are in $[0,1]$. This is an inner product in $L^2(u)$. The first vector $b(x,u,z_i)P(x,u)$ has norm at most $\sqrt L$ since the $x,z_i$ pair average is at most one. For the second vector integrate the remaining factors in $v$. The $y,z_j$ pair average makes this vector pointwise at most one. Keeping $z_i,z_j$ free in the two vectors would introduce further crosses between the free variables. For instance a cross on $x,z_j$ could no longer be absorbed into the first multiplier.

Here is the real Grothendieck estimate with the constant used in (4). Extend the two families of vectors of norm at most one to unit vectors by padding in two orthogonal directions, keeping all cross inner products intact. Let $c=\log(1+\sqrt2)$. Replace each vector by a direct sum of its odd tensor powers of orders $k=2l+1$, with coefficients $\sqrt{c^k/k!}$ and an extra $(-1)^l$ on just the second side. The norms are one since $\sinh c=1$ and the new inner products are $\sin(c\langle u,v\rangle)$. Project to signs by a common standard Gaussian in the finite span of the new vectors. By the uniform angle in a plane their expected sign product is $2\arcsin(\sin(c\langle u,v\rangle))/\pi=2c\langle u,v\rangle/\pi$, including the collinear cases by continuity. The cut test against signs costs at most $4\sigma$ by expansion into four rectangles. Thus testing (5) costs at most $(2\pi/c)\sqrt L\,\sigma<8\sqrt L\,\sigma$. Integrate the frozen data, dropping bounded cross factors and using unit upper bounds for the other role masses. This proves (4) in every order of telescoping.

## 4. Freezing deletions

Start with the three trivial partitions, no deletions and residual weight $a'=a$. Maintain a mask which is a union of boxes of the current partitions. Discarded boxes never return, even after refinement. Let $s$ be the conditional mean of $a'$ on the boxes.

Whenever $s>L$ on a box, delete that box, setting $a'$ and its mean to zero there. This costs a volume strictly less than the removed mass divided by $L$. Until the next refinement this accounts for all heavy boxes. The total volume thus deleted is at most $1/L$ in probability units.

When there is no heavy box, check the following:

1. If the cut error for any one pair between its averages of $a'$ and $s$ exceeds $\sigma$, split the two parts by the witnessing sets.
2. Otherwise if the three-variable cut error exceeds $\tau$, split the three parts by the witnessing sets.
3. Otherwise stop and set $b=s$.

Each split adds at most one bit to each partition. Recheck heavy boxes immediately after a split. The following two estimates count splits even when the new partition creates very heavy boxes.

* Use the sum of the three mean squares of the pair averages of $s$. Each such average is the corresponding conditional mean of the pair average of $a'$ on the pair partition. They belong to $[0,1]$ since the residual is a subtable. Refinements never decrease this energy and a split of type 1 increases it by at least $\sigma^2$ by orthogonal projection onto the refined partition and Cauchy on the witnessing rectangle. A deletion of mass $r$ costs at most $6r$ in energy since the three averages decrease pointwise and their squares are 2-Lipschitz. Thus at most $9/\sigma^2$ splits of type 1 occur.
* For the full partition use $\phi(t)=t^2$ up to $2L$ continued by its tangent thereafter, as in [box concentration §2](../box-concentration.md). When a box is discarded, book its current $\phi$ integral permanently. The booked plus current energy is at most $4L$ since $\phi(t)\le4Lt$ and the booked plus residual mass is at most one. Deletions do not change this total. Refinement increases it by the integral of the nonnegative tangent remainder. On a type 2 split, write $z=s'-s$ for the child minus parent density before new deletions. The witness has signed integral of $z$ of absolute value $>\tau$, and the complement has the opposite integral. Thus $\int |z|>2\tau$. On all parents $s\le L$ the remainder dominates $4\tau|z|-4\tau^2$. Below $s'=2L$ this is the square inequality. Beyond the breakpoint the positive slope of the remainder is at least $2L\ge4\tau$. Hence the gain exceeds $4\tau^2$ on the whole space and there are at most $L/\tau^2$ splits of type 2.

At termination the pair means of $b$ are bounded by one as above. If the remaining mass is at least $\alpha$, (2)–(4) give $T_h(a)\ge T_h(a')\ge B/2$. Otherwise the permanently discarded boxes give the asserted cover, with the original strict inequality on the uncovered mass.
