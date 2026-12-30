# Finite free word tests for one matching

[NEGATIVE for an inference, DATA] A possible route to a universal one-pivot theorem would be to use Ramsey extraction directly on free words. The following limits concern this approach only. The group square law includes all repetitions.

## 1. Conditional flips

If the monochromatic probability $p$ tends to zero, the probability of equal colours on each diagonal of one square also tends to zero by [group crossing §7](group-crossing.md). Thus on any fixed finite family of word squares with uniform step marginals and independent uniform starting points for each square,
$$
             f_{00}\ne f_{11}\quad\text{or}\quad f_{01}\ne f_{10}
                                                                    \tag{1}
$$
simultaneously with probability tending to one. Each violation costs at most $2p$ in probability. No independence between the squares is required. With fixed independent uniform global left translations for the two coordinates, arbitrary words in independent uniform inputs determine admissible starts. A reduced nonempty step word containing a generator exactly once, with either sign, is uniform.

By the finite Ramsey theorem one can pass to any fixed number of generators on which all bounded-length readings depend only on the joint order type of the two words, including signs, repetitions and positions. In detail, begin with a fixed sufficiently large number and impose all finitely many clauses above. For each size of support, colour the subsets by the finite vector of all such readings on that support in increasing order. Successive Ramsey restrictions give the claim.

## 2. A limitation of forcing individual edges by equal types

Consider formal vertices $(a,b)$ of a pair of free groups on the same ordered alphabet. For a nontrivial reduced step $g$ draw an edge to $(a g,b g^{-1})$ when the two matched cells $(a,b g^{-1})$ and $(a g,b)$ have identical joint order type. Such an edge forces a sign reversal on its two vertices by (1).

This graph has no odd closed walk, even after identifying vertices of the same joint order type. Write $a'=a g$ and $b'=b g^{-1}$. The length of $a'$ is that of $a$, and the length of $b'$ is that of $b$. The reduced equality $a^{-1}a'=b'^{-1}b$ shows, after deleting the longest common prefixes separately, that the two remaining suffix lengths are the same $k>0$ on both axes. The two suffixes have been exchanged between the axes. Their first letters differ because the reduced step has length $2k$. Order the signed alphabet by the signed integer indices. The trichotomy of each pair of letters at the same distance from the right is preserved by every order-type identification. A swap of distinct letters reverses that trichotomy. On a closed walk take the largest such $k$. At that position from the right only swaps of length $k$ change the letter pair, and they must occur evenly often. More generally proceed downwards. At a length $l$ which occurs, the pair of letters there is distinct throughout, since the trichotomy can only be preserved or reversed. Every swap of length at least $l$ changes it. Those longer than $l$ already occur evenly often. Thus every length occurs evenly often, proving the claim. In particular a seven-step identity such as [odd group words (2)](../odd-group-words.md) cannot be activated in this manner throughout.

This does not exclude using the clauses jointly or using probabilistic information on the readings. It places no restriction on actual hosts.

## 3. Finite clause data

[Checker](check_word_pivot.py) uses the local CaDiCaL binary supplied with Lean. It checks every returned assignment against every clause and directly against (1). Words are reduced and have length at most $L$ on $n$ ordered letters. Use all equal right increments with at least one singleton generator in the reduced step. For ordinary order types the signed cases $(L,n)=(2,5),(3,2)$ were satisfiable, with 1380 and 4264 retained square tests. Larger exploratory runs hitting the ten-second solver limit were inconclusive.

A stronger finite test allows each type to depend also on an arbitrary tournament on its support, imposing its forward edge bit as the sign at $(i,j)$ for $i<j$. All restrictions use the same tournament on a given square. We checked respectively 6152, 11747, 1978, 8492, 30728 and 50396 squares on the six instances $(2,3,\pm),(3,3,+),(2,4,+),(3,2,\pm),(2,4,\pm),(3,3,\pm)$, the last with distinct absolute letters in each individual word. Each had a satisfying assignment. The enriched calculation is a finite consistency check only. No tournament Ramsey transfer is used as a theorem here. None of these assignments is claimed to arise from a group table.
