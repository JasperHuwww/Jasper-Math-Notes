# Scalar extensions of mixing Latin squares, including the skew example

**Stronger parameters.** [Linear cones](linear-cones.md) removes the fixed dimension restriction. [Sparse slopes §§2,4](sparse-slopes.md) relaxes the slope hypothesis to a product collision probability $o(q^{-1/2})$ for some fixed product length.

**Deterministic extension.** [Weighted scalar estimates](weighted-scalar.md) remove the permutation hypothesis for base squares with uniformly integrable return counts at one fixed even length, in particular the fixed-exponent twisted family.

[PROOF, local draft, unrefereed] This applies [tagged phases §5](tagged-phases.md) to a full Latin square. It gives a global cubic count in examples where (H) fails, including the bounded field-to-base ratio case of [QH counterexample §§1–5](qh-counterexample.md) with the indicated group bases.

## 1. Statement

Let $B$ be a base Latin square of order $m\to\infty$. Let $V=\mathbb F_q^d$ with $q\to\infty$ and $d\ge1$ fixed. Assign a nonzero scalar $a_s$ to every base letter. On rows $(i,x)$ and columns $(j,y)$ take the letter
$$
                     (s,y-a_s x),\qquad s=B(i,j).               \tag{1}
$$
This is Latin by solving each coordinate. A fixed invertible linear change in the internal alphabets is harmless. In particular $a_s J$ for a common invertible $J$ is allowed. Set $n=m q^d$.

Suppose that the slope law has bounded density relative to uniform, i.e. each scalar occurs $O(m/(q-1))$ times. More generally one may use
$$
 p(h)=m^{-2}\#\{(s,l):a_s/a_l=h\},\qquad
                   \sum_h (p^{*j}(h))^2=O(1/q)                \tag{2}
$$
for a fixed $j\ge1$, with convolution of masses on $\mathbb F_q^\times$. Bounded density implies (2) with $j=1$.

* If the base is the multiplication table of a group whose minimum nontrivial complex representation dimension $D$ tends to infinity, **every** assignment satisfying (2) gives $\Omega(n^3)$ nontrivial ordered boxes in every positive-density subset.
* If the base has the rectangle gap in §6, the same result holds under either weighted test (9) or (10) there. For $q$ at most polynomial in $m$, a uniformly random permutation of any assigned list satisfying (2) passes (10) with probability tending to one. The conclusion holds simultaneously for all dense subsets, including subsets chosen after seeing the assignment.

Constants may depend on the density, fixed dimension and constants in (2). In both cases one may require four edges on **exactly** seven vertices by §7. There is no assumption of independent choices of internal marked cells.

For the first part take $B$ from [QH counterexample §5](qh-counterexample.md), $d=2$, and $m<q=O(m)$ with all $a_s$ distinct. This gives a global supersaturation conclusion for that example for every assignment. It includes fixed odd characteristic in the internal field, by taking a suitable extension degree. The single-block density argument of that note gives no such global count.

## 2. Why the unmodified (H) is unavailable

Use any nontrivial additive character $\chi$ of the field and the cell test $k=\chi(x^{\mathsf T}y)$. The normalized box fourth power is $q^{-d}$. The move for letter $(s,b)$ acts on the internal coordinates by
$$
                   (x,y)\mapsto ((y-b)/a_s,a_s x+b).
$$
Thus the moved $k$ equals $k$ times two one-variable phases. For any two letters the quotient of their moved tests has box fourth power one. Equivalently, every rectangle move preserves $\Box k=\chi(u^{\mathsf T}v)$ on internal differences $u,v$. This violates the complex (H) estimate with error tending to zero. For $d=2$ the skew phase in the original coordinates also exhibits a four-slot defect as in the cited example.

## 3. Averaging the intercept

Use real unit-bounded arrays $f,g$ on the whole square and $\Box$ on ordered rectangles, as in [affine lines §4](affine-lines.md). Let $W$ be the average rectangle pullback for (1), $T_s$ the rectangle pullback on the base, and $\Pi$ the average in the internal first row and column coordinates $x,y$ keeping their differences $u,v$ and the four base indices. As in that note, these averages commute with $W$.

At frequencies $(r,t)\in V^2$ of $(x,y)$, averaging over $b\in V$ requires $t=r/a_s$. The output frequency $(a_s t,r/a_s)$ then equals the input frequency. Except at $(0,0)$ at most one scalar works, so
$$
                  \|W(1-\Pi)\|_{\rm op}\le\max_a m_a/m=o(1),
                                                                  \tag{3}
$$
where $m_a$ is the slope multiplicity. Indeed a slope atom of mass $c$ implies $p^{*j}(1)\ge c^{2j}$. It remains to estimate
$$
                W|_\Pi=m^{-1}\sum_s T_s\otimes S_{a_s},
       \qquad (S_a K)(u,v)=K(v/a,au).                            \tag{4}
$$
The second factor is the composition of a fixed swap with a dilation. On decomposing the unitary dilation action into characters $\theta$ of $\mathbb F_q^\times$, (4) acts between mutually orthogonal input and output blocks via
$$
                         m^{-1}\sum_s\theta(a_s)T_s .
$$
The swap pairs inverse characters. There is no sum of operator norm errors over the character set.

## 4. A weighted rectangle estimate for group bases

Take the base group $G$. On base rows $i,I$ and columns $j,J$ write $w=i^{-1}I,\ h=Jj^{-1}$. Let $P$ average the first row and column at fixed $w,h$. This is the invariant projection for the independent diagonal actions of left multiplication on rows and right multiplication on columns. The move
$$
            (i,j)\mapsto (sj^{-1},i^{-1}s)
$$
takes $(w,h)$ to $(h^{-1},w^{-1})$. Thus $P$ commutes with every $T_s$.

We claim that for **any** complex weights $|z_s|\le1$,
$$
          \left\|m^{-1}\sum_s z_s T_s(1-P)\right\|_{\rm op}
                          \le \sqrt{2/D}.                        \tag{5}
$$
Here are details including the tensor estimate. On any fixed number of copies acted on simultaneously, let $P'$ project to invariants of the two independent group actions. The unweighted move average is a self-adjoint contraction and has norm at most $1/D$ off $P'$. In fact its square averages left and right translations by $g$ and a uniformly random conjugate of $g$, with $g$ uniform. This follows by composing the displayed moves at two independent labels. On irreducible factors $\pi,\rho$, the conjugacy average gives $\chi_\rho(g)/\dim\rho$ times the identity, with dualization if the right action is written with the inverse. Schur orthogonality leaves zero or $1/(\dim\pi\dim\rho)$, the latter only for paired factors. This proves the norm bound and works equally for the move on two rectangles.

Let $F,H$ be unit vectors perpendicular to $P$. For the diagonal action of $G\times G$ on a rectangle, all irreducibles occurring in their nontrivial subspace have dimension at least $D$. Consequently
$$
                \|P'(F\otimes\bar F)\|_2^2\le 1/D
$$
on the double rectangle, and likewise for $H$. For example, identify $F\otimes\bar F$ with the rank-one operator $FF^*$. Averaging conjugates in a block of dimension $d_\pi$ with multiplicities gives $I_{d_\pi}/d_\pi$ tensored with a positive operator of trace the squared mass of $F$ in that block. The Hilbert–Schmidt norm squared is at most that mass squared divided by $d_\pi$. Sum over blocks. By the unweighted estimate on two rectangles,
$$
   \mathbb E_s|\langle F,T_s H\rangle|^2
    =\langle F\otimes\bar F,(\mathbb E_s T_s\otimes T_s)(H\otimes\bar H)\rangle
    \le 2/D .
$$
Cauchy gives (5). Projection of both vectors off $P$ is legitimate by commutation.

In pairing $\Pi\Box f,\Pi\Box g$ against (4), the part perpendicular to $P$ therefore costs $o(1)$. The invariant functions $P\Pi\Box f$ and $P\Pi\Box g$ can in turn be replaced in $L^2$ by their averages in $w,h$, with error at most $2/\sqrt D$ each. Indeed at fixed $w,u,v,i,x,y$ the inner average over $j$ for $f$ has form $\mathbb E_j A(j)B(hj)$ with $|A|,|B|\le1$, using $I=iw$. Its variance over $h$ is at most $1/D$ by the same rank-one averaging argument for the regular representation after subtracting the constant. Average by Jensen. Similarly varying $w$ at fixed $h$ uses right translations. The two averages commute. Thus the remaining form is
$$
               \langle K_f,W_0 K_g\rangle,\qquad
 W_0=\mathbb E_s S_{a_s},\quad
 K_f(u,v)=\mathbb E_{i,I,j,J,x,y}\Box f,                        \tag{6}
$$
where now the four base indices are independent uniform. This step uses the particular rectangle products being tested. The invariant projection itself can have large dimension.

## 5. Matrix phases

Define
$$
 \Delta(f)=\sup_{L,U,V'}\left|\mathbb E_{i,j,x,y}
 f(i,x,j,y)\chi(x^{\mathsf T}L y)U(i,x)V'(j,y)\right|
$$
over all $d$ by $d$ matrices $L$ over the field and complex unit-bounded $U,V'$. If $\Delta(f)\to0$ we show that (6) tends to zero uniformly in $g$.

Expand $K_f(u,v)=\sum_\eta c_f(u,\eta)\chi(\eta^{\mathsf T}v)$ with
$$
 c_f(u,\eta)=\mathbb E_{i,I,x}\left|\mathbb E_{j,y}
 f(i,x,j,y) f(I,x+u,j,y)\overline{\chi(\eta^{\mathsf T}y)}\right|^2.
$$
This follows by averaging $j,J$ independently and using Fourier inversion in $y$. The nonnegative coefficients have sum at most one for each $u$. Also
$$
              \mathbb E_u c_f(u,L^{\mathsf T}u)
                 = b(f\chi(x^{\mathsf T}Ly))\le\Delta(f).
$$
Here $b$ uses the whole array with the base coordinates included. The inequality follows by fixing the second row and column.

For a uniform scalar average, substitute $v=az$ and add $a=0$ as in [affine lines (4)](affine-lines.md). This gives
$$
 q^{-1}\sum_{a\ne0}\langle K_f,S_a K_g\rangle
 \le \Pr(\eta^{\mathsf T}z+(\eta')^{\mathsf T}u=0)
 \le \left(\Delta(f)+d/q\right)^{1/d},                           \tag{7}
$$
using independent subprobabilities $|V|^{-1}c_f(u,\eta)$ and $|V|^{-1}c_g(z,\eta')$. For the second bound draw $d$ independent copies from the latter measure. Jensen gives common incidence mass at least the $d$-th power of the displayed probability. The $z$ vectors fail to be a basis on mass at most $d/q$ by successive exposure. Otherwise the equations determine $\eta$ as a linear function of $u$, costing at most $\Delta(f)$ for each tuple.

The correlations with $S_a$ and with the dilations $(u,v)\mapsto(hu,v/h)$ are nonnegative. For example take a box on the enlarged row $(i,J_0,x)$ and column $(j,I_0,y)$ for the product
$$
                 f(i,x,j,y)\ g(I_0,y/a+B,J_0,ax+C)
$$
and average independent translations $B,C$. All four base indices for the two factors are independent in each direction and the two internal starting points become independent. The dilation case uses the same construction without transposing the auxiliary base parts. To bound $\|W_0^jK_f\|_2^2$ one needs the uniform mean of the dilation correlations. For vectors, the dilation and swapped dilation need not have the same orbit. Instead repeat the substitution directly in
$$
       \mathbb E_{u,v} K_f(u,v)K_f(hu,v/h).
$$
Substituting $v=hz$ gives $K_f(u,hz)K_f(hu,z)$. Transpose the full array in the second factor, using $K_f(hu,z)=K_{f^{\mathsf T}}(z,hu)$, so (7) applies exactly. By (2), Cauchy and the bound one on the correlations, $\|W_0^jK_f\|_2^2=o(1)$. Hölder gives $\|W_0K_f\|_2=o(1)$ as required.

By (3)–(7) the average box fourth power of $f\cdot(g\circ T_{s,b})$ is $o(1)$, where $T_{s,b}$ now denotes the full cell move. As in [affine lines §5](affine-lines.md), masks selecting any submatching are a row and a column test, so this gives [tagged phases (2)](tagged-phases.md) on any marked subset. Every nonzero matrix phase has cut norm at most $q^{-1/2}$ by orthogonality, since its rank is at least one. Use the involution $L\mapsto L^{\mathsf T}$ and the edge tag $\chi(x^{\mathsf T}L b)$. The identities there are
$$
 X^{\mathsf T}L(a_s x+b)-x^{\mathsf T}L^{\mathsf T}(a_s X+b)
   =X^{\mathsf T}L b-x^{\mathsf T}L^{\mathsf T}b,\qquad
 x^{\mathsf T}(L-L^{\mathsf T})(a_s x+b)=x^{\mathsf T}(L-L^{\mathsf T})b.
                                                                    \tag{8}
$$
Consequently the criterion proves §1 for group bases.

## 6. Other bases and permuting the assigned list

Suppose there is a subset of the base rectangles invariant under every $T_s$, of proportion $1-o(1)$, on which the uniform average $\mathbb E_s T_s$ has norm $o(1)$ off constants. Assume in addition
$$
       \max_{\theta\ne1}\|\mathbb E_s\theta(a_s) T_s\|_{\rm op}=o(1)
                                                                    \tag{9}
$$
over nontrivial multiplicative characters. Then on the invariant set the scalar decomposition of (4) leaves just the base constants tensored with $W_0$, up to $o(1)$ in norm. For constant base functions the scalar action is exactly $W_0$ since every $T_s$ preserves constants. The discarded part costs $o(1)$ on bounded inputs, and replacing the restricted base averages by full averages also costs $o(1)$. Thus (6) holds and §5 applies.

For a random permutation of the assigned list the appropriate version of (9) is **centred**. For all characters set $\mu_\theta=\mathbb E_s\theta(a_s)$. The sufficient test is
$$
       \max_{\theta}\|\mathbb E_s(\theta(a_s)-\mu_\theta)T_s\|_{\rm op}=o(1).
                                                                    \tag{10}
$$
Indeed the subtracted operator has norm $o(1)$ on the requisite mean-zero space by the base gap. The constant space is still treated exactly. Test (9) implies the conclusion directly, and (10) allows large scalar biases as well.

Fix a character and let $Z$ be the centred operator in (10). For each fixed integer $l\ge1$ we have
$$
                       \mathbb E\operatorname{tr}((ZZ^*)^l)
                                \ll_l m^{4-l}.                   \tag{11}
$$
Expand in $2l$ positions of the random permutation. Each operator trace has modulus at most $m^4$. For a pattern with $r$ distinct positions, of which $t$ are singletons, the expectation of the scalar product is $O_l(m^{-\lceil t/2\rceil})$. To see this sum over injections from these $r$ positions into the original list of indices, using inclusion-exclusion on equalities. A singleton left alone in a block has zero sum by centring, also for the conjugate. Thus at least $\lceil t/2\rceil$ identifications are needed in every contributing term. Divide by the falling factorial $(m)_r$. There are $O_l(m^r)$ choices of indices and $r\le l+t/2$. This proves (11) with the normalization $m^{-2l}$. When $q=O(m^C)$ take $l>C+5$ and sum over the characters. With probability tending to one the maximum in (10) is $o(1)$, for instance at a sufficiently small power threshold. This proves the random version using (10).

The base gap is supplied in particular by the local ten-step argument in [fixed exponents §§1–3](fixed-exponents.md), subject to its inputs. The stronger argument in [weighted scalar estimates](weighted-scalar.md) dispenses with the weighted test for these twisted bases. The group proof above is independent of the ten-step argument.

## 7. Ruling out repeated diagonal letters

Choose the full letter $(s,b)$ and two rows $(i,x),(I,X)$ uniformly and independently before any marking. The antidiagonal columns are then determined. Equality of the two diagonal letters requires a common base letter $t$, and equality of their internal labels requires
$$
                   (a_s+a_t)(X-x)=0 .
$$
The event $X=x$ has probability $q^{-d}$. Even dropping the second base letter check, $t=B(i,H_s I)$ is uniform as $I$ varies at fixed $i,s$, where $H_s$ is the base matching. Thus the probability of $a_t=-a_s$ is at most the largest slope atom, which vanishes by (2). The bound is in full units and survives arbitrary marking. Consequently all but $o(n^3)$ of the counted boxes use exactly seven vertices. The same argument applies to [weighted scalar estimates](weighted-scalar.md).
