# Sampling rows to transfer a spectral tail into a multiplicity bound

[PROOF, provisional hand proof for audit] This answers the output-strip question in [strip supply §1](strip-supply.md). The key point is that the discarded singular part of $f$ is paid for on the **second row and a fresh label**, which have a diffuse joint law. A rate for the discarded part is unnecessary. The Ramsey thread independently derived the same fresh-label inequality in its review of §12.199. The same argument bounds the number of partners needed in the tuple test of the parallel [balanced scales §§2,4](ramsey/balanced-scales.md).

## 1. A weighted local comparison

Use a partial Latin square $E$ on $X,Y,Z$ of order $n$, with $F,G,H$ the shadow indicators and $f,g,h$ their signs. As usual $N$ counts four-edge sets on at most seven points. Put $R=1+N/n^2$. No density hypothesis is needed until we centre the last square in this section.

Given random data, let $\pi$ be a distribution on $X$. Assume $\mathbb E\pi(x)\le C/n$ for every $x$ and $\max_x\pi(x)\le u$ at every realization. Put
$$
      \theta_z=\sum_x\pi(x)G(x,z),\qquad
      \nu_z=2\theta_z-1=\sum_x\pi(x)g(x,z).
$$
For any decomposition $f=L+D$ use ordinary operator norm for $L$ and $\|D\|_2^2=n^{-2}\sum D^2$. Then
$$
 \boxed{\quad \mathbb E\int_Z\theta(2\theta-1)
       \le 24C u R+u\|L\|_{\rm op}+\sqrt{C}\,\|D\|_2 .\quad}        \tag{1}
$$
Integrals use denominator $n$ even on subsets.

Draw $x,p$ independently given the data and $y\in Y$ uniformly independently of everything. At $y$ write $P_y x=z$ for the actual matching on its domain. The expression
$$
          \mathbb E F(x,y)F(p,y)g(p,P_y x)
$$
is at most $12C u R$. Indeed symmetrize in the two rows. A positive contribution requires both crosses occupied. The number of ordered triples giving such a contribution, including repeats, is at most $12N+n^2$, and the marginal on $x,p,y$ has atoms at most $Cu/n^2$. Undefined summands are zero.

Multiply by two and expand $2F(p,y)=1+L(p,y)+D(p,y)$. The constant part is exactly the left of (1), since summing in $y$ at fixed $x$ visits each occupied $z$ once. The $D$ part costs at most $\sqrt C\,\|D\|_2$ by dropping the first-row restriction, using the marginal on $p,y$. For the $L$ part fix the data and put
$$
                    A(y,z)=\sum_p\pi(p)L(p,y)g(p,z).
$$
For each $z$ we have $\sum_y A(y,z)^2\le u\|L\|_{\rm op}^2$ by $\sum\pi^2\le u$. The subprobability on $y,z=P_y x$ with $F(x,y)=1$ given the data has atoms at most $u/n$ by injectivity at $y$. Its second moment of $A$ is at most $u^2\|L\|_{\rm op}^2$. This proves (1).

In the half regime $|E|/n^2\to1/2$, $N=o(n^3)$, row degrees are $n/2+o(n)$ in mean absolute deviation. Hence $\mathbb E|\int_Z\nu|=o(1)$ and the left side in (1) is $\tfrac12\mathbb E\int_Z\nu^2+o(1)$.

Take any $w=o(n)$ with $R=O(w)$ and
$$
           \lim_{A\to\infty}\limsup_n
           n^{-2}\sum_{\sigma_i(f)>Aw}\sigma_i(f)^2=0.            \tag{2}
$$
Using the singular truncation at $Aw$ for $L$ gives
$$
       u w=o(1)\qquad\Longrightarrow\qquad
                    \mathbb E\int_Z\nu^2=o(1).                   \tag{3}
$$
First keep $A$ fixed, then send it to infinity. The same conclusion holds if (2) is assumed on **any positive-density strip of $f$ on either axis**. Indeed [strip supply §§2,5](strip-supply.md) works for $f$ as well. In its averaged transposition, truncate the restricted sign first at $Aw$. The resulting matrix has operator norm at most $4Aw/\rho$ and the remaining normalized $L^2$ cost is at most $4/\rho$ times the strip error plus $o(1)$, with $\rho$ the strip fraction. This proves (3) directly. It also gives (2) on the full sign by projecting onto singular values above $8Aw/\rho$ and absorbing half the resulting norm. No cut rate on the other entries is being assumed.

## 2. A small-list bound for arbitrary marked families

For any family $\mathcal T$ of distinct triangles
$$
                    (a,s,t),\qquad (r,b,t),\qquad(r,s,c)
$$
at missing triples $\omega=(a,b,c)$, let $m_0(\omega)$ denote the multiplicity **inside the family**. At a root and for any test $V_{bc}$ with absolute entries at most one put
$$
                q_V(\omega)=\frac2n\sum_z V_{bc}(z)g(a,z).
$$
Under (2) and the half assumptions above, for any $l_n=o(n/w)$,
$$
            n^{-3}\sum_{\tau\in\mathcal T:\ m_0\le l_n}
                                    |q_V(\omega_\tau)|=o(1).      \tag{4}
$$
Uniformity includes choices of all the tests $V_{bc}$. At $V_{bc}(z)=1_{B_b}(z)g(T_b z,c)$ this is precisely the full $Q_\tau$ of [centre split](centre-split.md). One may also multiply by any mask on $T_b z$ fixed at $b,c$.

Otherwise take a positive mass of occurrences with a fixed sign of $q_V$ and magnitude bounded below, retaining only those of that sign. Discard pairs $b,c$ supporting fewer than $\delta n$ such occurrences at a sufficiently small fixed $\delta>0$. Choose a uniform remaining occurrence, take the pair $b,c$ as data, and sample $a$ according to its conditional law $\pi$. Its atoms are at most $l_n/(\delta n)$, and its marginal is diffuse since each $a$ occurs in at most $n^2$ triangles. Now (3) contradicts the correlation of $\nu$ with the bounded test at every retained pair. This proves (4), including its iterated lower-tail formulation by a diagonal subsequence. There is no assumption on a centre bit here.

## 3. Either kind of adjacent strip suffices

Suppose now $N=O(n^{5/2})$, $K_\sigma=o(1)$ with output $Y$ and the square-root uniform integrability hypothesis (2) with $w=\sqrt n$ on a positive strip of $f$ on **either** axis. The other adjacent sign $h$ works by duality. Then for arbitrary $I\subset X,S\subset Y$ of densities bounded below, the family with $r\in I,\ b,s\in S$ satisfies
$$
                   \sum_{m_0\ge\delta\sqrt n}m_0\ge\epsilon n^3   \tag{5}
$$
for some $\delta,\epsilon>0$. Indeed the strip supplies full uniform integrability by §1. The proof of [strip supply §3](strip-supply.md) up to its last paragraph therefore gives positive reduced triangle mass with $Q_I\ge |I|/(3n)$. This uses the fixed-multiplicity exclusion on the restricted table and the lower comparison only. Apply (4) to the masked test and use the iterated lower tail. One may also use $I=X$ and the unrestricted comparison on any prescribed dense output set, without invoking the row-localized column masks.

Moreover on the **whole** triangle law there is negligible mass at $l'_n\le m\le l_n$ for every $l'_n\to\infty$, $l_n=o(\sqrt n)$. The growing-list lower comparison [one flat side §4](one-flat-side.md) needs just subcubic count and gives $Q\ge(1+d_{bs})/2-o(1)$ there. By (4) we would need $d_{bs}=-1+o(1)$ on a positive mass contrary selection. But there are only $n(1+d_{bs})/8+o_{L^1}(n)$ triangles at each ordered pair. This gives a gap in the possible multiplicity scales, without excluding bounded multiplicity on unfavourable orders.

If the strip has $\beta=O(n^{-1/2})$ then the same spectral hypothesis follows by [short extensions §7](short-extensions.md). Choose $I$ or $S$ to be the controlled strip, leaving the other set arbitrary. The extension proof of [strip supply §4](strip-supply.md) for the input side or [parallel cut extensions §§2–5](ramsey/cut-extensions.md) for the output side now applies to (5). With [mixed incidence §1](ramsey/mixed-incidence.md), in both cases
$$
    \boxed{\qquad \Omega_e\big(n^{3+(\lfloor e/3\rfloor-1)/2}\big)
     \quad\text{distinct $e$-sets spanning at most $e+3$ points},
                       \qquad e\ge6\text{ fixed}.\qquad}          \tag{6}
$$
At $e=6$ and fixed $e\ge9$ uniform integrability alone already suffices without the cut rate. All these statements are conditional on a vanishing bit in the half regime. No four-edge or five-edge conclusion follows.


## 4. Partner counts by deleting whole large neighbourhoods

In the setting of §1 with (2), for every fixed $\gamma,\epsilon>0$ we can remove at most $\epsilon n$ rows so that each remaining row has at most $C_{\epsilon,\gamma} w$ remaining partners $p$ with
$$
                        \langle g(x,\cdot),g(p,\cdot)\rangle
                                    \ge\gamma,                    \tag{7}
$$
using normalized inner products. More generally the same deletion gives an $O_{\epsilon,\gamma}(w)$ bound for the number of remaining rows with inner product at least $\gamma$ with **any** unit-ball vector on $Z$.

Indeed if no such constant exists, along a subsequence greedily delete disjoint sets of size at least $A_n w$ with $A_n\to\infty$, each having a common witnessing direction, until at least $\epsilon n$ rows have been deleted. This is possible by the assumed failure even after the earlier deletions. Choose a deleted set with probability proportional to size and take $\pi$ uniform on that set. Its row marginal has atoms at most $1/(\epsilon n)$ and $uw\le1/A_n$, contradicting (3) by projection. Conversely, if desired this yields min-degree-free partner counts also for absolute inner products by using both signs of the witness. The same proof for a fixed subset of rows with all distributions supported there uses only the corresponding rows of $f$ in (1).

## 5. Upper endpoint at the comparable scale

Assume (2), $w\to\infty$, $w=o(n)$ and now $R=o(w)$. For every fixed $C_0$ and every $\epsilon>0$,
$$
      n^{-3}\#\{\tau\in\mathcal T:m_0\le C_0 n/w,\quad
                       Q_\tau>3/5+\epsilon\}=o(1).                \tag{8}
$$
In particular this holds on the square-root scale if $N=o(n^{5/2})$ and either strip satisfies the square-root tail condition. There is no assumption on $K_\sigma$. The test on the opposite sign $h$ below is obtained from the partner bound, without assuming that $h$ itself is flat.

We adapt the selection and top-half test of [balanced scales §§2,4](ramsey/balanced-scales.md), with the data $b,c$ and samples of $a$. Suppose there is positive mass contrary to (8). Delete an arbitrarily small fixed fraction of rows as in §4 with $\gamma=1/25$, losing at most that fraction times $n^3$ occurrences. As for (4) keep pairs $b,c$ with at least $\delta n$ contrary occurrences and sample a uniform such pair. The initial conditional law of $a$ at each pair has atoms $O(1/w)$, and each row vector $g^a$ has inner product above $3/10$ with $V_{bc}$ of §2.

For any fixed $\xi>0$, restrict at each pair to a sublist of at least a fixed positive fraction on which two independent draws violate (7) with probability at most $\xi$. Here is the elementary selection argument. With mean $\mu$ of the current row vectors, $\|\mu\|^2\ge9/100$. If the pair failure probability is greater than $\xi$, the mean squared deviation of the pair inner product from $\|\mu\|^2$ exceeds $\xi/400$. Expand the difference as $\langle u-\mu,v\rangle+\langle\mu,v-\mu\rangle$. Some unit-ball direction has projection variance at least $\xi/1600$. Split at the mean of this projection. Its centred values are bounded by two, hence both signed first moments in absolute value are at least $\xi/6400$. Both parts have mass at least $\xi/12800$. In at least one child the squared norm of the mean rises by at least $(\xi/6400)^2$, by averaging the conditional squared norms. The number of iterations is bounded.

In the resulting two-stage law $\pi$, $(b,a)$ has atoms $O_\xi(n^{-2})$ since $b,a$ allow at most $n$ occurrences, and each further independent conditional draw of $a$ has atoms $O_\xi(1/w)$. Thus for $k$ fixed the tuple $(b,a_1,\ldots,a_k)$ has atoms $O_{\xi,k}(n^{-2}w^{1-k})$. Outside probability $(k-1)\xi$ all $a_j$ are partners of the first, so by §4 there are only $n\,O_k(w^{k-1})$ such row tuples. Every bounded function of $z$ fixed by the row tuple can therefore be tested against $h(b,z)$ at mean absolute cost at most $(k-1)\xi+o(1)$. Indeed for each tuple the sum over $b$ of the absolute normalized tests is $o(n)$ uniformly by cut discrepancy. For a finite menu of tests one may take the maximum inside the mean, paying its size only on the $o(1)$ term.

Write $\theta_z=\Pr(G(a,z)=1\mid b,c)$ under this selected law. Taking the tuple functions $(k^{-1}\sum_j G(a_j,z)-r)_+$ gives
$$
 \mathbb E\sup_{0\le r\le1}
      \left|\int_Z h(b,z)(\theta_z-r)_+\right|
                      \le (k-1)\xi+1/(2\sqrt{k})+o(1).            \tag{9}
$$
The empirical functions need only the $k+1$ breakpoints $r=i/k$ before averaging over the tuple. The mean absolute error from using the empirical mean in place of $\theta_z$ is at most $1/(2\sqrt k)$ by the binomial variance bound.

Put $B^+=\{z\in B_b:g(T_b z,c)=1\}$. Then $|B^+|/n=1/4+o_{L^1}(1)$ by cut at fixed $b$ varying $c$, and $\int_{B_b}\theta=1/4+o_{L^1}(1)$ by the diffuse $(b,a)$ law. The comparison assumption gives
$$
               \int_{B^+}\theta\ge(1+3/5+\epsilon)/8-o_{L^1}(1).
$$
Indeed the integral of $g(T_b z,c)(2\theta_z-1)$ over $B_b$ is the conditional mean of $Q/2$. Let $J$ be the top $\lfloor n/2\rfloor$ values of $\theta$, and $v=\int_J\theta$. At a median threshold $r$,
$$
 v=r/2+\int_Z(\theta-r)_++O(1/n),\qquad
 2\int_{B^+}\theta\le 2r|B^+|/n+2\int_{B_b}(\theta-r)_+.
$$
By (9) this gives $\mathbb E v\ge2/5+\epsilon/4-(k-1)\xi-1/(2\sqrt k)-o(1)$.

Finally at a fresh uniform label $y$ activate $a$ when $P_y a$ exists and belongs to $J$. Two independent draws at the same data have joint activation probability at least $\mathbb E v^2$ by Jensen. The marginal of the ordered row pair has atoms $O_\xi(1/(nw))$, so simultaneous occupancy of the two opposite crosses costs $O_\xi(R/w)=o(1)$ including repetitions. For a missing cross drop the other activation and sum over $y$ at fixed first row. The cost in one order is at most $\mathbb E\int_J\theta(1-\theta)$. Hence
$$
                \mathbb E v^2\le2\mathbb E(v-2v^2)+o(1),
                  \qquad \mathbb E v\le 2/5+o(1).
$$
Choose $k$ large and then $\xi$ small. This proves (8).

At $w=\sqrt n$ with a vanishing bit and $N=o(n^{5/2})$, for $l'_n\le m\le C_0\sqrt n$ with $l'_n\to\infty$, this forces $d_{bs}\le1/5+o(1)$ in triangle probability by the lower comparison. For example, on any positive-density family of ordered pairs with $d_{bs}\ge1/5+\epsilon$, almost all their triangle mass must escape **every fixed multiple** of $\sqrt n$ by the bounded-list exclusion. No upper multiplicity bound on these pairs has been proved.


## 6. The same partner bound on the other input part

Under (2) and the half assumptions, the conclusion of (3) also holds when sampling $c\in Z$ and testing $g(\cdot,c)$ on $X$, even though we have made no spectral assumption on $h$. In particular the deletion statement of §4 holds for columns of $g$ too.

To prove this, use a law $\pi$ on $Z$ with diffuse marginal and atoms at most $u=o(1/w)$. At a fresh uniform label $y$ put $\alpha_y=\sum_c\pi(c)H(y,c)$. Weight the enlarged data by $\alpha_y$ and give $x=T_y c$ the pushforward of $\pi(c)H(y,c)/\alpha_y$ when defined. The weighted single-row atoms before normalization are at most $1/n$ by matching uniqueness, and the total mass is $1/2+o(1)$ by the column degree estimate. Discard $\alpha_y<\sqrt{uw}$ at vanishing cost. The conditional atoms on what remains are at most $\sqrt{uw}/w$. By (3) after normalization,
$$
      \mathbb E\int_Z\left|\sum_c\pi(c)H(y,c)g(T_y c,z)\right|=o(1).
$$
Here and below the outer expectation includes the fresh label. Reinsert the discarded choices using boundedness of the weighted sum. Restrict to $z=P_y p$ for $p\in A_y$ and apply the flip at $y$, with vanishing mean error by the diffuse marginal of $c$ and the uniform $p,y$. It follows that
$$
     \mathbb E\int_X F(p,y)\left|\sum_c\pi(c)H(y,c)g(p,c)\right|=o(1).
$$
Move the average over $y$ inside the absolute value. The coefficient $\mathbb E_y F(p,y)H(y,c)$ is $1/4+o_{L^1(p,c)}(1)$ by cut, so the resulting test gives $\mathbb E\int_X|\sum_c\pi(c)g(p,c)|=o(1)$. Boundedness gives the squared assertion. The proof transports a diffuse sampling estimate by the same weighted change of variables as [flipped activation §1](ramsey/flipped-activation.md).

## 7. A cubic test throughout the sublinear range

Take $N=O(n^2)$ and (2) at $w=\sqrt n$ on a positive strip, hence also on the full sign. For any family $\mathcal T$ as in §2, if $M'=o(n)$ and $\epsilon>0$, then
$$
 n^{-3}\#\{\tau\in\mathcal T:m_0\le M',\quad Q_\tau>u_2+\epsilon\}=o(1),\qquad
             0.647012<u_2<0.647013,                              \tag{10}
$$
where $u_2$ is the unique root on $[t,1]$ of
$$
      (1+q)(3+q)(q-t)/2-(1-q)(1+t)^2/8-2(1-t)^2=0,
                      \qquad t=2/9.                              \tag{11}
$$
The variable $t$ in (11) and below is a scalar threshold. No centre assumption enters (10). The starting point is the two-column square in [one flat side §3](one-flat-side.md). Here the partner bound of §6 allows a third column, even for arbitrarily slow decay of $M'/n$.

Suppose $Q_\tau\ge q>u_2$ on positive mass at $m_0\le M'$. Take $q<1$. Use §5 with $a$ and $c$ interchanged, now deleting columns by §6. Keep holes $a,b$ with at least $\delta n$ retained triangles, sample such a hole uniformly and use the conditional selection of §5 on the $g_c$ there with pair failure at most $\xi$. All these columns correlate above $3/10$ with $1_{A_b}g(a,P_b\cdot)$. Denote their selected law by $\pi$. Its atoms are at most $C_\xi M'/n=o(1)$, the marginal $(b,c)$ has atoms $O_\xi(n^{-2})$, and the marginal $b$ has atoms $O(1/n)$.

For three independent draws the triple of columns has at most $O(n^2)$ possibilities outside probability $2\xi$, by the $O(\sqrt n)$ partner bound at the first one. Including $b$, individual atoms are $O_\xi((M')^2/n^4)=o(n^{-2})$. Thus for any test $V$ of magnitude at most one fixed by the triple,
$$
                    \mathbb E|\langle f_b,V\rangle|\le2\xi+o(1).
                                                                    \tag{12}
$$
Indeed discard bad triples, truncate $f$ at $L\sqrt n$ and use a squared sum of at most $L^2$ over $b$ for each triple. The remaining singular part costs a constant times its normalized Frobenius norm by the marginal on $b$. Send $n$ and then $L$ to infinity at fixed $\xi$. This works for functions of fewer columns by ignoring unused draws. Write
$$
     v(p)=\mathbb E_{c\mid a,b} g(p,c),\qquad
     A^\pm=\{p\in A_b:g(a,P_b p)=\pm1\},\qquad D=X\setminus A_b .
$$
For any fixed polynomial $P$ of degree at most three, apply (12) to the products of the required number of columns and take the conditional mean. Then
$$
       \mathbb E\left|\int_D P(v)-\int_{A_b}P(v)\right|
                                      \le O_P(\xi)+o(1).          \tag{13}
$$
Also $A^\pm$ have measures $1/4+o_{L^1}(1)$, $\int_{A_b} v=o_{L^1}(1)$, and $\int_{A^\pm}v=\pm q'/4+o_{L^1}(1)$ for $q'=\mathbb E(Q\mid a,b)\ge q$, by the cut estimates and the diffuse pair marginals.

Put $C(v)=(1+v)(v-t)_+$. The first activation test of [flipped activation (4)](ramsey/flipped-activation.md) gives
$$
                      \mathbb E\int_X C(v)\le(1-t)^2/2+o(1).      \tag{14}
$$
Indeed use $U=\{v>t\}$ and $\theta=(1+v)/2$. The same fresh-label argument as at the end of §5 gives $\mathbb E(\int_U\theta)^2\le2\mathbb E\int_U\theta(1-\theta)+o(1)$. The exceptional cost here is $O_\xi(RM'/n)=o(1)$ since the column pair has atoms $O_\xi(M'/n^2)$ before drawing the fresh label. Linearize the square at $(1-t)/2$.

Now choose the cubic minorant
$$
                  P(v)=(1+v)^2(v-t)/2\le C(v),\qquad -1\le v\le1 .
$$
By (13), the integral of $C$ on all rows is at least the integral of $C+P$ on $A_b$ up to $O(\xi)+o(1)$ in expectation. Two affine bounds give the needed lower estimate.

* On $A^+$ use the tangent at $q$ to $C+P$. It lies below everywhere. On $[t,1]$ the polynomial $(1+v)(3+v)(v-t)/2$ is convex. On $[-1,t]$ its continuation lies below $C+P$, and its difference from the tangent is $(v-q)^2(v+2q+4-t)/2\ge0$. The tangent slope is positive.
* On $A^-$ use $C+P\ge -(1+v)(1+t)^2/8$, since the minimum of $(1+v)(v-t)/2$ is $-(1+t)^2/8$.

Together these give
$$
 4\mathbb E\int_X C(v)
    \ge (1+q)(3+q)(q-t)/2-(1-q)(1+t)^2/8-O(\xi)-o(1).
$$
Let $\xi$ decrease after taking the limit. By (14) the left side in (11) must be nonpositive at $q$, contrary to strict increase on $[t,1]$. This proves (10).

Under either vanishing bit the full multiplicity satisfies $m/n\to0$ in triangle probability by [octahedron diamonds](ramsey/octahedron-diamonds.md). Using [one flat side §§4–6](one-flat-side.md) now gives
$$
 \limsup e_Y\le(2u_2-1)^2<0.08646,\qquad
                1-u_2-o(1)\le Q_\tau\le u_2+o(1)
$$
in the growing-list sense there. These necessary conditions leave an intermediate interval and do not give a strict half gap.


## 8. Intermediate power ranges

The same argument interpolates between (8) and (10). Under the hypotheses of §7, for any fixed integer $k\ge2$ and $M'=o(n)$ satisfying
$$
                       (M'/\sqrt n)^{k-1}=o(n),
$$
we have (13) for every polynomial of degree at most $k$. Indeed the number of good tuples is $O_k(n^{1+(k-1)/2})$ and the atoms including the extra $b$ are $O_{\xi,k}(n^{-2}(M'/n)^{k-1})$. Their product tends to zero as needed for Bessel. The argument for $k=3$ uses the full sublinear range.

In particular for $m_0\le n^{1/2+o(1)}$ the upper bound in (8) is still $3/5+o(1)$ in probability at quadratic count. For each fixed empirical sample size $k$, use the Bessel version on the good tuples with the $k+1$ hinge tests of (9), now on $X$ against $f_b$. The empirical error is at most $1/(2\sqrt k)$ as before. Use the top half of the rows and apply the same fresh-label bound with symbol samples. The cost $O_\xi(RM'/n)$ still vanishes. Thus $k$ can be chosen arbitrarily large before $\xi$ is fixed. With a vanishing bit this gives the following dichotomy for each fixed $\epsilon>0$. There is $\delta>0$ such that
$$
    n^{-3}\#\{\tau: d_{bs}\ge1/5+\epsilon,\quad
                                    m\le n^{1/2+\delta}\}=o(1).
$$
Indeed choose $k$ with $1/(2\sqrt k)<\epsilon/100$, then $0<\delta<\min(1/2,1/(k-1))$ and $\xi$ sufficiently small. The upper proof rules out $Q\ge3/5+\epsilon/3$ at these multiplicities, while the bounded-list exclusion and growing-list lower bound force $Q\ge3/5+\epsilon/2-o(1)$ on the indicated orders.

[DATA] [check_codex_diffuse_rows.py](code/check_codex_diffuse_rows.py) checks the finite decomposition and the top-half inequalities with actual exceptions on 24,094 weighted systems. [check_codex_cubic.py](code/check_codex_cubic.py) checks the endpoint signs in (11) exactly and runs 12,006 rational support tests. These are arithmetic and accounting checks. The selection, limiting and transposition arguments remain hand proofs.


## 9. Combining several activation thresholds

[PROOF, computer-assisted arithmetic, provisional] The elementary closed formula (11) can be improved by using several thresholds and the flipped activation inequality. Under the hypotheses of §7 the following table gives upper bounds $q$ up to $o(1)$ in triangle probability on the indicated ranges. This uses the same $m_0$ convention, so arbitrary subfamilies may be retained.

| Degree $k$ | Upper cutoff $M'$ on $m_0$ | $q$ |
|---|---|---|
| 3 | $o(n)$ | $0.6310$ |
| 4 | $o(n^{5/6})$ | $0.6222$ |
| 5 | $o(n^{3/4})$ | $0.6097$ |
| 7 | $o(n^{2/3})$ | $0.6057$ |

The bound $3/5$ in §8 still applies up to $n^{1/2+o(1)}$. In particular, with either vanishing bit and the full multiplicity in the quadratic half regime, the first row yields
$$
          \limsup e_Y\le 0.262^2=0.068644,\qquad
          0.369-o(1)\le Q_\tau\le0.631+o(1)
$$
on growing lists for the latter conclusion, by the same argument as the end of §7.

Here are the exact certificates and their interpretation. Suppose a positive fraction violates a row of the table by a fixed margin. Use the selection of §7, with $\xi$ arbitrarily small and fixed before taking the large-order limit. Define three finite measures on the $v$-interval $[-1,1]$ by restricting to $A^+,A^-,D$, multiplying by four and averaging over the selected holes. Their respective masses tend to $1,1,2$. Call them $\mu_0,\mu_1,\mu_2$. The first moment of $\mu_0$ exceeds the proposed bound by a fixed amount in the limit. The sum of the first moments of $\mu_0,\mu_1$ tends to zero. By (13) and §8,
$$
          \int P\,d(\mu_0+\mu_1-\mu_2)=O_P(\xi)+o(1)
$$
for each polynomial of degree at most $k$. The powers in the second column of the table are precisely those for which the tuple test applies.

Write $C_t(v)=(1+v)(v-t)_+$ and $D_t(v)=(1-v)(-v-t)_+$, and $\mu=\mu_0+\mu_1+\mu_2$. Then for fixed $0\le t\le1$,
$$
      \int C_t\,d\mu\le2(1-t)^2+o(1),\qquad
      \int D_t\,d\mu\le4(1-t)^2+o(1).
$$
The first is (14) times four. The second uses [flipped activation (2),(4)](ramsey/flipped-activation.md) with $s=1-t$. Its marginal hypothesis holds because the selected $c$ has atoms $O_\xi(1/n)$. Its conditional atom bound is $O_\xi(M'/n)=o(1)$, and $N=O(n^2)$ makes the fresh test after the first flip valid.

Use the coefficients $b_0,b_1,b_2$ (field `mass`), $m$, polynomial $P$ in ascending powers, and nonnegative lists $C,D$ in [the exact verifier](code/check_codex_activation_dual.py). All coefficients have denominator $10^7$ and the threshold keys have denominator $1000$. Put $H=\sum c_t C_t+\sum d_t D_t$. The certificate inequalities on $[-1,1]$ are
$$
  b_0+(m-1)v+P(v)+H(v)\ge0,\quad
  b_1+mv+P(v)+H(v)\ge0,\quad
  b_2-P(v)+H(v)\ge0 .
$$
Integrate one against each measure in order, and add. It follows that
$$
   \int v\,d\mu_0
        \le b_0+b_1+2b_2+\sum_t (2c_t+4d_t)(1-t)^2+O_P(\xi)+o(1).
$$
The exact constant terms on the right, in increasing degree order, are
$$
 \frac{63088415277}{10^{11}},\quad
 \frac{124426599677}{2\cdot10^{11}},\quad
 \frac{1905077089}{3125000000},\quad
 \frac{121118847867}{2\cdot10^{11}}.
$$
Each is strictly below the corresponding entry of the table. Decrease $\xi$ after taking the limit to get the contradiction.

For clarity the verification covers the **continuous** interval. Use all grid points $j/3200$ between $-1$ and $1$. All breakpoints belong to this grid. On each closed subinterval the relevant polynomial has second derivative in absolute value at most
$$
       B=\sum_i i(i-1)|P_i|+2\sum_t(c_t+d_t).
$$
The difference from its linear interpolant is at most $B/(8\cdot3200^2)$ by comparing with the two parabolas of second derivative $\pm B$ vanishing at the endpoints. Every grid test strictly exceeds this error. The verifier uses integer comparisons for this step, followed by rational arithmetic for the displayed upper bounds. It made 76,812 sign checks. The coefficients were found by solving discretized linear programs and rounding with added slack on the mass terms. No assertion of optimality is needed.

