# An exact expansion for the two-outer cubic on binary products

[PROOF, provisional hand proof] This continues [binary pivot](binary-pivot.md). The sum of reciprocal orders can now be any **bounded** quantity, the factors need not be identical, and there is no small-parameter loss in the cubic. This is a cancellation test, not an unconditional comparison of complementary counts. The character twists below are essential to the proof.

## 1. Setup and result

Use (1) of binary pivot. Write $V_i$ for the whole binary space, $P_i=V_i\setminus\{0\}$, $b_i=|P_i|$, $r_i=1/(b_i+1)$, $V=\prod V_i$, $P=\prod P_i$ and $\rho=|P|/|V|=\prod_i(1-r_i)$. Suppose
$$
           \min_i b_i\to\infty,\qquad \sum_i 1/b_i\le C<\infty .
$$
Let $M(u,y)=\{i:u_i=y_i\}$ and $e(u,y)=1_{M(u,y)}y$, using zero elsewhere. For real tests $f,g,h$ on $P^2$ of absolute value at most one, and any mask weight $|\omega|\le1$, consider
$$
         L=\mathbb E f(u,y)g(x,y)h(u,v)\omega(M(x,v)).
$$
The expectation is in the actual table, with $x,u,y$ uniform independent. Then uniformly
$$
 |L|\le \left(\prod_i(1+r_i)\right)
       \sup_{\xi\in V}\| f(u,y)\chi_\xi(e(u,y))\|_{\rm op}+o(1).   \tag{1}
$$
The operator is the probability-kernel operator on $P$, and $\chi_\xi$ is the usual binary character on $V$. The coefficient is at most $e^C$. Equivalently one may twist $f$ just by a character of the **entry** $B(u,y)$ since $\chi_\xi(e)=\chi_\xi(u)\chi_\xi(y)\chi_\xi(B(u,y))$, and the two unary signs are isometries.

## 2. Splitting by the exact copied set

Extend $g,h$ by zero outside their domains and put $G_y(p)=g(p+y,y)$, $H_u(q)=h(u,u+q)$ on $V$. Start with $u,y$ still independent uniform on $P$. For fixed $u,y$ put $J=M(u,y)$. Write $p=x+y$, $q=v+u$. For $K$ disjoint from $J$ take $p$ uniform on $V$ and then set
$$
            p_K=u_K,\qquad q_K=y_K,\qquad
            q_{-K}=(p+e(u,y))_{-K}.                              \tag{2}
$$
The contribution to $L$ outside the event of any common diagonal coordinate is exactly
$$
 \rho^{-1}\sum_{K} r_K\omega(K)\,
    \mathbb E_{u,y}\left[
       1_{J\cap K=\varnothing} f(u,y)\,\mathbb E_p G_y(p)H_u(q)
                     \right],\qquad r_K=\prod_{i\in K} r_i.       \tag{3}
$$
Here and below empty products are one. Indeed outside $J$, a copied coordinate occurs exactly if $x_i=u_i+y_i$, equivalently $p_i=u_i$, and gives $v_i=x_i$ and $q_i=y_i$. If this happens outside $K$, the ordinary formula $q_i=p_i$ makes $v_i=0$ so that $H$ vanishes automatically. At a coordinate in $J$ the event $x_i=y_i$ gives a common diagonal. Leaving it out is automatic since the ordinary formula $q_i=p_i+y_i$ gives $v_i=0$ there. All zero letters of $x$ are killed by $G$. On all other positions the ordinary formula in (2) is exact. The density factor $\rho^{-1}$ converts $x$ on $V$ to $x$ on $P$, with the cost of the pins $p_K=u_K$ already in $r_K$. Common diagonals in the original experiment have total probability at most $\sum_i b_i^{-2}=o(1)$.

## 3. Averaging the pins

In (3) replace $p_K,q_K$ by **independent fresh** lists, keeping all other formulas. This changes (3) by $o(1)$.

To justify it, normalize the weights $r_K$ by $Z=\prod(1+r_i)\le e^C$. Before the factor $\omega$ this gives independent inclusion probabilities $r_i/(1+r_i)$. Condition on $J$ and the common letters on it. Restrict $K$ to avoid $J$ by conditioning the independent bits outside $J$, retaining the probability of avoidance as a scalar multiplier. Two such independent draws overlap with probability at most $\sum_i r_i^2=o(1)$ uniformly in $J$. Freeze the uniform $p_J$ so the shift on this set is fixed.

The remaining $u,y$ are independent across coordinates, with each pair uniform off-diagonal in $P_i^2$. Replace their law by independent uniform words in the full spaces off $J$, putting the joint density into $f$. It is bounded by
$$
            \prod_{i\notin J}\frac{(b_i+1)^2}{b_i(b_i-1)}
               \le e^{4C}
$$
for $b_i\ge3$. Crucially this density is independent of $K$. The tests $G_y,H_u$ after the frozen data are also independent of $K$. Thus [copied coordinate §5](copied-coordinate.md) applies, including the weight $\omega(K)$. Undoing the change of law gives the desired averaged replacement since $\rho^{-1}\le e^C$.

After this replacement we may remove the disjointness indicator in (3) at cost $o(1)$. The probability, for independent $u,y$ in $P$ and normalized $K$, that $K$ meets $J$ is at most $\sum_i r_i/b_i$. On the extended event prescribe independent samples of $p_K,q_K$ just as above.

## 4. Fourier form and the bound

Expand on $V$ with probability-normalized coefficients. Independence kills the nonconstant frequencies on $K$ and the other frequencies must agree. Thus
$$
 L=\rho^{-1}\sum_\xi d_\xi
       \mathbb E_{u,y\in P}
       f(u,y)\chi_\xi(e(u,y))\widehat G_y(\xi)\widehat H_u(\xi)
                                                     +o(1),
 \qquad d_\xi=\sum_{K:\xi_K=0} r_K\omega(K).                      \tag{4}
$$
The measures on $u,y$ in (4) are independent uniform. We have $|d_\xi|\le Z$. Also $\sum_\xi|\widehat G_y(\xi)|^2\le\rho$ for each $y$, and likewise for $H_u$, since the extended functions have supports of density at most $\rho$. Applying the operator norm separately and Cauchy in $\xi$ therefore cancels the leading factor $\rho^{-1}$, proving (1).

In particular for a sign $S=2F-1$ on the whole table, vanishing cut norm uniformly after twisting by entry characters implies $Q(F)-Q(1-F)=o(1)$. Use [pinned comparison (7)](pinned-comparison.md) and the unconstrained fourth-moment estimate on the twisted kernels. The example of pinned comparison §6 explains why unweighted cut cancellation alone should not be substituted into this proof.

For the conditional hard cubic in binary pivot §5 use $f=g=h=S$ there and $\omega(K)=1_{|K|=h_0}$ for layer index $h_0$. The character bound follows from binary pivot (8). Terms with common diagonals cost $o(1)$. Dividing by the limiting positive mass of $\mathcal E$ gives $o(1)$ for the hard cubic for **every** fixed $0<\lambda<\infty$, without the $O(\lambda)$ error of the shorter argument. The same application at $\lambda>1$ uses only that $\binom L{h_0}a^{-h_0}$ is bounded at fixed $\lambda$. This argument does not bound the error uniformly for unbounded reciprocal sums.


## 5. Removing the reciprocal-sum bound for the unweighted cubic

[PROOF, provisional, priority independent audit] For **arbitrary** binary projective products of growing minimum order define
$$
     \tau(f)=\sup_{\xi\in V}
              \|f(u,y)\chi_\xi(B(u,y))\|_{\rm op},\qquad |f|\le1.
$$
Write $T^f$ for the operator from fields on $(u,v)$ to fields on $(y,x)$ given by
$$
         (T^f h)(y,x)=\mathbb E_u f(u,y) h(u,B(x,B(u,y))).
$$
All norms are on probability spaces. Let $\tau_C(f)$ restrict the supremum to frequencies of cost $\sum_{\xi_i\ne0}1/b_i\le C$. Then along any such sequence,
$$
       \boxed{\quad \|T^f\|_{\rm op}\to0\quad\Longleftrightarrow\quad
                    \tau_C(f)\to0\text{ for every fixed }C .\quad}        \tag{5}
$$
The arguments below also give a uniform one-sided bound by the unrestricted $\tau(f)+o(1)$. No arbitrary weight $\omega$ is used in this extension.

### 5.1. Low-cost supports

At fixed $u_i$ split the space of $v_i$ into functions of $[v_i=u_i]$ and their orthogonal complement. The latter consists of functions vanishing at $u_i$ and centered off it. Use the same splitting for $x_i$ given $y_i$. For every $u_i,y_i$ the permutation carries one splitting to the other, since $x_i=y_i$ corresponds exactly to $v_i=u_i$. The two indicator spaces have a common orthonormal basis in the equality bit. Thus $T^f$ is block diagonal in the sets $S$ of positions using the complement. All assertions concern the fibres with the first variable held fixed. No expansion of $f$ is made.

On one support $S$ of cost $\sum_{i\in S}1/b_i\le C_0$, use (3)–(4) on just $S$. Outside $S$ the equality-bit space passes through unchanged. Expand in the common orthonormal basis there, so it suffices to estimate each coefficient separately. The other coordinates of $u,y$ stay as independent private variables in $h,g$ respectively and as ordinary arguments of $f$. In (3) take $\omega=1$. Both tests are centered on each active fibre and vanish on its distinguished letter. The omitted common diagonals contribute **exactly zero** on $S$.

Here are the changes needed to justify (4) for arbitrary unit vectors on this block.

* Use [copied coordinate §6](copied-coordinate.md) after conditioning on $J\subseteq S$, the common letters and $p_J$ as in §3. Extend the vectors by zero if any nonfrozen $u$ or $y$ letter lies outside $P$, putting the bounded density into $f$. Conditional on $J$, the common letters have ordinary uniform law on the nonzero alphabet. The frozen $p_J$ and $q_J=p_J+y_J$ are separately uniform even conditional on those common letters. Thus the average squared norm of either vector in the replacement is at most its original squared norm, using the zero extensions. More explicitly the second word of each vector is uniform in the full additive space, converting each fibre norm by the factor $\rho_S=\prod_{i\in S}(1-r_i)$. The private vertex letters off $J$ are uniform in the full spaces before the density change is applied to $f$, so zero extension there can only decrease each norm. Cauchy controls the average product. The error is uniform at fixed $C_0$ since $\sum_{i\in S}r_i^2=o(1)$.
* When removing $J\cap K=\varnothing$ in the fresh formula, each vector still has squared norm at most one **conditional on the sets** $J,K$. Given $J$, the $u,y$ words individually have their ordinary laws, and given both words each second input $p,q$ is individually uniform. Hence Cauchy pays only the small probability of a collision, including when a vector concentrates on rare letters.
* The Fourier coefficients of each outer vector vanish whenever any active frequency is zero, by separate centering and the bijection with the nonzero letters before zero extension. Thus $d_\xi=1$ on every contributing frequency. The two averaged Parseval sums are at most $\rho_S$ and cancel the prefactor. The twist on $S$ is an allowed full twist with zero frequencies outside $S$.

Consequently the restriction of $T^f$ to the sum of all supports of cost at most $C_0$ has norm at most
$$
                            \tau(f)+o_{C_0}(1).                    \tag{6}
$$
Direct sums cost the maximum block norm, so there is no support-count factor. This is the reason for the unit-vector version of the replacement.

## 6. A three-copy spectral gap

For one alphabet $P$ of order $b\ge63$ write $R_s x=B(x,s)$. Set
$$
         M_3 A(u,v,v')=\mathbb E_s A(R_s u,R_s v,R_s v')
$$
and let $J_3$ be the projection onto functions of the equality pattern of the three letters. Then
$$
                       \|M_3(1-J_3)\|\le1-1/(4b).                \tag{7}
$$
All equalities are preserved. On a triple with just two distinct letters use [binary inverse §2](binary-inverse.md), and on the all-equal part the operator is constant averaging. Each $R_s$ is involutive, so the operator is self-adjoint.

On ordered distinct triples use $(x,x+r,x+t)$, where $r,t$ are uniform distinct nonzero vectors and $x$ is uniform nonzero outside $\{r,t\}$. Write $P_0$ for conditioning on $(r,t)$. Every nonexceptional translate sends $x$ uniformly over the allowed new basepoints other than itself. The three exceptional moves have labels the three original letters. Each is an involutive permutation $D_j$ of this domain since its distinguished letter stays fixed. Hence
$$
             M_3=((b-2)P_0-I+D_1+D_2+D_3)/b .
$$
On $(r,t)$ after averaging $x$, the second exceptional move replaces $r$ by $x$ and keeps $t$, and the third replaces $t$ by $x$ and keeps $r$. Their Dirichlet forms on functions of $(r,t)$ dominate the conditional variances given $t$ and $r$, respectively, by the complete off-diagonal transition. The first exceptional move has nonnegative Dirichlet form as well.

For centered functions of $(r,t)$ the two conditional variances sum in expectation to at least $(1-1/(b-1))$ times the squared norm. Indeed the conditional expectation between centered functions of $r$ and of $t$ has norm $1/(b-1)$ by uniform sampling without replacement. Thus the sum of the two projections has norm at most $1+1/(b-1)$ there, by bounding the norm squared of the map adding one vector from each space. On the range of $P_0$ the compressed operator is positive for these orders since each $D_j$ is a contraction. Writing $a,d$ for the norms of the two components at $P_0,1-P_0$ of a centered vector, the absolute quadratic form is bounded by
$$
       \big(1-(1-1/(b-1))/b\big)a^2 +6ad/b+4d^2/b .
$$
Using $6ad\le a^2/2+18d^2$ proves (7).

## 7. High-cost supports

For a single support $S$ take arbitrary unit vectors $g_y,h_u$ in its output and input fields, respectively. All conditional fibre norms include the full probability measure. Truncate either field to zero when its fibre norm exceeds $R>1$. The total error in the pairing with $T^f$ is at most $2/R$, since $u,y$ are independent and the inner transformation is a permutation. This keeps the support and bounds the fourth moments of the fibre norms by $R^2$.

Let $T_{uy}$ be the fibre pullback in $T^f$. Cauchy against $f$ bounds the squared pairing by
$$
     \mathbb E_{u,y}|\langle g_y,T_{uy}h_u\rangle|^2
       =\left\langle g^{[2]},\left(\bigotimes_i M_{3,i}\right)h^{[2]}
         \right\rangle,\qquad
       h^{[2]}(u,v,v')=h_u(v)\overline{h_u(v')}.                  \tag{8}
$$
Use the analogous definition on the other side. The equality holds since, given $u$, the change from $y$ to $s=B(u,y)$ is a bijection and the update is $(u,v,v')\mapsto(R_s u,R_s v,R_s v')$. Thus the three-copy walk is exactly the squared operator needed here.

By (7), $M_{3,i}^2\preceq (1-c_i)I+c_iJ_{3,i}$ with $c_i=1/(4b_i)$. Tensor the bounds and expand by selecting coordinates independently with probabilities $c_i$. We may ignore all selected positions outside $S$. For any selected subset $D\subseteq S$,
$$
       \left\|\prod_{i\in D} J_{3,i} h^{[2]}\right\|_2^2
                  \le R^2\prod_{i\in D}(b_i-2)^{-1}.              \tag{9}
$$
Indeed enlarge the projections to allow dependence on the actual $u_i$ together with the equality pattern. At fixed $u$ and one such position, the field is zero on $v_i=u_i$ or $v'_i=u_i$. Among the other $b_i-1$ letters on each copy the equal-letter average is the contraction (mean inner product in that coordinate). The unequal-letter average is its negative divided by $b_i-2$ by centering. The multiplier which is one on equality and $-1/(b_i-2)$ otherwise has conditional squared norm $1/(b_i-2)$. In several positions take the product of those multipliers times the contraction over all of $D$. The squared norm of that contraction in the remaining two copies is at most the fourth power of the restricted fibre norm by Cauchy. The probability of avoiding all distinguished letters in both copies exactly compensates the normalization of that fourth power. Integrating over $u$ proves (9).

It follows that the squared norm of the transformed second field in (8) is at most
$$
 R^2 \prod_{i\in S}(1-c_i+c_i/(b_i-2))
                 \le R^2\exp\left(-\tfrac18\sum_{i\in S}1/b_i\right).
$$
The first field has norm at most $R$. By (8) the block norm on supports of cost above $C_0$ is at most $2/R+R\exp(-C_0/32)$. Taking $C_0$ sufficiently large and then the minimum order sufficiently large in (6) proves
$$
                         \|T^f\|_{\rm op}\le\tau(f)+o(1).          \tag{10}
$$


## 8. Which twists are necessary?

The proof of (6) only used $\tau_{C_0}$, so it and §7 give the reverse implication in (5). For necessity, test $T^f$ on fields $g_y(x)=a(y)\chi_\xi(x)$ and $h_u(v)=b(u)\chi_\xi(v)$ with unit scalar coefficient vectors. At a fixed $s=B(u,y)$,
$$
 \mathbb E_x\chi_\xi(x)\chi_\xi(B(x,s))
     =\chi_\xi(s)w_\xi(s),\qquad
 w_\xi(s)=\prod_{\xi_i\ne0}\left(1-\frac1{b_i}
                                     +\frac{\chi_{\xi_i}(s_i)}{b_i}\right).
$$
Indeed at the one exception $x_i=s_i$ the two characters cancel. For uniform $s$ the factors are independent in $[0,1]$, have means $1-1/b_i-1/b_i^2$, and the variance of the product is at most $\sum_{\xi_i\ne0}1/b_i^2$ by telescoping the second moments. Thus, for cost at most $C$, the multiplier differs from $\exp(-\sum_{\xi_i\ne0}1/b_i)$ by $o(1)$ in $L^2$, uniformly at fixed $C$. Its effect on the tested bilinear form is $o(1)$ by the Hilbert–Schmidt bound since $|f|\le1$ and $s$ is uniform. This proves
$$
                 e^{-C}\tau_C(f)\le\|T^f\|_{\rm op}+o_C(1)
$$
and completes (5).

The cost restriction in that equivalence cannot just be dropped. Take $b\to\infty$ and $b^2$ identical factors, and $f(u,y)=\chi_\eta(B(u,y))$ with every $\eta_i$ nonzero. Then $\tau(f)=1$. For any frequency of bounded cost the combined twist is nonzero on at least $b^2-O_C(b)$ coordinates. On each, the normalized kernel of $\chi(B(u,y))$ is the rank-one kernel $\chi(u)\chi(y)$ plus a diagonal perturbation taking values $-2/b$ where $\chi(u)=-1$ and zero otherwise. Its operator norm is at most $1-c/b$ at large order. To see the upper eigenvalue bound, a unit vector with squared projection onto $\chi$ at most $1-1/b$ suffices immediately. Otherwise its norm restricted to the negative letters is at least $\sqrt{1-1/b}/\sqrt2-1/\sqrt b$, since at least half the letters are negative. The loss from the diagonal perturbation is then at least $1/(2b)$ for large $b$. Negative eigenvalues have magnitude at most $2/b$. Tensoring proves $\tau_C(f)=o(1)$, hence $\|T^f\|_{\rm op}=o(1)$ by (5). This separates an unrestricted **necessary** condition from the sufficient bound (10).

The equivalence is about the full trilinear operator, not the value of the cubic with all three tests required to agree. In particular a nonzero operator is an obstruction to this cancellation route, not a counterexample to supersaturation.


## 9. Information at the copied letters

[PROOF, provisional] In §§1–4 the bound (1) still holds with an arbitrary weight
$$
      \omega(M(x,v),x_{M(x,v)}),\qquad |\omega|\le1               \tag{11}
$$
on the mask and **all** the actual letters of equality of the remaining cell. The sum of reciprocal orders is bounded as in §1. No such conclusion is used for §§5–8.

At $K$ in (2) the weight is $\omega(K,u_K+y_K)$, extended by zero at any zero letter. Transfer the weight to $\omega(K,p_K+q_K)$ on the **fresh letters**. In [copied coordinate §6](copied-coordinate.md), use a bounded factor of $s,t$ in the copied integral and the same factor of $s',t'$ in the fresh integral. All error estimates still hold by dropping this factor in absolute value. For the main structured term, after both first-word averages are replaced by unconditional ones the integral has the same value in the two cases, since the two selected letters of the **second** words have the same joint law. This proves the claimed weighted transfer, including for a weight depending on the selected set. It is important not to keep the weight on the original letters in the fresh integral.

After removing the disjointness event as in §3, a collision of $J,K$ could lose the factor $\chi_\xi(e)$ on $K$. For the extension to collisions take the fresh weight to be $\omega(K,p_K+q_K+e_K)$, coinciding with the previous weight on disjoint sets. At a fixed $K$ the fresh Fourier integral on those coordinates kills unequal frequencies by invariance under simultaneous shifts. The common frequency contributes the normalized Fourier coefficient of $\omega(K,\cdot)$ at $\xi_K$ multiplied by $\chi_\xi(1_K e)$. This restores exactly the missing part of the twist. Consequently (4) holds with
$$
                 d_\xi=\sum_K r_K\,\widehat{\omega(K,\cdot)}(\xi_K).
$$
The absolute bound $|d_\xi|\le Z$ is unchanged. This proves (11). The literal local expansion, the three-copy moves and the multiplier identities are tested in [check_binary_cubic.py](check_binary_cubic.py).

