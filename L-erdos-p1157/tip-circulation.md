# Prescribing a pair of tip directions at the half cap

[PROOF, local hand draft] We work with $|T|=(1/2+o(1))n^2$ and $N=o(n^3)$, where $N$ counts four actual entries on at most seven vertices. Use the notation of [ordered tips](ordered-tips.md). All probabilities below are on a **uniform loose triangle** (1) with the six letters distinct within their parts, unless an arm law is specified.

## 1. Statement

Prescribe $X,Y$ and compare the meetings to the tips by arbitrary tournaments, with $X+$ denoting $x\to a$ and similarly for $Y+$. If the comparison at $Y$ comes from a linear order, put $p=\Pr(X+)$ and $p_{XY}=\Pr(X+,Y+)$. Then
$$
       \frac{p^2}{2}-o(1)\le p_{XY}\le p-\frac{p^2}{2}+o(1),
       \qquad
       p\ge\frac{1-\sqrt{7/9}}{2}-o(1).                            \tag{1}
$$
In particular all four choices of directions have positive limiting lower probability even with the two parts prescribed. If **both** orders are linear, the sharp bounds are
$$
                         1/3-o(1)\le \Pr(Y+\mid X+)\le 2/3+o(1).           \tag{2a}
$$
More precisely the joint probability is between $1/6-o(1)$ and $1/3+o(1)$, and each individual probability is $1/2+o(1)$. The conditioning in (2a) matters. The unconditioned probability that the two directions have the same sign is between $1/3-o(1)$ and $2/3+o(1)$.

We use the three cut conclusions and the opposite-cross flip of [half cap §7](half-cap.md). For the numerical lower bound on $p$ alone we also use [reverse words (12)](reverse-words.md). The section on sharpness uses the [three stars construction](three-stars.md). No independence of the ordered six-letter record is assumed.

## 2. A conserved marginal

Write $\mathbb E_*$ for uniform ordered pairs of distinct arms $(x,b,z),(a,y,z)$ at a common $z$. There are $(1/4+o(1))n^3$ of these by the cuts. Write
$$
             A=1_{x\to a},\qquad C=F(x,y).
$$
A loose triangle is exactly this law conditioned on $C=1$, of probability $1/2+o(1)$. Interchanging arms replaces $A,C$ by $1-A,1-C$ with $o(1)$ error by the flip. For any $|\phi|\le1$ on $Y$, set $D=\phi(b)-\phi(y)$. Then
$$
            2\mathbb E_* D A C=\mathbb E_*D(A+C-1)+o(1)=o(1).      \tag{3}
$$
The first equality uses the change of arms, including the sign of $D$. For the second, the constant term vanishes by symmetry and $C$ can be replaced by $1/2$ against $D$ by the cut of $F$ at each $z$. For $A$ the unnormalized sum is
$$
     \sum_{(x,b,z)\in T}\phi(b)\sum_{a\ne x}G(a,z)(2A(x,a)-1).
$$
In the inner sum $G$ can be replaced by $1/2$ at cost $o(n^3)$ overall. For each fixed $x$, take the absolute value after summing over $a$, and use the cut of $G$ with the sign of the error as the $z$ test. In the remaining sum use the cut of $F$ at $(x,b)$ and skew of $2A-1$ off the diagonal. This proves (3) uniformly even for a tournament chosen from the whole table.

Thus the directed measure on $Y$ given by $y\to b$ in the subfamily $X+$ has its two marginals at unhalved $\ell^1$ distance $o(1)$. In particular this holds on every cut in $Y$. The same applies on $Z$ and after every permutation of the parts. The two marginal estimates leave the joint law free to be asymmetric.

## 3. Converting balance into a direction

The unrestricted $(y,b)$ law on loose triangles has discrepancy $o(1)$ on products of two subsets from the uniform law. For the arm measure this follows by counting the two subsets at each $z$ with the $H$ cut. The extra test $C$ costs $1/2+o(1)$ in additive error by the cut of $F$ at each $z$.

Put $D=(b-y)/n$ using the two ranks and $q=\Pr(X+,D>0)=p_{XY}$. If $0\le a\le1$ then by (3)
$$
       q=\mathbb E[1_{X+}(1_{D>0}-D)]+o(1)
         \ge a p-\mathbb E(a-1_{D>0}+D)_+-o(1).
$$
Under independent uniform continuous ranks, $1_{D>0}-D$ is uniform on $[0,1]$ since it is a difference modulo one. The same convergence holds uniformly for the displayed test by the grid argument. Set $a=p$ to obtain $q\ge p^2/2-o(1)$. Reversing $Y$ proves the upper bound.

For completeness put
$$
       d_{ax}=\frac2n\sum_{(a,y,z)\in T} f(x,y)g(x,z),
             \qquad f=2F-1,\quad g=2G-1 .
$$
The triangle law on $(a,x)$ has density $1+d_{ax}+o_{L^1}(1)$ relative to uniform. Indeed sum $F(x,y)G(x,z)$ on the $a$ matching, expand into signs and use the cuts to drop the two singletons in absolute mean. The diagonal is negligible. Thus $2p-1=\mathbb E_{a,x} (2A(x,a)-1)d_{ax}+o(1)$, and the bound on $p$ follows by Cauchy and $\mathbb E d_{ax}^2\le7/9+o(1)$ in the cited note.

## 4. Linear orders on both sides

Use $x,a$ and $y,b$ now in their given orders. Put $m_z$ for the size of the $z$ matching and $I_z$ for its ordinary inversion count between these orders. The number of ordered arm pairs with $x<a,y<b$ is exactly $\sum I_z$. Testing $F(x,y)$ on those pairs retains half up to $o(n^3)$ by the fixed-bin argument of [ordered tips §3](ordered-tips.md), now using the cut of $F$ directly. Therefore
$$
           p_{XY}=\frac{\sum_z I_z}{\sum_z m_z(m_z-1)}+o(1).      \tag{4}
$$
Write $r_z(x),s_z(b)$ for the ranks within the matching. Then
$$
           2I_z\ge \sum_{(x,b,z)\in T}|r_z(x)-s_z(b)|.
$$
Each arm's displacement is the absolute difference of its two inversion counts, bounded by their sum. In mean over entries the two ranks are $r_X(x)/2+o_{L^1}(n)$ and $r_Y(b)/2+o_{L^1}(n)$ for the global ranks $r_X,r_Y$. Indeed apply the $G,H$ cuts to every prefix on a fixed grid, then let its mesh decrease. On the table the two global ranks divided by $n$ converge jointly to independent uniforms by the $F$ cut. Thus the sum of displacements is $(1/12+o(1))n^3$. The denominator of (4) is $(1/4+o(1))n^3$, giving $p_{XY}\ge1/6-o(1)$. Reversing $Y$ and using $\Pr(X+)=1/2+o(1)$ gives the other endpoint. This proves the joint bounds and (2a).

## 5. Sharpness

In the three stars construction take the base $b_0=x_0+z_0\bmod m$ and order $X,Y$ by their base coordinates in $0,\ldots,m-1$, breaking ties arbitrarily. Work in either colour. At every physical $z$ the arms are evenly distributed over the $m$ blocks of the base translation by $z_0$. An ordered increasing pair of rows in distinct blocks is inverted precisely when it straddles the wrap. Thus
$$
             I_z/m_z^2=(z_0/m)(1-z_0/m)+O(1/m).
$$
Ties cost $O(1/m)$. Averaging gives $1/6+o(1)$ in (4), and reversing $Y$ gives $1/3+o(1)$. This sharpness concerns the subcubic half regime. It provides no example without four-entry witnesses.
