# Removing both private characters at a middle slot

[PROOF modulo LIT, provisional, priority independent audit] This follows [common unaries](common-unaries.md) and uses its limiting projection argument and external input. The further reduction here uses only linear algebra and random restrictions. The hypotheses on the two regimes are unchanged.

## 1. A smaller necessary family

For a middle cell with row $u$, column $y$, actual symbol $s$ and diagonal data $J,t$, put $j=1_J t$ in the full binary word space. Then $s=u+y+j$. Test the field using
$$
     e(J,t) A(u)B(y)C(s)\,(-1)^{M(u+j,y+j)},                     \tag{1}
$$
where $A,B,C$ are common unary functions, $M$ is one common bilinear form, and only the scalar $e$ depends separately on the diagonal data. All functions have absolute values at most one. The sign evaluates $M$ after **zeroing the diagonal positions in both arguments**. In the actual table the three inputs to the unary functions are unchanged.

**Claim.** Vanishing of the supremum of absolute correlations against (1) implies vanishing of the four-field integral against all three other bounded fields when the tested field occupies a middle slot. This holds under both laws of common unaries §1. It is a necessary structure theorem. We have not proved that every sign and scalar in (1) is implementable by three other fields.

The zeroing convention matters in the proof. In particular removing arbitrary private character choices does not license ignoring the diagonal defect in an unrestricted common form evaluated on the two full inputs.

## 2. A phase identity

In the model of common unaries §2 let $j,k$ be the two middle defect words supported on $J,K$ respectively. Write $p=x+y$ (zero on the outer mask $I$), $s=u+y+j=x+v+k$. Then $u+v=p+j+k$. For $Q(z)=M(z,z)$ one has
$$
\begin{split}
 &M(x,y)+M(u,v)+M(u+j,y+j)+M(x+k,v+k)\\
 &\quad=Q(x)+Q(y)+Q(u)+Q(v)+Q(s)+Q(p)\\
 &\qquad\quad +M(j,p)+M(p,k)+M(j,k)+Q(j)+Q(k).                  \tag{2}
\end{split}
$$
All signs in this identity are binary. For a verification, the sum of the four unmodified forms equals $M(x+u,y+v)=Q(x+u)+M(x+u,j+k)$. Expand $Q(x+u)$ using
$$
     Q(x+u)=Q(x)+Q(y)+Q(u)+Q(x+y)+Q(u+y)+Q(x+u+y)
$$
by bilinearity. Replace $u+y$ by $s+j$ and $x+u+y$ by $v+j+k$. The two zeroing corrections are $M(j,y)+M(u,j)+Q(j)$ and $M(k,v)+M(x,k)+Q(k)$. Collecting with $x+y=p$ gives (2). The identity works even without disjointness of the defect words. Apart from five fixed unary signs, the right side depends only on $p,j,k$.

## 3. A frequency with no common restriction

Use the model and limiting convention of common unaries §§2–3. Say that a private pair of frequencies $\lambda_{J,t}=(\xi_{J,t},\eta_{J,t})$ on the complement of $J$ is diffuse on events $E$ of its own labels if
$$
        \sup_{\alpha,\beta}\Pr\big(E,\ 
              \lambda_{J,t}=(\alpha,\beta)|_{-J}\big)\to0.         \tag{3}
$$
The full frequency pair is chosen before the labels. If $I,K$ are the other two independent masks, let $\Lambda$ be any full frequency pair chosen using their labels, including both outer private letters. Then
$$
     \Pr\big(E,\ \lambda_{J,t}=\Lambda
                            \text{ off }I\cup J\cup K\big)=o(1).   \tag{4}
$$
Indeed, a positive probability gives by Jensen two independent auxiliary choices $(I,K,\Lambda)$ agreeing with the same private pair with probability bounded below. Their two mask unions are disjoint except on an event of vanishing probability. Fix two such choices with positive remaining probability of agreement. Use the first pair off the first union and the second on that union. This produces a full pair contradicting (3).

We will use the following elementary approximation. For a common bounded function $G$ of one uniform full word, replace it by the sum of its Fourier modes of magnitude greater than $\theta$. There are at most $\theta^{-2}$, and the residual has $U^2$ fourth power at most $\theta^2$. After restricting a diffuse random set of sites to uniform letters, the **mean** maximum absolute Fourier coefficient of the residual is at most $\sqrt\theta+o_\theta(1)$ by [box slices §3](box-slices.md) and the $U^2$ identity. Its sup bound before scaling is at most $1+\theta^{-2}$. The result holds for the union of any fixed number of the independent masks here, since two such unions intersect with probability $o(1)$. A bounded change from dropping rare mask intersections is harmless at fixed $\theta$.

## 4. A diffuse character term contributes zero

In the $B'$ slot take (1) multiplied by $1_E\chi_{\xi_{J,t}}(u)\chi_{\eta_{J,t}}(y)$ with (3), extending the frequencies by zero on $J$. Against three generators of the space $\mathcal C$ of common unaries §5, the limiting model integral is zero.

Write both middle signs in zeroed form and the outer signs in full form. This convention is possible since the changes are private linear characters and scalars. If some alternating rank distance is unbounded in the ultralimit, use the surviving minor argument and common bilinear (6). Otherwise change the other three forms to the form in $B'$ at bounded expansion cost. For an outer sign this is the bounded-rank comparison of common bilinear §2. For a middle sign in zeroed form, a low-rank term splits into a bounded sum of unary characters on the zeroed inputs, which differ from the full ones by private scalars. A symmetric term has the form
$$
       i^{q(s+j)-q(u+j)-q(y+j)}
$$
for $q$ the modulo-four refinement of common bilinear §2, here written for $B'$. Relative to the full unary product $i^{q(s)-q(u)-q(y)}$ the correction depends only on $j$, by polarization and $s+u+y=j$. The corresponding formula holds at $C'$. Thus common unary factors on the five actual shared words remain common, with explicit private characters still permitted. No changes were made to the diffuse pair.

Now apply (2) to the product. The common functions on each of $x,y,u,v,s$ can be combined into one common unary function of that word. The two outer symbol functions may be arbitrary on their own mask as in common unaries (4), and the rest of (2) depends only on $p,j,k$. For each of the five common functions use the finite Fourier replacement of §3. Here is why the stated error bound applies in the presence of the remaining factors. Condition on special coordinates and use the four independent potentials on the free space. On the chosen edge the only other factors on its sum are linear characters. All remaining edge functions, including the two arbitrary outer symbol factors on the sixth edge, give separated tests after freezing the two other potentials. The Fourier maximum therefore controls the absolute integral. The chosen edge has uniform frozen letters conditional on the masks by common unaries (2). Drop all bounded factors in the error estimate. For any prescribed tolerance, choose the five cutoffs successively, paying the finite sup bounds of the previous approximants. There is no uniformity requirement as these cutoffs go to zero.

After expansion only finitely many fixed frequency choices remain. On the free space condition on $p$ and integrate in independent uniform $u,y$, using $x=p+y$, $v=p+u$, $s=u+y$ there. The dependence on $u,y$ consists of the diffuse pair plus a frequency pair chosen using the other groups' labels and the fixed Fourier choices. In particular the other middle private frequencies use $K$ and its letters, not $J$ or its letters. The terms involving $j,k$ in (2) are constant in this integration. The integral is zero unless the pair matches off $I\cup J\cup K$. By (4) this costs $o(1)$ for each fixed term. The tolerance was arbitrary, proving the assertion. For $C'$ use the same argument with independent $x,v$ given $p$ on the free space.

## 5. Projection to the smaller family

Let $\mathcal D$ be the closed span of (1). It lies in $\mathcal C$ for a middle slot. Each generator of $\mathcal C$ is a generator (1) times a private character pair. Split the label space successively, taking the remaining labels on which the private pair agrees off $J$ with a full pair of maximum possible probability. Each removed part belongs to $\mathcal D$, since the full characters can be incorporated into $A,B$ and the scalar corrects for private letters. After $m$ removals every remaining full pair hits mass at most $1/(m+1)$.

For precision about the limit, use a nested greedy sequence at each finite index. The partial removed terms converge in the limiting Hilbert norm as $m\to\infty$ by disjointness. Their limit is represented by taking a sufficiently slowly increasing number of removals along the ultrafilter, by the diagonal argument of common unaries §3. Thus the remainder has a bounded representative of the same generator form with diffuse pair on the remaining labels. It is orthogonal to $\mathcal D$. Indeed, take its correlation with one generator of (1). The diverging rank case is again immediate by a surviving minor. In the bounded rank case the difference of the zeroed signs splits as in §4 into a bounded sum of common unary products times private scalars. Apply the Fourier replacement of §3 on the three words, now restricted just on $J$. Within each section the trilinear average on $u,y,u+y$ is controlled by the maximum Fourier coefficient of any one factor, times the other sup bounds. After expansion a nonzero average requires agreement with a fixed pair off $J$, excluded by (3). This proves orthogonality.

It follows that the removed limit is the projection onto $\mathcal D$ of the generator, and §4 allows that projection inside the four-field integral. Extend by linearity and continuity as in common unaries §5, after projecting the other slots to $\mathcal C$. By the marginal comparison there, this proves §1 for the original fields.

## 6. Consequence and scope

With [outer squares §6](outer-squares.md), a fixed deficit below $\delta^4$ forces a positive absolute correlation of the centered mark $F-\mathbb E(F\mid J,t)$ with (1). The private scalar may absorb the sign of each section's correlation. The reduction has used a box inverse theorem but no quantitative estimate on its constants. It gives no joint density increment. The terms $M(j,p)+M(p,k)+M(j,k)$ in (2) can remain significant. They are not functions of the individual three shared words.

