# Completing the two-column law at the positive atom

[JOINT PROOF, provisional hand proof] This uses [arm symmetry §§2–4](../arm-symmetry.md) and [rotated arms §3](rotated-arms.md). Work throughout in the half regime with $N=o(n^3)$ and $K_+^Y=o(1)$. No quadratic count, no symmetry of the row mean law and no exclusion of the positive atom are imposed.

## 1. A conditional probability with the original two marginals

Use one limiting arm kernel $u$ on probability spaces $(X_0,\mu)$ and $(Y_0,\nu)$. Put $v_b(x)=w_x(b)=u(x,b)$, $m(x)=\int w_x\,d\nu$, and write $P$ for the common column value law under $\mu$. Thus $\int t\,dP=0$. Let $w_*$ be the distinguished row of arm symmetry (4), $\beta=P\{1\}$, and $d\lambda(b)=d\nu(b)/(1-w_*(b))$. Then $\lambda$ has mass $1-\beta$. Work on a typical limit with $\mu\{m=1\}=0$. This last *row* condition follows in the joint empirical limit by [arm caps (4)](arm-caps.md), as detailed in §4. It does not impose $\beta=0$.

For $\mu$-almost every $x$ there is a unique probability $J_x$ on $[-1,1]^2$ with both marginals $P$ and restriction on the second coordinate below one given by the pushforward of $\lambda$ under $(w_x,w_*)$. More explicitly, writing $J_x^0$ for this pushforward, we have
$$
     J_x=J_x^0+\left(P-(J_x^0)_1\right)\otimes\delta_1,\qquad
                   \int J_x\,d\mu(x)=P\otimes P .                 \tag{1}
$$
In a lift $(x,b)$ at $d$ the law of $(v_b,v_d)$ under $\mu$ is exactly $J_x$ almost surely.

Indeed in a fixed typical coupling draw a second independent arm. By arm symmetry (3) and (4), the law of $(w_x,w_*)$ under $\nu$ agrees with that of $(v_b,v_d)$ under $(1-v_d)\mu$. Divide by one minus the second coordinate below one. This recovers the full restriction of the latter **unweighted** law to that region. Its missing mass has only one possible second coordinate. The first marginal therefore determines the missing measure uniquely, proving its nonnegativity in (1). The lifted marginal of $x$ is $(1-m)\mu$, equivalent to $\mu$ here. All formulas can be tested using a countable dense family of continuous functions followed by equality of measures. Finally, averaging $J_x^0$ over uniform $x$ gives $P$ times the restriction of $P$ to values below one by the common column law. Averaging the correction gives $P\otimes\beta\delta_1$. This proves (1). A completion of the original coupling on missing rows is not being asserted.

For $(B,C)$ with law $J_x$, and every bounded Borel test $f$, we have
$$
             \mathbb E_x B f(C)=\mathbb E_x C f(B) .              \tag{2}
$$
Here $\mathbb E_x$ is conditional on the fixed $x$. To see this, arm symmetry (10) with $\psi(t)=(f(t)-f(1))/(1-t)$ below one and zero at one gives equality for the factors $1-B$ and $1-C$ by truncation and dominated convergence. Use the two equal marginals. This mixed identity does not require full exchangeability.

## 2. A rowwise absolute bias bound and its remainder

Write
$$
   S=\int |t|dP,\quad H(x)=\int |w_x|d\nu,\quad g(x)=H(x)-S,\qquad
                       A(x)=\mathbb E_x|BC| .
$$
Here $g(x)$ denotes only a signed deviation in this note, not the two-input shadow. From the lifted means and (2),
$$
    \mathbb E_x BC=-m(x),\qquad
    \mathbb E_x B|C|=\mathbb E_x C|B|=-g(x).
$$
Hence
$$
 \begin{split}
   |m|&\le A,\qquad 2|g|\le A-m,\qquad
             |g\pm m|\le A\mp g,\\
   \int A\,d\mu&=S^2,\qquad
   \boxed{\quad\int |m|\,d\mu\le S^2,\quad
          \int|g|\,d\mu\le S^2/2,\quad
          \int |g\pm m|\,d\mu\le S^2.\quad}                       \tag{3}
 \end{split}
$$
Indeed the two same-sign quadrants have nonnegative integrals $(A-m\mp 2g)/4$ for the product of the two absolute values. For the other inequalities use $|B|(|C|\pm C)$ as majorants for the absolute values of $B(|C|\pm C)$ and apply (2). The exact uniform average of $A$ in (1) is essential. The older use of the tilted lift alone gives only $\int(1-m)|m|\le\int H^2$.

Let $\Delta=A-|m|$. We also have
$$
    \int m A\,d\mu=-\int g^2\,d\mu,\qquad
    \int g^2\,d\mu=-\int m\Delta\,d\mu-\int m|m|\,d\mu .           \tag{4}
$$
Indeed in the lift the two labels are independent with law $\nu$. Thus $\int (1-m) A=\int H^2=S^2+\int g^2$. Subtract (1). The signed last term in (4) cancels globally by skew but need not vanish at a fixed base row. Since $|m|\le S$ and $\Delta\ge0$, global averaging bounds the squared deviation by the average of $S(S^2-\int|m|)$, with the appropriate $S$ of each base row.

## 3. Opposite endpoints already suffice for flatness

Put $L=\int t^2dP$. If $\operatorname{ess\,sup} m=L$ then $H=S$ almost surely. This holds even with $\beta>0$. At $L=0$ or $L=1$ the columns have constant absolute value, and the claim follows directly. For $0<L<1$ restrict the lift to $m(x)>L-\epsilon$ and divide out its tilt in $x$ so the row marginal is uniform on this set. By arm symmetry (5), $\|v_b+v_d\|_2^2\le2\epsilon$ there. The two labels separately have the same averaged law $\nu_\epsilon$ with density at most $2/(1-L)$ relative to $\nu$, converging in total variation to $(1+w_*)\nu/(1-L)$ by arm symmetry (13) and the two projections there.

We claim that $\mathbb E|w_*(b)+w_*(d)|\to0$ under these restricted draws. Take the average of $w_y$ on $m(y)<-L+\eta$, with fixed $\eta>0$. This approximates $w_*$ in $L^2(\nu)$ as $\eta\downarrow0$ by arm symmetry (4). The expectation of the sum in absolute value with that average replacing $w_*$ is at most $\sqrt{2\epsilon/\mu\{m<-L+\eta\}}$ by Cauchy. The replacement error is uniform by the marginal density bound. Send $\epsilon$ down first and then $\eta$.

Now use $a(t)=1/(1+|t|)$, even, bounded and Lipschitz. The sum $a(w_*(b))v_b+a(w_*(d))v_d$ has vanishing expected $L^2(\mu)$ norm by the two preceding estimates. Taking expectations gives
$$
             \int v_b\,\frac{1+w_*(b)}{1+|w_*(b)|}\,d\nu(b)=0 .
$$
The measure in this integral is $(1-|w_*|)d\lambda$. By (1)–(2) the value at $x$ is $\mathbb E_x B(1-|C|)=g(x)$, since the factor annihilates the missing atom. This proves the claim without any assertion about the parity of all column tensors.

## 4. Transfer and the first product of the baseline

At finite order choose the maximizing projections and common slow diagonal of rotated arms §3. Include the four row excesses in (3), the row error in (4) after bounding $-m\Delta$ by $S\Delta$, and the scalar moments of $d_i$ for a countable family of continuous upper cutoffs approaching the indicator of one. In any weak limit of the empirical vectors, the cutoffs recover the corresponding moments of $m$ at each support point since $d_i$ converges in $L^1$ along any aligned selection. By arm caps (4) and bounded convergence their limiting mean tends to zero as the cutoffs shrink. Thus for almost every point $\mu\{m=1\}=0$ as required above. For each such point (7) of rotated arms gives the required limiting excesses as the fixed partition size tends to infinity. Bounded convergence and a common diagonal give, up to negligible mean positive excess at the base vertices,
$$
  D_i\le S_i^2,\quad \delta_i\le S_i^2/2,\quad
      \mathbb E_j |H_i(j)-S_i\pm d_i(j)|\le S_i^2 .
                                                                    \tag{5}
$$
Here $D_i=\mathbb E_j|d_i(j)|$ and $\delta_i=\mathbb E_j|H_i(j)-S_i|$. Furthermore on each axis
$$
       \mathbb E_{i,j}(H_i(j)-S_i)^2
            \le\mathbb E_i S_i(S_i^2-D_i)+o(1) .                   \tag{6}
$$
The signed last term of (4) cancels in this step by skew. The same choice of projections may be made along every further subsequence where a contrary bound is being tested.

The first price $A_R(a)$ of [arm baselines (1)](arm-baselines.md) may now be replaced by its minimum with $(S_a+S_a^2)/2$. Indeed for the doubled first product $I_R$, replace $u_a$ by $V_a$ as there. For each of the two fixed signs $\sigma$, take $\sigma R V_a\le (\sigma V_a)_+$ before removing the label-to-symbol incidence $H(b,P_s a)$ by the cut of $H$. This gives
$$
    \sigma I_R\le 2\mathbb E_b(1-F(a,b))H(b,z)
       (H_a(T_b z)+\sigma d_a(T_b z))
$$
in mean excess, using cut convergence for the signed row mean and changing $z$ to $T_b z$ on activation. The constant $S_a$ contributes $S_a/2$ by the cuts. On the positive part of the remainder drop $1-F(a,b)$ and use $b\mapsto T_b z$, followed by the cut of $G$ at fixed $a$. The price is at most
$$
       \mathbb E_i (H_a(i)-S_a+\sigma d_a(i))_+
       \le S_a^2/2+o_{L^1(a)}(1)
$$
by (5) and the negligible signed row mean. Both choices of sign are made before taking the absolute value. The improved cap is a scalar at $a$, so the posterior net argument of arm baselines §2 is unchanged. Combining with its second product gives
$$
    \mathbb E RQ\le .15\left(s+\mathbb E S_i^2\right)
           +\tfrac12 F_s(s-b)+2.738\sqrt{p\theta}+o(1) ,           \tag{7}
$$
where the last vertex average mixes the two axes as in arm baselines §4. This holds under the occupied subcubic hypotheses, without a profile-deviation cost in (7). The lower bound involving $s-b$ still charges a deviation. No arbitrary quarter conclusion in full generality is implied here.


## 5. Retaining the direction and the joint support

There are two further useful upper bounds for the conditional variable $A$. In (2) and the notation of §2,
$$
 g=\mathbb E_x B(1-|C|),\qquad
 |g|\le\min(1-S,S-A).                                               \tag{8}
$$
This follows by majorizing $|B|$ first by one and then using its exact absolute mean. Thus the joint support satisfies $\max(|m|,m+2|g|)\le A\le S-|g|$.

For [joint profiles §1](joint-profiles.md) only a **lower** bound for $B_R$ is needed on the opposite sign branch. Use $\sigma=-1$ on $I_R$ in §4 and stop before using (5). In the notation of [arm baselines (1)](arm-baselines.md) we may use
$$
       -2B_R(a,z)\le (S_a+J_a)/2+C_R(a,z),\qquad
                J_a=\mathbb E_i|H_a(i)-S_a-d_a(i)| .               \tag{9}
$$
The mean of the expression inside the absolute value before taking that absolute value is negligible. Hence its positive part has mean $J_a/2$ up to negligible error. As in §4 the shift by the bounded scalar $(S_a+J_a)/2$ preserves the common finite row nets. We use $J_a$ here for a scalar price, separate from the conditional law in (1). See [arm dual](arm-dual.md) for a use that keeps the row variables jointly.

[DATA] [Integer checks](check_completed_arms.py) on 800 binary vector space models of [arm symmetry §7](../arm-symmetry.md) include 654 with a positive atom, 291 with a nonconstant absolute profile, 9,920 completions, 25,600 lift checks and 1,600 signed half selections. These test formulas on kernels, without asserting host realizability or verifying the cut limit argument.

