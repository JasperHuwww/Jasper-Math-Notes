# Random colours and sparse retention in Steiner systems

[PROOF, provisional hand proof] This uses the geometry of [Steiner perturbation §§2–5](steiner-perturbation.md). The random choices here are on actual blocks of an arbitrary deterministic host. The palette may grow. The result is a threshold in the worst host for **independent random** colours. The corresponding deterministic Ramsey question has different quantifiers.

## 1. Statements

Fix $2\le t<r$ and $k\ge4$, set $R=r-t$, and consider any partial $S(t,r,n)$ missing $o(n^t)$ of the $t$-sets. Call a set of $k$ distinct blocks a target if it spans at most $kR+t+1$ points. Call a target anchored and covered if the common intersection has size $t-2$ and in its link each block belongs to a loose triangle inside the target.

Retain each block independently with probability $w$, giving it an independent uniform label in a palette of $c$ colours. Allow $w,c$ to vary with $n$. Count sets of retained blocks of one colour, adding over colours. Put
$$
          \beta=w^k c^{1-k},\qquad \mu=n^{t+1}\beta .
$$

1. If $\mu\to\infty$, for **each such host sequence**, with probability tending to one there are $\Omega(\mu)$ anchored and covered monochromatic targets, with the link connected. Here the probability bound is for any fixed host sequence. If $\mu\asymp 1$, the probability of at least one is bounded away from zero. In fact there is a deterministic subfamily with a Poisson approximation at bounded $\mu$.
2. There are nearly complete partial designs at every sufficiently large order with only $O(n^{t+1})$ targets **of all kinds**. On these hosts $\mu=o(1)$ gives no monochromatic target with high probability. For full Steiner triple systems the same upper example at every sufficiently large admissible order follows subject to the [local spread transfer](steiner-spread.md). Our nearly complete examples do not need that transfer.
3. At $k=4$ the Poisson approximation applies to **all** targets with a common $(t-2)$-set in **every** host. At $k=5$ it applies to all anchored and covered targets. The mean is the actual deterministic number of such sets times $\beta$. For $t=2$ the common-set condition is empty. In particular at four in any full Steiner triple system, with $P$ its number of Pasch configurations, the mean is exactly
$$
                    \beta\left(\frac{5n(n-1)(n-3)}{12}-5P\right).     \tag{1}
$$

Thus with no retention loss the scale of the largest random palette guaranteeing a monochromatic target in the worst nearly complete host is $n^{(t+1)/(k-1)}$. With one colour the retention scale is $n^{-(t+1)/k}$. The first conclusion can also be used inside any colouring after independent resampling by counting only blocks whose colours were replaced. It allows arbitrary dependence in the colours outside those replacements. In the fixed palette case with a dense initial colour, [Steiner perturbation (1)](steiner-perturbation.md) uses three fewer random tests.

## 2. A deterministic family and its intersections

Let $M$ be the size of the family. We need
$$
 \begin{split}
       M&\asymp n^{t+1},\\
       \#\{G:G\cap F\ne\varnothing\}&=O(n),\\
       \#\{G:|G\cap F|>b\}&=O(1) \qquad\text{for each } F,
                 \qquad b/k<t/(t+1).                             \tag{2}
 \end{split}
$$
Intersection of targets counts **common blocks**, not common points. Use [Steiner perturbation §§2–5](steiner-perturbation.md) with $D$ the whole host. Alternatively use all pairs from §8.1 there with $u=1$, and the same deterministic grouping. The anchor in the link is $A$, the partner blocks pass through $v\in A$ and the connector blocks pass through $x$ or $y$ in $A$. At fixed $U,A,v,x,y$ no block other than $A$ occurs in two groups. This gives the first two bounds as in that proof. The upper bound on $M$ follows by summing block loads.

For the third bound take $b=\lfloor(k-1)/2\rfloor$. With $g$ partners in an output there are $k-1-g$ connectors. Each prefix starts on the $x$ side and alternates, so at most $(k-1-g+g)/2$ use $x$, and no more use $y$. Also $2g\le k-1$. Thus each of the three stars contains at most $b$ non-anchor blocks in the output.

If $F$ shares more than $b$ blocks with $G$, either it contains the anchor of $G$ and at least one more of its blocks, or two shared blocks meet that anchor at different link points. In the former case the anchor is given. In the latter the two points determine the anchor in the link. All choices of the two blocks, common $(t-2)$-set, points and anchor data are bounded in terms of the fixed parameters. A shared non-anchor block then specifies the group. This proves (2). There is no assumption that the anchors, or the common sets, agree.

## 3. Counts, resilience and Poisson approximation

Write $X$ for the number of successes within any family satisfying (2) and $\lambda=M\beta$. At overlap $a\ge1$ the joint probability is
$$
                   w^{2k-a}c^{1-2k+a}
                          \le \beta^{2-a/k}.                      \tag{3}
$$
The inequality uses $a\le k$. Disjoint tests are independent. If $\mu\to\infty$, the relative variance is
$$
              O\left(\frac{1}{n^t\beta^{b/k}}+\frac1\mu\right)=o(1).
$$
Hence $X=(1+o(1))\lambda$ with high probability. Under the same hypothesis the lower bound $\Omega(\mu)$ persists after any sufficiently small constant times
$$
               \min\{\mu,n^t\beta^{b/k}\}                         \tag{4}
$$
block changes, and there is a packing of that order with disjoint block sets. Indeed use [Steiner perturbation §7](steiner-perturbation.md) with expected count $\lambda$, $L=\max(1,n\beta^{1-b/k})$ and $h=\lceil L\rceil$. The expected number of intersecting ordered pairs of successes is $O(\lambda L)$ by (2)–(3). The proof of the capped optimum and its variance uses just this bound, one independent coordinate per block, and $\lambda/L\to\infty$.

For $\mu=O(1)$, the total expected number of **distinct** successful intersecting pairs is
$$
      O(M n\beta^{2-b/k}+M\beta^{1+1/k})
        =O\big(\lambda(n\beta^{1-b/k}+\beta^{1/k})\big)=o(1)
$$
by the strict inequality in (2). Here is a direct proof that the law has total variation distance $o(1)$ from Poisson of mean $\lambda$. Write $I_F$ for one success indicator, $X_F$ for the count outside the closed neighbourhood of $F$ in the intersection graph, and $g(z)=\mathbb E z^X$, $0\le z\le1$. In $g'(z)=\sum_F\mathbb E I_F z^{X-1}$, with the term taken as zero when $I_F=0$, replacing the exponent by $X_F$ costs at most the just estimated intersecting sum. By independence the result is $\sum_F\beta\mathbb E z^{X_F}$. Replacing $X_F$ by $X$ costs at most $O(M n\beta^2)=o(1)$. Thus $g'-\lambda g=o(1)$ uniformly, and $g(1)=1$ gives $g(z)=\exp(\lambda(z-1))+o(1)$. Both laws are tight by bounded means. Along a convergent subsequence of the means every pointwise subsequential limit of the masses therefore has the Poisson generating function, so has those same masses by uniqueness of power series. Truncating at a fixed large integer gives the total variation assertion. This argument concerns the specified family only.

## 4. All four-block targets in a link, and covered five-block targets

Write $s=r-t+2$. In a linear $s$-uniform link, at four blocks the span bound $4s-5$ requires at least five repetitions, where a point of degree $d$ contributes $d-1$. There are at most six intersecting pairs. A point of degree at least three uses at least one more pair than its repetition contribution. Thus the possibilities are exactly the following.

* Five intersecting pairs, no triple intersection. There are two loose triangles.
* Six intersecting pairs, one triple intersection. The other block meets the three concurrent ones at different points. This is a sail and has three loose triangles.
* Six intersecting pairs at six distinct points. This has four loose triangles. At $s=3$ this is a Pasch configuration.

All are covered, and the link intersection of all four blocks is empty. If a family of four original blocks has at least $t-2$ common points, choosing any such $U$ therefore identifies exactly their common intersection. In one link let $j(A,B)$ count loose triangles on the angle $A,B$, and let $S,P$ count the second and third types. The number of all four-block targets there is
$$
                   \sum_{\{A,B\}}\binom{j(A,B)}2 - 2S-5P.           \tag{5}
$$
Indeed two distinct loose triangles on a common angle give such a target. Every pair of loose triangles in a four-set shares exactly one angle. The weights of the three types are consequently $1,3,6$.

In a full link of order $m=n-t+2$ one has $j=(s-1)^2$ at each angle, $m\binom{(m-1)/(s-1)}2$ angles, and
$$
                     S=\frac{m(m-1)}{s(s-1)}(m-s)\binom s3 .
$$
Choose the transverse block, a point outside it and three different points on that block. The three joining blocks are uniquely determined and the sail recovers these choices. Substitution at $s=3,t=2$ proves (1).

For either $k=4$ or covered $k=5$, a specified original block belongs to $O(n)$ such targets. Choose $U$ inside it and a loose triangle through the link block. This costs $O(n)$ since one incident block can be chosen in $O(n)$ ways and two points determine the third. The remaining block at four meets the old union in at least two points. At five at least one of the remaining blocks meets that triangle union in at least two points. Otherwise the two additions cost at least $2s-3$ new points on top of $3s-3$, exceeding $5s-7$. The last block also meets the preceding union in at least two points by coverage. Each addition thus costs only a bounded choice. These sets are connected in the link.

For either size, any $k-1$ prescribed blocks leave only boundedly many completions by the same last-block observation. Thus (2) holds for the **whole** indicated family with $b=k-2$, since $3/5<2/3$. Its lower bound follows from §2. This proves §1.3. We do not extend the five-block assertion to uncovered sets. A Pasch and a new block meeting it in just one point can already have span eight at $s=3$.


## 5. Upper examples for all parameters in the nearly complete class

We give the local calculation for random greedy packings, including the joint probability needed here. For background on the final size of random greedy matchings see [Bennett and Bohman](https://arxiv.org/abs/1210.3581). We use a slowly growing cutoff and need no estimate at the end of the process.

Let $\mathcal H$ have vertices the $t$-sets, with one edge for the collection of $t$-sets in each $r$-set. It is $a=\binom rt$ uniform, $D=\binom{n-t}{r-t}$ regular, and has maximum codegree $O(D/n)$ at distinct vertices. A matching is a partial design. We claim there is a distribution on matchings for which uniformly over all prescribed matchings $F$ of size $j$ with $1\le j\le 2k$,
$$
                     \Pr(F\text{ is selected})=(1+o(1))D^{-j}.     \tag{6}
$$
This is only a bounded-size assertion. It is not a spread bound for arbitrary sizes, or a full design construction.

Fix a constant $L>0$. Give all edges independent uniform clocks in $[0,D]$, accept greedily in increasing order when all vertices are free, and stop at time $L$. For $n$ sufficiently large the candidates are present independently with probability $L/D$ and have independent uniform arrival times in $[0,L]$. Condition on the $j$ given edges being candidates with specified arrival times $z_1,\ldots,z_j$, and explore from the $aj$ distinct vertices in them, setting the $j$ given edges aside.

For any fixed depth, in the limit the explored ordinary candidates form independent rooted trees, one at each initial vertex. At a vertex there are Poisson$(L)$ child edges, of independent uniform times in $[0,L]$, each bringing $a-1$ new vertices. Here are details for uniformity in $F$. Stop the exploration temporarily at a fixed size $B$. Exposing the candidate status of all edges at a processed vertex leaves every unexposed edge independent. The next vertex has $D-O_B(D/n+1)$ unexposed edges, by the pair codegree bound, and edges through any other already known vertex cost only $O_B(D/n+1)$ choices. The probability of seeing a new candidate among these exceptional choices is $O_{B,L}(1/n+1/D)$. Two fresh child edges at one vertex colliding elsewhere have expected pair count $O(D\cdot a(D/n)(L/D)^2)=O_L(1/n)$. Thus, except for vanishing probability, all births before the stop are fresh, with counts converging to the claimed independent Poisson laws by the binomial formula at each of the bounded number of steps. For fixed depth the expected size is bounded by the initial size times a finite sum of powers of $aL$, by counting simple candidate paths. We may send $B$ to infinity. These estimates depend only on $j,a,L$ and the depth.

For the greedy outcome one may let the depth increase **after** taking the size limit. Influence from beyond depth $h$ requires a strictly decreasing path of $h$ different ordinary candidates starting at the initial vertices, unless the finite exploration has already collided. The expected number of these paths is at most $aj(a L)^h/h!$. This follows by the candidate probabilities and the uniform order of distinct times. In a collision-free exploration no decreasing path from one prescribed edge meets a different prescribed edge. A path reaching another prescribed edge beyond the explored part already has the required ordinary prefix. Thus the given edge tests converge jointly to those on disjoint trees. The same factorial estimate justifies the infinite-tree test.

Let $x(z)$ be the chance a root vertex is still free at $z$ without its parent edge. A child arriving at $y$ can take that vertex if the vertex is still free and the other $a-1$ child vertices are all free in their descent trees. For the root to remain free none of these potential acquisitions may occur. The latter tests use disjoint trees, so summing the Poisson formula gives
$$
          x(z)=\exp\left(-\int_0^z x(y)^{a-1}\,dy\right),
       \qquad x(z)=(1+(a-1)z)^{-1/(a-1)} .
$$
In particular $x'=-x^a$. The conditional joint success tends to $\prod_i x(z_i)^a$ for distinct prescribed times, uniformly over the prescribed matching. Integrating over the clocks, the probability of selecting $F$ is
$$
             D^{-j}\left(\left(\int_0^L x(z)^a\,dz\right)^j+o_L(1)\right)
                   =D^{-j}\big((1-x(L))^j+o_L(1)\big).
$$
Here $o_L(1)$ tends to zero as $n$ increases at fixed $L$. Choose integer cutoffs tending to infinity sufficiently slowly that the errors at each cutoff are at most its reciprocal for all $1\le j\le 2k$, with $D$ larger than the cutoff. This proves (6).

At $j=1$ the expected uncovered fraction tends to zero, since an auxiliary vertex has $D$ incident edges and their acceptance events are disjoint. The expected number of **all** targets is at most
$$
                      O(n^{kR+t+1}D^{-k})=O(n^{t+1})
$$
by counting their possible supports and applying (6) at $j=k$ to compatible choices. By Markov there is a deterministic sequence with vanishing uncovered fraction and this same upper order. No deletion assumption about dense small subsystems is needed. The same argument for all targets in a full Steiner triple system only needs the upper bound $(C/n)^k$ of [Steiner spread (1)](steiner-spread.md). Finally a fixed target succeeds with probability $\beta$, so Markov gives the vanishing assertion of §1.2. In particular the worst-host count order of §1.1 cannot be replaced by a uniformly diverging multiple.

## 6. Finite checks

[DATA] [check_steiner_palette.py](check_steiner_palette.py) checked 12 full or leave-deleted hosts at link sizes three, four and five. It tested 1,142,158 triangle starts in 33,239 four-sets and 194,456 covered five-sets. There were 4,680 uncovered five-sets outside the five-set assertion. The Fano tests enumerate 4,374 retention and two-colour assignments across the two sizes for the first two moments. The order-7, 9 and 15 triple systems gave $(P,M_4)=(7,35),(0,180),(105,525)$ respectively. In the binary $S(3,4,8)$ there are 280 four-sets with a common point and 721 without, all meeting the span bound. This illustrates why the universal four-set enumeration in §4 is stated only for targets in links when $t>2$. None of these tests verifies the limiting arguments.


## 7. All five-block targets in full links under random colouring

[PROOF, provisional hand proof] In §§7–8 take $w=1$. The palette size $c$ may be arbitrary. Work in a full design and count all targets having a common $(t-2)$-set. This counts every target when $t=2$. In each link call a block supported at a point if another block of the target contains that point.

Let $\mathcal A$ consist of the five-block targets in which every link block has at least two distinct supported points. Write $A=|\mathcal A|$. Let $\mathcal Q$ be the family of four-block targets of the **third** type of §4 over all links, $Q=|\mathcal Q|$. For each $F\in\mathcal Q$ let $d_F$ be the number of additional link blocks meeting its link support in exactly one point. Define
$$
      \Lambda=\frac{A}{c^4}
             +\frac1{c^3}\sum_{F\in\mathcal Q}
                       \big(1-(1-1/c)^{d_F}\big).                 \tag{7}
$$
Then the probability of **no** monochromatic five-block target in the stated class is
$$
                         \exp(-\Lambda)+o(1).                     \tag{8}
$$
When $\Lambda$ is bounded, the Poisson approximation applies to the number of successful members of $\mathcal A$ plus the number of monochromatic cores in $\mathcal Q$ having **at least one** successful attachment. Counting every attachment separately can give a different law.

### 7.1. Classification and degrees

Each link target at five has a loose triangle. Indeed on the five blocks replace every point of multiplicity $d\ge2$ by a star on the $d$ blocks containing it. These stars have disjoint edges by linearity and contribute at least seven edges in total. A triangle-free graph on five vertices has at most six edges, by summing the inequality $\deg u+\deg v\le5$ over edges and applying Cauchy. A graph triangle cannot use two edges in the same star, since the leaves already meet at its centre point and cannot be adjacent via another point. This proves the claim. In particular the common set $U$ is unique.

As in §4 a fourth block meets the loose triangle union in at least two points. These four are one of the three types in §4. If the last block meets their union in fewer than two points, their six possible repetitions and the required seven overall force the third type and a single meeting point. This is the unique block with fewer than two supported points. Conversely every such attachment to a member of $\mathcal Q$ gives a target. The support of the core has $4s-6$ points. At each of them all but $O_s(1)$ incident blocks meet it only there, so
$$
      d_F=(4s-6)(m-1)/(s-1)+O_s(1)\asymp n .
$$
Thus the full number of targets in these links is $A+\sum d_F$. The class $\mathcal A$ includes the covered targets, hence $A\asymp n^{t+1}$ by the lower bound and the construction from a triangle with two bounded choices.

Given $j\ge1$ prescribed original blocks, choose the link centre inside the first, at bounded cost. Upper bounds on the number of completions, suppressing fixed factors, are
$$
 \begin{array}{c|rrrr}
            &j=1&j=2&j=3&j=4\\ \hline
   \mathcal Q &n&n&1&1\\
   \mathcal A &n^2&n^2&n&1\\
   \text{all five}&n^2&n^2&n^2&n
 \end{array}                                                       \tag{9}
$$
For $\mathcal Q$ use §4. For $\mathcal A$, a block lying in a loose triangle costs $O(n)$ completions by starting there. If a given block is in no loose triangle of the set, it must be the last one in the preceding construction. Two blocks meeting it at different points can be chosen in $O(n^2)$ ways and must be disjoint, else there is a loose triangle. The other two of the four-block core each meet both disjoint ones by §4, costing bounded choices. From three specified blocks use connectivity to choose an adjacent new block in $O(n)$ ways. The last always has two prescribed points in the old union. This proves the middle row. For the last row, if a prescribed block is in the core there are $O(n)$ choices for the core and $O(n)$ for the attachment. For a prescribed attachment choose a block meeting it in $O(n)$ ways and then a core through that block. With four prescribed, at least three must be core blocks, forcing the core up to bounded choices.

### 7.2. The probability calculation

For any family of $h$-sets with mean monochromatic count $\lambda$, let $D_j$ bound the number of members containing $j$ given blocks. The variance is at most
$$
                \lambda\left(1+O_h\left(\sum_{1\le j<h}
                                      D_j c^{-(h-j)}\right)\right).   \tag{10}
$$
Indeed, once a first set is monochromatic, a second meeting it in exactly $j$ blocks has conditional success probability $c^{-(h-j)}$. This also bounds the sum of intersecting joint probabilities by the second term. If the sum inside the $O_h$ tends to zero and $\lambda$ is bounded, §3's generating function argument gives the Poisson approximation, since on intersections joint probabilities dominate the products of marginals.

It suffices by subsequences to treat $c/n\to\infty$, $c/n\to0$, and $c\asymp n$.

* For $c/n\to\infty$ use the last row of (9) in (10). The sum tends to zero. The actual mean for all five-sets is $(A+\sum d_F)/c^4=(1+o(1))\Lambda$. For bounded mean the expected number of pairs of successful distinct attachments at the same core is $O((n/c)\sum d_F/c^4)=o(1)$, so counting successful cores gives the same limiting law.
* For $c\asymp n$ the last row gives a bounded sum, sufficient for (8) when $\Lambda$ diverges, by Chebyshev and the inequality between the mean and $\Lambda$.
* For $c/n\to0$, consider first divergent $\Lambda$. If $c=o(n^{(t+1)/4})$, §3 already gives many covered five-sets. Otherwise pass to a subsequence with $c\gg n^{(t+1)/4}$, so $A/c^4=O(1)$. Now $Q/c^3\to\infty$ and the first row of (9) gives $n/c^3+n/c^2+1/c=o(1)$ in (10). The number of monochromatic cores concentrates. Each monochromatic core lacks a monochromatic attachment with conditional probability at most $\exp(-\Omega(n/c))$. Thus the expected number left without attachments is $o(Q/c^3)$, so Markov finishes this case.

Suppose finally that $\Lambda$ is bounded and $c=O(n)$. Then $c\gg n^{(t+1)/4}$ and $Q/c^3=O(1)$ by the uniform lower bound on $d_F$. In particular $c\gg n^{3/4}$. The first two rows of (9) satisfy
$$
      \sum_{1\le j<h} D_j c^{-(h-j)}=o(1)
$$
for their respective sizes $h=4,5$. In the second row the terms are $O(n^2/c^4+n^2/c^3+n/c^2+1/c)$.

Take any fixed factorial moment of the number of successes counted in (7). For tuples containing an intersecting pair first ignore the attachment tests. Place one intersecting pair first, smaller size first in that pair. The first member summed with its success probability costs $O(1)$. The second has a positive number of old blocks but is not entirely old, so it costs $o(1)$ by the displayed sum, choosing the old blocks within the first member. For each further member condition on all labels exposed in the preceding members. No old block costs the bounded mean, a nonempty proper overlap costs $o(1)$, and entirely old costs $O(1)$ choices. The pair position costs only a bounded factor. Thus all intersecting tuples cost $o(1)$. The same estimate allows one to ignore intersections and repeats when taking powers of the sum of individual probabilities. For distinct intersecting tuples the products of the monochromatic probabilities are bounded by the joint monochromatic probabilities, by conditioning on each connected component having one common label. Repeated entries in a product cost at most the maximum single probability times a bounded factor.

On tuples of disjoint block sets condition on each being monochromatic. Their labels are independent and uniform. For $c=o(n)$ every core has an attachment with probability $1-o(1)$ even after excluding all tuple blocks. For $c\asymp n$ the labels are distinct with probability $1-o(1)$, in which case tuple blocks cannot serve other cores. For any sublist of the cores the probability that none of them has a hit on the remaining blocks is
$$
             \prod_E(1-b_E/c)
                =\prod_{F\text{ in sublist}}(1-1/c)^{d_F}+o(1),
$$
where $b_E$ is the number of their attachment lists containing $E$ outside the tuple. Indeed $b_E$ is bounded and $\sum b_E=O(n)$. The logarithmic error is $O(n/c^2+1/c)$, allowing for the bounded number of discarded tuple blocks. Inclusion-exclusion over this fixed sublist size gives the required product estimate for all attachment successes. All errors are uniform in the disjoint tuple. The sum of the probabilities before attachment tests is bounded. Hence each fixed factorial moment differs from the corresponding power of $\Lambda$ by $o(1)$. Along a convergent subsequence of $\Lambda$ these moments give the Poisson law, for example by the alternating binomial inversion bounds for each fixed mass followed by taking the truncation order to infinity. Bounded means again give total variation convergence. This proves (8).

For a full Steiner triple system, $A\asymp n^3$ and $Q=P$, so (7) gives the random-colour threshold scale
$$
                            \max(n^{3/4},P^{1/3}).                 \tag{11}
$$
In the binary systems on the nonzero vectors of $\mathbb F_2^j$ with triples summing to zero, $P\asymp n^3$. Indeed any independent triple of vectors generates a Fano subsystem, each such subsystem is counted boundedly often and contains a Pasch spanning it. The threshold for **all** five-sets there is therefore of order $n$, while for covered five-sets it is $n^{3/4}$.


## 8. Six covered blocks and a host-dependent scale

[PROOF, provisional hand proof] Return to nearly complete partial designs. At six let $M_6$ count **all** anchored and covered targets. Then
$$
          n^{t+1}\ll M_6\ll n^{t+2}.
$$
With independent uniform colours and $w=1$, the random-colour threshold for this family in each host is $M_6^{1/5}$. More precisely, for $\lambda=M_6/c^5=O(1)$ the count has a Poisson approximation of mean $\lambda$ in total variation. When $\lambda\to\infty$ the count divided by $\lambda$ tends to one in probability.

Here is the completion estimate, with the link centre again chosen inside a given block:
$$
           (D_1,D_2,D_3,D_4,D_5)
                     \ \le\ O_{r,t}(n^2,n^2,n,n,1)              \tag{12}
$$
coordinatewise. For three given blocks, if a loose triangle contains both given and unknown blocks, it either supplies two unknown blocks for $O(n)$ choices or one for bounded choices. In the first case the last block is forced up to bounded choices by coverage. In the second case the two remaining blocks cost at most $O(n)$ together, since some triangle on one of them uses at least one known block. The same observation gives the four- and five-given bounds.

If no mixed triangle exists at three given blocks, the two triples of blocks are loose triangles by coverage. They meet in at least three points since each spans $3s-3$ and the six-set spans at most $6s-9$. Fix three meeting points from the known triangle. If two lie in one unknown block, that block is determined, leaving $O(n)$ ways to complete a triangle through it. Otherwise each point lies in a separate unknown block. Choose the meeting point of two such blocks in $O(n)$ ways. It is distinct from the fixed points in them by this case assumption, determining both blocks, after which there are bounded choices for the last. This proves the three-given bound. Starting with just one block, choose a triangle through it in $O(n)$ ways and apply that bound. The two-given estimate follows by ignoring one block.

Summing loads gives the stated upper bound on $M_6$. The lower bound is §2. At $c\gg M_6^{1/5}\gg n^{3/5}$ every term in (10) tends to zero, including $n^2/c^4$ and $n/c^2$. Thus the Poisson proof there applies. For the divergent-mean case the relative error terms in (10) are at most a constant times
$$
        \frac{n^2+n^2 c+n c^2+n c^3+c^4}{M_6} ,
$$
which tends to zero for $c\le M_6^{1/5}$ since $M_6\gg n^3$. Chebyshev proves concentration.

At $t=2,r=3$ the range of scales from $n^{3/5}$ to $n^{4/5}$ has both endpoints realized in nearly complete hosts. The lower-count examples come from §5. For the upper-count endpoint use the full binary systems of §7. Through each Pasch take a loose triangle sharing a chosen block and bringing two new blocks. There are $\Omega(n)$ such choices since angles through that block number $\Theta(n)$ and each has four completions, with only boundedly many triangles using a second specified block. The union is covered and spans at most $6+6-3=9$ points. Each output has bounded description multiplicity, giving $\Omega(n^4)$ covered six-sets. Thus the dependence on host counts is substantial. The assertion at six does not claim a Poisson approximation for all uncovered targets or for all mixed retention and colour parameters.


### Additional checks and refinement

[DATA] [check_steiner_palette.py](check_steiner_palette.py) checked the five-block split on six full hosts, including 133,680 supported outputs and 2,520 single-point attachments. It tested the six-block completion cases on 38,451 covered outputs, with 769,020 mixed three-block starts. This particular finite sample did not exercise the separate-triangle case. [Six-block ledger §§2,6](six-block-ledger.md) and its explicit systems of five triangles sharing three outer points test that case separately. [Six-block ledger §5](six-block-ledger.md) also extends the probability calculation to mixed retention and colour parameters using a merged count.

