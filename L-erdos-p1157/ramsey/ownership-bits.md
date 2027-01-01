# A bit test for two line matrices

[Local proof in the deterministic [pair optimization](pair-ownership.md), provisional.] Suppose that, after alignment, the **line sums** of the point matrices use at most two values. Then for the pair price on growing binary spaces,
$$
 \begin{array}{ll}
  C\ge .8037-o(1) & \text{one matrix, or two with three-cycle ratio},\\
  C\ge .8-o(1)    & \text{two with transposition ratio}.
 \end{array}                                                       \tag{1}
$$
This includes the two types of upper examples in [ownership overlap §4](ownership-overlap.md). It does not improve the general lower bound without the two-value assumption. In particular a separate global argument would be needed to apply (1) merely from having two matrices on each Fano plane.

## 1. Signed autocorrelations

Use the full space including zero, defining $M(0)$ to be one allowed matrix. Give the origin an arbitrary offset and colour. At every pair of points $x,x+u$ of intrafibre colour $i$ define the **error letter**
$$
             e_i(x,u)=g_i(x)+g_i(x+u)+g_i(u),\qquad g_i=f+Mi.
$$
Write $t_{i,e}(u)$ for the probability of such a pair with error $e$ over the starting point $x$. As in ownership overlap put $t_i=\sum_e t_{i,e}$, $d_i=t_i-t_{i,0}$, $t=\sum t_i$, $d=\sum d_i$, $D=\mathbb E d$, $\alpha_i=\Pr(a=i)$, $P=\sum\alpha_i^2$ and $v=P-1/4$. Thus $3P+2D=C+o(1)$.

For a nonzero binary functional $\lambda$ and distinct $i,j$ assume
$$
          \lambda M_L(i+j)=1\quad\text{for every line }L.            \tag{2}
$$
Here $M_L$ denotes a line sum. Then $1+\lambda M(x)(i+j)$ is linear, including at the origin. In fact it sums to zero on every line and vanishes at zero. Put $p_i=\sum_{\lambda e=1}t_{i,e}$ for this test. Then $t_i-2p_i=(-1)^{\lambda g_i(u)}R_i(u)$ for the autocorrelation $R_i$ of $1_{a=i}(-1)^{\lambda g_i}$. It follows that
$$
 \mathbb E (t_i-2p_i)(t_j-2p_j)\le0,\qquad
 \mathbb E[p_it_j+p_jt_i-2p_ip_j]\ge\tfrac12\mathbb E t_i t_j.       \tag{3}
$$
The first expectation is minus a Fourier coefficient of $R_i R_j$, nonnegative before negating by Parseval and convolution. In particular this tests each bit on the same pair law, including differences of high multiplicity.

Sum (3) over the chosen tests and denote the sum inside its left bracket by $F$. At any fixed difference the expression is affine separately in the distribution of the error letter within each class, at fixed $t_i$. For a linear price in $d$ with $t_i$ fixed we may therefore check only corners, where each class of positive mass uses one error letter. The summand for a pair then equals $t_i t_j$ exactly when the two error bits differ, and zero otherwise.

## 2. Three-cycle ratio or one matrix

For each pair choose the unique functional taking value one on both images of $i+j$. The images are distinct nonzero letters, and as $i+j$ varies the three functionals are distinct. In the one-matrix case adjoin an unused matrix of three-cycle ratio to choose the tests. As in ownership overlap (2),
$$
 \mathbb E F\ge (P^2-\sum_i\alpha_i^4)/4
          +\gamma\,\mathbb E(t-P)^2,\qquad \gamma=5/48 .
$$
We can assume $v\le .0537/3$. Then $P^2-\sum_i\alpha_i^4\ge3/64$. To see this, for deviations $c_i=\alpha_i-1/4$ use $\sum c_i^3\le v^{3/2}/\sqrt3$ and $\sum c_i^4\le v^2$. The cubic follows from the parametrization in ownership overlap §1, where the sum of cubes is $24xyz$ and $v=4(x^2+y^2+z^2)$. The excess after expansion is at least $(1/8-\sqrt{v/3})v$.

At a corner each failing class hits two of its three incident tests. Hence $F\le d(1/2+\sqrt v)$ since the sum of any two masses is at most $1/2+\sqrt v$. No edge with two correct ends contributes. With one to three failing classes, the bound in ownership overlap §2 gives $F\le dt-(2/3)d^2$. With all four failing, $d=t$ and $F\le3t^2/8$ suffices. In the first case put $z=F/d$ when $d>0$. Then
$$
 \gamma(t-P)^2/d\ge (8\gamma/3)(z-P)_+
$$
by $t\ge z+2d/3$ and the arithmetic-geometric mean inequality for $z>P$. Thus in all cases
$$
 F-\gamma(t-P)^2\le d L,\qquad
 L=\tfrac{13}{18}(1/2+\sqrt v)+\tfrac5{18}P
     =\tfrac{31}{72}+\tfrac{13}{18}\sqrt v+\tfrac5{18}v .
$$
This inequality extends from corners by separate affinity. Consequently $2D\ge3/(128 L)$. With $\delta=.0537$, the product $(\delta-3v)L$ is below $3/128$ by dropping the negative cubic and quartic in $\sqrt v$ and completing the square. This proves the first bound of (1).

## 3. Transposition ratio

There is a single nonzero direction $h$ with coincident images $z$ under the two matrices. Pair the four colours into two groups of size two by translation by $h$. On the four cross pairs use the functional vanishing on $z$, denoted $\lambda_0$. On each within-group pair use **both** other nonzero functionals. All eight tests satisfy (2). Write the groups in order as $1,2$ and $3,4$.

For four numbers $x_i$ of sum zero, put $H=\sum_i x_i^2$. Then
$$
   (x_1^2-x_2^2)^2+(x_3^2-x_4^2)^2
    =(x_1+x_2)^2(2H-2(x_1+x_2)^2)\le H^2/2.
$$
Thus the weight-two within-group comparison on the right of (3), summed over the pairs and evaluated at Fourier frequencies of $1_{a=i}$, gives
$$
 \mathbb E F\ge
    [P^2-(\alpha_1^2-\alpha_2^2)^2-(\alpha_3^2-\alpha_4^2)^2]/4
             +\tfrac18\mathbb E(t-P)^2 .
$$
The numerator is at least $1/16-2v^{3/2}-v^2$, since the two squared differences of masses sum to at most $2v$, and each group mass is at most $1/2+\sqrt v$.

Let $a$ be the total mass of errors equal to $z$ and $b$ the mass of errors detected by $\lambda_0$, so $a+b=d$. The former charge only the partner, twice. Each of the latter charges all three neighbours once. From the latter charge subtract twice the product of the $b$ masses in opposite groups, due to double hits on cross pairs. Also subtract the self terms, at least the sum of the squares of the individual $b$ masses. For group totals $b',b''$ the subtraction is at least $((b')^2+(b'')^2)/2+2b'b''\ge b^2/2$. This gives
$$
    F\le 2\max_i\alpha_i\, a+ bt-b^2/2 .
$$
In particular
$$
 F-(t-P)^2/8\le
   \max\{1/2+\sqrt{3v},(1+P)/2\}\,d\le (5/8+6v)d.
$$
Here $b^2/2+(t-P)^2/8\ge b|t-P|/2$, and the largest deviation from $1/4$ is at most $\sqrt{3v}/2$. For $v\le1/60$,
$$
 2(1/20-3v)(5/8+6v)\le1/16-2v^{3/2}-v^2
$$
by $2\sqrt v+v\le1$ and expansion. This proves the second bound of (1). Larger $v$ is immediate from the baseline $3P$.

## 4. Sparse exceptional lines

One can keep the actual matrix rule everywhere. Fix two candidate matrices $A,B$ of the indicated ratio type. Suppose the proportion of lines with matrix outside these two is $\eta<1/4$. Put
$$
          \psi(q)=\frac{1-\sqrt{1-8q/3}}4 .
$$
For each of our tests let $q_{\lambda,h}$ be the fraction of all lines with $\lambda M_L h=0$, where $h=i+j$. In particular $q_{\lambda,h}\le\eta$. Then (1) continues to hold with losses at most
$$
  \begin{array}{ll}
   (54/31)\psi(\eta)& \text{three-cycle ratio},\\
   (4/5)\psi(\eta)& \text{transposition ratio}.
  \end{array}                                                       \tag{6}
$$
In (6) one may replace the first loss by
$$
 \frac{144}{31}\frac{\psi(\eta)}{\eta}
   \left(\frac38\eta_{\rm third}+\frac{67}{500}\eta_{\rm other}\right),
 \qquad \eta=\eta_{\rm third}+\eta_{\rm other}>0 ,
$$
where the third matrix has the parity of $A,B$ as permutations of the three letters, and the other matrices have opposite parity.

**Proof.** Extend the matrix at zero by $A$, and use the exact full-pair failure probability $q\le q_{\lambda,h}$ for the additivity test of $1+\lambda M(x)h$. For its sign function $\phi$, $\sum_\xi\hat\phi(\xi)^3=1-2q$. A coefficient is at least $1-2q$ by Parseval. The sign therefore differs from a character on fraction $s\le q<1/4$. Up to multiplying by that character, a failed triple has an odd number of points in the exceptional set. Pairwise independence gives $q\ge3s-6s^2$, hence $s\le\psi(q_{\lambda,h})$. This step compares a scalar test to a character separately for each direction. No common matrix repair is asserted.

Replacing this sign by the character in the first part of (3) loses at most $2s\alpha_i\alpha_j$. Thus the total error to subtract from the lower bound on $\mathbb E F$ is at most
$$
     E_*=\sum_{\rm tests}\alpha_i\alpha_j\psi(q_{\lambda,i+j}).
$$
The pointwise prices are unchanged. The price bound for $C$ loses at most $2E_*/L$ with $L$ as in §2 or $L=5/8+6v$ in §3. Only the regime $3P$ below the targeted baseline needs this comparison.

For a three-cycle ratio the sum of all weights is $(1-P)/2\le3/8$. This proves the first assertion. For the refinement use $\psi(q)\le(q/\eta)\psi(\eta)$ by convexity. A matrix of the other parity agrees with each candidate on a different direction, failing just the remaining direction. Its two failed colour pairs are disjoint and have total weight at most $P/2\le67/500$ in the required regime. The third matrix fails every test.

For a transposition ratio an outside matrix moves the common image of the distinguished direction. Hence both within-group pairs fail one test each. Among the two cross directions exactly one is sent to that common image, so one matching of cross pairs also fails. The failed pairs form a four-cycle. Their weights sum to the product of the masses of its two vertex parts, at most $1/4$. Averaging and using the same convexity bound gives $E_*\le\psi(\eta)/4$, proving (6).

In particular, at one percent exceptional lines both lower bounds remain strictly above the unrestricted estimate of [ownership overlap (1)](ownership-overlap.md). The [checks](check_ownership_bits.py) include all ordered choices of the two matrices, failures of each possible third matrix, corner tests, and finite comparison examples with matrix-valued linear shears.
