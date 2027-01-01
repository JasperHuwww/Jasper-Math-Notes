# Conditional laws of finite homomorphism readings

[PROOF, provisional hand proof] This supplies the local classes for [finite reading transport](finite-reading-transport.md). Use the ultralimit and set conventions of [adaptive characters §2](adaptive-characters.md). The group below need not be abelian and its exponent can grow.

## 1. Conditional cosets

Let $X$ be a list and $Y$ a finite group, varying with the order. Average them independently and uniformly. Let $\mathcal K$ be the closed span of bounded products of unary functions. For bounded functions, projection onto $\mathcal K$ is conditional averaging on the two unary coordinates, retaining all rectangle-step information. In particular it respects multiplication by bounded compact functions, by approximation and truncation. Write
$$
             b(x,y)=\psi_x(y),\qquad \psi_x:Y\to B
$$
for arbitrary homomorphisms into a fixed finite group, allowed to vary with the index and order. The discussion applies also to joint readings by using direct products of targets.

On countably many unary pieces of $X$ partitioning the list up to null sets there are fixed subgroups $N\triangleleft H\le B$ and on each piece a **single** homomorphism $\theta:Y\to L$ to a fixed finite target, independent of $x$, such that
$$
 H=\psi_x(Y),\quad N=\psi_x(\ker\theta),\qquad
 \operatorname{proj}_{\mathcal K}1_{\{b=t\}}
             = |N|^{-1}1_{\{t\in\psi_x(y)N\}},\qquad t\in B.    \tag{1}
$$
In the ultralimit a single homomorphism means one sequence. The coset on the right is determined exactly by $\theta(y)$ and a finite type of $x$. Call $|N|$ the local size. It is intrinsic by (1).

**Proof.** Minimize the limiting expectation of $\log|\psi_x(\ker\theta)|$ over all fixed finite targets and homomorphism sequences. Use a sequence approaching the infimum, taking successive joint maps $\theta_l$. At each $x$ the descending subgroups in $B$ stabilize almost everywhere, since there are only finitely many strict drops. This can equally be expressed by countable unions and intersections of the unary sets of each subgroup value. On the piece where the terminal value $N$ has already been reached at $l$, adjoining **any one** fixed map $\theta'$ to $\theta_l$ leaves $N$ unchanged almost everywhere there. Otherwise adjoining that same map at every later stage would lower the infimum by a fixed amount. Partition also by $H$ and by the induced map $\theta_l(Y)\to H/N$. This gives the asserted pieces and exact coset labels there. Representatives can be chosen inside the corresponding finite identities.

On such a piece put $r_x(y)=1_{\{b=t\}}-|N|^{-1}1_{\{t\in\psi_x(y)N\}}$, setting it zero outside the piece. For any sequence $x_0$ adjoin $\psi_{x_0}$ to the fixed list. Conditional on the two fixed readings of $y$, the law of $\psi_x(y)$ for almost every $x$ on the piece is still uniform on the indicated coset, by the image of the new kernel. Thus
$$
              \sup_{x_0}\mathbb E_x
                     |\mathbb E_y r_x(y)r_{x_0}(y)|\longrightarrow0.
$$
The supremum follows by choosing a maximizing sequence. Cauchy after removing a unary function of $y$ gives vanishing cut of $r$, proving (1). In particular no probabilistic independence of different homomorphisms was assumed.

The same kernel description applies on restricting the indexing list to any unary subset, with full denominators. A relabelling of that list by a partial bijection and precomposition on the group by one isomorphism preserves all the local subgroups on that restriction. Indeed fixed maps transfer both ways, so terminality is unchanged. Alternatively apply (1) using the isometry of the two product spaces restricted by the unary support.

## 2. Intersections of readings

Consider two readings $b_i,b_j$. On their joint pieces let $L\le H_i\times H_j$ be the terminal subgroup for the joint reading. It projects onto $N_i,N_j$, as follows either by taking marginals of (1) or by adjoining their fixed lists. The joint coset is uniform. Call the readings equivalent at a given index when $L$ is the graph of an isomorphism $N_i\to N_j$. On such a piece, given the two unary coordinates, either reading determines the other by a bijection on their supports. This bijection depends only on the finite type of the indexing input and one fixed finite reading of the group input. It applies to the actual readings **for every group argument**, since every pair lies in the indicated coset. In particular it survives evaluation on a prescribed diagonal. Equivalence is transitive by taking the joint law of three readings. Conversely a conditional bijection implies the graph condition by the uniform subgroup law.

Let $f$ be bounded by one and have vanishing cut. Suppose $m$ is the least positive local size where some reading has a nonzero compact coefficient
$$
              c_{i,t}=\operatorname{proj}_{\mathcal K}
                                  ( f 1_{\{b_i=t\}} ).
$$
We allow minimization over both orientations of one board, provided the resulting lower-size vanishing holds in the orientation under consideration. Size one gives no coefficient since the reading there is compact. Retain the size $m$ unary set of each reading. On that set
$$
          p_i=m\sum_{t\in B_i} 1_{\{b_i=t\}} c_{i,t},\qquad
          w_i(x)=\mathbb E_y \sum_t |c_{i,t}(x,y)|^2             \tag{2}
$$
give respectively projection of $f$ to the space generated by the reading and $\mathcal K$, and a local energy divided by $m$. Indeed the conditional atom probabilities are $1/m$ on their supports, and coefficients are zero off those supports. The projected function has modulus at most one. These identities persist after any unary restriction. On equivalent pieces the coefficients are permuted, so $w_i=w_j$ and $p_i=p_j$ on the product space.

On the set where both sizes are $m$ and the readings are inequivalent, the two projections $p_i,p_j$ are orthogonal even after either is multiplied by a bounded compact function. To see this, on each joint piece form
$$
     K_i=\{a:(a,1)\in L\},\qquad K_j=\{a:(1,a)\in L\}.
$$
Both are nontrivial, since the projections are surjective with the same finite target size and a trivial kernel would give a graph. They are normal even in the respective $H_i,H_j$, since $L$ is normal in the joint image and that image projects onto both. The new reading $\psi_{i,x}\bmod K_i$ on this piece has local size $m/|K_i|<m$. Use a trivial homomorphism elsewhere if necessary. Its coefficients vanish by minimality, so the sum of the $c_{i,t}$ over each $K_i$ coset is zero. But given $b_j$ under the joint conditional law, $b_i$ is uniform over exactly such a coset. The conditional product mean of $p_i\overline{p_j}$ is therefore zero. This argument uses orthogonality of the **projections of this $f$**, without requiring the entire reading spaces to be orthogonal.

## 3. Covering by countably many terms

In each orientation take a list of readings indexed by $i$, with unary supports $S_i$ of size parameter $m$, positive $w_i$, and no simultaneous support on the equivalence set of distinct terms. For every unary set $A$,
$$
                     m\sum_i\mathbb E 1_{S_i\cap A}w_i\le\Pr(A).
$$
Indeed the supported projections are orthogonal and their squared norms equal their inner products with $1_A f$. This proves the inequality by expanding the squared distance to their finite sum. As in [adaptive characters §3](adaptive-characters.md) concatenate lists approaching the supremal total energy, removing each already represented portion. One obtains a countable list covering the positive weights of **every** reading of local size $m$, up to equivalence almost everywhere. The statement applies to sequences of readings chosen after other data have been fixed.

For this use of the lists, zero weight means zero for the entire compact coefficient vector on that unary subset. On an equivalence set, identifications of the finite cosets can be extended to full permutations by padding the two coefficient vectors with zeros to the same length and extending the bijections arbitrarily. This uses only the same two finite types as the coset description. It gives exact identifications of the actual reading names and mean-square identifications of the coefficient vectors, two logically separate assertions.
