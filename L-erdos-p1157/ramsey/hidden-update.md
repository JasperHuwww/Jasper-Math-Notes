# A hidden diagonal update kills a high-rank local sign

[PROOF, provisional hand proof for priority independent audit] This argument is elementary. It uses neither the three-direction inverse theorem nor the necessity part of [middle updates](middle-updates.md). It distinguishes a private scalar correlation from an actual test by the other three fields. There is no total reciprocal cost condition.

## 1. Statement

Use the uniform binary projective law with $b_*=\min_i b_i\to\infty$ at arbitrary multiplicities, or the one-diagonal finite test with $L,a\to\infty$ at arbitrary relative rates. Take a full binary bilinear form $M$, possibly coupling different coordinates. Let $S$ be a set of positions where the diagonal blocks have growing alternating rank,
$$
             \min_{i\in S}\operatorname{rank}
                 \operatorname{alt}(M|_{V_i\times V_i})\to\infty .
$$
For the middle cell $(u,y)$ write $J$ for its diagonal set, $j=1_J y$ and $s=B(u,y)$. For any unit-bounded complex functions $e,A,B_0,C$ set
$$
      f(u,y)=1_{J\cap S\ne\varnothing}\ e(J,j) A(u)B_0(y) C(s)
                             (-1)^{M(u+j,y+j)}.                  \tag{1}
$$
Then
$$
             \sup_{|g|,|h|,|w|\le1}
               |\mathbb E f(u,y)g(x,y)h(u,v)w(x,v)|=o(1).        \tag{2}
$$
The three actual unary factors in (1) can immediately be absorbed into the other fields using the shared words. There is no regularity, independence or stability requirement on the scalar $e$.

## 2. A weighted copied-coordinate estimate

Let $X,V,P$ be independent uniform product words on $m$ finite alphabets and $r$ an independent uniform index. Put $P^1=P[r:V_r]$, $P^2=P[r:X_r]$, using replacement notation. For each $r$ and each $p_{-r}$ fix a kernel $\psi_{r,p_{-r}}(x_r,v_r)$ of absolute bound one and probability operator norm at most $\lambda$. For arbitrary unit-bounded fields,
$$
  \left|\mathbb E W(X,V)G(X,P^1)H(V,P^2)
                     \psi_{r,P_{-r}}(X_r,V_r)\right|=o(1)          \tag{3}
$$
as $m\to\infty$ and $\lambda\to0$, uniformly in the alphabets.

Use [copied coordinate §2](copied-coordinate.md) on $W$. At cost $O(\theta)$ replace it by a bounded sum of $D(\theta)$ products $a(X,V_R)b(X_R,V)$ with a common bounded exceptional set $R$. Indeed for fixed $r,X_r,V_r,P_{-r}$ the other two fields separate on the remaining inputs, and the extra kernel is a scalar. The mean conditional cut error controls the pairing. For complex fields apply the real decomposition separately to each part and expand bounded complex tests into signed real ones. The same proof of the decomposition works by refining a partition using a rectangle on every slice of a violating coordinate, gaining squared norm at least $\theta^2$ per step. No inverse theorem is used.

For each product ignore $r\in R$ at cost $|R|/m$ and condition on $X_R,V_R$. Absorb the two factors into $G,H$. Write $p=P^1,p'=P^2$. Given $r$, these words agree outside $r$, with independent uniform letters at $r$. The conditional constraints on the remaining $X,V$ are $X_r=p'_r,V_r=p_r$. After averaging over their other entries, replace the $G$ average by the unconditional $X$ average at $p$ (still fixing $X_R$). This costs at most $1/\sqrt{m-|R|}$ by orthogonal singleton supports. Indeed $p$ has the same product marginal for every $r$ and $p'_r$ is independently uniform. The other field and kernel may be dropped in absolute value for this error. The symmetric argument applies to $H$ at $p'$. For each $r,p_{-r}$ the two resulting functions depend separately on $p_r,p'_r$. The integral is at most $\lambda$ by the assumed operator bound. This proves (3), taking $\theta$ fixed before the other limits.

## 3. One exceptional site among ordinary sites

Consider $m$ sites, one uniformly chosen site $r$ of type $D$ in [one diagonal §1](one-diagonal.md), and all others ordinary ($O$ or independent type). For each fixed $m$ we may replace the ordinary law by full additive squares and the distinguished law by independent uniform $x_r,v_r$ with $u_r=y_r=x_r+v_r$, at total variation cost $O(m/b_*)$. This uses the exact ordinary conditioning from box slices §4 and the uniform distinct nonzero pair on the distinguished site. All tests may be extended arbitrarily with their original bound, using a single extension for the other three fields independent of $r$.

Thus take $X=x,V=v$ and the auxiliary word $P$ of §2. On ordinary positions $y=x+P$, $u=v+P$. On the special position $j_r=x_r+v_r$. So $p=x+y=P^1$, $p'=u+v=P^2$, and the special word $j$ is zero elsewhere. Any previously frozen exterior contributes a constant and two linear terms to the exponent of (1). On the retained sites these linear terms on $u+j,y+j$ are absorbed into the $u,y$ arguments of the other fields and an extra scalar of $r,j_r$. The form now denotes its principal restriction to the retained sites.

Apply the elementary identity [zeroed middles (2)](zeroed-middles.md) with $k=0$. All factors except the private scalar and $(-1)^{Q(j)+M(j,p)}$ can be absorbed into three bounded functions of $(x,v),(x,p),(v,p')$, respectively, independently of $r$. Here the middle symbol on the retained sites is $x+v$. For fixed $p_{-r}$, putting $z=x_r+v_r$, the remaining phase equals
$$
        Q(j)+M(j,p)=M(j,p+j)
               = M_{rr}(z,x_r)+M(j,p_{-r}),                      \tag{4}
$$
with zero padding in the second term. The second term is a function of $z$, as is the scalar $e$ with the exterior fixed. The kernel on $x_r,v_r$ therefore has the form
$$
       d(x_r+v_r)(-1)^{M_{rr}(v_r,x_r)+Q_r(x_r)},\qquad |d|\le1.
$$
Its probability operator norm is at most $2^{-\operatorname{rank}(\operatorname{alt} M_{rr})/4}$ by the direct unitary argument in [box slices §2](box-slices.md). This is uniform even for arbitrary cross blocks of $M$. Apply (3), first fixing the cut tolerance, then taking $m$ large and finally the minimum order and rank large. In particular this estimate is uniform over all frozen exteriors and all possible choices of the list of $m$ sites in $S$.

## 4. Finding the hidden site with the correct law

In the one-diagonal test, condition on the two other indices of types $A,C$. If the chance of type $D$ in $S$ vanishes there is nothing to show. Otherwise on a subsequence of interest $|S|$ grows. Given type $D$ in $S$ its index is uniform on the remaining eligible sites. Use a uniform list of $m$ such sites followed by a uniform element of the list. Freeze the exterior and use §3.

For arbitrary products condition on the set $T$ of all-common sites and the two sets of types $A,C$, leaving possible type $D$ sites and ordinary sites. The event that $J$ meets $S$ but only at all-common sites costs at most $1/b_*$. Indeed given the middle diagonal mask $J$, every one of its sites has conditional probability $1/b_i$ of being all-common. If $J\cap S$ is nonempty, use its first site. Discard these cases.

Conditional on the exposed types, each remaining eligible site $i$ in $S$ is independently of type $D$ with odds $w_i=1/(b_i-2)$ versus ordinary. We may freeze all sites outside this candidate set. On the event of at least one $D$ choose one uniformly among the $D$ sites in the candidate set, and reveal the set $R$ of its other $D$ sites. Given $R$ the selected site has probability proportional to $w_i$ among the candidates outside $R$, since the uniform-selection factor $1/(|R|+1)$ is common. Put $W_R=\sum_{i\notin R}w_i$ over those remaining candidates.

The unconditional mass of $W_R<\epsilon$ with a site selected, conditional on the initial exposure, is at most $\epsilon$. In fact if $\pi(R)$ denotes the independent probability of exactly the set $R$ of $D$ sites, the mass of revealing $R$ with a site selected is exactly
$$
                         \pi(R) W_R/(|R|+1).
$$
For $W_R\ge\epsilon$ the maximum selection probability is at most $1/((b_*-2)\epsilon)$. Sample $m$ independent candidate sites from this conditional law and choose one uniformly among them. This realizes the desired law exactly before discarding list collisions, whose probability is $o(1)$ for fixed $m,\epsilon$. On a distinct list, the selected index is uniform among its members, and all other members are ordinary. Freeze all exterior outcomes, including the revealed $D$ sites. Their law does not depend on the final uniform choice. The scalar in (1) is allowed to see them all. Section 3 applies on the list. Since $\epsilon$ is arbitrary this proves (2). The proof does not require the chance of multiple diagonal sites to vanish.

## 5. Separation

For the one-diagonal test take $S$ to be all positions, $V_i=\mathbb F_2^{2r}$ and $M$ the sum of the forms $\sum_{\ell=1}^r x_\ell y_{r+\ell}$ on each site. With $e=A=B_0=C=1$, the test [zeroed middles (1)](zeroed-middles.md) correlates perfectly with (1), yet the supremum in (2) tends to zero as $L,r\to\infty$. This holds in particular at $L/a\to0$, inside the regime of the two-update criterion. It shows why its scalar coefficient cannot in general be optimized freely.

For the original law take $L=a=2^{2r}-1$ equal factors with the same form. Keep the indicator of at least one diagonal site in (1). The absolute correlation with the corresponding sign is $1-(1-1/a)^a\to1-e^{-1}$ and again (2) holds. These are signed cancellation examples. They do not give independent positive-density marks.

