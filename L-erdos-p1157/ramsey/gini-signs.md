# A centered distance kernel on the two incident arcs

[JOINT PROOF, provisional hand proof] The standing assumptions are an order $n$ partial Latin square in the half regime, $N=o(n^3)$ genuine four-edge witnesses, and vanishing occupied-centre count $K_+=o(1)$ at output $Y$. See [cycle bias §1](cycle-bias.md) for all original normalizations. We bound the Gini mean difference and the centered part of the same kernel simultaneously. This improves the second moment in [threshold signs](threshold-signs.md). A separate first moment argument is in [cell signs §§2–3](cell-signs.md).

## 1. Conditional expectations

Keep $k\to i\to j\to k$, $M$, $u_c$, $d_{ij}$ and $\epsilon_i$ of cell signs. Use
$$
   D_i=\mathbb E_j |d_{ij}|,\qquad c_i^2=\mathbb E_j(1-d_{ij})d_{ij}^2,
   \qquad P_i=\mathbb E_{c\mid i}u_c\otimes u_c .
$$
Thus $\|P_i\|_{\rm HS}=c_i+o_{L^1(i)}(1)$ by [angle Gram (5)](angle-gram.md), with the occupied test as in [cycle bias §2](cycle-bias.md). We use uniform probability measures to define the norms. All vertex bounds on upper errors refer to mean positive excess. Empty fibres carry zeros. Both orientations are treated in their original laws before posterior selection.

At $i$ let $f_j$ be $d_{ij}$ clipped to $[-1/3,1/3]$, and put
$$
   X^2=\mathbb E_j f_j^2,\quad V=\mathbb E_j(|d_{ij}|-1/3)_+,\quad
   H_{jk}=|f_j-f_k|,\quad r_j=\mathbb E_k H_{jk},\quad L=\mathbb E_j r_j,
   \quad K_{jk}=H_{jk}-r_j-r_k+L .
$$
Then $V\le\epsilon_i$ by Jensen on the two arcs, using opposite tilts. We claim
$$
                6X^2+2V\le L-\langle P_i,K\rangle_{\rm HS}+2\epsilon_i.     \tag{1}
$$
In fact $3\mathbb E[(f_j-f_k)M\mid i]=6\mathbb E_j f_jd_{ij}+o_{L^1(i)}(1)$ by [cycle bias (4)](cycle-bias.md) on the two incident arcs. This gives the left side since $f_jd_{ij}=f_j^2+(|d_{ij}|-1/3)_+/3$. Use $3|M|=1+3(|M|-1/3)$ and $H_{jk}\le2/3$. For the term $\mathbb E[H_{jk}\mid i]$ apply [cell signs (1)](cell-signs.md). One may round $f_j,f_k$ on a common fixed mesh, apply the product estimate to finitely many rectangles and then take the mesh size to zero. The two linear terms in $(1+u_c(k))(1-u_c(j))$ cancel by symmetry. Thus the remaining value is $L-\langle P_i,H\rangle_{\rm HS}$ up to vanishing mean error. Centering costs $o_{L^1(i)}(1)$ since $\mathbb E_j u_c(j)=o_{L^1(c)}(1)$ and the row means are bounded. This proves (1).

## 2. Simultaneous control of the two terms

Represent the uniform law of the $f_j$ by its nondecreasing quantile $F(s)$ for $0\le s\le1$. Use $u=2s-1$ and $P_2(u)=(3u^2-1)/2$. The following integral identities also hold at atoms,
$$
  L=2\int_0^1 u F(s)\,ds,\qquad
  H_*:=\int_0^1 r(s)P_2(u)\,ds=\int_0^1 (2u^3-u)F(s)\,ds ,
$$
where $r(s)=\int_0^1 |F(s)-F(t)|\,dt$. Indeed split the integral at $s=t$. In the second identity the coefficient of $F(s)$ is
$u P_2(u)+2\int_0^s P_2(2t-1)\,dt=2u^3-u$. The distance vanishes within each tie. Since $\int P_2=0$ and $\int P_2^2=1/5$ in this measure,
$$
     \|K\|_{\rm HS}^2+L^2+10 H_*^2
       \le \mathbb E_{j,k}H_{jk}^2=2\operatorname{Var}(f)\le 2X^2.
$$
This uses the constant and the two centered row functions in the orthogonal decomposition of $H$.

Take $a=.325$, $b=.24$, $U=.75521$, $d_0=a^2+b^2/10$. By Cauchy,
$$
 \begin{split}
   (1-a)L-bH_*&\le U X,\\
   aL+bH_*-\langle P_i,K\rangle_{\rm HS}
              &\le\sqrt{2(c_i^2+d_0)}\,X+o_{L^1(i)}(1).
 \end{split}
$$
The first line uses $w=2(1-a)$ and the squared norm
$w^2/3-2wb/15+11b^2/105<U^2$ of $wu-b(2u^3-u)$. The second is Cauchy on the direct sum with scalar coordinates $L,\sqrt{10}H_*$. In particular the constant component of the distance and the nonconstant component are charged against one budget.

Let $F_0(c)=.04218+.13c^2$. We obtain
$$
 \boxed{\quad \mathbb E_j \phi(|d_{ij}|)=X^2+2V/3
           \le F_0(c_i)+2\epsilon_i/3,\qquad
         \phi(x)=x^2-(x-1/3)_+^2.\quad}                              \tag{2}
$$
Indeed $6X^2+2V\le 6A X+2\epsilon_i$ in mean positive excess by (1), with $A=(U+\sqrt{2(c_i^2+d_0)})/6$. Use $2AX\le A^2+X^2$. To check $A^2\le F_0(c_i)$, majorize the square root in the cross term by $(2(c_i^2+d_0)+h^2)/(2h)$ with $h=.5653$. The resulting intercept and slope in $c_i^2$ are
$$
       \frac{U^2+2d_0(1+U/h)+Uh}{36}<.04218,\qquad
       \frac{1+U/h}{18}<.13.
$$

## 3. Tilted and untilted moments

Globally $\mathbb E_i c_i^2=\mathbb E_{ij} d_{ij}^2$ by skew. Using $x^2-\phi(x)\le 2(x-1/3)_+/3$ for $0\le x\le1$ and $V\le\epsilon_i$ in (2) gives
$$
     .87\,\mathbb E_i c_i^2\le .04218+\tfrac43\mathbb E_i\epsilon_i+o(1).
$$
In particular $\mathbb E_i c_i^2\le .0485+o(1)$ when the monochrome cycle probability tends to zero. For any fixed $\lambda>0$, set
$$
      a_0=.6525\lambda,\qquad L_0(c)=a_0(c^2-.0485).
$$
Then $\mathbb E_i L_0(c_i)\le\lambda\mathbb E_i\epsilon_i+o(1)$. This comparison does not have vertex weights.

For a **local** bound we use a new tilted inequality. For $-1\le d\le1$, $x=|d|$,
$$
  (1-d)d^2-x/8-\tfrac23\phi(x)+7d/72
        \le \tfrac{19}{18}(1-d)(x-1/3)_+.                         \tag{3}
$$
For $d=x$ the left side is $-x(x-1/6)^2+2(x-1/3)_+^2/3\le0$. On $[1/3,2/3]$ use $(x-1/3)/(x-1/6)\le2/3$, and above $2/3$ use the trivial ratio bound one. For $d=-x$ it equals $x(x-1/3)(x+2/3)+2(x-1/3)_+^2/3$. Above $1/3$ the right minus the left is $(x-1/3)(1-x)(x+23/18)$. This proves (3). Use the negligible signed row mean, (2) and outgoing Jensen with density $1-d_{ij}$ to obtain
$$
   c_i^2\le D_i/8+2F_0(c_i)/3+3\epsilon_i/2 .
$$
Substitute $D_i\le (1+c_i)/6+\epsilon_i$ from [vertex signs (2)](vertex-signs.md). Thus
$$
       (13/8)\epsilon_i\ge (1-2(.13)/3)c_i^2-(1+c_i)/48-2(.04218)/3
$$
in mean deficit. For $C=.2432$, $B=(1+C)/6=.2072$, the right side at $C$ is $109/468750000>0$. Expanding at $C$ gives, with $x=c_i-C\ge0$ in the first assertion,
$$
 \boxed{\quad
     \epsilon_i\ge .26x+.56x^2,\qquad
     D_i\le B+(64/39)\epsilon_i .\quad}                             \tag{4}
$$
The second assertion also holds below $C$.


## 4. Paying both median profiles

Use the notation of [opposite charge §§1–5](opposite-charge.md), retaining all its profile, hinge and label tests except for the following replacements of its §4 price test. In particular $0\le 2\rho\le\alpha\le.10$, $t\ge0$, $k=1-3t/2>0$. The choice $\rho=g_*=0$ uses [incident signs §4](incident-signs.md) with $s=\mu=0$ and has no opposite-branch error. Set
$$
 \begin{split}
 b&=.60-\alpha,\quad W=b+.20,\quad l=2a_0 C,\quad d=l^2/(4a_0),\\
 Z(w)&=k-\lambda-w,\qquad K(w)=(w-t)/6-l-.26 Z(w),\\
 K^+&=\frac{25 K(W)_+^2}{4a_0+2.24 Z(W)_+}+\frac{50}3(-Z(W))_+,\quad
 K^-=\max\{d/(b-t)^2,(Bt+d)/b^2\},\\
 \eta&=B-2\max\{K^+/4,K^-b^2/(.36-2\alpha)\}.
 \end{split}
$$
In this section $K(w)$ denotes a scalar price. Require
$$
    Z(W)\ge-.10,\quad K(b)\le0,\quad l\le(b-t)/6,\quad
              2(t+d/B)<b,\quad \eta\ge0.
$$
For $\rho>0$ require also $\eta>0$ and
$0<g_*\le\min(1.20\rho-2\rho^2/\eta,\eta(.36-2\alpha)/2)$.

Here is the proof including the change that allows negative $Z(W)$. For $w\in[0,W]$ in mean positive excess,
$$
  (w-t)D_i-Z(t)\epsilon_i-L_0(c_i)
       \le (w-t)B-L_0(C)+K^+(w-b)_+^2+K^-(b-w)_+^2.               \tag{5}
$$
For $w<t$ use $D_i\ge0$, $Z(t)>0$ and $L_0(C)-L_0(c_i)\le d$. As in [incident signs (9)](incident-signs.md) the ratio $((t-w)B+d)/(b-w)^2$ is largest at zero in this range. For $w\ge t$ put $x=c_i-C$. After subtracting the affine terms of (5), using $D_i\le(1+c_i)/6+\epsilon_i$, the excess is at most
$$
      ((w-t)/6-l)x-a_0 x^2-Z(w)\epsilon_i .
$$
Use $0\le\epsilon_i\le2/3$ to pay for $(-Z(w))_+$ separately. For $r=k-\lambda\ge b+.10$ the ratio $(w-r)_+/(w-b)^2$ on $b<w\le W$ is largest at $W$ since $2r-b\ge W$. This costs at most $(50/3)(-Z(W))_+(w-b)_+^2$. The remaining term in $\epsilon_i$ is $-Z(w)_+\epsilon_i$.

When $x<0$, completing the square gives the lower price by the maximum of $(l-(w-t)/6)_+/(b-w)$ at $w=t$ for $t\le w<b$, with no loss above $b$. For $x\ge0$ use (4). The linear coefficient is at most $K(w)$ even when $Z(w)<0$, while the quadratic loss is at least $a_0+.56 Z(W)_+$. The linear positive part is at most $5K(W)_+(w-b)_+$ by interpolation. Completing the square gives (5).

The global cost of $L_0$ is at most $\lambda\langle\epsilon_i\rangle+o(1)$ by §3. Apply (5) after the same global subtraction of $t\langle D_i\rangle$ as in incident signs §4, with the omission inequality of [threshold signs §6](threshold-signs.md). The coefficient left for $\epsilon_i$ is $1-5t/2-\lambda=Z(t)$. For each of the two optimized profiles write $u=(v-\alpha)_+$ and $w$ for the average of its own row mean and opposite column mean at the vertex. As in opposite charge §4, the integrated tail loss in (5) is at most the integral of
$$
     (K^+/4)(u-b)_+^2+K^-(b-u)_+^2
       \le (B-\eta)((v-.60)^2-2(\alpha-v)_+)/2.
$$
This uses the own row cap $b$ for the upper tail and Jensen on both terms of the price for the lower tail. The integrated right side is at most $(B-\eta)(b-\mathbb E u)$. When $\rho>0$ combine the remaining slack with $2\rho v U$ as in opposite charge (6)–(7), where $U$ is now its opposite-triangle profile. The activation hinge in that argument uses the joint law of message and fresh probe, after replacing $U$ by its row cap in the error. No conditional activation bound at a fixed probe is needed.

## 5. Multiplicity after arbitrary occurrence deletions

Use uniform measure on the full $M_0$ occurrences $\tau=((a,s,t),(r,b,t),(r,s,c))$ with all three outer pairs missing. Write $m$ for their multiplicity at a tip $(a,b,c)$, $v_*=n/(1+N/n^2)$ and $Q_\tau=2\mathbb E_x F(x,b)g(a,P_b x)g(x,c)$. Here $P_b$ is the matching map. For original weights $R$, put $D=1-R$, $p=\mathbb E R$, $e=1-p$, $S_D=\mathbb E DQ$, $\theta=\mathbb E R\log^+ m_R/\log v_*$ where $m_R$ sums $R$ at the tip. Use $r_R,r_D,r_{RD},h_D=e-S_D$ from opposite charge. Set
$$
       A=(1-t)/3-B(b-t)+L_0(C).
$$
The conclusion of §4 substituted into [opposite charge (4)](opposite-charge.md) is
$$
 \begin{split}
 k S_D\ge\ &A-te/2-\alpha r_R-\beta r_D+g_* r_{RD}-eJ(\alpha+\beta)\\
            &-\mathbf 1_{\rho>0} k h_D-12p\rho^2/k-2.867\sqrt{p\theta}-o(1).
 \end{split}                                                       \tag{6}
$$
Here $J$ is the hinge of [joint profiles (3)](joint-profiles.md). For $\rho=0$ use joint profiles (2)–(4) directly in place of the opposite response allocation. In particular there is then no $k h_D$ loss.

With $\alpha=\beta=t=\rho=g_*=0$, $\lambda=.20$, we have $J(0)=.60$ and
$$
        S_D+.60e+2.867\sqrt{p\theta}\ge
                    7890100037/37500000000-o(1).                   \tag{7}
$$
The constant strictly exceeds $2.867/\sqrt{186}$. For any fixed $C_0>0$ take $T=\lfloor C_0 v_*^\gamma\rfloor$ and $R=\min(1,T/m)$ at every tip. Then $\theta\le p(\gamma+o(1))$. Since $S_D\le e+o(1)$, (7) proves positive original mass at multiplicity $>C_0 v_*^{1/186}$, with positive excess above the integer cap.

More generally, after any deletion of at most the tabulated fraction, a positive fraction of the original list survives with **remaining** multiplicity strictly above $C_0 v_*^\gamma$. There is no cut hypothesis on these deletions.

| $\gamma$ | $N=o(n^3)$ | $N=O(n^2)$ |
| --- | --- | --- |
| $10^{-10}$ | $.13905$ | $.16514$ |
| $10^{-6}$ | $.13729$ | $.16309$ |
| $1/40000$ | $.13025$ | $.15476$ |
| $1/10000$ | $.12138$ | $.14419$ |

Indeed take $j(y)=32/(4+y)^2-1$, $h(y)=8y^2/(4+y)^2$, $\alpha=(j(y)-g_*)(1-z)^2/2$, $\beta=j(y)-\alpha$, $M=\beta-\alpha-g_*$. We have $0<z,y<1$, $M>0$ and $2g_*\le z(\beta-\alpha)$. For the subcubic column use $u_0=1$, $\rho>0$ and $S_D+h_D=e$. For the quadratic column use $u_0=7/9$, $\rho=0$ and $S_D\le u_0 e+o(1)$ by [label cycles §6.2](label-cycles.md). By opposite charge (8) and $J(j(y))=h(y)$, with $b_0=2.867\sqrt\gamma+12\rho^2/k$,
$$
           \liminf e\ge\frac{A-\alpha/2-b_0}
                {k u_0+t/2+M/(2-z)+h(y)-b_0}.
$$
The positive-denominator ratios strictly exceed the tabulated fractions. Here are the parameters $10^5(z,y,t,\lambda,\rho,g_*)$, subcubic first and quadratic second, in the order of the rows.
$$
\begin{array}{rrrrrr}
51017&75477&4030&19589&443&472\\
51827&75902&0&25854&475&509\\
54315&77161&0&25280&454&486\\
57386&78665&0&24673&422&449\\ \hline
44278&72145&0&27958&0&0\\
44976&72489&0&28063&0&0\\
46574&73274&0&28295&0&0\\
49435&74725&0&27474&0&0
\end{array}
$$
Since $e=M_0^{-1}\sum_\omega(m(\omega)-T)_+$, any actual deletion reduces the integer excess by at most one per occurrence. This proves the claim without any assumption that the actual deletion is a tip mask.


## 6. Scored cost

With $\gamma=10^{-6}$ we obtain the following deletion fractions when the **same surviving occurrences** must also have $Q_\tau>k_0$. Use $B=.2072$ in [joint profiles §§4,6.2](joint-profiles.md), since (4) makes $(1-\alpha)(64/39)\le1$ sufficient for the large price, i.e. $\alpha\ge25/64$. Write $\alpha=j(x)$, $\beta=j(y)-\alpha$ and take $s$ with $(\alpha-\beta)(1-s)^2\le4(\alpha+\beta)s$, $0\le\beta\le\alpha$. The parameters below are $(10^4 x,10^4 y,10^6s)$.

| $k_0$ | parameters | $N=o(n^3)$ | $N=O(n^2)$ |
| --- | --- | --- | --- |
| $.01$ | $7760,4340,62375$ | $.08601$ | $.11091$ |
| $.05$ | $7490,4250,69453$ | $.07303$ | $.09534$ |
| $.10$ | $7490,4250,69453$ | $.05507$ | $.07313$ |
| $4/35$ | $7490,4250,69453$ | $.04957$ | $.06617$ |
| $.15$ | $7490,4250,69453$ | $.03499$ | $.04738$ |
| $.18$ | $7430,4340,74189$ | $.02174$ | $.02982$ |
| $.196$ | $7230,4430,83811$ | $.01406$ | $.01943$ |
| $.20$ | $7200,4470,86018$ | $.01205$ | $.01669$ |
| $.21$ | $7150,4590,91259$ | $.00689$ | $.00960$ |
| $.22$ | $7050,4670,97042$ | $.00151$ | $.00212$ |
| $.221$ | $7030,4670,97725$ | $.00096$ | $.00135$ |
| $.222$ | $7010,4670,98406$ | $.00041$ | $.00057$ |
| $.2227$ | $7016,4685,98644$ | $.00002$ | $.00003$ |

Indeed apply the indicated joint profiles inequalities to the same cap as in §5. At $p=1-e$,
$$
  S_D-k_0 e\ge 1/3-\alpha/2+(\alpha-\beta)(1-s)e/2
       -\min(B,p)h(x)-\min(e,(p-B)_+)h(y)-.002867p-k_0e-o(1).
$$
The minimum without the error is attained at one of $e=0,(1-B)/2,1-B,1$. Since $Q$ is constant at a tip, $S_D-k_0 e\le (u_0-k_0) C_T/M_0+o(1)$ where $C_T$ is exactly the scored cost in [tip costs (4)](tip-costs.md). Each minimum divided by $u_0-k_0$ strictly exceeds the listed fraction. The integer cost bound there now applies.

## 7. Scope and checks

[DATA] [Checks](check_cell_gini.py), seed 1157510, verified 220 quantile and double-centering calculations, 1,361 adaptive tests at cells, 1,001 linear erasure comparisons, 6,001 signed cases in (3), 4,509 price comparisons and all eight unscored and 26 scored rational margins. The code checks
$186(7890100037/37500000000)^2-2.867^2=3374427034889442439/234375000000000000000>0$.
An initial test used the wrong dimension for each rectangular Gram average and an integer zero causing float conversion in a tail term. Both are fixed. The inequalities on intervals, the cut transfers and the posterior arguments remain hand proofs. The assumptions include the occupied-centre hypothesis in both columns. The marked case, the missing-centre analogue, the unrestricted quarter-deletion tail and a strict half gap do not follow from these calculations.

