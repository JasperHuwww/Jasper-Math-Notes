# Three uniform images in the affine obstructions

[PROOF, provisional hand proof] The following adjustment applies
to all three constructions in [six affine boxes](six-affine-boxes.md),
[eight affine boxes](eight-affine-boxes.md) and
[half colours](affine-half-colours.md).

## 1. Statement

Take the same bases, role sets, sign tests and flow inequalities.
For $l$ the number of frequency indices, use the new parameters
$$
     q=2,\qquad R=24l+120,\qquad d=l+R+l,\qquad b=d+1,\qquad h=2^d.
$$
Every permutation now has **uniform ordered images on distinct
triples**, and the prescribed six- or eight-box independence holds
exactly. All the previous separations and limiting counts hold.
In particular $\log_2 h=O(m)$ is possible with three uniform
images, and with high probability no tested frequency needs to
be changed. We give no assertion for bounded $h/m$.

## 2. Completion

In the two lists of frequencies use
$$
                     P_t=(e_t,u_t,0),\qquad Q_t=(e_t,v_t,0)
$$
with $l$ trailing zeros. Draw the $R$ free columns of height $b$
exactly as before and reserve the **first** $l$ columns for the
constraints. The last $l$ columns are not exposed. The rank
calculation is unchanged except for the value of $b$. At any
rank $1\le j\le c\le9$ the exponent in the failure estimate is
$$
             j(b+c)-R(j+1)=j(2l+1+c)-R\le-6l-30.
$$
Consequently the simultaneous test passes except at exponentially
small probability, since $l\ge m/2$. The same independent fallback
is used. The first $l+R$ columns of the selected matrices are
therefore exactly iid-entry on any allowed list of boxes, by
the conditional cycle projection proof. This includes the bias
bits in row $b$.

In each box inspect the linear parts (top $d$ rows) of this
prefix. If independent, complete the ordered list uniformly to
a basis and add fresh iid bias bits on the new columns. If
dependent, discard the prefix locally and draw an independent
uniform affine permutation. All coins in this step are private.
An iid prefix conditional on independence is uniform on ordered
independent lists, each having the same number of completions.
Thus each final map is uniform affine and the exact joint law
on any allowed list of boxes follows by independent local
operations. The inverse maps are used as before. In a binary
vector space every triple of distinct points is affinely
independent. Transitivity gives the claimed ordered images.

A given prefix is dependent with probability at most
$\sum_{j=0}^{d-l-1}2^{j-d}<2^{-l}$. A union bound over $m^2$
boxes suffices. In the successful case all equations on
$P_t,Q_t$ hold because the last $l$ coordinates are zero.
In all tests that use the maps in just one side of a matching,
the independent uniform prefix assertion given the frequencies
in the always planted experiment is preserved by this completion.
The same is true of independence from the vertex potentials on
that side. In particular the conditioning in
[half colours §§3–5](affine-half-colours.md) still works.
For the independent-arm pad calculation one only evaluates the
prescribed columns, even before completing them. The estimates
of frequency collisions there use $2^R$ in place of $q^R$.

## 3. The next image is different

Our law keeps every affine parallelogram of distinct binary
points a parallelogram. For four uniform distinct images this
event has probability $1/(h-3)$. Therefore the three-image
extension cannot by itself treat four images. This discrimination
is inside each box, separate from the small-list independence
across boxes.
