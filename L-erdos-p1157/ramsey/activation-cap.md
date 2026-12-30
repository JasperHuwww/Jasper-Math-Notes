# An activation bound on the correlation of light outer triples

[PROOF, provisional hand argument] Work in the one-colour half regime, and write $N$ for the actual number of four-edge configurations on at most seven vertices. Use a uniform loose triangle
$$
                 (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with missing outer pairs $a,b,c$, and the multiplicity $m=m(a,b,c)$ of that outer triple. Use the normalization of [reverse words §8](../reverse-words.md):
$$
       Q=Q_Y(a,b,c)=\frac2n\sum_{p\in A_b}g(p,c)w_{ab}(p),
       \qquad A_b=\{p:F(p,b)=1\},\quad w_{ab}(p)=g(a,L(p,b)).
$$
The first bound uses **no** reversal assumption.

## 1. A universal upper tail

Set $q_*=1/n+N/n^3$. For every fixed $\epsilon>0$,
$$
       \lim_{\lambda\downarrow0}\limsup_n
           \Pr_\tau(mq_*\le\lambda,\ Q\ge7/9+\epsilon)=0.          \tag{1}
$$
In particular this addresses $m=o(n)$ for $N=O(n^2)$ even if configurations need not be absent. The constant $7/9$ below comes from a two-sample activation count, independently of the six-cycle bound for a different statistic with the same constant.

Suppose on a subsequence $\Omega(n^3)$ triangles have $m\le M$, $Mq_*=o(1)$ and $Q\ge7/9+\epsilon$. Keep only holes $a,b$ supporting at least $\delta n$ of these triangles, for a sufficiently small fixed $\delta>0$. There remain $\Omega(n^2)$ holes, each supporting at most $n$ choices. Sample a uniform retained hole, then sample a triangle from its retained list. Given that hole, denote its symbol distribution by $\pi$. The atoms are at most $M/(\delta n)$. The triangle law has bounded density relative to the original law, so $(b,c)$ has atoms $O(1/n^2)$, since each such outer pair appears at most $n$ times. In particular $c$ has atoms $O(1/n)$.

For the retained hole put $A^+=\{p\in A_b:w_{ab}(p)=1\}$ and write $u=|A^+|/n$. Then
$$
        u=1/4+o_{L^1}(1),\qquad
        n^{-1}\sum_{p\in A_b}g(p,c)=o_{L^1}(1).
$$
Indeed $|A^+|=\sum_z H(b,z)G(a,z)$ and the second estimate uses cut discrepancy in $g$ on the fixed set $A_b$, followed by the pair bound on $b,c$. Also $n^{-1}\sum_{A_b}w_{ab}=o_{L^1}(1)$ by the first estimate and degrees. Therefore
$$
        n^{-1}\sum_{p\in A^+}G(p,c)=(1+Q)/8+o_{L^1}(1).           \tag{2}
$$

Let $\theta_p=\Pr_{c\sim\pi}(G(p,c)=1)$ and $v=n^{-1}\sum_{A^+}\theta_p$. If $T_y c$ is the actual row of the pair $y,c$, call $c$ active when it exists and belongs to $A^+$. For independent uniform $y$, its activation probability equals the left side of (2) exactly. Thus at this hole the probability that two independent symbols $c,c'$ are both active at the same $y$ is at least $v^2$ by Jensen.

In the full experiment the joint law of $c,c'$ has atoms $O(M/n^2)$ by the singleton and conditional bounds. Coincidences cost $O(M/n)=o(1)$. Two occupied crosses at distinct active symbols cost $O(MN/n^3)=o(1)$ by the angle count and independence of $y$. Otherwise at least one cross is missing. For the cross from $T_y c$ to $c'$, drop the requirement on activation of $c'$ and use uniqueness of $y$ at $(p,c)$ to bound its probability at the given hole by
$$
                         \frac1n\sum_{p\in A^+}\theta_p(1-\theta_p).
$$
The other direction gives the same bound. Consequently
$$
            \mathbb E v^2\le 2\mathbb E (v-v^2/u)+o(1)
                          = 2\mathbb E v-8\mathbb E v^2+o(1).
$$
Here $v^2/u$ is zero for $u=0$ and $0\le v\le u$, so replacing it by $4v^2$ costs $o(1)$ in mean. Jensen gives $\mathbb E v\le2/9+o(1)$. But (2) gives $\mathbb E v\ge(1+7/9+\epsilon)/8-o(1)=2/9+\epsilon/8-o(1)$, a contradiction.

## 2. A two-sided restriction at quadratic configuration count

Assume now $N=O(n^2)$ and $K_3^Y=o(1)$. Then
$$
             \lim_{\eta\downarrow0}\limsup_n\Pr_\tau(Q\le\eta)=0. \tag{3}
$$
Indeed [reverse words (18)](../reverse-words.md) gives $Q\to1$ in the unnormalized mean on every fixed event $m\ge\rho n$. If (3) fails, after taking a subsequence, a positive mass has $Q\le o(1)$ and $m\le M=o(n)$ by diagonal selection. On those records the table identity [nested rectangles (3)](../nested-rectangles.md) follows directly from the upper bound on $Q$ and [reverse words (6)](../reverse-words.md). Specifically the product in $Q$ is positive on the half with $F(p,s)=1$, so there is negligible mass of further positives. Apply the proof of [nested rectangles §§3–4](../nested-rectangles.md) to this table. It needs only $M/n=o(1)$ and $MN/n^3=o(1)$, both valid. The fourth singular sum in that note was needed to derive small $Q$ from small $m$, a step unnecessary here.

In particular, on any positive-mass subfamily with uniformly sublinear multiplicity the correlation stays above zero in the lower-tail sense of (3) and is at most $7/9+o(1)$ in probability. On every fixed linear scale it tends to one. No conclusion that the intermediate regime exists is intended.

The active agreement of [synchronization (1)](synchronization.md) is therefore equivalent in this regime to
$$
              \lim_{\rho\downarrow0}\limsup_n\Pr_\tau(m\le\rho n)=0.
                                                                    \tag{4}
$$
Indeed active agreement is equivalent to $Q\to1$ in probability by the degree bound at $b$. Now (1) gives (4), while [reverse words (18)](../reverse-words.md) proves the converse.

## 3. At most four substantial alternatives under active agreement

Strengthen to $N=o(n^2)$ and retain the length-three and active-agreement hypotheses. Given $a,b$, put
$$
           Y_c(b)=\{y:T_y c\text{ exists in }A_b\}.
$$
Every typical outer pair $b,c$ has $|Y_c(b)|=n/4+o(n)$ by the cut estimate on $\sum_p F(p,b)G(p,c)$. At a uniform eligible hole with two independently sampled triangles, the mean of
$$
        1_{\{c\ne c'\}}\,|Y_c(b)\cap Y_{c'}(b)|/n
$$
tends to zero. On these two active positions the $g$ columns coincide on $A_b$ up to vanishing mean error by active agreement. At a fresh $y$ both crosses must therefore be positive up to negligible mass by injectivity at each fixed symbol. The pair law has atoms $O(1/n)$ by its single marginals, and $N=o(n^2)$ suffices to discard both-positive comparisons of distinct symbols.

For each fixed $\rho>0$, all but $o(n^2)$ holes have at most four symbols with $m\ge\rho n$. Indeed each such symbol has sampling probability at least $\rho$ and the estimates give a uniform vanishing tolerance on the sizes and the distinct pair overlaps outside negligible holes. Five such sets would have union larger than $n$ by the two-term inclusion-exclusion bound. By (4) the four most frequent symbols thus carry all but $o(1)$ of the mass in mean over the holes. The same bound holds at the outer pair $b,c$ by writing active agreement symmetrically on rows of $g$. For the outer pair $a,c$ the number of choices of $b$ requires a separate argument, since (1) in the synchronization note is indexed by the output part $Y$.
## 4. A bound on the separation within a matched group

Continue with $N=o(n^2)$ and active agreement. For every fixed $\epsilon>0$, independently resampling $c,c'$ at a typical $a,b$ gives
$$
     \Pr\big(d(g_c,g_{c'})>1/3+\epsilon\big)=o(1),                 \tag{3a}
$$
where distance uses all rows. There is a dual statement at $b,c$. The result also applies to distinct symbols of the same group in [four options §2](../four-options.md) under any distribution with $(b,c)$ and $(b,c')$ separately diffuse. Indeed the only property of the groups needed here is agreement on $A_b$ up to vanishing errors.

First delete $o(n)$ indices of $Y$ so all remaining matching sizes are $(1/2+o(1))n$ uniformly and every two distinct remaining matchings have only $o(n)$ failures of the both-positive angle prohibition in their overlay. This is possible by removing endpoints of pairs with more than $\epsilon_n n$ such failures at either endpoint part, since the total is $O(N)=o(n^2)$, with $\epsilon_n\downarrow0$ sufficiently slowly. In the overlay at $b,d$, let $P$ be the number of common $X$ vertices and $Q'$ the number of common $Z$ vertices. Then
$$
              2P+Q'\le n+o(n),\qquad P+2Q'\le n+o(n).             \tag{3b}
$$
Indeed $2P$ edges have a common $X$ endpoint in the sense of degree two. Each common $Z$ endpoint requires at least one of its two edges outside that count unless both opposite $X$ endpoints are common. The latter is exactly a failed angle with two occupied crosses at $Z$. Use the total size of the two matchings. The other inequality follows by symmetry. A single three-edge path is allowed in (3b).

Thus a set $D\subset X$ of size at least $(1/3+\epsilon)n$ can be avoided up to a uniform $o(n)$ error by only $O_\epsilon(1)$ retained $A_b$. Otherwise take a growing list of such indices and choose two independently. By Cauchy–Schwarz their mean $P$ is at least $(1/4-o(1))n/(2/3-\epsilon)$ and their mean $Q'$ is at least $(1/4-o(1))n$. Coincidences are negligible. This contradicts the first inequality of (3b). The argument is uniform since neither estimate depends on the identity of $D$.

Suppose the event in (3a) has positive mass. After trimming the agreement error on $A_b$ to one uniform vanishing tolerance, apply the last paragraph to $D=\{p:g(p,c)\ne g(p,c')\}$. As $(b,c)$ is diffuse this gives a diffuse law for $(c,c')$ on the retained positive mass. Thus $|D|/n\to1/2$ by cut discrepancy of $G$, so $g_cg_{c'}\simeq f_b$. The conclusion of [three reversals §5](../three-reversals.md) from its (9) now applies directly: independently glue at equal $b$ with weight $n$, obtaining a four-column product near one with diffuse pair marginals and positive joint activity at a fresh $y$ by Cauchy–Schwarz and cut discrepancy of $H$. This contradicts [row relations §1](row-relations.md). This last step works for every fixed positive separation whenever the pair law is diffuse, without a partner bound on $f$.

