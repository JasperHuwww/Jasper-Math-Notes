# Paying for the average defect fraction

[CANDIDATE PROOF, higher priority for independent review] This is a more general version of [sparse defects §4](sparse-defects.md), via [biased slices](biased-slices.md). It uses the same external input through [defect projection](defect-projection.md). Bounded total **maximum** degrees are no longer required. The maximum **individual** degree rate must still tend to zero.

## 1. Statement

Let $V=\prod V_i$ with $V_i$ finite binary vector spaces of orders $q_i$, total order $N$. Let $E\subset V^3$ have size at least $\eta N^2$, with no two triples sharing two coordinates. For the distinct defect triples $D_i$ at each projected site, meaning those with $s_i\ne r_i+c_i$, define
$$
     \theta_i=|D_i|/q_i^2,\qquad
     \gamma_i=\max_{\text{one letter in any part}}
                      \#\{\text{incident triples of }D_i\}/q_i .
$$
Suppose $\sum\theta_i\le B$ and $\max\gamma_i\to0$. Then the candidate gives $\Omega_{\eta,B}(N^3)$ ordered matched rectangles in any specified orientation. The number of factors, sizes and $\sum\gamma_i$ are unrestricted. Defect triples are counted on the projected support, not with multiplicity of the preimages in $E$.

For example, on punctured binary spaces of order $q_i-1$ replace the projective system on a **single** punctured subspace of order before puncturing $\sqrt{q_i}$ by any Steiner system on that set. Even including every diagonal triple the defect count is at most $2q_i$ and maximum degree at most $\sqrt{q_i}$. With a common square binary order $q$ and $q$ factors the new criterion applies. The sum of the maximum rates can be of order $\sqrt q$, for instance by putting the inversion filling of [line products §7](line-products.md) on the subspace using inversion in the field of order $\sqrt q$ itself. This changes every distinct pair there except possibly at two ratios. The punctured product still has order comparable to $N$. This example does not need the bounded-field transfer of line products.

## 2. Bounded numbers of defective sites

Write $b=\sum\theta_i$. The total number of possible triples with exactly $k$ defective sites is at most
$$
         N^2\sum_{|J|=k}\prod_{i\in J}\theta_i
                    \le N^2 b^k/k!.
$$
Thus on a contradicting sequence one may restrict to a fixed $k$ carrying $\eta' N^2$ or more triples for some $\eta'>0$ depending only on $\eta,B$. If $k=0$ use the ordinary binary additive square theorem, or the empty mask case of sparse defects. Otherwise $b$ is bounded below.

Draw $k$ independent sites with probabilities $p_i=\theta_i/b$, omitting zero weights, conditioned on being distinct. Use their ordered list as mask, with repetitions in the list of sites forbidden. At a selected site draw a uniform triple of $D_i$, independently over the sites. Elsewhere use a uniform additive triple. Denote this reference law by $\nu$. For each of the three letters, the weights of [biased slices §1](biased-slices.md) satisfy
$$
         w_i(t)=p_i q_i\Pr_{\rm private}(t\mid i)
             \le\gamma_i/b=o(1)
$$
uniformly. The same holds for any observation of the form $(w,w+t)$ or $(w,t)$ with $w$ independent uniform on $V_i$, relative to the uniform pair. Translation by a fixed word is harmless. No such assertion is needed for the joint pair of private inputs.

For every retained triple $e$ the mass after forgetting the private data is exactly
$$
        \nu(e)=\frac{k!}{b^k\Pr(\text{distinct})}\,N^{-2}.
$$
Indeed the mask of a retained triple is forced up to ordering. Thus for a fixed sufficiently large $C$ the mark $f=1_E/(CN^2\nu(e))$ on the retained triples, zero otherwise, is bounded by one and has mean at least $\eta'/C$. The outer mark $F$ is the indicator of their occupied row-column pairs, giving (1) of sparse defects by pair uniqueness.

## 3. The joint measure and the correct normalization

The symbol need not be exactly uniform. Instead use the unnormalized measure on two reference triples given by
$$
                N\,1_{s=s'}\,d\nu\,d\nu'.                       \tag{1}
$$
Under $f(B')f(C')$ each ordered marked matching of symbols still has mass exactly $1/(C^2 N^3)$. By biased slices §1 the density of the symbol under $\nu$ relative to uniform tends to one in $L^2$, so (1) has total mass $1+o(1)$. On disjoint masks the measure is exactly the independent private data and the sampling table [sparse defects (4)](sparse-defects.md), since one of the symbol letters at every site is then free and uniform. Independent masks miss each other with probability $1-o(1)$. By nonnegativity all intersections hence have total mass $o(1)$ in (1). Discard them. A middle retains its original marginal up to $o(1)$ in total variation, since the free pair at the other mask has the biased law $(w,w+t)$ with $t$ a private symbol, averaged over that mask. This is biased slices §1 uniformly given its own private data. For an outer, the two biased restrictions are $(w,b)$ and $(a',w+d')$ in the notation of the table. These have the allowed single-letter weights, so the pair marginal is uniform up to $o(1)$ in total variation. This suffices for the limiting Hilbert spaces and the continuity of the four-field integral.

## 4. Checking the projection with these measures

The projection remains precisely [defect projection (1)](defect-projection.md). We list all changes required by the biased letters.

1. In §1 there the residual over a private section has vanishing mean box eighth moment by the same inverse theorem. For an outer the extra pairs are the two bounded lists of draws in §3 above. For a middle they are the single additional list with weight on the sum of its inputs. Apply [biased slices (1)](biased-slices.md) to keep the residual moment small, and then the additive Cauchy bound. Conditioning on disjointness throughout changes any bounded average by $o(1)$. One may work with the independent private labels and the disjointness indicator.
2. In §2 the bounded-rank identities are pointwise. The further mask misses any given fixed minor off the first mask with probability $1-o(1)$ since $k$ is fixed and $\max p_i=o(1)$. The private-set projection is taken in the actual private measure.
3. In §3 of defect projection use [biased slices (3)](biased-slices.md) for the common middle symbol. Its private data are completed conditionally on the symbol letters, exactly as allowed there. For rows and columns the common outer partner has no private data and the extra freeze at the opposite mask is actually uniform. For instance $x_J=w$, $v_J=w+d$, while $u_K=w$, $y_K=w+d'$. The word Hilbert marginal for the given middle before any extra freeze is its own biased draw completed uniformly outside its mask. Thus the orthogonal residual has the required vanishing supremum by optimizing the scalar and frequency in this marginal. The single-section Parseval argument is unchanged.
4. In §4 the two-anchor argument uses the independent private labels before negligible intersections. All five words on the frozen positions consist of two disjoint lists with either a uniform letter or a single biased letter in each draw. Apply biased slices (1) with two directions for the Fourier errors, both in the matched calculation and the single-cell orthogonality check. Nothing else used a uniform law on private letters.

This establishes the projected zero identity of [defect return (1)](defect-return.md) in any supposed counterexample.

## 5. Checking the return with these measures

The label construction in defect return §1 uses the present private law. Here are all changes in the distributional arguments.

* In a single reference triple, given its private data the two inputs are independent on the complement. Their unary tests have means within $o(1)$ in mean absolute error of the uniform means by biased slices §1. Hence $R,C,Y$ have product law in the limit. The marginal of the symbol tends to uniform in total variation, so the frequency list and conditional sampler computed on uniform words still apply. In the proof with Fourier residuals, the private symbol letter uses the allowed biased weight, both for the single and double list. Apply biased slices (1) with two directions. All diverging-rank and Haar assertions use only surviving minors and fixed values on the frozen sites.
* In the disjoint experiment $z$ is still uniform **given both private data**. At fixed $p=z+j$ the forced row letters are $p_J+b$ and $a'$ in the first side, and at fixed $p'=z+k$ they are $a,b'$ with the latter translated by $p'_K$ on the second side. Both are lists of allowed biased draws, uniformly in the chosen shift. Apply the absolute conditional mean assertion of biased slices §1 to the row test depending just on the row and its corresponding $p$ or $p'$, after dropping all other bounded factors. This proves the independent-side comparison of defect return §3. After the comparison the pair in each single side is exactly uniform in the alternative experiment. The Haar independence under the old law in defect return (4) still holds by the conditional fixed-minor proof.
* Both tilts now use the same limiting laws as in defect return §4. In §5 there, fresh derivative frequencies are computed using the new private law. The old data need satisfy just the recorded constraints. The Fourier square bound for fresh frequencies is under the alternative **uniform pair** law, never under a conditional law of a biased private draw.
* Thus the two weighted measures in defect return (11) are mutually singular. Domination from §2 contradicts this because the first has positive mass.

This completes the candidate deduction in §1. All estimates are qualitative at fixed $k$. The tail argument selected $k$ before drawing any private data, so no uniformity as $k$ grows is required.

## 6. Consequence for Steiner products

Let the actual orders be $b_i=q_i-1$ with $b_*\to\infty$ as in [defect seven §1](defect-seven.md). Use its $\theta_i,\gamma_i$ now relative to the actual orders. At bounded $\sum\theta_i$ one has $\sum 1/b_i$ bounded by the diagonal contribution, hence the punctured product has order at least a constant times the full product. The rates of §1 here are at most the rates in the punctured system. Thus at $\max\gamma_i=o(1)$ and bounded $\sum\theta_i$ the candidate establishes the ordered matched input of defect seven and hence both sharp thresholds there. No homogeneity of the fillings is required. At unbounded total defect fraction the bounded-$k$ extraction may fail. The separate [line products](line-products.md) method covers that possibility only with its additional structure.
