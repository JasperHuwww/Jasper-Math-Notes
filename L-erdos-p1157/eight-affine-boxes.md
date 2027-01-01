# Eight independent boxes via sums and differences of names

[PROOF, provisional hand proof] The argument of
[six affine boxes](six-affine-boxes.md) extends to **eight**
independent boxes if we change the base. We distinguish the base
output $j-i$ of a cell from the frequency index $i+j$ read at a
cross. At each fixed base output the resulting edge colours on a
small subgraph can be ordered increasingly in both coordinates.
The failure of a dimension inequality at nine boxes is given in §6.

## 1. Parameters

Let $p\to\infty$ run through primes larger than 11. Use
$G=\mathbb Z_{11}\times\mathbb Z_p$, $m=11p$, and write $\pi$ for
projection onto the first component. Use the full base table
$s=j-i$ at row $i$, column $j$. Fill with addition on $H=\mathbb
F_q^d$ as before, where $q$ is any growing power of two,
$l=m,\ R=12l+120,\ d=l+R,\ b=d+1$, and $h=q^d$.
The total order is $n=mh$. There is a law of uniform affine output relabellings with
**exact independence on every list of at most eight distinct
boxes** and the following properties.

* With probability tending to one an adaptive colouring with at
  most $242$ colours is at fixed positive distance in ordered
  output-pivot statistics from every seven-tag model. This holds
  for arbitrary model tag sizes.
* A choice of the matched arms from menus of at most $2h$ signs per
  cell has a discrepancy bounded away from zero against two crossed
  signs of vanishing global endpoint discrepancy with arbitrary base
  weights. One can instead take menus of $2h$ indicators.

The construction randomizes only the outputs with uniform ordered
pairs of images. In particular these hypotheses with eight-wise
independence cannot replace the twenty-wise independence in
[lift profiles §8](lift-profiles.md) in general. No optimal threshold
is claimed. We only separate tests and profiles, with no conclusion
on the minimum number of monochromatic configurations.

Use the role sets
$$
          A=\{-1,0,1\},\qquad B=\{4,5,6\},\qquad C=\{0,1,2\}
                       \quad\text{in }\mathbb Z_{11}.
$$
At each matched label $s$ with $\pi s\in C$, test all edges
$i,k$ from $\pi i\in A$ to $\pi k\in B$. Their matched columns
are $j=i+s$ and $j'=k+s$. The two crossed cells have outputs
outside $C$ in projection, since the shifts are in $[3,7]$
or $[-7,-3]$. Both crossed cells have the same **sum** index
$$
                          t=i+k+s\in G.                          \tag{1}
$$
This is a proper edge colouring.

## 2. Small grids

Consider at most eight selected boxes from the entire base. In
each tested matching $s$ take the induced graph on its selected
vertices. Take the direct sum $Z$ of their zero-sum flow spaces.
Thus $\dim Z=c\le9$. For a $j$-dimensional nonzero subspace $U$ of
$Z$ form the joint spans of its rows and columns as in
[six affine boxes §2](six-affine-boxes.md), now in the coordinates
$t\in G$ across **all** selected matchings. Write $u,v$ for their
dimensions. We claim
$$
                             j<u+v .                             \tag{2}
$$

For any single grid we can order its row names, column names
(the $k$'s) and edge colours so that the colour increases strictly
along each row and each column. Indeed translate away $s$ in the
colours. The first coordinates have ordinary integer sums in
$[3,7]$. For the second coordinates multiply all at most eight
vertex values by a common nonzero residue making their absolute
representatives less than $p/8$. To see this, put the vectors of
their $p$ multiples in the unit cube after division by $p$ and
take a difference in one of $8^8$ equal boxes when $p>8^8$.
No sum wraps in the signed representatives. Lexicographic order
now works. The argument below concerns sufficiently large $p$.

Two grids with nonzero flow spaces require all eight vertices and
are both two by two. A nonzero flow in either has row span at
least two and column span at least two by distinct supports,
whereas $j\le2$. Thus it suffices to treat a single grid of
size $a$ by $a'$, $2\le a\le a'$, $a+a'\le8$, by transposition
if necessary. For $a=2$ one row determines the flow and $v>0$.

Write $P$ for the set of possible *first* nonzero coordinates of
the row span in increasing colour order, so $|P|=u$ by elimination.
For column $k$ let $r_k$ count its colours in $P$. Then
$$
                 j\le \sum_{k\ne k_{\max}}(r_k-1)_+ .             \tag{3}
$$
In fact let $U_i$ be the space of possible rows at row $i$, in
the original column coordinates. Its leading positions are among
the occurrences of $P$ in that row. The last column cannot lead
by the zero-sum condition. All flows are in the kernel of the
sum map on $\bigoplus_i U_i$ to the column coordinates. Its
image has dimension at least the number of different leading
columns used, since distinct leading positions imply independence.
Subtract this dimension from the sum of the row dimensions. The
contribution at each used leading column is at most $r_k-1$.
This also gives the transposed bound.

If $a=3$, then $j\le 2(u-1)$ and $j\le2(v-1)$. For the first
bound translate $P$ back by each of the three rows (and $s$),
retaining only the grid's colour universe in $P$. The right side
of (3) is bounded by the sum of excess multiplicities over one in
the union of these three translates. Their union has size at
least $u+2$. Indeed work on the integer lifts above, where the
sumset of sets of sizes $u$ and three has at least $u+2$ points
by an increasing chain. Only equalities at actual column positions
are required for the upper bound. The second bound follows directly
from the two available positions in the transpose, each with
multiplicity at most $v$.

Finally let $a=a'=4$. If $u=1,2$ the bound (3) is at most $0,3$
respectively. For $u=3$ there cannot be three columns with all
three occurrences. This would place three translates of a
three-set inside a four-set, contradicting the same increasing
chain bound. Thus $j\le5$. For $u=4$ there is at most one column
with four occurrences, hence $j\le7$. For $u\ge5$ use $j\le9$.
In all cases $j<2u$ and symmetrically $j<2v$. This proves (2).

## 3. The law of the relabellings

Use the construction of [six affine boxes §§3–4](six-affine-boxes.md)
with (1), $t\in G$, and the following specifications. For every
selection of at most eight boxes test (2) of that note for a basis
of the **direct sum** of flow spaces, summing over the edges in
all its matchings and using the same two lists of vectors in all
of them. By (2) here the rank-$j$ failure bound is
$$
            q^{j(b+c)-R(j+1)}\le q^{9(l+10)-R}\le q^{-3l-30}.
$$
There are $O(m^{16})$ selections and at most nine ranks.
If any fails, fill the remaining columns independently. Otherwise,
with independent uniform $u_t,v_t$ form $P_t=(e_t,u_t)$,
$Q_t=(e_t,v_t)$ and impose
$$
       M_{i,s} P_t=w_{i,s}+r_{ik,s},\qquad
       M_{k,s} Q_t=w_{k,s}+r_{ik,s}+\delta_{ik,s} e_b .           \tag{4}
$$
Use independent uniform vertex and edge vectors as before, and
set the bias to $\gamma$ on a single role triple specified below
and zero otherwise. At each box all unused columns of the first
$l$ are fresh iid uniform. The edge colouring assures that no
column has been specified twice at a vertex. The conditional
argument there applies with the joint flow basis, even for two
cyclic matchings. Uniformity of the cycle sums in (4) now holds
simultaneously for both. Hence the final relabellings, after the
same independent local singular repairs, have the exact announced
law on lists of at most eight, and the repaired fraction $\eta$
is $o(1)$ in probability.

## 4. Sixteen tests

Record $I=\pi i,J=\pi j$ and one sign per actual entry, and set
$S=J-I$. Use the matched sign in (4) of the six-box note when
$S\in C$. At $S\notin C$ use the two crossed signs of that formula
with index **$i+j$**, the first order of frequencies for $I\in A$
and the reverse order for $I\in B$. Use $+1$ elsewhere. On tested
triples the sign product then equals $(-1)^{\chi(\delta_{ik,s})}$
except on repairs. This follows by adding the two cross exponents
and using (4). In particular the *unconditional* failure probability
on tested triples is at most $2\eta$.

Prescribe a negative product precisely at $(\pi i,\pi k,\pi s)
=(1,6,0)$. For bits $\alpha,\beta,\gamma',\xi\in\{0,1\}$ take
the sixteen triples of roles
$$
       (a,b',c')=(\alpha-\gamma',\,5+\beta-\xi,\,\gamma'+\xi).
                                                                    \tag{5}
$$
All lie in $A\times B\times C$. In a deterministic sign table
on the roles, the four signs are read at
$$
      (a,a+c'),\quad (b',b'+c'),\quad
      (a,b'+c'),\quad (b',a+c').
$$
These four cells respectively ignore the bits $\beta,\alpha,\xi,
\gamma'$. Thus every sign occurs an even number of times in the
product of the sixteen tests. Exactly one required product is
negative. This identity allows repeated role triples.

## 5. Reading the roles and detecting the error

Use the mode argument of [six affine boxes §5](six-affine-boxes.md)
with $C(j)-R(i)=P(j-i)$ and predictors in $\mathbb Z_{11}$. Compare
$(i+a_0,j+a_0)$ with $(i,j)$ to get the same independent difference
test. For total variation error $\epsilon<1/300$ the predicted
roles are $\phi(i)+r_0,\phi(j)+c_0$ and their difference, up to
probability $54e$ on the two matched cells, where $e\le3\epsilon$.
The additive map $\phi$ is onto by uniformity and thus a nonzero
multiple of projection to $\mathbb Z_{11}$, since $p\ne11$.

In the model sample one sign per base cell as in the six-box
argument, using shared output tags on predicted matched labels
in $C$ and fresh tags per cell on all other labels. Each required
test has its correct marginal law. For each of the sixteen role
triples (5) take the unique first coordinates of $i,k,s$ giving
those predicted roles. Use one uniform second coordinate for all
left rows, another for all right rows, and a third for all matched
outputs, the three choices independent. Thus each test has its
correct conditional law on names. In the product the two matched
cells still ignore $\beta,\alpha$, and the crossed cells still
ignore $\xi,\gamma'$ respectively, because the column second
coordinates are the corresponding row coordinate plus the fixed
output coordinate. The contradiction from (5) therefore applies.
With repetitions included, each test has role probability $11^{-3}$,
so even allowing multiplicity sixteen we get
$$
                        163\epsilon+2\eta\ge 1/(16\cdot 11^3).     \tag{6}
$$
One may use the actual maximum multiplicity instead of sixteen.
This proves fixed separation and discarding repeats costs $O(1/m)$.

Mask the two matched tests to the negative role triple and the
two crossed tests to the respective sides with output role outside
$C$. Then the actual mean is $-11^{-3}+o(1)$ in probability and
the independent-output mean is $o(1)$ by the private pad calculation
in §6 of the six-box note. The same proof of its (8) applies at
index $i+j$, injective in each endpoint separately, and the same
menu and indicator conclusions follow with $11^{-3}$ replacing
$1/64$.

## 6. A limitation of the dimension test

Nine boxes in one matching can contain four consecutive rows by
five consecutive columns in their second coordinates, with fixed
first coordinates on each side. Inside that grid take the edges
whose sums of second coordinates (before adding $s$) lie in
$\{2,3,4,5\}$, using rows $0,\ldots,3$ and columns $0,\ldots,4$.
There are $3+4+4+3=14$ edges. Their zero-sum flows have dimension
at least $14-9+1=6$, but each contracted span is zero-sum on the
same four indices, of dimension at most three. Hence (2) fails.
In particular, on these flows even the domain of effective free
coefficients has dimension at most $6R$, against at least $6b$
output constraints. This rules out the surjectivity test used
here at nine. It gives no universal comparison theorem there.

## 7. One linear objective

In the ordered colour law write $e$ for the sum of the three
role mismatch probabilities from the six-box note, $T$ for the
sign failure probability on the full tested set, and
$V=\Pr(I_1=I_2)$. Then
$$
          \mathcal L=T+54e+V-1/11
                  \ \ge\ 1/(2\cdot11^3)                         \tag{7}
$$
in every seven-tag model, whereas $\mathcal L=o(1)$ in the actual
construction. This also separates the actual law from mixtures
of such models. We include all descriptions as before.

Indeed in a model condition on the common output name and its
tag. The two row roles are conditionally iid, so $V\ge1/11$ and
also $V\ge\sum_a\Pr(I_1=a)^2$. If $e\ge1/100$ we are done.
Otherwise use the mode proof of §5, which needs no uniformity
assumption to give the additive map. If its image is proper it
is constant, hence $V\ge(1-27e)^2$. For the onto case use (5).
The only duplicated triple comes from swapping $\gamma',\xi$
with $c'=1$ and adjusting $\alpha,\beta$ to keep $a,b'$ fixed.
Indeed the choice of $\gamma',\xi$ determines $\alpha,\beta$
when a lift exists, and both choices work only at $a=0,b'=5$.
Thus the maximum multiplicity is two. The failed test in (5)
gives $T+54e\ge 1/(2\cdot11^3)$. In the actual construction
$e=0$, $V=1/11$ and $T\le2\eta$. The coefficient sum on the
probability terms of the objective is 164. This strengthens (6)
to an asymptotic total variation gap of at least $1/(328\cdot11^3)$.
Omitting repetitions makes an $o(1)$ change.

For a deterministic base colouring its ordered profile is a
seven-tag profile by ignoring all the tags. Here the odd-order
base has no nontrivial intercalates. In fact all distinct-arm
squares at this pivot have exactly seven vertices even upstairs,
except for the fraction $1/m$ with equal base rows. Thus (7)
already distinguishes actual seven-vertex statistics.

## 8. Finite tests

[Binary linear algebra checker](code/check_codex_affine_boxes.py).
The script checks 1,278 nonzero flow spaces on the Boolean
example and 9,284 containing row spaces on ordered interval
grids. It also checks the nine-box flow dimension, the two
sign identities with multiplicities, and five full-rank instances
of the reduced maps with 2,084 rows in total. For two instances
the full maps including pads and vertex potentials have respective
ranks 464 and 348. In 18,000 direct sign evaluations, 1,505
have both raw maps invertible. No repair is used in those
evaluations. The large-field probability and the uniform limits
are hand arguments.
