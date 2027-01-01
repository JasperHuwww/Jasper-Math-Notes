# Two one-shift losses leave one parity on seven slots

[PROOF, provisional hand proof] We work at half with all three pair shadows cut-uniform. The latter follows if the total four-set count on at most seven points is subcubic by [half cap §1](half-cap.md). Let $P_X,P_Y$ be the two single-shift masses for the original page laws in [short triangles §3](short-triangles.md). No trimming of the laws is made. We assume
$$
                              P_X+P_Y=o(1).                       \tag{1}
$$
This is the branch where neither of these two nine-slot tests has positive limiting mass. Subsequences may be used. The order of the two axes is immaterial.

## 1. Statement

Choose a uniform punctured cube on the actual entries, allowing coincidences. At its three target pairs let $f,g,h$ be the shadow signs on $XY,XZ,YZ$, positive for occupied pairs. Set $\xi=\mathbb E fgh$ under this sampling. Then for each $\alpha,\beta,\gamma\in\{-1,1\}$,
$$
        \Pr(f=\alpha,g=\beta,h=\gamma)
           =\frac{1+\alpha\beta\gamma\,\xi}{8}+o(1).               \tag{2}
$$
In particular the three signs have all pair marginals uniform in the limit. The simultaneous hit probability is $(1+\xi)/8+o(1)$. At each choice of output axis, for a uniform word $D$ of the other three page outputs, the number $B_D$ of pages satisfies
$$
                         B_D/n \to 1/16 \quad\text{in }L^2.         \tag{3}
$$
In (2)–(3) there is no assumption on $K$.

If $K=o(n)$ and $\liminf(1+\xi)>0$, the full three-owner length-seven conclusion of [five and seven §4](five-seven.md) holds, including the common deletion at $\Omega(n/K)$ disjoint loose triangles. In the other limiting case $\xi\to-1$ there is mass $1/4+o(1)$ on the three negative signs, and $1/4+o(1)$ on each of the three patterns with exactly two positive signs. Thus the two-owner mass here tends to $3/4$, with a specified quarter for **each** missing pair. This sharpens the unconditional $1/4$ for the union with three-owner targets at half in [seven angles §1](seven-angles.md), under (1).

## 2. Conditional cuts on each side of the key

Let $\pi$ denote the random conditional law of $x$ given its page key and $s$ a second draw. Use uniform $y$ independent of both, and $z=T(x,y)$ on $F(x,y)=1$. By (1) and the two second moments of [short triangles (4)](short-triangles.md),
$$
      \mathbb E F(x,y)|F(s,y)+G(s,z)-1|=o(1),\qquad
      \mathbb E F(x,y)F(s,y)=\mathbb E F(x,y)G(s,z)+o(1)
                                  =1/4+o(1).                     \tag{4}
$$
In particular $\mathbb E_\pi\mathbb E_y(\mathbb E_{s\sim\pi} f(s,y))^2=o(1)$ and the same holds for $g$ on the other side. There is also a hereditary version
$$
 \mathbb E_\pi\sup_{|a|\le1}\mathbb E_y
              \left|\mathbb E_{s\sim\pi} a(s) f(s,y)\right|^2
                       =o(1),                                    \tag{5}
$$
with real tests allowed to depend on the key, and similarly for $g$.

Indeed choose any subset of labels at each key and restrict both draws to it without renormalizing. Write $\lambda$ for the resulting sublaw and $b$ for its mass. Put $p(y)=\sum_s\lambda_s F(s,y)$ and $q(z)=\sum_s\lambda_s G(s,z)$. As in (4),
$$
       \int p^2+\int q^2
                     \le b\int p+P_X(\lambda).
$$
Here $P_X(\lambda)$ uses the two restricted draws, so its mean is at most $P_X$. Also $\int p=\int q=b/2+o_{L^1}(1)$ by the global degree estimate and the uniform marginal before restriction. Hence both $p-b/2$ and $q-b/2$ vanish in averaged mean square. This is uniform in the choice of subsets, including maximizers for each key. Take differences and convex combinations to get (5). The same proof works with any mixture of iid draws with uniform marginals.

The single-axis test has a useful finite converse regarding its sign. For a fixed key form a bipartite graph on $Y,Z$ by taking every entry whose output belongs to its support. Exact absence of all nonrepeated single-shift successes implies that each output matching is induced in that graph. Indeed two arms of output $s$ and an edge of output $x\ne s$ between them would give $F(s,y)G(s,z)=1$ on that entry of $x$. Conversely such a hit supplies those two arms. The assertion is only about keys of positive probability and hits between different outputs.

## 3. Moving to the open path

For each ordinary key $D=(a,b,c)$ write $H_s(D)$ for the number of pages, $B_D=\sum_s H_s(D)$, and
$$
             \sigma_D(s)=H_s(D)/B_D
$$
when $B_D>0$. Use any fixed probability law otherwise. Write $h_s=\sum_D H_s(D)$.

There is a small adjustment for the private keys in short triangles §3. Choose any fixed threshold $\gamma<1/16$. For each $s$, $h_s$ counts ordered shadow rectangles in the $YZ$ shadow starting at a position with output $s$. For almost every pair $(p,w)$ the number of three-step shadow paths between them is $(1/8+o(1))n^2$ in mean absolute error in $n^2$ units. One can replace the central edge by half using the cut bound on the two endpoint neighbourhoods, then use the degree estimates. As each occupied pair has one output and almost every $s$ has degree $(1/2+o(1))n$, it follows that $h_s/n^3\to1/16$ in uniform $L^1$.

Consequently the uniform page law on $(D,s)$ and the law in §2 are at total variation distance $o(1)$, regarding private keys as extra values. Indeed each nonprivate $s$ gives the same conditional page law, and the two $s$ marginals are at this distance. In particular with key weight $B_D/n^4$ the mean total variation distance between their conditional output laws tends to zero, by the triangle inequality including the difference of the key marginals. Thus (5) holds also for $\sigma_D$ in this weighting.

For a fixed $D$, the open side of the punctured cube is the partial matching $P_D$ taking $y$ to $z$ along the steps $a,b,c$ in order on $YZ$. Choosing an opposite page gives the target $s,y,z$. For **any** bounded function of $D,y,z$, even with a separate bounded multiplier on $D,s$, we can insert the sign $f(s,y)$ into this average and obtain $o(1)$. Indeed first average it on the page side using $\sigma_D$, then use (5) with the multiplier and the fact the open side uses each $y$ at most once. The total number of punctured cubes is $(1/128+o(1))n^5$ by [seven angles (1)](seven-angles.md). The same argument applies to $g(s,z)$ since each $z$ is used at most once. We obtain the vanishing moments $f,g,fh,gh$. Repeat with $Y$ as output using $P_Y$ in (1). This supplies $h,fg$ as well. Expansion of the three sign indicators proves (2).

Now use the occupied marginal opposite any output axis. The count equals $\sum_D B_D^2$ by closing the open path. Dividing by $n^5$, (2) gives $1/256+o(1)$. The first moment in units of $n$ is $1/16+o(1)$ by shadow rectangles. This proves (3). The three-owner conclusion follows by the same exclusions as [five and seven §6](five-seven.md) and its conflict and sampling bounds.

## 4. A necessary matching identity in the negative case

For either axis used in (1), say $X$, if $\xi\to-1$ we get the stronger matching comparison
$$
 \mathbb E_D\frac1n\sum_{y\in\operatorname{dom}P_D}
 \mathbb E_{s\sim\sigma_D}
         | f(s,y)+h(y,P_D y)g(s,P_D y)|^2=o(1).                    \tag{6}
$$
The square is $2+2fgh$ on the target. Initially the estimate has the extra weight $B_D/n$ and then (3) removes it. In particular even with a key-dependent signed multiplier on both incident signs, their comparison in (6) is on the **same actual open matching**. A small cut norm for $f$ or $g$ individually does not control this joint product.

If in addition there is no missing three-owner target of group cost at most nine, every two-hit target turns into a double negative by [seven angles (4)](seven-angles.md). Under $K=o(n)$ each of the three choices therefore supplies $\Omega(n^3/K)$ distinct such angles by [five and seven (2)](five-seven.md) and the involution at that pivot. This last assertion needs absence after turning. A small weighted $P_X$ or $P_Y$ alone does not give that absence.
