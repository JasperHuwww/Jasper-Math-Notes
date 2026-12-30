# Even and odd returns at the half-density borderline

**Update.** [Reverse words](reverse-words.md) treats the one-row projection and a six-cycle parity obstruction. [Centred returns §6](centred-returns.md) gives four separate bounds after removing the lower-coordinate contributions.

[PROOF, local draft] Assume tripartite linear systems as in §7 of [half-cap.md](half-cap.md), with all parts of size $n$, $(1/2+o(1))n^2$ edges and $o(n^3)$ configurations on at most seven vertices. The statements below apply in every orientation. They sharpen [partial-trace.md](partial-trace.md) at the borderline and also record the different scales that prevent a direct contradiction.

## 1. Sparse odd returns

Fix a symbol orientation. Let $F(a,c)$ be the row-column occupancy, $S=2F-1$, and $M_s$ the partial matching from rows to columns for symbol $s$. Define
$$
T_s(a,c)=(M_s^{-1}(c),M_s(a)),\qquad A=\frac1n\sum_s T_s
$$
on the entire cell space, with undefined moves acting by zero and operators acting by pullback. Every move is a partial involution. The matrix of $nA$ is a symmetric zero-one matrix, loops included, because the two cells determine at most one symbol. There are $o(n^3)$ ordered steps on which $S$ fails to flip, by §7 of the half-cap argument. Denote this number by $E$.

For every fixed odd $l\ge3$,
$$
0\le \operatorname{tr} A^l \le l E/n^2=o(n).
\tag{1}
$$
Every odd return contains an exceptional step, which can be rotated to the start in at most $l$ ways. Fixing this step leaves at most $n^{l-2}$ choices, because the last step has its endpoints prescribed. The unnormalized count is $n^l\operatorname{tr} A^l$.

At $l=3$ this excludes a positive density on the $n^4$ scale of the six triples
$$
(x_i,y_j,z_k)\qquad \{i,j,k\}=\{1,2,3\} .
\tag{2}
$$
Indeed consecutive cells $(x_i,y_i),(x_j,y_j)$ are linked by the move $z_k$. This uses the ordered labelling of the three positions, without dividing by automorphisms. An identification of two of the rows forces equality of the corresponding columns by the common move, and a repeated cell in a 3-cycle forces a loop. Such degeneracies need not be subtracted in (1). Notice that the absence of (2) at the $n^4$ scale does not exclude order $n^3$ copies.

A version on the latter scale uses an additional hypothesis. For each fixed $l$ let $C_l(e)$ count closed $l$-walks starting with an ordered step $e$. If $C_l(e)/n^{l-3}$ is uniformly integrable on ordered steps with mass $n^{-3}$ each, (1) improves to $\operatorname{tr} A^l=o(1)$ for odd $l$. Indeed summing this rescaled count over the exceptional steps bounds the trace divided by $l$. In particular a positive trace at that scale requires concentration at large multiplicities. Uniform integrability at this scale is an extra condition.

## 2. Simultaneous moves on a rectangular array

For fixed positive integers $a,b$ let $\mathcal X_{a,b}$ be the ordered choices of $a$ distinct rows and $b$ distinct columns, with uniform measure. Put
$$
D_{a,b}=(n)_a(n)_b,\qquad \beta_{a,b}=2^{-(a+b)} .
$$
For each $s$ the partial bijection between $\mathcal X_{a,b}$ and $\mathcal X_{b,a}$ sends $(X,Y)$ to $(M_s^{-1}(Y),M_s(X))$ coordinatewise. Write $W_{a,b}$ for the average pullback, so $W_{a,b}^*=W_{b,a}$. Let $H(X,Y)$ be the $a\times b$ sign matrix of the indicated subrectangle, and let $\mathcal V_{a,b}$ consist of functions of $H$.

**Claim.** The law of $H$ is asymptotically uniform on the $2^{ab}$ matrices. For every fixed function $h$ on the $b\times a$ sign matrices one has
$$
\big\| W_{a,b}(h\circ H) - \beta_{a,b}\,h(-H^t)\big\|_2=o(1).
\tag{3}
$$
On the left the input uses the reversed rectangle shape. The estimate is uniform over bounded tests at fixed $a,b$.

The first assertion follows by telescoping each entry indicator of a prescribed pattern against the constant $1/2$, using the cut estimate on $F$. With the other variables fixed, all remaining factors split into a product of one function at each endpoint of that entry. Sampling without replacement changes probabilities by $O_{a,b}(1/n)$.

For the second assertion let $p(X,Y)$ be the proportion of symbols for which the move is defined. The first and second moments of $p$ are $\beta_{a,b}+o(1)$ and $\beta_{a,b}^2+o(1)$. Indeed they count all the required row-symbol and column-symbol incidences with one and two symbols respectively, and the same cut telescoping works on the other two shadows. The possible repeat of two sampled symbols costs $O(1/n)$. Thus $p=\beta_{a,b}+o_{L^2}(1)$. Over uniform rectangles and a uniform symbol the probability of a defined move containing an exceptional entry is at most $ab E/n^3=o(1)$. Otherwise all $ab$ entries change sign and the array transposes. Taking the conditional average proves (3).

## 3. Multiplicity and cyclically reduced even words

With $q=2^{ab}$ the operator $W_{a,b}$ has at least $q$ singular values at least $\beta_{a,b}-o(1)$. For $a=b=k$ it has at least $2^{k^2-1}$ eigenvalues on each side of the interval
$$
[-2^{-2k}+o(1),\ 2^{-2k}-o(1)] .
$$
More precisely at least that many eigenvalues approach each of $\pm 2^{-2k}$, counting multiplicity in shrinking neighbourhoods. Indeed the pattern indicators, scaled by $\sqrt q$, are asymptotically orthonormal. Equation (3) and its adjoint put them in the approximate eigenspace of $W_{a,b}W_{a,b}^*$ at $\beta_{a,b}^2$. At square shape, $H\mapsto-H^t$ has only two-cycles, since it flips every diagonal sign. The normalized sums and differences of paired indicators give the claimed approximate eigenspaces. For each approximate subspace, a spectral window whose width tends to zero more slowly than its residual norm must have at least its dimension, by orthogonal projection.

Let $D_{2l}^{a,b}$ be the count of returns on $\mathcal X_{a,b}$ for ordered symbol words of length $2l$ with neighbouring symbols distinct cyclically, including the last and first. For fixed $l>a+b$,
$$
\liminf n^{-2l}D_{2l}^{a,b} \ \ge\ 2^{ab}\,2^{-2l(a+b)} .
\tag{4}
$$
In fact write $T=\operatorname{tr}(W_{a,b}W_{a,b}^*)^l$. Its liminf is at least the displayed right side. The normalized contribution of repeated neighbours is at most
$$
\frac{2l}n\,\operatorname{tr}(W_{a,b}W_{a,b}^*)^{l-1}
\ \le\ \frac{2l}n D_{a,b}^{1/l}T^{1-1/l}=o(T).
$$
Two identical consecutive moves compose to an indicator projection, bounded entrywise by the identity. All other matrices are nonnegative, and if the start shape changes under cyclic rotation, the two even traces coincide by singular values. This proves (4). In particular $a=b=2,l=5$ forces at least **sixteen** times the constant-mode baseline in the two-cell count.

Equivalently, if $r(w),c(w)$ count the distinct possible starts of a returning single row and single column track for the same word $w$, using the two opposite orientations, then
$$
D_{2l}^{a,b}=\sum_{w\ {\rm cyclically\ reduced}} (r(w))_a (c(w))_b .
$$
Defined partial bijections preserve distinctness. This is a joint factorial-moment constraint, not a lower bound asserting many returns for most words.

## 4. Limits

At $a=b=1$ the even lower bound is on the constant trace scale, whereas the unconditional upper bound in (1) only saves over the scale $n$. An almost bipartite graph can have large even traces with small odd traces. Also the number of approximate modes in §3 is a constant for each fixed shape, not proportional to $n$. None of these estimates alone yields a contradiction or an approximate group piece.
