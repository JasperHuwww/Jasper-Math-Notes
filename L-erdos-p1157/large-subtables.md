# A uniform relative half gap in large Latin subsquares of products

[PROOF, provisional hand proof for independent audit] A Latin subsquare of positive relative order need not be presented as a coordinate subproduct. Here the denominator in the density threshold is its **own** number of cells. We also obtain a palette transfer at any fixed number of slots. The palette input is [dense fillings §§1–4](ramsey/dense-fillings.md). The analytic inputs for the two cases are different.

## 1. Statements

Fix $b\ge3$ and $\mu_0>0$. Let $B$ be a full Latin table of order $N$ on three separate parts, from either of these families.

1. An arbitrary product of Latin tables of orders at most $b$.
2. A product as in [mixed returns §1](mixed-returns.md), with the local condition (P) at the bounded factors and binary projective Steiner factors of unrestricted orders.

Let $B_0$ be **any** Latin subsquare of order $n\ge\mu_0 N$. Thus three vertex sets $X_0,Y_0,Z_0$ have size $n$ and $B(X_0,Y_0)\subseteq Z_0$. This also gives closure in both other conventions by Latin uniqueness. There are $\epsilon,c>0$ depending only on the fixed parameters such that at sufficiently large $n$, any family of at least $(1/2-\epsilon)n^2$ of its cells contains at least $cn^3$ four-sets on at most seven points.

For example, one can take a fibre of a homomorphism to a bounded Latin quotient, with three fixed compatible values. No homomorphic section is required. The result also applies if a partial table on the same small vertex sets differs from a subfamily there by at most $\epsilon n^2/2$ extra triples, using the threshold $1/2-\epsilon/2$. Merely specifying a box of vertex sets without any closure is outside this statement.

## 2. Bounded information describing a subsquare

Choose one cell of $B_0$ as origin. Normalize each local table to a loop by naming rows and columns according to the base column and row. In these names $X_0,Y_0,Z_0$ are the same set $S$, since restricting the two base slices gives their bijections. The set $S$ is a subloop of the product. In particular it contains the identity, is closed under multiplication and both divisions, and every coordinate projection of $S$ has the same properties in the corresponding ambient product. No associativity is assumed.

We use the following elementary facts about a subloop $H\subseteq A\times D$ projecting onto both loops. For $a\in A$ put $H_a=\{d:(a,d)\in H\}$. Two such nonempty fibres are equal or disjoint. Indeed given $(a,d),(a',d),(a,e)\in H$, left division of the first into the third gives $(1,d\backslash e)$, and multiplication on the left by the second gives $(a',e)$. Fibres have equal sizes since left translation by a lift of $a'\!/a$ injects $H_a$ into $H_{a'}$ and conversely. Equality of fibres defines a congruence on $A$. For multiplication take common second coordinates for the two pairs of representatives and multiply, and similarly for both divisions. The quotient is a loop. The congruence on $D$ is obtained symmetrically and the two quotient loops are naturally isomorphic via $H$. Thus
$$
          H=\{(a,d):\phi(a)=\psi(d)\},\qquad
          |H|=|A||D|/|Q|,                                       \tag{1}
$$
for onto homomorphisms to one quotient $Q$.

Now suppose all factors are bounded. Choose a maximal set of coordinates $I$ onto whose **full** product $A$ the subloop $S$ projects surjectively. Write $J$ for the other positions, and $D$ for the projection on $J$. Then
$$
        |J|\le \log_2(1/\mu_0),\qquad |D|\le b^{|J|}.
$$
Indeed when adding any position $j\in J$ to $I$, a fibre over a fixed $a\in A$ has size at most half the order of the new factor. If the projection onto that factor alone is proper this follows because any proper subloop has order at most half, by translating by an outside point. Otherwise use (1) and maximality. At fixed $a$ the possible $J$ tuples are contained in the product of those individual fibres. This proves the claim. In particular (1) applied to $S\subseteq A\times D$ describes $S$ with $|Q|$ bounded. Empty position lists have trivial product.

## 3. Palette transfer inside $S$

Use a fixed finite collection of rational local joint laws on $l$ cells, each with uniform cell marginals and positive mass on every diagonal tuple. Take their independent coordinate product. For each fixed finite palette the probability that the $l$ slots are all in the subsquare and have one colour is bounded below by a positive constant depending on the collection, the palette and $\mu_0$. The colouring inside the subsquare is arbitrary.

We recall the precise random-map input. There is a fixed finite set $V$ and a family of $l$-tuples in $V$ guaranteeing a monochromatic tuple in every such colouring of $V$. At each position independently choose a random map of $V$ to local cells giving the required law on each candidate tuple. This is [dense fillings §§1–4](ramsey/dense-fillings.md). We can insist that each local map has a fixed positive probability of being constant at the origin cell. First reserve a small fixed fraction of the common uniform diagonal law, leaving every diagonal atom positive after renormalization. Apply the cited assertion to the residual laws and use an independent coin at each coordinate to replace the entire map by a uniform constant for that fraction of the time. This gives the original laws exactly. The distributions on the local maps have a common lower bound $\eta>0$ on **positive** atom probabilities, including the origin map, since the finite list and the finite construction are fixed. Relabellings and choices of origins add only finitely many local types.

Force the origin maps at $J$ at cost at most a bounded factor. For the other maps collect the images in $Q$ under $\phi$ of the row and column at every point of $V$. This gives a random element of the bounded loop
$$
                                Q^{2|V|}.
$$
Indeed each coordinate contributes a vector via the homomorphism restricted to its embedded factor. The final vector is their product in a fixed order with left bracketing, since multiplying elements from distinct embedded factors gives exactly the desired tuple in the domain. These increments are independent, every positive atom has probability at least $\eta$, and each has probability at least $\eta$ of being the identity.

The probability of ending at the identity is at least $\eta^{|Q|^{2|V|}-1}$. Start at the identity and expose the increments in order. Each step is doubly stochastic as an average of translations, and the support can only increase because the identity increment is available. If the support does not grow, every permitted translation permutes that support and the least positive probability cannot decrease. On a growing step the least positive probability falls by a factor at most $1/\eta$. There are at most $|Q|^{2|V|}-1$ growing steps. This proves the bound, including the case $Q$ trivial.

On the joint event all image rows and columns belong to $S$ by (1), so all image entries do too. Colour the preimages and use the finite tuple guarantee. Taking a union bound over the fixed candidate list in the **unconditioned** law proves the palette assertion. This argument never asserts that conditioning a template on lying in $S$ preserves its product law.

In particular it applies to the four-slot uniform matched rectangle, and to the ten-slot experiment in [mixed returns §8](mixed-returns.md). Within the subsquare the unconditioned count is no larger than the corresponding probability on the uniform smaller experiment. For a rectangle the event that all cells lie in the subsquare has probability $(n/N)^3$ by closure and the three free letters. For the ten-slot experiment use the common cell and one free partner letter per orientation, giving probability $(n/N)^5$. The conditional distributions on these events are the ordinary uniform experiments of the subsquare.

## 4. Activated estimates on an arbitrary dense subsquare

We prove case 1. Assume a contrary sequence with $\mu=n/N\ge\mu_0$, relative density at least $1/2-o(1)$ and subcubic count. Use [half cap §§1,7](half-cap.md) in the subsquare. Extend each marked projection $F$ by zero and put
$$
          f_{XY}=2F_{XY}-1_{X_0}1_{Y_0}
$$
and similarly on the other axes. These are the signs on the smaller table padded by zero. All have vanishing cut norm in both normalizations. In the full experiment two matched marked cells force both crosses to lie in the subsquare, with opposite signs outside an event of probability $o(1)$.

We check the extension of [skew products (5)](skew-products.md) to these padded signs, since the low-degree spaces belong to the **ambient** product. Use $X$ as pivot, write $a=f_{YZ}$, and as in [product probes §1](product-probes.md) let $U_x(y,z)=(P_x^{-1}z,P_x y)$ with matching $P_x:Y\to Z$. Put
$$
 W(x,y,z)=\frac4\mu F_{XY}(x,y)F_{XZ}(x,z),\qquad
 T h(y,z)=\mathbb E_x W(x,y,z)h(U_x(y,z)).
$$
The operator is self-adjoint, supported on $S_0=Y_0\times Z_0$ at both ends, with norm at most $4/\mu_0$. On $S_0$ it agrees exactly with the operator for the subsquare. Thus for every fixed $m\ge1$,
$$
  T1=1_{S_0}+o_{L^2}(1),\qquad T^m1=1_{S_0}+o_{L^2}(1),\qquad
       \mathbb E W\,|a+a\circ U_x|=o(1).                          \tag{2}
$$
For the first identity one may expand the first two moments inside the subsquare by the two cuts. The next uses the norm bound and support. The last is the flip. Inserting a new weight in a pairing with $a$ therefore costs $o(1)$ against a unit $L^2$ test, since $a1_{S_0}=a$, and flipping costs $o(1)$ by Cauchy.

Here is the dependency check in the proofs of the weighted degree estimate.

* For [skew products (3)](skew-products.md) restrict the invariant-modulated sign to $S_0$ and use the skew diagonal calculation directly in the smaller table. An ambient invariant restricts to an invariant under these moves. A truncation at height $R$ costs at most $1/R$ in full units for a unit ambient $L^2$ test.
* The joint-group argument of [product probes §§3–5](product-probes.md) uses the **unweighted full** independent letters for the cube estimates, iteration changes of variables and the initial-letter uniformity. Keep those laws throughout. Use (2) to insert and flip at each step. After fixing earlier letters, the two sides of each weight still separate, with a constant bounded by $4/\mu_0$. No extension of the subtable as a product is used. In the analogue of its (7) the first weight costs at most $4/\mu_0$ and $\|T^{m-1}1\|_2\le1+o(1)$, including $m=1$. The decay, the large-position induction and the splitting of invariant groups in skew products §2 are unchanged.
* In [fibre degree (2)](fibre-degree.md) replace the coefficient four by $4/\mu$ and use the padded sign. The matricization bound uses arbitrary bounded pair tests on the full product. The frozen changes of letters and extracted directions use the ambient Latin permutations. The terminal pairing uses the preceding joint-group estimate, and the initial degree-zero pairing uses the cut of the padded sign. Thus the multiplier argument of skew products §3 still applies.

In particular for each fixed $r$, uniformly for $|\lambda|\le1$ and ambient unit $L^2$ tests $D$ of degree at most $r$ in $y$ with arbitrary dependence on $z$, we have
$$
                   \mathbb E a(y,z)\lambda(y)D(y,z)=o(1).         \tag{3}
$$
This holds on each pair of axes with either one the degree variable. The argument for (3) uses the cited asymptotic lemmas, including their fibre extraction.

## 5. Phases on a relative slice

Return to pivot $Z$ and use the rectangle notation of mixed returns. Write $F=F_{XY}$ and $f=f_{XY}$. By §3 the sum of the all-marked and all-relatively-unmarked rectangle probabilities in the smaller table stays positive. By expanding the difference in that table as in [product phases §1](product-phases.md), it suffices to show
$$
                      \mathbb E f_{B'} f_A f_D=o(1)                \tag{4}
$$
in the ambient experiment. The three nonzero factors already place both free rows and columns in the subsquare, so the conversion factor is $\mu^3$. The cubic terms with both matched cells are negligible by the smaller cut.

Use the notation of product phases §§2–3 with $h,k$ formed from the padded signs and
$$
                          \mathcal M=\mathcal L_{2F/\mu}.
$$
The two fields have pointwise modulus at most one. The reduction of $\mathcal L_f$ to a bounded number of fixed-radius balls of character lists uses only this bound and $|f|\le1$. Centres with unboundedly many non-full positions still have vanishing projected mass. To recall the reason, the original pointwise bound controls the squared mass on the set avoiding the forbidden letters at all but the boundedly many mismatches by a binomial lower-tail probability tending to zero. A bounded number of non-full positions can instead be absorbed in the radius, making the centre full. Centres with boundedly many nontrivial positions then give vanishing norm by the cut of $f$ and the constant-size slice estimate of product phases (4).

Take a remaining centre $q$ with support tending to infinity and a summand with mismatch set $I$ of size at most $r$. Fix letters $u_I,y_I$ and write $d_X,d_Y$ for the fractions of the remaining row and column spaces admitted by $X_0,Y_0$ on these slices. Their respective averages over $u_I,y_I$ both equal $\mu$. The scalar kernel on the remaining letters before division by $\mu$ is
$$
                         q_0\,1_{X_0}1_{Y_0}+q_0 f                \tag{5}
$$
in section notation, with the unused-coordinate phase $q_0$. A fixed unitary at the exceptional positions does not affect its norm. The first term has norm $o(1)$ by the phase separation of product phases (2), even after multiplication by the two masks. The second has norm at most $\sqrt{d_Xd_Y}$.

For any fixed $\eta>0$ the latter bound improves to $(1-\kappa)\sqrt{d_Xd_Y}$ whenever $d_X,d_Y\ge\eta$, with some $\kappa>0$ along the sequence. Otherwise normalize on these two restricted sets. The sign times $q_0$ has modulus one on their entire Cartesian product. Near equality of operator and Hilbert–Schmidt norms gives approximation there in $L^2$ by a product of row and column phases, by singular truncation and rounding. The sign approximant therefore has equal diagonal products on every matched rectangle in that support by product phases (3). But fix the exceptional coordinates of the rectangle at $u_I=x_I,y_I=v_I$. This costs at most $b^{3r}$ in the flip error. The marked density in the remaining table on this slice is $d_Xd_Y/2+o(1)$ by the cut and constant cost of fixing these letters. By Jensen at the pivot, both matched cells are marked with probability at least $(d_Xd_Y/2)^2-o(1)$. Their crosses are automatically in the support by closure, and the four approximations are accurate except on vanishing probability by uniform ambient slice marginals. The sign product must be negative on almost all these activations, contradicting multiplicative parity. This reasoning requires no rectangular structure of the pivot support within the slice.

The norm of the entire summand is bounded by the norm of the scalar matrix of these slice bounds on $u_I,y_I$, divided by $\mu$, by testing with the norms of the two vector sections. Its squared Hilbert–Schmidt norm is at most
$$
  1-(2\kappa-\kappa^2)
     \frac{\mathbb E[d_Xd_Y 1_{\{d_X,d_Y\ge\eta\}}]}{\mu^2}+o(1)
   \ \le\ 1-(2\kappa-\kappa^2)(1-\eta/\mu)^2+o(1)
$$
when $\eta<\mu_0$. Use independence of the two slice letters. Take $\eta=\mu_0/2$. This gives $\|\mathcal M\|\le1-\kappa'$ on the whole indicated ball, for some $\kappa'>0$ independent of the number of summands. The use of a relative bound before summing avoids an error larger than the spectral gain.

## 6. The two transfers

For the structured vector tests of [product phases §5](product-phases.md) we again have
$$
   \langle H,h\rangle=-\langle\mathcal M H,k\rangle+o(1),
   \qquad
   \langle K,k\rangle=-\langle\mathcal M^* K,h\rangle+o(1).       \tag{6}
$$
In the first pairing insert $4F_{B'}F_C/\mu$ at $D$ using (2) in this convention. Flip $f_D$ to $-f_A$. In the bracket after gauging, fix $y$ and replace $2F_C$ by $1_{X_0}(x)1_{Z_0}(s)$ using (3) on the $XZ$ sign with degree variable $s$. In detail, the scalar weight at fixed $y$ is a bounded function of $s$ through $u=P_s^{-1}y$, and the remaining unit field has degree at most $r$ after this letterwise substitution, exactly as in product phases (7). The two new masks are redundant since $f_A$ requires $x\in X_0$ and $F_{B'}$ requires $s\in Z_0$. This gives precisely the first expression on the right. For the other direction start at $A$, then fix $u$ and remove $2F_C$ on $YZ$ using degree in $s$. The replacement is $1_{Y_0}(v)1_{Z_0}(s)$, redundant by $f_D$ and $F_{B'}$.

Apply the simultaneous scalar truncation of product phases §6 with scalar bound $2/\mu_0$ instead of two. At fixed truncation height all constants remain uniform at fixed $b,r,\mu_0$. In particular the operator error on the full ball is at most $b^{2r}$ times the height. Hence (6) applies after either operator or adjoint to an arbitrary unit field on the corresponding side. Alternating (6) a fixed number $m$ of times bounds the contribution to (4) from this ball by $(1-\kappa')^m+o(1)$. Let $m$ increase, then remove the finite reductions as in product phases §6. This proves case 1.

## 7. Nine functions on a subsquare

Let $B_0$ be a relative-order-$\mu$ subsquare of a product of bounded tables satisfying (P). The first assertion of [mixed returns](mixed-returns.md) holds on this subsquare in its own normalization, uniformly for $\mu\ge\mu_0$. No assertion that the subsquare itself satisfies (P) is needed.

Indeed pad all nine bits by zero. Begin the external labels of mixed returns §4 with the three indicators of the subsquare vertex sets. If both matched cells are marked then all four slot cells are in the subsquare. Consequently each ambient error is exactly $\mu^3$ times its relative error. Apply mixed returns §§2–7 in the ambient product. Its single-cell implication (10) uses only small errors and no lower density hypothesis. On the cell event $A\in X_0\times Y_0$, measurable on the initial labels, the finite sign bound gives
$$
          \sum_i(2p_i-1)\le-\max_i |2p_i-1|.
$$
An average **relative** density at least $1/2-o(1)$ makes every limiting $p_i=1/2$ almost surely on that event. Passing to a subsequence so $\mu$ converges causes no loss.

For the complementary errors use the bits $1_{X_0}1_{Y_0}-F_i$, not the unrestricted complements. In the smaller experiment the difference of the errors is the linear matched expression times the equality event. In ambient units multiply by $1_{\{A,D\in B_0\}}$. This is a product of cross tests. It places all four cells in the smaller table by closure, and the same linear replacement works as in mixed returns §8. Thus the relative complementary errors vanish. Apply §3 here with the ten slots and the nine-bit pattern palette. This contradicts the plane obstruction, proving the relative claim.

## 8. Splitting off unbounded binary factors

Here is a restriction on subsquares of the binary projective table on the nonzero vectors of $\mathbb F_2^d$, with $B(x,x)=x$ and $B(x,y)=x+y$ otherwise. Suppose the row, column and symbol sets of a subsquare are $A,C,D$.

* If $r\in A\cap C$ then $D=B(r,C)=B(A,r)$, so $A=C$ by commutativity and injectivity. Idempotence gives $D=A$. Adjoining zero yields a vector subspace.
* If $A\cap C$ is empty then $D=A+C$ and all three sets have equal size. Thus every translate $a+C$ for $a\in A$ is $D$. The translation stabilizer of $C$ contains $A-a_0$ for fixed $a_0\in A$, so has size at least $|A|$ and at most $|C|$. The three sets are cosets of that subspace and the subsquare is an isotope of its additive table.

Coordinate projections of a subsquare in a product give such subsquares by the normalization to loops in §2. Reduce each unbounded-type projection to its own table. This preserves or increases the relative order of the given subsquare in the resulting product. The second case above can be written as a product of order-two factors. Keep the originally bounded Latin factors in their **full** form so that (P) is available.

A binary projective factor has no nontrivial proper Latin quotient into equal fibres. Indeed a fibre has odd size dividing the order, and any row fibre and column fibre form a subsquare with the corresponding output fibre. If the fibre size is greater than one the disjoint case is impossible by its power-of-two size. The intersecting case makes every row fibre equal to every column fibre, so there is only one class. This argument also applies after separate axis relabellings.

Consequently any still present projective factor of order greater than $1/\mu_0$ splits off in full. Apply (1) with that factor on one side and the projection to all the other coordinates on the other side. The quotient has order at most $1/\mu_0$ by the relative order, so it must be trivial. Iterate, keeping the relative lower bound. The original subsquare is thus isomorphic to a product of full binary projective factors and a subsquare of relative order at least $\mu_0$ in a product of bounded factors satisfying (P). The new bound can be taken to be $\max(b,\lceil1/\mu_0\rceil)$ since small projective factors are Steiner tables.

Apply the simultaneous ternary comparison to the full binary factors, keeping the smaller bounded-side subsquare as the outside experiment. The contrary sequence would give the forbidden nine functions of §7. This proves case 2.

## 9. A consequence for ternary colour sections

Let $B$ be as in §1. Suppose the three vertex sets have labellings $\ell_X,\ell_Y,\ell_Z$ by $\mathbb F_3$ satisfying
$$
                    \ell_X(x)+\ell_Y(y)+\ell_Z(B(x,y))=0
$$
on the entire table, with a nonconstant labelling. The three labellings are uniform by normalizing the base constants and using the image-subgroup argument of mixed returns §2. For every choice of three different label values the corresponding fibres form a Latin subsquare of relative order $1/3$. Thus a subcubic four-cell count rules out a selected density of $1/2-o(1)$ in **any one** such section. This also applies if $o(N)$ vertices have been relabelled, by deleting their incident cells. A one-factor section of the quotient need not exist.

More generally the same conclusion holds for any fixed bounded quotient and compatible triple of classes, with the constants depending on the order bound. The result is a relative near-half theorem. It does not imply the corresponding conclusion on arbitrary dense masks, or solve the unrestricted strict half-gap question.

## 10. Checks and subsequent extension

[DATA] [Checker](code/check_codex_large_subtables.py), seed 24917. The subloop walk estimate passed 2,250 steps on a product of two nonassociative loops. Complete enumeration of subsquares in binary projective tables of orders 3, 7 and 15 gave 85 intersecting and 1,140 disjoint cases, including singleton subsquares. For a character sum across several cyclic factors the script tests all six orientations, giving 708,588 ambient rectangles, 2,916 conditional loads and 180 slice mass tests. It checks the supports and denominators of the two removals, not the asymptotic cancellations.

[Update] [Histogram compression](histogram-compression.md) removes (P) in §1 case 2 and gives a different argument for case 1. It still uses §§2–3 and §8 here. The proof in §§4–6 is independent of the four-slot histogram comparison.
