# A matching on the sampled columns

[PROOF, provisional hand proof] This strengthens the short odd cycle test of [weighted shadow](weighted-shadow.md) in the zero-count case. In the small moment loss regime a single two-edge path is forbidden on the surviving columns. A construction attains a perfect matching.

## 1. Statement

Let $\mathcal H$ be a linear triple system on $n$ points. Let $S$ be its shadow, the symmetric zero-diagonal matrix of pairs lying in a block. Choose any probability measure $\pi$ on its points. Let $i,j,k$ denote independent samples from $\pi$ and let $x$ be an independent **uniform** point. Set
$$
 F_i(x)=S_{ix},\quad d_i=\mathbb E_x F_i(x),\quad r(x)=\mathbb E_i F_i(x),
 \quad (d,a,b)=\mathbb E_x (r,r^2,r^3).
$$
Suppose $d>0$ and there are no four distinct blocks on at most seven points. Put
$$
 P=\sum_i\pi_i^2d_i,\qquad
 \Gamma=\tfrac92d-6a-b+4P .
$$
Then $\Gamma\ge0$, and we can delete points of total $\pi$-mass at most
$$
                       200\,000\,000\,\sqrt\Gamma/d               \tag{1}
$$
so the shadow **induced on the remaining points** has maximum degree at most one. Edges completed by a deleted point still count in that shadow.

The constant is chosen for simplicity. In particular, if $d$ is bounded below and $\Gamma\to0$, a collection of two-edge paths whose vertex hitting probabilities are bounded by $C\pi$ for some fixed $C$ is impossible. More quantitatively, if a random path on three distinct vertices satisfies $\Pr[v\text{ is used}]\le C\pi_v$ for each $v$, then $\Gamma\ge d^2/(200\,000\,000 C)^2$ under zero count. The hypothesis speaks only about the shadow, allowing paths far too sparse for product sampling.

## 2. Passing from average to individual columns

At any active $x$ of column $i$, denote the third point of $ix$ by $x_i$. This is an involution on the column's active set. When an expression has a factor $F_i(x)$ one may extend $x_i$ arbitrarily off that set. All the quantities in [weighted shadow §1](weighted-shadow.md) agree with those above. Indeed a reciprocal success off the index diagonal would give four blocks or would test two loops, as shown there in §4. Write $c_{ij}=\mathbb E_x F_iF_j$. In particular
$$
       \mathbb E_{ij}|3c_{ij}-d_i-d_j|\le D=2\kappa+P\le\Gamma,
       \qquad
       \mathbb E_i|\mathbb E_x g(x)(F_i-r)|\le 2\sqrt{\Gamma/3}     \tag{2}
$$
for $|g|\le1$.

Let $\Lambda$ denote the probability measure of density two on the upper triangle $0\le s,t\le1,\ s+t\ge1$. For any $|\phi|\le1$ of Euclidean Lipschitz constant $K$, let
$$
 T_i=\mathbb E_x F_i(x)\phi(r(x),r(x_i)).
$$
We will use
$$
                 \mathbb E_i|T_i-d\Lambda(\phi)|
                              \le (60K+2)\sqrt\Gamma.             \tag{3}
$$
This concentration statement uses the three-column estimate, beyond the two-endpoint convergence alone.

For any subset $A$ of the indices tilt $\pi$ by the factor $1+1_A$ and normalize by its mean $Z$. Denote the tilted quantities by primes. For a fixed list of **three** indices compute the distinct-position statistic of [one-mark chains §1](one-mark-chains.md) on that list. It is nonnegative, even if indices coincide. Its average on three independent draws is exactly $\Gamma$, by marginalizing distinct sample positions. Thus $\Gamma'\le8\Gamma$. In particular the coupling loss $\delta'=d'-a'-2b'/3+P'$ is at most $16\Gamma/3$ by the decomposition of $\Gamma'$ in [weighted shadow §1](weighted-shadow.md).

The density difference $w_i=(1+1_A(i))/Z-1$ is centred and bounded by one in absolute value. Thus
$$
   \mathbb E_x(r'-r)^2=\mathbb E_{ij} w_i w_j
                  (c_{ij}-(d_i+d_j)/3)\le\Gamma/3.
$$
Using the tilted law for $i$ and uniform $x$, the two coordinates in $T_i$ can be replaced by $r'$ at mean cost at most $2K\sqrt{\Gamma/3}$ by the involution. Applying [triangle coupling (2)](triangle-coupling.md) to this tilted system gives
$$
        |\mathbb E_{\pi'} T_i-d'\Lambda(\phi)|
          \le 2K\sqrt{\Gamma/3}+(2+\sqrt3)K\sqrt{d'\delta'}
          \le 10K\sqrt\Gamma .
$$
Multiply by $Z\le2$ and subtract the untilted bound to get
$|\mathbb E_\pi 1_A(T_i-d_i\Lambda(\phi))|\le30K\sqrt\Gamma$.
Apply this to each sign of the difference, then use (2) with $g=1$. This proves (3). The argument up to this point also applies to a general partial matching system using the joint average of both orientations and the full success probability.

## 3. Predicting a neighbour from just one column

Use $\tau=10^{-6}$ and $\epsilon=1/256$. We can assume $\sqrt\Gamma\le\tau d$ since otherwise the deletion bound (1) is trivial. Write $s=r(x)$, $t=r(x_i)$, $J=1_{\{s\ge1/2\}}$ and set
$$
       \phi(s,t)=(s-t)_++(\epsilon-|s-t|)_+ .
$$
This function is bounded by one and is $2$-Lipschitz. As a function of $s-t$ it has slopes of absolute value at most one. Under $\Lambda$ the difference $s-t$ has density $1-|u|$ on $[-1,1]$ by slicing the triangle. Hence $\Lambda(\phi)\le1/6+4\epsilon^2$.

Keep columns $i$ for which the absolute test errors inside (2) for $g=1,s,sJ,J$ and inside (3) for this $\phi$ are each at most $\tau d$. The union bound costs at most $(8+122)\sqrt\Gamma/(\tau d)$, covered by (1).

Three scalar estimates follow from [triangle coupling (2)](triangle-coupling.md), since the degree-biased law $\nu$ of $s$ is within $\sqrt{6\delta/d}$ in $W_2$ of $2u\,du$, and $\delta\le\Gamma$.
$$
 \begin{split}
 \mathbb E_x sJ(2s-1)&\ge(5/12-5\tau)d,\\
 \mathbb E_x s^2&\le(2/3+3\tau)d,\\
 \mathbb E_x sJ&\ge (0.73+\tau)d .
 \end{split}                                                     \tag{4}
$$
The first two use the functions $(2u-1)_+$ and $u$ under the biased law. For the third, at most $6\delta/(0.01^2 d)\le 60000\tau^2$ of the reference mass $1-0.51^2$ above $0.51$ can move below $1/2$.

Suppose $i,j$ are retained and $S_{ij}=1$. At an active $x$ of column $i$,
$$
                     F_j(x)+F_j(x_i)\le1                         \tag{5}
$$
by the positive-cross obstruction of [weighted shadow §2](weighted-shadow.md). Define
$C_{ij}=\mathbb E_x sJ(1-F_i)(1-F_j)$.
Changing $x$ to $x_i$ in the term with $t$ and applying (5) gives
$$
 \begin{split}
  \mathbb E_x F_i F_j(s-t)
     &\ge 2\mathbb E_x s F_i F_j-\mathbb E_x sF_i\\
     &\ge 2\mathbb E_x sJ(F_i+F_j-1)+2 C_{ij}-\mathbb E_x sF_i\\
     &\ge (1/6-18\tau)d+2 C_{ij}.                               \tag{6}
 \end{split}
$$
In the last line the first expectation before doubling is at least $(5/12-7\tau)d$ by (4) and the two $sJ$ tests, and the final one is at most $(2/3+4\tau)d$ by the $s$ test.

On the other hand
$$
        \phi(s,t)-F_j(s-t)
                 \ge\epsilon\,1_{\{F_j\ne1_{\{s>t\}}\}},
$$
where $F_j$ on this line denotes the bit at $x$. This also covers ties. Thus the retained $\phi$ test and (6) imply
$$
       2C_{ij}+\epsilon\,\mathbb E_x F_i
                   1_{\{F_j\ne1_{\{s>t\}}\}}
                 \le (4\epsilon^2+19\tau)d.                      \tag{7}
$$
On the high half $J=1$ the following predictor depends on $i$ alone,
$$
                      G_i=1-F_i+F_i1_{\{s>t\}} .
$$
Its error on inactive $i$ is at most $2C_{ij}$ in whole-space units since then $s\ge1/2$ on the tested event. Consequently
$$
     \mathbb E_x J|F_j-G_i|
       \le (1+1/\epsilon)(4\epsilon^2+19\tau)d<0.021d.            \tag{8}
$$

## 4. Excluding two neighbours

If $i$ had two distinct retained neighbours $j,k$, the common predictor and the retained $J$ test would give
$$
          c_{jk}\ge \mathbb E_x JF_j-\mathbb E_x J|F_j-F_k|
                    \ge (0.73-0.042)d .
$$
But $Q(j,k)=0$ for distinct labels under zero count, irrespective of whether $jk$ is covered. By [weighted shadow (6)](weighted-shadow.md) and the retained degree tests,
$$
                   c_{jk}\le(d_j+d_k)/3\le(2+2\tau)d/3 .
$$
These are inconsistent. This proves (1).

The small moment loss hypothesis has not been deduced from positive density. In fact (1) permits the outcome that no columns need be kept. Its useful regime requires sufficiently small $\sqrt\Gamma/d$.

## 5. Sharpness with exponentially many vertices

For every $m\ge1$ construct $2m$ columns, partitioned into $m$ pairs. Use a copy of the state list below on each of two disjoint sides $X,Z$. First take only triples with one vertex on each side and one column. At the end add one triple per column pair, consisting of that pair and a fresh private point.

Write a state as $(s,v_1,\ldots,v_m)$ with independent signs and absolute values a permutation of $1,\ldots,m+1$. The columns are $i=(a,\sigma)$ with $1\le a\le m$ and $\sigma=\pm1$. Put $t_i=\sigma v_a$ and write $\bar i=(a,-\sigma)$. At this state the active set $B$ consists of $i$ with $s+t_i>0$. For every active $i$ prescribe the opposite active set $D_i$ by the following involution on the full state space,
$$
     s'=t_i,\qquad v_a'=\sigma s,\qquad v_b'=-v_b\quad(b\ne a).
                                                                    \tag{10}
$$
In other words, $D_i$ contains $i$, contains $\bar i$ precisely for $t_i>s$, and contains each $j$ from a different pair precisely for $t_i>t_j$. In the full permutation list the numbers of ports $(B,i,D)$ and $(D,i,B)$ agree since (10) is an involution preserving activity at $i$.

We may take a list of only
$$
      b_m=2^{m+1}\operatorname{lcm}_{d+e+g=m-1}
                           \frac{(m+1)!}{d!\,e!\,g!}
                                  =\exp(O(m))                     \tag{11}
$$
states with precisely the same relative port counts. Indeed use [extreme rectangles §5](extreme-rectangles.md) to choose the orders of the $m+1$ absolute values, indexed by $0,1,\ldots,m$, with zero representing $s$. For each fixed $a$, those orders give the exact uniform frequencies of the ordered positions of $0,a$ together with the partition of the remaining indices into the three intervening lists as **sets**. This follows from the prescribed set before zero and the single prefix arc at $a$ on its own side of zero. Take all $2^{m+1}$ sign assignments at each chosen order. These data determine $B,i,D_i$ since only comparisons to the two specified absolute values are used. Thus the port counts remain symmetric. The exponential estimate is proved there by bounding the least common multiple by $\operatorname{lcm}(1,\ldots,m+1)^4$.

Match each type $(B,i,D)$ on $X$ bijectively and arbitrarily to $(D,i,B)$ on $Z$. In particular the opposite active set at every port is exactly the prescribed one. For a state with $s>0$ the number of active columns is $m+|s|-1$, and with $s<0$ it is $m+1-|s|$. Thus the size of $D_i$ is the same function of $t_i$ in place of $s$. This function is strictly increasing on the signed ranks apart from the tie at $-1,1$. Distinct active columns from different pairs therefore have different opposite set sizes. For two active mates $i,\bar i$, one has $s>|t_i|$, so each opposite set misses the other mate. Their opposite sets are again different. Hence two ports at a vertex never lead to the same vertex and the triples are linear.

### All three pivot checks

At a common active vertex two nonmate columns have exactly one positive cross by the strict comparison of their $t$ values. Two mates have neither. Thus neither $X$ nor $Z$ gives a nonrepeated hit. At a putative column-$i$ hit, write $xz,x'z'$ for the two edges of label $i$, with $xz'$ of label $j$ and $x'z$ of label $k$. At $x$ the opposite set $D_j$ contains $i$, so $j$ is a nonmate and $t_j>t_i$. This forces the actual active set at $z'$ to have strictly larger size than at $z$. The same argument at $x'$ gives the reverse inequality. Therefore no column hit exists. This proof survives all choices of port bijections in the reduced list (11).

In a tripartite linear system four distinct blocks on at most seven points must give one of the tested hits. If one part contributes just one point the other two have four each. Otherwise two parts have size two, and the four positions between them constitute a full rectangle in which some third label repeats on a diagonal.

### The extra blocks

Now add the $m$ triples with private points. Two of them would already use six points, so no witness can include at least two of them. With exactly one added block $\{i,\bar i,p\}$ the other three edges use at least four points in $X\sqcup Z$ since they are distinct edges of a simple bipartite graph. Thus they use only the labels $i,\bar i$, and they form a three-edge path on those four points. Its successive labels must alternate. At an interior vertex the common active mates have an occupied opposite cross along this path, contrary to (10). This proves zero count on the whole ground set.

### Limiting profile

Give the $2m$ columns equal weight and all other points zero weight. The induced shadow on the support of $\pi$ is exactly a perfect matching. The ground set has $2b_m+3m$ points. At a uniform point of either state list, $r$ is distributed on $0,1/(2m),\ldots,1$ with equal weights except for double weight at $1/2$, by the uniform rank and sign of $s$. Hence $d\to1/2,\ a\to1/3,\ b\to1/4,\ P=d/(2m)$ and $\Gamma=O(1/m)$. Every independent subset of the column shadow omits at least half the $\pi$-mass. Thus one cannot replace the matching conclusion by independence after deletion of vanishing mass. The construction is thin in the entire ground set and gives no positive-density counterexample to BES.

[DATA] [Local construction and test](code/check_codex_matching_shadow.py) checked 131816 transversal entries, 1084468 pivot tests and 263632 mate checks at $m=1,\ldots,5$. The last example uses 23040 states per side, half the size of the full signed permutation list. The checker also tested all four-block choices for the first two systems after the additional blocks were inserted. These are finite checks only.

[Stronger bound](pinned-columns.md). The deletion cost improves to $O(\Gamma/d)$ by the joint size identity for a specified column. The improved order is sharp even under zero count. The smaller constants in (1) here can remain useful at intermediate errors.
