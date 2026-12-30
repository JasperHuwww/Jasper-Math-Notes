# Common mixed quadrants on a large list

[PROOF, provisional hand proof] We work in the half regime of [centre split §1](centre-split.md) with $N=O(n^2)$ and either $K_\sigma=o(1)$ at output $Y$. Assume uniform integrability at scale $\sqrt n$ on a positive-density strip of $f$ or of $h$, as in [noisy anchors §1](noisy-anchors.md). By strip transfer we may use the whole adjacent sign. The [simultaneous comparison](one-flat-side.md) on large lists and the count of partners in [diffuse rows §§4,6](diffuse-rows.md) are the inputs.

## 1. Statement

In any family of distinct triangles
$$
      (a,s,t),(r,b,t),(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0
$$
write $m_0(\omega)$ for the number at the root $\omega=(a,b,c)$. Use $P_b:A_b\to B_b$, the actual matching. Write $z=P_b p$ at $p\in A_b$ and put
$$
\begin{aligned}
   B_\omega^- &=\{p\in A_b:g(p,c)g(a,z)=-1\}, \qquad
   Q_\omega=(2/n)\sum_{p\in A_b} g(p,c)g(a,z),\\
   l_{bs}(p)&=f(p,s)h(s,z),\qquad
   D_{bs}=\{p\in A_b:l_{bs}(p)=-1\},\qquad
   d_{bs}=(2/n)\sum_{p\in A_b}l_{bs}(p).
\end{aligned}
$$
In this note $D_{bs}$ is the union of the **mixed** quadrants. Fix $h_0\ge2$ an integer, and suppose on the retained roots
$$
           m_0\ge m_*,\qquad \frac{m_*^{h_0-1}}{n^{h_0-3/2}}\longrightarrow\infty .
                                                                    \tag{1}
$$
Choose a uniform retained triangle, then independently resample $h_0-1$ representations of its root within the family. We allow replacement. Assume the family has size $\Omega(n^3)$, or equivalently interpret all exceptions with the original denominator $n^3$ for the first draw. In the following comparisons $\mu_b$ denotes uniform measure on $A_b$, and $\triangle$ denotes symmetric difference. For $s_1,\ldots,s_{h_0}$ the sampled labels, we have in probability
$$
 \boxed{\quad \mu_b\left(\bigcap_{i=1}^{h_0}D_{bs_i}\right)
              \ge 2\mu_b(B_\omega^-)-o(1)=1-Q_\omega-o(1).\quad} \tag{2}
$$
In particular for $m_*/\sqrt n\to\infty$ we can use $h_0=2$. With $s=s_1,j=s_2$,
$$
\begin{aligned}
  \mu_b(D_{bs}\triangle D_{bj}) &\le
                        2Q_\omega-1-(d_{bs}+d_{bj})/2+o(1),\\
  \mathbb E_{p\in A_b} l_{bs}(p)l_{bj}(p)
                   &\ge 3-4Q_\omega+d_{bs}+d_{bj}-o(1).          \tag{3}
\end{aligned}
$$
Thus the excesses above the individual lower comparison $(1+d)/2$ control the distance between the two masks. Either one being small also bounds the unilateral loss from that mask to the intersection.

## 2. Balancing on intersections

A representation at $\omega$ is specified by its internal label $s$. For each of the $h_0$ choices the marginal occurrence law is unchanged by resampling. Thus [one flat side (8)–(9)](one-flat-side.md) gives simultaneously
$$
         p\in B_\omega^-\quad\Longrightarrow\quad
         p\in D_{bs_i},\quad g(p,t_i)=-\sigma f(p,s_i)
                       \quad(1\le i\le h_0)                       \tag{4}
$$
except on $o(1)$ of the rows in probability, since the full multiplicity dominates $m_0$. With flat $h$ the dual statement gives exactly (4) by the flip at $b$. The normalizations use $|A_b|=n/2+o(n)$ in probability, from the degree bound since a given $b$ occurs at most $n^2$ times.

For **any** vectors $W_{b,s_1,\ldots,s_{h_0}}$ on $X$ of full normalized norm at most one,
$$
             \langle W_{b,s_1,\ldots,s_{h_0}},g(\cdot,t_1)\rangle=o(1)
                                  \quad\text{in probability}.    \tag{5}
$$
Fix a positive threshold and remove an arbitrarily small fixed fraction $\eta$ of symbols so that every unit test has $O_\eta(\sqrt n)$ remaining partners above this absolute threshold, by [diffuse rows §6](diffuse-rows.md), or §4 there in the dual case. The loss is $O(\eta)$ by the marginal of $t_1$. Given $b,s_1,t_1$ the first occurrence is unique. The atom of the key $(b,s_1,\ldots,s_{h_0},t_1)$ is therefore $O(n^{-3}m_*^{1-h_0})$. The number of retained large correlations is at most $O_\eta(n^{h_0+1}\sqrt n)$. The product tends to zero by (1), and we can send $\eta$ down. No deletion depending on the test direction is allowed or needed.

Use in (5) the indicator of the intersection in (2) times $f(\cdot,s_1)$. Precisely half the intersection up to $o(n)$ rows satisfies the last equality of (4) at $i=1$. The whole discrepancy set must lie in this half up to the stated errors. This proves (2). The same balancing works with any one sampled $t_i$. Since $\mu_b(D_{bs})=(1-d_{bs})/2+o(1)$ in the sampled law, inclusion-exclusion gives (3).

## 3. Orthogonality of two mean vectors

In the rest of the proof assume the flat adjacent sign is $f$. Exchange the parts if necessary. Suppose $m_*/\sqrt n\to\infty$ and at each retained root average uniformly over its retained representations. For $p\in A_b$ put
$$
     l(p)=\mathbb E_s[-f(p,s)h(s,P_b p)],\qquad
     u(p)=\mathbb E_s[-\sigma f(p,s)g(p,t_s)],\qquad
     d=\mathbb E_s d_{bs},\quad \beta=\mu_b(B_\omega^-).
$$
Extend $u$ by the same formula to all $X$. All quantities here may depend on the root. Write $H_2=\int l^2\,d\mu_b$, $G_2=\int u^2\,d\mu_b$. The following hold in probability, with integrals on $A_b$:
$$
\begin{gathered}
  \int l=-d+o(1),\qquad
  \int u=o(1),\qquad \int ul=o(1),\qquad
  \int_{B_\omega^-}(2-u-l)=o(1),\\
  H_2\ \ge\ 3-4Q_\omega+2d-o(1),\qquad
  G_2=\frac1n\sum_{p\in X}u(p)^2+o(1).                            \tag{6}
\end{gathered}
$$
The two vanishing moments of $u$ follow by (5) with two labels. In the mixed moment test $g(\cdot,t_s)$ against $1_{A_b} f(\cdot,s) l_{bj}$ with $s,j$ independent on the list. All variables are bounded, so the exceptional estimates persist in mean absolute error after averaging the labels at the root. The other assertions except the last follow from (3) and (4).

For the last equality expand $u^2$ using two labels and test against $f(\cdot,b)$ on all $X$. The product
$$
       f(p,s)f(p,j)g(p,P_s a)g(p,P_j a)
$$
depends only on $a,s,j$ and $p$. At fixed $a,s,j,b$ the occurrence and the second label are determined, so atoms are $O(n^{-3}/m_*)$. After any small fixed deletion fraction of $b$, each product has at most a constant number of remaining high partners at fixed tolerance by the singular truncation of $f$. The loss is negligible by the diffuse marginal on $b$ followed by sending the deletion fraction to zero. This removes $f(\cdot,b)$ and proves (6).

In consequence, whenever the indicated limits exist along typical roots and $\beta$ has a positive limit, the limiting values obey
$$
 \boxed{\quad
   \beta\left(1+\frac{(1+d)^2}{H_2-d^2}
                   +\frac{1}{G_2}\right)\le 1 .\quad}              \tag{7}
$$
Here we only use the formula for $d>-1$. In fact the three functions $1,l+d,u$ are asymptotically orthogonal. Their inner products with $1_{B_\omega^-}$ tend to $\beta,\beta(1+d),\beta$ respectively, so their limiting squared norms are positive. Apply Bessel in the limiting Gram matrix. This is a joint restriction, including a loss from the constant function even when $d=0$.

## 4. Spectral costs on the other two signs

Write $B_A(k)=\sum_{i\le k}\sigma_i(A/n)^2$. For **any** sequence $1\le k=o(m_*)$ we have, in probability,
$$
            H_2\le 1-B_h(k)+o(1),\qquad
            G_2\le 1-B_g(k)+o(1).                                \tag{8}
$$
We give the details to keep the initial and resampled indices separate.

For $A=g$ or $h$, enlarge $k$ to $k'=o(m_*)$ with $\sqrt{k'}\,\sigma_{k'+1}(A/n)=o(1)$ by choosing among slowly many dyadic multiples. Write $D$ for its first $k'$ terms at entry scale. Both the row and column energies of $D$ equal $B_A(k')+o(1)$ in mean absolute error by [one product §2](ramsey/one-product.md). The same holds for $A-D$ with energy $1-B_A(k')$, by projection. We use only full rows or columns, except in passing through the following matching restriction for $h$:
$$
   \int_{A_b}(h-D)(s,P_b p)^2\,d\mu_b(p)
          =1-B_h(k')+o_{L^1(b,s)}(1).                             \tag{9}
$$
To see this, on $Z$ replace $(h-D)^2$ by $h(h-D)$ in the integral on $B_b$. For each $b$ the error in mean absolute value over $s$ is bounded, up to the factor $n/|B_b|$, by $\sqrt{k'}\,\sigma_{k'+1}(h/n)$. Indeed test the residual against $D$ multiplied by the row signs of these errors and the indicator of $B_b$ on columns. The rank does not increase. Take typical $b$ first, since the normalized full-denominator integrals are bounded by one. Now the rows of $h(h-D)$ have full norm at most one. For each fixed $s$ use the vanishing normalized operator norm of the sign $h$ to replace $1_{B_b}$ by $1/2$ in mean absolute error over $b$. This proves (9) on typical $b$. For any other $b$ with $A_b$ nonempty, even the restricted average of residual squares has mean over $s$ at most one by the column energy bound. Put zero for empty domains. The marginal of $(b,s)$ under the triangle law is $O(n^{-2})$. Throughout, statements about the conditional law on $A_b$ may be restricted to $|A_b|\ge n/3$ before taking means.

Here is the estimate that removes the leading part. Let $v$ be any bounded test of absolute value at most one fixed at the root, using full denominator on $X$. Then
$$
 \mathbb E_\omega\,\mathbb E_s
     |\langle v f(\cdot,s),D_s^*\rangle_X|=o(1),                  \tag{10}
$$
where $D_s^*$ is either $D(\cdot,t_s)$ for $g$ or $1_{A_b}D(s,P_b\,\cdot)$ for $h$. Each has norm at most one and at a fixed root all lie in a space of dimension at most $k'$. Replace $f$ by its singular truncation at $C\sqrt n$. The tail costs at most a constant times its normalized Frobenius norm by the marginal of $s$. For the truncated columns multiplied by $v$ the sum of squared projections to this space over all labels is at most $C^2 k'$ by Bessel. The average absolute value over a list is thus at most $C\sqrt{k'/m_*}$. Send $n$ and then $C$ to infinity. In particular no bounded-entry hypothesis on $D$ is needed.

Apply (10) to $u$ on $X$ and to $l$ extended by zero off $A_b$. In the pairing defining the squared norm of each mean, only the respective residual contributes, up to $o(1)$ in probability. For $u$ the residual has mean squared norm on $X$ equal to $1-B_g(k')+o(1)$ in probability at the root by column spread and the marginal on $t_s$. For $l$ use (9) on the matching. Cauchy and (6) prove (8).

## 5. Consequences on growing spectral ranks

Under the hypotheses at the start, with $f$ the flat side, set $e=61/120$ by [two-phase anchors §§2–6](ramsey/two-phase-anchors.md). Alternatively use $e=1/2+1/234$ by [noisy anchors §7](noisy-anchors.md) alone. For any fixed $C>0$, take $k=\lfloor Cn^e\rfloor$. Then
$$
 \boxed{\quad
   \limsup B_h(k)\le 0.524,\qquad
   \limsup\left(\frac1{1-B_g(k)}+\frac1{1-B_h(k)}\right)
                       \le \frac{1631}{369}.\quad}                \tag{11}
$$
In particular $\limsup B_g(k)\le 1-369/1262<0.708$. These are upper bounds for the fraction of total squared singular mass in the first $k$ terms.

Indeed choose the family of favourable orders $d_{bs}\ge-\eta_n$ on the whole square, with $\eta_n\downarrow0$ sufficiently slowly. It has positive mass. Its **own** multiplicity escapes every fixed multiple of $n^e$ except on negligible mass: take the full lower comparison on these occurrences, then use the upper comparison of the cited information estimate for this family alone. By a diagonal choice discard roots of retained multiplicity below $m_*\gg n^e$ where here $m_*/n^e\to\infty$. The full multiplicity is $o(n)$ in probability by [octahedron diamonds (6)](ramsey/octahedron-diamonds.md). Thus on this family
$$
               d\ge-o(1),\qquad 1/2-o(1)\le Q_\omega\le0.631+o(1)
$$
in probability, by [one flat side §4](one-flat-side.md) and [diffuse rows §9](diffuse-rows.md). In particular $H_2\ge0.476-o(1)$ by (6). Apply (8) for the first bound of (11), and (7)–(8) with $\beta\ge369/2000-o(1)$ for the second. More explicitly take convergent subsequences for the two spectral energies and choose typical roots with converging bounded parameters. The limiting denominators in (7) are positive. Dropping $d$ from the numerator and denominator of the middle fraction only weakens (7) at $d\ge0$.

If the [elementary cap (10)](diffuse-rows.md) is preferred to the numerical certificate, replace $0.631$ throughout by $0.647013$. The resulting upper bounds are $0.588052$ on $B_h$ and $(1+0.647013)/(1-0.647013)$ on the sum of reciprocals. At general caps $q$ the two bounds are $4q-2$ and $(1+q)/(1-q)$.

## 6. A second bound that needs no singular separation

For a fixed $b$ form the $X$ by $Y$ matrix $L_b$ with columns $1_{A_b}l_{bs}$, using zeros off the matching. For the same exponent $e$ there is $k_n=o(n^{1-e})$ such that
$$
                \liminf_n\mathbb E_b B_{L_b}(k_n)>0.              \tag{12}
$$
This remains true after restricting columns to any dense $S\subset Y$ and averaging over $b\in S$, with the implied lower bound allowed to depend on the sequence and the minimum density. In fact one can subtract the column means on $A_b$ before zero-padding.

Use the same favourable family with both labels in $S$. At a sampled pair of labels, (3) gives correlation at least $0.476-o(1)$. After subtracting the means it still gives at least $0.476-0.262^2-o(1)$ by the bias bound in [diffuse rows §9](diffuse-rows.md). Therefore, at $\Omega(n^2)$ pairs $b,s$, the column at $s$ has uniform **full** inner product at least $0.18$ with at least $m_*/2$ other columns, allowing the column itself in the count. Indeed the conditional probability of a high partner tends to one for almost every sampled first occurrence and the second label is uniform on at least $m_*$ choices. Each $b,s$ has at most $n$ first occurrences.

At each $b$ sample $\lceil 2n/m_*\rceil$ columns uniformly with replacement from $S$. Each of the good columns has probability at least $1-\exp(-1)$ of hitting a high partner. Its squared projection on the span of the sample is then at least $0.18^2$ in full probability norm, as each partner has norm at most one even after centring. Sum and take expectations. The top singular subspace at this rank captures at least as much energy, proving (12). In particular the opposite restrictions (11) on the individual signs and (12) on their products hold simultaneously. Neither shows inconsistency of these restrictions.


[DATA] [check_codex_shared_masks.py](code/check_codex_shared_masks.py) checks the rational constants and 32,768 finite overlap estimates, 10,404 equality cases of the limiting Gram inequality and 600 numerical projection tests. Those are finite bookkeeping checks.
