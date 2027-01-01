# Products and substitutions for the qualitative Latin-square condition (H)

[PROOF, provisional hand proof. Independent challenge requested.] We use the walk notation of [one-step signs](../one-step-signs.md). Section 2 gives the direct reduction without its sign theorem. The endpoint approximation comes from [trilinear compactness §§3–5](../trilinear-compactness.md), the use of cut steps from [compact profiles §§4–5](../compact-profiles.md), and the last sampling argument is related to [averaged matching Grams §3](../averaged-matching-grams.md). This addresses the question left separate in [crossing substitution](../crossing-substitution.md). It concerns Latin substitution, distinct from composition of permutations at a common label.

## 1. Statements

Fix a pivot orientation. For partial Latin tables $M$ of order $n$ and $U$ of order $m$ the following holds as both orders grow, in any relative sizes.

* If both sequences have (H), so does $M\times U$. If both densities stay bounded below, the converse holds. The result iterates for every fixed number of factors, in every orientation having the required hypotheses.
* More generally substitute an arbitrary partial Latin table $U_e$ of order $m$ at each entry $e$ of $M$, using the same three sets of inner names. Suppose $M$ has (H). A sufficient condition is the **mixed** crossed estimate (C) of §2 on the inner pairs, uniformly over the choices. It suffices to have vanishing mean error over the actual ordered pairs of outer arms as specified in §5.
* For a given menu of inner tables, uniform mixed (C) on all ordered pairs is necessary if **every** assignment from that menu on a full (H) base has (H). Separate (H) for every inner member can fail to suffice, even for a two-element menu of isomorphic tables. See §6.

In particular the products in the first assertion support cubic supersaturation on all positive-density marks, including finite colourings with total marked density bounded below. This uses [one-part counting](../one-part-counting.md), with zero extension for partial Latin tables as in averaged matching Grams §3. The lower bound is qualitative. No complexity cutoff, bounded density with respect to the independent triple law, or comparison on all binary factors is assumed.

## 2. Two crossed functions

Write $\nu_A=m1_A$ for a partial Latin table of order $m$, viewed on three independent uniform coordinates. Its two endpoint averages at fixed values of the other endpoint and pivot are at most one. For arm weights $|a|\le\nu_A$, $|b|\le\nu_B$ use
$$
     D(a,b;f,g)=\mathbb E_{s,x,y,u,v}
                     a(x,y,s)b(u,v,s) f(x,v)g(u,y).                \tag{1}
$$
All tests are real. Write $c(f)=\sup|\mathbb E f(i,j)r(i)t(j)|$ over real unary factors of absolute value at most one. Let $\omega_{A,B}(z)$ be the supremum of $|D|$ for the above arms, $|f|,|g|\le1$ and $c(f)\le z$. We may take the maximum with the reverse ordered pair when the other cross must also be controlled. Uniform mixed (C) on a menu means
$$
          \lim_{z\downarrow0}\limsup \sup_{A,B}\omega_{A,B}(z)=0.    \tag{2}
$$
The limsup is over the sequence of menus, with the size of the menu unrestricted. In particular this quantifier includes varying pairs. A fixed pivot factor can be absorbed into an arm.

Recall why the self version of (2) is equivalent to (H). Let $M_s$ be the matching at $s$ and $f_s(i,j)=f(M_s^{-1}j,M_s i)$ with zero extension. Write $b_4(f)$ for the mean of the four factors on an ordered rectangle sampled with replacement. Then $c(f)^4\le b_4(f)\le c(f)$ on the unit ball. For the simultaneous rectangle walk $W$, put $h_f=\Box f$ as in one-step signs. If $f$ is cut-small,
$$
  |D(a,b;f,g)|^4\le \mathbb E_s b_4(fg_s)
              =\langle h_f,W h_g\rangle\le\|W h_f\|_2 .
$$
Indeed at fixed pivot the arm masks are separate functions of $x$ and $v$, and $W$ is self-adjoint. This proves one direction from the definition of (H). Conversely, for real $f,g$, the cut norm of $f g_s$ dominates $b_4(f g_s)$. Choose the witnessing unary factors, including a sign, independently for each pivot. They can be used as the two arm masks in (1). Thus $\mathbb E_s b_4(f g_s)\le\omega_{A,A}(c(f))$ uniformly for unit-bounded $g$. Take $g=f_t$ at fixed $t$, and then average $t$. As in one-step signs (8), $h_{f_t}$ is the individual rectangle pullback of $h_f$. Consequently
$$
 \|W h_f\|_2^2=\mathbb E_t\langle h_f,W h_{f_t}\rangle
       =\mathbb E_{s,t} b_4(f (f_t)_s)\le\omega_{A,A}(c(f)).
$$
The double movement here is a composition. Equivalently the squared norm equals $\mathbb E_{s,t} b_4(f_s f_t)$ by expanding the norm. For complex tests use $\mathbb E_{s,t} b_4(f_s\overline{f_t})$ with the conjugated box convention. Expand the input into four real products of real and imaginary parts, then use the box triangle inequality and Cauchy on $\mathbb E_{s,t} b_4(u_s v_t)=\langle W h_u,W h_v\rangle$ for the real parts $u,v$ so obtained. Each part's box norm is at most that of $f$ by the triangle inequality and conjugation symmetry. Thus the real implication gives the complex one as well. All bounds allow holes.

## 3. Endpoint partitions at fixed accuracy

If the self estimates (2) hold uniformly, then for every $\rho>0$, all sufficiently late members $A$ and **every** $|a|\le\nu_A$ admit partitions $\mathcal X_a,\mathcal Y_a$ of bounded size depending only on the accuracy and sequence such that
$$
      K_a=\mathbb E[a\mid\mathcal X_a,\mathcal Y_a,s],\qquad
      \sup_{r,t,h}|\mathbb E(a-K_a)r(x)t(y)h(s)|\le\rho .           \tag{3}
$$
Here and below the three unary factors are unit bounded. The averages defining $K_a$ leave the pivot completely untouched. Averaging $|a|$ in this manner preserves both one-endpoint bounds. The kernel may still take large values. Partitions are chosen separately for each arm.

Here is a direct check of (3) for signed weights, following trilinear compactness. If it fails, one of the two axes fails its one-axis version at accuracy $\rho/2$ for arbitrarily large partition budgets along a subsequence, by telescoping the two conditional averages. Suppose this is $x$. Starting with a trivial partition, take a violating sign triple and refine by the sign on $x$. Use half that sign minus half its old average as $u_i$. After $k$ steps we have $|u_i|,|v_i|,|w_i|\le1$, with the $u_i$ orthogonal, and
$$
           \mathbb E a(x,y,s)u_i(x)v_i(y)w_i(s)>\rho/4
$$
for $1\le i\le k$, reversing signs if needed. Here $k\to\infty$ as each partition costs at most $2^k$ parts. In particular $(u_i)$ is Bessel with bound one for the probability-space $L^2$ norm. Replace $v_i$ by $\mathbb E_{x,s}a(x,y,s)u_i(x)w_i(s)$. Its absolute value is at most one, the new correlation is at least $\zeta=(\rho/4)^2$, and the new family is also Bessel with bound one. Indeed for any $t(y)$ put $J_t(x,s)=\mathbb E_y a(x,y,s)t(y)$. By partial injectivity $\|J_t\|_2\le\|t\|_2$. Cauchy in $s$ and Bessel on the first axis bound $\sum_i|\langle v_i,t\rangle|^2$ by $\|J_t\|_2^2$. If the failed axis is $y$, interchange the roles.

Set $d(x,y)=k^{-1/2}(u_i(x)v_i(y))_i$ and use a standard real Gaussian vector $G$ to define
$$
      F(p)=\exp((\|d(p)\|^2-1)/2)\sin\langle G,d(p)\rangle ,
       \qquad R(p,q)=\langle d(p),d(q)\rangle.
$$
This is unit bounded with $\mathbb E_G F(p)F(q)=e^{-1}\sinh R(p,q)$. In (1) with arms $a,a$, every positive integral power of $R((x,v),(u,y))$ integrates to a nonnegative number against the arm product. It is an average of squares of the integrals of the corresponding products of $u_i(x)v_i(y)$ against $a(x,y,s)$ at each $s$. The linear term is at least $\zeta^2$ by Cauchy against $w_i$. Hence $\mathbb E_G D(a,a;F,F)\ge e^{-1}\zeta^2$.

On the other hand $\mathbb E_G b_4(F)=O(1/k)$. In the exponential expansion of the four sines, average the four independent signs with their product as a weight. The constant and linear terms in the six off-diagonal covariances vanish. The remaining absolute value is bounded by an absolute multiple of the sum of their squares since $|R|\le1$. Each pair of different corner slots, including those sharing a coordinate, has $\mathbb E R^2\le1/k$ by conditioning on all but one free endpoint and using Bessel there. The slots are sampled with replacement. Thus there are realizations with $c(F)\to0$ and $D(a,a;F,F)$ bounded below, contradicting self (2). The signed arm is used twice here. This proves (3) with no partition of the label set and no lower bound on host density.

## 4. Bounded kernels with a cap chosen after the tolerance

For a fixed tolerance $\eta>0$, under (2) choose for each arm $a$ a kernel $k_a$ with both absolute one-endpoint averages at most one, $|k_a|\le B_\eta$ for a finite constant independent of all table orders, and
$$
         \sup_{|f|,|g|\le1}
          |D(a,b;f,g)-D(k_a,k_b;f,g)|\le\eta                       \tag{4}
$$
simultaneously for all pairs. The choices use only the individual arm and the prescribed tolerances.

To verify this choose a cut accuracy $t>0$ first. Approximate $f,g$ by bounded rectangle step functions $f_0,g_0$ with cut errors at most $t$, each on at most $L=L(t)$ classes per axis. This follows by partition energy, splitting by signs with discrepancy above $t$ increases squared projection norm by at least $t^2$. The superscript $0$ below denotes this approximation, not a random sample. Use the partitions of (3) with $\rho$ chosen after $L$. For the **untrimmed** kernels there is an exact identity
$$
       D(K_a,K_b;f,g)
       =D(a,b; E_{\mathcal X_a,\mathcal Y_b}f,
                     E_{\mathcal X_b,\mathcal Y_a}g).             \tag{5}
$$
Indeed the two crosses use disjoint endpoint variables, and the same $s$ remains fixed across the arms. Conditional averages on the two product partitions contract cut norm. Thus replacing both crosses by $f_0,g_0$ in both laws costs in total at most $8\max(\omega_{A,B}(t),\omega_{B,A}(t))$ by applying (2) to differences divided by two. This step does not use a density bound on the kernels.

For the step functions expand at most $L^4$ terms. Once a product of the four endpoint indicators has been fixed, the integral of the other arm against its two indicators is a unary of $s$ bounded by one. Replacing the two arms costs at most $2L^4\rho$ by (3). Finally set $K_a$ to zero on any endpoint class of measure less than $\beta$ on its own axis, and similarly for $K_b$. If the size bound in (3) is $M_\rho$, this costs at most $4M_\rho\beta$ by the endpoint bounds. The resulting kernels are bounded by $1/\beta$, since the original mass of the two classes at each pivot is at most the smaller class measure. In particular we proved the explicit error estimate
$$
      8\max(\omega_{A,B}(t),\omega_{B,A}(t))
                   +2L^4\rho+4M_\rho\beta .                        \tag{6}
$$
Choose $t,\rho,\beta$ successively to obtain (4). The same proof works with only an averaged bound for the first term, provided the individual self estimates for (3) hold uniformly.

## 5. Sampling on the outer table

For the outer matching $M_s$ use arbitrary inner tables $U_e$ over its occupied entries. This always gives a partial Latin table $T$ on the three product sets by solving the coarse coordinates first. In a test (1) on $T$ each arm factors as $\nu_M(e)a_e(e')$ where $|a_e|\le\nu_{U_e}$, and likewise for the other arm. At each pair of outer arms $e=(x,y,s),d=(u,v,s)$ apply (4) to the inner count with the two induced cross functions. This costs at most $\eta$ overall since the total outer pair mass is at most one.

Now fix the inner pivot $s'$ and inner endpoints $y',u'$ in the other cross. For every outer row $x$ draw an independent uniform $X_x$ in its inner part, and for every outer column $v$ draw an independent uniform $V_v$ in its inner part. These lists are chosen only once for the whole outer expression, independently of each other and the pivot. The remaining cross is
$$
             F(x,v)=f((x,X_x),(v,V_v)).
$$
The second cross becomes $g((u,u'),(y,y'))$. The two arm multipliers are $k_{a_e}(X_x,y',s')$ and $k_{b_d}(u',V_v,s')$. For fixed lists they are functions of their respective outer triples only. All arguments have exactly the desired conditional law at each summand, even when outer arm names repeat, since the free row and free column are sampled from separate lists.

The expected box power satisfies
$$
                 \mathbb E b_4(F)\le b_4(f)+2/n .                  \tag{7}
$$
Off an outer row or column coincidence the lifts are independent at the four vertex names. On a row coincidence the inner-averaged rectangle in the original product sampling is nonnegative after integrating the two independent inner row variables at fixed column inputs, as a square. The same holds for a column coincidence, including both coincidences. Thus dropping the original coincident part and paying its probability in the sampled law costs at most $2/n$.

For any $z>0$ the product test is consequently bounded in absolute value by
$$
      \eta+B_\eta^2
       \left(\omega_{M,M}(z)+\frac{b_4(f)+2/n}{z^4}\right).        \tag{8}
$$
This follows by applying outer (C) when $c(F)\le z$ and the trivial bound otherwise. If $f$ is cut-small on the full product grid, $b_4(f)\to0$. First take the order limit, then $z\downarrow0$ with $\eta$ fixed, then $\eta\downarrow0$. This proves (H) on the product by §2. There is no cost $B_\eta^2\eta$.

Under uniform self estimates on the inner menu one may replace uniform mixed (2) by
$$
  \lim_{t\downarrow0}\limsup
   \frac1{n^3}\sum_s\sum_{e,d\in M_s}\omega_{U_e,U_d}(t)=0          \tag{9}
$$
where $M_s$ in the sum denotes its list of arms. Indeed (6) is averaged under exactly this law, with the reverse order having the same average. In particular a vanishing fraction of incompatible ordered pairs can be ignored in ambient units.

In particular for each outer pivot one may use a common inner table with independent arbitrary permutations of the two endpoint sets at each outer entry, and any common permutation of inner labels at that pivot. The common table may vary with the outer pivot if its self estimates are uniform. Indeed for each contributing pair undo these four endpoint permutations on the two arms and the induced crosses, preserving cut norm, and undo the common pivot permutation once. Only self estimates enter (9). Permuting labels separately at the two entries is a different question, as §6 shows.

For a direct product with both factor densities bounded below, lifting a crossed test on one factor unchanged and ignoring the other multiplies the test by the mean squared pivot degree of the other, in relative units. This multiplier is at least the square of its density. The normalized cut norm of the lifted cross is unchanged. Therefore (C) on the product forces it on either factor. The same proof of sufficiency also works with a bounded inner order, by using the exact kernels with cap equal to that order. For bounded outer orders in a direct product exchange the factors.

## 6. Necessity for every assignment, and a failure of separate mixing

Let $M$ be any full Latin base with order tending to infinity. If uniform mixed (C) fails, after taking a subsequence choose two inner tables $A,B$ and an offending test (1) with $c(f)\to0$. Assign $A$ to every entry in the first half of the outer rows and $B$ to every entry in the remaining rows. Use the first arm weight on the first half only and the second on the other half only. Lift both crosses ignoring outer variables. Every outer label sees the two half sets in the stated proportions, so the normalized expression is $(1/4+o(1))D(a,b;f,g)$. This contradicts (C) on those substitutions. More generally on a positive-density partial base take a random fair split. The expected fraction in the outer denominator is one quarter of the mass of distinct ordered arm pairs, bounded below by Jensen. A deterministic split with positive mass suffices.

An explicit incompatible pair is given by the inner tables
$$
           xy=s,\qquad uv=s^{-1}
$$
on the same finite group $G$. On their joint arms $xv=(uy)^{-1}$ would generally be false in a noncommutative group. The identity that works follows directly from the two equations,
$$
                        x^{-1}v^{-1}=yu .
$$
Use $f(x,v)=\epsilon(x^{-1}v^{-1})$ and $g(u,y)=\epsilon(yu)$ with a common sign function on $G$. Then $D=1$ on the two full arms. Independent fair signs have $\mathbb E b_4(f)\le3/|G|$, since the first read must equal one of the other three and each equality has probability $1/|G|$. Thus choose signs with $c(f)\to0$. On groups with diverging minimum nontrivial representation dimension, both individual tables have (H) by [crossing coded §2](../crossing-coded.md). This is the opposite-pivot sign obstruction in §4 there, here with the label convention $xy=s$.

The proof of §§4–5 only concerns two crossed functions and their arm masks. In particular, it does not assert comparison involving arbitrary parallel binary factors between the endpoint slots.

## 7. A separate colour consequence using just intersections

The uncoloured supersaturation of a direct product itself already follows from [extension counting §6](../extension-counting.md), under weaker hypotheses than (H). The previous sections transfer the **mixing** test. Here is a useful exact colour version of the weaker argument, extending the type of zero-count projection in [tagged products §1](../tagged-products.md). It requires no group structure.

Take any partial Latin base of order $n\to\infty$ and a common inner partial Latin table of order $m$ and density $d>0$. Use $q$ colours on the product, counting the blank as a colour if blank entries are allowed. For each nontrivial ordered base box in each requested orientation assign an arbitrary list of forbidden ordered words, each of length four. Use that list on the product boxes projecting to that box. Assume every subset of the inner entries of size at least $t m^2$ has ordered inner box count, including repetitions, at least $b(t)m^3$ in **each** requested orientation, with $b(t)>0$ for fixed $t>0$ in the density range used.

Choose a single uniform occupied inner triple for the entire base colouring. At each base entry read the colour of the product with that triple. This is a complete colouring if the product colouring was complete, and gives each base entry its exact marginal law among the occupied inner entries. For a fixed base box let $p_\omega$ be the probability of word $\omega$ in the random colouring. The set of inner entries giving that word has size $d p_\omega m^2$. Every inner box in this set gives the specified ordered word upstairs. Even an inner repetition is harmless since the base box has four distinct cells. Different words give disjoint contributions.

Write $V$ for the forbidden count upstairs divided by $(nm)^3$ and $V_0$ downstairs divided by $n^3$, with $j$ orientations. For any $0<t\le d$,
$$
            \mathbb E V_0\le j q^4 t/d + V/b(t) .                 \tag{10}
$$
Use $p_\omega<t/d$ on small intersections, and charge the other probabilities by their actual lift count divided by $b(t)m^3$. For example, if the inner bound has the form $b(t)\ge c t^a$ with $a\ge1$, one gets directly by convexity
$$
          V\ge c d^a(jq^4)^{1-a}(\mathbb E V_0)^a .
$$
If all forbidden words avoid blanks, one may replace $q$ in these bounds by the number of nonblank colours. Arbitrary relabellings consistent at the base vertices preserve the assertion by undoing them before sampling.

With $d$ bounded below, subcubic forbidden counts therefore descend in mean with the **exact** marginal laws, and a single bounded linear objective can be retained up to $o(1)$ in a deterministic realization. Conversely a base colouring pulls back constantly above each entry, with forbidden count in the product denominator at most the base count plus $j/n$ even if one also counts troublesome boxes over repeated base arms. This is a statement about one common inner table. Different inner tables require an actual joint hitting input. For several tested orientations even a common inner table needs the hitting condition separately at each tested orientation for this proof.

## 8. Finite checks

[Exact tests](check_crossed_tensors.py) passed on 80 small signed and partial-table examples for (5), both formulations of the real walk norm in §2 and the row-split polarization of [crossed comparison §2](crossed-comparison.md). At 32 choices of orders and arrays the full list averages gave the conditional identity of §5 and (7), even using $2/n-1/n^2$ for the collision cost. All 216 triples of free inputs in $S_3$ passed the two group identities. The wrongly reordered version of §6 failed on 108, and averaging over all signs gave box power $7/18$. The colour check used 1,080 nonrepeated ordered base boxes with random forbidden lists, exact intersection counts and a minimum over all inner marks. These checks do not test the asymptotic compactness step.
