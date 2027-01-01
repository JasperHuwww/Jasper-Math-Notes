# A post-exposure half mark with a deficit in the actual count

[PROOF, provisional hand proof] This is a different specialization
of the construction in [eight affine boxes](eight-affine-boxes.md).
We use a single two-colouring on all three parts and count
monochromatic four-sets in the table itself. The comparison here
is with the independent-output calculation for the **same**
mark. The separation from every seven-tag model in the previous
note used more colours.

## 1. Counts

Let $G=\mathbb Z_2\times\mathbb Z_p$, $p$ a growing odd prime,
$m=2p$, and $s=j-i$ the base output. Use the same orders $q,d,h$
and $n=mh$ as in the eight-box note with this $m$. Use addition
fillings and uniform affine relabellings on the output with
**eight-wise independence** across boxes. There is such a law
for which, with probability tending to one, some two-colouring
has the following properties simultaneously.

1. Both colours have density $1/2+o(1)$. Their three physical
   shadows are cut-close to $1/2$, even with arbitrary base-box
   multipliers as in (4) below.
2. For each of the two marks, the independent-pivot calculation
   gives $1/16+o(1)$ in each of the three orientations. The
   actual normalized ordered counts at $X,Y,Z$ are respectively
   $$
                    1/16,\quad 1/16,\quad 3/64                  \tag{1}
   $$
   up to $o(1)$. Here $X,Y,Z$ are the row, column and output.
3. The total number of unordered monochromatic four-sets on at
   most seven vertices is
   $$
                         (11/64+o(1))n^3 .                       \tag{2}
   $$
   The same holds for exactly seven. Adding the two colours and
   the three orientations in the independent computation and
   dividing by two would give $(3/16+o(1))n^3$.

There are cubic counts throughout. This gives no upper bound on
the general BES extremal density. It shows a discrepancy in the
counting conclusion with both matched arms and both crosses taken
from the same adaptive subtable.

## 2. Sampling and colour rule

Use the first coordinate as parity. The two sides are rows of
parities zero and one. The tested matching labels have parity
zero. At every such $s$ join every even $i$ to every odd $k$,
with index $t=i+k+s$. All the grids in the dimension proof of
[eight affine boxes §§2–3](eight-affine-boxes.md) have first
coordinates constant on each side, so the very same proof applies.
Use $\delta_{ik,s}=\gamma$ at **every** tested edge. In all boxes
of odd output parity use independent uniform affine maps $B$,
independent also of the data in the even boxes. This is equivalent
to drawing and repairing the raw matrices there.

In estimating probabilities we may always plant on the even
boxes, ignoring the exceptional failure of the rank test. This
changes the joint experiment by $o(1)$ in total variation by the
explicit coupling. The actual law for §1 retains the fallback and
has the exact eight-box marginals. Write $a$ for a physical output,
$x,y$ for the physical row and column coordinates, and $B_{i,s}(a)$
for the old output, so $x+y=B_{i,s}(a)$. Colour by the sign
$$
 \begin{cases}
 W_{i,s}(a)=(-1)^{\chi(w_{i,s}^{\mathsf T}(a,1))},
                                      &s\text{ even},\\
 F_{i,j}(x,y)=(-1)^{\chi(D_{i,j}\cdot x+E_{i,j}\cdot y)},
                                      &s\text{ odd},
 \end{cases}                                                     \tag{3}
$$
where $(D_{i,j},E_{i,j})$ equals $(P_{i+j},Q_{i+j})$ at an even
row and $(Q_{i+j},P_{i+j})$ at an odd row. Both frequencies are
nonzero. At even $s$ the vertex potentials $w_{i,s}$ are iid.
All but an expected fraction $h^{-1}$ of them have a nonzero
linear part, giving the density assertion. In fact with the stated
parameters all boxes are balanced with high probability.

We use two elementary facts about this sampling.

* Given the lists of frequencies, in any matching, on a collection
  of tested boxes all on **one side**, the $w$'s are jointly
  independent of their own matrices, with each matrix iid-entry
  before repair. Every edge pad on this collection has only one
  exposed end. The same holds when going to either side separately
  at different even $s$. Distinct even matchings are conditionally
  independent given the lists.
* With distinct matched rows $i,k$ and matched output $s$, the
  crossed base outputs are $s+k-i$ and $s+i-k$. They are distinct
  except when $2(k-i)=0$. This costs at most $1/p$ including equal
  rows. In other orientations the same exclusion applies to the
  difference of the two free names. The estimates below have full
  denominators.

## 3. Output pivot

For **either computation** sample $i,k,s$ uniformly, use columns
$i+s,k+s$ and independent uniform physical row tags $x,x'$.
In the real count take one uniform $a$ in both matched boxes.
In the independent calculation take independent $a,a'$. Since the
final $B$'s are bijections, the latter samples four independent
endpoint tags, as required for the four-shadow formula of
[three centered steps §5](three-centred-steps.md).

If $s$ is even and the row parities differ, order the even row
first. Both crossed signs are of type $F$. The identity in
[eight affine boxes (4)](eight-affine-boxes.md) forces product
$-1$ in the actual experiment except on repaired arms. Thus
neither monochromatic pattern occurs there up to $o(1)$.
For independent outputs the four signs are asymptotically uniform.
To check this, work before repairs, at cost $o(1)$ in the averaged
law. In a product of a subset of the four signs, taking exactly one
cross gives zero by the free row tags. With no cross, a nonempty
subset has mean zero by the independent $w$'s. With both crosses
the exponent before applying $\chi$ is
$$
 w_{i,s}^{\mathsf T}(a,1)+w_{k,s}^{\mathsf T}(a',1)
                   +r_{ik,s}^{\mathsf T}(a+a',0)+\gamma .
$$
Unless both matched signs are included too, a vertex potential
averages to zero in the character. In the remaining case the pad
does this except at $a=a'$, of probability $1/h$. All the
estimates hold conditional on the lists of frequencies, because
the marginal raw matrix at a vertex is iid-entry even given
these lists.

For the other three cases both computations give uniform signs
up to negligible errors.

* Even $s$ and equal row parities use four $W$'s. The matched
  boxes are on one side and the two other labels are distinct
  from each other and from $s$ after the exclusion. The four
  potentials are independent even given these matrices. For any
  fixed output at each slot their independent constant terms
  suffice.
* Odd $s$ and equal row parities use four $F$'s. The two matched
  maps are independent uniform affine, so after integrating them
  the two columns are fresh independent uniform given the rows.
  The two frequencies at any one endpoint are distinct by the
  first $l$ coordinates, since the incident cells have different
  sum indices. No nonempty subset of the four exponents gives a
  zero linear form, hence the four binary signs are uniform.
* Odd $s$ and opposite row parities use two matched $F$'s and two
  $W$'s at distinct other labels. The same independent column
  argument gives independent matched signs. The private $W$'s
  give two more fair signs even after revealing their maps.

The first case of the section has mass $1/4$, giving the two
values at $Z$.

## 4. Row and column pivots

At $X$ take the common base row $i$ and the two base outputs
$s,t$ independently uniform. The columns are $i+s,i+t$.
Draw the common physical row tag and the two independent physical
output tags. In the independent calculation use two independent
row tags instead. In either case these prescriptions generate
the matched column tags by the corresponding $B$ maps. At each
output name there are two cells, one matched and one crossed.
Their row names differ by $\pm(t-s)$. Discard $s=t$.

For an odd output, the matched $F$ is fair by the fresh column
from the uniform affine map in its cell. At the other cell of
that output the cross uses a fresh uniform **row** given the
already generated column and the output tag, by its independent
affine map. Its sign is therefore fair conditionally. For an even
output the two $W$'s are iid fair given the output tag by the two
vertex potentials. Here we do **not** condition on the even
matrices. Indeed first integrate the odd crossed maps, then the
odd matched maps. The even signs use only their own output tags
and potentials, irrespective of how their columns were generated.
The result is four fair independent signs in the averaged law.
At $Y$ the same conditioning works with rows and columns exchanged,
since the two coefficients of every $F$ are nonzero and both
endpoint equations have the form of a tag plus $B(a)$.

All these mean computations give convergence in probability for
the realized normalized counts. Conditional on the frequency
lists, group all maps, potentials, repair coins and pads by
their base output. These groups are independent in the always
planted experiment. Two independent descriptions at a fixed
pivot meet the same group with probability at most $16/m$ by
uniformity of each slot's output name. Thus the conditional
variances are $O(1/m)$ and the preceding conditional means are
uniform to $o(1)$. Restore the good-event rule. The existence
statement follows by forgetting the latent colours.

An ordered square with distinct arms uses seven vertices except
when its crossed labels agree. Projected coincidences already cost
$O(1/p)$ at any pivot. In a tripartite linear table any four
distinct entries on at most seven vertices have part sizes
$2,2,2$ or a permutation of $2,2,3$, since a part of size one
requires four different vertices on each other side. On seven
vertices the repeated letter of the size-three part gives the
unique matched pair in its orientation, with two orders. The
other two entries are the two crosses by pair uniqueness. The
six-vertex case is covered by the discarded coincident-label
count. This proves (2).

## 5. All three global cuts

For an ordered choice of two parts $U,V$, let $f_{ij}(x,y)$ denote
the physical sign in their shadow, with $i,j$ now the corresponding
two base names. With high probability
$$
 \sup_{|A|,|B|,|D|\le1}
 \left|\mathbb E_{i,j,x,y} f_{ij}(x,y) A_i(x)B_j(y)D_{ij}\right|
                         =O(m^{-1/2}) .                         \tag{4}
$$
This is a global estimate with one physical test per base vertex.
Individual boxes may have large cut norm.

Every board in (3) factors as a product of two characters times
a constant, in any two coordinates, since the maps $B$ are
affine. It suffices that on a chosen endpoint the incident
frequencies be distinct within a type. Sum the squared Fourier
coefficients of the test there using Bessel and apply Cauchy over
the incident boxes, bounding the other endpoint by one. Split
into the two types $W,F$ first.

At $XY$ the $F$ row frequencies are distinct as $j$ varies at
fixed $i$. For $W$ the frequency on $x$ is the image of the
linear part of $w$ by an invertible linear change depending on
the repaired affine map. At fixed $i$ and varying $s$ these are
independent uniform vectors conditional on the lists by §2.
The chance of any collision over all rows is $O(m^3/h)$.
At $XZ,YZ$ use the output side for $W$, where the linear parts
of the $w$'s are themselves iid at fixed $s$. For $F$ use the
other endpoint, whose frequency is $P_{i+j}+Q_{i+j}$ in the
original row and column notation. At fixed row or fixed column
the sum indices are distinct. Their last $R$ coordinates are
independent uniform vectors, so even globally a collision costs
$O(m^2/q^R)$. This proves (4), also after restoring the fallback.

Thus uniform one-point densities, vanishing global shadow cuts
with base multipliers, eight independent boxes and exact ordered
pair marginals inside each box still permit a loss of one third
of the independent-pivot count on the actual mark at $Z$.

## 6. Exact diagnostics

[Integer checker](code/check_codex_affine_half.py). Take cyclic
orders $6,10,14$ and addition on $32$ binary coordinates. Here
prescribe distinct coordinate frequencies and plant their images
using independent pads. Complete the linear maps by independent
columns with rejection until invertible. This checks the mechanism
on actual permutations, without testing their random marginal
law. In both directions each of 332 affine maps was tested against
its inverse. For every description off the order-two exceptions
pull back the four signs as affine forms on the independent tags.
In the real count the second endpoint at each cross must first be
expressed via its own matched arm. Of 19,776 descriptions (real
and independent, three orientations), exactly 824 have rank three
with constant negative product. All 18,952 others have rank four.
The rank-three cases are precisely the designated quarter at $Z$
in the real count. These are finite checks of the conditional
statistics in this example.

## 7. A second lift of the very same marked boards

Keep the entire $XY$ colour array and resample every affine output
map independently and uniformly. Conditional on the original
experiment the ordered $Z$ count in this second table has mean
equal to the original independent-pivot calculation up to $1/m$.
Indeed in distinct matched boxes the two old outputs at any given
physical output are independent uniform, and the crossed colour
readings use only the endpoints. Its variance is $O(1/m^2)$
since the sets of two boxes for independent descriptions are
disjoint except at that cost. Consequently both colour counts
at $Z$ become $1/16+o(1)$. The two **unmarked** permutation laws
agree on every eight boxes and the two marked tables have exactly
the same $XY$ shadow of each colour in this coupling. The joint
laws including the marks are not asserted to agree on small lists.
