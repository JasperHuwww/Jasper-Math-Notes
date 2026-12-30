# Localizing crossed pairs by requiring the matched positions too

[PROOF mod LIT, provisional.] This is an extension and alternative localization for [horizontal pivots §§3–6](../horizontal-pivots.md). The new point is a fixed finite collection of **fully prescribed projected squares**. The cost of the comparison at each projected square can precede the choice of the density of the violating set. The collection need not form a subgroup.

The concurrently developed [primitive pivots §§1–5](../horizontal-primitive-pivots.md) implements this same matched-position requirement directly for arbitrary abelian projected groups, avoiding division by two on the prime-to-$p$ part. Sections 6–7 there also give a different one-average hole without the inverse input. The account here uses the $p$-primary chart and a separate abelian-step comparison.

## 1. Setting and conclusions

Use the cover of [integer charts §1](integer-charts.md), with arbitrary finite abelian $p$-group $V$, central $\mathbb F_p$-space $Z$ and alternating $B:V\times V\to Z$. Put $\lambda=\lambda_p^\infty$. Use the three cyclic pivot charts of [horizontal pivots §1](../horizontal-pivots.md) on $ABC=1$. The first chart has inputs $x=A,y=B^{-1}$, the others cyclically. The letter $B$ of the group triple is separate from the cocycle. Fix $p>3$ and $j\in\{2,3\}$ prescribed pivots. A single mark $0\le f\le1$ is used in all slots.

Suppose the actual four-mark averages vanish at these pivots. For every fixed $\eta>0$ there is $a>0$, independent of $\delta$, such that for each fixed $\delta>0$ all but $o(1)$ of the projected cells of the whole board satisfy the following implication. If the central density at that cell exceeds $\lambda^j+\eta$, there is an indicator $T$ of bounded complexity in [integer charts (2)](integer-charts.md) with
$$
                \mathbb E T\ge a,\qquad
                \mathbb E fT\le\delta\,\mathbb E T .                \tag{1}
$$
The complexity may depend on $\delta$. Projections of the two inputs in all charts are invertible recodings of each other and the tests have the same form after a pivot change. All expectations in (1) are on the cell. The proof uses the central inverse theorem, but the purely crossed lemma in §3 below uses only abelian counting.

## 2. Selecting one sum reading

Fix the projected cell $s$. In the first chart write $x=(i,u), y=(k,v)$, $b=B(i,k)$. The three sum readings are
$$
              u+v,\quad u-2v-b,\quad v-2u+b .
$$
They sum to zero and are pairwise independent uniform under the original central law, by determinant $\pm3$. This is independent of the exponent of $V$. At pivot $d$ let $E_{d,s}$ be the set of values of its sum reading where the conditional mean of $f$ exceeds $\rho>0$. At most $j\rho$ of the mark mass on this cell is outside their simultaneous preimage.

For fixed $\eta$ choose $\rho,\gamma,\epsilon>0$ so that
$$
                  (\lambda+2\gamma)^j+\epsilon+j\rho<\lambda^j+\eta .
$$
If the cell density is above the stated threshold, some $E_{d,s}$ has density $>\lambda+2\gamma$ on a coset of a subspace of codimension at most $b_*=\lceil\epsilon^{-2}\rceil$. For two pivots take the whole space and use independence. For three, write the support indicators in cyclic order as $A_1,A_2,A_3$ on $Z$. In the average of $A_1(w)A_2(w')A_3(-w-w')$, replace $A_1$ by its conditional mean on cosets of the common kernel of the characters where its normalized Fourier coefficient exceeds $\epsilon$ in magnitude. Parseval bounds their number by $b_*$. The remaining Fourier terms have absolute sum at most $\epsilon$ by Cauchy on the other two coefficient arrays. If no such coset exists, bound the conditional mean by $\lambda+2\gamma$, then the other two support means separately by the same number. This contradicts the displayed choice.

## 3. A conditional crossed count on a dense set of projected cells

Fix a pivot, a set $S$ of projected cells of density bounded below, and at each $s\in S$ a set $E_s$ of sum readings of density $>\lambda+2\gamma$ on some coset of codimension $\le b_*$. Extend the sets by zero elsewhere. We show that on a positive proportion of projected squares, **all four positions** lie in $S$ and the conditional probability of both crossed readings lying in the prescribed sets is at least $c>0$. The proportion can depend on the density of $S$. The constant $c$ depends only on $p,\gamma,b_*$. All counts here allow the identity.

Use $q=i+k$, $r=i-k$, $z=2(u+v)$ in this pivot, and write $E_s$ also for the rescaled set of $z$. A crossed step goes from $(q,r,z)$ to $(q,r+d,z+B(r,d))$, where $d=2h$ and $h$ is the projected group step up to reversal. The matching projections in these coordinates are
$$
                  (q\pm d/2,\ r+d/2).                               \tag{2}
$$
Indeed the crossed projections in input coordinates are $(i,k),(i+h,k-h)$, and the other positions are $(i+h,k),(i,k-h)$. Halving in $V$ is legitimate. Given a projected square the conditional crossed probability is the uniform average over $z$ with this displacement.

Choose $m$ with $\lambda_m<\lambda+\gamma$ and use the whole horizontal graph $\mathcal H_m$ on $n_0$ vertices $(r_i,b_i)$. Put $D=p^{b_*n_0}$. Choose a common list $t_1,\ldots,t_M\in Z$ as in [horizontal pivots §3](../horizontal-pivots.md). Here are details accounting for the dependence on the density of $S$. At each $s\in S$ fix a good coset and kernel $K_s$. With probability at least $p^{-b_*M}$ all samples lie in $K_s$. Conditional on this event, for $z$ in the good coset and $y$ uniform in $K_s$, the empirical mean
$$
                     M^{-1}\sum_\nu 1_{E_s}(z+y+t_\nu)
$$
differs from the good coset mean by expected absolute value at most $1/\sqrt M$, averaging over samples and $y$. Take $M$ so large that with conditional probability at least half the mean absolute error in $y$ is at most $\gamma/(2D)$. This acceptance does not depend on the representative $z$. Fix one list giving a positive fraction of accepted cells and fix $z$ belonging to their good cosets on a still positive fraction by averaging (each coset has mass at least $p^{-b_*}$).

At these cells write $\Psi_s$ for a list of $b_*$ linear forms cutting out $K_s$, padding as needed. On this positive-density set with auxiliary variables $U=(U_1,\ldots,U_m)\in V^m$, choose a positive-density common code for
$$
                 \Psi_s B(r,U_i),\qquad \Psi_s B(U_i,U_l)
                     \qquad(1\le i,l\le m).
$$
Use the abelian homomorphism counting input of [integer charts §2](integer-charts.md) on $V^2\times V^m$. Take independent uniform $q,r,U$ and uniform $H_1,\ldots,H_m$ as parameters, with $L:\mathbb Z^m\to V$ sending unit vectors to the $H_i$. Write $v_i=L\widetilde r_i$ using fixed integer representatives. Require that same code at all
$$
 \begin{aligned}
           &(q,\ r+v_i,\ U+(\varepsilon_l H_l)_l),\\
           &(q\pm(v_j-v_i)/2,\ r+(v_i+v_j)/2,\ U)
                                        && (ij\text{ an edge}),
 \end{aligned}                                                       \tag{3}
$$
for all vertices and toggles $\varepsilon_l\in\{0,1\}$. Every shift is a homomorphism in the parameters, including division by two. Thus the event has probability bounded below independently of group size. The second line enforces the matched positions. For each fixed edge the projected square determined by $(q,r+v_i,v_j-v_i)$ is uniform before selection. Indeed some coordinate of $\widetilde r_j-\widetilde r_i$ is a unit modulo $p$, and $q,r$ are independent uniform translates.

At each vertex cell the single and double toggles show that $B(H_l,H_{l'})$ and $B(r,H_l)$ all belong to its own $K_s$. Apply the induced alternating map modulo $p$ to $b_i$ to get $e_i$. Then the translated central vertices
$$
             z+B(r,v_i)+e_i+t_\nu+y
$$
meet the edge transition law exactly, for a common uniform list index $\nu$ and $y$ uniform in the intersection of the chosen vertex kernels. The intersection has index at most $D$, so the empirical error at any vertex after averaging is at most $\gamma/2$. Indeed its translate by $B(r,v_i)+e_i$ lies inside the designated kernel and has relative density at least $1/D$ there. Thus the expected number of occupied vertices exceeds $n_0(\lambda_m+\gamma/2)$. Deleting one endpoint of each occupied edge shows that the expected occupied edge count exceeds $n_0\gamma/2$.

For a **fixed** successful choice in (3) the law of the common central translate is bounded above by $D$ times uniform. Some edge therefore has conditional crossed probability at least
$$
                   c=n_0\gamma/(2D|E(\mathcal H_m)|)>0.             \tag{4}
$$
Since (3) has positive probability and each edge has uniform unrestricted projected law, a union bound gives the claimed positive proportion. Only that proportion pays for the rare choice (3). The lower bound (4) has no loss depending on the starting density. This argument also works for bounded projection sizes.

## 4. Local holes and the threshold at several pivots

At the selected pivot, conditional on a projected square and compatible central sum readings at its crossed ends, the two input pairs there are independent uniform in their respective sum fibres. This follows by sampling $u,t$ independently given $u+v$ in the central walk $(u,v)\mapsto(u+t+B(i,h),v-t-B(k,h))$. Thus the conditional crossed probability in (4) gives an actual two-mark crossed average at least $c_0=\rho^2 c$ at that projected square.

Choose $a=c_0/4$ and $0<\delta<1$. Use the plus box inverse theorem as in [central cap §3](../central-cap.md) to choose, at each cell and tested pivot, the conditional mean $M_s$ of $f$ on a bounded test partition with $\|f-M_s\|_{\Box,+}\le\epsilon_0<c_0\delta^2/8$. The test complexity in (1) covers every union of those atoms. If a positive fraction of cells violate (1), choose one pivot by §2 on a positive fraction of them. At each violating cell $\Pr(M_s<\delta)<a$ in this pivot. On every projected square given by §3 all four cells violate (1). Replace both matched factors by their respective $M_s$ at cost at most $2\epsilon_0$ using the matched plus bound. The two lower tails together cost at most $2a$ in the crossed probability by their uniform central marginals. The conditional four-mark average is at least
$$
                      \delta^2(c_0-2a)-2\epsilon_0>0 .
$$
This contradicts vanishing on a positive fraction of projected squares and proves (1).

If $\lambda>0$, take $\eta=(\lambda-\lambda^j)/2,\delta=\lambda/2$. The relative estimate of [integer charts (2)](integer-charts.md) on the complements of the detected holes yields
$$
       \mathbb E_s\left(\mathbb E f_s-
          \max\{\lambda^j+\eta,\lambda(1-a/2)\}\right)_+=o(1).
$$
In particular the limiting density threshold at $j$ pivots is strictly below $\lambda$ under this hypothesis, now for unbounded projected exponent. Pullback and abelian-step comparison as in integer charts §9 transfer the global bound to finite groups of class at most two with derived exponent dividing $p$. For simultaneous pivots when removing an abelian direct factor, fix the two starts on that factor in the original chart. At zero step there they give one fixed cell, independently of the pivot, since the changes of chart are bijections on the factor's cells. Sum the nonnegative counts over the chosen pivots before selecting the slice. No assertion for a general nonsplit ambient product of subgroups is used.

For the purely crossed problem at these pivots, §3 and §2 directly give the upper threshold $\lambda^j$ by taking a positive fraction of cells exceeding it by fixed slack. The lower bound follows from the translated intersections of [horizontal pivots §2](../horizontal-pivots.md). This equality applies on the covers and on the corresponding class-two groups, using pullback and the same abelian direct-factor comparison with the unused slots set equal to one. It does not settle the actual four-mark threshold at $\lambda^j$ if $\lambda>0$. At three the three sum readings are dependent, and the lower example already works simultaneously at all pivots in the exponent-three subclass.
