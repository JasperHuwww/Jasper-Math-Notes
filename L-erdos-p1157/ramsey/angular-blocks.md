# Bounded propagation, angular images and exact blocks in the limit

[JOINT PROOF, provisional hand proof for review] This combines the local rectangle bound of the parallel [comparison parity §§1–4](../comparison-parity.md) with [weighted grid §§1–4](weighted-grid.md). We give another proof of the quarter bound in comparison parity §5. The aim of replacing the selection kernel is to control the **number** of components at smaller densities, and to transport the strip test through arbitrary fixed numbers of angular transpositions.

## 1. Setting and the strip input

Use a half-regime host of order $n$ with $N=o(n^3)$ as in weighted grid §4, and the same comparison on a uniform matching label $i$, possibly with auxiliary randomness. In particular $f(x,k)$ is the sign on $X\times Y$ and
$$
          f(x,k)=s_{wk}c_w(x)h(k,P_i x)
                              \quad(k\in S_w,\ x\in A_i)          \tag{1}
$$
up to vanishing full mean error. Use $D(i,k)=\Pr(k\in S_w\mid i)$ and $d_k=\mathbb E_i D(i,k)$. We may assume positive limiting comparison density. The cuts and flips used below are those of [half cap §7](../half-cap.md). Write $N_t:X\to Y$ for the partial matching at symbol $t$, and $T_t$ for its inverse.

We also allow a variant with a probe host on $X\times Y\times Z'$ for $f$ and a separate matching host on $X\times I\times Z$ for the maps at $i\in I$, with any signs $v(z,k)$ in place of $h(k,z)$. In this variant assume both hosts are in the half regime and impose the following strip input separately. Write $m=n/a_n$ for the scale of the full row and column classes of $f$ in [comparison classes §§1–6](../comparison-classes.md), which apply even to this variant. All norms on single axes are probability norms, and Hamming distances on a strip use the size of the strip.

**Strip input.** There is a set $S\subseteq Y$ of density tending to $s>0$ such that at every fixed positive Hamming radius, after removing any fixed positive fraction of rows, the remaining rows of $f$ on $S$ can be covered by $o(m)$ balls. Here the removed rows can be chosen for each radius and fraction. In the single-host case this holds on typical dense $S_w$ by weighted grid §4.1. More precisely, for each fixed lower bound on their density we may discard a set of indices of probability $o(1)$ and have the assertion along every remaining sequence, by slow diagonal selection over the radius and exception fraction. A statement for one deterministic strip in the two-host case does not assert it for every $S_w$.

## 2. Passing selected walks to a step approximation

For any array $0\le L(i,k)\le 1$ set
$$
      J_k^L(x,z)=\sum_i E(x,i,z)L(i,k),\qquad
      R_k^L=\tfrac12\left(\mathrm{Id}+J_k^L(J_k^L)^*\right),
$$
using the matching host and operator action by averaging. In particular $0\le J_k^L\le G$ for its ambient shadow $G$. Variable $k$ is unchanged throughout these walks. By the rectangle bound, the sum of $D-1/2$ over any rectangle is at most $o(n^2)$ uniformly, including in the two-host case.

Pass to a subsequence. There are arrays $P=P_n$ with
$$
    0\le P\le1/2,\qquad
    \mathbb E_k|\mathbb E_i P(i,k)-d_k|=o(1) ,
$$
such that for every fixed $b\ge1$ and **uniformly** over $0\le q(x)\le 1$,
$$
       \mathbb E_k\| (R_k^D)^b q-(R_k^P)^b q\|_1=o(1).            \tag{2}
$$
The input is independent of $k$ and may depend on the full host and on the comparison data. It need not be a cut test of bounded combinatorial complexity.

Here is the construction. Successively refine partitions of the two axes so that the rectangle distance from $D$ to its cell means $P_j$ is at most $2^{-j}$ in full probability units. At each step split by the two sides of a violating rectangle. The increase of squared norm of the cell means is at least $4^{-j}$ by orthogonal projection. The number of cells is therefore bounded for each fixed $j$. For fixed $j$, the mean excess of $P_j$ over $1/2$ vanishes by the rectangle bound, summing over the bounded list. Extract limiting squared norms $e_j$ at all fixed levels. Choose $j_n\to\infty$ slowly so that for $Q=P_{j_n}$ the squared norm tends to $e_\infty=\sup_j e_j$ and the mean excess still vanishes. Put $P=\min(Q,1/2)$. It has vanishing rectangle distance to $D$, which gives the degree assertion by taking both signs. Moreover
$$
       \limsup_n \|P-P_j\|_1\le\sqrt{e_\infty-e_j}                 \tag{3}
$$
by nesting before clipping.

To verify (2), consider a single step on input $g(x,k)\in[0,1]$ constant on each of $q_0$ classes of $k$ for fixed $x$, with a common partition across $x$. For fixed $z$ and one class, $(x,i)$ with $E(x,i,z)=1$ is a matching. Thus
$$
   \mathbb E_{k,z}|((J_k^D-J_k^P)^*g_k)(z)|
                            \le q_0\|D-P\|_{\square}.             \tag{4}
$$
For each class, split the sign of the test on $k$ into positive and negative parts, and understand the rectangle norm on the right as the supremum against two signed unit-bounded factors, at most four times the set version by layer cake. The same proof fixes $x$ for a forward step. The $L^1$ operator norms are at most one. For **arbitrary** inputs in $[0,1]$, replacing $P$ by $P_j$ at one step costs at most $\|P-P_j\|_1$ in the full mean by Latin uniqueness. Expand a fixed lazy power into paths and telescope $D$ versus $P$ with a prefix using $P$ at the input end. Approximate that prefix's output by the same prefix at fixed $P_j$. This costs at most its length times (3) for each of the two terms. The approximated prefix has the fixed finite number of probe classes of $P_j$, so (4) applies and tends to zero at fixed $j$. Now let $j$ grow. This proves (2). Directly using the number of cells at $j_n$ against the cut error would be unjustified.

## 3. Every odd image misses a component

Start with $S$ and send it forward by a word of independent uniform symbol matchings in the probe host. Use $T_t$ from labels to rows and $N_t$ from rows to labels, alternating as needed. For a word $\omega$ of odd length $l$ write $D_\omega\subset X$ for its surviving image. For each fixed length its density is $s2^{-l}+o(1)$ in mean absolute error. Indeed at each fresh step the domain cut captures half the previous set, and the maps are injective. For a fixed deterministic $S$, for all but $o(n)$ probes with $d_k$ bounded below, on subsequences with $d_k\to d>0$ one has the following conclusion after further extraction.

There is a maximal partition into $r$ paired components of $J_k^P$ as in weighted grid §4.2, with
$$
     r\ge2,\qquad
     |X_j|/n,\ |Z_j|/n\to p_j\ge2d,\qquad
     \mathbb E_\omega\min_{1\le j\le r}
                 |D_\omega\cap X_j|/n=o(1)
                      \quad(l\text{ fixed odd}).                 \tag{5}
$$
Moreover in the single-host case the components of a typical fixed probe may first be chosen on a subsequence with the last assertion in probability over all dense $S_w$. This uses the order of quantifiers of weighted grid §4.2.

**Proof.** Transpose the strip templates $l$ times using the same letters. The original source row $x$ of a template is sent by the opposite alternating word $N_{t_1},T_{t_2},\ldots,N_{t_l}$ to its probe $k$. The sign of the template acquired on the other axis is $(-1)^l$. For each word this partial map of source rows is injective. The full mean comparison error with the transported template on $D_\omega$ is bounded by the initial full mismatch plus $o_l(1)$. For the latter, before any step fix the preceding letters. Both the row position and the entry position are then injections of their original variables. A failed flip at the fresh letter costs at most the ordinary $o(n^3)$ count in those three variables. Later letters can only discard positions. Thus at any fixed positive tolerance the same cover and counting argument as in weighted grid §4.1 works for the surviving probes at each word, in mean over the words.

In detail let $C_\omega(k)$ indicate membership in the image of the source-row map above. For some fixed $\theta>0$ determined by the full column radius, for all fixed $b,h>0$ with $b$ integral, that argument gives
$$
 \mathbb E_{k,\omega} C_\omega(k)
   1_{\{\Pr_y[((R_k^D)^b1_{D_\omega})(y)<h]\le\theta\}}=o(1).
$$
The even-step kernel operator used in that argument starts with the transported template. It uses the actual signs and the actual $D$ only. The bounded net, exceptional-column tails and full column class sizes are unchanged. By (2) and Markov the assertion holds for $P$ with $\theta/2,h/2$ in place of $\theta,h$. This transfer comes **after** the signed template argument.

For the matching host, the margins of $J_k^P$ are $d/2+o(1)$ in mean over the row or symbol axis for typical $k$ with $d_k\to d$. This follows from the two cuts with $P(\cdot,k)$ as a test and the degree assertion of §2. Choose a maximal component partition as in weighted grid §4.2. The margin and the cap $J_k^P\le G/2$ now give $dp_j/2\le p_j^2/4$, so $p_j\ge2d$. If every component is hit in positive mass, the growth proof there for the lazy powers applies verbatim to $J_k^P$, which is nonnegative, bounded and has these margins. Thus (5) with the extra $C_\omega(k)$ weight follows by diagonal selection over the parameters.

To remove that weight, for any fixed $|u(k)|\le1$,
$$
       \mathbb E_\omega|\mathbb E_k (C_\omega(k)-2^{-l})u(k)|=o(1)
$$
uniformly in $u$. Read the image condition as the domain condition for the inverse word, remove the last independent letter by cut against the partial pushforward of $u$, and repeat. By duality the same cut estimate holds in the reverse direction, testing against any bounded function of $\omega$ and averaging the absolute error over $k$. Expand the product of the $r$ seed masses on the components as in weighted grid §4.2. At fixed $r$ independent seed positions the word test is just the product of membership in $D_\omega$, independent of $k$. Drop the component indicators after taking the absolute value of the word average. This removes $C_\omega(k)$, even for sets chosen separately for each $k$. The product lies between the $r$th power of the minimum and the minimum. The unweighted conclusion follows, as does $r\ge2$ by the seed size. The exceptions in these estimates may all be chosen before the maximal partition by slow diagonalization. For varying strips average the errors over indices independently of $k$ before diagonalizing.

In particular $\mathbb E_k(d_k-1/4)_+=o(1)$, independently recovering comparison parity (10). A probe of limiting degree above $1/6$ in (5) forces exactly **two** components.


## 4. A binary test yields complete host blocks

This is a fact about the probe host by itself. Suppose $X$ has a sign $\chi$ with both signs of positive lower density. Suppose that for one strip $S$ of density tending to $s>0$ the image of $S$ under every fixed odd length of independent uniform angular letters is asymptotically monochromatic in $\chi$. Here and below monochromatic means the smaller sign count divided by $n$ tends to zero **in mean over the words**. In particular (5) with $r=2$ gives such a sign.

**Claim.** On a subsequence there are partitions into $q\ge2$ classes $X_a$ and $Y_b$, each of size $(1/q+o(1))n$, with $\chi$ constant on each $X_a$ up to negligible error. At almost every symbol $t$ the matching $N_t$ respects a bijection $\pi_t$ of these classes, up to $o(n^2)$ erroneous edges in aggregate. The sets $Z'_{ab}=\{t:\pi_t(a)=b\}$ have size $(1/q+o(1))n$. Each
$$
                        X_a,\quad Y_b,\quad Z'_{ab}                \tag{6}
$$
is a half-regime host after padding, with its three signs inherited up to vanishing full mean error. Every strip satisfying the same odd image test for $\chi$ lies essentially in one $Y_b$, in particular $q\le 1/s$. The index of that class can depend on the strip. Only the probe host is being partitioned.

### 4.1. Profiles of the images

Use a starting part $V=X$ or $Y$. For $X$ take the image $R_\xi$ of $S$ under one random letter and for $Y$ take its image under two independent random letters. Write $a=1,2$ respectively for these initial lengths. Then
$$
     \Pr_{p\in V}[p\in R_\xi]=s2^{-a}+o_{L^1(\xi)}(1),\qquad
     \Pr_\xi[p\in R_\xi]=s2^{-a}+o_{L^1(p)}(1).                   \tag{7}
$$
The first equality was used above. For the second, a fresh symbol maps a fixed input set to a given output point with probability equal to its shadow degree into that set divided by $n$, by Latin uniqueness. Use the cut of $F$ uniformly for the input set and average over earlier steps.

Test by all fixed continuations $\omega$ from $V$ ending in $X$, of lengths $l=0,2,\ldots$ or $1,3,\ldots$ as appropriate. Denote the composed injection by $Q_\omega$ and its domain by $A_\omega$. For length zero use the identity. For each $\xi$ let $\phi_\xi(\omega)$ be the majority sign of $\chi(Q_\omega p)$ for $p\in R_\xi\cap A_\omega$, breaking ties arbitrarily. By the odd image assumption, for every fixed length
$$
   \mathbb E_{\xi,\omega,p}
       1_{R_\xi\cap A_\omega}(p)
       1_{\{\chi(Q_\omega p)\ne\phi_\xi(\omega)\}}=o(1).          \tag{8}
$$
Delete a set of $\xi$ of probability $o(1)$ so (7)'s first assertion and the error in (8) conditional on $\xi$ hold uniformly, at each fixed length. All such simultaneous assertions use a slow diagonal over a countable list.

Give the continuation lengths successively weights $1/2,1/4,\dots$ and use the resulting Hamming distance $d$ between profiles, averaging over uniform continuations of a given length. For retained $\xi,\xi'$,
$$
          \frac{|R_\xi\cap R_{\xi'}|}{n}\,
                        d(\phi_\xi,\phi_{\xi'})=o(1)              \tag{9}
$$
uniformly. Indeed for any fixed length, on the intersection and the fresh domain a profile disagreement requires an error in (8). Replace that domain by $2^{-l}$ by the word cut proved in §3, using the intersection as input test and the disagreement as word test. This is uniform in the pair. Sum over finitely many lengths and then send the omitted tail weight to zero.

Take a maximal list of retained profiles with pairwise distances exceeding a tolerance tending to zero sufficiently slowly in (9). Its size is bounded. Otherwise any fixed number greater than $2^a/s$ of their sets of density $s2^{-a}+o(1)$ would have pairwise intersection $o(1)$, impossible by the first two inclusion-exclusion terms. Assign each retained $\xi$ to a nearest representative. Pass to limits for the finite list of masses and distances. Remove negligible groups and merge groups at vanishing distance. Write $\phi_j$ for the remaining representative profiles. They are separated by positive distances, and the profiles in a given group are uniformly $o(1)$ from its representative. Let
$$
         g_j(p)=\Pr_\xi[\xi\text{ in group }j,\ p\in R_\xi].
$$
The sum of these functions is $s2^{-a}+o_{L^1(p)}(1)$ by (7), and distinct products have vanishing mean by (9). Assign $p$ to a largest $g_j$, giving classes $V_j$. Then $g_j=s2^{-a}1_{V_j}+o_{L^1}(1)$, since the total outside the largest is bounded by the sum of pairwise minima, each at most the square root of the corresponding product. Every class has positive limiting size by (7). Equation (8) now implies
$$
   \mathbb E_{\omega,p}
       1_{V_j\cap A_\omega}(p)
       1_{\{\chi(Q_\omega p)\ne\phi_j(\omega)\}}=o(1)             \tag{10}
$$
for each fixed length. To see it, replace the profile in (8) in its group at vanishing cost and integrate over that group to insert $g_j$. This uses the conditional probabilities, rather than a union of small exceptional sets. For $X$ the empty continuation in (10) shows that the partition refines $\chi$ up to negligible error. In particular it has at least two classes.

### 4.2. Persistence under one fresh matching

Take two independent uniform points of a common class on one axis. Send both by the same uniform angular step to the other axis, discarding undefined pairs. For every fixed length on the other side the mean disagreement of the two subsequent signs, with both defined, is negligible by (10) on the initial side for the length one greater.

For distinct classes on the other side there is a fixed finite list of lengths on which the representative profiles differ with total probability bounded below. This follows by truncating the distance tails. For any one of these lengths and any word test $0\le L(\omega)\le1$, we have
$$
  \mathbb E_\omega L(\omega)1_{A_\omega}(p)1_{A_\omega}(p')
       =2^{-2l}\mathbb E_\omega L(\omega)+o_{L^1(p,p')}(1).       \tag{11}
$$
Indeed when testing by an arbitrary bounded matrix on $p,p'$, fix $p'$ and remove the first mask using the word cut, then remove the second. The one-step images of the two independent initial points have bounded joint density in the full denominator, because at each letter the mapping is an injection and the initial class is dense. Consequently (10) on the other side and (11) applied to profile disagreement force the two images to have the same class up to negligible error. In particular it would be unsafe to assert joint activation on all adversarial pairs of points.

At each letter choose the majority target class for each source class. The summed minority mass is negligible by the preceding two-point bound and the cut giving half of each source class active at typical letters. The same proof holds in reverse. The two maps of the classes must therefore be inverse bijections for almost all letters, since every class has positive mass and almost all its active members go to the majority target. This gives a common number $q$ of classes. Matched classes have equal limiting sizes by both domain cuts. Every pair of classes is matched for a positive fraction of letters by cut of $F$ on the pair, hence all class sizes agree. Counting those edges again gives $|Z'_{ab}|/n=1/q+o(1)$. The three inherited shadows and the half-regime assertions in (6) follow just as in [band quotient §4](../band-quotient.md). In particular $Z'_{ab}$ for different pairs need not form one common partition.

Finally take any other dense strip with monochromatic odd images. If it has positive mass in two different $Y$ classes, test by the finite list of distinguishing lengths. The domain cut retains half per letter of both subsets in mean absolute error, and (10) applies to both. On positive word mass the images have both signs with positive mass, a contradiction. This proves the claim.


## 5. A mean bound of one sixth for constant centres

Suppose now that (1) holds in the single host with constant $c_w$ on each matching, absorbed into $s_{wk}$. Then
$$
                          \limsup\Pr(k\in S_w)\le1/6.             \tag{12}
$$
This strengthens the mean bound for this case throughout $N=o(n^3)$. It does not assert an individual degree bound at $1/6$, nor a lower bound for the unsigned reversal statistic. In the quadratic case [transport obstruction (4)](transport-obstruction.md) is stronger.

Reduce to one deterministic selection per matching by maximizing density minus a slowly divergent multiple of the error as in weighted grid §5.1. Enlarge by reversals using [link matchings (1)](../link-matchings.md) at vanishing mean cost. Thus $D$ is a symmetric graph. If the limiting mean is above $1/6$, a positive fraction of probes have degree above $1/6+\epsilon$ for some fixed $\epsilon>0$. Take a typical such probe as in §3 and apply §4 in the probe host. For almost all pivots $i$ the selected set is contained, up to negligible mass, in a single $Y_b$. More precisely the mean minimum deletion to enforce this tends to zero. Otherwise a sequence of positive-density violating strips can be taken satisfying the odd image test for each fixed length, contrary to §4. Use this deletion and its symmetric counterpart. Retain the choice of one target class for each pivot.

For $q\ge3$ sum the rectangle cap of comparison parity over the pivot groups with fixed target class. This gives mean at most $1/(2q)\le1/6$, a contradiction. This step also works for arbitrary centres, even without symmetry. It remains to treat $q=2$.

### 5.1. A two-host estimate for one of the two directions

Use the four genuine blocks (6), with the conventions of weighted grid (11) and one fixed common row half. Pad to common order $n'=n/2+o(n)$ and write $n$ temporarily for $n'$. Let $A,B$ be the two label halves. Restrict to the cross comparisons, assuming these have positive lower density after passing to a subsequence. In both directions (12) of weighted grid holds at the selected pairs, with constant centres. The sign $f$ for each half lives in its block on the chosen row side. The $h$ sign for a probe in the other half lives in its block on the remaining row side. The local reverse rule (14) there holds on the whole rectangle by the same four cuts. No lower bound on every degree is being assumed.

Let $m_A,m_B$ be the full class parameters of the two restricted $f$ signs using the comparisons in which they are the probe signs. Suppose $m_A\le m_B$, by interchanging the sides if necessary. We claim the original cross-selection degrees of probes in $B$ satisfy
$$
                 \mathbb E_{k\in B}
                  \left(\mathbb E_{i\in A}D(i,k)-1/4\right)_+
                                  =o(1).                          \tag{13}
$$
The weaker side of the estimate uses all $A$ labels in the denominator, even when only some of them are active.

To get the strip input of §1 for the $B$ probe host, retain a positive fraction of $A$ labels of cross degree at least $c>0$ with uniformly vanishing averaged reverse errors. Take full-column classes on $A$ of vanishing $f_i$ diameter and of size at least $n/(L m_A)$ with $L$ large and fixed. These classes omit only a small fraction of the retained vertices by [comparison classes §5](../comparison-classes.md). Within each class split the retained vertices into boundedly many groups with **both** $f_i$ and $h_i$ of vanishing projective diameter, using $h_i$ on the symbol side of the $B$ matching.

Here are the details of this last split. Take a maximal family with mutual selected-neighbour overlap below $c^2/2$ in units of $n$. Its size is at most $2/c^2$ by squaring the sum of the selection indicators. Assign each member of the class to a family member with overlap at least $c^2/2$. Multiply the two reverse comparisons on those common neighbours. Column closeness makes their product constant up to the two scalar signs, on average over the selected matchings. Remove the range mask by cut for this fixed pair of columns, testing also by the overlap indicator and the scalar signs. The resulting unrestricted mismatch costs at least $c^2/2$ times the smaller of the two $h$ distances up to sign. This is $o(1)$ uniformly, by the initial trimming and the uniform cut estimate. Thus we get the stated groups. Remove groups of size below $n/(L'm_A)$ with sufficiently large fixed $L'$, losing only a small additional fraction, since there are $O(m_A)$ groups.

Now use [weighted grid §§7.2–7.3](weighted-grid.md) from the comparison extension onwards. For clarity, two uniform members of one group, sampled with group weights proportional to size, have bounded uniform marginals on $A$. On every selected pair of the first member with a $B$ probe, the reverse test transfers to the second member by closeness on the two axes. The local reverse rule at the second member gives the forward test with the adjusted scalar. Thus we can select a reference in each group and use its entire selected set and scalar row on the group, with one constant sign change per member and vanishing total error. The common-neighbour threshold is no longer needed after the split.

Averaging the matching labels in each group, the weighted-grid trace is $o(m_A)$ and the averaged scalar test is valid for products of every fixed degree. The argument of weighted grid §7.3 gives a single strip $S\subseteq B$ of size at least $cn$ on which the full row tensor powers of $f|_{X_0\times B}$ have approximating ranks $o(m_A)$. The frame construction for that probe sign, using the original comparisons and the opposite $h$ host before the extension, yields the strip input at $m_B\ge m_A$. Apply §§2–3 with this **deterministic** $S$, the $B$ probe host, the $A$ matching host and the **original** cross selections. The rectangle cap is available between these two hosts by comparison parity §1. The conclusion $2d\le 1/2$ for the typical probe degrees gives (13). In particular we need neither a complete selected rectangle nor a lower degree bound on the $B$ probes. The choice of the smaller class parameter is what gives (13) in at least one direction.

### 5.2. Accounting for the two halves

Write $a,b$ for the limiting fractions of $A,B$ pivots respectively assigned to the other half, retaining the order in (13). On each diagonal block the quarter bound of §3 applies in the single restricted host. Symmetry and the class assignment therefore give diagonal masses at most $(1-a)/4$ and $(1-b)/4$ in units of the square of a half. In the same units the cross mass in one direction is at most both $ab/2$ by the rectangle cap and $b/4$ by (13) since only those $B$ probes assigned to $A$ are available. If this cross mass vanishes there is no need to choose the smaller side. The full limiting mean is at most
$$
       \frac14\left(\frac{2-a-b}{4}
                         +2\min(ab/2,b/4)\right)\le \frac5{32}.    \tag{14}
$$
For $a\ge1/2$ the expression is $(2-a+b)/16$. For $a\le1/2$ it is bilinear and has its maximum at a corner of that rectangle. Since $5/32<1/6$, this excludes the remaining case and proves (12).

[OPEN] This proof uses symmetry and the constant-centre reverse rule on the crossing halves. The preceding one-quarter probe bound and the angular partition, when available, apply to arbitrary centres. The density parameter in (12) is the comparison density and should not be identified with the edge density of the partial Latin square.


## 6. Excluding the one-sixth endpoint

[JOINT PROOF, provisional] Use [comparison saturation (1)](../comparison-saturation.md) in addition to the preceding inputs. Then for some absolute $\eta>0$ the right side of (12) can be replaced by $1/6-\eta$. The argument below also makes the equality case of the component-size estimate in (5) discrete at every fixed component count.

### 6.1. Saturating all the component sizes

Fix $r\ge2$. There cannot be a set of probes of positive lower density with $d_k\to 1/(2r)$ uniformly, for each of which $J_k^P$ splits into $r$ paired blocks of proportions $1/r+o(1)$ and negligible off-block mass, with these errors uniform. Here $P$ is the single approximation from §2. The two hosts may be different in this assertion.

For such a probe the union of diagonal blocks has ambient $G$ mass $1/(2r)+o(1)$ in the full denominator. It carries $J_k^P$ mass $1/(4r)+o(1)$ by the margins. Thus
$$
     \mathbb E_{x,z}\left|
        J_k^P(x,z)-\tfrac12 G(x,z)
              1_{\{x,z\text{ in matched blocks at } k\}}\right|=o(1).
                                                                    \tag{15}
$$
Remove the exceptional probes of the margin estimate. On the actual matching labels put $I_k=\{i:P(i,k)\ge1/4\}$. Rounding in (15) costs at most four times the error for disagreements of bits. Also $\mathbb E_i|P(i,k)-1_{I_k}(i)/2|=o(1)$, since the average of this expression weighted by the matching size divided by $n$ is bounded by (15), and those sizes concentrate at $1/2$. Thus $|I_k|/n=1/r+o(1)$. An actual edge has label in $I_k$ exactly when its endpoints are in matched blocks, except on $o(n^2)$ edges. No uniform error in an individual matching is required.

If $|I_k\cap I_{k'}|/n\ge 3/(4r)$ for two such probes, their sets differ in only $o(n)$ positions, uniformly over those pairs. Indeed index the two joint cell partitions on $X,Z$ by the **ordered pair** of block names. Edges with labels in the intersection preserve both names up to $o(n^2)$ errors. By the two cuts at the label axis the matched cell sizes agree in the limit. The ambient $G$ cut implies every nonnegligible cell has limiting density at least $3/(4r)$, by the calculation of weighted grid §8. An original block of size $1/r+o(1)$ cannot contain two such cells. The two partitions therefore coincide up to a common permutation on both axes and negligible errors. Their diagonal relations coincide as well, and by the matching sizes the two label sets have vanishing relative symmetric difference. Uniformity follows by a contrary sequence and passing to limits for the finitely many sizes.

By (3), choose a **fixed** $j$ so that on at least half the probes under consideration the $P$ columns differ from their $P_j$ columns in normalized $L^1$ by at most $1/(32r)$. This uses the positive lower density of the initial set. Some common $P_j$ column occurs on a subset $K$ of positive lower density, since there are boundedly many. The preceding rounding gives pairwise overlaps in $K$ above $3/(4r)$ for large orders. Thus all $I_k$ there differ negligibly from a common $I$. On $I\times K$, $P$ has mean $1/2-o(1)$, so $D$ does too by vanishing rectangle distance. This contradicts comparison saturation (1). The fixed coarse choice is essential, since a single fine cell might have vanishing density.

### 6.2. The strict comparison bound

Suppose the mean tends to $1/6$ in the constant-centre case. Use the same deterministic reduction and symmetrization as in §5, which cannot increase the limiting mean beyond $1/6$. If any positive mass of degrees exceeds $1/6$ by a fixed amount, the partition argument of §5 still applies. The two-class case gives at most $5/32$, and for three or more classes the bound is strictly below $1/6$ by comparison saturation (1) on at least one of the positive-area rectangles in the sum. Thus the degrees converge in probability to $1/6$.

After the usual trimming the probes in §3 have degree $1/6+o(1)$ uniformly. If there is a typical sequence of these probes admitting a two-component maximum partition along a subsequence, apply §4 and the same exclusion. Otherwise (5) requires three blocks of size $1/3+o(1)$, uniformly attainable on these probes after further extraction. To spell out the uniformity, minimize for each probe the sum of the off-block mass and the six absolute size errors from $1/3$ over triples of paired parts. If the maximum of these minima on the trimmed set fails to vanish, choose a contrary sequence. Its maximal partition along a further subsequence must have either two or three components by (5), both impossible. Now apply §6.1 with $r=3$ to obtain the contradiction.

A diagonal choice of instances, with order growing and all normalized errors tending to zero, gives the absolute strict gap. The same proof in §6.1 with $r=2$ also excludes positive mass of degrees tending to $1/4$ whenever the two-host strip input is available. These are asymptotic statements without an explicit value of the gap.

## 7. Checks and subsequent results

[DATA] [check_angular_factor.py](check_angular_factor.py), seed 1157261, tested 640 one-step signed cut bounds, 9,896 ordered paired refinements at cyclic finite tables, and 6,561 rational choices in (14). These finite checks retain the prescribed normalizations. They do not prove the regularization or compactness assertions.

[UPDATE] The later [component packing](component-packing.md) uses §2 with the unclipped step means and obtains a stronger constant-centre conclusion at every positive comparison density. The parallel [symmetric centres](../symmetric-centres.md) extends it to arbitrary shared centres for symmetric selections. The one-direction problem for arbitrary centres is separate.

