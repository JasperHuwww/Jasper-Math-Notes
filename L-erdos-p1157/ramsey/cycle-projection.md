# An occupied-centre gap above one third in spectral energy

[JOINT PROOF, provisional hand proof] The inputs are [centre split §§1–3](../centre-split.md), [cycle bias §§2–3](cycle-bias.md) and [rectangle floors §§2,4](rectangle-floors.md). The new comparison is between a uniform entry of the projected sign and the entry sampled by a directed cycle. All moments on the cycle are computed with its actual distribution.

## 1. Statement

Use the half setting, $N=o(n^3)$, $K_+^Y=o(1)$ and the notation of rectangle floors. Suppose $m_{\rm full}=O_{\Pr}(l)$ on the original occurrences, with $\sqrt l\,\sigma_{l+1}(g/n)=o(1)$. Write $D$ for the leading $l$ terms of $g$ in entry scale, $J=Dg$ pointwise and $B=B_g(l)$. Then
$$
          \boxed{\quad B\ge 1/3+1/150000-o(1).\quad}               \tag{1}
$$
This coefficient also works in [rectangle floors (1)](rectangle-floors.md) for all rectangles simultaneously. Indeed the full-grid proof below uses no rectangle lower bound. After proving it one uses the block argument of rectangle floors §4 unchanged. This is a gap for the spectral mass under centre vanishing. No edge density gap is asserted.

Let $q$ denote the mean $Q_\tau$ in the full triangle law, and let
$$
   m_i(p)=\frac2n\sum_{t:G(i,t)=1} f(p,M_t i)g(p,t),\qquad
                  x^2=\mathbb E_{i,p}m_i(p)^2 ,
$$
where $M_t i$ is the label at $i,t$. This bias is distinct from the representation multiplicity. We use $q\ge1/3-o(1)$ and
$$
 q\ge \tfrac12\left(\tfrac13+\tfrac14+\tfrac38(3-x)x^2\right)-o(1) \tag{2}
$$
from cycle bias (1). We give the other estimates explicitly.

## 2. A cycle marginal

At $t$ use rows with $G(i,t)=1$ and write $b_i=M_t i$. The arc $i\to j$ means $F(i,b_j)=1$, and $z_{ij}=P_{b_j}i$ on the arc. Use uniform ordered directed cycles
$$
                  p\to i\to j\to p
$$
over all $t$, retaining all three arcs with valid triangle holes and all needed ordinary flips. The number is $(1/64+o(1))n^4$ by [cycle bias §2](cycle-bias.md). Use a rotation-invariant deletion of invalid cycles, costing $o(n^4)$ choices. The distinguished arc $i\to j$ has $a=j,b=b_i,s=b_j,c=z_{ij}$ in the triangle notation. On the cycle let
$$
 (s_1,s_2,s_3)=\big(g(p,z_{ij}),g(j,z_{pi}),g(i,z_{jp})\big),
$$
and let $D_1,D_2,D_3$ denote the same entries of $D$.

Let $d(p,c)$ be $n^2$ times the probability that the entry sampled at position one of the cycle equals the specified pair $(p,c)$. Then
$$
           \mathbb E d=1,\qquad
           \mathbb E(d-1)^2\le x^2+o(1).                         \tag{3}
$$
Here expectations without subscript are on the full uniform grid. In fact for a fixed entry there are at most $n^2$ choices for $s,t$ and they recover $i,j$, so $d$ is bounded.

To compute the density, test it against an arbitrary $|\varphi(p,c)|\le1$. Up to $o(1)$ the expectation on cycles is 64 times
$$
 \mathbb E_{p,i,s,t}
   F(i,s)G(i,t) H(s,t)G(p,t)F(p,M_t i)
        (1-F(p,s))\varphi(p,P_s i).                              \tag{4}
$$
The complement for the closing arc uses the flip at $t$. At fixed $p,i$ remove $H(s,t)$ by cut with factor $1/2$. The remaining $t$ average is
$$
    \mathbb E_tG(i,t)G(p,t)F(p,M_t i)
                 =\tfrac18(1+m_i(p))+o_{L^1(i,p)}(1).
$$
Expand $G(p,t),F(p,M_t i)$ into signs. Both linear terms are negligible by cut in mean over $p$ at each $i$, and the product is the bias. Change $(i,s)$ to $(s,c)$ in (4). Since the errors are uniform in the test, this proves
$$
 d(p,c)=4\mathbb E_s H(s,c)(1-F(p,s))(1+m_{T_s c}(p))
                                          +o_{L^1(p,c)}(1).       \tag{5}
$$
Undefined terms are zero. The constant term gives one in absolute mean by cut. The part $2\mathbb E_s H(s,c)m_{T_s c}(p)=2\mathbb E_i G(i,c)m_i(p)$ is negligible in absolute mean by cut and $\mathbb E_i m_i(p)=o_{L^1(p)}(1)$. For the last fact sum first over cells to get $2\mathbb E_{b,t}H(b,t)f(p,b)g(p,t)$, then apply cut and degree concentration. Hence
$$
        d-1=-2\mathbb E_s H(s,c)f(p,s)m_{T_s c}(p)+o_{L^2}(1)
$$
by boundedness. Cauchy in $s$, degree concentration at $c$ and then at $i$ bound the squared norm by
$2\mathbb E_{p,c,s}H(s,c)m_{T_s c}(p)^2+o(1)=x^2+o(1)$.
This proves (3). The weight in (5) need not be pointwise close to one.

## 3. The projection on the three positions

On original triangle records let $\mathbb E_{\rm rec}$ average first a uniform triangle then use $(2/n)\sum_{p\in A_b}$ with no further adjustment. The total mass is $1+o(1)$. We have
$$
 \begin{split}
 \mathbb E_{\rm rec} D(p,c)^2
     &=\mathbb E_{\rm rec}D(a,P_b p)^2+o(1)=B+o(1),\\
 \mathbb E_{\rm rec}(D(p,c)-D(a,P_b p))^2&=2(B-q)+o(1).
 \end{split}                                                       \tag{6}
$$
Indeed use [pivot transfer (2)](pivot-transfer.md) for the squares. In the product the two telescoping errors tend to zero in absolute triangle mean by the fixed-$H$ truncation of rectangle floors §2. In particular $q\le B+o(1)$.

The distinguished cycle record injects into these records. The mass ratio is $4+o(1)$ since there are $(1/8+o(1))n^3$ triangles and $(1/64+o(1))n^4$ cycles. By rotation, for any two distinct positions $a,b$,
$$
 \mathbb E_{\rm cyc}D_a^2\le 4B+o(1),\qquad
 \mathbb E_{\rm cyc}(D_a-D_b)^2\le 8(B-q)+o(1).                   \tag{7}
$$
The original score counts agreements on the two orientations by [cycle bias (5)](cycle-bias.md). In either orientation rotation gives average agreement $1/3+(2/3)\Pr\{s_1=s_2=s_3\}$. Choose the orientation with smaller all-equal probability, exchanging $X,Z$ throughout if necessary. Transposition preserves $B,q$ and both centre counts, and (2) holds with the appropriate bias $x$ on either side. Thus
$$
          \Pr_{\rm cyc}\{s_1=s_2=s_3\}\le \tfrac32(q-1/3)+o(1).   \tag{8}
$$

## 4. A scalar test

Take $c_0=1/3,\ a_0=110/171,\ b_0=118/891$. For $t\ge0$ let $u(t)\ge0$ solve $u+c_0u^2=a_0t$. Define
$$
                  A(j)=(\operatorname{sgn} j-c_0)u(|j|).
$$
This is Lipschitz with constant $(1+c_0)a_0$. We have
$$
               2A(j)-A(j)^2\ge a_0(2j-j^2)-b_0                  \tag{9}
$$
for both signs. Indeed the terms odd in $j$ cancel on subtracting. With $u=u(|j|)$ the required inequality is
$$
    2c_0 u+(1+c_0^2)u^2-(u+c_0u^2)^2/a_0\le b_0.
$$
The left side is strictly concave on $[0,\infty)$ since $1/a_0>1+c_0^2$, and has derivative zero and value $b_0$ at $u=1/3$.

Write $T=\mathbb E_{\rm cyc}A(D_1s_1)=\mathbb E d A(J)$. For each cycle put $U_i=\operatorname{sgn}(D_i)u(|D_i|)$ and use bars for uniform averages over its three positions. If the signs are nonconstant, $|\bar s|=c_0$ and
$$
      \overline{A(D_i s_i)}
          =\overline{s_i U_i}-c_0\overline{|U_i|}
          \le \overline{(s_i-\bar s)(U_i-\bar U)}
          \le \sqrt{(8/9)\operatorname{Var}_{i} U_i}.
$$
The signed function defining $U$ is $a_0$-Lipschitz. Thus its variance is at most $a_0^2$ times the variance of the three $D_i$. The latter equals one ninth of the sum of the three unordered squared differences, so its cycle expectation is at most $(8/3)(B-q)_++o(1)$ by (7). On all-equal cycles use $(1-c_0)a_0\overline{|D_i|}$ instead. By rotation, (7)–(8) and Cauchy,
$$
 T\le a_0\sqrt{\tfrac89\cdot\tfrac83(B-q)_+}
           +(1-c_0)a_0\sqrt{6B(q-1/3)_+}+o(1).                  \tag{10}
$$
This argument does not divide by an entry or assume that projected entries have absolute value at most one.

Finally $\mathbb E J=\mathbb E J^2=B$. Put $\lambda=1/(1+x^2)$. By (3), the square of $1-\lambda d-A(J)$ and (9),
$$
 \begin{split}
       \frac{x^2}{1+x^2}+o(1)
       &\ge\mathbb E(1-\lambda d)^2\\
       &\ge\mathbb E(2A(J)-A(J)^2)-2\lambda T\\
       &\ge a_0 B-b_0-2\lambda T .                              \tag{11}
 \end{split}
$$
The choice of $\lambda$ uses the total mass in the cycle law.

## 5. Numerical margin

Take a subsequential limit violating (1), so $1/3\le q\le B\le 1/3+\epsilon$ in that limit, $\epsilon=1/150000$. By (2) and $x\le1$ in the limit, $x\le1431/5000$. Indeed the second term inside the half sum in (2) is increasing and already exceeds $1/3+2\epsilon$ there. The sum of the squares of the two coefficients of $\sqrt{B-q},\sqrt{q-1/3}$ in (10) is less than $7/5$ at $B=1/3+\epsilon$. Thus $T\le\sqrt{7\epsilon/5}$. But
$$
       a_0/3-b_0-\frac{1431^2}{5000^2+1431^2}
                   =\frac{1388}{16929}-\frac{1431^2}{5000^2+1431^2}
                   >2\sqrt{7\epsilon/5}.
$$
This contradicts (11) and proves (1).


[DATA] [Finite checks](check_cycle_projection.py), seed 581. Exact rational arithmetic verifies the stationary point and concavity test in (9), the final coefficient margin $7/5-\text{coefficient sum}=5062999/98688375$ and strict positivity after squaring the last inequality. There were 1,002 dual evaluations and 5,832 rational triples with signs. On 114 partial Latin systems there were 4,560 entrywise checks of the expansion in (4)–(5) retaining both the linear errors and the cut error, 4,524 records before cleaning and 2,160 valid oriented cycles with rotation and injection checks. The nonuniform marginal bound and other asymptotic statements remain hand proofs.
