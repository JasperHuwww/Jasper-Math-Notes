# Ramsey supersaturation research

English local drafts, without remote claims, submission or publication. The companion [half-cap](../half-cap.md) supplied the triple case. The parent research directory is managed by the parallel BES project.

## Main draft

[Supersaturation in linear hypergraphs and multicoloured Steiner systems](output/pdf/paper.pdf) (24 pages) gives an explicit density threshold for four edges and extensions to more blocks. The two-colour theorem for nearly complete triple systems covers $4\le k\le17$. The argument through thirteen is analytic. The next four sizes use a finite calculation. Neither the general BES conjecture nor the general fixed-colour question is settled here.

- [Main text](paper.tex), [more blocks](many.tex), [two colours](two.tex), [analytic argument](analytic.tex), [connected unions](clusters.tex) and [uniform bounds](growing.tex).
- [Reproduction instructions](finite.md) and [detailed support table](support-table.txt) for Lemma 8.7. The earlier calculation through fifteen is retained for comparison only.
- [Moments](check_moments.py), [components](check_components.py), [closures](check_closures.py) and [triple growth](check_triples.py) are additional standard-library tests.

## Companion draft

[Counting small configurations in partial Latin squares with almost commuting extensions](output/pdf/commuting.pdf) (six pages) gives arbitrary fixed colour and block counts **under a structural assumption**. It develops a many-direction version of the argument in the peer's [one-anchor note](../commuting-overlap.md). It includes a transfer to links meeting the same assumption and the example on affine ternary space.

- [Source](commuting.tex) and [deterministic small-group checks](check_commuting.py). The proof invokes density Hales–Jewett. It makes no assumption that a partial Latin square can be completed simultaneously.

## Audit and formal preparation

- [Independent checks and literature](audit.md), [review of §12.122](review-12-122.md) with [arithmetic checks](review122.py), and [chronological status](progress.md). Earlier entries describe successive versions of the same files.
- [Finite sums](Finite.lean), [moments](Moments.lean), [transfer bounds](Transfers.lean), [fans](Fans.lean), [deletion of private blocks](Peeling.lean), [connected unions](ClusterBounds.lean) and [array identities](Commuting.lean) check selected steps with Lean 4.36.0 and Mathlib. Each file prints the axiom dependencies of its named results. These files do not certify the full proofs or the computer search.

## Local build

Use a TeX installation with the required packages and fonts. With a populated Tectonic cache, from this folder run

~~~sh
mkdir -p output/pdf
tectonic -X compile -C --untrusted -o output/pdf paper.tex
tectonic -X compile -C --untrusted -o output/pdf commuting.tex
python3 -I -B check_commuting.py
~~~

Links to the parent research directory are for provenance. Neither draft nor its reproducibility checks require files from that directory.
