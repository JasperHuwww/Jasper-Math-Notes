# A two-step condition on the names at an unshuffled pivot

[PROOF, provisional hand proof] This extends
[eight endpoint profiles](eight-endpoint-profiles.md) to all group
bases, including nonabelian groups, and gives a sufficient criterion
on arbitrary partial Latin bases. We use two uniform images, eight
independent boxes and a common shuffled part $V$. Both orders grow
without a relative restriction. All occupied boxes have arbitrary
prescribed full Latin fillings.

## 1. Weighted paths in the base

Fix the pivot $P$ and the other endpoint $U$. For pivot name $r$
write $Q_r:j\mapsto z$ from $U$ to $V$, possibly partial.
Let $D=(l,k;z)$ be uniform in the full product of names, **without**
imposing $l\ne k$ at sampling. At this $D$ choose any deterministic
mixture of probability laws $\lambda$ on the $U$ names with mean
the uniform law. Conditional on $D,\lambda$ take independent
$j,j'$ with law $\lambda$.

For each $j$ find $r$ with $Q_r(j)=z$. If possible, form
$s=Q_r(l),\ t=Q_r(k)$ and record
$$
                   S=(j;s,t).
$$
Similarly form $S'=(j';s',t')$ using $r'$ at $j'$. Discard the
record on any failure of definition or if $l=k$. Write
$\mu(S,S',z)$ for the resulting **subprobability**. Dependence
of the mixing laws on $D$ is allowed, but the laws are chosen
before the random relabellings. Use the condition
$$
   \Pr(\text{recorded and } j=j')+
   \sum_{S,S':\,j\ne j'}\max_z\mu(S,S',z)=o(1).                 \tag{1}
$$
This is a finite test on the names. The second summand measures
predictability of the shared $V$ name from the two ends of the
path. No uniformity conditional on the occurrence of a square is
required.

**Claim.** At every unshuffled pivot with (1), the adaptive
two-way profile comparison holds. If both pivots have (1), the
comparison is joint. A common prescribed permutation law may be
used for both conclusions. As usual the error is additive $o(1)$
in normalized densities and ordered square counts, uniformly for
each fixed finite palette. In particular any prescribed sum of
these orientations inherits positive-density supersaturation from
the corresponding base theorem, on exactly seven physical vertices.

## 2. Positive matrix bound

Write $H_{jz,a}$ for the physical matching at the unique pivot
name between $j,z$, with physical pivot tag $a$. Use the notation
of [eight endpoint profiles §§2,6](eight-endpoint-profiles.md).
For positive matrices $P_S,Q_D$ of trace at most one with each
$P_S$ centered, the conclusion we need is
$$
  \sup_{P,Q}\mathbb E_{D,j,a}1_{\rm valid}
     \operatorname{tr}(Q_D H_{jz,a} P_S H_{jz,a}^*)=o(1),        \tag{2}
$$
where $j$ is uniform independent of $D$ and validity here
requires just $l\ne k$ and the single path from $j$. This holds
with high probability.

Indeed at each $D$ take the Hilbert–Schmidt pairing with $Q_D$,
of norm at most one. Inside it write the uniform average over $j$
as the specified mixture, with zeros for invalid paths. Cauchy
over $D,\lambda$ bounds the square of the left side by the
supremum of
$$
   \sum_{S,S',z} \mu(S,S',z)\,
      \mathbb E_{a,b}\operatorname{tr}(P_{S'} L_{ab}P_S L_{ab}^*),
       \qquad L_{ab}=H_{j'z,b}^*H_{jz,a}.                        \tag{3}
$$
The diagonal costs at most its probability. On any remaining
pair of endpoints of positive mass $\mu_0=\sum_z\mu(S,S',z)$,
put $\omega_z=\mu(S,S',z)/\mu_0$. One may bound that pair
separately by $\mu_0$ times the operator norm of the compressed
matrix average in [profiles (2)](eight-endpoint-profiles.md)
with weights $\omega_z$. Indeed for fixed endpoints the matrices
in (3) are independent of the summation index $z$ except for
$L_{ab}$. This assertion concerns their indexing, allowing
arbitrary dependence on all sampled permutations.

As $j\ne j'$, distinct $z$ use disjoint pairs of boxes. In the
three-factor calculation the repeated-index probability is at most
$3\sum_z\omega_z^2\le3\max_z\omega_z$. The dimension and the mean
$1/(h-1)$ are unchanged. Jensen with weights $\mu_0$ and zero
padding now gives
$$
 \mathbb E_{\rm host}\left(\sup_{P,Q}\text{ pairing in (2)}\right)^2
 \le \Pr(\text{recorded and }j=j')
      +\left(3\sum_{S,S':j\ne j'}\max_z\mu(S,S',z)
                       +(h-1)^{-1/2}\right)^{1/3}.
$$
Only six distinct boxes are used here. Condition (1) and Markov
give (2).

## 3. Other steps on a partial base

Here are details on the use of (2) to ensure there is no
implicit assumption of a complete quotient.

* In [the bridge §§8–10](eight-endpoint-bridge.md) and
  [profiles §§3–4](eight-endpoint-profiles.md) replace the name
  formulas by the partial involution
  $l=Q_r^{-1}s,\ k=Q_r^{-1}t,\ z=Q_r(j)$ and the corresponding
  formula for a second input name. A missing move contributes
  zero, with the original full denominators. In the deterministic
  matrix $A$ for $l,k$ sum over $r$ defined on both, divided by
  $m$, **regardless of $z$**. Its row and column sums are at most
  one. The bound $1/h$ on entries and the proofs of (15)–(16)
  are unchanged. In a retained Gram at $D$ one must in addition
  have $Q_r^{-1}z$ defined. Omit this extra restriction in
  the nonnegative $U$ trace sum. The bound on the squared
  Hilbert–Schmidt norm of the unequal-tag part is still
  $2h\operatorname{tr} A_*^2$. The discarded move still uses the same $C_y$
  for all pivot names and output names at fixed $l,k$.
* Grams at a given state retain their single- or two-box
  dependence. Squared Hilbert–Schmidt and norm estimates allow
  zeros. In the middle change of variables at each $r_0$ the two
  state sets are in bijection on their valid domains. The
  omitted terms of the two separate means have nonnegative
  trace as used there. Jensen on the full spaces keeps the
  empirical factors and their spectral inversion valid.
* In the duplication of [profiles §5](eight-endpoint-profiles.md)
  the second input $j'$ only needs to be in the domain of $Q_r$.
  After dropping its factor by Cauchy, dropping this condition
  and restoring $j=j'$ increases the bound. The repeated states
  then need exactly the validity of one path in §1. The
  integrated term in profiles (10), in full denominators,
  equals the pairing of (2) up to the factor sixteen. This
  follows by replacing $r,j,s,t$ by $l,k,z,j$, a bijection on
  valid data by the Latin property.
* In profiles §7 an undefined physical move is zero on its
  entire fibre, so each transformed corner product remains a
  corner product with zero extension. The other types and
  weighted three-vertex tests only lose terms or have zero
  Grams. [Lift profiles §§2–3,6–7](lift-profiles.md) already
  allow missing blocks. This proves the claim of §1.

## 4. Every group passes the test

Write the group operation multiplicatively and use
$Q_r(j)=r^{-1}j$. Let $B$ be an abelian subgroup. In §1 choose
a uniform left coset of $B$ as the common law, uniform within
the coset. Thus $j$ is uniform and $j'=jg$ with $g$ uniform
in $B$. The same choice works for every $D$.

At fixed $S,S'$ the possible $z$ are precisely the solutions of
$$
       s's^{-1}=t't^{-1}=z(j'^{-1}j)z^{-1},\qquad s\ne t .       \tag{4}
$$
In fact $r=jz^{-1}$ and $l=jz^{-1}s,\ k=jz^{-1}t$ are forced.
Each solution has the same original weight. If nonempty the
solution set has size $|C_G(j'^{-1}j)|\ge|B|$, because
$j'^{-1}j\in B$. Thus (1) is at most $2/|B|$. In particular
one need not claim that a uniformly random element has a
growing centralizer. For partial subrecords of the same table
discarding undefined incidences only decreases each point mass
in (1).

For completeness the maximum abelian subgroup order grows with
the group order. If bounded by $b$ then all prime divisors are
at most $b$ by Cauchy's theorem. In a Sylow $p$-subgroup $P$
take a maximal abelian normal subgroup $A$. Its centralizer in
$P$ is $A$. Otherwise the nontrivial normal subgroup
$C_P(A)/A$ in $P/A$ meets the center nontrivially by the class
equation. Lifting a nonidentity central element there gives a
larger abelian normal subgroup generated with $A$. Hence
$|P|\le b\,b!$ by the conjugation action on $A$. Multiplying
over the bounded list of primes proves the assertion.

Every parastrophe of a group table has this form after independent
bijections of the three name sets. For example $j=rz$ gives
$z=r^{-1}j$ and also $z^{-1}=j^{-1}r$. Thus both unshuffled
orientations pass, even with arbitrary deleted base entries.
The comparison also works for an arbitrary partial base embedded
in a group table of order at most a fixed multiple of its own.
Indeed pad the name sets and use zero entries, changing the
normalizations by bounded factors. The randomization assumptions
are only on occupied boxes.

## 5. Transferring a density threshold without lowering the base density

For a fixed orientation let $b_Q(d)$ be the minimum ordered
nontrivial count in units $m^3$ over actual base subsets of
density at least $d$ in units $m^2$. We include intercalates.
In the model let $\Delta$ be the mark density and $\mathcal M$
its four-mark probability, again in full denominators. Then
$$
          \mathcal M\ \ge\
           \left(b_Q\big((\Delta-\gamma)_+\big)
                              -O(1/(m\gamma^2))\right)_+^2       \tag{5}
$$
for $0<\gamma<1$. A density requested beyond the occupied area
is never used in this formula.

Sample one tag per base vertex and sample independently at
each base cell from the indicated probability vector. For the
sampled density the variance is $O(1/m)$ by disjointness of
the tags and the colour seeds for entries sharing no vertex.
Thus the expected ordered count is at least the expression
inside the positive part in (5), using $b_Q\le1$.

For a nontrivial square condition on the four endpoint tags
and common pivot tag of the arms. Let $A$ be the product of
the two arm probabilities and $p_1,p_2$ the two crossed
probabilities averaged in their remaining tags. The two cross
pivots are different from the common one by Latin uniqueness.
They may agree with each other. In either case the conditional
success probability in the sampled base is at most
$A\min(p_1,p_2)\le\sqrt{A p_1 p_2}$. The square root is of
the conditional success probability in the independent seven-tag
experiment. Apply Cauchy over tags and descriptions, including
zeros at missing and trivial squares. This proves (5). The
same bound, with the normalization averaged over orientations,
holds for any fixed probability distribution on the tested pivots.

Consequently under (1), every threshold with a positive base
lower bound transfers with any fixed density slack, including
on sequences with a positive fraction of base intercalates.
Conversely a base subset lifts by taking whole boxes, with its
normalized count changed by at most $1/m$. A base density
threshold for cubic counts cannot be bypassed by randomizing
the fillings in this way.

In particular, for **all full group bases**, the strict half
bound of [seven switches §§1,5](seven-switches.md) gives
absolute $\epsilon,c>0$ such that with high probability every
mark of density at least $1/2-\epsilon$ contains at least
$cn^3$ unordered four-sets using exactly seven physical
vertices at **each** unshuffled pivot. Take, for instance,
one third of the density slack in the cited base bound, leaving
room for the model error and (5). For abelian groups the
positive-density result of [profiles §7](eight-endpoint-profiles.md)
applies. There is no assertion of an arbitrary positive-density
base bound for all groups here.

## 6. Refining the base by arbitrary Latin tables

Let a partial base satisfy the test of §1 with respective terms
$\eta_1,\eta_2$, here allowing $l=k$ on the coarse base. Refine every occupied cell by an arbitrary
partial Latin table of order $b$, retaining empty cells elsewhere.
This is done **before** the random lift of order $h$. Then the
refined test can be made at most
$$
                          \eta_1+b\eta_2 .                       \tag{6}
$$
This has no field-size or group assumption.

Use at the refined $D$ the coarse law at its projection, lifting
each draw of $j$ by an independent uniform index in $[b]$. Thus
for every coarse path pair each of its $b^5$ possible input
refinements of $l,k,z,j,j'$ is equally likely. On projecting,
a refined admissible path can have $l,k$ with the same coarse
name even though their refined names differ. To cover this case
one adds at most $1/m$ to (6), where $m$ is the **coarse** order,
or uses the coarse test with $l=k$ also allowed. In (6) we use
the latter convention. For coarse $j=j'$ use its total mass,
without trying to save anything from the independent refinements.
Otherwise, fixing the six refined endpoint coordinates and the
refined $z$ accounts for at most one refinement of the five
inputs. Indeed the refined $j,z$ determine the pivot, and then
the two refined $s,t$ determine the corresponding $l,k$. Thus
the mass of any such record is at most the coarse mass divided
by $b^5$. Sum the maximum over the middle name on each of at
most $b^6$ refinements of the two ends. This proves (6).

In particular, for a group of order $m$ and abelian subgroup $B$
the same bound $1/|B|$ on each term in §4 holds with $l=k$
allowed, by (4) without $s\ne t$. Any arbitrary substitution of
order $b=o(|B|)$ therefore gives a base to which the two-pivot
comparison applies. In the abelian case $b=o(m)$ is sufficient.
For **bounded** $b$ over an abelian base, every positive-density
subtable of the refined base has a positive cubic count at either
pivot. Indeed one fixed triple of refinement indices occurs at
positive density, and each of the base squares on those positions
lifts using that triple throughout. This gives exact-seven
supersaturation in the final random lift by §5. For growing $b$
the comparison alone gives no such positive-density bound.

## 7. A boundary of the uniform path law

For the dihedral group of order $2d$ with $d$ odd, the
independent uniform law on $j,j'$ does **not** give (1).
Indeed $j'^{-1}j$ is a reflection with probability $1/2$.
The centralizer of any reflection has size two since $2i=0$
modulo $d$ forces $i=0$. Given a recorded pair with this
difference there are exactly two possible middle names, equally
weighted. Hence the second summand of (1) is at least
$(1-1/(2d))/4$. Choosing the rotation subgroup as in §4 gives
at most $2/d$ for the whole test instead. The extra sampling
is used only to estimate one Cauchy square. It does not impose
a coset condition on the four actual entries.

[DATA] [Integer checks](code/check_codex_two_step_bases.py)
include 442,480 off-diagonal records over ten dihedral examples
with omissions and arbitrary refinements, 202,568 endpoint
pairs in their supports, and the centralizer sizes of 100
reflections at odd rotation orders. In the refinement check
the coarse count is taken with $l=k$ allowed.
