# Transport at equality in the outgoing degree bound

[PROOF, provisional hand proof] The argument concerns equality in [one-way masks (4)](one-way-masks.md) for a single scalar class. It uses no premise about a positive mass of mutually selected pairs. This is a different endpoint from the prism moment in [switching moment](../switching-moment.md).

## 1. Three masks

Assume the half regime with $N=o(n^3)$ as in one-way masks. Let $I$ be a set of pivots of positive lower density, and write
$$
     A(x,i)=Q_i(x),\qquad B(k,i)=D(i,k),\qquad C(z,i)=R_i(z)
                       \qquad(i\in I).
$$
All three physical axes have size $n$, while the probe axis is uniform on $I$. Let $\mu_i$ be the common full density of $Q_i,R_i$ and $d_i$ the outgoing degree divided by $n$. Suppose
$$
       \inf_{i\in I}\mu_i\ge c>0,\qquad
                  \mathbb E_{i\in I}|d_i-\mu_i|=o(1).             \tag{1}
$$
In particular this hypothesis concerns absolute errors averaged **after** conditioning on $I$.

At almost every pair of a probe $i$ and actual cell $(x,k,z)$, the three bits $A(x,i),B(k,i),C(z,i)$ do not have sum two. Indeed the selected case is the reverse bit equality. The total normalized mass of $AC$ at fixed $i$ is $\mu_i^2/2+o(1)$ by the $G$ cut. The mass of $ABC$ is $d_i\mu_i/2+o(1)$ in mean absolute error by the reverse equality and the $F$ cut. This proves the unselected case. Equivalently, on any one bit being one the other two agree. On the marked pivot cells themselves we have $A(x,i)=C(P_i x,i)$ exactly. We do not apply the new three-bit rule on that diagonal.

## 1.1. Reduction to a common subtable

We may pass to a subsequence and restrict to a positive-density subtable, with a positive-density set of retained pivots among its labels, on which the three centred arrays
$$
                  A-\mu_i,\quad B-\mu_i,\quad C-\mu_i               \tag{2}
$$
have vanishing cut norm in the displayed physical and probe axes. Here the means and order are recomputed after restriction. This assertion is local. It need not hold on the entire original host.

Take the simultaneous profiles of [mask profiles §§1–3](mask-profiles.md), including $I$ in the initial partition. On every good pivot sequence use the notation there along a convergent subsequence, trimming also so that $|d_i-\mu_i|=o(1)$ uniformly. If the limiting common minus size is $\mu=d>0$, there is only one positive profile value $v$, of mass $p$, and
$$
                       d=pv\ge s p_*\ge d .
$$
Thus $p=s$, $v=p_*$ and $P$ takes only the values $0,v$ in the limit. This alone does not force $p=1$.

For each good pivot take $U_i,K_i,V_i$ on $X,Y,Z$ by thresholding $q,P,r$ at $c/2$. In full probability units their sizes differ by $o(1)$ and are at least $c-o(1)$. Each profile differs by $o(1)$ in $L^1$ from the corresponding indicator times $v_i=\mu_i/(|U_i|/n)$. These conclusions are uniform, since any contrary sequence admits the preceding subsequence with $v\ge c$. Moreover the three support sets themselves obey the rule forbidding exactly two memberships up to $o(n^2)$ edges uniformly. Indeed the selected profile on $K_i$ preserves $U_i,V_i$ by (2) of mask profiles and the separation of the two limiting values. The number of internal edges of $U_i\times K_i\times V_i$ is therefore $(|U_i|/n)^2 n^2/2+o(n^2)$ by the $F$ cut. The $G$ cut gives the same count including all labels, proving the last missing implication.

We can make the support triples common at a loss of only a fixed fraction. By compact approximation at a fixed coarse level in mask profiles §1, outside an arbitrarily small fixed pivot fraction the three profiles admit a net of bounded size in the sum of the three $L^1$ distances, at any fixed positive accuracy. Indeed quantize the finitely many coarse values and use Markov on the total approximation error. A sufficiently fine net puts the three supports within $c/8$ in normalized symmetric difference on each axis within every net cell, since a disagreement costs at least $c-o(1)$ in profile distance per unit mass up to vanishing integrated errors.

For two pivots in a cell, the labels in $K_i\cap K_j$ have lower density at least $c/2$. Their matchings preserve $U_i\triangle U_j$ and $V_i\triangle V_j$ as paired sets except for $o(n^2)$ total errors. The cut count of [one-way masks (4)](one-way-masks.md) makes these differences negligible, since a nonvanishing one would have limiting size at least $c/2$. The label sets must now agree up to $o(n)$ too. Indeed any label in their difference costs all its edges starting in the common row part, up to row and symbol discrepancies and rule errors. Use the $F$ cut to count these edges. This proves uniform agreement. Keep a positive-density cell, with representative sets $U,K,V$ and $p_n=|U|/n$.

The original masks at these pivots have $o(1)$ total normalized mass outside the three sets. This follows by testing their cut approximations on the fixed complements. Furthermore, the retained pivots themselves lie in $K$ except for $o(n)$ of them. At almost every retained pivot $i$, the actual map $P_i$ takes at least $(c-o(1))n$ points of $U$ into $V$, since it bijects the actual minus sets and both are concentrated on those parts. All such edges with $i\notin K$ would violate the rule of the representative support triple. This step uses the original diagonal marking, without applying an averaged three-bit estimate to a diagonal.

Restrict to $U\times K\times V$ and pad the parts with isolated points to the maximum of their three sizes. The common support rule shows that all three shadows change by $o(n^2)$ on the corresponding rectangles. Thus the host remains in the half regime, and the original $o(n^3)$ witness bound is preserved. Keep only the real minus edges in the subtable and the selected labels in $K$. These restrictions lose negligible normalized mass in the new pivot law. In particular (1) holds after discarding a further $o(n)$ pivots and reducing $c$ if necessary. The three profiles on the retained axes are all within $o(1)$ in mean of $\mu_i/p_n$, with $\mu_i$ still in original units. The new minus means differ from these values by $o(1)$ in pivot mean. Restricting the original cut approximations to these positive parts proves (2). All normalized quantities below refer to this reduced system.

## 2. A single round trip excludes equality

[PROOF, provisional] In fact (1) is impossible. No new sparse frame assertion is needed. The input is [weighted grid §4.1 (7)](weighted-grid.md) on the **reduced** host. We give the activation estimate directly.

First the original comparison holds in the reduced host at negligible total error, with the old row signs restricted to its real pivot domains and arbitrary values on unused positions. The lost $XY$ and $YZ$ shadow positions cost at most the order per position, using the injection $x\mapsto P_i x$ at each pivot. The original comparison errors contribute $o(n^3)$ as well, since the ratio of orders is bounded. Use the reduced selector on $I$ and zero elsewhere. Its mean is bounded below. In this section even the scalar signs of weighted grid may be arbitrary. Only the centred cut for $B$ in (2) is needed here.

Let $m_j=\mu_j$ for $j\in I$, zero otherwise, $d=\mathbb E_j m_j$, and
$$
 J_k(y,z)=\sum_j E(y,j,z)D(j,k),\qquad
 b_{it}(x)=1_{\{N_t x\text{ defined}\}}D(i,N_t x).
$$
Here $i\in I$ is a uniform strip pivot independent of the uniform probe $k$, and $t$ is a fresh uniform symbol. The operators act by averages. Then
$$
   \mathbb E_{i\in I,k,t,y}
       |(J_k J_k^* b_{it})(y)-\mu_i d^2/8|=o(1).                   \tag{7}
$$
Indeed, in the first step at fixed $k,t,z$, test the centred selector in the variables $i,l$ against the weights $J_k(T_t l,z)$ on defined inverse images and zero elsewhere. The absolute value after the sum over $l$ is allowed in mean over $i$, by testing with its sign. Thus $b_{it}$ can be replaced by $\mu_i G(\cdot,t)$ in that step. At fixed $k,z$ use the $G$ cut averaging over $t$ to replace $G(\cdot,t)$ by $1/2$. Both margins of $J_k$ equal $d/2$ in $L^1$ over $k$ and the remaining physical coordinate. In fact each is within $o(1)$ in that norm of $\mathbb E_j D(j,k)/2$ by the shadow cuts at fixed $k$, and the selector cut gives the degree estimate. The first step therefore gives $\mu_i d/4$ in $L^1$. Applying the other step uses contraction and the other margin. This proves (7).

The lazy operator $(\mathrm{Id}+J_k J_k^*)/2$ on the seed is nonnegative and at least half the two-step value. Fix a positive $h$ below $c(\liminf d)^2/32$ and take the fixed exceptional fraction $\theta>0$ from weighted grid §4.1. By (7) for almost every independent $i,k,t$ the output is at least $h$ outside at most $\theta n$ points. Almost all $i\in I$ have strips of density at least $c/2$. Thus the left side of (7) **of weighted grid**, averaged over these strip pivots with $b=1$, tends to $1/2$ by the $H$ cut. That result gives zero. The contradiction proves the claim. In particular we did not choose the strip pivot equal to the probe.

### 2.1. Another proof and a general activation test

The same contradiction follows from [weighted grid §3 (5)](weighted-grid.md) without a walk. More generally, suppose that a positive-density comparison has, for every fixed $b\ge1$,
$$
  \lim_{\epsilon\downarrow0}\limsup_n
      \Pr_{\mathbf k}\left[
              \mathbb E_i\prod_{a\le b} D(i,k_a)\le\epsilon
                      \right]=0.                                  \tag{9}
$$
This is impossible, with no restriction on the scalar signs. In the reduced problem, the centred selector cut and telescoping as for (5) below show that the expression inside the test is within $o(1)$ in $L^1$ of $\mathbb E_{i\in Y}m_i^b$, bounded below. Throughout (9) undeclared pivot sets are extended by zero.

To prove the general test take full $f$ row classes of vanishing diameter and scale $m=n/a_n$ from [comparison classes §§4–5](../comparison-classes.md). Keep classes of size at least $a_n/L$ for some large fixed $L$ so as to retain a fixed positive mass. With the projection onto their averages, the resampling hypothesis holds on the entire label axis. Formula (5) there, with scale $Lm$, and the replacement by the retained row indicator give a rank $o(m)$ approximation to each degree-$b$ sign product on the retained rows, with squared error tending to zero weighted by the common activation in (9). The best approximation by projection onto that space has squared error at most one per tuple, so (9) removes the weight. Apply the full-axis sparse frame and tensor step of weighted grid §3. At every fixed radius all but any prescribed small fixed fraction of retained rows have an $o(m)$-ball cover on **all** probes. Yet at the fixed small radius of comparison classes §5 each such ball meets only boundedly many full row classes. Discard classes of size above $L'a_n$ for large fixed $L'$ at a cost smaller than half the covered mass. The remaining covered rows number $o(m)O(L'a_n)=o(n)$, a contradiction.

### 2.2. Consequence for one-way comparisons

For each fixed $\delta>0$ in the original half regime, for every sequence of shared-centre comparisons of [one-way masks (1)](one-way-masks.md),
$$
    \lim_{\eta\downarrow0}\limsup_n
           \Pr_i[d_i\ge\delta,\ \mu_i-d_i\le\eta]=0.               \tag{8}
$$
To see (8), use the one-way size bound and the exclusion of vanishing minus sizes on positive mass from one-way masks §2. If (8) fails, pass to a diagonal with $\eta\to0$, keep a positive fraction of such pivots with $\mu_i\ge\delta/2$, and trim vanishing errors. This supplies (1), which is impossible. Formula (8) allows a tolerance depending on the desired exceptional fraction. No fixed uniform tolerance for all vanishing exceptional fractions is proved. Apply it separately to either scalar class before absorbing that class into the centre.

## 3. Additional rank implication without invoking the strip obstruction

Here we use the three-bit rule, the flat cuts (2), positive lower means, containment and the half host. We set aside the original sign comparison and do not use §2. Take a sequence $M\to\infty$ and a set $L\subseteq X$ of positive lower density partitioned into groups $g$ of size at least $n/M$. Suppose for each group there is a set $T_g\subset I$ such that
$$
              \mathbb E_{x,i}1_L(x)|A(x,i)-1_{T_{g(x)}}(i)|=o(1). \tag{3}
$$
One may equivalently start with a cover of a positive fraction of the $A$ rows in normalized Hamming distance by $M$ balls of vanishing radius, and enlarge $M$ by a constant factor to prune small groups. For each fixed $b\ge1$ put
$$
 A_b(x,\mathbf i)=\prod_{a=1}^b A(x,i_a)
$$
and similarly for $B_b,C_b$, using independent probes with replacement in $I$. Then **each of $A_b,B_b,C_b$ has a rank $o(M)$ approximation with vanishing mean squared error on its full axes.**

The bit condition alone would not ensure scarcity of grids in a smoothed table. Here this comes from the actual containment $A(x,i)\le F(x,i)$ on the pivot labels. We give the details because the sets $T_g$ need not be shared by different groups.

### 3.1. From rows to the same labels used as physical positions

Let $M_x$ map a vector on $Z$ to the vector on $Y$ with entries $F(x,k)v(P_k x)$. For $x\in g$ put
$$
            L_x=1_{T_g}\,\frac1{|g|}\sum_{y\in g} M_y,
$$
and put zero off $L$. In [moving masks §2](moving-masks.md) permute $X,Y$, take $\Pi$ the group average, and take support mask $1_{k\in T_g}$ at $x\in g$. Its error (2) there is $o(1)$ by (3) and containment. Hence by (4) there we have a space $W$ on the physical label axis of dimension $o(M)$ with
$$
       \sup_{\|u\|,\|v\|\le1,\ u\perp W}\mathbb E_x
                     |\langle u,L_x v\rangle|^2=o(1).
$$
All vector norms use probability.

Write
$$
 w(k,\mathbf i)=\sum_g \frac{|g|}{n}1_{T_g}(k)
                                  \prod_{a=1}^b1_{T_g}(i_a).
$$
The three-bit rule gives
$$
  w(k,\mathbf i) B_b(k,\mathbf i)
   = \mathbb E_{x\in X}1_L(x)1_{\mathbf i\in T_{g(x)}^b}
                               (L_x C_b(\cdot,\mathbf i))(k)
                 +o_{L^2(k,\mathbf i)}(1).                         \tag{4}
$$
Indeed, within a group, whenever all probe bits $A(y,i_a)$ hold, the corresponding $B,C$ entries at any real cell of row $y$ agree apart from the total exceptional mass. The missing entries at $k\in T_g$ are negligible as in the support test. Each loss is averaged over $y$ at its original uniform weight. Repetitions cost no extra error beyond the union bound. Pairing the main term with its unit residual off $W$ and applying Cauchy shows that the left side has vanishing mean squared distance to $W$.

In fact on $k\in I$ the weight differs in $L^2$ by $o(1)$ from
$$
                      (|L|/n)\mu_k\prod_a\mu_{i_a}.                \tag{5}
$$
First undo the group approximation by (3). For any fixed number of independent probes $j_1,\ldots,j_r$, including $k$ here, the array $\mathbb E_x 1_L(x)\prod_a A(x,j_a)$ differs from $(|L|/n)\prod_a\mu_{j_a}$ by $o(1)$ in $L^1$ over the tuple. Telescope one factor at a time against the sign of the error, fixing the other probes and testing the centred cut. Boundedness gives $L^2$. Thus the coverage is bounded below up to small error without choosing a common group. Replace $w$ by (5) against the bounded product before dividing the approximant by (5), which separates into two invertible diagonal factors. This proves the rank assertion for $B_b$ on the physical rows $k\in I$.

### 3.2. Moving the rank bound to all physical positions

Let $B'$ be the preceding approximant of rank $r=o(M)$ on $I$, extended by zero off $I$. At fixed $z$ let $N_z$ send $x$ to its label $k$ if the cell exists. Denote by $M'_z$ pullback by this injection with zero padding, and let $a_z(x)=1_{\{N_z x\in I\}}$ including definedness. The three-bit rule on $C=1$ gives
$$
  v(x,\mathbf i) A_b(x,\mathbf i)
      =\mathbb E_z C_b(z,\mathbf i) (M'_z B'(\cdot,\mathbf i))(x)
                  +o_{L^2}(1),\qquad
  v(x,\mathbf i)=\mathbb E_z a_z(x) C_b(z,\mathbf i).               \tag{6}
$$
The substitution cost is bounded in root mean square by the approximation error by contraction. By the same cut telescoping at fixed $x$, applied to $C$, and the $F$ cut for $\mathbb E_z a_z(x)$, we may replace $v$ by $(|I|/2n)\prod_a\mu_{i_a}$ in $L^2$. Divide by this bounded-below column factor. For each $z$ the summand now has rank at most $r$ and bounded normalized Frobenius norm. An average over $m$ independent $z$ has expected squared approximation error $O(1/m)$ to the mean and rank at most $mr$. Take $m\to\infty$ slowly with $mr=o(M)$. This proves the assertion for all $A_b$. The same proof from $I$ via $A$ gives $C_b$. From all rows of $A_b$ via $C$ it gives $B_b$ on all labels. No rank bound on the full average of the summands was used.

## 4. What the rank bound excludes

The same result holds starting with $C$ rows instead, by duality and $C(z,i)\le H(i,z)$. In particular on either of those axes a positive fraction of the rows cannot split into $\Theta(M)$ groups of vanishing diameter and mass $\gg 1/M$ if the rows have a fixed positive separation between groups and admit the sparse frame estimates of [tensor packing §2](../tensor-packing.md).

Precisely, use the unit sign rows $2A(x,\cdot)-1$ on $I$. Suppose that the group templates in sign distance have a fixed positive minimum separation and that the rows off a negligible exceptional mass have a dictionary satisfying (2) there with bounded frame constant, bounded coefficient sum and bounded sparsity, to a fixed norm accuracy smaller than one sixteenth of the guaranteed separation between retained rows. The product ranks just proved apply to every fixed power of these sign rows by expansion, including the constant term. At least a positive fraction of the groups have a representative meeting the template tolerance, dictionary requirement and vanishing individual errors in all powers up to the sparsity. To see this if group masses vary, the sum of bad row masses tends to zero and every entirely bad group costs $\ge 1/M$. The representatives are separated, so the finite tensor lemma contradicts the ranks $o(M)$.

There is also a purely spectral obstruction. For any one of the three product matrices in any fixed degree, positive normalized squared singular mass beyond rank $\epsilon M$ for any fixed $\epsilon>0$ contradicts §3. For example, on a positive fraction of groups of comparable sizes satisfying (3), a centred template covariance with trace bounded below and operator norm $O(1/M)$ suffices. Restrict the row measure to those groups and subtract the pivot means, a rank-one change. The mass captured at rank $o(M)$ is then $o(1)$ by the covariance bound, whereas §3 gives vanishing residual. Approximation by the templates costs $o(1)$ on a union of positive mass.

[OPEN] The sparse frames for the original shadow signs are not automatically sparse frames for their arbitrary submasks. The reduction to (2) can change the covering scale. Section 2 excludes equality by another argument. Positive directed selection below that endpoint remains open.

## 5. Finite accounting

[DATA] [check_mask_profiles.py](check_mask_profiles.py), seed 1157278, tested 1,349 scalar cases including all selected transition defects. There were 96 partial tables, 5,801 cell-probe incidences, 45,573 round-trip entries and 20,734 tuple comparisons. To state the checked bound let $\beta$ be the signed cut norm of $B-\mu_i$ on $I$ times all labels, and $\Delta_F,\Delta_H,\Delta_G$ the signed cut norms of the centred bit projections. The left side of (7) is at most
$$
          \beta+\Delta_G+\tfrac12(\Delta_H+\beta/2)
                         +\tfrac d4(\Delta_F+\beta/2).
$$
These are the two substitutions, then the symbol and row margins in the proof. All tests are finite, including some auxiliary mask systems without the shadow containment premise. No asymptotic counterexample is asserted.

