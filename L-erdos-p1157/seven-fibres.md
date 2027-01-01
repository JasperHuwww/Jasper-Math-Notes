# A relative seven-slot estimate with a growing Latin quotient

[PROOF, provisional hand proof] The moment in this note is measured
on the entire table and divided by the order of the quotient. A
uniform bound on the moment of each filling is unnecessary. The
conclusion is an absolute mean over physical targets, including
targets chosen by inspecting the table. At half it gives six uniform
marginals for one law in a class of lifts.

## 1. Statement

Let $n=mh$. Give each part $m$ names with fibres of size $h$.
Let $B$ be an arbitrary partial Latin table on the names. The
physical partial Latin table $T$ uses only boxes in $B$. Each
box $e$ carries a partial Latin table $T_e$ on three $h$-sets.
Use
$$
 d_e=|T_e|/h^2,\quad \varepsilon=m^{-2}\sum_{e\in B}
       d_3(h1_{T_e}-d_e),\qquad R=\max(1,\mathcal N_T/(mn^4)).
$$
The norm $d_3$ uses the probability of the physical fibres, and
its three independent unary tests may be different at every box.
For every name target $q$ let
$$
       g(q)=m^{-3}\sum_{\omega\to q}\prod_{v\ne000} d_{\omega_v}
$$
where $\omega$ ranges over the seven-slot assignments in $B$
with that target. As usual include repetitions. Let $G_7(t)$ be
the physical count at a target $t$. Write $\mathbb E_{t\mid q}$ for
uniform independent physical lifts of its three names. Then for
**any** partial Latin table $L$ on the names,
$$
 \boxed{\quad
  \frac1{m^2}\sum_{q\in L}\mathbb E_{t\mid q}
     \left|\frac{G_7(t)}{mn^2}-g(q)\right|
          \le C R^{3/5}\varepsilon^{1/20}.\quad}                   \tag{1}
$$
One may use a different mark in each of the seven slots, replacing
$d_e$ by the corresponding seven densities in the product and
$\varepsilon$ by the largest of the seven mean errors, keeping
the original $R$. In particular the same estimate holds for every
fixed colour word under the individual error hypotheses. There is
no hypothesis on the palette-independent growth of $m$ versus $h$.

Taking $L=B$ concerns the name cells in which three owners in the
**same cell** can occur. When $B$ is a group table the support of
the proofs itself lies above $B$. In the general case (1) on one
$L$ does not estimate the sum over all $m^3$ name targets.

## 2. A scalar estimate on individual boxes

Put $\mu=n1_T$ and let $\mu_0$ be its average on name boxes, equal
to $m d_e$ on $e$ and zero otherwise. Use $W,W_0$ of
[seven flattenings](seven-flattenings.md) on these two inputs.
Then $W_0(t)=m g(q)$ for $t$ over $q$. On each box set
$J_q=(W-W_0)/m$, and let $\beta_q$ be the supremum of its product
test with three unit $L^2$ factors inside that box. We have
$$
                 m^{-2}\sum_{q\in L}\beta_q
                          \le C\varepsilon^{1/4}.                  \tag{2}
$$
In fact the nine internal physical variables contribute $m^{-9}$
per choice of their names and the seven input slots contribute
$m^7$ times the densities $h1_{T_e}$. After the last division
by $m$, each base assignment has coefficient $m^{-3}$. Its
unit product error is at most $C\sum_v \varepsilon_{\omega_v}^{1/4}$
by seven flattenings §4, with $\varepsilon_e=d_3(h1_{T_e}-d_e)$.
For a constant reference this needs just the six path changes
and the final constant test.

A prescribed entry in any one base slot belongs to at most $m^3$
assignments even when the target is left free. To see the count,
use the graph with seven slot vertices, three external leaf
vertices and twelve edges. Expose from the prescribed slot
by the following rule. Use a spanning tree on
the **other six slots plus a single vertex collecting all
external stubs**, avoiding the prescribed slot. Such a tree
exists since the full cube remains connected on deleting one
vertex. The three edges at the prescribed slot are fixed. Of
the nine remaining edges choose the three off this six-edge
tree freely, and solve towards the collecting vertex by pair
uniqueness. This proves the bound. With the target fixed instead,
take a spanning tree of the punctured cube and choose its three
non-tree edges freely. Thus $0\le g\le1$. Sum the slot bounds
and use concavity to get (2).

## 3. Projections controlled by the whole table

In the $X$ view keep only output boxes over $L$. This is a
matrix compression by corresponding row and column blocks.
The row blocks are individual $X$-names $i$. The column block
for $i$ consists of the pairs of names $j,k$ with $(i,j,k)\in L$.
They are disjoint by pair uniqueness. First discard unused columns,
then multiply each row block and the corresponding column block
by the same independent fair sign. Averaging preserves just the
desired blocks and contracts every Schatten norm of order at
least one.

For $i$ form $J_i$ from one physical $X$ fibre to a list of $m$
pairs of physical fibres, with one column block for each $Y$
name, padding by zero if $L$ has no answer. Its kernel is $J_q$
on each present box. The measure on the list is uniform, including
the padding. The ordinary normalized matrix of this operator is
exactly its block in the compressed $W-W_0$. Indeed its entries
are $J_q/\sqrt{m h^3}$, equal to $(W-W_0)/n^{3/2}$. The cube
moment of $\mu_0$ is bounded by the original moment by seven
flattenings §7. By (1) there and direct sums,
$$
    \frac1m\sum_i\|J_i\|_{S_{4/3}}^{4/3}\le 2^{4/3}R.                \tag{3}
$$
In particular this does not charge a separate mixed sixth trace
on every starting fibre. The same proof works on the $Y$ view.

In each $X$ fibre retain the top $k$ left singular vectors of
$J_i$ (at most $h$). Write $P$ for the resulting projection,
and similarly $Q$ on $Y$. By (3) the cost of $(1-P)J$ in the
left side of (1) is at most $CR^{3/4}k^{-1/4}$, by taking $L^2$
on each padded block and then averaging. This bound also applies
to $P(1-Q)J$, since $P$ contracts $L^2$ **on every individual
box**. Finally $PQJ$ costs at most $k\beta_q$ on each box in
$L^2$ by contracting against the two lists of vectors. Therefore
the error is at most
$$
         C(R^{3/4} k^{-1/4}+k\varepsilon^{1/4}).
$$
Optimize as in seven flattenings §3. At $\varepsilon=0$ the two
inputs agree. This proves (1).

## 4. A six-marginal consequence on arbitrary group bases

Take $B$ to be the full table of a group of order $m$, with the
third axis inverted if needed. Suppose as $n\to\infty$ that
$$
       h\to\infty,\qquad
       R^{12}\varepsilon=o(1),\qquad
       m^{-2}\sum_{e\in B}|d_e-1/2|=o(1),\qquad
       \sum_{e\in B} N(T_e)=o(m^2 h^3),                            \tag{4}
$$
where $N$ counts four distinct entries on at most seven physical
vertices. The last assumption is local to the individual boxes.
For example it follows from $N(T)=O(n^2)$ and $h\to\infty$.
Under (4) there are
$$
           (1/8+o(1))n^3/m
$$
originally missing targets, each having $(2^{-7}+o(1))mn^2$
injective seven-slot proofs. The targets have all three owners
in their own box, with **all three opposite tip pairs missing
in the entire table**. For uniform choice on this target family
each of the six individual owner and tip-pair laws tends in
total variation to the appropriate uniform law (on entries or
on holes). The same holds for uniform choice on the retained
proofs. In particular every target has three comparisons of
length at most eight using actual entries of $T$.

Indeed in a group base every seven-slot assignment has a legal
target by the alternating product along the two paths. For a
fixed target, the three internal names in the output direction
must satisfy $s=cb^{-1}a$ in the convention of
[seven-slot transfer](seven-slot-transfer.md). Choose $a,b$
and the starting name on the opposite face freely. All remaining
letters are then determined by the complete group matchings.
This gives exactly $m^3$ assignments. A direct formula with
$XYZ=1$ is that the path labelled $a,b,c$ from $y$ ends at
$y^{-1}a^{-1}bc^{-1}$. It follows by the same prescribed-slot
count as in §2 that $g(q)=2^{-7}+o_{L^1}(1)$ averaged on $B$.
Apply (1). Thus outside $o(n^3/m)$ legal physical targets
$G_7(t)=(2^{-7}+o(1))mn^2$, with a common error tending to zero.

Here are details on the six marginal assertions, so that no
independence between different arms is being assumed. Work
inside each name box of $B$. Its three shadow errors from $1/2$
in unary cut tests are at most $\varepsilon_e+|d_e-1/2|$.
For any one pair, integrating the product of the other two
shadows in the third letter gives $1/4+o_{L^1}(1)$, in average
over boxes. This follows by the matrix product estimate in
[seven tip tests §3](seven-tip-tests.md), using that a bounded
kernel of small cut has small fourth trace. Thus the number of
three-owner triples is $(1/8+o(1))m^2 h^3$, with uniform owner
marginals up to $o(1)$ in total variation. On each orientation
the mean plus fraction tends to zero by (4) and $1/h=o(1)$.
The minus fraction tends to zero by the same two-shadow estimates
and [negative capacity (1)](negative-capacity.md). Swap the two
arms at the pivot, keeping their actual two tips. At a fixed tip
pair the simpler two-arm count divided by $h$ is the product
average of two shadows, again $1/4+o_{L^1}(1)$. At a hole only
the minus records fail to supply the third owner. At an occupied
pair the successes are plus records. This proves the claim on
all three tip laws. Outside the box no other entry can use its
physical pair, by the Latin property of the base. The uniform
comparison is on the full global hole sets since the boxes
partition each physical pair grid.

Finally discard actual targets and targets with any occupied tip
pair, at cost $o(m^2h^3)$ as above. Excluding noninjective proofs
for any of the three split cubes costs $O(n^4)$ proofs over all
targets by [eight count §3](eight-count.md). This is $o(n^5)$, the
appropriate unit since $(n^3/m)mn^2=n^5$. Use Markov and the
absolute mean comparison to complete the selection. This is a
statement about certified loose triangles. A new entry at the
meeting point could complete a Pasch. No old fourth entry has
been proved to exist.

## 5. A single shared query and an actual-hit alternative

For $e=(i,j,k)$ let $\mu_e=h1_{T_e}$ and use the following error,
which can be much smaller than the mean local trilinear error.
$$
 \omega_X=\frac1m\sum_i\sup_{|a|\le1}\frac1m
       \sum_{e:\,e_X=i}\sup_{|b|,|c|\le1}
        |\mathbb E(\mu_e-\mathbb E_X\mu_e)a(x)b(y)c(z)|.
                                                                    \tag{5}
$$
The test $a$ on that $X$ fibre must be the same in all its incident
boxes. All three pair shadows in a box are written $F_e,G_e,H_e$ as
before, and $\zeta_F$ denotes
$m^{-2}\sum_{e\in B}\sup_{|a|,|b|\le1}|\mathbb E(F_e-d_e)ab|$.
The two tests in this last definition may depend on the whole
box. Define $\zeta_G,\zeta_H$ likewise.

For a single table (1) holds with
$$
          \varepsilon\quad\text{replaced by}\quad
          \omega_X+\zeta_F+\zeta_G+\zeta_H.                        \tag{6}
$$
It also holds with $\omega_X+\omega_Y+\omega_Z$ alone. The following
is a consequence for a **specified pivot**. Suppose $h\to\infty$,
$B$ is full, $m^{-2}\sum_e|d_e-1/2|=o(1)$ and $R=O(1)$.
If $\omega_X+\zeta_F+\zeta_G=o(1)$ and the left side of (1) stays
above a fixed positive number on some choice of masks $L$, then
$$
                  \sum_{e\in B} Q_X^\circ(T_e)\gg m^2 h^3.          \tag{7}
$$
Here $Q_X^\circ$ uses distinct actual arms on the $X$ pivot, with
both crossed $YZ$ pairs present. This gives
$\Omega(m^2h^3)=\Omega(n^3/m)$ four-sets using at most seven physical
vertices. Alternatively just $\omega_X=o(1)$ and that same proof
count defect force $\sum_e N(T_e)\gg m^2h^3$ without prescribing a
pivot. These are sufficient tests. There is no inference that the
defect is always present.

To deduce (7), on a subsequence with the putative vanishing count
apply [pivot loads (1)](pivot-loads.md) at the $X$ pivot inside
each box. The $O(h^2)$ repetitions per box do not matter. In
probability on the base entries the box density tends to $1/2$
and the local count divided by $h^3$ tends to zero. The cited
inequality for two classes makes every rectangle excess over half
negligible, uniformly in the rectangle. The complementary rectangles
and the density bound give the absolute error as well. This gives
$\zeta_H=o(1)$ by boundedness, a contradiction to (6). The assertion
with $N$ uses all three rotations. In §4, under the other assumptions
of (4) and $R=O(1)$, **$\omega_X=o(1)$ alone can replace the
$\varepsilon$ condition**, since all three cut errors then tend
to zero.

### Proof of (6)

For a fixed list of unit $L^2$ tests $a_i$ on the $X$ fibres set
$$
 M_e(a_i)=\sup_{\|b\|_2,\|c\|_2\le1}
       |\mathbb E(\mu_e-d_e)a_i b c|,\qquad
       t=\omega_X+\zeta_H .
$$
Uniformly in the list,
$$
                    m^{-2}\sum_e M_e(a_i)^2\le C t^{1/2}.          \tag{8}
$$
For the centered part use a common clip on each level set. At a threshold $0<r\le1$, clip all three factors at
$C_0/r$ with $C_0$ an absolute large constant. The sum of the
three tail errors is at most $r/2$. Consequently the proportion
in $m^2$ units where the centered unit test exceeds $r$ is at
most $C\omega_X/r^4$, by (5) with this **one** choice of clipped
list for that threshold. The test is at most two, and integrating
$2r\min(1,C\omega_X/r^4)$ (with the bound at one used up to two)
gives the claimed square estimate. The remaining part uses
$|\mathbb E a_i|\le1$ and the box norm of $H_e-d_e$, whose fourth
power is at most its unary cut error. This proves (8), including
zero by continuity of the bound.

For fixed such $a_i$ evaluate $J_q$ against $a_i,b,c$ with
arbitrary unit tests on the other two fibres at $q$. On each
name assignment change the neighbor carrying the external $X$
variable **first**. Its path-factor estimate costs at most
$M_e(a_i)$, since the free end there carries exactly the selected
test. Change the other slots in connected order ending at the
antipode. After the first change every slot has a free variable
as in seven flattenings §6, and the final constant test vanishes.
The remaining cost is the sum of at most five individual shadow
box errors in the visited slots. Squaring, averaging on assignments
and using the prescribed-slot count of §2 gives
$$
 \frac1{m^2}\sum_{q\in L}
     \sup_{\|b\|_2,\|c\|_2\le1}|\langle J_q,a_i b c\rangle|^2
       \le C(\omega_X+\zeta_F+\zeta_G+\zeta_H)^{1/2}.              \tag{9}
$$
The box letters $b,c$ in this display are tests at the target, not
the base step names of §4. Use (9) separately on each one of the
first $k$ lists of left singular vectors from §3, padding by zero.
On $PQJ$ there are at most $k$ choices on the second axis for each
such list. Cauchy and (9) therefore give the same cost as §3 with
(6), proving the claim.

### Using all three shared queries without any shadow tests

Include the constant direction first in each of the fibre projections
of §3, adding the chosen $k$ singular vectors and orthonormalizing
within that span. In the retained term with a mean-zero $X$
basis vector the first replacement suffices. Indeed the constant
replacement annihilates this test, so only the centered part of
(8) is needed. With $X$ constant and the $Y$ basis vector mean
zero, use the same reasoning with $\omega_Y$. For the term with
both constant, project the $Z$ axis too, at the same tail cost,
and use $\omega_Z$ for its nonconstant vectors. For the constant
on all three axes one needs a separate mass check. It suffices to
change each of the seven slots to $d_e$ using the trilinear
tests on **constants at the external ends** whenever possible.
The following detail avoids assuming uniform individual shadows.

First change the three neighbors of the puncture. At such a slot
the external variable is integrated. Write the resulting shadow
difference on its remaining variables $v,w$ as
$$
     (S_e-\mathbb E_v S_e)+(\mathbb E_v S_e-d_e).
$$
For the first part take the open path with the $w$ direction as
the three shared labels. The slot being changed is an end of this
path. The factor at $v$ is a bounded test obtained from the two
other slots of the path. Crucially, if their base entries are both
fixed, this test is fixed regardless of $e$. The face supplies a
bounded test at $w$, which may vary with all names. For the second
part reverse the roles of the directions, putting $v$ on the shared
labels and using the other path to supply a fixed test at $w$.
In this case integrate out $v$ in $S_e$ and the face separately.

Here is the count for the first part. For each fixed name of $v$
there are at most $m^2$ choices for the other two path entries,
successively using the shared letter. Given the full path, there
are at most $m$ ways to fill the opposite face, since a starting
point and the three labels determine it. Drop all restrictions on
the target for this upper bound. With the two path entries fixed,
the sum over $e$ incident to the given name of $v$ is bounded by
the inner supremum of (5) for that name times $m$, integrating
the original external variable against one. Summing and dividing
by $m^5$ gives at most $\omega_V$. The second part costs at most
$\omega_W$ in the same normalization, where $V,W$ here denote the
parts of $v,w$. Previous constant replacements are bounded by one.

After these changes the remaining graph is a star with center
$111$. Change each leaf to its constant. Fix the base entry at
the center and the other two leaves. This fixes a test bounded
by one on the remaining spoke, by the pair caps. Factors from
the first three constant replacements can depend on the missing
leaf name, but multiply the entire term by scalars in $[0,1]$
and can be dropped after absolute values. Given the spoke name
there are at most $m^3$ ways to make the fixed choices and the
three already changed entries are forced, if present, by their
two internal names. Thus (5) on the spoke bounds this change as
well. The final center has its exact mean. This gives
$O(\omega_X+\omega_Y+\omega_Z)$ for the mean absolute error of
the constant term. All previous projected costs are
$O((k+1)(\omega_X+\omega_Y+\omega_Z)^{1/4})$ or smaller, since
in the first two cases the last axis can still be tested in its
entire unit ball. Optimize as before.

## 6. Shared and private tests can differ at bounded relative moment

Let $h=2^r\to\infty$ and $m$ be a power of two at least $h^2$.
Use elementary binary addition for the base. Inside box $e$ put
$y+z=\pi_e(x)$ on the binary group of order $h$, for independent
uniform permutations of the $X$ fibre. All shadows are full.
Every local error in §1 is at least one, by taking a nontrivial
character on $y,z$ and its pullback by $\pi_e$ on $x$.
Nevertheless there are choices with $R=O(1)$ and $\omega_X=o(1)$.

Indeed for a common $a$ the inner test at one cell is at most
$\max_{\chi\ne1}|\langle a,\chi\circ\pi_e\rangle|$ by orthogonality
on the binary group. Pick one maximizing character per cell.
The squared average of the absolute correlations is at most
$1/m$ plus the mean over distinct cells in the same row of the
largest absolute inner product between their two lists. To see
this, sign each chosen vector to make its correlation nonnegative
and bound the norm squared of their average. The expected maximum
on a pair of lists is $o(1)$, uniformly in $m$. For a fixed pair
of characters, the inner product has mean zero and changing two
images in one permutation costs at most $4/h$. Revealing images
one by one gives a martingale with increments bounded by $4/h$
by transposition coupling. The exponential moment bound for a
mean-zero variable in $[-c,c]$ is $\cosh(tc)\le e^{t^2 c^2/2}$
by the chord bound (as an upper bound on the moment). Iteration
and a union bound over $h^2$ pairs gives the assertion. Thus the
expectation of (5) tends to zero by Cauchy.

For the moment use four prescribed physical $X$ letters on an
ordered rectangle. A fraction $1/m$ of name words are compatible.
Condition on compatibility. For each of $m$ starting $Y$ names
the number of returns is $h$ if the four values of $\pi_e(x)$
sum to zero and zero otherwise. Let $J$ count successful names.
By the ordinary paired-rectangle formula
$\mathbb E_{\rm permutations}\mathcal N_T/(mn^4)
=(h/m)^2\mathbb E J^2$ with the last expectation conditional on
compatibility and also averaging the physical letters. Repeated
$X$ names in the word have probability at most $6/m$. Otherwise
the four involved cells are distinct, and the sets of four for
different starts are disjoint by the four distinct $X$ names and
the bijections along the base path. Hence $J$ has the binomial
law with parameters $m,1/h$ there. Using $J\le m$ on the exceptions
bounds the last scaled moment by $1+h/m+6h^2/m$. Markov gives
the simultaneous choices. This separation concerns the relative
proof estimate. The full example has many actual four-sets.

## 7. Two shared axes and just the degrees on the third

There is another replacement for $\varepsilon$ in (1), namely
$$
     \tau=\omega_X+\omega_Y+\theta_Z,\qquad
     \theta_Z=m^{-2}\sum_{e\in B}
            \mathbb E_z|\mathbb E_{x,y}\mu_e(x,y,z)-d_e| .         \tag{10}
$$
In particular at the half-density and bounded-$R$ assumptions of
(7), if $\omega_X+\omega_Y=o(1)$ and the defect in (1) is bounded
below, then (7) holds **separately at each of $X,Y$**. No other cut
errors are hypotheses here. Indeed the putative vanishing of the
count at either pivot on a subsequence forces $\theta_Z=o(1)$ by
the local pivot argument of §5, using just the column degrees at
that step.

The reason for the degree term is geometric. After two external
tests have been averaged out, the four slots on the remaining
face form a square of bounded kernels. On that square both
directions used in (10) are available even at the antipode.

Take the expanded projections containing constants from §5.
All terms with a nonconstant $X$ or $Y$ direction have already
been bounded, using just their corresponding (5). To treat the
last list, first take a single **bounded** test $a_k(z)$, one per
$Z$ name. We claim
$$
           m^{-2}\sum_{q\in L}
                   |\mathbb E_{t\mid q} J_q(t)a_{q_Z}(z)|
                            \le C\tau.                             \tag{11}
$$
Work assignment by assignment in the same normalization $m^{-5}$
as before. Write vertices as binary strings in $X,Y,Z$ order.

1. Change $100$ to its constant. After integrating the external
   $X$ variable the difference is
   $(H_e-\mathbb E_y H_e)+(\mathbb E_y H_e-d_e)$.
   Use the open path with $Z$ as shared labels. On the first
   term the test at $y$ comes from $110,010$, and the face test
   carrying $a_k$ is bounded by one. The count from §5 charges
   $\omega_Y$. The second term costs at most the $Z$ degree error
   at this entry, since both factors are bounded. The prescribed
   slot count prices it at $\theta_Z$ after averaging. Change
   $010$ similarly, paying $\omega_X+\theta_Z$.
2. Now $110$ has two free variables. Its remaining function is a
   $Z$ degree, so change it to its constant at cost $\theta_Z$.
   To see the bound on its test directly, integrate the three
   other $Z$ variables of the upper square, including the factor
   $a_k$ at $001$. The resulting three kernels are bounded by one.
   Integrating the fourth slot at fixed spoke against these three
   kernels costs at most one by the pair caps.
3. The upper face now has three $XY$ shadows at $101,011,111$
   and the kernel $\mathbb E_z\mu_e(x,y,z)a_{e_Z}(z)$ at $001$.
   Each is bounded by one. Change each of the three shadows to
   its mean. For the part centered in $X$, fix the other internal
   variables of the square except the two incident to the slot.
   The test on the $X$ side is determined by the **neighbor on
   that side**, its entry, and the fixed physical argument. This
   holds also when that neighbor is $001$, because the test list
   is indexed by the neighbor's own $Z$ name. The other test at
   $Y$ may vary with the entire assignment. The part averaged in
   $X$ and centered in $Y$ uses the other neighbor instead.
   Previously removed scalar factors are bounded by one and can
   be dropped after absolute values.

   For clarity, given the slot entry and its chosen neighbor,
   three of the four square edge names are determined. Choose the
   fourth in at most $m$ ways. This fixes the whole upper face
   by pair uniqueness. With its three spoke names fixed, the lower
   path admits at most $m$ starts. Thus each ordered choice of
   slot and neighbor entries costs at most $m^2$ completions. Given
   the shared name there are at most $m$ choices for the neighbor
   entry. Sum over the changing slot first using (5), and then
   integrate the fixed physical arguments. This costs at most
   $\omega_X+\omega_Y$ per square change.
4. Only the integrated $001$ term remains. The degree bound at
   its $Z$ name costs $\theta_Z$. This proves (11).

For a list of unit $L^2$ vectors, clip at $\tau^{-1/2}$ when
$0<\tau<1$. The integrated absolute kernels on the $Z$ fibre are
bounded by two in each box, by the marginal bounds on each actual
assignment and the $m^3$ count. Therefore (11) gives $O(\sqrt\tau)$
with unit vectors, including their tails. Summing over the last
$k+1$ basis vectors costs at most $C(k+1)\sqrt\tau$. Together
with §5's other two projected terms the bound is
$C(k+1)\tau^{1/4}$, sufficient for (1) with (10). For $\tau=0$
take arbitrary clip levels and then let them grow. For $\tau\ge1$
use the trivial absolute mean bound two.

## 8. Checks and scope

[DATA] [Fibre checks](code/check_codex_seven_fibres.py) include 21,323
name assignments, 149,261 encodings with a prescribed slot, 6,433
lifted name diagrams and 4,215 physical targets over 26 masks. The
base solver uses a spanning tree and includes the noncommutative
group of order six and a nonclosing Latin table of order five.
[Shared-query checks](code/check_codex_seven_shared.py) include 691
constant telescopes, 36 summed bounds on the path and star,
26,624 compatible physical words for the permuted binary cells,
1,542 upper square contractions, and the estimate (11) with 480
bounded third-axis queries. All three scripts for these notes use
integer or rational identities. No asymptotic statement is verified
by these tests.

The one-pivot conclusion (7) needs both the specified small errors
and a positive discrepancy in a seven-slot observable. The case
where the proof counts track the prediction remains a possibility
for this method. The comparable count in §4 is on missing targets
whose tip pairs are holes, and itself supplies no actual fourth
entry. The full BES problem remains open here.

## 9. Global density and a finite test for actual four-sets

The local density hypothesis in the two-axis actual-hit result
of §7 can be removed. Suppose only $d=|T|/n^2\ge 1/2-o(1)$,
$h\to\infty$, $R=O(1)$ and $\omega_X+\omega_Y=o(1)$.
The name table may be partial. In the definition of $g$ replace
every $d_e$ on $B$ by $1/2$, and write $\mathcal D$ for the
supremum of the left side of (1) with this replacement over all
partial Latin masks $L$. If $\liminf\mathcal D>0$, then
$$
          \min_{P=X,Y}\sum_{e\in B} Q_P^\circ(T_e)
                           =\Omega(n^3/m).                        \tag{12}
$$
This remains true with the original prediction $g$. If $B$ is a
group, the new prediction is simply $2^{-7}$ on $B$ and zero
off $B$, and the supremum is attained by $L=B$. The same global
density relaxation works for §4 with $R=O(1)$ and the local
four-set upper bound there. In that case apply the next argument
before using §4.

Here is a finite form. For $0<\lambda\le1/2$ let $f(\lambda)$ be
the positive threshold in [one shadow splits (1)](one-shadow-splits.md)
at initial size one. Explicitly, set
$$
 c=\lceil16/\lambda\rceil,\quad t=\lceil20/\lambda\rceil,\quad
 w_0=1,\quad
 w_{i+1}=w_i(c+2)^{\lceil64w_i/\lambda^2\rceil},\qquad
 f(\lambda)=\lambda^4/(4096w_{t-1}).
$$
Use $\Delta=(1/2-d)_+$ and
$$
  A=\frac1{m^2h^3}\min_{P=X,Y}\sum_{e\in B} Q_P^\circ(T_e),\qquad
  b_\lambda=\lambda+\frac{A+d/h}{2 f(\lambda)}.
$$
Then
$$
 \mathcal D\le C R^{3/5}
        (\omega_X+\omega_Y+4b_\lambda+2\Delta)^{1/20}
                                +7(2b_\lambda+\Delta).             \tag{13}
$$
For the original prediction omit the last term. The constant $C$
is absolute as in (1), (10).

Indeed use the minimizing pivot throughout. Include dummy empty
cells to give $m^2$ cells in averages, without adding any assignments
to $B$. Write $d_{e,z}=\mathbb E_{x,y}\mu_e(x,y,z)$ and
$b=\mathbb E_{e,z}(d_{e,z}-1/2)_+$. For the chosen pivot the one
shadow splits test uses the remaining non-$Z$ part as rows and $Z$
as columns. Its hypothesis at size one is exactly a cell average
of $(d_{e,z}-1/2)_+$ at least $\lambda$. The normalized total
including repetitions is $A+d/h$. Thus the fraction of cells
passing that threshold is at most $(A+d/h)/f(\lambda)$. Since
the positive part is at most $1/2$, we have $b\le b_\lambda$.
Consequently
$$
 \mathbb E_e|d_e-1/2|
 \le\mathbb E_{e,z}|d_{e,z}-1/2|=2b+1/2-d\le2b_\lambda+\Delta,
 \qquad \theta_Z\le4b_\lambda+2\Delta.
$$
Use (10), and telescope the seven constants with the prescribed
slot count of §2. This gives (13). If $A$ tends to zero on any
subsequence, take the upper limit at fixed $\lambda$, then let
$\lambda$ decrease to zero. This proves (12), with distinct actual
arms. The global count is at least the right order by the bounded
multiplicity of a four-set. No cross between different name cells
was used.

The same display permits $R$ to vary. For example, suppose an
observed defect is at least $\xi>0$. Choose $0<\lambda\le1/2$
so that the right side evaluated at $b_\lambda=2\lambda$ is
strictly below $\xi$. Then
$$
                           A>2\lambda f(\lambda)-d/h.
$$
The last subtraction matters when $h$ is small. This test can
be very weak numerically and needs a genuine defect.

[DATA] The [shared-query checker](code/check_codex_seven_shared.py)
also checks the two degree projections on 5,760 local boxes and
the exact repeated-arm contribution in 768 aggregates. An initial
version used an integer zero for all-negative deviations, causing
an unintended floating-point division in an exact test. Using a
rational zero throughout restores exact arithmetic. Neither this
check nor the small-cell counts test the asymptotic pivot theorem.
