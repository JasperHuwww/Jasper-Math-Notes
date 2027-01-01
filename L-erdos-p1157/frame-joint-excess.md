# How many different answers can attain the positive proportion?

[PROOF, provisional hand proof] The positive excess in [frame localization](frame-localization.md) imposes a **finite capacity on the whole family** of real minimizing tests. The capacity agrees with a three-point local construction, including at the support-size endpoint. This is a restriction on observable triangle answers. Vertex signs can vary without changing any answer.

## 1. Sharp list size

Use the notation of [frame localization §1](frame-localization.md), in particular fixed $0<t<t_*(\kappa)$ and $E=3+3t^2$. A test has product one on actual entries up to $o(n^2)$ exceptions and attains (1) there on positive loose triangles up to $o(1)$. Two answers are separated if their disagreement has positive lower limit as a fraction of all loose triangles. Ordinary and degree-weighted separation are equivalent under the minimum positive degree assumption. We use weights $1/(d_xd_yd_z)$ for precise fractions.

Take any fixed finite nonempty family of tests. On a further subsequence they all come from surjective linear maps to $\mathbb F_2^2$ on the **same** uniform quotient $H$ of order $M$, an elementary abelian two-group. The quotient is on the three letter sets, uniform in the entry marginals up to $o(1)$ and additive on actual entries up to $o(n^2)$ exceptions. The predicted answer on a loose triangle is positive exactly when the sum of its three labels maps to zero. This description allows $o(n^3)$ triangle errors. The necessary bounds are
$$
      4\le M,\qquad tM\le1/2,\qquad
      d(1+tM)\le
      \begin{cases}
          1&\text{under asymptotic regularity},\\
          1/2&\text{also requiring subcubic four-entry counts}.
      \end{cases}                                                \tag{1}
$$
In particular at regular density $d$, let $M_*$ be the largest power of two satisfying the relevant inequalities. If there is none then no test attains the specified value. Otherwise the sharp maximum number of pairwise separated answers, over the tables in this setting, is
$$
                     \frac{(M_*-1)(M_*-2)}6.                     \tag{2}
$$
Here smallness of $t$ is for the prescribed positive degree bound in the necessity proof. The examples are regular in the limit and can use any $\kappa<d$. Without regularity the first two bounds of (1) still give a uniform finite upper bound by the same formula.

## 2. A common perturbation and a uniform joint quotient

Given any one test choose its maps as in frame localization. Translate the three selected indices to zero, preserving compatibility. With the new coordinates the predicted answers are still given by the zero-sum rule. In (2) there the three functions $f_U$ are common across all tests up to a simultaneous sign and $o(1)$ in marginal $L^2$. Indeed after subtracting the stationary terms the operator norm distance between the two normalized outer products for each pair is $o(1)$ since $t>0$ is fixed. Applying them to a unit factor identifies the two opposite factors up to the same sign. The three pairs make the sign consistent.

Use a single triple of functions and concatenate the indices for the tests into labels in the product of the four-element spaces. Passing to joint limits, $f_U$ vanishes outside the **joint zero label**, has mean zero and squared norm one. In particular there is positive mass at zero in each part, by uniform boundedness. The label pair law from a uniform actual entry is the product of the two label marginals. Indeed the perturbation term in (2) integrates to zero on every label pair, as each function has mean zero on every label. The three labels sum to zero. These facts imply uniformity on a common subgroup $H$. For example, condition on any first label $i$ to see that translating the second marginal by $i$ gives the third. Taking $i=0$ and rotating identifies all three measures. Their common support generates a group of translations preserving that measure, which proves the assertion. Coordinate projections onto the four-element spaces are onto by the individual marginal laws.

The joint law of the actual entries on the event that **all three labels are zero** has probability $1/M^2$ before conditioning. This event is already specified by any two zero labels. On conditioning, the three vertex marginals are the original ones conditioned on zero, by the zero means. Each $f_U$ has conditional variance $M$ and each pair has covariance $-tM^2$ by (2) of the localization note. The variance of the sum is $3M(1-2tM)$, proving the middle inequality of (1). For the regular density bounds, apply §6 there with conditional variance $M$ instead of four. On a pair the essential supremum of the relative density is at least $1+tM$.

## 3. Answers and proportions

The label law on weighted shadow triangles, in the unnormalized trace units, is uniform product on $H^3$ **minus** mass $t^3$ at $(0,0,0)$. To see this, insert three label restrictions in the trace and replace the normalized matrices by (2) of frame localization, with $o(1)$ error by the two bounded Frobenius norms. The terms of degrees one and two in $t$ vanish by conditional mean zero. The cubic term is supported at zero and the three squared functions each integrate to one. In particular the total mass tends to $1-t^3$.

Two projections of joint image size $m$ therefore disagree on a fraction
$$
                  \frac{1/2-2/m}{1-t^3}+o(1),
               \qquad m\in\{4,8,16\}.                            \tag{3}
$$
The removed mass gives no disagreement and each projection of the uniform label sum vanishes with probability $1/4$. Thus different answers correspond precisely to different kernels, or two-dimensional subspaces in the dual. Count ordered independent pairs and divide by six to get (2). Conversely **every** surjection of the common group onto $\mathbb F_2^2$ gives a minimizing test. Use the three four-class signs on the projected indices. The positive mass is $1/4-t^3$ before normalization, giving exactly (1) of frame localization in the limit. The admissibility condition follows by the actual-entry equation. The answers are also realized by assigning the individual vertex signs $(-1)^{Q(i)}$ in the projected coordinates and using [signed tip stability §6](signed-tip-stability.md).

There is no need to fix an a priori bound on the family size in a packing application. A violating sequence at any fixed positive separation, with uniformly vanishing excess over the specified proportion and uniformly vanishing actual error, supplies a fixed subfamily of one more than the maximum. Its joint subsequence contradicts (2). The same argument applies to vertices of a maximal separated list of tests in the metric of triangle answer disagreement.

## 4. A local partial Latin table at $tM=1/2$

Fix any admissible $M$, put $\alpha=tM$ and $D=1/(1+\alpha)$. At each vertex use a label in $H$, a local letter in $\{0,1,2\}$ and a tag running over a cyclic group of order $N\to\infty$. Require both the labels and the tags to sum to zero. On the local alphabet put
$$
     b(0)=\sqrt2,\qquad b(1)=b(2)=-1/\sqrt2 .
$$
These have mean zero and variance one. In a block with three zero labels seek pair densities
$$
                D(1-\alpha b(i)b(j)) .                            \tag{4}
$$
At $\alpha=1/2$ use just the six triples consisting of the three positions of the zero in $(0,l,l)$ for $l=1,2$. Every pair determines at most one entry and every local letter has degree two. Independently swap the two nonzero letters uniformly on each part. In all three pair projections the expected densities for two zeros, one zero, and no zeros are respectively $0,1,1/2$. This gives (4).

For general $0<\alpha\le1/2$ choose this randomized six-entry table with probability $3\alpha/(1+\alpha)$, otherwise a full Latin table of order three. The three expected densities are now
$$
      (1-2\alpha)/(1+\alpha),\quad 1,\quad
      (1-\alpha/2)/(1+\alpha),
$$
as in (4). In every block where the labels are not all zero, choose the full table with probability $D$ and the empty table otherwise. All choices are independent for distinct compatible triples of labels and tags. Each pair of vertices specifies a unique compatible block, so this is partial Latin.

The degree and cut argument of [frame realization §2](frame-realization.md) gives asymptotic regularity at density $D$ and the limiting pair kernels in (2) of frame localization, with $f_U=\sqrt M\,1_{\{\text{zero label}\}} b(i)$. Indeed averaging over the other letter cancels the perturbation, and a pair of labels completes to a zero block exactly when both are zero. Thus $E=3+3t^2$. All surjections give the answers of §3. Independently retaining entries with probability $d/D$ gives any smaller positive density by the same bounded block estimates. For the subcubic version start at $2d$ and take the product with one colour of three stars as in [frame examples §4](frame-examples.md).

This also shows why the equality case of the maximum-density argument in frame localization allows unequal bit masses. At $\alpha=1/2$ the conditional variance of the sum vanishes. The six local triples achieve this using unequal masses $1/3,2/3$.

## 5. Effect on the row tests

Consider a distribution on real tests whose **mean** positive proportion tends to (1) of frame localization, with uniformly negligible admissibility errors. Use the same degree bound and a fixed sufficiently small **positive** $t$. Then after discarding $o(n)$ letters on each part, the remaining letters can be partitioned into at most $M_*$ classes per part, with
$$
          \max_{x,x'\text{ in one class}} L(x,x')=o(1) ,
$$
for the physical common-triangle statistic of [frame probes §1](frame-probes.md). For irregular degrees take the maximum size allowed by $tM\le1/2$. This gives a bounded packing on the retained letters at every fixed separation, in contrast with the zero excess case in [signed tip probes §5](signed-tip-probes.md).

Indeed the lower bound is uniform over the tests by subsequence selection. Discard tests of total probability $o(1)$ to get a uniform $o(1)$ proportion error. In triangle disagreement distance choose a maximal list with mutual distance at least $1/8$ in this retained family. The list is bounded by (2). Every retained answer is within $o(1)$ of some listed answer uniformly, since otherwise take such an answer and its nearest list member and contradict (3). On a joint subsequence take the uniform quotient for the list. By the approximation, on an independent uniform physical triple that is a shadow triangle the mean probability that the test's answer differs from the nearest member's predicted answer is $o(1)$. The same statement with the joint event instead of conditioning follows immediately. Discard $o(n)$ letters so this last joint error conditional on each remaining letter is uniformly $o(1)$, by Markov. Two rows in one label class have identical predictions for the same test and the same two other letters. The union bound gives the claim, with isolates assignable arbitrarily. A subsequence with a fixed positive obstruction would contradict this argument.
