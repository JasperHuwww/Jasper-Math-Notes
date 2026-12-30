# Quadratic differences via pairs of binary planes

[PROOF, provisional hand proof, priority independent review] Strengthens [central squares §§1–7](central-squares.md) at the same fixed pivot. No assumption of linearity of the **family** is made.

## 1. Statement

Let $\alpha_m$ be the maximum density of a family of symmetric binary $m$ by $m$ matrices with no difference $tt^{\mathsf T}$ for $t\ne0$. Then
$$
                      \alpha=\lim_m\alpha_m < 7/25 .                \tag{1}
$$
In particular at density **at least** $7/25$ there is a uniform positive probability of two hits under a uniform quadratic graph difference $(t,q(t))$, including the choice $t=0$. The constant is unspecified. The same holds for symmetric differences $S\times S$ and for clique differences on simple graphs. In any binary central extension as in [central squares §1](central-squares.md), a mark of this density invariant under simultaneous central translation has $\Omega(|G|^3)$ distinct matched squares as $|G|\to\infty$.

All consequences follow by taking an intermediate threshold strictly between $\alpha$ and $7/25$ in the pullback, coset and grid arguments of that note. Thus three colours suffice even if only $21/25$ of the orbits have a colour occupying at least $3/4+\epsilon$ of the orbit, for fixed $\epsilon>0$. The same link transfer as there applies. This does not cover arbitrary colourings or the four-colour threshold.

## 2. Extremal families and the negative planes

Restricting to cosets of embedded smaller symmetric matrix spaces makes $\alpha_m$ nonincreasing. Use a maximizing indicator $f$ in each dimension, $p=\mathbb E f$, $g=f-p$. The operator $M$ averages shifts by $tt^{\mathsf T}$ over all $t\in V=\mathbb F_2^m$. We have $\langle f,M f\rangle=2^{-m}p$ exactly. The number $\alpha$ is at most $1/3$ by the least eigenvalue bound in [central squares §2](central-squares.md).

Index characters by quadratic polynomials $Q$ with zero constant on $V$, via $\chi_Q(tt^{\mathsf T})=(-1)^{Q(t)}$. Multilinear coefficients give a bijection. The eigenvalue is the mean of this sign. Each eigenvalue $-1/2$ occurs at a plane $L=\langle l,s\rangle\le V^*$ with
$$
                    Q_L=l+s+ls.
$$
Indeed the polar form has rank two and $Q_L$ descends to its two-dimensional nonsingular quotient, where it is one on each nonzero vector. Conversely this polynomial is the indicator that at least one of $l,s$ is nonzero, so is independent of basis and has the required mean sign.

For $l\in V^*\setminus\{0\}$ put $d_l=\mathbb E f\chi_l$. Then
$$
                       \max_l |d_l|=o(1).                          \tag{2}
$$
Both signs of $\chi_l$ are unions of cosets of the symmetric matrix space on $\ker l$, embedded by $X\mapsto L X L^{\mathsf T}$ for any basis matrix $L$ of that hyperplane. Each coset has density at most $\alpha_{m-1}$ since each forbidden step inside is also forbidden outside. Hence $p\pm d_l\le\alpha_{m-1}$, proving (2).

Let $F=\sum_L a_L\chi_{Q_L}$ be the projection of $g$ to eigenvalue $-1/2$. Denote by $u,w,b$ the squared norms of the projections of $g$ to eigenvalues $-1/2,+1/2,+1/4$, respectively. Since all remaining eigenvalues are at least $-1/4$, we obtain
$$
             3w+2b\le u-p(5p-1)+4\cdot 2^{-m}p.                   \tag{3}
$$
Indeed multiply the lower bound $p^2-u/2+w/2+b/4-(p(1-p)-u-w-b)/4$ by four.

## 3. Multiplication and disjoint planes

Write $F^2=u+B+C$ with $B$ the contribution from ordered pairs of distinct planes meeting in a line and $C$ from disjoint planes. The former have eigenvalue $1/2$ and the latter $1/4$. For planes meeting in $\langle l\rangle$, the sum of their polynomials is $(1+l)(s+t)$ where $s,t$ complete $l$ in the two planes. For disjoint planes the signs are independent on a uniform input.

Each frequency of $C$ determines its unordered pair. Its polar radical is the common annihilator of the two planes. In the quotient by that radical the polynomial equals one at the six points with exactly one of the two projected coordinates in $\mathbb F_2^2$ nonzero. They split intrinsically into two triples by joining distinct points when their sum also has value one. Their spans recover the two annihilators in the quotient and hence the original pair. It follows that
$$
                \|C\|_2^2=4\sum_{\{L,K\}:\,L\cap K=0} a_L^2 a_K^2
                      \le 2u^2.                                    \tag{4}
$$
For $B$ each frequency determines the line $\langle l\rangle$, though it may have many representations. Indeed the support of $(1+l)(s+t)$ is the affine flat $l=0,\ s+t=1$ whose linear span is $\ker l$.

## 4. Intersecting planes and the same conditional density

For fixed nonzero $l$, let $F_l$ be the part of $F$ indexed by planes through $l$, and $u_l=\mathbb E F_l^2$. Then $\sum_l u_l=3u$ and $B=\sum_l(F_l^2-u_l)$.

Condition on all characters $\chi_{(1+l)s}$ for $s\in V^*$, writing this information as $\mathcal V_l$. The indexing polynomials form a subspace, and every nonzero one has eigenvalue $+1/2$. By the uniqueness of $l$ above, these nonconstant spectra are disjoint across $l$. Define
$$
      r_l=\mathbb E(f\mid\mathcal V_l),\qquad \beta_l=r_l-p,\qquad
      c_l=\mathbb E(f\chi_l\mid\mathcal V_l).
$$
Then $\sum_l\mathbb E\beta_l^2\le w$. Moreover
$$
      |c_l|\le r_l\le1/2,\qquad  F_l=\chi_l(c_l-d_l).              \tag{5}
$$
For the cap take any fixed $t$ with $l(t)=1$. Addition of $tt^{\mathsf T}$ pairs points within each fibre, with at most one hit per pair. For the identity in (5), multiply the characters in the conditioning subspace by $\chi_l$. Apart from $\chi_l$ itself the result consists precisely of the negative planes through $l$, since $l+(1+l)s=Q_{\langle l,s\rangle}$ for $s\notin\langle l\rangle$.

Set $H_B=\mathbb E gB=\sum_l\mathbb E\beta_l F_l^2$. The following estimate keeps the actual density $r_l$ in (5) until after summation:
$$
 \begin{aligned}
 D=\sum_l\mathbb E F_l^4
   &\le \sum_l\mathbb E F_l^2(r_l^2+o(1))\\
   &\le 3p^2 u+2pH_B+w/4+o(1).                                    \tag{6}
 \end{aligned}
$$
Here $F_l^2$ is measurable in $\mathcal V_l$. The first error is uniform by (2),(5) so it multiplies $3u$, even though there are exponentially many lines. The last term uses $F_l^2\le1/4+o(1)$ against $\beta_l^2$. By $ab\le x a^2+b^2/(4x)$ with $x=1/6$,
$$
 (1-p/3) H_B\le p^2 u/2+(37/24)w+o(1).                            \tag{7}
$$
This avoids a bounded representation count for the intersecting pairs, which would be false.

## 5. Closing the scalar inequality

Use (4) and the same elementary inequality with $x=27/125$ to get
$$
                \mathbb E gC\le (54/125)u^2+(125/108)b .
$$
Also $\mathbb E fF=u$, hence by Cauchy
$$
                 u^2/p-pu\le \mathbb E gF^2=H_B+\mathbb E gC.
$$
Pass to a subsequence on which the bounded scalars converge, denoting limits by the same symbols. Suppose $p=\alpha\in[7/25,1/3]$. The coefficient of $w$ in (7) after division is at most $111/64<3\cdot125/216$. Thus (3) and (7) imply
$$
 Au^2-Lu+J\le0,\qquad
 A=1/p-54/125,\quad L=p+\frac{p^2}{2(1-p/3)}+\frac{125}{216},
 \quad J=\frac{125}{216}p(5p-1).
$$
But $A>0$ and $4AJ-L^2>1/2500$ throughout. To see the latter, substitute $7/25$ at the left endpoint. The derivative of $4AJ=(125/54)(1-54p/125)(5p-1)$ exceeds eight on the interval while $0<L<1$ and $0<L'<3/2$. This contradiction proves (1).


## 6. Finite tests

[DATA] [Integer checker](check_quadratic_planes.py) verifies the exact scalar inequalities, with $4AJ-L^2=910079/2106810000$ at the left endpoint. It exhausts the unordered pairs of distinct planes in dimensions two through six. At dimension six the two multiplicities are 1 and 15, with 182280 and 1953 distinct frequencies respectively. On 73 greedy independent family samples in dimensions two through five, it compares the Walsh projections against direct conditioning on $\operatorname{diag} X+Xl$ at all 1,521,856 line-point incidences, and checks (3), (4) and the two spectra of the square. These examples need not be maximizers, so they do not check (2).
