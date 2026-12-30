# Paying for a deleted arc and its reverse

[JOINT PROOF, provisional hand proof with a rational scalar certificate] Same assumptions, score and multiplicities as [arm dual §1](arm-dual.md). We improve the subcubic deletion bound by keeping a contribution of the opposite vertex when the arc itself is deleted. This uses neither a small absolute-profile deviation nor symmetry of the signed bias distribution at a given vertex.

## 1. Statement

In the half regime with $N=o(n^3)$ and $K_+^Y=o(1)$ let $v_*=n/(1+N/n^2)$ and let $M_0$ denote the number of original triangle occurrences with all three outer holes. For $0\le e<1$ and $\kappa,\gamma\ge0$, suppose
$$
          (1-e)\max(\kappa,2.738\sqrt{\gamma})+.583(e-.225)<.002. \tag{1}
$$
Then for every fixed $C_*>0$,
$$
        \liminf_n M_0^{-1}
          \sum_{\omega:\,Q_Y(\omega)>\kappa}
            (m(\omega)-C_*v_*^\gamma)_+>e.                         \tag{2}
$$
In particular after arbitrary fractional deletion of at most $e+o(1)$ of the original occurrence mass, a positive fraction of the original mass survives on tips with that original score threshold and **remaining** multiplicities above $C_*v_*^\gamma$. This follows from the one-Lipschitz property used in arm dual §1. The conclusion applies separately to every fixed multiplier.

| $e$ | $\kappa$ | $\gamma$ |
|---:|---:|---:|
| .15 | .053 | $1/2700$ |
| .20 | .02 | $1/18000$ |
| .21 | .0133 | $1/43000$ |
| .225 | $1/400$ | $1/1200000$ |
| .228 | $1/3200$ | $1/80000000$ |
| .22838 | $1/30000$ | $1/7000000000$ |

In particular a deletion of $.08$ of the actual host edges loses at most $.2272+o(1)$ of the original occurrences by [arm quarter §7](arm-quarter.md). Use the line $e=.228$ in this case. As in arm dual §6 this suffices for the stated gluing to six and from nine edges onward through the indicated scale on surviving sets. The general subcubic quarter problem remains open.

## 2. A joint charge

Use the notation of arm dual §§2–3. In particular $U=S_i$, $V=S_j$, $g=H_i(j)-U$, $\tilde g=H_j(i)-V$, $m=d_i(j)$, $w=|m|$ and $o$ is the original conditional mean of the deletion mask $D$ given the ordered pair in the indicated orientation. Here $m$ without argument is separate from the tip multiplicity. The uniform ordered pair average $\mathbb E$ includes the equal mixture of the two axes. The original arc law has density $1-m$ on each pair in mean absolute error. Write $q$ and $\pi$ for the agreement and monochrome probability given the actual arc including its matching. Put $\epsilon=2\mathbb E_\xi\pi/3$ and $u=\mathbb E_\xi D(1-q)$ with the original occurrence denominator.

Let $H$ now denote any fixed Lipschitz function on $[-1,1]$ satisfying $0\le H(m)\le1-m$. This single-variable function is separate from the profiles and the shadow. Set
$$
 \begin{split}
 f&=U+2w-1-g,\qquad y=V+\tilde g-w,\qquad \ell=f+y,\\
 P_H(U,g,m,o)
   &= H(m)[f+o(1-U+g)] + H(-m)(U+g-w)\\
   &\quad +(1-m-H(m))[(1-o) f_+ + 2o w].
 \end{split}
$$
Then
$$
                     3\epsilon+u\ge\mathbb E P_H-o(1).            \tag{3}
$$
To prove this, suppress vanishing integrated errors. By [rotated arms (1),(2),(9)](rotated-arms.md), $y\ge0$, $q\ge U-g$, $2\pi\ge \ell_+$ and $2\pi+1-q\ge V+\tilde g+w$. Before averaging, use
$$
 2\pi+D(1-q)\ge (1-D)\ell_+ +D(V+\tilde g+w).
$$
All terms on the right other than $D$ are pair functions, so the resulting lower bound for $3\epsilon+u$ is
$$
       \mathbb E(1-m)[(1-o)\ell_++o(2w+y)].                      \tag{4}
$$
On the portion $1-m-H(m)$ use $\ell_+\ge f_+$ and $2w+y\ge2w$. On the portion $H(m)$ use $\ell_+\ge\ell$ and **keep all of $y$** on both the deleted and retained parts. The latter expression is
$$
      H(m)\,[f+o(1-U+g)+y].
$$
Now and only now interchange $i,j$ in the integral of $H(m)y$. By skew and Lipschitz continuity this gives the integral of $H(-m)(U+g-w)$. The factor multiplying $y$ is independent of the omission, which is essential. No matching is reversed in place, and the two conditional omissions on a reversed pair need not agree. There is no division by $1-m$ at its zero endpoint. This proves (3).


## 3. Scalar implication

On a failure of (2) cap the good scores by deleting the corresponding excess and pad the omitted mass to $e+o(1)$ as in arm dual §2. Keep the same conventions $R=1-D$, $T=\mathbb E_\xi RQ_Y$, $s=\mathbb E U$, $b=\mathbb E_\xi DU$, $\eta=(1-e)\max(\kappa,2.738\sqrt\gamma)$. Use
$$
 \begin{gathered}
 z_0=.365,\quad a_0=-\tfrac12+16/(4+z_0)^2,\quad
 c_1=.15+a_0+4z_0^2/(4+z_0)^2,\\
 \lambda=.598,\quad \tau=.181,\quad \rho=.031,\quad K=(1-\lambda)/3,\qquad
 H(m)=\min(1-m,(7.3|m|-.623-.716m)_+).
 \end{gathered}
$$
This $H$ satisfies the requirements in §2. The signed first charge and the perspective tangent of arm dual (3), with the new $z_0$, give
$$
          T\le c_1s+.15\mathbb E |g-m|-a_0 b+\eta .
$$
The entropy charge enters only on the part with capped tip multiplicity, and uses the original denominator. On the other hand, by arm dual (5),
$$
 \begin{aligned}
 T &\ge\lambda\big[s-b-\mathbb E(1-m)(1-o)g\big]
           +(1-\lambda)(1/3-e+\epsilon+u)\\
   &\ge\lambda\big[s-b-\mathbb E(1-m)(1-o)g\big]
           +(1-\lambda)(1/3-e)+K\mathbb E P_H .
 \end{aligned}
$$
Here $u\ge0$ and we used only $(1-\lambda)u/3$ in (3). Subtract and add $\tau(e-\mathbb E(1-m)o)$ and $\rho\mathbb E m w$, both zero in the limit. The result is
$$
 \begin{aligned}
  0&\le\eta+\tau e-(1-\lambda)(1/3-e)+\mathbb E\Phi,\\
  \Phi&=(c_1-\lambda)U+.15|g-m|+\rho m w\\
      &\quad +(1-m)\{\lambda g+o[(\lambda-a_0)U-\lambda g-\tau]\}-K P_H .
                                                                    \tag{5}
 \end{aligned}
$$
Use the conditional variable $A$ of [completed arms](completed-arms.md) and $e_0=.225$. On every closed interval in the [price table](arc_transfer_prices.txt), with $U$ in that interval, $0\le o\le1$, $z=|g|\le1-U$ and $\max(w,m+2z)\le A\le U-z$, the following holds:
$$
 \Phi+\tau e_0-(1-\lambda)(1/3-e_0)+.002
             \le p_A(A-U^2)+p_g g+p_m m+p_J(mA+g^2).               \tag{6}
$$
See §4 for the certificate. The right side has zero mean within each limiting row under uniform $j$ by arm dual (7). Maximize the left side over $o=0,1$ first. The resulting bounded continuous function of $U,g,m$ transfers by arm dual §4 on the common slow diagonal, even though neither the maximizing omission nor the dual prices need be continuous. The global skew term $\rho m w$ was inserted in (5) before this row step. It is not discarded within a row. Substitution gives
$$
             0\le \eta+.583(e-.225)-.002,
$$
a contradiction.

## 4. Scalar verification

[Checker](check_arc_transfer.py), run with python3 -B check_arc_transfer.py in the same folder as [the hull routines](check_arm_dual.py). All coefficients and inequalities in this check are rational. Each line of the table gives a right endpoint and four coefficients in millionths. The first interval starts at zero.

Use the three support regions and the two endpoints of $A$ in arm dual §5. Split by the signs of $m,g$ as there, and at $f=0$. Test $o=0,1$ and both linear pieces of $|g-m|$. For $s=\pm1$ the transition points for $H(sw)$ in $w$ are
$$
         \frac{.623}{7.3-s\cdot.716},\qquad
         \frac{1+.623}{7.3+s(1-.716)} .
$$
Take the four points together with zero and one. The checker verifies the branches for **both** signs on each of the five resulting closed intervals. After these splits the residual in (6) is a quadratic in $U,z,w$. Enumerate the vertices of each bounded polytope by triples of active planes. Homogenize and apply the exact polarized hull test of arm dual §5, including both children at every subdivision. The intermediate approximate prices used in the search have no role in the verification.


[DATA] The complete run passed on 173 closed intervals, 48,824 polynomial tests and 423,215 terminal hulls, with maximum depth 24. A further 5,000 paired tests compare the sum of the two transferred expressions against the two original arc payments, and 1,228 single-row evaluations test the polynomial expansion. All six example budgets passed by exact squaring. During generation the search grid missed the corner $m=0,z=U/3$ and some opposite-sign transition points. The resulting prices were rejected by the hull test and replaced. The final check uses no grid. It does not certify the underlying probabilistic hand proof.


## 5. A second exact test of the quadratic sign

[Alternative checker](check_arc_supports.py) reuses the region enumerators and polynomial coefficients from the two certificates. It replaces the recursive subdivision by the following direct maximum test. For a finite list of homogeneous vertices $v_i$ and a homogeneous quadratic $P$ let $B_{ij}=P(v_i+v_j)-P(v_i)-P(v_j)$. Then $B$ has rank at most four. The question is whether $x^\top Bx>0$ is possible for $x\ge0$. The scaling of each individual $v_i$ is immaterial.

If so, take a maximizer on the ordinary coefficient simplex with minimal support $S$. On the relative interior of that face $B_{SS}x_S=c\mathbf1$ by stationarity with $c=x^\top Bx>0$. Any null vector of $B_{SS}$ has zero sum by pairing against $x_S$. If there were a nonzero such vector, moving along it to the boundary would preserve the objective and decrease the support size. Hence $B_{SS}$ is nonsingular and $|S|\le4$. Conversely, if $B_{SS}y=\mathbf1$ has a strictly positive solution, this is a positive witness. Check the diagonals and all principal subsets of sizes two through four, skipping any with an entirely nonpositive row. Test the solution signs by integer determinants.

[DATA] This passed all 4,496 earlier pieces and all 48,824 current ones. For the latter the numbers of determinant tests at sizes two through four were 9,222, 20,990 and 29,364. The second method shares the support partition and the polynomial expansion with the first. Its independence is confined to testing the sign of a given quadratic on a given hull.

