# Quadratic nonsails under relabelling of a single part

[Provisional local proof conditional on the structural and concentration inputs of [fibre nonsails §§1–3](fibre-nonsails.md).] On the binary-projective three-tag bases put $N=3(2^d-1)$ and count unordered monochromatic seven-point nonsails $B$ in a complete four-colouring. No condition on sails is imposed. The following lower bounds hold simultaneously for all colourings with high probability. One part on every line is designated in advance. The relabellings on different lines are independent.

| Law on the designated part | Lower bound for $B/N^2$ up to $o(1)$ |
|---|---:|
| Uniform single images | $611/168960$ |
| Uniform permutation | $467/46656$ |

These strengthen $1/432$ and $1/162$, respectively. Under independent uniform Latin tables use the stronger [ownership overlap](ownership-overlap.md) instead. We make no optimality claim in this note.

## 1. Two line prices

Use the global normalization of [four-palette §8](four-palette.md). Each point $x$ has an intrafibre colour $a(x)$ and a chart bit $s(x)$. The colours come in two fixed groups of two. Write $b(i)$ for the group bit of colour $i$ and $b_x=b(a(x))$. In the second group only, the physical chart at $x$ is changed by a fixed transposition if $s(x)=1$. Constant charts are included by setting all pattern bits to zero. The four line constants are distinct. The owner of a line is its unique colour with zero constant.

On a base line, classify its three pairs as follows.

| Relation | Same chart bit | Different chart bits |
|---|---|---|
| Same colour | E | F |
| Same group, different colours | G | H |
| Different groups | I | J |

Letters in a line type can be permuted. Let $D_L$ count same-colour pairs whose colour is not the owner. Let $Q_L$ count same-colour pairs $x,y$ violating
$$
             b_{x+y}=b_x+s(x)+s(y) \quad\text{in }\mathbb F_2.    \tag{1}
$$
This is an auxiliary equation for the intrafibre colours and chart bits, with no assumption that the functions are additive.

Write $l$ for the expected local nonsails on the line. In the first model,
$$
  3l\ \ge\ \sum_{\text{pairs}}w_{\rm type}+Q_L/2,\qquad
  (w_E,w_F,w_G,w_H,w_I,w_J)=(1,1/2,1/2,1/2,-1/4,-1/4).             \tag{2}
$$
In the second model,
$$
  6l\ \ge\ 3+\#E-\#F+(14/3)D_L+
    4\,1_{\rm EFF}+2\,1_{\rm FGH}+1_{\rm three\ colours}.          \tag{3}
$$
Here and below local counts are for the repaired rules, with the original intrafibre colours. The physical transfer loses only $o(N^2)$ in the lower direction as in fibre nonsails §3.

For verification, the following are minima computed after relaxing any further constraints on the owner and the signs. The columns give $3l$ at a fixed parity and $6l$ for uniform parity on the designated part, respectively. In either case the translation is uniform. The last two columns, where applicable, are for a failed repeated colour. On a monochromatic line such a failure counts three pairs.

| Type | No failure, fixed | No failure, uniform | Failure, fixed | Failure, uniform |
|---|---:|---:|---:|---:|
| EEE | 3 | 6 | 6 | 20 |
| EFF | 3 | 6 | 6 | 20 |
| EGG, EHH, EII | 2 | 4 | 2 | 10 |
| EJJ | 2 | 4 | 2 | 9 |
| FGH | 2 | 4 | 2 | 10 |
| FIJ | 0 | 2 | 2 | 8 |
| GII | 0 | 6 | | |
| GJJ, HIJ | 0 | 4 | | |

One can reproduce the table by giving a triple arbitrary reference signs and adding the chart bits in the second colour group. Apply the single-block and pair costs of fibre nonsails §2 for each colour separately. For uniform parity average over flipping the sign at the designated role. Minimize over reference signs, the designated role and owners with the specified failure status. In (1), the types EFF, EII, EJJ and FGH have respectively two, one, one and one violations, with zero elsewhere. This proves both inequalities by the table. The [checker](check_chart_prices.py) instead enumerates four-subsets of the nine-point system, verifies insensitivity to the choice of nonzero letter, and tests both inequalities for each input before minimizing. All charges refer to the same actual sign triple.

## 2. A signed comparison between the two groups

Take full-space probabilities. Assign zero arbitrarily and ignore the $o(1)$ from line degeneracies, or take limits throughout. Let $\rho_b$ be the mass of group $b$, let $\alpha_i$ be the mass of colour $i$, and put $p_b=\sum_{i:b(i)=b}\alpha_i^2$. For a difference $u$ let $T_b(u)$ count, in probability over $x$, the event that $x,x+u$ have the same colour in group $b$. Write $Q_b(u)$ for the subevent violating (1). Thus
$$
 T_b-2Q_b=(-1)^{b+b_u} R_b,\qquad
 R_b(u)=\sum_{i:b(i)=b}\mathbb E_x f_i(x)f_i(x+u),\qquad
 f_i(x)=1_{a(x)=i}(-1)^{s(x)} .
$$
Each autocorrelation has nonnegative Fourier coefficients. Parseval gives
$\mathbb E (T_0-2Q_0)(T_1-2Q_1)=-\mathbb E R_0 R_1\le0$.
Similarly $\mathbb E T_0T_1\ge p_0p_1$ by keeping just the trivial frequency. Consequently, with $Q=\mathbb E(Q_0+Q_1)$ and $h=\max_b\rho_b-1/2$,
$$
 \max_b\rho_b\ Q
 \ \ge\ \mathbb E[Q_0T_1+T_0Q_1-2Q_0Q_1]
 \ \ge\ p_0p_1/2
 \ \ge\ \rho_0^2\rho_1^2/8 .
$$
Here $T_b\le\rho_b$. The same-name mass $\Pr(\mathrm E)$ is at least $(\rho_0^2+\rho_1^2)/4$ by Cauchy in each group. Put $R=\rho_0^2+\rho_1^2$. A random pair of a random line is a uniform pair, so (2) gives
$$
 \begin{aligned}
 \mathbb E l &\ge -1/4+3R/4+\Pr(\mathrm E)/2+Q/2\\
 &\ge 3/16+7h^2/4+(1/2+h)(1/2-h)^2/16\\
 &\ge 25/128-h/64+(55/32)h^2 \ge 25/128-1/28160.
 \end{aligned}
$$
Divide by 54 to obtain the first bound.

## 3. Uniform permutation on one part

Put $P=\sum_i\alpha_i^2$, $r=\max_i\alpha_i$ and let $D$ be the equal-colour failure probability of [pair ownership](pair-ownership.md). Let $H_i$ be the squared difference of the two masses of colour $i$ separated by chart bit, and $H=\sum H_i$. Thus $\Pr(\mathrm E)-\Pr(\mathrm F)=H$. Write $m,g$ for the probabilities of EFF and FGH. The fraction of three-colour lines is at least $(1-3P)_+$ by the union bound. Equation (3) gives
$$
 \mathbb E l\ge\frac12+\frac H2+\frac{2m+g}3+
             \frac73 D+\frac{(1-3P)_+}6 .
$$
We show the terms after $1/2$ pay at least $35/864$.

### 3.1 No colour above half

For $r\le1/2$, [ownership overlap §§1–2](ownership-overlap.md) gives
$$
     D\ge \frac{P^2-\sum_i\alpha_i^4}{2(1+P)} .
$$
Indeed, in that notation $F\le dt-(5/8)d^2$ at each difference, by summing the products and using four classes. Hence
$F-(5/48)(t-P)^2\le d(t-\frac12|t-P|)\le d(1+P)/2$.
Use (2) of that note. On $0\le x\le1/2$,
$$
            (x-1/2)(x-1/6)^2(x+5/6)\le0.
$$
Summing over the four masses gives $P^2-\sum_i\alpha_i^4\ge z(P)=17/432+(P-1/4)^2$. Thus the gain over $1/2$ is at least
$$
             \frac76\frac{z(P)}{1+P} + \frac{(1-3P)_+}6 .
$$
On $[1/4,1/3]$ the derivative of the first term is at most $(7/6)(1/6)/(5/4)<1/2$. Above $1/3$ it is positive since $(1+P)z'-z$ is increasing and already positive at $1/3$. Substitution gives $35/864$.

### 3.2 A colour of mass at least half

Split a largest colour into $A,B'$ by chart bit, with masses $a,b'$ and $a+b'=r$. Let $T$ be the opposite group of mass $t$. Write
$$
 K=\Pr(x\in A,\ y\in B',\ x+y\in T).
$$
On each FIJ line with this repeated colour, exactly one of the six ordered choices contributes to $K$. Thus the fraction of these lines is $6K$. An F pair of this colour outside FIJ occurs on EFF or FGH. The mean number of F pairs of this colour per line is $6ab'$. Consequently
$$
   \frac H2+\frac{2m+g}3\ge (a-b')^2/2+2(ab'-K)=r^2/2-2K.          \tag{4}
$$

Here the disjointness of **all three sets** yields the useful estimate
$$
    K\le \frac{r^2 t}4 +\frac4{45}
                     \left(r-r^2/2+t-t^2\right).                    \tag{5}
$$
In the product of their three real normalized Fourier coefficients at a nonzero frequency, two coefficients have the same weak sign. Their absolute values $u,v$ satisfy $u+v\le1/2$ since the sets are disjoint on the relevant half of the character. For the third absolute value $w$,
$$
 \frac{uvw}{u^2+v^2+w^2}
 \le\frac{uv}{2\sqrt{u^2+v^2}}
 \le\frac{\sqrt{uv}}{2\sqrt{2}}\le\frac1{8\sqrt{2}}<\frac4{45}
$$
with zero products harmless. Sum by Parseval, using $a^2+(b')^2\ge r^2/2$. The trivial coefficient contributes $ab't\le r^2t/4$, proving (5).

Sum [pair ownership (5)](pair-ownership.md) after multiplying by $\alpha_i\alpha_j$, taking $i$ the large colour and $j$ each other colour. The left side becomes $(1-r)D_i+r\sum_{j\ne i} D_j\le rD$. Zero masses can be omitted. This gives
$$
                  D\ge \frac r2\big((1-r-t)^2+t^2/2\big).
$$
Keep one quarter of (4), since its left side is nonnegative. By (5) the gain is at least
$$
 \frac{7r}{6}\big((1-r-t)^2+t^2/2\big)
       +\frac14\left[\frac{r^2(1-t)}2-
                \frac8{45}(r-r^2/2+t-t^2)\right].
$$
Subtract $35/864$ and write this quadratic as $A_2t^2+A_1t+A_0$. Here $A_2=7r/4+2/45>0$. With $y=r-1/2$,
$$
 4A_2 A_0-A_1^2=\frac{1661}{248832}
    -\frac{5209}{259200}y-\frac{8051}{259200}y^2
    +\frac{7733}{4320}y^3+\frac{1895}{576}y^4>0.
$$
For $0\le y\le3/20$ the constant covers the negative terms. For $y\ge3/20$ the cubic covers them by dividing by $y^3$. This proves the claim. Finally $(1/2+35/864)/54=467/46656$.

The [checker](check_chart_prices.py) also verifies the polynomial and numerical comparisons exactly. These arguments use only the global chart classification and the uniform comparison for bounded local counts. They do not require the sharp conditional sail theorem.
