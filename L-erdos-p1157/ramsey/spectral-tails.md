# Replacing the optimal operator norm by packing and mean-square tails

[PROOF modulo the cited local reductions and density Hales–Jewett, unrefereed]

Use the half-density regime of [odd extension](../odd-extension.md), with sign kernels $f,g,h$ on $XY,XZ,YZ$. We use the weighted triangle law of [triangle correlation §7](../triangle-correlation.md), the permutation argument in [twin quotient](../twin-quotient.md), and the class argument in [mixed twins](mixed-twins.md) or [signed quotient](../signed-quotient.md). The following extension is local to this note.

**Conclusion.** Suppose some fixed odd $j\ge5$ has $K_j(X,Z;Y)=o(1)$. Write $R$ for the mean correlation in [alternating](alternating.md).

1. If $R=1-o(1)$, then for **every** fixed radius $\sigma>0$ the maximum size of a $\sigma$-separated family of rows of $g$ is $o(n)$, and likewise for columns. We use Hamming distance modulo a global sign. Ordinary Hamming distance gives the same conclusion by using a smaller radius.
2. In particular $K_j$ has positive liminf under the spectral tail condition
$$
          \lim_{L\to\infty}\limsup_n
          \sum_{\lambda_i(g)>L/\sqrt n}\lambda_i(g)^2=0 ,
 \tag{1}
$$
where singular values are for the matrix divided by $n$. This includes $\sum_i\lambda_i(g)^4=O(1/n)$ by the bound $n\sum_i\lambda_i^4/L^2$, even when the largest singular value is not $O(n^{-1/2})$.
3. For the saturation input $R=1-o(1)$ alone, one may replace $1/\sqrt n$ in (1) by $a_n$ for $g$, and assume the corresponding condition at $b_n$ for $f$, provided $na_n^2 b_n^2=o(1)$. Thus under these two tail conditions, a separated family of linear size on just one side of $g$ suffices for positive liminf. The earlier uniform upper bound $o(1)$ on the inner products of distinct $f$ columns is another sufficient input for saturation, by [odd extension §3](../odd-extension.md) with [triangle correlation §7](../triangle-correlation.md).

All positive-liminf statements follow by passing to any subsequence with $K_j\to0$. The conclusions concern simultaneous definitions of reversed words, not boxes.

## 1. Saturation gives approximately isometric permutations

Under $R=1-o(1)$, the signs $Z_p(x,b)$ have (3) of [twin quotient](../twin-quotient.md) on red cells in mean Hamming distance. Also on uniform triangles with missing outer pairs $(a,b,c)$ one has
$$
                 Z_p(a,b)=g(p,c)
 \tag{2}
$$
with probability $1-o(1)$ over the triangle and a uniform $p$. Indeed the central red cell at the other end of the move has symbol $c$ and atom probability $O(n^{-2})$, and reversal transfers the sign. We need no multiplicity hypothesis for this implication.

Use **only** the first permutation selection in §2 of the twin note at this stage. The weights on holes are $4m(a,b,c)/n$, their projections on $(a,b)$ and $(b,c)$ are one up to $o(1)$ in mean on the holes, and (2) permits removal of all pairs failing a slowly vanishing tolerance with total weight $o(n^2)$. Trimming, matching and completing gives permutations $\Phi_b$ extending the red columns. Neither bounded clustering nor the extra nonconcentration choice in §4.1 there is needed for this first selection. By [alternating](alternating.md) or §3 of the twin note, there are sets $E_b\subset X$ with $\sum_b |X\setminus E_b|=o(n^2)$ such that
$$
 \left|\bar d(g^x,g^{x'})-\bar d(g_{\Phi_b x},g_{\Phi_b x'})\right|
 \le\epsilon_n=o(1)
 \quad\text{for all }x,x'\in E_b .
 \tag{3}
$$
Here superscripts are rows, subscripts are columns and $\bar d$ is projective Hamming distance. The two good sets $E_b,\Phi_b E_b$ play symmetric roles in (3).

## 2. A linear packing on either side suffices

Suppose there is a projectively $\sigma$-separated set of at least $\delta n$ rows along a subsequence. If starting with columns, run the argument in reverse using $\Phi_b^{-1}$. Ordinary separation also gives a projective packing of linear size, since within a projective ball of radius $\sigma/4$ at most two ordinarily $\sigma$-separated points can occur.

The projective balls of radius $\sigma/3$ at the separated rows are disjoint. Keep at least $\delta n/2$ centres $D$ whose balls each have size at most $K=\lceil 2/\delta\rceil$. For each $b$ the images of $D\cap E_b$ are at mutual distance at least $\sigma-\epsilon_n$. Their balls of radius $\sigma/6$ are disjoint and each contains at most $K$ points of $\Phi_b E_b$, by (3). Thus at most $n-|E_b|$ of these centres have a ball of size greater than $K$. Summing, all but $o(n^2)$ red edges at $D$ have output columns with ball size at most $K$. Each original pair $(x,t)$ with $G(x,t)=1$ is used exactly once. By testing the $G$ cut estimate on $D$ and the set of bad columns we conclude that only $o(n)$ columns of $g$ have a ball of radius $\sigma/6$ larger than $K$.

Greedy packing on the retained columns produces a linear separated set there. Apply the same proof in reverse, now using the red pairs entering the column centres, to get a fixed positive radius and a fixed bound on row ball sizes as well, off $o(n)$ rows. This step uses the full pair-shadow cut estimate. Near isometry on a single matching alone would not have excluded large dense clusters.

## 3. Recovering the bounded quotient, including the missing multiplicity input

For a uniform triangle the label $c$ has atom probabilities $O(1/n)$ by linearity and the $O(n)$ possible extensions of one edge. Thus, except on vanishing probability, $c$ has a projective ball of some fixed radius $r>0$ of size at most $K'$ and is within Hamming distance $r/3$ of $Z_\cdot(a,b)$ by (2). For each fixed $a,b$ there are at most $K'$ such $c$'s, by the triangle inequality. Hence triangles having such a $c$ but $m(a,b,c)<\lambda n$ number at most $K'\lambda n^3$. Since the total number is $(1/8+o(1))n^3$,
$$
      \lim_{\lambda\downarrow0}\limsup_n
      \Pr_\tau(m<\lambda n)=0 .
 \tag{4}
$$
This justifies **reselecting** the permutations as in [twin quotient §4.1](../twin-quotient.md), now with nonconcentration. The ball bounds concern $g$ itself and are unaffected by reselection. For the class partition there, use the bounded-size balls on the retained vertices only, leaving the $o(n)$ others unclassified. Discard arrows with unclassified endpoints in any given permutation, costing $o(n^2)$ entries by bijectivity. The chain and empty-interval argument uses only a fixed radius with bounded ball sizes, so applies after reducing $1/8$ to the smaller fixed radius. Closeness in (2) may be enforced at the initial tolerance as before.

These are precisely the inputs used in [signed quotient §§1–3](../signed-quotient.md). The mixed classes are ruled out by [mixed twins](mixed-twins.md), and the pure case by [twin quotient §§5–8](../twin-quotient.md). This contradiction proves conclusion 1.

## 4. Mean-square upper tails

First prove conclusion 3. For fixed $L$ split $g=g_{\rm lo}+g_{\rm hi}$ at normalized singular value $La_n$. We use the lower-tail estimate for
$$
 h(a,b,c)=\langle Z_\cdot(a,b),g_c\rangle
$$
at a uniform triangle from [triangle correlation §7](../triangle-correlation.md). Given any small exceptional probability, choose $\eta>0$ so $h\ge2\eta$ outside that probability in limsup. Then choose a fixed $L$ so $\|(g_{\rm hi})_c\|_2\le\eta$ outside another such exceptional probability. Indeed the squared column norms average to the discarded energy and $c$ has mass $O(1/n)$. Thus $h_{\rm lo}\ge\eta$ on the retained triangles. At each $a,b$,
$$
       \sum_c h_{\rm lo}(a,b,c)^2\le n L^2 a_n^2.
$$
Consequently the number of retained triangles with $m\le\lambda/a_n^2$ is at most $n^3 L^2\lambda/\eta^2$. This gives the analogue of (4) with $\lambda/a_n^2$ replacing $\lambda n$.

For $f$ split at $L'b_n$ independently. For a fixed outer triple let $S$ be its $m$ distinct internal columns. Then
$$
 \left\|\frac1m\sum_{s\in S} f_s\right\|_2^2
 \le \frac{2n(L'b_n)^2}{m}+\frac2m\sum_{s\in S}\|(f_{\rm hi})_s\|_2^2.
$$
The second term has arbitrarily small expectation for sufficiently large fixed $L'$ in limsup, by the uniform conditional preimage law and the $O(1/n)$ marginal of the internal column. On $m\ge\lambda/a_n^2$ the first term tends to zero at each fixed $L',\lambda>0$. This proves convergence of the left side to zero in probability, hence also in mean by its original bound of one. As in [odd extension §3](../odd-extension.md), the extension agrees with $g(p,c)$ when $F(p,s)=1$, while the fraction of $s\in S$ passing this test is $1/2+o(1)$ in mean. This gives (2). The central red edge has $n/4+o(n)$ valid moves in mean by common-neighbour counting and the angle flips. Reversing the step now gives $R=1-o(1)$.

For (1) use $a_n=1/\sqrt n$ and $b_n=\|f\|_{\rm op}=o(1)$, so conclusion 3 gives saturation. To see the required packing, take $L$ so that at least half the columns have discarded norm at most $1/4$. For any unit vector $w$, a retained column in its projective Hamming ball of radius $1/8$ (for sign centres) has low-part inner product of absolute value at least $1/2$. The sum of squares is at most $L^2$ by the low operator norm. Thus at most $4L^2$ retained columns lie in such a ball, and greedy packing produces a linear separated set. Conclusion 1 finishes the proof.
