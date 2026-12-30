# Simultaneous matching operators from finite containment bounds

[PROOF, provisional deduction from a literature input] The fixed-size containment theorem of Kopfová, Kwan, Montgomery and Petrova gives the array mixing hypothesis behind [ambient moments](ambient-moments.md) on uniform Latin squares, for every fixed shape in each orientation. The proof uses a comparison of **positive traces with the same pivot word**, allowing any coincidences. This bypasses classification of overlap patterns.

## 1. Fixed shapes

Use a law of full Latin squares on three labelled parts of size $n$. Fix $k\ge1$ and an integer $l>k$. Suppose for each $h\le 2kl$ and every fixed partial Latin table $B$ of $h$ distinct triples on those parts we have the uniform bound
$$
                \Pr(B\subseteq L)\le(1+\epsilon_n)n^{-h},
                      \qquad \epsilon_n=o(1).                     \tag{1}
$$
This holds for the uniform law by [Kopfová–Kwan–Montgomery–Petrova, *Asymptotic probabilities in random Latin squares*, Theorem 1.1, v2](https://arxiv.org/pdf/2611.24564v2#page=1). At fixed size there are only finitely many types under independent relabellings of the parts. We use the stated theorem without a rate and do not audit its proof here.

In any one orientation let $M_s$ be the matching at pivot $s$, and let $U_s$ push distinct ordered $a$-tuples on one side by $M_s$ and distinct ordered $b$-tuples on the other by $M_s^{-1}$, with $a+b=k$. The output parts are in corresponding order, and either tuple can be empty. Let
$$
            W=n^{-1}\textstyle\sum_s U_s,\qquad
            D=(n)_a(n)_b,\qquad J_{ij}=1/D .
$$
With the obvious separate constant spaces on input and output,
$$
  \mathbb E\sum_{j=2}^{D}\sigma_j(W)^{2l}
       \le \epsilon_n+O_{k,l}\big(n^{k-l}\log^l(2n)+n^{-2}\big).   \tag{2}
$$
In particular $\|W-J\|=o(1)$ with probability tending to one. The assertion holds simultaneously in all orientations for any fixed finite list of shapes by union bound. The shape $(2,2)$ needs only $h\le40$ with $l=5$.

**Independent comparison.** Let $V$ be the same average formed using $n$ independent uniform permutations in place of the matching list. The one-term mean $B$ is within $O_k(1/n)$ of $J$ in operator norm. For each fixed input the chance of any forward point mapping to a prescribed backward point is at most $ab/n$. Outside these coincidences a given output has probability $1/(n)_k$ if compatible, and all incompatible outputs under $J$ have total mass $O_k(1/n)$ by the same union bound. More explicitly the conflict-free outputs avoid both the prescribed forward inputs in their backward list and the prescribed backward inputs in their forward list. The estimate holds in reverse too, giving the norm assertion. By the dilation estimate [Latin menus (3)](latin-menus.md) applied to the independent summands,
$$
               \Pr\{\|V-B\|>t\}\le 2D\exp(-nt^2/8).
$$
Take $t=C_{k,l}\sqrt{\log(2n)/n}$ large enough that the exceptional probability times $D$ is at most $n^{-2}$. The other singular values are at most $\|V-J\|$, and at most one even on exceptions. Thus
$$
          \mathbb E\operatorname{tr}(V^*V)^l
             \le 1+O_{k,l}(n^{k-l}\log^l(2n)+n^{-2}).
$$
Here and below the trace is applied **after** the matrix power.

**Positive comparison.** Expand $\operatorname{tr}((W^*W)^l)$ with all $2l$ pivot choices and the closed chain of input and output tuples exposed. For each step put down its $k$ required triples, reversing directions appropriately at adjoint steps. Every resulting term is an indicator times $n^{-2l}$. If the set of distinct triples is not Latin the true term vanishes. Otherwise let $h_s$ count its distinct triples of pivot $s$. In the independent experiment the *same term* is present with probability
$$
                   \prod_s(n)_{h_s}^{-1}\ge n^{-\sum_s h_s}.
$$
By (1) the true expectation is at most $1+\epsilon_n$ times that one. No distinctness between different steps or between different pivots has been assumed. Summing and subtracting the constant singular contribution one proves (2). The possible extra non-Latin terms in the comparison are harmless.

## 2. Consequences of the upper bound

On uniform random full Latin squares the simultaneous transport in [Theorem Q](theorem-Q.md) thus has a vanishing centred norm on the distinct rectangle sector in all three orientations with high probability. The repeated-side sector has mass $O(1/n)$ when tested against bounded functions. In particular (H) holds, and (C) of [one-part counting](one-part-counting.md) gives cubic supersaturation on all positive-density subsets. This answers the specific walk question left in [attack log §12.74](attack-log.md) using the newer small-pattern input. The positive-density containment conclusion itself was already obtainable by other routes.

For clarity, with $f$ any real unit-bounded cell function and $\|f\|_\square^4$ the full normalized box fourth power, the simultaneous walk gives
$$
        \|W_{\rm full}\Box f\|_2^2\le
                        \|f\|_\square^8+o(1).                      \tag{3}
$$
The mean of $\Box f$ changes by $O(1/n)$ on restriction, and the centred distinct-sector term is bounded by the squared centred operator norm. The same proof works with complex conjugations. The normalized matched form with arbitrary bounded other slots and $f$ at a cross is at most $\|f\|_\square+o(1)$ in absolute value by the Cauchy argument of [mixed lifts §2](mixed-lifts.md). All these assertions hold uniformly for tests chosen after seeing the table.

Also the vertex discrepancy
$$
      \sup_{|u|,|v|,|w|\le1}
      \left|\mathbb E_{s,x}u(x)v(M_s x)w(s)
                       -(\mathbb E u)(\mathbb E v)(\mathbb E w)\right|
                           =o(1)                                 \tag{4}
$$
follows just from the shape $(2,0)$. Centre $u,v$ and square the matching averages before applying Cauchy to $w$. The second moment is the two-tuple pairing on $u\otimes u,v\otimes v$, with a repeated-coordinate cost $O(1/n)$ and means $O(1/n)$ on distinct pairs. Real tests suffice. Finally the fraction of intercalate descriptions is $o(1)$ by the shape $(1,1)$ as in [Latin menus §7](latin-menus.md). Thus the counts can require exactly seven points. The resulting stronger statement about joint colour frequencies is in [independent profiles](independent-profiles.md).

## 3. Deletion or change of a sparse set of cells

For a partial table let a tuple move be zero if any required triple is missing. In the case $B\subseteq L$ of two nested partial tables with $|L\setminus B|=\beta n^2$, the corresponding operators satisfy
$$
                  \|W_L-W_B\|\le k\sqrt{\beta}.                   \tag{5}
$$
This has no degree or regularity condition on the deletion. Split the difference by the first of the $k$ required edges that is absent from $B$. For that coordinate partition the input by its value $x$ and the output by its transported value $y$. For each $(x,y)$ there is at most one possible pivot by Latin uniqueness. The block is a partial permutation times $1/n$, and it vanishes unless the corresponding triple was deleted. Its operator norm is thus bounded by an entry of a scalar matrix of Frobenius norm $\sqrt\beta$. Cauchy applied to the vector of block norms proves the bound for this coordinate. The proof also covers inverse coordinates. For nonnested tables compare each with their intersection. In particular no exceptional vertices are needed to allow $o(n^2)$ adaptive changes.

The trace comparison in §1 also applies if (1) is only known for a random partial subtable $B$ of $L$, of size $(1-o(1))n^2$ in probability. Its expected trace has the very same upper bound because all step indicators still require the same triples. The constant-to-constant pairing of $W_B$ is at least $1-k\beta$ by the union bound, so the top singular value tends to one in probability. Removing it from the trace gives $\sigma_2(W_B)=o(1)$ in probability. By (5) this passes to $L$, which preserves constants. This argument proves qualitative mixing even if (1) need only hold after throwing away outcomes of probability $o(1)$, by using the empty subtable on those outcomes.

## 4. All orientations for sequential sampling

The proof in [Latin menus §§1–4](latin-menus.md) gives the best rate there on its generating orientation. The following self-contained extension to the other orientations, at a weaker rate, uses (1) on almost the whole sampled table. Use precisely that process and stop at $d_0=\lceil n^{1/3}\rceil$. Keep the assigned matchings of degrees $d>d_0$ up to the first failure of $\|M_d-J\|\le1/2$. Discard the remainder. By (4) there this keeps $(1-o(1))n^2$ cells with high probability.

For a prescribed list of $h$ distinct triples with all their assigned times in the kept range, call a requested edge pending until its matching is chosen. If any target time is below the kept range then the containment event is empty. Follow the event that the assigned edges so far have been correctly placed and that **no pending edge has been used early**. Before any requested time, all the endpoints and times of pending edges are deterministic. At a step of degree $d$ with $u\le h$ pending edges and none due this step, conditional on the past, the probability of avoiding all of them is at most
$$
         1-u/d+O_h(\log^2(2n)/d^2)
          \le (1-1/d)^u(1+O_h(\log^2(2n)/d^2)).
$$
Indeed use the one-edge lower bound and the two-edge upper bound of [Latin menus (2)](latin-menus.md). Pairs that conflict cannot be chosen together. At a step with $j>0$ edges due now, require them and ignore avoidance for those still pending, giving the upper bound
$$
       d^{-j}(1-1/d)^{u-j}(1+O_h(\log^2(2n)/d)).
$$
Here $u$ includes those due, and the extra factors are absorbed since $u\le h$. Stopping before any scheduled inclusion makes success impossible and preserves these upper bounds. After the last requested step no restrictions are needed.

Multiply the bounds. There are at most $h$ requested steps. For each requested edge at degree $d$ the principal factors telescope to
$$
                     d^{-1}\prod_{p=d+1}^n(1-1/p)=1/n .
$$
Thus the partial table satisfies (1) with $\epsilon_n=O_h(\log^2(2n)/d_0)$. Section 3 now gives simultaneous mixing on all fixed shapes in **all three orientations**, regardless of how the last $d_0$ matchings are chosen. Consequently the three-orientation [profile theorem](independent-profiles.md) applies here without the external small-pattern theorem. Also the expected number of intercalates entirely in the kept table is $O(n^2)$ directly from (1).
