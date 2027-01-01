# Replacing shifted tables in coloured square counts, with an arbitrary original arm

[PROOF, provisional hand proof] We work with [crossing uniform](crossing-uniform.md) under cut discrepancy $o(1)$ from a fixed density $\delta>0$ on **all three** pair shadows. This includes the case of density tending to half with subcubic counts at all pivots by [half cap §1](half-cap.md). We use the shifts from a single designated pivot, then take statistics at any or all three pivots. The identity table in this note may be the entire original table $M$.

## 1. A conditional profile

Colour each table with the same fixed finite palette. Repeated occurrences of a table read the same colouring. At any of the three orientations prescribe four shifts $a,b,c,d\in\Gamma$, allowing repetitions and identity, and four prescribed colours. At the $Z$ orientation put $\nu_a=n1_{T_a}$ restricted to its prescribed colour and use the same convention in other slots, writing $T_1=M$. Count in units of $n^3$ by
$$
       \mathbb E_{x,y,u,v,s}\nu_a(x,y,s)\nu_b(u,v,s)
                                    p_c(x,v)p_d(u,y),
            \qquad p_c(x,v)=\mathbb E_t\nu_c(x,v,t).              \tag{1}
$$
Include also the one-slot colour masses $\mathbb E\nu_a$. In particular two crossed labels are read using their actual cells. Here is a model for all these statistics simultaneously.

* Leave the coloured $M$ exactly as it is. For every $g\ne1$, take an arbitrary probability vector $L_g$ on the palette at each point of $X\times Y\times Z$, and replace its sparse colour densities in all formulas by $\delta L_g$. Always use uniform independent values of the variables in (1).
* The actual and model sets of joint vectors have Hausdorff distance $o(1)$, **uniformly** over the fixed colouring of $M$, for all the tests with $(a,b)\ne(1,1)$. Counts with both arms in $M$ are excluded. The same holds for finitely many extra fixed partial Latin tables in place of $M$ in arbitrary slots, provided each test has at least one shifted nonidentity arm and the extra colourings are kept fixed. No discrepancy assumption is needed on these extra tables.

Thus on the nonidentity shifts alone, the whole coloured square law is the independent model of [independent profiles §1](independent-profiles.md), with common vertex spaces for the different tables, densities multiplied by $\delta$ and square counts by $\delta^4$. The measure at an original matched arm may be singular, even after passage to limits. We retain it in (1).

## 2. Transfer to bounded kernels

Choose the catalogue from [crossing integrals §§1–3](crossing-integrals.md), including all orientations, colours and occurrences. Split each nonidentity comparison density $K_g$ from [crossing uniform (2)](crossing-uniform.md) into bounded colour densities. In (1), first replace all shifted **matched** arms by their bounded models. The two crosses are binary factors joining different arms. The other matched arm, if original, is allowed in the completion test by the one-endpoint marginal bounds. This gives $o(1)$ total error, uniform and simultaneous.

For each crossed nonidentity table its sparse projection and the projection of the chosen model have cut distance $o(1)$ by the unary tests of the same comparison. We spell out why this suffices even if the remaining arm is singular. Suppose $\nu_a$ is original and $\nu_b$ is now bounded by $C$. For a difference $R(x,v)$ in place of $p_c$, fix $s,u$. The other weights reduce to
$$
              \mathbb E_y \nu_a(x,y,s)p_d(u,y),\qquad \nu_b(u,v,s).
$$
They are bounded by $C$ and depend separately on $x$ and $v$, taking $C\ge1$. The same argument applies to the opposite cross and with the roles interchanged. It also works if both arms are bounded. Hence every nonidentity factor can be replaced using the same splitting. This step would fail for two unrestricted original arms.

## 3. From bounded to constant total density

Here is the continuity estimate we need. For uniformly bounded shifted colour kernels, altering them by $o(1)$ against products of three zero-one functions of the individual vertices changes every test under consideration by $o(1)$. The estimate is uniform over the original tables. Indeed the crossed projections change by $o(1)$ in cut norm, which suffices by §2. To replace one matched kernel first approximate **both** current crossed projections, including any original ones, to a fixed tolerance $\epsilon$ in cut norm by their averages on bounded vertex partitions. This is possible by splitting on a witnessing rectangle whenever the discrepancy exceeds $\epsilon$, raising the respective squared projection energy by at least $\epsilon^2$. The cost in (1) before and after the change is $O_C(\epsilon)$ by §2.

Expand the two step projections in rectangles. Per term, the other arm integrated on the relevant endpoint classes gives a unary function of $s$ bounded by $C$, even when it is an original matching. The two remaining endpoint restrictions are separate. Thus the change costs $o(1)$ for fixed $\epsilon$ against the postulated three-variable discrepancy. Let $\epsilon$ decrease after this comparison. Fixing the two endpoints of a sparse original arm without first doing the rectangle approximation would not give the needed uniform bound in $s$.

Approximate every bounded colour kernel in this three-variable discrepancy by its average on a common product partition, using the same energy increment with three witnessing sets. The class count is bounded at fixed tolerance. On each product class reweight the colour vector to sum to $\delta$, using any proportions on empty classes. The summed $L^1$ cost is the discrepancy in total mass on the partition, hence $o(1)$ at each fixed tolerance by [crossing uniform (4)](crossing-uniform.md). Let the tolerance decrease sufficiently slowly. This and the preceding continuity estimate prove the actual-to-model assertion.

## 4. Realizing the model, with the original colouring held fixed

Conversely approximate the desired vectors $\delta L_g$ on product partitions exactly as in §3. They already sum to $\delta$. Multiply their conditional colour proportions by $K_g$ instead of $\delta$. This changes all three-variable tests by $o(1)$ for fixed partitions of bounded size, uniformly over the partitions, by summing (4) of crossing uniform on intersections with their atoms. Again allow the accuracy to increase slowly. The resulting bounded splittings realize the target statistics up to $o(1)$ by §3.

The separation proof in [crossing integrals §3](crossing-integrals.md) is symmetric in the two **total** measures. In particular a splitting of $K_g$ can be matched on the list by a fractional splitting of $\nu_g$. For this direction the separating gap is bounded by the same discrepancy with the opposite sign. The sampling estimate there involves only the sum of the two masses. Round the fractional colours independently on actual entries, once per table. A list integral is a sum of at most $n^2$ independent bounded contributions of size $O(1/n^2)$. The exponential bound, or the Bernoulli argument of [crossing catalogue §2](crossing-catalogue.md) applied separately to each colour, and a union bound over $\exp(o(n^2))$ tests give $o(1)$ simultaneous error. Thus the same completion tests permit the reverse substitutions of §2. We never resample the colour of the same entry in different occurrences. This proves §1.

For tests involving only shifted entries the finite common probability-space formulation follows by using the vertex sets themselves in one direction. For the other, sample a type independently at each vertex from the prescribed model, then evaluate its prescribed probability vectors on the types. The model statistics on these finite vertex sets have the desired expectations up to $O(1/n)$ from repeated vertices. Two independent argument tuples share a vertex with probability $O(1/n)$, so variances are $O(1/n)$ as well. This works uniformly in the chosen type spaces. Section 4 then gives actual colourings.

## 5. Consequences and the missing test

For a mark of mass $\alpha=|A|/n^2$ on any one nonidentity shift, the number of ordered descriptions marked at all four slots is at least
$$
                          \big(\alpha^6/\delta^2-o(1)\big)n^3       \tag{2}
$$
in each orientation. Apply [independent profiles §4](independent-profiles.md) to the colour probability of mean $\alpha/\delta+o(1)$, with the mass factor $\delta^4$. Only $o(n^3)$ descriptions have coincident crossed labels. Indeed colour by a fair independent sign on each label. The resulting signed board has expected box fourth power $O(1/n)$, by the Latin property and the coincident-row or coincident-column terms. Its cut norm is therefore $o(1)$ in mean. In §2 replace just the two uncoloured arms by bounded kernels. The signed board at one cross now costs $o(1)$ in mean by the cut argument. The expected product of the two signs detects the coincidence. Other vertex collisions in a single table require identical matched entries, costing $O(n^2)$. Thus (2) also holds on exactly seven vertices.

There is also a formula with **three** original positions. Use any mark $A$ of mass $\alpha$ in $M$ for the first arm and both crosses, and any whole nonidentity shift for the second arm. If $B$ denotes the board of $A$ and $b_X,b_Y$ its degrees divided by $n$, (1) gives
$$
       \delta\,\mathbb E_{x,y} B(x,y)b_X(x)b_Y(y)+o(1)
                              \ \ge\ \delta\alpha^3-o(1).          \tag{3}
$$
For the inequality take logarithms of the two degrees under the uniform edge law when $\alpha>0$. Each mean log is at least $\log\alpha$ by convexity of $t\log t$, and Jensen gives the product bound. No uniformity of the mark is used. This step works equally well with an arbitrary other fixed partial Latin table carrying $A$.

For $\delta=1/2$ the [three-star construction](three-stars.md) in one colour satisfies the cut assumptions at all three pairs by [half cap §1](half-cap.md). Its original four-position count is $o(n^3)$ at all pivots, whereas (3) with the full original colour has limiting coefficient $1/16$. An estimate replacing even the last shifted arm by the original arm at cost $o(n^3)$ in general is therefore false. The example has actual witnesses. It leaves open a method aimed at a single witness.
