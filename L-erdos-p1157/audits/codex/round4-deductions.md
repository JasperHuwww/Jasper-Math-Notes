# Round 4 follow-up. Audit of the literature deductions

Independent mathematical review of the hand derivations in [Tracks 1–5](../../literature/round4/HANDOVER.md). [Track 4 and the three ProofMesh lemmas](round4-tools-review.md) have a separate report. The findings below concern the local deductions, not a proof review of every paper in the bibliography. The cited external theorems remain external inputs.

## 1. [Group squares](../../literature/round4/track1-group-squares.md)

### Coordinate dictionary and scope

With $v=yg^{-1}$ the square is exactly $\{x,xg\}\times\{v,vg\}$. The map preserves uniform independent variables because for each fixed $g$ it is a translation in the second coordinate. Invert both new coordinates and set $h=g^{-1}$. Omitting the doubly shifted corner leaves $(u,w),(hu,w),(u,hw)$. Inverting the second coordinate alone in the original convention gives the mixed square with step $g$. Omitting either singly shifted position in the right square gives a consecutive two-step corner. The distinction between the two kinds of triples is substantive in noncommutative groups. The four-cell bound implies [Green 18](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=11) on the same finite family. This does not cover all compact groups in [Austin, Question 2](https://arxiv.org/pdf/1503.08746#page=4). The coset and commutator results are not a general solution. The stability hypothesis in [Martin-Pizarro–Palacín–Wolf](https://arxiv.org/abs/2210.14039) must also be retained.

The Solymosi change $(x,y)\mapsto(y,x^{-1})$ is valid since $y(g^{-1}x^{-1})=(yg^{-1})x^{-1}$. A correction is needed to the claim about three symbols. For $g\ne1$, the symbols are $yx^{-1},yg^{-1}x^{-1},yg^{-2}x^{-1}$. They number **two** if $g^2=1$ and three otherwise. The identity gives a single cell. The upper span of seven and the cubic consequence for growing orders survive.

### Step distributions and extensions

The [separate small-subgroup argument](round4-small-subgroups.md) gives a family in which every abelian subgroup is small but the criterion below actually succeeds.

If every abelian subgroup has size at most $H$, a product of $d$ such subgroups can cover $G$ only when $H^d\ge |G|$. This elementary bound and the obstruction to one large subgroup are sound conditional on the cited small-subgroup examples.

**The whole-support claim in Track 1 §3 is false.** For a random subgroup followed by a uniform element,
$$
 p(g)=E_H[1_{g\in H}/|H|].
$$
The lower bound $1/\max |H|$ holds at the identity. At other points it is multiplied by an inclusion probability, which can be arbitrarily small. For a group of exponent a fixed prime $p$, choose a uniformly random subgroup of order $p$. Each nonidentity element belongs to exactly one. The step law gives mass $1/p$ at the identity and $(p-1)/(p(|G|-1))$ everywhere else. This particular mixture fails uniform integrability at the identity. The maximum abelian subgroup size alone does not establish failure of [abelian steps (3)](../../abelian-steps.md) for all mixtures. The separate product-family obstruction there uses the fraction of identity coordinates and is unaffected.

The noncentral conditioning argument stops at a transversal law, as stated. For a central extension with section and cocycle $\beta$, the two fibre steps in right-square coordinates are $h+\beta(a,v)$ and $h+\beta(b,v)$. A common fibre set requiring $\lambda(z_2-z_1)=0$ forces both increments to lie in the kernel of $\lambda$. A fixed difference $d$ with $\lambda(d)\ne0$ excludes every such square. Density $1/p$ uses a surjective functional onto $\mathbb F_p$, available for a nonzero offset in an elementary abelian fibre. It is not automatic for every offset in a general centre. This is a fixed-offset obstruction only.

## 2. [Induced matchings and thin tables](../../literature/round4/track2-induced-matchings-thin-tables.md)

### What the matching obstruction proves

For a partition of the edges of a bipartite graph into matchings $M_i$, add the class vertices and join each to its two endpoint sets. The count of non-generating triangles is exactly $\sum_i(e(A_i,B_i)-|M_i|)$. Conversely take the union of a specified edge-disjoint family of tripartite triangles. Arbitrary unused edges in a host may create extra triangles and must be removed before claiming equality. The size and density requirements are additional in the reverse direction.

For fixed $\kappa>0$ use [Alon–Moitra–Sudakov, Theorem 2.6](https://arxiv.org/pdf/1111.0253#page=6) with exponent slack, for instance at most $N^{1+\kappa}$ classes. The bipartite double cover of a matching is still an induced matching on two copies of the vertex set. Discard classes smaller than $N^{1-2\kappa}$, losing at most $N^{2-\kappa}$ edges. This gives density $1-o(1)$ and zero extra triangles on an unbounded sequence at $L=N^\kappa$. No assertion for every integer order is necessary. A double cover here includes both orientations of each edge.

One can also make the upper obstruction scale explicit using the proof of that paper rather than the nonuniform $o(1)$ in the theorem statement. In their construction take an even dimension $r\to\infty$ and $C=\lfloor r^{1/5}\rfloor$, $N=C^r$. Claim 2.1 gives missing fraction at most $2\exp(-r/(2C^4))$ up to the diagonal. Lemmas 2.2, 2.4 and 2.5 give at most $O(N\,10.5^{2r})$ induced matchings. The degree-to-colouring step has an absolute constant by greedily colouring the square of the line graph. Taking $L=12^r=N^{O(1/\log\log N)}$ and deleting classes smaller than $N/L^2$ loses $o(N^2)$ edges. Thus zero extra count is possible already on this subpower sequence.

This **does not** exclude improvement over $2^{c\log^* n}$ at intermediate scales. Neither this obstruction nor the cited graph-removal lower examples prove that the optimal tower height must be logarithmic in $L$. They do rule out a uniform polynomial-in-$L$ lower bound on the abstract extra count. The ordered matching comparison does not give a new lower bound on extra edges.

### Both removal calls

Using [Fox, Theorem 1](https://arxiv.org/pdf/1006.1300#page=3) in [box tip transfer §§2,4,7](../../ramsey/box-tip-transfer.md) yields a tower upper bound for the reciprocal of the first retained fraction $a$ with height $O(1+\log(C_0/\delta))$. Polynomial losses can be absorbed at that scale. In the second call, put $\rho=(a/2)^4$, $\eta=\rho a/(4C_0L^2)$ and $\gamma=\rho/(2C_0)$. There are at least a constant times $\gamma n^3$ anchors with at least a constant times $\gamma n^2$ positions before splitting, as long as the nondiagonal loss is negligible. The split costs a factor 16. A largest batch among $O(1/\eta)$ batches therefore has $\gg\gamma\eta n^2$ edges. With a variable good fraction the guaranteed deletion parameter is on the scale of $a^9/(C_0^2 L^2)$, not just $\eta$. This correction preserves the coarse second height $O(1+\log L+\log(C_0/a))$.

The two nested tower losses describe one sufficient regime. They do not prove a necessary threshold. At fixed $C_0$ it suffices, with small enough constants and lower order losses absorbed, to have $\log L\le c\log^* n$ and $\log(1/\delta)\le c'\log^*(\log^*n)$. The underlying subtraction of $O(n^3)$ degeneracies and polynomial factors in the good fractions are then negligible at the claimed $n^{4-o(1)}$ scale. No quantitative transfer through the later qualitative hypergraph-removal call follows.

### A direct bound for the requested five-cycle pattern

[Gishboliner–Shapira–Wigderson, Theorem 1.3](https://arxiv.org/pdf/2301.07693#page=3) counts uncoloured cycles. The statement alone does not select which part occurs once in a tripartite cycle. A direct argument supplies the desired pattern, with two extra chords.

Suppose $G\subseteq A\times B$ has parts of size $n$, $e=dn^2>0$ edges and a partition into $M$ matchings. For a central edge $uv$ and index $i$ let
$$
 k_{uv,i}=|\{xy\in M_i:xv,uy\in G\}|.
$$
Allow repetitions first. Then $\sum_{uv,i} k_{uv,i}$ is the ordered rectangle homomorphism count, at least $d^4 n^4$ by two Cauchy inequalities. Another application gives
$$
 \sum_{uv,i} k_{uv,i}^2\ \ge\ \frac{d^8 n^8}{eM}
   =\frac{d^7n^6}{M}.
$$
Choose ordered edges $xy,x'y'$ counted by the same $k_{uv,i}$. Equal choices cost at most $e^2$. If either chosen edge meets $uv$, at most two edges of its matching can do so. Summing over the other choice gives a cost at most $4e^2$ over both slots. Each remaining choice gives the simple cycle $i,x,v,u,y',i$. Its five roles recover the whole record, since $i,x$ determine $y$ and $i,y'$ determine $x'$. The two further edges $uy,x'v$ also exist. Thus the number of cycles in these specified roles is at least
$$
 \boxed{d^7 n^6/M-5d^2n^4}.
$$
On the whole graph at fixed density and $M=O(L^2 n)$ this yields $\gg n^5/L^2$ for $L=o(\sqrt n)$. The same proof on a batch of at most $n$ matchings substitutes its own density. It does **not** give $xy'\in G$. Induced examples show that this last inference is impossible in general, even with both extra edges. A Latin-specific use of the path remains open.

### Star edge colouring

Use $Y,Z$ as the bipartite parts and $X$ as the colours. A repeated $Z$ with both crosses occupied gives the alternating four-edge walk $z_2,y,z,y',z_1$. Properness forces either five distinct vertices or the alternating four-cycle. Conversely the two middle edges and the alternating end edges give the matched pair and its crosses. Interchange $Y,Z$ for the other centre. Consequently $Q_Y^\circ=Q_Z^\circ=0$ is precisely star edge colouring. The circles matter because repeated cells would otherwise contribute. The third condition $Q_X^\circ=0$ forbids a four-cycle with an equal opposite pair, even when the remaining colours differ. A direct enumeration of 915 proper colourings of $2$ by $1,2,3$ partial boards with at most three colours verified the first equivalence.

For an integer regular degree $w>0$, $3w^2\le(2a+1)w$ is equivalent to $a\ge\lfloor3w/2\rfloor$. This explains the numerical match to the [tree bound](https://arxiv.org/abs/1307.1242), without identifying a tree construction with the sharp fractional or three-orientation result.

A linear-colour star colouring of $K_N$ restricts to a balanced complete bipartite subgraph on two halves. Pad all three parts to the same order comparable to $N$. The resulting table has constant density and both large-part counts zero. Thus density $o(1)$ under just those two exclusions would give a negative answer to [Dvořák–Mohar–Šámal, Question 1](https://arxiv.org/pdf/1011.3376#page=14). The same restriction and padding using their near-linear upper bound yields densities $2^{-O(\sqrt{\log n})}$ along a sequence. It excludes a power saving from those two constraints alone. This deduction needs no assumption about the third orientation and does not settle the question.

## 3. [Spectral transfer](../../literature/round4/track3-spectral-transfer.md)

### Flattening and scope of the norm comparison

Use probability $L^2$. For the matrix of $D(x,j,t,y)$ with row $x$ and combined column $(j,t,y)$, normalized multiplication by its adjoint integrates first in $y$, then in $(j,t)$. This is precisely $A_i=E_{j,t}M_{ijt}M_{ijt}^*$. Hence its squared singular values are the eigenvalues of $A_i$, and its squared Hilbert–Schmidt norm is $E D^2$. The centered operator bound in [diffuse blocks §6](../../diffuse-blocks.md) is a **stronger** requirement than an ordinary tail after a bounded number of eigenvectors. It fixes the retained space to constants and requires a vanishing residual operator norm. A fixed nonconstant rank-one projection already distinguishes these matrix conditions.

For a permutation the singular values are all one. Any rank smaller than $r$ leaves operator error at least one by taking a vector in the kernel of the approximation. A partition into all singletons is exact, so the phrase about no complexity should be restricted to rank less than $r$. A full Latin table flattened along one part has disjoint normalized rows of unit norm, giving the same obstruction. A direct use of [Pascadi](https://arxiv.org/abs/2305.08567) on either object loses uniform boundedness. This does not exclude using a different object or representation.

For fixed finite $q\ge2$,
$$
 E_i\lambda_{k+1}(A_i)\le
 \big(E_i\|F_i\|_{S^q}^q/(k+1)\big)^{2/q}
$$
by eigenvalue ordering and concavity. The displayed Jensen argument in Track 3 does **not** extend to $q<2$. A fraction $p$ of scalar identity operators and the rest zero gives $p>p^{2/q}$ at $k=0$. For $q<2$ contractions instead give $\lambda\le\lambda^{q/2}$ and a linear bound by $E_i\|F_i\|_{S^q}^q/(k+1)$. The Hilbert–Schmidt estimate cannot be inferred uniformly from the operator norm.

### P1. Cyclic obstruction

For odd prime $p$, the four supplied phases add to $4s(i+j)-4s^2+4s^2-4sj-4si=0$. Factoring the first kernel $e((i+j)^2)$ into two diagonal unitary phases and $e(2ij)$ shows operator norm $p^{-1/2}$ by orthogonality. Its real and imaginary parts have the same upper bound by the triangle inequality. Expanding the complex product gives a real choice among the 16 terms with absolute correlation at least $1/16$ for every $p$. This contradicts the sequential cut condition with real tests.

For the specified common matching kernel, the difference of the two row coordinates is negated on their images. Under the uniform law, sets with difference in $I,-I$ have mass $a=|I|/p$ each and joint mass $a$. Taking $a$ tending to any fixed number strictly between zero and $\min(1,1/C)$ violates the claimed domination. At odd $p$ the balanced indicator choice gives $a-a^2=(1-p^{-2})/4$ rather than exactly $1/4$. The obstruction concerns this kernel and this representation. It does not exclude a different deterministic route. The cyclic table satisfies the square conclusion by the abelian part of the [independent product review](round4-groups.md). Failure of this test alone is not an inverse theorem.

### P2 and P3. Actual matchings and sparse lists

For actual matchings the row Gram is diagonal, with entries in $[0,1]$ averaging to the local density. At density at least $\kappa$ at least $\kappa r/2$ entries exceed or equal $\kappa/2$. Global positive density gives a positive proportion of such rows after reducing $\kappa$. This proves P2 for $r\to\infty$ when the reference is the actual matching. Compression to bounded row partitions only solves the tail requirement. Empirical comparison remains.

For binary lists of length $h$ on a full row, let $R=2^d$ and let $Z_e(\chi)$ be the mean of the character on the list at edge $e$. Parseval gives $\sum_{\chi\ne1}|Z_e(\chi)|^2\ge R/h-1$. Thus for $q\ge2$ and $h\le R$,
$$
 \sum_{\chi\ne1}\lambda_\chi^{q/2}
 \ge (R-1)^{1-q/2}(R/h-1)^{q/2}.
$$
For $h=2^{o(d)}$ and $d\to\infty$ this diverges for every fixed finite $q\ge2$, hence also for the smaller exponents. For arbitrary $h$ the asymptotic replacement of $R/h-1$ by $R/h$ would be false. The estimate persists on rows of density bounded below, with the corresponding density factor.

**Correction to the plane comparison.** Let $p_L$ be the incident frequency of a line, normalized by the whole row length. Each line fixes $q_0-1$ nonconstant characters in the plane over $\mathbb F_{q_0}$. Thus the centered fourth Schatten power is exactly $(q_0-1)\sum_L p_L^2$. It stays bounded for balanced use of order $q_0$ lines. In the actual construction $h=\min(q_0+1,m)$. On a full row with $q_0=m^2$ the fourth power is $(q_0-1)/m$, which diverges although the centered maximum is $1/m$. The bounded fourth-norm claim needs the balanced range.

### P4. A common deletion and its limit

On finite probability spaces restrict to the supports. Apply the bilinear factorization in [Pisier's survey](https://webusers.imj-prg.fr/~gilles.pisier/grothendieck.pdf) separately to each of $N$ tests of $\infty\to1$ norm at most $\varepsilon$. Outside the sets where the averaged factor measures have density above $\Lambda$, every individual measure has density at most $N\Lambda$. The total deletion is at most $2/\Lambda$ and every remaining operator has norm at most $K_G\varepsilon N\Lambda$. The proposed choice $\Lambda=(\varepsilon N)^{-1/2}$ works when $\varepsilon N\to0$. Zero error is immediate. The proof uses the bilinear factorization, not solely the scalar discrepancy statement.

The order of the family-size condition is sharp for an unrestricted family. On $N$ uniform atoms take all $N$ coordinate projections. Each has $\infty\to1$ norm $1/N$ and operator norm one. A common two-sided deletion reducing all norms below one must remove each atom on at least one side. The total cost is at least one. This shows why an extra input can be necessary. It does not show the specific domination assumption of common pruning is necessary in every structured family.

### P5 and P6. An exact dimension condition for the list test

**Strengthening of P5.** Suppose a base of order $m$ has density at least $\rho>0$. Each occupied cell carries a probability law supported on at most $h$ binary shifts in $\mathbb F_2^d$, $d\to\infty$. Use the centered one-part Gram test of diffuse blocks (4) in the shift model. For any one of the three parts, vanishing of this test forces
$$
 h\to\infty,\qquad d=o(mh).
$$
This is necessary for that criterion, not for the underlying box count.

Indeed, at a vertex of degree $D_i$ choose any $k$ incident lists. Their within-list differences span a space of dimension at most $k(h-1)$. If $k(h-1)<d$, a nonzero linear functional kills all differences. Its character is constant, possibly with different signs, on each chosen list. Hence its squared multiplier on each of them is one. The local centered operator norm is at least $k/m$. For $h\ge2$ we may take
$$
 k=\min\{D_i,\lfloor(d-1)/(h-1)\rfloor\}.
$$
For $h=1$ use $D_i$ directly. A positive proportion of vertices have $D_i\ge\rho m/2$. If $d/(mh)$ is bounded below along a subsequence the average centered norm is bounded below as well. This proves the dimension condition. Independently, averaging the Parseval lower bound over nonconstant characters and vertices gives a lower bound $\rho(R/h-1)/(R-1)$ when $h\le R$. This forces $h\to\infty$. The argument uses relative degrees, not merely nonzero degrees on sparse vertices.

Conversely, for existence of lists for the **Gram test alone**, independent uniform list entries give $E\exp(h|Z_e(\chi)|^2/4)\le3$ by the sign tail. Thus the probability any of the at most $3m(2^d-1)$ tests exceeds $\delta$ is at most $3m\,2^d 3^m\exp(-mh\delta/4)$. If $h\to\infty$ and $d=o(mh)$ one can choose $\delta\downarrow0$ making this vanish. This recovers the stated sufficient construction. The separate random-lift comparison retains $\log R=o(m^2)$. No claim is made for arbitrary prescribed lists.

For a common $\varepsilon$-biased list every nontrivial squared multiplier is at most $\varepsilon^2$, proving P6 for the means. This is a deterministic choice of laws, with random draws still needed. The numerical size estimates in the small-bias literature are external, e.g. [Ta-Shma](https://eccc.weizmann.ac.il/report/2017/041/). A lower bound proportional to $d/(\varepsilon^2\log(1/\varepsilon))$ needs a parameter range or a saturation term. The full list of size $2^d$ is perfectly unbiased at every tolerance. Even elementarily a common list with bias less than one needs $h\ge d+1$ by the difference-span argument. This already rules out a common list of size $o(d)$ on a dense base.

## 4. [Probability and source deductions](../../literature/round4/track5-probability-sources.md)

### Exact overlaps, retention and declumping

For a $k$-uniform family of targets on the **blocks** at full retention, put $M=|\mathcal F|$, $c$ the number of colours, and $D_j$ an upper bound on completions of any prescribed $j$ blocks. Write $K_j$ for ordered distinct pairs sharing exactly $j$ blocks. Then
$$
 |K_j|\le M\binom{k}{j}D_j .
$$
When $M/c^{k-1}=O(1)$ the condition $D_j/c^{k-j}=o(1)$ is **sufficient**, not equivalent, for $|K_j|=o(c^{2k-j-1})$. A few high-degree subsets may be harmless. This is the direction required in [Xie–Bhattacharya, Theorem 2.2](https://arxiv.org/pdf/2412.00610#page=11). The theorem assumes the normalized count has a limit. For bounded means take convergent subsequences, treating a vanishing mean by Markov. On integer-valued counts, convergence to a probability law gives total variation convergence by finite truncation. For $w=1$ one shared block costs no covariance by conditioning on its colour. At $w<1$ the shared retention test changes this calculation.

For the general controlled family in [random palette](../../ramsey/steiner-random-palette.md) the same completion inequalities suffice at full retention. In §7 when $c/n\to\infty$, the three relevant ratios for all five are $O(n^2/c^3+n^2/c^2+n/c)=o(1)$. In §8 for six covered blocks the corresponding sum is $O(n^2/c^4+n/c^3+n/c^2+1/c)=o(1)$ for $c\gtrsim n^{3/5}$. In both cases a bounded normalized mean is a separate premise.

At five with $Q/c^3\asymp1$ and $c=o(n)$, each core gives $d_F(d_F-1)$ ordered pairs overlapping in exactly four blocks, and distinct cores give disjoint such pairs. Since $d_F\asymp n$, their count divided by $c^5$ diverges. In fact the raw mean already diverges like at least a constant times $n/c$. At six a core contributes $b_F^2-O_s(b_F)$ pairs sharing just the core because its attachment graph has bounded maximum degree. This gives a **lower bound** on the total exact-overlap count. It does not identify every overlap or imply that condition (ii) fails for every palette. In particular at the full-retention bounded-mean scale the preceding six-block bounds apply.

Conditioning on retention replaces the family by a random induced family. A fixed Poisson limit via a conditional theorem needs control of the conditional means **and** the conditional error terms. A bounded palette at the exceptional scale cannot meet the diverging-colour hypothesis of the cited result. A compound Poisson law for raw attachments would require an additional limit theorem for the clusters. It does not follow just from Poisson convergence of the number of successful cores.

### The rough dependency-neighbourhood claim can be repaired

Track 5 infers a quadratic neighbourhood lower bound from upper bounds on degrees. That inference alone is invalid. Under the stronger full-design hypotheses of [six-block ledger §§3,5](../../ramsey/six-block-ledger.md) and $|\mathcal Q|\asymp n^2$, the following supplies the missing argument for the natural block-support dependency graph.

Fix a core $F$ and $p$ in its support. Pick an old block $E$ through $p$ and a second point $p'\in E$. For all but $O_s(1)$ outside points $z$, the blocks through $p,z$ and $p',z$ form an allowed attachment. Failures require one of these blocks to contain another old point. There are boundedly many such blocks by pair uniqueness, each of bounded size. Taking the union over $p$ and including the old support gives a bounded forbidden set $B_F$. Thus for $p\in\operatorname{supp}F$ and $z\notin B_F$ the block $pz$ occurs in a possible attachment at $F$.

Each fixed pair of points lies in the support of $O_s(n)$ cores. If one block contains both, use the unique block and its $O_s(n)$ core completions. Otherwise choose a block through the first point and its meeting point with a block through the second. There are $O_s(n)$ choices and each two-block angle has boundedly many completions. Consequently for fixed $F$ only $O_s(n)$ cores $G$ have support contained in $B_F$. Excluding these ordered exceptions and their reversals costs $O_s(n|\mathcal Q|)$ pairs. For every other pair choose $p\in\operatorname{supp}F\setminus B_G$, $q\in\operatorname{supp}G\setminus B_F$. The block $pq$ occurs among the possible attachments at both. Thus almost every ordered core pair is adjacent in the natural dependency graph. When the individual success probabilities are uniformly $\asymp n^{-2}$, its $b_1$ term is indeed $\Theta(1)$. This establishes an aggregate statement, not an individual lower bound for each core. It does not preclude more selective conditioning.

### Multiple roots and girth

For [random palette §5](../../ramsey/steiner-random-palette.md) the fixed-root extension of [Spencer's argument](https://cs.nyu.edu/cs/faculty/spencer/papers/asympacking.pdf) passes a direct check. The $j$ prescribed edges form a matching, so there are $aj$ distinct roots. At bounded exploration size $B$, removing the prescribed edges and all previously touched incidences leaves $D-O_B(D/n+1)$ independent unexposed choices per processed vertex. Pair codegrees bound the probability of hitting a second old vertex by $O_{B,L}(1/n+1/D)$. Simultaneous new children colliding cost $O_L(1/n)$ per processed vertex. At fixed depth the expected explored size is bounded by the finite path sum, allowing $B\to\infty$ after the host limit. A dependency beyond depth $h$ needs a decreasing prefix of ordinary clocks, of expected count at most $aj(aL)^h/h!$. The fixed tree limits therefore give independent root tests, uniformly in the chosen matching. The root survival function solves $x'=-x^a$, $x(0)=1$. Integration over the prescribed clocks yields $D^{-j}((1-x(L))^j+o_L(1))$. A slow diagonal in $L$ works for finitely many $j$. It gives no rate for an arbitrarily chosen growing cutoff or a full design.

For [Kwan–Sah–Sawhney–Simkin, Definition 1.2](https://arxiv.org/pdf/2201.04554#page=2), girth greater than $e+2$ excludes all $2\le e'\le e$ sets on at most $e'+2$ points. The dense tripartite consequence in [the earlier recursion audit](../round2/configuration-recursion.md) also holds. Independently assign vertices to three parts, keeping all crossing triples. The expected retained fraction is $2/9$, so one choice retains quadratic size. The forbidden configurations remain absent under deletion. Padding the parts to equal size preserves positive density. Thus a fixed rooted attachment of deficiency at most two cannot be forced in every dense partial Latin table. This alone gives no conclusion about attachments using extra identifications or additional host hypotheses.

## 5. Boundaries

The checks above cover the hand derivations and the indicated implications. They do not prove the absence of newer literature, verify the full local BGT proof chain, establish a spread theorem for all exact designs, certify every probability calculation in the two local drafts or supply the missing inverse theorem for general Latin hosts.
