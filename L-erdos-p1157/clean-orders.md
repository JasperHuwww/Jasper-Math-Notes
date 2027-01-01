# Exact exclusion at twelve and nonempty positive graphs at eight

[COMPUTER-ASSISTED, provisional] The hypotheses refer to a full Latin table with one common sign per entry, as in [matching defects](matching-defects.md). They differ from [independent odd lists](finite-odd-lists.md), where the boards need not give the same sign on an actual entry.

## 1. Statement

At orders below sixteen, a two-colouring with $B=Q=0$ exists exactly at
$$
                              1,2,4,8.
$$
Equivalently, on each actual matching in any orientation, when two distinct matched signs agree, the crosses have opposite signs. On a two-colouring with **no** monochromatic four-set on at most seven letters, $B=0$ is equivalent to at least two of the three ordinary sign matrices being Hadamard. Indeed $Q=0$ in this situation. Two Hadamard boards force $s_X=s_Y=s_Z=1$ by testing the constant vectors, and hence $B=0$ by [three Gram matrices (1)](three-gram.md). Conversely the joint zero makes all three Hadamard. In particular at twelve **any colouring with two Hadamard sign boards has a monochromatic four-set on at most seven letters**. The unrestricted two-colouring at twelve is not decided by this argument.

For the positive orders take the binary addition table with the actual entry at $(i,j)$ given the sign of the $(i,j)$ position of [the four small arrays](real-shadow-inertia.md#6-simultaneous-sharp-examples). Every comparison is on an intercalate of product $-1$. The divisibility condition in matching defects §4 leaves only twelve to exclude.

If at twelve every graph $E$ in [matching defects §2](matching-defects.md) is empty, the sign product is negative on every distinct matched rectangle on every board. This is impossible by [odd matching cycles §§2–3](odd-matching-cycles.md). In brief each relative cycle must be even, of length below six. Lengths two and four cannot mix and length four alone would have odd multiplicity. Relative involutions alone would give an elementary abelian two-group acting regularly at order twelve. We can therefore choose an orientation and a first matching with $E\ne0$.

## 2. A finite list for one distinguished matching

The [integer enumerator](code/check_codex_clean_twelve.cpp) uses row zero of the distinguished matching, and puts its mate at column zero. Temporarily dephase the board to have positive first row and first column. This retains $E$ up to conjugation by row signs, preserving the existence of a sign vector in its kernel. It need not preserve colours. The normalized board can always be taken to be the one with negative bit masks, in row order,
$$
 (0,126,910,3222,3370,1874,2786,3660,2868,1508,1720,2520).
$$
Indeed the two further selected rows have six negative entries and three common negative entries, so their masks can be $126,910$ with the first column fixed. Enumerate the remaining weight-six masks of bit zero clear and mutual distances six as unordered sets. There are 72 completions, covered by permuting columns in the four classes of sizes $3,3,3,2$ outside column zero and permuting the other rows. This step uses no classification of Hadamard matrices.

On this $H$, try every permutation $p$ with $p(0)=0$. Write $E^p$ for its defect matrix on $H$. Its neighbours of zero are precisely the other rows with $H_{i,p(i)}=+1$. Require
* bipartite support, hence no adjacency within this neighbourhood,
* degrees even and at most six by (2)–(3) of matching defects on the actual board,
* $E^p r=0$ for some sign vector $r$ with $r_0=1$.

The $11!$ permutations give 11,364 after the support tests. The kernel test gives the following numbers by **unordered** edge count.

| edges | 0 | 10 | 12 | 24 |
| --- | ---: | ---: | ---: | ---: |
| permutations | 12 | 792 | 3960 | 660 |

For the first matching keep the nonempty cases. Use row and column permutations $r',c'$ fixing zero and preserving $H_{r'(x),c'(y)}=H_{xy}$. The checker obtains 660 such pairs. Retaining the lexicographically first image of $p$ gives nine representatives. Missing a symmetry would only increase this list. For use on later matchings it also checks one isomorphism for each $j$ with $r'(0)=0,c'(0)=j$ and
$$
            H_{r'(x),c'(y)} H_{r'(x),j}=H_{xy}.
$$
Thus the 5,424 permutations including empty supports give a full necessary list for **each** first-column choice on the normalized board by relabelling and row switching.

## 3. Restoring the common signs

For the initial matching $p$ take every kernel sign $r$ as above. Independently take every proper sign colouring $a$ of its support with $a_0=1$. The actual board is now fixed:
$$
          F_{ij}=r_i c_j H_{ij},
           \qquad c_{p(i)}=r_i a_i H_{i,p(i)} .
$$
Indeed there is no restriction from taking $r_0=1$ as both switching vectors may be negated together. Taking $a_0=1$ uses global negation of the colouring. The two choices give 2,664 trials in total.

For any prospective symbol $s$ with permutation $P_s$ define $a_s(i)=F_{i,P_s(i)}$, $b_s(y)=a_s(P_s^{-1}y)$. Test its own matched comparison and (2) of matching defects. Two symbols $s,t$ must have disjoint permutations, orthogonal $a$ columns and orthogonal $b$ columns. They must also satisfy
$$
\begin{aligned}
 a_s(i)=a_t(i)&\ \Longrightarrow\ b_t(P_s i)\ne b_s(P_t i),\\
 b_s(y)=b_t(y)&\ \Longrightarrow\ a_t(P_s^{-1}y)\ne a_s(P_t^{-1}y).
\end{aligned}
$$
These are precisely the two other pivot tests. Only eight trials have at least one individually compatible continuation for every choice $P_t(0)=j\ne0$. All eight fail to select a pairwise compatible set by branching first at the shortest remaining list. This proves §1 subject to the enumerator.

[Second implementation](code/check_codex_clean_switches.py) shares the nine first permutations and the normalized matrix. It independently restores the switches, puts the first matching on the diagonal, and builds new permutations one position at a time on the actual board. It uses no candidate list or isomorphisms for the later permutations. At two new cells $(i,j),(t,u)$ with $u=i$ it can check both the comparison at row $i$ and the comparison at column $i$ involving the first symbol. It uses the two product equations of [three Gram matrices §2](three-gram.md) on completion. The same 2,664 trials again give eight with all columns individually possible, and zero covers. This second check does not independently certify the orbit reduction at twelve.

## 4. The distinction at eight

At eight the nonempty case really occurs. Here is one explicit witness. Row signs are read horizontally from the first array and the second array gives the row-to-column permutations, one per symbol, in zero-based notation.

~~~text
+-+++---    01234567
+++---+-    16572430
+--+-++-    25407613
++--++--    37620145
+-+--+-+    42013756
++++++++    53761024
+---+-++    60145372
++-+---+    74356201
~~~

By [matching defects §5](matching-defects.md), any nonempty graph there is a six-cycle with two isolated letters. The Python checker also covers all such examples up to the following reductions. Put an isolated letter of a nonempty first graph and its matched column first. The dephased board with the two following rows fixed as for the binary Walsh matrix has two unordered completions, both equivalent by permuting columns within the prescribed classes. Of the permutations with first position fixed and isolated, the six-cycle condition leaves one orbit under 168 checked automorphisms fixing the first row and column. The 32 restored switch choices give eight with all columns individually possible, and sixteen covers. Each cover was rechecked directly at every actual pivot. These are counts in the search, not counts of isomorphism classes.

On a part record $(|d|,\#\text{ unordered positive rectangles})$ for each of its eight letters. The only two part profiles in these covers are
$$
       U=((8,0),(0,6)^7),\qquad V=((6,0),(2,6)^7),
$$
where powers denote repetition. Up to part permutation the profile triples are $U,U,V$ and $V,V,V$. Thus in the nonempty branch exactly seven letters in each part have the six-cycle. The examples, and the exclusion at twelve, concern the joint zero. They give no asymptotic exclusion at positive density in arbitrary partial Latin tables.
