# Horizontal independent sets as polar codes and an exact two-point obstruction

[Provisional local hand proof for [horizontal squares §1](../horizontal-squares.md). This note uses no inverse theorem. Applications back to square marks still require the independent transfer inputs of that note.]

## 1. The opposition chart

Let $p$ be an odd prime, $V=\mathbb F_p^m$, $N=p^m$. Identify $r\wedge s$ with the skew matrix $rs^\top-sr^\top$. On $V\times\bigwedge^2V$ take the graph
$$
          (r,z)\sim(s,w) \quad\Longleftrightarrow\quad
                    r\ne s,\quad w-z=r\wedge s .                      \tag{1}
$$
This is the graph in BES §12.758. Write $\lambda_m$ for its independence ratio.

Consider the parabolic quadratic form $Q(x,y,t)=x^\top y-t^2$ on $V\oplus V\oplus\mathbb F_p$. The maximal totally singular spaces have dimension $m$. Use these spaces as vertices, joining those intersecting in dimension $m-1$. This is the dual polar graph of type $B_m(p)$. Its opposition chart at the vertical generator $(0,V,0)$ consists of all generators disjoint from that generator. The map
$$
     (r,z)\longmapsto U(r,z)=\{(x,(z+rr^\top)x,r^\top x):x\in V\}
                                                                         \tag{2}
$$
identifies (1) with the induced graph on this chart.

Indeed projection to $x$ is injective on any such generator since $x=0$ forces $t=0$ by singularity, and the vertical intersection is trivial. On the resulting graph of two linear maps singularity forces the first map minus $rr^\top$ to be skew. Conversely (2) is singular. The codimension of the intersection is the rank of the stack of $w-z+ss^\top-rr^\top$ over $(s-r)^\top$. At $s=r$, a nonzero skew difference has rank at least two. Otherwise rank one requires the upper matrix to be $u(s-r)^\top$ for some $u$. Its symmetric part forces $u=s+r$. Indeed if $ad^\top+da^\top=0$ with $d\ne0$, one nonzero coordinate of $d$ first forces the same coordinate of $a$ to vanish, then all coordinates vanish. This proves (1).

## 2. Comparing independence ratios

Let $\rho_m$ be the largest size of a minimum-distance-two code among all generators, divided by their number, with distance $m-\dim(U\cap W)$. Equivalently this is the maximum density of a partial ovoid of the **dual** polar space, since a line is given by the generators extending a fixed singular $(m-1)$-space. Then
$$
 c_m\lambda_m\le\rho_m\le\lambda_m,\qquad
           c_m=\prod_{j=1}^m(1+p^{-j})^{-1}\ge e^{-1/(p-1)}.         \tag{3}
$$

For completeness the space splits into $m$ hyperbolic planes and one anisotropic line. Any singular subspace extends to a hyperbolic basis on its paired part by successively choosing a partner pairing to one with the first vector and subtracting a suitable multiple of that vector to make the partner singular. Project the remaining singular vectors into the orthogonal complement of this pair. At any remaining odd dimension at least three, a nondegenerate form over $\mathbb F_p$ has a nonzero singular vector. In diagonal coordinates $aX^2+bY^2+cZ^2$ suffice, because the two value sets $aX^2$ and $-c-bY^2$ of size $(p+1)/2$ intersect. The final one-dimensional coefficient is unique up to squares by the determinant. This gives both transitivity on generators and the same smaller-rank form on the perpendicular quotient by any singular point.

There are $(p^{2m}-1)/(p-1)$ singular projective points, by first fixing $x\ne0,t$ in $Q=0$ and then adding the $x=0$ solutions. Each generator has $(p^m-1)/(p-1)$ points. Counting incident pairs of points and generators recursively thus gives $\prod_{j=1}^m(p^j+1)$ generators, whereas (2) gives $p^{m(m+1)/2}$ in the chart. Embed an independent set from the chart for one inequality in (3). Intersect an independent set in the whole graph with a uniform isometric translate of the chart for the other. The lower estimate on $c_m$ follows from $\log(1+t)\le t$.

In particular $\lambda_m\to0$ is equivalent to $\rho_m\to0$. This equivalence has no assertion of equal positive limits. It uses distance two in type $B$, not the symmetric matrix model for type $C$.

## 3. The two-point relaxation

For a finite graph on $v$ vertices, let $\Theta$ be the maximum of $\mathbb E_{x,y}L_{xy}$ over real symmetric positive semidefinite matrices $L$ with diagonal one, all entries nonnegative and all edge entries zero. For vertex-transitive graphs it upper bounds the independence ratio by averaging the indicator outer product of an independent set over automorphisms and dividing by its density. The graph (1) is transitive by left translation in the group of [horizontal squares §1](../horizontal-squares.md).

For (1), $m\ge2$, the exact answer is
$$
                    \boxed{\quad\Theta=\frac{1+p/N}{p+1}.\quad}        \tag{4}
$$
Thus the strict asymptotic improvement in [horizontal pencils §5](../horizontal-pencils.md) goes beyond this relaxation.

For the upper bound write $M$ for the stochastic adjacency matrix excluding the zero step. Central Fourier expansion of the walk including zero gives a kernel $N^{-1}\chi(\xi(r\wedge s))$ on $V$, for each alternating form $\xi$ and a fixed primitive additive character $\chi$. This Hermitian matrix squares to $p^{-k}$ times averaging on radical cosets when the rank is $k$, by character orthogonality. Nonzero forms have $k\ge2$. The trivial form gives averaging. Subtract the zero step to see $M\succeq(1+c)J/v-cI$ with $J$ all ones and $c=(N/p+1)/(N-1)$. Now $\operatorname{tr}(ML)=0$ implies $\Theta\le c/(1+c)$ as claimed.

## 4. A matching positive semidefinite certificate

On the target $V_2=\mathbb F_p^2$, identify the central coordinate with a scalar using the determinant. Put
$$
     k(u,t)=\chi(t)\begin{cases}1&u=0,\\-1/(p-1)&u\ne0.\end{cases}
$$
Use $k(g^{-1}g')$ as a Hermitian kernel on the target group. After removing the phases on the two central coordinates this is the pullback of
$$
       \frac p{p-1}\left(I-\frac1p(\chi(-\det(u,v)))_{u,v\in V_2}\right).
$$
The normalized transform inside is a Hermitian involution by orthogonality, hence the kernel is positive semidefinite. The mean is zero by the central phase.

Choose a uniform independent pair of linear forms $\xi,\eta$ **conditioned to have rank two**. They induce the surjective group homomorphism
$$
            (r,z)\mapsto ((\xi(r),\eta(r)),(\xi\wedge\eta)(z)).
$$
The average of the pulled back kernels, denoted $K$, is positive semidefinite with diagonal one and mean zero. We now compute it on a group difference $(r,z)$, where the actual difference between vertices of (1) is $(s-r,w-z-r\wedge s)$.

For an ordered basis change of the two forms by a matrix of determinant one, the central reading stays fixed and any nonzero vector reading is uniform on the nonzero vectors. Thus we can replace the piecewise factor of $k$ inside this average by $(1+1/p)\chi(\xi(r))-1/p$. The mean over a uniform nonzero vector is indeed $-1/(p-1)$. Temporarily drop the rank conditioning and take the unrestricted expectation
$$
 F(r,z)=\mathbb E_{\xi,\eta}\left[((1+1/p)\chi(\xi(r))-1/p)
                                             \chi((\xi\wedge\eta)(z))\right].
$$
Averaging first in $\eta$ forces $\xi$ into the annihilator of the image of $z$. Consequently
$$
   F(r,z)=p^{-\operatorname{rank}z}
       \begin{cases}1&r\in\operatorname{im}z,\\-1/p&r\notin\operatorname{im}z.\end{cases}
$$
The dependent pairs contribute $D(0)=((p+1)N-p)/N^2$ when $r=0$ and $D(r)=-p/N^2$ otherwise. To see the second value, the $N$ pairs with $\xi=0$ give total $N$, and the $p$ choices of $\eta$ per nonzero $\xi$ give $-(p+1)-(N-1)$ in total. Thus
$$
             K(r,z)=\frac{F(r,z)-D(r)}{(1-1/N)(1-p/N)} .
$$
In particular this is real. For $r\ne0$ the minimum occurs on horizontal steps $z=0$, where it equals $-c$. For $r=0$ use $F\ge1/N$ and $N\ge p^2$ to obtain $F-D(0)\ge-1/p+p/N^2$. Therefore $L=(K+cJ)/(1+c)$ is feasible and attains (4).

## 5. The full graph

On the full dual polar graph the same relaxation is exactly $1/(p+1)$. Every line has $p+1$ generators, represented by $p+1$ mutually orthogonal unit vectors in any feasible Gram realization. Averaging the line means gives the global mean vector. The squared norm is at most $1/(p+1)$ by Jensen.

For the lower bound put $P(U,W)=(-1/p)^{m-\dim(U\cap W)}$. For each $U$ its row sums to zero over each line. Indeed if the line core is $D$ of dimension $m-1$ and $i=\dim(D\cap U)$, then $\dim(U\cap D^\perp)=i+1$ since $D\cap U^\perp=D\cap U$ by maximal singularity of $U$. The extra direction determines exactly one extension of $D$ on which the intersection dimension is $i+1$. The other $p$ intersections have dimension $i$.

Let $\mathcal K$ be the space of functions summing to zero on all lines. The image of $P$ lies in $\mathcal K$. On the other hand $P$ is a linear combination of incidence Gram matrices indexed by $j$-dimensional singular spaces, $0\le j\le m$, because their entries count the $j$-spaces in each intersection, a triangular basis of functions of the intersection dimension. Those with $j<m$ annihilate $\mathcal K$ by summing the line equations over all line cores containing a given $j$-space. The last matrix is the identity. Thus $P$ acts on $\mathcal K$ by a scalar, vanishes on the orthogonal complement by symmetry, and the scalar is positive by the trace. Since the row sums vanish, $(J+pP)/(p+1)$ is feasible with the asserted mean. This gives a two-point obstruction on both graphs, without any attainment claim by actual codes.


## 6. Comparisons and finite checks

For earlier study of last subconstituents of orthogonal dual polar graphs in odd characteristic see [Li, Wang, Guo and Ma](https://arxiv.org/abs/1105.4238). This is a background comparison based on the abstract. For generator packings, see [Schmidt and Weiss, §2 and Corollary 3.2](https://arxiv.org/pdf/2508.12806#page=9). Their Corollary 3.2(a) on types $B,C$ assumes odd minimum distance. The even clause in (b) uses type $D$. We give the arguments for (3) and both two-point values directly. No claim of priority for these geometric or spectral descriptions is intended.

The [finite checks](check_horizontal_polar.py) compare 38,224 chart pairs, verify 516,192 evaluations of pullbacks through actual surjections and check 25,936 line sums in the full rank-two polar graphs at three and five. The central phase sums are compared as integral polynomials modulo $1+x+\cdots+x^{p-1}$. These computations are independent of any asymptotic transfer.

## 7. A limitation of fixed additive block substitutions

One tempting approach is to apply a density theorem for changing blocks of coordinates, then send the changed word to a horizontal edge. A version where the projected vector changes by a prescribed increment for each block, with a central correction depending only on the word, cannot send every such change to an edge if two disjoint changes have independent increments. Indeed the four completions on the two disjoint blocks form a square. Let the initial projected position be $r$ and the increments $a,b$. The sums of the required central changes along the two paths from $r$ to $r+a+b$ are
$$
          r\wedge(a+b)+a\wedge b,\qquad
          r\wedge(a+b)-a\wedge b .
$$
They differ as $p$ is odd. This rules out that direct substitution even if the central correction uses arbitrarily many auxiliary entries, provided the two operations commute on the word and the projected increments do not change with the other operation. It does not rule out choosing which edge to use from several possible changes or a formulation with noncommuting operations. In particular we do not invoke the proposed [polynomial density Hales–Jewett proof, Theorem 1.1](https://hexagonmath.org/pdf/2612.02600v1#page=2).

