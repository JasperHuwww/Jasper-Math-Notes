# Negative on every macroscopic rectangle in all six orientations

[PROOF, local draft] A stress test for [hereditary-tail.md](hereditary-tail.md). It refutes the strategy of proving that some orientation must have a nonnegative (or arbitrarily near zero) tail average on some macroscopic row cluster. It also refutes a simultaneous $\kappa^4$ lower bound on box densities for partial squares with all three bipartite shadows cut-quasirandom. It is **not** a counterexample to BES.

## 1. Statement

Take $p=7$, $A=\{0,1,3\}\subset\mathbb F_p$, $h=3$, and $\kappa=h/p^2$. There are balanced linear triple systems of density $\kappa$ and part size $n\to\infty$ with the following properties in every ordering of the three parts.

* Each bipartite shadow has density $\kappa$ and has cut discrepancy $o(n^2)$ from the constant $\kappa$.
* For all but $o(n^2)$ ordered row pairs the box count on the pair is
$(7/9+o(1))\kappa^4 n$.
* For singular cutoffs $d_n\to\infty$ sufficiently slowly, $K_{d_n}$ converges to the **negative** constant $-(2/9)\kappa^4$ in normalized entrywise $L^1$. Thus every two macroscopic row sets have this negative average, with vanishing error.

The only fact about $A$ used for the deficit is that $t\in A$ and $t\pm z\in A$ imply $z=0$, as is checked by taking the three pairwise midpoints.

## 2. A rectangular building block

Let $E=\mathbb F_{p^{2d}}$, $d\to\infty$, $U=E$ and $W=E^2$ viewed as $\mathbb F_p$-spaces, and $V=U\oplus W$ of cardinality $v$. Equip $U$ with the coordinate dot product in a chosen $\mathbb F_p$ basis and $W$ with the field trace of the $E$-bilinear dot product. Denote the resulting nondegenerate symmetric pairing by $\langle\cdot,\cdot\rangle$.

For $u\in U$ let $J_u$ act on $U$ by a fixed invertible skew matrix $J_*$ (even dimension) and on $W$ by $\lambda(u)J$ with $J(x,y)=(-y,x)$ and $\lambda(u)=u^2$ for $u\ne0$, $\lambda(0)=1$. All $J_u$ and $M_u=J_u^{-1}$ are skew-adjoint for this pairing. Write $s_U,s_W$ for coordinates.

Use the three parts
$$
R=V,\qquad C=V\times\mathbb F_p,\qquad S=V\times A .
$$
For each $a\in R$, $(s,t)\in S$, with $u=s_U$, issue exactly one edge by setting
$$
b=s+M_u a,\qquad i=t-\langle a,b\rangle,\qquad
(a,(b,i),(s,t))\in\mathcal E.
$$
This is linear. Given $a,(b,i)$, recover $u=b_U-J_*^{-1}a_U$ and then $s,t$. Given $(b,i),(s,t)$ recover $a=J_u(b-s)$. The three projection tests are
$$
RC:\ i+\langle a,b\rangle\in A,\qquad
CS:\ i=t+\langle J_u s,b\rangle,\qquad RS:\ \text{always}.
$$
Their densities are respectively $\rho=h/p$, $\sigma=1/p$ and $1$. In $CS$, $s\mapsto J_{s_U}s$ is a permutation (recover $s_U$ first), so for $b=0$ the displayed test is $i=t$ and the column degree need not be constant. In $RC$, $b=0$ likewise forces $i\in A$. We address these exceptions below.

## 3. Two distribution calculations

For generic $b,b'$ (meaning outside an $o(1)$ fraction of pairs), the $W$ coordinates are $E$-linearly independent. Then
$$
D_u=\langle J_u b,b'\rangle
    =c_0+\operatorname{Tr}_{E/\mathbb F_p}(z\lambda(u)),\qquad z\ne0.
$$
For $u$ uniform, $D_u$ is asymptotically uniform. Moreover for any fixed nonzero $e\in E$, $(D_u,D_{u+e})$ is asymptotically uniform on $\mathbb F_p^2$, uniformly in the parameters. Indeed changing the value at zero affects at most two inputs. A nontrivial Fourier combination of the two quadratics in $u$ is either a quadratic with nonzero leading coefficient or a linear polynomial with nonzero slope. In the first case the squared modulus of the normalized character sum is $1/|E|$ by differencing and orthogonality, and in the second it is zero.

All six ordered shadows have the following property: for almost all pairs of distinct vertices on one side, their common-neighbour count is their squared edge density times the size of the opposite side, up to $o(1)$ relative error. For $RC$ on the $R$ side vary $i,b$ with two independent scalar tests because $a\ne a'$. On the $C$ side use independence of the two forms in $a$ for linearly independent $b,b'$. For $CS$ on the $C$ side use the permutation above and two independent forms on it for each fixed $t$. On the $S$ side solve one nonzero linear equation in $b$ and then determine $i$. The $RS$ case is immediate. Exceptional pairs are negligible and all counts are bounded by the opposite size. These codegree estimates imply cut discrepancy $o(|X||Y|)$ on any full shadow $X\times Y$ by Cauchy–Schwarz, and degrees concentrate in normalized $L^2$.

## 4. Cross-cell probabilities, conditioned on a fixed pair

For an ordered shadow $XY$ the remaining part $Z$ is the common symbol. Fix two generic vertices of $X$. Choose uniformly a common neighbour in $Z$. There are two corresponding matched $Y$ vertices. We evaluate the probability that **both** cross pairs are occupied in $XY$. The reference value is the square of the density of $XY$.

**$RC$, fixing rows $a,a'$.** The common symbol $(s,t)$ is unrestricted. The two cross tests become $t\pm(\langle a-a',s\rangle+\langle a,M_u a'\rangle)\in A$ since $M_u$ is skew-adjoint. For fixed $u$ the expression in parentheses is uniform on varying $s_W$ whenever $a_W\ne a'_W$. Hence the probability is $1/p$.

**$CR$, fixing columns $(b,i),(b',i')$.** Common symbols satisfy $i=t+\langle J_u s,b\rangle$ and its primed version. For every $t,u$ the two conditions on $s_W$ are independent for generic $b,b'$. Thus $t,u$ remain uniform. Since the matched rows are $J_u(b-s)$ and $J_u(b'-s)$ the two cross tests are $t\pm D_u\in A$. The probability is $1/p+o(1)$. In both orders the ratio to the reference value is $p/h^2=7/9$.

**$SC$, fixing symbols $(s,t),(s',t')$.** The common row $a$ is unrestricted. Put $u=s_U,u'=s'_U$. Test the column generated by $(s,t)$ against $(s',t')$ in the $CS$ equation. The equation is affine in $a$ with coefficient vector $M_u J_{u'}s'-s$. The reverse test has coefficient $M_{u'}J_u s-s'$. These two vectors are generically $\mathbb F_p$-independent. On $W$ the second is $-\lambda(u)/\lambda(u')$ times the first, the first is generically nonzero, and the ratio lies outside $\mathbb F_p$ except for $O(p/|E|)$ of the label pairs. Thus the probability is $1/p^2$.

**$CS$, fixing columns $(b,i),(b',i')$.** Common rows satisfy $t=i+\langle a,b\rangle\in A$ and $t'=i'+\langle a,b'\rangle\in A$. For every $a_U$, the two conditions prescribe independent forms on $a_W$ if $t,t'$ are fixed. Hence $t,t'$ are independent uniform on $A$ and independent of $u=b_U-J_*^{-1}a_U$. The other label is $u'=u+b'_U-b_U$ with nonzero shift for generic columns. Since $J_u s=J_u b-a$, the two cross conditions reduce to
$$
t'-t=D_u,\qquad t-t'=-D_{u'} .
$$
By §3 the probability is $1/p^2+o(1)$. Both orders of the $CS$ shadow have ratio one.

**$RS$ and $SR$.** All cross pairs are occupied, so the ratio is one. This completes the six checks.

## 5. Balance and centre

Take the direct product of three copies with parts cyclically permuted. Its three parts each have size $n=phv^3$, with $(hv^2)^3$ edges. Thus the density is $h/p^2=\kappa$. Each shadow density is $\rho\sigma=\kappa$. The codegree estimates persist by multiplication. Each pair of rows in any orientation is generic in all three factors except for an $o(1)$ fraction. Its common symbols number $(\kappa^2+o(1))n$, and the two-cross probability is $(7/9+o(1))\kappa^2$ by independence in the product. This proves the box count.

Write $J_{\rm all}$ for the all-ones matrix. For the residual $F-\kappa J_{\rm all}$ the row kernel on a generic pair is $-(2/9)\kappa^4+o(1)$ in normalized $L^1$. Indeed the number of common symbols giving a **single** prescribed cross cell is $(\kappa^3+o(1))n$ for almost every pair. This follows from the same **explicit** conditional distributions in §4. In $RC$ and $CR$, either single scalar $t\pm z$ is uniform up to $o(1)$, giving probability $\rho+o(1)$. In $SC$ and $CS$, either single affine test succeeds with probability $\sigma+o(1)$. In $RS$ and $SR$ the probability is one. Multiplying and then multiplying by the common-neighbour count gives the stated single counts. Expanding the centred product now gives $(7/9-2+1)\kappa^4+o(1)$.

Finally the centred shadow has operator norm $o(n)$ by the preceding codegree estimates. Hence the leading singular term of $F$ is $\kappa J_{\rm all}+o(n)$ in Frobenius norm (the difference has rank at most two and operator norm $o(n)$). For sufficiently slow $d_n\to\infty$ the next $d_n-1$ singular values have squared sum $o(n^2)$. The normalized entrywise $L^1$ error in the row kernel from this change tends to zero by rowwise Cauchy–Schwarz and the partial matching property. This proves the last assertion.
