# Below relative pair density two, a repeated type forces constant kernels

[PROOF, provisional hand proof] Use the finite real systems of [shadow frames §§3–5](shadow-frames.md). Let $T$ be the maximum absolute dot product between different parts. If $T<1$ and two distinct representatives modulo sign on one part have the same unsigned profile, then all three unsigned kernels are one. Thus any nonconstant system with $D=2T<2$ has only singleton types. This treats two representatives directly and also works if more are present.

## 1. Two projections

By the translation argument of [four per profile §4](four-per-profile.md), distinct representatives modulo sign in the same part also have absolute dot product at most $T$. Restore both orientations whenever making a sum or difference, counting each class mass just once. At any incident cross pair with $t=|x\cdot y|>0$ we have
$$
                  p_x(\|x\|^2-t)=p_y(\|y\|^2-t),                \tag{1}
$$
by the three pair mass equalities. Every squared norm is at least one by the marginal and second moment equations.

Write the two first-part representatives as $f+g,f-g$. They have the same squared length by isotropy, so $f\perp g$. Put $A=\|f\|^2\ge B=\|g\|^2>0$ after choosing orientations. Each other-part vector projects on this plane to one of $0,\pm f,\pm g$, by equality of the two absolute readings. Both $f,g$ projections occur on each part by isotropy. Thus $A,B\le T<1$ and $A+B\ge1$. The two first-part masses agree by (1) at a common neighbour. Denote them by $p$.

The full lists on the other parts with nonzero projection are as follows, with independent sign choices and residuals perpendicular to the plane.
$$
\begin{array}{c|cc}
     &Y&Z\\ \hline
 d\in\mathcal D &\pm f\pm d &\pm g\pm d\\
 e\in\mathcal E &\pm g\pm e &\pm f\pm e
\end{array}                                                       \tag{2}
$$
Indeed completion of $f+d$ with $f\pm g$ gives $\pm g-d$ and completing back gives both signs at $f$. All reverse and exchanged cases follow in the same way. Residuals are nonzero since $A,B<1$. Choose one representative up to sign for each residual. Within $\mathcal D$ different residuals are perpendicular. Otherwise $f+d$ and $g+d'$ interact and produce a first-part vector with projection $f\pm g$ and nonzero residual. Its absolute dot with one original representative is $A+B\ge1$, impossible. The same holds in $\mathcal E$.

Use $D_d=\|d\|^2$, $E_e=\|e\|^2$, abbreviated $D,E$ in local computations. Both are less than one by comparing the two readings of a single residual across parts in (2), and at least $1-B$ by the lower norm bound. Formula (1) gives masses $pB/D,pA/D$ at $f+d,g+d$, respectively, and $pA/E,pB/E$ at $g+e,f+e$. Applying the second moment in direction $f$ in the two parts gives
$$
               \sum_d D_d^{-1}=\sum_e E_e^{-1}
                    =\frac{1}{8pAB}.                             \tag{3}
$$

## 2. The two residual lists are orthogonal to each other

Fix $d,e$ and put $\delta=d\cdot e$. Comparing $f+d$ to $f\pm e$ gives
$$
          |\delta|<1-A\le \min(A,B,D,E).
$$
Hence $d+e$ and $d-e$ are first-part representatives by completion. Suppose $\delta\ne0$. Let $P$ be the mass at $d+e$. Complete using $f+d,f-e$ and then $g+e,g-d$. Equation (1) gives
$$
 \begin{split}
 P(E+\delta)&=pB(A-\delta)/D,\\
 P(D+\delta)&=pB(A-\delta)/E=pA(B-\delta)/E .
 \end{split}                                                     \tag{4}
$$
Thus $A=B$ and $D=E$. This conclusion applies to every nonorthogonal cross pair of residuals.

No second $d'\in\mathcal D$ is possible. For each sign $s=\pm1$, the row $d'+s e$ interacts with $f+d$ since the dot product is $s\delta$. Choose orientations so $\delta>0$. The completion in $Z$ has projection $f$ and residual
$$
                         d-sd'-e.
$$
This vector must be perpendicular to $e$ or equal to $\pm e$ by (2). The first alternative cannot hold for both signs as $\delta<E$. In the second alternative $d-sd'=0$ is impossible, so $d-sd'=2e$. Then $d'\cdot e\ne0$, giving $D_{d'}=E$ by (4). The squared lengths would be $2E=4E$, impossible. Exchanging the two parts excludes a second $e'$ as well.

With singleton lists, (3) gives $p=D/(8A^2)$. Equation (4) with $e$ negated gives the mass at $d-e$. Its contribution on its own unit direction in the first-part second moment is
$$
          p_{d-e}\|d-e\|^2=\frac{2pA(A+\delta)}{D}
                         =\frac{A+\delta}{4A}>\frac14 ,
$$
a contradiction. This proves the claimed orthogonality.

## 3. Exhausting the moments

Now each $d\pm e$ has mass $pAB/(DE)$ by (4) at zero dot product. These are all distinct classes by orthogonality of the union of the lists. On the direction of a fixed $d$ the sum of their contributions to the first-part second moment is
$$
                \sum_e 2D\,pAB/(DE)=1/4
$$
by (3). The same holds on every $e$ direction. Hence all other first-part vectors are perpendicular to the two lists.

Let an inactive second-part vector $y$, meaning one with zero plane projection, meet a residual $d$. It interacts with $g+d$ in $Z$. Their completion projects to $g$, so by the preceding paragraph it has no component in either residual list. Thus $y$ projects onto the sum of the two lists as exactly $\pm d$. The same argument applies when $y$ meets $e$ and on the third part. In particular every second-part vector has projection there either zero or one signed residual, and likewise on the third part.

The mass projecting to $\pm d$ on the second part is therefore $1/(4D)$ by isotropy, and likewise $1/(4E)$ for $\pm e$. These sets are disjoint, so (3) gives $\sum_d 1/D_d=\sum_e 1/E_e\le2$. Each summand is strictly greater than one. Thus each list is a singleton with $D=E$. The vector $d+e$ has norm squared $2D\ge1$.

## 4. No extra direction

Suppose an inactive vector on either other part meets $d$ or $e$. It is, up to sign, a residual plus a vector $h$ perpendicular to the plane and to both lists. Here $H=\|h\|^2>0$ since $D<1$. In the case $y=d+h$ on the second part, completing against $\pm g+d$ on the third produces $g\pm h$ in the first. In particular $H<1$ by the cross comparison with $y$. By (1) at $g+d$ each of these two rows has mass $pA/H$. The bare rows and these two rows already contribute in the unit $g$ direction
$$
           2pB+2pAB/H=\frac{D}{4}\left(\frac1A+\frac1H\right)
                    > \frac14 ,
$$
using $D\ge1/2$ and $p=D/(8AB)$ from (3). The other cases exchange the parts or exchange $A,B$. This contradiction eliminates all extra projections.

The mass projecting to $\pm d$ on the second part is now $2pB/D=1/(4A)$, so $D=A$. On the third it gives $D=B$. The active vectors on each of the other two parts have mass $1/(2D)$ and are orthogonal to every inactive vector across the two parts. If any inactive vector existed it would have neighbour mass at most $1-1/(2D)<1/2$, contrary to the marginal equation and $T<1$. Hence $D=1/2$. All second-part vectors lie in the four-dimensional span of $f,g,d,e$. Isotropy forces rank four and the unsigned kernels are constant.

The strict inequality matters. [Frame examples §1](frame-examples.md) at two singleton-weight indices per group has $T=1$ and two representatives per type.
