# Two changes from an almost everywhere lower bound on conditional degrees

[PROOF, provisional, priority independent review] We prove a weighted bipartite obstruction first. Applied to [short triangles §2](../short-triangles.md), it allows the two axes to be prescribed, at the price of four one-sided degree hypotheses. The number $.372$ is a bound on conditional degrees. The general density bound in [cyclic rows](cyclic-rows.md) has different hypotheses.

## 1. A weighted obstruction

Let $F$ be any Boolean bipartite graph on probability spaces $X,Y$ with measures $\mu,\nu$. Write $N$ for neighborhoods. All spaces can be finite, splitting atoms if necessary. Put
$$
      d=93/250,\qquad m=1-d,\qquad \lambda=1-2d,\qquad
      L=\lambda m-d^2 .
$$
There is no sequence with the following properties.

* All but $o(1)$ mass of the rows and columns have degree at least $d-o(1)$.
* Except on $o(1)$ product mass of edges $e=(x,y)$, there are sets $S_e\subset X$, $T_e\subset Y$ of masses at least $d-o(1)$ for which
$$
    \int_{S_e\times T_e}F=o(1),\qquad
    \nu(N(x)\cap T_e)=o(1),\qquad \mu(N(y)\cap S_e)=o(1).          \tag{1}
$$

The sets may depend arbitrarily on the edge. All $o(1)$ conditions on good objects can be taken uniform by discarding a further $o(1)$ mass. Work on atomless extensions by adjoining uniform random seeds, and trim or enlarge each chosen set to measure exactly $d$. Enlarging by $o(1)$ preserves (1). When splitting atoms keep the original graph and use the same choices at all copies of an edge. No graph removal theorem is used.

## 2. A degree cap for every hole

Take **any** two sets $S,T$ of masses $d$ with $\int_{S\times T}F=o(1)$. Their rows and columns obey
$$
   F1_T\le\lambda(1-1_S)+o_{L^1}(1),\qquad
   F^*1_S\le\lambda(1-1_T)+o_{L^1}(1),                           \tag{2}
$$
where operators use probability normalization and the errors denote mean positive excess. This holds uniformly over the chosen holes of (1).

On $S$ the first bound is immediate. Outside it consider a row $s$ with $\nu(N(s)\cap T)>\lambda$. Apart from $o(1)$ mass of rows, its incident bad edges have total column mass $o(1)$. Thus choose $t\in N(s)\cap T$ of degree at least $d-o(1)$ with $\mu(N(t)\cap S)=o(1)$ and a good edge $(s,t)$. This uses the fixed positive $\lambda$. Write $S',T'$ for the sets attached to that edge. Both $S$ and $S'$ miss $N(t)$ up to $o(1)$, giving
$$
                 \mu(S\cap S')\ge 3d-1-o(1)>0 .
$$
In this intersection choose a row of degree at least $d-o(1)$ whose neighbors in $T\cup T'$ have mass $o(1)$. Hence $\nu(T\cup T')\le1-d+o(1)$. Since $s$ misses $T'$ up to $o(1)$, $\nu(N(s)\cap T)\le1-2d+o(1)$. Transpose to finish (2). All choices use only fixed lower bounds on the masses from which a point is selected.

In particular integrating (2) gives $d^2\le\lambda(1-d)+o(1)$. This elementary argument alone excludes fixed thresholds above $(3-\sqrt5)/2$ in $(1/3,1/2)$. We next exploit overlap at the same column.

## 3. Averaging at one column

Choose a column $y$ of degree $r\ge d-o(1)$ with all but $o(1)$ incident mass good. Let $D=N(y)$ and average $1_{S_e},1_{T_e}$ over $x$ chosen from the good part of $D$ with normalized measure, $e=(x,y)$. Call the two profiles $p(s),q(t)$, both of mean $d$, and set $A=\int p^2$, $B=\int q^2$. Then $\int_D p=o(1)$ by (1), so $1-r\ge d-o(1)$. By (2)
$$
      Fq\le\lambda(1-p)+o_{L^1}(1),\qquad
      W=F^*p\le\lambda(1-q)+o_{L^1}(1).
$$
For each $t$ let $l_t=\mu(N(t)\setminus D)$. The row $x$ used to define $q$ misses its own $T_e$ up to $o(1)$, whence
$$
    \mu(N(t)\cap D)\le r(1-q(t))+o_{L^1}(1),\qquad
    l_t\ge d-r+r q(t)-o_{L^1}(1).                               \tag{3}
$$
Indeed the mean of $1_{T_e}(t)F(x,t)$ over $x,t$ is $o(1)$. Also
$$
              \int q(t)(l_t-\lambda)_+\,d\nu(t)=o(1).             \tag{4}
$$
For a given $e$, $S_e$ has mass $d-o(1)$ outside $D$. For $t\in T_e$ we have $l_t\le 1-r-d+o(1)+\mu(N(t)\cap S_e)$. Integrate and use (1).

On $X\setminus D$ the integral of $Fq$ is at least $d^2-r(d-B)-o(1)$ by (3), and at most $\lambda(1-r-d)+o(1)$ by (2). Thus
$$
        B\le d-\lambda+L/r+o(1)\le b+o(1),\qquad b=\lambda^2/d.   \tag{5}
$$
Here $L>0$. Put $g=(\lambda(1-q)-W)_+$ and $G=\int g$. Then $0\le G\le L+o(1)$ since $\int W\ge d^2-o(1)$ and the negative part before clipping has mean $o(1)$. Comparing $\int qW=\int p Fq$ on the two sides gives
$$
                         \lambda(A-B)\le\int qg+o(1).              \tag{6}
$$

## 4. Controlling the covariance error

Pass to a subsequence along which $r,A,B,G$ and the law of $(q(t),l_t,W(t),g(t))$ converge. In this section use the limiting values. Then $r\ge d$, $1-r\ge d$, $l\ge d-r+r q$, and $q>0$ implies $l\le\lambda$ almost surely by (4). Put
$$
   V=A-\frac{d^2}{1-r}\ge0,\quad v=\frac{d}{m},\quad
   a=\frac{d^2}{m},\quad z=\lambda(1-\lambda/m).
$$
For each finite table center $p$ on $X\setminus D$ at its mean there. The variance integral on this set is $A-d^2/(1-r)+o(1)$ and the mean is $d/(1-r)+o(1)$. Cauchy against the centered indicator of $N(t)\setminus D$ gives in the limit
$$
 W\ge \frac{d}{1-r}\,l-\sqrt{V l(1-l/(1-r))}.
$$
The inequality passes to the limit by continuity, or by integrating the bounded positive excess. When $q>0$, $l\le\lambda<m/2$ and $1-r\le m$, so the last square root is at most $\sqrt{zV}$. Also $l\ge d q-(r-d)$. Thus, using $g=\lambda(1-q)-W$ almost surely,
$$
          (\lambda+a)q\le\lambda+v(r-d)+\sqrt{zV}-g.
$$
This holds also at $q=0$ since $g\le\lambda$. Multiply by $g$ and integrate. As $G\le L<\lambda/2$, the upper bound obtained using $\int g^2\ge G^2$ is increasing in $G$. By (5) and (6), with $c=\lambda(\lambda+a)$,
$$
        c(A-b)\le c(A-B)\le (\lambda-L)L+v(r-d)L+L\sqrt{zV}.
$$
But $A\ge a+v^2(r-d)+V$ by the tangent bound, and $cv^2>vL$. Completing the square now forces
$$
      c(a-b)\le(\lambda-L)L+\frac{z L^2}{4c}.
$$
The left side exceeds the right by
$1062923752743133/334845303351562500000>3\cdot10^{-6}$.
This proves the obstruction.

[DATA] [check_adjacent_holes.py](check_adjacent_holes.py) verifies the rational comparison and the auxiliary profile inequalities on 60 planted finite graphs at lower thresholds. At $d=1/3$ the graph consisting of three equal complete diagonal blocks satisfies the abstract hole requirements. For an edge in one block take the two other blocks in different parts for its hole. This does not realize a Latin counterexample.

## 5. Application with two specified axes

Use the two-axis laws $\mu,\nu$ and the shadows $F,G,H$ of [short triangles §2](../short-triangles.md). Keep their original notation $P_X,P_Y,P_{XY}$. Suppose each of the following four random quantities has mean shortfall below $.372$ tending to zero, meaning $\mathbb E(.372-U)_+=o(1)$ separately:
$$
 \nu F(x,\cdot),\qquad \mu F(\cdot,y),\qquad
 \mu G(\cdot,z),\qquad \nu H(\cdot,z).
$$
Here each displayed vertex is uniform and independent of the displayed law. No regularity is required of the third sampling law. Then
$$
                   \liminf(P_X+P_Y+P_{XY})>0.                    \tag{7}
$$
In fact, suppose all three tests tend to zero on a subsequence. Conditional on the original laws, for an occupied $(x,y)$ with actual output $z$ take $S_e=G(\cdot,z)^{-1}(1)$ and $T_e=H(\cdot,z)^{-1}(1)$. The expected masses of their contacts with $N(y),N(x)$, weighted by the base entry, are $P_X,P_Y$. Their rectangle mass under the same weight is at most $P_X+P_Y+P_{XY}$ by splitting at the two crosses. The first two degree conditions give the required row and column estimates after conditioning on typical laws. For the last two, integrate out the other law and its draw before using the degree estimate. At fixed $\mu,z$, the total base weight of that output is $\mu G(\cdot,z)/n\le1/n$ by the matching property. The same holds for $\nu,H$. This makes the total size shortfalls under the base weight $o(1)$. Choose the same two laws making the sum of all the nonnegative errors $o(1)$, and discard exceptional rows, columns and edges by Markov. This contradicts §1.

The proof needs only the base-weighted size condition for $S_e,T_e$. For instance a positive-mass restriction on the two laws suffices if all the shortfalls hold on that restriction with the last two tested under the actual base weight. Do not infer this for a restriction on dependent keys from the marginal uniformity alone.

Under the relevant projection hypotheses, (7) gives the undeleted short-word or binary alternative for the prescribed two axes by [short triangles §§3–4](../short-triangles.md) or [prism pages §3](prism-pages.md). These applications require the four tests on the corresponding laws. For a transfer to a smaller prepared table one must separately check preservation of those tests or robustness under the preparation. Density alone does not give the degree assumptions.

## 6. Uniform page keys, spectral input and robust preparation

Here is a version avoiding private keys and giving an actual transfer through all preparation deletions. Use either the four-entry rectangle pages on both specified axes or the three-entry tip pages on both. Write $a=4$ or $3$, respectively. On each axis take any family of at least $\tau n^{a-1}$ keys with at least $\tau n$ actual pages per key for fixed $\tau>0$. Such sizes are available at positive density by the rectangle count or the triangle removal argument in [prism pages §3](prism-pages.md). Take a uniform key in each family independently and use the distribution of the endpoint of a uniform page there as the random law. Assume the four mean shortfall bounds in §5 for these priors, at an independent uniform vertex in each test.

The unconditional endpoint measures are dominated by $C/n$ since any specified page has probability at most $\tau^{-2}n^{-a}$ and there are at most $n^{a-1}$ pages with a given endpoint. Thus the four replacements by independent vertices in §5 still work with constant losses. The proof of (7) holds without changing the selected families. No additional key trimming is needed.

A sufficient condition for all four tests, with $\liminf |T|/n^2\ge d$, follows from weighted fourth moments. On either specified axis let $J$ count ordered pairs of pages at equal key by their endpoints, using all keys. For either incident shadow matrix $A$ (rows on the specified axis), set $D_A=A-(|T|/n^2)\mathbf1$ and require
$$
      \frac{\|J\|_F^2}{n^{2a}}\cdot
                 \frac{\|D_A D_A^\top\|_F^2}{n^4}=o(1).          \tag{8}
$$
Indeed the mean square at a uniform column of the random endpoint law times $D_A$ is at most
$C\|J\|_F\|D_A D_A^\top\|_F/n^{a+2}$
by Cauchy. The endpoint-pair matrix is bounded entrywise by $CJ/n^{a+1}$, so takes the same Frobenius bound. In either case the first factor of (8) is at most the ordinary $K$ by [owner words §2](../owner-words.md) or [prism pages §2](prism-pages.md). No rate follows solely from qualitative cut convergence when that factor diverges.

Assume $K=o(n)$. Retain the successful records on the **original** table before preparing the smaller table required in [ladder lengths §7](ladder-lengths.md) or [three costs §5](three-costs.md). Each actual entry is used with mass $O_\tau(n^{-2})$ in each position, including the three owners:

* A page slot fixed to an entry leaves at most $n^{a-2}$ pages. In the rectangle choose the other row and column. For a tip page with its three free inputs a slot fixes two of them. Both page marginals have the original uniform-given-key rule.
* The base is dominated by constant times uniform on pairs. Each target pair has this bound as well. For two shifts the pair of changed letters uses independence. For a changed letter and the actual output, condition on the whole change on that axis, then the original letter on the other axis has point masses $O_\tau(1/n)$ and the output map is injective. For a single shift the unchanged pair comes directly from the base. Pair uniqueness controls every owner.

Consequently any sufficiently small fixed preparatory loss kills less than half the margin, by a union bound on the slots. Retain all other records unchanged, including their weights. The two absent crosses in a double success remain absent. In particular no post-deletion law comparison is necessary. For projection one can discard endpoint pairs with $J_{xs}>L K n^{a-1}$ at loss $O_\tau(1/L)$ per branch by $\|J\|_F^2\le K n^{2a}$. Each remaining pair then costs $O_{\tau,L}(K/n^2)$. The slot-count bounds $O_\tau(n^{-a-1})$ per ordered pair of pages and the endpoint and target marginal bounds give exactly the injectivity and projection inputs of [short triangles §§3–4](../short-triangles.md), [short triangle loads §4](../short-triangle-loads.md) or [prism pages §§3–4](prism-pages.md). The single and double proof lengths are $1+2a$ and $1+4a$.

Thus the rectangle hypothesis here gives the three-owner word conclusions in 1419 and the second row of [ladder lengths (7)](ladder-lengths.md). The tip hypothesis gives the first row there. If both hold, even on different chosen axis pairs and families, both conclusions coexist by the same finite naming argument. All thresholds on lengths and other hypotheses are unchanged. The bounds on *slot weights* also apply to the retained laws of 1423, directly from their fixed cutoffs.
