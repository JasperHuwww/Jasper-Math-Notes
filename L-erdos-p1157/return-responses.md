# Pattern tests on one common space of returns

[PROOF, provisional hand proof] We apply the strip theorem to the
adjoint of the actual tip matrix. The resulting space is chosen
before the degree, the tuple, the further row set and the pattern.
One version also uses a random matching. Compare the finite Walsh
calibration in [tuple boxes §§5–6](ramsey/tuple-boxes.md), which
uses a different family of projections.

## 1. Operators

Assume the hypotheses of [strip products §1](strip-products.md),
including $B=o(n^3/R_0)$ for the chosen list of positive density.
They hold for any such list at quadratic count in the half regime
under either one vanishing centre sign. Write
$$
      T(a;(b,c))=m(a,b,c),\qquad A=TT^*,\qquad
          (\mathcal R_d u)(a)=F(a,d)u(P_d a).
$$
All spaces use uniform probability measures, with zero padding
throughout. Set
$$
               \widetilde A=\mathbb E_d\mathcal R_d^* A\mathcal R_d .
$$
Thus $A$ acts on $X$ and $\widetilde A$ on $Z$. Both are
entrywise nonnegative, substochastic positive semidefinite
contractions of trace at most $M=n^{-3}\sum m^2$. The
substochastic property follows from the two Latin keys for $T$,
and from partial permutation matrices for $\mathcal R_d$.
The trace bound for $\widetilde A$ follows by cyclicity and
$\mathcal R_d\mathcal R_d^*\le I$. Use the following two cases.

| Operator $P$ | State $x$ | Probe $z$ | Sign $v_z(x)$ | Allowed state mark $C$ |
|---|---|---|---|---|
| $A$ | row | symbol | $g(x,z)$ | $n^{-3}\sum_{a\in C,b,c}m(a,b,c)\ge\delta$ |
| $\widetilde A$ | symbol | row | $g(z,x)$ | $|C|\ge\delta n$ |

Here $\delta>0$ is fixed. Interchanging $X,Z$ in both rows gives
two more cases using $\widehat T(c;(b,a))=m(a,b,c)$. Thus for
each state axis a fixed operator is available with **every**
positive-density state mark, even if an endpoint of the original
list misses that mark.

## 2. Simultaneous tests

For a fixed $h\ge1$ sample a uniform ordered probe tuple $\mathbf z$
of length $h$. For $S\subseteq[h]$ let
$$
           f_S=1_C\prod_{i\in S}v_{z_i}.
$$
For each fixed integer $l\ge1$ the response matrix
$$
              H_{SD}=\langle f_S,P^l f_D\rangle                   \tag{1}
$$
obeys
$$
  \max_{S\ne D}\mathbb E_{\mathbf z}|H_{SD}|=o(1),\qquad
  \lim_{\eta\downarrow0}\limsup_n
      \sup_C\Pr_{\mathbf z}\{\min_S H_{SS}<\eta\}=0 .              \tag{2}
$$
Both estimates are uniform over allowed marks. The exceptional
tuples can depend on the mark. The off-diagonal statement holds
for **any** contraction chosen before the probes, even if two
different marks are used on the two sides. Freeze all but a probe
in the symmetric difference, move the operator to the opposite
side if necessary and use the normalized operator norm of $g$,
which tends to zero by the shadow cut.

For the diagonal it is enough to take $l=1$, since spectral
Jensen and $\|f_S\|\le1$ give
$\langle f_S,P^l f_S\rangle\ge\langle f_S,P f_S\rangle^l$.
For $S$ empty use Cauchy against the constant for $T^*1_C$,
or for $T^*\mathcal R_d1_C$ averaged over $d$. In the second
case the average of $F(a,d)1_C(P_d a)$ over $d$ is
$|C|/(2n)+o_{L^1(a)}(1)$ by cut, and each row supports at most
$n^2$ occurrences.

For $S$ nonempty use just these slots and write $j=|S|$.
A failure for $A$ gives a dense list $\Lambda$ of tuples
in $Z^j$ with
$$
             \mathbb E_{\mathbf z}1_\Lambda
                         \|T^* f_S\|_2^2=o(1).
$$
Pair $T^* f_S$ against
$1_{\mathbf z\in B_b^j}\prod_i g(T_b z_i,c)$.
By Cauchy this gives $o(1)$ in the integral on $\Lambda$.
But this is exactly the star test of
[strip products (6)](strip-products.md) on occurrences with
$a\in C$ and probes satisfying $P_b^{\otimes j}\vec p\in\Lambda$.
Before the signs the mass is at least
$\delta 2^{-j}|\Lambda|/n^j-o(1)$ by telescoping the cut of $H$
at fixed other coordinates and using the occurrence load at $b$.
This contradicts positivity.

For $\widetilde A$ take a contrary dense tuple set
$\Lambda\subseteq X^j$. The assertion of vanishing integral now
reads
$$
       \mathbb E_{d,\mathbf z}1_\Lambda(\mathbf z)
                      \|T^*\mathcal R_d f_S\|_2^2=o(1).
$$
The positive pre-sign mass argument in
[strip products §4](strip-products.md) selects $d$ with positive
pre-sign mass, negligible flip error and vanishing last integral
over tuples. Change $\mathbf z$ to $P_d^{\otimes j}\mathbf z$
on its domain. The test in (8) of that note is now a pairing
against the displayed vector, with bounded other factor. It
has positive lower limit, again a contradiction.

## 3. Pattern law and exact interpolation

When $P=A$ take ordinary alternating walks on tips of length $2l$,
retaining $C$ at both ends. With the probability normalization
above the endpoint kernel is $1_C P^l 1_C$. For $\widetilde A$
one independent matching is used around each two-step return.
For either operator the total mass $H_{\varnothing\varnothing}$
is bounded below. Condition on this mass. At typical tuples the
joint endpoint strings of $v$ have, up to vanishing mean total
variation, the law
$$
                         (U,U D)
$$
where $U$ is uniform on the sign cube and $D$ independently has
the actual law of the coordinatewise product of the two strings.
Indeed (1) divided by the total mass consists of all the joint
Walsh coefficients. The new law preserves every diagonal and
sets every other entry to zero. By (2) **all** the product
string's Fourier coefficients stay positive in probability in
the iterated lower-tail sense. In particular for every fixed
allowed loss of probe tuples, the probability of equal strings
on the remaining tuples exceeds $2^{-h}$ by a fixed positive
amount. More generally the conditional expectation of the product
of the same real function of the two strings is bounded below
by a positive constant times its uniform mean square,
simultaneously for all functions. Expand in the orthonormal Walsh
basis and use the smallest eigenvalue of (1). The constant can
depend on $h,l,\delta$ and the tolerated loss.

Now let $\epsilon_n\downarrow0$ arbitrarily slowly and take
the single space
$$
             \mathcal V=\operatorname{ran}1_{[\epsilon_n,1]}(P),
           \qquad \dim\mathcal V\le M/\epsilon_n .                \tag{3}
$$
For $A$ one can instead use the top
$\lceil C_n\sum_i\sigma_i(T)^q\rceil$ eigenvectors at any fixed
$q>0$ and $C_n\to\infty$. The operator norm after projection
off this latter space is at most $C_n^{-2/q}$ by eigenvalue
ordering, or zero past the dimension.

For each fixed $h,\delta$ and tolerated loss, on all remaining
tuples, each pattern $\omega\in\{\pm1\}^h$ admits
$p_\omega\in\mathcal V$ with uniformly bounded $L^2$ norm and
$$
 \boxed{\quad
     \mathbb E_x1_{C_\xi}(x)p_\omega(x)
           =1_{\{\omega=\xi\}}\Pr_x(C_\xi)\quad
                   \text{for all }\xi\in\{\pm1\}^h .\quad}        \tag{4}
$$
Here $C_\xi$ denotes the state mark intersected with pattern
$\xi$. Each pattern mass is $|C|/(2^h n)+o(1)$ in tuple
probability by freezing one coordinate in each nonconstant
Walsh average. To prove (4) let $\Pi$ project onto the chosen
space and use the columns $\Pi P^l f_D$. The matrix formed by
pairing them with $f_S$ differs from (1) entrywise by $o(1)$.
Solve the linear system with right-hand side
$\Pr(C_\omega)\prod_{i\in S}\omega_i$. The coefficients are
uniformly bounded by (2). Walsh inversion proves (4) exactly.

Using $P^l f_D$ directly gives exact (4) with **bounded sup norm**
by substochasticity. These functions are also at distance $o(1)$
in $L^2$ from $\mathcal V$. We do not assert a sup bound for
the projected interpolants or nonnegativity for either solution.
For any fixed finite collection of marks one can intersect the
good tuple sets with adjusted losses, using the same space. At
quadratic count $M=o(n)$, so a slowly chosen $\epsilon_n$ makes
(3) sublinear simultaneously for every fixed degree.

## 4. Both agreement and disagreement

In the unrotated case $P=A$, suppose $N=O(n^2)$. On a path return
of length $2l$ all labels can be sampled independently, using three
letters per two steps as in [strip products §7](strip-products.md).
Apply [labelled path tests §6](labelled-path-tests.md) with all
letters variable. The boundary condition of its §5 holds.
Consequently, on the conditioned walks of §3, **every** pair of
endpoint strings has probability bounded away from zero in the
iterated sense on typical tuples. Indeed a positive set of
contrary tuples is a joint probe mark to which that insertion
result applies. This last assertion is compatible with (2).
It requires the upper bound on the number of octahedra in
addition to the sign hypotheses.

As a simpler one-probe consequence, the endpoint row correlation
$\rho(a,a')=\mathbb E_z g(a,z)g(a',z)$ is at most $3/5$ in
absolute value in mean excess. On every allowed state mark at
both ends a positive fraction of paths nevertheless have
$\rho(a,a')$ bounded below by a fixed positive constant. Its
mean is exactly the average of the one-slot diagonal in (1)
divided by the total mass. Meanwhile, by the sparse return test,
these paths are concentrated on a vanishing fraction of all
ordered endpoint pairs. None of these conclusions gives a power
rate for their multiplicities.

## 5. A mean upper bound at the middle of the walk

Still take unrotated $A$ and quadratic count. In the last
one-probe consequence the **mean** of $\rho$ is at most
$1/2+o(1)$ for every fixed $l$ and every allowed mark. More
generally the same bound holds on any marked list of positive
mass under $m=o(v_*)$ in occurrence probability, at
subcubic count. No centre assumption is needed for this upper
bound.

Write $P^l=BB^*$, with $B=P^{l/2}$ at even $l$ and
$B=P^{(l-1)/2}T$ at odd $l$. Condition on the middle state with
density proportional to $(B^*1_C)^2$. Given that state the two
ends are independent samples from the column law of $1_C B$.
Deleting occurrences with $m>M'=o(v_*)$ loses negligible walk
mass by substochasticity and the fixed length. Also discard
middle states with column mass below $\delta'$ for a small fixed
$\delta'$, losing at most $(\delta')^2$ in unnormalized mass.
The remaining conditional atoms at either end are at most
$M'/(\delta' n)$, since the final move out to a row uses $T^*$
and all previous moves are substochastic. The unconditional end
atoms are $O(1/n)$ by the same property and the positive path
mass.

Let $\theta(z)$ be the conditional probability of occupancy at a
fresh symbol. With $v=\mathbb E_z\theta(z)$, apply the
two-sample calculation of [labelled path tests §6](labelled-path-tests.md)
on the entire symbol set, keeping the square inside the integral.
It gives
$$
     \mathbb E v^2\le 2\mathbb E_{\,\mathrm{middle},z}
                               \theta(z)(1-\theta(z))+o(1).
$$
Here $v=1/2+o_{L^1}(1)$ by the degree bound. Conditional independence
gives
$$
   \mathbb E_{\rm walks}\rho
        =\mathbb E_{\,\mathrm{middle},z}(2\theta(z)-1)^2
        \le 1/2+o(1)
$$
on the restricted law. Send $\delta'$ to zero. This argument
retains a common mark on the two ends. An arbitrary restriction
on a pair of endpoints can destroy the independence given the
middle state.

## 6. Checks

[DATA] [Integer and rational checks](code/check_codex_return_responses.py)
on 47 nonempty boards covered 913 midpoint column laws, 75 with
more than one supported state. The midpoint test retained all
double-positive errors. There were 7,520 response entries,
818 exact interpolants and 404 singular systems, for which
interpolation was skipped. The script tests the full-space
linear systems and spectral Jensen up to the fourth power.
The projection and positive lower-limit assertions are analytic.
