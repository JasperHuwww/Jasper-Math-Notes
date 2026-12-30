# Repeated chords on real circles with two-sided degree control

Local manuscript for [the rank-four test](next-dense-low-codegree.md). All
incidences below are **selected**. Multiplicity means the number of copies
of an unordered pair of distinct endpoints. A *gap* is the open arc between
successive marked points in cyclic order on one circle.

## Result [PROOF, manuscript]

There are arbitrarily large finite examples in the rank-four branch, with
$n=|W|$, $L=\max(1,\log\log n)$, $d\to\infty$ and $e\asymp nd$, for which
the following hold.

* One shore consists of planar points, the other of unit-sphere centers.
  The selected degrees on both shores are at most $d$. The selected
  common-neighbor bound $3\sqrt d$ holds on **both** shores. Either
  orientation, with all other rows empty, satisfies $nd<163840e$.
* The actual rectangular slack has rank four. No proper subspace of
  either four-dimensional factor carries a positive fraction of the
  selected incidences as the parameters grow.
* For **any** fixed $A,C>0$, any family of arcs on the given circles
  joining their marked points with multiplicity at most $CL^A$ and
  traversing at most $Ce$ gaps in total has size $o(e)$. In particular
  one cannot retain a fixed fraction by selecting consecutive arcs, by
  bounded skips, by imposing bounded congestion on each gap, or by
  deleting points from each circle and taking consecutive arcs afresh.

Here $d=o(n^{1/3})$. This refutes an unconditional arc selection principle
under the hypotheses of the node. It leaves open a principle restricted to
the **excess** regime $d/(n^{1/3}L)\to\infty$, and leaves open other
drawings, including paths that switch circles. The examples satisfy the
desired numerical estimate with room to spare.

## 1. Parameters and circular blocks

Identify the plane with $\mathbb C$. Take an integer $B\ge 3$ and put

$$
k=B^4,\qquad v=(k-1)B,\qquad R=k^3,\qquad
M=kR^v,\qquad d=M,\qquad q=M/B.
$$

There will be $M$ shapes, $q$ blocks per shape, and $B$ marked points
per block. A shape is indexed by a pole index $0\le a<k$ and a vector
$u\in\{0,\ldots,R-1\}^{v}$ with coordinates $(c,t)$, $1\le c<k$,
$1\le t\le B$. For positive rationals $y_a$ set

$$
 w_{a,t}=\frac1{t-i y_a}-\frac{i}{2y_a}
     =\frac{-i}{2y_a}\frac{t+i y_a}{t-i y_a},\quad
 r_{a,t}=\frac{t-i y_a}{t-i y_0},\quad
 \sigma_u=\prod_{c=1}^{k-1}\prod_{t=1}^B r_{c,t}^{u_{c,t}} .
$$

In particular $r_{0,t}=1$. With rational unit complex numbers $\rho_b$
chosen below, the marked offsets from the center are

$$
 z_{a,u,b,t}=\sigma_u\rho_b w_{a,t},
 \qquad 1\le b\le q,\quad 1\le t\le B .
$$

Their radius is $|\sigma_u|/(2y_a)$. Allow the enlarged exponent box
$-1\le u_{c,t}\le R$ when counting. Its shape count is
$k(R+2)^v=(1+o(1))M$.

**Chord identity.** For $s\ne t$ in a single block,

$$
w_{a,s}-w_{a,t}=\frac{t-s}{(s-i y_a)(t-i y_a)} .
$$

Changing the pole index from $a$ to any $a'$ preserves the ordered
displacement if we change the scale to

$$
\sigma_{u'}=\sigma_u\frac{r_{a',s}r_{a',t}}{r_{a,s}r_{a,t}} .
$$

This adds the two indicated coordinates for $a'$ and subtracts the two
for $a$, omitting index zero. Every original exponent vector thus moves
into the enlarged box. After translation to match one endpoint, the other
endpoint matches exactly.

## 2. Choosing rational data with bounded bit size

All bit sizes in this section are bounded by a fixed polynomial in $B$.
This matters because the required multiplicity cutoff depends on $n$.
In particular $\log M=O(B^5\log B)$. Let $m=\lceil\log_2 q\rceil$.
Take $q$ different subset products of

$$
\frac{1+i4^{-j}}{1-i4^{-j}},\qquad 1\le j\le m ,
$$

as the $\rho_b$. Their arguments lie in $[0,2/3]$ and differ by at
least $4^{-m}/3$. At the first differing index $j$ the term is at
least $4^{-j}$ and the subsequent tail is at most $2\cdot4^{-j}/3$.
Put $J=4^{m+4}$ and $y_0=1/J$. For every $y_a\in[1/J,2/J]$ the arguments
of the $w_{a,t}$ lie within $4/J$ of $-\pi/2$ and are strictly ordered
in $t$. Hence the marked points occur in disjoint consecutive blocks,
including after multiplication by any one scale.

We require a common modulus $Q$ for which the real and imaginary parts
of all the offsets can be reduced, and for which

$$
 z_{a,u,b,t}\equiv \rho_b w_{0,t}\pmod Q
$$

with **distinct residues for all $M$ labels $(b,t)$**. Congruences
are coordinatewise in the rational numbers with denominator coprime
to $Q$. A Gaussian rational is invertible there modulo $Q$ if its
squared norm is a unit.

To see this explicitly, let $D_\rho=\prod_{j=1}^m(4^{2j}+1)$ and
$D_0=2J D_\rho\prod_{t=1}^B((Jt)^2+1)$. Then $D_0\rho_b w_{0,t}$
has integral coordinates of absolute value at most $D_0 J$.
Choose $Q=1+4JD_0$. Multiplication by $D_0$ is invertible modulo
$Q$, and a nonzero coordinate difference of the integral vectors
has magnitude less than $Q$. Thus the labels are separated. Also
$2,J$ and all $t^2+y_0^2$ are units modulo $Q$.

Choose the remaining $y_a$ congruent to $y_0$ modulo $Q$. All $r_{a,t}$
then reduce to $1$, proving the residue claim even for negative
exponents. We can simultaneously make all radii distinct in the
enlarged box. Indeed, up to a common factor, their squares are the
rational functions

$$
 y_a^{-2}\prod_{c=1}^{k-1}\prod_{t=1}^B
 \left(\frac{t^2+y_c^2}{t^2+y_0^2}\right)^{u_{c,t}} .
$$

In the variables $y_1,\ldots,y_{k-1}$ the factors $y_c$ and
$t^2+y_c^2$ are pairwise nonassociate irreducibles over $\mathbb Q$.
Their valuations recover both $a$ and $u$. Each collision therefore
gives a nonzero polynomial after clearing denominators, of total degree
at most $10(v+1)(R+2)$. Take

$$
 S=1+100(B+1)(v+1)(R+2)[k(R+2)^v]^2,\qquad T=1+QS .
$$

Use the $S$-element grid $\{(T+Qj)/(JT):1\le j\le S\}$ for each
variable. Its elements have the required residues and sizes.
The product of all collision polynomials, including the additional ones
in §5, has total degree less than $S$ and cannot vanish on this grid,
by induction using the univariate root bound. Fix a choice where the
product is nonzero.

Finally a common positive denominator $D$ for all offsets, coprime to
$Q$, has polynomial bit size. Take the product of the rotation
denominator $D_\rho$, the coordinate denominators of every $w_{a,t}$,
and those of every $r_{a,t}$ and $r_{a,t}^{-1}$ raised to $R+1$.
These are reduced denominators. There are polynomially many factors
of polynomial bit size with polynomial exponents. This avoids a product
over the exponentially many shapes or blocks. Likewise an integer $U$
bounding all $|Dz_{a,u,b,t}|$ has polynomial bit size, by the product
formula for the offsets.

## 3. Translations, degree checks and the unit lift

Work first in coordinates multiplied by $D$. Take $H$ an integer
at least $M^2(1+U)$ and at most twice that value. Place a copy of
each original shape at every center $Q(x+i y)$, $0\le x,y<H$ integers.
Let $\mathcal C$ be these circles and $P$ the union of their marked
points. Radii separate shapes, so all $M H^2$ circles are distinct.
The residue of a point determines its label $(b,t)$. Within one shape
and label the center is therefore unique for a specified point.
There are at most $M$ incidences at a point and exactly $M$ on each
circle. For any one shape the $M H^2$ points are all distinct, and for
each label the whole union lies in one residue class in a square of
side at most $QH+2U$. Consequently

$$
 M H^2 \le |P| \le M(H+2U+2)^2=(1+o(1))M H^2 .
$$

Two distinct circles have at most two common points. Two distinct
points with the same label cannot occur on a single circle. For
different labels, fixing $a$ and subtracting the two marked offsets
determines $\sigma_u$ uniquely, even across blocks. Distinct radii
for fixed $a$ give at most one $u$, and the center is then determined.
Thus any two points have at most $k$ common selected circles, with
$k\le 3\sqrt M$.

Scale the entire picture by one positive factor so all radii $r$ are
strictly below $1$. Put the points at height zero and replace each
circle of planar center $c$ by $(c,\sqrt{1-r^2})$. The resulting
centers are distinct and disjoint from the plane. Take $W$ to be
the union. Each marked incidence is a unit pair. In either direction
take exactly these pairs and leave rows on the other shore empty.
Then $n=(2+o(1))M H^2$, $e=M^2 H^2$, $d=M$, $nd/e\to 2$,
$d^3/n\to0$, and $L=O(\log B)$.

The actual slack on the rectangle, including omitted pairs, factors as

$$
 (1,p_1,p_2,|p|^2)\cdot (|c|^2-r^2,-2c_1,-2c_2,1) .
$$

On each fixed shape the centers form a translated and scaled square
grid and the radius is fixed. For the points, each fixed label belongs
to a translated grid of side $H+O(U+1)$. A nonzero linear functional
on either factor restricts to a nonzero polynomial of degree at most
two in the two grid coordinates. It has $O(H)$ zeros on each grid
by the univariate root bound applied successively. Hence each proper
subspace captures $O(MH)$ vertices on its side and $O(1/H)$ of the
incidence mass. This proves full rank four as well.

## 4. Counting pairs and arcs

Let $\mathcal S$ be the set of unordered point pairs marked in the same
block of some original circle. For each witness and each $a'$ the
chord identity gives another occurrence in the enlarged shape box.
The translation matching the first endpoint is a multiple of $Q$ in
both coordinates by the residue identity. It moves the center by at
most $2U$ in each coordinate. Allow center indices from $-2U$ to
$H-1+2U$. The enlarged family has $(1+o(1))M H^2$ circles, and each
pair in $\mathcal S$ occurs on at least $k$ distinct ones. Hence

$$
 k|\mathcal S|\le (1+o(1))M H^2 q\binom B2=O(Be).
$$

For any arc family of multiplicity at most $K$, the arcs with both
endpoints in one block contribute $O(KBe/k)$. An arc of length at
most $s<B$ gaps joining different blocks must cross one block
boundary. There are $q$ boundaries per circle and at most $s^2$
possible pairs per boundary, giving $O(K e s^2/B)$ such arcs.
If the total length is $G$, longer arcs contribute at most $G/s$.
In particular the number of arcs is at most

$$
 O\left(\frac{KBe}{k}+\frac{K e s^2}{B}+\frac{G}{s}\right).
$$

Take $s=\lfloor B^{1/3}\rfloor$, $G\le Ce$, $K\le CL^A$.
Every term is $o(e)$. This counts even repeated uses of the same pair
on the same circle. The enlarged family served only for counting. No
extra incidence or vertex from it is needed in $W$.

## 5. Switching at a point succeeds in this example [PROOF]

In the very same examples one can draw $(1/2-o(1))e$ **simple**
edges by joining pairs of unused consecutive arcs at their shared
endpoint, switching from one circle to the other. The drawing has
$O(|\mathcal C|^2)$ crossings by [the switching lemma](rank-four-switching.md).

Pair off the nonzero pole indices in disjoint ordered pairs $(a,a')$,
leaving at most one nonzero index unpaired. At a point of label $(b,t)$
with $t<B$, for each such pair and each $u$ match the two outgoing
arcs to label $(b,t+1)$ if both shapes occur there. For each label, all
shapes occur on $(1-o(1))H^2$ common points. Indeed all their offset
grids lie in the same residue class and have shifts of at most $2U$
in each coordinate, so their intersection contains a translated grid
of side at least $H-4U-2$. Each outgoing arc is used at most once.
The number of paths is at least

$$
 (1-o(1))H^2q(B-1)R^v\lfloor(k-1)/2\rfloor=(1/2-o(1))e .
$$

For simplicity, write $f_t(y)=1/((t-i y)(t+1-i y))$. Up to the
common scale $D\rho_b$ and a common sign, the endpoint difference is

$$
 F_{u,a,a',t}=\sigma_u\big(f_t(y_a)-f_t(y_{a'})\big).
$$

For fixed $t$ these rational functions are nonzero and distinct even
up to sign, as $(u,a,a')$ varies. The zero along $y_a=y_{a'}$
distinguishes the pair, since a different pair involves disjoint
variables and the scale has no zero or pole on that diagonal at its
generic point. For the same pair cancel the difference. The exponents
of the distinct linear factors $j-i y_c$ determine $u$.
Exclude zeros and signed collisions when specializing in §2. There
are at most $3B M^2$ additional polynomials of degree at most
$10(v+1)(R+2)$ after clearing denominators, within the stated bound.

The endpoints determine the common label $(b,t+1)$ by reduction.
Their difference up to sign determines the matched pair and $u$.
Since the difference is nonzero, the ordering matching the prescribed
difference is unique, and subtracting the first arc displacement gives
the shared point. Thus no loop or parallel edge occurs. This recovery
uses the chosen rational parameters and does not establish a general
incidence bound.
