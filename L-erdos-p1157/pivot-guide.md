# Fixed-length results at the actual entries

[GUIDE, provisional local hand proofs] See attack log §§12.1161–1169.
All orders below are $n$, with padding if needed. Use binary iterated
logarithms stopped at one. With $X$ chosen as the comparison axis,
write $A=n\mathbb E_D\lambda_D\lambda_D^\top$, where $\lambda_D(s)$
is the number of rectangles on the other two parts reading the
three-letter key $D$ and fourth output $s$, divided by $n$.
Put $K=\operatorname{tr}A$ and $r=\operatorname{tr}A^2$.
The number $n^4K$ is the ordinary ordered octahedron count.
It includes repetitions. $K$ is the same on all axes, $r$ need
not be. At pivot $Z$ let $Q_Z$ count ordered actual arm pairs for
which both crosses are occupied, including repeats.

## 1. Which statements need which hypotheses?

| Input | Consequence |
|---|---|
| One prescribed $Q_Z$ | [Pivot loads](pivot-loads.md) controls every conditional excess above half on the $XY$ projection. [Fractional pivots](fractional-pivots.md) permits general hidden labels with two endpoint caps. |
| Trace norm on the actual pivot lists and bounded total load at the tested cross | [Trace tests](matching-trace-tests.md) gives a sign estimate with the density deficit. A reverse load may need its own proof. |
| $\log^*(n^3/Q_Z)-\log^*\max(2,\operatorname{tr}A^j)\to\infty$ | [Replacements](fixed-length-replacements.md) gives an injection from almost all entries to holes in their original columns. The assigned row carries the old symbol, at comparison cost $8j$. The fixed-colour version uses the maximum marked trace and shares the same pool of ambient holes. |
| Same gap and density tending to half | [Matching answers](matching-answers.md) gives $\gg n^3/\operatorname{tr}A^{2j}$ originally missing three-owner targets. |
| Gap with $Q_Z+Q_Y$ and density tending to half | [Fixed-length owners](fixed-length-owners.md) gives a single law with all three owner marginals and two tip hole marginals close to uniform. The additional simultaneous rounding uses a separate local lemma. |
| Fixed positive density, $\log^* n-\log^*\max(2,\operatorname{tr}A^j)\to\infty$ | [Fixed-length density](fixed-length-density.md) gives at least $n^{3-o(1)}$ originally missing three-owner targets at cost at most $8j+1$, independent of the actual four-set count. |
| Fixed positive density, $\log(2+K)=o(\log^* n)$ | [Seven-slot transfer](seven-slot-transfer.md) lowers the cost to seven. Its first two sections give a separate test via the actual cut errors. |

In this table $j=1$ or $2$. The height conditions are very strong.
For example $K=o(n)$ alone gives none of the displayed gaps in
general by numerical comparison. In the last two rows one small
deletion can impose the exact integral and word minima for each
applicable length on separate target families. In the original
table only the upper bounds are asserted.

## 2. What would close a four-entry test?

A missing meeting triple $syz$ with owners $xyz,spz,syu$ already
has three actual edges. Occupancy of any of $xp,xu,pu$ yields a
fourth distinct edge on at most seven vertices. The tests producing
such triples do not force that occupancy. In particular balancing
two of the hole projections leaves a question about the remaining
pair. The forward trace test cannot simply be transposed, as
[the doubling example](matching-trace-tests.md) shows. A test of
a fourth entry must retain the two *specific* letters of a tip pair.
The unrestricted BES assertion remains open in these notes.

## 3. Checks

The independent finite computations in
[loads](code/check_codex_pivot_loads.py),
[answers](code/check_codex_matching_answers.py),
[path tests and Hall cuts](code/check_codex_seven_transfer.py)
and [incidence minima](code/check_codex_fixed_lengths.py)
exercise the displayed identities and finite inequalities. None is
a formal verification of a limiting argument or an independent
external review.
