# Coverage loss even for Pasch-free inputs of subcubic count

[PROOF, provisional hand proof] The following two obstructions address different parts of [triangle cubes §§2,5](triangle-cubes.md). The first concerns the composite at **fixed** loss. The second concerns the factors themselves at **vanishing** loss. Use equal ambient part sizes throughout. No result here rules out an argument special to zero witnesses.

## 1. The recovered diagonal

Take any positive-density sequence with $o(n^3)$ witnesses, for example a single Pasch-free mark of [circle stars §1](circle-stars.md). Take the full triangle list and any fixed loss less than half its density floor. In every realization of triangle cubes with $h\ge3$ each middle diagonal $T_{jj}$ is dense. At every link, all witnesses come from the original table under injections. Hence the number of witnesses at **each** link is $o(n^3)$ uniformly, with no Pasches in the example. By [the counting implication for partial tables](crossing-results.md) §1 no sequence of positive-density sublinks there satisfies (H) at even one pivot.

Thus synchronized composition of three forward matchings, disjoint forward cubes, nearly identical four triple projections and estimates (3) on all four families of links of the factors do not imply (H) for dense links of the composite. This applies with arbitrarily small fixed positive loss, allowing the factors' constants to depend on that loss. The same examples do not contradict an existence theorem for one witness.

## 2. A diffuse equation in a sparse example

Let $m=2k+1$, let $n=m^2$, and write an axis of size $n$ as $[-k,k]\times[m]$. Take the direct product $A$ of

* the integer section $X+Y=Z$ with all entries in $[-k,k]$, and
* a Pasch-free mark on three $m$-sets as in circle stars §1 at density at least $\delta$, for any fixed $0<\delta<1/2$.

The first factor has $3k^2+3k+1$ entries. Thus the product has density at least $3\delta/4$. There are no Pasches. A Pasch projects to a Pasch or four coincident entries on each factor, by pair uniqueness, and a nonzero integer row difference cannot equal its own negative. At each pivot the counts of ordered successes **including identical arms** multiply exactly. Indeed membership at each arm and each cross is a product test. The first count is at most $m^3$, the second at most $m^2+12m^3\exp(-c_\delta\log m/\log\log m)$. Thus the total unordered count on $A$ is at most $n^3\exp(-c'_\delta\log n/\log\log n)$ for large $n$, by [three root tests (8)](three-root-tests.md).

Use capitals for the integer coordinates. The original additive equation $(X+Y-Z)/m=0$ holds everywhere on $A$. On its full triangle list $\mathcal D$ of density at least $d>0$ the equation
$$
                 D(b,t,s,z)=(T+S-B-Z)/m=0                         \tag{1}
$$
holds, since $T-B=Z-S$ is the integer coordinate of the repeated point $p$. Here $d$ depends only on the chosen density floor, by ordinary triangle removal. In any other choice of axes one obtains a signed equation by the same subtraction.

Let $C$ be **any** partial Latin cube on these coordinates, with three distinct triple projections each differing from the corresponding one of $\mathcal D$ on at most $\epsilon n^3$ triples in symmetric difference. Then
$$
                     n^{-3}\sum_C D^2\le 4\epsilon .               \tag{2}
$$
In fact every one- or two-coordinate monomial in $D^2$ is read from one of the three projections, with multiplicities, since each triple occurs only once. The sixteen ordered terms are bounded in modulus by $1/4$. The same argument for $A$ and all three pair shadows gives the bound $9\epsilon/4$ on the ordinary normalized squared error, as in [crossing variance §1](crossing-variance.md). The argument on cubes does not require the fourth projection. Two distinct faces alone can miss a pair.

## 3. Quantitative cost on the links

In any link of $C$, let $a$ be its density and $R$ its sum of squared errors in (1) divided by $n^2$. The equation is a sum of the three signed grid coordinates and a constant from the link value. At any pivot let $u,v$ be the two signed grid coordinates on the endpoint axes, divided by $m$. Put $f=\mathrm e(Luv)$ with $\mathrm e(t)=\exp(2\pi i t)$ and $1\le L\le m/2$. Then
$$
 b_\square(f)\le 1/m+O(1/L),\qquad
 \mathbb E_s b_\square(f\overline{f_s})
                \ge a^4-16\pi L\sqrt R .                          \tag{3}
$$
Indeed at nonzero row gap $j/m$ the geometric sum on the other axis has normalized modulus at most $\min(1,m/(2Lj))$ for $j>0$, using $Lj/m^2\le1/2$. Square and sum over gaps of probabilities at most $2/m$. For the second part use [crossing variance (3)](crossing-variance.md). The constant in the link equation cancels in the two matching differences. Equivalently each moved difference is minus the other difference up to the two incident errors. Partial injectivity bounds the mean absolute value of each error on the move domain by $\sqrt R$. The estimates hold for any sublink, using its own density and its no larger error budget.

For $\epsilon=o(1)$ all but $o(n)$ links in each family have $R=o(1)$ by (2). On those links every sequence of sublinks of density bounded below fails (H) at every pivot. Indeed choose $L\to\infty$ slowly with $L\sqrt R=o(1)$ and use (3) and Cauchy. There is a positive fraction of dense links in every family because $|C|/n^3\ge d-\epsilon$. This exclusion also applies directly to the **ordinary tables** near the three shadows of $A$, using the preceding $9\epsilon/4$ bound. It strengthens the example with many witnesses in crossing variance §3.

For small fixed $\epsilon$ and large $m$ at least $dn/4$ links in each family have $a\ge d/4$ and $R\le 16\epsilon/d$, by averaging and Markov. Choose $L=c_d/\sqrt\epsilon$ with a sufficiently small fixed $c_d>0$ first. The left side of the linear bound (3) of triangle cubes is bounded below by a positive constant, and $b_\square(f)=O_d(\sqrt\epsilon)$ in the large-order limit. Thus any uniform constant $C_{\rm lin}$ in the convention $C_{\rm lin}^4 b_\square(f)+o(1)$ must satisfy
$$
                       C_{\rm lin}\gg_d \epsilon^{-1/8}.          \tag{4}
$$
In particular this applies to **each** of the forward factors, regardless of how its matchings are chosen. The reverse factors have only two specified faces and are not covered by this argument.

## 4. Cost for bounded comparison functions

If $n1_C$ is approximated against all products of four unary indicators to $o(1)$ by a nonnegative function bounded above by $K$, then $K\gg_d\epsilon^{-1/2}$ at small fixed $\epsilon$. Choose a tube $|D|\le H\sqrt\epsilon$ with $H$ a large constant depending on $d$. It carries at least $d/2$ mass by (2). Partition the four signed coordinates in intervals of length $\sqrt\epsilon/4$ and take the union of the boxes meeting the tube. For fixed $\epsilon$ the number of boxes is bounded, so the comparison applies to this union. Its uniform probability is $O_d(\sqrt\epsilon+1/m)$ by fixing any three coordinates and using the enlarged tube. This proves the claimed price. The identical argument gives the same order of cost on the dense links selected in §3 for comparisons with three unary tests. These lower bounds do not assert optimality.

## 5. Even balanced positions can force the same loss

This applies also at a **fixed positive fraction** of the list, without near-full coverage. Take any family of chains used injectively in each of the $h^2$ positions. At each position collect its flags, as in [triangle-chain packings (1)](triangle-chain-packings.md), in the coordinates (1) of triangle cubes. Suppose for each of the six coordinate pairs the empirical projected counting measures at any two positions differ in unhalved $\ell^1$ norm by at most $\epsilon n^3$. For $i<j$, the forward cube $T_{ij}$ then has error (2) with the same bound. In fact each term in the expansion of $D^2$ is read on a position covering its coordinate pair by the four faces in triangle cubes §2. Compare with any one main position, where $D=0$. No ambient coverage assumption is required. The same proof works with only the sixteen scalar moment tests instead of all the pair marginals.

In particular ask for the profile balance of triangle-chain packings (2) in one pass on $\mathcal D$, including these tests. The resulting forward cubes have density bounded below and fail (H) on their dense links as in §3. They even satisfy
$$
     n^{-3}\sum_{\omega}
              ((P_i-P_j)/m)^2=o(1)
$$
for every $i,j$, with $P_i$ the integer coordinate of $p_i$. This follows by direct substitution $T_i-B=P_i,\ Z-S_j=P_j$. Consequently the reverse links at fixed $b$ with pivot $z$ and at fixed $z$ with pivot $b$ obey the same obstruction. Indeed the squared errors are identical on the two orientations **chain by chain**, and those two matching directions do not require a partial Latin cube on the reverse. Formula (3) in §3 needs only a partial matching at each pivot.

Thus matching even this short list of position moments to vanishing error cannot in general be added to the fixed-loss linear conclusion on positive-density families. The balanced packing and the bounded comparison construction make different selections.
