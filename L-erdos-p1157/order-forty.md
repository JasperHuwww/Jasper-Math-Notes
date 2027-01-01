# Two-list exclusion at order forty

[COMPUTER-ASSISTED, provisional] There is no partition of a sign board of order $40$ into odd matchings. This is a one-orientation test. It uses no classification of Hadamard matrices. The new arithmetic step is [cycle norms §2](cycle-norms.md).

## 1. Reduction

Assume a cover. Its sign board is Hadamard by summation of the odd comparison identities. For any two different lists let $L$ be their longest relative cycle length. By [relative order](relative-order.md) every occurring length divides $L$ with odd quotient. By [odd matching cycles §2](odd-matching-cycles.md) all lengths have even multiplicity and $L<10$, using $\arcsin x\ge x$ and $\pi<22/7$.

* If $L$ is odd, $3,9$ force divisibility of $40$ by three, and $7$ forces divisibility by seven. The only possible odd type is $5^8$.
* For $L=8$ the multiplicity five is impossible. For $L=4$ the type $4^{10}$ fails the Pfaffian norm test at seven.
* For $L=6$ at most one quarter of the letters are on twos by relative order (3). Thus there must be exactly six sixes and two twos.
* If only $L=2$ occurs over all pairs, normalize one matching to the identity. The others are involutions and commute since their pairwise quotients are involutions. The transitive action they generate has power-of-two orbit sizes, impossible at $40$.

It is enough to rule out the types $6^6 2^2$ and $5^8$ in a cover.

## 2. Certificate method

The [order checker](code/check_codex_forty.py) uses the explicit block matrices and the final forbidden-position test of [the order-28 checker](code/check_codex_relative28.py). See [relative lists §§2–3](relative-lists.md) for the derivation. After simultaneous conjugation by signed permutations the first two lists are the identity and the forward shifts of specified lengths. The diagonal block of size $l$ has diagonal one, upper entries $(-1)^{j-i-1}$, and opposite lower entries. An off-diagonal block between lengths $p,q$ has entries $h_{i+j}$ indexed from zero, where $h_{i+d}=(-1)^{d-1}h_i$ for $d=\min(p,q)$. The opposite block is minus the transpose.

The generating signs in each off-diagonal block of the first block row can be rotated with the indicated closing sign and globally negated, independently, by signed rotations and switches on the other cycles. Sort the resulting least representatives among cycles of the same size, with a possible fixed reordering described below. Keep the first block row when its initial physical row has the required scalar products with that block row. Add the remaining block rows successively. Blocks through the diagonal are forced. For every choice of the later blocks impose all scalar products of the initial physical row of this new block row with its own rows and the earlier block rows. The checker adds the contribution vectors using powers of $256$ with signed integer coefficients. Exact equality is equivalent to equality in every digit because the absolute difference in a digit is at most $80$, as can also be seen by reduction modulo $256$ and division successively. A lookup table for one half of the blocks tests against the other half without dropping repetitions.

Every surviving full board is checked directly for Hadamard orthogonality and both odd lists. For each unassigned position in turn, search for one more disjoint odd matching through it. Keep a possible row in a column only when its rectangle with each chosen position has negative sign product. This excludes every reused row. Branch on a column with fewest choices until either one list exists or all possibilities fail. A single position at which all fail excludes the board. The checker raises an exception if any board survives this test. Counts are of normalized search outputs with repetitions, without an isomorphism claim.

## 3. Five-cycles

There are four canonical first-row blocks in increasing lexicographic order, given by $-----, ----+, ---++, --+-+$. Of the $120$ sorted first rows only two pass. If any constant block exists, choose the first cycle incident to one. Otherwise exclude all constant blocks, also at later steps. In the first branch leave the constant block at index one following the diagonal. In the second move the last block (type three) to index one.

There is one extra normalization on block row one, with indices starting from zero. Permute the cycles of indices at least two with identical blocks in block row zero. Also rotate all cycles of index at least one together, compensating by the opposite rotation on cycle zero. This preserves the first block row and shifts the generating strings of every later off-diagonal block by twice the rotation. All five shifts are thus available. Choose the lexicographically least second row under these permutations and shifts. This uses only symmetries preserving the full extension problem.

| Sorted head indices | Second rows before normalization | States at depths 2 through 8 | Forbidden positions certified | Search nodes |
| --- | ---: | --- | ---: | ---: |
| 0 1 2 2 2 3 3 | 77,100 | 1328, 16260, 16775, 5000, 5000, 5000, 5000 | 5,000 | 1,621,481 |
| 1 1 1 1 2 2 3 | 33,780 | 156, 5424, 2084, 2060, 2060, 2060, 2060 | 2,060 | 681,974 |

## 4. Sixes and twos

Use block order $6,2,2,6,6,6,6,6$. Both first-row blocks above the two short cycles are forced after normalization. There are six least representatives for the remaining strips, in lexicographic order as in the checker. Of the $252$ sorted first rows eight pass. No second normalization is needed. The index in the first column selects an independent check. The default branch tests all eight, while the separate argument `five` selects §3.

| Index | States at depths 2 through 8 | Forbidden positions certified | Search nodes |
| --- | --- | ---: | ---: |
| 0 | 100, 384, 8640, 0, 0, 0, 0 | 0 | 0 |
| 1 | 176, 1392, 42912, 864, 864, 864, 864 | 864 | 292,128 |
| 2 | 164, 1368, 43776, 864, 864, 864, 864 | 864 | 297,086 |
| 3 | 176, 1392, 42912, 864, 864, 864, 864 | 864 | 291,204 |
| 4 | 100, 384, 17280, 0, 0, 0, 0 | 0 | 0 |
| 5 | 176, 1392, 47136, 3360, 2208, 2208, 2208 | 2,208 | 748,444 |
| 6 | 164, 1368, 47136, 2496, 1536, 1536, 1536 | 1,536 | 526,579 |
| 7 | 176, 1392, 47136, 3360, 2208, 2208, 2208 | 2,208 | 745,458 |

## 5. Scope

Across the two types the search checked $7,060+8,544=15,604$ normalized completions. All had a forbidden position. The final column search took $5,204,354$ nodes. Together with §1 this rules out a single odd cover at order $40$.

Combine [relative order §5](relative-order.md), [cycle norms §3](cycle-norms.md) at $44$, and the fact that a Hadamard order greater than two is divisible by four. Thus under the mean real sign rank cap $n/4$ on a **full Latin two-colouring**, the orders below $192$ admitting no monochromatic four-set on at most seven letters are exactly
$$
                              4,\ 8,\ 16,\ 32.
$$
Here we use the exact reduction in [quartet equality](quartet-equality.md) with quotient order $m=n/4$ and the examples in [real shadow inertia §6](real-shadow-inertia.md). The first remaining simultaneous order in this analysis is $m=48$. The single-direction question at $36$ is unchanged. The search is a local finite calculation with exact integers. Its correctness as a proof depends on the normalization, the enumeration and the cited earlier reductions. It supplies no unconditional order cutoff for general BES.
