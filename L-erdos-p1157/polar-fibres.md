# A shared test on the polar factors in the physical fibres

[PROOF, provisional hand proof] The sign comparison in
[polar scales §3](polar-scales.md) gives a requirement on the
*upper edge* of each singular distribution as well as a comparison
of its scales. Here the base can be arbitrary Latin. A price can be
measured on a single part shared by different cells.

## 1. The test

Use the notation of polar scales §3. Form the two positive polar
factors $R^X_{il},R^Y_{il}$ of $f_{il}$, namely
$\sqrt{f_{il}f_{il}^\top},\sqrt{f_{il}^\top f_{il}}$,
and put $u_{il}=\|f_{il}\|_*/\sqrt h$ with the nuclear norm.
Write $P_i^X$ for the projection on **matrices** on the row
fibre from [polar pivots §2](polar-pivots.md), and similarly on
columns. At the arm box $e=(i,j)$ write
$$
 C_e D=\mathbb E_{z\mid B(i,j)} M_z^e D(M_z^e)^\top,\qquad
 C_e^0=P_i^X C_e P_j^Y,\quad
 U_{il}=P_i^X R^X_{il},\qquad V_{kj}=P_j^Y R^Y_{kj}.
$$
The following use three independent uniform indices each.
$$
 \chi_X=\mathbb E_{i,j,l}\|(C_{ij}^0)^* U_{il}\|_F^2,\qquad
 \chi_Y=\mathbb E_{i,j,k}\|C_{ij}^0 V_{kj}\|_F^2 .                  \tag{1}
$$
This independence of the *names* follows also from the stationary
step $(a,b)=((i,l),(k,j))$ of polar scales. For any three of
$i,j,k,l$ the remaining name is uniquely determined by the actual
name equation $B(i,j)=B(k,l)$. Each triple of names has probability
$m^{-3}$. No two physical pivots are resampled in the test on a
step.

Suppose $h\to\infty$ and the mean cut hypotheses there hold. If
$Q_Z=o(n^3)$ then
$$
 \boxed{\quad
 \mathbb E_{a,b}(1/4-u_a u_b/2)_+
                 \le \min(\sqrt{\chi_X},\sqrt{\chi_Y})+o(1),\quad} \tag{2}
$$
and, for the singular values $\sigma_r(a)$ of $f_a$,
$$
 \boxed{\quad
 \left(\mathbb E_{a,b}\frac1h\sum_r
             (\sqrt h\,\sigma_r(a)-2u_b)_+^2\right)^{1/2}
                  \le 2(\sqrt{\chi_X}+\sqrt{\chi_Y})+o(1).\quad}   \tag{3}
$$
Thus even one small test requires $u_a^2$ to have mean at least
$1/2-o(1)$. Two small tests also compare the singular tail on a
board against the nuclear norm on the **opposite** board. If
$u_a^2$ has mean $1/2+o(1)$ and one test is small, then
$u_a=1/\sqrt2+o_{L^2}(1)$. Indeed (2) forces the product to tend
to $1/2$ in $L^1$, and the squared difference tends to zero by
stationarity. If both tests are small as well, the empirical law
of $\sqrt h\,\sigma_r(a)$ tends to equal atoms at $0,\sqrt2$ on
typical boards, by the same second-moment argument as in polar
pivots §3 applied along subsequences.

As in polar scales, fixed violations yield cubic actual counts at
the specified pivot with the cut hypotheses. With only global
$d\ge1/2-o(1)$ they yield $\Omega(n^3/m)$ true four-sets using
at most seven letters, by recovering the cuts in the low-count
alternative. Neither implication uses a seven-slot discrepancy.

## 2. Two diagonal contributions and two remaining terms

For each step take any weights $0\le \rho_r\le\sigma_r(a)$, even
depending on both ends. Use a subscript $\rho$ to replace just
the singular values on $a$, retaining its two singular bases.
Put $r=\|\rho\|_2$. In the two pairs of singular coordinates
Cauchy gives
$$
 |\langle f_{a,\rho}, L_{ab} f_b\rangle|
 \le\sqrt{\langle R^X_{a,\rho},C_e R^Y_b\rangle
                \langle R^X_b,C_{e'} R^Y_{a,\rho}\rangle}.          \tag{4}
$$
Explicitly, one matching coefficient is on left vector $r_1$ of
$a$ and right vector $r_2$ of $b$. The other uses left vector
$r_2$ of $b$ and right vector $r_1$ of $a$. Average their product
with weights $\rho_{r_1}\sigma_{r_2}(b)$ over indices and over
the common label. The sums of squares give exactly (4).

By the projection calculation in polar pivots, each factor has
diagonal contribution $u_{a,\rho}u_b/2$ up to mean absolute
$o(1)$, uniformly in $\rho$. The off-diagonal contributions after
projection have errors $o(1)$ in the same sense and absolute
values at most
$$
        r\|C_e^0 V_b\|_F,\qquad r\|(C_{e'}^0)^* U_b\|_F .           \tag{5}
$$
For the first factor with no truncation one may instead use
$\|(C_e^0)^* U_a\|_F$, and similarly the other way on the second.
Thus with no truncation the arithmetic mean of the two error
bounds has mean at most either $\sqrt{\chi_X}$ or $\sqrt{\chi_Y}$.
Apply the arithmetic-geometric mean inequality to (4), use polar
scales (4) and take positive parts to get (2).

Now choose $\rho_r=(\sigma_r(a)-2u_b/\sqrt h)_+$.
The difference
$\beta\langle f_{a,\rho},f_a\rangle-u_{a,\rho}u_b/2$
is exactly $\beta r^2$ with $\beta=1/4$. The same argument, using
(5) and Cauchy over steps, gives
$$
      \beta\mathbb E r^2
       \le \tfrac12\sqrt{\mathbb E r^2}
                      (\sqrt{\chi_X}+\sqrt{\chi_Y})+o(1).
$$
This proves (3), including when the mean squared tail tends to zero.

## 3. Sufficient conditions without checking each operator norm

One can bound (1) by $\mathbb E_e\|C_e^0\|_{\rm op}^2$.
There is a different sufficient condition via the common row
space of a whole list. Put
$$
 \Lambda_X=\mathbb E_{i,l,l'}\langle U_{il},U_{il'}\rangle^2,\qquad
 K_{\rm loc}=\mathbb E_e\|C_e\|_{S_4}^4,
$$
and likewise on columns. Then
$$
                      \chi_X^2\le K_{\rm loc}\Lambda_X.           \tag{6}
$$
In fact let $D_i=\mathbb E_l |U_{il}\rangle\langle U_{il}|$,
using the matrices as vectors. Then $\mathbb E_i\operatorname{tr}
D_i^2=\Lambda_X$. Pair $D_i$ with $C_e^0(C_e^0)^*$ in
Hilbert-Schmidt norm and apply Cauchy over the boxes. This proves
(6) since projections contract the Schatten norm. One may use
$\mathbb E_e\|C_e^0\|_{S_4}^4$ in place of $K_{\rm loc}$.
By dropping boxes with large fourth moment directly from (1),
tightness in probability of the local moments suffices with
$\Lambda_X=o(1)$. This local condition is separate from the
whole-table bound of [scale returns](scale-returns.md).

For instance if the mean real rank divided by $h$ is at most
$1/2-\delta$ with fixed $\delta>0$ then at low count and with
the cuts, **both** $\chi_X,\chi_Y$ are at least
$\delta^2/4-o(1)$. Indeed $u_a^2\le\operatorname{rank}(f_a)/h$
and $\mathbb E u_a u_b\le\mathbb E u_a^2$. Thus at bounded local
moment both overlaps are bounded below. At $m\to\infty$ the
coincidences $l=l'$ contribute at most $1/m$ to $\Lambda_X$.
Since each squared overlap is bounded by one, at positive density
of row names a positive fraction of pairs of **different** boards
must have an absolute inner product bounded away from zero off
both diagonals and unary functions. The same holds in columns.

This is a necessary shared matrix structure under the stated
conditions. The proof does not identify a common bounded scalar
reading of a vertex from such an overlap.
