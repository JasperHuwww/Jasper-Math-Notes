# Arbitrarily prescribed dense sets for three colours

[Proof modulo finite vector Ramsey, provisional]

**Update.** The general four-colour extension left open in §4 is false by [the one-third construction](third-mask.md). The positive threshold in §5 is improved by [masked obstruction §6](masked-obstruction.md).

## 1. Statement

In the binary projective Latin lift of [heavy transversals](heavy-transversals.md), choose **any** set $A$ of at least $\delta M b$ actual points, $\delta>0$ fixed. Write $A_h$ for the part of $A$ over $h$. No uniformity over the base is required. Use three colours.

Choose the usual uniform base line $B$, independent uniform external base point $h$ outside it and uniform actual block above $B$. In addition order the ends of $B$ uniformly as roles $1,2,3$. For hit $i$ let $N_i$ be the set of actual points over $h$ joined to it in the true colour $C$ of the block. Then for a constant $\rho(\delta)>0$ at every sufficiently large base,
$$
      \Pr\{X_1,X_3\in A,\ \min_i|N_i\cap A_h|\ge\rho b\}\ge\rho.        \tag{1}
$$
In fact the test for the middle hit can also require the **other endpoint** of its spoke to be in $A$. In the proof use this stronger test. The centre choices need not be the same actual point. Uniformity here is over the initial choice of a single dense set. The test uses this same set for both outside hits and the neighbourhood restrictions.

## 2. Selecting an affine coset of available fibres

Take a putative countersequence with the probability and the tested size cutoff divided by $b$ tending to zero. Set $D=\{p:|A_p|\ge\delta b/2\}$, a positive-density set in the binary vector space when base sizes are large. We use a large fixed dimensional subspace with an ordered origin $a$ outside it, such that the **coset** of the subspace by $a$ lies in $D$. There is no assumption that $D$ contains any linear subspace.

For clarity, for every fixed $r$ the probability of this event on a uniform linearly independent list $a,v_1,\ldots,v_r$ is bounded below for all sufficiently large base sizes. First draw the vectors independently and uniformly in the full ambient space. The expected product of $1_D$ on the affine cube is at least $(|D|/(M+1))^{2^r}$. To see this, condition on the first $r-1$ directions. The two origins of the parallel faces are independent uniform after drawing the last direction. Apply Jensen and induct. Remove dependent lists at cost $O_r(1/M)$.

At each fixed selection stage use such a list, with $r$ sufficiently large. Every prescribed ordered base test from fixed independent coordinates has the global law on an unconditioned uniform independent list, by transitivity. Therefore the sum of all individual bad count probabilities (probabilities of successes in (1) with the stronger requirement) within its span is as small as desired by taking the counterexample far enough along. This still holds after restricting to the positive-probability affine event, with a factor depending on $r,\delta$. We can choose the list so all these probabilities tend to zero in the diagonal sequence.

In the direction space of dimension $r$ apply the simultaneous finite vector Ramsey selection of [heavy transversals §2](heavy-transversals.md). For each $t$-space record data on the span of that space **and the distinguished $a$**, in these augmented coordinates, using the reduced basis in the direction space and always keeping the same $a$. The records used below are the sizes of point masks, conditional colour masses for pairs in their masks, and joint laws of the indicated line supports at each hit. Record on uniform unrestricted point laws and, for coset points, on uniform masked point laws too. It suffices to do this for lines with two coset points and one direction point. For fixed target dimension and mesh all record counts are bounded independently of the size cutoff and of $b$. The selected direction dimension can thus tend to infinity with homogeneous records in each fixed dimension. The available coset condition persists under restriction.

## 3. The list argument after two mask restrictions

Within selected direction coordinates take
$$
      p_1=a+e_1,\qquad p_2=e_2,\qquad p_3=a+e_1+e_2,
             \qquad h_j=a+e_1+e_j\quad(j\ge3).
$$
All $p_1,p_3,h_j$ and $p_2+h_j$ belong to $D$. Generate the transversal by independent uniform inputs in $A_{p_1},A_{p_3}$. Its law is dominated by $(2/\delta)^2$ times the original uniform transversal law. At either outside hit use the threshold support in colour $c$ of the number of partners in the **other coset mask** on a given line, with threshold $\theta b$ where $\theta$ is the actual vanishing cutoff. At the middle hit use the number of incident blocks in colour $c$ with **both** coset points in their masks, at the same threshold. Thus the middle support is independent of which coset partner is addressed. Use these supports on $B$ for $U_i$ and on each spoke for $V_{ij}$, and write $R_i$ for their respective external empirical means.

The list moments of heavy transversals §2 hold for each individual hit under its **reference law**, namely the masked input law at 1 and 3 and the unrestricted law at 2. The direction coordinates are just those in that proof after erasing $a$ from every coset point. In particular at the middle hit one cannot distinguish the transversal partner by its relation to the distinguished origin. The partner directions are $e_1$ and $e_1+e_j$, with $a$ added to each. In their reduced spans the same partner sets occur including or excluding $e_1$ as shown there. The same applies at $a+e_1+e_2$. At $a+e_1$ use the other direction generators $e_2,e_j$. These checks give the same marked types in the augmented subspace records.

At positions 1 and 3, in the limiting masked transversal law,
$$
                         \mathbb E[U_i\mid R_i]=R_i.
$$
This identity at 2 is asserted only in the limiting **unrestricted** reference law. It implies $U_2=1\Rightarrow R_2>0$ there almost surely, hence also for the actual limiting masked transversal law. Indeed domination by a fixed constant passes to weak limits of these joint laws by testing continuous nonnegative functions. On $C=c$ all three $U_i$ equal one in the limit. The outside loss is at most $2\theta/\delta$ for each hit by conditioning on the opposite masked input. For the middle hit at most $b\cdot\theta b$ blocks in both masks and colour $c$ have an inactive hit, out of at least $(\delta b/2)^2$ blocks with the two masks.

The paired empirical factorization of heavy transversals (3) follows first under independent reference inputs at each pair of positions. For a pair involving position 2 its transfer to the masked transversal uses bounded domination, since the unrestricted block has pairwise independent uniform inputs and the two masks cost a bounded factor. Thus on $C=c$ each $R_i>0$ and $R_1+R_3\le1$, using the vanishing all-positive event as in heavy transversals (4). The two outside inputs still have their independent masked laws. Consequently
$$
 \Pr(C=c)\le\mathbb E[U_1U_3 1_{\{R_1+R_3\le1\}}]
           =\mathbb E[R_1 R_3 1_{\{R_1+R_3\le1\}}]\le1/4 .
$$
Summing over the three colours is impossible. This proves (1).

## 4. Limits of this transfer

This does not assume the middle hit is uniform after conditioning on both masks, nor does it assert that its two-output restriction is a Latin table on the smaller sets. The fourth-colour equality argument of [grouped transversals](grouped-transversals.md) needs more role tests. Some of those centres lie in the direction space rather than the available affine coset. The same bound in (1) for four colours and an arbitrary dense mask is left open here.


## 5. Four colours for a dense union of whole fibres

[Proof, provisional] Suppose $A$ consists of the full fibres over a set $D$ of at least $\delta M$ base points. Then (1) including the extra middle-spoke requirement holds through **four** colours. The same proof applies when there is a positive-density set of base points on which the induced masks have relative sizes tending uniformly to one.

Use the selection of §2. Inside the selected direction space embed the binary space by the map $x\mapsto x+x_1 a$, using the first bit $x_1$. Call points with first bit 1 odd. Every odd point is available. Every line used below has roles odd, even, odd, denoted in that order by the reduced basis and its sum. Indeed the restriction of the first-bit functional to any subspace containing an odd point is the first coordinate in its reduced basis. Thus the relevant marked laws are homogeneous in the augmented records of §2, because the tags specifying addition of the distinguished origin are determined by these coordinates. For the proof require only membership of the two outside hits and the centre in the indicated coset, regardless of any other available base points. Every centre used below is odd. The opposite endpoint on the middle spoke is then odd as well.

Use rows $a,b$ of [grouped transversals (2)](grouped-transversals.md) with one state, on the same $B$ as in that proof. There is no need for row $d$, which has even centres. All support indicators here refer to actual unrestricted colour degrees on the relevant line. At each hit the two partner directions yield the same indicator, since all fibres used in that degree are full. The moment argument in §§2–4 there gives quarter masses on all lines of the indicated type, and for either row the two outside averages equal $1/2$ almost surely. On $C=c$ the middle average $R_2$ in row $a$ is at most $1/2$ by (4) there and positivity of both outside averages. Let $U_2$ denote the middle support on the transversal for that colour.

To close the estimate at the middle, add its degree $d_2^c(X_2)$ to the joint limiting law. In this law $d_2^c\le1/2$ almost surely. Indeed, at each fixed middle input the opposite actual inputs are matched bijectively and the fraction using the first support is its size, tending to $1/2$. The total probability of colour $c$ outside the first support is at most the cutoff. This bounds the mean positive excess. Moreover $d_2^c$ is the conditional probability of $C=c$ given the middle-point data, including $U_2,R_2,d_2^c$ itself. This passes to the limit by testing against continuous functions of those variables. It follows that
$$
  \tfrac14=\Pr(C=c)\le
      \tfrac12\Pr(U_2=1,R_2\le\tfrac12)
      =\tfrac12\mathbb E[R_2 1_{\{R_2\le1/2\}}]\le\tfrac14 .
$$
Thus $R_2=1/2$ almost surely and its support has size $1/2$. This uses the full Latin link at the middle, which would be lost in a general restriction of the outside masks.

For clarity the orthogonality inputs can be reduced to just two replica types. The signs in role 1 have zero limiting inner product on type $(1;D_0,D_2)$ by row $b$, and those in role 2 have zero limiting inner product on $(2;D_0,D_5)$ by row $a$, using the line indices of [heavy transversals §4](heavy-transversals.md). For comparisons of one of these signs against a test on a distinct incident odd-even-odd line, replicate the sign line as in grouped transversals §5 with zero tails on the fixed line and single unit tails on its other generator. Each copy comparison and each replica pair keeps the required first-bit tags. Thus a role-1 or role-2 sign is unbiased against any support on the other line.

Now all three positions have half supports and hence all three pair rectangles agree with the colour events up to vanishing probability. Take the transversal $D_1=(1,4,5)$ and odd centres $3,7$. At the outside hits both tests use role 1, and at 4 they use role 2 on the same line $D_4$. By the preceding orthogonality and the rectangles, each triple of signs on a given true colour is fair and pairwise independent in the limit. The missing all-positive event forces product $-1$. Multiply the two conclusions, cancelling hit 4. Each remaining factor is a product of two role-1 signs at the same actual point. It is unchanged by replacing the actual colour by colour 1, by the three complementary pairs argument of heavy transversals §5. Averaging away the conditioning gives expectation 1 for the product. But the two outside inputs are independent and the first factor has mean zero on $(1;D_0,D_2)$. This proves the claim.

Finally, if over a positive-density set of base points the retained proportion is $1-o(1)$ uniformly, first apply the result to those whole fibres. Each of the two initial hits loses probability $o(1)$, and each required neighbourhood loses $o(b)$ points, including the additional opposite hit test by the Latin bijection. This gives the stated extension.
