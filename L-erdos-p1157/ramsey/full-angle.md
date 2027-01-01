# Classification and marginal laws at the projection threshold

[PROOF, provisional, high priority independent review] Uses [old points §§1–2](old-points.md) and [shadow simplex §1](shadow-simplex.md). All densities refer to the covered $t$-sets. The principal application is the unresolved case $k=t+2$. Write $\ell=r-t$, $s=\ell+1$, $B=\binom r{t-1}$, and
$$
      d_*=\frac s{B(\ell+1/(k-2))}.
$$
For an arbitrary partial $S(t,r,n)$ a sequence with $N_k=o(n^{t+1})$ and $d\ge d_*-o(1)$ must satisfy the following properties. We take $k\ge5$ and $t\ge3$ fixed.

## 1. Saturation

The density tends to $d_*$. Write $d_P$ for the number of blocks through a $(t-1)$-set $P$. Then
$$
       \mathbb E_P (d_P/n-d_*/s)^2=o(1).
$$
All but $o(n^{t+1})$ angles belong to retained components with $m=k-1$, all $\binom m2$ pairs as angles and $C=m$ in the notation of old points. All but $o(n^{t+1})$ pairs $(E,z)$ with $z\notin E$ occur in these components. Indeed the summed inequalities of old points with $b_k=k-2$ must be equalities to within $o(n^{t+1})$ by the density assumption. This gives the variance estimate by retaining the exact degree square sum in place of its Jensen bound. Every retained component with $(k-2)C>2A$ loses at least $1/(k-2)$ in the outside point budget and has bounded size. All other retained components are as claimed by $2A\le m(m-1)$ and $C\ge m$. The unused outside pairs must have vanishing proportion as well.

## 2. The two full families

In a tight angle component with all pairs present and $m\ge4$, the blocks have one of the following descriptions.

* **Simplex.** Take an $(t+1)$-set $W$. Choose $m$ different $t$-faces of $W$ and append disjoint private $\ell$-sets. In particular $m\le t+1$.
* **Pencil and transversal.** Use a fixed $(t-2)$-set $K$ in every block. After deleting $K$, take one transverse block of size $\ell+2$ and $m-1$ blocks through one additional point off the transversal. Each meets the transversal in a different point. All other points are private. Thus $m\le\ell+3$.

To prove this choose three blocks without a common $(t-1)$-set. Such a choice exists, since otherwise all blocks have the same $(t-1)$-set and are disconnected as angles. The three pairwise intersections have size $t-1$ and their common part has size $t-2$ by the hereditary span lower bound (a smaller common part gives too few vertices). They have the form
$$
       K\cup (X\setminus\{i\})\cup V_i,\qquad i\in X,\quad |X|=3,
$$
where $|K|=t-2$ and the $V_i$ are disjoint private $\ell$-sets off $K\cup X$. Their union has size $3\ell+t+1$. Every other block $D$ meets that union in at most $t$ points by the same hereditary bound, and at least $t$ because its intersections of size $t-1$ with these three blocks cannot all agree. Thus it meets it in exactly $t$. All new parts outside the triple are disjoint by equality in the full span.

Let $D$ miss $h$ elements of $K$, contain $b$ points from $X$ and use $p$ from the three private sets. Then
$$
         b+p=2+h,\qquad 3(t-2-h)+2b+p=3(t-1),
          \qquad b=1+2h,\quad p=1-h .
$$
For $h=1$ the old set is $(K\setminus\{u\})\cup X$. For $h=0$ it is $K\cup\{i,v\}$ with $v\in V_i$ by the three intersection sizes. The two choices cannot mix because they would meet in only $t-2$ points. In the second choice all $i$ must be the same, again by intersection size. This proves the alternatives.

As a result, for $k>\max(t+2,\ell+4)$ the elementary threshold has a strict gap without any use of removal. Indeed one can replace $b_k$ in old points (1) by $k-2-2/(k-1)$ there whenever that improves $b_k$. At $m=k-1$ a pair is missing and $2A/C\le m-1-2/m$, while smaller components have $2A/C\le k-3$. Old points (6) also covers $t+3\le k\le\ell+4$ using removal.

## 3. At $k=t+2$

Now $m=t+1$ and the simplex case uses every face. The pencil case can occur only if $t\le\ell+2$. At almost every $(E,z)$ let
$$
             H_E(z)=\{P\in\binom E{t-1}:P\cup\{z\}
                                      \text{ is covered}\}.
$$
There is only one possible owning neighbour for each $P$, and all the contributing neighbours are in the same angle component, since their projections meet at $z$. Thus this family is nonempty and pairwise intersecting in $t-2$ points for distinct members. Besides singletons the only possibilities are as follows.

* At a simplex root, $z$ is its omitted base point and the family consists of all $t$ faces of a $t$-subset of $E$.
* At a transverse root of a pencil the $t$ sets share $K$ and $z$ is the pencil point.
* At a pencil member, $z$ is where another member hits the transversal, and there are two sets sharing $K$.

In particular for almost all roots, the outside neighbourhoods of two of their $(t-1)$-sets intersecting in fewer than $t-2$ points overlap on $o(n)$ outside points. A further necessary condition concerns the shadow on any $(t+1)$-set $W$. If at least three faces are covered and $W$ is not internal, their owners are distinct and all the corresponding angles belong to a single component by the common omitted point at each root. The repeated vertices of the three owners recover $W$. A full simplex component yields only $W$ itself with all faces covered. A pencil component gives exactly $\binom t2$ such sets, each from two pencil members and the transversal, with exactly three covered faces. Indeed triples of pencil members have only their common $(t-1)$-set repeated. For the other triples the repeated points are $K$, the pencil point and the two hits on the transversal. A fourth owner would lie in this component and no other pencil member contains the required face. Distinct choices give different repeated sets. The ignored angles occur in only $o(n^{t+1})$ such tests by the $s^2$ bound of old points §5. In particular for $t>\ell+2$ the number of covered faces is almost always in $\{0,1,2,t+1\}$.

## 4. The four-colour five-block test on quadruple systems

Take $t=3,r=4,k=5$. Here $d_*=1/4$. For a class at the hypothesized threshold let $\sigma$ be the fraction of full components of simplex type, allowed to depend on $n$. On a uniformly random four-set, let $J$ count its covered triples in this class. In increasing order of $J=0,1,2,3,4$ the probabilities are
$$
   \frac1{64}\big(21,\ 25-\sigma,\ 15+3\sigma,\ 3(1-\sigma),\
                    \sigma\big)+o(1).                                \tag{1}
$$
In fact the number of angles is $(1/256+o(1))n^4$ by §1. Division by six angles per full component and by $\binom n4$ gives $1/64+o(1)$. Now use §3 for $J\ge3$, ignoring $O(n^3)$ internal sets. The remaining entries follow from $\mathbb EJ=1+o(1)$ and $\mathbb E\binom J2=6/16+o(1)$ by the degree variance. Removal guarantees $\liminf\sigma>0$.

For a near-complete four-coloured packing with $o(n^4)$ monochromatic five-block sets on at most nine points and missing fraction $o(1)$, every class is at this threshold by the upper bound. Let $\bar\sigma$ be the mean of the four parameters. If $p_\pi$ denotes the probability of colour multiplicities $\pi$ on the four faces, necessarily
$$
  p_4=\bar\sigma/16+o(1),\qquad p_{31}=3(1-\bar\sigma)/16+o(1),
     \qquad p_{22}-p_{1111}=(2+\bar\sigma)/16+o(1).                 \tag{2}
$$
The last relation follows by summing the $J=2$ entries to obtain $2p_{22}+p_{211}$, and subtracting the total mass of types $22,211,1111$. These identities by themselves do not rule out four colours at five blocks. No simultaneous realization or contradiction is claimed.

[DATA] [check_full_angle.py](check_full_angle.py) exhausts 1,011,198 proposed insertions on the canonical triple across $3\le t\le9$, $1\le\ell\le4$. It checks the 1,904 pairs of accepted old sets, 112 maximal families, 4,412 outside pairs, 812 scalar extension cases and 101 marginal laws. These are checks of the local classification and arithmetic.
