# Two local agreement bounds on the same cycle

[JOINT PROOF, provisional hand proof for audit] Work in the subcubic half regime of [cycle bias §1](cycle-bias.md) with $K_+^Y=o(1)$. There is no assumption on $K_-^Y$ or on $N/n^2$. The new step is to fix the **outgoing** arc and put the test on the incoming row, before using [arm symmetry §§1–3](../arm-symmetry.md). Both conclusions survive arbitrary bounded thinning with the original denominator.

## 1. Statement

Use $b_j=M_t j$ in the matching at $t$, and $j\to k$ when $F(j,b_k)=1$. This arc represents
$$
      ((k,y,t),(j,b,t),(j,y,P_yj)),\qquad b=b_j,\quad y=b_k .
$$
Use the original law on the occurrences with three outer holes, ignoring the negligible failures of the angle rules. Write $q_{jk}$ for the conditional agreement on that arc at $t$ in [cycle bias (5)](cycle-bias.md), $\pi_{jk}$ for the conditional probability of three equal signs there and $q^+_{ij}$ for the mean indicator of agreement on the next arc $j\to k$ given $t,i\to j$. These are cycle conditional probabilities. Conditional probabilities on empty sets may be set to zero. Write $\pi_X$ for the unconditional monochrome probability in this orientation.

Let $\mu$ be uniform on $X$, $\nu_j$ uniform on $Y_j=\{y:F(j,y)=1\}$. Define
$$
 \begin{split}
 u_j(i,y)&=f(i,y)g(i,P_yj),\qquad d_j(i)=\int u_j(i,y)d\nu_j(y),\\
 H_j(i)&=\int |V_j(i,y)|d\nu_j(y),\qquad S_j=\int H_j\,d\mu .
 \end{split}
$$
$H_j$ denotes a row profile, separate from the shadow $H(b,z)$. Empty rows give zeros. Here $V_j$ is a block average of $u_j$ maximizing squared norm over partitions with at most $K$ classes on each side. A common sufficiently slowly growing $K=K(n)$ works throughout. In particular $\mathbb E_j\|u_j-V_j\|_\square=o(1)$ and
$\mathbb E_{j,y\in Y_j}|\int |V_j(i,y)|d\mu(i)-S_j|=o(1)$.

All displayed asymptotic inequalities below allow mean positive-part error $o(1)$ under the indicated original law. On uniform pairs,
$$
    S_j/2\le H_j(i)\le 3S_j/2,\qquad
             |S_j-H_j(i)|+|d_j(i)|\le S_j .                       \tag{1}
$$
On the original arc law we have
$$
 \boxed{\quad q_{jk}\ \ge\ 2S_j-H_j(k),\qquad
               q^+_{ij}\ \ge\ H_j(i).\quad}                      \tag{2}
$$
In particular the first estimate holds on **each** retained list with any weights $0\le R\le1$ and the original denominator. Transpose for the other orientation. By cycle bias (5), on the actual occurrence $\tau=((a,s,t),(r,b,t),(r,s,c))$,
$$
       Q_\tau\ge \tfrac12(2S_r-H_r(a)+2S'_t-H'_t(c))
                     \ge (S_r+S'_t)/4 .                           \tag{3}
$$
The second estimate of (2) conditions on the preceding arc, not on a retained completion.

## 2. A signed test at the other arc

On $i\to j\to k\to i$ put
$$
         s_1=g(k,P_b i),\quad s_2=g(j,P_{b_i}k),\quad
         s_3=g(i,P_yj).
$$
The agreement on $j\to k$ is $|(s_1+s_3)/2|$. For any one choice of $|T_{j,t}(i)|\le1$ at every $(j,t)$, independently of $k$ at that pair, one has
$$
  \frac8n\sum_{i\to j,\ k\to i} T_{j,t}(i)(s_1+s_3)/2
     =-\frac4n\sum_{i\to j}T_{j,t}(i)u_j(i,y)+o_{L^1(j\to k)}(1).
                                                                    \tag{4}
$$
Indeed, the unrestricted incoming sum of either sign is negligible in absolute outgoing-arc mean after scaling. At fixed $t,j$ use the cut of $g$ with the injections $i\mapsto P_b i$ for the first sign and $k\mapsto P_y j$ for the second. On the transitive subset $i\to k$ the signs agree up to negligible error in the original four-variable sum by [centre split (3)](../centre-split.md) on $j\to k$ with the extra cell $(i,b,P_b i)$. Subtract that portion using $s_3$ and expand $2F(i,y)=1+f(i,y)$. The linear term was already negligible. This proves (4), including the minus sign. Flip failures and loops cost $o(n^4)$ before normalization. As in cycle bias §2, replacing $8/n$ by the conditional normalization on cycles costs $o(1)$ in the arc mean against all bounded tests.

For fixed $K$ use one test per column class of $V_j$ equal to its sign as a function of $i$ (zero at a zero). Use the result for the class of $y$ and add at most $K$ errors. It follows that
$$
 q_{jk}\ge \int 4G(i,t)F(i,b)\operatorname{sgn}V_j(i,y)
                           u_j(i,y)d\mu(i)-o_{L^1}(1).             \tag{5}
$$
In the other direction apply [end cells (4)](end-cells.md) separately to the indicators of those column classes at $(j,y,P_yj)$. Absolute values after summation on each class give
$$
 q^+_{ij}\ge \sum_{B}\left|\int_B u_j(i,y)d\nu_j(y)\right|
                      -o_{L^1}(1).                                \tag{6}
$$
This uses the original incoming arc and the next agreement. Degree concentration replaces $2/n$ by $1/|Y_j|$ in this formula. Neither proof asserts a uniform error after unrestricted growth in the number of classes.

## 3. Simultaneous passage to the row limits

We justify the limiting operations in (5)–(6). Work first along any sequence of typical base rows with an aligned cut limit $u$ on two intervals as in arm symmetry §2. Use $\nu$ for the limiting column measure, $v_y=u(\cdot,y)$, $m(i)=\int u(i,y)d\nu(y)$, $h(i)=\int |u(i,y)|d\nu(y)$ and $S=\int h\,d\mu$. The convergence of $d_j$ to $m$ is in $L^1$. For the maximizing partitions along this sequence,
$$
        \lim_{K\to\infty}\limsup_n\|V_{j,K}-u\|_2=0 .              \tag{7}
$$
In fact, for fixed $K$ the projection of $u$ on the same blocks differs from $V_{j,K}$ in $L^1$ by at most $K^2\|u_j-u\|_\square$, taking the cut norm over sets, and in squared $L^2$ by at most twice that. Every fixed rectangular step approximation by conditional means supplies a lower bound for the limiting optimal energy once its two sizes are at most $K$. If an atom of a finite axis meets several limiting classes, independently assign its entire mass to a class using the overlap proportions, on the two axes independently. The expected mass and signed integral on each block are the fractional ones. Convexity of squared integral divided by mass, with zero at empty blocks, gives a hard partition with at least the fractional energy. Cut convergence applies to the fractional integrals. Approximate $u$ in $L^2$ by such projections and use Pythagoras to get (7).

By arm symmetry (4) the law of $v_y$ is common with mean zero and absolute mean $S$. At a lifted arm $(k,y)$ for the label $b$ the identities from (5) there are
$$
        h(k)=S-\langle v_b,|v_y|\rangle,\qquad
        m(k)=-\langle v_b,v_y\rangle .                            \tag{8}
$$
The marginal on $k$ is $(1-m)\mu$ and the one on $b,y$ is $\nu\otimes\nu$ in the limit. The absolute value of the first inner product is at most $S/2$, since each sign part of $v_b$ has mass $S/2$. Also the sum of absolute values of the two inner products is $2\max_\pm|\langle v_b,(v_y)_\pm\rangle|\le S$. This proves (1) on the lift. The joint law of $(b,y)$ on the finite arms has bounded density against product by injectivity at $t$. The law of $k$ averaged over $b$ has bounded density against uniform. Thus all terms of (8) pass in mean absolute error to the finite arms with $h,S,v$ replaced by $H_j,S_j,V_j$, in the iterated limit. For fixed limiting functions use approximation by continuous tests and weak convergence as in arm symmetry §2. For the changing functions use (7) and the bounded densities. The full arc law is the same averaged lift up to negligible errors by the arm mass and row degrees.

In (5), at fixed $b$ replace $u_j$ by $u$ at cost $O(K\|u_j-u\|_\square)$ in absolute column mean, testing separately on each class with the sign of the error on $y$. Then replace $u$ by $V_j$ at cost at most $4\|u-V_j\|_1$. These bounds suffice under the bounded pair density on $b,y$. Expand $4G(i,t)F(i,b)$ as $1+u_j(i,b)+g(i,t)+f(i,b)$. The two linear terms against $|V_j(i,y)|$ are negligible in absolute mean by the cuts at fixed $j,y$ as $b$ varies, using $t=P_bj$. In the product term replace $u_j(i,b)$ by $V_j(i,b)$ by cut convergence against the fixed test in $i$ at each $y$, followed by (7). Thus the integral on the right of (5) becomes
$$
          S_j+\langle V_j(\cdot,b),|V_j(\cdot,y)|\rangle
                    =2S_j-H_j(k)+o_{L^1}(1)
$$
by the common column law and (8). In (6) replacing $u_j$ by $u$ costs $O(K\|u_j-u\|_\square)$ and then replacing $u$ by $V_j$ costs at most $\|u-V_j\|_1$ in uniform row mean. The arc law on $(j,i)$ has bounded density. The resulting sum is exactly $H_j(i)$.

Here are details on the order of quantifiers. Take the bounded nonnegative row errors for these replacements, common column law, cut norm, (8) and (1) **weighted by $1-d_j$**, for every fixed positive integer $K$. The rows in (5)–(6) refer here to the deterministic right-hand expressions only, before adding the errors of §2. Pass on any subsequence to a weak limit of the empirical joint laws of this countable vector on a compact product of bounded intervals. Each point of its support is realized coordinatewise by a sequence of typical rows, by taking successively smaller cylinder neighbourhoods and discarding the vanishing exceptional proportion. Extract an aligned limit on that sequence. The preceding argument says that the error coordinates at this point tend to zero as $K\to\infty$. Bounded convergence now gives the assertion for the averages under this limit law. Along this subsequence one can take $K$ slowly increasing, including also the fixed-$K$ integrated errors of §2. Equivalently, on the original sequence minimize the sum of the finitely many required averaged errors plus $1/K$ over $1\le K\le n$, including both orientations. If its minimum stayed positive on a subsequence, the preceding extraction would contradict that bound. Finally remove the weight $1-d_j$ by restricting first to $d_j\le1-\eta$ and using [arm caps (4)](arm-caps.md) on the rest as $\eta\downarrow0$. This last endpoint step is needed on uniform pairs. It is not needed for (2).


## 4. Paying for both directions

The sum of the three conditional agreements given $t,i\to j$ is $1+2\pi_{ij}$. By [cycle bias (4)](cycle-bias.md) the third agreement is at least $|d_i(j)|$ in mean deficit. Indeed each of the two signs has this conditional mean before taking the absolute value, with its sign retained. Apply (2) to get
$$
      2S_i-H_i(j)+H_j(i)+|d_i(j)|\le 1+2\pi_{ij}.                 \tag{9}
$$
Under the uniform law of $i,j$,
$$
  \boxed{\quad \mathbb E(1-|d_i(j)|)
        (S_i+S_j+|d_i(j)|-1)_+\le2\pi_X+o(1).\quad}               \tag{10}
$$
In fact the pair density in the arc law is $1-d_i(j)$ up to negligible absolute mean error by cycle bias §2.1, and $d_i(j)=-d_j(i)$ up to the same error. Integrate the positive part of the excess over one on the left of (9) with the smaller weight $1-|d_i(j)|$. Average with the reversed integral before taking the positive part to obtain (10). No pointwise availability of both arcs in one matching is required.

If $\pi_X=o(1)$ then $\mathbb E(S_i-1/2)_+=o(1)$. Indeed by (4) of arm caps and skew there is no limiting mass at $|d|=1$, so (10) holds without the tilt with right side $o(1)$. Two independent vertices of a positive-density set with $S_i>1/2+\eta$ contradict that estimate. More generally, if this set has density $p_\eta$ for a fixed $\eta>0$, then
$$
              2\eta p_\eta^2\le 2\pi_X/(1-b)
                      +2\eta\Pr(|d|>b)+o(1)\qquad(0<b<1).
$$
A vanishing occupied-centre count alone does not assert $\pi_X=o(1)$.

For an arbitrary omission $D=1-R$ with $e=\mathbb E_\tau D$, put $\pi_{X,D}=\mathbb E_\tau D\pi_{ra}$. Two further consequences for the same $R$ are
$$
 \begin{split}
 \mathbb E_\tau R q_{ra}
 &\ge\mathbb E_{i,j}[S_i+d_i(j)H_i(j)]
                         -\mathbb E_\tau D(2S_r-H_r(a))-o(1),\\
 \mathbb E_\tau R q_{ra}
 &\ge 1/3-e+2\pi_X/3-2\pi_{X,D}
                      +\mathbb E_\tau D(H_a(r)+|d_r(a)|)-o(1).    \tag{11}
 \end{split}
$$
The first line is (2) with the full term expanded using the tilt and $\int d_i(j)d\mu(j)=o_{L^1(i)}(1)$. The second uses $q_{ra}\le1+2\pi_{ra}-H_a(r)-|d_r(a)|$ from the other two agreements. The term $-2\pi_{X,D}$ cannot simply be dropped.

Finally the angle Gram gives
$$
      \mathbb E_{j,i}|d_j(i)|
         \le\mathbb E_{j,i} H_j(i)^2+o(1)
         \le\tfrac54\mathbb E_j S_j^2+o(1).                       \tag{12}
$$
Use (8) under the lift on the absolute mean. The tilt term $d|d|$ cancels globally by skew. Bound the absolute inner product by the integral of the product of absolute values and average the two independent columns. This yields the first inequality. Alternatively the same bound follows by taking (8) on the finite arms and replacing the two-label density by product on each fixed pair of column classes by the cut of $H$, then using §3. The second inequality follows from (1), since $H_j$ has mean $S_j$ and deviates by at most $S_j/2$ in mean excess. A further scalar error for the lifted absolute inner product in (12) can be included in the minimization in §3.

All bounds on agreements have the transposed version. No survival threshold or lower bound for either centre count follows here without a separate upper charge.


[DATA] [Checks](check_rotated_arms.py), seed 1157680. The signed expansion of (4) with actual corrections and the agreement bound passed at 54,858 arcs on 156 oriented boards, with 197,396 cyclic records including degeneracies. The corrections include 39,118 nonzero transitive errors and 46,746 nonzero flip errors. For 500 elementary abelian models, including 372 with varying $H$, the lift, tilt and range checks passed (136,400 label pairs). Also checked 20,000 opposite tilt sums. These tests establish neither the host hypotheses nor the compactness argument.
