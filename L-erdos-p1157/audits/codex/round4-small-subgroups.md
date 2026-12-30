# Small abelian subgroups can still give almost uniform steps

**Local hand proof for independent review.** This addresses the whole-support assertion in [Track 1 §3](../../literature/round4/track1-group-squares.md). It gives a counterexample to the proposed obstruction and a positive case of the square-counting problem. No claim of priority. The argument does not concern all groups of class two.

## Statement

Fix an odd prime $p$. For integers $k\to\infty$ there are groups $G$ of order $N=p^{k^2+k}$, nilpotency class two and exponent $p$, with the following simultaneous properties.

1. Every abelian subgroup has order at most $p^{5k}=\exp(O_p(\sqrt{\log N}))$.
2. There is a distribution on abelian subgroups such that a uniform element of the sampled subgroup has law $o(1)$ in total variation from the uniform law on $G$.
3. For each fixed $\delta>0$, every subset of $G^2$ of density at least $\delta$ contains $\Omega_\delta(N^3)$ distinct matched squares on exactly seven vertices in the table $L(x,y)=yx^{-1}$. In particular this gives the same order within one colour of a fixed palette on such a subset, with a constant depending also on the palette.

In fact the first two conclusions hold with probability tending to one in the random model below. The third uses only the finite abelian input of [abelian steps §1](../../abelian-steps.md), reviewed in [A1](round4-groups.md). The uniformity over subsets is important. The subgroup law is fixed before a subset is chosen.

## 1. Random alternating map and abelian subgroups

Let $m=k^2$, $V=\mathbb F_p^m$, $Z=\mathbb F_p^k$. Choose a uniformly random linear map $\beta:\bigwedge^2 V\to Z$. Write $\beta(x,y)$ for $\beta(x\wedge y)$. Put
$$
 (x,z)(y,w)=(x+y,z+w+\tfrac12\beta(x,y)).
$$
Bilinearity gives associativity, negation gives the inverse, and the commutator is $(0,\beta(x,y))$ in the convention $aba^{-1}b^{-1}$. The powers are scalar multiples, so the exponent is $p$. The commutator is central. An abelian subgroup projects to a subspace on which $\beta$ vanishes. Conversely the full preimage of any such subspace is abelian.

For any fixed $r$-dimensional subspace $U$, the probability of vanishing on $\bigwedge^2 U$ is $p^{-k\binom r2}$. Indeed a basis of that exterior square extends to one of the full domain. There are at most $p^{mr}$ subspaces by counting spanning tuples. At $r=4k$, the probability of any such subspace is bounded by
$$
 p^{mr-k\binom r2}=p^{-4k^3+2k^2}=o(1).
$$
A larger isotropic space would contain one of dimension $4k$. This proves property 1, since the kernel of projection into $V$ has size $p^k$. On this event the group is nonabelian for large $k$ and hence has class exactly two.

## 2. Distribution of the first vector of an isotropic frame

Let $t=\lfloor k^{1/4}\rfloor$. A frame is an ordered independent $t$-tuple in $V$. Write
$$
 \rho=p^{-k\binom t2}.
$$
For each $x\ne0$, let $P_x(\beta)$ be the fraction of all frames with first vector $x$ on whose span $\beta$ vanishes. Its expectation over $\beta$ equals $\rho$. The fraction is defined with the denominator counting **all** such frames.

Take two independent uniform frames starting at $x$, with spans $U,U'$. With probability at least $1-b$ their intersection is exactly the line of $x$, where
$$
 b=\frac{(p^{t-1}-1)^2}{p^{m-1}-1}.
$$
Indeed, in $V/\langle x\rangle$ their images are independent uniform $(t-1)$-spaces. At fixed first space the expected number of nonzero vectors in the intersection equals $b$. Markov gives the assertion.

If $U\cap U'=\langle x\rangle$, then $\bigwedge^2 U$ and $\bigwedge^2 U'$ are disjoint as vector subspaces except at zero. Extend $x$ by a basis for each complement. Their union with $x$ is independent, and its distinct wedge pairs are independent. The two sets of pairs share none. Thus the restrictions of the random map are independent, with joint vanishing probability $\rho^2$. For the exceptional pairs the joint probability is at most $\rho$. Consequently
$$
 E_\beta P_x^2\le\rho^2+b\rho,\qquad
 E_\beta (P_x/\rho-1)^2\le b/\rho=o(1).
$$
The last estimate follows from $2t-m+O(1)+k\binom t2=-k^2+O(k^{3/2})$. No independence across different values of $x$ is required.

Cauchy and Markov show that, with probability tending to one,
$$
 \varepsilon_\beta=E_{x\ne0}|P_x/\rho-1|=o(1).
$$
For instance use the threshold $(b/\rho)^{1/4}$. Intersect this high-probability event with the event of §1. From now on fix a map in their intersection.

All first-vector denominators are equal by linear transitivity. Therefore a uniformly chosen isotropic frame has first-vector law with density $P_x/\bar P$ relative to uniform nonzero vectors, where $\bar P=E_{x\ne0}P_x\ge\rho(1-\varepsilon_\beta)>0$. The total variation distance is at most $\varepsilon_\beta/(1-\varepsilon_\beta)$. This division takes place **after** the relative second moment estimate. An absolute error of $o(1)$ on $P_x$ would not suffice.

## 3. Uniform in the sampled subgroup

Take a uniform isotropic frame $(v_1,\ldots,v_t)$ and its abelian subgroup $H=\operatorname{span}(v_1,\ldots,v_t)\times Z$. A uniform element is obtained using independent uniform coefficients $a\in\mathbb F_p^t$ and a fresh uniform element of $Z$. For **each fixed** nonzero $a$, the law of $\sum a_i v_i$ is the law of $v_1$. Right multiplication of the frame matrix by a fixed invertible matrix with first column $a$ permutes the set of isotropic frames. This does not require the automorphism group of the fixed alternating map to act transitively on $V$.

The zero coefficient has probability $p^{-t}$. A uniform vector of $V$ equals zero with probability $p^{-m}$. Taking the product with the independent uniform central coordinate preserves total variation. Hence the step law $\nu$ satisfies
$$
 \|\nu-U_G\|_{\rm TV}\le p^{-t}+p^{-m}
             +\frac{\varepsilon_\beta}{1-\varepsilon_\beta}=o(1).
$$
This proves property 2 and implies the uniform-integrability condition of abelian steps (3). For $A>1$, on $S=\{g:\nu(g)>A/N\}$ we have $\nu(S)\le \|\nu-U_G\|_{\rm TV}/(1-1/A)$. In particular no pointwise upper bound on the central atoms is required.

## 4. Counting and the obstruction it refutes

For $S\subset G^2$ let $B(g)$ be the probability over independent uniform $x,y$ that all four cells $(x,y),(xg,y),(x,yg^{-1}),(xg,yg^{-1})$ belong to $S$. At fixed $H$ split both starts into left cosets of $H$. A fraction at least $\delta/2$ of pairs of cosets have density at least $\delta/2$. Within each such pair apply the abelian square count, including the identity. Its positive constant depends only on $\delta$. Thus $E_\nu B\ge c_\delta$ for some uniform $c_\delta>0$. Since $0\le B\le1$,
$$
 E_{U_G} B\ge c_\delta-\|\nu-U_G\|_{\rm TV}.
$$
Removing $g=1$ costs at most $1/N$. All other steps have order $p>2$, so the three entries $yx^{-1},yg^{-1}x^{-1},yg^{-2}x^{-1}$ are distinct. There are two row vertices and two column vertices. Each unordered set has at most a constant number of ordered descriptions, proving property 3.

For these same groups a product of abelian subgroups covering $G$ needs at least $(k^2+k)/(5k)$ factors. Thus a bounded product of abelian subgroups fails, while a **mixture** of uniform subgroup laws succeeds. This contradicts the inference based only on bounding the size of every abelian subgroup. It does not assert anything about a particular published extremal construction without verifying its distribution of isotropic subspaces.

## 5. Checks and limits

A finite sanity check used $p=3$, dimension four and a two-dimensional centre, with 12 maps generated using Python's Random seed 115704 and lexicographic wedge pairs. Among 6,240 ordered independent pairs per map, 8,496 pairs in total were isotropic. Across the 96 nonzero-coefficient tests the histograms agreed with the first-vector histogram exactly. This checks the change of basis and zero mass calculation, not the asymptotic probability estimate. The proof of the latter is §2. No deterministic general class-two theorem follows from this random-map argument.
