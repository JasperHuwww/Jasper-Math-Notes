# Large host moments without the required sign

[PROOF, provisional hand proof] This checks how [connected moments](connected-moments.md) interacts with the binary projective problem. All hosts here are full. The moment growth alone cannot rule out any sequence of products of binary projective systems.

## 1. Invariant signs

For a product Steiner table of order $n$ write $M_s x=B(x,s)$, a coordinatewise involution, and
$$
                 T_s(x,y)=(M_s y,M_s x).
$$
Suppose $n\to\infty$ and all factors are binary projective. There exist signs $J$ on the ordered cells such that
$$
    \|J\|_{\rm cut}=o(1),\qquad
    \mathbb E_{s,x,y}|J(T_s(x,y))-J(x,y)|^2=o(1).                  \tag{1}
$$
In fact the estimate on the right can be uniform in $s$. Two constructions suffice.

* At arbitrary Steiner orders $b_i\ge3$, if $\sum_i 1/b_i\to\infty$, use $J(x,y)=(-1)^{\#\{i:x_i=y_i\}}$. The mask is exactly invariant. As an averaging operator on a single part each factor has eigenvalues $1-2/b_i$ and $-2/b_i$. Its norm is at most $1-1/b_i$. The tensor product thus has operator norm at most $\exp(-\sum_i1/b_i)$, which bounds its cut norm.
* At a binary coordinate of dimension $d\to\infty$ let $m=\lfloor d/2\rfloor$. Split off two disjoint $m$-bit strings of a vector $z$, denoted by $z',z''$, and set $j(z)=(-1)^{z'\cdot z''}$. Use $J(x,y)=j(x_i+y_i)$ on this coordinate only. Every normalized Fourier coefficient on the full vector group has absolute value at most $2^{-m}$, by summing in the second string (any unused bit contributes zero for a nontrivial frequency there). Hence the cut norm on the punctured group is at most $(2^d/(2^d-1))^2 2^{-m}$ by extending the test indicators by zero. The other coordinates only average the indicators. Away from $x_i=s_i$ and $y_i=s_i$ the two moves add the same vector to both inputs before transposition. Thus the squared error is at most $8/(2^d-1)$ for every label.

These alternatives yield (1) on an arbitrary sequence by choosing the construction with smaller sum of error bounds. A subsequence with the sum bounded away from zero would have both bounded maximum order and bounded reciprocal sum, hence bounded product order.

## 2. Saturation after the projections

For every fixed $k$ use the tests $v_D=\prod_{ij\in D}J(x_i,y_j)$ for the $2^{k^2}$ patterns. They are asymptotically orthonormal, since a differing edge survives to power one and all remaining tests separate at its two endpoints after freezing the other coordinates. At either sampling convention we have
$$
                    W^T_{k,k}v_{D^t}=v_D+o_{L^2}(1).              \tag{2}
$$
Indeed this follows by telescoping the products using (1) and Jensen over the label. Thus even on the first $2^{k^2}$ singular values the raw criterion in [ambient moments (3)](../ambient-moments.md) has $B_p=2$ for every fixed $p>0$.

For a fixed $k$ even an arbitrary bounded-rank perturbation cannot prevent saturation if one has unbounded multiplicity. For the actual filtration of [connected moments §§3–5](connected-moments.md) there is a direct count needing no multiplicity argument. For every fixed $b\in(1,2]$, the family $\mathcal G_k$ constructed there has size $(1-o_k(1))2^{k^2}$. Indeed apply its polynomial estimate to $K=2$ on the full unit domain. Every monomial of the signed expansion now has weight one. Thus $Z=2^{k^2}$ and the conclusion follows. The proof of the split and projection estimates there applies unchanged to $J$. Consequently for those projection and discard choices, with either sampling convention and $p\ge1$,
$$
  \liminf_n\sum_{j\le 2^{k^2}}\sigma_j(\Pi_{\rm in}W^T_{k,k}\Pi_{\rm out}-R_k)^p
                      \ge |\mathcal G_k|.                         \tag{3}
$$
Use the diagonal of the compression in the two test bases and (2). The bound is valid for each sufficiently large fixed $k$. The error $o_k(1)$ in the size statement has no uniformity requirement in $n$.

This already occurs on powers of the order-three table, for which the direct abelian argument gives the positive-density square bound. The signs in (1) do **not** give the signed conclusion of ambient moments for the original unfiltered expansion. At fixed shape the sum for those signs tends to $(1-t)^{k^2}$ rather than growing like $(1+tr)^{k^2}$. The distinction is lost by passing to singular values.

## 3. A constraint on genuine half-density signs

Let $A$ be a half-density mark in any full Latin table with the half-regime hypotheses of [half walks §2](../half-walks.md). Use its actual sign $S=2F-1$. Denote by $P_s$ the full pullback for the $k$ by $k$ simultaneous move, with the transpose convention there. Let $u_D$ be the corresponding product of $S$. For functions $f,g$ on the two tuple spaces of bounded $L^2$ norm with
$$
                 \mathbb E_s\|f-P_sg\|_2^2=o(1)
$$
one has, uniformly for each fixed shape,
$$
             \langle f,u_D\rangle
                =(-1)^{|D|}\langle g,u_{D^t}\rangle+o(1).         \tag{4}
$$
Here all functions can be taken real. Restrict each move to the domain where all matching arms belong to the mark. On that domain $u_D$ is $(-1)^{|D|}P_su_{D^t}$ up to mean squared error $o(1)$ over labels and tuples by the angular flip. The domain moves bijectively to the corresponding marked domain on the opposite side. The fraction of labels permitted at a tuple is $2^{-2k}+o_{L^2}(1)$ on both sides by the two-moment calculation of half walks §2. Hence Cauchy transfers the two inner products multiplied by this same positive constant. This does not claim uniformity as $k$ grows.

At $k=1$ the full walk is self-adjoint and the projection of $S$ onto its eigenvalues in $[1-\epsilon_n,1]$ is $o_{L^2}(1)$ for any $\epsilon_n\downarrow0$. Otherwise use the normalized projection as both $f,g$. The mean squared move discrepancy is at most $2\epsilon_n$. In particular the entire invariant part vanishes, with no bound needed on its dimension.

For Steiner products the sign has vanishing conditional mean in $L^2$ given the full equality mask. For binary projective products one may adjoin to that mask the **actual ambient vector sums** on any sublist of coordinates with $\sum_{i\in I}1/b_i=o(1)$. Indeed any bounded function of this information differs after a move only on the union of the exceptions in §1. Taking $f=g$ equal to the conditional mean itself proves the assertion. This condition is on the half regime and does not by itself establish a strict gap.

## 4. A strict gap from an invariant sparse part

[PROOF, provisional, one orientation] The following positive consequence needs only [half cap §1](../half-cap.md), including its uniform one-sided bound on rectangles. It needs no small counts in the other two orientations. Normalize every variable by the full order $n$.

Let $F$ mark cells of a full Latin table with density $\delta$. Write $G,H$ for its row-symbol and column-symbol projections. Use the symbol move $T_s(x,y)=(M_s^{-1}y,M_s x)$ and let
$$
     R_s(x,y)=G(x,s)H(y,s),\quad
     q(x,y)=\mathbb E_s R_s(x,y),\quad d(x)=\mathbb E_y F(x,y).
$$
Thus $R_s$ is invariant under $T_s$. Define the one-orientation probability $Q=\mathbb E_{x,y,s}R_s F(F\circ T_s)$, and
$$
      \kappa=\sup_{P,Q'}\mathbb E\,1_P(x)1_{Q'}(y)(F(x,y)-1/2)
$$
over row and column subsets. Suppose $0\le U\le1$ has mean $p$, $\|U-p\|_{\rm cut}\le \epsilon$, and mean absolute discrepancy $\mathbb E_{s,x,y}|U-U\circ T_s|\le\xi$. Then
$$
 (2+p)\delta^2-\delta
      \ \le\ 2\mathbb E UF +\epsilon+\xi+2\kappa+Q .               \tag{5}
$$
In fact let $D$ be the probability of $R_s=1$ with both crosses missing. In the exact expansion the two linear terms agree under $T_s$. Thus
$$
 D=\mathbb E q(1-2F)+Q
      \le\mathbb E_x d(x)(1-2d(x))+2\kappa+Q
      \le\delta-2\delta^2+2\kappa+Q .
$$
For the first inequality use
$$
                d(x)-q(x,y)=\mathbb E_s G(x,s)(1-H(y,s)).
$$
This is a nonnegative mixture of rectangles, so the error is bounded on the required side. Conversely
$$
 D\ge\mathbb E q U-2\mathbb E UF-\xi
    \ge p\delta^2-\epsilon-2\mathbb E UF-\xi .
$$
The first bound keeps only the weight $U$, subtracts the two possible hits, and changes variables on the second one. The second uses the rectangle mixture for $q$ and $\mathbb E q=\mathbb E_s(\mathbb E_x G(x,s))^2\ge\delta^2$. This proves (5). In particular $Q=o(1)$ implies $\kappa=o(1)$ by half cap, and an asymptotically invariant, cut-uniform portion of mass bounded below cannot have vanishing marked mass at the half threshold.

## 5. Bounded reciprocal tails of arbitrary binary orders

For a sequence of products put
$$
       C=\lim_{M\to\infty}\limsup_n
              \sum_{i:b_i>M} b_i^{-1},\qquad b_i=2^{d_i}-1,
$$
where $n$ indexes increasing product orders, not necessarily every integer. Omit singleton factors. For $C<\infty$, in one prescribed orientation,
$$
  Q=o(1)\quad\Longrightarrow\quad
       \limsup_n \delta\ \le\
         \min\left\{1-e^{-C},\ \frac{1}{2+e^{-C}}\right\}.          \tag{6}
$$
In particular there is a strictly positive gap from $1/2$ even if the bounded tail is not vanishing. For $C=0$ the first bound recovers [binary factors §4](binary-factors.md). The second is useful for larger $C$. The first bound by itself ceases to give a strict half gap at $C=\log 2$.

**Tail only.** Fix $M\ge7$ sufficiently large and consider products having only factors of order $>M$ with $\sum_i 1/b_i\le K$ for a fixed finite $K$. Write $U$ for the event $x_i\ne y_i$ at every coordinate. It is invariant by §1, and its mean is
$$
       p=\prod_i(1-1/b_i)\ \ge\ \exp(-K/(1-1/M)).
$$
The integral operator with kernel $U$ is the tensor product of the individual off-diagonal operators. They have constant eigenvalue $1-1/b_i$ and other eigenvalue $-1/b_i$, so the centered product norm is at most $p/(M-1)$. In particular this bounds the cut error in (5).

At $Q=o(1)$ we have $\mathbb E UF=o(1)$ for fixed $K$. Indeed, embed the table in the product of the full vector spaces, whose order is at most $e^K n$. Use the cells of the mark in $U$ only. At every such cell the binary operation agrees with the ambient group sum. Every additive matched square entirely in this subset is therefore counted by the original $Q$. Positive mass would contradict [the abelian square bound](product-steps.md) §2 applied at the resulting positive ambient density. This applies also to a sequence of varying products with bounded remaining order, or one can use the trivial squares there.

Consequently any limiting density $d_0$ on this tail obeys
$$
    d_0\le 1-p_*,\qquad (2+p_*)d_0^2-d_0\le 1/(M-1),
    \quad p_*=\exp(-K/(1-1/M)).                                   \tag{7}
$$
The cut estimate in (7) is kept at fixed $M$, not silently treated as a vanishing error.

**Restoring the small factors.** Fix $K>C$. For every sufficiently large fixed $M$ the tail sum is eventually at most $K$. By [cyclic subsquares §§2–3](cyclic-subsquares.md), vanishing success passes to the law freezing all factors of size at most $M$ at common uniform cells and leaving the tail experiment unchanged. In a binary factor every nontrivial matched rectangle either belongs to an order-three subsystem or forms an intercalate, giving the required cyclic subsquare condition. The number of comparisons can depend on $M$. The average of the tail success probabilities of the resulting sections is $o(1)$, and the average section density is the original density. Remove a vanishing measure of sections by Markov at a slowly vanishing threshold and select a remaining section with density at least the original density minus $o(1)$. If necessary pass to a subsequence realizing the original limsup and a converging section density. Apply (7) to these sections. A bounded tail order with vanishing success gives limiting density zero. Let $M\to\infty$ at fixed $K$ in the two upper bounds (use the positive quadratic root), and then $K\downarrow C$. This proves (6).

**Supersaturation and blocks.** For fixed $M_0,K$ and products with $\sum_{b_i>M_0}1/b_i\le K$, a fixed positive excess above the right side of (6) with $C=K$ gives $\Omega_{M_0,K,\mathrm{excess}}(n^3)$ matched squares by contradiction. This is a uniform statement with a fixed cutoff. For a sequence specified only by its limiting tail one obtains a positive lower limit along that sequence. Marking all orientations of selected unordered blocks and rejecting diagonal cells preserves density up to $O(1/n)$. By [cyclic subsquares §5](cyclic-subsquares.md) the surviving nontrivial squares yield four distinct blocks on at most seven points, with bounded multiplicity. This is a **density** conclusion. Fixed palettes on a near-full host were already covered in [parallel fillings](parallel-fillings.md) without a tail condition. For $C=\infty$ the argument supplies no strict gap.

## 6. Stronger relative half cap

[PROOF, provisional] This improves (6) by localizing the marked arms, and gives a mask-wise statement even for unbounded reciprocal sums. The localization is the row-bin argument from [ambient moments §3](../ambient-moments.md) applied directly to the hit count. Only the single orientation in §4 is used.

Consider a full Latin host and a Boolean weight $W$ on its cells, of mean $w$, with
$$
      \|W-w\|_{\rm cut}=o(1),\qquad \mathbb E_{s,x,y}|W-W\circ T_s|=o(1).
$$
If the mark $F$ has $Q=o(1)$ then, uniformly on all rectangles,
$$
             \mathbb E 1_R(x)1_C(y) FW
               \le (w/2)\Pr(x\in R)\Pr(y\in C)+o(1).              \tag{8}
$$
Replace the mark by $B=FW$. Let $B'$ be **any** restriction of $B$ to a subtable and $R'_s,q'$ the corresponding two-arm weights of §4. Since the matched move preserves $R'_s$, and both crosses of $B$ must lie in the weight,
$$
 \begin{split}
  2\mathbb E q' B
    &=\mathbb E R'_s(B+B\circ T_s)\\
    &\le \mathbb E R'_s W+\mathbb E |W-W\circ T_s|+Q\\
    &\le w\mathbb E q'+o(1).                                    \tag{9}
 \end{split}
$$
Indeed the indicator of at least one of the two hits is at most $W+|W-W\circ T_s|$. Two hits are charged one additional time. The errors are uniform in the restriction because each $R'_s$ is a rectangle.

For clarity, approximate $B$ by a $[0,1]$-valued predictor $P$ with cut error $o(1)$ and bounded step approximations of $P$ to any fixed $L^1$ accuracy on a subsequence, as in [pattern compression §2](../pattern-compression.md). This uses only boundedness of $B$ and weak regularity. Then $\mathbb E q' B=\mathbb E q' P+o(1)$, uniformly. Suppose (8) fails and pass to $w\to w_0$. There are constants $w_0/2<p_0<p_1<p_2<1$ and a set of rows of positive lower proportion each with a positive lower proportion of entries of $P$ at least $p_2$. This follows by the positive excess on the violating rectangle and cut approximation.

For arbitrarily small fixed $\epsilon>0$, find a bin $I$ of these rows, of proportion $u$ bounded below in terms of $\epsilon$, all within $\epsilon$ in mean absolute difference of one row profile. This follows by step approximation with small enough error, discarding the exceptional rows. Let $J$ be the columns where the profile exceeds $p_1$. Their proportion is bounded below independently of small $\epsilon$. In each selected row at most $\epsilon n/(p_1-p_0)$ entries of $J$ have $P<p_0$. Take $B'$ to be the restriction to $I\times J$. It has mass at least $\gamma u$ for some $\gamma>0$ independent of sufficiently small $\epsilon$ by cut replacement. Thus $\mathbb E q'\ge\gamma^2 u^2$. The mass with $P(x,y)<p_0$ under $q'$ is at most $u^2\epsilon/(p_1-p_0)$. Choose the first row in $I$, the bad column in $J$ and the second row in $I$. The second row and that column determine the label, and the first row and label determine the remaining entry. Thus the loss relative to $\mathbb E q'$ is arbitrarily small **before** the size of the bin matters. Choosing $\epsilon$ small now contradicts (9). This proves (8).

This proof also works if a vanishing mass of the mark lies outside a weight intended to contain it, by discarding that mass. Positive density in the conclusion always means the full cell denominator. No bound normalized by a vanishing $w$ is claimed.

## 7. Arbitrary masks and a finite independence bound

Let the host be a product of arbitrary Steiner tables with minimum nontrivial order tending to infinity. Write $M(x,y)=\{i:x_i=y_i\}$ for the equality mask. For **any** family of masks $\mathcal U$ the weight $W=1_{\{M\in\mathcal U\}}$ satisfies the hypotheses of (8), uniformly over such families.

Indeed it is invariant. Given $x$, the mask law is the same independent bit law of probabilities $1/b_i$ as without conditioning. Given also the mask, the transition to $y$ is a product of identities on the marked positions and normalized off-diagonal transitions elsewhere. All commute, with joint eigenspaces specified by a set $S$ of mean-zero tensor coordinates and constants elsewhere. On any nonempty $S$, the absolute eigenvalue of the weighted average is at most
$$
  \mathbb E_M\prod_{i\in S\setminus M}(b_i-1)^{-1}
                  =\prod_{i\in S}2/b_i\ \le 2/\min_i b_i .
$$
The constant eigenvalue is $w$. Thus the centered cut error tends to zero as claimed. In particular for each prescribed orientation at the half regime, the cut discrepancy conditional on the mask has vanishing **average against a common rectangle**, by choosing the family of masks with positive excess and using the complementary tests. This is not a bound for rectangles chosen separately at each mask. More explicitly for the mask probabilities $\pi_m$ and any rectangle $R$,
$$
   \sup_R\sum_m\pi_m
   \left|\mathbb E[1_R F\mid M=m]-\Pr(R)/2\right|=o(1).
$$
For the lower side sum (8) on the three other rectangles in a partition by the two axes and use the total mass $1/2+o(1)$ with (8) on the complementary mask family.

For [one diagonal §1](one-diagonal.md), fix $h\ge1$. On $L=ha$ factors of binary order $a$, extend an independent set in $V_h$ by zero. Every success uses a common diagonal coordinate, of probability at most $L/a^2=h/a$ in the uniform matched experiment. Apply (8) with $W$ the entire layer. Its mass tends to $h^h e^{-h}/h!>0$. Hence
$$
      \alpha_h(a,ha)\le 1/2+o(1),\qquad
      \limsup_{\min(a,L)\to\infty}\alpha_h(a,L)\le1/2.             \tag{10}
$$
For the second assertion use both monotonicities in [one diagonal §6](one-diagonal.md) with the largest binary order $a'\le\min(a,L/h)$. This applies to one orientation with $J$ coordinates allowed. It gives no decay to zero.

## 8. Improved strict gap for bounded tails

Under §5 the stronger conclusion is
$$
                 \boxed{\quad \limsup_n\delta
                                \le \frac{1-e^{-C}}{2} .\quad}     \tag{11}
$$
It holds on every rectangle with multiplicative factor its relative area and error $o(1)$ in the full denominator.

First suppose the minimum order tends to infinity and the reciprocal sum is at most $K<\infty$. The off-diagonal part of the mark has vanishing mass by §5. Apply (8) and §7 to the event of **at least one** diagonal coordinate. Its probability is at most $1-\exp(-K/(1-1/b_{\min}))$. This suffices in the stated case.

In general fix $K>C$. Choose an integer cutoff $M_n\to\infty$ sufficiently slowly that the tail sums are at most $K$ and the average tail success after freezing the smaller factors tends to zero. Indeed both properties eventually hold to any required accuracy at each sufficiently large fixed cutoff, by §5. On selected sections with vanishing success the preceding proof applies, or if the tail order stays bounded, its mark must be empty eventually. To see the rectangle version, restrict any row and column sets to each section. If a positive excess occurred along a sequence, averaging the signed excess over the independent frozen row and column would yield sections with positive excess and vanishing success, a contradiction. Let $K\downarrow C$. The uniform fixed-cutoff supersaturation and unordered-block consequences in §5 hold with the improved threshold (11). The proof does not give a density bound below one half if $C=\infty$.

## 9. Even the comparison with different labels saturates

[PROOF, provisional] This addresses [array covariance §§1–7](../array-covariance.md) for all the full hosts admitting §1 with uniform error over labels. Use
$$
     U_{st}(\mathbf x,\mathbf y)
             =(M_t^{-1}\mathbf y,M_s\mathbf x)
$$
also for the pullback. In (3) replace the walk by the difference of the mean of $U_{ss}$ under **any** label distribution and the mean of $U_{st}$ under a distribution $\nu$ of label pairs uniformly absolutely continuous with respect to the uniform product. For each fixed $k$ this means sets of product probability $o_n(1)$ have $\nu$-probability $o_n(1)$. The distribution may depend on $k$ within this order of limits. The lower bound becomes $(1-o_k(1))2^{k^2}$, so the exponential rate still saturates.

Indeed for fixed $s,t$ put
$$
         a_{st}=\Pr_{x,y}\{J(x,y)=J(M_t^{-1}y,M_s x)\}.
$$
For each $s$, $\mathbb E_t |2a_{st}-1|\le4\|J\|_{\rm cut}$. To see this multiply by the sign $h(t)$ of the bias and average. Change $t$ to $v=M_t^{-1}y$. With $L(v,y)$ the table entry at $(v,y)$ the resulting test of $J(x,y)$ is
$$
                        J(v,M_s x)h(L(v,y)),
$$
separated at each fixed $v$. Thus $a_{st}\to1/2$ in probability under $\nu$. For independent vertices the sum over all $D$ of the comparison pairings $\langle v_D,U_{st}v_{D^t}\rangle$ divided by $2^{k^2}$ is the probability that every tested position has agreeing signs, by the expansion of a product of equality indicators. This is at most $a_{st}^k$ by keeping just a matching. In the distinct convention add $o_n(1)$. Consequently the mean comparison contribution to this normalized trace is at most $2^{-k}+o_n(1)$.

Restrict to $\mathcal G_k$ at cost at most its omitted fraction, since every individual pairing has absolute value at most one. Apply (2), retaining the common contribution for the chosen label distribution by uniformity of (1). The projections and discarded operators of connected moments §5 cost $o_n(1)$ at fixed $k$. The trace on the selected tests is now at least $(1-o_k(1))2^{k^2}$ after taking the lower limit in $n$. Trace duality and Hölder prove the assertion for $p\ge1$. With no discarded operators the upper bound follows from norm at most two. This includes comparing a dense subset of labels to independent labels from that subset. No conclusion is made for singularly concentrated comparison laws.

## 10. Explicit finite relative cap

This variant of [half cap §1](../half-cap.md) makes (8) effective without a predictor subsequence. Use the same convention as §6 with arbitrary $W\in\{0,1\}$, $w=\mathbb E W$ and $B=FW$. Let
$$
   \Delta=\|W-w\|_{\rm cut}+\mathbb E|W-W\circ T_s|+Q.
$$
For $0<\lambda\le1$ define the following numbers, with $h_0$ unrelated to the layer index:
$$
 \begin{split}
 h_0&=\lambda/2,\qquad \tau=h_0^5/256,\quad
      \epsilon(m)=\tau(\lambda/(4m))^2,\\
 N&=\lfloor(8/(\tau\lambda))^2\rfloor+1,\quad M_0=2,\qquad
 M_{j+1}=M_j\,2^{\lceil\epsilon(M_j)^{-2}\rceil},\\
 R(\lambda)&=\frac{3h_0^5}{64}
                       \left(\frac{\lambda}{4M_N}\right)^2 .
 \end{split}
$$
Then
$$
 \sup_{U,V}\mathbb E1_U(x)1_V(y)(B-w/2)\ge\lambda
                 \quad\Longrightarrow\quad\Delta\ge R(\lambda).    \tag{12}
$$

To prove this choose a witnessing rectangle $U\times V$. Starting from the row partition by $U$, at a stage starting with $m$ parts split by row sides of cut witnesses against the row average of $B$ until cut error $\le\epsilon(m)$. The row average keeps the individual columns. Every split increases mean square by at least $\epsilon(m)^2$ by projection onto the refined space. The end partition starts the next stage. Total energy at most one gives a stage with mean absolute change from beginning average $P$ to end average $P'$ at most $\tau\lambda/8$, and $m\le M_N$. Indeed the squared $L^2$ change is the stage gain.

Some starting part $I\subseteq U$ of proportion $u\ge\lambda/(4m)$ has excess at least $h_0 u$ on $I\times V$ in the full denominator and mean absolute change on its rows at most $\tau$. The parts below the size threshold lose at most $\lambda/4$ of the total excess, low excess parts at most $h_0$, and parts with large change at most $\lambda/8$. Write $p(y)$ for the row average on $I$ and $J=\{y\in V:p(y)\ge w/2+h_0/2\}$. This set has proportion at least $h_0/2$ and the marked mass of $B$ on $I\times J$ is at least $h_0^2 u/4$. The weaker size estimate than in the unweighted half case matters when $w$ is small.

Use $B'$ equal to this restriction and $q'$ as in §6. Then $\mathbb E q'\ge h_0^4u^2/16$. On $I\times J$ the number of labels hitting any fixed column in $B'$ is at most $un$, so $q'\le u$. Replacing $B$ by $P'$ in $\mathbb E q' B$ costs at most $\epsilon(m)$ by the rectangle mixture. Replacing $P'$ by $P$ costs at most $\tau u^2$. The finite form of (9) is $2\mathbb E q'B\le w\mathbb E q'+\Delta$. Therefore
$$
 \Delta\ge h_0\mathbb E q'-2\epsilon(m)-2\tau u^2
      \ge (h_0^5/16-4\tau)u^2\ge R(\lambda).
$$

For example, at $L=ha$ put $w_h=\binom{ha}{h}a^{-h}(1-1/a)^{ha-h}$. An independent set of density at least $1/2+\eta$ in the layer would have
$$
                  (h+2)/a\ \ge\ R(\eta w_h).                     \tag{13}
$$
Here $h/a$ bounds $Q$ by the union bound on common diagonals and $2/a$ bounds the cut error by §7. Since $w_h\ge(1-1/a)^{ha}\ge e^{-3h/2}$ at $a\ge3$ (use $\binom{ha}h\ge a^h$), one may replace $w_h$ by $e^{-3h/2}$ for a fixed explicit sufficient cutoff. This bound is very large. It gives a finite estimate above one half and does not provide any gain below one half.

## 11. Explicit obstruction to (H) on every dense restriction

[PROOF, provisional] Use [trilinear compactness §1](../trilinear-compactness.md) for the notation $b(f)$, $A(f)$, $L(f)$ and $L_0(f)$. The sign construction below produces its obstruction (2) directly. In every sequence of products of binary projective systems of growing order one can choose balanced signs on the full grid with
$$
      b(f)+L_0(f)=o(1),\qquad A(f)\ge \delta^2-o(1)                \tag{14}
$$
for **every** restriction of density at least $\delta$, simultaneously. The same holds for any products of Steiner systems with divergent reciprocal sum. The choice of orientation is arbitrary. Thus none of these restrictions has (H). This includes cases covered by (11) and cases with uniform supersaturation at every density.

It suffices to find cut-small signs with $L_0=o(1)$ on the full table and with $o(1)$ probability of a sign change on a common-label move. Indeed restricting the table only cuts down the rows and columns of each $C_{s,t}$, which can only decrease $b(C_{s,t})$ by the sum-of-squares formula on each axis in turn. The mean common move has mass at least $\delta^2$ by Jensen on the restricted matching sizes. Removing moves cannot increase the unnormalized error in preserving the signs. The mean of the signs tends to zero by cut smallness. Flip $o(n^2)$ entries to achieve counts of the two signs differing by at most one. This costs $o(1)$ in all averages by the uniform vertex marginals on the full table, including each occurrence in the independent fourth moment. Finally $L\ge A^4$.

**Divergent reciprocal sum.** Take mask parity as in §1. The independent $L_0$ factors. In a factor of order $b$ with $s\ne t$, the matrix $C_{s,t}$ is negative exactly on two disjoint permutation matchings. Indeed one is $y=x$ and the other is $y=M_t M_s x$, with no common point by Latin uniqueness. The normalized inner product of two rows with intersection size $a$ of their negative supports is $1-4(2-a)/b$. Here $\mathbb E a=4/b$ for independent rows including repetitions. At $b\ge7$ the loss of the mean square from one is at least
$$
             (8/b)(1-4/b)(2-4/b),
$$
by $0\le 2-a\le 2$. At $b=3$ different rows have intersection one, giving mean square $11/27$. These are all the needed cases. Including $s=t$ the factor is bounded by $1-1/b$ in all cases. Taking products proves the assertion.

**Growing binary coordinate.** In §1 replace the quadratic phase by independent uniform random signs $\chi$ on the full binary vector space, testing $\chi(x_i+y_i)$. A quadratic phase alone is unsuitable here since a derivative can be a character. On the full additive group the expected fourth average of this test is at most $6/(b+1)$ by collision among the four sums. For independent labels the tested function on a pair with sum $z$ is $\chi(z)\chi(z+s+t)$. Among the eight arguments over the sampled rectangle any two are distinct linear forms of the six independent uniform vectors. Their equality costs $1/(b+1)$, including the case $s=t$. Thus the expected independent fourth average is at most $28/(b+1)$. Returning to nonzero independent vectors costs $O(1/b)$ by conditioning. The discrepancy between table and group moves also costs $O(1/b)$, by the probability of one of the tested letters being equal to its moving label. Both fourth averages are nonnegative, so a deterministic sign choice makes their sum $o(1)$. The common-move error is $O(1/b)$ uniformly in the sign choice by §1. Other coordinates may be ignored.

The bounds in the two constructions again combine by taking the better one along the sequence. Any comparison law uniformly absolutely continuous relative to independent labels also has vanishing fourth average, since the nonnegative conditional fourth averages are bounded by one.

**Arbitrary bounded Latin factors.** A separate deduction uses the implication from (H) to uniform trilinear approximation in [trilinear compactness](../trilinear-compactness.md). If an arbitrary Latin product has a growing number of nontrivial factors of bounded order, no dense restriction admits that approximation. On one such factor of order $b$ expand the identity
$$
 \sum_{i,j}
   (1_{x=i}-1/b)(1_{y=j}-1/b)(1_{s=L(i,j)}-1/b)
                    =1_{s=L(x,y)}-1/b .
$$
All lower terms cancel by the Latin property. On every retained cell the right side equals $1-1/b$. One of the $b^2$ terms therefore has positive trilinear mean at least $\delta(1-1/b)/b^2$. The selected test functions on any axis are centered and have norm at most one, and across distinct coordinates they are orthogonal. A bounded partition space cannot retain a fixed correlation for the whole family, by Bessel and the fact that the marginal of the retained cell measure on each axis is at most uniform. This argument alone gives no common-move invariant signs for an arbitrary Latin operation.

## 12. What saturation on one layer forces

[PROOF, provisional] Keep the assumptions of §6 and suppose $w\to w_0>0$ and $\mathbb E B=w/2+o(1)$ for $B=FW$. The other two projections are **not** assumed cut-uniform. Then
$$
     \|B-w/2\|_{\rm cut}=o(1),\qquad
     \mathbb E_{s,x,y}R_s\,|B+B\circ T_s-W|=o(1).                 \tag{15}
$$
In the second conclusion the arms may come from the **entire** original mark $F$, even outside the saturating layer. The first claim uses (8) and the complementary three rectangles for the other direction. The positive part of the second discrepancy has weighted mean at most $Q+\mathbb E|W-W\circ T_s|$. Its signed mean is $o(1)$ by the first claim, the cut of $W$, and the rectangle representation of $R_s$. This proves (15).

For example let $W$ depend on the equality mask of a Steiner product with growing minimum order. For any further mask subset $W'\le W$, (8) applied to $W'$ and $W-W'$ shows
$$
              \|FW'-(\mathbb E W')/2\|_{\rm cut}=o(1)
$$
uniformly in the choice of subfamily. In (15), whenever the two arms are occupied the two opposite cells in the layer have opposite signs up to vanishing full error, even after imposing arbitrary additional restrictions. No claim follows for restrictions costing an unbounded change of measure.

There is also a signed moment gain compared with simply using the density $w_0/2$. Take
$$
              S=(2B-W)/\sqrt w,\qquad t=w .
$$
The cut norm of $S$ tends to zero and $\|S^2-1\|_{\rm cut}=o(1)$ since $S^2=W/w$. In particular the product test maps of [ambient moments §2](../ambient-moments.md) have norms at most $1+o(1)$ at each fixed shape. Each factor $1-t S(x,y)S(T_s(x,y))$ is nonnegative. By (15) its difference from $1+W$ on the marked rectangle has vanishing absolute mean in the full denominator, averaged in $s$. This is an assertion about $F$-arms, not every host move.

Write $d_s$ for the fraction of $F$-arms at label $s$. In the host integral discard all arrays not using these arms. For fixed $k$ first work with replacement and telescope the $k^2$ bounded factors to $1+W$ on the restricted arrays. The one-coordinate error summed with all remaining restrictions dropped is $o(1)$ at each position. The remaining cut errors from replacing $W$ by $w$ cost $o(1)$ by fixing the other coordinates, since each step tests one position of a simple bipartite graph. This gives
$$
      \mathcal M_t\ge (1+w)^{k^2}\mathbb E_s d_s^{2k}-o(1)
                   \ge (1+w)^{k^2}(\mathbb E F)^{2k}-o(1).        \tag{16}
$$
Passing to distinct tuples costs $o(1)$. Thus for $p>1$ and $p'=p/(p-1)$ the host moment rate is at least
$$
                  \frac{(1+w_0)^p}{(1+w_0^{p'})^{p-1}} .          \tag{17}
$$
Indeed expand as in ambient moments (7) and use Hölder with dual sum $(1+w^{p'})^{k^2}$. The connected selection and projections in [connected moments §§2–6](connected-moments.md) also apply, using $1<b_0<1+w_0$ in the selection and taking the limit in $n$ first. Distinct from the host upper bounds, the uncompressed sign integral itself has the required exponential growth (16). For $p=2$ the rate is $1+2w_0/(1+w_0^2)$, strictly larger than $1+(w_0/(2-w_0))^2$ when $0<w_0<1$.

At $L=ha$, equality in (10) along a subsequence supplies the hypotheses with $w_0=h^h e^{-h}/h!$. In particular, if the set is independent, a uniform layer-compatible matched square with both middle cells in the set must have exactly one outer cell in it apart from vanishing full error. To pass to a conditional statement one must separately check the denominator. The two middle hits and membership of the first outer cell in the layer have probability at least $w(\mathbb E B)^2-o(1)$ by the cut of the mask and Jensen. Thus the conditional error for this particular event tends to zero. This uses no additional claim that the whole host is half marked.
