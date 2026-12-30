# Repeated projection tests along a walk on outer symbols

[PROOF, provisional hand proof] We work in the one-colour half regime on $X,Y,Z$ each of size $n$, with $N=O(n^2)$ actual four-edge sets on at most seven points. Use the sign matrices $f,g,h$ of the $XY,XZ,YZ$ shadows, respectively. All vector inner products are normalized by the size of the underlying part. Write $D(J)=\sum_i\sigma_i(J/n)^4$ and let $K_3^Y$ be the three-step probability of [reverse words §3](../reverse-words.md).

## 1. Statement

If $K_3^Y=o(1)$, then for **every fixed** $0<\delta<1$,
$$
              n\min\{D(f),D(h)\}^{3-\delta} D(g)
                              \longrightarrow\infty .           \tag{1}
$$
In particular $\liminf K_3^Y>0$ whenever the displayed expression is bounded for some such $\delta$. For example, it suffices that $D(f),D(g)=O(n^{-1/4-\epsilon})$ for some fixed $\epsilon>0$, with no further rate on $D(h)$. There is no claim at the exact exponent $1/4$.

We prove the $f$ assertion. Interchange $X,Z$ for $h$. Write
$$
          d=D(f),\qquad L=nD(g),\qquad T=1/(nd^2).
$$
Cut discrepancy gives $d,D(g)\to0$. We have $T=O(L)$ by [balanced scales (17)](balanced-scales.md), though the proof below only needs $T>0$. The projection dimension below can grow with $n$, while the number of walk steps remains fixed.

## 2. Selecting lists with a large mixed comparison on most ordered pairs

Fix any $\xi>0$. We construct a law on roots $a,b$ and at each root a list of triangles, written
$$
           (a,s,t),\quad(r,b,t),\quad(r,s,c)
                 \qquad F(a,b)=G(a,c)=H(b,c)=0.                  \tag{2}
$$
The root is a hole $a,b$ and $s$ specifies the occurrence at that root. Triangles have a full multiplicity $m=m(a,b,c)$ before any restrictions. Write $A_b=\{p:F(p,b)=1\}$, $P_b$ for the actual matching from $A_b$ at $b$, and
$$
        U_s=1_{A_b}f_s g_c,\qquad V_s=g_c.
$$
The dependence on the root and on the corresponding outer symbol $c$ is understood. Sample a root uniformly from the resulting set, then two independent occurrences $(s,c),(s',c')$ uniformly on its list. We require:

* There are $\Omega(n^2)$ roots, each list has $\Omega(n)$ entries, and all its multiplicities satisfy $m\le M_n=o(n)$ and $m\le Cnd$.
* Every selected $f_s$ has $O(nd)$ partners with correlation at least $\lambda^2/2$, for $\lambda=10^{-6}$.
* Each $g_c$ has inner product at least $1/10$ with $1_{A_b}g(a,P_b\cdot)$. In the preceding sampling
$$
                \Pr(\langle U_s,V_{s'}\rangle<\lambda)
                                  \le \xi+o(1).                   \tag{3}
$$

The constants implicit in the list sizes and partner bounds may depend on fixed parameters, including $\xi$. For the construction, [active gap](../active-gap.md), [reverse words (18)](../reverse-words.md), [activation cap](activation-cap.md) and [overlay moments §5](overlay-moments.md) supply a positive mass of triangles at uniformly sublinear multiplicity with $Q_Y\ge1/5$. The upper bound $m\le Cnd$ holds after an arbitrarily small fixed mass loss by [balanced scales §7.1](balanced-scales.md) and the mean partner bound there. The second requirement is obtained by trimming a sufficiently small fixed fraction of labels $s$ by Markov, since the total partner count is at most $4n^2d/\lambda^4$ and the marginal of $s$ is diffuse. Keep holes with at least $\rho n$ occurrences for a sufficiently small fixed $\rho>0$. The inner-product bound is exactly the one from $Q_Y$.

At each root select a fixed positive fraction of the list so that for a uniform occurrence both $U_s$ and $V_s$ have covariance operator norm at most $\omega$, where $\omega>0$ is any fixed constant. Indeed if a projection on some unit direction has variance greater than $\omega$, split by the sign of the centred projection. Its expected absolute value is at least $\omega/2$ since it is bounded by two. Each signed part has mean at least $\omega/4$, so each mass is at least $\omega/8$. The sum of squared norms of the two vector means increases by at least $(\omega/2)^2$ in some child, by weighted variance and Cauchy–Schwarz. This sum is at most two. Continue in that child until the two covariance bounds hold. For independent occurrences, the conditional variance of $\langle U_s,V_{s'}\rangle$ is at most $2\omega$ by conditioning first on $s'$ and then taking variance of the conditional expectation. All means and variances here are at the given root.

By [balanced scales §5.2](balanced-scales.md), on any such selected lists the unconditional mean of this comparison is at least $1/81920-o(1)$. The same lower bound holds on **every fixed positive fraction of the roots** with the uniform distribution on that fraction, since the diffuseness and list bounds change only by fixed factors and the lower constant is independent of them. Thus apart from a vanishing fraction of roots the conditional mean is at least $1/100000$, by restricting to a contrary subfamily. Choose $\omega$ small enough in terms of $\xi$ and apply Chebyshev. This proves (3). The projection-variance selection is performed once, before the walk is sampled.

## 3. The first transition

Let $\pi$ denote the marginal law of $c$ under this sampling. Its atoms are at most $C/n$ by diffuseness of the triangle law. On its support define $P$ by
$$
          \pi(c)P(c,z)=\Pr(c,c'=z),
$$
where the notation on the right means the joint probability at the specified pair. This kernel is reversible, stochastic and positive semidefinite in $L^2(\pi)$: the inner product of a real function with its image is the mean square of its conditional mean at the root.

Call an ordered pair of occurrences good if the comparison in (3) is at least $\lambda$. Its restricted law satisfies
$$
             \Pr(c,c'=z,\ \text{good})\le C/(nT).                 \tag{4}
$$
Indeed $b,s,c$ specify the whole first triangle, so have joint atoms $O(n^{-3})$. At that hole $z$ has conditional mass $O(m(a,b,z)/n)=O(d)$ whenever selected. For fixed $b,c,z$ at most $O(nd)$ of the surviving $s$ can pass the test against $1_{A_b}g_cg_z$, by [balanced scales (15)](balanced-scales.md) and the partner bound in §2. Sum over $s,b$ to obtain $O(d^2)$, as claimed.

We approximate the walk from below by nonnegative kernels $K\le P^j$ with row sums at most one. Define the loss by
$$
            \ell(K)=1-\sum_{c,z}\pi(c)K(c,z).
$$
For $j=1$ restrict to good pairs in (4), divide by $\pi(c)$, and zero the rows with $\pi(c)<\xi/n$. This gives $K_1\le P$ with entries $O_\xi(1/T)$ and loss at most $2\xi+o(1)$.

## 4. A single projection step

Let $K$ be any nonnegative kernel with row sums at most one and entries $O(1/A)$, $A>0$. Given the first occurrence $(s,c)$ at the sampled root, draw $z$ with mass $K(c,z)$, allowing loss of mass. This extra draw is conditionally independent of everything else given $c$. Let $S_z\subseteq Z$ be arbitrary sets of size at most $B$, fixed before the sampling. If
$$
                          \frac{B^2d}{AT}=o(1),                  \tag{5}
$$
then
$$
         \Pr(c'\in S_z)\le \xi+2\sqrt{\xi}/\lambda+o(1).           \tag{6}
$$
Here and in this step the probabilities are unnormalized when some mass was lost. All constants in the little-oh estimate may depend on the constants already fixed, but (6) has no leading factor depending on the fraction kept in §2.

Choose integers $k\to\infty$ such that $kd=o(1)$ and $B^2/(kAT)=o(1)$, possible by (5) and $d=o(1)$. For each $z$ let $\Pi_z$ project onto the first $k$ directions of the positive operator
$$
               \sum_{w\in S_z} g_w\otimes g_w ,
$$
using the normalized inner product. If $k$ exceeds the dimension use the identity. Write $R_z=1-\Pi_z$. Two estimates are needed.

First,
$$
                      \mathbb E\|\Pi_z U_s\|^2=o(1).              \tag{7}
$$
At fixed $b,c,z$ the uniform mean over $s$ of $\|\Pi_z(1_{A_b}g_c f_s)\|^2$ is at most $\sqrt{kd}$. Indeed the covariance without centring of a uniform $f_s$ is $C_f=\mathbb E_s f_s\otimes f_s$, of Hilbert–Schmidt norm $\sqrt d$. The diagonal multiplication by $1_{A_b}g_c$ has norm at most one. The Hilbert–Schmidt Cauchy inequality against $\Pi_z$ gives the bound. The actual law has atoms $O(n^{-3})K(c,z)$ by §3. Summing first in $s$, then in $z,b,c$ proves (7). No bound on a conditional label given a rare pair of symbols has been used.

Second, put
$$
                    v_z=\mathbb E_{s'} 1_{\{c'\in S_z\}} R_z g_{c'}
$$
at the sampled root with $z$ fixed. The expectation is over a fresh occurrence from its list. We have
$$
                         \mathbb E\|v_z\|^2\le\xi+o(1).           \tag{8}
$$
Expand the square using two independent fresh occurrences $(s',c'),(s'',c'')$ at that root. Their bad comparisons have mass at most $\xi+o(1)$ even after the draw of $z$, by discarding its subprobability weight. For the other pairs the joint atoms of $c',c'',z$ are $O(1/(nAT))$ by (4) and $K(c,z)=O(1/A)$: integrate out the first occurrence at fixed root before applying (4) to the fresh pair. For each fixed $z$,
$$
    \sum_{w,w'\in S_z}|\langle R_z g_w,R_z g_{w'}\rangle|^2
                                       \le B^2/k .
$$
This is the sum of squares of the tail eigenvalues of the displayed positive operator, whose trace is at most $B$. Sum over $z$ and use the good atom bound to see that the squared inner product on the retained good pairs has expectation $O(B^2/(kAT))=o(1)$, hence also the absolute inner product. This proves (8).

Finally the mean of $1_{\{c'\in S_z\}}\langle U_s,g_{c'}\rangle$ is at least $\lambda\Pr(c'\in S_z)-(1+\lambda)(\xi+o(1))$ by (3). To get the precise bound (6) one can instead discard the bad comparisons first: on good pairs the restricted expectation is at least $\lambda(\Pr(c'\in S_z)-\xi-o(1))$, and reinstating the bad pairs costs at most $\xi+o(1)$. By (7) the projected term is negligible. The residual term is $\mathbb E\langle U_s,v_z\rangle$, at most $\sqrt{\xi}+o(1)$ by (8). This gives (6) for $0<\xi<1$.

## 5. Iteration and the positive moments of the walk

The joint subprobability of $c',z$ in §4 is
$$
                 \sum_c \pi(c)P(c,c')K(c,z)
                        =\pi(c')(PK)(c',z)
$$
by reversibility. If $K\le P^j$ then $PK\le P^{j+1}$ and $\ell(PK)=\ell(K)$. Each column $z$ of $PK$ has weighted sum at most $\pi(z)\le C_\pi/n$ by stationarity. Discard rows with $\pi(c')<\xi/n$ at loss at most $\xi$. Among remaining rows let $S_z$ consist of those with
$$
                       (PK)(c',z)> C_\pi/(\xi B).
$$
There are at most $B$ such rows by the weighted sum bound. Consequently whenever (5) holds we can also zero all those entries and obtain $K'\le P^{j+1}$ with entries $O_\xi(1/B)$ and
$$
                   \ell(K')\le\ell(K)+2\xi+2\sqrt{\xi}/\lambda+o(1).
                                                                    \tag{9}
$$
In particular the new error is **additive**. The hypothesis (3) and the good-pair atom bound are used under the original list distribution at each step.

Suppose along a subsequence $n d^{3-\delta} D(g)$ stays bounded. Set $\epsilon=\delta/2$, $a_1=0$ and $a_{j+1}=(a_j+1-\epsilon)/2$. For
$$
                     A_j=T d^{-a_j}
$$
we have $A_{j+1}^2 d/(A_jT)=d^\epsilon=o(1)$. Choose a fixed $r$ such that $a_r>1-\delta$, possible since $a_j\to 1-\epsilon$. Then
$$
                 L/A_r=n d^{2+a_r} D(g)=o(1).                    \tag{10}
$$
Fix $\xi$ so small that $r(2\xi+2\sqrt{\xi}/\lambda)<(1/100)^r/4$. Use the construction in §2 for this $\xi$ and form $K_r$ by §3 and (9). Its loss is at most $(1/100)^r/4+o(1)$ and its entries are $O_\xi(1/A_r)$. If any $A_j$ is much larger than $n$, the stated loss and entry bounds already contradict one another.

For the full stationary walk $(c_0,c_1,\ldots)$ define $\mu_j=\mathbb E\langle g_{c_0},g_{c_j}\rangle$. These numbers are the moments of a probability measure on $[0,1]$: apply the spectral decomposition of the positive semidefinite Markov operator $P$ to each coordinate $c\mapsto g(p,c)$ and average in $p$. Total mass one follows from the sign entries. At one step
$$
        \mu_1=\mathbb E_{\rm root}\|\mathbb E_s g_c\|^2
                         \ge1/100
$$
by the common projection in §2. Jensen gives $\mu_r\ge(1/100)^r$.

On the other hand
$$
    \sum_{c,z}\pi(c)K_r(c,z)\langle g_c,g_z\rangle^2
        \le O_\xi\big(n^2D(g)/(n A_r)\big)=o(1)
$$
by (10). Cauchy–Schwarz and the loss bound imply
$\mu_r\le(1/100)^r/4+o(1)$, a contradiction. This proves (1).

## 6. Local form of the same proof

On **any** positive-mass family with $m\le M_n=o(n)$ the proof only used the upper bound $m\le Cnd$ to set the first transition scale. If an additional uniform cutoff $m\le m_*$ is imposed on that family, take $T=n/(m_* d)$ in (4), since the second symbol probability is $O(m_*/n)$. The same argument gives
$$
         m\,\min(D(f),D(h))^{2-\delta}D(g)\longrightarrow\infty
                    \quad\text{in probability on }m\le M_n       \tag{11}
$$
for every fixed $0<\delta<1$. Indeed a contrary positive mass has $m_*=C/(d^{2-\delta}D(g))$ after passing to a single minimizing side. Then $L/A_r=m_* d^{1+a_r}D(g)=o(1)$ as before. No positive lower bound on $m$ was required in the walk steps. The existence of such a positive sublinear family was essential for the global assertion (1).
