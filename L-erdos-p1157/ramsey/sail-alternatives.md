# Tests on actual colour degrees in arbitrary binary projective Latin lifts

[Proof modulo finite vector Ramsey, provisional, priority independent review]

The pair alternative below is now unnecessary by [heavy transversals](heavy-transversals.md). The shorter argument here isolates the two-centre comparison and an averaged covariance estimate.

## 1. Statement

Use the nonzero binary vectors as base points, with $M=2^k-1$. Replace each point by $b$ points and use an arbitrary full Latin table above each base line. Give the transversal blocks **any four-colouring**. There is no assumption on private states, slots, readings, the form of the table or how a colour is computed.

For a base point $p$ and a line $L$ through it let $d_{p,L}^c(x)$ be the fraction of blocks over $L$ incident with the actual point $x$ over $p$ that have colour $c$. This is the same when querying $x$ against either other fibre of $L$, by Latin uniqueness. For a threshold $\theta$ define
$$
                S_{p,L}^c=\{x:d_{p,L}^c(x)\ge\theta\}.
$$
Use the following two experiments.

* **Pair test.** Choose a uniform base point $p$ and two uniform distinct lines through it. Test for absolute covariance at least $\theta$ between $1_{S_{p,L}^c}$ and $1_{S_{p,L'}^c}$ on the same uniform actual point, for some common colour $c$.
* **Transversal test.** Choose a uniform base line $B$ and a uniform base point $h$ outside it. Let $L_p$ be the line through $p,h$ for $p\in B$. Draw a uniform block over $B$ with hits $x_p$ and use its actual colour $c$. Test for all three events $x_p\in S_{p,L_p}^c$. The denominator at fixed $(B,h)$ is $b^2$.

**Claim.** There is an absolute $0<\theta<1/10$ and a base threshold $M_0$ such that at every $M\ge M_0$, at least one test has probability at least $\theta$.

For a hit $x_p$ let $N_p^c(x_p)$ be the set of actual centres over $h$ completing this pair in colour $c$. Measure all such neighbourhoods in the centre fibre with denominator $b$. With $T=M(M-1)(M-3)/6$, the exact number of monochromatic sails in the transversal system equals
$$
          T b^3\,\mathbb E\left[\left|\bigcap_{p\in B}N_p^c(x_p)\right|/b\right].
                                                                  \tag{1}
$$
In a sail the transversal and centre are unique. The projected centre lies off the projected transversal, and conversely every success produces four distinct blocks on seven points. Thus **for every** $0<\epsilon<1$ either there are at least $\theta\epsilon T b^3/2$ such sails, or the pair test has probability at least $\theta$, or the transversal test with the extra requirement of intersection measure at most $\epsilon$ has probability at least $\theta/2$. This uses Markov after the main assertion. In particular the base threshold is independent of $\epsilon$. There is no independent sampling of the three hits in this conclusion.

These tests do not establish unconditional four-colour supersaturation. In the [four-colour construction §13](steiner-stars.md) every input point has colour degrees $1/4$ on every line. Indeed the partner provides a fresh slot and a fresh uniform functional evaluation in (5), which determine the two bits independently. The pair covariances vanish and all transversal tests succeed with empty intersection. The statement here also requires the binary base projection.

## 2. Selecting one Fano plane with unbiased support tests

Suppose the claim is false. Use $\theta\downarrow0$, choosing counterexamples on arbitrarily large bases with both probabilities less than $\theta$.

On each line in reduced row order record the rounded masses of the four colours and the joint laws of the four support indicators on each of its three roles. Use the actual threshold of the counterexample. There are boundedly many records at any fixed mesh, **independently of the threshold**. As usual the limiting notation refers to the same scalar records on a homogeneous Fano plane.

Here is a sampling detail needed for conditioning on the transversal colour. For a fixed base line $B$ and two hits $p,p'\in B$, generate the transversal using their two independent actual points. Write $E$ for any specified transversal colour event. For each three-space $W$ through $B$ choose a line at $p$ in $W$ other than $B$, and likewise at $p'$. At each hit take the support indicator in one fixed colour on that line or the constant one. Let $Z_W$ be their product. Each of the two line choices at a given hit in $W$ can be specified by one of two indices. Fix these indices for now.

Writing $r=(M-3)/4$, the number of such spaces, Cauchy applied after choosing a sign for each covariance gives
$$
      \mathbb E_W|\operatorname{Cov}(1_E,Z_W)|
          \le\left(r^{-1}+
            r^{-2}\sum_{W\ne W'}|\operatorname{Cov}(Z_W,Z_{W'})|
                  \right)^{1/2}.                                 \tag{2}
$$
Since the two generating points are independent, the last covariance is bounded by the sum of the absolute single-hit covariances. At a given hit the selected lines for two different spaces are distinct. Averaging over uniform $B$, the right side of (2) tends to zero in mean by the pair test. More explicitly take the hit uniformly on $B$ and the two different spaces uniformly through $B$. Choosing the two external lines uniformly in their respective spaces gives a uniform ordered pair of distinct lines through the hit by linear symmetry, or by counting the possible third line $B$ outside their common plane in the quotient by the hit. Prescribing the two choices instead costs a factor at most four, and prescribing a hit role costs at most three. The mean absolute covariance for the uniform pair is at most $2\theta$. This proves the assertion, including when one factor in $Z_W$ is constant.

For each fixed mesh the proportion of homogeneous Fano planes is bounded below by [finite vector Ramsey](https://doi.org/10.1073/pnas.69.1.119), by sampling a uniform subspace of the fixed sufficient dimension and then a uniform three-space in it. The ordered lines within a plane are as in [four sails §4](four-sails.md), since the reduced row basis of the plane preserves the pivot roles of every subspace. The sum of the errors in (2), now viewed as individual absolute covariances on each plane for its bounded list of lines, roles, input choices and colours, tends to zero in mean over the planes. The same holds for the all-heavy transversal probabilities and for the absolute single-hit covariances on every pair of incident lines in the plane. For the latter, a uniform such pair in a uniform Fano plane has the global law by symmetry, and summing over the finite list costs only a bounded factor. Use diagonal selection, first fixing the mesh and taking $\theta$ sufficiently small relative to its homogeneous proportion and the base sufficiently large. This yields homogeneous Fano planes where every one of these errors tends to zero. Pass to limits for all recorded scalars.

It follows that conditional on any positive-mass colour on a transversal, the individual and paired probabilities of the external support indicators at distinct hits are their original probabilities and products up to $o(1)$. The simultaneous event of the three corresponding hits of that same colour has probability $o(1)$. This uses the transversal experiment with denominator $b^2$, not a sample of three independent hits.

## 3. Rectangles at equality

Fix a positive-mass colour and let its three limiting support sizes in the role order be $s_1,s_2,s_3$. Generating a block from any two inputs, the mass outside either input support in that colour costs at most $2\theta$. In particular each size is positive. For the Fano roles, use the three tests
$$
     (B,h)=((3,4,7),1),\quad ((1,2,3),7),\quad ((2,4,6),1).
$$
The hit roles are respectively $(3,2,3),(1,2,1),(2,2,2)$. Under the conditioned transversal, any two support sizes in a test sum to at most one by pairwise independence and the positive measure of the third. Hence each $s_i\le1/2$. By independent input sampling the colour mass is at most $1/4$. Summing over the four colours forces equality in every colour and all support sizes equal $1/2$.

Consequently, from each pair of input positions the event of any specified colour differs by probability $o(1)$ from the product of the two supports. Call this the rectangle property. At each role, for almost every input exactly two colours are active in the limit. To see it fix that input, integrate the rectangle approximation over the other point, and sum over colours. Each partner support has size tending to $1/2$, and the colour probabilities sum to one. Thus the active colour count tends in $L^1$ to two.

At different roles of the same line, two independent positive-mass active patterns must have intersection of size exactly one. This follows by applying the rectangle property to all colours and using uniqueness of the actual colour. The six two-element subsets of four colours form three complementary pairs. Two subsets in one complementary pair have intersection size either zero or two. Therefore the three roles use disjoint collections of complementary pairs, necessarily one complementary pair per role. At each role the two patterns occur with equal limiting frequency. This pattern assignment is common across the homogeneous plane by the joint support records.

## 4. Cancelling one hit, then removing the colour

Write $F_{p,L}^c=2\,1_{S_{p,L}^c}-1$. At a fixed role choose the sign for colour 1 as reference. By §3 each colour sign is this reference times a deterministic sign depending **only on the role and colour**, up to a set of uniform measure $o(1)$ on each line. Thus the product of two signs at the same role on different lines through a point is independent of the colour, outside a set of measure $o(1)$. This assertion concerns the product at one actual point, even when the colour is chosen adaptively.

Use the transversal $B=(1,4,5)$ and external centres $h=2,7$. Condition its uniform block on colour $c$. For either centre the three external signs are pairwise independent and balanced up to $o(1)$, with positive triple event of probability $o(1)$. Expanding the product of their three indicators shows that the product of their signs is $-1$ with probability $1-o(1)$. Multiply the two conclusions on this same conditional space. The shared hit at point 5 uses the same support on $(5,2,7)$, so its two signs cancel exactly. At point 1 both signs are in role 1 and at point 4 both are in role 2. Consequently
$$
         \big(F^1_{1,(1,2,3)} F^1_{1,(1,6,7)}\big)
         \big(F^1_{4,(2,4,6)} F^1_{4,(3,4,7)}\big)=1
                       \quad\text{with probability }1-o(1).      \tag{3}
$$
Here the superscript now denotes the reference colour. Changing the signs costs $o(1)$ even conditionally, as each conditioning probability tends to $1/4$.

Average (3) over all four actual transversal colours. Under this unconditional law the two actual inputs over 1 and 4 are independent. Each parenthesized product has expectation $o(1)$ by the two individual line-pair covariance bounds of §2 and the half sizes. Thus the expectation of the left side tends to zero, contradicting (3). This proves the claim.
