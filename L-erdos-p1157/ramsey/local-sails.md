# Four-colour sails from three-wise independent readings

[Proof modulo finite vector Ramsey, provisional, priority independent review]

This extends [four sails](four-sails.md). It requires neither an abelian group nor any equation for external data. The argument on the equality case uses two centres sharing one spoke. It also avoids arithmetic characters.

## 1. The hypotheses

Take a base Steiner triple system on the nonzero binary vectors of a space of dimension tending to infinity, with lines $\{x,y,x+y\}$ and base order $M$. Use equal fibres of size $b$. On each base line put an arbitrary full Latin table on the three fibres, so any two actual points over different base points generate exactly one actual transversal block. Give each block one of at most four colours.

For each base point $p$ a uniform actual point over $p$ has private state $P_p$ uniform on a fixed set of size $q$. After passing to a subsequence one may take any bounded $q$ constant. Each base line $L$ through $p$ has a reading $R_{p,L}$ of the actual point. Assume the following.

1. Conditional on $P_p$, the readings on any three different incident lines are independent. Their distributions are arbitrary finite laws, allowed to depend on $p,L$ and the private state.
2. On each actual block above $L$, from the private states and readings on $L$ at **any two endpoints** one can determine the colour and the private state at the remaining point.

There is no requirement to determine the third reading from these data. The readings need not determine the actual point jointly. The hypotheses hold in four sails by taking the two selected slots together as a single reading on each incident line. The selected slot pairs at one point are disjoint across lines. Here the Latin completions of all other data have no prescribed form.

**Claim.** There are $\Omega_q(M^3b^3)$ monochromatic sails. All four blocks in each counted sail are transversal blocks. The constants are independent of the reading alphabets and laws. These hypotheses still exclude arbitrary colouring rules and unrestricted systems.

## 2. Supports on one whole reading

As in [four sails §2](four-sails.md) assume subcubic count and order the three positions on each line by reduced row order. For colour $c$ use $\mu_c(u,y,v)=q^2\Pr(c,P_1=u,P_2=y,P_3=v)$ and $p_{ij}^c(u,v)=\Pr(c\mid P_i=u,P_j=v)$. Use **the same reading** $R_i$ at role $i$ whether the other input position is $j$ or the remaining position. For cutoff $\theta$ tending to zero put
$$
     S_{ij}^c(u,v)=\{r:\Pr(c\mid P_i=u,P_j=v,R_i=r)\ge\theta\},
         \qquad f_{ij}^c(u,v)=2\,1_{S_{ij}^c(u,v)}-1.
$$
All sizes $s_{ij}^c(u,v)$ and inner products on this reading use its law conditional on $P_i=u$. Values of zero probability can be omitted. For fixed private inputs the two input readings are independent by the full Latin table. Thus
$$
                   p_{ij}^c(u,v)\le s_{ij}^c(u,v)s_{ji}^c(v,u)
                                             +2\theta .          \tag{1}
$$
In addition to the $\mu$ and size records of four sails, record the rounded numbers
$$
      \big\langle f_{21}^c(u,w), f_{21}^c(u,w')\big\rangle
                                                    \quad(u,w,w',c).
$$
All records have bounded cardinality for a fixed mesh. Take a homogeneous Fano plane in a diagonal sequence with vanishing mesh and with all sail tests $o(\theta^3)$, exactly as in four sails §2. Use limits of the scalar records and the same role notation throughout.

## 3. Conditioning on a transversal without seeing the third reading

Let $B$ be an ordered base line of the Fano plane with a private triple of positive limiting $\mu_c$. Condition a uniform actual block above $B$ on this triple and colour $c$ alone. The following two facts hold **under this single conditional law**.

* At each point $p\in B$, the readings on any two other different lines through it have their original independent laws for that private state. Moreover the two readings at $p$ and any two such readings at another point $p'\in B$ have product law across the two points.
* For every external centre $h$ in the Fano plane, and every private centre state $w$, let $L_p$ be the line through $p,h$. At $p$ take the support of §2 on this line for the direction from $p$ to $h$, in the given hit and centre states. Write $I_p$ for the event that the reading $R_{p,L_p}$ belongs to this support. Then
$$
                           \Pr\big(\bigcap_{p\in B} I_p\big)=o(1).
                                                                    \tag{2}
$$

For the first assertion generate the transversal using $p,p'$ as inputs. Its conditioning event depends only on their private states and their respective readings towards $B$ by hypothesis 2. Hypothesis 1 and independence of the two actual inputs give exactly the claimed product law. This works for every pair because each generates the same uniform transversal law, now with the same conditioning. It does not assert joint independence across the three hits.

For the second assertion sample a uniform actual centre of state $w$ independently of the block. The three centre lines are distinct. Their readings are independent by hypothesis 1. Conditional on the three actual hits, the spoke colours depend only on the indicated centre readings and the known hit data on those lines. On the displayed intersection all three have their required colour with conditional probability at least $\theta^3$. The conditioning on the transversal costs a bounded factor, and fixing the private centre costs $q$. This proves (2). In particular all these tests for different $w,h$ can be compared on the very same conditioned transversal. No coupling of the actual centres is required.

## 4. Every active pair saturates a rectangle

Pairwise independence of the three support events under the conditional law of §3 implies that when all three limiting sizes are positive, any two sum to at most one. Indeed, conditional on the third event, each of the other probabilities is unchanged, so their intersection costs at least the excess of the sum over one. This reproduces the only input to [four sails §4](four-sails.md) besides (1).

Here are the three line and centre choices. Identify the ordered lines of the Fano plane as in that section. With $\mu_c(u,y,v)>0$ take the prescribed triple on each transversal. Suppress the colour. The supports at the three hits have the following sizes.
$$
\begin{array}{c|c|c|ccc}
 B & h & P_h &\text{first}&\text{second}&\text{third}\\ \hline
 (3,4,7)&1&u & s_{31}(u,u)&s_{21}(y,u)&s_{31}(v,u)\\
 (1,2,3)&7&v & s_{13}(u,v)&s_{23}(y,v)&s_{13}(v,v)\\
 (1,6,7)&2&y & s_{12}(u,y)&s_{31}(y,y)&s_{32}(v,y)
\end{array}
$$
Apply the first two rows first with $u=v$. For any positive outside-pair conditional mass at $u,u$, those tests force both outside-to-outside support sizes at most half. By (1) each such colour has conditional mass at most $1/4$. The zero-mass case also satisfies the upper bound. Summing over four colours forces equality and sizes $1/2$ for all colours. Thus all three entries of each row are positive for any displayed positive pattern. For the first two rows with unrestricted $u,v$, and then for the last row, the diagonal entry is $1/2$ and forces both other sizes at most $1/2$. Every positive conditional colour probability occurs in at least one such private pattern. By (1) and summing over colours again,
$$
                s_{ij}^c(u,v)=1/2,\qquad p_{ij}^c(u,v)=1/4       \tag{3}
$$
for all ordered roles, colours and private inputs in the limit.

On a single line, in every pair of private inputs the colour event therefore differs from the rectangle of its two supports by probability $o(1)$. Fix any role $i$, private source $u$ and colour $c$. The conditional reading law at $i$ given $P_i=u,c$ is within $o(1)$ in total variation of the mixture of its conditional laws on $S_{ij}^c(u,w)$, with equal weights over $w$. Indeed given $P_j=w$ this follows from rectangle equality and input independence. The weights tend to $1/q$ by (3). These statements hold for **either** partner. Relative to the reading law given $P_i=u$, the resulting two density functions differ in $L^1$ by $o(1)$. As a result,
$$
    \left\|\frac1q\sum_w f_{ij}^c(u,w)
             -\frac1q\sum_w f_{ik}^c(u,w)\right\|_2=o(1)
                  \quad(\{i,j,k\}=\{1,2,3\}).                   \tag{4}
$$
For this step the mixture of uniform restrictions means the original conditional reading measure restricted to each indicated set and renormalized. Its density is $1+\frac1q\sum_w f_{ij}^c(u,w)+o(1)$ with uniform error since all sizes tend to $1/2$. The averages are bounded by one, allowing the upgrade from $L^1$ to $L^2$.

## 5. Two centres force orthogonality

Under the conditional law in §3 the three variables $F_p=2\,1_{I_p}-1$ are pairwise independent signs with means $o(1)$. Expanding (2) gives
$$
                       \prod_{p\in B} F_p=-1
                       \quad\text{except with probability }o(1).
                                                                    \tag{5}
$$
Any two such tests on the same conditioned transversal can be compared. Denote the other signs by $F_p'$ and put $\rho_p=\mathbb E(F_pF_p')$. Multiplying (5) for the two tests and using the first assertion of §3 gives
$$
                          \rho_p=\rho_{p'}\rho_{p''}+o(1)
                            \quad(B=\{p,p',p''\}).               \tag{6}
$$
Indeed $F_pF_p'$ differs with probability $o(1)$ from the product of the other two paired signs, and those two paired signs are independent. At any hit with different incident lines in the two tests its correlation is $o(1)$ since those readings are independent.

Take $B=(2,4,6)$, fixing any private pattern $(u_1,u_2,u_3)$ of positive mass, and use centres 1 and 3, with arbitrary states $w,w'$. At hit 2 both tests use the **same** line $(1,2,3)$, with hit in role 2. At 4 the lines are $(1,4,5)$ and $(3,4,7)$, and at 6 they are $(1,6,7)$ and $(5,6,3)$. Therefore (6) at hit 2 gives
$$
                  \langle f_{21}^c(u_1,w), f_{23}^c(u_1,w')\rangle
                                   =o(1).                        \tag{7}
$$
The reading in this inner product is precisely the same random variable. All possible $u_1$ occur in positive patterns by (3). Averaging (7) over the two independent choices of private labels, then using (4) on the shared line, gives
$$
                        \left\|q^{-1}\sum_w f_{21}^c(u,w)
                              \right\|_2^2=o(1)
                                          \quad\text{for all }u. \tag{8}
$$

## 6. A single centre forces positive squared norm

Use $B=(2,4,6)$ again. Take any $u$ and choose $u_*$ so that the private triple $(u,u_*,u)$ has positive mass for the colour, possible by (3). Apply (6) to centre 1 twice, for arbitrary states $w,w'$. Now all three hits use their own fixed spoke with each hit in role 2 targeting role 1. Write $r(v;w,w')$ for the common limit of the rounded correlations recorded in §2. The two outside hits have the same source private label and give the same limit, so
$$
                       r(u_*;w,w')=r(u;w,w')^2\ge0.               \tag{9}
$$
In particular all diagonal terms are one. On the shared line used in §5 the squared norm in (8) at $u_*$ thus has limit at least $1/q$, a contradiction.

This proves §1. The contradiction costs the inverse private alphabet size, and also uses the positive cost of fixing a given state. An unbounded private alphabet does not admit the same conclusion by this argument. The earlier group proof in four sails can now be bypassed.

## 7. A weaker three-reading condition

[Proof, provisional] Conditional on each private state, it suffices to assume pairwise independence and the following property. For each fixed $\xi>0$ there is a uniform $\lambda(\xi)>0$ such that for any three different lines through a point **in one base Fano plane**, any three sets of readings individually having measure at least $\xi$ have joint probability at least $\lambda(\xi)$. The final constant may depend on the function $\lambda$. There is no lower bound on individual atom sizes.

To see this, for (2) use $\lambda(\theta)$ for the centre instead of $\theta^3$. At each fixed cutoff take the test errors as small as needed before changing cutoff. The readings at any two different hits, one external reading per hit, are still independent with their original laws under the conditioned transversal. Indeed only pairwise independence with each hit's transversal reading is needed for this assertion. Consequently §§3–4 still prove (3) and (4). The parity conclusion (5) holds. The comparison (6) for the **same centre** in §6 uses only one reading at each hit, so gives (9). The comparison of two different centres in §5 needs a replacement.

Use the same $B=(2,4,6)$, centres $1,3$ and fixed positive private profile $(u_1,u_2,u_3)$. For every hit $p$, let $Z_p,Z'_p$ denote the vectors of all $q$ signs in the two tests as the private centre state varies. Products of vectors below are coordinatewise. Write $m(z)=q^{-1}\sum_w z_w$. On the shared spoke at hit 2, (4) gives $m(Z_2)=m(Z'_2)+o(1)$ in $L^2$, because the shared reading has its original conditional law. The parity conclusions at each private state then imply
$$
                         m(Z_4 Z_6)=m(Z'_4 Z'_6)
                         \quad\text{with probability }1-o(1).   \tag{10}
$$
The equality holds exactly outside the error event since the values belong to a fixed finite set.

Pass to a further subsequence where all four single-vector laws at hits 4 and 6 converge. Every quadruple of vectors of **individually positive limiting masses** has positive lower limiting probability under the transversal conditioning. Here are the details. At hit 4, for prescribed positive-mass values $z,z'$ and any sufficiently small fixed $\epsilon>0$, the conditional probability of $(Z_4,Z'_4)=(z,z')$ given the reading on $B$ and the private state is bounded below outside an exceptional set of $B$-readings of measure at most $\epsilon$. In fact if the exceptional set had measure above $\epsilon$, use it as the third test set in the hypothesis with the two vector events on the other lines and $\xi$ the minimum of $\epsilon$ and half the two limiting masses. Probabilities below $\lambda(\xi)/2$ on the exceptional set contradict this hypothesis. The same holds at hit 6. Now generate the transversal using points 4 and 6. The prescribed positive private triple and colour have probability bounded below given their two private inputs. Take $\epsilon$ small compared with this probability. The two exceptional sets cost at most $2\epsilon$ with the original denominator. Given the two $B$-readings and private inputs, the two pairs of vector tests are independent across the two points. Conditioning also on the transversal success does not change this fact since it is determined by these inputs. This proves the claimed lower bound for each quadruple.

Hence (10) holds on the Cartesian product of the four limiting supports. The function $m(z_4 z_6)$ must therefore be constant on the first two supports. Its expectation under independent samples there is zero by (3), so this constant is zero. In the actual limiting law it is also zero. By (5) this forces $m(Z_2)\to0$ in $L^2$. Varying the positive private profile gives (8) at every $u_1$, as needed. This proves §1 under the weaker condition.

The proof also permits failure of the local reading hypotheses on a vanishing fraction of base Fano planes, with the constants otherwise uniform. For each fixed record mesh a positive proportion of Fano planes are homogeneous, so one can avoid the exceptional planes and still make all the tests small. The bound here is not stated for a positive exceptional fraction.

## 8. Pairwise independence alone fails at four

Use [Steiner stars §13](steiner-stars.md), retaining the binary slots $L_p(x)$ and the independent linear functional $g_p$ at each actual point over $p$. Take as private state **just the bit** $P_p=g_p(p)$. On a base line $L=\{p,x,y\}$ through $p$ take the two slots $L_p(x),L_p(y)$ and the single bit $g_p(x)$ in the reading, choosing $x$ by a fixed rule. The other evaluation is $g_p(y)=P_p+g_p(x)$. Conditional on $P_p$ any two distinct line readings at $p$ are independent because two distinct nonzero quotient directions modulo $p$ are linearly independent. On three spokes of a Fano plane the three evaluation bits have fixed parity given $P_p$. Thus three sets of individual probability $1/2$ can have empty intersection.

The directed tests $L_p(x)+g_x(p)=s_{\sigma(p,x)}$ give the two colour bits from each input pair. At the third base point $y$ the two evaluations $g_y(p),g_y(x)$ are then known from the inputs, so the third private bit $g_y(y)$ is determined as required. The construction has no monochromatic transversal sails, and its completion costs $O(M^2b^3)$ witnesses. The unused padding, when needed, is not part of any reading. This supplies a failure of the four-colour assertion under only pairwise independence even at private and reading alphabet sizes two and eight.

## 9. Removing the private output assumption with four-wise independence

[Proof, provisional] Suppose the readings on any four distinct lines at a point are independent conditional on its private state. Require the **colour alone** to be determined from the private states and readings at any two endpoints of a block. Allow the remaining private state and all other data to be completed arbitrarily by the Latin tables. Then four colours still force $\Omega_q(M^3b^3)$ monochromatic sails. There is no bound on reading alphabet sizes. In fact the averaging estimate below does not require the transversal conditioning event to be known from any readings.

Here is the conditioning argument. For a fixed transversal base line $B$ generate a uniform block by any two of its actual points over $p,p'$, fixing just their two private states. Call $E$ the event of a specified colour and specified remaining private state. Its probability is $\mu_c$ at the specified triple. Regard $E$ as a function of the two actual inputs. For a three-space $W$ containing $B$, and at either of the two hits $p,p'$, include up to two readings on lines of $W$ through the hit other than $B$. In a Fano plane there are exactly two such lines through each hit. Let $U_W$ be the vector of the four readings. Its law is a product of the original conditional reading laws. For distinct $W,W'$ these vectors are pairwise independent, since two such spaces intersect in $B$ and at each hit at most four distinct incident lines are read in total.

There are $k=(M-3)/4$ three-spaces through $B$, indexed by the nonzero cosets of the plane of $B$. In the probability space of the two inputs the centered subspaces of functions of $U_W$ are orthogonal. Bessel's inequality gives
$$
       \sum_{W\supset B}\|\Pr(E\mid U_W)-\Pr(E)\|_2^2
                                \le \Pr(E)(1-\Pr(E)).             \tag{11}
$$
In particular at positive $\Pr(E)$ the mean over $W$ of the total variation error of the law of $U_W$ conditioned on $E$ from its original product law is at most
$$
                          \tfrac12\sqrt{\frac{1-\Pr(E)}
                                                   {k\Pr(E)}} .   \tag{12}
$$
For small or zero masses use the unnormalized error in (11). The estimate is independent of the reading cardinalities, not a sum over their atoms.

Summing the averaged squared errors in (11) over the bounded lists of private states, colours and input pairs, then using uniform double counting of $B\subset W$, gives a mean total $O_q(1/M)$ over three-spaces, with all seven transversal choices in each. For each fixed record mesh, the positive fraction of homogeneous spaces allows simultaneous vanishing of this error and of the sail test errors after taking the base size sufficiently large. Choose the sequence as in §2. Whenever a limiting private pattern has positive mass, (11) now gives the first assertion of §3 with $o(1)$ total variation error. In using it, the two real input points can be any two positions of $B$, since they all give the same conditional block law. All tests are bounded and there are only finitely many on a chosen three-space. Their expectations, including the paired products in (6), thus have $o(1)$ error. The centre in (2) is sampled separately and uses just three independent readings. The remainder of §§3–6 applies unchanged.

The same argument permits an arbitrary probability of error tending to zero in computing the colour, averaged over uniform base lines, uniform blocks and the three choices of input pair. More explicitly, on each pair choose a prediction from its two private states and readings. Add to the selection of the homogeneous plane the sum of prediction error probabilities on its lines and all pairs. The mean is $o(1)$, so take these errors $o(\theta^3)$ as well. Define the supports in §2 for the predicted colour on the two designated input positions, and keep the true colour for $\mu$ and all transversal conditioning. At fixed private pair the discrepancy is at most $q^2$ times the unconditional error. In the sail tests each spoke generated by the unconditioned uniform transversal and centre has the usual uniform block law on that line. Before any conditioning, charge the sum of the three prediction errors to each test. The tests with true transversal and predicted spokes then have probability $o(\theta^3)$, giving (2) as before. In (1) and the equality-of-rectangles argument the additional error is $o(1)$. In particular the mixtures in (4) still refer to the same true reading law under the true colour. By contradiction there is a uniform positive lower bound depending on $q$ for the sum of normalized sail count and mean pair prediction error at all sufficiently large base dimensions.

## 10. Tests and a limitation of (11)

The [checker](check_local_sails.py) verifies the 15 directed Fano roles, 65,772 triples of functional evaluations in §8, 324 pairwise uniform three-sign laws, 4,119 instances of the square identity in (9), all 45 exact partitions of a four-by-four input alphabet into four labeled-by-location half-size rectangles up to ordering of the rectangles, and 800 exact rational projections in (11). The finite checks concern components, not the limiting contradiction.

Three-wise independence alone is insufficient to justify (11). In the quotient by a hit point, let the line readings be $l(x)+b$ at nonzero directions $x$, with a uniform binary covector $l$ and independent uniform bit $b$. They are three-wise independent since any three different vectors are affinely independent. Fix a direction $p$ of the transversal. Every other pair $x,x+p$ in a Fano plane through this line reveals the same bit $l(p)$ by addition. For the event $l(p)=0$, each squared norm on the left of (11) would equal the entire variance $1/4$. The checker includes affine control examples. This concerns the proof of (11) without knowledge of the private output, leaving the colour-only version under three-wise independence open.

## 11. Colour-only prediction with three readings

[Proof, provisional, priority independent review. This strengthens §9 and resolves the question at the end of §10.]

The full conclusion of §9 including mean prediction error holds under **pairwise independence and the positive three-reading box condition of §7**. In particular three-wise independence is sufficient, with no restriction on the output private state. The key distinction is between one-centre tests, which use conditioning on all three private states, and a comparison of two different centres, which only needs conditioning on two.

For the first part, replace $U_W$ in (11) by just **one** external reading at each of the two generating hits. At fixed transversal and fixed two private input states, these vectors are pairwise independent over distinct $W$ by pairwise independence of the individual line readings. To obtain the estimate simultaneously for every choice, order the two available external lines at each hit within each $W$. Apply (11) separately for each of the four choices of indices. Sum over the same bounded lists as before. Thus after selection, conditional on any positive limiting private triple and true colour, the two readings at any two distinct hits, one external reading per hit, have their original product law up to $o(1)$ in total variation. This applies even when the remaining private output is an arbitrary function of the actual inputs.

For each ordered input pair define the supports using its predicted colours. The same prediction rule for this pair is used in both directions. Take all error probabilities in the selected Fano plane $o(\lambda(\theta))$ as well as $o(1)$, by the sampling in §9 at fixed cutoffs. The supports have measure at least the required threshold in the centre reading whenever the hit is heavy. Thus (2) follows by the box condition and the prediction error charge in §9. Everything through (5) follows with vanishing errors. The same-centre identity in §6 uses only one external reading per hit, and therefore (9) holds. We still have not used a conditional law of **two** readings at one hit given the entire private triple.

For the comparison giving (8), retain the transversal $B=(2,4,6)$ and its true colour $c$, but now **average over the private state at point 2**. In the notation of §7, the equality (10) holds with probability $1-o(1)$ given colour $c$. Indeed it holds separately for every private triple of positive limiting mass, by (4), (5) and the one-reading transfer at hit 2. There are finitely many remaining triples with vanishing total mass. Hence (10) also holds given any chosen private inputs at points 4 and 6 and the true colour $c$, as this event has probability tending to $1/(4q^2)$ by (3).

Generate the actual transversal from 4 and 6 at these chosen private inputs. Replacing the condition on its true colour by the prediction from those two positions changes probabilities by $o(1)$, since the total prediction error is $o(1)$ and the conditioning event has positive limiting mass. The predicted event depends only on the two readings towards $B$ and their input states. It is now legitimate to use the Cartesian product argument of §7 on the two extra readings at each of points 4 and 6. Specifically, from each of the four positive-mass vector events, group two at each hit. Outside an arbitrarily small set of transversal readings at that hit, the conditional intersection probability is bounded below by the box condition applied with the exceptional set as third event. The two exceptional sets cost at most twice their individual bound before restricting to the predicted colour. Conditional on the two transversal readings, the remaining data are independent between the two input points. Consequently every combination of individually positive limiting vector events has positive lower limiting probability under the **two-state and colour** conditioning. This assertion is not made under a third private-state condition.

It follows as before that $m(Z_4 Z_6)$ vanishes in the limit under each of these laws. Each limiting vector has centered coordinates by (3), so the constant forced by (10) is zero. Average over the two input states and use (5) to conclude $\mathbb E[m(Z_2)^2\mid c]=o(1)$. Each source state at point 2 has positive limiting probability given $c$ by (3). The one-reading transfer on positive private triples now gives (8) for every state at point 2. This contradicts (9).

In the special case of three-wise independence, one may instead apply (6) after conditioning on just the two input states and colour at 4 and 6. The right side in (7) then vanishes **averaged** over the private state at 2. Averaging over the two private centre labels and using (4) makes the left side a convex combination of nonnegative squared norms up to $o(1)$. This is sufficient. There is no need to identify the individual conditional correlations in (7) before averaging.

The affine example of §10 still disproves the stronger inference for the full vector in (11). The new proof uses that estimate only on single readings and changes the conditioning in (10).
