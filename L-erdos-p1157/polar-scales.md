# Singular-value intervals on opposite physical boards

[PROOF, provisional hand proof] This argument uses a common
physical pivot in the two matching arms. In §3 it gives a necessary
condition for low counts on arbitrary Latin lifts. In §4 it gives
a restriction on every individual shadow with no name hypothesis.
See [scale returns](scale-returns.md) for a global fourth-moment
bound on how many intervals can occur in the lift.

## 1. Separating a sum of maps

All matrix norms in this note are in ordinary coordinates.
Let $L$ be a contraction in each of Frobenius, operator and nuclear
norms, possibly between different matrix spaces. Use
$\|f\|_F=\|g\|_F=1$ and fix $0<\beta\le1$. For a width $W>0$ take
half-open intervals on the natural logarithmic axis
$$
             [v+jW,v+(j+1)W),\qquad v\text{ uniform in }[0,W).
$$
For each positive singular value use the interval of its logarithm.
Write $f_j,g_j$ for the resulting SVD pieces, with the **same**
offset. Then
$$
 \boxed{\quad\mathbb E_v\sum_j\|L g_j+\beta f_j\|_F^2
       \le \|L g+\beta f\|_F^2+\frac{2(1+2\beta)}{\mathrm e W}.\quad} \tag{1}
$$
This holds with either sign. One can translate both logarithmic
axes by the same amount, e.g. to use $\log(\sqrt h\,\sigma)$ for
$h$-by-$h$ matrices.

Indeed in any two rank-one orthonormal SVD lists
$u_i v_i^\top$ and $a_j b_j^\top$ the absolute scalar coefficients
$|\langle a_j b_j^\top,L(u_i v_i^\top)\rangle|$ have every line
sum at most one. For a fixed input test against the signed sum of
the output list, of operator norm at most one, and use the nuclear
bound. For a fixed output use the operator bound on a signed sum
of the inputs. The same property holds for $L^*L$ by duality.
With coefficients $s,t>0$ the expected discarded cross term in a
pairing has weight at most
$$
 st\min(1,|\log(s/t)|/W)\le \max(s,t)^2/(\mathrm e W).
$$
Split according to which coefficient is larger and sum by the
line bounds. This loses at most $2/(\mathrm e W)$ per pairing.
Apply this to $\|L g\|_F^2$ and $2\beta\langle f,Lg\rangle$.
There is no loss for $\|f\|_F^2$.

## 2. Transport of squared singular values

Suppose also that $L^* f$ is close to $-\beta g$. Put
$p_j=\|f_j\|_F^2,\ q_j=\|g_j\|_F^2$ and let $E$ be the sum of the
two unsplit squared errors. Subtract the two inner products using
adjointness. By Cauchy over intervals and (1),
$$
 \beta\mathbb E_v\sum_j |p_j-q_j|
        \le \sqrt{2E+8(1+2\beta)/(\mathrm e W)}.                    \tag{2}
$$
At any offset the same proof bounds the left side without
expectation by the square root of twice the two split squared
errors summed. These estimates survive an arbitrary probability
average of experiments with a single common offset, putting the
mean error under the square root.

For example, couple two logarithmic singular values chosen with
their respective **squared** singular weights. Match the available
mass in each interval and couple the remainder arbitrarily. In
mean, the probability of a ratio beyond $\exp W$ in either direction
is at most the right side of (2) divided by $2\beta$. In particular
if $E=o(1)$ and $W\to\infty$ the failed mass vanishes. This does
not compare ordinary counts of very small singular values.

## 3. Physical matchings on a Latin quotient

Let $B$ be full Latin on three $m$-sets, with physical fibres of
size $h$ and $n=mh$. Each name cell has an arbitrary partial Latin
filling. On each $XY$ board $a=(i,l)$ write $F_a$ for occupancy
and $f_a=(2F_a-1)/h$. Use the following symmetric regular neighbour
law on boards. Given $a$, choose a uniform pivot name $s$. Take
$j,k$ with $B(i,j)=B(k,l)=s$ and put $b=(k,j)$. Each of its $m$
neighbours, including $a$, has probability $1/m$. Denote the
two actual arm boxes by $e=(i,j)$, $e'=(k,l)$. If $a$ is uniform,
each of $b,e,e'$ is uniform. Set
$$
 L_{ab} g=\mathbb E_{z\mid s}M_z^e g^\top M_z^{e'},\qquad
                  L_{ba}=L_{ab}^* .                              \tag{3}
$$
Here $M_z^e$ is the actual $X_i,Y_j$ matching matrix. Each summand
contracts all three norms. In the full-board operator of
[polar pivots](polar-pivots.md) the $(a,b)$ block is $L_{ab}/m$
on neighbours, zero elsewhere.

Suppose the mean cut errors of the local $XY,XZ,YZ$ shadows from
$1/2$ tend to zero. The same proof works with only $XY$ and one
of the two others, since the degree error on the pivot in the
last shadow follows from the one supplied, and its degree error
on the other coordinate follows from $XY$. Then, with $\beta=1/4$,
$$
  e_Z:=\mathbb E_{a,b}\|L_{ab} f_b+\beta f_a\|_F^2
             \ \le\ 16 Q_Z/n^3+o(1).                              \tag{4}
$$
To verify this let $w_{ab}(x,y)=\mathbb E_{z\mid s}
G_e(x,z)H_{e'}(y,z)$ on $X_i\times Y_l$. Its mean squared
deviation from $\beta$ tends to zero, by multiplying a centered
operator of small norm by a bounded Frobenius factor in probability
scaling and using the other line means. The average arm mass is
$\beta+o(1)$. The average of either cross bit on these steps is
$\beta/2+o(1)$ by reversal and the $F_a$ mean. Hence the equal-bit
mass is $2Q_Z/n^3+o(1)$, with repetitions included. Jensen at the
actual label bounds the squared error with $w_{ab}\circ f_a$
by four times this mass. Replacing $w_{ab}$ by $\beta$ and using
the two-term square bound proves (4).

Consequently at $Q_Z=o(n^3)$ the laws in (2) agree up to vanishing
mean error on growing logarithmic intervals with a suitable common
offset. This conclusion requires no cube moment. If the measured
average optimal coupling still loses a positive amount at some
diverging width, the same cuts give $\Omega(n^3)$ true four-sets
at pivot $Z$.

For a **group** base $B(i,l)=il$ the conclusion also holds for
independently sampled boards conditional on a common value of
$i l^{-1}$ in the abelianization, with the value chosen uniformly.
Indeed after replacing $l$ by $l^{-1}$ the step is
$(x,y)\mapsto(xg,yg^{-1})$. On right matrix-coefficient indices
of irreducibles $\pi,\rho$ the average of
$\pi(g)\otimes\rho(g^{-1})$ is zero for inequivalent types and
the flip divided by the common dimension otherwise, by Schur
orthogonality. See also [two-arm wedge §1](ramsey/two-arm-wedge.md).
The $+1$ eigenspace therefore consists exactly of functions of the
abelianized product and the other eigenvalues are at most $1/2$.
Apply the variance bound to $\sqrt{p_j(a)}$ and sum, using
$(\sqrt p-\sqrt q)^2\le |p-q|$ on steps. Comparing conditional
independent draws thus costs at most twice the step error for
squared root differences. Cauchy converts back to absolute
differences with a further square root and factor two. In the
abelian case one step already samples that conditional law.

For global $d\ge1/2-o(1)$ and $h\to\infty$ one can dispense with
the cut assumptions if testing for at least $\Omega(n^3/m)$
four-sets. If this conclusion fails on a subsequence take a further
one with $N=o(n^3/m)$. Then each mean local pivot count divided by
$h^3$ is $o(1)$ since $m^2 h^3=n^3/m$, with repetitions costing
at most $1/h$. [Pivot loads (1)](pivot-loads.md) at two classes
gives vanishing mean positive cut excess over $1/2$ separately for
each projection. The global density lower bound then gives the full
mean cut assertion, by partitioning the complement of any rectangle
into at most two rectangles. This applies also to a partial base
obtained by removing boxes of a specified full base, by using
empty fillings there.

## 4. One physical table, with a bound on the number of intervals

Take $m=1,h=n$ and assume (5) of [polar pivots](polar-pivots.md).
For any $\epsilon>0$ at most
$$
                       \frac{K_{\rm tr}}{(\beta-\epsilon)^4}
                 \qquad(0<\epsilon<\beta)                         \tag{5}
$$
intervals suffice to carry mass at least
$1-(\|Af+\beta f\|_F^2+2(1+2\beta)/(\mathrm e W))/\epsilon^2$,
at some common offset. Here $K_{\rm tr}=\operatorname{tr}A^4\le K$.
Use (1), discard intervals of error greater than
$\epsilon^2\|f_j\|_F^2$, and normalize the remaining nonzero pieces.
They are orthonormal with Rayleigh quotients at most
$-\beta+\epsilon$. Apply Jensen to the negative part of $A$ to
the fourth power and sum. In fact only the fourth powers of the
negative eigenvalues need enter the numerator.

Thus a bounded ordinary moment at low count forces all but
arbitrarily small energy onto a bounded number of multiplicative
intervals, with the **number** bounded independently of the allowed
loss. One may use the same test for a single matrix without
knowing the status of the other pivots whenever the stated
approximate eigenvector condition is available.
