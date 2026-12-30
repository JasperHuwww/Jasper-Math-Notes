# Spectral concentration from two representations of the same missing triple

[PROOF, provisional hand proof] This argument uses [centre split §§1–3](centre-split.md), [column masks §§2–8](column-masks.md) and the abstract approximation argument in [ordered descent §§3–5](ordered-descent.md). It works with **either** one of the two centre signs. The new conditioning is on all three outer vertices. The second feature is a partial sign vector on the matching at $b$.

**Continuation.** [Opposite centres](opposite-centres.md) uses (15) to force an intermediate range at a missing centre without the prism condition in (2). It derives a criterion in terms of actual Latin octahedra.

## 1. Statement

Use the half regime, $N=o(n^3)$, $R=1+N/n^2$ with $N$ the number of four-edge sets on at most seven points. The signs $f,g,h$ are on $XY,XZ,YZ$, each part has size $n$, and $P_b:A_b\to B_b$ is the actual matching at $b\in Y$. Take the uniform triangle law
$$
       \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0 .
$$
Let $\omega=(a,b,c)$, let $m=m(\omega)$ be its multiplicity and set
$$
 \begin{split}
   W_\omega(p)&=g(p,c)g(a,P_b p),\qquad
   Q_\tau=\frac2n\sum_{p\in A_b}W_\omega(p),\\
   d_{bs}&=\frac2n\sum_{p\in A_b}f(p,s)h(s,P_b p),\\
   D_4&=\sum_i \sigma_i(g/n)^4,\qquad
   M=n^{-3}\sum_\omega m(\omega)^2 .
 \end{split}
$$
Write $g_{>u}$ for the part of $g$ above singular threshold $u$ on $g/n$, restored to original scaling. All individual vector norms and inner products are in uniform probability. A subscript $t$ denotes a column and a superscript $r$ a row.

Suppose $K_\sigma=o(1)$ for a fixed $\sigma\in\{+1,-1\}$. For any fixed $0<\delta\le1$ put $\kappa=\delta^2/10^5$. For **every** fixed $\alpha>0$ and $l_n/R\to\infty$ we have
$$
 \Pr_\tau\left(
  \begin{array}{c}
     m\ge l_n,\quad 1+d_{bs}\ge\delta,\quad Q_\tau\le\kappa,\\
     \min\{\|(g_{>(m/n)^\alpha})_t\|_2,
                         \|(g_{>(m/n)^\alpha})^r\|_2\}\le\kappa
  \end{array}\right)=o(1).                                      \tag{1}
$$
The tolerance $\kappa$ is independent of the exponent. On the first line alone $m/n\to0$ in the sense that intersecting with any $m\ge\epsilon n$ gives negligible mass. At $N=O(n^2)$ this gives, in particular,
$$
  \boxed{\quad D_4=O(n^{-\gamma})\text{ for some }\gamma>0,\quad
      D_4 M=o(1)\quad\Longrightarrow\quad
                     \liminf_n\min(K_+,K_-)>0 .\quad}             \tag{2}
$$
This extends the multiplicity range in the missing-sign result of [column masks](column-masks.md) when a polynomial spectral rate is available. The occupied sign in (2) already follows from centre split (1) at subcubic count without the polynomial rate.

## 2. Two features on one matching

Fix $b$. On $A_b$ define $D_s=\{p:f(p,s)=h(s,P_b p)\}$ and
$$
 \begin{split}
     Z_s(p)&=(f(p,s)+h(s,P_b p))/2,\\
     U_\tau(p)&=\sigma g(p,t)(f(p,s)-h(s,P_b p))/2 .
 \end{split}                                                     \tag{3}
$$
Extend both by zero off $A_b$. The first is supported on $D_s$ and the second on $A_b\setminus D_s$. Their sum is $f(p,s)$ if $g(p,t)=\sigma$ and $h(s,P_b p)$ otherwise. Let $e_\tau$ be $1/n$ times the number of entries on $A_b$ where this sum differs from $W_\omega$.

For all but $o(n^3)$ triangles,
$$
 \begin{split}
 e_\tau &= Q_\tau/4+o(1),\qquad
 |D_s|/n=(1+d_{bs})/4+o(1),\\
 |V_s|/n&=(1+d_{bs})/8+o(1),\qquad
 V_s=\{p\in A_b:F(p,s)=H(s,P_b p)=1\},\\
 \langle U_\tau,1_{A_b} f_s\rangle&=o(1).
 \end{split}                                                     \tag{4}
$$
Throughout we may use vanishing tolerances slow enough for the assertions in probability. For the first equation the positive set of $Z_s+U_\tau$ has size $n/4+o(n)$ and its negative $W$ comparisons number $o(n)$ by [centre split §2](centre-split.md), using the flip at $b$. The positive $W$ count is $|A_b|/2+nQ_\tau/4$. The two mask sizes use the common-neighbour estimates of [reverse words §5](reverse-words.md). For the last equation, at given $b,s$ the scalar product is $\sigma$ times the normalized sum of $g_t$ on the complement of $D_s$ in $A_b$. Vary $t$ and use cut discrepancy of $G$. The key $b,s,t$ determines the triangle.

Consequently on $1+d_{bs}\ge\delta$, $Q_\tau\le\kappa$, outside these exceptions,
$$
 \langle 1_{A_b}W_\omega,f_s\rangle
           \ge\delta/4-2e_\tau-o(1)>\delta/5 .                    \tag{5}
$$
The extension by zero is implicit in this formula. For every fixed $\omega$ only $o(n)$ labels $s$ can pass (5), uniformly, by the cut bound on $F$. Each occurs at most once in this fibre. There are at most $O_\epsilon(n^2)$ fibres with $m\ge\epsilon n$. This proves the claimed exclusion of linear multiplicity on the first line of (1). The same proof with $h(s,P_b p)$ in place of $f_s$ gives the corresponding positive correlation at the other input.

## 3. Dispersion on a positive part of the mask

For any positive mass of contrary triangles for the column assertion in (1), first remove the exceptions in (4) and take $m\le M_n=o(n)$ by §2. Choose $b$ supporting $\Omega(n^2)$ of them by averaging. At this $b$ there are at most $n^2$ triangles in all, by the key $s,t$. Discard fibres with fewer than a sufficiently small fixed fraction of their original $m$ entries retained. This loses at most that fraction times $n^2$ triangles.

Use roots $\omega$ weighted proportionally to their retained counts, and sample uniformly within each retained list. We may further keep **any** fixed positive fraction of the entries at each root, and restrict to any fixed positive probability of roots. Keep the root law conditioned on the latter restriction. All constants in the following atom estimates may depend on these fractions. The unconditional $s,t$ atoms are $O(n^{-2})$, and
$$
              \Pr(s\mid\omega)\le C/m,\qquad \Pr(s)=O(1/n).       \tag{6}
$$
The conditional estimate uses the uniqueness of $s$ within a fibre. Use primes for independent draws at the same root.

For a pair of representations of $\omega$, (3) gives
$$
  \left|\langle U_\tau,Z_{s'}\rangle
               -|D_{s'}\setminus D_s|/n\right|
                     \le 2(e_\tau+e_{\tau'}).                    \tag{7}
$$
To force a lower bound it suffices to use $V_{s'}\subset D_{s'}$, where $Z_{s'}=+1$. Put
$$
 d=|V_{s'}|/n,\quad
 v=\mathbb E_{s\mid\omega}|A_s\cap V_{s'}|/n,\quad
 L=\mathbb E|D_{s'}\setminus D_s|/n .
$$
We have $d\ge\delta/10$ for large $n$. On $V_{s'}\cap D_s$ we must have $F(p,s)=1$ except for errors of one of the two comparisons with $W_\omega$. Thus
$$
                \mathbb E(d-v)\le L+\kappa/2+o(1).                \tag{8}
$$

The direct occupied-set version of the argument of [fresh flip §2](fresh-flip.md) gives
$$
                       \mathbb E v^2\le2\mathbb E(d-v)+o(1).      \tag{9}
$$
Indeed at fixed $\omega,s'$ and a uniform fresh symbol $z$, draw two more independent labels $s_1,s_2$ at $\omega$. Keep each draw if $T_{s_i}z$ is defined and in $V_{s'}$, where $T_s=P_s^{-1}$. The probability of keeping both averaged over $z$ is at least $v^2$. Equal labels cost $O(1/l_n)$. For different labels, if both opposite cells in $F$ are positive this is an actual four-edge configuration. There are at most $12N$ such ordered records $(s_1,s_2,z)$, and each has probability $O(1/(n^2 l_n))$ by (6) and independence of $z$. If one opposite cell is missing, for fixed labels the number of such $z$ in that direction is at most $|V_{s'}\setminus A_{s_i}|$ by injectivity of the other matching. This costs $\mathbb E(d-v)$ in each direction. No lower bound for the probability of retaining any particular $z$ was used.

Writing $x=\mathbb E(d-v)$, either $x\ge\delta/20$ or $\mathbb E v\ge\delta/20$, so $x\ge\delta^2/800-o(1)$ by (9). Hence (7) and (8) give
$$
                \mathbb E\langle U_\tau,Z_{s'}\rangle
                 \ \ge\ \delta^2/800-3\kappa/2-o(1).             \tag{10}
$$
This lower bound is independent of all fixed fractions in (6). In particular it continues to hold if the fractions are chosen after fixing an arbitrarily small variance tolerance.


## 4. Concentration at the complementary multiplicity scale

Write $j$ for the greatest power of two at most $n/m$. It depends only on the root and its minimum tends to infinity. In (3) replace $g_t$ by $(g_{\le j^{-\alpha}})_t$ and denote the resulting vector by $\widetilde U_\tau$. This has norm at most one by orthogonal projection followed by a diagonal contraction. Since $j^{-\alpha}\ge(m/n)^\alpha$, the contrary column condition in (1) gives
$$
             \|U_\tau-\widetilde U_\tau\|_2\le\kappa .
$$
Thus the mixed lower bound with $\widetilde U_\tau$ in (10) is at least $\delta^2/1000-o(1)$.

For any fixed $\xi>0$, at each root select a fixed positive fraction of its list so both $\widetilde U_\tau$ and $Z_s$ have covariance operator norm at most $\zeta>0$. This uses the energy increment of [tensor descent §2](tensor-descent.md). For a centred scalar projection with variance above $\zeta$, split its sign. Its mean absolute deviation is at least $\zeta/2$, and each side has mass at least $\zeta/8$. The increase of the sum of squared mean norms in some child is at least $\zeta^2/4$, and the sum is at most two. The depth is thus bounded. By §3 applied to any positive fraction of roots, the resulting conditional mixed mean is at least $\delta^2/2000$ except on a vanishing fraction of roots. Conditional independence gives variance at most $2\zeta$ for the mixed product. Choose $\zeta$ small in terms of $\xi,\delta$. We have constructed a single law with
$$
  p_\omega(s)\le C_\xi j/n,\qquad
  \Pr(s,t)\le C_\xi/n^2,\qquad
  \Pr(\langle\widetilde U_\tau,Z_{s'}\rangle<\lambda)
    \le \xi+o(1),\qquad \lambda=\delta^2/4000 .                   \tag{11}
$$
Neither $\lambda$ nor $\kappa$ depends on $\xi$.

Choose an integer $r_0$ with $\Delta=1/r_0$ and $3\Delta<2\alpha$. Allow a list for each $s,j$ of $O_\Delta(1+\log j)$ projections on $X$ of ranks at most $\lceil j^{3\Delta}\rceil$. Then even choosing $B$ among those projections according to the entire first occurrence,
$$
                      \mathbb E\|B\widetilde U_\tau\|^2=o(1).      \tag{12}
$$
Indeed at fixed $b,s,j$ the multiplier of the low column in (3) is fixed. The uniform column covariance of $g_{\le j^{-\alpha}}$ has operator norm at most $j^{-2\alpha}$ in the uniform-probability normalization. Apply the atom estimate in (11), summing over all possible projections and then all dyadic $j$. The cost is
$O_{\xi,\Delta}(\sum_j(1+\log j)j^{3\Delta-2\alpha})=o(1)$.

We spell out the reduction from [ordered descent §§3–5](ordered-descent.md) in this simpler case. Its output index is now $s$ at **fixed** $b$, its second vector $Z_s$, and all indices in one fibre have the same $j$. Let $\pi$ denote the marginal law of $s$. For every unit-ball feature map $Y_s$ put $P Y(\omega)=\mathbb E(Y_s\mid\omega)$. At exponent $\beta$ approximate $P Y$ in root $L^2$ to error $e$ by $\sum_d\pi(d)L(\omega,d)Y_d$, requiring
$$
       \mathbb E_\omega j^{-\beta-\Delta}\sum_d\pi(d)L(\omega,d)^2
                  \le C .                                        \tag{13}
$$
At $\beta=1$ the error is zero with $L=p_\omega/\pi$ on the support, since $p_\omega\le C_\xi j/n$ and $\mathbb E_\omega p_\omega=\pi$. For any positive $\beta$, if the residual off the first $\lceil j^\beta\rceil$ directions of the uncentred $\pi$ covariance of $Y$ has conditional mean of root $L^2$ norm at most $e$, this suffices. Use the coefficients of [tensor descent (6)](tensor-descent.md) for the complementary projection. At each fixed $j$, the mean squared coefficient cost restricted to this scale is at most $\lceil j^\beta\rceil$ by dropping the scale restriction on the nonnegative sum of squared conditional coordinates. Sum with the weights in (13) over dyadic scales.

For the step from $\beta$ to $\gamma=\beta-\Delta$, let $Q_j^Y$ project off the first $\lceil j^\gamma\rceil$ covariance directions of $Y$, and use $Q_j^Y=1$ at $\gamma=0$. Consider
$$
     I=\mathbb E\langle \widetilde U_\tau,Z_{s'}\rangle
                       \langle Q_j^Y Y_s,Y_{s'}\rangle^2 .
$$
By (11), conditional independence and Jensen,
$$
     I\ge\lambda\big(\mathbb E\|Q_j^Y P Y\|^2\big)^2
                                      -(1+\lambda)\xi-o(1).
$$
For each $s,j$ use $B$ projecting onto the first $\lceil j^{3\Delta}\rceil$ directions of
$$
    W_{s,j}^Y=\sum_d\pi(d)\langle Q_j^Y Y_s,Y_d\rangle^4
                                                    Z_d\otimes Z_d .
$$
Its trace is at most $j^{-\gamma}$ by the residual covariance bound on $Y$ (or by boundedness when $\gamma=0$). Thus the residual operator norm is at most $j^{-\beta-2\Delta}$. Remove $B\widetilde U_\tau$ at cost $o(1)$ by (12). Apply (13) with the map $d\mapsto Z_d\otimes Y_d\otimes Y_d$ to replace its conditional mean at cost at most $e$. The expression with coefficients is bounded in absolute value by
$$
 \sqrt C\left(\mathbb E j^{\beta+\Delta}
    \langle (1-B)\widetilde U_\tau,W_{s,j}^Y(1-B)\widetilde U_\tau\rangle
          \right)^{1/2}\le\sqrt{C\mathbb E j^{-\Delta}}=o(1).
$$
This proves the required residual bound with new error at most $(((1+\lambda)\xi+e)/\lambda)^{1/4}+o(1)$. Iterate $r_0$ times from zero error. Choose $\xi$ before selection small enough that the final bound is below $1/2$, possible by continuity at zero. At exponent zero the constant feature one gives norm one. This contradiction proves the column assertion. Interchange $X,Z$ for the row assertion, since the centre bit, $m,d_{bs},Q$ are preserved and $t$ becomes $r$ in the dual notation.

## 5. From two scales to the centre signs

For either fixed $\sigma$ with $K_\sigma=o(1)$, the bounded-multiplicity exclusion of [column masks §7](column-masks.md) holds unchanged. Indeed $Q=o(1)$ in triangle mean there by [centre split (3a)](centre-split.md), so (4) gives the same factorization on $D_s$ independently of $\sigma$. In particular for every $\eta_n\downarrow0$ and every fixed $K$ we have
$$
                  \Pr_\tau(m\le K,\ d_{bs}\ge-\eta_n)=o(1).       \tag{14}
$$

Now assume $N=O(n^2)$ and $D_4=O(n^{-\gamma})$. Choose $0<4\alpha<\gamma$. The high singular modes of $g/n$ above $n^{-\alpha}$ have total squared mass at most $n^{2\alpha}D_4=o(1)$. The sampled $t$ has atoms $O(1/n)$ and $(m/n)^\alpha\ge n^{-\alpha}$. Thus the high norm in (1) tends to zero in probability. Applying (1) with $\delta=1/2$ and using (14) with a slowly growing cutoff $l_n$ gives, for $\kappa_0=1/400000$,
$$
        \Pr_\tau(d_{bs}\ge-\eta_n,\ Q\le\kappa_0)=o(1).            \tag{15}
$$
For a slowly decreasing $\eta_n$ the first event alone has probability at least $(1+\mathbb E|d_{bs}|)/2-o(1)$ by the skew calculation of [column masks §8](column-masks.md). All these estimates permit restriction to $b,s$ in the same fixed positive-density subset, changing the expectation of $|d_{bs}|$ to the corresponding conditional expectation. The triangle count within such a subset $S$ is $(1/8+o(1))n|S|^2$.

The full outer array has $n^{-3}\sum_\omega Q_\omega^2\le4D_4$ by centre split (3a). Thus
$$
 \Pr_\tau(Q>\kappa_0,\ mD_4\le u)\le(32+o(1))u/\kappa_0^2.         \tag{16}
$$
Combining (15) and (16) gives an iterated lower tail on $mD_4$ on the indicated label pairs. In particular $D_4 M=o(1)$ would contradict $\mathbb E_\tau m=(8+o(1))M$. This proves (2) by passage to subsequences.

The proof of (15) only needs vanishing mass of the high singular modes above $n^{-\alpha}$ for **one** fixed positive exponent. More generally, if $D_4 M=o(1)$ and one centre sign vanishes at quadratic count, then (1), (14) force a fixed positive amount of singular mass in the first $n^{o(1)}$ directions of $g/n$ by a slow diagonal argument. This does not exclude subpolynomial concentration, nor does it control all the large-$Q$ occurrences. These results concern three-step reversals and do not give a four-edge witness at arbitrary positive density.


[DATA] [check_codex_fibre.py](code/check_codex_fibre.py) checked 12,135 systems, 106,240 branch cells, 28,914 mixed comparisons (2,304 off the diagonal) and 13,305 activation tests, including 657 tests at multiple representations. These check the finite identities and error charges, not the limiting concentration assertion.
