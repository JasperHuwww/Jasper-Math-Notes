# Arbitrary large sets of labels in the median estimate

[JOINT PROOF, provisional] The median argument of [median tilts](median-tilts.md) survives retaining both labels in a common set. The marked row-symbol projection need not be cut-uniform. The price below is quadratic in its centred operator norm. We use marked tournament cuts from [diamond transfer §§3–4](diamond-transfer.md) separately on the two input parts.

## 1. Statement

Use the half regime, $N=o(n^3)$ and $K_\sigma=o(1)$ for either one sign. Let $S\subset Y$ have density $\rho=|S|/n\ge\rho_0>0$. Use the actual partial Latin table with the **original** shadows and signs. Write $G_S(a,t)$ for the indicator that there is a cell $(a,s,t)$ with $s\in S$, and put
$$
      W(a,t)=2G_S(a,t)/\rho,\qquad
      \lambda=\sigma_1((W-\mathbf 1)/n)
$$
where $\mathbf 1$ is the all-ones matrix. The row and column means of $W$ are $1+o_{L^2}(1)$ by the cuts of $F,H$. We have
$$
               \lambda\le\min(1,(1-\rho)/\rho)+o(1).             \tag{1}
$$
Indeed delete the exceptional rows and columns where these means are outside a suitable vanishing tolerance. Boundedness gives $o(1)$ loss in normalized Frobenius norm. Apply the row and column sum bound to the remaining nonnegative matrix. Orthogonally projecting off the constants on both sides gives the centred matrix up to vanishing normalized Frobenius error. Likewise $2G_{Y\setminus S}$ has row and column means $1-\rho+o_{L^2}(1)$ and centred operator norm at most $1-\rho+o(1)$, even for a small complement. Use $2G-\mathbf 1=g$ of vanishing normalized operator norm.

Use the uniform law on the list $\mathcal M_S$ of all triangles with outer holes and $s,b\in S$. With arbitrary weights $w_\tau\in[0,1]$ use $p=\mathbb E w_\tau$ and $\theta=\mathbb E w_\tau\log^+m_w/\log v_*$ as in median tilts, now relative to $\mathcal M_S$. Then
$$
 \boxed{\quad \mathbb E w_\tau Q_\tau
       \le .30(1+\lambda^2)+.60(1-p)+2.867\sqrt{p\theta}+o(1).\quad} \tag{2}
$$
For $K_+=o(1)$ put
$$
   \Delta_0=\rho_0/3-.30\left(1+((1-\rho_0)/\rho_0)^2\right).
$$
If $\Delta_0>1.6\delta$ for some $\delta\ge0$, then for each fixed $C>0$ and
$$
            0\le\beta<
        \left(\frac{\Delta_0-1.6\delta}{2.867(1-\delta)}\right)^2,   \tag{3}
$$
after any deletion of a $\delta$ fraction of $\mathcal M_S$, a positive proportion has **remaining** multiplicity above $C v_*^\beta$. This is uniform in $S$ and the deletion. One may use a better lower bound for $\rho/3-.30(1+\lambda^2)$ if known. This conclusion requires no added spectral assumption when using (1). For example:
$$
 \begin{array}{c|c|c}
    \rho_0&\delta&\text{admissible }\beta\\ \hline
      .91&0&1/52000000\\
      .92&0&1/425000\\
      .95&0&1/33000\\
      .95&.005&1/140000\\
      .99&.01&1/42000
 \end{array}
$$
These are statements about the labels of the triangle, without restricting the extra probe or requiring its matching to lie in a marked set other than the existing middle label.

## 2. A marked conditional baseline

Keep the notation $M_t a=s$ on actual cells. Define
$$
 \begin{split}
  m_a^S(x)&=(2/\rho)\mathbb E_{s} 1_S(s)F(a,s)f(x,s)g(x,P_s a),\\
  m_z^{\prime S}(t)&=(2/\rho)\mathbb E_b 1_S(b)H(b,z)h(b,t)g(T_b z,t).
 \end{split}
$$
In this section these are biases, distinct from the upper-tip multiplicity $m_w$. Let $B_X(a,x)$ and $B_Z(z,t)$ be their respective absolute values capped at one. The error in capping is $o(1)$ in mean by degree concentration on the mark. On a typical fixed tuple of rows, $B_X$ is bounded above by the probabilities of pair separation under a single random cut, up to vanishing errors in tuple mean. Indeed expand $f(x,s)=2F(x,s)-1$ and bound the dropped signed sum using the cut of $g$ on the set $G_S(a,\cdot)$ at fixed $a$, averaged in $x$. The remaining term is the marked tournament mean on the common active domain, by skew and the common-domain size $\rho n/4+o(n)$ in pair mean. Apply diamond transfer §§3–4 with the same mark for the whole tuple. This also applies to $B_Z$.

Define the nonnegative matrix
$$
     C(a,z)=\tfrac12\left(\mathbb E_x B_X(a,x)W(x,z)
                              +\mathbb E_t W(a,t)B_Z(z,t)\right).   \tag{4}
$$
As in [hidden centres §2](hidden-centres.md) put $L=g(a,z)$, $\chi=H(b,z)$, $Y=2\chi g(T_b z,c)$ and $X_\tau(x)=f(x,s)$ at $g(x,t)=\sigma$, with $X_\tau(x)=h(s,P_b x)$ otherwise. Use zero at inactivity. We claim in the full marked law
$$
  \left|\mathbb E[2\chi X_\tau(T_b z)\mid a,z]\right|
                               \le C(a,z)+o_{L^1}(1).             \tag{5}
$$
In particular $L\mathbb E[Y\mid a,z]\ge-C(a,z)$ up to negligible integrated positive-part error by centre split (3).

Parametrize by $(a,t,b)$ with weight
$G_S(a,t)(1-F(a,b))1_S(b)H(b,t)$
up to $o(n^3)$ errors by the angle test. The cut of $H$ at fixed $a$ and the marked degrees give $\rho^2 n^2/8+o_{L^1(a)}(n^2)$ occurrences per row. Thus the row law is asymptotically uniform. In computing the left side before taking modulus use the above weight times $16\chi/\rho^2$ and average in $b,t$, up to vanishing integrated errors.

Expand $2X=f+h+\sigma g(x,t)(f-h)$ at $x=T_b z$. Both linear terms are negligible by the same cuts as in hidden centres §2. For the first mixed term test by any bounded function of $a,z$, set $z=P_b x$ and at fixed $a,x$ replace $H(b,t)$ by $1/2$. This gives
$$
          (2\sigma/\rho)\mathbb E_b
           1_S(b)H(b,z)(1-F(a,b))m_a^S(T_b z).
$$
When expanding $2(1-F)=1-f$, the constant contribution is
$(\sigma/\rho)\mathbb E_x G_S(x,z)m_a^S(x)$, negligible in absolute mean. Indeed $m^S$ has vanishing cut norm as a matrix on $a,x$. To see this expand its definition against any two bounded tests, replace $a,s$ by $t,s$ using $a=T_s t$, and use the cut of $f(x,s)$ at every fixed $t$. Now at fixed $z$ one can optimize the row signs against the whole column $G_S(\cdot,z)$. It would not be justified to replace this marked column by its mean. The signed contribution is bounded by the first half of (4) up to capping error.

For the other mixed term fix $t,z$, and replace $1-F(a,b)$ by $1/2$ by its cut. The remaining factors separate between $a,b$ at this pivot, including the two marks. At fixed $z$,
$$
  \mathbb E_b 1_S(b)H(b,z)H(b,t)g(T_b z,t)
                 =(\rho/4)m_z^{\prime S}(t)+o_{L^1(z,t)}(1)
$$
by expanding $2H(b,t)=1+h(b,t)$ and using the cut of $g$ on the marked rows incident with $z$. This gives $-(\sigma/\rho)\mathbb E_t G_S(a,t)h(M_t a,z)m_z^{\prime S}(t)$, bounded in modulus by the second half of (4) up to capping error. This proves (5).


## 3. Averaging the row costs against two cuts

Let $\mathcal K$ be the set of vectors $v:Z\to[0,1]$ satisfying
$$
          \mathbb E_z v^2+(1+\mathbb E_z v)^2/4\le1,\qquad
          A(a)=\max_{v\in\mathcal K}\mathbb E_z C(a,z)v(z).
$$
The second formula defines $A$, independently for each row. We will use
$$
                       \mathbb E_a A(a)\le .30(1+\lambda^2)+o(1).
                                                                    \tag{6}
$$

We detail the passage from typical fixed tuples to weighted tests. For any two uniformly bounded matrices $U,V$, their product in probability scaling, $K(i,j)=\mathbb E_t U(i,t)V(j,t)$, has step approximations of bounded complexity in normalized $L^1$ to any fixed precision. Indeed $K/n$ has bounded nuclear norm by the two normalized Frobenius bounds. Truncating at rank $r$ costs $O(r^{-1/2})$ in normalized Frobenius norm. Represent the retained matrix as the inner products of $r$-dimensional vectors on each axis using the square roots of its singular values in probability scaling. Their mean squared norms are bounded. Truncate the vectors outside a large ball, losing arbitrarily little in mean absolute value by Cauchy and independence of the axes. Then round to a finite mesh.

Suppose $K\ge0$ is such a product on the row part. Then
$$
 \mathbb E_{a,x} K(a,x) B_X(a,x)
    \le \max_{\alpha:X\to\{\pm1\}}\mathbb E_{a,x}K(a,x)
                         (1-\alpha(a)\alpha(x))/2+o(1).           \tag{7}
$$
In fact take a large fixed iid tuple and use the simultaneous cut domination of §2 on its distinct indices. The diagonal costs $O(1/\text{size})$. Approximate $K$ by bounded nonnegative step values as above, refining the partitions on the two axes to one common partition. The expected error on distinct indices is at most the $L^1$ error, also when the cut is chosen on the sample. For step values the best sampled cut is bounded by the optimum over fractional side proportions on the finitely many parts with their empirical masses. At fixed complexity the expected change on replacing those masses by the true proportions tends to zero as the tuple size grows, by the mean absolute errors of the empirical proportions. Independently rounding the optimizing fractional signs at the original vertices attains the true fractional value in expectation up to $O(1/n)$ from the diagonal. Take the order limit at fixed approximation and tuple size, increase the size, then improve the approximation. This proves (7) for arbitrary varying bounded factors.

Take $v(a,z)$ maximizing the row costs. Write $m=\mathbb E v$ and $h=\mathbb E v^2$ globally. Then $m^2\le h\le1-(1+m)^2/4$ by Jensen, so $m\le.6$. For the first summand in (4) apply (7) to $K(a,x)=\mathbb E_z v(a,z)W(x,z)$. For any resulting sign $\alpha$ put $b=\mathbb E\alpha$, $r=1-b^2$, and $t(z)=\mathbb E_x\alpha(x)W(x,z)$. Then
$$
          \mathbb E t=b+o(1),\qquad \mathbb E (t-b)^2\le\lambda^2r+o(1)
$$
by the two degree estimates and the operator bound on $\alpha-b$. The mean and variance of $\alpha(a)t(z)$ on the independent axes are $b^2+o(1)$ and at most $r(1+\lambda^2-r)+o(1)$. Thus the right side in (7) is at most
$$
 \frac12\left(mr+\sqrt{h-m^2}\sqrt{r(1+\lambda^2-r)}\right)+o(1)
        \le (1+\lambda^2)(m+\sqrt h)/4+o(1).
$$
The last inequality follows by Cauchy after centring $r$ at $(1+\lambda^2)/2$. The second summand of (4) has the identical estimate with $W,v$ transposed and the same **global** moments. No condition on the moments of individual columns of $v$ was imposed. The last expression is at most $.30(1+\lambda^2)+o(1)$ as in median tilts (4). Average the two contributions to prove (6).

## 4. Using the cost at a fixed row

With $S_a,p_a,\theta_a$ in the original **marked** row law as in median tilts (1), we claim
$$
  \mathbb E_a[S_a-A(a)-.60(1-p_a)-2.867\sqrt{p_a\theta_a}]_+
                                                             =o(1). \tag{8}
$$
There is a technical issue in applying (6) directly to posterior rows. The law of those rows can change after bin selection. We first keep the whole profile of (4) to a fixed precision within each bin.

Suppose a fixed positive mass of rows violates (8)'s pointwise upper bound by fixed $\epsilon>0$. As in median tilts §4 discard rows with too few occurrences (now use $\rho_0^2 n^2/16$). On the violating rows $p_a$ is bounded below, and $\theta_a/p_a$ bounded above. Bin $A(a),p_a,\theta_a/p_a$ to fixed sufficiently small mesh. Denote the relevant endpoints by $A^+,p^-,\Theta$ as before. Thus $S_a/p_a$ exceeds
$$
              (A^++ .60(1-p^-))/p^-+2.867\sqrt\Theta
$$
by at least $\epsilon/2$. Choose the probe cutoff $\ell>0$ small enough that the omitted probes cost less than $\epsilon/16$, using the atom test of hidden centres (7). Fix a row approximation tolerance $\zeta>0$ with $2\zeta/(p^-\ell)<\epsilon/16$, using a common lower bound for $p^-$. Both products in (4) have the step approximations of §3. Hence, after omitting less than half the violating mass by Markov, one may further bin into boundedly many classes with
$$
                         \mathbb E_z|C(a,z)-C_0(z)|\le\zeta
$$
**for each** row in the bin and a bounded nonnegative common profile $C_0$. Use a positive-mass bin. For every $v\in\mathcal K$ one has $\mathbb E_z C_0(z)v(z)\le A^++\zeta$ by comparison with any one row there.

Run the optimizer of median tilts §4 on the weighted marked law in this bin. All atom conditions follow in the same way, since the total weight is $\Omega(n^3)$, row sizes are bounded below here, and the original incidence keys still apply. The suppression of omitted weights costs $1-p_a$ in (5) before division by $p_a$, by the cut of $H$ and the label atom bound at that row. Thus on the opposite sign branch the conditional baseline cost, integrated as in median tilts §4, is at most
$$
      \frac{\mathbb E_z C_0(z)w_z^*+.60(1-p^-)}{p^-}
                       +2\zeta/(p^-\ell)+o(1).
$$
Here $w_z^*$ is the column median deviation in median tilts §2. The factor two covers the shift and the factor $1/\ell$ covers conditioning on the branch. Before conditioning the row approximation error is at most $\zeta$ even under the changed posterior marginal, since it is uniform in the bin and the probe is independent. The earlier vanishing errors transfer by bounded domination at fixed parameters. By median tilts §2 this $w^*$ satisfies the defining moment condition of $\mathcal K$ up to $o(1)$, so $\mathbb E C_0 w^*\le A^++\zeta+o(1)$. For instance shrink $w^*$ by a factor $1-o(1)$ using convexity and the strict slack at zero. The charge bound in median tilts (5) and the probe-dependent centring are unchanged. Sending the other optimizer and tilt parameters to their limits contradicts the bin lower bound. This proves (8).

Combining (6) and (8) by Cauchy proves (2). For $K_+=o(1)$ use $\mathbb E_{\mathcal M_S} Q_\tau\ge\rho/3-o(1)$ from [cycle surplus (4)](cycle-surplus.md) at the full marked list. Cap the weight at each tip at $T=Cv_*^\beta$ as in median tilts §5. The resulting excess relative to the original marked count satisfies
$$
  \frac{\sum_\omega(m_{\mathcal M_S}(\omega)-T)_+}{|\mathcal M_S|}
      \ge\frac{\Delta_0-2.867\sqrt\beta}{1.6-2.867\sqrt\beta}-o(1)
$$
in the range of (3). Each deletion costs at most one unit in the numerator. This proves (3). There is no comparable marked cycle lower bound here for $K_-$, and these estimates do not settle the strict half-density gap.


## 5. Checks

[DATA] [Marked checks](check_marked_medians.py), seed 1157422, verify the five parameter choices in §1 by rational comparisons. On 99 partial Latin boards they check 7,326 row-symbol entries in the marked expansion with the cut corrections retained. The constant term on the first side is nonzero at 5,639 entries, so its removal needs an estimate. The cut test checks 8,160 sign choices in both orientations on mixtures of permutation and constant kernels, 7,352 with the required global moment inequality. These computations do not check typical tuple domination, the change in row law, or the limiting operator estimates.

