# Colour transfer for a rounded matching with bounded pair completion sums

[PROOF, provisional, priority independent review] We combine the simplex iteration of [random Steiner descent §5](random-steiner-descent.md) with a list of sampled completion functions. The linear input is [product nibble §6](product-nibble.md). The additive concentration method is related to [crossing catalogue](../crossing-catalogue.md) and [round 7, track 03](../literature/round7/03-packing.md). The extra point here is the uniformity over a colouring chosen **after** the matching. Tests can involve four actual positions of the same matching.

## 1. An abstract statement

Take $n^{O(1)}$ indexed candidates $e$ and a class $\mathcal B$ of nonnegative weight arrays on them of total at most $C n^2$, closed downwards. Regard $w\in\mathcal B$ as a reference and $u\in\mathcal B$ as the indicator of the chosen matching. Suppose one can choose $u$ to satisfy
$$
           \sup_f n^{-2}\left|\sum_e(u_e-w_e) f(e)\right|=o(1)    \tag{1}
$$
for any prescribed family of $\exp(o(n^2))$ tests of modulus at most one. The choice can depend on the family. For bounded-rank fractional matchings with $O(n^2)$ vertices, pair loads $o(1)$ and edge sizes at least two this is available by product nibble. In that case $\mathcal B$ can be all arrays of vertex loads at most one.

Give in advance at most $\exp(o(n^2))$ real tensors $A$ of arities $2\le l\le k$ for fixed $k$. For every slot $i$ and every two different slots $i,j$, assume the following bounds with the same $C$ after enlargement:
$$
 \begin{split}
 \sup_{e_i}\sum_{(e_h)_{h\ne i}}|A(e_1,\ldots,e_l)|\prod_{h\ne i} b_h(e_h)
       &\le Cn,\\
 \sup_{e_i,e_j}\sum_{(e_h)_{h\ne i,j}}|A(e_1,\ldots,e_l)|
                               \prod_{h\ne i,j} b_h(e_h)&\le C.
 \end{split}                                                     \tag{2}
$$
The first bound is for arbitrary $b_h\in\mathcal B$. For the proof below we also require the second bound with **any additional slots fixed**, omitting their weights. The candidates in pinned slots are arbitrary, including repetitions. The bounds are on sums of absolute values.

Fix any finite palette with optional blank. There exists a choice of $u$ such that for **every** colouring on its support, a single probability vector $F(e)$ per candidate works for all tensors and all colour words. With $\mu_i(e)=u_e 1_{\{\text{colour}(e)=i\}}$ and $\nu_i(e)=w_e F_i(e)$ we have
$$
   \sup_{A,I}\frac1{n^3}\left|
      \sum_{e_1,\ldots,e_l} A(e_1,\ldots,e_l)
        \left(\prod_{h=1}^l\mu_{I_h}(e_h)-\prod_{h=1}^l\nu_{I_h}(e_h)\right)
                        \right|=o(1).                            \tag{3}
$$
We can include an arbitrary prescribed $\exp(o(n^2))$ bounded linear tests on every colour at scale $n^2$. The reverse also holds for this same $u$, from any prescribed $F$ to some colouring. We require (1) only on a deterministic enlarged test list. In particular with the nibble these properties hold with probability tending to one. Any fixed palette size can be included simultaneously by taking a slow diagonal.

## 2. Short descriptions of completion functions

Fix $A$ and one slot $i$. Given any $b_h\in\mathcal B$ on all remaining slots, form
$$
 D(e_i)=\frac1n\sum_{(e_h)_{h\ne i}} A(e_1,\ldots,e_l)
                                      \prod_{h\ne i} b_h(e_h).
$$
It is bounded by $C$. There is a deterministic list of size $\exp(o(n^2))$ from which some $D'$ approximates it with
$$
         \frac1{n^2}\sum_e (u_e+w_e)|D(e)-D'(e)|=o(1).             \tag{4}
$$
The list is independent of $u$ and the $b_h$. The choice from it can use all of them.

For each remaining slot independently, make $m=\lceil n^{2-1/(2(k-1))}\rceil$ independent draws with law $b_h/(Cn^2)$ padded by a null symbol on which the tensor vanishes. Replace each array by $Cn^2/m$ times the sample counts. The resulting untrimmed function is unbiased. For its pointwise variance expand the square by pairs of sample index tuples. Pairs with no shared index in the same slot have zero covariance. For a nonempty exact set $S$ of shared slots their fraction is at most $m^{-|S|}$. In the product of the two evaluations, replacing two independent draws by the common draw produces a factor $(Cn^2)^{|S|}$ and one weight for each shared coordinate. After summation the remaining absolute integral is at most $C^2 n$, since with the shared slots fixed the second copy has sum at most $C$ and the first has sum at most $Cn$ when those slots are summed back. Consequently the variance is at most
$$
                  \frac{C^2}{n}
                    \sum_{S\ne\varnothing}(Cn^2/m)^{|S|}
                         =O_{C,k}(n^{-1/2}).
$$
The normalization $1/n^2$ inside this variance comes from squaring the definition of $D$. Clipping to $[-C,C]$ cannot increase the error. Cauchy and expectation give (4). All possible sample lists cost $O_k(m\log n)=o(n^2)$ in log cardinality, including the null symbol. Take the union over tensors and slots. This approximation works even when an actual colouring determines the input arrays.

## 3. One simultaneous colour field

Normalize the listed functions to modulus at most one, including the prescribed linear tests. For a fixed tolerance $\eta>0$, start from the constant uniform colour field. In the forward direction use inner product with weights $u_e/n^2$ and let $f$ be the actual colour vectors. If a listed test $D'$ has discrepancy greater than $\eta$ against $f_i-F_i$ in some colour, add $\pm(\eta/C)D'$ to coordinate $i$ of the field with the appropriate sign. At every candidate project the resulting vector back to the probability simplex in Euclidean norm. The integrated squared distance to $f$ decreases by at least $\eta^2/C$ because projection cannot increase distance to a point of the simplex. The starting integral is at most $2C$. Thus every possible terminal field is in a deterministic family of log size $o(n^2)$ for fixed $\eta$.

In (1) use the products of all those fields' coordinates with all listed tests, as well as the tests alone. At termination $\mu_i-\nu_i$ has discrepancy at most $\eta+o(1)$ against each normalized listed test in $n^2$ units. By (4) and $|\mu_i-\nu_i|\le u+w$ this holds with $O_C(\eta)+o(1)$ for every completion function. Telescope the $l$ slots of (3) one at a time, using the other actual or fractional colour arrays as the $b_h$. This proves (3) at that error. Let $\eta$ tend to zero slowly. Equivalently include the lists for a slowly growing finite set of accuracies in a single application of (1). All list choices for (1) precede the matching.

## 4. Reverse direction

Start with any prescribed field and do the same approximation under $w_e/n^2$ with that field as target. This gives another field on the actual support whose weighted products on $u$ approximate all the prescribed statistics, by (1), (4) and the same telescoping. Colour independently on that support using its probabilities. In the product statistic only repeated candidates can produce a bias. Their absolute contribution is $O(n^2)$ by fixing two equal slots, using (2) and summing over at most $Cn^2$ actual candidates. Changing one colour costs $O_k(Cn)$ by (2), and costs at most one for a linear test. Bounded-difference concentration therefore has tails $\exp(-\Omega(n^2))$ at fixed positive normalized error. For example expose the independent colours, use the martingale exponential bound from product nibble §6 after scaling the differences to be bounded by one, and use the number of draws in place of the sum of probabilities. The union bound gives the required colouring. This last existence argument is run separately for each prescribed field, with no union bound over the fields.

## 5. Scope

Both directions compare colour profiles at scales $n^3$ and $n^2$. Neither direction decides existence at a count of one. A density statement about one actual colour class requires a lower bound for **all** relevant subweights of $w$. The second condition in (2) cannot generally be checked solely on a single choice of fractional weights, because the telescoping uses mixtures with the actual matching.

## 6. Other mass scales

For $L=n^t$ with any fixed $t\ge2$ replace $n^2$ by $L$ everywhere it denotes the total mass, linear discrepancy scale, logarithmic list budget or support bound, and replace $n^3$ by $nL$ in the conclusion. Leave (2) unchanged. In §2 take $m=\lceil L n^{-1/(2(k-1))}\rceil$ and use $CL$ in the sampling normalization. The variance bound is $O(n^{-1}\sum_{S\ne\varnothing}(CL/m)^{|S|})$ and $m\log n=o(L)$. The simplex iteration is unchanged after normalizing by $L$. In §4 there are $O(L)$ colour draws with each difference $O(n)$, giving exponent $\Omega(L)$ at error proportional to $nL$. The same proof applies when (1) holds with high probability for a given random $u$, since the final list is deterministic.

## 7. A weaker mixed completion hypothesis after discarding rare pairs

Here $L=n^t$ and $\lambda=u+w$. Assume $O(L)$ total mass. It suffices that the one-pin bound $Cn$ holds with all remaining arrays equal to $\lambda$, and there is a tensor $A^0$ obtained by deleting entries of $A$ (possibly depending on $u$) such that, uniformly over the prescribed tensors,
$$
 \sum_{e_1,\ldots,e_l}|A-A^0|\prod_h\lambda(e_h)=o(nL).
$$
For each set of at least two fixed slots require the sum for $|A^0|$ with all unpinned weights $\lambda$ to be at most $C n^{1-\gamma}$, for some fixed $0<\gamma\le1$. In this application each actual slot array in telescoping is dominated by $\lambda$. The statements can all hold with probability tending to one.

Use $m=\lceil L n^{-\gamma/(2(k-1))}\rceil$ samples per remaining slot. In the variance calculation of §2 on the **truncated** tensor the bound becomes $O(n^{-\gamma}\sum_{S\ne\varnothing}(CL/m)^{|S|})=O(n^{-\gamma/2})$. For the discarded terms, the expectation of the absolute sampling contribution integrated against $\lambda/L$ is $o(1)$ by the deletion estimate and the normalization $1/n$. The same holds for their true contribution. Consequently the sampled function computed from the **original** tensor and then clipped gives (4) at scale $L$. This distinction keeps the list deterministic even if the cutoff depends on the realized design. In the reverse direction repeated candidates on the truncated tensor cost $O(n^{1-\gamma}L)$, with the remaining cost covered by deletion. All other steps are unchanged.
