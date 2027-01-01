# Physical generator equalities and the remaining BES obstruction

[Research guide, 2027-01-01. Local provisional hand proofs and finite checks, §§12.943–969 of the [attack log](attack-log.md).] For the first three parts of the research plan see [fixed twisted fields at all pivots](twisted-all-pivots.md). For the previous general reduction see [the extremal guide](extremal-guide.md). The group below is obtained from a presentation on the actual partial Latin table. It need not be nontrivial. **General BES(7,4) remains open in these notes.**

## 1. The sharp counterfactual reduction

The main new reduction is [eight layers](eight-layers.md). After bounded divisibility trimming, take a partial Latin table with minimum degree linear in its largest side. There is a larger table with sides multiplied by 729 and **every** four-set count on at most seven physical vertices multiplied by 5832. All mixed loose triangles are prohibited. At each pair of distinct vertices on any one part, the new table has $\Omega(n^3)$ injective proofs of length eight and $\Omega(n)$ entry-disjoint ones. This length attains the universal minimum.

Consequently, if BES fails it also fails on a sequence with the above properties. This improves the earlier 24-term reduction to eight at every pair. It does not assert a positive-density free sequence. The unconditional construction in §8 there loses a factor $\exp(O(\sqrt{\log n}))$ in density relative to constant density. Three extensions can be imposed simultaneously.

* [Rooted layers](rooted-layers.md) allows a fixed list of sparse patterns at every root assignment under its three explicit conditions. The more general schedule changes the fixed multiplication factors.
* [Layer predictions](layer-predictions.md) gives a single name on each part or uniformly bounded multiplicities after $O(E/n)$ vertex deletions for **any** three-way Latin prediction with $E$ failures. There is no vertex loss for exact predictions. This allows identity names.

* [Layer counts](layer-counts.md) bounds the mixed contributions to closed cubic diagrams without one- or two-edge cuts. In particular $K(B)=8K(T)/729^3+O(1)$ with the eight-layer schedule.

The rest of the guide concerns what can be recovered on the original table.

## 2. What is counted

On a partial Latin table $T$ of maximum side $n$, put a generator at every vertex and a cyclic relator $xyz$ on each actual entry. Two generators on the same axis have distance equal to the fewest conjugates of actual relators and their inverses proving their difference, or infinity if no proof exists. Keep the generators unpinned for this distance. For a finite group invariant, pin one generator on each of two different axes to the identity.

The parameter $K=\mathcal N/n^4$ uses pairs of ordered rectangles with the same four outputs at corresponding positions, including repetitions, on the **original** table. The count is independent of the output axis. This is the ordinary eight-entry statistic. The target of BES is a different object, four distinct entries on at most seven physical vertices. Even the shortest possible proof at cost eight can itself be free of such a witness.

## 3. A route from actual entries to a group

The following statements concern different classes of inputs.

* **Any partial Latin table of minimum degree $\delta n$.** By [eight-ten](eight-ten.md) at most $\delta^{-16}K$ vertices on a part can have all pairwise distances greater than ten. At eight the bound is $\delta^{-8/3}(Kn^2)^{1/3}$ and the order is sharp even for bounded $K$ by [exceptional rows](exceptional-rows.md). In the presence of many incident rectangles see also [eight-ten §6](eight-ten.md). [Eight fans](eight-fans.md) gives simultaneous entry-disjoint schedules after a prescribed small loss. The Gram observation is shared with [the parallel endpoint note](ramsey/eight-endpoints.md).
* **Finite compression.** Take connected components using cost at most ten, identify conflicting outputs at an identical input pair, and identify discrepancies in complete rectangles with three agreeing outputs. The two tests are used repeatedly on every orientation. This gives a partial Latin table on $O_\delta(K)$ classes per part, with the same presentation by [bounded octahedra](bounded-octahedra.md). [Robust ten](robust-ten.md) gives a finite deletion variant. The [split polyhedra](split-polyhedra.md) examples illustrate why closure by these rules alone need not detect every equality in sparse components.
* **At a positive free extremum.** Suppose the unknown limiting value in [extremal names (1)](extremal-names.md) is positive, work on its linear minimum-degree core and use $K=o(n)$. This last premise follows conditionally from [ordinary scarcity §1](ordinary-scarcity.md), including the external inverse result and local group inputs cited there. The volume inequality on large cells gives a near-full part of the compressed table. [Terminal quadrangles](terminal-quadrangles.md) extends the resulting group to **all** vertices and entries. The closure above detects exactly the same-axis equalities in polynomial time.
* **At half with subcubic counts.** Assume density tending to half on equal sides, at most $o(n^3)$ witnesses, and a linear minimum-degree floor after trimming. The same completion works with no premise on $K$, using the common cut comparison [unequal names §§5,7](unequal-names.md) on the quadrangle-consistent quotient. See [polynomial proofs §5](polynomial-proofs.md). The statement includes examples with witnesses.

In both extremal regimes the pinned group has order $m=O_\delta(K)$ and $m=o(n)$. Each vertex law there and each pair of name coordinates of an actual entry are asymptotically uniform. With $k$ conjugacy classes, [unequal name trace](unequal-name-trace.md) gives
$$
      \frac{(abc)^4\mathcal N}{|T|^8}\ge m+\Omega_\delta(k)
$$
at physical sizes $a,b,c$. For the strongest half estimate $m+16+(1-o(1))k$ use the extra internal cuts of §6 there, or §8 when $k/m$ is bounded below. Keep the actual $|T|$ in this formula. The trace input comes from [the parallel comparison](ramsey/crossed-name-mixing.md). [Spectral name cost](spectral-name-cost.md) gives a separate finite crossing criterion on balanced names, without extremality.

## 4. Length, stability and explicit limitations

[Polynomial proofs](polynomial-proofs.md) gives a fixed $C$ such that every finite distance in either extremal regime is at most $(2+K)^C$. At radius twenty the entropy of a covering partition is at most $\log\lceil K\delta^{-16}\rceil$. Telescope log ball masses, choose a scale on which most of the mass is in very well separated balls, and apply the large-cell argument there. At each pair of vertices use two common adjacent corners of rectangles in typical classes. Agreement at their opposite corners propagates the distance gap even to vertices initially outside all good balls. No explicit value for $C$ is obtained.

[Log resilience](log-resilience.md) gives a new baseline after a preliminary loss $O_\delta(\epsilon_n)$ for any $\epsilon_n\downarrow0$. One presentation and the same equality classes work on every further restriction of relative loss $c_\delta\epsilon_n/\log(2+K)$ preserving the required minimum degree. A strict change at least doubles the group order. At $K=n^{o(1)}$ each equal pair has $n^{1-o(1)}$ entry-disjoint proofs for a sufficiently slow choice of $\epsilon_n$.

[Long proofs at half](long-proofs-half.md) contains two limitations even after arbitrary negligible preliminary losses. A cyclic shift requires length $K^{1-o(1)}$ for some pair. A list of infrequent binary shifts shows that a fixed positive numerator over $\log(2+K)$ fails in general. Both use a marked three-star factor and both have subcubic counts with actual witnesses.

## 5. Checks and open points

The following local scripts were run with Python and the standard library. The figures describe finite tests only.

| Check | Selected coverage |
|---|---|
| [Eight-layer schedule](code/check_codex_eight_layers.py) | 252 pair tests, 13608 mixed triangle tests, 270 endpoint extensions, 95140 agreements and 178512 fixed-pair loads |
| [Patterns and predictions](code/check_codex_layer_predictions.py) | 590490 digit moves, 69885 split prism subsets, 137902 equality partition comparisons, 46200 matching transfers, 4139 mixed cube partitions |
| [Fans](code/check_codex_eight_fans.py) | 51 boards, 327107 diagrams, 134224 simple pages on nine prime examples |
| [Eight and ten](code/check_codex_eight_ten.py) | 60 tests, 2304 ordered pairs verified at exactly ten by one of the two shared axes, mixed fourth powers |
| [Completion and split solids](code/check_codex_terminal.py) | 375 split boards, discrepancies on all 12 cube splits, 8000 transported comparisons, 5165 failures of the reversed product |
| [Unequal sizes](code/check_codex_unequal.py) | 109155 group arrays, 282 axis tests, 1260638 physical rectangles, 180 balanced inequalities, five single-axis failures |
| [Long proofs](code/check_codex_long_half.py) | 52928 common-row choices, 1118464 auxiliary pairs, 340 basis deletions, 200 samples of the ball selection |

The initial schedule missed the pair of layers 0 and 5 even though every three different layers passed. The replacement schedule passes both tests. The cube is a positive control for a quadrangle discrepancy. An initial assertion including it with the no-discrepancy examples was corrected. The eight-test script now checks the stated $\delta^8$ estimate rather than an accidentally stronger power on the finite sample. The finite checks do not certify the limiting comparisons, the presentation arguments or the external inputs.

For independent review start with [eight layers §§2–6](eight-layers.md). In particular check the two distinct uses of the three-layer coordinates and the conditioning before clipping. For the original tables the key steps are the diameter gap in polynomial proofs §3, the inclusion direction and canonical pruning in log resilience §§2–3, and averaging at fixed product and conditioning on commuting pairs in unequal name trace §§3,6. The underlying obstacle for BES is visible already in the [rigid reduction](rigid-free-tables.md). A counterexample could be pursued on a table whose normalized presentation is trivial. Relations in such a presentation do not by themselves identify a forbidden four-set. Further work needs control on simultaneous **physical** realizations of several relations or another argument that constrains the trivial-group case.
