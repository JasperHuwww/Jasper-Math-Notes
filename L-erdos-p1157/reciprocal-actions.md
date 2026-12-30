# Mixing of two affine actions with reciprocal slopes

[PROOF, provisional] The elementary input is [field growth](field-growth.md). This estimate handles the nonconstant-frequency blocks of [projected lines](projected-lines.md), even when the slope distribution is supported on a small multiplicative subgroup.

## 1. Assumptions and conclusion

Write $K=\mathbb F_q$, $q\to\infty$. Use the group $G=K^e\rtimes K^\times$ for $e=1,2$ with action
$$
     D_h=(h)\quad(e=1),\qquad D_h=\operatorname{diag}(h,1/h)\quad(e=2).
$$
An element $(b,h)$ acts by $x\mapsto D_h x+b$. Suppose $\mu$ is a symmetric probability measure on $G$. For fixed $0<\alpha\le1/4$ assume

* Its slope law satisfies [product characters (1)](product-characters.md) at exponent $\alpha$.
* For $e=2$ and $q=r^2$ it also gives at most $q^{-\alpha}$ to every coset of $N=\{h:h^{r+1}=1\}$.
* For either active coordinate $j$, the probability of sending a specified coordinate value to another specified value is at most $q^{-\alpha}$, uniformly in both values.

These conditions persist under positive convolution powers by freezing the other factors. For a fixed nontrivial additive character $\chi$ put
$$
 \omega_z=z\quad(e=1),\qquad \omega_z=(z,1/z)\quad(e=2).
$$
Then the matrix on $K^\times$ given by
$$
       (M_\mu f)(z)=\sum_{b,h}\mu(b,h)\chi(\omega_z\cdot b)f(hz)          \tag{1}
$$
has operator norm $O(q^{-c})$ for some $c=c(\alpha)>0$. The conclusion is uniform in $\chi$.

## 2. Growth of the translations

Let $\nu$ satisfy the same conditions and put $M=1/\|\nu\|_2^2$ with counting norms. If $M\le q^{e+\alpha/2}$ then for some $c_0(\alpha)>0$,
$$
                       \|\nu*\nu\|_2^2\le q^{-c_0}/M                   \tag{2}
$$
for large $q$. Suppose otherwise along a sequence where the left side is at least $q^{-o(1)}/M$. Apply [field growth §§3–4](field-growth.md) with both laws $\nu$ using symmetry. We have sets $X,B$, with $|X|,|B|=M q^{o(1)}$, point masses on $X$ equal to $M^{-1}q^{o(1)}$, $1\in B=B^{-1}$ and $|B^l|\le M q^{o(1)}$ for every fixed $l$. Moreover at least $M^2 q^{-o(1)}$ pairs in $X^2$ have $xy^{-1}\in B$.

Write $S$ for the image of $B$ under slope projection. It has size at least $q^{\alpha-o(1)}$. It cannot lie in a proper subfield, or in the two-coordinate case in the union of a proper subfield and $N$ when the latter is defined. Indeed for any fixed $y$ each prohibited slope coset, or singleton, permits at most $M q^{-\alpha+o(1)}$ choices of $x$ for $xy^{-1}$, by the mass bound. For $e=2$ it follows that
$$
                            \{h+h^{-1}:h\in S\}                       \tag{3}
$$
has size at least $|S|/2$ and lies in no proper subfield. Otherwise for a proper subfield $F$ containing (3), each $h\in S$ is a root of a quadratic over $F$. If $[K:F]$ is odd all lie in $F$. If it is even and greater than two they all lie in the same proper degree-two extension of $F$ in $K$. In the quadratic case the roots outside $F$ are conjugate to their reciprocals, giving exactly the excluded union condition.

In each active coordinate some commutator of two elements of $B$ has nonzero translation there. Otherwise the projected affine maps commute. A map with slope different from one has a unique fixed point there, necessarily fixed by all the projections. For fixed $y$ the condition that $xy^{-1}$ fix this point would again allow at most $M q^{-\alpha+o(1)}$ choices of $x$. This contradicts the pair count. All commutators are translations since the quotient is abelian.

Identify the translation subgroup with $K^e$ and set $T=B^6\cap K^e$. Differences in a largest slope fibre give
$$
         |T|\ge |B|/|S|,\qquad
         |B^l\cap K^e|\le M q^{o(1)}/|S|\quad(l\text{ fixed}).            \tag{4}
$$
The second bound follows by right multiplication by one element of $B$ of each slope. Conjugate the commutators in $B^4$ by elements of $B$. Each coordinate projection of $T$ has size at least $|S|$. Also $|T-T|,|T+D_hT|\le |T|q^{o(1)}$ uniformly in $h\in S$, again by conjugation and (4).

By [field growth §§1–2](field-growth.md) we obtain the same small-sum estimate for all scalar maps. For $e=1$ use $S$ itself. For $e=2$ start with $D_h+D_{h^{-1}}=(h+h^{-1})I$ and (3). Moreover choose $h\in S$ with $h^2\ne1$. The map $(D_h-hI)/(h^{-1}-h)$ projects onto the second axis, so both axis projections also have the estimate. Write $T_j$ for the individual coordinate images. In particular
$$
 \prod_j |T_j|\le |T|q^{o(1)},\qquad
 |T_i+cT_i|\prod_{j\ne i}|T_j|\le |T|q^{o(1)}\quad(c\in K).
$$
Indeed the product sets on the left are sums of a fixed number of axial images, each covered by $q^{o(1)}$ translates of $T-T$. As $|T|\le\prod_j|T_j|$, every $T_i$ has small sums with all scalar multiples. Since $|T_i|\ge q^{\alpha-o(1)}$, the collision estimate of field growth §2 gives $|T_i|\ge q^{1-o(1)}$. Thus $M\ge |S||T|q^{-o(1)}\ge q^{e+\alpha-o(1)}$, a contradiction proving (2).

## 3. From growth to (1)

Iterate (2) on $\mu_i=\mu^{*2^i}$. For a fixed $i=i(\alpha)$, $\|\mu_i\|_2^2\le q^{-e-\alpha/2}$ since the norm cannot increase even after crossing the threshold. In (1) the translations are sampled on a subset of the dual group with no repetitions. Therefore
$$
 \|M_{\mu_i}\|_{\rm HS}^2
    =\sum_{h,z\ne0}\left|\sum_b\mu_i(b,h)\chi(\omega_z\cdot b)\right|^2
    \le q^e\|\mu_i\|_2^2\le q^{-\alpha/2}.
$$
The matrices for single group elements form a unitary representation since $\omega_{hz}=D_h^{\mathsf T}\omega_z$. Symmetry gives self-adjointness, so taking the fixed $2^i$-th root proves the assertion. This use of a subset of frequencies avoids any estimate on individual exponential sums over a hyperbola.

## 4. Qualitative pencil escape suffices

In the assumptions of §1 replace the pencil bound $q^{-\alpha}$ by $\gamma=o(1)$ on each coordinate. Then $\|M_\mu\|=o(1)$. This strengthening will be useful after a projection for which there is no polynomial pencil estimate.

Fix a coordinate. Call an ordered pair $(u,v)$ heavy if the projected map sends $u$ to $v$ with probability at least $\eta=q^{-\alpha/5}$. There are at most $2/\eta$ such pairs for large $q$. Indeed different pairs share a map with probability at most $q^{-\alpha}$ since they either conflict or prescribe its slope. The union lower bound on any $\lfloor 2/\eta\rfloor$ of them would exceed one. Thus with probability $1-O(q^{-\alpha}\eta^{-2})$ a draw hits at most one heavy pair.

Take three independent draws in traversal order. Discard triples for which either outside draw hits two or more heavy pairs, or there is a path using a heavy pair at each of the three steps. On fixing the two outside draws with unique heavy pairs the middle link of such a path is prescribed, of probability at most $\gamma$. This costs $o(1)$ in all. Do the same for each active coordinate. The deletion is invariant under reversal and inversion since the original law is symmetric. For any prescribed start and end on a coordinate, some step of a retained path between them must be light. Fixing the other two maps prescribes its input and output, so the remaining probability for the pencil is at most $3\eta$. The normalized retained product law satisfies §1, say at exponent $\alpha/6$, since the slope bounds are inherited up to a factor $1+o(1)$. Its matrix differs in norm from $M_\mu^3$ by $o(1)$. This proves the assertion by symmetry. It is important here that one controls a *three*-step connection, since many different heavy pairs can share one endpoint.
