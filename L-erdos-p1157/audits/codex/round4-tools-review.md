# Round 4 follow-up. ProofMesh statements, the Gram PR and tool interfaces

Independent local audit of the [tool report](../../literature/round4/track4-toolkit-extraction.md). See the [companion review](round4-deductions.md) for the other four literature tracks. The evidence varies by item. The three ProofMesh arguments below are independent mathematical proofs. Local Lean replay covers the named toolkit sources. For the other public projects I checked the indicated source interfaces without rebuilding their repositories. No claim, remote verification, posting or submission was made.

## 1. Three statements in L-ben-green-naive-corners

A read-only lemma lookup with proof snippets returned three non-root results in an active task. The abelian and tree snippets end mid-proof. The commutator snippet gives the outer proof but calls unavailable helpers. None of the following relies on those helpers, and none is a kernel replay of the remote task. The statements concern [Green 18](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=11). [Austin, Question 2](https://arxiv.org/pdf/1503.08746#page=4) is formulated for compact groups. A proof for finite groups by itself answers only that restriction.

### pm299_tree_gap

Let $I=1_A$, $r(x)=E_y I(x,y)$, $c(y)=E_x I(x,y)$, $\rho=E I\ge\alpha>0$, $R(x,z)=I(x,z)-r(x)$. Write $B=E_{x,y}I(x,y)r(x)c(y)$. Under the uniform law on occupied pairs, $E_A[1/r]\le1/\rho$ and $E_A[1/c]\le1/\rho$. Cauchy gives $E_A[(rc)^{-1/2}]\le1/\rho$, and Jensen gives $E_A[rc]\ge\rho^2$. No reciprocal is taken at a zero marginal. Hence $\alpha^3\le B\le1$ and $|I|,|R|\le1$.

Define $D=E_{x,y,u} I(x,y) I(u,y) R(x,ux^{-1}y)$. Expanding the residual restores $B+D$ as the corner density, since $u=gx$ is a bijection for fixed $x$. The identity step contributes exactly $|A|$ in raw units. This proves every conjunct, including the orientation of multiplication.

### pm299_commutator_bound

For arbitrary real $|I|,|R|\le1$, not necessarily centered, put $a_y=y^{-1}xw^{-1}y$ and $F_y(z)=R(w,za_y)$. Remove $I(u,y)$ by Cauchy in $(u,y)$, expand the square in $x,w$ and change $z=ux^{-1}y$. Then
$$
 D^2\le E_{x,w,y} I(x,y)I(w,y)\langle R(x,\cdot),F_y\rangle,\qquad
 D^4\le E_{x,w,y}\langle R(x,\cdot),F_y\rangle^2.
$$
Write the second integrand as an inner product of tensor squares. The tensor square of $R(x,\cdot)$ has norm at most one. Cauchy after averaging over $y$ gives
$$
 D^8\le E_{x,w}\|E_y F_y\otimes F_y\|^2
       =E_{x,w,y,Y}\langle F_y,F_Y\rangle^2 .
$$
Put $t=a_y$, $b=y^{-1}Y$. At fixed $w,y$ the map $(x,Y)\mapsto(t,b)$ preserves the uniform product law. Also $a_Y=b^{-1}tb$. Translating the inner variable in the last pairing gives
$$
 D^8\le E_{w,t,b}\left(E_z R(w,z)R(w,zt^{-1}b^{-1}tb)\right)^2 .
$$
This is the precise commutator in the statement. A finite check in $S_3$ verified all 1,296 substitutions and multiplicity six for each $(w,t,b)$. This estimate has no automatic small right side. In an abelian group the commutator is the identity even for a nonzero centered residual.

### pm299_abelian_cosets

For an abelian subgroup $H$ of order $h$, slice $A$ by pairs of right cosets $Hx_0,Hy_0$, writing the coordinates of the slice in additive notation on $H$. A fraction at least $\alpha/2$ of the coset pairs have density at least $\alpha/2$. For such a slice $S$ form a three-part graph on copies of $H$, including the three edges of $(p,q,p+q)$ for each $(p,q)\in S$. The generating triangles are edge-disjoint. Every graph triangle $(p,q,s)$ recovers exactly the memberships $(p,q),(s-q,q),(p,s-p)$, i.e. a corner of step $s-p-q$. Thus [triangle removal](https://arxiv.org/pdf/1006.1300#page=3) gives $\gg_\alpha h^3$ corners including the identity. Summation gives a common $d(\alpha)>0$ with $\sum_{g\in H}F(g)\ge d h |G|^2$, where $F(g)$ counts admissible starts. The Lean statement only asks for existence of $d$.

For arbitrary nonnegative weights define $c_g=\sum_{H\ni g}w_H$, $m=\sum_g c_g$, $r=\sum_g(c_g-1)_+$. Then
$$
 d m |G|^2\le\sum_g c_g F(g)
 \le\sum_g F(g)+r|G|^2
$$
by $0\le F(g)\le |G|^2$. Isolate the identity term as above. The result is useful at cubic scale only when $dm-r$ has a positive linear lower bound. One abelian subgroup or a collection with uncontrolled overlap does not give that conclusion.

**Decision.** All three statements pass the independent mathematical checks. A general proof would still need control of negative $D$ relative to $B$ or a suitable covering estimate. A large upper bound for $|D|$ does not show that $D$ is negative. None of these lemmas counts four cells.

## 2. PR 1007 and the half-mass question

The local source matches [PR head 6525b0e, SynchronizedGramWeightsKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/6525b0e2ac4b8c250ffd37d5accdb50e7a5de698/lean/GoldbachCircleToolkit/SynchronizedGramWeightsKit.lean). The finite results have the following scopes.

* QuadNonneg only tests the symmetric part of a real kernel. The cut and partition inequalities use this quadratic form. The domination step for $W^2$ uses symmetry and the diagonal bound separately. The triangle charge also needs nonnegative entries and an input on the restricted triangle sum.
* A common envelope $\mu$ with $\sum\mu\le1$ and $v_i(x)^2\le\mu(x)$ gives the two nonnegative coordinates $(\sqrt{\mu(x)}\pm v_i(x))/2$ and an extra constant coordinate $\sqrt{(1-\sum\mu)/2}$. The latter is necessary if the budget is slack. Products correspond to tensor products of nonnegative features. The rank-one mask $1_S1_S^\top$ can be multiplied in directly. A signed Gram by itself need not have nonnegative entries. The bounded-profile argument is for the **halved** factor.
* For a given finite representation the envelope test is exactly $\sum_x\max_i v_i(x)^2\le1$ for nonempty label set. Failure does not rule out a different representation or complete positivity. Orthogonal coordinate vectors already give a completely positive Gram despite failing this test in their obvious coordinates.
* The cycle matrix $I+(3/5)A(C_5)$ has least eigenvalue $1-3(1+\sqrt5)/10>0$, total mass 11 and mass 5 outside the cycle. This is different from the halved regular-pentagon example in [gram weights §2](../../ramsey/gram-weights.md). The latter has mean $1/2$ and directed edge mass $(1+\cos(2\pi/5))/5>1/4$. Both exclude the universal half claim for general PSD weights. The pentagon blow-up works at fixed positive mass.
* For the stronger vanishing-ratio example use the regular triangle-free family described by [Conlon, p. 1, citing Alon](https://www.its.caltech.edu/~dconlon/Triangle-free.pdf#page=1). Choose $\mu\ge1$ bounding the absolute nonprincipal spectrum with $\mu=O(\sqrt d)$. Then $W=I+A/\mu$ is PSD, entrywise in $[0,1]$, with off-edge mass fraction $\mu/(\mu+d)\to0$. No matching lower bound on the magnitude of the least eigenvalue is needed. The normalized total mass tends to zero, so this example alone would not exclude an additive $o(1)$ statement.
* Complete positivity is sufficient, not necessary, for a particular kernel to obey a half bound. A cut already has the half bound for every nonnegative quadratic form. The failure on some triangle-free relations shows the need for additional information in the general claim. It does not force any particular proof technique.

### Independent refinement. A finite bound with no removal step

Let $D$ be any symmetric zero-one relation on a finite probability space, with ordered triangle density $\tau=E D_{12}D_{13}D_{23}$. Let $W=\sum_a f_a\otimes f_a$ with $f_a\ge0$. Then
$$
 2E[W(1-D)]\ \ge\ EW-\tau^{1/3} E_x W(x,x).
$$
No uniform bound on the number of features is required. This gives the proposed asymptotic half bound for $\tau=o(1)$ and bounded diagonal, with an explicit error. It improves the conditional proof in Track 4 §2 by avoiding graph removal.

**Proof.** For one feature $f$ of mean $m>0$ change the vertex law by density $f/m$. Let $d$ be the new edge density and $T$ the new triangle density. For each adjacent pair the common-neighbour mass is at least the sum of its degrees minus one. Average over pairs and apply Jensen to get $T\ge 2d^2-d$. If $h=2d-1>0$, then $d=(1+h)/2\ge\sqrt h$, so $T\ge h^{3/2}$. Therefore
$$
 m^2(2d-1)_+ \le
 (E f_1f_2f_3 D_{12}D_{13}D_{23})^{2/3}
 \le \tau^{1/3} E f^2 .
$$
The last step is Cauchy on the original three independent vertices. Sum over features, omitting zero means. This proves the inequality, including loops if they are counted in $\tau$. An integer check covered 22,559 simple graph and nondecreasing feature-vector pairs with at most five vertices and entries in $\{0,1,2\}$.

For $D=1_{\{K\le t\}}$, $K\ge0$, this gives $E WK\ge (t/2)(EW-\tau^{1/3}E W(x,x))$. The input in [tensor packing §1](../../tensor-packing.md) for vanishing thresholds has no explicit rate in $t$. This argument does not reproduce the $2^{-40}$ constant in [gram weights §5](../../ramsey/gram-weights.md), nor the general PSD conclusion of switching.

## 3. Other toolkit results

The following scopes were checked against the [pinned repository](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/tree/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit). The original 16 non-PR files used in the main replay have the same Git blob hashes as the pinned tree.

| Kit | What the proof permits and what must still be supplied |
|---|---|
| SynchronizedGram, WeightedScoreCover | Product positivity by summing quadratic forms of coordinatewise products. The final count requires the bad mass and upper weights. The weighted score/list bounds do not manufacture a coherent family of host atoms. |
| WeightedIncidencePeeling | The removed **signed total** is at most the sum of the row thresholds, since successive removed sets are disjoint. With nonnegative weights, a stable subset cannot lose its first edge. This makes the survivor greatest. No analogous absolute-loss or uniqueness statement for signed weights follows. |
| TripleCompression | The bound is for a linear family with a uniform clipped singular-value budget. The witness and the minimizer are distinct existence assertions. Equal ranks of the witness do not say every minimizer has equal ranks. No fixed common basis is required for this abstract result. An averaged local tail alone does not supply the uniform budget. |
| TwoSidedSpectralCover | The rounding conclusion is $z|R|\le A/(1-r)$ and $z|C|\le B/(1-t)$, with residual at most $E_k/(rt)$ in a fixed basis. Track 4 omits $z$ and the separate column threshold in the informal summary. For $z=0$ there is no cardinality implication. |
| ConditionalMatrixTest | The quadratic estimate is uniform over unit probes, including a probe chosen after seeing the matrix. An operator-norm bound is also uniform over such probes by Cauchy. What fails is inferring dimension-free Hilbert–Schmidt control from the operator norm. Adaptive choice among a family of matrices requires a simultaneous event or a budget. |
| DirectedGramDeletion | The deleted pairs must be off-diagonal. The surviving directed sum is a real signed term. The row weights in the final pairing are nonnegative. Estimating the surviving term is a separate host question. |
| MatchingSampling, SignedCollision | A uniformly random affine map $x\mapsto ax+b$ with $a\ne0$ realizes the permutation two-point law since two distinct inputs and distinct outputs determine one map. The $q-1$ nonzero slopes give mutually orthogonal Latin squares. For one square and an indicator of one symbol class, the scaled estimator equals $n^2$ with probability $1/n$ and zero otherwise. The variance $n^2(n-1)$ exceeds the kit bound $n^3/(n-1)$ by factor $(n-1)^2/n$ asymptotically. A two-point hypothesis is indispensable for that argument. |
| FiniteListRecovery, ListPatternSampling | Tag each hit by position and value. The intersection and pair bounds are packing upper bounds. At positive threshold $k$, constant words give only $|\{b:\text{at least }k\text{ hits}\}|\le\sum_i |L_i|/k$. Uniformly distributed singleton lists show why this cannot force a positive fraction on one tip. Simultaneous test selection does not change this. |
| CoherentAtomList | One witnessing atom per exceptional label is enough. Pairwise coherence is needed across labels and a common probe is essential. For unit atoms and response $r$ the bound $(1-\xi)/(r^2-\xi)$ needs $r^2>\xi$. |

## 4. Other repositories and transfer claims

* [PartiteSimplexRemoval](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/PaperLib/Combinatorics/HypergraphRegularity/PartiteSimplexRemoval.lean#L1443) uses independent finite nonempty parts. The displayed wrapper uses all $k$-faces. The family version sits underneath. No explicit rate is provided.
* [Partite.lean](https://github.com/gdahia/HypergraphRemovalLemma/blob/5c86d4a2784fb7905f72b1116f134a85814fd945/HypergraphRemovalLemma/Partite.lean#L272) has equal parts, cylinder deletions and the stated Ackermann denominator. For $s$ nonempty parts and $h>0$ faces clone to common size the least common multiple, then apply at $\epsilon/h$. A random section maps an individual tuple uniformly to its **own** clone fibre. Averaging over all original tuples gives the uniform global clone distribution. The expected sum of normalized deleted face masses is at most $\epsilon$. A single section achieves that bound, hence each face meets it and any original survivor would lift. This proves the stated denominator $\operatorname{ack}(2s+10,s+\lceil h/\epsilon\rceil)$. Small numbers of edge-disjoint simplices follow under a small total-copy premise. Packing alone is not such a premise.
* [Erdős 811](https://github.com/OurGoldbachProofs/erdos-811-rainbow-cycle/tree/0f22185920aa42ae44333eb31d56ee671951e81c/Conjectures/Erdos/P811V2) has a six-colour calibrated law, a low-trace exclusion and a separate robust closing input. In Certificates.lean, valid checks all 15 root rows and the converted packet. LP01 proves this Boolean check by kernel evaluation. ReplayBase.replayTable propagates a valuation invariant from the incoming index to the index plus the total clause lengths. Support uses final_caps and the trace event. Conclusion applies robust closing and compactness. This is evidence for the interface and replay architecture only. I did not reconstruct or recompile the full packet-soundness chain. A fixed six-colour first marginal and trace threshold cannot be inserted into a Latin system with a growing label alphabet.
* [CoordTwin](https://github.com/OurGoldbachProofs/fon-der-flaass-bound/blob/d68b087186f323d5e7e458e5e42547ffae2eaf9e/Conjectures/TuranHypergraphs/TargetFonDerFlaassConjecture/CoordTwin.lean#L21) expresses a second difference as six times a sum of squares. Copying an occupied row into another violates Latin column uniqueness in general. No host-preserving operation was supplied.
* [BipartiteCommonNeighborhood](https://github.com/OurGoldbachProofs/hypergraph-matching-tools/blob/10785dc0ff17c0b869a70626ed48739b3192ea14/HypergraphTools/BipartiteCommonNeighborhood.lean#L146) actually assumes an **additive commutative group**. For a normalized point mass $g=n1_{\{0\}}$ and $r\ge1$, the common degree equals $n^{r-1}$ on constant tuples and zero otherwise. Its second moment is $n^{r-1}$, not $n^r$. The dimension-free application therefore still fails for $r>1$. The argument uses conditioning on translates and requires control of this moment.
* [PR 1017](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1017) and [PR 1020](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1020) were screened at the Lean patch/declaration level. The former includes partition merge, product matrices and reindexed Grams. The latter includes bilinear rank, tensor contraction, centralizers and trace rigidity. I found no stated implication producing the needed empirical comparison, overlap, or Latin-host stability. These algebraic packages were not compiled or individually certified here.

## 5. Local Lean evidence

I used Lean 4.36.0 and the local Mathlib installation. I checked the files from the local sgw-pr checkout, commit 6525b0e2ac4b8c250ffd37d5accdb50e7a5de698. For the main run the 16 files shared with the public tree at 450e06200c5934580546b683dfe223b770ab1c62 were compared by Git blob ID. The PR adds the weights file. Inputs were read as source, with toolkit imports expanded in dependency order and Mathlib imported once. Lean received the resulting text on standard input. No repository build scripts were used.

| Successful batch | Checks of named public theorems and lemmas |
|---|---:|
| The ten principal kits including PR 1007, plus WeightedScoreCover, SignedCollision, SingularComparison, ClippedPotential, HolomorphicContact, ProjectionCost and SchurSupport | 233 |
| PR demo with its three supporting files | 78, including 75 repeated checks |
| CoherentAtomList with HermitianForm, LargeSieveDispersionKitCore and CyclicSupportEnergy | 89 |

All successful batches returned Lean exit code zero. The 325 distinct declarations selected by the name scan include 43 theorems in SynchronizedGramWeightsKit and three examples in its demo. Every printed axiom list was a subset of propext, Classical.choice and Quot.sound. The first run reported unused simp arguments in support files. Private helpers were elaborated with the sources but not individually enumerated in this total.

An initial concatenation of the coherent-list sources let a file-level open Matrix in HermitianFormKit leak into subsequent files. This made gram ambiguous and produced error-recovery axioms. That failed batch was discarded. Enclosing each source in its own section and closing the standalone noncomputable section in the large-sieve file restored file-local name scope. The isolated 89-check run then passed with no error-recovery axioms. The separate demo invocation also passed. No theorem body or hypothesis was changed. This is a local combined-source check, not an exact module-import build, Host verification, a merge decision or permission to import these kits in any task.
