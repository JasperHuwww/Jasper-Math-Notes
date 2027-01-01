# Common owners and resampling the third specification

[Provisional hand proof and exact finite certificates.] Use the binary-projective three-tag systems, $N=3(2^d-1)$, four colours, ordinary pair-sign discrepancy tending to zero, and count unordered monochromatic seven-point nonsails without a sail constraint. Subject to the structural reduction in [quotient schedules](quotient-schedules.md), the following intervals hold for the respective optimal limiting coefficients in units of $B/N^2$. The upper examples are in [weighted schedules](weighted-schedules.md). The last two decimal expressions in that note are rounded. The table here rounds algebraic upper bounds upwards.

| Initial table and independent relabelling | Lower | Upper |
|---|---:|---:|
| Uniform translations | $5/432$ | $.01832905$ |
| Uniform permutation with free designation | $7/432$ | $.02289408$ |
| Uniform permutation with worst preassigned designation | $21029/972000$ | $215/8748$ |

The second lower bound applies to **all** designations. In the last row the lower bound is for any designation satisfying the triple-test hypothesis (1) of quotient schedules, including typical independent uniform designations. The upper construction works for any preassigned designation. Ordinary cut discrepancy of the sign field alone is not being used to assert the additional property of the designation.

## 1. Line inequalities

Use the finite programs of quotient schedules §2 and the simultaneous coordinates of [quotient variation §1](quotient-variation.md). Take $k\to\infty$ and all $o(1)$ errors in this note are in that dimension until transferring the limiting constants. Let the intrafibre colour be $a\in\{0,1,2,3\}$, group $b=\lfloor a/2\rfloor$, low bit $l=a\bmod2$, chart bit $s$. All three letters on a line are drawn before pricing its options. Call their common owner $o$. Let $C$ be **six times** the expected local price conditional on the letters and one option. In the worst designation program draw one option for each possible designated role from its corresponding conditional distribution and add the three values of $C$. Denote this total by $W$. For the other two programs put $W=C$. The designation law given a supported triple in the worst program is uniform. Thus $W$ has mean $18 L_k$ for a minimizing program in that case, and $6 L_k$ in the other two. The three draws need not describe three simultaneous physical experiments. Keeping their common letters and owner is essential.

In the translation and free problems let $e_{ij}$ be the pair-sign coordinate on positions $i,j$ of the option. In the worst problem take the surviving sign for the draw designating the remaining position $r$. Each pair sign has mean zero conditional on its two endpoint specifications. In the worst case this uses the factor three in quotient schedules §2.

Classify a pair by same colour, distinct colours in the same group, or different groups. Within each relation take equal and different chart bits in that order. This gives types E,F,G,H,I,J. Sum the pair signs by their types in a vector $Z$ of length six, multiplying by $(-1)^{b_i(s_i+s_j)}$ when the groups agree. The entry for J will always have coefficient zero. Let $\Phi$ be the sum over the three pairs of
$$
     \left(g,\ {\bf1}_{g=1}p,\ h,\ gh,\ {\bf1}_{g=1}hp\right),
 \quad g=(-1)^{b_i+b_j},\quad p=(-1)^{l_i+l_j},\quad h=(-1)^{s_i+s_j}.
$$
For the worst program define $U$ by counting the following pairs with $a_i=a_j$.
* If $b_r=b_i$, charge one when the sign in their common colour chart is negative.
* If $b_r\ne b_i$, charge one when $o\ne a_i$, regardless of the sign.

Set $U=0$ in the other programs. Then
$$
          8W\ge c+w\cdot Z+v\cdot\Phi+10U                         \tag{1}
$$
with the following integer data.

| Program | $c$ | $w$ | $v$ |
|---|---:|---|---|
| Translations | 30 | $(0,24,-24,0,-24,0)$ | $(2,4,0,0,0)$ |
| Free | 42 | $(24,24,0,0,16,0)$ | $(6,4,0,0,0)$ |
| Worst | 168 | $(63,59,-1,-1,2,0)$ | $(16,23,1,0,1)$ |

**Finite proof.** [The checker](check_line_dual.py) enumerates the $8^3$ ordered name triples and four owners and uses the physical nine-point price via the actual four-subsets in [fibre nonsails](check_fibre_nonsails.py). There are four translation options, six free options and eight choices of signs for the three surviving pairs. It checks all 36,864 inequalities, including those with repeated names. The exploratory [linear program](line_dual.py) is not needed to verify (1).

In expectation $Z$ vanishes. Every coordinate of $\Phi$ is nonnegative in mean up to $o(1)$, since each is a sum of products of a unary function with itself, sampling pairs without replacement. For the two coordinates restricted to one group, sum the two corresponding squares with group indicators. This proves the first two lower bounds after division by $8\cdot324$. In the third case write $\alpha_i$ for the unconditional mass of colour $i$ and use pairs of colours $(i,j)=(0,1),(2,3)$. Set $\rho_b=\alpha_{2b}+\alpha_{2b+1}$. Then
$$
 \mathbb E W\ge21+6(\rho_0-\rho_1)^2+
         \frac{69}8\sum_b(\alpha_{2b}-\alpha_{2b+1})^2
                      +\frac54\mathbb E U-o(1).                   \tag{2}
$$

## 2. A common resampling for two colours

Fix $b$ and its two colours $i,j$. Draw an ordinary letter independently at every nonzero position. In addition at every possible third position $z$ draw a fresh auxiliary letter from its own law conditional on having group different from $b$. If the event has probability zero use any supported letter. The auxiliary draws are independent across positions and independent of the ordinary ones. Use the **same auxiliary map** for both $i$ and $j$. For any colour $c$ write $g_c(x)$ for the ordinary omission and $g'_c(z)$ for the auxiliary one. On every line the four sums of the auxiliary omissions are a permutation, by the support condition and simultaneous normalization. In particular two distinct colours cannot both have zero sum there.

For a pair of ordinary endpoints $x,y$ of the same colour $i$, define a failure by
$$
                  g_i(x)+g_i(y)\ne g'_i(x+y).
$$
Let $\overline D_i$ denote the probability, over a uniform ordered pair of distinct nonzero points and these draws, that both endpoints have colour $i$ and this failure occurs. Define $\overline D_j$ with the same auxiliary map. For a fixed ordinary pair of specifications let $r$ be the probability of the opposite group at $z=x+y$ and $d$ the conditional failure probability in the auxiliary trial. When the third point is ordinary, the contribution to $U$ in conditional expectation is at least
$$
               (1/2-r)_+ + r d \ \ge\ d/2 .                      \tag{3}
$$
Indeed the chart-corrected sign is negative with probability $1/2$, and the second event in the definition of $U$ charges every opposite-group failure. This also covers $r=0$. Each line has three pairs, hence
$$
                    \mathbb E U\ge \tfrac32\sum_i\overline D_i .   \tag{4}
$$
The two different groups may use different auxiliary maps.

Apply the translated triangle argument of [pair ownership §2](pair-ownership.md) to these auxiliary failures. For clarity, freeze both maps, let $A_i,A_j$ be the sets of ordinary endpoints of the two colours and join distinct $x,y\in A_i\cap(A_j+w)$ if the auxiliary equations hold both on $x,y$ in colour $i$ and on $x+w,y+w$ in colour $j$. In a triangle, summing the three equations on each side cancels all ordinary readings, giving zero sums of both auxiliary colours on the same line of three nonzero differences. This is impossible. At a fixed difference omit the diagonal as a successful pair, and let $t_i,d_i$ count all and failed pairs of colour $i$ with that difference, in full-space probability over the starting point. With $p_i=|A_i|/2^k$, Mantel's inequality averaged over shifts gives
$$
 p_j\mathbb E d_i+p_i\mathbb E d_j
 \ \ge\ \mathbb E(d_i t_j+d_j t_i-d_i d_j)
 \ \ge\ \tfrac12\mathbb E t_i t_j\ \ge\ \tfrac12 p_i^2p_j^2.
$$
The last step is the second moment of the overlap under the same translation. The diagonal convention costs $O(2^{-k})$. Independence of the ordinary point draws gives $\mathbb E |p_i-\alpha_i|=O(2^{-k/2})$. Averaging, or using the continuous extension by zero when both masses vanish, gives
$$
       \overline D_i+\overline D_j\ge
             \frac{\alpha_i^2\alpha_j^2}{2\max(\alpha_i,\alpha_j)}-o(1).
                                                                    \tag{5}
$$
In particular resampling on the opposite group does not assume that the endpoint laws are uniform on the two groups. Conditioning separately on each endpoint pair with a different auxiliary map would not prove (5).

## 3. Scalar conclusion

For each group write $r=\rho_b$ and $z=|\alpha_i-\alpha_j|$. Combining (2), (4) and (5) gives a term at least
$$
 \frac{69}8z^2+a(r-z)^2(r+z)\ge ar^3-c_*r^4,\qquad
 a=\frac{15}{128},\qquad c_*=\frac{a^2}{4(69/8-a)}
$$
by expanding and completing the square. With $h=\rho_0-\rho_1$, the sum of the two cubes is $(1+3h^2)/4$ and the sum of the fourth powers is at most $(1+7h^2)/8$. The remaining coefficient of $h^2$ is positive. Consequently
$$
     \mathbb E W\ge21+15/512-c_*/8-o(1)>21.029-o(1).
$$
Divide by $18\cdot54=972$ to obtain the stated bound. This uses the conditional means at actual quotient positions, not just ordinary cuts against an arbitrarily chosen function of the sum.
