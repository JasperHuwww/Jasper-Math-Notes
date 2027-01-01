# Arbitrary density at eight independent boxes and two uniform images

[PROOF, provisional hand proof] This strengthens the strict half
result of [the bridge](eight-endpoint-bridge.md). The approach
uses its deterministic discarded incidences and its two state
types, but does not use a near-equality hypothesis on signs.
In particular it does not use the sign lists.

## 1. Statement

Use full abelian group bases $r=j-s$ and arbitrary prescribed
full Latin fillings of order $h$. Write $P,U,V$ for pivot,
unshuffled input and randomized output. Use $m$ for the group
order and $n=mh$. Relabel only $V$ in each box, with **uniform
ordered pairs of distinct images** and independence across **any
eight distinct boxes**. Let both orders grow at arbitrary
relative rates.

For any fixed finite palette the two-way seven-tag profile
comparison of [lift profiles §1](lift-profiles.md) holds jointly
on the two unshuffled pivots, with high probability. Consequently
for every fixed $\delta>0$ there is $c_\delta>0$ such that with
high probability **every** subtable of density at least $\delta$
has at least $c_\delta n^3$ unordered four-sets using **exactly
seven physical vertices at each unshuffled pivot**, counted
separately. The colouring or subtable may depend on the whole
exposed table.

In the comparison each base entry carries an arbitrary probability
vector indexed by its three tags. Use the same vectors in both
orientations. On a nontrivial base square the matched arms use a
common uniform pivot tag, the two crosses use separate fresh
pivot tags, and the other four tags belong to the four endpoints.
All seven tags are independent before reusing them in their
specified slots. Conditional colour draws are independent. Compare
densities in units $n^2$ and ordered colour counts in units $n^3$
with the model averages in units $m^2,m^3$. The same conclusion can fail at
the randomized pivot under these assumptions. See
[the three-image examples](binary-completion.md).

## 2. A closed two-step estimate on the physical matchings

Identify all copies of a fibre with $[h]$ when writing matrices.
For $j,z$ in the base group write $H_{jz,a}$ for the physical
matching from $U_j$ to $V_z$ at pivot $(j-z,a)$.
Use **Euclidean orthonormal coordinates** in matrix expressions,
so the vector representing a function in probability $L^2$
has entries divided by $\sqrt h$. Let $P_j,Q_z$ be positive
semidefinite matrices of trace at most one, with $P_j$ supported
on the mean-zero space. They may be chosen after exposure. Then
uniformly with high probability
$$
     \mathbb E_{j,z,a}
         \operatorname{tr}(Q_z H_{jz,a} P_j H_{jz,a}^*)=o(1).
                                                                  \tag{1}
$$
This uses only six independent boxes. By Cauchy in the
Hilbert–Schmidt inner product its square is bounded by
$$
 \mathbb E_{j,k,z,a,b}\operatorname{tr}
      (P_k L_{ab}P_j L_{ab}^*),\qquad L_{ab}=H_{kz,b}^*H_{jz,a}.
$$
The diagonal $j=k$ costs $1/m$. For fixed different $j,k$
the supremum of the average over $z,a,b$ is bounded by the
supremum for rank-one $P_j,P_k$, by the spectral theorem.
Both can be taken on the mean-zero spaces. That supremum is at
most the norm of the mean over $z$ of
$$
      D_z=\mathbb E_{a,b}
             |\operatorname{vec} L_{ab}\rangle
             \langle\operatorname{vec} L_{ab}|                    \tag{2}
$$
compressed to the tensor of the centered spaces. Here
$\operatorname{vec}$ stacks the matrix entries **without** dividing
by $\sqrt h$. Testing on a tensor of two unit vectors gives
the squared matrix coefficient in question.

For each fixed $b$, the $h$ matrices in $a$ are Hilbert–Schmidt
orthogonal by Latin uniqueness and have squared norm $h$.
Thus the uncompressed average over $a$ is an orthogonal
projection. The $D_z$ are positive contractions. At fixed $a,b$
the random permutation $L_{ab}$ has uniform ordered pairs of
images by independence of the two boxes. On the centered tensor
the expectation of (2) is $I/(h-1)$. Indeed the second moments
of permutation entries at identical positions, conflicting
positions and disjoint positions are $1/h,0,1/(h(h-1))$.
Acting on a matrix with zero row and column sums gives the claim.

Three different $z$ give independent operators. The three-factor
argument of [image requirements §2](image-budgets.md) bounds the
expected cube of the norm of the mean by
$3/m+1/\sqrt{h-1}$, using dimension $(h-1)^2$. Average the norm
bound over $j,k$ and use Markov, without a union bound over
any choice of $P,Q$. This proves (1).

## 3. Restricted transitions between the two kinds of repeated names

We recall the data needed from [the bridge §§3,8–10](eight-endpoint-bridge.md).
For a state $S=(j,j;s,t)$ with $s\ne t$, a step at $r$ leads
to $D=(l,k;z,z)$ where $l=r+s,k=r+t,z=j-r$.
The four-coordinate move sends
$$
      (u,u';v,v')\longmapsto
             (H_p^{-1}v,H_p^{-1}v';H_p u,H_p u'),\quad p=(r,a).
$$
Within a repeated name the two tags are separate variables.
The move is a bijection for fixed pivot. Use the full
denominator on states, treating omitted states as zero.

On $U_l\times U_k$ define
$A=\mathbb E_{r,a,b}(H_{r,l,b}^{-1}H_{r,l,a})\otimes
(H_{r,k,b}^{-1}H_{r,k,a})$, where the indices in this formula
are pivot name and input name as in the bridge. A forward
incidence from $D$ takes the $U$ pair $x$ to an old output pair
$q$ at $r,a$, before the shuffles. The other inverse images of
$q$ as the pivot tag varies form a set of size $h$ with uniform
law $\mu_{r,q}$. Discard the incidence if
$$
        \mu_{r,q}\{y:A(x,y)\ge\lambda/h\}\ge\theta .              \tag{3}
$$
This is the deterministic rule (15) there. It depends on $l,k$
and the displayed data but not on the repeated name $z$. The
same rule is used for states with all names distinct on each
side, and for moves in reverse with the very same incidence.

Let $R_r$ be the averaged retained move from $S$ to $D$.
The average from $D$ to $S$ is $R_r^*$. Put
$$
  L= I-\mathbb E_{v,v'\mid s,t}\quad\text{on }S,\qquad
  G_r=L R_r^* R_r L,\qquad K_r=R_r R_r^* .
$$
Here $L$ removes only the joint constant on the two $V$ slots
for fixed $u,u'$. The $K_r$ act at fixed $D$ with the corresponding
$S$ chosen by $r$. They do **not** contain $L$.

The $G_r$ depend on just two shuffles, at the two distinct
output names of $S$. The two inverse $V$ moves carry the
retention mask jointly, and the repeated target shuffle cancels.
Still
$$
                  \mathbb E_{\rm host}G_r\preceq 2I/h .          \tag{4}
$$
To check the point that the mask changes, expand at tags $a,b$.
The equal case costs $1/h$. For unequal tags the two $V$ factors
together are a diagonally weighted permutation of the two old
coordinates, with weights in $[0,1]$ determined before relabelling.
Each coordinate moves off itself. Conjugate independently in
the two coordinates. For each old ordered pair of distinct
locations its images are uniform ordered distinct locations.
Thus the expectation of the weighted permutation is its mean
weight times the tensor of the two uniform off-diagonal walks.
On $L$ the norm is at most $1/(h-1)$. The $U$ factor is a
deterministic permutation, also if its target shuffle was one
of the two shuffles just used. This proves (4).

The $K_r$ depend only on the one shuffle at the repeated $V$
name of $D$. Their average in expectation $M=\mathbb E_{r,\rm host}K_r$
at that state has trace at most $h^3$. For
$E=1_{\{M>h^{-2/3}\}}$, we have
$$
 \operatorname{tr}(E M^2)\le
              4h^2(\lambda+\theta)+2h^{5/3},\qquad
 \mathbb E_D\|(I-E)\widehat K\|^2=o(1),\qquad
                   \widehat K=\mathbb E_r K_r .                 \tag{5}
$$
The second estimate is in probability. For the first use
[bridge (16)–(17)](eight-endpoint-bridge.md) on the retained
Gram with the projection defined now from the retained mean.
Indeed the equal-tag part is diagonal at most $I/h$ and the
remaining squared Hilbert–Schmidt norm is at most
$2h^2(\lambda+\theta)$. The new rank bound remains $h^{11/3}$.
For the second use the eight-factor compression of bridge (9)
on $I-E$, with positive contractions and average mean bound
$h^{-2/3}$. The projection commutes with the **mean**. No
commutation with an individual move is required.

## 4. A bilinear comparison on repeated states

Let $W_*$ average the $R_r$ globally from $S$ to $D$, including
the averaging over source states at each target. Write
$\widehat G=\mathbb E_r G_r$ at fixed $S$. The symbols $L,E$,
$\widehat G,\widehat K$ also denote the corresponding direct sums.
We claim that with high probability
$$
              \sup_{X,Y}|\langle Y,W_* L X\rangle|=o(1),         \tag{6}
$$
where the fields have $L^2$ norm at most one in **each** state.
For this and subsequent limits take
$\lambda=\theta=\min(m,h)^{-1/100}$, for instance.

First control $\widehat K E W_* \widehat G^2$ in bilinear
pairings of this kind. Expand in four pivot names as in
[bridge (11)](eight-endpoint-bridge.md). Coincidences cost
$6/m$ by contraction. For distinct names the local matrix is
$$
                 K_{r_3} E R_{r_0} G_{r_1}G_{r_2}.
$$
The four factors use at most $1+3+2+2$ boxes disjoint across the
four names. In particular $E$ is deterministic. Integrate the
squared Hilbert–Schmidt norm from the right using (4) twice.
Use $K_{r_3}^2\preceq K_{r_3}$, $R_{r_0}R_{r_0}^*=K_{r_0}$,
and change $S$ to $D$ at fixed $r_0$. Extending the nonnegative
trace of the two separate means to all indices gives the bound
$$
               \frac4{h^2}\mathbb E_D\operatorname{tr}(E M^2)
                          \le16(\lambda+\theta)+8h^{-1/3}.
$$
As in bridge §5 this is on the state and index average before
conditioning on any success. Markov and Cauchy now give the
claimed vanishing pairings with the extra operators. By (5)
we can delete $E$ here, using that the fields after $\widehat G^2$
and $W_*$ still have norm at most one per state.

To remove the empirical factors, note the two Jensen bounds
$$
       \|W_*L X\|_2^2\le\langle X,\widehat G X\rangle,\qquad
       \|W_*^*Y\|_2^2\le\langle Y,\widehat K Y\rangle .
$$
Keep only spectrum above a fixed $\gamma>0$ of $\widehat G$
on $LX$ and of $\widehat K$ on $Y$, paying at most
$2\sqrt\gamma$. On these spaces invert $\widehat G^2$ and
$\widehat K$, respectively, at per-state cost at most
$\gamma^{-2},\gamma^{-1}$. These projections and inverses are
block diagonal. The bound just proved applies even to the
resulting adaptive fields after rescaling. Send $\gamma$ to zero.
This proves (6).

## 5. From two independent input names to a repeated name

For a board with input names $j,j'$ and output names $s,t$,
write $\Pi$ for the projection centering **each** tag separately
within its fibre. A corner product has the form
$$
     F(u,u';v,v')=f_{11}(u,v)f_{12}(u,v')f_{21}(u',v)f_{22}(u',v'),
$$
where each bounded real function is on the physical endpoints,
so in particular knows its own two names. Assume bounds one.
Let $W$ average the unrestricted rectangle moves over physical
pivots, including the swap. We claim uniformly on the same good
events that
$$
           |\langle\Pi F',W\Pi F\rangle|=o(1)                  \tag{7}
$$
for any two such products. The claim extends to mixtures of
bounded total variation. The test functions can depend on the
exposed table.

Omit $s=t$ or $j=j'$ at cost $O(1/m)$. A move at $p=(r,a)$ goes
to names $l=r+s,k=r+t,z=j-r,z'=j'-r$. Its target has tags
$$
       x=(H_p^{-1}v,H_p^{-1}v'),\qquad w=H_p u,\quad w'=H_p u'.
$$
In this formula the physical vertices specify which matching
blocks to use. Insert the factor
$$
           \xi=1-d_{r,q}(x),\qquad
           q=(\pi_{r,l}^{-1}v,\pi_{r,k}^{-1}v')                 \tag{8}
$$
using (3). The loss is $o(1)$ by
[bridge (19)–(21)](eight-endpoint-bridge.md) in the **reverse**
direction, with input $\Pi F'$ centered on the output tags
$w,w'$. Explicitly apply Cauchy after averaging over the tag $a$
at fixed names and $r$, then use (19) after rescaling the
bounded input. The displayed quantitative bound after (21)
tends to zero for our slowly decaying thresholds. This step
precedes any splitting of the products below.

Expand $\Pi F$ by first centering in $v,v'$ using the four terms
of inclusion-exclusion. For an integrated variable freeze one
uniform tag per name for its whole slot and average outside the
expression. In each term center in $u,u'$ last. The result is a
signed average of products
$$
      A_{j;s,t}(u;v,v')\,B_{j';s,t}(u';v,v'),
$$
with each factor bounded by two and centered in its first
argument. For $\Pi F'$ integrate first in the two $x$ slots and
center last in $w,w'$, obtaining
$$
      C_{z;l,k}(w;x)\,D_{z';l,k}(w';x)
$$
with the same bounds and centering. Only the displayed names
occur in each function. The frozen tags may be different in
different slots even when the names agree.

At fixed names, $p,v,v'$, the two integrations over $u,u'$ are
independent. The factor (8) uses neither variable. Apply Cauchy
with weight $\xi$ to drop the second integral, bounded by four.
Apart from an absolute factor, the squared bound is
$$
 \mathbb E_{j,s,t,r,a,v,v'} 1_{s\ne t}\,\xi
        \left|\mathbb E_u A_{j;s,t}(u;v,v')
                    C_{z;l,k}(H_pu;x)\right|^2 .               \tag{9}
$$
Here we restored $j=j'$ by nonnegativity and averaged out $j'$.
In particular $\xi$ is independent of the discarded names
$j',z'$ as a function of the sampled variables. The integral in
(9) uses **one common physical pivot**. Squaring introduces a
second independent $U_j$ tag $\tilde u$, with image
$\tilde w=H_p\tilde u$ under that same pivot. Thus (9) is exactly
$\langle Y,W_* X\rangle$ from §4, with
$$
 X=A_{j;s,t}(u;v,v')A_{j;s,t}(\tilde u;v,v'),\qquad
 Y=C_{z;l,k}(w;x)C_{z;l,k}(\tilde w;x).
$$
The contribution from $LX$ is $o(1)$ by (6). Centering in
$v,v'$ before duplication does not in general kill $(I-L)X$.

## 6. The surviving positive matrices

In orthonormal coordinates write
$$
 P_{j;s,t}=h^{-1}\mathbb E_{v,v'} A(\cdot;v,v')A(\cdot;v,v')^*,
 \qquad
 Q_{z;l,k}=h^{-1}\mathbb E_x C(\cdot;x)C(\cdot;x)^* .
$$
Here the vectors on the right consist of the raw values. These
are positive matrices with trace at most four, supported on the
centered spaces. In the $(I-L)X$ term the $v,v'$ dependence of
$X$ has been integrated out. At fixed pivot, changing $v,v'$ to
$x$ now gives independent uniform tags. The remaining matrix is
$Q$ with the weight $\xi$ inside its expectation, so is between
zero and $Q$ in positive order. The contribution in question is
therefore nonnegative and at most
$$
 \mathbb E_{j,s,t,r,a} 1_{s\ne t}
       \operatorname{tr}\big(Q_{z;l,k} H_{jz,a}
                                   P_{j;s,t} H_{jz,a}^*\big).     \tag{10}
$$
The factors $h^{-1}$ in the two definitions account for both
independent tags $u,\tilde u$.

Now use the abelian hypothesis. Fix
$i_1=j+s=z+l,\ i_2=j+t=z+k$ with $i_1\ne i_2$.
The remaining $j,z$ are independent uniform since
$(j,s,t,r)\mapsto(i_1,i_2,j,z)$ is bijective. The first field of
matrices is indexed by $j$ alone and the second by $z$ alone.
Apply (1), rescaled by sixteen, on **one and the same** good host
event for all $i_1,i_2$. This gives $o(1)$ in (10), proving (7).
No independence on boxes conditioned on the colour functions
has been used.

## 7. Diagonal replacement and the joint model

We check both hypotheses of [lift profiles §2](lift-profiles.md)
for each unshuffled pivot. For $|k|\le1$ let $\Box k$ be its
four-corner product, and $\mathcal C(k)$ the supremum of its
two-variable pairing with a product of two global unary tests
and any quotient-cell weight, all unit bounded. The diagonal
estimate is
$$
  |n^{-3}N_L(f,g,h_0,k)|^8\le\|W\Box k\|_2^2
                         \le \mathcal C(k)+o(1) .                \tag{11}
$$
Here $k$ lies on one cross and the other three tests are
arbitrary real functions of their respective entries bounded
by one. The first step is the box Cauchy argument of
[mixed lifts §2](mixed-lifts.md), using the domains of the
actual matchings.

For the second, decompose into the sixteen fibre tensor types,
each coordinate constant or centered. Moves permute the types
by one fixed swap. Thus the images of distinct types are
orthogonal. The constant type costs at most $\mathcal C(k)$
by contraction and the mean rectangle estimate there. In detail
multiply the mean in each rectangle by its sign, fix the second
physical row and column, and apply the definition of the cut
test on the first row and column.

For a nonconstant type with at most three active coordinates,
choose the direction with an active shuffled source coordinate.
The two-output-name coincidences in that direction cost
$O(1/m)$ in full denominators. Each Gram uses at most two
shuffles, as all target shuffles cancel. On this type it has
expectation bounded by $2I/h$, by the same derangement calculation
as (4) with no mask. The four-factor bound in dimension at most
$h^3$ gives $6/m+4/\sqrt h$ on the expected fourth power of the
norm of the mean Gram at each state. Average over states and use
Cauchy as in [half endpoint witnesses §2](half-endpoint-witness.md).
This bounds every bilinear pairing with field norms at most one
per state, including in the reversed direction. The moved field
itself has these norm bounds, so this controls its square norm.

Finally $W\Pi\Box k=\Pi W\Box k$ and $W\Box k$ is an average of
corner products. Indeed at each fixed physical pivot the new
corner function is $k(H_p^{-1}v,H_pu)$, with the appropriate
ordering of the two indices. Therefore (7) applies with the
second field $W\Pi\Box k$. This verifies (11), including for
tests chosen after seeing all permutations.

The weighted three-vertex discrepancy follows from the same
two-coordinate estimate on the two inverse matchings with
distinct output names. See [lift profiles §5](lift-profiles.md)
or [half endpoint witnesses §2](half-endpoint-witness.md)
for the expansion after dropping the pivot test. This allows
arbitrary quotient-cell weights. The orientation interchanging
$P,U$ has the same abelian form after relabelling names, and the
two good events intersect with high probability. Use the proof
of lift profiles §2 with only these two orientations, refining
common vertex partitions. Its reverse in §3 uses at most eight
boxes. Alternatively §7 there uses (11) to remove actual
intercalates and gives the reverse for arbitrary finite model
tag sizes. This proves the joint profile comparison of §1.

Use [abelian steps §1](abelian-steps.md) for positive-density
recurrence in either orientation, via tetrahedron removal. The
model transfer of [lift profiles §6](lift-profiles.md) first
trims using the mean over the crossed tag, then samples one
tag per base vertex. It remains valid for base intercalates.
Use density floor $\delta/2$ in the model. In full units the
expected proportion of physical intercalates in the whole host
is at most $1/m+1/h$, by the fresh uniform tags in the two
crossed boxes of a nontrivial base square. Repeated arms cost
at most $1/m$. Removing both and dividing by the bounded ordered
multiplicity proves the exact-seven conclusion. The positive
constant depends only on the density, independently of the
rate at which the two orders grow.
