# All colourings of the thinned system at the natural degree threshold

[PROOF, provisional hand proof for independent audit] This differs from [observing profiles](observing-profiles.md) in that the colouring after exposure is **completely unrestricted**. The host can be arbitrary. The proof uses a random extra set of entries only after selecting a bounded collection of witnessing tests. This order of selection avoids an extra logarithm and permits both dense and sparse inputs in the same completion.

## 1. Statement

Let $T$ be any linear triple system on $n$ vertices or any partial Latin table of order $n$. Keep each actual block independently with probability $p$ to obtain $P$. For any fixed palette, if
$$
                                np^3\longrightarrow\infty,         \tag{1}
$$
then the entire attainable four-block profile in $P$ has distance $o(1)$ in both directions from the corresponding profile of $T$, with high probability. Use the same statistics and units as in [observing profiles §1](observing-profiles.md). Include all linear tests by products of vertex signs. Count four **distinct** blocks, separating exact seven-point copies from Pasches if desired. The probability is uniform in the fixed host.

The assertion applies more generally to any bounded list of systems of ordered $r$-tuples of distinct objects on a common ground set of size $O(n^2)$, with bounded $r\ge2$ fixed. Require maximum one-object degree $O(n)$ and maximum two-object degree $O(1)$, including ordered multiplicities. Use $p^r n^3$ in the denominator and assume $np^{r-1}\to\infty$. One may include a deterministic family of $\exp(o(pn^2))$ bounded linear tests. For (1), use [observing profiles §2](observing-profiles.md) and $pn^2\gg n$. The proof does not compare the sample with a uniform Latin square. Even a table with all nontrivial matched squares on six vertices is allowed.

## 2. Completion bounds

Put $\mu(a)=p^{-1}1_P(a)$ on the ground set. Integrate with $\langle u\rangle=n^{-2}\sum_a u(a)$ and write $\Lambda(h_1,\ldots,h_r)=n^{-3}\sum_{\mathbf a}\prod_i h_i(a_i)$ over a prescribed system. For every choice of distinguished role use completion functions
$$
           D(a)=n^{-1}\sum_{\mathbf a:\,a_1=a}\prod_{i=2}^r h_i(a_i),
              \qquad 0\le h_i\le w_i,\quad w_i\in\{1,\mu\},        \tag{2}
$$
after renumbering. Let $D_w$ use the upper bounds. The root weight $\omega$ can independently be one or $\mu$. If $D_0$ uses all ones, then
$$
         \mathbb E\langle \omega(D_w-D_0)^2\rangle
                                     =O(1/(np^{r-1})).            \tag{3}
$$
Indeed, the root indicator is independent of every other entry in the rooted sums. Two terms with disjoint nonroot objects are independent, and for each first tuple only $O(1)$ second tuples at the same root share any further object. Each joint moment is at most $p^{-(r-1)}$. This also bounds the conditional error of clipping every $D$ to $[0,C]$ in $L^1(1+\mu)$ by $o(1)$ with high probability, since $D_0\le C$ deterministically. We use both (3) and $\langle1+\mu\rangle=O(1)$ on events of probability tending to one.

Choose $u\downarrow0$ sufficiently slowly that $n(up)^{r-1}\to\infty$. Given the sample and any selected completion, independently in each nonroot role select each object $a$ with probability $up h_i(a)$, using the value $1/(up)$ on selection and zero otherwise. Call the resulting function $\widehat D$. It is conditionally unbiased. There is a bound $B(P)$, common to every choice of the $h_i$, on the conditional expected $\langle(1+\mu)(\widehat D-D)^2\rangle$, with
$$
                        \mathbb E B(P)=O(1/(n(up)^{r-1})).         \tag{4}
$$
For this bound keep pairs of tuples sharing a nonroot entry in the same role, use the upper bounds $w_i$ at every unrepeated slot and $w_i/(up)$ once for each same-role repetition. For each distinct nonroot object appearing twice, either it is such a repetition, or the two occurrences are in different slots and $\mathbb E\mu^2=1/p$ suffices. Distinct objects have independent indicators. Thus the mean cost per pair is at most $(up)^{-(r-1)}$, with only $O(n)$ pairs per root. This proves (4), without assuming that inputs selected after sampling are independent of the host indicators.

## 3. Paying for the support of a list

We claim that for each fixed number $l$ and every product of at most $l$ clipped functions (2) or unit-bounded deterministic linear tests,
$$
                    |\langle(\mu-1)\prod_{i} D_i\rangle|=o(1)     \tag{5}
$$
simultaneously with high probability. Constants are included. Only the predetermined family of linear tests from §1 is used.

Suppose a fixed gap occurs, and select a witnessing collection as a function of $P$ alone. The tests can be selected measurably since there are finitely many possible samples. Now draw independent auxiliary sets $R$, one per dense nonroot slot of each completion, using inclusion probability $up$ on the whole ground set. In a dense slot $0\le h_i\le1$ use $R$ and then thin conditionally with probabilities $h_i$. In a sparse slot select from $P$ with probabilities $up h_i$. The two procedures give exactly the needed conditional distribution in §2. For the selected bounded number of witnesses, outside an event of probability $o(1)$:

* the union of the auxiliary sets has size $O(up n^2)$,
* the union $S$ of the sparse selected lists has size $O(up n^2)$,
* the product with the clipped sampled tests still witnesses at least half the gap.

Indeed the size bounds follow from the independent selections conditional on $P$ with $\langle\mu\rangle=O(1)$ and $up n^2\to\infty$. The last assertion follows by (4), clipping and telescoping. The auxiliary sets were drawn independently **after** the gap witnesses were fixed. Equivalently one can draw a fixed array of them with all possible boundedly many roles allotted, and use only those needed. Thus it suffices to rule out the sampled violations with high probability in the joint law.

Condition only on the auxiliary sets, which are independent of $P$. There are at most $\exp(O_l(up n^2))$ choices for all their sublists. For each possible sparse record $S$ of size $j\le C_lup n^2$, condition on $S\subseteq P$, at cost $p^j$. The assignment of its members to the boundedly many sparse lists has at most $\exp(O_l(j))$ choices. For each such choice with the deterministic linear tests fixed, the resulting clipped product is a deterministic bounded function $V$. The contribution of $S$ to $\langle(\mu-1)V\rangle$ under this conditioning is at most $O_l(j/(pn^2))=o(1)$. Off $S$ the indicators are still independent, with probability of a fixed deviation at most $2\exp(-c_l pn^2)$ for a positive constant also depending on the gap. This follows by the same centred exponential estimate as in [observing profiles §4](observing-profiles.md).

Finally, if the ground set size is $M\le C n^2$, then
$$
       \sum_{j\le C_lup n^2}\binom Mj p^j\exp(O_l(j))
             \le\exp(O_l(u\log(2/u)pn^2)).
$$
Insert $u^j$ and use the binomial theorem. All the log costs including the original linear test family are $o(pn^2)$. The union bound proves (5). In particular we never paid $\log n$ per dense entry in a list chosen against the observed sample. Nor did we require one auxiliary draw to approximate all possible adaptive dense arrays simultaneously.

## 4. Colourings and simultaneous transport

Use (5) with the separating maximum approximation of [sampled patterns §5](sampled-patterns.md), rescaling by a fixed constant for bounded tests. For each fixed desired error only a fixed product length and a sufficiently small fixed gap in (5) are required. The total masses of the two measures are bounded. Hence any colour split of $\mu$ can be matched by a colour split of one and conversely in all the test integrals, to $o(1)$ with high probability. These classes depend on the realized $P$, which is harmless since (5) is simultaneous. By (3) unclipped completions may be used. Telescope on the $r$ positions, keeping other sparse or dense bounds as appropriate. This gives the simultaneous comparison of all ordered statistics, initially for probability colourings.

To round on either side use independent colours of each object with the given probabilities. Distinct positions of a tuple refer to distinct objects. Each normalized tuple weight is nonnegative, the total weight is bounded by (3) and the mass bound, and the maximum total weight through a fixed object is $O(1/(p^r n^2))=o(1)$ on the sparse side, $O(1/n^2)$ on the full side. Indeed $p^r n^2=(np^{r-1})(pn)\to\infty$. Thus intersecting pairs give variance $o(1)$ for each tuple statistic, uniformly over the probabilities. For the original linear tests, a fixed error costs at most $2\exp(-\Omega(pn^2))$ on the good event $|P|=O(pn^2)$, by the independent rounding bound. The union over these tests and the bounded list of nonlinear statistics proves existence of a single hard rounding at once. Existence for each colouring suffices. This proves §1.

## 5. Sharpness for all colourings

Take full Latin tables and just one orientation, combining both spans and excluding the trivial repeated cells. A fixed colour's density and its first-slot marginal in the ordered count differ by at most $1/n$ on the full table. For $np^3=O(1)$, $pn^2\to\infty$, with probability tending to one a positive fraction of the sampled cells are in **no** surviving description. Colour them separately. Their density is bounded below and the corresponding first-slot marginal is zero, contradicting convergence even for two colours.

Here is the concentration argument. In the 4-graph on the $n^2$ cells ignore multiplicities. At a fixed cell $a$ the list of triples completing it has length at most $C n$, with maximum degree at most $C$ by the two-block bound. Conditional on $a$ being present the probability that none survives is at least $(1-p^3)^{Cn}$ by positive association for decreasing events, bounded below by a positive constant. For two roots $a,b$ condition on both present. The at most $C$ configurations containing both cost $O(p^2)$ in this conditional law. The other isolation events use only cells outside $\{a,b\}$. In the two lists a **common** triple could create a large covariance. The sum of the numbers of common triples over ordered distinct root pairs is $O(n^3)$, since each triple extends in boundedly many ways. Thus all but $O(n^3)$ root pairs have no common triple.

For any such pair, two triples from different lists that meet have at least four distinct members in union. There are $O(n)$ such pairs of triples by the bounded degrees. The covariance of the two avoidance indicators in absolute value is at most $O(np^4)$. To see this, expose the dependence by changing from two independent copies of each outside indicator to one shared copy, one cell at a time. At each change, given all other bits, the covariance increment is $p(1-p)$ times the product of the two discrete differences. For a difference to be nonzero some completing triple through the changed cell must have both of its other entries selected. Pair those witnesses. If the two triples have $h$ distinct members in union the cost, including the factor $p$, is at most $p^h$ even when some previous bits are already shared. Each pair can be charged at most three times. This proves the covariance bound.

Consequently the variance of the number of present isolated roots is at most
$$
          O(n^2p+n^3p^2+n^4p^2(p^2+np^4))=o((pn^2)^2).
$$
The expectation bound and Chebyshev finish the proof. If $pn^2$ stays bounded, even the total mass does not concentrate at one, as seen from the probability of an empty sample. Passing to subsequences shows that (1) is necessary for the uniform assertion about **all** colourings. This does not give a lower threshold for the restricted observation problem.
