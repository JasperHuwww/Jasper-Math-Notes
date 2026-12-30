# A local density cap by gluing two four-row products

[PROOF, provisional hand proof] This argument uses a single fresh matching of the probe host. It gives a bound **inside every rectangle** of the comparison graph, with no numerical rate on the angle error and no spectrum assumption. It also gives a short way to finish the strict mean bound in [weighted grid §5](ramsey/weighted-grid.md) using only its component argument. The host density gap remains open.

## 1. Statement

Use two partial Latin squares of order $n$. The first has edges $(x,k,t)$ and shadow $F(x,k)$ with sign $f=2F-1$. Write $N_t x=k$ on this edge. Assume the three shadows have cut discrepancy $o(n^2)$ from density $1/2$, and
$$
         f(x,N_t y)=-f(y,N_t x)
               \quad\text{for distinct active }x,y                 \tag{1}
$$
apart from $o(n^3)$ errors. These are consequences of [half cap §7](half-cap.md). The second square has edges $(x,i,z)$ and matching $P_i x=z$, inverse $T_i$. Only its $X,i$ shadow needs cut discrepancy $o(n^2)$ from density $1/2$. Its $X$ indices are identified with those of the first square.

Let $D(i,k)$ be a selection bit and $c_i(x),s_{ik},v(z,k)$ arbitrary signs. Suppose
$$
     f(x,k)=c_i(x)s_{ik}v(P_i x,k)                                  \tag{2}
$$
on selected $(i,k)$ and active $(x,i)$ with $o(n^3)$ errors in total. Then
$$
 \sup_{I,K}\left(\sum_{i\in I,k\in K} D(i,k)-|I||K|/2\right)=o(n^2).
                                                                     \tag{3}
$$
The two squares may coincide. Neither symmetry of $D$ nor any balance of $v$ is assumed.

With auxiliary randomness $w$ projecting to a uniform label $i$, the same conclusion holds over any set of $w$ and any set of probes $K$, using probability denominators. In fact if the excess is positive, condition at each $i$ where the set has positive conditional mass. Choose a representative with excess on $K$ minus $\lambda_n$ times full error at least its conditional average up to $1/n$, all quantities in probability units. Allow also the empty selection with score zero. Here $\lambda_n\to\infty$ slowly enough that the original mean penalty vanishes. The maximum with zero dominates the conditional score times the mass of the set. Thus the deterministic choice has positive excess and $o(1)$ error, contrary to (3). The argument requires that $P_w=P_i$ and that $v$ is common.

## 2. A prohibited rooted pattern

At a fresh $t$ write $k=N_t x$. For an ordered pair $(i,j)$ write $y=T_jP_i x$, $l=N_t y$. Use $(a,b)$ as a second ordered pair and put $u=T_bP_a x$, $m=N_t u$. Require all definitions. Count
$$
 D(i,k)D(j,k) D(a,k)D(b,k)
 D(i,m)D(j,m) D(a,l)D(b,l)=1.                                      \tag{4}
$$
In fact the number of such $(t,x,i,j,a,b)$ is $o(n^6)$, even before imposing restrictions on $k,l,m$ or $i,j,a,b$.

For fixed $t,i,j,a,b$ take **three** independent choices $x,x',x''$ from the set of successful roots. Use the lists
$$
 L=(x,y,x',T_jP_i x'), \qquad M=(x,u,x'',T_bP_a x'').
$$
Every member of each list is active at $t$. Every $N_t$ image of a member of $M$ is selected by both $i,j$ and conversely every image from $L$ is selected by $a,b$. At any of the four probes $q$ from $M$ the product of $f(\cdot,q)$ over $L$ is
$$
      c_i(x)c_j(y)c_i(x')c_j(T_jP_i x')
$$
when the comparisons succeed. Indeed on a pair with common output $z$ the two factors $v(z,q)$ cancel, and the two pairs cancel the scalar signs. This product is independent of $q$. The reverse assertion holds for $M$. Consequently the product of
$$
                  f(p,N_t r) f(r,N_t p),\qquad p\in L,\ r\in M
$$
over the $16$ positions equals $+1$. If the lists have exactly their prescribed common root and no further repetitions, (1) gives $(-1)^{15}=-1$.

Here are the error charges in the full denominator $n^8$. Forget the tests and choose $i,j,a,b,x,x',x'',t$ freely. The four words $x,y,x',T_jP_i x'$ have pair atoms at most $1/n^2$ for any two different positions, counting undefined outcomes as lost mass. For different starts condition on $i,j$ and use injectivity, and for the same start condition on the start and $i$ and use uniqueness in $j$. The second list has the same property. Across lists condition on $x$ and use independence and the atom bound $1/n$ for each other position. This pays $O(n^7)$ for unintended coincidences. Each flip error costs $o(n^8)$ in aggregate since $t$ is fresh. For a comparison error the tested row and its matching label have joint atoms at most $1/n^2$, by injectivity at fixed labels. After fixing all variables other than $t$, the probe $N_t r$ hits each value at most once. Thus all comparison errors also cost $o(n^8)$. Repetitions of labels themselves require no exception. If $r(t,i,j,a,b)$ counts eligible roots in (4), the argument proves $\sum r^3=o(n^8)$. Jensen proves the assertion.

## 3. Preparing an almost constant row profile

Suppose (3) fails. On a subsequence some initial rectangle $I_0\times K_0$ with both sizes at least $\beta n$ has density at least $1/2+2\delta$, where $\delta,\beta>0$ are fixed. Put $\kappa=\delta\beta$. For any sufficiently small fixed $\epsilon>0$ there is $I\subseteq I_0$ of size $h=\Omega_\epsilon(n)$, a function $p(k)=h^{-1}\sum_{i\in I}D(i,k)$ and a set $K\subseteq K_0$ of size at least $\kappa n$ with $p(k)\ge1/2+\delta$ there. On $I\times Y$ (the full probe axis) we can write
$$
                D(i,k)=p(k)+A(i,k)+B(i,k),\qquad
       \sum |A|\le\epsilon h n,\quad
       \max_{J,L}\left|\sum_{J\times L}B\right|\le\epsilon h^3/(2n).       \tag{5}
$$
The two error budgets differ because the restrictions in §4 can involve only $h$ probes.

For a proof score each nonempty set $I$ by its density on $K_0$ plus $\delta/2$ times the squared probability $L^2$ norm of its mean row. Starting at $I_0$, take the current mean row on each cell of a partition of $I$, initially the trivial one. If the last bound of (5) for $D$ minus these cell means fails on $J\times L$, split each cell by $J$. The mean squared norm of the cell means with size weights increases by more than $(\epsilon h^2/(2n^2))^2$ by orthogonal projection and Cauchy. Thus the number of cells is bounded in terms of $\epsilon,h/n$. Put $B$ equal to the final residual and $A$ equal to the cell means minus the original mean. If the first bound of (5) fails, the size-weighted average score of the cells exceeds the starting score of this step by at least $\delta\epsilon^2/2$. Some cell improves it by at least $\delta\epsilon^2/4$ and has relative size bounded below in terms of $\delta,\epsilon,h/n$ (discard cells of combined weight below $\delta\epsilon^2/16$, using the score bound two). Restart there. Only boundedly many restarts are possible, so $h/n$ retains a fixed positive lower bound. On termination the density on $K_0$ is at least $1/2+3\delta/2$. Since $0\le p\le1$, the asserted $K$ exists.

## 4. Finding the rooted pattern

All counts below are unnormalized. Choose $\epsilon$ small in terms of $\kappa,\delta$ alone, **before** choosing $I$. At $t$ let $R_t=\{x:N_t x\in K\}$. For typical $t$ this has size at least $\kappa n/3$ by the first square's range cut. For each $(t,z)$ use the matching
$$
          L_{tz}=\{(x,i): x\in R_t,\ i\in I,\ P_i x=z\}.
$$
By the second square's domain cut and Cauchy,
$$
          \sum_{t,z}|L_{tz}|^2\ \ge\ c n^2 h^2,\qquad c=\kappa^2/100   \tag{6}
$$
for large $n$. Indeed the first moment over $z$ is at least $\kappa n h/7$ for each typical $t$.

Take two members $(x,i),(y,j)$ of this matching and require $D(i,k)D(j,k)=1$, $k=N_t x$. First count all selected first members before pairing:
$$
 \sum_{t,z}\sum_{(x,i)\in L_{tz}} D(i,N_t x)
     =\sum_{i\in I,k\in K}D(i,k)\sum_x 1_{\{P_i x\ \mathrm{defined}\}}F(x,k)
     \ge (1/2+\delta)h |K|n/4-o(n^2h).
$$
The absolute mean of the common-domain error is $o(n)$ by the two domain cuts, first fixing $k$ and then using its degree. Consequently the sum of the **squares** of the selected first-member counts is at least $\kappa^2 n^2h^2/100$ for large orders. This bounds below the number with $D(i,k)=1$ and unrestricted second member. Now replace $D(j,k)$ by $p(k)$. At fixed $t,z$, $j$ and $k$ separately traverse injective lists and $D(i,k)$ is a weight on the $k$ side alone. The total cost for $B$ in (5) is at most $\epsilon n^2h^2$. For $A$ fix $x,i,j$, which fixes $z,y$. Dropping all other tests, $N_t x$ traverses each probe at most once as $t$ varies. This costs at most $nh\sum|A|$. Since $p(k)\ge1/2+\delta$ on $K$, the retained path count is at least
$$
                          (c/2-2\epsilon)n^2h^2 .                   \tag{7}
$$

For each $t,x$ partition these retained paths by $l=N_t y$. Write $M_l$ for their pairs $(i,j)$, $m_l=|M_l|$, and $m_*=\sum_l m_l$, suppressing $t,x$. Each $M_l$ is a matching because $y$ is fixed by $t,l$ and the equality $P_i x=P_j y$ determines either label given the other. We have $m_l\le h$ and $m_*\le h^2$. With $\epsilon<c/8$, Cauchy gives
$$
             \sum_{t,x}m_*^2\ge(c/4)^2 n^2h^4 .                    \tag{8}
$$

To impose the remaining tests in (4), define
$$
    W_{lm}=\sum_{(i,j)\in M_l}D(i,m)D(j,m),\quad
    e_{lm}=(2\delta m_l-W_{lm})_+ \quad(m\in K).
$$
By the union bound $e_{lm}$ is at most the sum, over the two endpoints, of the absolute deviations of their lists of $D(\cdot,m)$ from $p(m)m_l$. We have
$$
               \sum_{t,x,l,m} m_m e_{lm}\le4\epsilon n^2h^4,        \tag{9}
$$
where terms with $m_m=0$ are ignored. For one endpoint, the $B$ error at fixed $t,x,l$ summed over $m$ with weights $m_m$ is at most $2h\cdot\epsilon h^3/(2n)$ by (5), using injectivity and splitting by the sign of the deviation. Summing over the at most $n^3$ triples $t,x,l$ costs at most $\epsilon n^2h^4$. For $A$ expand $m_m$ by the second ordered pair $(a,b)$. At fixed $x,i,j,a,b$ the tested probe $m=N_t(T_b P_a x)$ traverses each value at most once. The cost per endpoint is at most $nh^3\sum |A|$.

Finally
$$
 W_{lm}W_{ml}\ \ge\
       4\delta^2 m_lm_m-2\delta(m_m e_{lm}+m_l e_{ml}).
$$
Summing and using (8)–(9) gives a positive multiple of $n^2h^4$ when $\epsilon$ is sufficiently small. The left side counts exactly the ordered choices in (4) with these restrictions. Since $h=\Omega(n)$, this contradicts §2.

## 5. A quarter bound per probe at subcubic count

[JOINT CONSEQUENCE, provisional] Now use a **single** host at half density with $N=o(n^3)$ as in [comparison classes §8](comparison-classes.md), so $v(z,k)=h(k,z)$. In addition to §§1–4 use [weighted grid §§1–4.2](ramsey/weighted-grid.md). We get
$$
     d_k=\mathbb E_w I(w,k), \qquad
                  \mathbb E_k (d_k-1/4)_+=o(1).                   \tag{10}
$$
This concerns the fraction of pivots seen by a probe, for any **one** choice of centres shared among the probes. A probe-dependent choice of all the centres is not allowed. The two sides of the comparison graph need not be symmetric. For symmetric selection the conclusion also holds on the pivot side. In particular with constant centre and selection by near-extreme agreements the reverse rule permits symmetrization as in [weighted grid §7](ramsey/weighted-grid.md).

Here are the component inputs we use. Write $\lambda_{ik}=\Pr(I(w,k)=1\mid i)$ and use $E(x,i,z)$ for the edge indicator. Suppose there are $\Omega(n)$ probes with $d_k\ge d_*>1/4$. We may take a subsequence and a set $K_*$ of $\Omega(n)$ such probes, a single strip $S$ of size at least $\gamma n$ for fixed $\gamma>0$, and partitions into $r=2$ or $3$ blocks (the same number at all these probes). Denote their indicators by $U_l(x,k),V_l(z,k)$, $1\le l\le r$. Extend both by zero for $k\notin K_*$. Write $D_t(x)=1_{\{N_t x\in S\}}$, with undefined entries zero. The following hold:
$$
\begin{split}
 &\mathbb E_x U_l(x,k),\ \mathbb E_z V_l(z,k)\ \ge d_*/2
                                  \quad(k\in K_*),\\
 & n^{-3}\sum_{x,i,z,k} E(x,i,z)\lambda_{ik}
                  |U_l(x,k)-V_l(z,k)|^2=o(1),\\
 & \mathbb E_{k\in K_*,t}\min_l \langle U_l(\cdot,k),D_t\rangle=o(1).
\end{split}                                                       \tag{11}
$$
Indeed select a typical strip $S_w$ of positive lower density by Fubini, independently of $k$, using the typical-pair statement of weighted grid (6). For each surviving $k$ choose partitions minimizing the sum of the crossing and seed errors with the displayed size constraint. For all sufficiently good pairs such partitions exist with uniformly vanishing error. Otherwise a contrary sequence of pairs admits the partition on a subsequence by §4.2 there, with $p_l\ge d_*$ and $r\le3$. Keep the more frequent value of $r$. No common partition or alignment of the block names between different probes is needed.

### 5.1. Retaining fixed-dimensional information from the partitions

For each of the $2r$ matrices take its singular truncation to rank $j=j_n$ using probability norms. On a further subsequence we can arrange the following simultaneously:
* $j\to\infty$ and $\sqrt j$ times every next singular value tends to zero.
* For every $\eta>0$ the retained parts are within $\eta$ in root mean square of their respective fixed rank $L(\eta)$ truncations, for all sufficiently large $n$.

In fact take limits of every fixed singular value on a common subsequence. Their limiting squares are summable for each matrix, so $\sqrt j$ times the next limiting value tends to zero by monotonicity. Increase $j$ slowly enough that the first $j+1$ singular values approximate their limits in total squared error and in the scaled next value.

Call the retained matrices $\widehat U_l,\widehat V_l$. The middle assertion in (11) also holds for these retained parts. At fixed $i$ multiply the difference by the domain mask on $x$ and by $\sqrt{\lambda_{ik}}$ on $k$, evaluating the second matrix at $P_i x$. The retained difference has rank at most $2j$. The discarded difference has operator norm $o(1/\sqrt j)$ uniformly, since the partial matching and the masks are contractions. Project the whole difference on the left onto the image of the retained one. Its root mean squared norm dominates the norm of the retained difference up to $o(1)$ by the rank bound on this projection. Square and average over $i$. Furthermore, for every $l$,
$$
       \mathbb E_{t,k}|\langle (U_l-\widehat U_l)(\cdot,k),D_t\rangle|^2
       +\mathbb E_k|\langle (U_l-\widehat U_l)(\cdot,k),1\rangle|^2=o(1),
                                                                     \tag{12}
$$
directly by the discarded operator norm. This use of a common strip is essential.

For almost every $t$, $\mathbb E_x D_t(x)=|S|/(2n)+o(1)$ by the range cut. Consequently for almost every $k\in K_*$ at least one retained column $\widehat U_l(\cdot,k)$ has mean absolute deviation at least $\xi=d_*\gamma/32$ from its own mean. Indeed for typical $k$ all its means exceed $d_*/3$ by (12). If all distances were smaller, all typical seed inner products would exceed $d_*\gamma/9-\xi$ by boundedness of the seed, contrary to (11)–(12) in mean. Each retained column on either axis has norm at most one by left projection.

### 5.2. One fixed cut of the matching labels

Keep a positive fraction with the same $l$. Fix a small tolerance $\eta>0$. By the fixed-rank approximation above, Markov and finite Euclidean nets, a subset $K'\subset K_*$ of positive lower density has both retained columns within $\eta$ in $L^2$ of two common vectors $u,v$, respectively. Use representatives from the subset with the same $l$, so $\mathbb E|u-\mathbb E u|\ge\xi$. The sizes here may depend arbitrarily on $\eta$. Discard probes with more than a uniformly vanishing transport error for the retained parts before choosing the subset.

Writing $\mu=\mathbb E u$, the two sets $\{\pm(u-\mu)\ge\xi/4\}$ each have mass at least $b_0=\xi^2/16$. Indeed the positive and negative parts have means at least $\xi/2$ each and second moments at most one. This is why the deviation derived from seed tests was measured in $L^1$.

Put $\lambda_i=\mathbb E_{k\in K'}\lambda_{ik}$. By (11) for the retained parts and the triangle inequality,
$$
       \mathbb E_i\lambda_i\mathbb E_x 1_{A_i}(x)
                   |u(x)-v(P_i x)|\le 2\eta+o(1).
$$
Integrate the corresponding threshold mismatches over $[\mu-\xi/4,\mu+\xi/4]$. There is a common threshold with sets $A\subseteq X,B\subseteq Z$ above it such that $b_0\le |A|/n\le1-b_0$ and
$$
     e_i=\mathbb E_x 1_{A_i}(x)|1_A(x)-1_B(P_i x)|,\qquad
                   \mathbb E_i\lambda_i e_i\le 4\eta/\xi+o(1).      \tag{13}
$$
Let $I=\{i:e_i\le\sqrt\eta\}$. In particular
$$
       d_*\le\mathbb E_i\lambda_i
            \le |I|/(2n)+4\sqrt\eta/\xi+o(1)                       \tag{14}
$$
by the rectangle bound (3) on $I\times K'$. For sufficiently small fixed $\eta$ this ensures $|I|\ge d_* n$.

Write $a=|A|/n,b=|B|/n$. On the matching labels $I$ the number of edges from $A$ is $a |I| n/2+o(n^2)$ by the domain cut. At most $\sqrt\eta |I| n$ go outside $B$. Between $A,B$ there are only $ab n^2/2+o(n^2)$ edges even with all labels, by the third cut. Thus $|I|/n\le b+2\sqrt\eta/b_0+o(1)$. Applying the same argument to the complements gives $|I|/n\le 1-b+2\sqrt\eta/b_0+o(1)$. Equation (14) implies
$$
                d_*\le 1/4+\sqrt\eta(1/b_0+4/\xi)+o(1).
$$
Send $\eta$ to zero after $n$, obtaining (10). The proof needs neither a two-block hypothesis nor an alignment of the sign multipliers across a block.

The argument in fact gives (10) on conditioning to a positive-density pivot set **with the full pivot denominator**. Individual pivots can still select a large fraction. For the constant centre, on each unordered pair where the agreement fraction in one direction tends to either endpoint, the other direction approaches the opposite endpoint, in mean over the system. One may increase the tolerance slowly and fill the reverse positions with negligible full comparison error, so (10) applies to the near-extreme degrees at the pivots as well. This does not exclude positive selection at smaller degrees and does not improve the upper bound on the density of the original host.
