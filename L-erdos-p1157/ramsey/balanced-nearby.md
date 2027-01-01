# Nearly uniform owners and two symmetric arm laws at polylogarithmic length

[PROOF, provisional, priority independent review] This strengthens [ordered partitions](ordered-partitions.md) by working with a single distribution on actual loose triangles. A change of pivot preserves the weight because the column cell is the same at both pivots. The distribution is chosen before the orders and before the tests on individual entries. It can depend on the choice of the distinguished axis $X$.

## 1. Statement

Use the metric setup of ordered partitions §1 with $\delta>0$ fixed and $h=n/m\to\infty$. Given any fixed $\epsilon>0$, there is a probability law on missing targets with owners
$$
      e_0=(a,y,z),\qquad e_1=(x,b,z),\qquad e_2=(x,y,c)
$$
in $E$, with the following properties. Constants in asymptotic bounds here may depend on $\delta,\epsilon$.

* The same-part comparisons have distances at most $(D+2) C(1+\log m)^C$. Each target has probability $O(1/(n^2 h))$ and each entry in each owner role has probability $O(1/n^2)$.
* Each of $e_0,e_1,e_2$ separately has total variation distance at most $\epsilon$ from the uniform distribution on $E$. Hence the meeting triple has all three pair marginals within $\epsilon$ of the uniform distributions on the respective shadows.
* For $e_0,e_1$ at $z$ and $e_0,e_2$ at $y$, the two directed arm laws differ from symmetric laws by at most $\epsilon$ on bounded product tests as specified in §3. They are also symmetric to error $\epsilon$ on the two comparison signs of any linear orders. This is not a total variation bound on pairs of arms.

Thus each sign in (1) of ordered partitions has probability $1/2+O(\epsilon)$, and at least $1/4-O(\epsilon)$ of the **same law** has at least two positives, for any orders. The last inequality follows by bounding the expected number of positives by one plus twice the probability in question. In particular at small fixed error one can choose disjoint families for any fixed finite list of orders and independent reversals by the weight bounds. The two-pivot symmetry conclusion does not include the third pivot.

## 2. Structural arm lists

Take three auxiliary constants in the following order. First fix $0<r<1/4$ small in terms of $\delta,\epsilon$, then fix $\tau\ll r^2$ small enough for the errors below, and then choose the discrepancy accuracy $\lambda_0$ as small as needed. Use §§2–4 of ordered partitions with these $\tau,\lambda_0$, **omitting the last light-column and light-symbol exclusions** in (5) there. Write $S$ for the remaining structural entries, $d_{\rm loss}=|E\setminus S|/n^2\le23\tau$. Each retained entry has its assigned cell $B$ of size at least $\kappa h$. For fixed $z,j$ one partition of $j$ applies across all retained arms with that $z,j$ by the choice of $I(j,z)$ and the class $K$ containing $z$. At $y,j$ it is also one partition by $K(j,y)$ and the class $I$ containing $y$.

On ordered pairs of distinct arms $e_0,e_1$ of $S$ with the same $z,j,B$, put initial weight $1/|B|$. When the cross $F(x,y)$ exists, require $e_2\in S$. The three cells agree since $e_2,e_0$ have the same $y,j$ and $x$ belongs to $B$. Conversely a pair $e_0,e_2$ with the same $y,j,B$ and $e_1\in S$ gives a triple of the first kind by $z,j$. Thus the resulting triples are the same in both descriptions. Different arms imply $a\ne x,b\ne y,c\ne z$ by pair uniqueness. The triple of owners is determined by the missing target in this orientation.

Give each such target **unnormalized** mass
$$
  w=\frac1{|B|\,[p_B(y)\vee r]\,[g_B(z)\vee r]},\qquad
  p_B(y)=\frac{|N_F(y)\cap B|}{|B|},\quad
  g_B(z)=\frac{|N_G(z)\cap B|}{|B|}.                               \tag{1}
$$
This is at most $1/(\kappa h r^2)$. The weight on a fixed owner in any role is at most $1/r^2$ by the same count as in ordered partitions §5. In particular, if the total is $\gg_\delta n^2$, the two atom bounds follow.

## 3. Replacement and the clipped denominators

At $z$ take tests on the ordered pairs of distinct arms in a common list. We allow products of two $[0,1]$-valued functions of the individual arms, each allowed to depend on the list, multiplied by any fixed choices of comparison outcomes on the $X,Y$ endpoints or by no comparison. Use the same class at $y$. The replacement proof in ordered partitions §4 works for these products by integration over the two thresholds, since the error bound there sums the absolute errors of the rectangles. In particular it works after multiplying the first function by $r^2/[(p_B(y)\vee r)(g_B(z)\vee r)]$ at $z$, with the analogous operation at $y$.

At the pivot $z$ the measure (1) differs on each such test by at most
$$
          \left((\lambda_0+d_{\rm loss})/r^2+r\right)n^2           \tag{2}
$$
from assigning weight $1/(|B|\,[g_B(z)\vee r])$ to **every** ordered pair of distinct arms in the list, with no cross test. This latter measure is symmetric. Indeed removing the requirement $e_2\in S$ when $F(x,y)=1$ costs at most $d_{\rm loss} n^2/r^2$, since $x,y$ fix the partition and cell for the generating pair through $y,j$. Replacing $F(x,y)$ by $p_B(y)$ costs $\lambda_0 n^2/r^2$. The remaining factor $p_B(y)/(p_B(y)\vee r)$ can be dropped at cost at most $rn^2$. Each first arm costs at most one by the list length bound $|B|g_B(z)$. There are at most $rn^2$ first arms with $p_B(y)<r$: at fixed $y,j$ sum $r|B|$ over all the cells there. This last estimate avoids any inverse power of the threshold. Interchange the two pivots to get (2) also at $y$.

At $z$ the first-arm marginal of the symmetric measure is dominated by counting measure on $S$. Its mass missing from counting measure on $E$ is at most
$$
                  (2d_{\rm loss}+r+1/(\kappa h))n^2 .              \tag{3}
$$
Indeed in a list of size $l$ the marginal per arm is $(l-1)/(|B|\,[g_B(z)\vee r])$. At fixed $z,j$ the deficits $|B|g_B(z)-l$ over used cells sum to at most the deleted entries there. For $g_B(z)\ge r$ they bound the total loss compared to mass one per retained arm, apart from one per list for excluding the diagonal, because $l\le |B|g_B(z)$. At $g_B(z)<r$ the number of such retained arms is at most $rn^2$. The number of nonempty lists is at most $n^2/(\kappa h)$ by disjointness of the cells at each $z,j$. Add the deleted entries themselves. Symmetry gives this bound for the second arm too, and swapping the pivots gives the same for the other two roles.

Combining (2) and (3), take $r$, then $\tau$, then $\lambda_0$ so that the sum of the two error coefficients without the $1/(\kappa h)$ term is below $\delta\min(\epsilon,1)/20$. Finally take $h$ large. This proves that the total mass is within $\delta\min(\epsilon,1)n^2/10$ of $|E|$ by the constant test. Normalize each compared measure by its own mass. The triangle inequality gives §1 on the stated tests, including any individual entry subset. All estimates are uniform in the test chosen after the measure is fixed. The same proof works with a fixed family of tournaments having the uniform induced-subgraph prediction property after using their prediction bounds in choosing $\lambda_0$.

## 4. Limits of the application

For a uniform marginal on the **original** mark one needs the metric partitions covering that mark up to a sufficiently small loss. The positive-density subtable extraction in matching partitions §7 alone yields a conclusion on that subtable. A coverage argument is given separately below. Also the two symmetric comparison measures give no symmetry at the scale of a single ordered pair or for the specific test of the reverse cross.

## 5. Almost complete coverage in the word application

Take the $R=o(n)$ and positive-density mark $E$ in [matching partitions §7](matching-partitions.md). For any fixed $\epsilon>0$ we obtain the conclusions of §1 here with the uniform distribution on the **whole** $E$ as comparison, $h=n/R$, and polylogarithmic length including separate avoidance of the four other vertices. For clarity assume $0<\epsilon<1$ and run the local conclusions with error at most $\epsilon/10$.

Keep extracting pieces while at least $(\epsilon/10)|E|$ entries remain. At each step the remaining mark has density at least $\delta\epsilon/10$. Apply the initial packing argument of matching partitions §7 to this mark, keeping the resulting subtable of density bounded below. In the two-scale argument of §6 use the exponent from §§1–3 here at the corresponding Case 1 density and error, in place of its earlier exponent. This supplies either one positive-density piece on the ambient scale with $n/m'\gg_{\delta,\epsilon} n/R$ and comparison length $o(n/m')$, or a family of pieces of total size $\gg_{\delta,\epsilon} n^2$ on their own scales $H\gg_{\delta,\epsilon} n/R$. In the second case the pieces have positive density on sides padded to $\lceil256H\rceil$ and use a single partition class per side, with comparison bound $o(H)$ uniformly. The exponent in the cutoff is fixed before $n$ varies. Remove all the extracted pieces from the remaining mark. The number of extraction stages is bounded in terms of $\delta,\epsilon$.

In each piece apply §§1–3, then discard the targets hitting prohibited vertices of the chosen comparisons. The probability lost is $o(1)$ uniformly, by the pair count in matching partitions §6 and the target atom bounds. Renormalize inside each piece. Now mix the resulting probabilities proportionally to the entry counts of the pieces. The total variation cost from uncovered entries is at most $\epsilon/10$. The symmetric arm comparisons mix with the same coefficients, since the global product and order tests restrict to allowed tests in every piece. The target atom bound is $O_{\delta,\epsilon}(R/n^3)$: a small piece contributes at most $O(H^2/n^2)$ times $O(H^{-3})$, a large piece has the required bound directly, and a target can occur in only one piece by uniqueness of owners. The entry atom bound follows by the same scaling. This proves the claimed transfer. All word relators used are in the initial mark.

The joint result survives any extra restriction discarding $o(n^3/R)$ targets. In particular a host with $o(n^3/R)$ four-sets on at most seven vertices permits restriction to triangles with all three tip pairs missing. Each excised target supplies an actual four-set and each four-set can account for at most four choices of the original triangle. This last assertion needs the indicated rate.


## 6. Finite tests

[DATA] [check_ordered_partitions.py](check_ordered_partitions.py) runs 1,632 table and structure combinations. The two independent pivot enumerations agree on all 6,125 retained triangles and their exact weights. The test includes 10,986 arm lists, 462 deleted cross occurrences and 104 retained occurrences with an active clipping. It checks the aggregate clipping and deletion charges and the symmetric marginal estimate using the actual number of lists. It also checks the mate-restricted sampling inequality of ordered partitions §3 by exhaustive sampling on 528 small inputs, 517 with positive gain. These checks do not certify the asymptotic partition argument.
