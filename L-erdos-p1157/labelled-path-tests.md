# Replacing individual labels in paths of triangle representations

[PROOF, provisional hand proof] The starting point is the graph in
[retained labels §1](ramsey/retained-labels.md). Here the sign
comparison holds only on a smaller mask. We prove a qualitative
conclusion for **either single vanishing centre statistic**, without
assuming the full active test of that paper. We allow repeated
indeterminates, partial conditioning and arbitrary restrictions before
counting. The proof uses [moving glue §§3–4](ramsey/moving-glue.md).

## 1. The conclusion for a word

Use the half setting $|E|/n^2\to1/2$, $N=o(n^3)$ and
$K_\sigma^Y=o(1)$ for either sign. Join $(s,a)$ to $(b,c)$ by
each actual triangle
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0 .                        \tag{1}
$$
Call $s,b$ the labels of the left and right vertices respectively.
Different steps may use different sublists. For fixed $s,b$ this
is a partial bijection $\Phi_{bs}=P_s T_b P_s$ from rows to symbols,
with the additional restrictions in (1). The codes on the vertices,
tested at a symbol $z$, are
$$
           g(a,z),\qquad g(T_b z,c)\quad (z\in B_b).
$$
They agree on
$$
       D_{bs}=\{z:H(b,z)H(s,z)=1,\ F(T_b z,s)=1\}                  \tag{2}
$$
except for $o(n^4)$ tests. Indeed at $p=T_b z$ both bits of
[centre split (3)](centre-split.md) are active. One of the two
centres then has the vanishing sign, by the flip at $b$.

Prescribe a fixed alternating walk, with the labels of its vertices
given by indeterminates from a finite set of size $d$. A repeated
indeterminate uses the same value. Consecutive vertices must have
different indeterminates, and no unordered pair may be used in both
label roles as specified in §2. Draw all $d$ values independently and
uniformly, allowing numerical coincidences. Independently draw
the starting coordinate $x$ uniformly from its part. Follow the
walk when defined, with endpoint coordinate $y$. Thin the resulting
records arbitrarily.

We also permit the **two incidences of an internal left vertex**
to have separate labels. Such a step keeps its row unchanged
between the two edges. In that case the distinctness and role
conditions refer to the letters on the edges, and we count
both left label slots in the pattern. This extension works
because the left code does not read the left label. No
corresponding change at a right vertex is made.

Choose a nonempty collection of $k$ of the indeterminates to vary,
always keeping the indeterminates of **right** endpoints fixed
at the start and finish if these endpoints occur. Left endpoint
labels can vary. Denote by $q$ the count in this thinned list at
the same $x,y$ and the same values of all $d-k$ fixed letters.
Then for every fixed $C$,
$$
  \boxed{\quad n^{-d-1}\#\{\text{retained walks}:
                                q\le C n^{k-1}\}=o(1).\quad}       \tag{3}
$$
In particular all but negligible original mass has a diverging
number of replacements for each single eligible letter. Replacements
can change all occurrences of that letter at once. For the one-letter
case there are still divergingly many choices after excluding
any bounded number of values specified at the endpoints and the
fixed letters. The statement also holds on interchanging the
host parts $X,Z$ and transposing the triangles.

## 2. Intersections of the masks

We need the size of the intersection of the sets (2) to stay
positive in probability over letter values, in the iterated
lower-tail sense. Here is a stronger assertion. For **any fixed
simple graph** on independent labels orient each edge $(b,s)$
in one direction only. Take any positive-density joint mark on
the labels. There is positive full mass of the mark and a fresh
$z$ with $H(i,z)=1$ at every vertex $i$ and with the bits
$F(T_b z,s)$ independently prescribed as zero or one in every
slot. The word application uses all ones.

First impose all $H$ bits by cut. For one of them freeze all
other letters. The label mark and the remaining conditions have
become separate masks on that label and on $z$. Now insert a
slot by freezing all letters except $b,s$, with $z$ free.
Use the position $(b,z)\mapsto T_b z$, test $s$. The joint mark
is now on $b,s$. Every earlier slot is on $b,z$, on $s,z$, or
on $z$ alone, precisely because the reversed slot is absent.
The two directions of moving glue give the assertion. If the
old mass is positive but the new mass vanishes on a subsequence,
choose frozen values giving positive old mass and vanishing new
mass by averaging. This proves positivity after finitely many
insertions without an independence assertion on their outcomes.

Apply this to the distinct adjacent pairs of the walk. If the
same unordered pair is read in both label roles, its two
requirements are incompatible apart from angular errors. For $z\in B_b\cap B_s$
the two bits $F(T_b z,s),F(T_s z,b)$ are opposite outside the
angular exceptions. Accordingly **we require that no unordered
pair of indeterminates is used in both roles**. This condition
is automatic for disjoint sets of left and right indeterminates.
Revisiting an edge by walking backwards keeps its two roles,
and imposes the identical mask. Now a positive fraction of words
having intersection size $o(n)$ would be a contrary joint mark.
The same reasoning applies to a fixed additional positive-density
strip in $Z$, by retaining that strip at every step.

## 3. Sparse endpoint pairs even after conditioning

Intersect the masks along the word. At all such probes the two
endpoint codes agree up to $o(n^{d+2})$ errors. For a specified
edge error (including its $z$) there are at most $n^{d-2}$ choices
of other letters. The prefix of the path is injective at fixed
word, hence there is at most one start. Repeating an indeterminate
does not increase this bound. This is the use of distinct letters
at the two ends of each edge.

If the light part of (3) has nonvanishing mass, restrict to it
and to words with intersection size at least $\kappa n$ for a
sufficiently small fixed $\kappa>0$. Choose the fixed letter
values by averaging to retain positive mass in units $n^{k+1}$
and $o(n^{k+2})$ errors. With those values fixed use the two
independent inputs $x$ and the entire tuple of free letters.
Send them to $y$ on the retained positions, zero subprobability
elsewhere. Conditional on $x$ the output mass at each $y$ is at
most $C/n$ by lightness. Conditional on the free letters the
bound is $1/n$ by injectivity.

If the final vertex is on the left, use test $z$. If it is on
the right, change test variable to $T_b z$ using that endpoint's
fixed label. The code at the starting vertex uses only $x$ and
the test, since its label is fixed whenever necessary. Split by
its sign. The intersection mask uses only the free letters and
the test. Thus [moving glue §§3–4](ramsey/moving-glue.md) gives
positive mass of disagreement on a positive part, a contradiction.
The two-sided conclusion here uses the half regime.

## 4. Two explicit mixed counts

On a two-edge path with left endpoints, fix $s,j$ and vary $b$ in the walk
$$
                   (s,a)\to(b,c)\to(j,a').
$$
Put $t=P_s a,\ u=P_j a'$. Its alternatives counted in (3) are
precisely the solutions in the list of
$$
                  P_s T_b t=P_j T_b u=c .                        \tag{4}
$$
Thus the full mixed overlap $|W_{tu}\cap L_{sj}|$ of
[prism separation §1](ramsey/prism-separation.md) dominates this
count. In the other direction fix $b,d$ and vary $s$ in the walk
$$
                (b,c)\to(s,a)\to(d,c').
$$
With $t=P_s a$ the alternatives satisfy
$$
                      P_s T_b t=c,\qquad P_s T_d t=c'.             \tag{5}
$$
Here $t$ can vary with $s$. In both cases for arbitrary thinning
the number of paths with only boundedly many alternatives is
$o(n^4)$. If one starts with a single dense edge list then there
are $\Omega(n^4)$ paths in each direction by Cauchy over the
common vertex. The intersection of any fixed collection of the
one-letter lower-tail events has the same full-mass conclusion,
with separate sets of alternatives.

With fixed $s,j$, different solutions in (4) have different
$c$ by the Latin keys. In (5) take $r=T_b t,r'=T_d t$. The
two rows are in $W_{cc'}\cap L_{bd}$ and determine the solution,
including $s,t,a$. This is the same mixed count as the one in
(4), now with the roles of the common image and the common label
interchanged. In (4) the key change $(s,j,a,a')\mapsto(s,j,t,u)$
is injective on the domain.

Index two zero-one matrices $W,L$ by ordered row pairs in their
first coordinate, and in their second coordinate by $(t,u)$ and
$(s,j)$ respectively, using membership in the above sets. In
[prism overlap §1](prism-overlap.md) the second matrix is written
with transposed indices. With ordinary Frobenius normalization
put $\mathcal B=\|W^\top L\|_F^2$. If $q_2$ denotes either
list count, then
$$
 \sum_{\rm keys}q_2^2\le\mathcal B
    =\langle WW^\top,LL^\top\rangle
    \le\|W^\top W\|_F\|L^\top L\|_F=\mathcal N_E .                \tag{6}
$$
Indeed the first squared norm in the product counts rectangles
with four specified symbol entries repeated on two ordered row
and label pairs. For the other, fix $s,j,s',j'$ and choose twice
a pair $r,r'$ with
$P_s r=P_j r'$ and $P_{s'}r=P_{j'}r'$. The two first rows give
one rectangle on columns $s,s'$, the two second rows the other
one on $j,j'$, with the same four symbol entries. This counts
exactly the same ordered octahedra including repetitions.

For either orientation and any positive-mass thinned path list,
(3) implies $\sum q_2^2=\omega(n^4)$ since the sum also counts
one alternative per retained walk with its actual multiplicity.
At $N=O(n^2)$, [ordinary scarcity (1)](ordinary-scarcity.md)
gives the strict upper estimate $o(n^5)$. In particular the
alternatives diverge but form a vanishing fraction of the $n$
values, in the original path measure.

## 5. The upper endpoint for longer words

Suppose one free indeterminate occurs at a single internal
vertex, common to both its incident edges and used nowhere
else. Require **distinct indeterminates** at the other ends
of these two edges.
Then
$$
   \sum_{\rm keys} q^2 \ \le\ n^{k-1}n^{d-3}\mathcal B.             \tag{7}
$$
First split each count according to the other $k-1$ free
values, losing at most $n^{k-1}$ by Cauchy. Now all letters
except the designated one are fixed. Its two-step segment sees
endpoints recovered from $x,y$ respectively by the fixed prefix
and the inverse of the fixed suffix. Both recoveries are injective
where defined. Apply (6) after summing over the two distinct
neighbouring letters and the endpoints, with at most $n^{d-3}$
choices of remaining letters. The argument allows the thinned
list to depend on the complete record.

If instead a free indeterminate occupies only one edge, at its
left end, the analogous bound is
$$
    \sum_{\rm keys} q^2 \ \le\ n^{k-1} n^{d-2}
                  \sum_{a,b,c}m_E(a,b,c)^2 .                     \tag{8}
$$
Here $m_E$ counts even the unrestricted three-cell paths. Fix the
other letters as above and invert the rest of the walk. The
specified edge has fixed $a,b,c$ and at most $m_E(a,b,c)$ choices
of $s$. Sum over that key. By [prism overlap (2)](prism-overlap.md)
the last sum is at most $(n^3\mathcal N_E)^{1/2}$.

At quadratic count both right sides are $o(n^{d+k+1})$.
Together with (3), on any positive-mass thinned list satisfying
either condition this gives
$$
             q/n^{k-1}\to\infty,\qquad q/n^k\to0                 \tag{9}
$$
in path probability. These conclusions hold simultaneously for
any fixed finite collection of eligible choices of free letters.
If an internal letter has identical neighbours, a step and its
inverse can return identically for every allowed value. The
distinct-neighbour restriction in (7) excludes this case. No
power saving at either end of (9) is asserted.

## 6. A second restriction on the endpoints

Take $N=O(n^2)$ and either upper-end condition of §5. At every
right endpoint take the strip to lie in $B_b$. Choose an arbitrary
strip $S$ of symbols depending on the fixed letters alone and
satisfying the endpoint conditions, and put $r=|S|/n$. Write
$L_x(z),L'_y(z)$ for the two endpoint codes in §1. Then
$$
   \left|\mathbb E_z 1_S(z)L_x(z)L'_y(z)\right|
                  \ \le\ \frac{r(4-r)}{4+r}                     \tag{10}
$$
up to vanishing positive excess in the original path measure.
For instance on two left endpoints and the full symbol set the
bound is $3/5$. This upper bound does not require the vanishing
centre sign. In conjunction with (3), it distinguishes a divergence
of the number of replacements from complete agreement of the codes.

Here are details, adapting the two-sample calculation of
[activation cap §1](ramsey/activation-cap.md). For fixed letters
the starting and ending marginal masses at each coordinate under
the walk subprobability are at most $1/n$ by injectivity.
Consequently both codes have mean $o(1)$ on the strip in absolute
path mean with full symbol denominator. Use the cut of $g$,
changing $z$ by the endpoint injection if needed. By §5 discard
paths with $q>\zeta_n n^k$ at negligible cost, where $\zeta_n$
decreases sufficiently slowly to zero.

Argue on a positive sublist violating (10) with fixed slack.
Choose a sign $\xi$ for the violation and apply it to the first
code. Use the fixed letters and $x$ together as a parameter.
Discard parameters having fewer than $\delta n^k$ surviving words
for a sufficiently small fixed $\delta$, which retains positive
mass. Sample from this retained law. The conditional atoms of $y$
are at most $\zeta_n/\delta$, and its unconditional atoms are
$O(1/n)$. Transport the set
$S\cap\{\xi L_x=1\}$ to the test space for $y$, preserving its
normalized size $u=r/2+o_{L^1}(1)$. Write $\theta$ for the
conditional occupancy probability of the last code, on this set.
Its integral $v$ there is, in parameter absolute mean,
$$
      v=\big(r+\mathbb E[\xi\mathbb E_z1_S L_x L'_y
                                   \mid\mathrm{parameter}]\big)/4
                                             +o_{L^1}(1).
$$
Two independent final coordinates at this parameter and a common
fresh matching give
$$
        \mathbb E v^2\le 2\mathbb E(v-v^2/u)+o(1).
$$
Indeed common inputs hitting the set have probability at least
$v^2$ by Jensen. A missing opposite cross costs at most
$\int\theta(1-\theta)\le v-v^2/u$ in each direction, by
injectivity. Use zero for the ratio on an empty set. Diagonals
and double positives cost $O(\zeta_n R_0/\delta)=o(1)$ using the
two atom bounds and the angular count. On the alleged violations
$v>2u/(2+u)$ by a fixed positive margin up to vanishing error,
a contradiction. This proves (10).

In particular, for two left endpoints and any fixed symbol strip
of size at least $\kappa n$, the four joint sign masses divided
by $n$ are each at least $\kappa^2/(2(4+\kappa))$ up to vanishing
mean deficit. Yet on the simultaneous masks (2) the two unequal
patterns have negligible mass. For other endpoints the same
estimate applies to strips in the appropriate domains. In fact
one may take **any fixed number of independent probes** and
require a prescribed pattern in each slot on an arbitrary dense
joint probe mark depending on the fixed letters. To see the
positive-mass version, insert the slots one at a time, freezing
all probes but one by averaging. A positive preceding mass allows
trimming the remaining fibres to size at least $\kappa' n$ for
some fixed $\kappa'>0$. The fixed choices give a thinned path
list and one strip of the permitted kind. Apply the one-slot
bound. This last assertion is qualitative and makes no
independence claim.

## 7. Checks

[DATA] [Local integer tests](code/check_codex_labelled_paths.py)
on 105 partial tables counted 204,704 ordered octahedra and
192,900 mixed collisions, including repetitions, 2,708 two-edge
paths, 1,866 ordered nonidentity two-edge replacements, 13,478
walks with prescribed indeterminates, 22,518 probe checks and
1,232 internal and 440 boundary estimates. For independent
incident labels at a left vertex, the
[strip tests](code/check_codex_strip_products.py) use the
four-step version. The two-sample inequality is also tested in
[return responses](return-responses.md). These are finite checks
only. They do not prove the asymptotic implications.
