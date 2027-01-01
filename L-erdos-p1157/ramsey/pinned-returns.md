# Pinned returns and one model for all three pivots

[Provisional hand proof. Independent challenge requested.] The same 18-entry hypothesis as in [six steps §2](six-arm-returns.md) in fact gives the full joint conclusion of [lift profiles §§1,7](../lift-profiles.md) over group tables. No recurrence assumption is needed to compare profiles. The arbitrary block weight below requires a separate estimate. The unweighted total return argument alone would permit cancellation between starting fibres.

## 1. A four-step statistic

Use a full Latin lift of order $n=mh$ with group names $ij=\ell$, as in [bundled arms](bundled-arms.md). Take the **one-way** legal name words
$$
   \lambda=(a,b,c,d),\qquad d c^{-1}b a^{-1}=1,
$$
uniformly among $m^3$ choices. Draw a physical word $w$ uniformly in those four fibres, with replacement. Let $R_i(w)$ count the fixed points of
$L_{w_1}L_{w_2}^{\mathsf T}L_{w_3}L_{w_4}^{\mathsf T}$ starting in the row fibre $i$. Use the convention of following matrix entries from row to column. Then $\mathbb E_{w\mid\lambda} R_i(w)=1$ by the choice of the last letter. Put
$$
    S_{ij}(\lambda)=\mathbb E_{w\mid\lambda} R_i(w)R_j(w),\qquad
    \gamma=\mathbb E_{\lambda,i,j}|S_{ij}(\lambda)-1|.        \tag{1}
$$
In (1) the two starting **row** names are independent uniform, including repetitions. The absolute value comes after the physical word average but before averaging over the two starts.

For real unit-bounded physical vertex functions $U,V,J$ and any real unit-bounded function $\psi$ of the base cell, the discrepancy satisfies
$$
  \left|\mathbb E_\nu \psi U V J-\mathbb E_\mu\psi U V J\right|
       \le \gamma^{1/8}.                                        \tag{2}
$$
Here $\nu$ chooses an actual uniform triple and $\mu$ chooses a uniform base cell and three independent uniform physical points in its fibres. The expression is symmetric in the three axes, so a single choice of axes for (1) works for all applications of (2).

**Proof.** Multiply $L_z-C_{\bar z}$ entrywise by $\psi(\bar x,\bar y)$ to give $D_z$. The discrepancy squared is at most
$$
       \mathbb E_z \left(n^{-1}U^{\mathsf T}D_z V\right)^2
            =n^{-2}(U\otimes U)^{\mathsf T} B(V\otimes V),
       \qquad B=\mathbb E_z D_z\otimes D_z .
$$
There is **no transpose on the second factor**. The comparison matrix
$P=\mathbb E_\ell C_\ell\otimes C_\ell$ is a union of $m$ complete averaging blocks of size $mh^2$. Indeed $i_1 j_1=i_2 j_2$ specifies $i_2^{-1}i_1=j_2 j_1^{-1}$. Thus $PP^{\mathsf T}P=P$, $\|P\|_{S_4}^4=m$, and on the support of $B$ the value of $P$ is $m/n^2$. Pair with this third power between diagonal matrices of the two test tensors as in [bundled arms (5)](bundled-arms.md). The squared discrepancy is at most $(\|B\|_{S_4}^4/m)^{1/4}$.

At each of the four steps the base cell is fixed given the starting name and $\lambda$. Write $p_i(\lambda)$ for the product of $\psi$ on these four cells, counting repetitions. On this path the trace with the four centred operators equals $p_i(\lambda)(R_i(w)-1)$, by removal of the fibre-constant subspace. Nonclosing words contribute zero. Expanding the two simultaneous paths gives exactly
$$
   \|B\|_{S_4}^4/m =
    \mathbb E_{\lambda,i,j}p_i(\lambda)p_j(\lambda)
                            (S_{ij}(\lambda)-1) \ \le\ \gamma .   \tag{3}
$$
Indeed the unconditioned probability of closure is $1/m$ and there are $m^2$ pairs of starting names. This proves (2).

## 2. Sixteen entries suffice for (2)

Let $m,h\to\infty$ without a growth restriction. Assume the upper containment hypothesis of [six steps (3)](six-arm-returns.md) with $s\le16$, $\eta\ge0$. Then
$$
              \mathbb E_T\gamma
             =O\big(1/m+\sqrt{\eta+1/m+h^{-4}}\big).             \tag{4}
$$
Again no independence of the actual blocks is required.

Use the independent bijection comparison of that note, now with starting names pinned. In particular any positive expansion of $S_{ij}$ or $S_{ij}^2$ has expectation at most $1+\eta$ times its expectation in the comparison. The latter square uses **two independently sampled words in the same four name fibres**, each used for the same two starts. The number of required distinct triples in a summand is at most 16.

Call $(\lambda,i,j)$ good if the four name letters are distinct and $i\ne j$. The complement has probability $O(1/m)$, since each equality between two letters costs $1/m$ by solving the closure equation for a different letter. On good data let $w,w'$ be the two words. If they differ, some position has two different physical letters. Both are unique to their own word and position. Condition on all other permutations in the comparison. The two starts use different base cells at that step, and there are four independent uniform permutations left. The conditional expectation of the product of the four returns is exactly one. If $w=w'$, an event of probability $h^{-4}$, a single position gives two independent uniform permutations for the two starts, with both fixed-point second moments at most two. Hence on good data
$$
           \mathbb E_T S_{ij}^2\le(1+\eta)(1+3/h^4).             \tag{5}
$$
One must not apply this reasoning when only the **names** of the two words coincide but the physical letters at the chosen position agree.

On all data $\mathbb E_T S_{ij}=O(1)$. Indeed for a singleton physical letter the comparison gives a product mean at most two, also when the starts agree. The probability of no singleton, conditional on any fixed name word, is at most $3/h^2$ by the three pairings. Even the bound $R_i R_j\le h^2$ then suffices. Finally for every host and name word
$$
           \mathbb E_{i,j}S_{ij}=
           \mathbb E_{w\mid\lambda}(\mathbb E_i R_i(w))^2\ge1 .
$$
It follows that $\mathbb E[1_{\rm good} S_{ij}]\ge1-O(1/m)$, with the expectation now including the table. Expand the square of $S_{ij}-1$ on good data, use (5), and then Cauchy. Bad data cost $O(1/m)$ in the absolute mean. This gives (4), despite the purely one-sided input on containment.


## 3. Simultaneous profiles with a single refinement

Use the seven-tag experiment in [lift profiles §1](../lift-profiles.md). Its finite coordinates are the colour densities and the probabilities of every ordered four-colour pattern at each of the three pivots. A base cell has a conditional colour distribution depending on three tags. In a base square the matched cells share a pivot tag, the two crosses use fresh pivot tags even if they have the same base output, and there is a shared tag at each of the two row names and each of the two column names. All seven tags are independent before incidence is imposed. Repeated-position base descriptions can be dropped at cost $1/m$ per orientation. All palettes below have fixed size $q$.

**Claim.** Suppose $m,h\to\infty$, (1) is $o(1)$ for one orientation and the mixed moments of [six steps (1)](six-arm-returns.md) are $o(1)$ at each requested orientation, with a fixed return length at each. Use cyclic coordinates on $i j \ell^{-1}=1$, inverting the output name as appropriate. Then the profile sets of actual colourings and of the seven-tag experiment (any finite tag size) are at distance $o(1)$ in both directions, for the chosen orientations jointly. The same holds with probability tending to one under [six steps (3)](six-arm-returns.md) with $s\le18$ by §2 and the sixth-trace estimate in that note, simultaneously at all three pivots. The containment assumption is invariant under relabelling and exchanging the axes. Nothing depends on knowing the colouring before the table.

Here is a direct proof. The two successive endpoint approximations are those of [bundled arms §6](bundled-arms.md), and the pivot refinement is the list argument of [transitive lifts §4](../transitive-lifts.md). The absolute block estimate (2) permits conversion of all bounded triple frequencies in total variation. This will allow a single pivot refinement followed by an estimate on the dense crosses, with no stage selection.

### Crossed slots

For each colour and orientation let $M(x,y)$ be the actual colour indicator, viewing a cell from these two sides. Take the successive row and column approximations $P_X$ and $P$ of bundled arms §6.2 with tolerance $\tau$, separately for these indicators. Do not replace these particular $P$'s by new projections when making refinements. Form common endpoint partitions on all parts by taking the common refinement, above every name, of all partitions that have been used on that part. There are at most $K=K(q,\tau)$ classes per name. Each $P$ is measurable at these partitions and the base cell. By (12) of that note the two actual crosses in any statistic can be replaced by their respective $P$'s at total cost $4\sqrt{\tau+o(1)}$. This is an averaged statement, with the matched weights left entirely intact. Both assignments of the root are available since the mixed-moment hypothesis is invariant under exchanging the axes and using the opposite group.

### Matched slots

At a fixed pivot name $\ell$ and a base cell $e$ above that pivot (one per row name), write
$$
 f_{e,d,a,b}(z)=\Pr[\text{colour }d,\ \text{starting endpoint classes }a,b
                             \mid e,z],
$$
where $z$ is the physical pivot and the actual matched edge is uniform among the $h$ choices at $e,z$. The list has $mqK^2$ members, padded with zeros if necessary. Refine the partition on this pivot fibre so that for a uniform independent pair $s,t$ of list indices
$$
               \mathbb E_{s,t} |\langle f_s-Hf_s,f_t-Hf_t\rangle|
                            \le\lambda ,                         \tag{6}
$$
where $H$ averages on the refined classes. Indeed if this fails, some residual $f_t-Hf_t$ has mean absolute correlation above $\lambda$ with the other residuals. Split the current partition by that residual rounded to within $\lambda/2$ in $[-1,1]$. The mean squared projection energy of the list increases by at least $\lambda^2/4$ by Cauchy. It is at most one. This produces a bounded number $J=J(q,\tau,\lambda)$ of classes, starting with the existing partition. Each part is refined as pivot at most once and the **starting** endpoint classes in (6) do not change.

After the two crossed replacements, fix the two matched base cells and the four endpoint classes. Their contribution is the inner product of the two corresponding list entries multiplied by the two crossed coefficients. The pivot name is uniform and the two matched row names are independent uniform, giving exactly the list averaging in (6) on summing all classes and colours. Hence replacing both list entries by their projections costs at most $q^2 K^4\lambda$ per statistic. This calculation can include repeated base positions throughout, using independent matched draws given the common physical pivot.

### Independent tags

At each base cell $e$ and triple $\omega$ of **final** classes let $p_e(\omega)$ be its actual uncoloured frequency and $b_e(\omega)$ the product of the three frequencies. By (2), choosing the sign of each difference as the base weight,
$$
            \mathbb E_e\sum_\omega |p_e(\omega)-b_e(\omega)|
                     \le J^3\gamma^{1/8}=:\xi .                 \tag{7}
$$
Take as model colour probabilities the actual conditional colour proportions in each $e,\omega$, with any distribution when the atom is empty. The total absolute difference on the joint colour and class masses is then **exactly** the left side of (7). In particular all densities transfer. Tags here can be uniform in the actual fibres, read only through their final class.

In the matched calculation the projections $H f_s$ are conditional probabilities of the starting endpoint classes and colour given the final pivot class. The model uses the same marginal pivot-class frequencies at each cell. Thus the mean sum of absolute differences in the conditional probabilities, integrated against these frequencies, is at most $\xi$ by (7). For a matched pair the two projected laws multiply given this class. Telescoping their product, the other conditional probabilities sum to one and the crossed coefficients are bounded by one. This costs at most $2\xi$ under the original square normalization. No small class frequency is inverted in this estimate.

### Undoing the crossed replacements

Integrating the fresh pivot tag in a model cross gives a function $D$ of the two endpoint classes and the base cell. Let $R$ be the averaging operator on these final endpoint classes at each base cell. Then $\mathbb E_{x,y}|D-RM|\le\xi$ by (7), since the two endpoint marginals jointly have the same product law at the base cell in the actual and model experiments. Each crossed cell has uniform endpoint marginal in the model square, so the two changes between $D$ and $RM$ cost at most $2\xi$. Finally
$$
                     RM-P=R(M-P_X)+R(P_X-P).
$$
The first summand has $c_X$ at most $\tau$ and the second $c_Y$ at most $\tau$. Indeed $R$ is a product of two class averages with each partition depending on its own name alone, so on the tested rectangle its adjoint takes a product test to another product test. Both summands are unit-bounded. The intermediate field is $RP_X\in[0,1]$. In the independent model the matched arms are dense and one may use the dense version of [bundled arms (12)](bundled-arms.md). The two changes from $P$ to $RM$ on the two crosses cost at most $4\sqrt\tau$. This completes the replacement. In particular the total error per statistic is at most
$$
        4\sqrt{\tau+o(1)}+q^2K^4\lambda+4\xi+4\sqrt{\tau}+O(1/m).
$$
Take $\tau$ small, then $\lambda$ small after $K$, then the orders large after $J$. This gives the actual-to-model direction with **one** choice of probabilities for all statistics.

### Reverse direction

For completeness the argument of [lift profiles §7](../lift-profiles.md) applies with the one-sided cuts. Give the physical pivot labels independent fair signs and let $f$ on endpoint pairs be the sign of the actual output. The expected fourth power of the normalized bipartite box norm in each full block is at most $4/h$. Indeed a repeated row or column or one of the two diagonal equalities is necessary, each costing at most $1/h$ by Latin uniqueness. The cut norm on $X_i\times Y$ is at most the average of the individual block cut norms, each bounded by the box norm by two Cauchy inequalities. Thus $\mathbb E c_X(f)\le(4/h)^{1/4}$. Testing $f$ at both crossed slots and one on the two matched slots in bundled arms (12) proves that the proportion with identical crossed outputs is $o(1)$, by taking the expectation over the signs. This includes the repeated descriptions.

Given any finite tag model, sample an independent tag at every physical vertex and a colour independently at each actual cell conditional on these tags. On descriptions with seven different physical vertices the expectation is exactly the model statistic conditional on the corresponding base square. Every base description has exactly $h^3$ lifts. Repeated positions and coinciding crossed labels cost $o(1)$. Two independent physical descriptions meet in a vertex with probability $O(1/n)$ by uniformity of each slot. All statistics therefore have variance $O(1/n)$, uniformly in the chosen model and tag size. The same holds for the densities. There exists a realization within $o(1)$ in all the finitely many coordinates, which proves the other direction of the claim.


## 4. Thresholds, near-full palettes and exactly seven vertices

Here is a quantitative version of the trimming argument of [lift profiles §6](../lift-profiles.md). Let $\mathcal A$ be a nonempty set of the available orientations, $a=|\mathcal A|$, and $q$ the number of genuine colours. Allow one further colour for holes. For a table $H$ put $b_H(t)$ equal to the minimum **sum** over genuine colours and orientations in $\mathcal A$ of the ordered monochromatic square densities when at least fraction $t$ of the cells are genuinely coloured. Include repeats. Write $G$ for the name table and $T$ for the lift.

Under §3, for fixed $0\le t\le1$, $0<\theta<1$ and $\varepsilon>0$ with $u=t-aq\theta-\varepsilon\ge0$,
$$
        \theta^2 b_G(u)-o(1)\ \le\ b_T(t)\ \le\ b_G(t).           \tag{8}
$$
In particular on any subsequence $b_T(t)\to0$ if and only if $b_G(t)\to0$. This comparison does not assert equality of the profiles with ordinary base colourings when repeated outputs have positive mass.

For the upper bound pull a base colouring back, with exactly $h^3$ lifts per description. For the lower bound use the simultaneous model of an extremizing colouring of $T$, and sample one independent tag per base vertex, then one colour at each base cell conditionally independently. For a genuine colour $d$ and orientation $p$, let $P_e^{p,d}$ be its model probability after averaging just the $p$-tag, given the other two tags at $e$. Keep colour $d$ only when $P_e^{p,d}\ge\theta$ in **every** $p\in\mathcal A$, otherwise give the cell the hole colour. For fixed $p,d$ the expected discarded fraction from that test is at most $\theta$, by conditioning on the two tags. The remaining coverage is at least $t-aq\theta-o(1)$ in expectation. It concentrates with variance $O(1/m)$ because two independent base cells meet in a vertex with probability $O(1/m)$. Thus it is at least $u$ with probability tending to one.

For a nontrivial base pattern in orientation $p$, keep only the original colour probabilities on its two matched slots and the threshold indicators for $p,d$ on the two crosses. This increases the probability of a retained monochromatic pattern, conditional on the tags. Each threshold indicator is at most $P_e^{p,d}/\theta$. The two crossed factors now use no pivot tags. Even when their base outputs agree, the resulting integral is exactly $\theta^{-2}$ times the seven-tag colour probability, with the two factors interpreted as upper bounds. The two matched slots share their pivot tag. The other four vertex tags are distinct independent variables. Summing and charging the repeated positions by $O(a/m)$ gives (8).

For the equivalence at the same $t$, assigning genuine colours to an extra fraction $v$ of cells costs at most $4av+O(a/m^2)$ in summed count by the slot marginals, allowing rounding. Therefore $b_G(t)\le b_G(u)+4a(t-u)+O(a/m^2)$. First take the limsup with $\theta,\varepsilon$ fixed and then send them to zero. At $t=0$ the assertion is immediate. The same inequalities imply equivalence of a strictly positive liminf on either side. For $q=1$ the result transfers even a prescribed density threshold, using just the input there. The lower bound also holds when one counts only descriptions on seven distinct physical vertices in the lift, by §3. Bounded ordering multiplicity suffices to pass from a positive density to $\Omega(n^3)$ distinct unordered sets.

**Example.** For groups of bounded nilpotency class and fixed $q$, [nilpotent palettes §2](nilpotent-palettes.md) supplies a positive lower bound at some $t<1$ on the base in any prescribed orientation. The base input uses [Bergelson–Leibman, Theorem 0.22](https://people.math.osu.edu/bergelson.1/NilGPHJ.pdf#page=5), whose statement was rechecked. To identify the square directly, take rows $x,xg$ and columns $y,yg$ in coordinates with output $yx^{-1}$. The diagonal products agree. This convention is obtained from the group product by swapping the inputs and inverting one. Trivial $g$ costs $1/m$. Thus for a sufficiently small fixed hole fraction the lifted palette has cubic monochromatic counts on exactly seven vertices, with no bound on relative growth in the random application. This is a four-cell consequence. The profile argument does not lift the longer word patterns of that note. No unrestricted group density theorem is used or inferred.

## 5. Checks and scope

[Exact checker](check_pinned_returns.py) computes $B$ with arbitrary signed base weights and takes its fourth trace directly. The second calculation enumerates physical rectangles by their starting name and output word. Across seven lifts including $S_3$ and $D_8$, all 28 signed trace identities and signed vertex inequalities pass. There are 48,870 pinned pairs, 24,400 good pairs and 12,748 negative covariances. Thus replacing signed covariances by their total without the extra estimate would need justification. The checks do not prove the uniform asymptotics. This note uses the independent-tag experiment of the other local session. The inputs specific to this route are the return tests in §§1–2 and [six steps](six-arm-returns.md), and the direct conversion with a single refinement. The 16-entry bound is for (2) alone. The simultaneous claim as proved here uses 18.
