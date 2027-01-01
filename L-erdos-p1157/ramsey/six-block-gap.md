# A proposed strict gap for six blocks by comparing pair coordinates

[PROOF mod LIT, provisional, high priority independent review] Uses [link support](link-support.md), the earlier six-block stability inputs cited there, and the exchangeable-array representation in [Tim Austin, Exchangeable random measures, Theorem 1.2](https://arxiv.org/pdf/1302.2116#page=4). The compactness and transfer arguments needed after representation are included below. No numerical value of the gap or priority claim. [Component alternative](component-alternative.md) gives a separate structural extension, a second derivation of the rate gap and finite controls.

## 1. Target and scope

Put $d=4/25$. The proposed conclusion is that some constants $\epsilon,c>0$ have the following property for all sufficiently large $n$. Any partial $S(4,5,n)$ covering at least $d-\epsilon$ of the four-sets has at least $cn^5$ unordered sets of six distinct blocks on at most eleven points. Thus in a six-coloured system any largest class works at this target if the missing fraction is at most $1/25+6\epsilon$ (decrease $\epsilon$ as needed). The analogous conclusion with an additional common $(t-4)$-set and order $n^{t+1}$ witnesses holds at strength $t>4$ and block size $t+1$ by averaging links, shrinking the gap. This does not yet reach seven colours or establish this threshold for growing target sizes.

Suppose otherwise. Take a sequence at coverage $\ge d-o(1)$ with $o(n^5)$ witnesses. The rest of the proof excludes the resulting limit. A face always means a covered four-set when called active. We keep the original saturation input at **six blocks** throughout.

## 2. Passing to independent labels

Randomly sample vertices, first any fixed number, independently with replacement. Take a common subsequence along which the distributions of the arrays of face indicators converge for every sample size. Consistency gives a jointly exchangeable random four-array on the positive integers. Apply the representation theorem above, using constants for the entries on smaller subsets. We have independent uniform labels for the empty set and each vertex, pair, triple and quadruple. The indicator $F$ of a face is the same symmetric measurable function of the labels on its subsets. As usual all statements about these independent inputs and their sections are almost everywhere statements. We can fix the empty-set label after obtaining the probability-one properties below.

* On five independent vertices the number of active faces lies in $\{0,1,2,5\}$ by [full angle §3](full-angle.md). In particular three active faces force all five.
* Conditional on the full internal labels of three vertices, the chance of an active extension is $d$. This follows from the triple-degree estimate by sampling one and two extensions.
* Conditional on the full internal labels of an active face, the chance of a fifth vertex giving five active faces is $d/4$. Use the face completion estimate of [simplex squares §3](simplex-squares.md), again with one and two extensions. The conditional extension trials really are independent given the internal labels, by the representation. All bounded mean absolute errors in the finite hypotheses imply mean square errors.

In particular $F$ can be taken to use only vertex and pair labels, in addition to the fixed global label. Indeed resample an internal coordinate of size three or four of an active face. Before resampling, with conditional probability $d/4$ a fifth vertex completes that face. The resampling affects at most two faces of these five, so the active face must remain active. The completion event and the new internal coordinate are independent conditional on the old face labels. Thus the chance to go from one to zero in this resampling is zero. Exchange the draws for the reverse transition. Resampling all five high coordinates successively removes them from the function.

### Link transfer

Fix an anchor pair $a,b$, meaning their vertex labels and their common pair label. An outside vertex has state $x=(v_x,u_{ax},u_{bx})$, where $v$ and $u$ denote vertex and pair labels. Given the anchor, states of distinct outside vertices are independent on the probability cube. Write $W_{ab}(x,y)$ for the mean of $F(abxy)$ over $u_{xy}$ alone. Then for almost every anchor
$$
      W_{ab}=H_{ab}/2,\quad H_{ab}\in\{0,1\},\quad
      \deg_{H_{ab}}=2d,\qquad K_{H_{ab}}=d\ \text{on edges}.           \tag{1}
$$
Here $K_L(x,y)=\int L(x,z)L(y,z)\,dz$. We explain carefully why the conclusion of link support applies to this particular representation.

In cut distance up to relabelling, all limits of the retained finite links in that note form a compact family $\mathcal C$. Sequential compactness and closedness follow from its §3 by choosing a diagonal sequence of the original graphs. The maximal distance of a retained graph to $\mathcal C$ tends to zero. A uniform random sample of $j$ vertices of an arbitrary graphon, with edges drawn independently given the vertices, is within any fixed cut tolerance of the graphon with probability tending to one **uniformly** as $j\to\infty$.

For the last fact, approximate the graphon by a step kernel of bounded order at cut error $\gamma$, using the rectangle energy argument. Sample the step kernel on the same vertices, retaining its real values. The cell frequencies converge in probability uniformly for bounded order, giving cut closeness to the step kernel after relabelling. The difference between the sampled adjacency matrix and this sampled step kernel has expected normalized fourth trace at most $4\gamma+O(1/j)$. On distinct vertices the expectation is the four-cycle integral of the residual. Fixing two vertices leaves two signed bounded factors on the ends of the first edge, costing at most four times the cut error by layer cake. Repeats have probability $O(1/j)$. For a real symmetric matrix the normalized fourth trace bounds the fourth power of the normalized cut norm by the spectral theorem. Markov and then arbitrarily small $\gamma$ prove the claim. The same proof applies to a finite graph represented on equal intervals.

For each fixed $j$, the distribution of the sampled link of the first two vertices converges to the sampling law from $W_{ab}$, mixing over anchor labels. The finite anchors are retained with probability tending to one. The uniform estimate, first on the finite side and then on the represented side as $j\to\infty$, puts $W_{ab}$ at cut distance zero from $\mathcal C$ almost surely. The degree and edge-codegree identities transfer by simple graph integrals as in link support §3. Also $0\le W_{ab}\le1/2$ by rectangle tests and $\int W_{ab}^2=d/2$. For the latter equality, squared $L^2$ norm is lower semicontinuous in cut distance by testing against fixed step kernels in the variational formula $\sup_P(2\int PW-\int P^2)$, so it agrees in both directions at distance zero. Thus $\int W_{ab}(1/2-W_{ab})=0$, proving (1). Probability cubes may be identified with the interval by interleaving binary digits off null sets.

Two consequences will be used repeatedly.

1. With **any one** pair label of a four-set left random and all other labels fixed, the feasible section has measure zero or $1/2$, by taking the opposite pair as anchor.
2. There is a common measurable countable colouring $\kappa_{ab}(x)$ of each anchor's state space such that equal colours preclude an $H_{ab}$ edge almost everywhere. Indeed on a positive pair the squared distance between the two rows is $2d$ by (1). Colour by the first of a fixed countable list of balls of diameter smaller than $\sqrt{2d}$ covering the separable row space $L^2$. The row in the test is the actual row on the labelled state cube. This convention is symmetric in the outside vertices. Order the two anchor vertices consistently, for instance by their almost surely distinct vertex labels, and reorder their two incident coordinates with them.

## 3. No nearly bipartite marked neighbourhood

For any symmetric binary kernel $H$ satisfying the last two conditions of (1), take almost any root $x$. Restrict $H$ to its neighbourhood of measure $2d$ and normalize to probability. This kernel has degree $1/2$. It is connected in the sense that any binary function agreeing at almost every adjacent pair is constant almost everywhere. Indeed each nonempty side of an invariant partition must have mass at least $1/2$, and a split at equality gives two cliques of positive measure. A positive-measure clique is impossible since equal colours in §2 cannot be adjacent.

We claim more. There is an **absolute** $\xi>0$ such that every bipartition of this neighbourhood has internal ordered edge mass at least $\xi$ in the normalized measure. The same holds if a vertex is split between sides with any probabilities, counting its choices independently at the two ends of an edge. For the split version represent a kernel on the product with an extra independent uniform coordinate ignored by the kernel, using the coordinate to choose the side.

Otherwise take a sequence of kernels with marked neighbourhoods of mass $2d$ and vanishing internal edges. Both sides have measures tending to $d$, since every vertex there has degree $d$ into the marked neighbourhood and the two crossing counts agree. The cross kernel tends to one in mean. Extract a cut limit $V$ starting the partitions with the two marked sides and the remainder. The degree $2d$ and common-neighbour integral $d$ on positive pairs pass to this possibly fractional limit. Two sets $A,B$ of measure $d$ each now have value one across and zero internally.

For almost every $a\in A,b\in B$, the two rows outside $A\cup B$ have mass $d$ each and inner product $d$. Since the entries are in $[0,1]$ these rows must be identical indicators. By Fubini there is a single third set of measure $d$ adjacent with value one to all of $A$ and $B$ up to null sets. Its degree budget is exhausted. This gives an isolated complete tripartite component.

The remaining space has measure $s=1-3d=13/25$, degree $2d$ and common-neighbour integral $d$ on positive pairs. Its support is almost everywhere free of four-cliques. Indeed four rows at such a clique have complements of mass $s-2d$ with pairwise inner products $s-3d$, all on this remaining space. The first two terms of inclusion-exclusion for functions in $[0,1]$ would give
$$
          s\ge4(s-2d)-6(s-3d),\qquad 3s\ge10d ,
$$
whereas $39/25<40/25$. Now take a typical remaining vertex $x$ and weight the space by $V(x,y)\,dy$, of mass $2d$. The kernel is triangle-free for this weight and has weighted degree $d$ almost everywhere. It is complete balanced bipartite for the weight. To see this take a typical edge. Its endpoint neighbourhoods in the support are disjoint, each of weight at least $d$, hence both of weight $d$ with full edge values. There are no edges inside either neighbourhood, and regularity fills the cut. In the original measure this gives two internally empty parts of sizes at least $d$ each, with value one across, by equivalence of measures on the positive support of the weight. The same outside inner product argument forces both sizes to be exactly $d$ and yields another isolated component of measure $3d$. There would be only $1/25$ of the space left, positive but smaller than the required degree. This contradiction proves the claim.

### Extension space of a triple

Fix almost any triple $T=abc$ with its three vertex and three pair labels. An extension $p$ has state $(v_p,s,t,u)$ with $s=u_{ap},t=u_{bp},u=u_{cp}$. Let $D_T$ denote its active set $\{F(abcp)=1\}$, of measure $d$, with conditional probability $\mu_T$. For two such states $p,q$ and independent $r=u_{pq}$, let $C(p,q,r)$ indicate full completion on $abcpq$. On this domain
$$
          C(p,q,r)=F(abpq)=F(acpq)=F(bcpq)                            \tag{2}
$$
almost surely. If any one entry is present, three faces are present. In particular the binary kernel $L_T=2\int C\,dr$ on $D_T$ is exactly the pullback of $H_{ab}$ on the neighbourhood of $c$. Indeed the marginal of $(v_p,s,t)$ under $\mu_T$ is uniform there by (1), integrating out $u$. Thus $L_T$ is connected, has normalized degree $1/2$ and has internal mass at least $\xi$ in any bipartition. For connectivity one can use the degree argument on the pullback, whose proper colouring also pulls back. For the last assertion pass the two parts to conditional probabilities given the projected state and apply the split version of the claim.

## 4. Balanced one-coordinate partitions

Hold a triple's labels fixed except for one pair label, say $u_{ab}$. Almost every possible fourth state $p$ gives either an empty section of $F(abcp)$ in this label or one of **two complementary halves of the interval**, with the partition common to all these $p$. Empty and equality here and below are modulo null sets.

Indeed, first fix also $u_{ab}$. At an edge of $L_T$, for a positive set of $r$ the two active extensions $p,q$ complete each other. Changing $u_{ab}$ leaves $F(acpq)$ and $F(bcpq)$ active. Thus under a new value either both $F(abcp),F(abcq)$ are present or both are absent. Their feasible sets of new values coincide. The equality holds for almost every edge by Fubini. Connectivity implies that the feasible set, viewed as its indicator in $L^1[0,1]$, is constant almost everywhere on $D_T$. Apply connectivity to membership in a countable separating family of balls.

Now let $u_{ab}$ vary. Two independently sampled sections with overlap of positive measure must agree almost surely on that event, by integrating the preceding assertion over the old label. Every nonempty section has measure $1/2$ by (1). Thus all nonempty sections lie in one unordered pair of complementary halves almost surely, since two disjoint halves are complementary. Positive extension density ensures the nonempty event has positive probability. The partition depends measurably only on the fixed data of the triple excluding the variable label. For instance represent a half and its complement by the same canonical indicator, using the first rational interval on which the integral of the indicator differs from half the length to choose between them. The canonical indicator is almost surely constant conditional on a nonempty section, so its conditional average gives a measurable choice. Write $Q_{bp}(a)$ for the chosen half for pair $bp$ with the third vertex $a$ fixed. Its data are $v_a,v_b,v_p,u_{ab},u_{ap}$.

## 5. Selecting three vertices

We select triples $T=abc$ satisfying all the almost-everywhere properties above and three further comparisons. The errors below tend to zero in this selection. Symbols $p,q$ in unconditional tests denote fresh independent vertices, with all corresponding labels independent.

* The three maps
$$
      (v_p,v_q,r,z,z')\longmapsto
              \kappa_{pq}(v_i,z,z'),\qquad i=a,b,c,
$$
can all be predicted by a single map $\Psi(v_p,v_q,r,[z],[z'])$ with error at most $\delta$ each, where $[z]$ means its interval in a common partition into $m$ equal intervals. Here $\delta$ can be arbitrarily small. The arguments $z,z'$ are the labels joining $i$ to $p,q$ in that order. In this comparison we plug the **same test arguments** into the three maps. No actual pair labels are identified.
* In mean over $(v_p,s)$, the two halves $Q_{bp}(a),Q_{cp}(a)$ have symmetric difference $o(1)$ in measure. These are functions with the shared argument $s=u_{ap}$ and the respective fixed data $(v_a,v_b,u_{ab})$ and $(v_a,v_c,u_{ac})$.
* For the same fixed data compare
$$
     (v_p,s,z)\longmapsto\kappa_{ap}(v_b,u_{ab},z)
              \quad\text{and}\quad
     (v_p,s,z)\longmapsto\kappa_{ap}(v_c,u_{ac},z).
$$
They agree with probability $1-o(1)$.

We require a little more precision in the last two tests. For any prescribed $\tau>0$ the selection can be made so that except on a set of $(v_p,s)$ of measure at most $3\tau$, the two half sets differ by at most $\tau$, and **every** product of a half of the first partition and the corresponding half of the second contains a positive measure of $(t,u)$ with equal colours at $ap$.

Here is the choice, including the order of its tolerances. First choose $\delta>0$. Restrict the single vertex variable $v$ to a positive-measure set on which all the maps in the first test admit a common predictor $\Psi$ as above. Indeed a countable class of finite-valued step functions on dyadic boxes is dense for maps into the countable colours, in the disagreement metric. Use a single such approximant with positive-measure preimage and take a common dyadic mesh $1/m$ on the last two inputs. **Only now** choose $0<\tau<\min(1/8,\delta/m)$ for the last two tests. Fix a typical $v_a$ there. Draw $(v_b,u_{ab})$ with $v_b$ in that set. Take a positive-measure cell on which both comparisons two and three have mean error below $\tau\min(\tau,1/8)/2$. Existence follows by separability of measurable maps into the countable colours in the disagreement metric, or into binary indicators in $L^1$. Choose $(v_b,u_{ab}),(v_c,u_{ac})$ independently in the last cell and take $u_{bc}$ freely. All required almost-sure properties are preserved by positive-measure restrictions and Fubini. There is no comparison of the last two maps with a different choice of first vertex.

For all but $3\tau$ of $(v_p,s)$ the two half sets differ by at most $\tau$, and the two colour maps in the third test agree except on at most $1/8$ of the input interval. Thus for $\tau<1/8$ each intersection of corresponding halves contains a positive-measure set of arguments with the same colour under both maps. At least one of these colours has positive measure there, proving the product assertion.

## 6. Resampling inside active rectangles

Fix a selected $T$. For a state $p$ write $z_a=s,z_b=t,z_c=u$. We will keep $v_p,s$ and the two half labels of $t,u$ fixed. For fixed $(v_p,s)$, feasibility of $(t,u)$ is constant on each of the four rectangles from $Q_{bp}(a)$ and $Q_{cp}(a)$ and their complements. Indeed the sections in $t$ are empty or a half of the first partition, and the same holds in $u$ with the second partition, by §4. Applying the two conditional averages proves the rectangular assertion.

Given two extension states $p,q$, retain this same information for each, and keep $r$ fixed as well. Conditional on the retained data, the two states are uniform and independent on their respective active rectangles. The completion bit $C$ is **constant almost everywhere on their product**. Indeed by (2) it can be written as $F(abpq)$, which does not see either of the two free labels incident to $c$, and also as $F(acpq)$, which does not see either free label incident to $b$. The two pairs of free labels are independent under this conditioning. Their two equal bits must be constant. This argument requires the conditional law to be a product on the displayed rectangles.

For good $(v_p,s)$ in §5 the two rectangles of corresponding halves are empty of active states up to null sets. Otherwise a positive fraction of an active rectangle would have equal colours for $b,c$ at anchor $ap$. This precludes the support edge in (1), whereas the face is active. The implication from activity to the support holds for almost every choice of internal labels and extensions by Fubini, including the fixed label $u_{bc}$ in the selection. No assertion is being made about a specially chosen single value of $u_{bc}$.

On either off-diagonal rectangle the sum of the two marginal densities in $t,u$, each uniform on its respective half, has $L^1$ distance at most $2\tau$ from the constant two. In particular, at any good $(v_p,s)$ and conditional on its active rectangle $R_p$,
$$
  \Pr([z_b]=[s]\mid v_p,s,R_p)+\Pr([z_c]=[s]\mid v_p,s,R_p)
                    \ \ge\ 2/m-2\tau\ \ge\ 1/m                      \tag{3}
$$
for $\delta<1/2$. Here $R_p$ denotes the two half labels for the fixed partitions. Assign the state to an index $j=b$ or $c$ with the corresponding probability at least $1/(2m)$, breaking ties in a fixed order. The choice depends only on the retained data. Extend arbitrarily on bad $(v_p,s)$, of mass at most $3\tau/d$ under $\mu_T$. This gives a measurable bipartition.

Draw two independent extension states $p,q$ from $\mu_T$ and $r$ uniformly. For $i=a,b,c$ let $w_i$ be the label joining $i$ to $q$, so the inputs to the colour map at $pq$ are $(z_i,w_i)$. Fix $j=b$ or $c$ and write $E_j$ for the event that the two states are good and have index $j$, and $C(p,q,r)=1$. On this event condition on the two retained data records $B_p=(v_p,s,R_p)$ and $B_q$ and on $r$. Independent redrawing within each rectangle preserves the completion and gives
$$
 \Pr\big([z_a]=[z_j],\ [w_a]=[w_j]\mid B_p,B_q,r\big)
                                  \ \ge\ 1/(4m^2).                  \tag{4}
$$
On this double match the two predictions by $\Psi$ coincide. The actual colours cannot coincide almost surely since $F(ajpq)=1$ at the selected anchor $pq$. As before this uses the support assertion for the original independent labels followed by Fubini, and restriction to active extension states preserves absolute continuity.

The error bound must be paid at the scale $1/m^2$. Under the **unconditional** two-state draw given $T$, the joint density of the two active extensions relative to the original two independent inputs is bounded by $d^{-2}$. In the original law, when testing the predictor for $a$, condition on $v_p,v_q,r,z_a,w_a$. The other two labels $z_j,w_j$ hit the specified bins with probability $1/m^2$. The same identity holds for the predictor for $j$ with the roles reversed. Dropping $E_j$ after charging the errors gives
$$
               \Pr(E_j)/(4m^2)\le 2\delta/(d^2m^2).                   \tag{5}
$$
This avoids inferring any within-state collision probability from overlapping marginals.

Since $L_T=2\int C\,dr$, the total internal ordered edge mass of our bipartition is at most
$$
                    32\delta/d^2+6\tau/d.
$$
This tends to zero with $\delta$ by the choice $\tau<\delta/m$. It contradicts the uniform lower bound in §3 and proves the proposed strict gap.

## 7. Audit priorities

The compactness step uses an exchangeable limit of the **four-set shadow**, with the original block owners used only in the finite inputs. The link mask $H$ is on the independent labelled vertex space, not a simultaneous limit of the sparse operator assigning owners. The main new steps for independent review are the replacement of the actual matching by the two-sided test in link-support §3, the residual $13/25$ exclusion in §3 here, the common half partition of §4, and the two scales in (3)–(5). Merely taking two copies whose individual marginals overlap would leave an uncontrolled dependence between the two labels of a single state. No explicit numerical gap or estimate as strong as $1/7$ follows from the present compactness argument.
