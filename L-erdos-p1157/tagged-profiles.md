# An exact coloured model for the twisted product

[PROOF, provisional hand proof] This strengthens [tagged products](tagged-products.md). It keeps the actual numerical colour-pattern probabilities up to vanishing errors. It applies to a single large twisted table as well as products over bases of arbitrary sizes. The ordinary seven-point sampling convention is from [lift profiles](lift-profiles.md). The common crossed tag in the distinguished orientation is additional and can change that model.

## 1. The experiment

Let $B$ be any partial Latin square of order $m\ge1$. Use $B\times R$ with a full Latin fibre $R$ of order $r\to\infty$ satisfying [tagged products §2](tagged-products.md) and having $o(r^3)$ intercalates. In particular all the indicated twisted fields qualify. Use any fixed finite palette, now including a blank colour if needed. Let $d$ be the size of the trace tag alphabet, allowing $d=1$.

At each base vertex allow a private finite probability space. At each base edge $b$ prescribe a probability vector $A_{b,e}$ on colours depending on the three incident vertex samples and a tag $e\in[d]$.

* On a single base edge take independent vertex samples and an independent uniform tag.
* Over any complete ordered base box in any orientation take **seven independent vertex samples** on its formal vertices. There are two row samples, two column samples, one common matched pivot sample and two fresh crossed pivot samples. Even when some base vertices coincide, take separate samples at separate formal vertices. This includes base-trivial boxes.
* Take independent uniform tags at the four slots, independent also of all vertex samples, with one exception. In the distinguished orientation the two crossed slots use **the same tag**. Draw the four colours independently conditional on these data.

Record the colour laws over each edge and the joint four-colour laws over each box. The corresponding records upstairs are calculated from a uniform cell in that block or an ordered box with independent uniform fibre pivot and two uniform fibre rows. Use the sum of absolute differences in the edge entries divided by $m^2$, plus the analogous sum on boxes divided by $m^3$, with all orientations included.

**Theorem.** The sets of possible records in the experiment and upstairs are within $o(1)$ in both directions in this metric, uniformly in $m,B$. From upstairs to the experiment one can take the **maximum** error over individual records to be $o(1)$ as well. In the other direction the spaces can have arbitrary finite sizes. This includes quantitative optimizations with any bounded weights on individual patterns and projected boxes.

## 2. Upper comparison by local testing

For each edge and colour $c$ use its true indicator $F^c$ in the fibre. Project each crossed input at every pivot to a step function $P^c$ on two endpoint partitions, also recording the tag for the distinguished orientation, just as in [tagged products §3](tagged-products.md). The cut tolerance is $\epsilon$ and the sizes are bounded by $K(\epsilon)$. In each edge and tag form the triple model of (1) there with accuracy $\eta$, now for the **untrimmed** $F^c$. On empty atoms assign any probability vector. Their independent mass is $o(1)$ by tag discrepancy and bounded complexity. Use the actual uniform fibre parts as vertex spaces.

Freeze a base box and colour pattern. Denote the two matched slots by 2 and 3. In the upper count replace the crossed indicators by $P_1,P_4$ at cost $2\omega(\epsilon)+o(1)$. In the distinguished case expand over the common crossed tag. Conditional on the common actual pivot $a$, each pair of step rectangles times the two matched indicators splits into a function of $y$ and a function of $z$, with the single additional condition $T(y,M_a z)=e$. By tag uniformity in rectangles replace this condition by $1/d$, with total error $o(1)$ at fixed $K$. Thus we may already draw the model's crossed tags. In the other orientations the two $P$'s ignore the tags.

Expand the two step rectangles again. Apply the triple estimate (1) of tagged products to the two matched factors, averaging each over its own independent tag. The other factor conditional on $a$ is an admissible unary test, before and after the first replacement. This costs at most $2K^4(\eta+o(1))$. All five matched vertex samples now have their independent laws. The same calculation works on base-trivial boxes. The two actual rows were independent even there.

It remains to restore the crossed probabilities in this **independent** experiment. At either crossed slot integrate its fresh pivot sample in $A$, and also integrate its tag at ordinary pivots. Denote the resulting function of the two opposite endpoints by $J$ (indexed by the frozen crossed tag in the distinguished case). Then
$$
                  \|J-P\|_{\rm cut}\le \eta+d\epsilon+o(1)          \tag{1}
$$
in normalized units, reading $P$ at that tag if distinguished. Indeed on a rectangle, the triple model first returns the actual marginal with error $\eta+o(1)$. In the distinguished case this marginal is weighted by $d1_{T=e}$. The projection residual costs at most $d\epsilon$ and the same weight can be removed from the bounded step projection by tag equidistribution. At an ordinary pivot averaging over the tag removes the weight exactly, and the residual costs $\epsilon$.

In the experiment, conditional on the common matched pivot, the crossed tag if applicable and the other row and column, the remaining three factors in a one-cross replacement are a product of two unary tests times a constant. Thus (1) applies **without any partition-size loss**. This gives per-pattern error at most
$$
       2\omega(\epsilon)+2K^4\eta+2(\eta+d\epsilon)+o(1).
$$
Choose $\epsilon$ first, then $\eta$, then the size threshold. The one-edge comparison follows directly from the triple estimate. This proves the claimed uniformity.

## 3. Realizing every model

First the law of the four **actual** fibre tags at a uniform ordered fibre box tends to the law specified in §1. At ordinary orientations, the cut norm of each centred tag indicator on the opposite pair is $o(1)$ by triple discrepancy, testing those two roles and leaving the pivot unrestricted. Thus replace the two crossed tag indicators by their means via (C). In the distinguished orientation mismatched crossed tags contribute zero, and an equal pair contributes $1/d+o(1)$ against the two matched tests by tag uniformity at fixed pivot. At all pivots the matched tags are independent given $a$, and each conditional distribution has mean absolute deviation from uniform tending to zero, by triple discrepancy with a unary test in $a$. This proves the tag assertion. Its one-edge version follows immediately.

Sample a private value independently at every **actual** vertex from the space at its base vertex. Use the actual triple tag with those private values to colour the actual edge according to $A$, using independent coins across actual edges. On a given projected box all seven formal vertices give different actual vertices except with probability $o(1)$ uniformly, since equality of the two fibre rows has probability $1/r$ and fibre intercalates have vanishing proportion. Thus the expected pattern probabilities differ by $o(1)$ from the experiment, by the tag assertion and boundedness. No bound on private space sizes is needed.

Two independent lifts of the same projected box meet at an actual vertex with probability at most $49/r$, since each vertex marginal in its fibre is uniform. Disjoint lifts use independent randomness. Hence the variance of each pattern probability is at most $49/r$, and the analogous edge variance is at most $9/r$. Cauchy and summation in the metric of §1 give a realization with error $o(1)$, even for arbitrarily fast growth of $m$.

## 4. A quantitative comparison on the original base

Assume now $m\to\infty$. At each pivot and complete nontrivial projected box allow any forbidden list. Let $C_I$ be the sum of forbidden probabilities in the upper table at pivot $I$ in units of $m^3$, with the probabilities taken over the lifts of each box. Use §2 to sample a random colouring of the base by one private sample at each base vertex and **one common uniform tag for the entire table**, followed by independent edge draws. Denote the expected forbidden count, normalized by $m^3$, by $B_I$. Put $h_I=3$ in the distinguished orientation and $h_I=4$ otherwise.

For a fixed projected box in the experiment all the tags agree with probability $d^{1-h_I}$. Given that event, on a nonintercalate its law is exactly the base sampling law. On an intercalate only the two crossed pivot samples differ in convention. Fix the tag and all other vertex samples. For any one pattern let $u\in[0,1]$ be the product of the two matched probabilities and $f,g$ the two crossed probabilities as functions of their remaining sample. Then
$$
       (u\,\mathbb E fg)^2\le u(\mathbb E f)(\mathbb E g).
$$
For arbitrary lists the loss can be kept linear in the palette size. Given the matched colours, let $p_{ij}$ be the joint law of the crossed colours when sharing the last sample, and $p_i,q_j$ its marginals. On a prescribed set $J$ of crossed pairs, $p_{ij}^2\le p_i q_j$. Cauchy thus bounds the square of the shared success by $|J|$ times the independent success. In fact one can replace $|J|$ by the alphabet size $s$, since
$$
 \sum_{i,j:p_i q_j>0}\frac{p_{ij}^2}{p_i q_j}
 \le\sum_{i:p_i>0}\sum_j\frac{p_{ij}}{p_i}\le s.
$$
Accordingly use $s_I=1$ for a single prescribed pattern per box, and $s_I=s$ for arbitrary lists. Jensen, including the zero weight outside the projected boxes, gives
$$
       B_I^2\le s_I d^{h_I-1} C_I+o(1).                            \tag{2}
$$
With $o(m^3)$ intercalates in the base one has the linear version $B_I\le d^{h_I-1} C_I+o(1)$ even for arbitrary lists. In either version all $I$ use one law, and the colour marginals agree in the metric of §1. For a list one really can need a palette loss on an intercalate, as equality of two uniform crossed colours under sharing shows.

When $d=1$ and the base has $o(m^3)$ intercalates, the full aggregate colour profiles on the product agree up to $o(1)$ with those attainable on the base itself. This holds for any fixed number of bounded weighted statistics as well, by sampling on the base and the $O(1/m)$ variance from pairs of boxes meeting at a base vertex. Reverse transfer is by pullback. With $d>1$ the constant global tag in (2) should not be used for a claim of full profile agreement with the base.

## 5. No tag loss in the sixth power

Take a one-edge base, so the upper table is $R$. Write $\delta$ for the density of a mark. At any pivot the model probability of a four-hit is at least $\delta^6$, using the model density. We prove this with **no dependence on $d$**. The elementary argument also works for arbitrary probability weights on the common tag.

In the distinguished orientation put $W(x,y,s,e)\in[0,1]$ for the mark probability on independent vertex samples $x,y,s$ and an independent tag $e$. Write
$$
          A_s(x,y)=\mathbb E_e W,\qquad P_e(x,y)=\mathbb E_s W.
$$
Thus the matched cells share $s$ and average their tags independently, while the crosses share $e$ and average their pivot samples independently. At an ordinary pivot first integrate the tag in all four slots and use a singleton tag in what follows. In either case the desired probability is
$$
 \mathbb E_{s,e,x,y,u,v}
               A_s(x,y) A_s(u,v) P_e(x,v) P_e(u,y).
$$
For fixed $s,e$, exchange $y,v$ and take the geometric mean of the two integrands. By Cauchy the new integral is no larger. It is the four-cycle integral of $B_{se}=\sqrt{A_s P_e}$, at least $(\mathbb E_{x,y}B_{se})^4$ by Cauchy twice.

Here is the key extra inequality. Fix $x,y$, put $p=\mathbb E_{s,e}W$ and $b=\mathbb E_{s,e}\sqrt{A_sP_e}$. With zero denominators assigned zero, Hölder gives
$$
 \begin{split}
 p^3
 &\le \mathbb E_{s,e}(W/\sqrt{A_s})\
       \mathbb E_{s,e}(W/\sqrt{P_e})\
       \mathbb E_{s,e}(W\sqrt{A_sP_e})\\
 &= b\,\mathbb E_{s,e}(W\sqrt{A_sP_e})\ \le\ b^2 .                \tag{3}
 \end{split}
$$
In the equality we used the **two marginals of the same $W$** and independence of $s,e$. Thus the lower bound is $(\mathbb E_{x,y}p^{3/2})^4\ge\delta^6$ by Jensen. The argument works without a lower bound on any atom.

In particular for the actual twisted fields at fixed distinct exponents,
$$
 \#\{\text{ordered boxes on exactly seven vertices at a prescribed pivot}\}
                   \ \ge\ (\delta^6-o(1))r^3 .
$$
Each unordered seven-point set has a unique pivot and exactly two ordered descriptions by its matched pair. By [input counting §3](input-counting.md), the unordered lower bound is $(3\delta^6/2-o(1))r^3$. For any fixed $q$-colouring of all cells there are at least $(3/(2q^5)-o(1))r^3$ monochromatic such sets by convexity. These are additive-error estimates. They do not specify a range for $\delta$ shrinking with $r$. The example of [independent profiles §5](independent-profiles.md) ignoring the tags still precludes a uniform power smaller than five.

## 6. A version for a single partial board

The same ordered lower bound at one pivot holds for a sequence of order-$r$ partial Latin squares with the following hypotheses.

* Use the tagged diagonal estimate of [input counting §1](input-counting.md) on the full board. The tags have the stated cut equidistribution on that board and coincide on the two crosses of all but $o(r^3)$ ordered matching pairs.
* For every tag $e$ and three unary indicators with product $U$, assume the one-sided bound
$$
            d\,r^{-2}\sum_{\text{actual triples of tag }e} U
                  \le \mathbb E_{\rm ind} U +o(1)
$$
uniformly. Tags on actual triples are read on the opposite pair.

Here $d$ is bounded, density is in units of $r^2$, and the conclusion initially includes six-point configurations. To justify the upper model, use one colour for the mark, extending the crossed indicator by zero into holes. At each tag project the marked measure $d\,r^{-2}1_{T=e}1_{\rm mark}$ onto a product partition in the three coordinates, dividing the mass of each atom by its **independent** frequency. To get a bounded model against every unary product, first split by any witnessing product and track the squared norm of the **clipped** densities, with the following precise energy choice. Use the convex function $\Phi(t)=t^2$ on $[0,1]$ and $2t-1$ on $[1,\infty)$. On a bounded partition the total excess of the densities above 1 is $o(1)$ by the one-sided assumption. On each refinement the gain of $\int\Phi$ is at least the squared $L^2$ change of the clipped densities, by the supporting tangent at the old density and averaging. A unary test failing at $\eta$ forces a change at least $\eta-o(1)$ in $L^2$, since the new atom masses integrate the witness exactly before clipping. Total energy is at most twice the mass. Only boundedly many refinements are needed. This proves the triple estimate with a model in $[0,1]$.

Use §2 with one base edge and the distinguished orientation. For the matched replacements, the remaining conditional factor at given pivot has mean at most one by partial Latin uniqueness. The expansion at crossed tags still applies, since the partial domains only restrict the two unary tests. To restore the crossed probability from its model, test the triple approximation against a rectangle and the constant pivot test. This gives the actual tagged **marked** projection with equality up to the approximation error, including zero on the holes. Hence (1) holds by full-board tag equidistribution. Section 5 now applies. To discard equal crossed labels one may additionally assume $o(r^3)$ intercalates or use the following observation.

Give each actual pivot an independent fair sign, read it at every occupied cell and use zero on holes. For each fixed tag the expected rectangular fourth power of the sign array restricted to that tag is $O(1/r)$, since repeated vertices and either diagonal label coincidence cost $O(r^3)$ among $r^4$ choices. Thus $\delta_T$ of this sign array tends to zero in probability by Cauchy and bounded $d$. Test it on both crosses with unit matched factors. The diagonal estimate gives $o(1)$ in mean, whereas expectation over signs is exactly the normalized mass with both crosses occupied and labels equal. This proves the bound on exactly seven vertices as well.
