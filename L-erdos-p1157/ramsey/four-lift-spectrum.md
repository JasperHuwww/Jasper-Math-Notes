# Arbitrary finite abelian slot alphabets in the fifteen-colour bound

[Proof, provisional, priority independent review] Remove **both** the exponent bound and the coprimality assumption in [slot palettes §1](slot-palettes.md). The alphabet may be any finite abelian group, growing arbitrarily fast. All the other hypotheses of that section apply. In particular (2) there is still a condition on which data determine a colour. The conclusion is an absolute positive proportion of $M^3b^3$ transversal witnesses for at most 15 colours. The binary 16-colouring is sharp in this model.

The new step uses the four possible triangles of matched lifts, with a different probability space for each triangle. It never requires sampling four actual blocks with six compatible intersections.

## 1. Reduction to nearly perfect translated partitions

Use the supports of [slot palettes §§1–4](slot-palettes.md). Suppose there is a sequence with $M\to\infty$ and a vanishing normalized count. In the following argument the quotient space will have fixed dimension 8. For successively smaller $\delta>0$ tending to zero, with $\gamma=\delta/1000$ and $\theta=\gamma/100$, we may choose a homogeneous **nine-space** in which the probability of every tested configuration is as small as desired relative to $\delta,\gamma,\theta$. Indeed for fixed $\delta$ a positive proportion of nine-spaces have identical line records by finite vector Ramsey. The expected sum of the probabilities of the bounded list of tests in a uniform nine-space is $o(1)$. Each test has $b^3$ input samples, and a projected success spans a three-space contained in $O(M^6)$ nine-spaces, among $\Theta(M^9)$ in total, with bounded multiplicity per nine-space. Choose a sufficiently far term for each $\delta$. For definiteness make each probability less than $\delta^2\gamma^3\theta^3$. By the support-box count and the sail test, violation (b) of (3) there must hold for a common active colour and a common role of the third point $h$. The first reduced row, last reduced row or sum of all nine rows places $h$ in the required role on every spoke. Use $E=\mathbb F_2^8$ for the quotient and a linear section with representatives $p_i$.

For each nonzero direction $i$ let $T_i\subseteq G$ be the heavy difference support on the spoke, always taking the order $p_i,p_i+h$. Each measure is at least $1/3-\delta$. For a line $L=\{i,j,k\}$ in $E$, there are four lifts of its plane. Write $B_0$ for the unflipped lift and $B_i$ for the one flipping the other two positions, as in slot palettes §4. For each of the four triangles of these lifts independently use the three-intersection sampling of that section and condition on all three colours being the required colour. The probability of this event is at least $\gamma^3$. Write $b_v$ for the sampled offset of $B_v$ at $h$. We suppress the dependence on $L$, the triangle and the sampled profiles.

In the triangle omitting $B_0$ the three sets are
$$
                         T_i-b_i,\quad T_j-b_j,\quad T_k-b_k.
                                                                    \tag{1}
$$
In the triangle omitting $B_i$ they are
$$
                         T_i-b_0,\quad -T_k-b_j,\quad -T_j-b_k .
                                                                    \tag{2}
$$
Indeed, the chosen set for any vertex of the triangle uses the unique direction in which it differs from *both* other vertices. Its sign is positive for an unflipped leaf and negative for a flipped one. Subtracting the two external equations on any side gives the test for the intersection of those two translated sets, with exactly these signs. This applies to both other omissions by permutation. The two-block marginal bound (5) there, followed by restriction to the three-success event, shows that in each triangle the conditional mean of every pairwise intersection measure is $o(1)$.

It follows that each $|T_i|_G=1/3+o(1)$, since the total measure of any triple is at most one plus the sum of the pairwise intersections in expectation. In each of (1) and (2) the sum of the three indicators differs from one by $o(1)$ in mean squared norm, averaging over profiles. In fact (6) there gives mean absolute error $o(1)$ and the pointwise absolute error is at most two.

## 2. A common marginal despite the four different samplings

Fix $L$ and a lift $B_v$. Its marginal selected profile in **each** triangle containing it is the uniform profile on that line conditioned on its own colour. In the three-intersection sampling the private data of the three generating vertices are independent. On each incident line a vertex supplies the two slots to the other points on that line, and the two pairs of addresses are disjoint. The probability of each colour at a line given the private data of its two inputs is its ordinary frequency, since the three letters of (2) in slot palettes are independent uniform after those private data are fixed. Conditioning on all three successes therefore leaves the three generating private data independent, and the selected inputs on different lines independent given them. On the fixed line its two inputs generate the correct conditional marginal. This marginal does not depend on which two base positions generated it, by uniqueness in the Latin table.

On this one marginal probability space write $P_{vw}$ for the private data at the intersection with $B_w$, $w\ne v$. The three variables $P_{vw}$ are pairwise independent, by taking each possible input pair. They need not be jointly independent. For a triangle containing $v,w,u$ and any test $F$ of the selected profile on $B_w$, we have
$$
   \mathbb E[F\mid\text{selected profile on }B_v]
                        =\mathbb E[F\mid P_{vw}].                 \tag{3}
$$
In the triangular sampling the third generating point, shared by $w,u$, has independent private data and its relevant slots for the two lines are disjoint. The slots at the common point of $v,w$ used by those two lines are disjoint as well. After conditioning on the private data, the success on each line involves only that line's input slots. Integrating out the third private variable proves (3). The selected profile here does not include external slots.

## 3. Degenerate triangles of Fourier magnitudes

Use normalized Fourier coefficients $\hat f(\chi)=\mathbb E_x f(x)\overline{\chi(x)}$. Thus $1_{T_i}(x+b_i)$ has coefficient $\chi(b_i)\widehat{1_{T_i}}(\chi)$. Put $f_i=1_{T_i}-|T_i|_G$ and
$$
                  \omega(\chi)=\sum_{i\ne0}|\hat f_i(\chi)|^2 .
$$
The total mass $\sum_\chi\omega(\chi)$ is bounded and tends to $255\cdot2/9$. Discard zero weights. For each line fix one realization of (1) with squared error $o(1)$, simultaneously using these choices throughout. Denote the fixed offsets by $\beta_{Li}$ to distinguish them from the random offsets.

Consider any sequence of characters for which the squared residuals in (1)–(2) at that character, divided by $\omega(\chi)$, tend to zero in expectation over each conditioned triangle. Require the same for the fixed realizations. These requirements hold except for $o(1)$ total weight with suitable vanishing tolerances, by Parseval, summation over the fixed finite number of lines and Markov. Pass to a subsequence so that the normalized coefficients
$$
                     u_i=\hat f_i(\chi)/\sqrt{\omega(\chi)}
$$
converge, writing $u_i$ also for their limiting values when clear. The limiting squared moduli sum to one. We claim the three numbers $|u_i|,|u_j|,|u_k|$ on any line form a **degenerate triangle**, meaning one is the sum of the other two.

If one is zero this follows from the approximate equation of (1) by the triangle inequality. Otherwise all three have positive limits. Write $Z_v=\chi(b_v)$ for each lift, on the common marginal of §2. In any triangle containing $v,w,u$, the normalized Fourier equation is a sum of the three $Z$ variables with coefficients among the $u_i,u_j,u_k$ and their conjugates, of mean squared norm tending to zero. Condition it on the profile on $B_v$. By (3) and contraction, $Z_v$ is within $o(1)$ in $L^2$ of the space of sums of functions of $P_{vw}$ and $P_{vu}$. This holds for each of the three choices of its two neighbours, on the very same marginal. After centering, the three single-variable subspaces are orthogonal by pairwise independence. A centred vector within $o(1)$ of each two-space sum has norm $o(1)$, since its projection on each single subspace and its orthogonal remainder all have norm $o(1)$. Consequently $\operatorname{Var} Z_v=o(1)$ for each of the four lifts.

Taking a further subsequence, their means converge to phases $a_v$ of modulus one. Equations (1)–(2) now give
$$
  a_i u_i+a_j u_j+a_k u_k=0,\qquad
  a_0 u_i+a_j\overline{u_k}+a_k\overline{u_j}=0
$$
and the other two permutations. Substituting the conjugate of the first gives $a_0 u_i=a_j a_k\overline{a_i u_i}$. Hence
$$
              \frac{a_i u_i}{\overline{a_i u_i}}
                   =\frac{a_i a_j a_k}{a_0}
$$
is the same for the three nonzero terms. They are collinear over the reals, and their sum is zero. This proves degeneracy. No division by a coefficient with zero limit is used.

## 4. A kernel of codimension at most two

Let $q(x)=|u_x|$ on nonzero vectors of $E$, with $q(0)=0$. Degeneracy means every triple $q(x),q(y),q(x+y)$ has one entry equal to the sum of the others. This also holds at repeated or zero inputs. Thus $K=\{x:q(x)=0\}$ is a subspace, and $q$ is constant on its cosets.

Normalize the maximum to one and take $q(t)=1$. Then $q(x+t)=1-q(x)$ whenever $0<q(x)<1$, and the same identity holds for $q(x)=0$. If $q(x)=1$, the third value is zero by degeneracy and maximality. Thus the set of extreme values is exactly the subspace $K+\langle t\rangle$.

Two points outside this subspace cannot sum to another outside point. Otherwise the three strictly intermediate magnitudes have the form $a,b,a+b$ after permutation. Adding $t$ to the first two points gives a new triangle with entries $1-a,1-b,a+b$. They sum to two and are all less than one, impossible. Therefore there is at most one coset outside $K+\langle t\rangle$. This proves
$$
                            \operatorname{codim}K\le2 .           \tag{4}
$$

## 5. A bounded collection of translations

Fix one direction $i\ne0$. For any subspace $K$ of codimension at most two excluding $i$, and any three distinct $x,y,z\in i+K$, form the group element
$$
   w_{xyz}=(\beta_{L_{xy},x}-\beta_{L_{xy},y})
           +(\beta_{L_{yz},y}-\beta_{L_{yz},z})
           +(\beta_{L_{zx},z}-\beta_{L_{zx},x}),                  \tag{5}
$$
where $L_{xy}=\{x,y,x+y\}$. Use every ordering of each triple. This is a fixed finite collection per $K$, although the actual translations can vary along the sequence.

For a character sequence as in §3 with $|u_i|$ having positive limit, use the subspace of §4. In the fixed realization of (1) on $L_{xy}$ the third magnitude tends to zero because $x+y\in K$. The other two stay equal and nonzero in the limit. Hence
$$
   \chi(\beta_{L_{xy},x}-\beta_{L_{xy},y})=-u_y/u_x+o(1)
$$
using the current normalized coefficients on the right. Multiplication around the triangle gives $\chi(w_{xyz})=-1+o(1)$ for **every** triple in $i+K$.

An important intersection fact is that for any three eligible subspaces $K_1,K_2,K_3$, there is a common triple in their three cosets through $i$. Indeed the intersection of the subspaces has dimension at least $8-6=2$, and its translate by $i$ contains at least four points. Its triple uses the same $w_{xyz}$ in all three lists. This is the reason for the eight-dimensional quotient and the common fixed realizations.

## 6. The third moment gives a contradiction

For a fixed positive integer $n$ and a translation operator $\tau_w f(x)=f(x+w)$ use
$$
   P_{K,n}=\prod_{x,y,z\in i+K\ {\rm distinct}}
               \left(\frac{I-\tau_{w_{xyz}}}{2}\right)^n,\qquad
   P_n=I-\prod_K(I-P_{K,n}).
$$
All operators commute. Each $P_{K,n}$ is an $L^\infty$ and $L^2$ contraction by the triangle inequality. The norms of $P_n$ are bounded by a constant depending only on the finite subspace list, independent of both $n$ and the group.

For every fixed $n$, $\|P_n f_i-f_i\|_2=o(1)$ along the original sequence. Indeed, divide each squared Fourier contribution by $\omega(\chi)$. The resulting quantities are uniformly bounded. On every sequence of characters satisfying the vanishing residual tests of §3, a subsequence with convergent normalized coefficients either has $u_i\to0$, or one of the subspaces in §5 has every multiplier $(1-\chi(w_{xyz}))/2$ tending to one. In either case the normalized squared contribution tends to zero on that subsequence. If the total error stayed positive, bounded total weight and the $o(1)$ exceptional weight would allow selection of characters with normalized errors bounded below and vanishing residuals, contradicting this argument. This uses no uniformity in $n$.

Expand $P_n$ by inclusion-exclusion. Each term $g$ of $P_n f_i$ is up to sign a nonempty product of $P_{K,n}$ applied to $f_i$ and has supremum norm at most one. For three such terms pick one subspace from each and the common translation $w$ in §5. For each term,
$$
                     \|(I+\tau_w)g\|_2\le 2/\sqrt{n+1}.
$$
By Parseval the multiplier is bounded by the maximum of $2\sqrt{1-s}\,s^{n/2}$ for $0\le s\le1$, using $s=|1-\chi(w)|^2/4$. The other factors have modulus at most one. Translating all three terms by $w$ preserves their product mean, while changing each to its negative costs at most $2/\sqrt{n+1}$ in $L^1$. Thus each product mean has absolute value at most $3/\sqrt{n+1}$.

The number of terms is bounded independently of $n$. First take the limsup along the original groups at fixed $n$, using the $L^2$ approximation and the uniform supremum bound to replace $P_n f_i$ by $f_i$ in the third moment. Then let $n\to\infty$. This gives $\mathbb E f_i^3\to0$. But the centred indicator of a set of density tending to $1/3$ has third moment tending to $2/27$. This contradiction proves the assertion.

Only the binary base geometry, rather than a binary restriction on the slot alphabet, was used in (4) and in the common-triple step. The result gives no 15-colour theorem for arbitrary Steiner triple systems.

