# A cubic improvement with three or more colours

[PROOF, provisional, priority independent review] Here $r$ is block size and $k$ is palette size. For an $r$-uniform linear hypergraph with $N>0$ four-edge targets on at most $4r-5$ points, let $M_k$ be the minimum monochromatic count and $g_k=1-k^3 M_k/N$. Thus $g_k$ is the improvement relative to independent uniform colours. See [uniformity gain](uniformity-gain.md) for two colours. We obtain a different power for $k\ge3$.

## 1. Statement

There is an absolute $c>0$ such that for every $k\ge3$ and every $r\ge3$,
$$
               M_k/N\le k^{-3-c/r^3}.                             \tag{1}
$$
In fact the same law gives the indicated probability bound for each target separately, including arbitrary nonnegative weighting by expectation. For every fixed $k\ge3$, the infimum of $g_k$ over the linear hosts with targets is $\Theta_k(r^{-3})$. The opposite bound follows from the uniform exact host in [palette converse](palette-converse.md), taking the order limit first. Only the construction is needed for (1).

## 2. A symmetric score with no odd projections

Give each vertex an independent fair sign $X$. Set $\theta=\arctan(1/\sqrt{r-1})$, and on each edge take
$$
     f(X_1,\ldots,X_r)=
       \frac{\cos(\theta\sum_i X_i)-(\cos\theta)^r}{2},\qquad
     h=\frac{\sin^2\theta\,(\cos\theta)^{r-2}}{2}
       =\frac{(1-1/r)^{(r-2)/2}}{2r}.
$$
We have $|f|\le1$. Expand the real part of $\prod_i(\cos\theta+iX_i\sin\theta)$. The one-point projection is zero and the projection on two or three named points is $-h\sum_{i<j} X_i X_j$ on those points. In particular $1/(4r)\le h\le1/(2r)$, using $\log(1-1/r)\ge-1/(r-1)$ for the lower bound.

Use one of three colours with conditional probabilities $(1+a_j f)/3$, $a=(1,-1/2,-1/2)$. The choices are independent on different edges given all vertex signs. The probabilities sum to one and all unconditional colour marginals are uniform.

For a target, any pair product of scores has mean zero by linearity. On three edges, after integrating their private points a nonzero product requires a loose triangle. In that case the product mean is $-h^3$. For the full set of four edges the product mean is $h^4$ times the number of simple four-cycles through the four edges, using different intersection points. Indeed each edge must select two of its shared points, and each point must be selected by an even number of edges. In the sail even its centre can be selected by at most two of the three incident edges under this parity requirement. The selected points therefore pair the edges in a simple 2-regular graph. The three types of [negative four §1](negative-four.md) give the following counts.

| Type | Loose triangles $u$ | Four-cycles $v$ |
|---|---:|---:|
| Expanded Pasch | 4 | 3 |
| Expanded split Pasch | 2 | 1 |
| Expanded sail | 3 | 0 |

Writing $p$ for the monochromatic probability, expansion gives
$$
                27p=1-\tfrac14 u h^3+\tfrac38 v h^4.             \tag{2}
$$
Here the two coefficients are the third and fourth moments of the three $a_j$. The split gives the largest value since $h\le1/6$. In particular $27p\le1-7h^3/16\le \exp(-1/(160r^3))$. Unlike a two-colour pair of opposite scores, this palette keeps a nonzero third moment. All calculations integrate only independent vertex signs and use the exact finite intersection types.

## 3. Multiplication and arbitrary palette sizes

For $3^d$ colours take the ordered vector of $d$ independent experiments. Conditional probabilities and vertex labels are independent across the experiments. The ratio to the independent benchmark on a particular target is at most $\exp(-\eta d)$ with $\eta=1/(160r^3)$. This includes $d=0$.

For arbitrary $k\ge3$ write $k=\sum_{i=0}^d b_i3^i$, with $b_i\in\{0,1,2\}$ and $b_d>0$. Partition the palette into $b_i$ groups of size $3^i$. Choose a group independently on each edge with probability equal to its size divided by $k$, then use the corresponding independent experiment within that group. A target must lie in just one group. Thus its probability divided by $k^{-3}$ is at most
$$
                \sum_i (b_i3^i/k)\exp(-\eta i).                  \tag{3}
$$
Under these weights write $I$ for the sampled exponent. Since $\Pr(d-I=j)\le2\cdot 3^{-j}$,
$$
       \mathbb E e^{\eta(d-I)}
           \le1+2\eta\sum_{j\ge1} j(e^\eta/3)^j\le e^{2\eta}
$$
using $e^\eta/3\le 3/8$. Thus for $d\ge4$ the bound in (3) is at most $e^{-\eta d/2}$. For $1\le d\le3$ the top group has probability at least $1/3$, giving at most $1-\eta d/6\le e^{-\eta d/6}$. Since $d\ge(\log k)/(2\log 3)$, (1) follows with $c=1/(1920\log 3)$.

## 4. Links

For a partial $S(t,r,n)$ consider targets with a common $(t-2)$-set $A$. At each possible core apply the construction of §2 on the link of block size $s=r-t+2$, using independent labels for different cores. Use as the score on a block the average of these scores over its $b=\binom r{t-2}$ cores. As in [negative four §5](negative-four.md), any pair product has zero expectation. In the triple and fourth products only a common index throughout can contribute. A loose triangle in a link has exactly that common core on the three original blocks, because the link triangle has no common point. All other triples contribute a nonpositive third product, and there is at most one common core for the whole target by its span. Hence on each anchored target (2) holds as an upper bound with $h$ replaced by $h_s/b$, where $h_s$ uses block size $s$. For every unanchored target the fourth term vanishes and the third term is nonpositive. This construction never raises the mean on any of the other targets. The group argument applies with $\eta=1/(160s^3 b^3)$ on the anchored targets.

For $t>2$ this concerns a particular construction. The optimal dependence on core size and the effect of unanchored sets are separate questions.
