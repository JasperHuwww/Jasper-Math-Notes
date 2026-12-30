# Quadratic recovery from paired probe sums

[PROOF, provisional hand proof] The extra product cut (C) in
[tip tensor lift](tip-tensor-lift.md) can be omitted for qualitative
recovery through degree two on the full list. The argument below
only uses the ordinary shadow cuts and two angular flips at the
distinguished matching. The four summands of the lift need not
vanish individually.

## 1. A test independent of the tip list

Let $U=X\sqcup Z$, each side of size $n$. As in the preceding note
$A_s$ is the zero-one indicator of the two ends of the partial
matching $P_s$, and $S_b$ averages a function on the two ends of
each edge at $b$, padded by zero on the unmatched rows. Use
probability normalization on each space. Assume half density and
$N=o(n^3)$. Let $R_s$ be any symmetric real kernels on $U^2$, with
$$
 \mathbb E_s\|R_s\|_2^2=O(1),\qquad
 \mathbb E_{s,b}\|S_b^{\otimes 2}R_s\|_2^2=o(1).
$$
Then
$$
           \mathbb E_s|\langle R_s,A_s^{\otimes2}\rangle|=o(1).
                                                                 \tag{1}
$$
In fact the doubly centered mixed block has vanishing cut norm in mean. We make
no claim about the full norm of an arbitrary such kernel.

By Cauchy the first moments on exceptional sets of $s$ are small.
If the conclusion fails, pass to a sequence of individual $s$
with bounded norms, small lifted norm in $b$-mean and either
the pairing or the centered mixed cut bounded away from zero. Require also
matching size $n/2+o(n)$ and $o(n^2)$ exceptions to the angular
flips at the ends of this matching. These extra requirements cost
only $o(n)$ choices. The rest of the proof concerns this one
sequence. Write $I,J$ for the active sets of $s$ in $X,Z$.

## 2. Passing to bounded partition tests

Here are details of the limiting argument since a kernel can depend
arbitrarily on $s$. Take nested finite partitions of $X,Z$, first
recording $I,J$, and at every level refining the two active parts
in correspondence under $P_s$. Include a pair of cut witnesses for
the mixed block if that is the failing conclusion. At level $l$ require
each block of $R_s$ to have cut error at most $1/l$ from its step
average on the partition. The number of parts has a bound depending
only on the norm bound and $l$. Indeed include two sets witnessing any
failure and their partners on the active parts. This increases the
sum of the four squared norms of the conditional means by at least
$1/l^2$, in separate side probability units.

Pass to a subsequence so that the partition trees (padded as needed),
all atom masses and integrals over atom pairs converge. There are
probability spaces $(X_0,\mu),(Z_0,\nu)$ of branches with these
cylinder masses. Use $I,J$ also for the limiting clopen sets, each
of mass $1/2$. The own matching identifies the restrictions of
$\mu,\nu$ on them by a measure preserving map $\psi:I\to J$ with
inverse. Empty limiting atoms may be dropped. A kernel integral on
a rectangle with a vanishing side tends to zero by Cauchy. The
limiting step averages on the four blocks are consistent, bounded
in $L^2$ and hence converge in $L^2$ to kernels
$$
                 \begin{pmatrix} A&B\\B^\top&C\end{pmatrix}.
$$
Indeed the successive increments are orthogonal. All original
pairings against the initial partition pass to these kernels.

Choose $b$ uniformly. Give each actual $b$-edge mass $2/n$ and
record its joint atom masses at every level. Pass further to a
limit in distribution of these countably many bounded numbers,
using compactness on the product of the closed coordinate
intervals. Consistency and the cuts give a random coupling
$\kappa$ of $\mu,\nu$ with
$$
                    \mathbb E\kappa=\mu\otimes\nu.                \tag{2}
$$
In fact the marginals converge in probability on each fixed
partition by the $F,H$ cuts. The expected mass on each fixed
rectangle is twice its normalized $G$ count, by Latin uniqueness.
Finite cylinder tests suffice in (2). Write $K_x$ for the conditional
law of the symbol at row $x$ and $K^*_y$ for that of the row at
symbol $y$, given $\kappa$. These can equivalently be obtained by
conditioning on finer cylinder atoms, for the joint law of
$\kappa$ and an edge.

There are two identities in this limit. First, for almost every
$\kappa$ and two independent edges $(x,z),(q,w)$ of law $\kappa$,
$$
             A(x,q)+B(x,w)+B(q,z)+C(z,w)=0.                       \tag{3}
$$
To verify this, test the finite sum against indicators of cylinder
rectangles on the two edges, one bounded factor per edge. Use the
given small lift, then replace the four kernels by their step
averages at a finer fixed level $l$. Each replacement costs at most
$4/l$ even at a fixed $b$, since each endpoint parametrizes an
edge injectively. The resulting tested integral depends on finitely
many masses. Parts of vanishing limiting measure cost $o(1)$ by
Cauchy and endpoint injectivity, and on the rest the step values
converge. Thus the mean absolute value of the limiting tested
integral is at most $16/l$. Let $l$ grow. Each pair of arguments
from distinct edges has its corresponding product marginal, so
$L^2$ convergence suffices here. Use the countable cylinder tests
to obtain (3).

Second, for almost every $\kappa$,
$$
                       K_x(J)=K^*_{\psi x}(I)
                          \quad (\mu\text{-a.e. }x\in I).          \tag{4}
$$
For each active row $p$, $y=P_s p$, the finite difference
$$
    F(p,b)H(s,P_b p)-H(b,y)F(T_b y,s)=F(p,b)-H(b,y)
$$
holds outside the two types of angular exceptions, with zero padding.
Indeed the left terms become $F(p,b)(1-H(b,y))$ and
$H(b,y)(1-F(p,b))$. Integrate over any fixed active row atom.
The right side tends to zero in absolute $b$-mean by the individual
cuts. The left side, with factor two, is the difference of the
coupling masses of the atom times $J$ and of $I$ times its partner
atom. This proves (4) on all active cylinders. Neither probability
in (4) has been replaced by $1/2$.

## 3. Separating the two kinds of terms

Split each block into its mean, two centered one-variable terms
and a doubly centered block. At fixed $\kappa$, the same splitting
according to the two independent edges separates the constant and
the two one-edge terms in (3). The four constants sum to zero.
The total one-edge term has the form $a(x)+c(z)=0$ on $\kappa$,
so by (2) both centered parts vanish separately. Since $I,J$ have
the same masses, these lower terms contribute zero to the pairing
in (1). For the mixed block alone the lower terms
can remain. The centering in that claim is necessary.

Use $A,B,C$ now for the doubly centered blocks. The two sums
$A(x,q)+C(z,w)$ and $B(x,w)+B(q,z)$ are orthogonal in the law
of $\kappa$ and the two edges. In each cross term the shared
endpoint has fixed marginal, and the other edge averages to the
product law by (2). Hence
$$
                A(x,q)=-C(z,w),\qquad B(x,w)=-B(q,z)               \tag{5}
$$
almost surely. For example, the centered mixed block vanishes
identically. Indeed at a fixed $\kappa$ the kernel
$D(e,e')=B(x,w)$ on edges is skew by (5). For almost every edge
$e=(x,z)$, the integral of
$D(e,e')D(e',e'')D(e'',e)$ over two fresh edges is zero by reversal.
Replace the middle factor by $-D(e'',e')$. The integral becomes
$-(BB^*B)(x,z)$, using just the symbol of the first fresh edge and
the row of the second. Absolute integrability follows by Cauchy
from the two endpoint section norms and the Hilbert–Schmidt norm.
By (2) we have $BB^*B=0$ on product measure, which forces $B=0$.
This argument uses two independent fresh edges even at a single
tested edge. It never evaluates (5) at two copies of that edge.

## 4. Testing the pure terms along the own matching

The law in (5) does not give its first identity on a prescribed
joint choice of the two edges. To use the own matching, take
**any odd length $l\ge3$**. With $\kappa$ fixed, choose $x$ on $I$
by its normalized measure and set $y=\psi x$. Choose $z$ by $K_x$
and $q$ by $K_y^*$ independently given $x,y$. The two endpoint
edges $(x,z),(q,y)$ each have law dominated by $2\kappa$.
Put $l-1$ independent fresh $\kappa$-edges between them. The
first relation of (5) applies to each consecutive pair, including
the two end steps. Multiply and integrate the fresh edges to get
$$
                      A^l(x,q)=-C^l(z,y),                          \tag{6}
$$
where powers are operator powers with their respective probability
measures. The path integrals converge absolutely on the chosen
endpoints by the two outer section norms and $l-2$ factors of
the Hilbert–Schmidt norm. Their definition by integration is
important for possibly singular endpoint laws.

Conditional independence shows that at these fixed $\kappa,x,y$
both sides of (6) are constant almost surely in $q,z$. Multiplying
the left by $1_I(q)$, the right by $1_J(z)$ and integrating still
gives equal results by (4). Average in $\kappa$ and on the own
matching. By (2) the joint laws of $x,q$ and of $z,y$ after this
averaging are the normalized restriction in one variable and the
free marginal in the other. Hence
$$
            \langle 1_I,A^l1_I\rangle+
                    \langle 1_J,C^l1_J\rangle=0 .
$$
Here and above $1_I$ is on $X_0$ and $1_J$ on $Z_0$. Approximate
the linear function on $[-M,M]$, for $M>0$ larger than both
operator norms, by $t[1-(1-t^2/M^2)^j]$. These are sums of odd
powers starting at degree three and converge uniformly. Self-adjointness
therefore gives the same equality for $l=1$. Together with §3 it
proves the zero pairing, including the common factor $1/4$ from
side probabilities. The cut witnesses for the centered mixed block
also pass to the limit, because centering indicator tests uses
only their masses. This proves (1).

## 5. Application

In [tip tensor lift §2](tip-tensor-lift.md), take $k=2$,
$\delta=o(1)$ and $t_0\to0$. Apply (1) with
$R_s=[(1-\Pi)A^{\otimes 2}]_s$. The label projection preserves
symmetry in the two probe coordinates. The mean signed pairing in
(1) is exactly the squared residual norm. Thus in the half regime
with $N=O(n^2)$ and $K_-^Y+|Q_*|=o(1)$ the same space of rank
at most $1+\lceil C_n B'/n^2\rceil$ for any $C_n\to\infty$ captures
all but $o(1)$ of each of the degree zero, one and two sign products.
Use the degree one argument there and adjoin the constant. The same
holds for each fixed pattern of two incidence bits.

This proof works for a full lift in $b$-mean. A weighted sublist
estimate only on selected $(b,s)$ pairs need not preserve (2).
It also gives no quantitative modulus in the lifted error. A
nonzero pure kernel can satisfy the null identity. Only its
pairing, and hence the indicated projection error, is forced to
vanish.

## 6. A cubic obstruction to this inference about couplings

Take three equiprobable classes indexed by $\mathbb Z/3$ on each
side, with four equally likely points per class. For each of the
three equally likely values of $b$, couple row class $i$ uniformly
to symbol class $b-i$, independently inside this pair of classes.
Then (2) holds. Let $I,J$ have class fractions $(1/4,1/2,3/4)$
in the same order, with $\psi$ matching identical active points.
Equation (4) holds since $i\mapsto b-i$ is an involution. Both
conditional activation probabilities are strictly between zero
and one at every point.

For a vector on the two sides let $d_i$ be the sum of its row
and symbol averages within class $i$. Use the symmetric trilinear
form whose diagonal is
$$
                (d_0-d_1)(d_0-d_2)(d_1-d_2).
$$
For each $b$ and **every** signed measure supported on that
coupling, the vector of its two marginal densities satisfies
$d_i=d_{b-i}$. Thus the form vanishes on three arbitrary vectors
of this kind for that same $b$, by polarization. In particular
the representing tensor has zero three-slot lift on all the
couplings, by testing edge point masses. The value on the target
$(1_I,1_J)$ is $-1/4$. Consequently (2) and (4) on their own
cannot replace the extra argument at degree three. This example
has only one prescribed active profile. It does not construct
an actual sequence of hosts or a family of projected residuals.

[DATA] [Exact tests](code/check_codex_paired_probe_kernel.py) on
31 finite families tested the symmetric tensor row span over the
rationals. All 2,352 balanced active tests and 359 centered mixed
tests passed. A further 928 active tests failed in the absence
of (4). The cubic example passed 1,029 evaluations in addition to
the calculation above.
