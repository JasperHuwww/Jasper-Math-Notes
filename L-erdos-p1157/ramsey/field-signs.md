# Explicit reference signs with a uniform price comparison

[Local proof. The discrepancy calculation is finite and independent of the structural reduction. Its counting applications use [sign schedule](sign-schedule.md) and the transfer results cited there.]

Let $q=2^d\ge4$ and identify the binary point space with the additive space of $\mathbb F_q$. Choose any nonzero binary linear functional $\ell$ on the field. For a parameter $k\in\mathbb F_q$ put
$$
      W_k(x,y)=(-1)^{\ell(k\Phi(x,y))},\qquad
           \Phi(x,y)=xy(x+y)^2=x^3y+xy^3 .
$$
On $\{x,y,z\}$ with $z=x+y$,
$$
            \Phi(x,y)+\Phi(y,z)+\Phi(z,x)=xyz(z+x+y)=0 .
$$
Thus the three pair signs are consistent with actual role signs on every line. For instance use $+1$ at the first role and its two pair signs at the others. Choose any initial table shift.

## 1. A fixed parameter, random translations only

For **every** $k\ne0$, arbitrary unit-bounded real $p,s,t$, and independent uniform field elements including all degeneracies,
$$
 \left|\mathbb E_{x,y} W_k(x,y)p(x)s(y)t(x+y)\right|
                \le (3/q-2/q^2)^{1/4}.                            \tag{1}
$$
This gives $\Delta=O(q^{-1/4})$ for the signs with $k=1$ on the nonzero distinct pairs. Restricting the distribution changes an expectation of a bounded test by at most $6/q$. Hence the uniform Latin minimum formulas apply to a fully specified initial sign schedule with independent uniform **translations only** on the designated parts.

For the proof take a fixed mask $|H(x,y)|\le1$ for later use. By applying Cauchy twice to eliminate $p,s$, the fourth power of the masked correlation is at most the rectangle average for the matrix $H(x,y)W_k(x,y)t(x+y)$. Use independent variables $x,y,a,b$ for the rectangle with rows $x,x+a$ and columns $y,y+b$. Write $u=x+y$. The four $t$ factors are independent of $x$ when $u,a,b$ are fixed. The field sum of the four phases before multiplication by $k$ equals
$$
   b(ax^2+a^2x+a^3)+a(by^2+b^2y+b^3)
        =ab[(a+b)x+u^2+bu+a^2+b^2].                              \tag{2}
$$
For $H=1$ the average over $x$ is zero unless $ab(a+b)=0$, since multiplication by any nonzero field element is bijective. The three exceptional lines in the $(a,b)$ plane have union of size $3q-2$. This proves (1).

## 2. Arbitrary preassigned roles, uniform permutations

Fix **any** designated part on each base line before selecting $k$. Take $H(x,y)=1$ when $x,y$ are the two nondesignated points on their line and zero otherwise, extending by zero on degeneracies. After a uniform permutation of the designated point's tags, the mean pair-sign kernel is exactly $HW_k$ because the sign at that point is resampled fairly. The independent shifts required for the transfer are also uniform given the sign.

There is a choice of one nonzero $k$ giving $\Delta=O(q^{-1/8})$ for this kernel. More generally, the following selection argument works for each fixed unit-bounded real mask $H$. It gives a finite way to select the parameter without optimizing over vertex tests. Write $h_{a,b,u}(x)$ for the product of the four mask values in the rectangle of (2) with $y=u+x$. Compute
$$
       T_k=\mathbb E_{a,b,u}
         \left|\mathbb E_x h_{a,b,u}(x)
                   (-1)^{\ell(kab(a+b)x)}\right|.
$$
The fourth power of every masked correlation above is at most $T_k$, by (2). For $ab(a+b)\ne0$, orthogonality over $k$ gives the inner expression before absolute value mean square
$q^{-1}\mathbb E_x h_{a,b,u}(x)^2\le1/q$.
Thus
$$
     \min_{k\ne0}T_k\le \frac{q}{q-1}\mathbb E_k T_k
               \le\frac{q}{q-1}(3/q-2/q^2+q^{-1/2}).
$$
A minimizing nonzero parameter therefore works. With zero padding one can alternatively multiply the bound on the correlation by $q^2/((q-1)(q-2))$ for the distinct nonzero pair denominator. A uniform nonzero parameter also gives vanishing discrepancy in probability by Markov. This selection is for a given schedule of roles and does not provide a single parameter for all masks simultaneously.

Combining this with sign schedule §4 gives two results for **every** fixed choice of designated parts. Some prescribed tables recover the limiting minimum $(3+C_\infty)/108$ under uniform permutations of those parts. Others have upper bound $11/324$ with the same randomness, even with vanishing ordinary pair cuts. The separation is in the actual seven-point nonsail count at quadratic scale. It does not assert a gap at the cubic sail scale.

The [finite checks](check_field_signs.py) enumerate consistency and the field identity, test orthogonality of masked lines, and in the smallest field maximize the trilinear correlation over sign inputs. All analytic inequalities above are hand arguments.

## 3. Comparison with private quadratic tests

At fixed $x$, the Boolean exponent of $W_k(x,y)$ has degree at most two in the binary coordinates of $y$. Indeed Frobenius squaring is linear, and $y^3=y^2y$ is a product of two linear readings. Thus the full-field kernel has perfect correlation with a suitable ordinary quadratic chosen separately at each row, and each row has $U^3$ norm one. This remains true for correlation on the distinct nonzero pairs. Equation (1) shows directly that small discrepancy even against all three factors on $x,y,x+y$ does not imply the conclusion of [private quadratics (1)](../private-quadratics.md) for abstract kernels. This is compatible with that proof, which uses additional hypotheses on the actual partial Latin table. The schedule mask itself is not a half-density table satisfying the witness hypotheses.
