# An exact avoidance problem with a free number of digits

[PROOF mod LIT, provisional hand proof] We convert each of the four positive-density tests to absence of even a **single** square of a specified kind at bounded generator number. The second parameter need not be bounded. The two inputs are the change of generators in [evaluation steps §1](ramsey/evaluation-steps.md) and tetrahedron removal. All steps are common right translations.

## 1. Statement

Fix one row of [four primes §4](four-primes.md). Write $T(m,l)$ for the evaluation group on $m$ generators in the monomial group of precision $l$, as in [word flows §2](word-flows.md). Put $\pi:T(m,l)\to\mathbb F_p^m$ equal to the exponent vector modulo $p$. This is a well-defined epimorphism, by testing one variable at a time in a subgroup of order $p$. It is the Frattini quotient, since every maximal subgroup has index $p$ and the group has $m$ generators. A step is called primitive here if $\pi g\ne0$.

Let $\alpha(m,l)$ be the largest density on $T(m,l)^2$ of a mark with no square at any primitive step. There is no restriction on squares at the other steps. Then
$$
          \alpha_m=\sup_{l\ge1}\alpha(m,l)
                         =\lim_{l\to\infty}\alpha(m,l)
$$
is nonincreasing in $m$, and the following are equivalent.

1. The uniform positive-density square property (D) holds for the sequence $T(r,r)$.
2. $\lim_m \alpha_m=0$.
3. For each $\delta>0$ there is some $m$ such that at **every** $l$, every mark of density at least $\delta$ contains a square with primitive step.

Equivalently in the last two statements replace the groups by the flows in [word flows §§3,5](word-flows.md). At the odd primes require a change of endpoint. At two require a change of the $V$ coordinate of the endpoint. All the comparison maps there preserve the exponent vector with $m$ fixed. The resulting suprema at the same $m$ are equal by pullback in both directions. Thus the four universal tests for the group application of four primes reduce to four exact avoidance questions.

## 2. Relative freeness

A list of words that agrees under every substitution in the monomial model at precision $l$ agrees also on $T(m,l)$, by the coordinate embeddings. In particular every assignment of the generators to this group defines an endomorphism. If its exponent vectors form a basis, the images generate because no maximal subgroup contains them all, so the endomorphism is invertible. This gives two useful facts.

* A step with nonzero exponent vector can replace the first generator after completing its image to a basis. Consequently for independent uniform substitutions of the $m$ generators into **any** subgroup of a power of the model, the value of this step is uniform. Indeed precomposing uniform homomorphisms by the automorphism permutes them. All tuples of inputs define homomorphisms, with no restriction on the number of generators of the target.
* A list of $k$ elements with independent exponent vectors generates a subgroup isomorphic to $T(k,l)$. It suffices to check this on the first $k$ generators after an automorphism. The readings in all the model coordinates prove it directly. The exponent map on this subgroup is the usual one followed by an injection.

Increasing precision gives a surjection to the preceding group preserving $\pi$, so $\alpha(m,l)$ is nondecreasing in $l$. Restricting to any pair of left cosets of the same subgroup in the second bullet proves $\alpha(m,l)\le\alpha(k,l)$ for $k\le m$ by averaging. This proves the monotonicities. If (D) holds on the diagonal it holds on all $T(m,l)$ by the quotients of word flows §2. Marks without primitive squares have total square probability at most $p^{-m}$, proving $1\Rightarrow2$. Monotonicity gives $2\Leftrightarrow3$, using a smaller density if needed.

## 3. Removal at fixed generator number

We use the following uniform removal assertion for an abelian group $A$. Four possibly different tests on $A^2$ are evaluated at
$$
                     (a+i h,b+j h),\qquad i,j=0,1 .                \tag{1}
$$
If the normalized success tends to zero, one can delete $o(|A|^2)$ entries from the four tests in total to destroy every success. In the tetrahedron representation take four parameters $s_{ij}\in A$ and put $a=-s_{10}-s_{11}$, $b=-s_{01}-s_{11}$, $h=\sum s_{ij}$. Each face omits $s_{ij}$. The change to $(a,b,h,s_{11})$ is bijective. By [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) all tetrahedra can be destroyed by deleting $o(|A|^3)$ faces. Each test entry has $|A|$ faces above it by the same parametrization. Remove entries with at least a quarter of these faces deleted. A surviving solution would give $|A|$ tetrahedra with disjoint faces, by varying $s_{11}$, since any three parameters and the prescribed $h$ determine the fourth. This is impossible. Bounded orders satisfy the conclusion directly by integrality.

Now let $J$ have an abelian normal subgroup $A$ of index at most $b$ and prescribe a set of allowed steps that is a union of $A$-cosets. If the probability of a square with allowed step is $o(1)$, deleting $o_b(|J|^2)$ marked cells destroys all such squares. For each of the boundedly many branches write
$$
                x=x_0 a,\qquad y=y_0 b',\qquad g=h t
$$
with $a,b',h$ uniform in $A$ and fixed representatives. Then $xg=x_0(a+h)t$, $yg=y_0(b'+h)t$ in additive coordinates on $A$. This gives exactly (1) with four tests via four injective maps on pairs. Each branch has probability bounded below in the full experiment. Apply the preceding result on every allowed branch and remove the union of the images of the deletions. The same proof works for a fixed finite palette by applying it to each colour.

At fixed $m$ the groups $T(m,l)$ have such subgroups uniformly over $l$. Take the kernel of projection to the joint permutation group $W$ of word flows §2. It embeds in a product of the abelian diagonal groups, and $|W|$ depends on $m$ but not on $l$. The primitive condition factors through $W$, by (6) there or the elementary abelian vertex description. Thus the removal assertion is uniform in the precision. The potentially very large dependence on $m$ is harmless here.

## 4. Random pullback

Suppose (D) fails at density $\delta$. There is a sequence $G=T(r,r)$, $r\to\infty$, with marks of that density or larger and square probability tending to zero. Fix any $m$, however large. Use independent uniform substitutions into $G$ to obtain $\phi:T(m,r)\to G$. Independently choose uniform $x_0,y_0\in G$. Pull back the mark along
$$
                     (a,b)\mapsto(x_0\phi(a),y_0\phi(b)).
$$
The expected density is at least $\delta$. Each prescribed primitive step evaluates uniformly by §2. The two translated starts, even for prescribed $a,b$, are independent uniform conditionally on the substitution. Therefore the expected full probability of primitive squares on the pullback is $o(1)$, without any union bound over the many steps or input cells. By averaging and Markov take a realization with density $\ge\delta-o(1)$ and primitive square probability $o(1)$. Now use §3 at this **fixed** $m$ to obtain a primitive-square-free mark of density at least $\delta-o(1)$, proving $\alpha_m\ge\delta$. This proves the remaining implication and the equivalences.

The same argument gives the following exact palette criterion. Uniform positive probability of one monochromatic square in a fixed number of colours on the diagonal sequence is equivalent to the existence of $m$ and $\epsilon>0$ such that at all precisions, **every** colouring of at least $1-\epsilon$ of the cells in $T(m,l)^2$ has a monochromatic primitive square. Indeed a sequence of counterexamples to the probability assertion pulls back to full colourings with $o(1)$ primitive monochromatic probability, and after removal to the stated partial colourings. Conversely if no such $m,\epsilon$ exist, take $m\to\infty$ and fill the holes in the partial colouring arbitrarily. The total monochromatic probability is at most $p^{-m}+4\epsilon$. The uniform diagonal bound would pass to these groups by pullback. This palette criterion alone does not give (D).

## 5. Saturation on subgroups

Write $\alpha=\lim_m\alpha_m$. Suppose $A\subseteq T(m,l)^2$ avoids all primitive squares with density $\delta\ge\alpha-\epsilon$. Let $H$ be **any** subgroup whose exponent image has dimension at least $k$. Choose $k$ independent lifts inside it. By §2, on every pair of left cosets of the subgroup they generate, the density is at most $\alpha_k$. Partitioning $H$ into those cosets gives
$$
                 \sup_{x,y}\ \mathbb E_{h,h'\in H}
                    1_A(xh,yh')\ \le\alpha_k .                  \tag{2}
$$
In particular on uniform coset pairs the mean absolute deviation from $\delta$ is at most $2(\alpha_k-\alpha+\epsilon)$. This is uniform in the subgroup, its index and the precision. If $\alpha>0$ this describes a necessary property of any sequence realizing the limiting obstruction.

More generally if $E\subseteq T(m,l)$ has the property that **all** its right translates $E g$ are unions of left cosets of some common subgroup of exponent rank at least $k$, the conclusion holds for conditioning on any such nonempty union on each axis. For example take arbitrary tests on a joint homomorphism to a finite group with kernel of exponent rank at least $k$. Even different homomorphisms on the two axes work when their common kernel has that rank. Thus one cannot gain density on these restricted rectangles at saturation.

## 6. Upper tails on abelian quotients at every bounded exponent

[PROOF mod LIT] Let $G$ vary among arbitrary subgroups or quotients of powers of the monomial models $B_l$ for the given prime, with $l$ arbitrary. In fact it suffices that $G$ is finite and satisfies the identities of some $B_l$. For any mark with normalized square count $o(1)$ and any homomorphism $\eta$ onto a finite abelian group $C$ of exponent dividing a fixed $b$, put
$$
          D(u,v)=\mathbb E[1_A(x,y)\mid\eta x=u,\ \eta y=v].
$$
Then, uniformly including arbitrary ranks and arbitrarily chosen maps,
$$
                   \mathbb E(D-\alpha)_+=o(1).                    \tag{3}
$$
In particular at density tending to $\alpha$, $D\to\alpha$ in $L^1$. There is no exact avoidance requirement on the marks. At odd primes this includes the whole endpoint group in §3 of word flows. At two it includes the $V$ component of the endpoint. At all four primes one can retain any fixed number of digits of the abelianization.

Here are the details. For each fixed $k$ and fixed density $\zeta>0$, any $E\subseteq C^2$ of density at least $\zeta$ satisfies
$$
   \Pr_{u,v,h_1,\ldots,h_k}
      \{(u+\textstyle\sum_i r_i h_i,\ v+\sum_i s_i h_i)\in E
                         \ \forall\,r,s\in(\mathbb Z/b)^k\}
                \ge c(b,k,\zeta)>0.                              \tag{4}
$$
In fact let $L_i:H\to U$ be **any** fixed number of homomorphisms of finite abelian groups. For a mark $E\subseteq U$ of density $\zeta$, the probability that $a+L_i h\in E$ for all $i$ is bounded below for uniform independent $a,h$. Introduce independent $z_i\in H$ and write $h=\sum z_i$, $a=u-\sum L_i z_i$ for a separate uniform $u\in U$. For fixed $u$ the $i$th test omits $z_i$. At $\sum z_i=0$ the successful tuples are face-disjoint and their average count over $u$ is $\zeta|H|^{t-1}$ for $t$ tests. A fraction at least $\zeta/2$ of $u$ has at least half the average count. By [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) on the $t$ codimension-one faces this gives the uniform bound. One or two tests also follow directly by the same count or by duplication. Take $H=C^k,U=C^2$ and the indicated integer coefficients to get (4).

If (3) fails, there is some fixed $\epsilon>0$ for which $E=\{D\ge\alpha+3\epsilon\}$ has fixed positive density on a subsequence. Choose $k$ fixed with $\alpha_k\le\alpha+\epsilon$. Pull back along §4 with $k$ in place of $m$ and the correct $l$ for $G$. Impose the event (4) on the quotient readings of the two translations and the generator images. This costs a bounded factor. Every word cell lands in $E$ in the quotient. Conditional on the entire substitution and on the two quotient translations, the actual starts are still independent uniform on their two fibres. Thus the conditional expected density is at least $\alpha+3\epsilon$. The conditional expected full probability of primitive squares is still $o(1)$ by nonnegativity and the positive lower bound in (4). Removal at fixed $k$ gives a contradiction as in §4. This proves (3). The argument allows different homomorphisms on the two inputs, by taking their joint image first and using Jensen.

For exact primitive avoidance (3) also holds when restricted to **any** pair of left cosets of a common subgroup of exponent rank tending to infinity, in the following precise sense. Partition into pairs of cosets of a subgroup generated by independent lifts of $k'\to\infty$ directions in that subgroup. In each pair the ambient mark restricts to a primitive-square-free mark on $T(k',l)^2$, hence has total square probability at most $p^{-k'}$. The restrictions of the two quotient tests are translates of tests on the corresponding abelian images. Apply (3) on each pair with its own image and then average by convexity. This gives the same upper-tail conclusion for the conditional densities **inside the original coset pair**. The error depends on $k'$ and $b$, uniformly in both subgroup indices. It is an upper bound and does not guarantee density $\alpha$ in a prescribed rare pair.

## 7. A further conditional version

The bounded-exponent requirement in §6 can be imposed after a first quotient with bounded generator number, even a nonabelian one. More precisely, for $T(m,l)$ in §5 take any homomorphism to a group having a normal abelian subgroup of exponent dividing $b$ with quotient generated by at most $d_0$ elements **and all its subgroups generated by at most $d_0$ elements**. The mark is assumed primitive-square-free. The preimage of that abelian subgroup has exponent rank at least $m-d_0$, since the lost dimensions are an elementary abelian quotient of the image in the outer quotient. Its restriction has abelian image of bounded exponent. Section 6 therefore gives the upper-tail estimate on every pair of the outer cosets, hence (3) for the full homomorphism. For one common surjection the rank hypothesis is only needed on the actual outer image. Thus, for example, one can retain the complete readings in a bounded list of fixed-dimensional unitary representations in addition to the bounded-exponent abelian data. Indeed each image in fixed degree has an abelian subgroup of bounded index and bounded generator number, uniformly also for its subgroups. Apply the statement to the joint homomorphism, projecting first to these unitary readings.

The fixed number $k$ in §6 comes before application of removal. The argument gives no bound independent of $b$ for a quotient of unbounded rank and exponent simultaneously. Sections 1–4 were obtained concurrently with the independent [primitive steps](ramsey/primitive-steps.md) derivation. Its finite inequality (3) is another way to pass from the conditional pullback to the upper bound.

In fact §7 holds also for **approximate** avoidance on the groups $G$ of §6. To see the extra step, let $E$ be any event on the two target readings, pulled back to $G^2$. For a primitive-square-free mark $B$ on $T(k,l)^2$, §7 bounds
$$
      \mathbb E 1_B 1_{E'}\le\alpha\,\mathbb E 1_{E'}+\epsilon_k,
                 \qquad \epsilon_k\longrightarrow0               \tag{5}
$$
for every event of the stated kind, uniformly over precision. Pull $A$ and $E$ back simultaneously by the random map of §4. For fixed $k$ one can clean the first pullback with expected loss $o(1)$ as the original square probability tends to zero, by §3 and Markov. The second pullback is always such an $E'$, since the two translations can be absorbed in the event and the new homomorphic image is a subgroup of the old one. This is where the bound for **all subgroups** of the outer quotient is useful. Take expectations in (5). The uniform translated starts give
$$
        \mathbb E_G 1_A1_E\le\alpha\,\mathbb E_G 1_E+
                             \epsilon_k+o_{G\to\infty;k}(1).
$$
Send $k$ to infinity last and choose the positive-excess event to conclude. No conditioning on a rare constraint in an unbounded quotient was used in this transfer.

## 8. Adaptive observations of the two inputs

There is no need to fix the short list of representations before reading their values. Consider a finite decision tree. At each internal node choose a homomorphism on the current group, read its value on one or both inputs and branch by the exact readings. Allow different maps at different nodes, including a different pair for each possible outcome of the preceding tests. At each leaf permit an arbitrary test of the two images under a homomorphism into an abelian group of exponent dividing $b$, also chosen at that leaf. As in §6 different maps at the two inputs can be combined. Assign any value $Y\in[0,1]$ using the resulting data.

At a node allow any target group in which every subgroup is generated by at most $d_j$ elements, using cost $d_j$ for that node. For any fixed bound on the total cost along a path and fixed $b$, uniformly in the numbers of nodes and outcomes, the marks of §6 satisfy
$$
                       \mathbb E 1_A Y \le \alpha\mathbb E Y+o(1).
                                                                    \tag{6}
$$
This includes any fixed depth of adaptive bounded-degree unitary representations. At density tending to $\alpha$, all these conditional densities converge in $L^1$ to $\alpha$, by taking the positive-excess event after observing the data.

Here is a precise rank argument. In the exact primitive-free case on $T(m,l)$ a leaf prior to the final abelian reading is a pair of cosets, or a union of pairs of cosets of a common subgroup $H$, the intersection of the queried kernels on that path. At a node passing from $H_0$ to $H_0\cap\ker\eta_j$, the exponent rank drops by at most $d_j$. Indeed the lost quotient of elementary abelian images is a quotient of $\eta_j(H_0)$. Thus the minimum remaining rank is at least $m-\sum d_j$, even for long paths. Section 6 inside each such coset pair proves the upper bound with an error tending to zero whenever that minimum remaining rank tends to infinity. Multiply the errors by the leaf probabilities before summing. The total number of branches is immaterial.

For near avoidance on $G$, pull back the whole tree in §7. At a given realization, each reading downstairs is still the corresponding homomorphic reading upstairs followed by multiplication by the fixed translation image. This is just a relabelling of its branches, and the rank costs are preserved. For fixed total cost the expected-loss argument of (5) now applies, giving (6). In this last use take fixed $k$ first, then the original count to zero, then $k$ to infinity. No growing decision depth is asserted from a qualitative count hypothesis alone.

## 9. Scope of the finite checks

[Finite checker](code/check_codex_primitive_squares.py) enumerated 4800 two-letter words with nonzero exponent vector modulo the prime on three small wreath groups. Their evaluations on the group were uniform. It also checked the maps and their multiplicities on 60710 tetrahedron parameter tuples over cyclic groups, and 256892 nonzero-direction comparisons in [adaptive digits](adaptive-digits.md). This tests local statements only. The bounded-exponent adaptive strengthening, using a commutator code, is in [adaptive fibres](ramsey/adaptive-fibres.md). For an arbitrary-group statement with a different hypothesis on the mark see [adaptive words](adaptive-words.md).
