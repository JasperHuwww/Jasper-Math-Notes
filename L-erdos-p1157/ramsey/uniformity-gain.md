# The order of the two-colour improvement as block size grows

[PROOF, provisional, high priority independent review] Uses the three-point law of [negative four](negative-four.md) and the transfer of [typical four](typical-four.md). The upper construction on the minimum applies to **every** linear host. For the other direction we use uniform exact designs. We first take order limits at each fixed block size. No simultaneous order threshold as a function of block size is asserted.

## 1. Statement

For a linear $r$-graph $H$, $r\ge3$, let $N>0$ count unordered sets of four different edges spanning at most $4r-5$ points, and let $M_2$ be the minimum monochromatic count over two colours. Put
$$
                     g(H)=1-8M_2/N.
$$
This is the relative improvement over the independent expectation. For absolute constants $c,C>0$,
$$
  \boxed{\quad g(H)\ge c r^{-6}\quad\text{for every such }H,\qquad
          g(H)\le C r^{-6}+o_n(1)\quad
          \text{with high probability for uniform }S(2,r,n).\quad} \tag{1}
$$
In particular the infimum of $g$ over linear $r$-graphs is $\Theta(r^{-6})$. The same order holds for the liminf of the minimum over complete Steiner systems at admissible orders. A uniform exact host at fixed $r$ also has a limiting minimum ratio in probability by the argument in §4. The explicit estimate for small $r$ in [typical minimum](typical-minimum.md) can be much stronger than the absolute constants here.

## 2. Bounded symmetric lifts of a three-point score

We give a finite-dimensional argument to avoid a pointwise loss of order $r^3$ in the denominator of a score. On an alphabet of $b$ equally likely letters let $h$ on independent coordinates have degree at most $d$, meaning it is a sum of functions on sets of at most $d$ coordinates. For $C_b\ge\max(4,\sqrt{3b})$,
$$
         \|h\|_4^2\le C_b^d\|h\|_2^2,\qquad
         \|h\|_2\le C_b^d\|h\|_1 .                               \tag{2}
$$
Indeed expand at the last coordinate as $A+\sum_i B_i\phi_i$ in an orthonormal basis with the $\phi_i$ centred. For fixed preceding coordinates put $L^2=\sum B_i^2$. The centred part has maximum absolute value at most $\sqrt b L$. Its third and fourth absolute moments are at most $\sqrt b L^3$ and $b L^4$. Thus the conditional fourth moment is at most
$$
         A^4+8A^2L^2+3b L^4\le(A^2+C_b L^2)^2.
$$
Take the square root after averaging the preceding coordinates and use the triangle inequality in $L^2$. The coefficients $B_i$ have degree at most $d-1$, giving the first estimate by induction on the number of coordinates, with constants immediate at degree zero. Interpolation $\|h\|_2^3\le\|h\|_1\|h\|_4^2$ proves the second.

Let $F$ be any symmetric score of modulus at most one on three labels with zero one-point projections. Write $P$ for the pair projection and $W=F-\sum P$ for the fully centred part. On $r$ coordinates consider
$$
              H_0=\sum_{i<j}P(i,j)+\sum_{i<j<k}W(i,j,k).
$$
All summands are orthogonal and $\|H_0\|_2^2\le\binom r2+\binom r3\le r^3$. For every degree-at-most-three $h$, (2) gives
$$
            |\mathbb E H_0 h|\le r^{3/2} C_b^3 \|h\|_1.
$$
Extend this functional on that subspace to the full $L^1$ space at the same norm, by finite-dimensional Hahn–Banach. Its representing function divided by $r^{3/2}C_b^3$ is bounded by one. Average it over all coordinate permutations to obtain a symmetric $f$. Since $H_0$ is symmetric, the agreement against all those tests persists. In particular its projection onto any three coordinates is precisely
$$
                         \frac{F}{r^{3/2}C_b^3}.                  \tag{3}
$$
All projections here average the other independent inputs. This is a bounded existence argument, without an algorithmic efficiency assertion.

Use $F=K/20$ of negative four §§2–3, on $b=4\cdot3\cdot4\cdot2=96$ letters. Take $C_b=17$. Colour edges independently given the vertex labels with probabilities $(1\pm f)/2$. Every four-edge target has at most three nonprivate points per edge. Average the private points and use (3), including its further projections. All pair products have mean zero. The fourth term is at most $-1/(32000\cdot17^{12}r^6)$ by negative four. This proves the first assertion in (1). The same proof with paired colours gives the factor $2\lfloor k/2\rfloor/k$ for a fixed palette in [negative four (1)](negative-four.md). Its core averaging also still works.

## 3. Counts in a full design

Let $l=r-2$ and $J=n(n-1)(n-r)$. The number of sails is $lJ/6$ by choosing a block, three of its points and an external centre. The three spokes are the unique blocks from the centre to the chosen points. They meet the transversal in exactly one point each, are different from one another and meet each other only at the centre.

With $P_6$ the number of expanded Pasches, the number of split Pasches is
$$
                           l^2J/4-6P_6.                           \tag{4}
$$
Indeed count a pivot, two unordered incident blocks, two further points on each, and a bijection between the chosen pairs. There are $2n\binom{(n-1)/(r-1)}2\binom{r-1}2^2=l^2J/4$ choices. Each paired connection has its unique block. They are distinct and meet each of the two arms only at their prescribed points. They either are disjoint, or meet at one new point. A split is seen once and an expanded Pasch six times. The linear shape classification of negative four §1 is exhaustive. Thus for a typical design $P_6=o(n^3)$ by [typical four §1](typical-four.md) at full density. The asymptotic proportions of splits and sails are $3l/(3l+2)$ and $2/(3l+2)$.

## 4. The finite optimization for the typical minimum

Use symmetric $[-1,1]$ scores $f$ of **$r$** independent labels on finite probability spaces. Write $h$ for their projection on three slots and let $m_B(h),m_S(h)$ be the two-colour probabilities on the triple split and sail with probabilities $(1\pm h)/2$. Then in probability
$$
      8M_2/N\ \longrightarrow\
          \inf_f\ \frac{8(3l\,m_B(h)+2m_S(h))}{3l+2}.             \tag{5}
$$
The colour transfer of typical four §2 applies also to the expanded sails. A pinned transversal leaves the centre free and a pair sum on each spoke. A pinned spoke allows a choice of a second tip, a pair sum for the transversal, bounded choices of named points within that block and pair sums for the remaining spokes. Pinning two spokes fixes two tips, and one spoke with the transversal fixes the centre and all the tips up to bounded choices. Thus every pin estimate holds, including extra pins.

For the resulting fractional colouring read its difference as a symmetric score on ordered $r$-tuples of vertices, extended by zero on repetitions. In either unlabelled pattern the normalized product count divided by the uncoloured product count is its monochromatic probability on independent vertex labels up to $O_r(1/n)$. Indeed all injective assignments of the $4r-5$ pattern vertices have the same reference block weight to the fourth power, and the same multiplicity cancels on division. Repeated vertices have probability $O_r(1/n)$ under independent sampling. Averaging the private labels leaves exactly the stated $h$, or the appropriate further projection of $h$. The two uncoloured counts have the leading terms of §3 by the same transfer. This proves the lower limit in (5), using (4) for the negligible Pasch cost. For the upper limit assign independent labels and draw colours conditionally according to any fixed such score. Expectation gives the reverse inequality as in typical minimum §2.

## 5. Symmetric projections and the split term

Use uniform or general finite probability spaces in (5), with all integral operators normalized to that law. Put
$$
 P(x,y)=\mathbb E_z h(x,y,z),\quad u(x)=\mathbb E_y P(x,y),\quad
 m=\mathbb E u,\quad A=\mathbb E u^2,\quad B=\mathbb E_{x,y}P(x,y)^2,\quad
 T=\operatorname{tr}(P^4),\quad \rho=\|P\|_{\rm op}.
$$
Write $b_j$ for the squared norm of the fully centred projection of $f$ onto a fixed set of $j$ positions. Equivalently subtract all lower-order projections recursively, so the resulting component has mean zero in each argument. The components on different index sets are orthogonal by averaging a variable in their symmetric difference. Symmetry gives $b_j\le1/\binom rj$, and
$$
          B\le 2A+b_2,\qquad
          V=\mathbb E_x\|h(x,\cdot,\cdot)-P\|_2^2
                      =b_1+2b_2+b_3\le A+2b_2+b_3 .              \tag{6}
$$
Let $Q$ be the signed split product and $R$ the signed sail product. As in typical minimum §4, with $D_x=h(x,\cdot,\cdot)-P$,
$$
                        Q=T+\mathbb E_x\operatorname{tr}(D_xP D_xP).
$$
Let $J_0$ be the projection onto constants and $P_0=(I-J_0)P(I-J_0)$. We have $\|P-P_0\|_{\rm op}\le\|P-P_0\|_2\le\sqrt{2A}$, where $\|\cdot\|_2$ on kernels is the Hilbert–Schmidt norm. Replacing both copies of $P$ by $P_0$ costs at most $2\sqrt{2A}\rho V$ by telescoping and Hilbert–Schmidt Cauchy. Between centred projections only the fully centred three-variable term of $D_x$ remains, with squared norm $b_3$ after averaging $x$. Therefore
$$
  Q\ge T-\rho^2 b_3-2\sqrt{2A}\rho V
      \ge T-4A-\sqrt T\,W_0,\qquad
                 W_0=b_3+2(2b_2+b_3)^2 .
$$
Here $2\sqrt{2A}\rho V\le2A+\rho^2 V^2$, $V^2\le2A+2(2b_2+b_3)^2$, and $\rho^2\le\min(1,\sqrt T)$. In particular
$$
                       Q+5A\ge T/2+A-W_0^2/2 .                  \tag{7}
$$
The fourth power of the operator supplies the positive term needed to absorb the sail error.

## 6. The sail and the common lower bound

Write $V_x(a)=P(x,a)-u(x)$, so $\|V_x\|_2^2\le1/(r-1)$ pointwise. Indeed for fixed $x$, $f(x,\cdot)$ is bounded by one and symmetric in the remaining $r-1$ inputs. Its $r-1$ first-order projections all have the stated squared norm. We have
$$
             R=\mathbb E_{x,a,b,c}h(a,b,c)P(x,a)P(x,b)P(x,c).
$$
The term with three factors $V_x$ pairs only with the fully centred part of $h$. Its absolute value is at most $\sqrt{b_3 T/(r-1)}$. To verify this, the squared norm of $\mathbb E_x V_x^{\otimes3}$ is the mean cube of the Gram kernel $C(x,y)=\langle V_x,V_y\rangle$. Its entries have modulus at most $1/(r-1)$ and its mean square is at most $T$ because $0\le C=P(I-J_0)P\le P^2$ in positive semidefinite order. The latter implies $\operatorname{tr}(C^2)\le\operatorname{tr}(P^4)$ by eigenvalue monotonicity.

The three terms with one $u(x)$ have total absolute value at most $3\sqrt A\,\rho/(r-1)$ by the quadratic form of $P$ on $V_x$. Those with two or three $u(x)$ together cost at most $4A$ by boundedness, using $\|V_x\|_2\le1$ for the remaining factor. Hence
$$
              |R|\le\sqrt{b_3 T/(r-1)}
                         +3\sqrt A\,\rho/(r-1)+4A.               \tag{8}
$$

Expanding the two colours in (5), the correction to the independent numerator $3l+2$ equals
$$
                     3l(5A+m^2+Q)+2(6A+R).
$$
Apply (7)–(8). The lower bound is
$$
 \tfrac32 lT+(3l+4)A-\tfrac32 lW_0^2
     -2\sqrt{b_3T/(r-1)}-6\sqrt A\,\rho/(r-1).
$$
Use the $T$ term and $3lA$ separately by completing squares, with $\rho^2\le B\le2A+b_2$. The residual $4A-6A/(l(r-1)^2)$ is nonnegative. This proves the lower bound on the ratio in (5) of
$$
       1-\frac{\tfrac32 l W_0^2+2b_3/(3l(r-1))+3b_2/(l(r-1)^2)}{3l+2}
                              \ \ge\ 1-O(r^{-6}).                 \tag{9}
$$
For the infimum use $b_j\le1/\binom rj$ in the numerator uniformly in the field. This proves (1).

The $O(r^{-6})$ in (9) is uniform for the finite variational problem. The $o_n(1)$ in the host transfer can depend on $r$. The result controls how close an extremal minimum can be to the independent benchmark. It gives no lower bound for the minimum of an arbitrary input host.
