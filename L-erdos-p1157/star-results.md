# BES(7,4) after the subcubic constructions

Research guide to §§12.656–689. Local provisional hand proofs and finite checks, 2026-12-30. No claim of priority, independent verification or formal certification.

## 1. What changes in the general question

Let $N(F)$ count unordered sets of four **distinct** triples with union of size **at most seven**. A partial Latin table on three disjoint parts of size $n$ has density $|F|/n^2$. A linear triple system on one set of $v$ vertices has linear density $3|F|/\binom v2$. Throughout, $N$ counts unlabelled edge sets, allowing other edges on the same vertices.

The original target is that $N(F)=0$ forces $|F|=o(n^2)$, or $o(v^2)$ on a single set. This remains open here. The assertion that fixed positive density forces **cubic** counts fails for unrestricted Latin tables and linear triple systems. It fails even for two-colourings of full Latin tables, counting both colours together.

For any $w(n)\to\infty$ with $w(n)=o(\log n/\log\log n)$, the two extremal sizes under the count budgets are
$$
 \begin{array}{c|c|c}
  \text{model}&\text{budget}&\max |F|\\ \hline
  \text{partial Latin}& n^3e^{-w(n)}&(1/2+o(1))n^2\\
  \text{linear triples}&v^3 e^{-w(v)}&(1/18+o(1))v^2.
 \end{array}
$$
In the second line the limiting linear density is $1/3$. In both lines one can exclude every six-point witness. For Latin tables one can require completion at the same order. See [circle stars §§4–8](circle-stars.md). The upper limits also hold with just $o(n^3)$ or $o(v^3)$ counts by [half cap](half-cap.md), which records the overlap of the upper bounds with Wu–Peng. The construction provides the lower limits. For a different range, $w(n)=o((\log n)^{1/3})$, all surviving witnesses can instead be required to use exactly six vertices by [separated stars](separated-stars.md).

## 2. Shortest path to the counterexample

Read [three stars §§1–5](three-stars.md). The construction takes any full Latin base of order $m$. Use two binary incidence lists of length $m$ and one potential of length $m-1$ per vertex. The colour is the same sum of selected bits at each of the three incident pairs. At a fixed pivot the potential $p$ determines a list
$$
           S_p(i,k)=p_i+p_k+1_{\{i<k\}},\qquad k\ne i,
$$
where $p_m=0$. Each list can be arbitrary, so the three simultaneous equations give a unique Latin completion. Reversing $i,k$ changes the bit. Therefore the two crossed colours differ whenever the original matched cells project to distinct base cells. This works at all three pivots.

For the resulting full table of order $n=m2^{3m-1}$, the exact numbers **per colour** are
$$
              |F|=n^2/2,\qquad
              Q_X=Q_Y=Q_Z=n^3/(8m),\qquad
              N(F)=n^3/(32m)-n^2/8 .
$$
Here $Q$ uses ordered matched pairs, including repetitions, at the indicated pivot. The four-sets all lie in additive binary pieces and are Pasches on six vertices. Thus $N(F)/n^3\to0$, while $N(F)/n^2\to\infty$. Keeping one colour on $3n$ vertices gives the single-set example. [Three stars §7](three-stars.md) embeds the selected triples in full Steiner systems on an infinite sequence of orders, without claiming a two-colouring of all their blocks.

## 3. Quantitative variants

| Requirement in a full Latin table | Upper estimate for the total within the marks | Proof |
|---|---|---|
| Balanced two-colouring, every sufficiently large order | $n^3(\log n)^{-\kappa_*+o(1)}$, $\kappa_*=1/\log_2(4(\sqrt2-1))=1.372784\ldots$ | [Power stars](power-stars.md), [compressed stars §4](compressed-stars.md) |
| Balanced three-colouring, every sufficiently large order | $n^3\exp(-c\log n/\log\log n)$ | [Circle stars](circle-stars.md) |
| Two disjoint marks of any prescribed fixed density $\delta<1/2$ each, all witnesses on seven vertices | $n^3\exp(-c_\delta\log n/\log\log n)$ | [Circle stars §§2–6](circle-stars.md) |
| Two disjoint marks of density at least $1/2-\epsilon$ each, $\epsilon\sqrt{\log n/\log\log n}\to\infty$, all witnesses on seven vertices | $n^3(\log n)^{-\omega(1)}$ | [Circle deficit](circle-deficit.md) |
| Two disjoint marks of fixed density $\delta<1/2$ each, all witnesses on six vertices | $n^3\exp(-c_\delta(\log n)^{1/3})$ | [Separated stars](separated-stars.md) |

Balance at arbitrary orders means a size discrepancy at most one. Two disjoint marks need not cover the table. The construction for a full three-colouring uses different sections from the construction with two partial marks. The symbol $c_\delta$ can depend on the prescribed density and the construction. None of the exponents in the table is claimed optimal over arbitrary Latin tables.

## 4. Why these examples still contain many witnesses

At every fixed positive density inside each family above there is a lower bound of order $n^3/M$, where $M$ is the chosen number of outer rows. The implicit constant depends on the density. For marks attaining the corresponding upper order this pins down the minimum within that host family. The lower estimates use the abelian tetrahedron removal input of [abelian steps §1](abelian-steps.md).

* For the binary examples see [compressed stars §5](compressed-stars.md) and [separated stars](separated-stars.md). Each outer cell splits into a bounded number of additive pieces or is itself additive.
* In the cyclic examples the count is obtained on exactly seven vertices. [Slice transfer §§1–4](slice-transfer.md) identifies every internal table as a lift of $A^2$ with additive fibre label $u+v+\Omega(x_2+y_1)$. Fixing one of the two projected coordinates in both inputs, the shift is a function of one varying input only. This gives the full lower order even when the reading group grows. It also handles the near-half digit construction.

The transfer applies more generally to any bounded product of Latin factors with uniform positive-density cubic counts. It suffices that on varying one factor the internal tables become one fixed table after separate changes of row and column coordinates, and that uniform internal counts hold. Two different matched slices can use different changes. [Slice transfer §7](slice-transfer.md) allows a family of sections with controlled multiplicities instead. The examples only have the required structure **within** the outer cells. No such transfer across all the outer cells has been assumed.

## 5. Boundaries for future approaches

* [Shadow rigidity](shadow-rigidity.md) gives finite lower bounds on arbitrary tables. At one pivot a rank-$r$ Boolean full colouring over any field gives $Q_{\rm mono}\ge n^3/(8r+4)$. A rank-$r$ matrix supported in the occupied shadow of a single mark certifying $d$ entries gives $Q_F\ge d^2/(nr^2)$. With no distinct witnesses at that pivot one needs $d\le nr^2$. There are versions allowing errors.
* [Carry obstruction](carry-obstruction.md) gives a strict exponential gap above $8/5$ for the number of powers in the current binary cover. The method gives an upper base $4(\sqrt2-1)$. Arbitrary function spaces remain outside this lower bound.
* [Circle rank](circle-rank.md) controls cyclic prime-power readings under translation invariance. [Reflection encoding](reflection-encoding.md) and [character decoding](character-decoding.md) control the two-section sum model at and near half, independently of the specific sections. The spectral question (10) of character decoding is still open here. These are restrictions on proposed constructions.
* For the original route through the ten-letter trace, use [fixed exponents](fixed-exponents.md), [odd characteristic](single-fold.md), [characteristic two](single-fold-char2.md), [path differentials](path-differentials.md) and [one-part counting](one-part-counting.md). Uniform (H) is useful on specific hosts. A universal route through a uniform positive-density cubic consequence of (H) is incompatible with §2.

An unrestricted proof still needs to distinguish **zero** witnesses from the examples with many witnesses confined to progressively smaller parts. In particular no argument based solely on a limit with $N/n^3\to0$ can force the density to vanish.
