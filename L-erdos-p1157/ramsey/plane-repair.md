# Repair from the probability of a linear restriction

[Local proof modulo the cited earlier reductions. Provisional, independent review requested.] Work in the deterministic optimization of [four-palette (7)](four-palette.md). The domain is a growing binary vector space $V$. Put $G=\mathbb F_2^2$. For a fixed colour let $g=f+Bc$ be its omission, extended by $g(0)=0$. Write $k$ for the number of lines of a uniform three-space $W$ on which $g$ has sum zero. Write $p_c=\Pr(k=7)$, the probability of linearity on $W$. Write $A=S-33$ for the total score excess on this plane and $a=\mathbb E A$. Except in the last section we only use
$$
                 A\ge 1_{k=4}+2\,1_{k=3}.                         \tag{1}
$$
This follows from the joint table in four-palette §5. In particular (1) can be used as the definition of the cost with equality for the single-map result below.

**Repair.** In subsequential limits, if
$$
                       p_c\ge .2995,\qquad a\le .311,
$$
then the distance of $g$ to some linear map is at most $.133$. All distances are fractions of the full domain. In fact the interval $[.133,.19]$ is excluded by (2) below. All estimates are in limits, passing to further subsequences to make the finitely many statistics and distances converge. Bounded-rank independent uniform draws can be conditioned on full rank at cost $o(1)$ and conversely. No assumption on the structure of the matrix function is used for repair.

**Consequence.** In the four-colour problem, if even one $p_c$ has limit at least $.2995$, then $a\ge159/512$, sharp with the same stability as [matrix seeds](matrix-seeds.md). Without this additional hypothesis the initial variance estimate gives the following bounds. See [shared lines](shared-lines.md) for a further improvement.
$$
                 a\ge327/1250,\qquad
       \frac{13859}{5467500}\le\frac{s_\infty}{6\cdot3^7}
                              \le\frac{1895}{746496}.
$$
The second display concerns the random lifts with three tags and subcubic monochromatic seven-point nonsails. It does not give a four-colour bound in arbitrary Steiner systems.

## 1. Cost from the error set

Subtract any linear function from $g$. Write $E$ for the support of the result, $e$ for its density and $e_i$ for the three nonzero letter densities. Put $s_j=\sum_i e_i^j$. Whenever $e\le1/4$,
$$
 a\ \ge\ 7e(1-2e)(1-4e)+
       \min\{7(3-8e),42(1-4e)\}\,s_2 .                            \tag{2}
$$

To see this, fix an error $x$. In $V/\langle x\rangle$ mark as holes all cosets containing an error. This includes the origin. Put $D_x=\Pr_y[y,y+x\in E]$. The density of holes is $d=2e-D_x$. A plane through $x$ with no other error corresponds to a line with no hole. By inclusion-exclusion and pairwise independence its conditional probability is at least $1-3d+2d^2$, since the three-hole probability is at most $d^2$. Such a plane has $k=4$. Thus with $\lambda=\mathbb E_x1_E(x)D_x$ the contribution of the single errors is at least
$$
            7e(1-2e)(1-4e)+7(3-8e)\lambda.
$$
Now choose an unordered pair of errors with the same value and with the third point of its line clean. This event has probability at least $(s_2-\lambda)_+$ for a uniform pair. Conditional on the line, a random plane containing it adds four points in one coset. By the union bound their chance of all being clean is at least $1-4e-o(1)$, uniformly in the chosen line. A successful plane has exactly this one pair of errors and has $k=3$. The 21 pairs per plane give the extra $42(1-4e)(s_2-\lambda)_+$. Minimizing over $\lambda\ge0$ proves (2). The coset calculation and the pair charge use the same error set.

In particular $a>.311$ on $[.133,.19]$. Use $s_2\ge e^2/3$, splitting at $3/16$ where the two coefficients agree. The second polynomial is just $7e(1-4e)$. The exact checks for every scalar comparison below are described in §6.

## 2. A clean subspace estimate

Let $q_0$ be the probability that a uniform plane avoids $E$ entirely. For $.19\le e\le .5$ one has
$$
 q_0\le C(e)=\frac{15+7t^3+42t^2-7(4e-1)_+}{64},\qquad t=(1-4e)_+.           \tag{3}
$$

Here is a compression proof. Number the elements of $V$ in binary order. For any direction $v\ne0$, replace a singleton clean point in each pair $\{x,x+v\}$ by the smaller of the two, leaving empty and full pairs unchanged. This never decreases the number of clean three-spaces. Indeed the smaller representatives form a linear section of the quotient, given by zero in the highest set bit of $v$. Planes containing $v$ only use full pairs. Each three-dimensional image in the quotient has lifts parametrized by linear maps to the bit of $v$. An empty pair forbids every lift. Each singleton prescribes a linear equation on that map. After compression the equations have zero right sides, so their solution count cannot decrease. This also covers the equation at zero. Repeat while some move is nontrivial. The sum of the numbers of clean points decreases strictly at every change. The final clean set is an initial segment since every two points are paired in some direction.

For $e\le1/4$ the clean initial segment occupies three full cosets of the kernel of the top two bits and a proportion $t$ of the fourth, a nonzero coset. For $1/4<e\le1/2$ only two cosets are full and the third has lost a proportion $4e-1$ of its points. A random linear projection of three generators to the top two bits has rank zero, one with each specified image, or two with probabilities $1/64,7/64,42/64$ respectively. At rank one with the exceptional image, four points lie in the partial coset. Three of these are independent generators, giving the upper bound $t^3$. At rank two its two points are independent, giving $t^2$. Above $1/4$, start with the upper bound for three full cosets and no fourth coset. In the rank-one event projecting to the third coset, testing just one of its points loses a further $7(4e-1)/64$. This uses the independent ambient draws for each fixed projected pattern before conditioning on full rank. It proves (3).

If $g$ is linear on the plane with rank one, the four errors all have the same value and supply four independent triples of that value. At rank two there are six errors and 16 independent triples of errors, none of one value. A uniform plane contains 28 independent triples. Counting the two kinds of triples separately gives
$$
            p_c\le C(e)+7s_3+\tfrac74(e^3-s_3)
                    = C(e)+\tfrac74(e^3+3s_3).                     \tag{4}
$$
All triples in this count are unordered. Their probability of specified membership is measured under a uniform ordering.


## 3. A bit is near a character or near a rank-two quadratic phase

Suppose $p_c\ge .2995$. Fix one nonzero bit of $g$ and let $F$ be its sign. Use normalized real Fourier coefficients on $V$. Let $v$ be the probability that the bit of the line sum is constant over a plane. Then
$$
          h=\sum_\xi \widehat F(\xi)^4=(8v-1)/7\ge349/1750 .            \tag{5}
$$
Indeed $h$ is the mean product of the signs on $y,y+x,z,z+x$, by character orthogonality. This is the product of the line signs for two random distinct incident lines up to a vanishing degeneracy. Within their span the line bit is affine on the nonzero normals. A nonconstant such bit has multiplicities three and four, giving mean pair product $-1/7$. Constancy gives one, and $v\ge p_c$.

Use the constants
$$
             R=.595,\qquad U=(1-R)/2=.2025,\qquad D=.05655 .
$$
We will show that either $F$ is within $U$ of a signed character or it is within $D$ of the sign of
$$
                      x_1 x_2+\ell(x)+b,                          \tag{6}
$$
where $x_1,x_2$ are two independent linear coordinates, $\ell$ is linear, and $b$ is a bit. Here and below distances may be taken in the limit.

Let $r\ge s\ge t$ be the three largest absolute coefficients at distinct frequencies. For $r\ge R$ use the leading signed character. Assume $r\le R$. Parseval gives $r\ge\sqrt{349/1750}>.44$, and $r+s\le1$ because two signed characters at distinct frequencies agree on exactly half the points. We claim $r+s+t>5/4$. Otherwise put $L=5/4-r$. Then
$$
       h\le r^4+s^4+\min(s,L-s)^2(1-r^2-s^2).
$$
For $s\le L/2$ this is increasing in $s$. For $s\ge L/2$ it is convex in $s$, since the second derivative of the variable part is $12Ls+2(1-r^2-L^2)>0$. Check $s=L/2$ and $s=\min(r,1-r)$ on $[.44,R]$, splitting at $1/2$. Both upper estimates are strictly below $349/1750$.

Let $a_1,a_2,a_3$ be the three signed characters with positive correlations $r,s,t$. Their majority is $Q=(a_1+a_2+a_3-a_1a_2a_3)/2$. The two ratios to $a_1$ have independent underlying linear forms, so the majority has form (6). In fact it flips $a_1$ exactly when both ratios are negative. The sum of the three correlations is at most $3/2-2d$ for $d=\Pr(F\ne Q)$, since the absolute sum of three signs has mean $3/2$ here and a wrong majority loses at least two. Thus $d\le1/8$.

On the four Fourier positions of $Q$, let $b_i$ be the coefficients of $F$ aligned with the corresponding signs of $\widehat Q$. Each is in $[1/2-2d,R]$, with sum $2-4d$. Off these positions the absolute coefficients are at most $2d$. Hence
$$
          h\le4d^2+\sum_{i=1}^4(b_i^4-4d^2 b_i^2).
$$
If $D\le d\le1/8$, the summand is convex on the allowed interval. At fixed sum an upper bound is attained by pushing entries to endpoints until at most one is interior. The resulting list is $R,1-R,1/2-2d,1/2-2d$, since $1/2-2d\le1-R$ and $R\le1/2+2d$. The polynomial above at that list is strictly below $349/1750$ throughout $[D,1/8]$. This proves the claimed dichotomy.

## 4. Excluding the quadratic alternative

Assume a bit is within $D$ of (6), and write $d_i$ for the conditional mismatch fractions in the four fibres of $(x_1,x_2)$, with $\sum_i d_i\le4D$. The kernel has index four. Use the same projection ranks as in §2.

If $b=1$, a linear restriction of this bit would require at least three mismatches on the seven points except for one possibility. At rank two there may be just one mismatch, at the nonzero kernel point. Indeed at rank at most one the quadratic term restricts linearly. At rank two use coordinates on the plane with the first two given by the projection. A linear correction using the third bit leaves weight four on all eight points, including zero. A correction using just the first two bits leaves weight two or six, including zero. In the weight-two case the support is precisely the kernel. Thus
$$
               p_c\le(42/64)\,4D+7D^2<.2995
$$
by the uniform kernel point and the pair count on the whole plane. This is impossible.

Take $b=0$. Let $b_2$ be the full probability of a rank-two plane on which the **vector** $g$ is linear. The three pairs outside the kernel project to the three nonzero letters. A linear restriction of the bit requires both members of some outside pair to be errors, or one error in each of the three pairs. This follows by adding a linear form to the quadratic, separating forms nonzero on the kernel from those vanishing there. The first possibility has conditional probability at most $\sum_{i\ne0}d_i^2$. The second has conditional probability at most $4\min_{0<i<j} d_i d_j$ by testing any two different outside pairs. Each specified pair of distinct nonzero positions gives independent ambient points conditional on the projected pattern, up to $o(1)$. In particular no independence of all three outside pairs is needed. Therefore
$$
                  b_2\le(42/64)(4D)^2.                             \tag{7}
$$

For each of the three nonzero projection directions $i$, let $\eta_i$ be the conditional probability that $g$ fails linearity on a rank-one plane of image $i$. Then
$$
                 (7/64)\sum_i\eta_i\le11/32-p_c+b_2.
$$
A random line of projection $i$ inside such a plane has nonzero vector sum with probability at most $\eta_i$. This law of a line is also that of the unique line of image $i$ through the kernel point on a random rank-two plane. Both laws are uniform on the ambient lines of that image, by transitivity of changes of basis preserving the projection. In particular we use the *vector* failures from the same omission in both samplings.

On a rank-two plane, if all three lines of this pencil have zero sum then $k=3$ or $7$. This follows by affineness on line normals, since the three pencil normals are the three nonzero vectors of a two-space. Using (1), a union bound, and then subtracting the actual linear planes gives
$$
 a\ge2\big[(42/64)(1-\textstyle\sum_i\eta_i)-b_2\big]
   \ge2\big[42/64-6(11/32-p_c)-7b_2\big]\ge .31140833 .              \tag{8}
$$
This contradicts the cost assumption. The factor six is the ratio of the rank-two mass to the mass of one specified rank-one image.


## 5. Consistency and the remaining error range

Each of the three bits is within $U$ of a signed character. The negative sign is impossible. On a linear plane it would need at least three mismatches on the seven points, so $p_c\le7U^2<.2995$. For the three positive characters suppose their frequencies do not sum to zero. A random plane annihilates that sum with probability $1/8$. On any other linear plane at least one of the three mismatch functions is a nonzero linear bit, so its support supplies four independent triples. The union bound gives
$$
                  p_c\le1/8+21U^3=.299379078125<.2995 .
$$
Thus the three linear bits are consistent and define a single linear $G$-valued map. This argument applies on any subsequence with a nonzero frequency sum. Subtract the common map. Since every error changes two bits we have
$$
                      e\le3U/2,\qquad e_i\ge e-U.
$$

If $.19\le e\le .217$, use (2) to get
$$
  s_2\le H(e)=\frac{.311-7e(1-2e)(1-4e)}{42(1-4e)}.
$$
Since $s_3\le s_2^{3/2}$, (4) gives
$$
           p_c\le C(e)+\tfrac74e^3+\tfrac{21}4 H(e)^{3/2}<.2995 .
$$
For $.217\le e\le3U/2$, convexity and the three lower bounds on $e_i$ give
$$
    p_c\le C(e)+\tfrac74\big[e^3+3((2U-e)^3+2(e-U)^3)\big]<.2995 .
$$
At the final endpoint this last expression is $141440783/512000000$. Together with §1 these comparisons prove repair. If a sequence has not been restricted to limits in advance, take a subsequence realizing the limsup of the minimum distance to a linear map and then make the extractions above.

## 6. Reproducible checks and averaging over colours

The [checker](check_plane_repair.py) uses rational Bernstein coefficients on the closed intervals specified above. The fourth-degree comparisons in §3 include the two branches of the endpoint $s=\min(r,1-r)$. For the first comparison in §5 involving $H$, check positivity of the numerator and of the margin $.2995-C(e)-7e^3/4$, then square and clear the positive denominator, giving a polynomial of degree at most nine. Split the final bound at $1/4$. The scalar tests take four spectral pieces and seven cost pieces without further bisection. The script also checks every direction and every clean mask in dimension four, both quadratic support properties on a projecting plane and all 64 linear restrictions for (4). These are cross-checks of the hand proof.

It remains to show what this buys without any assumption on $p_c$. Put $p=\sum p_c$. For any $p_c\ge .2995$ we may assume $a\le .311$ and apply the result above followed by [matrix seeds](matrix-seeds.md), giving $a\ge159/512$. The same route gives the stated stability under that hypothesis.

Otherwise keep the colour in [palette variance (4)](palette-variance.md). Two indicator-one planes sharing a line have the same distinguished colour. Thus on ordered distinct planes $W,W'$ in a random four-space,
$$
  1_{J(W)=1,J(W')=0}
        =\sum_c J_c(W)(1-J_c(W')), \qquad J_c=1_{k_c=7}.
$$
The Fourier projection onto the two shared generators keeps at most $3/7$ of the variance of **each** indicator, as proved there. Consequently
$$
       a\ge p-\sum_c p_c^2,\qquad a\ge .9-1.8p,                     \tag{9}
$$
where the second estimate is [one column (3)](one-column.md). For $p\le.3546$ use the second. For $.3546\le p\le .6$ the sum of squares is at most $.30^2+(p-.30)^2$ by convexity with the relaxed cap $.30$. The resulting first bound increases on this interval. For $p\ge .6$ use $\sum p_c^2\le .30p$. These three cases give $a\ge327/1250$ and the host interval in the introduction by four-palette §§6,8–9.

The ratio to the upper example is at least $3547904/3553125$. The open part includes several colours sharing the mass of linear planes. Even for a fixed omission, the repair argument uses its *own* linear-plane probability. Replacing that probability in (5) or (8) by a sum over colours would not be justified.
