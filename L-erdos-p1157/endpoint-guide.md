# Actual seven-point witnesses at a prescribed input pivot

**Local checkpoint, 2027-01-01.** Provisional hand proofs with
finite identity checks. No external review or formal certification.

**Later development.** [The eight-box guide](eight-box-guide.md)
removes the return assumption and covers all fixed positive
densities on abelian bases. The scope of §3 below is historical.

## 1. Main statement in the positive-agreement case

Let a full Latin base of order $m$ be the addition table of a
finite abelian group, written $r=j-s$. The three parts are
$P,U,V$. Replace each entry by an arbitrary prescribed **full**
Latin table of order $h$ on the corresponding fibres. Put
$n=mh$ and let $m,h$ tend to infinity at arbitrary relative rates.

For fixed $\alpha>0$ assume that on average at least a fraction
$\alpha$ of the entries in the fillings agree with group operations
$v=pu$ in the following coordinates. At each $U$ name choose
one group of order $h$ and one labelling of that fibre, shared by
all incident boxes. The two other coordinate bijections can be
chosen separately in each box. The groups in the fillings need
not be abelian. Agreement refers to the prescribed fillings
before randomizing.

In each box relabel only $V$. Each permutation must send any two
distinct letters to a uniform ordered pair of distinct images.
Any eight different boxes have independent permutations.
The law can otherwise be arbitrary.

There are $\epsilon_\alpha,c_\alpha>0$ such that with probability
tending to one, **every** subtable of at least
$(1/2-\epsilon_\alpha)n^2$ entries has at least $c_\alpha n^3$
unordered sets of four actual entries on exactly seven vertices
at the prescribed pivot $P$. The form is
$$
          (p,u,v),\quad (p,u',v'),\quad
          (p',u,v'),\quad (p'',u',v),\qquad p,p',p''\ \text{distinct}.
$$
The two endpoint pairs also have distinct letters. In particular
one can take a largest colour after exposure. When the hypotheses
also hold with $P,U$ exchanged, each conclusion holds at its
own pivot on the same good event.

The more general sufficient condition is positive averaged return
[return endpoint (4)](return-endpoint.md). Its positive-agreement
case follows by the fourth power bound $\omega\ge\alpha^4$.
There are no numerical lower bounds asserted here for the two
constants. The statement includes the additive fillings of the
**eight**-box [three-image examples](binary-completion.md). Those
examples concern failures of adaptive colour statistics and do
not preclude this actual witness conclusion.

## 2. Shortest proof path

1. **One half to the other.** With only the uncoloured trilinear
   input, [relative cap](lift-shadow-cap.md) gives the half bound
   against two global endpoint sets with arbitrary base weights.
   The base recurrence input is [abelian steps §1](abelian-steps.md)
   by partite tetrahedron removal. [Half endpoint witnesses §§2–4](half-endpoint-witness.md)
   prove the trilinear input and remove the odd sign terms at
   half. No prescribed filling structure beyond Latin is used
   in this implication. A subcubic mark of asymptotic density
   at least one half would give a subcubic complement at the
   same pivot.
2. **Two colours to a sign equation.** [Endpoint rigidity §§2–3](endpoint-rigidity.md)
   gives the negative product law and the four-coordinate
   near-invariance with all base pivots. A repeated $U$ name
   is imposed only after the pointwise equation has been obtained.
3. **Board rigidity.** Use [return endpoint §§2,6–7](return-endpoint.md)
   with all names. For the Gram estimate use [endpoint rigidity §4](endpoint-rigidity.md)
   with principal compression to each small class. The weighted
   equation for $U$ pairs is tested on the other side after
   transport by the same physical pivot. The average relabelled
   weight matrix is close to constant by a second moment.
4. **Propagation.** [Latin sign lists](latin-sign-lists.md)
   gives at most $4h/3$ possibilities per square up to flips
   and small errors. [One endpoint witnesses §§2–5](one-endpoint-witness.md)
   transmits one choice to the adjacent square using unshuffled
   readings. In the case $2d\ne0$, four tests forming a forest
   cost $O(h^{-4})$ for each of $O(h^3)$ choices. The two-torsion
   case uses two tests and $O(h)$ choices.
5. **Last obstruction.** Cancel the common row signs. Sample
   one output representative per name. The [fifteen-test identity](paired-endpoint-witness.md)
   in §6 forces a positive product with probability at least
   $1/15$. The abstract probability calculation for one test
   and the negligible actual intercalate cost are in §§4 and 1
   there. The two-pivot gluing in that note is optional.

The power estimate is [image requirements §2](image-budgets.md).
All good events are statements on the uncoloured host or on
lists fixed before exposure. In particular one cannot condition
the permutation law on the actual colour choices.

## 3. What is left

[Return boundary](return-boundary.md) gives deterministic
scramblings for which every small-class return tends to zero
even with maximal ordinary cube density. In the remaining regime
the uncompressed four-factor squared Hilbert–Schmidt estimate in
dimension $h^4$ with mean $O(1/h)$ is only $O(1)$. Neither that
estimate nor the return criterion settles arbitrary fillings
under the two-image, eight-box law. The randomized pivot, all
fixed positive densities and general BES(7,4) also remain
separate. No inference to unrestricted hosts is made here.

## 4. Local checks

* [Paired endpoints](code/check_codex_paired_endpoints.py)
  tests exact sign lists, relative actions on the group of
  order six, 62,015 gluing identities, 1,656 disjoint samples
  and the fifteen-test identity.
* [Lift shadow](code/check_codex_lift_shadow.py) tests 111,845
  actual square descriptions and 1,527,885 three-coordinate
  terms, including the conditional averaging and clipping.
* [One endpoint](code/check_codex_one_endpoint.py) tests 3,078
  nonzero starts, 71,120 sign products and 13,824 paths with
  two readings at the same middle box.
* [Return criterion](code/check_codex_endpoint_return.py) tests
  511,374 relative pairs, 565,014 transported comparisons and
  29,366 terms in two-image simultaneous relabelling.

These are checks of finite steps. The asymptotic implications
and the amplification by positive operator tests are hand proofs.
