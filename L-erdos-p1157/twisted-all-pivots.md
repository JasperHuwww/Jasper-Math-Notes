# Fixed-exponent twisted fields at three pivots and a partial Latin test

[PROOF, provisional research summary, 2026-12-30] The proof paths below are local hand arguments. No claim of independent certification, literature priority or a resolution of unrestricted BES(7,4).

## Main estimate

Fix a prime $p$ and distinct positive integers $i,j$. Let $P=p^i$, $Q=p^j$, $F=\mathbb F_{p^k}$, $n=|F|-1$. For
$$
          c\in F^\times\setminus (F^\times)^{P-1}(F^\times)^{Q-1}
$$
use the linear triple system on three disjoint copies of $F^\times$ with triples
$$
                   (a,y,ay-ca^P y^Q).
$$
A pivot is one of the three parts. Choose two marked triples sharing their pivot and order them. Cross their other two coordinates and require both new triples to be marked. For any mark of size $\delta n^2$, at **each** pivot the number of these ordered descriptions on exactly seven distinct vertices is at least
$$
               \left(\delta^6-O_{p,i,j}((\log n)^{-1/4})\right)n^3.
$$
This is uniform in admissible $c$. The count of unordered four-element sets on seven vertices is at least $(3\delta^6/2-O_{p,i,j}((\log n)^{-1/4}))n^3$. For a fixed $q$-colouring of all triples one gets $(3/(2q^5)-o(1))n^3$ monochromatic sets. There is no claim at varying exponent pairs or varying characteristic.

## Proof map

1. **Output.** The proof of [fixed exponents](fixed-exponents.md) uses [one simple branch in odd characteristic](single-fold.md) or [the characteristic-two argument](single-fold-char2.md), [pairs of tracks](twisted-pairs.md) and [boundary via path differentials](path-differentials.md). Its trace is $1+O(n^{-1/2})$ on the good rectangular region.
2. **Inputs.** Designate the first input as pivot. The other input is obtained by interchanging $P,Q$. Two cyclic matrices, transposes of one another, replace the fold calculation. [Boundary](input-boundary.md) gives total dimension at most nine for the nondominating contributions at length ten. [Linear monodromy](input-monodromy.md) uses only variations of single off-diagonal entries through a common diagonal point. When $Q=P^2$, a perfect semilinear pairing replaces independent actions. The rational point estimates in [input spectrum](input-spectrum.md) use the affine Lang–Weil bound of [Ghorpade–Lachaud, Remark 11.3](https://arxiv.org/pdf/0808.2169#page=36).
3. **Exceptional case.** If $Q=P^2$ and $t^{P-1}=-c$ is soluble in $F^\times$, let $E=F\cap\mathbb F_P$. The only large modes on the good region are functions of four tags $T(y,v)=\operatorname{Tr}_{F/E}(ty^P v)$. The two crossed tags always agree, so (H) fails. For $p=3$, $i=1,j=2$, odd $k$ and $c=-1$ this happens at the first input. In every other case the large space consists of constants. In particular at the second input this specific example has ordinary (H).
4. **Counting.** [The qualitative argument](input-counting.md) uses only this diagonal estimate and the uniformity of tags on rectangles. [Tag discrepancy](input-tag-discrepancy.md) additionally controls tests by three unary functions at fixed tag. Its weighted two-track trace uses noncommuting lifts of translations on one parameter line. The [sixth power](tagged-profiles.md) follows from the one-edge experiment by a four-cycle inequality and (3) there. [Quantitative counting](tagged-rate.md) proves the displayed rate using a bounded partition and comparison at each pivot value in mean. Intercalates force simultaneous negation, so only $O(n^2)$ descriptions are discarded.
5. **Over a base.** [Tagged products](tagged-products.md) preserves simultaneous thresholds for vanishing counts after taking a direct product with these tables. [Tagged profiles](tagged-profiles.md) describes the full numerical experiment, including the convention at a repeated base label. Both the base and the fibre may grow at arbitrary relative speeds.

## A test beyond these tables

[Invariant tags](invariant-tags.md) gives a sufficient criterion for a dense partial Latin table satisfying the three-unary discrepancy estimate (1) there. From $d$ bounded asymptotically orthonormal approximate cell invariants one can recover $d$ cut-uniform classes of positive mass. If the separately centred, separately symmetric rectangle operator has vanishing positive eigenvalue of index $1+3\binom{d+2}4$, all fixed positive-density marks force cubic counts on exactly seven vertices. There is also a fixed even trace criterion. The quantitative rate for twisted fields uses stronger inputs.

The remaining step for unrestricted BES would have to treat tables without the required discrepancy or with excess positive modes. In particular, proving a suitable extraction or structural result for a hypothetical dense system with **zero** witnesses would go beyond the statements here. Merely having subcubic counts does not entail the needed structure.

## Reproducible checks and review priorities

* [Input checks](code/check_codex_input_pivots.py) cover both cyclic orientations, the exceptional arithmetic, nonzero pairing values, signed phases and the commutator identity.
* [Profile checks](code/check_codex_tagged_profiles.py) cover all 65,536 binary models. Fresh crossed tags instead of a common tag raise the count on 4,484 and lower it on 57,726. [Invariant checks](code/check_codex_invariant_tags.py) cover orbit counts, partial matching identities and the covariance computation.
* The highest-value further checks are the two simultaneous differential relation spaces over the geometric word field, the common-base specialization in linear monodromy, and the degree-$p$ connectedness argument for weighted tag discrepancy. These are not verified by the finite computations.
