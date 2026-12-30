# Relative counting with distinct internal matchings along one base letter

[PROOF, provisional] The same-letter case of [extension counting §6](extension-counting.md) already follows by intersection sampling. The point here is that even the two internal tables used to match the antidiagonal may be different, with incompatible output coordinates.

**Applications.** See [letter profiles](letter-profiles.md), [matching profiles](matching-profiles.md) and [column actions](column-actions.md) for deterministic assignments. [Partial profiles §4](partial-profiles.md) details the changes to the proof on partial bases.

## 1. Hypotheses

Use [relative row counting](relative-row-counting.md) with one change. At the base cell of symbol $s$ and column $j$ use an arbitrary Latin table $L_{sj}$, writing $K_t^{sj}$ for its internal row-to-column matching for symbol $t$. Thus for independent uniform $s,t,i,I,x,X$ we put
$$
           J=H_s i,\quad j=H_s I,\quad
           Y=K_t^{sJ}x,\quad y=K_t^{sj}X .
$$
Assume the following on a sequence with $m\to\infty$.

1. For each fixed density the $L_{sj}$ have a common positive lower bound for the normalized count of boxes in any subset of at least that density, including repetitions, with $o(m^2)$ exceptions.
2. Uniformly in the internal row $x$, the following quantity is $o(1)$ for real unit-bounded tests $u,v$ with $\mathbb E u=0$,
$$
      \mathbb E_{s,t}
       \left|\mathbb E_j u(H_s^{-1}j)\,v(j,K_t^{sj}x)\right| .       \tag{1}
$$
3. The relative diagonal estimate holds in this box law. Along every subsequence of unit-bounded inputs with $\Delta(f)\to0$ as defined in [relative row counting (2)](relative-row-counting.md), the mean of $f_1g_2h_3k_4$ tends to zero.

Then every subset of fixed positive density has $\Omega((mr)^3)$ ordered boxes. If the base has $o(m^3)$ coincident-diagonal boxes the conclusion holds on exactly seven vertices. There is no growth restriction on the internal order in this deterministic statement.

## 2. The two factors

Use §§2–3 of relative row counting up to the definition of $W$. Their balanced partitions, the masks $D(x,y;j)$ and $G(i,x,j,y)=1_C F D$, and the replacement error $3\zeta d^2$ apply without change. In particular $C$ has relative size $d=1/M+o(1)$ at each internal row, uniformly, with $M$ bounded, and $b=\kappa/2$, $\sigma_0=b/2$ for the original density threshold $\kappa$. For fixed $s,t,x$ define
$$
 \begin{split}
   z_j&=K_t^{sj}x,\qquad d_X(j)=D(X,z_j;j),\\
   W(j)&=d^{-1} G(H_s^{-1}j,x,j,z_j),\\
   P_{st}(x,X)&=\mathbb E_j W(j)d_X(j).
 \end{split}                                                       \tag{2}
$$
The vector $z$ and all the functions on $j$ may change with $s,t,x$. As in the previous argument,
$$
 \text{marked count}/(mr)^3
 \ \ge\ d^2\sigma_0^2\,\mathbb E_{s,t,x,X} P_{st}(x,X)P_{st}(X,x)
                -3\zeta d^2 .                                     \tag{3}
$$
Both factors are at most $1+o(1)$ by balancedness. The two base columns are independent even though the internal columns are now functions of their respective base columns.

## 3. Restoring unit bounds at the matched coordinates

For any fixed $\tau>0$ there is a function $A_{stx}(j)$ between zero and $d_x(j)$ with
$$
  \mathbb E_{s,t,x}
   \left(\left|\mathbb E_j(W-A_{stx})\right|
     +\mathbb E_X\left|\mathbb E_j(W-A_{stx})d_X\right|\right)
   \le\tau+o(1).                                                   \tag{4}
$$
The usual column partition at fixed internal column is not applicable because $z_j$ need not be constant. We give the separation argument.

At fixed $s,t,x$, minimize the parenthesis over $0\le A\le d_x$. It is the distance from the vector of the indicated moments of $W$ to the compact convex image of this interval in the displayed norm. Duality for the distance to a convex set gives the maximum, over $|a|\le1,\ |b_X|\le1$, of
$$
             \mathbb E_j [W(j)T(j)-d_x(j)T(j)_+],
        \qquad T(j)=a+\mathbb E_X b_X d_X(j).
$$
Indeed a closest ball can be separated by a norm-one functional when the distance is positive, and the zero functional suffices at distance zero. Since $0\le W\le d^{-1}1_C(H_s^{-1}j,x)d_x(j)$ the maximum is bounded above by the supremum of
$$
       \mathbb E_j (d^{-1}1_C(H_s^{-1}j,x)-1)\,d_x(j)\,T(j)_+.       \tag{5}
$$
The choices of $a,b_X$ may depend on $s,t,x$.

Approximate $v_+$ uniformly on $[-2,2]$ by a fixed polynomial with error below $\tau/4$. The absolute mass of the multiplier in (5) is at most $2+o(1)$. For the term of degree $h$ after expansion in $\mathbb E_X b_X d_X$, the absolute cost, up to fixed coefficients, is at most
$$
 \mathbb E_{X_1,\ldots,X_h}\left|
 \mathbb E_j (d^{-1}1_C(H_s^{-1}j,x)-1)d_x(j)
                              \prod_{\nu=1}^h d_{X_\nu}(j)\right|.
$$
This includes $h=0$. At fixed $x,X_1,\ldots,X_h$ the product is the evaluation at $(j,K_t^{sj}x)$ of **one** function of $(j,z)$ independent of $s,t$. Centre the row factor at a uniform cost $o(1)$ by balancedness. Condition (1) now bounds the average over $s,t$ by $o(1)$ since $1/d$ is bounded. Taking the supremum over $b_X$ before this average causes no loss because their factors were already dropped inside the absolute bound. This proves (4).

## 4. Using the individual internal table bounds

Write $\widetilde P_{st}(x,X)=\mathbb E_j A_{stx}(j)d_X(j)$. At a fixed $s,j$ make an internal weight $A^{sj}(x,z)$ equal to $A_{stx}(j)$ at the unique $t$ with $K_t^{sj}x=z$. Thus $A^{sj}\le D(\cdot,\cdot;j)$. In the global mean it has density at least $b/2-\tau-o(1)$ by (4) and $\mathbb E W=\mathbb E G/d$. Choose $\tau<b/8$. Let $c>0$ be a common lower bound in hypothesis 1 at density $b/8$. At least $b/8$ of the blocks for large orders are good and have density of $A^{sj}$ at least $b/4$. There the set with weight at least $b/8$ has density at least $b/8$. Its weighted box count gives a global mean of at least $c_1=(b/8)^5 c$.

For fixed $s,t,x,X$ form
$$
     R_j=A_{stx}(j)D(X,K_t^{sj}x;j),\qquad
     S_j=A_{stX}(j)D(x,K_t^{sj}X;j).
$$
The weighted box in block $s,j$ is bounded by $R_j S_j$, with the convention that all four weights are multiplied even on a repeated box. We have
$$
    \widetilde P_{st}(x,X)\widetilde P_{st}(X,x)
     =(\mathbb E_j R_j)(\mathbb E_j S_j)
        \ge(\mathbb E_j R_j S_j)^2 .
$$
Averaging and applying Jensen yields at least $c_1^2$. This uses the **same** block only to lower bound the product on two independently chosen blocks. It does not impose equality of the internal matchings for those two blocks. The difference between products in (3) and their model costs at most $3\tau+o(1)$. Choose $\tau<c_1^2/12$ and $\zeta<\sigma_0^2 c_1^2/12$ before the bounded partition argument. This proves §1 also for bounded $r$.
