# Missing triples in the physical table

Research guide to [the attack log](attack-log.md) §§12.970–980. Provisional local arguments and finite checks, 2027-01-01. Earlier stages are summarized in [fixed exponents at three pivots](twisted-all-pivots.md) and [short proofs](short-proof-guide.md). **General BES(7,4) remains open in these notes.**

## 1. What is being tested

Use a partial Latin table $T\subset X\times Y\times Z$ with all sizes at most $n$. An occupied pair has one actual owner, its unique entry in $T$. A missing triple $q=(x,y,z)$ with all three pairs occupied has three distinct owners
$$
                        (x,y,w),\quad (x,p,z),\quad (r,y,z).
$$
They form a loose triangle. Its tips are $r,p,w$. An entry on **any** of $(r,p),(r,w),(p,w)$ completes a four-set on at most seven physical vertices. This is the remaining BES test. In particular three pair owners of the target alone do not suffice.

Attach a word $xyz$ to each entry, with letters on disjoint parts. Compare the minimum numbers of conjugated words in a group proof and signed incidence columns in an integral proof. Inverses are allowed. The universal minima at a missing triple are seven and five respectively, witnessed by deleting one slot in a cube and in $K_{3,3}$. Slots are graph vertices, and the three physical names are incident graph edges with the corresponding colours. The missing slot leaves three specified roots. For the figures in this guide see [missing triples §§1–3](missing-triples.md).

## 2. Results inside the original table

Write $\mathcal N$ for the ordinary cube count, equivalently pairs of ordered rectangles with the same four outputs in corresponding positions, including repetitions. Set $K=\mathcal N/n^4$. At fixed positive density assume $K=o(n)$. For putative dense free tables this last condition follows subject to [ordinary scarcity §1](ordinary-scarcity.md), including its cited inverse and local group inputs. All the implications in this section use the condition explicitly.

* [Five and seven §§1–5](five-seven.md). There is a common deletion of at most $\epsilon n^2$ entries after which $\Omega(n/K)$ vertex-disjoint missing triples have both minimum costs seven, with $\Omega(n^2)$ injective proofs each. For one prescribed pair axis their actual owners survive. This applies at arbitrary fixed positive density. It is an upper budget for a chosen deletion. It gives no claim that every target originally had cost five.
* [Three owners](seven-names.md). If $\Omega(n^4)$ different rectangle output words occur, we can take $\Omega(n)$ vertex-disjoint loose triangles, retaining all three owners, with maximum degree loss at most $\epsilon n$. More generally a clipped box mass criterion in §6 works. It uses tetrahedron removal as in [five crosses §5](five-crosses.md). On a group of exact names of order $m$ with fibres of size $O(n/m)$ and $K=O(m)$, we get $\Omega(n/k)$ such triangles with $\Omega(m n^2)$ proofs each and $\Omega(n)$ internally disjoint proofs per target. Here $k$ counts the conjugacy classes. The maximum-degree version has an extra size hypothesis in the group case.
* [Two owners](seven-angles.md). If all three pair shadows converge in cut norm to a fixed density $\delta>1/3$, at least $(3\delta-1)/2-o(1)$ of the seven-slot mass has at least two owners. The bound is $1/4-o(1)$ at half. The reverse of a two-owner target either gives a loose triangle at cost at most nine or leaves an angle with both crossed pairs absent. Under the count hypothesis there are $\Omega(n^3/K)$ distinct objects of one of these two kinds. A common deletion can enforce minimum costs at least seven across a disjoint list as in §3 there. The ten-entry example of §5 attains nine.

The self-conflict estimate is a key point. To raise the integral minimum, remove all possible first centres of a punctured $K_{3,3}$ at a target. These avoid the three roots and even the tips of the existing owners. Summed over the separate deletion experiments at the different targets, at most
$$
                         (3\sqrt{K/n}+(K/n)^{1/4})n^5
$$
seven-slot diagrams are lost. At the slot antipodal to the missing one the proof uses a doubled six-cycle with three fixed contractions. Only after this step are distinct targets sampled. A separate dyadic alteration handles the maximum lost degree.

## 3. What can be imposed by enlarging the table

[Flexible layers](flexible-layers.md) permits paths of three entries between different-part prescribed roots. The step variants use a progression-free set modulo nine, with a different digit for separation of pairs. For any partial Latin input of linear minimum degree, a bounded-factor substitution multiplies every actual four-set count on at most seven points by one fixed integer. On this enlarged table [missing triples](missing-triples.md) gives simultaneously the universal minima $(7,5)$ at every missing triple and $(8,6)$ at every distinct same-part pair, in group and integral order. The two missing-triple lists are also available through every actual entry when that entry itself is removed.

In the enlarged table one can select a linear family of actual disjoint loose triangles and change the integral minimum from five to seven at their meeting triples by one small deletion. With $K=o(n)$ the maximum lost degree can be arbitrarily small as a fraction of $n$, preserving every same-part minimum and the group cost at every missing triple. The unconditional triangle-free examples of near-quadratic size apply to the universal length construction, with subpower losses. They have vanishing density and have no loose triangles to select.

## 4. Checks and limits

* [Five and seven checker](code/check_codex_five_seven.py) tests 1,458 routed digit differences and 2,876 nonempty sets of internal variables. It also checks the moment estimates on 83 tables, including the two states of a 15-entry free example. It counts 180,255 seven-slot assignments with repetitions, 8,379 same-target slot conflicts and 5,916 turns. Two further checks cover the sharp nine-slot examples.
* [Group and box checker](code/check_codex_seven_names.py) tests 55,185 ordered centre pairs and the same number of page words, including 33,528 failures of the reversed product. In 1,026 boxes on small lifts the four-face calculation retains 42,515 pages and restores 396,290 choices.

These checks do not certify the probabilistic or asymptotic arguments. No Lean certificate or publication claim is made. For review start with [five and seven (4)–(5)](five-seven.md), the multiplicity restoration in [seven names §2](seven-names.md), and the tip test of [seven angles §3](seven-angles.md). The three-face tests involving the new matching parameter can enforce each owner separately. A test on a pair of the resulting tips generally sees all four face variables. Extending the same projection argument by simply calling that test another face would be invalid.
