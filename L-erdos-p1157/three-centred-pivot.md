# An actual count from the part centered in all three physical coordinates

[PROOF, provisional hand proof] The measurement below is on
the given partial Latin mark. It uses no test of the seven-slot
assignment counts. In §3 the local $XY$ densities can even vary,
and no cut condition on the $XY$ shadows themselves is imposed.

## 1. Removing the two input means

Use the full Latin base, arbitrary partial fillings, $n=mh$ and
notation of [base compression](base-compression.md). In the
physical vertex spaces let $P_X,P_Y,P_Z$ now be the projections
**off the mean in each fibre**. Write $E$ for the physical
zero-one entry tensor, and
$$
 E^\circ=(P_X\otimes P_Y\otimes P_Z)E,\quad
 D_z^\circ=P_X D_z P_Y,\quad
 \mathcal P b=P_X b P_Y,\quad
 S b=\mathbb E_z D_z^\circ b^\top D_z^\circ=\mathcal P T\mathcal P b .
$$
Here $D_z$ is the matching centered only in $z$ and $T=A-A_0$.
Use
$$
   W_Z=\operatorname{tr} S^4,\qquad
   K^\circ=\mathcal N(E^\circ)/n^4
$$
where the latter is the ordinary ordered cube form on the signed
tensor. In each output orientation,
$$
  W_Z\le \min(V_{\rm tr},K^\circ),\qquad
             K\ \ge\ K^\circ+\sum_{a} \bar N(a)^2 h^4/n^4.         \tag{1}
$$
In the last term $a$ runs over ordered arrays of four output
**names**, and $\bar N(a)$ is the mean actual rectangle
multiplicity over the $h^4$ lifts. Indeed $S$ is a compression
and the transposed trace is dominated by the ordinary word norm
also for signed matrices. Centering in a single axis projects
the ordinary output word onto the part centered in each of its
four letters, by [centered output words §1](centred-output-words.md).
For the next axis use invariance of the ordinary cube under axis
permutations. Explicitly it has eight tensor slots on the binary
cube, with a variable on each edge of the corresponding direction.
Thus all three successive centerings contract the ordinary count.
The displayed extra term was already separated at the first,
$Z$, centering. In the group case this term is at least $m s_4^2$.
The common $K^\circ$ dominates each $W_Z$ individually. There is
no sum over orientations in this bound.

## 2. A finite estimate

On each board $a$ let
$$
 t_a=\|\mathcal P F_a\|_F/h,\qquad
 t_*=\max_a t_a\le1/2,\qquad
 \Delta=n^{-2}\langle F,S F\rangle,\qquad
 c_0=(\alpha-(6\alpha+6)/h)_+ .
$$
Here and below $\mathcal P$ also denotes its restriction to one
board. The bound on $t_*$ follows by subtracting $1/2$ first.
Then
$$
 \boxed{\quad W_Z\ \ge\ c_0^2+
                 \kappa_\infty(P)\,|\Delta|^4/t_*^8.\quad}        \tag{2}
$$
Read the last term as zero if $t_*=0$. At $\Delta\ne0$ one may
use $\kappa_{t_*^2/|\Delta|}$. In particular the coefficient of
$|\Delta|^4$ is at least $256\kappa_\infty$ when $t_*>0$.

The point in keeping the first term is that $\mathcal P$ deletes
as many as $2nm$ dimensions. Let $J_X,J_Y$ be the two projections
averaging over just one physical input at its name. In every
row of $nA$ all nonzero positions have distinct first coordinates
and distinct second coordinates by Latin uniqueness. Hence
$$
        \|A J_X\|_{\rm HS}^2=\|A J_Y\|_{\rm HS}^2=n\alpha/h .
$$
In each case there is at most one nonzero entry per averaging
class. The projections commute. For each of $J=J_X,J_Y$ both
$AJ$ and $A_0J$ are nonnegative, so with
$\|A_0\|_{\rm HS}^2\le m$ we have
$$
 \|T(I-\mathcal P)\|_{\rm HS}^2
       \le \|T J_X\|_{\rm HS}^2+\|T J_Y\|_{\rm HS}^2
       \le2m(\alpha+1).
$$
Thus $\|S\|_{\rm HS}^2\ge n\alpha-2m\alpha-4m(\alpha+1)$.
Project once more onto the direction of $\mathcal P F_a$ in each
board, skipping zero directions. As in base compression §2 this
loses at most $2m$ from the squared Hilbert-Schmidt norm of the
complement. Its fourth trace is at least $c_0^2$. The orthogonal
compression on the selected directions, scaled down using
$\mathcal P F_a/(h t_*)$, now has entries at most $P_{ab}$ in
absolute value and sum $m^2\Delta/t_*^2$. This proves (2) by
the same pinching argument.

## 3. From the centered difference to a fourth occupied position

For an arm cell $e$ put
$$
 \rho_e^X=\|(G_e-\mathbb E_{z\mid s}G_e)/h\|_{\rm op},\qquad
 \rho_e^Y=\|(H_e-\mathbb E_{z\mid s}H_e)/h\|_{\rm op}.
$$
These are matrices on the two indicated physical fibres, with
only the output centered. There is a finite bound
$$
 \boxed{\quad
 q\ge q_0-2\mathbb E_e(\rho_e^X+\rho_e^Y)
             -t_*^2\left(\frac{W_Z-c_0^2}{\kappa_\infty(P)}
                    \right)^{1/4} .\quad}                          \tag{3}
$$
As in centered output words, $q_0$ is an independent four-shadow
test with the same base labels. It can be bounded using a base
recurrence hypothesis or calculated directly.

To see (3), take as input to $L'_{ab}$ a matrix $v{\bf1}^\top/
\sqrt h$ with $\|v\|_2\le1$. The result is the mean over $z$ of
the outer products of $D_z^e{\bf1}/\sqrt h$ and
$(D_z^{e'})^\top v$. The matrix of first vectors with columns
divided by $\sqrt h$ has operator norm $\rho_e^X$. The corresponding
matrix of second vectors has Frobenius norm at most one by the
centered matching covariance bound. The input $\mathbf1 v^\top/
\sqrt h$ instead costs $\rho_{e'}^Y$. Decompose the removed part
of $F_b/h$ into the column mean and the residual row mean, each
of norm at most one. Repeating for the other test by adjointness
costs a second copy of the same mean. This gives
$|q-q_0-\Delta|\le 2\mathbb E_e(\rho_e^X+\rho_e^Y)$, proving (3).

For example suppose the local shadows have vanishing mean cut
error from one fixed $d\in(0,1)$, $h\to\infty$ and $q=o(1)$.
Then $q_0=d^4+o(1)$ and $\Delta=-d^4+o(1)$. In (2) one can
replace $t_*$ by $\sqrt{d(1-d)}+o(1)$ for an asymptotic
conclusion. Indeed the squared centered norm of a board is at
most its density times one minus its density. Discard the
$o(1)$ exceptional fraction of boards before compressing, at
$o(1)$ error in $\Delta$ by the stationary step law and block
contraction. Thus for every fixed $L>(1-d)/d^3$ with $L\ge1$,
$$
                   W_Z\ge d^4+
              \kappa_L(P)\left(\frac{d^{12}}{(1-d)^4}-o(1)\right)-o(1).
                                                                    \tag{4}
$$
If the proposed compression would have sum in absolute value
greater than $m^2$, the low-count hypotheses are already
inconsistent. At $d=1/2$ the variable coefficient is $1/256$.
A fixed deficit gives $\Omega(n^3)$ physical four-sets at the
specified pivot. For globally near-half density without the cuts
the corresponding conclusion on all pivots together is
$\Omega(n^3/m)$ by [polar scales §3](polar-scales.md).

## 4. The separated-interval price survives all three projections

Under the assumptions of [scale returns §1](scale-returns.md),
$$
                 W_Z\ge1/16+(D_\tau-o(1))k/256.                    \tag{5}
$$
To use the proof of centered output words §4, in each board write
$J$ for averaging on just one physical vertex fibre. Then
$$
 \sum_j\|(I-\mathcal P) f_{a,j}\|_F^2
   \le \sum_j\big(\|J f_{a,j}\|_F^2+\|f_{a,j} J\|_F^2\big)
   \le 2\|f_a\|_{\rm op}^2.
$$
This tends to zero in mean. So applying $\mathcal P$ before and
after each centered step preserves the summed squared error
estimate by contraction. Use the same tests $f_{a,j}$ as before.
The estimates in §2 give $\operatorname{tr}S^2=n\alpha+o(n)$.
To remove the physical diagonal of $S^2$, observe that each row
of $T$ has length at most $2/\sqrt n$ and the absolute row sums of
$\mathcal P$ are at most four. Each entry of that diagonal is
at most $64/n$. This is sufficient after division by $1/m$ since
$h\to\infty$. The two-step argument proves (5). The same change
also gives the arbitrary-base (6) of centered output words with
$W_Z$ in place of $V_{\rm tr}$.

The price is compulsory only under the indicated low-count
hypotheses. Large fully centered moments alone do not supply a
fourth edge.
