# Approximate pair laws and fully diffuse states

[Local corollaries and scope, provisional. These do not assert novelty.]

## 1. The line estimates under mean pair error

Let $R_x$ be jointly defined ternary readings on the nonzero binary vectors. Put
$$
     \Delta=\mathbb E_{x\ne y}\|\mathcal L(R_x,R_y)-U_9\|_{\rm TV}.
$$
If the dimension tends to infinity and $\Delta\to0$, then all but $o(1)$ of the lines have the following properties with $a=2^{-21}$:

* every coordinate pair atom differs from $1/9$ by at most $a/4$,
* every signed plane has mass at least $a$, and each triple atom has mass at most $1/9-a$.

In particular any box with one side of size at least two and two other nonempty sides has probability at least $3a/4$. The joint law need not be close in total variation to a global exact system.

To see this, fix $\epsilon>0$. By [ternary changes](ternary-changes.md) choose a fixed dimension $l$ in which all exact systems have at most an $\epsilon$ fraction of exceptional lines at the stronger cutoff $2a$. For small enough mean pair error in this **fixed dimension**, all systems have at most $\epsilon$ exceptional fraction at the new cutoffs. Otherwise a convergent subsequence in the finite probability simplex yields an exact system. Every one of its finitely many good lines is eventually good at the relaxed cutoffs. Now restrict the large system to a uniform $l$-dimensional subspace. The average restricted error is exactly the original error by transitivity, so all but a vanishing fraction of restrictions have the required accuracy. The expected exceptional fraction on a restriction equals the global one. Let $\epsilon$ tend to zero. The same proof works when the law is first drawn from any distribution and $\mathbb E\Delta\to0$. One may similarly relax [ternary slices](ternary-slices.md) to $2^{-41}$.

## 2. Two transfers

In [ternary cells](ternary-cells.md) choose a uniform marked point, retain its base fibre and compute $\Delta$ in that fibre's marked law on distinct incident directions. Write $\overline\Delta$ for the expectation, with fibres weighted by the number of marks. Then
$$
                        s_A+e+\overline\Delta\gg_\delta1.              \tag{1}
$$
In [ternary prices](ternary-prices.md) use the same error averaged over the base point and the state of a uniform input. Still assuming at least two occurrences per colour in each prediction table,
$$
                        s+e+\overline\Delta\gg1.                       \tag{2}
$$

Here are details on the perturbations. Suppose all three terms of the relevant assertion tend to zero.

* For (1), the mean pair error on the selected set $D$ is still $o(1)$ by its positive density and the lower bound on marked proportions. During the bounded-dimensional affine selection also remove deviations above a vanishing tolerance on any pair of distinct incident lines at a selected odd point. The initial expected sum of such deviations on points in $D$ is $o(1)$ at each fixed stage, by transitivity of ordered independent incidences. Use §1 for centre laws. The two-orientation projection only uses conditional independence of the input points, unchanged. Single reading marginals on the selected lines now tend uniformly to uniformity. Thus the mean of the marked cell degree is still $\alpha^2/9+o(1)$. In the two orthogonality tests the off-diagonal inner products become uniformly $o(1)$ by the recorded pair errors and independence across inputs. The squared norm of any signed sum of $n$ such bounded tests is at most $n+o(n^2)$, sufficient in §4 there. The reduced atom gap and plane mass from §1 give the same support contradictions.
* For (2), a uniform transversal hit sees a uniform ordered pair of distinct incident directions when comparing its transversal and spoke, by uniform sampling of the external point outside that transversal. Thus the conditional two-hit replacement in (5) of [ternary repetitions](ternary-repetitions.md) has additional error at most $2\overline\Delta$ on average for signed tests with range length one, or $4\overline\Delta$ with range length two. This follows by the product law of the two generating inputs and total variation. It also covers the selector in (2) of ternary prices since that selector uses only vertices. Use the relaxed centre laws from §1. In the zero-active-class case of ternary prices §4 select the positive fraction of samples there also with vanishing state-averaged reading pair errors at the three hits. This is possible by Markov before restricting the samples. In the proof of (8) of ternary repetitions, replace each pair of hit readings by uniform independent readings conditional on its state at this additional vanishing cost. Hence the limiting pair support inequalities are unchanged. The integer certificate then applies without change.

Both estimates are qualitative. In particular (1) does not assume an error bound after conditioning on a rare state or an arbitrary sublist.

## 3. Why unrestricted tables with arbitrarily many states include the full problem

For the external-base sail count the following two uniform positivity assertions are equivalent.

1. Every three-colouring of every full binary projective Latin lift has $s\gg1$ for sufficiently large base dimension.
2. The same holds restricted to lifts admitting exact ternary colour predictors on pairs of states and readings, with exactly pairwise uniform readings in each state and arbitrary state counts and tables.

Only the second-to-first implication needs proof. Take any original lift. At every base point multiply the fibre by $W=\mathbb F_3^{(M-1)/2}$ and index its coordinates by the incident base lines there. Identify the copies of $W$ by arbitrary fixed bijections of their axes. On each base line use the direct product of the original Latin table and the relation $w_1+w_2+w_3=0$. Each enlarged table is Latin. The state of an enlarged input is its original actual point. Read the indicated coordinate of the auxiliary vector. Within each state the entire list is independent uniform. Give an enlarged block the original colour. The predictor from two states knows both original inputs, hence knows the original block and its colour exactly. Each of its reading tables is constant.

The uniform enlarged block and independent external centre project to the original uniform block and independent external centre. All four colours are preserved and the external base point distinguishes the seven base points, so the normalized external sail probability is identical. This proves the equivalence. If desired the state mass can be made arbitrarily small by inserting a further product factor into the state itself, without changing this argument.

This observation does not address tables in which all three colours are required to occur. In particular the singleton-count case outside (2) remains a distinct question.

