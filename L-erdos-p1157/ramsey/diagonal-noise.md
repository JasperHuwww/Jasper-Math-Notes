# Relative density under resampling of off-diagonal cells

[PROOF, provisional hand proof] This extends [diagonal letters §8](diagonal-letters.md) to selectors that may use more than the mask and singleton values. It gives a spectral necessary condition on arbitrary marked sets with vanishing matched probability on binary projective products. It concerns a **different** resampling from [binary factors §9](binary-factors.md): here the entire ordered off-diagonal pair is refreshed. That earlier note applies to the actual mark under resampling within its block. Here the smoothness requirement is imposed on the **selector** and the mark itself is arbitrary.

## 1. Statement

Use the single chosen orientation and $d_{\rm aff}<1/2$ of diagonal letters §8. On a product of binary projective tables of orders $b_i$, take a uniform cell $X$. For each $i$ let $P_i^0$ average that coordinate over the entire uniform off-diagonal cell law if its letters are distinct, leaving it unchanged on a singleton. The other coordinates are unchanged. This is conditional expectation, and the projections commute. For $M\ge3$ put
$$
      D_M=\sum_{i:b_i\ge M} b_i^{-1}(I-P_i^0),\qquad
      A_{M,t}=\exp(-tD_M).
$$
The second operator independently refreshes each eligible off-diagonal coordinate with probability $1-e^{-t/b_i}$. It is a self-adjoint positive contraction preserving constants.

For arbitrary marks $F=F_n$ with $Q(F)=o(1)$ and arbitrary $[0,1]$-valued selectors $Y=Y_n$, suppose
$$
      \lim_{M\to\infty}\limsup_n
           \langle Y,(I-A_{M,1})Y\rangle=0 .
                                                                    \tag{1}
$$
Then
$$
                \mathbb E FY\le d_{\rm aff}\mathbb E Y+o(1).      \tag{2}
$$
The inner product in (1) is half the mean squared change in the selector. No bounded complexity or prescribed rate is assumed. The optimal constant is still $d_{\rm aff}$ by the actual-letter example in diagonal letters §8. A vanishing weighted sum of resampling influences on the growing factors suffices, since $I-A_{M,1}\preceq D_M$.

## 2. Coupling with the finite test

For fixed $\epsilon>0$ take the finite alphabet $a$ and length $L$ chosen in diagonal letters §8 with $d\le d_{\rm aff}+\epsilon$. On this layer, for every independent pullback,
$$
          \mathbb E_{\rm layer} F_0 Y_0
         \le d_{\rm aff}\mathbb E_{\rm layer}Y_0+3\epsilon
$$
for any selector $Y_0\in[0,1]$ depending just on the index and actual singleton letter. This follows by level sets from (9) there. Fix $M\ge\max(a,L+3,7)$ and take the random map of [one diagonal §2](one-diagonal.md) for this test with cutoff $M$, treating orders strictly below $M$ by freezing. With probability $1-o(1)$ the pullback of $F$ is independent. Each fixed input point has uniform image.

Modify the map **only when evaluating $Y$**. On a factor reading an input index by a linear injection, if the two input letters at that index are unequal, substitute a fresh independent uniform off-diagonal cell chosen once per factor, shared over all inputs. Keep each diagonal outcome and every constant branch. For any fixed realization, the new selector on the test is determined by the singleton index and letter. Its single-cell marginal is unchanged.

At a fixed input with singleton index $j$, the map reads a varying off-diagonal pair precisely if it chose some index other than $j$ on the reading branch. For a factor of order $b\ge M$ this occurs with probability
$$
          (1-b^{-2})\frac{L}{b+1}\frac{L-1}{L}
               =\frac{(b-1)(L-1)}{b^2}.
$$
Given the original image letter is off-diagonal, the conditional probability of this substitution is exactly $(L-1)/b$, also conditional on the actual ordered pair by transitivity. The indicators remain independent across factors given the original image. Thus for **each** input the coupled law is a uniform image and its refresh by the operator
$$
          A'=\prod_{i:b_i\ge M}
               \left(I-\frac{L-1}{b_i}(I-P_i^0)\right).
$$
Compare these commuting operators on a joint eigenspace with $D_M$ eigenvalue $v\ge0$. There $I-A'$ has eigenvalue at most $\min(1,(L-1)v)\le 2L(1-e^{-v})$. Therefore the original and modified selectors have mean absolute difference at most
$$
                       2\sqrt{L\langle Y,(I-A_{M,1})Y\rangle}.
$$
Apply the finite inequality to the modified selector and the **unchanged** pullback of $F$. Average and undo the selector coupling. Take first the upper limit in $n$ at fixed $M$, then $M\to\infty$ at fixed $a,L$, then $\epsilon\downarrow0$. This proves (2). In particular no count under the modified map has been substituted for the actual matched count.

## 3. Consequences

**Adaptive information.** A procedure may start with the entire equality mask and all diagonal letters. It can then inspect arbitrary further coordinates in an order depending on its earlier observations. If on a uniform cell the expected sum of $1/b_i$ over the **distinct inspected off-diagonal positions** of order at least $M$ has iterated limit zero as in (1), any $[0,1]$-valued output satisfies (1). Indeed couple the two runs with common private randomness. A first discrepancy requires refreshing a position inspected on the original run. Conditional on the original cell the refresh probabilities are at most $1/b_i$, so use the union bound. In particular any fixed number of adaptive inspections suffices. For a fixed information procedure, its entire transcript $\mathcal T$ obeys
$$
                \mathbb E(\mathbb E[F\mid\mathcal T]
                                      -d_{\rm aff})_+=o(1).
$$
Select the positive-excess transcripts, or take the conditional probability of that decision given the cell for a randomized procedure.

**Smoothing any mark.** For any $t_n\to\infty$ and any fixed cutoff $M_0\ge3$,
$$
                    \mathbb E(A_{M_0,t_n}F-d_{\rm aff})_+=o(1).   \tag{3}
$$
Indeed $Y=A_{M_0,t_n}Z$ satisfies (1) uniformly over $0\le Z\le1$, since for $M\ge M_0$ its energy is at most $\sup_{v\ge0}v e^{-2t_n v}=1/(2e t_n)$. Use self-adjointness in (2) with the positive-excess selector $Z$ of the smoothed mark. At a fixed accuracy it suffices to take one sufficiently large constant $t$, by contradiction and monotonicity under further averaging.

**Low spectral mass.** In the orthogonal decomposition into the ranges of $P_i^0$ and their complements, let $F_S$ denote the term using the complement exactly on $S$, and $c(S)=\sum_{i\in S}1/b_i$. For every sequence $\eta_n\downarrow0$,
$$
                 \sum_{c(S)\le\eta_n}\|F_S\|_2^2
                         \le d_{\rm aff}\,\mathbb E F +o(1).       \tag{4}
$$
Choose $M_0=3$ and $t_n\to\infty$ with $t_n\eta_n\to0$. Pair (3) with $F$ and use the nonnegative eigenvalues $e^{-t_n c(S)}$. Thus a positive fraction of the full squared norm must lie at reciprocal cost bounded below if the mark has density bounded below. For instance, if $\liminf\mathbb E F>0$, any fixed fraction strictly less than $1-d_{\rm aff}$ occurs above some fixed positive cost eventually, by a diagonal choice of cutoff. There is no upper cutoff in this conclusion.

These estimates concern low cost on the **whole-cell** decomposition. The high-cost contraction in [binary cubic §7](binary-cubic.md) instead concerns the outer fibre at a fixed vertex, splitting by its equality bit. The two projections are not interchangeable.

