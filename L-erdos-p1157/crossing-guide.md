# How much a controlled extension of a partial Latin table can hide

Research guide to [§§12.854–866](attack-log.md). Local provisional proofs and finite checks, 2027-01-01. The [previous guide](crossing-results.md) describes the earlier group and (H) inputs. The general existence step of BES(7,4) remains open.

## 1. Shortest path to the new equivalence

Read [crossing extension §§1,6–8](crossing-extension.md) first. Sections 6–7 give a direct counting argument for one extra coordinate, independent of the local lemma in §§2–4. The proof of the analytic comparison uses [crossing seventeen §5](crossing-seventeen.md) for the one-sided form of [crossing integrals §§1–4](crossing-integrals.md).

For fixed positive density the following is equivalent to tripartite BES. Take a linear family of quadruples $(x,y,z,t)$ on four parts of size $J$. Suppose any four quadruples span at least eleven vertices and all three projections involving $t$ obey the power-one estimate at every pivot, hereditarily, with cap $2+\sqrt 2$ (fourth power in the bound). Then the $xyz$ projection must contain a seven-point four-set, for sufficiently large orders. One can additionally require all the old vertices to lie in parts of size at most $(1/(3/2+3/\sqrt 2)+o(1))J$. The error $o(1)$ in the analytic estimate absorbs the vanishing cap error in (10). All these conditions would hold on a dense free sequence after the addition of a tag. A Pasch in the original projection would violate the eleven-point condition.

This is an exact **one-projection** issue. Three strong projections cannot force even a single positive-density (H) subtable on the fourth. In the example of §8 one may use the same cap $2+\sqrt2$ by taking $J=13n$ and $L=4n$ in (7), for which $J/L=13/4<2+\sqrt2$. The support fraction $1/13$ is also below the stated upper limit. The example has many genuine seven-point witnesses. The [circle obstruction at the same constants](crossing-extension.md) §9 has subcubic count, no dense (H) subtable on the hidden projection and no Pasches anywhere.

## 2. Two distinct six-partite constructions

| Input and output | Three independent copies | Append three tags |
|---|---|---|
| Proof | [Crossing seventeen](crossing-seventeen.md) | [Crossing extension §§1–5](crossing-extension.md) |
| Size of a part | $n$ | $384n$ including padding |
| Number of records | $\ge \lvert M\rvert^3/(64n^4)$ | $\lvert M\rvert$ |
| Projections with a linear (H) estimate | 17 out of 20 | 19 out of 20 |
| Original information retained | Three restricted copies | Entire original table |
| When $M$ has no Pasch | Any four records span at least 19 vertices | Same |
| Switch procedure | Keep the three one-upper types | Keep the designated one-upper type |

In both cases join halves of each axis and use the even types to form a new partial Latin table. Its Pasches are intrinsic, one through each entry. Switch their diagonals everywhere. In the left column the union kept after deleting the all-upper type has at most three times the old unordered witness count. In the right column the designated type recovers that count exactly. One cannot keep all three one-upper types in the second reduction and expect them all to be free since two have their own linear estimates. For the left-column reduction, subcubic input alone does not ensure the 19-vertex assertion. It does still ensure the same intrinsic recognition of switches. The Pasch-free circle example gives both subcubic count and the 19-vertex assertion.

## 3. Constructions on the original parts

[Crossing six](crossing-six.md) and [crossing switch](crossing-switch.md) concern actual false triangles of the original table. Under two uniform projections and negligible inadmissibility the optimal leading number of simultaneous switch classes is $3\delta^2 n$ to cover all but $o(n^3)$ false triangles. The strongest proof uses [crossing bundles](crossing-bundles.md) with the local-scale argument in [crossing colours §3](crossing-colours.md). It works even with high outer multiplicities. Only the version with separate positive roles and optional group actions, with leading class count $\delta^2 n$, uses the extra multiplicity hypothesis.

The exact resolution into at most $(3+o(1))n$ switch classes with simultaneous linear tests has no uniformity requirement. At subcubic count one can use $(3/4+o(1))n$ classes for all but $o(n^3)$ records. A class may leave many old entries unchanged. The bounded comparison is for its switched entries. At the half endpoint the optimal classes leave only $o(n^2)$ unchanged.

## 4. Finite checks

* [Six positions](code/check_codex_crossing_six.py) checked 7,357 false triangles, 1,025 admissible records, 2,355 partial compositions, 440 disjoint switch classes, 18 directed three-cycles and 35 exact clock probabilities.
* [Extension](code/check_codex_crossing_extension.py) checked 1,888 graph eliminations, all twenty part rules for the Pasch count, 5,051 candidate tuples, 60,358 six-column quadruples, 260 recovered switches, 65,968 appended quadruples and 960 rainbow witnesses. The event sum (5) at its upper estimate was $1890458323201/26388279066624$.
* [One tag](code/check_codex_crossing_tags.py) compared direct four-record deficits with the colour constraints on 27,054 assignments and verified 7,232 finite extension ratios by counting partitions into labelled colour classes. It includes a test in which a four-cycle receives two new equalities.

The scripts check identities and small instances. They do not prove the sampling, rounding, inverse, limiting or density arguments.

## 5. Remaining test

The original common-label matching is the composition $V_z^{-1}U_z$ through the **same tag**. Sparse projections with distinct copies of that tag admit many separate comparisons. The diagonal dependence survives all the constructions above. Its contraction needs only to force one witness. Transferring (H) across it in full generality is impossible by §1, and transferring a positive cubic lower bound is excluded by [three stars](three-stars.md). The formula in [crossing reservoir §§1,6](crossing-reservoir.md) remains available for testing an exact return.
