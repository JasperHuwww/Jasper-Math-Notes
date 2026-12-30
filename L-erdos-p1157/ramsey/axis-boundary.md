# Weighted group scores at the three-score boundary

[JOINT PROOF, provisional hand proof for independent audit] The main input is p1157 [group scores §§2–3](../group-scores.md). Its inverse-moment argument also applies to the diffuse conditional distributions of [private probes §2](private-probes.md). This removes the positive tolerance in [axis saturation (1)](axis-saturation.md) in the qualitative limit. The two numerical positive-power bounds there remain separate.

**Continuation.** [Rare strips §§4–5](rare-strips.md) excludes the whole boundary list under just one vanishing centre count, with explicit quantitative versions in [ordered conflicts §§4–5](ordered-conflicts.md). The posterior law in §2 below is still used.

## 1. Statement

Use [axis saturation §1](axis-saturation.md), initially without a centre assumption. Take **any** sequence of weighted sublists of missing-tip triangles with weight $\Omega(n^3)$, occurrence weights at most one, whose own maximum tip weight is at most $v_*^{o(1)}$. Suppose
$$
      \mathbb E_{\rm list} S\to1,\qquad S=|Q_X|+|Q_Y|+|Q_Z| .
$$
By [axis probes (1)](axis-probes.md), $\mathbb E_{\rm list}|S-1|\to0$ and each absolute score tends to $1/3$ in probability. Both conclusions pass to every sublist of positive original weight.

If $K_\sigma^Y=o(1)$ for either one fixed sign, then
$$
 \boxed{\quad \lim_{\epsilon\downarrow0}\limsup_n
            \mathbb P_{\rm list}(d_{bs}\ge-\epsilon)=0 .
 \quad}                                                         \tag{1}
$$
In particular the total list weight divided by the full original occurrence count $M_0$ has upper limit **strictly below $1/2$**. No common numerical gap for all sublist densities is asserted in (1). The test $d_{bs}$ concerns the actual occurrence, not just its tip.

Equivalently for the exclusion in (1), a positive original weight of such occurrences with $d_{bs}\ge-o(1)$ forces **both** $K_+^Y,K_-^Y$ to have positive lower limits along those orders. We need only the respective signed baseline errors on the selected sublist to be small for the contradiction. The statement says nothing about the unconditional abundance of near-boundary scores.

## 2. Weighted version of the group score argument

At the first part take data $U$ giving a law $\mu_i$ on rows, with marginal row atoms $O(1/n)$ and conditional atoms at most $\lambda=o(1/R_0)$. Write
$$
    p(b)=\sum_i\mu_i F(i,b),\qquad q(z)=\sum_i\mu_i G(i,z).
$$
Use the joint law of the data and a uniform independent vertex on the indicated side for a vertex average. Suppose the two vertex averages of $(2p-1)^2,(2q-1)^2$ sum to $2/3+o(1)$. Then
$$
         \mathcal L(p)\ \Longrightarrow\ {\rm Unif}[0,1],
                \qquad \mathcal L(q)\ \Longrightarrow\ {\rm Unif}[0,1].
                                                                    \tag{2}
$$
The data need not be a partition. This assertion makes no deduction about the rank of the original matrices from the number of data values.

Here is a proof specifying the changes to group scores. Both energies tend to $1/3$ by [axis probes (2)](axis-probes.md). Give every actual cell $(i,b,z)$ mass $\mu_i/n$ at the datum, integrate in $U$, and divide by total mass $1/2+o(1)$. In this edge law $P=\mathbb E p$ and $Q=\mathbb E q$ both tend to $2/3$ by size biasing. Draw $i'$ independently from the law at the same datum. Write $a,d$ for the probabilities of $00,11$ in $(F(i',b),G(i',z))$. Then
$$
                    a=1-P-Q+d,\qquad 2d\le P+o(1),\quad 2d\le Q+o(1).
$$
For the first inequality compare the two crosses at $b$ on two active rows. Symmetry gives the factor two, while coincidences and double positives cost $O(\lambda R_0)=o(1)$ by [fresh flip (3)](../fresh-flip.md) and the product atom bound. The other inequality uses $z$. Hence $a=o(1)$ and the two comparisons are tight. In particular two active rows have complementary crosses in each experiment up to negligible probability, since the total double-positive error vanishes.

At fixed $U,b$ give the active rows their weights $\mu_i$ of total mass $p$. Orient $i$ to $i'$ if the other row misses $P_b i$, on complementary pairs, and orient the other unordered pairs arbitrarily. Write $j_i$ for the total outgoing weight. Then $j_i=1-q(P_b i)+o_{L^1}(1)$ in the edge law. Missing rows outside the active set cost exactly the $00$ probability. The other errors have just been bounded.

For clarity the weighted convex comparison has an exact proof. Use $r_i=j_i+\mu_i/2$. For any subset $D$ of the active set, internal pairs and the half diagonal give
$$
                  \sum_{i\in D}\mu_i r_i\ge\mu(D)^2/2,
$$
with equality for the full set. Hence for $0\le t\le p$,
$$
       \sum_i\mu_i(t-r_i)_+\le \sup_{0\le x\le p}(tx-x^2/2)
                     =t^2/2=\int_0^p (t-x)_+\,dx .
$$
By equality of the first moments and linear interpolation this proves domination for any continuous convex function of the score. The half diagonal changes a score by at most $\lambda/2$. At $p=0$ there is no edge mass. At $p>0$ the conditional law of the row in the edge experiment at $U,b$ is exactly $\mu_i/p$ on the active set.

In subsequential limits write $\mu_p,\mu_q$ for the vertex laws, $\nu_p,\nu_q$ for the edge laws. Then $d\nu_p(t)=2t\,d\mu_p(t)$, and likewise on the other side. With $T$ taking the law of $X$ to that of $1-VX$ for independent uniform $V\in[0,1]$, we have
$$
               \nu_q\preceq_{\rm cx} T\nu_p,\qquad
               \nu_p\preceq_{\rm cx} T\nu_q .
$$
Indeed use the convex comparison on $1-r_i$ in the first orientation, and transpose for the other. The operator preserves convex order by affinity and contracts mean absolute distance under common uniforms by a factor $1/2$. Its fixed law $\beta$ has density $2t$ by direct integration. Iterating gives $\nu_p,\nu_q\preceq_{\rm cx}\beta$ separately.

Neither vertex law has an atom at zero by [hidden centres (7)](hidden-centres.md) applied to each sign, or by fresh flip (5). Thus each edge law has inverse first moment exactly two **in the limit** by the size bias identity. This equals the inverse moment of $\beta$. The representation
$$
           1/x=2-x+\int_0^1(t-x)_+\,2t^{-3}\,dt\qquad(x>0)
$$
forces equality of every hinge integral by convex order, nonnegativity and continuity on the open interval. Hence both edge laws are $\beta$, proving (2). There was no exchange of a finite inverse moment with a limit.

## 3. A strict disagreement cost

Suppose (1) fails. Restrict on a subsequence to $d_{bs}\ge-o(1)$ retaining positive original weight and then to a fixed sign pattern for the scores. The considered score at $Y$ is positive in the limit by the baseline under $K_\sigma^Y=o(1)$. Run [axis saturation §§2–3](axis-saturation.md) with $\eta=\gamma=0$, with the normalized selected law and a fixed profile accuracy $\zeta$. Use any fixed admissible observation parameters. At zero normalized information the informative residuals already vanish without sending those parameters to their endpoints. For the history at $A$ both incident energies tend to $1/3$ by its (5). Equation (2) applies after the likelihood trimming at the chosen prefix. The trimmed input-data law changes by $o(1)$ in total variation and the means by $o(1)$ in integrated absolute value, preserving saturation and the limiting distributions. Thus with $u=u_{XZ}(z)$, $L=g(A,z)$, $y=y(A,z)$ and $C=C(A,z)$ as in axis saturation,
$$
   u\ \Longrightarrow\ {\rm Unif}[-1,1],\qquad
   \mathbb E|y-u|=o(1),\qquad
   \lim_{\zeta\downarrow0}\limsup_n\mathbb E(|u|-C)_+=0 .           \tag{3}
$$
The last assertion uses (7) there, sending $l$ down to zero after the bin error, and $\mathbb E|C-C_0|\le\zeta$. The predicted sign itself can depend on the accuracy. All grid and occurrence marginals being tested here are independent of that accuracy.

By (3), $\mathbb E C\ge1/2-o(1)$. Our restriction gives $\mathbb E C=\mathbb E(1-d_{bs})/2+o(1)\le1/2+o(1)$. Hence $C-|u|$ tends to zero in mean absolute value in the same iterated limits. On the other hand [probe rectangles (3)–(4)](probe-rectangles.md) gives
$$
   Ly\ge -C+\Lambda-\mathrm{err},\qquad
   \mathbb E|\mathrm{err}|=o(1),\qquad
   \lim_{\delta\downarrow0}\limsup_n\Pr(\Lambda\le\delta)=0 .       \tag{4}
$$
Indeed use the selected occurrences as the forward marks in that note, let $p_a$ be the selected fraction at a row in the original law, and divide its $\Lambda_R$ by $p_a$ there. Rows with $p_a<\rho$ cost $O(\rho)$ in the selected law. On the others the two unequal-bit patterns with opposite baseline signs have nonvanishing lower tails by the three-bit insertion. The comparison and clipping errors in the selected law follow by weighting the original row by $p_a$ before division. Equivalently one can take twice the smaller conditional mass of the two opposite predictions on disagreements directly in the selected row law. No net approximation for $\Lambda$ is required.

The event $Lu<0$ has probability tending to $1/4$ at every fixed accuracy, since conditional on the history and independent probe its probability is $(1-|u|)/2$ off $u=0$ and the limiting law has no atom at zero. On this event (4) gives
$$
                  \Lambda\le |C-|u||+|y-u|+|\mathrm{err}|.
$$
The right side tends to zero in mean in the iterated limits, contrary to (4). This proves (1). The argument uses the strict loss on the actual minority event only, without conditioning the exceptional grid estimates on a sparse event.

For the total weight conclusion, under the full original law the ordered pair of labels has density $1+d_{bs}$ up to vanishing total variation error, with the skew clipping convention of [reverse words §5](../reverse-words.md). For fixed $\epsilon>0$ the full mass at $d_{bs}<-\epsilon$ is at most $(1-\epsilon)/2+o(1)$. At most one order per unordered pair qualifies, and its tilt is at most $1-\epsilon$. If a sequence of selected lists had weight fraction approaching at least $1/2$, its nonnegative or nearly zero part might a priori shrink with $\epsilon$. The following extra observation handles that issue. By (1), the selected mass at $d_{bs}\ge0$ is $o(1)$, and at least a fixed positive mass is at $d_{bs}<-\epsilon_0$ for some fixed $\epsilon_0>0$. In the uniform ordered-pair measure the latter set therefore has positive lower mass as well. On all negative orders the total available tilted mass is at most $1/2$ minus $\epsilon_0$ times this uniform mass, up to $o(1)$. Use the skew version throughout, since (1) permits the negligible clipping and skew error by first testing at fixed tolerances. This yields the strict claim.

## 4. A fixed-density formulation

For every fixed $\delta>0$ there are $\epsilon,\gamma>0$ such that under the same half and single-bit assumptions, after arbitrary occurrence deletion or weighting, the upper limit of the original weight fraction with
$$
              S\ge1-\epsilon,\qquad d_{bs}\ge-\epsilon,\qquad
                             m\le v_*^\gamma
$$
is at most $\delta$. Otherwise take counterexamples for $\epsilon=\gamma=1/j$ and choose one arbitrarily large order for each $j$ so that the half, subcubic and vanishing-bit errors all tend to zero and the event has weight fraction at least $\delta/2$. Restrict to those occurrences. Their own tip weights cannot have increased. The first bound of axis probes (1) at exponent zero forces $S\to1$ in list probability, contradicting (1). A fixed multiplier in the threshold can be absorbed by decreasing the exponent. The argument does not supply a numerical exponent at $d_{bs}=0$.


## 5. Checks

[DATA] [Boundary checks](check_axis_boundary.py) used integer weights on 2,198 tournaments. They cover 67,732 internal subset bounds and 44,956 weighted hinge comparisons, including zero weights and the half diagonal. On 114 partial Latin boards they tested the exact two-cross defect identities and the weighted outdegree error on 2,688 cells with 104 nonzero board corrections. There were 13,310 negative-order mass checks. Reran the checks for probe rectangles, axis saturation, axis probes and private probes. These tests do not establish the limiting inverse-moment or removal arguments.

