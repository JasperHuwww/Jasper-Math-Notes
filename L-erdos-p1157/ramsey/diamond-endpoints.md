# Both centre signs exclude extreme input biases

[PROOF, provisional hand proof] In the half regime of [centre split §1](../centre-split.md) assume only $N=o(n^3)$. Fix $\sigma=+1$ or $-1$. Use $K_\sigma$ at the output $Y$ throughout. This gives a subcubic strengthening of [diamond transfer §7](diamond-transfer.md). The argument uses the finite transposition in [arm symmetry §1](../arm-symmetry.md) also at missing centres, a moving neighbourhood test, and the six-cycle argument of [product columns §1](../product-columns.md). There is no assumption on a spectral rate.

## 1. Statement

Let $d^X_{ix}=(2/n)\sum_{b\in Y_i} f(x,b)g(x,P_b i)$ and put $a_{ix}=\mathrm{clip}_{[-1,1]}((d^X_{ix}-d^X_{xi})/2)$. This changes $d^X$ by $o(1)$ in mean absolute value, by [diamond transfer (5)](diamond-transfer.md). For every fixed $0<\epsilon<1$ put $T_X(\epsilon)=\Pr_{i,x}(|a_{ix}|\ge1-\epsilon)$. Then
$$
 \boxed{ \qquad
 \frac{2-\epsilon}{16}T_X(\epsilon)
     \le (108\epsilon)^{1/11}+\frac{16}{\epsilon}K_\sigma+o_\epsilon(1).
 \qquad }                                                       \tag{1}
$$
This applies also to $Z$ in place of $X$ without changing the output. Thus if $K_{\min}=\min(K_+,K_-)=o(1)$, both input tails tend to zero in the iterated limit. The result holds even when the smaller sign alternates with $n$. In particular by [diamond transfer (7)](diamond-transfer.md),
$$
              \limsup e_X,\ \limsup e_Z \ \le\ \frac12-2^{-65},
                   \qquad e_X=\mathbb E(d^X)^2.                   \tag{2}
$$
Indeed at $\epsilon=2^{-62}$ we have $(108\epsilon)^{1/11}<1/32$, so $\limsup T_X(\epsilon)\le1/3$. Use $a^2\le(1-\epsilon)|a|+\epsilon\,1_{|a|\ge1-\epsilon}$ and the mean absolute bound. The numerical gap in (2) is deliberately conservative.

For the occupied sign the Gram identity in [angle Gram §1](angle-gram.md) already combines with product columns to give qualitative exclusion, since its transitive comparison tests occupied centres only. This argument treats the two signs together and quantifies the exclusion. In particular it applies when the missing-centre probability alone vanishes. No conclusion that either probability vanishes is required for (1).

## 2. A profile on the neighbours of a centre

Write $Y_i=\{b:i\in A_b\}$, $G_t=\{x:G(x,t)=1\}$, $M_t x=b$ when $(x,b,t)$ is an edge. At $i,t$ with $g(i,t)=\sigma$ take arms
$$
            b\in R_{it}=\{b\in Y_i:t\in B_b\},\quad x_b=T_b t.
$$
Define $u_{ib}(x)=f(x,b)g(x,P_b i)$ whenever $b\in Y_i$. Use the following quantities at each arm, always with denominator $n$:
$$
\begin{aligned}
 z_{itb}&=\frac1n\sum_{c\in R_{it}}
                 1_{\{u_{ib}(x_c)\ne u_{ic}(x_b)\}},\\
 q_{itb}&=\frac1n\sum_{x\in G_t}
                 1_{\{u_{ib}(x)\ne-\sigma f(i,M_t x)\}} .
\end{aligned}
$$
We claim
$$
 \begin{split}
 \frac1{n^3}\sum_{\text{arms}} z_{itb}&\le 2K_\sigma+o(1),\\
 \left|q_{itb}-\frac{1+\sigma a_{i x_b}}4\right|
                                  &\le 2z_{itb}+r_{itb},
                  \qquad n^{-3}\sum_{\text{arms}}r_{itb}=o(1),
                  \quad r_{itb}\ge0.                             \tag{3}
 \end{split}
$$

The two $f$ factors in the transposition test are opposite by the angle flip at $t$, up to $o(n^4)$ errors after adjoining $i$. Thus a disagreement requires the two $g$ factors equal. Both positive has mass $K_\sigma$ by definition. Both negative has the same mass up to $o(1)$ because the two counts differ by the sum of the two single-cross discrepancies. The arms give injections into rows and symbols separately, so the cut estimate on $G$ applies at each $i,t$. This proves the first inequality.

For the second, expand the disagreement and use $f(i,M_t x)=2\,1_{\{M_t x\in R_{it}\}}-1$ on $G_t$. Exactly,
$$
 q_{itb}=\frac{|G_t|}{2n}
     -\frac{\sigma}{2n}\sum_{x\in G_t} u_{ib}(x)
     +\frac{\sigma}{n}\sum_{c\in R_{it}} u_{ib}(x_c).              \tag{4}
$$
The first term is $1/4+o(1)$ in arm mean. The second is $o(1)$ in absolute arm mean. Indeed the full column mean of $u_{ib}$ is negligible in absolute mean by cut discrepancy between the independent coordinates $b,P_b i$ (these recover $i$), and for fixed $i,b$ restriction to $G_t$ costs only the usual factor $1/2$ in mean over $t$. Use the transposition in the last sum at cost at most $2z_{itb}$. For fixed $i,x=x_b$, the remaining summand $1_{\{c\in Y_i\}}u_{ic}(x)$ is a bounded test independent of $t$. Removing the mask $H(c,t)$ costs a factor $1/2$ and $o(1)$ in absolute mean over $t$. This works on arms since $i,x,t$ recover $b$ uniquely. The last term is now $\sigma d^X_{ix}/4$ up to these errors. The same recovery bounds the cost of clipping and antisymmetrizing. This proves (3). It is important that the test in (4) is on $G_t$, even when the centre itself is missing.

## 3. From near extremes to a dense set of nearly identical products

Mark the ordered pairs $(i,x)$ with $\sigma a_{ix}\le-1+\epsilon$. Their density is $T_X(\epsilon)/2$ exactly. The number of arms with $x_b=x$ at $i$, summed over $t$ of the specified sign, divided by $n$, is
$$
 \frac1n\sum_{b\in Y_i\cap Y_x}1_{\{g(i,P_b x)=\sigma\}}
      =\frac{1-\sigma a_{ix}}8+o_{L^1(i,x)}(1).                   \tag{5}
$$
This is (5) of diamond transfer and the common-neighbour estimate. Thus marked arms have mass at least $(2-\epsilon)T_X(\epsilon)/16-o(1)$. Call one good if $q_{itb}\le\epsilon/2$. By (3), the mass lost is at most $16K_\sigma/\epsilon+o_\epsilon(1)$.

For two good arms $b,c$ at $i,t$, the columns $u_{ib},u_{ic}$ disagree on at most $\epsilon n$ positions of $G_t$, since they are tested against the same profile. In normalized Hamming distance $d_H$ on all $n$ coordinates,
$$
                  d_H(u_{ib},u_{ic})\le3\epsilon                  \tag{6}
$$
except for $o_\epsilon(n^4)$ quadruples. Indeed fix $i,b,c$ first and apply cut discrepancy in $t$ to the set of disagreements independent of $t$. No conditioning on good arms is needed in this estimate.

For each $i$ keep a single list of labels satisfying (6) against a common anchor. Here are details to avoid squaring the density. Choose $t$ uniformly at random, and choose one anchor uniformly among the good arms there if any. Retain the good arms within $3\epsilon$ of the anchor. When there are $k>0$ good arms, the expected number lost at the centre is the number of ordered exceptions divided by $k$. Their total over all centres is $o_\epsilon(n^3)$, either by splitting at $k=\eta n$ then sending $\eta$ to zero or by the square-root bound per centre. Hence one can choose one such list at each $i$, using an empty list where necessary, to get $D\subset E$ of density $\alpha=|D|/n^2$ satisfying
$$
 \alpha\ \ge\ (2-\epsilon)T_X(\epsilon)/16
                  -16K_\sigma/\epsilon-o_\epsilon(1),
 \qquad d_H(u_{ib},v_i)\le3\epsilon\quad ((i,b,P_b i)\in D),     \tag{7}
$$
where $v_i$ is the anchor column. These are actual edges at $i$, not the edges at the test symbol $t$.

## 4. A quantitative form of the six-cycle obstruction

For completeness suppose $D$ has density $\alpha$ with a common anchor $v_i$ to distance $r$ at each $i$. For $e=(i,b,z)$ write $\ell(e)=i$, $u_e(x)=f(x,b)g(x,z)$. Define
$$
     \xi(e,e')=u_e(\ell(e'))u_{e'}(\ell(e)),\qquad
                \xi_0(i,j)=v_i(j)v_j(i).
$$
Two edges sharing their $Y$ or $Z$ endpoint have $\xi=-1$ except for $o(n^3)$ ordered pairs including repetitions, by the flips at those endpoints. For an anchor vertex $y\in Y$ put $J_y=\{i:(i,y,z)\in D\}$ and $D_y=\{e\in D:\ell(e)\in J_y\}$. The following three counts suffice.

* The number of $(y,i,j)$ with $i,j\in J_y$ and $\xi_0(i,j)=+1$ is at most $2r\alpha n^3+o(n^3)$. Fixing the first edge at $y$, each disagreement coordinate is possible at most once as the second edge label. Charge both orders.
* The number of ordered pairs in $D^2$ with $\xi\ne\xi_0$ at their labels is at most $2r\alpha n^4$. Each disagreement coordinate now admits at most $n$ choices of edge. Consequently the number of $(y,e,e')$ with $e,e'\in D_y$ and $\xi(e,e')=+1$ is at most $4r\alpha n^5+o(n^5)$, using at most $n^2$ choices of edges for each exceptional triple of the preceding count and at most $n$ choices of $y$ for a comparison error.
* View $D_y$ as a simple bipartite graph on $Y,Z$. The number of ordered closed six-walks starting in $Y$ is at least $n^6 (|D_y|/n^2)^6$. Indeed it is the sum of sixth powers of the singular values of its adjacency array, and the largest is at least $|D_y|/n$ by the constant vectors. Also $\sum_y |D_y|=\sum_i\deg_D(i)^2\ge\alpha^2 n^3$. Thus there are at least $\alpha^{12}n^7$ walks summed over anchors.

On each six-walk, with edges in order $e_1,\ldots,e_6$, we have $\prod_{j<k}\xi(e_j,e_k)=1$. For each test label the product over all six edges pairs the two occurrences of every endpoint, and the self-test on that edge is positive. Since there are fifteen comparisons, some comparison is positive. The six adjacent pairs cost $o(n^7)$ walks in total: fix an exceptional ordered pair at a common endpoint, the anchor $y$ and the three remaining vertices. For each of the nine nonadjacent pairs the two edges and $y$ leave at most $n^2$ possibilities. This bookkeeping uses ordered positions, even for walks with repeated vertices. Hence
$$
                     \alpha^{12}\le36r\alpha+o(1).
$$
By subsequence selection $\alpha\le(36r)^{1/11}+o(1)$ for fixed $r$. Substituting $r=3\epsilon$ into (7) proves (1).

The argument leaves open the simultaneous feasibility of the diamond constraints when the biases are moderate, including when all bias second moments go to zero. A strict bound on these second moments is not a strict upper bound on the density of the partial square.

## 5. Checks

[DATA] [check_diamond_endpoints.py](check_diamond_endpoints.py) checked (4) and its full finite residual, the transposition-error comparison, the moving-mask discrepancy identity, common-domain counts and the six-walk bounds. There were 16,279 occupied-centre and 15,847 missing-centre arms, 146,408 ordered arm pairs, 96 anchor families and 1,149,957 anchored six-walks by matrix multiplication. The smaller cases also checked the fifteen signs on each of 36,043 walks by direct enumeration. The numerical choice in (2) was checked by rational arithmetic. The script tests the finite bookkeeping only.
