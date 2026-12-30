# Both centre signs from a rectangle of an adjacent shadow

[PROOF, provisional hand proof for independent audit] This extends [adjacent centres](adjacent-centres.md) to one rectangle of arbitrarily small fixed positive area. The other orientation, in which the spectral hypothesis is on the input sign itself, was treated in [local centres](local-centres.md). The conclusion concerns six-edge reversals. It does not give a density gap or a solution of BES(7,4).

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$ and size $(1/2+o(1))n^2$, with $N=O(n^2)$ unordered four-edge sets on at most seven points. Use the shadows $F,G,H$ and signs $f,g,h$ on $XY,XZ,YZ$, and the matching $P_b:A_b\to B_b$ with inverse $T_b$ at $b\in Y$. The two quantities at output $Y$ are
$$
 K_\sigma=n^{-4}\sum_{p,t:g(p,t)=\sigma}
       \sum_{b,s:\ p\in A_b\cap A_s,\ t\in B_b\cap B_s}
                 G(T_b t,P_s p)G(T_s t,P_b p),\qquad \sigma=\pm1.
$$
For an array $L$ in entry scale write $B_L(k)=\sum_{j\le k}\sigma_j(L/n)^2$, always padding by zero. Suppose for some $\delta>0$ there is a rectangle $R\subset X\times Y$ of side sizes at least $\delta n$ such that
$$
             B_{1_R f}(k_n)=o(1)\qquad\text{for every }k_n=o(n). \tag{1}
$$
Call this property flatness. Equivalently, the normalized squared singular energy above $L\sqrt n$ tends to zero as first $n$ and then $L$ tend to infinity. We claim
$$
                         \liminf_n\min(K_+,K_-)>0 .               \tag{2}
$$
The same holds for a rectangle of $h$ by exchanging inputs. Consequently (1) on **one rectangle of any one sign** suffices for all six centre statistics, by combining with [local centres §1](local-centres.md). The hypothesis includes signed cut $O(n^{-1/2})$ on that rectangle by [short extensions §7](short-extensions.md) applied to the zero-padded matrix.

Assume $K_\sigma=o(1)$ on a subsequence for some fixed sign. We use the half-regime degrees, cut discrepancies and three angle flips of [half cap §7](half-cap.md), with the cap and equality comparison credited there to Wu–Peng. A failed angle has $o(n^3)$ total cost, whereas the number with both crossed pairs occupied, including repetitions, is $O(n^2)$. Recall the triangles
$$
       (a,s,t),(r,b,t),(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0,
                 \qquad \omega=(a,b,c).
$$
Their full root multiplicity satisfies $m/n\to0$ in triangle probability by [octahedron diamonds (6)](ramsey/octahedron-diamonds.md). A family of positive mass means $\Omega(n^3)$ triangles. Unless explicitly normalized, $o(n^3)$ and $o(n^4)$ exceptional sets have the original denominators.

## 2. Three distance functions

We first produce functions $x:X\to[0,1]$, $y:Y\to[0,1]$, $z:Z\to[0,1]$ with a common limiting distribution giving positive mass to every neighbourhood of zero. For some fixed $r_*>0$ the rectangle $\{x\le r_*\}\times\{y\le r_*\}$ is flat. On all but $o(n^2)$ edges $(i,b,t)$ we have
$$
     |x(i)-y(b)|\le z(t)+o(1),\qquad z(t)\le x(i)+y(b)+o(1).    \tag{3}
$$
All three triangle inequalities are intended. We will also use
$$
 |x(T_b t)-x(T_s t)|\le y(b)+y(s)+o(1)                         \tag{4}
$$
on all but $o(n^3)$ valid triples.

Here are the details. Apply [local centres §§2–4](local-centres.md) with $f$ in the role of the input, so the pivots are in $Z$. That geometric argument uses only cut and flips after the initial rank is specified. To preserve (1) at **every** sublinear rank, use the same geometric masks for all ranks. In detail the positive operator on masks averages supported transpositions with coefficient four. The potential $\sum_{j\ge0}8^{-j}A^j1_R$ and the slowly decreasing level thresholds in §3 there are chosen by convergence of the distribution, the flux bound and the step approximations, independently of rank. At each fixed continuity level its thresholded mask times $f$ is flat by polynomial approximation in the potential and the contraction of $\sqrt{B_L(k)}$ under supported transpositions. The final zero-one mask is approximated to arbitrary fixed $L^1$ accuracy by such fixed thresholds, so its product with $f$ is flat as well, by normalized Frobenius approximation. In particular there is no need to intersect uncountably many diagonal choices.

Use the two profile Hamming distances of that mask. The balls from §4 there give centres $i_*,b_*$, a fixed radius $r_*$ and flatness of the entire product of the balls. Choose $x(i),y(b)$ to be the distances from these centres. The centres can also be required to have positive lower ball densities at **every** fixed radius. Indeed the pair selection there has a fixed positive fraction of candidates, and at radii $1/j$ the exceptional fractions in the ball thickness property can be assigned summable budgets smaller in total than that fraction. Impose finitely many requirements increasing slowly. Formula (7) of that note gives (4), since at common symbols the distance between the two rows is the distance between the two labels up to a vanishing mean error. It gives the same comparison starting from two rows.

For clarity, at each $t$ choose an edge $(i_0,b_0,t)$ with $x(i_0)=o(1)$ and with the distance comparison valid to $o(1)$ against all but $o(n)$ members of that matching. This is possible off $o(n)$ symbols by cut on $G$ at any fixed small ball, the mean distance comparison and then a slow diagonal. Set $z(t)=y(b_0)$ there, arbitrarily elsewhere. On the other edges the label distance to $b_0$ equals $x(i)+o(1)$. The triangle inequality and reverse triangle inequality give (3).

Pass to limiting laws on the compact interval. On an edge sampled uniformly with $x(i)\le\epsilon$ for any fixed positive continuity radius, the $y$ and $z$ laws converge to their unrestricted laws by cut of $F,G$. They differ at most by $\epsilon+o(1)$ on these edges. Send $\epsilon$ down to obtain equality. Restrict instead to small $y$ and use $F,H$ to get equality with the $x$ law. Denote the common law by $\mu$. We do not require a metric on $Z$.

## 3. Scales and normalization

Choose a continuity radius $0<\tau_0<r_*/3$, let $\rho=\mu([0,\tau_0])>0$ and use the windows
$$
             C=\{x\le \tau_0\},\quad D=\{y\le \tau_0\},\quad U=\{z\le \tau_0\}.
$$
Their sizes are $\rho n+o(n)$. We give the error convention in detail to account for conditioning on very small sets. An error that can be made arbitrarily small by fixing a sufficiently small core radius $\lambda>0$ **before** sending $n$ to infinity will be called a window error. Below these errors are bounded in terms of $\rho$ and
$$
              \Delta=\mu([\tau_0-20\lambda,\tau_0+20\lambda])
$$
by quantities tending to zero with $\Delta$. Choose $\lambda<\tau_0/40$ at continuity radii for the relevant endpoints, perturbing it if necessary. Constants multiplying $o_n(1)$ can depend on all fixed sets, marginal bounds and thresholds, and need not be uniform in $\lambda$. Constants multiplying the window errors will not depend on these later choices. Write $X_j,Y_j,Z_j$ for the sets with respective distance at most $j\lambda$. For $b\in Y_1$ put $C_b=C\cap A_b$. Then
$$
        |C_b|=\rho n/2+o(n),\qquad
        P_b C_b\ \triangle\ (U\cap B_b)
          \subseteq\{\tau_0-2\lambda\le z\le \tau_0+2\lambda\}              \tag{5}
$$
apart from $o(n)$ exceptions per typical $b$. This follows from cut and (3), ignoring $o(n)$ labels. We always allow such deletions from diffuse marginals. The bound by the size of the **entire** annulus, for each good label, will be useful.

A sample on a part is called diffuse if its marginal atoms are $O(1/n)$ with an arbitrary fixed constant, and a diffuse pair has atoms $O(1/n^2)$. For all the local sampling arguments the exceptional cost of edges violating (3) is $o_n(1)$ by an unconditional diffuse edge law, or by one diffuse vertex and an independent uniform fresh vertex. Weighted conditioning will be specified. Window errors below are used only a fixed number of times in scalar comparisons. Where a selection must work at arbitrarily small fixed thresholds we give separate quantifiers.

## 4. Local partners at a prescribed tolerance

Here and in §5 the sampled rows $i$ are in $X_2$, the sampled symbols $c$ in $Z_3$, and sampled labels $b$ in $Y_1$. For any **fixed** $\gamma>0$ choose $\lambda$ sufficiently small depending only on $\gamma,\rho,\mu,\tau_0$. After deleting any prescribed small fixed fraction of each sampled part, every vector of full normalized norm at most one has only $O(\sqrt n)$ remaining partners at absolute full inner product at least $\gamma$ in each of these three families:
$$
              1_U g(i,\cdot),\qquad 1_C g(\cdot,c),\qquad
                                  1_U h(b,\cdot).                 \tag{6}
$$
For $1_C f(\cdot,b)$ there are $O(1)$ partners, at **any** fixed threshold with no further choice of $\lambda$, by Bessel on the flat rectangle after a singular truncation and removal of columns with large discarded norm.

To prove (6), first allow $i\in X_5$. Under an arbitrary data-dependent distribution $\pi$ on such rows with diffuse marginal and maximum conditional atom $u=o(1/\sqrt n)$, put $v(t)=\sum_i\pi(i)g(i,t)$. We have
$$
                \mathbb E\, n^{-1}\sum_{t\in U} v(t)^2
                              \le O(\Delta)+o_n(1) .              \tag{7}
$$
The constant here is absolute. Indeed repeat [diffuse rows §1](diffuse-rows.md) with the fresh label $j$ restricted to $D$ and denominator $n$. Symmetrizing independent draws $i,p$ gives
$$
       \mathbb E\,1_D(j)F(i,j)F(p,j)g(p,P_j i)\le O(u)+o_n(1)
$$
by the both-positive bound and the pair atoms. Expand $2F(p,j)=1+f(p,j)$. The $f$ term is $o_n(1)$ by the same proof as there on the flat rectangle $X_5\times D$. Explicitly its truncation at $L\sqrt n$ costs at most $uL\sqrt n$ by squaring the sum over labels at fixed symbol and using injectivity. Its discarded part costs at most a fixed marginal constant times the normalized Frobenius tail, and $L$ can tend to infinity after $n$. In the constant term replace $j\in D$ by $P_j i\in U$. Each row loses at most the annulus size by injectivity and (3), plus the exceptional edges paid in the marginal. Summing over the occupied symbols now gives the integral over $U$ of $(1+v)v/2$. The linear part is negligible by cut of $G$ and the diffuse marginal. This proves (7). The identical argument for $h$ exchanges $X,Y$ and uses the flat transpose.

For $c\in Z_3$, give a fresh uniform $j\in Y_1$ weight $\alpha_j=\sum_c\pi(c)H(j,c)$ and transport the law $\pi(c)H(j,c)/\alpha_j$ to rows $i=T_j c$. This is [diffuse rows §6](diffuse-rows.md) with a smaller set of fresh labels. The total weight is $1/2+o(1)$ by cut of $H$, and the weighted row marginal is diffuse by matching uniqueness. Outside $X_5$ the weight is negligible by (3). Discard $\alpha_j<\sqrt{u\sqrt n}$ and data losing over half their conditional mass to exceptional rows, then condition on the valid rows with the corresponding weight. The lost total weight is $o(1)$ and the new maximum atom is $o(1/\sqrt n)$. Apply (7), undo normalization and use Cauchy. Restrict the resulting $L^1$ bound on $U$ to $P_j C_j$, with $O(\Delta)+o(1)$ additional loss by (5), since the mean signs are bounded. The flip at $j$ yields
$$
      \mathbb E\, n^{-1}\sum_{p\in C} F(p,j)
        \left|\sum_c\pi(c)H(j,c)g(p,c)\right|
                           \le O(\sqrt\Delta)+o_n(1).
$$
The flip costs $o_n(1)$ by the diffuse marginal and the fresh label. Average $j$ inside the absolute value. The coefficient $\mathbb E_{j\in Y_1}F(p,j)H(j,c)$ equals $1/4+o_{L^1(p,c)}(1)$ by cut. Thus the squared integral of the column mean on $C$ is at most $O(\sqrt\Delta)+o_n(1)$.

Finally if the partner conclusion fails after any fixed deletion allowance, greedily remove disjoint sets of size $\omega(\sqrt n)$ each with a common signed projection at least $\gamma$ until their union has positive density, as in [diffuse rows §4](diffuse-rows.md). Choose sets proportional to size and sample uniformly within one set. This meets the atom and marginal requirements and has mean squared norm at least $\gamma^2$, impossible when $\Delta$ is sufficiently small. In particular the necessary smallness does not depend on the deletion allowance.


## 5. Conditional means on the windows

For any prescribed $\epsilon>0$, take $\lambda$ sufficiently small. Let the data include $b\in Y_1$. Sample $i\in X_2$ or $c\in Z_3$ with diffuse pair marginal $(b,i)$ or $(b,c)$ and maximum conditional atom $o(1)$ uniformly. On probability space $C_b$ take the corresponding vector $g(i,P_b\,\cdot)$ or $g(\cdot,c)$. Its conditional mean has squared norm at most
$$
                          L+\epsilon,\qquad L=15/32,             \tag{8}
$$
apart from a probability tending to zero. This holds for arbitrary fixed marginal constants. We detail how to retain this constant despite the restriction of the test domain.

First take the full window $J=U$ for rows, $J=C$ for symbols. Write $\theta$ for the conditional mean of the zero-one vectors on $J$ and use $\int$ with denominator $\rho n$ there. For any data-dependent subset $V\subseteq J$,
$$
  \mathbb E(\int_V\theta)^2\le 2\mathbb E\int_V\theta(1-\theta)+e,
  \qquad
  \mathbb E(\int_V(1-\theta))^2\le4\mathbb E\int_V\theta(1-\theta)+e,       \tag{9}
$$
where $e=O_\rho(\Delta)+o_n(1)$. For the first bound, activate a draw by matching it into $V$ at a fresh label. By (3) the contributing labels are in $\{y\le \tau_0+5\lambda\}$ of size at most $(\rho+\Delta)n+o(n)$, up to negligible weighted exceptions. Two independent draws at the same label have joint activation probability, averaged with denominator $n$ on labels, at least
$\rho^2(\int_V\theta)^2/(\rho+\Delta)$ up to negligible errors by Cauchy. Equal draws cost $o(1)$, as do both positive crosses by the pair atoms $o(1/n)$ and the quadratic bound. Either missed cross costs at most $\rho\int_V\theta(1-\theta)$ by dropping the activation of the other draw and summing the first draw's actual matches. This proves the first inequality.

For the second use the weighted flip of [flipped activation §1](ramsey/flipped-activation.md) at a fresh uniform $j\in Y_1$. For symbol samples let $\alpha_j$ be the mass active at $j$, let the new sample be the row $T_j c$ conditional on activity, and map $V\cap A_j$ by $P_j$ to the new test set. For row samples use the inverse construction. In either direction the weighted new marginal is diffuse and the active mean weight is $1/2+o(1)$. Trim weights below the square root of the original maximum atom and remove exceptional incidences as in §4. The new samples have distances at most $5\lambda$ and tests have distances at most $\tau_0+2\lambda$ by (3). Thus the first-bound calculation, with the **same denominator** $\rho n$, still applies since all fresh activations are within $\{y\le \tau_0+9\lambda\}$ except for negligible errors. In this calculation each test set comes from an injection at $j$, and contributions from failures of (3) on the test side have negligible integrated cost by the fresh choice of $j$.

More explicitly for symbol samples let $\phi_j$ be the new row law's occupation means, ignoring negligible trimming in weighted quantities. For each original coordinate $p$ set
$$
        B_p=\mathbb E_j \alpha_j F(p,j),\qquad
        A_p=\mathbb E_j \alpha_j F(p,j)\phi_j(P_j p).
$$
They equal $1/4,(1-\theta_p)/4$ respectively up to $o(1)$ in mean absolute error by the angle flip and the coefficient calculation in §4. The cost uses one diffuse sample, a fresh $j$ and the whole test window. The weighted mean of the left square for the new sample is at least $\mathbb E(\int_V A_p)^2/(1/2+o(1))$ up to vanishing error: apply Cauchy for each datum with denominator $\mathbb E_j\alpha_j$, which is $1/2+o(1)$ in mean absolute error by cut and diffuseness. The weighted right integral before the factor two is at most $\mathbb E\int_V(A_p-A_p^2/B_p)$ by concavity. Thus the respective coefficients are $1/8$ and $1/4$, giving the second inequality of (9). The same proof interchanges rows and symbols.

Put $v=2\theta-1$. Linearize the squares as in [partner rectangles §2](ramsey/partner-rectangles.md), with parameters $1/2,1/4$, optimizing the two sets separately. For $w=v_+$ and $u=(-v)_+$ this gives
$$
       \mathbb E\int (w+w^2)\le1/2+O_\rho(\Delta)+o(1),\qquad
       \mathbb E\int (1+u)(u-3/4)_+\le1/16+O_\rho(\Delta)+o(1).
$$
By cut and diffuseness $\mathbb E\int v=o(1)$. Use $u^2\le3u/4+(1+u)(u-3/4)_+/2$ and $w^2+3w/4\le7(w+w^2)/8$ to get
$$
                      \mathbb E\int v^2\le L+O_\rho(\Delta)+o(1).  \tag{10}
$$
This bound holds on conditioning the data on any event of probability bounded below, with the same window error. No bound depending on the reciprocal of that probability multiplies $\Delta$.

We justify the further restriction to $C_b$ as in [partner rectangles §3](ramsey/partner-rectangles.md). For row samples replace $P_b C_b$ by $U\cap B_b$ with window error by (5), using boundedness. For symbol samples use $C\cap A_b$. The corresponding mask sign $j_b$ on the window is $h(b,\cdot)$ or $f(\cdot,b)$ respectively. Partition each conditional sample law by successive splits at the mean of a unit projection of variance above a small fixed $\eta$, in the probability space of the window. As in [adjacent centres §2](adjacent-centres.md) this leaves at most $\eta$ probability of unfinished leaves, with every nonempty leaf of mass bounded below in terms of $\eta$. Marginals are unchanged and maximum atoms remain $o(1)$. For upper bounds on squared norms the refinement is allowed by Jensen.

On a finished leaf of mean squared norm at least $1/5$, all but $O(\eta)$ of independent draw pairs have window inner product at least $1/10$ by the covariance bound. By (6), up to a deletion of arbitrarily small probability, these pairs have $O(n^{3/2})$ possible values. For each pair, the product of the two vectors has window pairing of magnitude over $\eta$ with at most $O(\sqrt n)$ retained mask signs, again by §4. These invocations need only fixed thresholds, for instance $\rho/30$ and $\rho\eta/3$ with full denominators. Triple atoms are $o(n^{-2})$ by the diffuse pair marginal and conditional maximum atom. Thus the mask correction on the high leaves costs $O(\eta)+o(1)$ in mean after letting deletion allowances decrease. Use (10) on these leaves if of positive total mass. On lower leaves even twice the squared norm is at most $2/5+o(1)$. Since $|C_b|=\rho n/2+o(n)$ for typical $b$, these estimates give (8) in mean with any specified smaller tolerance by first fixing $\eta$ and then taking $\Delta$ small. Applying the same argument on any positive-probability contrary sequence of data events proves (8) in probability.

In particular, for two independent endpoints $i,c$ given such data with both marginal and atom hypotheses,
$$
      \left|\mathbb E_{p\in C_b}g(i,P_b p) g(p,c)\right|
                                    \le L+\epsilon                \tag{11}
$$
in the same sense, taking (8) with a smaller margin. Refine both laws independently until the covariance operators on $C_b$ are small. The errors in replacing their inner product by the centroid inner product have arbitrarily small mean square by first centring one factor and then the other. The refinements are fixed for each desired probability error and do not require a further choice of $\lambda$, since (8) works for every fixed marginal constant.

## 6. Supplying triangles near the centres

Use the following notation for any fixed positive-density row set $J\subseteq C$, with $z_p=P_b p$ on $A_b$:
$$
 \begin{split}
 d^J_{bs}&=\frac2{|J|}\sum_{p\in J\cap A_b} f(p,s)h(s,z_p),\\
 W_\omega(p)&=g(p,c)g(a,z_p),\qquad
 Q_J=\frac2{|J|}\sum_{p\in J\cap A_b} W_\omega(p).
 \end{split}
$$
Let $B^-=\{p\in A_b:W_\omega(p)=-1\}$. Use $J_{ij}$ for the four quadrants of $F(p,s),H(s,z_p)$ on $A_b$. For any fixed positive-density label subset $S\subseteq Y_1$ use **all** triangles with $b,s\in S$, and let $m_S$ be their multiplicity. On this family the following hold, with errors negligible in the original denominators:
1. $d^J_{bs}+d^J_{sb}=o_{L^1}(1)$ and the number of triangles with $r\in J$ at $b,s$ is $|J|(1+d^J_{bs})/8+o_{L^1}(n)$.
2. On $d^J_{bs}\ge-\eta_n$ for $\eta_n\downarrow0$, $m_S$ escapes each fixed constant in triangle probability, in the sense of negligible unconditional exceptional mass. On $m_S\ge l_n$ for any $l_n\to\infty$ we have $Q_J\ge(1+d^J_{bs})/2-o(1)$ in the same sense.
3. For some $\chi>0$ depending only on the limiting density of $J$, $|d^J_{bs}|\le1-\chi$ off $o(n^2)$ pairs in $S^2$. The constant is independent of the density of $S$.

Indeed (1) of this list is [strip supply (5)](strip-supply.md) in relative normalization. Its §3 proves the next assertion by [column masks](column-masks.md) and Bessel. The table for the bounded case may include **all** rows $r$ in the triangle family, as the agreement mask is tested on $J\cap A_b$ and depends only on the column at fixed $b$. For the growing case the Bessel test uses just $1_J f1_S$ and the whole list at the root, before selecting by $r$. In particular
$$
         |B^-\cap J\cap J_{10}|=|B^-\cap J|/2+o(n)              \tag{12}
$$
there, in triangle mean with the original denominator, since $J_{11}$ has negligible discrepancies by the two baselines of [centre split (3)](centre-split.md).

For the last assertion put $\zeta=\lim |J|/n>0$, taking subsequences as needed. If $d^J\ge1-\chi$ on positive pair mass there are positively many triangles there, almost all at growing $m_S$, hence $Q_J\ge1-\chi$ up to negligible errors. Keep just these occurrences at $m=o(n)$ uniformly, losing negligible mass. At each $a,b$ with at least $\alpha n$ retained occurrences, for small fixed $\alpha>0$, sample uniformly on those occurrences. The conditional law of $c$ has atoms $o(1)$ and its unconditional marginal is diffuse if those holes are chosen uniformly, since $b,s,c$ determine the triangle. Take
$$
                  V=\{p\in J\cap A_b:g(a,z_p)=+1\}.
$$
Its density is $\zeta/4+o(1)$ in mean over the retained holes by cut at fixed $b$ as $a$ varies. For $\theta(p)=\Pr(G(p,c)=1\mid a,b)$ we have $\mathbb E\int_V(1-\theta)\le\zeta\chi/4+o(1)$ with **full** denominator $n$, by the comparison. The first activation inequality with fresh labels in all of $Y$ gives
$$
           (\zeta(1-\chi)/4)^2
                  \le\mathbb E(\int_V\theta)^2+o(1)
                  \le 2\mathbb E\int_V\theta(1-\theta)+o(1)
                  \le\zeta\chi/2+o(1).
$$
This fails for $\chi=\zeta/32$. The other tail follows by skew, decreasing $\chi$ by a factor two. This uniformity will allow the label ball to be made much smaller than the row ball.


## 7. A switch between different windows

Select $I=\{x\le\lambda\}$ of limiting density $\iota>0$. Use $S=\{y\le\kappa\}$ for a fixed continuity radius $0<\kappa<\lambda/10$ to be chosen **after** $\lambda$. The following can be required for arbitrarily small fixed $\epsilon>0$. There is a family of positive mass with
$$
 \begin{gathered}
   b,s\in S,\quad r\in I,\quad a\in X_2,\quad t,c\in Z_3,\quad
   d^C_{bs}\ge-o(1),\qquad Q_C\ge1/2-o(1),\qquad m=o(n),\\
   f(p,s)=-h(s,z_p)=-\sigma g(p,t)
      \quad\text{for all but }\epsilon |C_b|\text{ of the rows in }
                                           C_b\cap B^- .          \tag{13}
 \end{gathered}
$$
In the last line the error is relative to $|C_b|$, even if the discrepancy set is small.

Use a slowly decreasing threshold $\eta_n$ so at least one order per unordered pair satisfies $d^C_{bs}\ge-\eta_n$ except for $o(n^2)$ pairs. The counts for $J=I$ and the strict bound of §6 show that there are at least
$$
                         \chi_I |I|\,|S|^2/32
$$
triangles with $r\in I$ on these orders for large $n$. Here $\chi_I$ is independent of $\kappa$. Use (3)–(4) to ensure the other endpoint restrictions. The full multiplicity cutoff and §6 for $C$ give the rest of the first line off negligible mass.

The baselines give the signs in (13) on $J_{10},J_{01}$, and negligible negative comparisons on $J_{11}$. To control $J_{00}$, write $b_{ij}^J=|J\cap J_{ij}\cap B^-|$ in counts. For both $J=I,C$ we have on the entire triangle law with $b,s\in S$
$$
           b_{10}^J-b_{01}^J
                 =1_{\{m_S\ge l_n\}}b_{00}^J+o_{L^1}(n)           \tag{14}
$$
for some slowly diverging $l_n$. Indeed on the upper part use (12). Choose $l_n$ slowly enough that on the lower part the full comparison is negligible in absolute triangle mean by [centre split (3a)](centre-split.md) applied to the restricted multiplicities. There the baselines exhaust all positive comparisons up to negligible error, on the full domain and thus on either window. On $J_{10},J_{01}$ the discrepancy counts on either window are half of the quadrant counts up to $o_{L^1}(n)$ by cut of $G$ at fixed $b,s$ as $t$ varies injectively. The two quadrant counts agree to that tolerance by the linear cut tests of [strip supply (5)](strip-supply.md).

Let $L_{ij}(J,J')$ sum $b_{ij}^{J'}$ over triangles with $r\in J$ and $b,s\in S$. By [opposite centres §2](opposite-centres.md) and [one flat side §5](one-flat-side.md), the $10$ tests with test row $p$ are paired with $01$ tests in the opposite order, preserving $W$ except for $o(n^4)$ errors. The new **central** row is $p$, and the new test row is $a$. Therefore
$$
  |L_{10}(J,J')-L_{01}(J',J)|
       \le |S|^2 n\cdot
            \#\{i: |x(i)-r_J|\le 3\kappa\}+o(n^4),               \tag{15}
$$
where $r_J$ is the radius of $J$. In fact $r$ and $a$ are matched at $t$ with labels $b,s$, so (4) gives the boundary bound. Each fixed $r,b,s$ determines at most one triangle and there are at most $n$ choices of $p$. This counts both directions by using the bijection outside its negligible error sets.

Add (14) for $(J,J')=(I,C),(C,I)$ with the indicated central restrictions. The two right sides are nonnegative apart from negligible error. By (15) their sum divided by $n^2 |S|^2$ can be made arbitrarily small by choosing $\kappa$ small at fixed $\lambda$, since **both** radii are continuity points. In particular make it small compared with $\epsilon\rho\iota\chi_I$. We can choose $l_n$ also slow enough that almost all the favourable occurrences retained above are on the upper part by §6. Markov and the supply bound now give (13). This use of two switches avoids requiring that the test window and the small central window agree, or that a single matching preserve either boundary exactly.

## 8. The anchored comparison and a common rank

We now fix a small error budget $\epsilon>0$. All choices of $\lambda$ required below are made before $\kappa$. To describe limiting inequalities we write $o_\epsilon(1)$ for a deterministic tolerance tending to zero with $\epsilon$, in addition to $o_n(1)$ for fixed choices. This can equivalently be read by taking successive subsequences at a sequence of fixed tolerances tending to zero. No lower bound uniform in $\epsilon$ is needed for the mass in (13).

Use (13), bin the comparisons with width at most $1/1000$, and retain a positive mass $\mathcal T$ with
$$
              q-1/1000\le Q_C\le q+1/1000,\qquad
                             1/2\le q\le1 .                       \tag{16}
$$
We can use overlapping intervals at the ends. Work with this family's **own** multiplicity $m_0$. For any subfamily with own multiplicity at most $Ak$ for fixed $A$ and $k=o(n)$, consider the comparison
$$
             Q_C(R)=\frac{2}{|C|}\sum_{p\in C_b}
                                      R(a,P_b p) g(p,c).
$$
Two instances of the anchor argument in [adjacent centres §3](adjacent-centres.md) give the following.
* The mass at $m_0=O(\sqrt n)$ is negligible.
* For every $k\to\infty$ with $k=o(n)$ and every fixed integer $J\ge1$, on such a subfamily with multiplicities at most $Ak$ the above comparison tends to zero in absolute triangle mean with original denominator for $R=g-D_l$, where $D_l$ is the singular head of $g$ of rank $l=\lfloor k/J\rfloor$.

Here are the changes in the anchor argument. At the second application the residual has full row norms at most one and at most $O_{\gamma,J}(n/k)$ rows pairing above any threshold $\gamma>0$ with any unit-ball test, by Bessel. The test vectors for the conditional Jensen step at $b,c$ are supported in $P_b C_b$. In full normalization a comparison of absolute value $\delta$ gives an inner product of absolute value at least $\delta\rho/3$. Thus a positive mass at fixed sign and size gives a positive chance of two independent row vectors with inner product at least $\delta^2\rho^2/20$ after restriction to this support. The test in the partner bound is the restricted vector of the first row. No smallness choice for $\Delta$ is needed here even when $\delta$ is arbitrarily small. For the first application use $k=\lceil\sqrt n\rceil,R=g$ and $\delta=0.49$. Intersect $P_b C_b$ with $U$ before the Jensen step, at a cost at most $O_\rho(\Delta)+o(1)$ in the comparison by (5), using **bounded signs**. Now use (6) at the single fixed threshold $0.49^2\rho^2/20$, decreasing $\Delta$ initially if necessary.

For both applications the trimming to minimum weighted degree $\alpha n$, with $\alpha>0$ fixed sufficiently small, and the density comparison (4) of adjacent centres are unchanged. Explicitly at $b,c$ draw two independent rows $a,i$ by the retained occurrence counts. Given $b,a$, the original $c$ atoms and the atoms of $i$ given $c$ are at most $Ak/(\alpha n)$. The inner product event above leaves $O(n/k)$ possible $i$ given $b,a$. Restrict $b,a$ to conditional event probability bounded below and drop posterior $i$ atoms below a sufficiently small fixed multiple of $k/n$. On the rest the joint posterior is bounded by a constant times the product of the posterior $i$ marginal and the **old** $c$ marginal. Hence under independent sampling there is positive probability of an edge from the original selected graph. Pair marginals remain diffuse by bounded conditioning and both maximum atoms tend to zero. Such an edge contradicts (11) since its full comparison in (16) exceeds $L+\epsilon$ for small $\epsilon$ and $2|C_b|/|C|=1+o(1)$ at typical $b$.

Let $M$ be a triangle-weighted median of $m_0$ in $\mathcal T$. Thus $\sqrt n=o(M)$ and $M=o(n)$. On the lower family $m_0\le M$ use the second application with $k=M$. As in [adjacent centres §4](adjacent-centres.md) select a separated $l=o(M)$ tending to infinity so that for $D_l$ in entry scale,
$$
      \sqrt l\,\sigma_{l+1}(g/n)=o(1),\qquad
                n^{-3}\sum_{\rm lower}|Q_C(g-D_l)|=o(1).          \tag{17}
$$
Indeed minimize $l\sigma_{l+1}^2$ over $l=\lfloor M/2^j\rfloor$ with $r'\le j<2r'$, taking $r'\to\infty$ slowly enough to retain all the comparison estimates and $4^{r'}=o(M)$. The sum of the minimized quantities over the candidates is bounded by summing disjoint dyadic intervals of squared singular values.


## 9. Identifying the same local energy on the two halves

Write $D'=D_l$, $J=gD'$ (entrywise) and define
$$
          E_X(i)=\frac1{|U|}\sum_{z'\in U}J(i,z'),\qquad
          E_Z(t)=\frac1{|C|}\sum_{p\in C}J(p,t).
$$
We use a single scalar $B\in[0,1]$, even though these windows need not cover the square. Up to errors bounded by $O_\rho(\sqrt\Delta)$ plus errors tending to zero in probability, we claim
$$
 \begin{split}
 \mathbb E_{p\in C_b}D'(a,P_b p)^2&=B,\\
 \mathbb E_{p\in C}(g-D')(p,t)^2&=1-B                             \tag{18}
 \end{split}
$$
for diffuse $(a,b)$ in $X_2\times Y_1$ and diffuse $t\in Z_3$. Pass to subsequences for convergence of the scalar. These estimates also hold in mean absolute error with the same window tolerance, since full row and column norms of $D'$ and the residual are bounded by one.

We prove the claim. On any rectangle one may replace $D'^2$ by $J$ under row or column averaging with vanishing mean absolute error, uniformly in the rectangle with original denominators. Test the residual $g-D'$ against the restriction of $D'$ with arbitrary row or column signs. The cost is at most $\sqrt l\,\sigma_{l+1}(g/n)$ by normalized nuclear and operator duality. In particular for the row and column averages of $J$ above we can replace by $D'^2$, and the corresponding residual square has mean one minus that average, up to vanishing $L^1$ error. This puts $E_X,E_Z$ in $[0,1]$ up to vanishing mean distance. The replacement also works at **each fixed label** for rectangles depending on that label.

As in [adjacent centres §4 (7)](adjacent-centres.md), $D'$ inherits the skew under matched transposition in mean square. Indeed at each label its sum with its transpose on the matched domain has rank at most $2l$. Pair the sum divided by its norm with the sign sum and the two residuals, using (17). The angle errors tend to zero in mean square for the signs. Hence $J$ is invariant there in mean absolute error by Cauchy. This uses full denominators.

For a typical actual edge $(i,j,t)$ with $j\in Y_6$ compare
$$
          \frac{2}{|C|}\sum_{p\in C_j}J(p,t),\qquad
          \frac{2}{|C|}\sum_{p\in C_j}J(i,P_j p).
$$
Their difference has vanishing mean absolute value over such edges by invariance. The first is $E_Z(t)+o_{L^1}(1)$ by cut of $F$, at fixed $t$ testing its column of $1_C J$, whose full normalized norm is at most one. For the second, replace $P_j C_j$ by $U\cap B_j$ at cost $O_\rho(\sqrt\Delta)+o(1)$ on typical labels, by (3), the annulus and the row norm of $J$. Then use cut of $H$ at fixed $i$ to get $E_X(i)$ up to that tolerance. Here for possibly unbounded tests the vanishing normalized operator norm follows from cut by truncating the two unit vectors first. Each pair $(j,t)$ or $(i,j)$ determines at most one edge.

All but $o(n^2)$ occupied pairs $(i,t)$ of $X_2\times Z_3$ have label $j\in Y_6$ by (3). Thus $|E_X(i)-E_Z(t)|\le O_\rho(\sqrt\Delta)+o(1)$ on almost all these occupied pairs. The same holds on the whole rectangle with twice the tolerance, by cut of $G$. For example, split the two bounded ranges into finitely many intervals of a sufficiently small fixed mesh and then send the mesh down. The estimates on the larger-error pairs use their **count**, so no reciprocal core densities multiply the window tolerance. Taking two independent vertices on one side and a common vertex on the other now shows that both functions are within $O_\rho(\sqrt\Delta)+o(1)$ in probability of a common scalar $B$, by choosing a typical reference and clipping to $[0,1]$. Equivalently one can use the median of $E_X$ on $X_2$. This proves the second line of (18). For the first use the rectangle replacement at $P_b C_b$ for fixed $b$, the same annulus bound on $J$, and cut of $H$ at fixed $a$. This proves the claim without requiring entrywise control of the singular head on any exceptional band.

## 10. Comparison of the two bounds

On the lower family discard $a,b$ with fewer than $\alpha n$ occurrences there, with $\alpha>0$ fixed sufficiently small to leave positive mass. With a uniform remaining triangle the conditional law of $c$ at $a,b$ has atoms at most $M/(\alpha n)=o(1)$ and $(b,c)$ is diffuse. Average (16) conditionally, replace the row factor using (17), and use Cauchy with (8) and the first line of (18). This yields
$$
              (q-1/1000)^2\le L B + o_\epsilon(1)+o_n(1).         \tag{19}
$$
We take $\lambda$ small enough that the errors of (18) tend to zero with $\epsilon$. Every threshold in §4 is fixed before $\lambda$, including those from (8) at the chosen tolerance.

On the upper family $m_0\ge M$ use a uniform triangle, then resample conditionally independently twice at the same root from the $\mathcal T$ list, writing $s,j$ for the labels and $t_s=P_s a,t_j=P_j a$. All three occurrences have the same marginal. On $C_b$ define
$$
     v(p)=-\mathbb E_s f(p,s)h(s,P_b p),\qquad
     u(p)=-\sigma\mathbb E_s f(p,s)g(p,t_s),\qquad d=\mathbb E_s d^C_{bs}.
$$
Extend $u$ by the same definition to $C$. Write $\int$ for the average on $C_b$ and $\beta=|C_b\cap B^-|/|C_b|$. As $\epsilon$ decreases and $n$ tends to infinity at each fixed tolerance, the following inequalities hold with errors tending to zero on a selection of typical roots:
$$
 \begin{gathered}
     d\ge-o(1),\qquad \beta\ge(1-q-1/1000)/2-o(1),\\
     \int v=-d+o(1),\qquad \int u=o(1),\qquad \int uv=o(1),
                      \qquad\int_{B^-}(2-u-v)=o(1),\\
                   \int u^2=\mathbb E_C u^2+o(1)\le1-B+o(1).    \tag{20}
 \end{gathered}
$$
For the first line use (13) and (16). The first and last claims on the middle line use the normalization of $d^C$ and (13) respectively. For the other two means test $g(\cdot,t_s)$ on $C$ against a bounded vector fixed by $b,s,j$, using $1_{A_b}$ and full denominators. The joint atoms of $b,s,j,t_s$ are $O(1/(n^3 M))$ by uniqueness at $b,s,t_s$. Use (6) at tolerance $\rho\epsilon/10$ with an arbitrarily small deletion allowance and use $\sqrt n=o(M)$. Thus the left sides in question tend to zero in the specified order. For the change from $C_b$ to $C$ test $1_C f(\cdot,b)$ against the product fixed by $a,s,j$ in the expansion of $u^2$. The same atom estimate holds for $a,s,j,b$, and now Bessel leaves only boundedly many partners after an arbitrarily small deletion. The constants for all deletions may be fixed after the list mass has been chosen.

Finally test $u$ against its defining mean on $C$. The part with $g(\cdot,t_s)$ replaced by $D'(\cdot,t_s)$ costs $o_n(1)$ in root mean. Indeed the restricted columns have probability norm at most $O_\rho(1)$ and lie in a space of dimension at most $l$. With $1_C f1_S$ truncated at $A\sqrt n$, the sum over labels of the squared projections of $u f_{\rm low}(\cdot,s)$ to that space in the window norm is at most $O_\rho(A^2 l)$. Thus the cost is $O_\rho(A\sqrt{l/M})$ plus the discarded tail cost, bounded by its normalized Frobenius norm times a fixed marginal constant by Cauchy. First send $n$ and then $A$ to infinity. The other part costs at most $\|u\|_{C}$ times the square root of the conditional average residual squared norm. By (18) and the diffuse symbol marginal this average is at most $1-B+O_\rho(\sqrt\Delta)+o_n(1)$ in probability. This proves (20).

To formalize the last limit take $\epsilon\downarrow0$, choosing $\lambda$ small at each step as above, and $\kappa$ afterwards by (15). For each fixed choice take the large-order limit along the selected subsequence, choosing roots with all mean errors small by Markov. Pass to limits of $q,B,d,\beta$ and the bounded Gram entries. Then (19) with $B\le1$ ensures $\beta>0$. In the limiting Gram matrix the three functions $1,v+d,u$ are orthogonal with squared norms at most $1,1,1-B$ and inner products with the discrepancy indicator equal to $\beta,\beta(1+d),\beta$. Hence $B<1$ and
$$
        \frac{(q-1/1000)^2}{15/32}\ \le\ B\
             \le\ \frac32-\frac1{2(q+1/1000)} .
$$
Here Bessel gives $\beta(2+1/(1-B))\le1$. The left bound exceeds the right by more than $1/40$ at $q=1/2$ and the difference is increasing up to one. This contradicts (16), proving (2).

The proof uses no positive density bound uniform in the small radii. Its order of choices relies on the unconditioned window bounds in §§4–5, the uniform-in-$S$ strict inequality of §6, and the per-label annulus bound in §9. The simultaneous fixed-label-pair problem would require further work. In particular the complemented count in [centre split (3)](centre-split.md) is balanced after summing eligible labels by a cut test. An arbitrary sign or graph weight on label pairs cannot simply be inserted into that argument.


## 11. Checks and a simultaneous version

[DATA] [check_codex_rectangle_centres.py](code/check_codex_rectangle_centres.py) checks the finite switch bound with explicit unmatched and wrong-sign errors in 108,081 cases. The tests include all 11,813 labelled partial squares through order three and 196 restricted cyclic systems. They check 34,863 edge distance inequalities, 540 annulus inclusions, 392 activation estimates and 2,000 numerical rank tests, including heads with entries larger than one in absolute value. They do not certify the limiting arguments.

[Continuation] [Simultaneous ranks](simultaneous-ranks.md) gives a single sublinear rank witnessing positive energy on every dense rectangle when a centre bit vanishes, and describes the dependence on two multiplicity cutoffs.

