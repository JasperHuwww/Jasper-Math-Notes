# A nine-function test on a bounded Steiner product

[PROOF, provisional, using an external preprint] The test below identifies a necessary failure of approximation in a possible counterexample to the strict half gap on products mixing arbitrary bounded-order Steiner systems and binary projective systems of unbounded dimension. The newer [mixed gap](mixed-gap.md) proposes to remove this condition by a separate argument using only two-position recurrence. Unlike the identity in [pinned comparison (1)](pinned-comparison.md), this approach permits the two tests on the crossed positions to be different.

## 1. Statement

Let $L$ be a Steiner table that is a product of systems of orders at most a fixed $b$. We allow order one. On its cells let $F_i$ be nine indicators, indexed by the ternary plane $T=\{(a,b',c)\in\mathbb F_3^3:a+b'+c=0\}$. In the plane take any two distinct cells $i,j$ sharing an axis, and write $k,l$ for their two crosses. Use a uniform rectangle in $L$ in the same pivot convention, with the matched positions $B',C$ corresponding to $i,j$ and the other positions $A,D$ to $k,l$ as in pinned comparison §1. Define the failure probability
$$
     e_{ij}=\mathbb E F_i(B')F_j(C)\,1_{\{F_k(A)=F_l(D)\}}.       \tag{1}
$$
There is one such probability per unordered pair, 27 in total. The order can be chosen arbitrarily if the cross assignment is made consistently. Let $\bar p=\frac19\sum_i\mathbb E F_i$.

For finite partitions of each of the three vertex sets into at most $M$ classes each, write $R$ for a cell part specified by one class on each axis. Write $p_i(R)$ for the mean of $F_i$ there, ignoring empty parts. Set
$$
     \eta=\max_{R,i,\mathrm{pivot}}
         \|1_R(F_i-p_i(R))\|_{\square,\mathrm{pivot}}.             \tag{2}
$$
These are the ordinary rectangular cut norms on the other two axes with the **full denominator**. The pivot-class condition is part of the tested function. It cannot simply be dropped in (2).

**Claim.** There exists $\xi_b>0$ with the following property. For every $M$ there is $\eta_b(M)>0$ such that if $\eta\le\eta_b(M)$ and all errors (1) are at most $\eta_b(M)$, then
$$
                              \bar p\le1/2-\xi_b .                \tag{3}
$$
In particular $\xi_b$ is independent of the number of classes. An arbitrary counterexample need not supply a partition meeting this small cut tolerance.

## 2. Two inputs and a local inequality

Use [Costa, Same-set hitting for three positions, v2, Theorem 1.1](https://arxiv.org/pdf/2612.39308v2#page=2) as an external input. The paper is a preprint and we have not independently certified its proof. For any cell set $S$ of density at least $\gamma>0$ in $L$,
$$
          \Pr(A,D,B'\in S)\ge c_b(\gamma)>0.                      \tag{4}
$$
Indeed in each factor all three cell marginals are uniform and the equal-row event gives positive mass to every diagonal triple. There are finitely many labelled factor types. Pad the lists to the same multiplicity by dummy copies and ignore their cells in the test. Group one copy of each type to obtain powers of one law with positive diagonal at every letter, as required in that theorem. The same constant works in all three conventions by taking a minimum. This is only a three-position estimate.

The second input is [pinned comparison (2), (8)](pinned-comparison.md). In a fixed convention,
$$
       |\mathbb E g(B')a(A)d(D)|\le \omega_b(\|g\|_\square),
           \qquad |g|,|a|,|d|\le1,\qquad \omega_b(t)\to0 .          \tag{5}
$$
The proof there allows completely unrelated functions in the two vector positions. This holds also with $C$ in place of $B'$ by interchanging the matching positions.

Fix $R$ and a bit pattern $m\in\{0,1\}^9$. Let $S$ consist of the cells in $R$ with exactly that pattern of the nine indicators. Suppose its **unconditional** mass is at least $\gamma$ and $m_k=m_l$. Use the event
$$
                         Z=\{A,D\in S,\ B'\in R\}.
$$
When $A,D\in R$, the conditions $B'\in R$ and $C\in R$ are equivalent. The row and column restrictions already hold for both, and their pivot is the same. In particular $\Pr Z\ge c_b(\gamma)$ by (4). Since a simultaneous hit at $B',C$ on $Z$ contributes to (1), (5) gives
$$
     (p_i(R)+p_j(R)-1)\Pr Z\le e_{ij}+2\omega_b(\eta).             \tag{6}
$$
In detail use $F_i(B')+F_j(C)-1\le F_i(B')F_j(C)$, then change each linear term using (5) with $g=1_R(F_i-p_i(R))$ or its analogue at $C$. Both other functions are $1_S$. No four-fold estimate was used.

## 3. A finite sign inequality

Here is the finite assertion used in the proof. If $q_i\in\{-1,0,1\}$, $m_i\in\{0,1\}$, and for every matched pair in the ternary plane
$$
        q_i+q_j>0 \quad\Longrightarrow\quad
                    q_k+q_l=0,\qquad m_k\ne m_l,                  \tag{7}
$$
then either $q=0$ or $\sum_i q_i\le-1$.

Here is a direct proof. Use the three unused-direction classes of [ternary gap §4](ternary-gap.md). If $P_A$ counts positive entries in a class $A$ and $N_B$ negative entries in a different class $B$, then
$$
                             P_A\le N_B .
$$
Otherwise for **each** point of the third class, taking collinear completion at that point pairs $A$ bijectively with $B$. Some positive entry in $A$ is paired to a nonnegative entry in $B$. Its two crosses are exactly the other two points of the third class. Thus every pair of that class would have opposite bits, which is impossible. Summing over the six ordered class pairs gives $\sum q_i\le0$. In equality all six inequalities must be equalities, so the positive and negative counts in every class have one common value, zero or one. If it is one, each class has signs $-1,0,1$. Pair the positive entry of one class with each of the two nonnegative entries in a second class. These give distinct completions in the third class, hence two distinct crossed pairs there of sum zero. Only one such pair exists. This proves (7).

[DATA] As a separate check, [the integer enumeration](check_plane_profiles.py) tests all 19,683 sign lists. Of the 11,410 nonzero lists with nonnegative sum, only 48 pass the zero-cross-sum test. Each of those has a non-bipartite graph of forced opposite bits, also checked directly against all 512 patterns.

For the real version set $a_i=2p_i(R)-1$, $D_R=\max_i|a_i|$. Suppose a fixed pattern $m$ and a tolerance $\tau>0$ satisfy
$$
      a_i+a_j>\tau\quad\Longrightarrow\quad
                        |a_k+a_l|\le\tau,\qquad m_k\ne m_l.       \tag{8}
$$
For $0<t<1$ put $q_i=\mathrm{sign}(a_i)1_{|a_i|>t}$. Exclude $t\le\tau$ and intervals of radius $\tau$ about the nine $|a_i|$, in all of length at most $19\tau$. On remaining levels $q_i+q_j>0$ implies $a_i+a_j>\tau$ and the bound on $a_k+a_l$ forces $q_k+q_l=0$. Integrate (7) in $t$, using $q=0$ for $t>D_R$ and the crude bound nine on the exceptional levels. This gives
$$
                    \sum_i a_i\le -D_R+190\tau.                  \tag{9}
$$

## 4. Proof of the claim

If (3) fails in the stated quantifier order, for each $r\to\infty$ we can choose some $M=M_r$ so that at arbitrarily small errors (1)–(2) there is an example of mean $>1/2-1/r$. Fix $\tau=1/r$, discard parts $R$ of mass below $\tau/M^3$ and put $\gamma=\tau^2/(4096M^3)$. Choose the example with errors so small that
$$
                   \max e_{ij}+2\omega_b(\eta)<\tau c_b(\gamma)/2,
              \qquad M^3\omega_b(\eta)+\max e_{ij}<\tau .          \tag{10}
$$
On any undiscarded part, patterns of mass less than $\gamma$ have combined conditional mass at most $\tau/8$. If $a_i+a_j>\tau$, (6) requires opposite crossed bits for **every** pattern of mass at least $\gamma$ on this part. In particular one may take any one such pattern for all the implications, and $|a_k+a_l|\le 2\tau/8$ by averaging. This proves (8). Now (9) and the total discarded mass at most $\tau$ give $\mathbb E_R D_R=o(1)$ in the size-weighted law, since the total signed sum is at least $-18/r$.

The complementary errors must tend to zero too. Indeed if $Z_0$ is the equality event in (1), the difference of the original and complementary errors is
$$
      \mathbb E 1_{Z_0}\big(F_i(B')+F_j(C)-1\big).
$$
Replace the two indicators by their respective part means at their own positions using (5) on each part. The equality event is a sum of two products of tests on $A,D$, so the total cost is at most $4M^3\omega_b(\eta)$. The resulting expression is bounded in absolute value by $\mathbb E_R D_R$ by the uniform marginals.

There is an absolute positive lower bound depending on $b$ for the sum of original and complementary errors. Sample one common uniform cell of $L$. In each of the three pivot conventions independently given this cell take it as the first matched cell and draw the second uniformly at its pivot, forming both crosses. This gives ten slots with uniform marginals, and is a product over the original factors. At any factor of order $b'$ the event that the three partners are the original cell has probability $(b')^{-3}\ge b^{-3}$, with common uniform cell there. Apply [dense fillings §§1–4](dense-fillings.md) with the nine-bit profile as the colour. With uniformly positive probability all ten slots have the same pattern $m$. If neither error occurs at any of the 27 pairs, $m$ and its complement would each have at most three marks by [ternary gap §4](ternary-gap.md). This is impossible. A union bound gives the claimed lower bound and contradicts (10) as $r\to\infty$. This proves (3).

## 5. What a mixed counterexample would require

Suppose there is a three-part mixed product counterexample with density $1/2-o(1)$ and vanishing four-set density. Run the three binary comparisons of [ternary gap §3](ternary-gap.md) on just its binary factors and leave $L$ in its original law. Use the single random ternary plane map there on the binary factors. For each image point $i$ let $F_i$ be the section on $L$. The expected value of $\bar p$ tends to half by the uniform marginals. Each expected (1) tends to zero by the four-test comparison on both-present and both-absent errors. Thus there are deterministic maps with all (1) tending to zero and $\bar p\ge1/2-o(1)$, by discarding maps with error above the square root of the total mean error and averaging.

For any such sequence, **every** fixed $M$ eventually fails (2) at the particular tolerance $\eta_b(M)$ of §1, for every partition of that size. At a fixed tolerance chosen first, ordinary cut regularity does not guarantee this stronger family of tolerances. More intrinsically, if a sequence of putative extremizers had nine profiles whose conditional expectations were already described by boundedly many axis classes up to vanishing partwise cut error, (3) would give a contradiction. This is a restriction on the bounded-factor sections of the nine sampled binary cells.

The issue in a limiting version of (6) is the cost of requiring the fourth position to have the intended conditional means. Three simultaneous hits on one part force that fourth position into the same **finite vertex classes**. They do not force its membership in an arbitrary measurable subset of the limit labels. Approximating that set by a finer partition gives no a priori control of the approximation error relative to $c_b(\gamma)$ on the smaller parts. No limiting passage with such a dependence is used here.
