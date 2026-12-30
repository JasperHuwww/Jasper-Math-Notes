# Testing an agreement by the sign of a cell correlation

[JOINT PROOF, provisional hand proof for audit] In the subcubic half setting with $K_+^Y=o(1)$ the mean absolute input bias satisfies
$$
     \boxed{\qquad D\le .1962+1.991\epsilon+o(1).\qquad}             \tag{1}
$$
This holds separately on each orientation using its own excess $\epsilon=\mathbb E q_X-1/3$ or $\mathbb E q_Z-1/3$. It also holds for their equal mixture with $\epsilon=\mathbb E Q-1/3$. It strengthens the global $.2+2.4\epsilon$ of [cell signs (3)](cell-signs.md). The new test uses an arbitrary end-cell mark from [end cells (5)](end-cells.md). The result is a global mean bound, not a row-by-row replacement in posterior estimates.

## 1. A second test of the correlation

Use the notation of cell signs §§1–2. At input $j$ and independent uniform $i$ write $d=d_j(i)$ for the clipped skew bias. Write $T_j(i)$ for its sign with opposite choices at off-diagonal ties. Use zero on the diagonal. Set
$$
 u_e(i)=f(i,y)g(i,P_yj),\quad e=(j,y,P_yj),\qquad
 b_e=\mathbb E_i T_j(i)u_e(i),\quad
 v_j(i)=\mathbb E_{e\mid j}\operatorname{sgn}(b_e)u_e(i)
$$
using a uniform actual cell at $j$, either fixed sign at ties and zero averages on empty fibres. Use uniform $j$ for the outside expectation. Put
$$
 D_j=\mathbb E_i |d_j(i)|,\quad D=\mathbb E_j D_j,\quad
 x=\mathbb E_{j,i} d_j(i)^2,\quad
 l_j=\mathbb E_{e\mid j}|b_e|,\quad l=\mathbb E_j l_j .
$$
We claim
$$
 \boxed{\quad l^2\le D+o(1),\qquad
        l\le 1/3+\epsilon+\sqrt{(x-D^2)(D-l^2)}+o(1).\quad}          \tag{2}
$$
Negligible negative arguments of square roots are clipped. Indeed
$\mathbb E_{j,i}v_j(i)^2\le D+o(1)$ by expanding on two independent columns at a row and paying the absolute Gram entry. Its mean is $D+o(1)$ by [angle Gram (5)](angle-gram.md) and skew after averaging, as in cell signs §2. Here the occupied sign suffices. Also $\mathbb E_{j,i}T_j(i)v_j(i)=l$, so the first inequality follows by Cauchy.

Use the last inequality of end cells (5) twice, marking respectively $b_e\ge0$ and $b_e<0$, with positive tie convention throughout. The two left sides sum to $\mathbb E q_X$. The sum of the two absolute signed means on the right dominates $|v_j(i)|$ by the triangle inequality, up to negligible degree errors. Thus
$$
      1/3+\epsilon\ \ge\ \mathbb E(1+d)|v_j(i)|-o(1)
      \ \ge\ l+\mathbb E |d|v_j(i)-o(1).
$$
The mean of $v$ is negligible by the mean absolute column means in [arm symmetry §1](../arm-symmetry.md). Moreover $\mathbb E (|d|-D)T=0$ by skew. Consequently the last expectation differs by $o(1)$ from
$$
                    \mathbb E (|d|-D)(v-lT).
$$
The second factor has squared norm at most $D-l^2+o(1)$. Cauchy gives (2). Dropping the tilt $1+d$ before making the sign test would lose the correction just estimated.

## 2. Passing from the cell square to a linear price

Let $\epsilon_j$ be the vertex excess of [vertex signs §2](vertex-signs.md). Put $q_j=6D_j-1$ and $M=.4932$. From [cell signs (2)](cell-signs.md) on $T$ we get
$$
          (q_j)_+\le \sqrt{(q_j)_+}\,l_j+6\epsilon_j
$$
in mean positive excess. In detail the cell test is $q_j\le b_e^2+6\epsilon_e$ after dropping a nonpositive term. When $|b_e|\le\sqrt{(q_j)_+}$ replace its square by $\sqrt{(q_j)_+}|b_e|$. Otherwise the product itself suffices. Average at $j$ with the original cell law. From [Gini signs (4)](gini-signs.md) we also have
$$
                q_j\le .2432+(128/13)\epsilon_j
                          \le M^2+(128/13)\epsilon_j.
$$
Now $q_j\le M l_j+6\epsilon_j$ if $q_j\le M^2$. If $q_j>M^2$ and $l_j\ge M$, use the second bound directly. If $q_j>M^2$ and $l_j<M$, the extra cost $(\sqrt{q_j}-M)l_j$ is at most $(q_j-M^2)/2$. The conclusions tolerate the integrated positive-part errors by including those errors on the right throughout. Hence
$$
              6D-1\le M l+(6+64/13)\epsilon+o(1).                  \tag{3}
$$

## 3. Exact scalar combination

The global moment estimate of [Gini signs §3](gini-signs.md) is $.87x\le .04218+4\epsilon/3+o(1)$. Use $t=2.6$, $D_0=.19625$, $l_0=.36$. In (2) bound the root by
$t(x-D^2)/2+(D-l^2)/(2t)$ and take the two quadratic tangents. This yields
$$
     (1+l_0/t)l\le A+BD+E\epsilon+o(1),\quad
 \begin{cases}
 A=1/3+t(.0485+D_0^2)/2+l_0^2/(2t),\\
 B=1/(2t)-tD_0,\\
 E=1+2t/(3\cdot .87).
 \end{cases}
$$
Writing $m=M/(1+l_0/t)$ we get
$$
 (6-mB)D\le 1+mA+(6+64/13+mE)\epsilon+o(1).
$$
The two ratios on division by the positive coefficient are below $.196198$ and $1.990865$, proving (1). The coefficient multiplying the monochrome excess exceeds one. Any transfer to a weighted score estimate must include the cost of this excess.

[DATA] [Checks](check_column_sign_budget.py) give the rational upper ratios $285156255553/1453416302400$ and $681793972000/342461216253$. The script also tests 12,801 linear prices and 500 centered products. It does not construct an extremal host or verify the asymptotic agreement inputs.
