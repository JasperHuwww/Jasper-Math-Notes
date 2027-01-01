# Two unshuffled pivots with eight independent boxes

Local checkpoint, 2027-01-01. Provisional hand proofs and
finite checks. No external review or formal certification.

## 1. What is counted

Let a Latin base of order $m$ have one prescribed Latin filling
of order $h$ per occupied cell, possibly **partial**, with
$n=mh$. Take $m,h\to\infty$. Relabel one common output part
in the fillings. Every permutation must have uniform ordered
images of distinct pairs. Any eight distinct boxes must have
independent permutations. No independence of the marks from the
realized host is required.

At either of the other two pivots write a witness as
$$
     (p,u,v),\quad (p,u',v'),\quad(p',u,v'),\quad(p'',u',v).
$$
All entries must be in the given mark, the three pivot letters
distinct and both endpoint pairs distinct. Thus the four entries
use **exactly seven** vertices. Densities are relative to $n^2$,
including all holes.

| Base | Conclusion with high probability at each unshuffled pivot |
| --- | --- |
| Full abelian group | For each fixed $\delta>0$, every mark of density at least $\delta$ contains $\Omega_\delta(n^3)$ unordered witnesses. |
| Any full group | For some absolute $\epsilon,c>0$, every mark of density at least $1/2-\epsilon$ contains at least $cn^3$ unordered witnesses. |
| Arbitrary partial Latin base with [two-step test (1)](two-step-bases.md) | Transfer the base density bound with any fixed slack in the density. |
| Arbitrary partial Latin base with [four-step test (2)](four-step-bases.md) satisfying $\Xi=o(m)$ | Same transfer. This includes $h=o(m)$ without a test. |

The first three rows allow arbitrary relative growth. The
group bases are up to independent bijections on their parts.
For arbitrary bases the tests are imposed only at each requested
pivot. An ordered count on the base may include intercalates.
For examples under arbitrary substitutions on a group see
[two-step bases §6](two-step-bases.md).

The stronger conclusion for **full fillings** is joint two-way
comparison of the ordered colour statistics for any fixed
palette with the seven-tag experiment in [lift profiles §1](lift-profiles.md).
For partial fillings the actual-to-model bound holds with
subprobabilities, at the same density. A null result is allowed
in the model and only fully present words are counted.

## 2. Short proof path and uses of independence

The earlier [return criterion](return-endpoint.md) and its
[limitation](return-boundary.md) motivate the problem but are
not needed for the profile proof.

1. [Bridge §§3,4,8–10](eight-endpoint-bridge.md) for the repeated
   names, the moment argument, and (15)–(17), (19)–(21).
   The discarded incidence is measurable from an **old output**
   before shuffling. At a fixed physical target in (20) the old
   output is common to all summands. Four Grams each use two
   boxes. A separate compression uses eight one-box Grams.
2. [Profiles §§3–4](eight-endpoint-profiles.md) for the masked
   estimate between repeated states. The critical product uses
   at most $1+3+2+2$ boxes. Its deterministic spectral projection
   is taken from the **retained** mean here. Inverting the
   empirical factors only above a fixed threshold controls
   arbitrary adaptive fields with norm at most one per state.
3. [Profiles §§5–6](eight-endpoint-profiles.md) for duplicating
   one input in the full four-coordinate type. Integrate the
   second row away only after Cauchy. The two remaining rows have
   independent tags and use one physical pivot. The joint constant
   in (9) is estimated separately by a positive matrix pairing.
   [Profiles §2](eight-endpoint-profiles.md) suffices for abelian
   bases. [Two-step bases §§1–4](two-step-bases.md) uses six
   boxes and works for all group bases by a coset choice. The
   alternative [four-step argument](four-step-bases.md) uses
   eight and starts by deleting walks with repeated first names.
4. [Profiles §7](eight-endpoint-profiles.md) and
   [lift profiles §§2–3,6–7](lift-profiles.md) for the actual
   diagonal and vertex tests and the joint model. The two-way
   conclusion concerns one model shared between the two tested
   orientations. For the full argument on a partial base use
   [the zero extensions in §3](two-step-bases.md).
5. [Old tags](old-tag-transfer.md) for partial fillings. The
   coupling preserves the box and image laws. Retention and
   normalization give the factor $2^{-7}$, recovered exactly
   on restricting the seven tags to the old halves. The initial
   partitions are essential to this version.
6. [Threshold comparison (5)](two-step-bases.md) and the existing
   base results [abelian steps §1](abelian-steps.md) and
   [seven switches §§1,5](seven-switches.md). These last results
   use removal. The new comparison proof itself has no density
   hypothesis.

A second route, [bridge §§1–12](eight-endpoint-bridge.md),
proves rigidity toward rank-one signs on individual boards for
near failures of the signed square equation on any full Latin
base. It gives the strict half result on abelian bases without
the positive matrix step. Its sign hypothesis is stronger than
mere failure of a fixed-density square bound.

## 3. Checks and limitations

* [Old-output checks](code/check_codex_eight_bridge.py) include
  18 small Grams, 1,599,108 retained summands, 8,472 conditional
  Jensen checks, 2,824 masked entries and 77,952 lists of boxes.
* [Projection and duplication](code/check_codex_eight_profiles.py)
  include 224 scaled projections, 74,646 duplicated terms and
  6,786 positive-order comparisons.
* [Two-step test](code/check_codex_two_step_bases.py) includes
  442,480 off-diagonal records, omitting cells and refining the
  dihedral tables. The ordinary independent path law fails even
  on some of these group families.
* [Four-step test](code/check_codex_four_step_bases.py) includes
  164,640 simple paths, 15,213,784 off-diagonal pairs of paths,
  160 conjugation channels and 15 tight binary products.
* [Old tags](code/check_codex_old_tags.py) includes 132
  ordered-pair laws, 34,816 template combinations and 298,635
  seven-tag assignments. The physical checks include both
  possible equality patterns on the two crossed tags.

The checks concern finite identities. They cannot certify the
uniform limit or its use of earlier proofs. The
[three-image obstruction](binary-completion.md) concerns the
randomized pivot. It coexists with these two positive comparisons.
For an unrestricted partial base at general growth with two
images and eight independent boxes, the remaining sufficient
condition in this proof is the vanishing positive pairing
[two-step bases (2)](two-step-bases.md) for the doubled tables
if needed. Its necessity is unknown. A theorem for arbitrary
unrandomized Latin tables or unrestricted BES(7,4) does not follow.
