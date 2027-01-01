# Reducing the ordinary-cut optimization to finite sign programs

[Provisional hand proof, priority independent review.] On the binary-projective three-tag systems of [sign schedule](sign-schedule.md) one can drop both extra sampling hypotheses of [balanced schedules](balanced-schedules.md). The resulting sharp constants have finite approximations with an explicit error. The numerical optima of the general finite programs have not been computed here.

## 1. Quantifiers

Use $n=2^d-1$, $N=3n$. Count unordered monochromatic seven-point nonsails $B$ of a complete four-colouring. No condition on sails is imposed. Always require ordinary pair cut discrepancy $\Delta_2(\mu)=o(1)$ for the mean pair-sign kernel in the initial physical numbering. Initial tables and designations are fixed before the independent random relabellings. The colouring can depend on the sampled tables.

We describe three optimal constants in units of $B/N^2$.

1. **Translations.** Minimize over the initial tables with independent uniform cyclic translations on one role per line. The role does not affect the law.
2. **Free designation.** Minimize over the initial tables and choice of designated point on each line with an independent uniform permutation there.
3. **Worst designation.** Require the upper construction for every preassigned sequence of designations. Allow the initial tables to depend on those designations. Use independent uniform permutations at the designated points. For the matching lower bound one may take any designation with
$$
          \sup_{|f|,|g|,|h|\le1}
      \left|\mathbb E_{x,y}(P(x,y)-1/3)f(x)g(y)h(x+y)\right|=o(1), \tag{1}
$$
where $P$ indicates designation of $x+y$ on the line. Expectations use uniform ordered distinct nonzero pairs. Such designations exist by independent uniform choices and a union bound over $2^{3n}$ sign tests. Condition (1) is stronger than the directed pair cuts in designated prices §1.

An optimal constant here means an asymptotic lower bound for all the indicated data and colourings with high probability, and an upper construction attaining that bound with high probability. In the third case the lower bound is for designations with (1), and the upper assertion holds for every designation. The theorem leaves open the separate optimum for a specified nonuniform designation sequence.

## 2. Finite programs

Fix $k\ge2$ and let $Q=\mathbb F_2^k$. Use a fixed finite alphabet $\mathcal A$ of point specifications. A letter consists of an intrafibre colour, four bijections from the physical tags to the three nonzero letters of the binary plane $G$, and four omissions in $G$. On a line the transversal test in each colour selects those potential tag triples whose three readings sum to the three omissions' sum. Call a triple of point specifications legal if these four tests partition all 27 potential triples. This predicate is symmetric. Each colour test has size six at zero and seven otherwise, so exactly one has zero constant on a legal line. No global chart normalization or matrix parametrization is required.

Options have coordinates indexed by the three opposite pairs. For translations use the four sign patterns with product one. For each permutation problem use the six signed coordinate vectors, the nonzero position indicating the designated point. Interpret an option as the mean pair signs. The local price is the expected nonsail count using the three specified intrafibre colours, the transversal tests and the indicated sign law with uniform table shift. It is rational and between zero and nine, by [fibre nonsails §2](fibre-nonsails.md), with at most three single and three double charges. The objective uses this price, with no additional count normalization yet.

Choose a probability distribution $\pi_u$ on $\mathcal A$ for each nonzero $u\in Q$. On a line $\{u,v,w\}$ draw the three point specifications independently from their respective distributions. The program requires the following.

* Every triple in the product of their supports is legal. There is also **one common letter** $t$ with $(t,t,t)$ legal and $(t,i,j)$ legal for every $u\ne0$ and all $i,j\in\operatorname{supp}\pi_u$, including $i=j$.
* For each line specify a probability law on options conditional on the three specifications. For the worst designation program require each point to have probability $1/3$ of designation conditional on every supported specification triple. There is no analogous restriction in the free program.
* On every line and for each of its pairs, the expectation of the sign coordinate of that pair, **given just the two endpoint specifications**, is zero. Average using the third specification and the options. In the worst designation program the condition also holds after imposing designation of the opposite point on this particular pair, since that event has conditional probability $1/3$ and otherwise the coordinate is zero.

Write $L_k$ for the least mean local price on the nonzero lines, separately for each program. The common letter is needed to fill lines collapsed by a projection. Its existence in the lower-bound argument is proved in §4. The programs are nonempty, for example by constant point specifications with common charts and $g_c=c$, using unbiased options. They are compact using the closed conditions that each illegal triple has zero product mass and that each endpoint equation is multiplied by its endpoint probability. One can take a minimum over the finite possible common letters. Restriction to a uniform linear subspace shows $L_k\le L_{k+1}$.

**Theorem.** In each of the three cases the optimal constant is $L_\infty/54$, where
$$
       L_\infty=\sup_{k\ge2} L_k,\qquad
       0\le L_\infty-L_k\le 27/2^k .                               \tag{2}
$$
In particular the error in the count coefficient is at most $2^{-k-1}$. This is an accuracy statement for the limiting optimization. It does not supply a convergence rate in the physical host size in the earlier structural reduction.

## 3. From arbitrary point data to independent conditional specifications

Use the simultaneous representation of [four-palette §§1–3](four-palette.md) for a sequence with $B=O(N^2)$. In the structural high-probability event there are point specifications such that all but $o(n^2)$ lines are legal and all but $o(N^2)$ actual transversal blocks agree with the tests. Retain all intrafibre colours. By localization and simultaneous concentration in fibre nonsails §§2–3, $B/N^2$ is at least the mean local price divided by 54 up to $o(1)$. Here we may define the price to be zero on illegal lines. Any particular family of specifications has independent bounded line contributions, with only $\exp(O(n))$ possible families. This direction only needs approximate legality. It does not use induced removal to make all lines exact. The coefficient $1/54$ is from $n(n-1)/6$ base lines and $N=3n$.

Pass to a subsequence realizing the limiting mean price under examination. The following reduction is deterministic from this point. Let $f_i$ indicate specification $i$ on the ambient binary space, assigning the origin arbitrarily. For each integer $j\ge1$ choose nested linear quotient maps $\theta_j$ to the first $r_j$ binary coordinates, onto, including in their dual span every frequency at which any $f_i$ has normalized coefficient of magnitude above $1/j$. One can set $r_0=0$ and $r_j=r_{j-1}+|\mathcal A|j^2$ by Parseval and padding. Use these maps only for $r_j\le d$. They can depend on the sequence of specifications.

Take limits simultaneously on each finite quotient. The underlying pairs of quotient values tend to independent uniform values. For each point record its specification, and for each ordered pair record the three specifications and the option on its line in that order. Permutations of roles act by the corresponding permutations on these records. The limiting conditional probabilities on each finite quotient are consistent under averaging onto earlier quotients. Thus on $K=\prod_{j\ge1}\mathbb F_2$ with product probability there is a measurable point law $\pi_s$ and on $K^2$ a measurable law of three specifications and option for $s,t,s+t$. Indeed the finite conditional probabilities form bounded martingales, converging in $L^2$ by orthogonality of increments, and the relations including nonnegativity and total mass one pass to the limits. This construction is just a limit of finite distributions. It does not require the quotient points to identify actual vertices.

**Product law.** Forgetting the option, the conditional triple distribution equals
$$
                       \pi_s\otimes\pi_t\otimes\pi_{s+t}           \tag{3}
$$
almost everywhere. To verify it, test fixed specifications against two cylinder indicators of $s,t$ at level $l$. At a deeper level $j\ge l$, replace each ambient indicator by its average on the $\theta_j$ fibres. The difference has all Fourier coefficients bounded by $1/j$. Multiplying by a fixed level-$l$ cylinder increases that bound by at most $2^{r_l}$. The normalized triple average of $F(x)G(y)H(x+y)$ is a sum of the three Fourier coefficients at matching frequencies multiplied together. Hence replacing one factor costs at most $2^{r_l}/j$ by two square norms at most one. Degeneracies with zero or repeated points cost $o(1)$ at fixed levels. First take the subsequential limit and then $j\to\infty$. The three conditional averages converge in mean on their respective projections and remain bounded, giving (3) on every cylinder test. This proves it almost everywhere.

**Options.** For a given pair of roles and fixed endpoint specifications, ordinary cuts give zero signed mean on each pair of quotient cylinders because these are still unary restrictions at the two ends. This passes to the limit almost everywhere and gives the endpoint condition of §2 on dividing by positive endpoint masses. Any two quotient roles determine the third, so changing which pair is used does not weaken the conditioning. In the worst designation case (1) also gives the uniform designation requirement conditional on all three specifications and the quotient pair. One inserts the three specification indicators and the cylinder tests on the respective vertices. Ordinary cuts alone would not justify this step. Finally, the legality error tends to zero, so (3) is supported on legal triples almost everywhere. These deductions leave the actual option conditional on the three types unrestricted except for the stated constraints.

## 4. A single legal completion at zero

Let $E_i=\{s:\pi_s(i)>0\}$. For each of the finitely many pairs $(i,j)$ with $|E_i\cap E_j|>0$ (Haar probability), there is an open neighbourhood of zero such that
$$
                     |E_i\cap(E_j+w)|>0
$$
for every $w$ in it. Indeed approximate $1_{E_j}$ in mean by a cylinder. Its translation by a sufficiently small $w$ leaves the approximation fixed. Intersect these finitely many neighbourhoods.

Choose a typical $w$ in that intersection. By (3), Fubini, and the change of variables $(s,t)\mapsto(s,s+t)$, almost every $s$ gives only legal triples for all supported choices at $s,s+w,w$. Take any letter $t_0$ in the support at $w$ with $|E_{t_0}|>0$. Such a choice exists for almost every $w$ since the alphabet is finite. For each of the pairs above, a positive measure of $s$ permits $i$ at $s$ and $j$ at $s+w$, proving legality of $(t_0,i,j)$. Taking $i=j=t_0$ proves legality of $(t_0,t_0,t_0)$. Almost every $s$ has only co-occurring pairs of positive-measure intersection in its support, again by finiteness. Thus this same $t_0$ applies in almost every fibre.

Now draw $k$ independent uniform elements of $K$ and extend linearly to a map $Q\to K$. Nonzero images are uniform and every two distinct nonzero images are independent. In particular with probability one **all** the finitely many lines of $Q$ have the laws and properties in §3, and all nonzero points admit the single common completion. The option kernels may be read in any one ordering of each line by permutation consistency. Taking expectations of the mean price proves that the original limiting mean is at least $L_k$. This proves the lower half of (2) for every fixed $k$. Sampling a common point letter at zero without checking the pair condition would not justify the next construction.

## 5. Realizing a finite program in larger dimension

Take a random surjective linear projection onto $Q$. Assign one specification to each nonzero ambient point independently with distribution $\pi_u$ at projected value $u\ne0$, and the common letter at zero. Every base line is now legal. In the nondegenerate case this is the support condition, and in the two remaining cases the projected triple is either $(0,0,0)$ or $(0,u,u)$ up to order. The latter uses **two independent** specifications in one fibre.

For a nondegenerate line use its prescribed law of options conditional on its three specifications. For a worst designation construction the actual designated role has already been given. Use the conditional law given designation of that very position, preserving the independent specification distribution by the pointwise uniformity constraint. For a degenerate line use unbiased signs, with the given designation if applicable. Use independent line seeds for these choices. Conditional on the two endpoint specifications the mean sign on every pair is zero, even when the projection and any preassigned designations are fixed. In the prescribed case this follows by dividing the endpoint equation by $1/3$ for the surviving pair, with the other pairs automatically zero.

For every fixed projection the sampled signs have $\Delta_2=o(1)$ in probability. Indeed a generic rectangle of point pairs has four distinct fresh third points, so the four conditional means multiply to zero given the four endpoint data, even if some projected values coincide. The exceptional fraction is $O(1/n)$. Apply two Cauchy inequalities and the expected four-corner bound as in [sign schedule §3](sign-schedule.md). Also the mean local price before the final permutations concentrates about its conditional expectation at fixed projection. A point choice affects $O(n)$ lines and a line seed affects one. These bounds are uniform in the projection.

For any fixed ambient independent pair its projected pair approaches the independent uniform law on $Q^2$ at fixed $k$ as $d\to\infty$. This follows by conditioning a uniform random linear map on being onto, an event of probability tending to one. The probability of a degenerate pair is at most $3/2^k+o(1)$. Otherwise the images are uniform among the ordered distinct nonzero pairs. In the worst designation case the projected designated point is therefore uniform among the roles of the projected line, in the average over the projection. Thus in every case the expectation over the projection is at most $L_k+27/2^k+o(1)$. Fix a projection with conditional expectation no larger. Then fix specifications and options achieving the concentration and cut conclusions. This argument is needed for a preassigned designation, since arbitrary deterministic projections could correlate with the chosen roles.

All options are realizable by choosing the initial signs and, in the free case, the designated part. Use the independent random relabellings only after these choices. Colour transversals by the unique selecting test and retain the intrafibre colours. There are no transversal-only nonsails by the injective label argument in [four-palette §8](four-palette.md), applied with each colour's own chart. Thus independent bounded local counts give the upper bound after division by 54. For the worst designation case apply this in particular to designations satisfying (1) to obtain the error in (2). Letting $k$ tend to infinity slowly gives attainment in each asymptotic problem. The explicit error for the limiting constant does not require the physical dimension threshold to be effective.

## 6. Finite rational approximation

For an integer $M$ restrict every $\pi_u$ to masses with denominator $M$, keeping the common letter and all restrictions. Write $L_{k,M}$ for the resulting minimum. Then
$$
       L_{k,M}-27|\mathcal A|/M\le L_k\le L_{k,M}.
$$
Round each distribution inside its own support with total variation at most $|\mathcal A|/M$. Couple old and new letters separately at every point by maximal couplings. On a given line draw options under the old law and use the induced conditional law given the new triple. Legality is preserved since supports shrink. Conditional centering is preserved by first conditioning on the two old endpoint letters and their two independently coupled replacements. Conditioning on the new triple preserves uniform designation when required. A price can change by at most nine, and only if a replacement changes at least one of the three letters. This proves the claimed bound.

At fixed point probabilities the remaining program is a rational linear program with finite options on each line. Thus enumeration of the finitely many point laws and common letters followed by rational linear optimization gives an approximation without an oracle for real polynomial optimization. Equivalently a line optimum can be found by enumerating the basic feasible solutions. The alphabet and dimension costs can be very large. The proof gives a convergence certificate, not a practical implementation at small error.

## 7. A smaller projection error

Write $q=2^k$, $p_0=1/q^2$, $p_1=3(q-1)/q^2$. These are the limiting probabilities that the projected pair has rank zero and one respectively. In the order of §1 set $\lambda=1,1,1/3$. The following refines (2).
$$
 L_\infty\le (1-p_0-p_1)L_k+
       p_1(21/8-2\lambda/3)+p_0\,79/48 .                         \tag{4}
$$
In particular the coefficient error in $B/N^2$ is at most $47/(432q)$ for translations or free designation, and $173/(1296q)$ for worst designation, even without subtracting the $L_k$ term.

Normalize the common completion $t$ to identity charts by a linear change of output in each colour. The four omissions there permute $G$ by legality of $(t,t,t)$. On the zero fibre choose independent uniform intrafibre colours and independently translate all four omissions of $t$ at each point by a common uniform element of $G$. On a rank-one line with two nonzero roles $x,y$ this preserves legality. Indeed for any fixed physical readings at $x,y$, the four required values at the zero role contain each nonzero letter once, hence also zero once. Translating all four leaves this true. In particular the unshifted line constants permute $G$ by the role property at the zero point in [four-palette §2](four-palette.md). The unique colour with zero constant, called the owner, is therefore uniform conditional on both other specifications and on the intrafibre colour at zero. Rank-zero lines have the same properties.

At rank one let $p$ be the probability that the two nonzero roles have equal intrafibre colours. With unbiased signs the price is $15/8+3p/4$ by [fibre nonsails §2](fibre-nonsails.md). There are three singles of mean $1/2$ each, and a mean of $p+1/2$ equal-colour pairs of price $3/4$. Improve the price using just the sign on $xy$. Under translations take the other two pair signs to be unbiased with the necessary product. Under free designation designate the zero role. Under preassignment use the improvement only if the zero role is designated, with probability $1/3$ after averaging the projection. Otherwise use unbiased signs.

For fixed endpoints and intrafibre colour at zero put
$$
 v_c=\operatorname{sgn}(v_{c,x})\operatorname{sgn}(v_{c,y})
       (m_c+1_{\{a_x=a_y=c\}}),
$$
where $m_c$ counts intrafibre occurrences. By [sign schedule (2)](sign-schedule.md) the coefficient of the sign on $xy$ is $(4v_{\rm owner}-\sum_c v_c)/6$. Use sign $-1$ on the two largest entries and $+1$ on the others, breaking ties in a fixed order. The sign is centered at the two endpoints. The saving is the sum of the top two entries minus the sum of the bottom two, divided by six. With equal colours the numerator is four, since the nonzero magnitudes are either $4$ or $3,1$. With different colours it is three when the zero role repeats one of the two, and at least one otherwise. Thus the price is at most
$$
              15/8+3p/4-\lambda(1+p)/3\le21/8-2\lambda/3 .
$$
At rank zero target any available pair, including the prescribed pair when needed. The same calculation applies with $p=1/4$ and unit saving multiplier, since the remaining role has a fresh uniform offset. This gives $79/48$. The pair sign equations used for the four-corner argument still hold for each projection. This proves (4). In particular no independence across endpoints of a line is claimed for its sign choices.

The [finite checks](check_quotient_schedules.py) test three actual schedules from [balanced schedules §6](balanced-schedules.md), 27 changes of denominator including support loss, and all surjections for $(d,k)=(4,2),(5,2),(5,3)$. The limiting arguments require the hand proofs. For related general background on limits of functions on abelian groups and complexity-one configurations see [Szegedy](https://arxiv.org/abs/1502.07861). We use the elementary calculation in §3 and make no novelty claim for that method.
