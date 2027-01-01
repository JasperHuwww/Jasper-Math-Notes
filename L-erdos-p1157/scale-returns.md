# Paying for separated singular values in the ordinary rectangle count

[PROOF, provisional hand proof] The price is in the moment of the
**whole mark**. No uniform estimate for the moments of its individual
fillings is needed. The word separation below is related to
[crossed name trace §§3,5](ramsey/crossed-name-trace.md). We use the
local shadow cuts on just the words whose two orders are legal.
This matters when the commuting probability tends to zero.

## 1. Statement

Use [polar scales §3](polar-scales.md), with a finite group $B$
of order $m$ and $k$ conjugacy classes, and $h\to\infty$ with no
relative rate. The filling need only respect the name equation.
Let $K=\mathcal N_T/n^4$, and let $s_4$ be the number of ordered
rectangles in the actual $XY$ projection divided by $n^4$, always
including repetitions. Thus $s_4\ge d^4$ at density $d=|T|/n^2$.

Assume the mean local cut errors from half in §3 there are $o(1)$
and $Q_Z=o(n^3)$. For any $W\to\infty$ take the common logarithmic
intervals there. For fixed $0<\tau\le1$ let
$$
     D_\tau=\mathbb E_{v,a}\sum_j\min(1,p_j(a)/\tau),\qquad
                  p_j(a)=\|f_{a,j}\|_F^2
$$
where $v$ is the random offset and $a$ the uniform name board.
Then $1\le D_\tau\le1/\tau$ and
$$
 \boxed{\quad K\ \ge\ m s_4^2+\frac1{16}
                              +\frac{k}{256}\big(D_\tau-o(1)\big).\quad} \tag{1}
$$
This uses the actual measured $s_4$ even if its convergence to
$1/16$ is slow. One can always replace $m s_4^2$ by $m d^8$.
If the cuts are supplied, a fixed violation in units of $k$ gives
$\Omega(n^3)$ physical four-sets at the specified pivot. Without
supplying the cuts, at $d\ge1/2-o(1)$ it gives $\Omega(n^3/m)$
four-sets with orientation unrestricted by the last argument of
[polar scales §3](polar-scales.md). As elsewhere a fixed violation
means a lower limit of the positive gap strictly above zero.

## 2. A two-step count on the names

Let $P$ be the transition on the $m^2$ name boards
$(i,l)\mapsto(ig,gl)$ for uniform $g$. It is symmetric and
$P^3$ equals $k/m^2$ on every allowed position. Indeed for any
step $t$ one needs $abc=cba=t$. On setting $a=tx,c=ty$ and
eliminating $b$, this says $x,y$ commute. There are $mk$ such
ordered pairs by summing centralizer sizes.
Thus $\operatorname{tr}P^4=k$ and the law on closed four-step
walks with weights $\prod P/k$ has each individual directed step
distributed as a stationary step. Each vertex is uniform.

Put $p_{ab}^{(2)}=(P^2)_{ab}$. When positive let $D_{ab}$ be the
average of $L_{ac}L_{cb}$ over two-step paths from $a$ to $b$
conditional on these ends. The $(a,b)$ block of $A^2$ is
$p_{ab}^{(2)}D_{ab}$. Use the opposite endpoints of a random
closed walk, of law $(p_{ab}^{(2)})^2/k$. Conditional on them,
one half of the walk has exactly the path law in $D_{ab}$, and
the endpoint law is symmetric.

Let $J$ be the constant $h$-by-$h$ matrix with entries $1/h$.
Write $\|\cdot\|$ for the physical Frobenius norm. Under this
endpoint law and the independent offset,
$$
 \mathbb E\sum_j \| D_{ab} f_{b,j}-\beta^2 f_{a,j}\|^2=o(1),
 \qquad
 \mathbb E\|D_{ab}J-\beta^2 J\|^2=o(1),\qquad\beta=1/4.             \tag{2}
$$
Apply (1),(4) of polar scales at the two steps, using contraction,
the two-term square bound and Jensen over the path. For $J$ use
the same step load $w_{ac}$ with error tending to zero. This
procedure does not assume independence of successive errors.

## 3. Orthogonal inputs and the diagonal

Remove the physical diagonal of $A^2$, writing $D'_{ab}$ for its
blocks after the same division by $p_{ab}^{(2)}$. Only $a=b$
changes. There $p^{(2)}_{aa}=1/m$ and the diagonal of $A^2$ has
entries at most $1/n$, since $nA$ is zero-one with line sums at
most $n$. Thus the operator perturbation is at most $1/h$ and (2)
persists, since $\sum p_j(b)=1$. Independently the removed
squared Frobenius mass is at least
$$
     (\operatorname{tr}A^2)^2/n^2=\alpha^2=1/16+o(1)
$$
by $nA$ being zero-one and the step mass $\alpha$ in
[polar pivots](polar-pivots.md). Here $\alpha$ uses the whole
physical table. It also equals the mean mass in §3 of polar scales.

At each input board $b$ use all nonzero pieces divided by
$\sqrt{\max(\tau,p_j(b))}$. These vectors are orthogonal with
norms at most one. They may be used together with $J$ with
operator frame bound at most $1+\|f_b\|_{\rm op}/\sqrt\tau$.
In fact $\sum_j|\langle J,f_{b,j}\rangle|\le\|f_b\|_{\rm op}$
by signing the disjoint pieces and using the unit nuclear norm of
$J$. Bound the off-diagonal row of the Gram matrix by this sum
divided by $\sqrt\tau$. The excess over one has mean $o(1)$ by
the local cut hypothesis. The sum of squared response norms is
at most $4(1+1/\tau)$ even before taking means, so dividing this
sum by the frame bound loses $o(1)$ in mean.

By (2) and Cauchy, with expectation over endpoints and offset,
$$
 \mathbb E\|D'_{ab}\|_{\rm HS}^2
   \ \ge\ \beta^4\left(1+\mathbb E\sum_j
                \frac{p_j(a)}{\max(\tau,p_j(b))}\right)-o(1)
   \ \ge\ \beta^4(1+D_\tau)-o(1).
$$
For the last inequality, symmetrize $a,b$ and use that
$x\mapsto1/\max(\tau,x)$ is nonincreasing. Multiplying by $k$
and restoring the diagonal gives
$$
            K_{\rm tr}=\operatorname{tr} A^4
              \ge 1/16+k(1+D_\tau-o(1))/256.                     \tag{3}
$$
The fourth trace will not be identified with the ordinary count.

## 4. Paying at the scale of $k$ even for $k=o(m)$

Write $N(w)$ for the number of physical ordered rectangles with
output word $w$, using the two rows in order. The possible name
arrays are $(a,b,c,ca^{-1}b)$ in row-major order. Let $\mathcal P$
contain all lifts of such arrays and $\mathcal I$ those legal also
with the middle two letters interchanged. Then
$$
 |\mathcal P|=n^4/m,\qquad |\mathcal I|=k n^4/m^2,\qquad
 s_{\mathcal I}:=n^{-4}\sum_{w\in\mathcal I}N(w)
                 =(k/m)(1/16+o(1)).                              \tag{4}
$$
Indeed $a^{-1}b$ and $a^{-1}c$ must commute. To check the last
estimate sample the two input rows and two columns of names and
condition on this compatibility. The event has probability $k/m$
since $(a,b,c)$ was uniform on the cube of names before conditioning.
Each individual input position is still uniform on the $m^2$
boards. Simultaneous left translation of the rows and right
translation of the columns preserve compatibility and are
transitive there on the names at a given position. Now sample the
four physical inputs independently inside the prescribed fibres.
Telescoping the four shadows to $1/2$ costs at most the sum of
their cut errors up to an absolute factor, by freezing the two
other inputs at each change. This works also at repeated names,
since coincidences of physical inputs are included. Thus the
conditional error is $o(1)$ even for rare compatibility.

On $\mathcal I$ the sum of $N^2$ dominates the transposed sum
$K_{\rm tr}n^4$. On $\mathcal P\setminus\mathcal I$ use the
tangent $N^2\ge 2ms_4 N-m^2s_4^2$. Therefore
$$
 K\ge K_{\rm tr}+m s_4^2-2ms_4s_{\mathcal I}+k s_4^2
   \ge K_{\rm tr}+m s_4^2-k/256-o(k).
$$
The last inequality uses $(s_4-1/16)^2\ge0$. This gives (1)
without approximating the leading term at scale $m$.

## 5. A rigidity consequence at the lower endpoint

Suppose under §1 that
$$
             K\le m s_4^2+1/16+k(1+o(1))/256 .
$$
Then for any fixed $\epsilon>0$ there is a constant $C_\epsilon$
such that, apart from a fraction at most $\epsilon$ of the boards
for all sufficiently late terms, at least $1-\epsilon$ of their
squared singular energy is in one interval $[t,C_\epsilon t]$.
One can even choose this interval using only the abelianized
difference of the two names, with the same exceptional fractions.

Indeed take $\tau=1/2$. For a probability list with largest atom
$p$, its displayed cost minus one equals $\min(1,2(1-p))$.
Hence nearly all energy lies in one bin in mean over the offset
and board, for **every** $W\to\infty$. The conditional independent
comparison in polar scales §3 gives the same conclusion for the
averaged list at each abelianized difference, in mean. If the
fixed-factor assertion failed, one could take a subsequence
with failing factors tending to infinity and choose $W$ equal
to their logarithms, a contradiction. This is a restriction on
a putative limiting case. No example attaining that case is
known from this proof.

More generally if a positive fraction $b$ of the boards have
two ranges carrying mass at least a fixed $\tau>0$ each, with
their distance on the log axis tending uniformly to infinity,
then $D_\tau\ge1+b$ by taking a growing width smaller than that
distance. Each range costs at least one, even if split among
many intervals. The price above the one-range bound is then at
least $(b-o(1))k/256$.
