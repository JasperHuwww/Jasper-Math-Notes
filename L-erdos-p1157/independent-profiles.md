# The complete coloured square law on a mixing Latin square

[PROOF, provisional hand proof for independent audit] This gives explicit supersaturation in the high-mixing case and identifies every limiting palette statistic simultaneously. See [uniform transports](uniform-transports.md) for the application to a uniform Latin square using a literature input only on fixed configurations.

## 1. Hypotheses and conclusion

Take full Latin tables of order $n\to\infty$ on $X,Y,Z$. Use (C) of [one-part counting](one-part-counting.md) in each requested orientation, with a fixed modulus at zero and a vanishing additive error. Thus if a cross test has vanishing normalized cut norm as a function of its two endpoints, its normalized square count against arbitrary other unit-bounded tests tends to zero. Also assume the unmarked vertex discrepancy (4) of [uniform transports](uniform-transports.md) tends to zero. One may require just a single orientation. All three are allowed at once.

Fix a finite palette of $q$ colours. Record their densities on all $n^2$ cells and the ordered four-colour laws in the requested orientations, in units of $n^3$. For example take a uniform $s\in Z$ and two independent uniform rows $x,u$. With $y=M_s x,v=M_s u$ the ordered slots are the two matched cells $(x,y,s),(u,v,s)$ and the two crosses at $(x,v),(u,y)$ with their actual labels. Use consistent orders in the other orientations. Consider the following limiting family of statistics.

* Choose any three finite probability spaces and any probability vector $F(x,y,z)$ on the palette at each triple. For densities take its expectation on independent points.
* For the $Z$ orientation take independent $x,u,y,v,s,s',s''$ on the respective spaces. Use colours independently with laws
$$
          F(x,y,s),\quad F(u,v,s),\quad F(x,v,s'),\quad F(u,y,s'').
                                                                    \tag{1}
$$
Permute the roles for the other orientations, using the **same** model.

The two families of joint statistic vectors are at distance $o(1)$ in both directions in the maximum norm, or equivalently the actual families converge in Hausdorff distance to the closure of this one fixed set. A bounded number of atoms at fixed accuracy suffices for the actual-to-model direction. There is no assumption of independence or randomness on the actual colourings.

## 2. Two partitions suffice

Here one can shorten the nested partition argument in [square profiles §§4–6](square-profiles.md), since there is just one ambient table. Use (C) and ordinary cut tests, without a cell weight on a separate base.

Fix $\epsilon>0$. On all three parts take bounded starting partitions so that for each orientation and colour the residual of its cell indicator from its average $P$ on the two endpoint classes has normalized cut norm at most $\epsilon$. Indeed whenever a residual violates this, split the two parts by the witnessing sets. The squared energy of the corresponding projection increases by at least $\epsilon^2$ and no energy decreases. Their sum is bounded by $3q$. The pair distribution is uniform product by the Latin property. In every statistic replace each crossed cell indicator by this $P$, using (C) twice. The error is at most $2\omega(\epsilon)+o(1)$.

For the $Z$ orientation, for each pair of starting classes $I,J$ in $X,Y$ and colour $c$ consider the bounded function
$$
            h_{IJc}(s)=\Pr_x\{x\in I,\ M_s x\in J,\
                              (x,M_s x,s)\text{ has colour }c\}.
$$
Refine the starting partition on $Z$ by binning all these functions at width $\lambda>0$. Do this at all requested pivots using the same starting classes. Call the resulting partitions final. For a count with replaced crosses, given $s$ the two matched arms are sampled independently. The conditional count is exactly a sum over two pairs $IJ,I'J'$ of
$$
             h_{IJc}(s)h_{I'J'd}(s)P_e(I,J')P_f(I',J).
$$
Hence one may replace each $h$ by its average on the final pivot class at total cost at most $2K^4\lambda$ if $K$ bounds the starting class counts.

On each product of three final classes use the **actual conditional colour law**, arbitrary at empty triples, as $F$. Give the class sets the actual uniform-vertex frequencies independently. The total $\ell^1$ error between the joint laws of final classes and colour in this experiment and on a uniform actual cell is $o(1)$, by the unmarked discrepancy summed over the bounded class triples. For fixed starting endpoint classes the $\ell^1$ error of the corresponding averaged $h$ is thus $o(1)$ in pivot measure, since its numerator is just a joint mass and the pivot marginal is unchanged. For the crossed averages $P$ the two endpoint class frequencies also multiply exactly, so the $\ell^1$ error in the starting class product measure is $o(1)$. In the model each cross has this endpoint law even when the matched colours are being tested, in the sense that all other factors can be bounded by one before integrating the error. This proves transfer to (1) with its two crosses still averaged on starting classes.

It remains to remove that averaging. At final endpoint classes the independent model diagonal mean differs by $o(1)$ in $L^1$ from the actual diagonal mean on those classes, by the same joint mass argument. The difference between the final and starting actual means has cut norm at most $\epsilon$ by projecting the starting residual on the finer endpoint partitions. Conditional expectations of the two unary tests remain in $[0,1]$. Thus the corresponding model difference has cut norm at most $\epsilon+o(1)$. In (1), integrate the two fresh pivot variables first. For the cross $(x,v)$, hold $u,y,s$ fixed. The remaining factors separate into a bounded nonnegative function of $x$ times one of $v$ times a constant. This costs at most $\epsilon+o(1)$ by the cut norm. The other cross works after the same fixing with the roles interchanged. Choose $\epsilon$ first, $\lambda$ second and then $n$ sufficiently large. This proves the upper direction with a single refinement. The freezing argument here uses independent vertices in the model.

## 3. Realization on the actual table

A vanishing fraction of descriptions have equal **crossed** labels. Indeed take a random independent fair sign per pivot value and let $f$ read that sign at a cell. Its expected normalized box fourth power is at most $4/n$ by checking for coincidences. Thus the cut norm tends to zero in probability by Cauchy. Apply (C) with $f$ at both crosses and one at both arms and take expectations. The result is the required fraction, including trivial descriptions.

Given any finite model, independently sample one type at every actual vertex and then colour each cell independently according to its incident types. Outside these exceptional descriptions the seven actual vertices are distinct, giving (1) exactly in expectation. Two independent descriptions meet at a vertex with probability $O(1/n)$ by uniform marginals, and otherwise their samples are independent conditional on the descriptions. All variances are $O(1/n)$ uniformly over the model. The same applies to the densities. There are finitely many statistics, so every model is approximable by an actual colouring with errors tending to zero uniformly in the model size. This proves the converse.

## 4. Explicit lower bounds

Let $F$ now denote the conditional probability of one mark, including a union of colours. Write $p(x,y)=\mathbb E_s F(x,y,s)$ and $\delta=\mathbb E p$. Its four-hit probability $t_Z$ in (1) satisfies
$$
 t_Z=\mathbb E F(x,y,s)F(u,v,s)p(x,v)p(u,y)
           \ \ge\ \big(\mathbb E p^{3/2}\big)^4
           \ \ge\ \delta^6.                                      \tag{2}
$$
Indeed average the integrand with its copy with $y,v$ exchanged and take the geometric mean pointwise. Given $s$ the result is the four-cycle integral of $\sqrt{F(\cdot,\cdot,s)p}$. Two Cauchy inequalities give the fourth power of the mean. Use Jensen in $s$, then $\sqrt F\ge F$ and Jensen on $p$. In the actual table this gives at least $(\delta^6-o(1))n^3$ ordered descriptions **in each requested orientation**, uniformly at actual mark density $\delta$. With all three orientations this gives at least
$$
                      (3\delta^6/2-o(1))n^3                        \tag{3}
$$
unordered four-sets on exactly seven vertices. Indeed remove the exceptional descriptions of §3. The four intersection degrees on each of the two endpoint parts are accounted for by two doubled vertices there, and at the pivot there is one doubled vertex and two singletons. This specifies the orientation and the unordered pair of arms uniquely, leaving exactly two descriptions. The same argument for one prescribed orientation gives coefficient $1/2$. For a full $q$-colouring the monochromatic bound summed over colours is $(3/(2q^5)-o(1))n^3$.

There is an exact variational formula as well. At each fixed density $\delta$, the limiting minimum normalized seven-point count in the three orientations is the infimum of $\tfrac12\sum_s t_s$ over the finite models of mean $\delta$, where the sum indexes the three pivot choices. The two directions above and continuity suffice. Changing the density by $u$ inside a model costs at most $4|u|$ per orientation by raising or lowering the mark monotonically and using the single-slot marginals. The same cost holds for actual recolouring, allowing the usual rounding by $1/n^2$. No optimality of the power six is assumed.

## 5. No power below five is possible, even with all orientations

There is a sequence of finite models of means $\delta\to0$ with **each** four-hit probability $\delta^{5-o(1)}$. This gives the same upper obstruction on the actual tables as their order grows after the model is fixed. For the upper bound on the number of exact seven-point sets, independent vertex sampling works even on arbitrary full tables.

Here is a self-contained construction. In $\mathbb Z/m$ for odd $m\to\infty$ choose $D$ of size $m^{1-o(1)}$ with no nonconstant solution $a+b=2c$ in $D$. For example take $h\to\infty$, $B=2h$, $m=2B^h+1$ and the base-$B$ encodings of $h$ digits in $\{0,\ldots,h-1\}$ at a most frequent squared Euclidean norm. There are at least $h^h/(1+h^3)$ such encodings. Equality in the congruence is equality in the integers, without carries, and strict convexity gives $a=b=c$.

Take independent uniform types and mark the triples
$$
                  (a,a+d,a+2d),\qquad d\in D.
$$
The mean is $\delta=|D|/m^2$ and all pair projections have multiplicity at most one. For a common middle vertex two matched triples of steps $d,d'$ require the step $(d+d')/2$ at a cross. For a common first vertex the cross on the two other coordinates requires $2d'-d$, and for a common last vertex one choice of cross again requires $2d'-d$. Thus $d=d'$ is necessary in every orientation. Given a pivot value there are precisely $|D|$ possible ordered pairs of marked arms with this property, each with a unique completion in the two fresh variables. Hence
$$
           t_X=t_Y=t_Z=\frac{|D|}{m^6}
                    =\frac{\delta}{m^4}=\delta^{5-o(1)}.           \tag{4}
$$
This rules out a fixed positive multiple of $\delta^{5-\xi}$ for any fixed $\xi>0$, even for the summed statistic. In particular a fourth-power bound fails simultaneously in all orientations. This obstruction uses the regime $n\to\infty$ first at each fixed model, followed by $\delta\to0$.

For a small example, mark the nonconstant triples of independent fair bits. The mean is $3/4$, and each of the three probabilities is $19/64<(3/4)^4$. Tensor products already amplify that deficit.

## 6. An intermediate inequality that would suffice

For a single orientation abbreviate $A_s(x,y)=F(x,y,s)$, $P=\mathbb E_s A_s$. With all variables independent except for their displayed repetitions, put
$$
     L(F)=\mathbb E A_s(x,y) A_s(u,v) A_s(x,v) P(u,y).
$$
A universal lower bound $L(F)\ge c\delta^4$ with **any** absolute $c>0$ would imply $t_Z\ge\delta^5$. Indeed restrict $F$ to $P\ge\delta/2$, retaining mean at least $\delta/2$. For the restricted $F'$ one has
$t_Z(F)\ge(\delta/2)L(F')$ by comparing all four factors, using $P(x,v)\ge(\delta/2)F'(x,v,s)$ and $P(u,y)\ge P'(u,y)$. This gives the result up to a constant. Taking arbitrarily large tensor powers removes the constant since the count and density multiply. The same amplification would turn the proposed inequality itself into $L(F)\ge\delta^4$. Its validity requires separate analysis.

**Counterexample to the intermediate inequality.** Take $x,y$ independent fair signs and $A_s(x,y)=(1+a_s xy)/2$ where $a_s=1/2$ with probability $3/4$ and $a_s=-1$ otherwise. Then $\delta=1/2$. Integrating the four vertex signs kills every nonempty proper subset of the four-cycle, so
$$
       L(F)/\delta^4=1+\mathbb E a_s^3\,\mathbb E a_s
                    =1-5/256 .
$$
Tensoring rules out even the constant-factor proposal. This does not violate the desired fifth power for $t_Z$, whose ratio to $\delta^4$ in this example is $1+\mathbb E a_s^2(\mathbb E a_s)^2\ge1$.

[DATA] [Local exact checks](code/check_codex_uniform_transports.py) include 1,536 direct evaluations on binary tensors and permutations of the parts, the rational two-sign example, and 1,014 small progression cases over three orientations. The same script checks 880 trace powers and 23,468 finite containment comparisons for [uniform transports](uniform-transports.md).
