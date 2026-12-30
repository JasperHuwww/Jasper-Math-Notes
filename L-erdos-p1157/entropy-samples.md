# Pattern lower bounds and exact laws from the entropy of a design

[PROOF, provisional hand proof for independent audit] We give a common transfer for Latin squares and Steiner triple systems. It uses no prescribed-pattern probability on the actual design. The small dictionary argument of [sampled patterns](sampled-patterns.md) is used only for a thin **independent** sample, where the moments are elementary. A random ordering of an almost maximum entropy design has a short prefix close to such a sample in relative edit distance. An exact law needs control of excess copies, which is automatic for the four-edge applications below.

## 1. Models and assertions

In the Latin case take the triangles of the complete tripartite graph with parts of order $n$. In the Steiner case take the triangles of the complete graph of admissible order $n$. A design $L$ is a triangle decomposition. Let $N$ be the number of blocks and $T$ the number of candidate triangles, and set $b=T/N$, so
$$
      (N,T,b)=(n^2,n^3,n)\quad\text{or}\quad
      \big(n(n-1)/6,\tbinom n3,n-2\big).
$$
Take any distribution with Shannon entropy in natural units
$$
                    H(L)\ge N(\log b-2-o(1)).                     \tag{1}
$$
This holds for the uniform laws by the enumeration estimates for [Latin squares, §1.4.1](https://arxiv.org/pdf/2611.24564v2#page=3) and [Steiner triple systems, Keevash Theorem 2.2](https://arxiv.org/pdf/1504.02909#page=2). Only those enumeration inputs are used to specialize to the uniform laws.

Fix a finite palette and finitely many fixed linear triple patterns $H$ with $v$ vertices, $k\ge1$ labelled edges and
$$
                    |V(B)|\ge |B|+3\qquad (|B|\ge2)                \tag{2}
$$
for every subfamily of edges. For Latin tables take tripartite patterns and respect the parts. For Steiner systems use ordinary vertex injections, without a tripartition. For a colouring of $L$, let $f_c(x,y,z)=n$ when the triple is a block of colour $c$, zero otherwise. Use all six orders with the same value in the Steiner case. Record each injective count of an ordered edge-colour word in units of $n^{v-k}$.

With probability tending to one the following assertions hold simultaneously for **every** colouring, to errors tending to zero. There are probability kernels $g_c(x,y,z)$ on the vertex sets themselves, with $g_c\ge0,\ \sum_c g_c=1$, symmetric in the Steiner case, such that
$$
 \begin{split}
 \max_c\|f_c-g_c\|_{\rm tri}&=o(1),\\
 n^{k-v}\#\{\text{prescribed injections}\}
      &\ge \mathbb E_{\mathbf x}\prod_{i\in H}g_{c_i}(\mathbf x_i)-o(1).
                                                                    \tag{3}
 \end{split}
$$
Here the tri norm is the supremum of the normalized integral against three real unary functions bounded by one, and on the right each pattern vertex is sampled independently and uniformly. One kernel works for all the patterns. Moreover the second inequality holds for **every** such kernel satisfying the first comparison, by linearity of the patterns as explained in §4.

If the total uncoloured injective count on a pattern is at most $(1+o(1))n^{v-k}$, equality up to $o(1)$ holds in (3) for that pattern and every word. For patterns with this upper bound the entire profile set converges to the closure of the finite independent vertex models, with independent colours conditional on the vertex types. In the Steiner case there is one common type space with symmetric kernel.

For uniform designs all fixed-accuracy failures of (3) have probability at most $\exp(-\Omega(n^2))$. Indeed if this failed along a subsequence one could condition on failure and retain (1). We give no such conclusion for uncoloured upper bounds without a separate argument. The separation between the lower and upper questions matters for larger patterns.

## 2. Entropy of an ordered prefix

Order the $N$ blocks uniformly at random after drawing $L$. At a stage with $d$ blocks left, let $C_d$ be the number of candidates all of whose pairs are still uncovered. Under **any** law on $L$,
$$
             \mathbb E C_d=d+(T-N)\frac{(d)_3}{(N)_3}.             \tag{4}
$$
Each block of $L$ survives with probability $d/N$. Every other candidate uses three different blocks of $L$ for its three pairs, since matching two pairs would make it the same triangle. This proves (4).

The conditional entropy of the next choice is at most $\log C_d$. By Jensen,
$$
 \sum_{d=1}^N \mathbb E\log C_d
       \le \sum_{d=1}^N \log\big(d+T(d/N)^3\big)
       = N\log T-3N+o(N).
$$
Indeed $(d)_3/(N)_3\le(d/N)^3$ and the correction after factoring out $T(d/N)^3$ sums to $\sum_d\log(1+b^{-1}(N/d)^2)=o(N)$ by integral comparison, using the integrable majorant $\log(1+x^{-2})$ on $(0,1]$. The joint entropy is $H(L)+\log N!\ge N\log T-3N-o(N)$. Thus the sum of the nonnegative expected conditional entropy losses from uniformity on the **available** candidates is $o(N)$.

For the first $m=\lfloor\alpha N\rfloor$ choices with $\alpha\to0$, $\alpha$ tending to zero sufficiently slowly, their joint relative entropy from $m$ independent uniform candidates is at most
$$
                   o(N)+O(m^2/N)=o(m).                            \tag{5}
$$
Indeed each earlier block forbids at most $3b$ candidates, so at step $j+1$ the additional log loss for using the whole space is at most $-\log(1-3j/N)$. Choose the rate of $\alpha$ after the $o(N)$ bound. In particular we may require $\alpha\ge1/\log(2n)$. This use of a slowly vanishing fraction does not fix a universal rate for (1).

Couple sequentially to independent candidates. At each step given both pasts, couple the true conditional choice given its own past maximally with a fresh uniform choice. The mean number of differences is at most $\sqrt{m\,D/2}$ by the total variation bound in terms of relative entropy and Cauchy, with $D$ the entropy in (5). Thus it is $o(m)$. Sample the rest of the design from the true conditional law given the prefix. This ensures the actual prefix given the full design is still a uniform $m$-subset in random order.

Write $p=m/T$ and let $G$ be an independent-edge binomial sample of the $T$ candidates at probability $p$. We can put $G$ in the same coupling with
$$
              |G\triangle P|=o(m)\quad\text{in probability},       \tag{6}
$$
where $P$ denotes the unordered actual prefix. Indeed the independent list has $O(m^2/T)=o(m)$ repeats in expectation. Extend the order of its distinct first occurrences to a uniform permutation by filling uniformly, and take an independent binomial number of initial elements, with mean $m$ and variance at most $m$. The marginal law of $G$ is as stated. This edit assertion does not claim closeness in total variation of the two random hypergraphs.

## 3. A binomial palette lemma

For $G$ alone let $\nu=p^{-1}1_G$ on triples, zero on repeated vertices in the Steiner case. For any splitting into actual colour classes, with $f^G_c=p^{-1}1_{G_c}$, there is a probability kernel $g$ as in §1 satisfying
$$
 \begin{split}
          \max_c\|f_c^G-g_c\|_{\rm tri}&=o(1),\\
    \frac{\#\{\text{prescribed injections in }G\}}{n^v p^k}
           &=\mathbb E_{\mathbf x}\prod_i g_{c_i}(\mathbf x_i)+o(1)
                                                                    \tag{7}
 \end{split}
$$
simultaneously for all the words, with high probability. The maximum over colourings is allowed after exposure. The same holds for any other colouring of $G$, including assigning all deleted edges a new colour. Here $p=n^{-1+o(1)}$ with $p^{-1}=O(n\log(2n))$.

We detail the changes to [sampled patterns §§3–5](sampled-patterns.md) to verify (7).

1. Use (5) there for each slot, with upper bounds $\nu$ or one. For the Steiner case fix an ordering of the three named vertices of each pattern edge in evaluating the slot, and require injections on all vertices. In the two-copy second moments count a repeated sparse triple whenever its **unordered** image recurs. For each fixed scheme of identifications of extra vertices, with $b'$ identifications and $d'$ repeated sparse triples, the contribution is $O_H(n^{-b'}p^{-d'})$, since distinct unordered triangles have independent indicators. If $b'>0$ then $b'\ge d'+1$ by (2). The root triple is fixed in its given order and never repeated in another edge of one injection. When $b'=0$ the expectation is $1+O_H(1/n)$ since every required sparse triple is distinct. Thus the integrated second-moment conclusion (6) there holds, under both the sparse and the dense root weights, including in the Steiner convention. Missing repeated-vertex roots in a dense integral cost $O(1/n)$.
2. With $K=\max k$, $u=n^{-1/(2K)}$, sample every nonroot test entry of value $f$ with probability $up f$, using value $(up)^{-1}$ on success. Use separate lists by slot. One may sample even the ordered entries independently in the Steiner case, and symmetrize the **tests** later. The same conditional variance calculation gives an expected bound $O_H(n^{-1}u^{-(k-1)}\log^{O_H(1)}(2n))=o(1)$. Each repeated dense slot uses at most one extra factor $p^{-1}$ and costs another identified edge beyond the repeated sparse triples. The sum of the dominating variance terms depends on $G$ and the slot upper bounds alone. With high probability $|G|\le2m$, so a list of total size $O_K(um)$ suffices. Clip as before. The dictionary of possible tests has log size $O_K(1+um\log n)=o(m)$.
3. Include all products of three vertex sign functions, of log size $O(n)$, and in the Steiner case replace the dictionary tests by their averages over the six orders. This is valid when paired with symmetric differences $f_c^G-g_c$. The dictionary may be taken to contain the constant. Every fixed bounded product of these tests has empirical discrepancy against $\nu-1$ tending to zero simultaneously by independence. More explicitly each fixed test multiplied by $\nu$ integrates as a sum of independent variables of magnitude $O(1/m)$ and total variance $O(1/m)$, grouping all orders together. The missing diagonal has mass $O(1/n)$. For a fixed gap the tail is $\exp(-\Omega(m))$ by the scalar exponential moment bound, for example use $e^x\le1+x+x^2$ for $|x|\le1$ on centred summands with a small fixed multiple of $m$ as parameter. Apply the union bound.
4. Use the same polynomial maximum and separation as in [sampled patterns §5](sampled-patterns.md). For symmetric tests the maximizing colour can always be chosen symmetrically, including on repeated-vertex triples. The sign tests give the first comparison of (7) by multilinearity. For the second, telescope as there and pass from injections to independent assignments in the bounded kernel at cost $O_H(1/n)$. This proves (7) using only binomial moments and concentration.

## 4. Every colouring and a common dense model

First, for bounded kernels the probability of a fixed word on independent vertex types is Lipschitz with constant $k$ in the maximum tri norm over colours. Telescope one edge at a time. Fixing all variables outside that edge leaves only unary factors, because the pattern is linear. This explains why keeping the **three-variable** cut tests in (7) is useful.

Take a random colouring of $L$ determined by $L$ alone, in particular any adversarial choice with a deterministic tie-breaking rule. Keep the actual colours on $P$ and define $f_c^P=p^{-1}1_{P_c}$. Conditional on $L$, sampling without replacement gives
$$
                       \max_c\|f_c^P-f_c\|_{\rm tri}=o(1)          \tag{8}
$$
in probability, uniformly for each prescribed choice of colouring. For any product of three vertex signs the test on the sample is a bounded sample mean up to a deterministic bounded factor. In the Steiner case sum the six orders before sampling. The expected density uses factor $b$ instead of $n$, costing $O(1/n)$. Revealing the first $m$ elements of a uniform permutation gives a martingale for the final sample mean with increments at most $2/m$ for entries in $[-1,1]$, by swapping two possible next choices. Thus a fixed error has probability $\exp(-\Omega(m))$. Union over $q\,2^{3n}$ choices suffices. We do not union over all possible colourings.

Keep the common edges on $G\cap P$ with these colours, colouring the rest of $G$ with a spare colour. By (6), the whole change in tri norm per colour from $P$ is $o(1)$ in probability. On the good event of (7), the sampled model therefore approximates $f$ in the tri norm. Its spare mass is $o(1)$ by the constant test. Redistribute the spare probability to a fixed colour, changing all bounded model counts by $o(1)$. For every word in the original palette the count in $P$ dominates the count on common edges, hence
$$
  \frac{\#\{\text{prescribed injections in }P\}}{n^vp^k}
           \ge \mathbb E_{\mathbf x}\prod_i g_{c_i}(\mathbf x_i)-o(1)
                                                                    \tag{9}
$$
for this sampled model $g$. Here the normalized cost of changing a small **dense kernel** mass is controlled. No assumption about a small number of original sample edges carrying few copies was made.

For precision about quantifiers, choose for each coloured $L$ a minimizing probability kernel for its maximum tri distance, symmetric when appropriate. Such a kernel exists by compactness in finite dimension. For the adversarial colouring above the minimizing distance is $o(1)$ with high probability by (6)–(8). The minimizing kernel works in (9) too by the Lipschitz estimate. It is now fixed given $L$. By conditioning, with high probability in $L$ the inequalities (9) for this same kernel hold with conditional probability $1-o(1)$. Take conditional expectations of the nonnegative counts, dropping the exceptional samples. The exact conditional expectation on the left is
$$
      \frac{(m)_k}{(N)_k\,p^k n^v}\,
      \#\{\text{prescribed injections in }L\}.
$$
The coefficient is $(1+o(1))n^{k-v}$ because $T/N=b\sim n$. The right side in (9) is bounded by one, so this gives the lower bound (3) without an integrability requirement on the exceptional samples. Choosing the adversary to maximize any failure, including the distance and all the finitely many lower deficits, proves the simultaneous assertion.

If the total uncoloured injective count has the indicated upper bound, sum (3) over the finitely many words. The model sum is exactly one, so no word can have a nonvanishing surplus. For realization in the other direction, the one-colour case of the tri comparison says $\|n1_L-1\|_{\rm tri}=o(1)$. Assign any fixed finite model to the vertices with the prescribed frequencies up to rounding and colour the actual blocks independently given the assigned types. The discrepancy from that model in tri norm tends to zero, since there are finitely many type boxes on which to apply the unmarked test and the rounding error is controlled by the same sign union bound on $N$ independent variables. Apply (3) and equality to this colouring. A finite net of the model statistic vectors at fixed accuracy completes the Hausdorff assertion.

## 5. All four-block laws at seven vertices

For Latin tables use the three oriented matched squares. The total injective count of each fixed labelled pattern is at most $n^3$ since the pivot and two row vertices determine the assignment. Condition (2) holds. Hence the independent profile law applies, including [independent profiles (2)–(4)](independent-profiles.md). For fixed positive accuracy the probability of any failure under the uniform law is exponentially small on the $n^2$ scale.

For Steiner triple systems there are two linear four-block patterns on seven vertices. To see the classification, there are five excess incidences beyond degree one, and at most six intersecting pairs of blocks. Thus either there are five vertices of degree two and two singletons, or one vertex of degree three and three of degree two and three singletons. In the first case the intersection graph is $K_4$ minus an edge, with the two degree-two blocks disjoint. In the second case the three blocks meeting at the degree-three vertex form the spokes of a sail. Each meets the last block at a different vertex. Both satisfy (2). The uncoloured injective counts are at most $n^3$:

* For $K_4$ minus an edge, prescribe the common vertex of the two degree-three blocks of the intersection graph and one specified intersection on each of them. The third vertex of each of these blocks is forced. The other two blocks are then forced by pairs.
* For the sail, prescribe the ordered base triple in $n(n-1)$ ways and the common vertex of the spokes in at most $n$ ways. This forces the three spokes.

The automorphism orders are $4$ and $6$, respectively. In the first case these are exactly the independent swaps inside the two block pairs, as all intersections and singletons are then forced. In the second case all permutations of the spokes work and determine everything else. For a single mark in a symmetric kernel $F$, put $P(x,y)=\mathbb E_s F(x,y,s)$. Write $t$ for the four-hit probability in [independent profiles (2)](independent-profiles.md) and
$$
                  u=\mathbb E F(x,y,z)P(s,x)P(s,y)P(s,z).
$$
The number of unordered four-sets on exactly seven points divided by $n^3$ is therefore
$$
                    t/4+u/6+o(1)\ \ge\ \delta^6/4-o(1)            \tag{10}
$$
at actual marked fraction $\delta$. The $o(1)$ is uniform among marks, and $\delta$ differs by $o(1)$ from the model mean. One obtains at least $(1/(4q^5)-o(1))n^3$ monochromatic seven-point sets under every fixed $q$-colouring. The formula for the limiting minimum at fixed density is the infimum of $t/4+u/6$ over symmetric finite models at that density, by the two directions of §4 and marginal continuity. To adjust an actual colouring by $o(n^2)$ blocks, each fixed block has only $O(n)$ completions in each role, or use (3) and the tri norm again.

The uncoloured $K_4$ minus an edge count is $(1-o(1))n^3$. This also forces $o(n^3)$ Pasches: each Pasch realizes at least one of the forcing triples of initial choices for this pattern without yielding seven distinct points, and the choices determine all four blocks. Consequently allowing six points makes no change in these normalized laws. At $\delta=1$ the leading coefficient $5/12$ agrees with the unweighted four-block count.

## 6. Every fixed size on exactly three extra vertices

Let $k\ge2$ and take $k+1$ distinct vertices $w_0,\ldots,w_k$ forming an abstract path and two other vertices $a,b$. Use triples
$$
          \{a,w_{j-1},w_j\}\quad(j\text{ odd}),\qquad
          \{b,w_{j-1},w_j\}\quad(j\text{ even}).
$$
For Latin tables put $a,b$ in the first part, the even-indexed $w$ in the second and the odd-indexed $w$ in the third. Either parity of $k$ gives exactly $k+3$ vertices. For a sublist of $j$ edges in $c$ runs the path contributes $j+c$ vertices. If both letters occur this suffices for (2). If only one occurs and $j\ge2$, then $c=j$, which also suffices. The images of $a,b,w_0$ determine the entire ordered embedding by successive pair completions, so the injection upper bound $n^3$ holds **deterministically**, even for Steiner systems. Thus (3) gives the exact joint profile conclusion for all these paths in either model.

At mark probability $\delta$ in a dense kernel, fix $a,b$ and use the common kernel $D(y,z)=F(a,y,z)F(b,y,z)$ on every path edge. This decreases the integrand. The path integral is at least $(\mathbb E D)^k$. To verify the inequality, let $d=\mathbb E D>0$, start the path with density given by the incident degree divided by $d$, and move by $D$ divided by the current degree. Every visited marginal has that side's degree-biased distribution. Relative to the independent reference, the density of this path is the product of its $D$ entries divided by $d$ and by the degrees at the $k-1$ internal vertices. Hence the original integral equals $d$ times the expected product of those degrees. At either internal side the expected log degree is at least $\log d$ by convexity of $x\log x$. Jensen proves the bound, with $d=0$ immediate. Finally average in $a,b$ and apply Jensen twice to get the lower bound $\delta^{2k}$.

It follows that for each fixed $K,q$, on either uniform family with high probability, **after any colouring** with $q$ colours the same largest colour contains at least
$$
                (q^{-2k}-o(1))n^3
$$
ordered injective paths simultaneously for every $2\le k\le K$. A mark of density $\delta$ has the corresponding bound with $\delta^{2k}$. Divide by at most $(k+3)!$ to count unordered sets. For $k=4$ the bound of §5 is stronger. The construction certifies exact span without using a cycle repeated in the matching union. For fixed $k$ the order $n^3$ is sharp for this prescribed path, with no upper bound asserted on the total number of all possible $k$-edge shapes.

## 7. Two further consequences

For uniform Latin squares the uncoloured expectations for each fixed linear pattern are $(1+o(1))n^{v-k}$ by [Kopfová–Kwan–Montgomery–Petrova, Theorem 1.1](https://arxiv.org/pdf/2611.24564v2#page=1) on just $k$ triples. Condition (2) and (3) already supply the matching lower bound with high probability. Hence the uncoloured upper holds with high probability by nonnegativity and the expectation bound, and the full joint conclusion follows. This needs fewer fixed-size probabilities than the direct proof in [sampled patterns](sampled-patterns.md), at the price of a prefix coupling. Upper tails need not have the same quantitative rate as lower tails.

The exponent-five obstruction of [independent profiles §5](independent-profiles.md) applies also in (10). Give each vertex one of three equally likely parts and an independent uniform type in the cyclic example there. Use the unordered mark on triples meeting all parts which in part order satisfy the progression rule. The mean is $6\delta/27$ in terms of the ordered model density $\delta$. A sail cannot pass, since its three base points use all three parts and one shares a part with the spoke centre. The $K_4$ minus an edge pattern has exactly six proper part assignments: the two matched blocks sharing the pivot must use the same order of the other two parts, since otherwise the crosses are impossible. Its model value is $6/3^7$ times the common ordered value in that example. Thus the same obstruction holds, even with one symmetric kernel and both patterns counted. This does not decide the optimal exponent between five and six.
