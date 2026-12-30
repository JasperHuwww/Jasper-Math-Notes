# Arbitrary shared centres on symmetric comparisons at subcubic count

[JOINT PROOF, provisional hand proof] The minimum covering argument and component selection are from the parallel Ramsey thread's [constant-centre proof](ramsey/component-packing.md). We give the details used here independently. The new completion in §3 allows **arbitrary** centres depending on the pivot and row. It does not require the reverse comparison to determine the forward one on every row.

## 1. Statement

Use one partial Latin square $E$ at half density with $N=o(n^3)$ as in [comparison classes §1](comparison-classes.md). We have all shadow cuts and all three flips. Write $M_i v(x)=1_{A_i}(x)v(P_i x)$ for the matching at $i\in Y$. At a uniform pivot $i$ and uniform probe $k$, suppose a symmetric graph $D$ selects comparisons
$$
           f(x,k)=c_i(x)s_{ik}h(k,P_i x)
                    \quad (x\in A_i,\ D(i,k)=1),                   \tag{1}
$$
apart from $o(n^3)$ errors. All multipliers are signs. In particular $c_i(x)$ can vary with $x$ but must be shared between the probes. Then
$$
                            \mathbb E_{i,k}D(i,k)=o(1).            \tag{2}
$$

The inputs on frames and smoothing are [transport obstruction §§2–4](ramsey/transport-obstruction.md), [weighted grid §§1–3](ramsey/weighted-grid.md) and [tensor packing §§2–3](tensor-packing.md). Only the frame construction, not the trace hypothesis on the original matchings, is required from the first input. We use [angular blocks §2](ramsey/angular-blocks.md) for a step approximation. It is enough here to have step entries in $[0,1]$. Neither the strict comparison bounds nor an angular factor theorem are needed.

## 2. Selecting two fixed families of components

Suppose instead that the edge density of $D$ stays positive. We can start with minimum degree at least $\delta n$ on a linear-sized set $Y_0$ and zero degree outside it. Delete vertices of smaller degree in sequence, losing at most $2\delta n^2$ ordered edges. Here $\delta$ is sufficiently small and fixed. We still denote the resulting graph by $D$.

Use nested finite partitions of the label axes as in angular blocks §2, respecting $Y_0$. Write $P$ for the slowly refined conditional mean of $D$ without clipping. Pass to subsequences throughout. We recall the precise facts used. The rectangle distance from $P$ to $D$ is $o(1)$ in probability units. At any fixed accuracy, outside an arbitrarily small fixed fraction of probes the columns of $P$ admit a bounded $L^1$ net. This follows by the nested energy bound (3) there. For $L=P$ or $D$ let
$$
 J_k^L(x,z)=\sum_i L(i,k)1_E(x,i,z),\qquad
 R_k^L=(\operatorname{Id}+J_k^L(J_k^L)^*)/2
$$
as integral operators in probability norms. For any common input $0\le g\le1$ independent of $k$, and every fixed integer $b\ge1$,
$$
       \mathbb E_k\|(R_k^P)^b g-(R_k^D)^b g\|_1=o(1)               \tag{3}
$$
uniformly over $g$. This also holds averaged over any family of inputs indexed independently of $k$. The proof telescopes with the $P$ prefix approximated using a fixed coarser partition before testing the cut at each remaining step.

The kernel $J_k=J_k^P$ is bounded by $G$. Both margins equal $d_k/2+o_{L^1}(1)$ uniformly, where $d_k=\mathbb E_i P(i,k)\ge\delta$ on $Y_0$, by the two cuts at the label axis. We need the following finite selection. There are two linear-sized sets $A,B\subseteq Y_0$, a positive density of $D$ edges between them, and a fixed partition into paired components of $X,Z$ for each side, such that:

1. All probes on a given side have negligible $J_k$ mass outside their side's matched rectangles. The two parts of each component have the same limiting size, at least $\delta$ in probability units.
2. On each component $U\times V$ of that side, the two-step kernel $T_k=J_k J_k^*$ has uniformly positive mass across any cut of $U$ whose two sides have fixed positive lower size in the full denominator. The positive bound can depend on that lower size.
3. For $k\in A$ and $U,V$ one of the $A$ components, the total number of errors of
$$
         1_U(x)=1_V(P_i x) \quad (x\in A_i,\ D(i,k)=1)
                                                                    \tag{4}
$$
is $o(n^3)$ summed over all $i,k,x$ with $k\in A$. Likewise on $B$.

Here is a justification of the uniformity in this selection. Every single sequence of probes in $Y_0$ admits a subsequence and maximal component partitions with properties 1 and 2 along that subsequence. Use [weighted grid §4.2](ramsey/weighted-grid.md). Matching the two margins gives the equal sizes, and the $G$ cut gives the lower bound $\delta$. To split a two-step cut of negligible mass, assign the opposite points to the larger of the two received masses, obtaining a further paired partition. Thus at most $\lfloor1/\delta\rfloor$ parts are possible. Initially take one part if necessary.

For a simultaneous choice, for each probe and each possible number of parts record the minimum off-block mass among paired partitions with all sides of size at least $\delta n/2$. Record one if impossible. For each of these finitely many statistics, by extracting limiting distribution functions one can choose a single tolerance $\epsilon_n\downarrow0$ slowly so that, outside an arbitrarily small fixed fraction, each minimum is either at most $\epsilon_n$ or above a fixed positive constant $\lambda$. Indeed on the positive part of each limiting law choose a continuity point $\lambda$ losing arbitrarily little mass near zero, and retain the limiting atom at zero by a slow diagonal. Choose a minimizing partition with the largest eligible number of parts for each surviving probe. The sequence argument just given now proves 1 and 2 uniformly on these probes for their **individual** partitions. If a fixed-size cut failed, on a subsequence it would give a further split with limiting sides at least $\delta$, contradicting the gap to $\lambda$.

Group these probes by sufficiently close $P$ columns in $L^1$ using the bounded net, discarding another arbitrarily small fraction. Within a group the individual partitions actually agree up to permutation and $o(n)$ points. To see this take two probes $k,k'$ and form the kernel using $\min(P(\cdot,k),P(\cdot,k'))$. It has degree parameter at least $\delta/2$ if the net is fine. It preserves both partitions up to negligible off-block mass, hence their common refinement by **ordered pairs of names**. By the same margin and ambient cut argument every nonvanishing part of the refinement has limiting size at least $\delta/2$. A nontrivial split of either original component would therefore have both sides at least $\delta/3$ for large orders. The two-step kernel of the minimum has negligible crossing mass there. Its $L^1$ difference from either original two-step kernel is at most twice the $L^1$ column distance by contraction and Latin uniqueness. Choose the net error below one tenth of the uniform lower bound in 2 at $\delta/3$, as well as below $\delta/8$. This rules out the split. The argument along any contrary sequence proves the asserted uniform agreement. Taking one representative partition in each group preserves 1 and 2.

Only boundedly many groups remain and the losses can be fixed small enough that positive edge density remains. Pick two groups carrying positive edge density and prune the bipartite graph between them to positive minimum degree on each side, say $\gamma n$, allowing copies of the same group. Call the retained sets $A,B$. The **original** graph after the first pruning is used in (3) and for the propagation on each side. Finally for a fixed representative partition the left mismatch in (4) integrated over $x$ with its domain mask is a bounded function of $i$ alone. The cut distance transfers its mean against the probe set from $P$ to $D$. This proves 3, with uniform errors per surviving probe after removing $o(n)$ of them and decreasing $\gamma$ if necessary.

## 3. Completing an entire comparison from the active rows

We describe the argument with $i\in A$ acting first as a probe, and $k\in B$ as a pivot, but later reverse their roles. We can make all individual errors involving one prescribed member of $A$ or $B$ uniformly small by deleting $o(n)$ labels first. This includes (1) in both roles, (4) as a probe, and the angular errors with one label prescribed. We retain degree at least $\gamma n$ across the two sides. Take an $A$ component $U\times V$. All distances on $U,V$ below count disagreements divided by $n$.

Suppose two labels $i,i'\in A$ have at least $\sigma n$ common neighbours in $B$, for fixed $\sigma>0$. If their $f$ columns on $U$ are sufficiently close at a fixed tolerance then they are $o(1)$ apart there, and for some sign $a_{ii'}$ their $h$ rows are $o(1)$ apart on $V$ after this reorientation. Indeed on a shared pivot $k$ the signs $c_k$ cancel and
$$
      f(x,i)f(x,i')=s_{ki}s_{ki'} h(i,P_k x)h(i',P_k x)
$$
on the restricted matching from $U$ to $V$, in negligible error in the full denominator. These matchings retain the two mask cuts at factor $1/2$ on the shared pivots, by (4) for $i$ and the original cuts. Explicitly one may test any fixed discrepancy sets in $U$ and $V$ with any weights on the shared pivots, with $o(1)$ error uniform over the chosen pair. Thus if $p$ is the $U$ distance and $q$ the smaller of the two oriented $V$ distances, each scalar class has mass times its corresponding distance difference $o(1)$, just as in [comparison classes §2](comparison-classes.md). For $p\le\delta/10$ the larger-distance orientation has negligible mass and $q=p+o(1)$. All but negligible transported discrepancies land in the smaller discrepancy set. By injectivity in $k$ their mass is at most $pq$. Hence $(\sigma/2)p\le p^2+o(1)$, proving the assertion for $p\le\min(\delta/10,\sigma/4)$.

We now take such an $i,i'$ and put $a=a_{ii'}$ and $S_i=B\cap D_i$. For **every** $k\in S_i$ we wish to use the same scalar $s_{ik}$ at $i'$, with new centre $a c_i$ on $U$. The following claim is in aggregate over $k\in S_i$, uniformly for the pair:
$$
 \frac1{n^2}\sum_{x\in U\cap A_{i'}}\sum_{k\in S_i}
    1_{\{f(x,k)\ne a c_i(x)s_{ik}h(k,P_{i'}x)\}}=o(1).            \tag{5}
$$
This uses no selection of $i'$ by those $k$ individually. Remove $x\notin A_i$ at cost $o(1)$ by closeness of the two $f$ columns on $U$. On $x\in A_k$ the flips at the common row give
$$
 h(k,P_{i'}x)=-h(i',P_k x)
             =-a h(i,P_k x)=a h(k,P_i x)
$$
up to negligible aggregate error. The middle step uses (4) for $i$, since $D(k,i)=1$ by symmetry, and injectivity of $P_k$ into $V$ off its errors. Thus (1) proves (5) on the active $k$ positions.

To fill the remaining positions, put $b(x,k)=a c_i(x)s_{ik}h(k,P_{i'}x)$. On the retained rows, by cut of $H$ and injectivity of $P_{i'}$,
$$
       \mathbb E_x1_{U\cap A_i\cap A_{i'}}(x)
         \left|n^{-1}\sum_{k\in S_i}b(x,k)\right|=o(1).
$$
The identical estimate for $f(x,k)$ uses the cut of $F$. The sums are over a **common** $S_i$ at a fixed pair $i,i'$, and the $k$ multiplier is independent of $x$. On $F(x,k)=1$, $b-f\le0$ and its total absolute error is negligible by the active argument. On $F(x,k)=0$, $b-f\ge0$. The two centred sums therefore bound the remaining absolute error as well. This proves (5). In particular there is no need to identify the original centre $c_{i'}$ with $c_i$ or determine any reverse scalar relation between $s_{ik}$ and $s_{ki}$.

## 4. Choosing a common covering scale

Put $\sigma=\gamma^2/2$ and choose a fixed positive Hamming radius $\epsilon_0$ such that $2\epsilon_0<\min(\delta/10,\sigma/4)$. Fix also $0<\beta<\gamma\delta/100$. For each of the two sides and each of its components take the minimum number of balls of radius $\epsilon_0$ needed to cover at least $\beta n$ of that side's good labels in their $f$ columns restricted to the given row component. We allow arbitrary sign centres and the distance denominator is $n$. Let $M$ be the **minimum over both sides and all their components**. Swap names if necessary to attain it on $A,U$. The cut of $F$ implies $M\to\infty$, since a single such ball contains $o(n)$ labels, by testing each half of its centre separately.

Assign the covered labels to the $M$ balls. In each ball choose a maximal list of labels with fewer than $\sigma n$ pairwise common neighbours in $B$. Its size is at most a fixed $L$ by Cauchy, as in comparison classes (8). Assign all labels in that ball to one of these references having at least $\sigma n$ common neighbours with them. A reference can be assigned to itself. Each group is $o(1)$ in diameter on $U$ by §3. Discard groups of size below $\beta n/(2LM)$, leaving a union $J$ of at least $\beta n/2$ labels. The references need not themselves be retained. By (5), on every group $C$ in $J$ the same comparison set $S_C=S_i$ and scalar vector $s_{ik}$ of its reference $i$ work throughout, after using the new row centres on $U$. Each $S_C$ has size at least $\gamma n$.

Write $\Pi$ for the averaging projection in the **pivot label** axis on these groups, zero off $J$. Average the unsigned matrices $1_U M_j$ and the newly signed matrices $1_U\operatorname{diag}(a_{ij}c_i)M_j$ within each group. Here $1_U$ is the output projection, $j$ the varying label and $i$ its reference. Denote the two averaged families by $C_j^0,C_j^1$, zero outside $J$. The unrestricted fourth traces on the output side for both families are $o(M)$ by [weighted grid §§1–2](ramsey/weighted-grid.md). Indeed the entry scale of the smoothed kernel is at most $2LM/\beta$. The branch sign is $f(x,j)$ on $U$ with arbitrary extension off $U$. Both row slots of an angle are in $U$ because of the projection. Thus the vanishing diameter needed in its (4) is precisely the diameter on $U$. The discarded rows never occur. Use that result with the label and row axes permuted, and absolute-value domination for the signed family.

## 5. Compression and return to the opposite side

By [crossed spectrum §6](ramsey/crossed-spectrum.md) both averaged families have a common output subspace $W\subseteq L^2(U)$, extended by zero, of dimension $o(M)$ such that
$$
       \sup_{\|y\|,\|v\|\le1,\ y\perp W}
                       \mathbb E_j|\langle y,C_j^e v\rangle|^2=o(1)
                          \qquad(e=0,1).
$$
One may use the greedy construction directly with output tests supported on $U$. Fix any degree $p\ge1$. For an ordered tuple of $p$ probes in $B$ take $u$ equal to the product of their $f$ columns, $v$ the product of their $h$ rows. Retain all groups whose $S_C$ contain the tuple. On their union $J'$ apply (5) to the product and average within groups, using Jensen after the sign product. This yields
$$
       1_U\left(\sum_l\Pi_{jl}1_{A_l}\right)u
                  \ \simeq\ s_{j,\mathrm{tuple}}\, C_j^{p\bmod2}v
                       \qquad(j\in J')
$$
in vanishing squared error averaged in the full denominators for $j$ and the tuple. The scalar is the product of the reference scalars and is constant within each group. Pair with the normalized residual of $1_U u$ off $W$, taking zero if the residual is zero. On averaging over $j\in J'$ in the full denominator the right side is $o(1)$ uniformly, and on the left the mask sum equals $\sum_{l\in J'}1_{A_l}/n$ because $J'$ is a union of whole groups. By cut in operator form the left pairing is
$$
              (|J'|/(2n))\operatorname{dist}(1_Uu,W)+o(1)
$$
uniformly. Hence the average of this weighted distance tends to zero, also with squared distance. By a slow diagonal there is a single $S=S_C\subseteq B$ of size at least $\gamma n$ on which the products have vanishing average squared residual in every fixed degree.

Transpose these product arrays. By the frame part of transport obstruction §§2–4 for the original comparisons and [tensor packing (3)](tensor-packing.md), at every fixed positive tolerance all but an arbitrarily small fixed fraction of rows in $U$ admit an $o(M)$-ball cover on $S$. To spell out the normalization, the dictionary and frame on $S$ apply to the entire row set, and their exceptional row fraction can be fixed arbitrarily small before restricting to $U$. The tensor row spans have rank $o(M)$ with vanishing squared error summed on $U$ in probability units. Delete rows in $U$ with nonvanishing individual errors in the finite degrees needed at the chosen tolerance and apply the finite packing inequality to a maximal separated set. The integer $M$ enters only through the ranks, not through the size of the dictionary.

For typical $t$ the seed $T_t S$ of rows matched into $S$ has size at least $\gamma n/3$, by the range cut of $H$. Thus it hits some row component $U'$ of the **opposite side $B$** in at least $\gamma\delta n/3$ positions. On such a component the expansion in §2 gives a fixed $b$ and $h_0>0$ such that for every $k\in B$,
$$
          (R_k^P)^b 1_{T_t S} \ge 2h_0
$$
on $U'$ except on a fraction at most $\epsilon_0/8$ in the full denominator. Indeed grow the superlevel sets inside $U'$ by the lazy two-step operator. Until the complement is small, every step has at least a fixed positive crossing mass. Retain the old set at half the threshold and gain a fixed positive number of points in probability units at a fixed fraction of the old threshold by boundedness of the kernel of $T_k$. This takes a fixed number of steps. Uniformity uses only the fixed starting and terminal fractions. By (3) the same lower bound with $h_0$ in place of $2h_0$ holds for $R_k^D$ up to an $\epsilon_0/4$ exception for all but $o(n^2)$ pairs $t,k$. The set $S$ was fixed before drawing $t$.

Now the transposition at $t$ maps the rows $x\in U$ with $k=N_t x\in B$ into columns on $T_t S$. Their number averaged over $t$ is $|U||B|/(2n)+o(n)$ by cut of $F$. Choose the exceptional row count in the strip cover below $\gamma\delta n/100$. There is a typical $t$ with at least $\beta n$ distinct such columns still covered at their source rows, with $o(n)$ flip errors each and satisfying the preceding propagation estimate. A strip centre $q$ gives column template $-q(N_t y)$ on $y\in T_t S$ by the flip. The full-denominator mismatch there can be made smaller than any prescribed fixed $\xi>0$, by fixing the strip tolerance after $b,h_0$ are known.

Finally use the signed operator of [weighted grid §4.1](ramsey/weighted-grid.md) on independent words of length twice a binomial $(b,1/2)$ variable, alternating matchings and inverses. Start at the seed with this template. As a map from scalar functions on words to functions of the terminal row, its kernel is the partial pullback of that template times the product of the row multipliers along the path. It is independent of $k$ and bounded by one. Against the product of the original selection bits and scalar signs for $k$ it gives
$$
       f(\cdot,k)(R_k^D)^b1_{T_t S}
$$
up to probability $L^2$ error $2\sqrt{\xi}+o(1)$, by the individual comparison error and injectivity at each step. The image of the unit ball has a bounded net at any fixed tolerance by the Hilbert–Schmidt bound. With $\xi$ and that tolerance small enough in terms of $h_0,\epsilon_0$, the signs of its net points approximate all corresponding columns on $U'$ within Hamming radius $\epsilon_0$ in the full denominator, using the lower bound outside the $\epsilon_0/4$ exception. There were $o(M)$ original templates. We have covered at least $\beta n$ labels on $B,U'$ by $o(M)$ balls, contrary to minimality. This proves (2).

## 6. Consequences and limits

A direct version allows auxiliary randomness $w$ with uniform pivot $i$. Use a centre $c_w(x)$ and selection $D(w,k)$ as in [comparison classes (3)](comparison-classes.md), and put $\lambda_{ik}=\mathbb E[D(w,k)\mid i]$. Then
$$
                      \mathbb E_{i,k}\lambda_{ik}\lambda_{ki}=o(1).
                                                                    \tag{6}
$$
Indeed choose $w_i$ independently in the conditional laws and mark distinct pairs in both directions only if each accepts the other. The expected density is the left side up to $1/n$, and expected error is negligible. Positive limiting density would give a deterministic positive-density instance of §1 by discarding choices of nonvanishing error. In particular any fixed finite number of allowed centres at each pivot obeys the same conclusion for the symmetric part of the union. Neither independent probes conditioned on success nor symmetry of the original scalar signs are assumed.

Write $u_{ik}(x)=f(x,k)h(k,P_i x)$ on $A_i$. This removes **both** trace conditions in [tensor packing §1](tensor-packing.md) for its two specified families, throughout the half regime at $N=o(n^3)$:

* For constant centres the opposite order has the reverse sign in mean on a near-extreme set by [link matchings (1)](link-matchings.md). Thus even a one-way family of near-constant $u_{ik}$ is negligible in the iterated limit of vanishing errors. This also follows from the parallel proof [component packing](ramsey/component-packing.md).
* Let a positive-density list of **unordered** triples $\{i,j,k\}$ require, at each of its three pivots, equality up to arbitrary scalar signs of the products for the other two labels, with $o(n^4)$ errors in the full denominator. Fix a $j$ with a positive-density slice and $o(n^3)$ errors. On that symmetric slice of $(i,k)$ take $c_i=u_{ij}$ and $c_k=u_{kj}$, with arbitrary extensions off their domains. This contradicts (2). In fact it suffices to have the two comparisons at $i,k$ on an ordered list, without the third at $j$, by symmetrizing the slice.

By [triangle overlays §1](triangle-overlays.md) the second consequence implies
$$
                            t(K_3,\mathcal D)=o(1)
$$
whenever the first loads on $\mathcal D$ stay away from zero in probability on both types of pivots. This is now valid at subcubic count without a spectral rate. For a graph of small unsigned reversal counts, the implication **to the first-load hypothesis** still uses $N=O(n^2)$ in the cited proof. In particular this does not exclude a dense bipartite graph of bad pairs, nor does (6) exclude a one-way selection for general centres. Neither a strict occupancy gap nor unrestricted BES follows here.

## 7. Finite checks

[DATA, 2026-12-28] [Finite checks](code/check_codex_symmetric_centres.py) with seed 12226 passed on 11,904 systems, with 511,912 active comparisons, 154,240 completed rows, 207,116 reverse cancellations and 4,445 group products. These check the finite accounting in §§3–5. The asymptotic component selection and packing arguments are hand proofs.
