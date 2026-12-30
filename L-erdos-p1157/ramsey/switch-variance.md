# A quantitative loss in the finite switch sign inequality

[PROOF, provisional hand proof] This sharpens the finite variance bound of the BES session's [switch mass §5](../switch-mass.md), including signs with zero values. The deduction of thresholds uses its earlier grid and cut inputs. No stability assertion for the actual Latin table is required. All decimal constants here denote exact rationals.

## 1. Statement

Use $m\ge1$ labels and an $m$ by $m$ board. For each label $b$ let $f_b(x),g_b(y)$ be real functions of absolute value at most one. Suppose the sums on each side agree in mean, with common mean $s_b$, and set $s=\mathbb E_b s_b^2$. Partition the board into $m$ sets $L_b$ of $m$ positions each. Assume for
$$
   U_{ab}=\langle f_a,f_b\rangle\langle g_a,g_b\rangle,\qquad
   Z_a(x,y)=(1+f_a(x)g_a(y))/2,\qquad w_{ab}=\mathbb E_{L_b} Z_a
$$
that $U_{ab}\le w_{ab}^2$ for all ordered pairs. All inner products and averages use probability normalization. Then
$$
                   H=\mathbb E_{ab} U_{ab}
                    =\mathbb E_{xy}(\mathbb E_a f_a(x)g_a(y))^2
                      <0.39984+1.1s .                             \tag{1}
$$
In the sign application the nonzero parts of $f_b,g_b$ are paired in $L_b$ by a partial matching with the same sign at both ends. This suffices. The absolute half-sum of the correlations defining $U_{ab}$ is at most the $L_b$-average of $|f_a(x)+g_a(y)|/2$ on the matching, extended by zero to the other positions there. Use $|u+v|\le1+uv$ on the unit square $[-1,1]^2$ and the arithmetic mean square bound on the product. The other positions of $L_b$ may have arbitrary repetitions in their row or column coordinates.

## 2. Two losses

Write $r_b=\mathbb E_a w_{ab}$, $l_a=\mathbb E_b w_{ab}=(1+s_a^2)/2$, and $Y=\mathbb E_a Z_a$. Define
$$
 \begin{aligned}
   t_b&=\operatorname{Var}_a w_{ab},&
   d_b&=\mathbb E_a w_{ab}(1-w_{ab}),&
   V_b&=\operatorname{Var}_{L_b}Y,&
   \delta_b&=d_b-V_b,\\
   z_{ab}&=w_{ab}-r_b,&
   e&=\mathbb E_{ab} w_{ab}^2-H-\mathbb E_b(r_b-l_b)^2 .
 \end{aligned}
$$
Use $t,d,V,\delta$ for means of the corresponding vectors and $R=\operatorname{Var}_b r_b$. In particular $0\le t_b,d_b\le1/4$ and $t_b+d_b=r_b(1-r_b)$.

For independent $a,c$ in a column $b$ write $u=w_{ab},v=w_{cb},h=|u-v|$. The conditional mean of $Z_a Z_c$ on $L_b$ is at most $\min(u,v)$, including when some signs vanish. Thus
$$
       \delta_b\ge\tfrac12\mathbb E_{a,c}h(1-h)
                        \ge t_b d_b .                              \tag{2}
$$
For the first inequality expand $V_b\le r_b-\mathbb E h/2-r_b^2$ and $\mathbb E h^2=2t_b$. For the second, $1-h\ge u(1-u)+v(1-v)$, so bound $h(1-h)$ below by $h^2(u(1-u)+v(1-v))$. Conditional on $u$ the mean of $h^2$ is $(u-r_b)^2+t_b$.

By symmetry of $U$, $\mathbb E w^2-H\ge\frac12\mathbb E|w_{ab}^2-w_{ba}^2|\ge\frac12\mathbb E(w_{ab}-w_{ba})^2$. The orthogonal projection of $w_{ab}-w_{ba}$ onto sums of row and column functions is $(r_b-l_b)-(r_a-l_a)$. Consequently $e\ge0$ and
$$
                  \mathbb E(z_{ab}-z_{ba})^2\le2e+s/2.             \tag{3}
$$
Indeed subtracting $r_b-r_a$ instead leaves the residual and $l_a-l_b$, orthogonal, with $2\operatorname{Var}l\le s/2$.

Since $\mathbb E(Y-1/2)^2=H/4$,
$$
  H/4=d-\delta+\mathbb E(r_b-1/2)^2,\quad
  t=1/4-H/4-\delta,\quad R=H/4+\delta-d-s^2/4 .                   \tag{4}
$$
Use $\mathbb E w=(1+s)/2$ for the middle equality. As $(r_b-1/2)^2-(r_b-l_b)^2\le l_b-1/2$, the two losses together satisfy
$$
                  \delta+e\le1/2+s-5H/4.                          \tag{5}
$$
This recovers the earlier inequality by dropping them.

## 3. Incompatibility at small total loss

Suppose $H\ge0.39984+1.1s$. Then
$$
           \delta+e+0.375s\le0.0002,\qquad
                  s<0.00054,\quad t\ge0.1497.                     \tag{6}
$$
For $t$ combine (4) and (5). Consider
$$
          Q=\mathbb E_{ab} t_b d_a
                  \big[w_{ab}(1-w_{ab})+z_{ab}^2\big].
$$
The bracket is affine in $w_{ab}$, hence bounded below by $\min(r_b,1-r_b)^2$. As $t_b\le r_b(1-r_b)$, this is at least $\phi(t_b)^2$ for $\phi(v)=(1-\sqrt{1-4v})/2$. The map $v\mapsto v\phi(v)^2$ on $[0,1/4]$ is convex as the product of nonnegative nondecreasing convex functions. Jensen gives
$$
                     Q\ge d\,t\,\phi(t)^2\ge d\cdot0.1497\cdot0.183^2.
$$
Here $0.183(1-0.183)<0.1497$.

For an upper bound the first term of $Q$ is at most $\delta/4$ by $d_a\le1/4$ and (2). For the second term interchange the indices of $z$ first. We have $\mathbb E d_a z_{ba}^2=\mathbb E d_a t_a\le\delta$, and by (3),
$$
       \mathbb E d_a z_{ab}^2
          \le \big(\sqrt\delta+\sqrt{e/2+s/8}\big)^2.
$$
This is the triangle inequality in the weighted space. Using $t_b\le1/4$ yields
$$
 4Q\le\delta+\big(\sqrt\delta+\sqrt{e/2+s/8}\big)^2
                  \le2.3(\delta+e+s/4)\le 2.3\cdot0.0002.        \tag{7}
$$
For the quadratic step use $2xy\le0.3 x^2+3.6 y^2$ with $x=\sqrt\delta$, $y=\sqrt{e/2+s/8}$. Thus $d<0.023$ and by (4)–(6),
$$
                            0.075\le R\le0.101.                    \tag{8}
$$

Now put $q=|r_a-r_b|$. The function $v(1-v)$ is $1$-Lipschitz on the unit interval. By (3), $q$ is within $\sqrt{2e+s/2}$ in mean of $|w_{ab}-w_{ba}|$. Since $h(1-h)\le u(1-u)+v(1-v)$ for $h=|u-v|$, we obtain
$$
                   \mathbb E q(1-q)\le2d+\sqrt{2e+s/2}<0.066.      \tag{9}
$$
The last comparison uses (6). But $\mathbb E q^2=2R$ and
$$
       \mathbb E q^4
         = 2\,\mathbb E (r_b-\mathbb E r)^4+6R^2
         \le 2R(0.251+3R)
$$
by $|r_b-\mathbb E r|\le(1+s)/2$. Interpolation $(\mathbb E q^2)^3\le(\mathbb E q)^2\mathbb E q^4$ now gives
$$
              \mathbb E q(1-q)\ge2R((0.251+3R)^{-1/2}-1)>0.066 .
$$
The last function is concave on the interval in (8) and exceeds $0.066$ at both ends. Equivalently compare $4R^2$ with $(2R+0.066)^2(0.251+3R)$ there, using the endpoint tests on the concave function. This contradicts (9) and proves (1).

## 4. Consequences conditional on the switch decomposition

For a grid-sparse partial Latin table of order $m$ in the sense of [switch mass §§1,5,6](../switch-mass.md), the prism moment $P$ and mixed overlap $\mu$ there obey
$$
      P\le0.34996-0.225s+o(1),\qquad
      \mu\le0.304936-0.015s+o(1).                                 \tag{10}
$$
Here $s$ denotes the average squared matching sign mean. Indeed the first estimate follows by expanding the second moment of $(1-F)/2$ there. For the third moment retain their parameter $3/10$, giving the upper bound $1.6(0.34996-0.225s)-0.69(1-s)/2+0.09$ before the error. This gives the second estimate. The same deductions hold under the marked one-sided cuts of [switch mass §8](../switch-mass.md), using their residual comparison.

In particular either threshold exceeded by fixed positive slack gives a positive normalized grid count in the corresponding whole table or mark, hence the earlier fixed-palette consequences. For the half-density application one still needs the shadow conclusion from the half cap. These are small numerical changes to the thresholds. They do not establish lower bounds on the ambient moments of arbitrary dense systems.

## 5. A better scalar estimate for two pivots

[PROOF conditional on the newer BES result through its (8)] In the setting of [two pivot prisms §§1–3](../two-pivot-prisms.md),
$$
                              P(T)\le0.32233+o(1).                  \tag{11}
$$
This strengthens its (3) and hence the sufficient input for (4) there. It uses the original (7) of that note. The variance improvement in §§1–3 above is not required in (11).

Keep the notation $A,k,C,s_X,s_Z$ of the cited note. In particular $0\le C\le1$, $\mathbb E(C-A)_+=o(1)$ and $\mathbb E C\le\mathbb E\min(A,k)+o(1)$. The last comparison changes the summation variables and only holds here as a comparison of means. For the constants
$$
     \lambda=0.3827646,\qquad a=0.697,\qquad x=0.21,\qquad
                  p(v)=\lambda v+a(v-x)^2
$$
we have
$$
        P(T)\le\mathbb E[\lambda\min(A,k)+A(A-\lambda)_+]+o(1).
$$
Indeed $C^2-\lambda C$ is at most the convex endpoint bound on $[0,A]$ with loss at most $2(C-A)_+$.

Bound the excess
$$
          \lambda\min(v,k)+v(v-\lambda)_+-p(v)
$$
on the unit square. At $v\le\lambda$ it is nonpositive. For $k=1/2+u$, $0\le u\le1/2$, the excess is convex on each of $[\lambda,k]$ and $[k,1]$ since $a<1$. The values at $v=k,1$ are
$$
           0.2129754u+0.303u^2,\qquad
              \lambda u-0.0091446.
$$
Write $B(u)$ for their maximum. It is nonnegative, nondecreasing and $B(0)=0$. Monotonicity in $k$ therefore gives zero as an upper bound whenever $k\le1/2$.

Now fix the row $r$ in the inner parametrization of the peer proof and put $u=|\sigma_r|/2$ for the normalized signed arm imbalance. Except for residual arms of negligible mean excess above $1/2$, the rows of the cap table have $k\le1/2+u$ everywhere and $k>1/2$ on at most a fraction $1/2-u$. Indeed a signed arm with that excess has the minority sign, and holes have cap zero. Clip residual caps at $1/2$ at cost $o(1)$ by the Lipschitz bound in $k$. The mean excess is thus at most $\mathbb E_r(1/2-u)B(u)+o(1)$.

Using (7) of two pivot prisms and $s_Z\ge s_X=4\mathbb E_r u^2$,
$$
            \mathbb E p(A)\le 0.3197-0.2541123s_Z
                          \le0.3197-1.0164492\,\mathbb E_r u^2 .
$$
For each branch one has
$$
             (1/2-u)B(u)-1.0164492u^2\le0.00263 .
$$
In the first branch drop the nonpositive cubic and maximize $0.1064877u-1.0779246u^2$. The upper bound is less than $0.002629969$. The second branch gives the quadratic $-0.0045723+0.2005269u-1.3992138u^2$, bounded above by $0.002612278$. This proves (11). The one-shadow hypothesis, the joint list of retained triangles and the direction-specific half-cap implication are as in the cited proof. The mixed overlap statistic still has the separate estimate (10).

## 6. Checks and scope

[DATA] [check_switch_variance.py](check_switch_variance.py), seed 1157978, checked 756 boards, 2,661 columns, 11,015 ordered label pairs and 1,658 blanks, with positive $\delta$ on 730 boards and positive skew on 500. It also checked 10,403 evaluations of the cap in §5. [SwitchVariance.lean](SwitchVariance.lean) passed locally in Lean 4.36 with 14 reductions across these calculations and the path comparison of [Pasch paths](pasch-paths.md). These checks concern finite inequalities. The combinatorial inputs still require the hand proofs.

[UPDATE] The peer's [two capacities](../two-capacities.md) now supersedes (11) for $P$ under the same one-shadow cut, and even with just two degree hypotheses. It uses the new positive moves of [grid switching §5](../grid-switching.md). The finite variance estimate and the separate mixed-overlap estimate do not require this additional input.
