# An approximate completion with no bound on the sizes of ordinary twin classes

[PROOF, working draft for audit] This starts from saturation in [triangle correlation](triangle-correlation.md), in the same regime as [twin quotient](twin-quotient.md). Here a column means $b\in Y$ and a symbol means $t\in Z$. The signs $f,g,h$ are on $XY,XZ,YZ$. We give a direct version of [angle completion](angle-completion.md) with Hamming errors on $X$ and $Z$. There is no metric on $Y$ and no finite quotient in this argument.

## 1. Statement

Suppose $K_5(X,Z;Y)=o(1)$ and the mean correlation $\mathcal R$ in [triangle correlation (2)](triangle-correlation.md) tends to one. Then **at least one** of the two systems of vectors, rows and columns of $g$, has a positive proportion of vertices admitting nearly opposite partners, along a subsequence. More precisely, it is impossible to have on both sides a fixed lower bound on the distance to the negative of another vector, after deleting $o(n)$ vertices per side. We use no upper bound on the number of near copies of the same vector.

In fact the contradiction below also applies if for every $\epsilon>0$ one can discard at most $\epsilon n$ vectors on each side so as to obtain a positive lower bound depending on $\epsilon$, for all sufficiently large $n$. An equivalent sufficient condition for the contradiction is that every sequence of matchings of pairs at distance $o(1)$ from being opposite has $o(n)$ edges on both sides. Indeed, discard the endpoints of a maximal matching at a suitable fixed tolerance. If no such tolerance works, take a diagonal subsequence of linear matchings with tolerances tending to zero.

Here the half-density and $o(n^3)$ original configuration hypotheses are in force throughout. For example saturation follows from $K_5=o(1)$ if $n\|f\|_{\rm op}^2\|g\|_{\rm op}^2=o(1)$ by [triangle correlation §7](triangle-correlation.md) and [odd extension §4](odd-extension.md), using the former for the multiplicity input. See also [the spectral tail version](ramsey/spectral-tails.md).

## 2. Metric transfer along a column

Use saturation to get [twin quotient (2)–(6)](twin-quotient.md). Indeed on a uniform red edge $(x,b,t)$ we have $Z_p(x,b)=-g(p,t)$ in mean Hamming distance by the definition of $\mathcal R$. At the missing outer triple $(a,b,c)$ of a uniform triangle the corresponding identity is $Z_p(a,b)=g(p,c)$ by flipping at the move from the central red cell. The latter cell has mass $O(n^{-2})$. Thus the first permutation selection and the skew proof there apply with no operator bound. Write $\Phi_b:X\to Z$ for the resulting permutations. Use ordinary Hamming pseudometrics $d_X,d_Z$ on the rows and columns of $g$. We write $\simeq$ for distance tending to zero in probability, also allowing bounded subprobability sampling without renormalization.

A sample of two coordinates in different parts is **diffuse** here if each atom has probability $O(n^{-2})$ or if this bound holds after deleting mass $o(1)$. Likewise use $O(n^{-3})$ for three coordinates. We will apply the estimates only to fixed finite samplings. The choice of any one column and its input row identifies the output symbol, and the same holds backwards, so diffuseness of the column and one endpoint of an actual permutation edge suffices for the other endpoint as well.

Suppose $(x,b),(p,b)$ are both diffuse, with arbitrary dependence and $x\simeq p$. Then
$$
          F(x,b)=F(p,b),\qquad \Phi_b x\simeq\Phi_b p
 \tag{1}
$$
up to negligible errors. In fact skew at these two positions and the common coordinate reordering by $\Phi_b$ give
$$
 d\big(f(x,b)g(\cdot,\Phi_b x), f(p,b)g(\cdot,\Phi_b p)\big)
      =d_X(x,p)+o(1).
 \tag{2}
$$
Both output marginals have atoms $O(1/n)$ off negligible mass. By the assumption excluding opposite pairs in §1, different marks are impossible outside negligible mass. With the version allowing $\epsilon n$ deletions, first take the limit at fixed $\epsilon$ and then let $\epsilon$ tend to zero. This proves (1). The inverse statement with $H$ and $\Phi_b^{-1}$ follows from the same signed skew identity, since $f(x,b)=h(b,\Phi_b x)$, and uses the row assumption. These transfer rules compare positions in the **same** column. We will not infer $G(x,t)=G(x',t')$ just from two small distances when the tested vertices are dependent.

For any triangle with outer $(a,b,c)$, except $o(n^3)$ choices, we have
$$
                  \Phi_b a\simeq c,\qquad
                  \Phi_b^{-1}c\simeq a
 \tag{3}
$$
in the counting sense. The first is obtained by comparing $Z_\cdot(a,b)$ to $g_c$ and $g_{\Phi_b a}$. Use the inverse transfer for the second. Both $a,b$ and $b,c$ are diffuse under the triangle law, as an outer pair fixes all but at most $n$ choices.

## 3. Every typical alternating three-edge walk with two red edges closes

Choose two actual columns and start from either part $X,Z$. Traverse three successive edges in their permutations in alternating order, then one more to attempt to close. The edges of these permutations are marked by their actual $F,H$ values. With $o(n^3)$ exceptional choices of columns and starting point, if at least two of the first three edges are red, the fourth step returns to within $o(1)$ of the starting point and the four marks contain exactly three reds. The near-return error may be tested with a single slowly vanishing tolerance.

Indeed there are $(1/8+o(1))n^3$ actual loose triangles with all outer pairs missing. Write a triangle with the missing position at $b$ as
$$
      (x,d,u),\qquad (p,b,u),\qquad (p,d,t),\qquad
      (x,b,t)\text{ missing}.
 \tag{4}
$$
Then the path on vertices $x,u,p,t$ has three red edges. The edge from $t$ in column $b$ is blue, and the endpoint is near $x$ by (3). Equally, from $x$ the $b$-edge is blue and leads near $t$.

Read this cyclic four-edge list starting at any of $x,u,p,t$, in either direction. On a given starting side $X$ or $Z$, there are four choices (two starts and two directions). They put the blue edge at each of the four possible positions once. For the actual walk from the chosen start, every position reached stays near the listed vertex, and every bit agrees, by (1) and its inverse. Each needed pair of a listed vertex and one of the two columns is diffuse, since any such pair has at most $n$ triangle completions. Actual visited vertices paired with the next column are diffuse as well, since the starting vertex with both columns is diffuse and each walk prefix is a bijection for fixed columns.

Here is the injectivity check for this last counting argument. Given $b,d$ and **any one** of $x,u,p,t$, reconstruct (4) along its three red edges, using the matching inverses. For a fixed starting side and blue position the start and ordered columns identify the roles of $b,d$ and the listed starting vertex. Thus, for each of the four eligible words of length three in the two marks, this construction gives $(1/8+o(1))n^3$ distinct successful tests. This explicitly includes the word red, blue, red.

Finally every three-bit word has total count $(1/8+o(1))n^3$. For example, starting on $X$ the walk goes by $d,b,d$ and can be parameterized by its middle $b$-edge from $u$ to $p=\Phi_b^{-1}u$, and by $d$. The outer marks are $H(d,u)$ and $F(p,d)$. Their four joint counts over $d$ are $n/4+o(n)$ in mean over uniform $p,u$ by cut counting. The sampled $p,u$ here need not be uniform pairs. For the **red** middle edges the claim follows directly from linearity. For the **blue** middle edges use the nonconcentration argument below. This last distinction is needed for permutation extensions with repeated missing pairs.

It suffices here to ensure that the average common-neighbour error at the chosen blue pairs is $o(1)$. Choose the permutations to have this extra property in §2. In the fractional matching argument before rounding, assign the cost
$$
     \left|n^{-1}\sum_d F(p,d)H(d,u)-1/4\right|
$$
at $p,u$. Its total initial weighted cost is $o(n^2)$ since $\sum_b 4m(p,b,u)/n\le4$ and the cost is small in uniform mean. Complete the trimmed fractional matchings by filling row and column deficits, and use the random permutation decomposition described in [twin quotient §4.1](twin-quotient.md). The expected sum of the costs and the number of added entries is $o(n^2)$, so some choice has this bound. This uses no tightness of $n/m$. The other three joint counts follow by subtracting the individual degrees, whose errors are small since both one-vertex marginals are uniform. The three-bit count and hence the closure assertion are proved.

## 4. A root and its sampled vertices

We now follow the finite array in [angle completion §§2–4](angle-completion.md), specifying the estimates needed for the metric version. Use the order of parts $X,Y,Z$, so each formal edge has a row, a column, and a symbol. For the root $(x_0,b_0,t_0)$ sample the three missing outer vertices of an actual uniform triangle. **All three pairs of root vertices are diffuse**, by the bound of $n$ on the number of triangles at one outer pair. We need this even for $x_0,t_0$. Independently conditional on this root draw a large fixed number of $b_i$ uniformly from the common neighbourhood
$$
 \{b:F(x_0,b)=H(b,t_0)=1\}.
$$
Discard roots with fewer than $n/8$ choices, losing $o(1)$ probability. Set
$$
    x_i=\Phi_{b_i}^{-1}t_0,\qquad t_i=\Phi_{b_i}x_0 .
$$
Each of $x_i,b_i,t_i$ determines the choice given the root, since both determining edges are red.

A formal entry $(x_A,b_B,t_C)$ is called present with its mark if $\Phi_{b_B}x_A\simeq t_C$ and $F(x_A,b_B)=H(b_B,t_C)$, the latter giving its bit. In all uses below we also have $\Phi_{b_B}^{-1} t_C\simeq x_A$ by the inverse transfer. This is a statement on the sampled events with failure probability $o(1)$, not a declaration of exact incidence. The root is present with bit zero by (3), and $(x_0,b_i,t_i),(x_i,b_i,t_0)$ are exactly red. We have
$$
           (x_i,b_0,t_i)\quad\text{present with bit one}.
 \tag{5}
$$
Indeed follow the path from $x_i$ by $b_i,b_0,b_i$. Its first edge is red, then it goes from $t_0$ to a point near $x_0$ by the blue edge. The third edge is red and reaches near $t_i$ by transfer at $b_i$. The test in §3 is diffuse since $(t_0,b_0)$ is diffuse and the single choice of $b_i$ costs $O(1/n)$, with the change to $x_i$ bijective given the columns. Apply §3 and transfer at $b_0$ to obtain (5). All comparisons to the listed vertices use diffuse pairs by the root marginals and the individual conditional bounds.

For $i\ne j$ take the two red cells at $x_0$ in columns $b_i,b_j$. Exactly one of $H(b_i,t_j),H(b_j,t_i)$ is positive up to $o(1)$ error. Let $x_{ij}$ be the row defined by that **red** pair. Then $(x_{ij},b_i,t_j),(x_{ij},b_j,t_i)$ are present with opposite bits by (3) and the original angle conditions. Similarly define $t_{ij}$ by the positive one of $F(x_i,b_j),F(x_j,b_i)$ at the common $t_0$. Both opposite entries are again present with opposite bits. Each original angle test here is diffuse, since the incident vertex has atom $O(1/n)$ and the two choices are conditionally independent and injective.

For $b_{ij}$ use (5). The original angle at $b_0$ on $x_i,x_j$ has opposite signs on the two crosses in $G$. In this comparison we may use $t_i,t_j$ in place of $\Phi_{b_0}x_i,\Phi_{b_0}x_j$. Indeed, conditional on the root and the choice $j$, the input $x_i$ has atoms at most $8/n$, so the error probability is bounded by $8d_Z(t_j,\Phi_{b_0}x_j)$ in this conditional law. The other comparison uses the reversed order of conditioning. Thus exactly one of $G(x_i,t_j),G(x_j,t_i)$ is one. When the former is one define $b_{ij}$ by the red triple $(x_i,b_{ij},t_j)$, with the reversed convention otherwise. Then
$$
             (x_j,b_{ij},t_i)\quad\text{is present with bit zero}
 \tag{6}
$$
in the former case. To see it, the three actual red edges starting at $\Phi_{b_0}x_i$ in columns $b_0,b_{ij},b_0$ end at $\Phi_{b_0}^{-1}t_j\simeq x_j$. Here $H(b_0,t_j)=1$ by (5). The test with input $\Phi_{b_0}x_i$ and the two columns is diffuse, since $b_0$ has atom $O(1/n)$ and given the root the pair $x_i,t_j$ has atoms $O(n^{-2})$ and is recoverable from the test. Use §3 and transfer in both directions. The pairs $(x_j,b_{ij})$ and $(t_i,b_{ij})$ needed in that transfer are diffuse. For instance given the root and the $j$ choice, a specified $b_{ij}$ determines $x_i$ when realized by $x_i,t_j$ and determines $t_i$ in the other case. This gives the bound for $x_j,b_{ij}$, and the other follows similarly.

## 5. Which tests are diffuse

Indices are binary vectors of weight at most two, with $0$ denoting the zero vector and $ij$ the sum of two different unit vectors. Use $+$ on indices for binary addition. Work on the event that the preceding defining choices exist. All estimates are for the unconditioned mass of successful choices.

For any linearly independent list of $r$ nonzero indices the probability of prescribed values of one vertex at each index, conditional on the root, is $O_r(n^{-r})$. Use the forest argument of [angle completion §3](angle-completion.md). Make a graph with one extra vertex $*$ and edges $*i$ for singletons and $ij$ for pairs. It is a forest by independence. For a leaf other than $*$ its choice costs $O(1/n)$ given the others. In fact each of $x_{ij},b_{ij},t_{ij}$ is defined by a red pair, so the value determines the choice at that leaf up to the two orientations by actual linearity. Remove leaves successively. On the good event, distinct indices in a part give distinct vertices except with probability $o(1)$.

We also need diffuseness when a vertex and column have the **same** index. For a singleton this follows using the root and the red defining edges. For $x_{ij},b_{ij}$, fix also $b_i,b_j$ temporarily. Given the orientation, a prescribed $x_{ij}$ determines $x_0$ through either $t_i$ or $t_j$. A prescribed $b_{ij}$ now determines $t_0$ through either $x_i$ or $x_j$. The pair of root endpoints $x_0,t_0$ has atoms $O(n^{-2})$ and the choices of the two indicated columns contribute $O(n^{-2})$ conditionally. Sum over $b_i,b_j$ and boundedly many orientations. For $t_{ij},b_{ij}$ recover $t_0$ first and then $x_0$. Thus every formal row or symbol paired with any formal column is diffuse, including the equal-index case. For zero indices use the root bounds.

Consider now any formal rectangle with rows indexed $a,a+d$ and columns indexed $b,b+d$, $d\ne0$, and opposite symbols indexed $a+b,a+b+d$. Assume all indices are available. At least one of the four row or symbol vertices, **together with the two columns**, is a diffuse triple. If $b,b+d$ are nonzero and $a,b,d$ span three dimensions, take $x_a$ by the forest estimate. If the two column indices are nonzero and the span has dimension two, one of the four row or symbol indices is zero, so take that root vertex and the two independent columns. If one column index is zero, take a row or symbol index independent of the other column and use the root column marginal. When none is independent the span has dimension one, and we use a root vertex, the root column and the remaining nonzero column. These bounds are unaffected by any choices of marks.

## 6. The rectangle rule

For the formal rectangle of §5, suppose three entries are present and at least two of these are red. Then all four are present, with exactly three red, up to negligible failure probability. We can test every such rule at once for any fixed number of indices.

Indeed the three specified edges form a path on the four listed vertices in $X,Z$ with alternating columns. Choose the diffuse vertex of §5, which lies on this path. Follow the actual permutations from it along the path in both directions. By (1) and the inverse rule, all reached vertices are near the listed ones and all three marks agree. Each actual position with both columns is diffuse, since the starting triple is diffuse and the move for fixed columns is a bijection. Each listed position with the relevant column is diffuse by §5. Thus we can apply §3 from the **actual vertex reached at an endpoint of the path**, even if the diffuse vertex was internal. The fourth edge closes to within vanishing distance and has the required mark. Transfer once more to the listed endpoints, proving the claim. If all four marks had already been specified, the same argument tests their consistency. This use of an internal vertex avoids any claim of three-coordinate diffuseness for a dependent triple of nonzero indices.

For clarity a finite induction uses convergence in probability restricted to the event that the proposed antecedents hold. In (1), at each use a vanishing input distance and the two diffuse marginal estimates imply a vanishing output distance and a vanishing failure mass for the bit test. This remains true on any further subevent without renormalization. There are finitely many possible derivations of the needed rules at bounded depth, so a sequence of tolerances tending to zero can be chosen for each level. No exact equality is inferred from a near equality of labels.

The initial marks and the rectangle rule are now precisely the inputs of [angle completion §4](angle-completion.md). Its finite contradiction uses only these bits. Permuting the roles there merely renames formal indices in a rectangle, all of which have already been tested. Apply the same four-index argument to finish the contradiction. In particular at the final rectangle, with row indices $12,34$ and column indices $13,24$ after that renaming, there are exactly two red entries. This contradicts the rule and proves §1.
