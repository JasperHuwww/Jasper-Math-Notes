# Observing the full four-block profile in a sparse sample

[PROOF, provisional hand proof for independent audit] There are two different sampling questions. Here one wants to infer the full attainable set of statistics of an unknown fixed host, using just the observed blocks. We restrict the allowable rules on the sample to the universal list in [universal colours](universal-colours.md). If instead **all** colourings of the sample must give the same profile set, the scale is larger, as shown in [thinned profiles](thinned-profiles.md).

## 1. Statement

Let $T$ be any linear triple system on $n$ vertices or a partial Latin table of order $n$. Let $P$ retain each of its blocks independently with probability $p$. Use any fixed palette. For every fixed accuracy $\epsilon>0$ there is a deterministic list of colourings on the ambient triples with log size $O_{q,\epsilon}(n\log^2(2n))$, such that the following holds for
$$
                   p\ge C_{q,\epsilon}\sqrt{\log(2n)/n}.           \tag{1}
$$
From the observed blocks alone, compute the profile of every rule on the list, counting blocks in units of $pn^2$ and four-block descriptions in units of $p^4n^3$. Include all the ordered or labelled injection types of [universal colours §1](universal-colours.md). Then with probability $1-o(1)$ these profiles are within Hausdorff distance $\epsilon$ in maximum norm of **all** the attainable profiles in the original host, with its original normalizations. One can include all the linear vertex sign tests of each colour, even though their number grows. The error probability is uniform in the fixed host. There is no assumption that one random outcome works at once for every possible hidden host. Computation time and the cost of constructing the list are not bounded.

Consequently, if $p\sqrt{n/\log(2n)}\to\infty$ the error can tend to zero. The same holds for any chosen pattern sublist, for example just one Latin orientation. For a finite accuracy we can also use only $O_{q,\epsilon}(n\log^2(2n))$ random ordered host queries in place of a block sample, provided the host supports uniform independent queries to the underlying parameters of each type, allowing a null outcome. For example in a partial Latin table ask for a pivot and two rows uniformly, reconstruct the matched arms and two actual crosses, and return null unless all required slots and the prescribed span are present. This last assertion follows directly by bounded sum concentration on each list member and a union bound, using independent uniform pair queries for linear statistics.

## 2. Two-block codegrees

The family of four-block descriptions in either problem has $O(n^3)$ members, maximum one-block degree $O(n)$ and maximum two-block degree $O(1)$, counting all labelled multiplicities. Indeed for the matched diagram two arms determine the two missing cells by pairs. Two crosses determine both arms by pairs. An arm and a cross supply the pivot and one endpoint of the second arm, which forces that arm, and hence the other cross. For a sail, the base and any spoke determine all other spokes, while two spokes determine the base through its two incidences and then determine the remaining spoke. All placements of a given pair in the two roles cost a bounded factor. The one-block estimates follow by the same reasoning with one free vertex, or by the coefficient formulas of [universal colours §§2–3](universal-colours.md).

## 3. A one-sided exponential estimate

Let $X$ count retained descriptions on any deterministic sublist of those in §2. Write $Y_i$ for the indicator at description $i$, and put $j\sim i$ for sharing a block, including $i$ itself. Then
$$
 \Pr(X\le\mathbb EX-a)\le \exp\{-a^2/(2\Delta)\},\qquad
                   \Delta=\sum_i\sum_{j\sim i}\mathbb E Y_iY_j.    \tag{2}
$$
Here $a>0$, with empty lists trivial. To verify (2), put $Z_i=\sum_{j\not\sim i}Y_j$. For $\lambda\ge0$ use
$$
 \mathbb E Y_i e^{-\lambda X}
   \ge \big(\mathbb E Y_i-\lambda\sum_{j\sim i}\mathbb E Y_iY_j\big)
                                                \mathbb E e^{-\lambda Z_i}.
$$
Indeed expand $e^{-\lambda(X-Z_i)}\ge1-\lambda(X-Z_i)$, use independence at the first term, and use nonpositive covariance between each increasing $Y_iY_j$ and decreasing $e^{-\lambda Z_i}$. This covariance assertion follows by conditioning one independent bit at a time, using the two-point inequality for the conditional means. We may replace $Z_i$ on the right by $X$ when the coefficient is nonnegative, and if negative the resulting inequality holds by nonnegativity of the left side. Sum in $i$, divide by $\mathbb E e^{-\lambda X}$ and integrate the log derivative. This gives
$\mathbb E e^{-\lambda X}\le\exp(-\lambda\mathbb EX+\lambda^2\Delta/2)$, proving (2).

The codegrees give
$$
                  \Delta=O(n^3p^4+n^4p^7).                        \tag{3}
$$
For each first description only $O(1)$ second descriptions share two or more blocks, and $O(n)$ share just one. Thus for any fixed gap $a=\eta p^4 n^3$ the exponent in (2) has magnitude at least $c_\eta\min(p^4n^3,pn^2)$. The variance is at most (3) by independence at disjoint **block** sets.

## 4. Estimating all rules

For each incidence type estimate its **total** by Chebyshev and (3), a bounded number of tests. For each fixed rule and colour word apply (2) to that sublist and to the complement within the same type. The total estimate converts the second one-sided bound into the required upper bound, avoiding an exponential upper tail assumption. The analogous assertions for ordinary block tests follow by the scalar exponential moment bound. For products of vertex signs, split into positive and negative lists, or their finitely many ordered contributions in an unordered triple. In all cases a failure of a fixed accuracy other than the common total estimate has probability at most
$$
              2\exp(-c_{\epsilon,q}\min(p^4n^3,pn^2))
$$
up to a fixed factor. For example for the linear terms, centre each inclusion indicator times the given bounded weight and use $e^x\le1+x+x^2$ for $|x|\le1$ with a small fixed parameter.

Take the rules of [universal colours §4](universal-colours.md) at accuracy $\epsilon/16$. Their log size plus the log size of the full sign family is $O_{\epsilon,q}(n\log^2(2n))$. Both terms in the minimum absorb this with room under (1), with $C_{q,\epsilon}$ sufficiently large. Thus every reported rule's statistics approximate those on the full host to $\epsilon/2$. Every reported rule extends to the host, and by the deterministic theorem every colouring of the host has such a rule matching its statistics to $\epsilon/2$. This proves the two directions of §1.

For a concrete consequence, at any fixed $0<\alpha<1$ we can test the lower inequality of [parity counting §1](parity-counting.md) using the list, with three pair cut discrepancies computed only on observed triples, the missing mass compared with $\alpha$ in full product units. In a full Latin square these discrepancies are the normalized observed sign integrals for the selected colour minus those of constant $\alpha$ on the corresponding pair grid. Thus a deterministic host sequence has (H) if and only if, on high probability sample events with accuracy tending to zero, every sequence of listed marks with these discrepancies $o(1)$ has ordered sample counts at least $\alpha^4-o(1)$ in the chosen orientation, counting all descriptions including Pasches and omitting trivial repeated cells. Use the equivalence on all subsequences. No inference about unlisted adaptive marks on this sparse sample is used.
