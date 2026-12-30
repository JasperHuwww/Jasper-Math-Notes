# Three cell projections constrain consecutive omissions

[JOINT PROOF, provisional hand proof] The value $h=3/8$ in the scalar obstruction $W_1$ of [round 3 arbitrary deletion §3](../literature/round3/arbitrary-deletion.md) cannot occur at a quarter on an actual half-regime host. This is a restriction on the further use of that example. The example was explicitly presented for the listed relaxation. Our argument uses neither centre sign and gives no unconditional quarter survival theorem.

## 1. Statement

Use the half regime and original occurrence list of [common cuts §1](common-cuts.md), $N=o(n^3)$. Let $D\in[0,1]$ be any fractional omission on this list, $e=\mathbb E D$, $d=e(1-e)$, $h=H_X+H_Z$ the sum of the two consecutive omission products. Put
$$
      t_0=1+\sqrt2,\quad c=t_0/2,\quad k=1-3/(2t_0),
           \qquad \alpha=(c+k)/(1+k).
$$
Then
$$
       \boxed{\quad h\le2e^2+\alpha d+o(1).\quad}                  \tag{1}
$$
In particular at $e=1/4+o(1)$ we have $\limsup h<.340667$. This also rules out entering the sufficient deficit regime $\kappa\ge.1501$ via the sole lower bound $\kappa\ge(h-\Pi)/3-o(1)$ from the cited review. It does not exclude $.1501$ for the deficit itself. At a fixed $e$ the value $h=e+e^2+o(1)$ can be achieved on any such host sequence by omitting according to the middle symbol alone.

## 2. Three pair laws

Write $V=(r,b,t)$, $A=(a,s,t)$, $C=(r,s,c')$ for the middle and two end cells. Use $\mathbb E_v$ for a uniform actual cell. Let $x(v)=\mathbb E[D\mid V=v]$ on nonempty fibres, zero otherwise. The three cells have uniform marginals in total variation up to $o(1)$. Write
$$
    \bar x=\mathbb E_v x=e+o(1),\qquad f=x-\bar x,\qquad
    f_J(j)=\mathbb E_v[f(v)\mid v_J=j]\quad(J=X,Y,Z).
$$
The following identities use any bounded tests on one cell each. The law of $(V,A)$ in such tests agrees up to $o(1)$ with drawing two conditionally independent uniform cells given the same symbol. For $(V,C)$ use the shared row, and for $(A,C)$ the shared label. The common vertex can have its actual-cell marginal in each case.

For the first two assertions use the tournament cut within each symbol or row matching, as in common cuts §2. For the third, at $s$ choose the symbol $t$ of the first end and row $r$ of the second, subject to $H(s,t)F(r,s)G(r,t)=1$. They determine all three cells. This counts the original list up to $o(n^3)$ angle and collision exceptions as in common cuts §2. The tests on $A,C$ are separate functions of $t,r$ at $s$. Replace $G(r,t)$ by $1/2$ by its cut, and use the degree estimates at $s$. This is a product-test assertion, not a total variation claim for pairs.

Let
$$
 v_2=\mathbb E_v f^2,\quad b_2=\mathbb E_v(f_X^2+f_Z^2),\quad
 l_2=\mathbb E_v f_Y^2,\qquad z_2=v_2-b_2-l_2 .
$$
Here projections are evaluated at the corresponding coordinate of $v$. The three pairwise cross terms between the projections on a uniform cell are $o(1)$ by the three shadow cuts. Expanding $\mathbb E_v(f-f_X-f_Y-f_Z)^2$ gives $z_2\ge-o(1)$, extending [two-label budget (2)](two-label-budget.md). Also $v_2\le d+o(1)$ and the residual $R=D-x(V)$ is orthogonal to any function of $V$ with
$$
        \mathbb E R^2=d-v_2-\mathbb E D(1-D)+o(1).
$$

## 3. Two upper bounds

The closing-arc cut of common cuts §2 gives $h=\mathbb E D(x(A)+x(C))+o(1)$. Put $S=f(A)+f(C)$ and $U=f_X(r)+f_Z(t)$. By the three pair laws,
$$
  \mathbb E f(V)S=b_2+o(1),\qquad
  \mathbb E S^2=2v_2+2l_2+o(1),\qquad
  \mathbb E SU=\mathbb E U^2+o(1)=b_2+o(1).
$$
For instance the projection of $f(A)$ paired with a test of $V$ is $f_Z(t)$ by the first pair law. Therefore
$$
  h-2e^2=b_2+\mathbb E R(S-U)+o(1).
$$
In particular
$$
 |h-2e^2-b_2|\le\sqrt{(d-v_2)(2v_2+2l_2-b_2)}+o(1)               \tag{2}
$$
with negligible negative arguments clipped. Instead use the upper square at $t_0$. With $a_0=1-1/(2t_0)$,
$$
 \begin{split}
 h-2e^2 &\le b_2+\tfrac{t_0}{2}\mathbb E R^2
                         +\tfrac1{2t_0}(2v_2+2l_2-b_2)+o(1)\\
        &=c d-k l_2-a_0 z_2-c\mathbb E D(1-D)+o(1).
 \end{split}                                                     \tag{3}
$$
The $v_2$ coefficient cancels by $t_0^2=2t_0+1$.

On the other hand, with $p=x(A),q=x(C)$, use the exact identity
$$
     D(p+q)=D+pq-\big((1-D)pq+D(1-p)(1-q)\big).
$$
The third pair law gives $\mathbb E pq=e^2+l_2+o(1)$. The subtracted term is at least $p(1-p)q(1-q)$, whose expectation is at least $(d-v_2)^2-o(1)$ by the same law applied to $x(1-x)$ and Jensen over labels. Hence
$$
                h-2e^2\le d+l_2-(d-v_2)^2+o(1).                 \tag{4}
$$
Combine (3) and $k$ times (4) and divide by $1+k$ to obtain (1). The upper bound can be decreased by
$$
         \frac{a_0 z_2+c\mathbb E D(1-D)+k(d-v_2)^2}{1+k}
$$
up to vanishing errors. For omissions depending only on the middle symbol by an indicator of density $e$, $x(V)=D$, $x(A)=D$, and $\mathbb E Dx(C)=e^2+o(1)$ by conditional independence at the row and the cut of $G$. This verifies the example in §1.

## 4. Scope of the obstruction

At a quarter the parity estimate alone would require $h\ge .4503+\Pi$ to certify the sufficient value $.1501$, outside (1) even at $\Pi=0$. Conversely this does not remove the scalar obstruction on the unresolved interval. In the review's displayed $W_1$ comparisons one can lower the scalar $h$ to $1/8$ without changing the costs or violating the parity lower bound. Taking $b_2=l_2=v_2=0$ satisfies (2)–(4) there with a binary mask in the scalar model. No host realizing those scores is claimed. In particular vanishing variances of the incident fractions would not imply the vanishing **rectangle** errors required by [slice cuts](slice-cuts.md).

[DATA] [Checks](check_path_range.py) tested 4,913 fractional slack inequalities and 160 exact pair laws with 36,680 sampled positions, including middle-symbol, directed label-cut, binary and fractional masks. The rational upper bound on the constant at a quarter is $375735929/1102943716$. The pair models use full cyclic Latin tables with a fresh label on the full product, with no hole tests. They enforce the three product laws exactly and do not test the asymptotic host inputs.
