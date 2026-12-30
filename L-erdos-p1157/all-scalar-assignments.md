# All assignments in scalar extensions of mixing bases

**Scope update.** For the count with a single mark in a same-letter lift, [extension counting §6](extension-counting.md) already suffices and needs weaker hypotheses. The relative test for different inputs is separate. See [varying column model](varying-column-model.md) and [independent internal tables](independent-internal-tables.md) for blocks that differ within a base letter.

[PROOF, provisional] This removes the assignment condition from [weighted scalar estimates](weighted-scalar.md) and from the quasirandom group case in [scalar extensions](scalar-extensions.md). It uses [covariance traces](covariance-traces.md), [two dilates](two-dilates.md) and the phase argument of [affine flags](affine-flags.md). In this application the variable-subgroup null-set issue has a simpler solution because the internal intercept is uniform. In particular neither [polynomial slopes](polynomial-slopes.md) nor a subfield escape condition is needed.

## 1. Statement

Let $B$ be Latin of order $m\to\infty$ and $H_s$ its matching for letter $s$. Assume either

* $B$ is a group table with minimum nontrivial complex representation dimension tending to infinity, or
* the rectangle permutations $T_s$ have a common invariant good set of proportion $1-o(1)$ on which their average has norm $o(1)$ off constants, and the number of returns there for a uniform independent word of one fixed even length is uniformly integrable as in [weighted scalar estimates §1](weighted-scalar.md).

For any finite field $K$, $V=K^d$, $d\ge1$, and **every** list $a_s\in K^\times$, consider the Latin table of order $n=m|V|$ given by
$$
          ((i,x),(j,y))\longmapsto (s,y-a_s x),\qquad s=B(i,j).       \tag{1}
$$
In every subset of density bounded below there are $\Omega(n^3)$ ordered four-cell boxes on exactly seven vertices. There is no relative growth condition, and bounded internal order is allowed. The fixed-exponent bases of [fixed exponents](fixed-exponents.md) satisfy the second hypothesis with length ten subject to the geometric inputs there, by [weighted scalar estimates §5](weighted-scalar.md).

## 2. What is required of the unweighted base

For both base classes we use the following three facts. All norms are in probability units.

1. For bounded functions on one base cell, averaging the crossing $(i,j)\mapsto(H_s^{-1}j,H_s i)$ over $s$ gives the independent pairing up to $o(1)$, uniformly.
2. On two base cells, for internal box averages $K_f,K_g$ as in [weighted scalar estimates §2](weighted-scalar.md), the pairing against $\mathbb E_s T_s$ on the base differs from the pairing with independent base rectangles by $o(1)$. This remains true with any fixed unitary on the internal difference variables of the second input.
3. The base has the three-vertex test (Q) and the diagonal test (C) of [extension counting §1](extension-counting.md), with errors tending to zero.

For the good-set hypothesis the first two follow by projection off base constants and costing the omitted part by its measure. The first uses functions ignoring the second cell. For the group case use [scalar extensions §4](scalar-extensions.md), the unweighted one-cell invariant space consisting only of constants. In the two-cell pairing first project to the relative indices, then replace the projected box input by its base mean with $L^2$ error $O(1/\sqrt D)$ as there. This is a property of the box inputs. It does not assert a gap on all rectangle functions.

For (Q), the mean square over $s$ of $\mathbb E_i u(i)v(H_s i)$ with $u$ centred is $o(1)$ by fact 1 applied to the product on a single cell, inserting conjugations on the second occurrence of both factors. Pair with a symbol test by Cauchy. For (C) use fact 2 with a singleton internal space. It bounds the average box fourth power of $f\cdot(g\circ T_s)$ by $b(f)b(g)+o(1)$, where $T_s$ here acts on one cell, $b$ is the usual normalized box fourth power and $b(f)$ is bounded by the cut norm against bounded products. The two remaining masks at fixed $s$ separate. This proves (C) by the box inequality and Hölder.

In addition the base has $o(m^3)$ ordered coincident-diagonal boxes including repetitions. Take a function on a base cell equal to an independent random sign on its letter. The sign expectation of the single-cell crossing pairing counts equality of the two diagonal letters, and that of the independent pairing is $1/m$. Use fact 1. Projection to the base therefore rules out all but $o(n^3)$ such boxes also in (1), since every base triple of starting rows and antidiagonal symbol allows exactly $|V|^3$ lifts before marking.

## 3. Dense marks and slope atoms

Suppose on a contrary sequence the total marked count is $o(n^3)$, permissible by §2. Keep base letters with at least a fixed small multiple of $m|V|^2$ marks each. They carry positive density and are a positive fraction of all letters. If a single slope is used on a positive fraction of the kept letters, retain just those marks, and change all unused assignments to that slope. This keeps positive density in a direct product of the base and an abelian difference table, after scaling. Apply [extension counting](extension-counting.md) with the abelian difference table as quotient and the base as the common fibre. The quotient bound, including bounded orders, is [abelian steps §1](abelian-steps.md) with the full group. The fibre hypotheses are fact 3. This contradicts the small count.

Otherwise, passing to a subsequence, the largest slope atom among kept letters tends to zero. Reassign all unused base letters by repeating the kept list as evenly as possible. Again no kept triple changes. Now the uniform base-letter slope law $\lambda$ has largest atom $o(1)$, so $|K|\to\infty$.

## 4. A diagonal test independent of the assignment

Take real bounded arrays $f,g$ on the whole square and suppose
$$
     \Delta_*(f)=\sup_{B_0,U,V_0}
       |\mathbb E_{i,j,x,y}f(i,x,j,y)e(B_0(x,y))U(i,x)V_0(j,y)|=o(1)
$$
over all internal biadditive forms and unit-bounded complex tests. Let $K_f,K_g$ be the rectangle products averaged in the internal starting row and column, keeping internal differences and all four base indices. Denote by $\bar K_f,\bar K_g$ their further means over the four base indices. Put $S_a K(u,v)=K(v/a,au)$. For every $s,a$ set
$$
           C(s,a)=\langle K_f,(T_s\otimes S_a)K_g\rangle\ge0.       \tag{2}
$$
Indeed this is the mean box fourth power of the product of $f$ with the pullback of $g$ by the base crossing and by $(x,y)\mapsto(y/a+B,ax+C)$ for independent uniform internal translations $B,C$. They make the two internal starting pairs independent conditional on the differences. No base mark is being averaged into the translations here.

For independent $s$ and $a\sim\lambda$, fact 2 reduces the mean of (2) to
$$
                 \langle\bar K_f,W_0\bar K_g\rangle+o(1),
                      \qquad W_0=\mathbb E_{a\sim\lambda} S_a .
$$
It is $o(1)$ by [two dilates §4](two-dilates.md). In detail, $\|W_0\bar K_f\|_2^2$ is the independent ratio average of the dilation pairing. A positive limit gives an additive graph of positive derivative mass there. Its graph test is a biadditive twist of the **whole** array including independent base inputs, and hence at most $\Delta_*(f)$. Only the vanishing largest atom is needed to extract the additive graph.

For the good-set hypothesis, apply [covariance traces §§1–4](covariance-traces.md) to (2), since the $S_a$ are diagonal in the dilation decomposition up to a fixed swap. This gives
$$
                            \mathbb E_s C(s,a_s)=o(1).             \tag{3}
$$
For the group case use [scalar extensions §4](scalar-extensions.md) directly for the assigned slopes. The weighted estimate there handles the orthogonal complement of the relative-index projection, and replacing the projected inputs by their base means gives the same reduced pairing as above.

The actual crossing on internal coordinates has linked translations $(y/a_s-b/a_s,a_s x+b)$ with uniform $b$. On nonconstant starting frequencies their average costs at most $\max_a\lambda(a)$ by [scalar extensions (3)](scalar-extensions.md). On constants it gives precisely (3). Thus the actual mean box fourth power of the product tends to zero. At fixed full letter $(s,b)$ any two antidiagonal marks separate into a row and a column test. This proves the diagonal implication (1) of [affine flags](affine-flags.md), with full vertex variables and the new $\Delta_*$.

## 5. Conditional phase law and counting

For clarity these are the changes needed in [affine flags §§3–6](affine-flags.md). Select the bits on full vertices and biadditive phases on $V^2$ exactly as in §3 there. The rank estimate for a nonzero combination stays valid in the presence of the independent base inputs by averaging over them first. We again have a predictor $p$ on two vertex records and a compact dual $K_0$, the phase group of characters being denoted $\Gamma$. A small box count would imply (2) there for the predictors.

Use as type only the compactified ranks of the crossed forms
$$
                B_\gamma(x,a_s X)+B_\eta(X,a_s x),
                             \qquad(\gamma,\eta)\in\Gamma^2 .
$$
They depend on the base letter alone. The finite-rank pairs again give the graph of an involution up to sign on their common projection $H$, by the elementary symmetry and submultiplicativity argument. No estimate comparing the ranks with slope probabilities is needed.

In the uniform unmarked single-edge experiment take $s,b,i,x$ independently. The internal pair $x,y=a_s x+b$ is uniform independent of all base data. The limiting two vertex bits and phase point have the product of their independent vertex laws and Haar measure **conditionally on the type**. For nontrivial phase characters use the internal rank cut estimate at each pair of base vertices. For the trivial character average the vertex tests first over $x,y$ and use (Q) with an arbitrary bounded type test on $s$. These arguments apply to a countable generating class and give conditional independence by uniqueness of measures.

Consequently, conditional on almost every type, the single-edge marked law on these data is dominated by that same product. The marginal over types has density $p$, so $p>0$ almost surely on marked records. At each fixed type $p>0$ implies $p_H>0$ off a product null set by ordinary conditional expectation. The domination just proved allows this deduction on marked records for almost every type. This gives both the visible positivity and the absolute continuity needed in the localization. Conditioning on the full letter here, before proving this domination, would not be justified.

Finally record the linear and finite-rank tags of (4) of the affine note, using the full letter for intercepts. For a fixed letter the two full starting rows are independent, and the high-rank cut estimate still holds for arbitrary individual edge tests by averaging over the two independent base rows. The paired conditional Fourier law, the same-edge identity and the positive cylinder localization of §§5–6 there now apply verbatim, using the empirical measures indexed by **full** letters and the disintegration by the coarser type above. This contradicts predictor count zero. Together with §2 this proves §1.

The proof uses uniformity over all internal intercepts before marking. It does not allow an arbitrary choice of the linear part depending on the intercept, or arbitrary base Latin squares.
