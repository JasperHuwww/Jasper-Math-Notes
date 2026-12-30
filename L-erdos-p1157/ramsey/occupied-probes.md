# Negative conditional means at actual probes

[JOINT PROOF, provisional] This concerns the unmarked triangle law of [hidden centres §2](hidden-centres.md) and a one-sided consequence after arbitrary suppression. A simultaneous diamond cut and a Gram estimate give a small total negative part on occupied probes. The Gram estimate uses the occupied sign.

## 1. Statement

Use the half regime, $N=o(n^3)$ and $K_+=o(1)$ at output $Y$. Let $\tau=((a,s,t),(r,b,t),(r,s,c))$ be uniform on all triangles with the three outer holes. Given a fresh symbol $z$ put $\chi=H(b,z)$, $p=T_b z$ on activation, and
$$
 L=g(a,z),\qquad Y=2\chi g(p,c),\qquad
 X_\tau(p)=
   \begin{cases}
     f(p,s),&g(p,t)=+1,\\
     h(s,z),&g(p,t)=-1.
   \end{cases}
$$
Inactive terms are zero. Define
$$
      B(a,z)=\mathbb E[2\chi X_\tau(p)\mid a,z],\qquad
      y(a,z)=\mathbb E[Y\mid a,z].
$$
Take empty rows to give zero. On the right these are full-list conditionals at the displayed outer row with the independent probe fixed. On the left of the following bound use **uniform actual cells** $e=(a,d,z)$, thus $L=+1$.
$$
 \boxed{\quad
   \mathbb E_e[-y(a,z)]_+\ \le\ \mathbb E_e[-B(a,z)]_++o(1)
      \ \le\ (\sqrt2-1)/8+o(1)<.05178+o(1).
 \quad}                                                         \tag{1}
$$
The first inequality uses [centre split (3)](../centre-split.md) with the angle at $b$. It gives $LY\ge2\chi X_\tau(p)$ outside an integrated $o(1)$ error. Conditioning on the fresh pair being occupied costs a bounded factor. The uniform row replacement is valid by [hidden centres §2](hidden-centres.md). In particular the fresh pair is retained according to $G(a,z)$, independently of the triangle given $a$.

The sharper upper bound in (1) is $(F(e_X)+F(e_Z))/2+o(1)$, where $e_X,e_Z$ are the global mean squares of the two input biases of [diamond transfer §4](diamond-transfer.md) and
$$
           F(q)=\tfrac12\big(\min(q^{3/4},\sqrt{q/2})-q\big).
                                                                    \tag{2}
$$

## 2. Turning the occupied probe into a Gram row

On an actual cell $e=(a,d,z)$ define
$$
 u_e(x)=f(x,d)g(x,z),\quad u'_e(t)=h(d,t)g(a,t),\quad
 m_a(x)=\tfrac2n\sum_{e:e_X=a}u_e(x),\quad
 m'_z(t)=\tfrac2n\sum_{e:e_Z=z}u'_e(t).
$$
Here a subscript on an individual cell denotes its coordinate. Put $b_X(e)=\langle u_e,m_a\rangle$ and $b_Z(e)=\langle u'_e,m'_z\rangle$ with the uniform inner products. We claim in actual-cell mean absolute error
$$
                B(a,z)=\tfrac12(b_X(e)+b_Z(e))+o_{L^1(e)}(1).
                                                                    \tag{3}
$$
Use the signed formula $B=-(J_Xm+J_Zm')/2+o_{L^1}(1)$ of [hidden centres (4)](hidden-centres.md), which can be restricted to actual probes. The first operator contributes
$$
 -2\mathbb E_b H(b,z)f(a,b)m_a(T_b z)
     =2\mathbb E_x G(x,z)f(x,d)m_a(x)+o_{L^1(e)}(1).
$$
Indeed use the flip at $z$ for the cell $e$ and the cell $(x,b,z)$, then change variables. The $1$ term of $2G=1+g$ costs $o(1)$ in mean by the cut of $f$ for fixed $a$, averaged over $d$, since $a,d$ recover $z$. The signed term is precisely $b_X(e)$. The dependence of $d$ on the fresh symbol precludes simply replacing $G(x,z)$ by $1/2$. For the other operator use the flip at $a$ between $(a,M_t a,t)$ and $(a,d,z)$ to obtain $2\mathbb E_t G(a,t)h(d,t)m'_z(t)$. At fixed $z$ the cut of $h$ removes the linear term in mean over $d$, leaving $b_Z(e)$. This proves (3).

## 3. A finite Gram bound

Use any probability mixture of finite probability spaces. On each space let $C$ be a positive semidefinite kernel and $b=C\mathbf1$, applying the kernel using the probability weights. Write $\mu=\mathbb E C$, $J=\mathbb E C^2$, $D=\mathbb E |C|$ where the two indices are independent **within** a sampled space and each moment includes the mixture. Then
$$
        \mathbb E[-b]_+\le
          \tfrac12\left(\sqrt{\mu\min(D,\sqrt J)}-\mu\right).
                                                                    \tag{4}
$$
Indeed take $s=\operatorname{sign}(b)$, breaking ties arbitrarily. Cauchy in the positive semidefinite form averaged over the mixture gives
$$
    (\mathbb E|b|)^2
    =(\mathbb E\langle s,C\mathbf1\rangle)^2
    \le\mu\,\mathbb E\langle s,Cs\rangle
    \le\mu D\le\mu\sqrt J .
$$
Use $2[-b]_+=|b|-b$ and $\mathbb E b=\mu$. In particular when $J=\mu$ the bound $\tfrac12(\mu^{3/4}-\mu)$ peaks at $27/512$. Adding $D\le1/2$ gives (2). It increases up to $q=1/4$ and decreases thereafter, with maximum $(\sqrt2-1)/8$.

Apply this to a uniform row $a$, uniform cells there, and $C(e,e')=\langle u_e,u_{e'}\rangle$. Empty matchings may be filled with a single zero vector. Replacing the uniform row followed by a uniform cell by the uniform cell law, and replacing the exact conditional column average by $m_a$, costs $o(1)$ in bounded moments by degree concentration. Thus $\mu=e_X+o(1)$. By [angle Gram (5)–(6)](angle-gram.md), $J=e_X+o(1)$ and $D=\mathbb E_{a,x}|m_a(x)|+o(1)$. Indeed apply (5) to the functions $t^2$ and $|t|$, using skew to cancel the odd terms after averaging the row. The transitive test of angle Gram (3) uses only $K_+=o(1)$ as detailed in [signed erasures §6](signed-erasures.md). By [diamond transfer (7)](diamond-transfer.md), $D\le1/2+o(1)$. This proves the claimed bound for $b_X$. Interchange rows and symbols for $b_Z$, then use convexity of the negative part in (3).

The constant is sharp for (4) subject to just $J=\mu$ and $D\le1/2$. Take $C(i,j)=r_i r_j/2$ with signs of mean $1/\sqrt2$. Then $\mu=J=1/4$ and $D=1/2$. This supplies no example of an actual half-regime host.

## 4. Arbitrary suppression and a remaining cost

Take $0\le w_\tau\le1$ and write $y_w=\mathbb E[w_\tau Y\mid a,z]$ with the original denominator. Put $p=\mathbb E w_\tau$, $S=\mathbb E w_\tau Q_\tau$. Then
$$
 \begin{split}
 \mathbb E_e y_w &= S+o(1),\\
 \mathbb E_e[-y_w]_+
   &\le(\sqrt2-1)/8+
         \tfrac12\mathbb E_\tau(1-w_\tau)(1+Q_\tau)+o(1)
     \le(\sqrt2-1)/8+1-p+o(1).                                  \tag{5}
 \end{split}
$$
Indeed the change to the actual probe law weights the fresh pair by $1+L$ up to vanishing integrated errors. The fresh means of $Y$, $2\chi L$ and $2\chi-1$ are all negligible in triangle mean absolute error. The first two use the cut of $g$ on the sets $A_b,B_b$ with the two pair loads $(b,c),(a,b)$ of order $O(1/n^2)$, and the last uses degree concentration. Since $\mathbb E_z LY=Q_\tau$, the first claim follows. For the second, deletion costs at most $(1-w_\tau)[Y]_+$, with $[Y]_+=\chi+Y/2$. Its fresh mean after weighting by $1+L$ is $(1+Q_\tau)/2$ up to the stated errors. The last bound uses $Q_\tau\le1+o(1)$ in mean positive excess.

Consequently any bounded test $0\le W(a,z)\le T$ costs at most $T$ times the second bound of (5) in an upper estimate of $-\mathbb E_e W y_w$. A posterior tilt onto the occupied branch with likelihood ratio $(1-\nu)/(1+\nu)$ need not have this cap. The present bound alone does not control that unbounded weight. In addition, the law of the probe after conditioning on a surviving message can change. One cannot apply (1) to that law at the same constant without a further argument. Neither the unconditional quarter-deletion exponent nor the strict half gap is proved here.


## 5. Checks

[DATA] [Finite tests](check_occupied_probes.py), seed 1157423, checked 500 mixtures of 1,781 Gram matrices, including 417 mixtures with a negative row mean. On 130 partial Latin boards they retained the two error terms in each of 16,200 probe conversions. Flip errors were nonzero 16,126 times and the linear contribution 15,410 times. There were 147 negative Gram row means and 3,003 checks of the suppressed weight calculation. These tests do not check the limiting angle Gram or diamond identities.

[CONTINUATION] [Asymmetric shifts](asymmetric-shifts.md) caps only the part charged here, using two activation tests and a different per-column shift for the residual.

