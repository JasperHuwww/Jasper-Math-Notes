# Divergence at the complementary spectral scales

**Main result, §7.** Vanishing three-step probability at $N=O(n^2)$ requires $\liminf n\min(D(f),D(h))^2D(g)>0$. The stronger local statement is (14), with a spectral consequence in §7.4. This uses the positive mixed test in [intermediate scales §3.1](../intermediate-scales.md) on selected, ordered sublists. Section 8 applies the preliminary lower estimate directly at comparable local partner counts.

**Earlier step, §§5–6.** The product $mD(g)$ diverges in probability, and $n\min(D(f),D(h))D(g)\to\infty$ when $K_3^Y=o(1)$ and $N=O(n^2)$ in the half regime. This uses the positive mixed test in [intermediate scales §3.1](../intermediate-scales.md) on selected sublists. Sections 1–4 record the earlier conditional interval and the selection lemma. The stronger argument now excludes the hypotheses of that interval. Only the selection paragraph of §2 and the elementary list upper bound in §1 are needed from those sections.

## Preliminary interval

[PROOF, provisional hand argument] Work with the notation of [overlay moments](overlay-moments.md) in the one-colour half regime, $N=O(n^2)$ and $K_3^Y=o(1)$. Write $D(J)=\sum_i\sigma_i(J/n)^4$ for a sign matrix $J$ on two parts. Thus $n^2D(J)$ is the sum of squared normalized pair correlations of its columns, or equally of its rows. Fix a positive-mass family of triangles on which the outer multiplicity $m$ is uniformly $o(n)$. Such a family must exist by [active gap](../active-gap.md). Use $Q=Q_Y$ on it.

**Claim.** If $nD(f)D(g)=O(1)$ or $nD(h)D(g)=O(1)$, then on this family in probability
$$
                         3/7-o(1)\le Q\le3/5+o(1).                \tag{1}
$$
If both products are bounded the lower bound is $1/2-o(1)$. This is a conditional improvement of the interval in [visible pivots §7](visible-pivots.md). There is no assumption of a bound on the leading singular value at the square-root scale.

## 1. Sizes of the lists

Let $L=1/D(g)$. We have $L\to\infty$ by cut discrepancy. We can restrict to arbitrarily high fixed probability on the given family with
$$
                            c L\le m\le C L                       \tag{2}
$$
for constants depending on the probability loss. For the lower bound use [nested rectangles (1)](../nested-rectangles.md), since $D(g)\ge1/n$ and $N=O(n^2)$. This also forces $L=o(n)$.

For the upper bound take the $f$ hypothesis, so $nD(f)=O(L)$, or use the $h$ hypothesis dually. For a fixed outer triple $(a,b,c_*)$ define $S$ to be its $m$ distinct internal labels $s$, and put
$$
 A_b=\{p:F(p,b)=1\},\quad B_b=P_b A_b,\quad
 U=\{p\in A_b:g(p,c_*)\ne g(a,P_b p)\},\qquad V=P_b U.
$$
Here $P_b$ is the actual matching. Uniformly after deleting negligible mass we have $Q\le7/9+o(1)$ by [activation cap](activation-cap.md), $Q\ge0.21$ by [overlay moments §5](overlay-moments.md), and $|U|/n=(1-Q)/4+o(1)\ge1/18-o(1)$. Also, except for $o(m)$ labels on a typical such triple, $F(\cdot,s)$ misses all but $o(n)$ rows of $U$, and $H(s,\cdot)$ misses all but $o(n)$ symbols of $V$. This follows from [reverse words (6)](../reverse-words.md) by Markov twice. We may always work with the unrestricted conditional list at a chosen outer triple, since the bounds used to choose triples depend only on the outer triple. In proving (1) any positive mass violating one of the proposed inequalities may first be enlarged to all representations at those outer triples.

Fix a small absolute $\alpha=1/25$. After these deletions every surviving sign column $f_s$ has inner product at least $\alpha$ with $-1_U$ and similarly $h(s,\cdot)$ with $-1_V$. For a fixed $\gamma=\alpha^2/2$ and any small fixed probability loss, discard a small fixed fraction of all $s$ so every retained $f_s$ has at most $O(L)$ partners of correlation at least $\gamma$, including itself. This uses Markov and $nD(f)=O(L)$. If using both hypotheses impose both partner bounds. The marginal of $s$ is diffuse, so except on the allowed loss, at least $m/2$ labels of $S$ remain after the deletions. The average pair correlation of their $f$ columns is at least $\alpha^2$ by projection. Each column has only $O(L)$ partners contributing more than $\gamma$, so $m=O(L)$. This proves (2). The $h$ proof uses the rows of $h$ throughout.

## 2. Selecting a sublist and testing it at a dependent column

We use two elementary observations. They are stated with constants fixed before $n$ tends to infinity.

**Selection.** A probability distribution on a list of unit vectors all having inner product at least $\alpha$ with the same vector of norm at most one has a sublist of mass bounded below on which the probability of pair correlation below $\gamma$ is at most any prescribed $\xi>0$. This works simultaneously for two such systems of unit vectors on the same labels, with separate witnesses. The mass bound depends only on $\alpha,\xi$ and the number of systems.

Indeed let $\mu$ be the current mean in a violating system. For independent draws $u,v$ we have $\|\mu\|^2\ge\alpha^2$ and $\mathbb E(\langle u,v\rangle-\|\mu\|^2)^2\ge \xi\gamma^2$. Expanding as $\langle u-\mu,v\rangle+\langle \mu,v-\mu\rangle$ shows some unit direction has projection variance at least $\xi\gamma^2/4$. Split by the sign of the centred projection in that direction. Its expected absolute value is at least $\xi\gamma^2/8$ since its absolute value is at most two. The mean increase of squared norm of the mean on splitting, weighted by the two masses, is at least $(\xi\gamma^2/8)^2$, by the variance of the two conditional projection means. Both masses are at least $\xi\gamma^2/32$, using equality of the two signed first moments. The sum of squared norms of the means over all systems gains at least this squared increment in some child, since the other system cannot decrease in weighted mean. Iterate in that child. The sum is bounded by the number of systems, proving the assertion. This argument also allows nonuniform original weights.

**Testing.** Consider lists at random roots including the index $b$, and take a fixed $k$ independent labels $s_1,\ldots,s_k$ given the root, with the selected list law. Suppose
$$
        \Pr(b=\beta,s_1=i_1,\ldots,s_k=i_k)
                    \le C_k/(n^2 M^{k-1}).                       \tag{3}
$$
If each retained label has at most $O(M)$ high partners and the low-pair probability is at most $\xi$, then for any subsets $U(i_1,\ldots,i_k)$ of rows specified solely by the tuple,
$$
    \mathbb E \left| n^{-1}\sum_{p\in U(s_1,\ldots,s_k)} f(p,b)\right|
                           \le (k-1)\xi+o(1).                    \tag{4}
$$
Indeed, apart from probability at most $(k-1)\xi$, all the other entries are high partners of the first, so at most $n\,O(M)^{k-1}$ tuples occur. For each tuple, the sum of the absolute discrepancies over $b$ is $o(n)$ uniformly by the cut bound on $F$. Apply (3). The same holds for bounded tests in $[-1,1]$ in place of indicators. For symbol tests on $h(b,\cdot)$ the proof uses the cut bound on $H$. There is no claim of independence of the whole conditional list from $b$.

## 3. Internal labels give the lower bound

Suppose on a positive mass of triples $Q$ is below the asserted lower bound by a fixed margin. Trim as in §1 while retaining positive mass. With the uniform conditional law on the surviving labels use selection at each outer triple in the system or systems satisfying the spectral hypothesis. Its new density relative to the original uniform law on $S$ is bounded at fixed $\xi$. Then (3) holds with $M=L$: a given $b,s_1$ admits at most $n$ triangles, and further draws have atom bounds $O_\xi(1/L)$ by (2). Also the mean sizes of each matching, its two parts in and out of $A_b$, and its corresponding two output parts relative to $B_b$ are $n/2,n/4,n/4,n/4,n/4$ up to $o(n)$ errors in mean absolute value. This follows by cut counting on the diffuse pair $b,s_1$, before or after selection.

For each triple write $p_x,q_z$ for the probabilities of membership in the matching of a sampled internal label. Put $P=n^{-1}\sum_x p_x^2$ and $R=n^{-1}\sum_z q_z^2$. The overlay inequalities give $2\mathbb E P+\mathbb E R\le1+o(1)$ and its transpose. Indeed the pair atoms on $s_1,s_2$ are $O_\xi(1/(nL))$ and repeats cost $O_\xi(1/L)$, so actual both-positive failures are negligible at $N=O(n^2)$ by the argument of [overlay moments §4](overlay-moments.md).

On $A_b$ the mass $1/4+o(1)$ is supported up to negligible loss on a set of size $(1+Q)n/4+o(n)$ by the common missed region $U$. Thus $n^{-1}\sum_{x\in A_b}p_x^2\ge1/(4(1+Q))-o(1)$ in mean, and the same holds for symbols on $B_b$. On the complementary halves each lower bound is $1/8-o(1)$. If the $f$ hypothesis holds use (4) at $k=2$ on the common input set of the two labels. This gives
$$
 \mathbb E\left|P-2n^{-1}\sum_{x\in A_b}p_x^2\right|\le \xi+o(1),
$$
by conditional averaging. Hence $\mathbb E P\ge\mathbb E[1/(2(1+Q))]-\xi-o(1)$. Similarly the $h$ hypothesis improves the bound for $R$. With only the first hypothesis, $2P+R$ therefore gives
$$
                 \mathbb E\frac{5}{4(1+Q)}+\frac18\le1+2\xi+o(1).
$$
This contradicts $Q<3/7$ by a fixed margin when $\xi$ is sufficiently small. The one-sided $h$ case uses the transpose. With both hypotheses the inequality is $\mathbb E[3/(2(1+Q))]\le1+3\xi+o(1)$, giving the lower bound $1/2$.

## 4. Outer symbols give the upper bound

Suppose a positive mass violates $Q\le3/5$ by a fixed margin $\epsilon>0$. Trim as in §1. Put $M=n/L=nD(g)$, which tends to infinity. Discard a sufficiently small fixed fraction of symbols so that the retained $g$ columns have at most $O(M)$ high partners each, at threshold $\gamma$. This loses only a small mass of triangles by the diffuse symbol marginal. Keep only holes $a,b$ with at least $\delta n$ of the remaining triangles, for sufficiently small fixed $\delta>0$. There are still $\Omega(n^3)$ triangles. For each such hole give $c$ the conditional distribution of the outer symbol at a uniform remaining triangle. Its atoms are at most $C/(\delta M)$ by (2). All these $g_c$ have inner product at least $(3/5+\epsilon)/2$ with the common vector $1_{A_b}g(a,P_b\cdot)$.

Keep the root distribution induced by these triangles and apply selection at each hole with parameter $\xi$. Then (3) holds for draws of symbols with the present $M$: $(b,c_1)$ was diffuse by the triangle multiplicity at a fixed pair, and all later draws have conditional atom bounds $O_{\xi,\delta}(1/M)$. In particular two draws repeat with probability $o(1)$ and have atoms $O_{\xi,\delta}(1/(nM))$. The estimates below first send $n$ to infinity for fixed parameters.

Put $\theta_p=\Pr(G(p,c)=1\mid a,b)$ for the selected law. For $r\in[0,1]$ set $\varphi_r(x)=(x-r)_+$. For a fixed integer $k$ use as a tuple test in (4) the function
$$
             p\longmapsto
          \varphi_r\left(k^{-1}\sum_{j=1}^k G(p,c_j)\right).
$$
In (4) one may take the supremum over $r$ **inside** the expectation at cost at most a factor $k+1$ on the $o(1)$ term: for each tuple the maximum occurs at one of $0,1/k,\ldots,1$ by piecewise linearity. On bad tuples just use one. The conditional mean of this function differs from $\varphi_r(\theta_p)$ by at most $1/(2\sqrt{k})$ uniformly in $r,p$, by the binomial variance bound and the Lipschitz property. Thus
$$
 \mathbb E\sup_{0\le r\le1}
      \left|n^{-1}\sum_p f(p,b)\varphi_r(\theta_p)\right|
                    \le (k-1)\xi+1/(2\sqrt{k})+o(1).             \tag{5}
$$

Write $A^+=\{p\in A_b:g(a,P_b p)=1\}$. By the cut and degree estimates at the diffuse pairs $(a,b),(b,c)$ as in [activation cap (2)](activation-cap.md),
$$
       |A^+|/n=1/4+o_{L^1}(1),\qquad
       n^{-1}\sum_{p\in A^+}\theta_p
                      \ge(1+3/5+\epsilon)/8-o_{L^1}(1).
$$
Let $J$ be the $\lfloor n/2\rfloor$ rows of largest $\theta$ at each root and put $v=n^{-1}\sum_{p\in J}\theta_p$. If $r$ is a median threshold for this list,
$$
  v=r/2+n^{-1}\sum_p\varphi_r(\theta_p)+O(1/n).
$$
On the other hand
$$
 n^{-1}\sum_{p\in A^+}\theta_p
       \le r|A^+|/n+n^{-1}\sum_{p\in A_b}\varphi_r(\theta_p).
$$
Double this last bound and use (5). We obtain
$$
           \mathbb E v\ge 2/5+\epsilon/4
                           -(k-1)\xi-1/(2\sqrt k)-o(1).           \tag{6}
$$

Apply the restricted output count of [overlay moments (8)](overlay-moments.md) to the matchings labelled by $c$ from $Y$ to $X$, retaining outputs in $J$ with no input split. The same atom estimate gives expected normalized both-positive error $O_{\xi,\delta}((1+N/n^2)/M)=o(1)$. At each root the expected normalized common input count is at least $v^2$. The upper bound from missing crosses is $2(v-2v^2)+o(1)$ in mean. Jensen gives $\mathbb E v\le2/5+o(1)$, contradicting (6) by first choosing $k$ large and then $\xi$ small. Thus (1) follows.

The extra scale hypothesis was used to control the number of partners at each of the two reciprocal list sizes. Without it (3) alone does not allow the discrepancy test on a tuple chosen using $b$.

## 5. A local divergence theorem

The following argument strengthens the preliminary result and does not assume either spectral product bounded. We use the selection lemma of §2 on the **outer symbols**, and the mixed test of [intermediate scales §3.1](../intermediate-scales.md) on the newly selected list. The order of these steps matters.

Write
$$
          d_Z(c)=\#\{c':\langle g_c,g_{c'}\rangle\ge 1/200\}
$$
including $c$ itself. Define $d_X(a)$ in the same way for rows of $g$. For any $M_n=o(n)$ and any fixed $C>0$, we claim
$$
    \Pr_\tau\{m\le M_n,\ m\min(d_X(a),d_Z(c))/n\le C\}=o(1).      \tag{7}
$$
Here $\tau$ is a uniform triangle in the half regime with $N=O(n^2)$ and $K_3^Y=o(1)$. The proof uses only the $Q\ge1/5-o(1)$ lower bound on this branch, in fact $Q\ge1/5$ after negligible omissions by [overlay moments §5](overlay-moments.md).

### 5.1. A list with almost all pairs positively correlated

By duality suppose there is a positive mass of triangles with $m\le M_n$, $m d_Z(c)\le Cn$ and $Q\ge1/5$. Retain them and discard holes $a,b$ supporting fewer than $\rho n$ retained triangles, for a sufficiently small fixed $\rho>0$. At least $\Omega(n^2)$ holes remain. Draw a uniform remaining hole, and initially draw a uniform retained triangle there.

At fixed $a,b$ put $w(p)=g(a,P_b p)$ on $A_b$. Each possible column $g_c$ has inner product at least $1/10$ with $1_{A_b}w$. Apply the selection lemma of §2 with $\alpha=1/10$ (so $\gamma=1/200$) and $\xi=10^{-6}$. Keep the hole law unchanged. At each hole the selected sublist still has at least $\kappa_0 n$ triangles for some fixed $\kappa_0>0$, possibly very small. Take two independent draws there, denoting their internal labels and outer symbols by $s,c$ and $s',c'$. The conditional probability of $\langle g_c,g_{c'}\rangle<1/200$ is at most $\xi$.

A specified $s$ determines the entire triangle at $a,b$. Thus conditional $s$ atoms are $O(1/n)$, and each individual triangle has probability $O(n^{-3})$. In particular $(b,c)$ has atoms $O(n^{-2})$, and $(b,s,c)$ has atoms $O(n^{-3})$: the last triple determines $r$ from $s,c$, then $t$ from $r,b$ and finally $a$ from $s,t$. For a given output $z$ at this hole the conditional atom is at most
$$
                \frac1{\kappa_0}\min\{M_n/n,\ C/d_Z(z)\}.        \tag{8}
$$
All implicit constants in error estimates may depend on the fixed selection. We will not multiply the exceptional probability $\xi$ by its reciprocal mass.

### 5.2. A positive lower bound independent of the retained fraction

Consider the mixed quantity
$$
       I=\mathbb E\, n^{-1}\sum_{p\in A_b}
                          f(p,s)g(p,c)g(p,c').                   \tag{9}
$$
We check the lower bound with explicit constants. At a fixed hole write
$$
        q(p)=w(p)\mathbb E_s g(p,c),\qquad
                  \theta(p)=\Pr_s(G(p,c)=1).
$$
All conditional expectations use the selected sublist. On $A_b$, $u=w(p)g(p,c)$ equals one on $F(p,s)=1$ outside negligible mass by [reverse words (6)](../reverse-words.md). Thus $u+f(p,s)u=1+f(p,s)$ up to negligible mean error there. At each fixed hole $\mathbb E_s f(p,s)=o_{L^1(p)}(1)$ uniformly, by cut discrepancy of $F$ and the fixed conditional atom bound on $s$. Consequently on $A_b$,
$$
        w(p)\mathbb E_s f(p,s)g(p,c)=1-q(p)+o_{L^1}(1),
                    \qquad \mathbb E\, n^{-1}\sum_{p\in A_b}q(p)_-=o(1).
$$
The second claim follows from the first since the left side in the first is at most one. Conditional independence now gives $I=\mathbb E\,n^{-1}\sum_{A_b}q(1-q)+o(1)$.

Let $A^+=\{p\in A_b:w(p)=1\}$. In mean $|A^+|/n=1/4+o(1)$ by the diffuse hole law and cut estimates, and
$$
     \mathbb E\, n^{-1}\sum_{A^+}q
       =\tfrac14\mathbb E Q+o(1)\ge1/20-o(1).
$$
Indeed expand $1_{w=1}$ and use the diffuse $b,c$ law and the cut estimate on $\sum_{A_b}g(p,c)$. Hence $D=\{p\in A^+:q(p)\ge1/20\}$ has mean relative size at least $3/80-o(1)$. On it $\theta=(1+q)/2$, so $v=n^{-1}\sum_D\theta$ satisfies $\mathbb E v\ge1/64-o(1)$.

Take the two matchings from $Y$ to $X$ labelled by $c,c'$ and retain only outputs in $D$. Their mean common input count divided by $n$ is at least $\mathbb E v^2$. The probability of a repeated symbol is $O(M_n/n)=o(1)$ by (8). The joint atoms of $c,c'$ are $O(M_n/n^2)$, so both-positive comparisons of distinct symbols cost $O(M_n N/n^3)=o(1)$ after division by $n$. Thus the missing-cross estimate as in [overlay moments §5](overlay-moments.md) gives
$$
      1/4096-o(1)\le\mathbb E v^2
             \le 2\mathbb E\,n^{-1}\sum_D\theta(1-\theta)+o(1).
$$
On $D$ we have $q(1-q)\ge\theta(1-\theta)/10$, since $\theta(1-\theta)=(1-q^2)/4$ and $q\ge1/20$. Off $D$ within $A_b$ the negative contribution of $q(1-q)$ is negligible by the negative-part bound. This proves
$$
                            I\ge1/81920-o(1),                     \tag{10}
$$
with a leading constant independent of $\kappa_0$.

### 5.3. The contradictory upper bound

Pairs of correlation below $1/200$ contribute at most $\xi$ to (9), since each normalized test is bounded by one. For the other pairs we have the joint atom bound
$$
                 \Pr(b,s,c,c')\le C_1/(n^3 d_Z(c'))               \tag{11}
$$
from the first triple bound and the second draw in (8). At fixed $b,c,c'$,
$$
       \sum_s\left|n^{-1}\sum_p F(p,b)g(p,c)g(p,c')f(p,s)\right|
                         =o(n)
$$
uniformly by the cut discrepancy of $F$. For each $c'$ there are exactly $d_Z(c')$ possible high partners $c$, cancelling the denominator in (11). Summing over $b,c'$ gives $I\le\xi+o(1)$, contradicting (10). This proves (7). No comparison of the partner counts of $c$ and $c'$ was needed. In particular there is no dyadic loss.

## 6. Consequences for fourth moments

The existence of a positive-mass family with $m\le M_n=o(n)$ and (7) imply $nD(g)\to\infty$. More explicitly, on **any** such family,
$$
                         mD(g)\longrightarrow\infty
                              \quad\text{in probability}.         \tag{12}
$$
Indeed the mean of $d_Z(c)$ under the triangle law is $O(nD(g))$ by the diffuse $c$ marginal and the definition of the fourth sum. If $mD(g)$ stayed bounded on a positive subfamily, trim to $d_Z(c)\le C_2 nD(g)$ at the cost of less than half that mass, then contradict (7). This proves (12), and $m\le n$ gives $nD(g)\to\infty$. In fact (12) holds on **all triangles**: any fixed upper bound on $mD(g)$ now implies $m=o(n)$.

Finally on any positive-mass sublinear family the argument of §1 gives, after arbitrarily small fixed probability loss,
$$
                    m=O(nD(f)),\qquad m=O(nD(h)).
$$
For this step use partner bounds at scales $nD(f)$ and $nD(h)$ themselves by Markov, without assuming either product bounded. The common missed regions of density at least $1/18-o(1)$ give the same projection lower bounds as in §1. Thus (12) yields
$$
                       n\min\{D(f),D(h)\}D(g)\to\infty.           \tag{13}
$$
Equivalently, if this product stays bounded then $\liminf K_3^Y>0$ in the half regime with $N=O(n^2)$, by applying the contradiction on any subsequence with $K_3^Y\to0$. This strengthens the small-product criterion of [nested rectangles §5](../nested-rectangles.md) in this configuration-count range. For example $D(f),D(g)=O(n^{-1/2})$ suffice irrespective of $D(h)$. The proof does not exclude diverging products, and positivity of $K_3^Y$ is not itself a four-edge configuration.

## 7. A second partner count and a cubic condition

The basic selection can be used one more time in the count, without requiring that the spectral scales be comparable. Fix $\lambda=10^{-6}$ and define
$$
      d_F(s)=\#\{s':\langle f_s,f_{s'}\rangle\ge\lambda^2/2\},
      \qquad
      d_H(s)=\#\{s':\langle h^s,h^{s'}\rangle\ge\lambda^2/2\}.
$$
Include self-partners. For any $M_n=o(n)$, the following three variables stay away from zero in probability on $m\le M_n$:
$$
           \frac{m\,d_F(s)d_Z(c)}{n^2},\qquad
           \frac{m\,d_H(s)d_X(a)}{n^2},\qquad
           \frac{\min(d_F(s),d_H(s))}{m}.                        \tag{14}
$$
This means that the iterated upper limit of the original triangle probability of $m\le M_n$ and any displayed variable $\le\epsilon$ is zero as $\epsilon\downarrow0$. This is a joint assertion for the same triangle.

### 7.1. A weighted list inequality

For every vector $v$ of normalized norm at most one,
$$
            \sum_{s:|\langle f_s,v\rangle|\ge\lambda}
                             \frac1{d_F(s)}\le4/\lambda^2 .        \tag{15}
$$
For each of the two signs restrict the graph of high partners, omitting loops, to that part of the list. An independent set of size $k$ has average vector of squared norm at most $1/k+\lambda^2/2$, and at least $\lambda^2$ by projection onto $v$. Thus $k\le2/\lambda^2$. In a uniform ordering take each vertex that precedes all its neighbours in the restricted graph. This is an independent set, with inclusion probabilities at least $1/d_F(s)$. Add the two bounds. The row version for $h$ is identical.

In the notation of §1, except on vanishing triangle mass at $m\le M_n$ we have $|U|\ge n/19$ by [activation cap](activation-cap.md) and $|\langle f_s,1_U\rangle|\ge1/25$ by [reverse words (6)](../reverse-words.md). Apply (15) at the outer triple. Among the nonexceptional representations at most $4\epsilon m/\lambda^2$ can have $d_F(s)\le\epsilon m$. Use $V$ and the $h$ version too. This proves the last assertion of (14).

### 7.2. Sorting two lists before the mixed test

Suppose the first assertion fails. Restrict on a subsequence to a positive mass at
$$
            m\le M_n,\qquad m\,d_F(s)d_Z(c)\le\epsilon_n n^2,
              \qquad Q\ge1/5,\quad \epsilon_n\to0 .
$$
No closure of this family under resampling $s$ at a fixed outer triple is required. Repeat §5.1 with the same $\alpha,\gamma,\xi$. At each retained hole order the selected occurrences by increasing $d_F(s)$. Take the first draw from the bottom half and the second from the top half independently. If odd, omit the middle item. Both lists have at least a constant times $n$ occurrences, and
$$
             d_F(s)\le d_F(s'),\qquad
       \Pr(\langle g_c,g_{c'}\rangle<1/200)\le4\xi+o(1).
$$
The second inequality holds because the ordered rectangle of the two halves has relative mass $1/4+o(1)$ in the original product of the selected list.

The lower bound (10) still holds for the new $I$ in (9). To check this, put $q_i,\theta_i$ for the functions of §5.2 on the two lists. Each $q_i$ has negligible negative part on $A_b$, and
$$
       I=\mathbb E\, n^{-1}\sum_{p\in A_b}(1-q_1(p))q_2(p)+o(1).
$$
Use $D=\{p\in A^+:q_2(p)\ge1/20\}$, which still has mean relative size at least $3/80-o(1)$. Now take $v=n^{-1}\sum_D\theta_1(p)$. Since $\theta_1=(1+q_1)/2$ on $D$, $\mathbb E v\ge1/64-o(1)$. Apply the activation estimate to two independent draws **both from the first list**, with this fixed $D$ at each hole. Only the bound $O(M_n/n)$ for the conditional symbol atoms is needed, and both-positive costs are still negligible. On $D$,
$$
             (1-q_1)q_2\ge(1-q_1)/20
                         \ge\theta_1(1-\theta_1)/10.
$$
This proves $I\ge1/81920-o(1)$ as before.

### 7.3. Upper bound with the degree of the first label

The new joint atoms obey
$$
       \Pr(b,s,c,c')\le
                \frac{C_3\epsilon_n}{n^2 d_F(s)d_Z(c')}.          \tag{16}
$$
Indeed $b,s,c$ specify the first triangle, whose mass is $O(n^{-3})$. At the given hole every second occurrence giving $c'$ has $m'=m(a,b,c')$ with
$$
    m'\le\epsilon_n n^2/(d_F(s')d_Z(c'))
                     \le\epsilon_n n^2/(d_F(s)d_Z(c')).
$$
There are at most $m'$ such occurrences, with conditional mass $O(1/n)$ each. This proves (16).

Discard from the upper estimate for (9) all low pairs of $g$ columns at cost at most $4\xi+o(1)$ and tests of absolute value below $\lambda$ at cost at most $\lambda$. At fixed $b,c,c'$ use (15) with $v=F(\cdot,b)g_c g_{c'}$. At fixed $c'$ the number of high possibilities for $c$ cancels $d_Z(c')$. The remaining $b,c'$ have at most $n^2$ possibilities. Thus
$$
           I\le4\xi+\lambda+O(\epsilon_n/\lambda^2)+o(1),
$$
contradicting $4\xi+\lambda=5\cdot10^{-6}<1/81920$. This proves the first assertion of (14). Interchange $X,Z$ for the second.

### 7.4. Consequences

The means of the four partner counts are bounded by absolute multiples of $nD(f),nD(h),nD(g),nD(g)$ respectively under the original triangle law. This follows by the one-coordinate marginal bounds and the sum of squared correlations. On a positive-mass sublinear family discard a sufficiently small fixed mass so all these upper bounds hold pointwise with a larger fixed constant and (14) has fixed positive lower bounds. We obtain, simultaneously,
$$
        m\min(D(f),D(h))D(g)\gg1,\qquad m\ll n\min(D(f),D(h)).
$$
In particular
$$
               \liminf_n n\min(D(f),D(h))^2D(g)>0                 \tag{17}
$$
is necessary for $K_3^Y=o(1)$ when $N=O(n^2)$. In this regime $n\min(D(f),D(h))^2D(g)=o(1)$ is sufficient for $\liminf K_3^Y>0$. For instance it suffices that $D(f),D(g)=o(n^{-1/3})$, with no further rate on $D(h)$. The one-sided label and symbol bounds in (14) contain more information than (17).

Here is a spectral formulation following [intermediate scales §4](../intermediate-scales.md). For any sign matrix $J$ with a column $u$ having $d$ partners at threshold $\beta$, its projection onto the left singular space with normalized singular values above $(\beta/4)\sqrt{d/n}$ has norm at least $\beta/2$. Otherwise the low projection has inner product at least $\beta/2$ with every partner, contradicting the sum of squares bound $n(\beta/4)^2(d/n)$ on that low space. Use the transposed assertion for rows. On a common positive-mass family (14) gives $d_F(s)^2 d_Z(c),d_H(s)^2 d_X(a)\gg n^2$. Among $d_F,d_H$ take the smaller one and restrict to a positive-mass subfamily with the same minimizing side. More directly, take a median $d_*$ of their minimum there. On the upper half both have $\ge d_*$ partners. On the lower half the $g$ partner count corresponding to the minimizing side is $\gg n^2/d_*^2$; at least one of the two orientations supplies this on positive mass. By diffuseness of the individual marginals and the projection argument, each of $f,h$ has a fixed positive fraction of squared singular mass above $c\sqrt{d_*/n}$ and $g$ above $c\sqrt n/d_*$. Thus for independent draws $\Lambda_J$ from the singular values of $J/n$ weighted by their squares, there are constants $\eta,\delta>0$ with
$$
             \Pr\big(\sqrt n\min(\Lambda_f,\Lambda_h)^2
                              \Lambda_g>\eta\big)\ge\delta .
$$
The threshold is fixed here, with no assertion of divergence of this last random product.

## 8. The local boundary case of the lower estimate

The proof of §3 has a nonvacuous conditional use after §7. For any fixed $C$, on sublinear multiplicities one has in probability
$$
 \begin{split}
       \min(d_F(s),d_H(s))\le C m &\ \Longrightarrow\ Q\ge3/7-o(1),\\
       \max(d_F(s),d_H(s))\le C m &\ \Longrightarrow\ Q\ge1/2-o(1).
 \end{split}                                                       \tag{18}
$$
Implications here bound the unconditional mass of violations by any fixed margin. For the first take a positive-mass violating family with $d_F(s)\le C m$ or the dual case. For the second impose both inequalities. Restrict to outer triples with at least a fixed positive fraction of their representations so retained. This loses arbitrarily little mass by the full triangle weighting. Use the same avoidance tests and selection as in §3 on the retained representations. The two-draw atom bound is now
$$
             \Pr(b,s,s')\le C_4/(n^2 d_F(s))
$$
for the tested $f$ side, since $b,s$ determine all but at most $n$ choices, and the next draw has atoms $O(1/m)$. A selected high partner has threshold $\alpha^2/2$ with $\alpha=1/25$, stronger than the threshold used for $d_F$. In (4) at $k=2$ sum over at most $d_F(s)$ choices of $s'$ after the cut bound on $b$ for each fixed pair. The denominator cancels. The same calculation with $d_H$ applies to the tested $h$ side. The overlay cost tends to zero as before, now using $m\to\infty$ in probability by (12) and a slowly growing lower cutoff on $m$. The remainder of §3 is unchanged. For example, when $nD(f)^2D(g)=O(1)$, §7 implies $m/(nD(f))$ stays away from zero in probability on this branch. Markov on $d_F(s)$ then gives the first lower bound of (18) there, and similarly the second when both cubic products are bounded.
