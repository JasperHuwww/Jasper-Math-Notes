# Transfer of all coloured square counts to a quotient

[PROOF, provisional hand proof for independent audit] This strengthens [matched weights](matched-weights.md). The input on the kernel is just its invisibility to bounded-degree representations. The transfer preserves the counts, so it avoids any loss depending on an a priori lower bound. Products of tests may now involve **all three orientations**.

## 1. Statement

Let $G$ satisfy [small images (1)](small-images.md) uniformly along the sequence. Let $K\lhd G$ be such that at every fixed degree, eventually every representation through that degree kills $K$. Write $Q=G/K$ and assume $|Q|\to\infty$.

On triples $xyz=1$, colour the cells arbitrarily in a fixed finite palette. Record the colour densities and, at each choice of pivot, the joint law of the four colours on an ordered matched square. At pivot $z$ take independent uniform $x,x',s$, set $y=x^{-1}s,y'=x'^{-1}s$ and inspect $(x,y),(x',y'),(x,y'),(x',y)$. The first two share $z=s^{-1}$. Use the same convention after cyclic relabelling. Include all repetitions in these laws.

Then some colouring of $Q$ has every recorded coordinate within $o(1)$ of the given one, uniformly over colourings. Conversely a quotient colouring pulls back with **exactly** its statistics. In particular any fixed linear optimization on these statistics has the same value up to $o(1)$ on the two groups. For density constraints bounded away from 0 and 1 we can correct rounding by changing $o(|Q|^2)$ cells, changing every statistic by $o(1)$ by uniformity of each slot. This includes the extremal count at a prescribed density. One colour can always stand for unmarked cells.

## 2. Simultaneous low cutoffs in the diagonal estimate

The following improves the extraction of [matched weights §2](matched-weights.md). Suppose $\|\phi\|_{16}\le M$ and $\|W h_\phi\|_2\ge\eta>0$. Then $\phi$ pairs by a fixed positive amount with a function
$$
      r(x)t(y) J(x,y),\quad |r|,|t|\le B,\qquad
          \|J\|_2\le B,\qquad P_L^x P_L^y J=J,                    \tag{1}
$$
where $B,L$ depend only on $M,\eta$ and the uniform subgroup bounds. The products of two low-degree spaces have bounded $L^2\to L^p$ constants for any fixed finite $p\ge2$ by [small images §3](small-images.md). Indeed apply the scalar bound in one variable and the Hilbert-valued version in the other, the latter by the triangle inequality in $L^{p/2}$ for the sum of squared entries. Thus all inserted functions have bounded norms through every fixed finite exponent.

Write $\Pi_D^X,\Pi_D^Y$ for the projections onto degrees through $D$ under simultaneous left translation of $(x,x')$ and simultaneous right translation of $(y,y')$ respectively. In coordinates $(x,xa,y,by)$ these are the two ordinary cutoffs in $x,y$ at fixed $a,b$. The matrix coefficient calculation of [array covariance §7](array-covariance.md) therefore gives
$$
   \|W h_\phi\|_2^2\le D^{-2}\|h_\phi\|_2^2+
                         \|\Pi_D^X\Pi_D^Y h_\phi\|_2^2.            \tag{2}
$$
More explicitly the output is built by averaging $h(u,x^{-1}u y)$ after the relative positions have been relabelled. In the coefficient expansion in the second input, each irreducible of degree $d$ pairs only with entries of its dual in the first input and has norm $1/d$. This gives the simultaneous projection in (2).

The individual cutoffs $P_L^x,P_L^y$ commute with both simultaneous cutoffs, since they commute with the corresponding translations. As in [matched weights (5)](matched-weights.md) we have
$$
     \|\Pi_D^X(1-P_L^x)h_\phi\|_2^2
                         \le C_D^{1/2} L^{-1/2} M^8 .
$$
Indeed at fixed $y,y'$ the input on $x,x'$ is a decomposable tensor, and on every remaining summand its first degree exceeds $L$. Apply [small images (6)](small-images.md), and average the fourth power of the norm of the row function. The column bound is the same. Therefore choosing $D$ then $L$ yields $\|P_L^x P_L^y h_\phi\|_2^2\ge\eta^2/2$.

Now freeze the **input** $x',y'$ after projecting in $x,y$ only. The projected function has the form
$$
     \phi(x',y') P_L^x P_L^y [\phi(x,y)\phi(x,y')\phi(x',y)].
$$
Its squared $L^2_{x,y}$ norm has bounded second moment over $x',y'$ by contraction, Jensen and $\|\phi\|_{16}\le M$. We can choose $x',y'$ on which this norm stays bounded below and above, the two slice $L^8$ norms and the absolute corner value are bounded above. This uses Markov and Cauchy before fixing the pair. Take $J$ equal to this projected function on that pair and place the corner factor into one of the two unary multipliers. The pairing is exactly the squared norm. Truncate the unary multipliers at a sufficiently large constant, preserving half the lower bound by Hölder (use the two $L^8$ slice bounds, $L^8$ for $\phi$, $L^2$ for $J$, and the remaining $1/8$ for the tail event). This proves (1).

## 3. Products in the three orientations

On $Q$ use a test class consisting of the six types [matched weights (3),(11)](matched-weights.md) under the three cyclic orders of the coordinates, taking the inverse pivot for the common product. Also allow multiplication by arbitrary real unit-bounded vertex factors or just their product. For any fixed product $\psi$ of these tests and three real bounded functions $u,v,w$ upstairs, with $v$ centred on each column coset, we have
$$
          \mathbb E_{x,y}u(x)v(y)w((xy)^{-1})
                         \psi(\bar x,\bar y)=o(1).                \tag{3}
$$

To see this, average the three vertex factors over each quotient cell first, producing a bounded multiplier. In a hypothetical correlation bounded away from zero extract (1) on the quotient for each crossed test, then for one crossed factor of each expanded matched test as in [matched weights §5](matched-weights.md). The energy and integrability arguments there use uniformity of each sampled pair and the fact that, after freezing the other auxiliary parameters, they contribute only a function of the distinguished cell. These statements hold in every cyclic convention since any two coordinates specify the cell and are uniform independent. More explicitly, for a matched test with inputs $a,b$, freeze previous auxiliary variables only in the estimate of the squared dual mean, after truncating earlier functions there. The current three positions are $(a,t^{-1}ab),(t,b),(t,t^{-1}ab)$. Apply (1) at the first one, preserving correlation against the untruncated dual mean. The lift and the tests on the other axes have no dependence on the fresh $t$ before this expansion.

At the end freeze all auxiliary variables. Each inserted unary factor depends on a single quotient vertex. For a matched test this uses that $t^{-1}ab$ is a function of the pivot alone. Its two unchanged factors are also unary after freezing. Each inserted $J$ has bounded degree in both variables of some pair of quotient vertices, possibly after inversion and translation. As a function of $\bar x,\bar y$ it has bounded degree in **both** variables, by expanding the coefficients at $(\bar x\bar y)^{-1}$ and using tensor products, and it has unchanged second norm since each vertex pair is independent. After multiplication the combined $J_*$ still has bounded degree in both variables and bounded second norm by Hölder, with bounds independent of the frozen parameters.

Lift to $G$. The remaining integral is of
$$
          U(x)V(y)W_0(xy)\,J_*(\bar x,\bar y),
$$
with fixed sup bounds on the unary factors and $V$ still centred on the cosets. Apply [matched weights (10)](matched-weights.md) to $A(x)(y)=V(y)J_*(\bar x,\bar y)$ and $B(x)(s)=W_0(s)$. The first vector has no low-degree components in its value space at each fixed cutoff eventually. This contradicts persistence of the integral and proves (3).

## 4. One model for the entire palette

Here are details of simultaneous modelling. Fix a positive accuracy for the final law and write $q$ for the palette size. For every orientation and each colour indicator choose the two endpoint partitions of [orbit extensions §2](orbit-extensions.md) at diagonal error $\epsilon$. These depend on that orientation and indicator. Start the nested partitions in §6 with their common refinement on each axis. We first describe the calculation for one pair of consecutive stages. Call their class count bounds $k$ at the start and $J$ at the end. Use the diagonal averages on the starting classes (see the refinement estimate in §6).

Consider an orientation with a prescribed pair of colours on the arms and another pair at the crosses. Use (13) of [matched weights](matched-weights.md) with the two relevant arm functions and the two relevant diagonal means. For each distinct arm colour use the list of $f_{ab}^{ij}$ on the starting endpoint classes. As in that proof we may approximate all inner products at a pivot by a partition separately above each quotient pivot, starting with the current partition on this axis. Apply the argument to the joint list of size $|Q|k^2q$ at each pivot. At tolerance $\lambda$ the error per count is at most $q^2 k^4\lambda$. Each axis occurs as pivot in exactly one orientation. This gives the next stage of partitions of at most $J$ classes above each vertex. Keep the starting endpoint and diagonal partitions in their respective formulas. In this calculation “final” classes mean those at the end of the given step.

At each quotient cell $e$ and triple $\omega$ of final classes above the three vertices, write $p_e$ for unmarked block mass in those classes, $m_e^d$ for each colour mass and $b_e$ for the product of the three class frequencies. These quantities depend on $\omega$ and use the entire block as denominator. By pair independence, $p_e-b_e$ is the expectation of the product of the three centred class indicators conditional on $e$. Hence (3) holds for this discrepancy in pairing with any fixed product of the allowed tests. We seek numbers
$$
      M_e^d\ge0,\qquad \sum_d M_e^d=b_e,\qquad
       |\mathbb E_e \psi(e)(m_e^d-M_e^d)|\le\eta                  \tag{4}
$$
for every colour and every individual test, including the vertex products alone. Here $\mathbb E_e$ uses the uniform measure on the quotient table. Take $\eta>0$ fixed. These requirements are feasible for all sufficiently large $n$, separately at every one of the bounded list of $\omega$.

Indeed if infeasible, take a finite set of infeasible inequalities by compactness of the product of the simplices. Separate as in [transitive lifts §3](transitive-lifts.md), using convex combinations of signed test inequalities indexed also by the colour. This gives functions $g_d$ of magnitude at most one with sum of absolute coefficients across the list at most one, satisfying
$$
 \eta<\mathbb E_e \Big(\sum_d g_d(e)m_e^d - b_e \max_d g_d(e)\Big)
                  \le\mathbb E_e (p_e-b_e)\max_d g_d(e).
$$
A polynomial of bounded degree approximates the maximum on $[-1,1]^q$ uniformly to within $\eta/3$. For example average the maximum on the grid obtained by independent binomial sampling of each rescaled argument, and use the sum of the mean absolute errors. Each resulting monomial is a signed sum with absolute coefficient sum at most one of products covered by (3). The polynomial is fixed before $n$ tends to infinity. This is a contradiction.

Interpret $M_e^d/b_e$ as the conditional colour probabilities above $e$ with independent vertex classes, choosing arbitrary probabilities at zero mass. By (4) the mean colour densities in this model differ from the original by at most $J^3\eta$. The formula for each array of four colours with averaged endpoints and averaged pivot passes to the model with error at most
$$
              2(4k+J)\theta+4 k^4 J^4\theta^{-2}\eta               \tag{5}
$$
as in [transitive lifts (7)](transitive-lifts.md). To check this with different coarsenings, discard terms requiring any of the four refined endpoint frequencies or the pivot frequency to be below $\theta$. The conditional uniform marginals in the unmarked actual and model arrays give the first error. On remaining terms each diagonal denominator, a product of two possibly coarser frequencies, is at least $\theta^2$. The matched denominator is at least $\theta$. Each numerator is a sum of at most $J^3$ masses on final classes of the prescribed colour. Telescope the four factors. All cutoff restrictions are vertex tests, the pivot weight can be attached to a remaining arm, and the other three factors are unit-bounded functions of their respective quotient cells. Thus (4) pays at most $J^3\theta^{-2}\eta$ per difference, for each of $k^4 J$ choices. This proves (5).

## 5. Sampling and collisions

First, the fraction of $g\in Q$ with $g^2=1$ tends to zero. For completeness, if $N=|Q|$, the dimension $r_D$ of the low coefficient subspace satisfies $r_D=O_D(\sqrt N)$. Its orthogonal projection kernel at identity has value $r_D$ there and second norm $\sqrt{r_D}$, so apply the fourth moment inequality on the quotient. More explicitly, $r_D^4/N\le C_D r_D^2$. On the regular representation, averaging the traces of $g^2$ counts exactly the number of such elements. Each irreducible $\pi$ contributes $d_\pi$ times $\mathbb E_g\chi_\pi(g^2)$, of absolute value at most $d_\pi$. Indeed the mean is the trace of interchange on the invariant space in $\pi\otimes\pi$, of dimension at most one. Dividing by $N$ gives at most $r_D/N+1/D$. Let $D$ grow after $N$.

Independently at every quotient vertex sample its final class. At each quotient cell independently given those classes sample a colour from the above probabilities. In an ordered quotient square with four distinct cells and no common label of the **two crossed cells**, its seven vertices use independent samples, the two matched cells sharing one pivot sample. Integrate first the two fresh label samples in the crossed factors. The resulting conditional means at their endpoint classes might depend on their **final** endpoint classes rather than the coarse ones used in (5).

We choose a step with small change in diagonal means **in the model**, by §6. After integrating the fresh labels change the two model diagonal means from the finer endpoint classes to the starting ones. With these means in place the two arms can be integrated separately over their finer endpoint classes within the starting ones, keeping the shared final pivot class. This gives exactly the model expression of §4. The fraction of exceptional squares is $o(1)$ by the preceding involution bound, since $xy'=x'y$ with $xy=x'y'$ is equivalent to $(x^{-1}x')^2=1$. This computation is invariant under cyclic convention.

The sample statistics concentrate. Two independent squares of the same orientation use disjoint vertices with probability $1-O(1/N)$ by the bounded number of coordinates and uniformity of each. On this event the samples involved are independent conditional on the two prescribed squares. Thus each variance is $O(1/N)$ by expanding the second moment and comparing to the square of the expectation. The same holds for the densities. There are boundedly many statistics.

## 6. Synchronizing the stages

There are two different refinement issues. We give both arguments.

**Actual diagonal estimates.** The approximations of [orbit extensions §2](orbit-extensions.md) hold on any further refinement of the two endpoint partitions, with the original cut tolerance multiplied by two. Indeed write $F-P=E_1+E_2$ with the first residual cut-small on each row coset times the full column set, and the second on the full row set times each column coset. If $R$ is the product averaging on any finer endpoint partitions, $F-RF=(I-R)E_1+(I-R)E_2$. On each of the relevant rectangles $R$ preserves the ambient uniform measure and factors into separate conditional expectations. It cannot increase the cut norm, by applying the averages to the two indicator tests and integrating their level sets. Both differences are bounded by two, so rescaling and [orbit extensions (3)](orbit-extensions.md) give the desired error on starting partitions, choosing the initial constants appropriately. In particular no accuracy depends on the number of later refinements.

**Model diagonal estimates.** Fix an integer $r$ before constructing the partitions. Make $r$ consecutive refinement steps of §4, at each step taking $\lambda$ small enough after seeing the starting class count. Their total number of classes has a bound fixed before taking the large-order limit. Construct (4) only on the very finest triples, at an arbitrarily small accuracy chosen after all the class bounds. At each earlier stage aggregate this one model by adding the fine masses. Equation (4) still holds on a coarser triple with error at most the cube of the finest class count times the fine error. Its unmarked distribution is still exactly the product of the three class frequencies. Thus the estimate (5) holds at **every** step for this same model, with the corresponding aggregated error. Choose the frequency cutoffs after the class bounds and the fine error last, making all these errors as small as desired.

In the finest model consider the conditional probability of each colour given the quotient cell and just the two endpoint classes at stage $j$, for $0\le j\le r$. The probability space first picks a uniform quotient cell, then three independent vertex classes there, then the model colour. Each list of probabilities is a martingale for its nested partitions. The sum over the $r$ steps of the squared $L^2$ changes is at most one by orthogonality. Consequently at one common step the sum of the squared changes over all $3q$ choices of orientation and colour is at most $3q/r$. Sample using only the aggregated model at the **end of this step**. Its diagonal means before and after the step have precisely these same changes. Replacing the two means in §5 costs at most $2\sqrt{3q/r}$ per statistic by Cauchy and uniform slot marginals, since all other factors are in $[0,1]$. The bound also holds when only nonexceptional squares are charged, by dropping the indicator in the absolute error.

For a prescribed final tolerance choose the initial diagonal accuracy and $r$ first. At each step take $\lambda$ so the inner-product error at that step is small at this tolerance. The sample uses only one step, so the inner-product errors are never added over all the steps. Now choose the remaining constants as above. The exceptional-square and sampling errors tend to zero. This proves §1.

## 7. Unordered BES counts

For any group in (1) of [matched weights](matched-weights.md) with $n\to\infty$, the probability of a square whose support has size less than seven is $o(1)$ as in §5. In particular every cubic lower bound in these notes for such groups permits **exactly seven** vertices. For any set of colours marking a subtable $A$, the unordered number $N_7(A)$ on exactly seven vertices satisfies
$$
      N_7(A)/n^3=\tfrac12\sum_{\text{three pivots}}
                       \Pr(\text{all four slots marked})+o(1).    \tag{6}
$$
Indeed four distinct cells on at most seven points must occupy at least two vertices per part, since one forces four in each other part. At exactly seven the part sizes are $2,2,3$ in some order. They fill the rectangle on the two small parts. The repeated symbol in the large part picks out a unique pair of arms there, in either of two orders. The six-point case has normalized count $o(1)$ by the same exceptional probability. Thus §1 transfers the entire collection of normalized unordered counts for all unions of colours, including monochromatic counts and those subject to prescribed colour densities.

[DATA] [Local exact checks](code/check_codex_square_profiles.py) cover 300 variable-vector terms on the standard representation of $S_3$, 3,888 simultaneous cutoff tests, 108 frozen pairs, 2,559 involution tests, 10,236 dual slot expansions, 71,555 four-sets, 80 model energy identities and 20,480 model records with a common sampled label. These check normalizations and finite special cases. In particular they do not prove the uniform projection estimates, the separation argument or the asymptotic transfer.
