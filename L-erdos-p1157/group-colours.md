# Two colours on arbitrary finite group tables

[PROOF, provisional hand proof for priority review] I obtain an absolute $c>0$ such that in every sufficiently large finite group of order $n$, every two-colouring of its multiplication table gives at least $cn^3$ monochromatic four-sets on at most seven points of the three separate parts. We count **all three orientations**. Together with [matrix flips](matrix-flips.md) and the large-degree averaging in [averaged flips §1](ramsey/averaged-flips.md), this implies a strict half gap on **all finite group tables**. See [group gap](group-gap.md) for the combined statement.

The main inputs are [half cap](half-cap.md), [Ramsey switch (1)–(4)](ramsey-switch.md), and, only on the final bounded-image quotient, the subgroup comparison in [product steps §§2,3,7](ramsey/product-steps.md) and the bounded-class nilpotent palette theorem in [nilpotent palettes §§1–2](ramsey/nilpotent-palettes.md). The last input uses the topological partition theorem stated there. No claim of external verification or priority is made.

## 1. Three rotations of a square inequality

Suppose along a sequence of finite groups $L$ with $n=|L|\to\infty$ the conclusion fails. Write the cells as $xyz=1$. The colour $f$ is a sign on this set, identified with functions on any two coordinates. Each of its three cut norms is $o(1)$ by applying the half cap to both colours. All $L^2$ norms and expectations are normalized. In each orientation, on matched cells of **the same** colour the two crossed signs are opposite except on $o(n^3)$ samples. For example apply the single-colour observation in [matrix flips §1](matrix-flips.md) for each colour.

On functions of $x,y$ put
$$
 \begin{split}
 R_X f(x,y)&=\mathbb E_h f(xh^2,h^{-1}y),\\
 R_Y f(x,y)&=\mathbb E_h f(xh,h^{-2}y),\\
 D_Z f(x,y)&=\mathbb E_h f(xh^2,h^{-2}y).
 \end{split}                                                     \tag{1}
$$
These are the two opposite-cell operators and the line-square operator. For instance, starting at $(x,y,z)$, switch the pair $y,z$ at the fresh first coordinate $xh$. The new second coordinate is $h^{-1}y$, and the third is $y^{-1}h^{-1}x^{-1}$, so the new first coordinate is $xh^2$. Switching at $h^{-1}y$ gives the second formula. In the $z$-matching the relative permutation acts by uniform left translation, whose square at $x$ is $xh^2$ upon conjugating the translating element. Thus by [Ramsey switch (2),(4)](ramsey-switch.md),
$$
       \langle f,(D_Z-R_X-R_Y)f\rangle\ge 1-o(1)                  \tag{2}
$$
and cyclically. Indeed the parity error at $X$ has twice its probability equal to $-\langle f,R_X f\rangle+o(1)$. Off the union of the two parity errors the opposite signs agree. Also, pointwise in mean positive excess,
$$
                        f R_X f\le 0 .                           \tag{3}
$$
To see this, given $y,z$, a fresh first coordinate gives matching signs equal with probability $1/2+o_{L^1(y,z)}(1)$ by the cuts. On equality the crossed signs disagree except on negligible mass. This proves (3) and both rotations of it.

## 2. A sharp upper bound and its three equality types

Here we use elementary unitary representation theory of finite groups. Under the commuting changes
$$
         (x,y,z)\mapsto (a x b^{-1}, b y c^{-1}, c z a^{-1})
$$
use the joint isotypic decomposition for the three vertex actions. Formula (1) commutes with these changes by the invariance of $h$ under conjugation. Index the inner action at $b$ by its type in the right translations of the variables $x,y^{-1}$. On matrix coefficients of $\pi(x)\otimes\rho(y^{-1})$ the three operators act on the right indices by
$$
 \mathbb E_h \pi(h)^2\otimes\rho(h),\qquad
 \mathbb E_h \pi(h)\otimes\rho(h)^2,\qquad
 \mathbb E_h (\pi(h)\otimes\rho(h))^2 .
$$
Here $\pi,\rho$ are irreducible. The two outside types are dual to $\pi,\rho$ up to the convention for the regular action. Their dimensions are unambiguous. On a type $\tau$ of dimension $d$ for the middle action the last operator acts by $\nu_\tau/d$ with $\nu_\tau\in\{0,1,-1\}$. This follows by contracting the invariant projection on $\tau\otimes\tau$ against the interchange. The value $+1$ means an invariant symmetric nondegenerate form, equivalently a real orthogonal representation in suitable coordinates. In fact the antiunitary given by the unitary normalized symmetric form squares to the identity and one takes an orthonormal basis of its fixed real space.

The first operator vanishes except on $\tau\simeq\pi^\vee$, where it acts as interchange divided by $d$ on the multiplicity space. To check indices, take orthonormal invariant tensors $v^\alpha_{ijk}$ in $\pi\otimes\pi\otimes\rho$, diagonalizing interchange of $i,j$ with eigenvalues $s_\alpha$. The matrix of this operator has entries
$$
 \sum_{j,\alpha} v^\alpha_{i j k}\overline{v^\alpha_{j l m}}
      =\sum_{j,\alpha}s_\alpha v^\alpha_{j i k}\overline{v^\alpha_{j l m}} .
$$
For each $\alpha$, the slices on the first index, multiplied by $\sqrt{\dim\pi}$, form an orthonormal copy of $\pi^\vee$ in $\pi\otimes\rho$. Different copies are orthogonal by Schur's lemma and the orthonormality of the tensors. Negative eigenvalues therefore require $\rho^\vee$ in $\bigwedge^2\pi$. The second operator has the exchanged description.

In particular
$$
                     D_Z-R_X-R_Y\preceq I.                       \tag{4}
$$
We record the near-equality information on each joint isotypic summand. All bounds below use an absolute spectral gap off the listed possibilities.

* If $d=1$, neither subtraction can increase the eigenvalue. Equality requires a real middle character.
* If $d=2$, a negative first term requires $\dim\pi=2,\dim\rho=1$ and a negative second term requires the reverse, so at most one contributes. Equality requires the real middle type and the negative copy. In the equality case with a negative first term, $\pi$ is real orthogonal irreducible of degree two and $\rho=\det\pi$. The determinant is nontrivial, since finite planar rotations commute. The middle copy is unique, as tensoring by a character preserves irreducibility.
* If $d=3$, equality requires the real middle type and both negative copies. Thus $\pi,\rho$ are both equivalent to the real middle type. The exterior square of a real orthogonal three-dimensional representation is its twist by the determinant. Equality requires this twist to be equivalent to the original. Taking determinants gives $\det\pi=1$. The two negative spaces coincide since the intertwiner in the alternating square is unique and the volume tensor is alternating in every pair. On their complement the upper bound is at most $1/3$. If the two required negative copies do not both exist, the upper bound is at most $2/3$.
* For $d\ge4$ the upper bound is $3/d$.

Apply (2),(4) on all three axes. Since the types at all three vertices are now real up to a total squared error $o(1)$, dualization conventions disappear. If any type has degree two, the other two must have degrees two and one. If any has degree three, all three are the same rotation representation. On the degree-three alternating summand all three opposite operators act by $-1/3$, by the volume tensor. One way to verify compatibility under rotation is to identify functions on $xyz=1$ with functions on $L^3$ invariant under common right translation, via $(x,y,z)=(a b^{-1},b c^{-1},c a^{-1})$. The multiplicity space is then exactly the invariant tensor space on the three right indices. The two interchanges above use the indicated two of these three indices, by writing $x=a b^{-1}, y^{-1}=c b^{-1}$.

Consequently there are orthogonal real components
$$
       f = l + t_X+t_Y+t_Z+w+o_{L^2}(1),\qquad
           R_X f=-t_X/2-w/3+o_{L^2}(1).                          \tag{5}
$$
Here $l$ uses only real characters at all three vertices. The terms with a trivial vertex type have negligible norm, since averaging over that vertex action is conditioning on the opposite single coordinate, controlled by its line means. The component $w$ uses the common three-dimensional alternating summand. The component $t_X$ has the form
$$
      t_X(x,y)=\sum_{\pi} a_\pi(x)\lambda_\pi(y),
      \qquad \lambda_\pi=\det\pi,                                \tag{6}
$$
where $a_\pi$ is in the coefficient space of $\pi$ of degree two as above. The components $t_Y,t_Z$ are its cyclic versions with independent coefficients. For example a summand of $t_Y$ is also a coefficient in $y$ times a character of $x$, since $xyz=1$ and twisting the coefficient by its determinant stays in its coefficient space. For $R_X$, the other two planar types have zero contribution because either the first two vertex dimensions differ, or the degree-two vertex pair is not the one required for this operator. Equivalently use (1) on the three cyclic descriptions. Every retained subspace is closed under conjugation. No discreteness assertion about the possible orders of the rotations in (6) has yet been made.

## 3. Two fixed normal subgroups

First, a finite irreducible subgroup of $SO(3)$ has order $12,24$ or $60$. Here and below irreducible means that there is no invariant real line. Indeed for a group of order $N>1$ count pairs of a nonidentity rotation and a fixed point on the unit sphere. Each such rotation fixes exactly two points, and each point stabilizer is cyclic. Taking one stabilizer order $e_i\ge2$ per orbit with nontrivial stabilizer gives
$$
          \sum_i(1-1/e_i)=2-2/N .
$$
Two orbits imply both points are fixed globally. In the three-orbit case the orders after sorting are $(2,2,j),(2,3,3),(2,3,4),(2,3,5)$. The first case has an orbit of size two and preserves a line. The other orders of the group are $12,24,60$.

Let $m=120$ and use the normal subgroups
$$
        H=\langle g^m:g\in L\rangle,\qquad
        K=\langle g^{2m}:g\in L\rangle .
$$
Write $J$ for either one. Both $l$ and $w$ factor through $L/H$. In (6) the image of $J$ consists of rotations, and hence is cyclic. Let $t_{X,J}$ be the subsum of $t_X$ with nontrivial image on $J$. On each cell $(r,s)$ of $L/J$ the decomposition (5) now reads, for $x\in r,y\in s,z=(xy)^{-1}$,
$$
          f(x,y) = p_{rs}+a_{rs}(x)+b_{rs}(y)+c_{rs}(z)
                         +e(x,y),                               \tag{7}
$$
where $p_{rs}=\mathbb E[f\mid r,s]$. The three letters $a,b,c$ are the respective restrictions of $t_{X,J},t_{Y,J},t_{Z,J}$. They have mean zero in their individual cosets, and the total squared error is $o(1)$ by orthogonal projection. The three individual variables are pairwise independent uniform on their cosets. A change of coset representatives may invert rotations but preserves all the character orders. Moreover $(R_X f)(x,y)$ is a constant on this cell minus $a_{rs}(x)/2$, up to global $o_{L^2}(1)$ by (5).

Two facts about variation in $x$ will be useful.

1. For the part of $a_{rs}$ from rotation characters on $J$ of order **greater than two**, group terms in (6) by $\lambda=\det\pi$. Their restrictions to $r$ after removing $\lambda(y)$ are mutually orthogonal for distinct $\lambda$. Indeed on $x=x_0 h$, $h\in J$, each coefficient uses just a character of $J$ and its inverse. For order greater than two, conjugation by $g$ either fixes that character or takes it to its distinct inverse, according to $\lambda(g)$. Thus this pair of characters determines $\lambda$. Order-two characters are orthogonal to these terms as well. Write $b^J_\lambda(r)$ for the squared norm in $x\in r$ of the indicated group of terms, and $b^J(r)=\sum_\lambda b^J_\lambda(r)$. These quantities are independent of $s$.
2. The weights satisfy
$$
      \sup_\lambda\mathbb E_r b^J_\lambda(r)=o(1),\qquad
      \mathbb E_{r,s}\left(\|a_{rs}\|_2^2-1\right)_+=o(1).        \tag{8}
$$
For the first assertion the global projected space is inside functions $v(x)\lambda(y)$, so its projection of $f$ is small by the cut of $f$ and boundedness. For the second, average (7) at fixed $x,s$ and use the orthogonal bound in each fibre, with the $L^2$ error. In particular $\mathbb E_r(b^J(r)-1)_+=o(1)$.

## 4. Variation forces dependence on just the row after one refinement

Fix any $\eta>0$. At the $H$ level retain rows $r$ with $b^H(r)\ge\eta$, and let $R\subset L/K$ be their entire inverse image. On cells with first index in $R$ we claim
$$
     \mathbb E 1_R(xK)\left|f(x,y)-\mathbb E[f\mid x,yK]\right|^2
                       =o(1).                                    \tag{9}
$$
Here expectations without explicit constraints have full denominators. In proving it we can choose any sequence of retained $H$-cells on which the following conditional errors tend to zero. Use the squared errors in (7) and the $R_X$ approximation after it, and the positive part in (3). Their global averages vanish. If (9) failed, its error is bounded on each cell, so such a sequence with positive error would exist.

Suppress the subscripts on an $H$-cell. The function $R_X f$ is bounded by one and is approximated by a function $k(x)$ of variance at least $\eta/4$ by (7),(8) and the description after (7). Clip $k$ at $\pm1$, losing $o(1)$ in $L^2$. On a set $U$ of relative row density bounded below in terms of $\eta$, its modulus is bounded away from zero. By (3), $f(x,y)$ is therefore $-\operatorname{sgn} k(x)$ except on negligible mass above $U$. Thus
$$
               \mathbb E_{x\in U,y\in s}|b(y)+c(y^{-1}x^{-1})|^2=o(1).
                                                                    \tag{10}
$$
Indeed the expression in the modulus in (10) is the centred part in $y$ of the approximation in (7).

We will show that if the norms of $b,c$ are nonnegligible, (10) can be used on row sets with limiting density at least $1/2$. Write $x=x_0 h,\ y=k y_0$ with $h,k$ uniform on $H$. Then $z=y_0^{-1}(h k)^{-1}x_0^{-1}$. In these parametrizations the varying terms come from linear characters of $H$, including in the function of $hk$ obtained from the third term. Orthogonality in $k$ gives the sum of
$$
                  \mathbb E_{h\in U'}|b_\chi+c_\chi\chi(h)|^2
$$
where $U'$ corresponds to $U$. Thus large surviving orders are excluded only if characters of those orders cannot be nearly constant on $U'$. For a fixed density $\alpha=|U'|/|H|$, orders $\ge 4/\alpha$ do have that property. Orders smaller than this may have an entire level set containing $U'$.

Here we use the conditional errors also for the other two rotations of (3),(5). We may do this in the original selection of cells. Pass to a joint limiting law of the three bounded conditional means $A=\mathbb E_y[f\mid x]$, $B=\mathbb E_x[f\mid y]$, $C=\mathbb E[f\mid z]$ within the cell, and the sign. By (7) the means are within $o_{L^2}(1)$ of $p+a,p+b,p+c$ respectively, with $p=p_{rs}$. In the limit they are pairwise independent, each of mean $p$, and
$$
      f=A+B+C-2p,\qquad
      (t_A-A) f\le0,\quad (t_B-B) f\le0,\quad(t_C-C)f\le0          \tag{11}
$$
for constants obtained from (5). Indeed the constant parts of $R_X f,R_Y f,R_Z f$ in the cell stay bounded by their $L^2$ approximations. The conditional expectation of $f$ given $A$ equals $A$ by pairwise independence, and likewise on the other axes.

Here $A$ is nonconstant by the variance lower bound. If $B$ or $C$ is constant, (10) and the zero means give constancy of both. Otherwise all three are nonconstant. By (11), each variable must have a positive atom at $1$ or $-1$, since off those endpoints it must equal its threshold. Endpoints of opposite sign cannot occur on two distinct axes, by pairwise independence and the fact that the sign is determined there. Thus each variable has exactly two values, a common pure sign and one interior value. Negate everything if needed to take the sign to be $+1$. On $A=1$ the other two variables sum to $2p$, and their individual distributions here are unchanged by independence from $A$. As both are nonconstant and have maximum one, this gives opposite centred two-point laws, each with values $\pm(1-p)$ after centring. The same holds for $A$ by using $B=1$. Hence each has probability $1/2$ of its pure value. In the finite cells choose the rows where the first conditional mean approaches this endpoint, using a tolerance tending to zero sufficiently slowly. The sets have density tending to $1/2$ and satisfy (10) by the conditional means themselves.

For every character of order at least three, its mean on a set of density at least $.49$ has modulus bounded away from one by an absolute constant. An arc of relative length $1/20$ contains at most $1/20+1/3$ of its mass under the original uniform law. Thus (10) kills the total squared norms on these characters. Every remaining character of order one or two on $H$ is trivial on $K$ because each generator $g^{2m}$ is a square in $H$. This proves (9), since after $x,yK$ are given both $yK$ and $zK$ are known. The two-level refinement is what allows an order-two ambiguity on $H$.

## 5. Two rows, two columns and a binary cube

We claim $\mathbb E b^K=o(1)$. Fix a contrary subsequence. By (8) and the tower of restrictions there are $\eta,\delta>0$ such that a set $R_0$ of $K$-rows of density at least $\delta$ lies above the retained $H$-rows of §4 and has $\delta\le b^K(r)\le2$. Indeed for each $H$-row the average of $b^K$ over its children is at most $b^H$ there. Each term counted at $K$ is counted at $H$ and the orthogonality argument of §3 separates the retained character pairs from the rest on $H$. Thus discarded parents of weight less than $\eta$ cost at most $\eta$ in the total average, and large children above two cost $o(1)$ by (8).

At row $r$ in $R_0$ independently draw a character $\lambda_r$ with law $b^K_\lambda(r)/b^K(r)$, understood as a distribution used afresh at each sampled position. For uniform independent $r,r'$ in $R_0$ write
$$
      I(r,r')=\Pr_{\lambda_r}\{\lambda_r(r^{-1}r')=1\}.
$$
We need the uniform lower bound
$$
                 \mathbb E_{R_0^2} I(r,r') I(r',r) \gg_\delta 1 . \tag{12}
$$
In fact the mean of $I$ tends to $1/2$. Apply Cauchy and Bessel on the characters to the sum of the mean squares of their averages over $R_0$, bounded by $1/\delta$, and use (8) to see that the largest probability of any character after averaging the row tends to zero.

To exclude opposite answers almost surely, project $L/K$ onto its elementary abelian two-quotient $V$ by the subgroup generated by squares. Every $\lambda_r$ factors through $V$. Take a uniform affine image $v+\sum_{j=1}^4 u_j h_j$ of each $u\in\mathbb F_2^4$, using five independent uniform elements of $V$. At each of the sixteen positions independently lift uniformly to a row above that image. With probability at least $\delta^{16}$ all rows are in $R_0$. This is the ordinary iterated Cauchy inequality on a cube applied to the fibre densities. Explicitly, the $k$-cube average of $g$ is the average over $h$ of the $(k-1)$-cube averages of $g(\cdot)g(\cdot+h)$ and induction and Jensen give $(\mathbb E g)^{2^k}$. Different positions have independent uniform row marginals in pairs, even when collisions are possible. Given all rows in $R_0$ sample characters at all positions independently. Their bits on the $h_j$ give vectors $l_u\in\mathbb F_2^4$. Opposite answers at every distinct pair would imply
$$
                (l_u+l_v)\cdot(u+v)=1\qquad(u\ne v).
$$
The matrix on the left has rank at most $2+4+4=10$ over the binary field by expansion. The right side, with zero diagonal, is invertible in size sixteen. Thus some pair agrees. Union bound over the 120 pairs shows a positive probability of equal answers on two independently sampled rows in $R_0$. Since each answer is marginally fair up to $o(1)$, both positive has probability bounded below. This proves (12).

Now work at the $K$ level, taking $r,r'$ independent in $R_0$, $s$ uniform on $L/K$, and $s'=r^{-1}r's$. Independently choose uniform $x\in r,u\in r',y\in s$, and set $v=x^{-1}u y\in s'$. These are original matched rectangles conditioned only on two row events of positive probability. By (9) all four signs can be replaced at a total cost $o(1)$ in mean by signs $g(x,s)$ obtained by rounding the conditional means to the nearer sign, and similarly at the other three positions. Thus in this replaced experiment **the two row pairs are independent given $r,r',s$**. We do not make an independence assertion on the two original columns.

Let $U_r(s,s')$ be the probability over $x\in r$ of equal signs $g(x,s),g(x,s')$. By (7),(9) and the projection onto the order greater than two characters on $K$,
$$
 U_r(s,s')=\tfrac14\mathbb E_{x\in r}|g(x,s)+g(x,s')|^2
       \ \ge\ b^K(r) I(r,r')-o_{L^1}(1).                         \tag{13}
$$
Indeed in each orthogonal group of terms of §3 the two factors $\lambda(s),\lambda(s')$ add to zero or to twice the first sign. The errors at each of the slots tend to zero in mean square, and their effect on squared norms is $o(1)$ by Cauchy. The same holds for the second row, with the reverse answer.

In particular (12),(13) give positive probability that both row pairs are equal, without specifying the two colours. This forces even parity in the original rectangle on a positive fraction. We show why even parity itself is impossible here.

First restrict only the initial row $xK$ to $R_0$. On these cells (9) and the orthogonal projections in (7) at the $K$ level give $c_{rs}=o_{L^2}(1)$ in restricted mean, since a function of $x$ is orthogonal to the centred function of $z$. Therefore $R_Z f$ is constant on each of these quotient cells up to global $o_{L^2}(1)$ by (5), using the rotation of the final assertion of (7). But the variance of $f$ within each such cell is at least $\delta-o(1)$ outside a negligible fraction, by the projection onto the characters in (13) for a single column. Both colours thus have probabilities bounded below there. The rotated (3) implies that these constants tend to zero in absolute mean. Consequently
$$
              \mathbb E [f(x,y) f(u,v)\mid xK\in R_0]=o(1).
$$
Here $u,y$ are still independent uniform, and $v=x^{-1}uy$. In this same law the matched pair has correlation $o(1)$ by conditioning on the symbol, using the unrestricted line bias of its $u$ endpoint. Hence each diagonal is equal with probability $1/2+o(1)$. By the two-colour flip they are almost never both equal. They are therefore also almost never both different. This proves negligible even parity on the one-row restriction, hence on the two-row restriction used in (13). This contradiction proves $\mathbb E b^K=o(1)$. It is important to use the one-row restriction first. The opposite diagonal correlation need not be controlled by a cut after both rows are restricted.

Rotating proves the same result for $t_Y,t_Z$. The remaining planar representations have rotation image on $K$ of order at most two. Thus $g^{4m}$ maps to the identity for every $g$ in each of these representations, and their full finite images are dihedral of order at most $8m$.

## 6. The bounded-image quotient

Factor $L$ by the intersection of kernels of the retained real characters, planar and spatial rotation representations from §§2–5. The resulting group $B$ embeds **subdirectly** into the product of their images. By (5),(6) there is a sign on $B^2$ whose pullback differs from $f$ on $o(n^2)$ cells. Indeed project onto the quotient functions and round to the nearer sign. The monochromatic probabilities on $B$ tend to zero in all orientations, since the four marginals upstairs are uniform and the quotient maps the whole experiment to the uniform experiment. These probabilities include repetitions.

Here are details giving a uniform positive palette bound in fact in the single orientation $Z$ on these quotients. The real character and dihedral factors are solvable. Among the three-dimensional images the orders $12,24$ give solvable groups. For example take the action on the Sylow three-subgroups, of number one or four. In the latter case the kernel has order dividing six and the image is in $S_4$. In the former, quotient by the normal group of order three. The order $60$ case with axis orders $2,3,5$ is simple. Indeed a nontrivial proper normal subgroup preserving a line has either a unique rotation axis (cyclic) or a characteristic axis of rotations of order greater than two (dihedral of order greater than four), contrary to irreducibility. The remaining line-preserving case of order four has automorphism group $S_3$ and centralizer in $SO(3)$ of order four, impossible for an ambient group of order $60$. To see this classification of the line-preserving case, the rotations fixing the line pointwise form a cyclic group of index at most two and elements reversing the line are half-turns in its perpendicular plane, acting by inversion. A proper irreducible normal subgroup would have order $12$ by §3. It has no element of order five, so conjugation by an element of order five permuting its eleven nonidentity elements fixes some nonidentity element. But the centralizer of this rotation fixes its oriented axis and the point stabilizer has order five. This is impossible.

A subdirect product of nonabelian simple factors is isomorphic to a direct product of such factors. Inductively the kernel of projection onto the earlier factors inside the last factor is either full or trivial. In the latter case forget the last coordinate. The simple product and the solvable projection split as a direct product. Indeed in a subdirect product of two groups, quotient each by the subgroup embedded with other coordinate identity. The two quotients are isomorphic via the given relation. Here the common quotient would be both perfect and solvable.

In the solvable projection $S$ take a Hall odd subgroup $U$ and a Sylow two-subgroup $P$. For completeness, existence of $U$ follows by induction using a minimal nontrivial normal elementary abelian subgroup $A$. Take the inverse image of a Hall odd subgroup modulo $A$. If $A$ has odd order this suffices. For a two-group $A$ the inverse image splits over $A$. In additive notation for $A$, a section over the odd quotient gives a cocycle $b(g,h)$. Averaging $b(g,h)+b(gh,k)=g b(h,k)+b(g,hk)$ over $k$, dividing by the odd group order on $A$, shows $b(g,h)=a(g)+g a(h)-a(gh)$ for $a(g)=\mathbb E_k b(g,k)$. Subtract $a$ from the section.

We have $S=UP$ as sets. The group $U$ is abelian, since its images in each factor are cyclic (for the spatial rotation groups of order $12,24$ the odd order divides three). The class of $P$ is absolutely bounded since it embeds into a product of two-groups of absolutely bounded order. Put the simple product together with $U$. This gives a subgroup satisfying the fixed-density square bound by [product steps §§2–3](ramsey/product-steps.md) and [abelian steps §1](abelian-steps.md). The group $P$ has the fixed-palette square bound by [nilpotent palettes §2](ramsey/nilpotent-palettes.md). Their setwise product has the fixed-palette bound by [product steps §7](ramsey/product-steps.md). The convention $yx^{-1}$ there is a transposition and relabelling of our inputs and preserves the matched-rectangle law. This contradicts the preceding vanishing, completing the proof.

## 7. Scope of the deduction

The initial small-count assumption concerns four distinct cells on at most seven vertices. Repetitions cost at most $1/n$ in each full rectangle law. Each successful nontrivial sampling has bounded multiplicity per four-set, independent of the group. The result gives no prescribed colour and does not specify which orientation succeeds. In particular involutions can produce six-point sets. The three orientations are used in (2), (3), (5) and (11). The deduction does not assert an arbitrary finite palette theorem on general groups or the arbitrary positive-density version.

For priority review, check the spectral restriction in §2, the conditional uses of (3) inside (11), the separate roles of $H$ and $K$, and the recovery of parity on a one-row restriction before taking two row restrictions in §5. The quotient argument needs uniformity only for a bounded-class nilpotent factor and a bounded-order simple product with an abelian factor. It does not assume a density theorem for arbitrary subgroups of direct products.

[DATA] [Group checker](code/check_codex_group_colours.py) passed local finite tests on 17 groups including quaternion, symmetric and alternating examples. The accounting includes 252,332 moves, 137 spectral degrees, 5,708 column orbits, 3,027,984 sign samples, 1,000 binary cube tests and 66,066 small Boolean cells (90 meeting the threshold test, 16 with mixed variation). These check conventions and finite identities. They do not prove the asymptotic descent or the final uniform palette input.
