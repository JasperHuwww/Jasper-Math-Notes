# Adjacent signs at a cycle vertex and simultaneous median costs

[JOINT PROOF, provisional hand proof] We work in the unmarked half regime of [cycle bias §1](cycle-bias.md) with $N=o(n^3)$ and $K_+=o(1)$ at output $Y$. We use the three conditional means in that note, [angle Gram (5)](angle-gram.md) and the existing posterior and omission estimates. The new steps are a local test using two adjacent signs, a one-variable inequality for the tilted Gram moment and a coupling of the two median profile budgets. No rate of spectral decay is required.

## 1. Statement

Use uniform measure on the full list of loose triangles $\tau=((a,s,t),(r,b,t),(r,s,c))$ with missing outer pairs. Write $M_0$ for the list size. Put $v_*=n/(1+N/n^2)$ and use $Q_\tau=2\mathbb E_p F(p,b)g(a,P_b p)g(p,c)$. For weights $0\le w_\tau\le1$ let $m_w$ count their sum at the outer tip $(a,b,c)$, $p=\mathbb E w_\tau$, $e=1-p$ and $\theta=\mathbb E w_\tau\log^+m_w/\log v_*$. Put
$$
 d^Y_{bs}=2\mathbb E_x F(x,b)f(x,s)h(s,P_b x),\qquad
 r_D=\mathbb E(1-w_\tau)(1-d^Y_{bs})/2,\qquad
 P(e,r)=e f_4(r/e),\qquad f_4(u)=u(4-u)/(4+u).
$$
Use the zero extension at $e=0$ and clip negligible domain errors. Then
$$
 \boxed{\quad
   \mathbb E(1-w_\tau)Q_\tau + P(e,r_D)+2.867\sqrt{p\theta}
           \ge A_*-o(1),\qquad
   A_*=\frac13-\frac35 D_* > .206822,\qquad
   c_*=\frac{1+\sqrt{73}}{36},\quad D_*=\frac{1+c_*}{6}.
 \quad}                                                          \tag{1}
$$
This strengthens the $.18838$ in [cycle bias (13)](cycle-bias.md) with the omission refinement of [label cycles (13)](label-cycles.md). One may always replace $P$ by $.60e$. We make no assertion about the missing centre based on this bound.

## 2. A local cost at an input vertex

In the first orientation use the cycle $k\to i\to j\to k$ at symbol $t$ and signs $s_1,s_2,s_3$ of [cycle bias §2](cycle-bias.md). Write $M=(s_1+s_2+s_3)/3$ and put
$$
       \epsilon_i=\mathbb E[|M|-1/3\mid i],\qquad
       q_X=\Pr(s_1=s_2)=1/3+\mathbb E_i\epsilon_i+o(1).
$$
The last equality follows by rotation, since the fraction of agreeing pairs is exactly $|M|$. All vertex averages below are uniform. The vertex law from cycles has vanishing total variation error from this, by the cycle and arc degree estimates there. Use zero at empty fibres.

Let $d_{ij}$ be the antisymmetrization of $m_i(j)=2\mathbb E_b F(i,b)f(j,b)g(j,P_b i)$ clipped to $[-1,1]$. Set
$$
  T_{ij}=\operatorname{sign}d_{ij},\qquad
  D_i=\mathbb E_j |d_{ij}|,\qquad
  c_i^2=\mathbb E_j(1-d_{ij})d_{ij}^2 .
$$
Choose opposite signs on the two orders of every off-diagonal tie using a fixed order. The diagonal can be zero. Thus $T$ is exactly skew. The replacements in $D_i$ cost $o(1)$ in mean by skew and degrees. The signed row mean $\mathbb E_j d_{ij}$ has vanishing absolute mean by the column means of the product on actual cells, as in [hidden centres §2](hidden-centres.md).

We claim in mean positive excess over $i$ that
$$
 \boxed{\quad D_i\le (1+c_i)/6+\epsilon_i,\qquad
                c_i^2\le D_i/3+7\epsilon_i/6.\quad}              \tag{2}
$$

### 2.1. The adjacent signs

The arc law on $(i,j)$ has density $1-d_{ij}$ up to vanishing total variation error against uniform pairs. The incoming arc at $i$ has the opposite tilt after exchanging the two coordinates. Since $\mathbb E[M\mid t,i\to j]=d_{ij}+o_{L^1}(1)$, applying this to both incident arcs gives
$$
  \mathbb E\left[M\frac{T_{ki}+T_{ij}}2\,\middle|\, i\right]
             = D_i+o_{L^1(i)}(1).
$$
Indeed the two densities applied to $|d_{ij}|$ average to one. Each identity conditional on $i$ here can equivalently be tested with an arbitrary bounded vertex weight before taking the limit.

On every cycle, $|(T_{ki}+T_{ij})/2|=(1+T_{ki}T_{ij})/2$. Consequently
$$
 D_i\le \frac{1+\mathbb E[T_{ki}T_{ij}\mid i]}6+\epsilon_i+o_{L^1(i)}(1).
$$
To bound the adjacent moment use the closing-arc cut replacement of [cycle bias §§3,7](cycle-bias.md) with the vertex weight still present. For $d=(i,b_i,t)$ an actual cell write $u_d(j)=f(j,b_i)g(j,t)$, $r_i=\mathbb E_j T_{ij}$ and $b_d=\langle T_{i,\cdot},u_d\rangle$. On fixing $t,i$, remove the closing arc $j\to k$ by its cut bound against the two single-vertex functions. The outgoing density is $4G(j,t)(1-F(j,b_i))$ and the incoming density is $4G(k,t)F(k,b_i)$ up to negligible integrated errors. The two linear terms in each expansion vanish by the two shadow cuts at fixed $i$ as the cell varies. Thus the product of the means is $(r_i-b_d)(-r_i-b_d)=b_d^2-r_i^2$ up to vanishing absolute cell mean error. The vertex-cell law can be replaced by a uniform vertex and then a uniform cell there by degree concentration.

The positive operator $P_i=\mathbb E_{d\mid i}u_d\otimes u_d$ has Hilbert–Schmidt norm $c_i+o_{L^1(i)}(1)$ by [angle Gram (5)](angle-gram.md) with the square test. Hence
$$
     \mathbb E[T_{ki}T_{ij}\mid i]
        \le \langle T_{i,\cdot},P_i T_{i,\cdot}\rangle+o_{L^1(i)}(1)
        \le c_i+o_{L^1(i)}(1).
$$
This proves the first inequality in (2). The bound does not require the row mean of the sign to be small.

### 2.2. The tilted moment

Conditional Jensen on the outgoing arc gives
$$
        \mathbb E_j(1-d_{ij})(|d_{ij}|-1/3)_+
                         \le\epsilon_i+o_{L^1(i)}(1),
$$
since $|M|\in\{1/3,1\}$. For $-1\le d\le1$ the following inequality is pointwise,
$$
  (1-d)d^2-|d|/3+d/9
                \le \tfrac76(1-d)(|d|-1/3)_+.                    \tag{3}
$$
For $d=u\ge0$ the left side is $u(u-1/3)(2/3-u)$, and for $d=-u\le0$ it is $u(u-1/3)(u+4/3)$. Both are nonpositive through $u=1/3$. Above this threshold use $u(2/3-u)\le (7/6)(1-u)$ and $u(u+4/3)\le(7/6)(1+u)$, the latter by factoring the difference as $(1-u)(u+7/6)$. The signed linear term vanishes in absolute row mean. This gives the second inequality in (2). All these arguments apply in the transposed direction as well.


## 3. A scalar inequality with variable price

If $D,c,\epsilon\ge0$ obey (2) exactly, then for any $0\le w\le4/5$,
$$
        wD-\epsilon
           \le wD_*+\tfrac14(w-3/5)_+^2 .                        \tag{4}
$$
This is a price on a vertex and is unrelated to the occurrence weights. To check it, observe that $c_*^2=(1+c_*)/18$. If $c\le c_*$ then $wD-\epsilon\le wD_*$. Otherwise set $s=c-c_*>0$. Eliminating $D$ gives
$$
   \epsilon\ge\tfrac23\left(c^2-(1+c)/18\right)
          =(\sqrt{73}/27)s+\tfrac23s^2
          \ge .31s+\tfrac23s^2.
$$
It follows that
$$
   w(D-D_*)-\epsilon
      \le \big(w/6-.31(1-w)\big)s-\tfrac23(1-w)s^2.
$$
The linear coefficient is negative at $w=3/5$ and for smaller $w$. On $[3/5,4/5]$ it is at most $(107/300)(w-3/5)$ by interpolation from the two endpoints. The quadratic loss is at least $2s^2/15$, and $(15/8)(107/300)^2<1/4$. Completing the square proves (4). The same argument with vanishing mean errors in (2) incurs vanishing mean positive excess in (4), uniformly in the prices. Indeed these errors are added with bounded coefficients in the elimination step.

## 4. Paying both median profiles

Let $\mathcal V$ consist of $v$ with values in $[0,1]$ satisfying
$$
       \mathbb E v\le 3/5,\qquad
       \mathbb E(v-3/5)^2\le2(3/5-\mathbb E v).                   \tag{5}
$$
The median profiles of [median tilts §2](median-tilts.md) satisfy this up to vanishing errors. Indeed $h=\mathbb E v^2\le1-(1+m)^2/4+o(1)$ where $m=\mathbb E v$. The tangent at $3/5$ gives $h+.8m\le.84+o(1)$, equivalent to the second inequality. One can shrink by a factor $1-o(1)$ to ensure the exact constraints, since both have strict slack at zero.

For every $a$ maximize $\mathbb E_z v(z)(D_a+D'_z)/2$ on this set, writing the maximizer as $v_X(a,z)$. Define $v_Z(z,a)$ by the transposed maximization. Each orientation separately gives, with $S_R=\mathbb E w_\tau Q_\tau$,
$$
   S_R\le \tfrac12\mathbb E_{a,z} v_X(a,z)(D_a+D'_z)
                  +P(e,r_D)+2.867\sqrt{p\theta}+o(1),             \tag{6}
$$
and likewise for $v_Z$. This is precisely the row bin proof of [cycle bias (11)](cycle-bias.md) with the smaller omitted charge of [label cycles §7.1](label-cycles.md). To specify the substitution, bin the new row maximum, $D_a$, the original row retention and normalized entropy as in that proof, together with the omitted profile mean and net. On a violating bin the row retention is bounded below. The actual median profile in that bin can be rescaled into (5), so its cost for the full baseline on any bin row is at most the new row maximum up to vanishing error and the bin mesh. Use the actual, unscaled profile for the omitted charge by label cycles (9). The same cutoff and entropy bound apply. The $L^1$ errors from clipping and skew in the two row means cost $o(1)$ in the averaged maxima by boundedness. The omitted disagreement mean is the same in both orientations by relabelling the matching at $b$. The maximizers here need no common posterior law.

For each of the two input parts let $m_i$ denote the **row average of its own profile** and $V_i$ the **column average of the other profile** at that vertex. Put
$$
      w_i=(m_i+V_i)/2,\qquad
      \bar v=(\mathbb E v_X+\mathbb E v_Z)/2 .
$$
For the remainder of this section brackets denote the equal mixture of the two uniform vertex laws. Then $\langle w_i\rangle=\bar v\le3/5$, $w_i\le4/5$, and
$$
   \left\langle(w_i-3/5)_+^2\right\rangle
       \le \tfrac14\left\langle(V_i-3/5)^2\right\rangle
       \le \tfrac12(3/5-\bar v).                                  \tag{7}
$$
This uses the row cap and Jensen on each column, followed by (5). In particular we need to keep the deficit of the **first** row cost when charging the possibly larger second cost in the opposite orientation.

Average (6) and its transpose. The bias term becomes exactly $\langle w_iD_i\rangle$. By (4) and (7),
$$
  \langle w_iD_i-\epsilon_i\rangle
       \le D_*\bar v+\tfrac18(3/5-\bar v)+o(1)
       \le \tfrac35D_*+o(1).
$$
Here $D_*>1/6$. By [cycle bias (5)](cycle-bias.md), $\mathbb E Q_\tau=1/3+\langle\epsilon_i\rangle+o(1)$. Subtracting the averaged upper bound proves (1). Neither the conditional sign test nor the moment estimate was applied to the law after deleting occurrences.


## 5. Multiplicity and score thresholds

Take $T=\lfloor C v_*^\gamma\rfloor$ at any fixed $C>0$ and use $w_\tau=\min(1,T/m)$ at every tip, with $m$ its full multiplicity. Then $\theta\le p(\gamma+o(1))$. All the following fractions concern arbitrary occurrence deletions from the **original** list, and every conclusion gives a positive original fraction with **remaining** multiplicity strictly above $T$. When a score is specified, the same survivors have $Q_\tau>k$.

First, the simpler inequality using $P\le.60e$ and the mean positive excess bound at $1$ yields the unscored conclusion whenever
$$
   0\le\delta<A_*/1.60,\qquad
   0\le\gamma<\left(\frac{A_*-1.60\delta}{2.867(1-\delta)}\right)^2 .
$$
Some examples $(\delta,\gamma)$ are $(0,1/193)$, $(.05,1/462)$, $(.10,1/3040)$, $(.12,1/29000)$, $(.125,1/136000)$ and $(.129,1/36000000)$. In particular $n^{-3}\sum_\omega m(\omega)^2=O(v_*^{1/193})$ suffices for $\liminf K_+>0$ under the half-regime subcubic hypothesis, by increasing the exponent slightly on a contrary subsequence.

For stronger deletion ranges use [tip costs (15)–(19)](tip-costs.md). Its second inequality in (15) holds by (1) with $A=.206822$ and $b_0=2.867\sqrt\gamma$. Its first inequality only uses the retained profile and is unchanged. For the unscored case use (19) with $(1000x,1000y,1000z_0)=(262,825,650)$ in general and $(289,793,587)$ at $N=O(n^2)$. The latter uses the $7/9$ upper tail from [label cycles §6.2](label-cycles.md). Strict lower bounds on $\liminf e$ are as follows.

| $\gamma$ | $N=o(n^3)$ | $N=O(n^2)$ |
| --- | --- | --- |
| $1/10^{10}$ | $.13402$ | $.15804$ |
| $1/10^6$ | $.13236$ | $.15608$ |
| $1/40000$ | $.12555$ | $.14809$ |
| $1/10000$ | $.11690$ | $.13788$ |

For scored costs take $\gamma=1/10^6$. The parameter triple is $(1000x,1000y,1000t)$ of tip costs (17). The last two columns give strict lower bounds on $\liminf C_T/M_0$.

| $k$ | parameters | $N=o(n^3)$ | $N=O(n^2)$ |
| --- | --- | --- | --- |
| $1/20$ | $515,467,89$ | $.05943$ | $.07758$ |
| $1/10$ | $535,426,174$ | $.04250$ | $.05644$ |
| $4/35$ | $540,418,200$ | $.03711$ | $.04954$ |
| $3/20$ | $555,389,260$ | $.02237$ | $.03029$ |
| $9/50$ | $568,361,310$ | $.00843$ | $.01157$ |
| $19/100$ | $571,362,331$ | $.00342$ | $.00472$ |
| $49/250$ | $573,348,339$ | $.00033$ | $.00046$ |

Indeed for $u_0=1$ or $7/9$, (17) gives a lower bound $J-o(1)$ on $\mathbb E(1-w_\tau)(Q_\tau-k)$. This quantity is at most $(u_0-k)C_T/M_0+o(1)$ since $Q_\tau$ is constant at a tip and the excess past $u_0$ is negligible. Here $C_T$ sums $(m-T)_+$ over just the high-score tips. In the unscored case $C_T/M_0=e$. In each table [tip costs (1)](tip-costs.md) applies through the displayed deletion fraction because the numerical comparison is strict.

[DATA] [Checks](check_vertex_signs.py) include 32 adjacent cases, 6,001 tilted values, 2,306 paired vertex loads, 280 pairs of profiles of possibly different sizes, and the 28 strict arithmetic margins above. The proof of (3) and (4) on intervals uses the factorizations and quadratic bounds above. The checks use exact rational arithmetic for the inequalities. No finite computation here proves the limiting statements or constructs a half-regime example. The quarter-deletion problem remains open without supplementary conditions.

