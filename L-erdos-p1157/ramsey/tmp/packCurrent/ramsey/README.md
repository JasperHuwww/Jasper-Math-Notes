# Ramsey supersaturation research

English local drafts, without remote claims, submission or publication. The companion [half-cap](../half-cap.md) supplied the triple case. The parent research directory is managed by the parallel BES project.

## Main draft

[Supersaturation in linear hypergraphs and multicoloured Steiner systems](output/pdf/paper.pdf) (23 pages) contains a counting theorem for every fixed $2\le t<r$ and $k\ge3$ in two colours, and a multicolour theorem for four blocks. In particular for $k\ge4$ a two-coloured Steiner triple system with $n\ge96k^5$ has at least $n^3/(192k^4)$ monochromatic $k$-sets spanning at most $k+3$ vertices. The proof no longer uses a computer search. Arbitrary fixed colour counts on unrestricted systems and the full BES conjecture remain open here.

- [Main text](paper.tex) contains Theorems 1.1–1.3 and the shadow argument. [More blocks](many.tex) develops the exploration and projection bounds.
- To audit Theorem 7.1, read [two colours](two.tex), [local triangle counts](flags.tex), [binary rank and the forest](forest.tex), then [the passage to the whole system](clusters.tex). [Degree imbalance](bias.tex) and [uniform bounds](growing.tex) treat additional ranges and finish Theorem 1.3.
- [Forest checks](check_forest.py) include a direct incidence computation, a binary rank test and constructions with repeated targets. [Moments](check_moments.py), [components](check_components.py), [closures](check_closures.py) and [triple growth](check_triples.py) are additional standard-library tests.
- [Earlier finite computations](finite.md), [analytic argument through thirteen](analytic.tex) and their tables are kept as a historical record. No earlier census or transfer calculation is needed in the current argument. The earlier full source is preserved locally in output/ramsey-17.zip.

## Structured partial Latin squares

[Counting configurations in partial Latin squares with approximate additive structure](output/pdf/commuting.pdf) (ten pages) gives arbitrary fixed colour and block counts **under a structural assumption**. It develops a many-direction version of the argument in the peer's [one-anchor note](../commuting-overlap.md). It includes a transfer to links meeting the same assumption and the example on affine ternary space.

- [Source](commuting.tex) and [deterministic small-group checks](check_commuting.py). The proof invokes density Hales–Jewett. It makes no assumption that a partial Latin square can be completed simultaneously.

- [Section 4](metric.tex) includes the case of labels in any metric abelian group, with small error on the occupied cells and separation in one part. The covering argument is from the [parallel metric-label note](../binary-labels.md). The multi-direction count gives monochromatic binary addition tables in exponent two. Corollary 4.3 gives the disjoint relation alternative without assuming labels.

## Extremal examples and upper bounds

[Maximum counts for the Brown–Erdős–Sós problem in linear triple systems](output/pdf/maximum.pdf) (six pages) bounds the maximum number of $k$-block sets on at most $k+3$ points, including disconnected sets. The first two terms of the exponent of $n$ are $2k/3-4\sqrt{k}/3$ in the general linear case and $2k/3-\sqrt{8k/3}$ in the tripartite case. The upper bound has an additional $\frac12\log_2 k+O(1)$ term. The logarithmic term is attained on infinite sequences of $k$ by selected complete hosts, even for the worst colouring with a fixed number of colours. These examples do not give a lower bound for every host.

- [Proof](maximum.tex), [checks for the upper bound and the metric arrays](check_maximum.py), [six local Lean checks](Maximum.lean).

## Audit and formal preparation

- [Independent checks and literature](audit.md), [review of §12.122](review-12-122.md) with [arithmetic checks](review122.py), and [chronological status](progress.md). Earlier entries describe successive versions of the same files.
- [Finite sums](Finite.lean), [moments](Moments.lean), [transfer bounds](Transfers.lean), [fans](Fans.lean), [deletion of private blocks](Peeling.lean), [connected unions](ClusterBounds.lean), [forest inequalities and rank obstruction](Forest.lean) and [array identities](Commuting.lean) check selected steps with Lean 4.36.0 and Mathlib. Each file prints the axiom dependencies of its named results. These files do not certify the full proofs or the computer search.

## Local build

Use a TeX installation with the required packages and fonts. With a populated Tectonic cache, from this folder run

~~~sh
mkdir -p output/pdf
tectonic -X compile -C --untrusted -o output/pdf paper.tex
tectonic -X compile -C --untrusted -o output/pdf commuting.tex
tectonic -X compile -C --untrusted -o output/pdf maximum.tex
python3 -I -B check_maximum.py
python3 -I -B check_forest.py
python3 -I -B check_commuting.py
~~~

Links to the parent research directory are for provenance. The three drafts and their reproducibility checks do not require files from that directory.
