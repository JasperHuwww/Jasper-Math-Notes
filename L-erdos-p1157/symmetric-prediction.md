# A symmetric conditional prediction at one shadow

[PROOF, provisional hand proof for independent audit] Use the half regime of [half cap §7](half-cap.md). There are three parts $X,Y,Z$ of size $n$, $(1/2+o(1))n^2$ triples in a partial Latin table and $N=o(n^3)$ sets of four triples spanning at most seven points. Put
$$
     R_0=1+N/n^2,\qquad v=n/R_0\to\infty .
$$
Write $F,G,H$ for the three shadow indicators on $XY,XZ,YZ$, and $f=2F-1$. All matrix norms below use normalized counting measure unless indicated. At $z\in Z$ let $M_z:X\to Y$ denote the actual partial matching.

## 1. Statement

Let $\lambda_j$ be the decreasing singular values of $f/n$ in ordinary matrix notation. For every $r=o(\log v)$,
$$
 \boxed{\quad B_f(r):=\sum_{j\le r}\lambda_j^2
       \le C_*+o(1),\qquad
       a=2/\sqrt{\mathrm e}-1,\qquad C_*=2a-a^2<.380728 .\quad}     \tag{1}
$$
This holds on each shadow. No centre status or multiplicity hypothesis is involved. The two-shadow bound $B_f+B_h\le2/3+o(1)$ in [multiplicity gap §6](multiplicity-gap.md) is still stronger on that sum. The two asymmetric tails of [noisy anchors §2](noisy-anchors.md) and [window ranks §2](ramsey/window-ranks.md) apply to more general prediction laws. Here we can use the stronger tail **twice** by reflecting the prediction after conditioning.

Here is the statement for more general observations. Let $D(x,y)$ take values in a fixed compact metric space with an isometric involution $\iota$.

* On the rectangle $\operatorname{dom}M_z\times\operatorname{im}M_z$ put $\pi_z(x,y)=(M_z^{-1}y,M_z x)$. Assume that
$$
       \mathbb E_{z,x,y} 1_{\pi_z\ {\rm defined}}
              \operatorname{dist}(D(\pi_z(x,y)),\iota D(x,y))=o(1).   \tag{2}
$$
* There is a partition of $Y$ into $K=o(v)$ nonempty groups such that replacing $D$ by a function of $x$ and the group $S(y)$ costs $o(1)$ in mean distance. It suffices that this be possible at every fixed accuracy, by a slow diagonal. We can alternatively partition $X$ by interchanging the axes.

Take any subsequential weak limit $(L,U)$ of $(f,D)$ for uniform independent $x,y$. Put $B=\mathbb E[L\mid U]$. Then $B$ has symmetric law. For $0\le t\le1$,
$$
    \mathbb E(1+|B|)(|B|-t)_+\le(1-t)^2,\qquad
                       \mathbb E B^2\le C_* .                    \tag{3}
$$
In particular, for any bounded continuous real prediction $c$ on the observation space the limiting squared error is at least $1-C_*$. If $\iota$ is the identity then $B=0$. One may use a joint observation with some fixed and some reversed coordinates whenever the same partition hypothesis holds for the tuple. No bound on how well a changing discontinuous function of $D$ can predict $f$ follows just from weak convergence.

## 2. Reflection and the one-sided inequality

The two-coordinate mass of the matching domain obeys
$$
               \mathbb E_z G(x,z)H(y,z)=1/4+o_{L^1(x,y)}(1).
$$
Indeed at each $x$ use the cut estimate on $H-1/2$ against the neighbours of $x$, then the degree estimate on $G$. On defined positions $f$ changes sign under $\pi_z$ with only $o(n^3)$ errors. Testing by a continuous function of both entries, changing variables by $\pi_z$, and using (2) gives
$$
                         (L,U)\ \overset{d}=(-L,\iota U).         \tag{4}
$$
Consequently the conditional expectation is odd under $\iota$ almost everywhere. In particular its law is symmetric.

For completeness the positive tail needs just the first activation bound of [flipped activation](ramsey/flipped-activation.md). Draw a group $S$ of size $m$ with probability $m/n$, and independently a uniform $x$. Write $p(x,S)=\mathbb E_{y\in S}F(x,y)$, $W=2p-1$. For any row set $I_S$ let
$$
   b_z=m^{-1}\#\{y\in S\cap\operatorname{im}M_z:M_z^{-1}y\in I_S\},
                   \qquad b=\mathbb E_z b_z=\mathbb E_x1_{I_S}p.
$$
For two labels active in this restricted matching, at least one of the opposite pairs is missing except for positive angle errors or repetitions. The sum of one ordered missing count divided by $nm^2$ is at most $\mathbb E_x 1_{I_S}p(1-p)$ by dropping the activation of the second label. Hence
$$
     \mathbb E_S b^2 \le\mathbb E_{S,z} b_z^2
                       \le 2\mathbb E_{S,x}1_{I_S}p(1-p)+o(1).
$$
Indeed discard groups smaller than $l=\sqrt{nR_0/K}$ at a cost at most $Kl/n$, and charge the rest at most $(n^2+12N)/(n^2l)=o(1)$. Use $b^2\ge 2rb-r^2$ with $r=(1-t)/2$ on $I_S=\{W>t\}$ to get
$$
              \mathbb E (1+W)(W-t)_+\le(1-t)^2/2+o(1).             \tag{5}
$$
In a joint subsequential limit of $(f,D,W)$ the conditional expectation of the last coordinate given $U$ is $B$. Indeed both $f,W$ give identical integrals against continuous tests of the group approximation to $D$, and uniform continuity pays for changing the test back. Thus (5) transfers to $B$ by conditional Jensen, as the hinge on the left is convex on $[-1,1]$. Reflect by (4) and add. This proves the first inequality in (3).

## 3. Sharp integration of the scalar tails

For $0\le h<1$ put $\psi_h(x)=(x^2-h^2)_+/(1+x)$ on $[0,1]$. It is a nonnegative mixture of $(x-t)_+$ with a point mass $2h/(1+h)$ at $h$ and density $2(1-h^2)/(1+t)^3$ for $h<t<1$. Since $(1-t)^2=2\int_0^1(x-t)_+\,dx$, (3) gives
$$
      \mathbb E B^2\le h^2+\mathbb E(1+|B|)\psi_h(|B|)
                    \le h^2+2\int_h^1\frac{x^2-h^2}{1+x}\,dx .
$$
The minimum occurs at $h=a$ since $2\log(2/(1+a))=1$. At this value the right side is $2\int_a^1 x^2/(1+x)\,dx=C_*$. The only symmetric extremal law of the scalar comparison has $|B|$ of density $2/(1+x)$ on $[a,1]$. Indeed equality forces the hinge curve to agree for all $t\ge a$ by continuity, and its right derivatives determine this density on $(a,1]$, already of total mass one. Conversely for this law the inequalities at smaller $t$ follow by extending the integral to zero. This last assertion concerns (3) alone.

In particular for every increasing convex function $\phi$ on $[0,1]$ one has
$$
      \mathbb E \phi(B^2)\le 2\int_a^1\frac{\phi(x^2)}{1+x}\,dx       \tag{6}
$$
when $\phi$ is continuous. For the hinge $(B^2-h^2)_+$ with $h\ge a$ use the same test $\psi_h$. For $h\le a$ use $(B^2-h^2)_+\le(B^2-a^2)_++a^2-h^2$. Integrate against nonnegative slope increments or approximate by piecewise linear functions. These comparisons impose a distributional restriction in addition to the second moment.

## 4. A joint inequality for the two incident shadows

Observe both $f(x,y)$ and $h(y,z)=2H(y,z)-1$ with respective observations satisfying (2) in their own orientations and with a **common** grouping on $Y$ into $o(v)$ sets giving the two approximations. The observation spaces and involutions may differ. Write $B_f^\circ,B_h^\circ$ for their limiting conditional means as in §1, and
$$
     U_f=|B_f^\circ|,\quad U_h=|B_h^\circ|,\qquad
          x=\mathbb E U_f^2,\quad y=\mathbb E U_h^2 .
$$
Here $x,y$ denote numbers instead of vertices. Only the marginal laws are used. For $0\le t\le1$,
$$
\begin{split}
 \mathbb E(1+U_f)(U_f-t)_++\tfrac12\mathbb E(U_h-t)_+^2
       &\le(1-t)^2,\\
 2x+y+\mathbb E(1-U_f)(U_f-t)_+-\tfrac12\mathbb E(U_h-t)_+^2
       &\le1 .                                                     \tag{7}
\end{split}
$$
These also hold with the two shadows exchanged.

To prove this, use the same group $S$ in §2. Let $q(z,S)=\mathbb E_{d\in S}H(d,z)$ and $V=2q-1$. We have $0\le b_z\le q$. Hence for $-1\le t\le1$ and $r=(1-t)/2$ use the better lower bound
$$
                 b_z^2\ge 2rb_z-r^2+(r-q)_+^2 .
$$
With $I_S=\{W>t\}$ the missing count gives
$$
     2\mathbb E (1+W)(W-t)_+ +\mathbb E(-t-V)_+^2
                      \le (1-t)^2+o(1) .                          \tag{8}
$$
Indeed $2rp-2p(1-p)= (1+W)(W-t)/2$. The group means in the two terms can be replaced in the limit by the two conditional expectations, by separate applications of Jensen. Both functions are convex for the entire indicated range of $t$. Reflect each distribution separately. Nonnegative $t$ gives the first line of (7). For the second use $-t$ in (8) and the two identities for $u\ge0$,
$$
 \begin{split}
 (1+u)(u+t)+(1-u)(t-u)_+ &=2t+2u^2+(1-u)(u-t)_+,\\
 \big((t+u)^2+(t-u)_+^2\big)/2 &=t^2+u^2-(u-t)_+^2/2 .
 \end{split}
$$

Adding (7), with $D_0=1-2x-y\ge0$ by its second line at $t=1$, gives
$$
          2\mathbb E(U_f-t)_+\le (1-t)^2+D_0 .
$$
Integrating from zero to one gives $x\le1/3+D_0$, hence
$$
                     3x+y,\ x+3y\ \le 4/3 .                       \tag{9}
$$
For example if $2x+y=1$ the opposite overlay $x+2y\le1$ and (9) force $x=y=1/3$. Thus equality on a single side of the old overlay estimate already requires the simultaneous endpoint for symmetric observations. At that endpoint the hinge curves equal $(1-t)^2/2$ everywhere by continuity and equality of their integrals. Both absolute means have the uniform law on $[0,1]$.

A different trade follows by integrating the first line of (7) against the measure for $\psi_a$ in §3. Define
$$
       K(s)=\int_a^{\max(a,s)}\frac{t^2-a^2}{1+t}\,dt .
$$
The extra term integrates to $\mathbb E K(U_h)$ by integrating $(U_h-t)_+$ once. Since $K(\sqrt{z})$ is convex and increasing for $0\le z\le1$ (its derivative above $a^2$ is $\psi_a(\sqrt z)/(2\sqrt z)$), we get
$$
         x+K(\sqrt y)\le C_*,\qquad y+K(\sqrt x)\le C_* .          \tag{10}
$$
In particular at $x=C_*$ one has $y\le a^2<.045397$, and in fact $U_h\le a$ almost surely. Before conditioning, (8) and equality in the positive hinge of (3) at $t=a$ give $\mathbb E(-a-V)_+^2=o(1)$ on this same sequence. This last assertion is one-sided for the actual group means.

## 5. Spectral application

For a single sign $f$ let $D$ be its rank-$l$ singular truncation restored to entry scale. We include the argument for the change of rank and the limit in order not to require any entrywise bound on a projection. Given $r=o(\log v)$, take $l\ge r$ with $l=o(\log v)$ and $\sqrt l\,\lambda_{l+1}=o(1)$. For instance take the best dyadic multiple of $\max(1,r)$ up to $\sqrt{\max(1,r)\log v}$. The sum of $l\lambda_{l+1}^2$ over these candidates is bounded by an absolute constant using the disjoint preceding half intervals. The number of candidates tends to infinity.

On the matching at $z$ write $C_z(i,j)=D(i,M_z j)$ on its domain squared and use zero padding. Write $A_z$ for the analogous matrix from $f$. As in [one product §2](ramsey/one-product.md),
$$
       \|C_z+C_z^\top\|_2
          \le\|A_z+A_z^\top\|_2+2\sqrt{2l}\lambda_{l+1} .
$$
To see this pair the left matrix with the full sum minus the two residuals, using its rank at most $2l$ and the ordinary operator norm bound $n\lambda_{l+1}$ on each restricted residual. The matrix norm in this display is the Frobenius norm divided by $n$. Thus the left side tends to zero in mean by the angular comparison.

Use the observation $\arctan D$ on $[-\pi/2,\pi/2]$ with negation. This proves (2). Every column of $D$ has norm at most one since it is an orthogonal projection of a sign column. Cover these columns at radius $\eta$ in that norm, using at most $(1+2/\eta)^l$ centres by disjoint half-radius balls. Choose $\eta\downarrow0$ slowly so that this is $v^{o(1)}$. This gives the required grouping since arctangent is Lipschitz. For $h$ one covers rows instead, and the product of the two group counts is still $v^{o(1)}$. The ranks may differ.

On a further subsequence put $b=\lim B_f(l)$. In the weak limit the observation avoids the two endpoints almost surely since $\mathbb E D^2\le1$. Write $D_\infty$ for its tangent. By truncation and the uniform $L^2$ bound,
$$
      \mathbb E D_\infty^2\le b,\qquad
      \mathbb E B_f^\circ D_\infty=\lim\mathbb E f D=b .
$$
Here the second assertion uses uniform integrability only of the first power. By Cauchy, $b\le x$ including at zero. Consequently (1) follows, and (9) and (10) hold up to $o(1)$ with $x,y$ replaced by $B_f(r_f),B_h(r_h)$ for any $r_f,r_h=o(\log v)$. The same holds for any choice of two incident shadows, including the two other pairs. When $B_f(r)\to C_*$, one has $x=b=C_*$ and $D_\infty=B_f^\circ$ almost surely by equality in Cauchy. There is then no loss of second moment and the rank-$r$ and rank-$l$ truncations differ by $o(1)$ in normalized $L^2$. No symmetry of the projected entries conditioned on being actual cells is asserted.

## 6. Checks and smaller ranks

[DATA] [Finite checks](code/check_codex_symmetric_prediction.py) include 22,410 exact signed group comparisons with their double-positive error, of which 9,986 require a nonzero correction, 1,681 pairs of reflected scalar identities and 995 numerical restricted projection tests using Jacobi rotations. These do not establish the weak-limit passage. At a smaller rank [returned masks](returned-masks.md) gives $.27$ on each sign by retaining the loss when dropping the second activation.
