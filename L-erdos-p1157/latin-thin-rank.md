# A dense actual subtable of border rank strictly above twice its order

[PROOF, provisional hand proof] The proof uses [the projection test](latin-projection-test.md), [the Gaussian comparison](latin-gaussian.md) and a bipartite density increment. The finite construction here uses **deletions alone** and is uniform in the weights subsequently chosen. It gives a necessary condition on dense counterexamples, via the ordinary-octahedron input in [ordinary scarcity §1](ordinary-scarcity.md).

## 1. Statement

Fix $0<\delta,\beta\le1$. Suppose a sequence of partial Latin tables $E$ has order $N\to\infty$, at least $\delta N^2$ entries and $\mathcal N_E=o(N^5)$. There are constants $c,\eta>0$ depending only on $\delta,\beta$ and subtables $F\subseteq E$ on three sides of equal size $n\ge cN$, with at least $c n^2$ entries, such that the following holds for all sufficiently large $N$.

Delete **any** at most $\eta n^2$ further entries of $F$, and put arbitrary complex coefficients of moduli in $[\beta,1]$ on the rest, zero elsewhere. Every resulting tensor has
$$
                          \underline{\operatorname R}\ge(2+\eta)n. \tag{1}
$$
In particular this exceeds the factor two from a single family of alternating flattenings. We use both substitution and a uniform test over the surviving label spaces. The bound is relative to the order of the selected table. Selecting individual entries can increase tensor rank.

## 2. Selecting labels

By [biregular preparation §2](latin-biregular.md) select sides of size $n\ge c_0 N$ in $X,Y$, with minimum degree $\delta n/4$ and density at least $\delta/2$ on all pairs of subsets of sizes at least $\delta n/16$. Keep all triples there initially. For weights $0\le u_x,w_y\le1$ of respective means $a,b$ with $a+b\ge1$ this gives
$$
    n^{-2}\sum_{xy\ \mathrm{occupied}}u_x w_y
                       \ge(\delta/8)\min(a,b)-o(1).               \tag{2}
$$
Indeed, for $a<\delta/8$ each row loses at most $(1-b)n\le an$ from its weighted degree and similarly for small $b$. Otherwise sample subsets independently with the given inclusion probabilities. Their sizes exceed $\delta n/16$ except with probability $O_\delta(1/n)$ by variance. On this event apply the rectangle density bound and use $ab\ge\min(a,b)/2$.

Put $\theta=c_0/2$. Keep each original label independently with probability $\theta$. With probability tending to one at most $n$ labels survive and the left side in (2) changes to $\theta$ times its original value up to $o(1)$ **uniformly** in both lists. For the latter, let $J$ be the original shadow with each entry replaced by its centered label selector. Then $\mathbb E\operatorname{tr}((JJ^*)^2)=O(n^3)$. Indeed only ordered rectangles whose four labels have no singleton can contribute. Repeated rows or columns cost $O(n^3)$, and otherwise the opposite entries must agree, which fixes the last corner from three positions by Latin uniqueness. Thus $\|J\|_{\rm op}=o(n)$ with probability tending to one, and Euclidean Cauchy proves the assertion. The same estimate works for any prescribed weights with absolute values at most one multiplying the selectors. Pad the label set to $n$ by original labels with all their entries deleted. Fix such a choice and call the resulting table $D$.

## 3. Thinning entries to control every pair of projections

Use parameters
$$
        \lambda=\beta^2\theta\delta/8,\qquad
        \rho=\lambda/4,\qquad
        \zeta=\rho/4,\qquad
        p=\lambda\zeta/64,\qquad
        \eta=p\lambda\zeta/16 .
$$
Retain each entry of $D$ independently with probability $p$ to form $F$. We require two simultaneous properties for each of the three shadows.

* For all weights $u_i,v_j\in[0,1]$, their weighted edge sum in $F$, divided by $pn^2$, agrees with the weighted edge sum in $D$ divided by $n^2$, up to $o(1)$ uniformly. The fourth-trace argument of §2 works again, since different shadow entries now have independent selectors.
* For every two distinct points on one side of the shadow the number of common neighbours on the omitted third part is at most $2p^2 n$. This concerns the projections of the actual retained triples onto that third part. For fixed distinct points each possible neighbour requires two different retained entries, and the pairs for different neighbours are disjoint by linearity. Thus the count is dominated by a binomial variable with parameters $n,p^2$. Its probability of exceeding $2p^2n$ is at most $\exp(-(2\log 2-1)p^2 n)$ by the exponential moment at $\log 2$. Take the union bound.

Fix $F$ with these properties. Its density is at least $p\theta\delta/8-o(1)$ by (2). Let $A$ be the arbitrary tensor after the further deletions and weighting, divided by $\sqrt{pn}$. Its ordinary support statistic is $o(1)$ on the $n^5$ scale by inclusion and $n\ge c_0N$.

For any two axes, apply orthogonal projections $P,Q$ to them and the identity on the third. Denote the squared Euclidean norm of the result divided by $n$ by $E(P,Q)$. In the quadratic expansion, the diagonal contribution uses the two diagonal weight lists of the projections and the actual squared entry moduli. The **entire** off-diagonal contribution has absolute value at most $2p$. Indeed the pairs of distinct edges sharing the third coordinate have distinct endpoints on both tested axes. Their incidence matrix on ordered pairs of endpoints has maximal row and column sums at most $2p^2 n$ by the second property. The coefficient products have modulus at most $1/(pn)$. Apply Cauchy to the vectorized projections, of norms at most $\sqrt n$, then divide by $n$. This estimate is simultaneous for all projections, all permitted coefficients and all further deletions.

## 4. Lower bound after arbitrary loss of label directions

Let $U,W$ project on the input and output spaces, with normalized ranks $a,b$ satisfying $a+b\ge1+\zeta$. Let $P$ project away at most $\rho n$ label directions, and write $Q=I-P$. Use the three-axis squared norm divided by $n$ as in §3. By commutation of operators on different factors,
$$
  E(U,W,P)\ge E(U,W)-\min(E(U,Q),E(W,Q)).
$$
The first term is at least $\lambda\min(a,b)-\eta/p-2p-o(1)$ by (2), the two selections and the minimum modulus. For the subtracted terms the diagonal parts are at most $a\rho+o(1)$ and $b\rho+o(1)$, respectively, by the first thinning property and bounding the corresponding shadow of $D$ by the complete bipartite graph. Thus
$$
       E(U,W,P)\ge(\lambda-\rho)\min(a,b)-\eta/p-4p-o(1)
                                  \ge\lambda\zeta/2                \tag{3}
$$
for large $N$. The choice of $p$ occurs after $\zeta$ is fixed.

With the tensor in column-to-row notation, projection on the input tensor coordinate corresponds to right multiplication by a transposed projection, and a label contraction by an orthonormal frame $R$ corresponds to the label projection $\bar R R^{\mathsf T}$. These conjugations preserve the range of allowed projections and their ranks. Thus (3) is the uniform hypothesis of [the projection test §4](latin-projection-test.md) for $k=\lfloor\rho n\rfloor$. Substitution gives
$$
       \underline{\operatorname R}(A)
           \ \ge\ (2+\rho-2\zeta-o(1))n=(2+\rho/2-o(1))n ,
$$
which proves (1) since $\eta<\rho/2$. All bounds were uniform in the later choices. Equivalently a contrary sequence could choose the bad weights and the discarded directions adversarially before applying the Gaussian comparison.

## 5. Scope for BES

For a hypothetical dense free sequence the extraction in [regular input §3](latin-regular-input.md) first gives partial Latin tables. Under [ordinary scarcity §1](ordinary-scarcity.md) those tables satisfy the premise on $\mathcal N_E$. Hence they have dense actual subtables satisfying (1). The same holds at $O(N^2)$ witness count in one orientation of an already partial Latin table. Requiring few witnesses solely on the initial table suffices. No new ones are created at any step here. We have no general upper bound on the border rank of these subtables that contradicts (1).
