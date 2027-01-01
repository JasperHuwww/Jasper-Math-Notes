# Actual two-colour witnesses from two endpoint pivots

[PROOF, provisional hand proof] The conclusion concerns every
colouring after exposure. It uses no model of the ordered colour
profiles at the randomized pivot. The examples of
[binary completion](binary-completion.md) have this distinction
even with a third uniform image.

## 1. Statement

Use the full base $s=j-i$ of an arbitrary finite abelian group $G$
of order $m$. Use any prescribed full Latin fillings of order $h$.
Relabel just $Z$ inside each box, with **uniform ordered pairs
of distinct images** and independence on any **eight distinct
boxes**. Write $n=mh$. Suppose the pair partition hypothesis
of [endpoint rigidity §1](endpoint-rigidity.md) holds at both
$X$ and $Y$, with common lower fraction $\tau>0$. Thus at fixed
$Y$ name, the relative permutations on the $Y$ fibre at two
physical $X$ pivots over the same base $X$ preserve a common
partition of ordered pairs into classes of size $o(h^2)$, for
at least $\tau m$ choices of that base pivot. Impose also the
exchanged condition, allowing $o(m)$ exceptional names in each.

At $m,h\to\infty$ at arbitrary relative growth, with probability
tending to one **every two-colouring** has
$\Omega_\tau(n^3)$ monochromatic unordered four-sets using
exactly seven physical vertices. These can be taken from the
union of the two pivots $X,Y$. For example, take any addition
fillings with common coordinates on each input fibre. More
generally at each base input one may first impose an arbitrary
fixed coordinate bijection and at each box use an arbitrary
bijection of the output. Then the difference in each input
coordinate is preserved in the relative moves.

We prove this by contradiction along sequences. A sequence of
outcomes of the good events below and colourings with ordered
monochromatic probabilities $\mu_X+\mu_Y=o(1)$ is impossible.
All good events are independent of the colouring. The proof
is uniform for fixed $\tau$ as the two size parameters grow
and the exceptional fractions and maximum relative class sizes
tend to zero. A diagonal choice therefore gives a fixed positive
lower bound. To pass to exactly seven, above distinct matched
base cells there are four distinct boxes. Conditional on the two
matched entries the crossed pair at $X$ or $Y$ uses fresh box
permutations with uniform single images. Its two new pivot
coordinates, even when their names agree, coincide with
probability at most $1/h$ by Latin uniqueness. The base
repetitions cost $1/m$. Thus with high probability the fraction
of all descriptions using fewer than seven vertices is $o(1)$,
before colouring. Every unordered witness has boundedly many
descriptions.

## 2. A sign triple in each filling

The base positivity test of endpoint rigidity holds at both
pivots by abelian addition. Suppose $\mu_X+\mu_Y=o(1)$. Write
$f_{XZ}, f_{YZ}$ for the physical signs, equal on actual entries.
By [endpoint rigidity (2)–(3)](endpoint-rigidity.md), at both
pivots almost every actual matched square has **negative sign
product**. Also, up to $o(1)$ error in physical pair measure,
$$
 \begin{split}
 f_{XZ}(x,z)&=a_{i,s}(x)c_{i,s}(z),\qquad (x,z)\in X_i\times Z_s,\\
 f_{YZ}(y,z)&=b_{j,s}(y)d_{j,s}(z),\qquad (y,z)\in Y_j\times Z_s .
 \end{split}                                                     \tag{1}
$$
The functions are signs. All pairs in a full table are represented
exactly once. Hence, at a uniform entry of base box $(i,j,s)$,
$$
       a_{i,s}(x)b_{j,s}(y)c_{i,s}(z)d_{j,s}(z)=1                \tag{2}
$$
up to mean failure $o(1)$. In each box write $\delta_{i,s}$ for
its failure fraction. Absorb the random output bijection into
the last two factors as a single function on old $Z$ letters.

At all but a vanishing fraction of boxes $\delta_{i,s}=o(1)$
with uniform rates along this sequence. On these boxes comparing
(2) with the constant triple in
[Latin sign lists (1)](latin-sign-lists.md) gives a dichotomy.
Either both $a,b$ are each $o(1)$ from some constant, or both
have absolute means $o(1)$. Call the latter vertices **balanced**.
Here a vertex $v=(k,t)$ denotes the whole base box $(k,k+t,t)$.
Before exposing any permutation fix the list of §1 of that note
at $\delta=10^{-12}$ in each prescribed filling. It has at most
$4h/3$ members. The actual pair of signs at each good vertex
is approximated to Hamming fraction $8\delta$ per sign, up to
separate sign flips, by a **single** list member. At balanced
vertices both listed means have absolute value at most $1/100$ for
large enough sizes. We can retain only such members when testing
balanced vertices.

## 3. Two ways of using the same physical output

Choose $i,k,s$ uniformly independently in $G$. Set
$$
      j=i+s,\qquad l=k+s,\qquad t=l-i,\qquad d=s-t=i-k .
$$
Here $d$ without subscripts denotes a displacement. We compare
the following two squares, using independent physical pivot tags
$x\in X_i$, $y'\in Y_l$ but **the same** $z\in Z_s$.

* At $X_i$ the two matched boxes are $(i,j,s),(i,l,t)$.
  With pivot $x$ and outputs $z$ and a fresh tag of $Z_t$, let
  $Y(x,z)$ be the physical column of the first arm. The crossed
  pairs use names $(j,t),(l,s)$. In the negative product use
  the first line of (1) for the first arm and the second line
  for both crosses. The product of its factors depending on $z$ is
  $$
           c_{i,s}(z)d_{l,s}(z)b_{j,t}(Y(x,z)).
  $$
* At $Y_l$ the matched boxes are $(k,l,s),(i,l,t)$.
  With pivot $y'$ and outputs $z$ and a fresh tag of $Z_t$, let
  $X(y',z)$ be the row of the first arm. The crossed pairs
  have names $(i,s),(k,t)$. Now use the second line of (1) for
  the first arm and the first line for both crosses. The factors
  depending on $z$ give
  $$
           d_{l,s}(z)c_{i,s}(z)a_{k,t}(X(y',z)).
  $$

Each experiment separately is a uniform ordered square. Every
slot has a uniform physical pair marginal, so all substitutions
cost $o(1)$ together. Multiply the two product identities.
Everything except the indicated $a,b$ readings is independent of
the **choice** of $z$ after the other sampled letters are fixed.
The common signs cancel pointwise. It follows that
$$
 \mathbb E_{i,k,s,x,y'}
 \left|\mathbb E_{z\in Z_s}
        b_{j,t}(Y(x,z))\,a_{k,t}(X(y',z))\right|=1-o(1).          \tag{3}
$$
Indeed the outer choices including the two fresh tags supply a
constant sign as predictor for this product with error $o(1)$.
Only the mean over the free $z$ is inside the absolute value.

For fixed outer data the two maps from $Z_s$ are bijections.
In particular a balanced sign cannot pair with one near a
constant at a typical test in (3). In coordinates $k,t,d$,
also independent uniform, the compared vertices are
$$
          (k,t),\quad (j-t,t)=(k+2d,t).
$$
The first supplies the row function, the second the column
function. Thus across a random directed edge between these two
vertices the balanced status agrees with probability $1-o(1)$,
declaring exceptional vertices unbalanced for convenience.

## 4. Four comparisons, three choices

We work on a pre-exposure sample space of base descriptions.
Draw $k,t$ uniformly, and $d_1,d_2$ independently uniformly.
For $a=1,2$ draw $d'_a$ uniformly subject to
$2d'_a=-2d_a$, independently given the two displacements.
Use the four directed edges obtained by going from $(k,t)$
to $(k+2d_a,t)$ with $d_a$ and returning with $d'_a$.
For each directed edge independently choose its physical $x,y'$
uniformly. Each of the four marginal tests has precisely the
law in (3), including the reverse tests. The displacements
$d'_a$ are individually uniform and the translated starting
row is uniform conditional on the displacements.

Across the two independently sampled displacement pairs, ties
and zeros cost $O(1/m)$. Within each dependent pair,
$$
       \Pr(d_a=d'_a)=|G[4]|/(m|G[2]|)\le |G[2]|/m .              \tag{4}
$$
The upper bound displayed here can be improved uniformly to
$1/\sqrt m$, since $|G[4]|\le\min(m,|G[2]|^2)$. In the
argument we use just the resulting **$O(m^{-1/2})$** total
exception cost. This includes groups of exponent four.
The four different names $s=t+d$ give disjoint pairs of boxes
used in the two maps of (3). Within one pair their rows $i,k$
are different by $d\ne0$. All eight permutations are therefore
independent and all lie outside the boxes of output $t$.
The target vertices may repeat, including in groups of exponent
two. No independence of their sign choices is needed.

For a fixed selection of one balanced list member per sampled
vertex and fixed physical $x,y'$ at each test, the two readings
as functions of $z$ are their prescribed sign lists pulled back by
two independent permutations with uniform ordered pairs of images,
composed with fixed bijections. If the prescribed means are
$\alpha,\beta$, their correlation has mean $\alpha\beta$ and
variance
$$
                   (1-\alpha^2)(1-\beta^2)/(h-1).
$$
This follows by summing the diagonal and distinct pairs in its
square. Therefore the probability of absolute correlation at least
$9/10$ is at most $2/(h-1)$. Across the four edges these events
are independent for the fixed list choices. A union bound over
at most $(4h/3)^3$ choices gives $O(1/h)$ probability of any
such four simultaneous successes. This is a union bound just
within one sampled description. Integrate over descriptions,
then use Markov. With high probability over the relabellings,
only $o(1)$ of the samples admit any such choices.

On this good event, a positive fraction of balanced vertices
would contradict the last assertion. Starting at a balanced
vertex, outside $o(1)$ of all samples both other vertices are
balanced and all four actual correlations exceed $0.99$ in
absolute value, by (3). Replacing by the listed signs costs at
most $32\delta$ in a correlation by bijectivity, even with repeated
vertices. Separate constant flips do not affect its absolute
value. Thus the balanced fraction is $o(1)$.

## 5. The remaining name colouring

In particular the $b_{j,s}$ in (1) can be replaced by constants
up to mean error $o(1)$. The entire $YZ$ board is approximated
by signs $D_{j,s}(z)$ independent of the physical $Y$ coordinate.
Sample one tag $z_s$ uniformly at each base output, independently,
and use the sign $D_{j,s}(z_s)$ on $(j,s)$. Up to the negligible
case of coincident output names, its expected product on an
ordered base square at $X$ agrees up to $o(1)$ with the real
product. Indeed each of the two physical output tags was already
shared between its matched and crossed slots. The physical $Y$
tags no longer enter.

Consequently this base sign colouring has expected negative
product on a $1-o(1)$ fraction of the squares. This contradicts
the elementary estimate in §6 below. This finishes the proof
subject to that estimate.

## 6. An elementary positive-product bound on every abelian group

For any sign board on $G^2$ take a uniform start and a uniform
step giving the same increment on both coordinates. The probability
of positive product is at least $1/15$. This applies at $X$ on the
$YZ$ names with base rule $i=j-s$. Negating one coordinate allows
opposite increments as well.

Index four independent uniform steps $g_c$ by the four corners
$c\in\{0,1\}^2$. Independently choose a uniform base point $p\in G^2$.
For every subset $D$ of the four corners use the square with
starting point and step
$$
          p+\sum_{c\notin D} c g_c,\qquad \sum_{c\in D} g_c .
$$
For each nonempty $D$ this gives the specified uniform law.
The position of corner $c$ is unchanged on toggling membership
of $c$ in $D$. Thus the sixteen products multiply to $+1$. The
empty subset has product $+1$, so at least one of the other
fifteen products is positive. Average this identity.

The same counting works with separate signs in the four roles
provided their pointwise product is one, and with arbitrary
additive maps in place of the four corner vectors. The toggling
argument also applies to the distinct row and output roles of
the binary [pivot obstruction §6](ramsey/pivot-obstruction.md).

## 7. Scope

This supplies actual witnesses for two-colourings on a class of
full hosts that includes the additive-filling profile obstruction
at eight independent boxes. A simultaneous bound for **every**
positive-density subtable, or for the randomized pivot alone,
does not follow from the even expansion used in
[endpoint rigidity §2](endpoint-rigidity.md). Neither does a
result for unrestricted full Latin hosts. The ordered pair
partition controls a specific repeated-name test. Global cuts
alone are not used in its place.
