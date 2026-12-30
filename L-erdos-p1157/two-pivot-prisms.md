# Counting a prism triangle from its two sides

[PROOF, provisional hand proof] The following uses [marked moves §§1–4](marked-moves.md) and [switch mass §§1,5,8](switch-mass.md). The input is grid scarcity on a mark, and the moment to be bounded may count all triangles of an ambient table. Its only requirement on the mark beyond grid scarcity in the ambient version is a one-sided rectangle bound in one projection.

## 1. Statement

Let $T$ be an arbitrary order-$m$ partial Latin table with parts $X,Y,Z$. Use the normalized prism count
$$
          P(T)=m^{-4}\sum_{x,y,b}m_T(x,y,b)^2 .
$$
Here $m_T(x,y,b)$ counts the representations
$$
            (x,t,a),\quad(r,y,a),\quad(r,t,b)                    \tag{1}
$$
by three cells of $T$, allowing repetitions. Suppose $T$ itself has $o(m^4)$ grids. Alternatively suppose a mark $E\subseteq T$ has $o(m^4)$ grids and **one** of its pair shadows, say $XZ$, has density at least $1/2$ in the one-sided cut sense
$$
              |E_{XZ}\cap(I\times J)|\ge |I||J|/2-o(m^2)
                  \qquad(I\subseteq X,\ J\subseteq Z) .           \tag{2}
$$
The error must be uniform. In either case
$$
                   P(T)\le\frac{2493}{7696}+o(1)<0.324.           \tag{3}
$$
The constant is a convenient rational upper bound. No sharpness is claimed.

In particular for each fixed $\xi>0$, if $P(T)\ge2493/7696+\xi$, then there exist $\epsilon,c>0$ depending only on $\xi$ such that **every** $E\subseteq T$ of size at least $(1/2-\epsilon)m^2$ satisfies
$$
                \min\{C_X(E),C_Y(E),C_Z(E)\}\ge c m^3            \tag{4}
$$
at all sufficiently large orders, where $C_i$ counts nontrivial ordered matched rectangles in the projection with label part $i$. To see this, take a contrary sequence with errors tending to zero. Pass to one failing direction, say $Y$. By [half cap §1](half-cap.md), $E_{XZ}$ has rectangle upper bound $1/2$, and the global lower bound gives (2) by testing the three other rectangles of the same partitions. By [grid crosses §§1–3](ramsey/grid-crosses.md), $E$ has $o(m^4)$ grids. This contradicts (3). No estimate on either other shadow is needed. A similar argument with (11)–(12) of switch mass shows that $\mu_Z(T)\ge61/200+\xi$ suffices for (4) with the minimum over $X,Y$ only.

## 2. A common list of triangles

Use the two switch matrices with letter parts $Z$ and $X$. For each one take the signed matching parts and the residual classes given by marked moves. In the first case of §1 mark the whole table, so both residual classes are empty, even when the table has holes. Write $s_i$ for the mean **square** of the signed part imbalance in direction $i$ (this is $s_2$ in switch mass). Interchange $Z,X$ if necessary to have $s_Z\ge s_X$. Condition (2) is unchanged.

At every internal vertex $a$ or $r$ in (1), the corresponding two cells of the triangle are arms in that matching. Keep (1) when at **each** of these two vertices the arms have opposite signs or are both residual. Let $m'$ be the resulting counts. Then
$$
               P(T)=m^{-4}\sum_{x,y,b}m'(x,y,b)^2+o(1).          \tag{5}
$$
Indeed, in direction $Z$ a pair of representations at the same tip is a two-step path starting at a cell of letter $b$, passing through $(x,y)$, ending at another cell of letter $b$. The two moves test the $a$-arms of the two triangles. By switch mass §1 the normalized cost of dropping pairs with either move disallowed is $o(1)$. The same argument applies independently in direction $X$ on replacing $(x,y)$ by $(y,b)$ and using the other two arms. The two counts refer to the **same ordered pairs of representations**, so a union bound suffices.

Put $C(x,y)=m^{-1}\sum_b m'(x,y,b)$. At these outer coordinates the choice of $a$ determines all the other vertices, so $0\le C\le1$. With $D_Z$ as in switch mass (3), and $A=(1-F_Z)/2$ in its sign notation, we have
$$
          P(T)\le\mathbb E C^2+o(1),\qquad C\le D_Z,\qquad
          \mathbb E(C-A)_+=o(1).                                 \tag{6}
$$
The first bound just drops the requirement of equal labels $b$ at fixed $x,y$. The last bound is automatic with no residual class, and otherwise uses (2) in switch mass (12). We will use
$$
                \mathbb E A=(1-s_Z)/2,\qquad
                \mathbb E A^2\le7/20-3s_Z/10                     \tag{7}
$$
by the finite inequality (8) there.

## 3. The second count uses the inner pair

Count the **same retained representations** by fixing $(r,t)$ and summing over $a$. They are again specified by these three variables. The $Z$ test is the same at the two crossed positions $(r,t)$ and $(x,y)$, so the normalized count at the inner pair is at most $D_Z(r,t)$. Now the $X$ test bounds it also by the proportion $k(r,t)$ of arms at row $r$ allowed to pair with the actual cell $(r,t,b)$, with $k=0$ at holes. This uses injectivity of $a\mapsto(r,y,a)$, with no bound on $b$ needed. Thus
$$
             \mathbb E C\le\mathbb E\min(A,k)+o(1).               \tag{8}
$$
Only the mean has changed to the inner parametrization. There is no assertion that $C(r,t)$ itself obeys this second pointwise cap.

Let $\sigma_r$ be the signed imbalance in the $X$ matching divided by $m$. Let $p_r$ be the proportion of signed arms there. On a signed arm of sign $f$ the value of $k$ is $(p_r-f\sigma_r)/2$. The total residual proportion at $r$ is at most $1/2$ in mean positive excess by (2), and zero if $E=T$. Since the signed arms with $f\sigma_r<0$ have proportion at most $(1-|\sigma_r|)/2$, we obtain
$$
  \mathbb E(k-1/2)_+
        \le \mathbb E_r\frac{|\sigma_r|-\sigma_r^2}{4}+o(1)
        \le\frac{\sqrt{s_X}-s_X}{4}+o(1).
$$
Hence (8) gives
$$
         \mathbb E C\le\mathbb E\min(A,1/2)
                        +(\sqrt{s_X}-s_X)/4+o(1).                \tag{9}
$$

## 4. Scalar calculation

Let $\lambda=14/37$. Pointwise $C^2\le\lambda C+A(A-\lambda)_+$ up to an error at most $2(C-A)_+$. For $0\le v\le1$,
$$
      \lambda\min(v,1/2)+v(v-\lambda)_+
               \le (25v^2+4v+1)/37 .
$$
The differences multiplied by $37$ on $[0,\lambda],[\lambda,1/2],[1/2,1]$ are respectively $(5v-1)^2$, $(1-2v)(6v+1)$ and $6(2v-1)(1-v)$. Combining (6)–(9),
$$
 P(T)\le \frac{47/4-(19/2)s_Z+(7/2)(\sqrt{s_X}-s_X)}{37}+o(1)
        \le \frac{47/4+(7/2)\sqrt{s_X}-13s_X}{37}+o(1).
$$
Complete the square at $\sqrt{s_X}=7/52$ to get (3). The argument allows arbitrary dependencies between the two systems of signs and uses no simultaneous diagonalization.

[DATA] [Finite checker](code/check_codex_two_pivot_prisms.py) compared both parametrizations on 100,074 triangles in 540 boards including 236 interchanges of the chosen axes. It checked the common-list union loss, both pointwise degree majorants, the one-sided cut errors, and 3,701 rational evaluations of the final polynomials. Of the 540 boards, 524 have positive restriction loss. The checker retains that loss at finite order. Its vanishing in (5) depends on the removal argument.
