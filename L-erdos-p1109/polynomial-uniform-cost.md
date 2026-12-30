# Local cost with the polynomial chosen after the integer set

2026-12-27. Companion to [the sharp constant](polynomial-sharp-cost.md), especially §§2 and 5. The cyclotomic description at infinity and a height bound on a finite list of plane models make the convergence uniform in every fixed degree. This gives a necessary condition on actual integer distributions, including when a comparison polynomial is only an approximate model.

## 1. Statement

Let $d\ge1$ be fixed and $f\in\mathbb Z[X]$ have degree $d$. Suppose $f$ takes values in $[1,N]$ at $d+1$ distinct integer arguments. They may be arbitrarily far from the origin. Put $L=\log(2N)$. Let $\mathcal P$ be all primes up to $Y$, or all primes in $(Y/2,Y]$, where $Y/L\to\infty$. Write $P=|\mathcal P|$. For each $p$ let $\mu_{f,p}$ be the law of $f$ evaluated at a uniform input modulo $p^2$. Define
$$
 c_p=\max_{V\cap(-V)=\varnothing}\mu_{f,p}(V),\qquad
 b_p^*=\min(1,-\log_2 c_p)
$$
with $b_p^*=1$ at $c_p=0$. Let $B(f)=\mathbb E_\sigma\phi(m_\sigma/2)$ from the sharp cost proof. Then
$$
 \frac1P\sum_{p\in\mathcal P} b_p^*= B(f)+o_d(1). \tag{1}
$$
This is uniform in $f$ under the hypotheses. In particular
$$
 d\,\frac1P\sum_{p\in\mathcal P} b_p^*\ge 2\log_2(4/3)-o_d(1), \tag{2}
$$
and outside the Dickson family (2) of the sharp cost proof the right side can be replaced by $1.152/(2\log 2)-o_d(1)$. The truncation is immaterial for lower bounds on the sum of the actual bits. It prevents a single exceptional reduction from affecting the uniform convergence in (1). The same result holds if the coefficients after an integral translation have size $\le N^{C}$ for any fixed $C$, with errors allowed to depend on $C$.

## 2. Bounded height after translation

Take such arguments $x_0,\dots,x_d$, of diameter $D$. In the interpolation formula for the leading coefficient each denominator has size at least $D/2$, because one of the differences reaches at least half the diameter and all other differences are nonzero integers. Hence
$$
 1\le |\operatorname{lc}(f)|\le 2(d+1)N/D.
$$
Translate an argument to zero. Now each argument has size $O_d(N)$ and Lagrange interpolation gives all coefficients of size $N^{O_d(1)}$. Translation preserves every local distribution and the permutation data. With $c$ the leading coefficient, replace this translated polynomial by the monic integral polynomial $c^{d-1}f(T/c)$. The two local fractions agree at primes not dividing $c$ because multiplication of both output signs by the same unit preserves opposite pairs. The joint root actions agree after reparametrizing $v$. The excluded prime divisors have total logarithm $O_d(L)$.

## 3. Only a fixed cyclotomic field is needed

For a monic polynomial the embedding in [§5](polynomial-sharp-cost.md) sends the splitting field into $E((t))$, $E=\mathbb Q(\zeta_{2d})$, with $v=t^{-d}$. The construction there uses no transitivity of the pair action. Every element algebraic over $\mathbb Q$ in this Laurent series field belongs to $E$ (differentiate a separable minimal polynomial). Thus $K\subseteq E$. For all $p\nmid 2d$, the action on the geometric tuple orbits is induced by $\zeta_{2d}\mapsto\zeta_{2d}^p$. There is no need for a prime-counting theorem with the field discriminant growing with the coefficients.

## 4. A uniform exceptional product

We show that there is a nonzero integer $D_f$ with
$$
 \log|D_f|=O_d(L)
$$
such that for $p\nmid D_f$ the error in the formula $1-c_p=m_{\sigma_p}/2+O_d(p^{-1/2})$ is uniform. Include $2dc$ and any bounded set of small primes depending only on $d$.

For each $0\le i,j\le d$ with $i+j>0$, take all $n=d^{i+j}$ ordered tuples as in §2 of the sharp proof. Choose one linear form $\ell$ on the tuple coordinates with integer coefficients between $0$ and $n^2$, distinguishing the generic tuples. Each of the fewer than $n^2$ prohibited hyperplanes captures at most a fraction $1/(n^2+1)$ of this grid. Form
$$
 R(v,S)=\prod_{\xi}(S-\ell(\xi)).
$$
The polynomial is in $\mathbb Z[v,S]$ by separate symmetry in the two root lists. Moreover each monic-in-$S$ factor $R_O$ on a geometric orbit $O$ has coefficients in $\mathcal O_E[v]$. Indeed they belong to $K(v)$ and are integral over $\mathcal O_E[v]$, which is integrally closed. All degrees are bounded in terms of $d$. For example, each root has at most a simple pole in $t$ at infinity, so each coefficient of each factor has degree at most $n$ in $v$. Each coefficient has absolute value $\le N^{O_d(1)}$ under all embeddings. To see this, specialize $v$ at $0,\ldots,n$, bound the roots by the elementary monic root bound, and interpolate. Specialization at a multiple root still gives a monic divisor of the specialized $R$.

Include a nonzero integer coefficient of $\operatorname{disc}_S R$ in the product. For each orbit factor include the norm of one nonzero coefficient of its top homogeneous part, and the norm of a nonzero irreducibility test as follows. In degree $e$ the projective locus of reducible homogeneous ternary forms over $\overline{\mathbb Q}$ is closed, being the union of the images of the projective multiplication maps of degrees $s,e-s$. Take finitely many integer equations for this locus, which can be chosen over $\mathbb Q$ since the maps are rationally defined. Each equation vanishes identically upon substitution of the coefficients of a product, as an integer polynomial identity, so it still vanishes on all such products over any residue field. For the homogenization of our absolutely irreducible factor, some test is nonzero. Degree one needs no test. There are finitely many degrees, forms and tests in terms of $d$ alone. The absolute norms of the selected nonzero evaluations are at most $N^{O_d(1)}$ by the height bounds. These choices give the asserted bound on $\log|D_f|$ after multiplying over every tuple type.

Outside these primes all geometric factors stay absolutely irreducible and distinct, with the same Frobenius permutation. Off $O_d(1)$ field values (critical values of either sign and discriminant zeros), the tuples over the algebraic closure still map bijectively to the distinct roots of the specialized $R$, by its product definition. This bijection is Frobenius equivariant, so no inverse formula needs a height bound. Counting the fixed components as in [the sharp proof §2](polynomial-sharp-cost.md) now gives uniform errors for the moments and the interpolated minimum. The number of points lost per exceptional fibre is bounded by the monic degree in $S$. This proves the claimed assertion.

## 5. Averaging and consequence for actual populations

The number of exceptional primes is $O_d(L/\log(2L))$ by the product bound (the product of $r$ distinct primes is at least $r!$). Their fraction is $o_d(1)$ in either band. On the other primes the truncated bits differ from $\phi(m_{\sigma_p}/2)$ by $O_d(p^{-1/2})$, since the clipped function of cost is Lipschitz on $[0,1]$. The prime number theorem in arithmetic progressions with fixed modulus $2d$ suffices by §3, for instance [Shao, Theorem 5.6](https://www.ms.uky.edu/~xsh228/MA761_FA18/riemann-zeta.pdf#page=34). The values being averaged are between zero and one and the number of classes is fixed, so the error is uniform. This proves (1).

Now let $\nu$ be **any** probability distribution on an actual set of integers $A\subseteq[1,N]$ whose sums avoid all prime squares in $\mathcal P$, with the diagonal included. Let $\nu_p$ be its reduction modulo $p^2$ and let $V_p$ be the occupied set of $A$ there. For every comparison polynomial $f$ satisfying §1, even one chosen after seeing all the endpoint distributions, we have
$$
 \frac dP\sum_{p\in\mathcal P}D_2(\nu_p\Vert\mu_{f,p})
 \ \ge\ d B(f)-o_d(1)\ \ge\ 2\log_2(4/3)-o_d(1). \tag{3}
$$
Here $D_2$ denotes ordinary relative entropy in **bits**, with infinite value for failure of absolute continuity. Indeed $V_p$ is antipode-free and
$$
 D_2(\nu_p\Vert\mu_{f,p})
   =-\log_2 \mu_{f,p}(V_p)+
       D_2(\nu_p\Vert\mu_{f,p}(\cdot\mid V_p))\ge b_p^* ,
$$
when finite. The statement even permits the comparison output to be multiplied by a different unit at each prime, since $c_p$ is unchanged. For example, if $A\subset f(\mathbb Z)$ with at least $d+1$ elements and a law on one chosen integer preimage per output has reductions $\tau_p$, data processing gives (3) also for the sum of $D_2(\tau_p\Vert\mathrm{Unif}(\mathbb Z/p^2))$. Equivalently this is the sum of the marginal input entropy deficits $2\log_2 p-H_2(\tau_p)$.

If the left side in (3) tends to $2\log_2(4/3)$ along such a sequence, the uniform gap forces the comparison polynomials to lie in the Dickson family eventually. In addition the average conditional relative entropy in the displayed decomposition tends to zero, as does the average of $-\log_2\mu_{f,p}(V_p)-b_p^*$. This is a necessary condition in a near-equality regime, without any presumption that the regime is attained by true sets.

One can also avoid infinite costs entirely. Since $\|\nu_p-\mu_{f,p}\|_{\rm TV}\ge1-c_p$, the same argument before taking logarithms yields
$$
 \frac dP\sum_p\|\nu_p-\mu_{f,p}\|_{\rm TV}
 \ge \frac d2\,\mathbb E_G\min(i,j)-o_d(1)\ge \tfrac12-o_d(1).
$$
A fixed positive fraction of the prime band must show a discrepancy bounded away from zero at each fixed degree. None of these **marginal** sums bounds the number of actual integers by multiplying prime densities. In the range $Y\gg L$ with $Y/L\to\infty$ the joint CRT modulus is much larger than the interval. This is precisely where a further global argument would be required.

