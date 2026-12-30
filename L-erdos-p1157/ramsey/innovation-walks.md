# Spectral growth from products of one-step prediction errors

[PROOF, provisional hand proof for independent audit] We combine the conditional prediction argument of [entropy powers §1](entropy-powers.md) with the selector in [weighted walk products §§1–3](../weighted-walk-products.md). A positive generating function uses the swap error only at degree one. The result gives powers of the effective order for every fixed positive spectral moment. It permits arbitrary dense restrictions on the transitions. The argument does not give a polynomial number of singular values above a fixed threshold.

## 1. Statement

In the half regime of [half cap §7](../half-cap.md), take a partial Latin square on $X,Y,Z$ of common order $n$, with $(1/2+o(1))n^2$ entries and $N=o(n^3)$ four-entry sets on at most seven points. Put
$$
     R=1+N/n^2,\qquad v=n/R,\qquad m=\lfloor\log v\rfloor .
$$
Thus $v\to\infty$ with no rate. Write $F,G,H$ for the $XY,XZ,YZ$ shadows, $g=2G-1$, $P_j x$ for the symbol at $(x,j)$ and $T_j$ for the inverse of $P_j$. All means use uniform full denominators. In particular Hilbert spaces use probability norms. Undefined terms are zero.

Let $D(j,e)$ be any directed binary selector with $\mathbb E DK_3=o(1)$ as in [synchronized support (1)](../synchronized-support.md). Allow any weights $0\le B(x,a,j)\le F(x,j)F(a,j)$ with
$$
                     \mathbb E_{x,a,j,e} B(x,a,j)D(j,e)\ge\delta>0.        \tag{1}
$$
From $Z^2$ to $X^2$ use the matrices
$$
    (U_j w)(x,a)=B(x,a,j)w(P_jx,P_j a),\qquad
                  L_{B,h}=\mathbb E_j U_j^{\otimes h}.
$$
Each has operator norm at most one by partial injectivity. Take $h=2$ in general, or $h=1$ when $D=1_J\otimes1_I$ is a rectangle and $B$ vanishes outside $j\in J$. Write $p_h(b)=\#\{i:\sigma_i(L_{B,h})>b\}$.

There exist $c>0$, $C>0$ and $0<t_0<1$ depending only on $\delta$ such that, for all large orders, simultaneously for $C\le s\le t_0m$,
$$
       \boxed{\quad p_h(\exp(-2h s))\ \ge\
                          \exp\big(c s\log(m/s)\big).\quad}              \tag{2}
$$
In particular for each fixed $p>0$, some $c_p=c(p,\delta)>0$ satisfies
$$
                 \sum_i\sigma_i(L_{B,h})^p\ \ge\ v^{c_p}.                \tag{3}
$$
For the unmarked choice $B=1_J(j)F(x,j)F(a,j)$ this is precisely $L_J^{(2h)}$ of weighted walk products. Its density condition follows from $\mathbb E_{j,e}1_J(j)D(j,e)\ge\delta'>0$ by the cut of $F$, with a smaller $\delta$. For arbitrary $D$, take $h=2$ even in this unmarked case. The power bound (3) and the relative bound of [entropy powers (14)](entropy-powers.md) have different strengths. Here there is no factor involving the effective rank of $g$ and no rate assumption on any $o(1)$ error.

## 2. A prediction estimate uniform over large strips

Consider any strip $S\subseteq Z$ with $|S|\ge\kappa n$ for fixed $\kappa>0$. Given a list of at most $2^m$ arbitrary sign strings on $S$, all but $o(n)$ rows of $g$ disagree with **every** listed string at more than $\lambda n$ places on $S$, where $\lambda=\kappa^2/200$. The error is uniform over both the strip and the list.

Indeed, all but $o(n)$ rows have at least $\kappa n/3$ occupied places in $S$ by cut of $G$. Assign each covered such row to one list member within the stated Hamming radius. In each nonempty class take one of its rows as centre. Each row of that class misses at most $2\lambda n$ occupied places of the centre on the strip. Regard the row as a partial matching from labels to symbols, restricted to those central occupied symbols. In a class of size $u$, the sum of common label counts over ordered pairs of rows is at least $u^2 n(\kappa/3-2\lambda)^2$ by Cauchy. At most $4\lambda n$ tests per ordered pair lose either opposite symbol by injectivity. The successful tests across the disjoint classes number at most $12N+n^2$ by [fresh flip (3)](../fresh-flip.md) with the label and symbol parts exchanged, including the diagonal separately. Thus
$$
        \sum u^2\ll_\kappa nR,\qquad
        n^{-1}\sum u\ll_\kappa\sqrt{2^m/v}=o(1).                       \tag{4}
$$
This is the packing count of [tensor slices §2](../tensor-slices.md) applied directly to a prediction list. The use of natural logarithms gives $2^m\le v^{\log 2}$.

Draw independent probes $e_1,\ldots,e_m$ from all of $Y$, with replacement. For fixed $x$ and probe tuple define functions of the uniform row $a$ by
$$
 X_i=F(x,e_i)g(a,P_{e_i}x),\quad
 \mu_i=\mathbb E_a[X_i\mid X_1,\ldots,X_{i-1}],\quad b_i=X_i-\mu_i.
$$
One has $|b_i|\le2$, $0\le b_iX_i\le2$. At an active probe, a mistake by the sign of $\mu_i$ (ties positive) implies $b_iX_i\ge1$. On an inactive probe $b_i=0$. Importantly, the predictor for a proposed $e_i=e$ is determined by $x,e$, the earlier probes and the earlier string, regardless of later probes.

For every $i\le m$, after fixing the earlier probes arbitrarily, let $A(x,a,e)$ indicate an active mistake with current probe $e$. Then
$$
                    \mathbb E_{x,a,j,e} B(x,a,j)D(j,e) A(x,a,e)
                                     \ge c_0(\delta)>0.                 \tag{5}
$$
To see this retain $j$ with $\mathbb E_e D(j,e)\ge\delta/2$, losing at most $\delta/2$ of (1). For each such $j$ and all but $o(n)$ choices of $x$ by cut of $F$, the strip
$$
                     S_{x,j}=\{P_e x:D(j,e)F(x,e)=1\}
$$
has at least $\kappa n$ elements, with $\kappa=\delta/8$. The map from active $e$ to that strip is injective. For each possible earlier string the predictions as $e$ varies give a single sign string on the strip. There are at most $2^{i-1}$ earlier strings since missing probes are deterministic given $x$ and the earlier probes. By (4) at least $\lambda n$ active mistakes occur among the allowed $e$ for each row $a$ outside a uniform $o(n)$ exception. Even a weight $B$ depending on all of $x,a,j$ cannot concentrate positive mass on these exceptions. This proves (5), for example with $c_0=\lambda\delta/4$.

## 3. Activating one prediction at a time

In (5) one can require $H(e,P_j a)=1$ while retaining a positive constant depending only on $\delta$. Apply [moving glue §1](moving-glue.md) with $x$ fixed. The position is $(a,j)\mapsto P_j a$, its test is $e$, and the two masks are $A(x,a,e)$ and $D(j,e)$. To handle fractional $B$, restrict first to $B\ge c_0/2$, retaining unweighted mass at least $c_0/2$. If the activated mass tended to zero, choose $x$ with positive initial mass and vanishing activated mass, violating (2) there for the shadow $H$. This is uniform in $i$ and in the earlier probes, since any contrary choice supplies a contrary sequence of masks. No application of removal at growing uniformity occurs.

On a transition put
$$
     Y_i=-D(j,e_i)H(e_i,P_j a)\,g(T_{e_i}P_j a,P_j x).
$$
Whenever $B>0$, $F(x,e_i)=1$ and $D(j,e_i)H(e_i,P_j a)=1$, we have $Y_i=X_i$ apart from $o(1)$ full mass by [synchronized support (1)](../synchronized-support.md), substituting the injective $a\mapsto P_j a$ at fixed $j$. For clarity, on the common active domain the indicator that the two underlying signs $g_1,g_2$ agree equals $2G_1G_2-(g_1+g_2)/2$. The first term contributes $o(1)$ after selection by hypothesis. At fixed $j,e$ each single sign is summed on a rectangle after two partial injections, hence has mean $o(1)$ with full denominator by the cut of $G$. No restriction by $B$ or the mistakes is made until **after** bounding the nonnegative exceptional mass.

It follows from $b_iX_i\ge A$ that for a fixed $0<\gamma<1$ and all large orders
$$
               \mathbb E B b_iY_i\ge\gamma \quad(1\le i\le m).          \tag{6}
$$
The expectation includes the random probes. At any one step the error in using the correct sign is at most four times the exceptional mass, independently of the earlier probes.

For $0<t\le1/4$ use the generating function
$$
           Z(t)=\mathbb E_{x,a,j,\mathbf e} B\prod_{i=1}^m(1+t b_iY_i).
$$
Write $d=\mathbb E B\ge\delta$. All factors are positive. Apply Jensen to the logarithm under probability density $B/d$, using $\log(1+u)\ge u-u^2$ for $|u|\le1/2$. Thus
$$
             Z(t)\ge d\exp\big((\gamma t/d-4t^2)m\big)
                       \ge\delta\exp(\gamma tm/2)                      \tag{7}
$$
when $t\le\gamma/8$. The products are never approximated by products of true signs. Even if $m$ times the scalar error diverges, (6) suffices.

## 4. Bounding the coefficients by the walk spectrum

Fix the whole probe tuple and write $b_Q=\prod_{i\in Q}b_i$, including $b_\varnothing=1$. The family on $X^2$ satisfies
$$
                 \Big\|\sum_Q a_Q b_Q\Big\|_2^2\le\sum_Q a_Q^2.          \tag{8}
$$
At fixed $x$, condition on the past of the last index $m$. The part containing $b_m$ is orthogonal to the rest and has squared norm bounded by that of its coefficient because the conditional variance is at most one. Iterate and average over $x$. This gives the full subset version of [entropy powers (2)](entropy-powers.md). In particular $\|b_Q\|_2\le1$, and the tensor squares also satisfy (8) since
$$
   \sum_Q (|b_Q\rangle\langle b_Q|)^{\otimes2}
       \ \preceq\ \sum_Q |b_Q\rangle\langle b_Q|\otimes{\rm Id}
       \ \preceq\ {\rm Id}.
$$

Let $A_q=[t^q]Z$, $l_q=\binom mq$. Define
$$
 w_Q(u,v')=\prod_{i\in Q}[-H(e_i,v')g(T_{e_i}v',u)],\qquad
                  \beta_Q(j)=\prod_{i\in Q}D(j,e_i).
$$
The empty products are one. With $Q$ uniform at size $q$ we have
$$
     A_q/l_q=\mathbb E_{\mathbf e,Q,j}\beta_Q(j)
                                      \langle b_Q,U_j w_Q\rangle .
$$
For $h=2$, Cauchy removes the selector giving
$$
   |A_q/l_q|^2
       \le\mathbb E_{\mathbf e,Q,j}\langle b_Q,U_j w_Q\rangle^2
       =\mathbb E_{\mathbf e,Q}\langle b_Q^{\otimes2},
                                             L_{B,2}w_Q^{\otimes2}\rangle.
$$
For $h=1$ the selector on the support of $B$ is independent of $j$, so absorb it into $w_Q$. In either case truncate $L_{B,h}$ at singular value $b$. The small part has norm at most $b$. If $\Pi$ projects onto the remaining left singular directions, then at every fixed tuple $\mathbb E_Q\|\Pi b_Q^{\otimes h}\|^2\le p_h(b)/l_q$ by (8). Since $\|w_Q\|\le1$ and the operator is contractive, we obtain
$$
                 \boxed{\quad |A_q/l_q|^h\le
                        b+\sqrt{p_h(b)/l_q}.\quad}                     \tag{9}
$$
Also $|A_q|\le l_q$ by (8). No norm of a product is estimated by $2^q$. The average in $j$ is taken **inside** the operator even for the square, so $L_{B,2}$ uses the same $j$ twice and two independent state pairs.

## 5. Spectrum at a range of thresholds

Set $t=s/m$ and $b=\exp(-2h s)$. Put $a_0=\gamma/2$. Choose $0<\xi<1$ small with $\xi(1+\log(1/\xi))<a_0/2$. For the degrees $q<\xi s$ the total absolute contribution to $Z$ is at most
$$
             \xi^{-\xi s}(1+\xi t)^m\le\exp(a_0s/2).
$$
For $q>4s$ it is at most $4^{-4s}(1+4t)^m\le e^{-s}$. By (7), for $s\ge C(\delta)$ large enough there must be a degree $\xi s\le q\le 4s$ with
$$
       |A_q|/l_q\ \ge\ (\delta/2)e^{a_0s}(1+t)^{-m}\ \ge\ e^{-s}.
$$
Here $t_0\le\gamma/8$. By (9), $p_h(b)\ge l_q e^{-2h s}/4$. Since $l_q\ge(m/q)^q$ and $m/s\ge1/t_0$, decreasing $t_0$ once more gives (2). For (3) take $s=t m$ with fixed $t>0$ so small that $c\log(1/t)>2hp+1$. The spectral moment is at least $b^p p_h(b)\ge e^{tm}$, which gives (3) after adjusting the exponent for the floor.

At fixed large $s$ this also gives every fixed power of $\log v$ by choosing $s$ suitably, as in [weighted walk products (1)](../weighted-walk-products.md). For $s$ proportional to $m$ the threshold is a negative power of $v$. Neither this nor a divergence of all fixed moments permits exchanging those quantifiers.

## 6. Checks and subsequent results

[DATA] [Exact checks](check_innovation_walks.py), seed 1157368, use 45 partial cyclic boards of orders 3 through 7 with arbitrary marks in $\{0,1/2,1\}$, directed and rectangular selectors, repeated probes and inactive probes. They checked 45 full-subset Bessel inequalities, 45 tensor-square inequalities, 45 generating function expansions and 3,088 same-label lifts. They do not address cut convergence or removal.

[JOINT CONSEQUENCE] For the unmarked walk, p1157 [relative innovations (1)](../relative-innovations.md) now gives a relative power gain as well. The argument conditions on a correlated row and retains the norm of the resulting output in the tensor-square Cauchy step. For actual two-step multiplicity see [rectangle innovations](rectangle-innovations.md). A separate application to the triangle list in [tip innovations (3)](tip-innovations.md) gives a dense-square reversal conclusion at a power above quadratic counts.
