# Selection on a single matching and full capture of the label spectrum

[PROOF, provisional hand proof] Under local saturation, the selectors of [joint faces](joint-faces.md) give vanishing spectral tails for the actual label signs and every fixed product degree. This strengthens the positive projection in [comparison traces (3)](comparison-traces.md). The argument needs one selector per independent probe. It does not need conditional independence of the two selectors at one probe.

## 1. Statement

Use the half regime, $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Take sets $I,J$ of positive lower densities with $\mathbb E_{I\times J}D=1/2+o(1)$. On this rectangle use $q_s(k)=2D(s,k)-1$. Use an arbitrary dense mark $B$ of actual cells $(y,k,z)$ with label $k\in J$. Put
$$
      d_B(k)=n^{-1}\#\{y:(y,k,P_k y)\in B\},\quad
      K_\eta=\{k:d_B(k)\ge\eta\}.
$$
Write $\tau_B$ for the smaller of the two crossed fourth traces in comparison traces (1). Thus $\tau_B=o(n)$. Give the label axis $k$ the uniform measure on the full part $Y$. Give $s$ the uniform measure on $I$.

Fix $\eta>0$ and $h\ge1$. For any $K\subseteq K_\eta$ form the matrix
$$
       V(k,\mathbf s)=1_K(k)\prod_{j=1}^h q_{s_j}(k),
                      \qquad \mathbf s\in I^h
$$
in probability normalization, using independent probes with replacement. For **every** $A_n\to\infty$,
$$
       \boxed{\quad \sum_{j>A_n(1+\tau_B)}\lambda_j(V)^2=o(1).\quad}       \tag{1}
$$
This holds uniformly over $K$ and in either direction of the label rectangle, with the corresponding mark and trace. It holds for $K=J$ when $B$ consists of all cells labelled in $J$, since then $d_B(k)=1/2+o(1)$ in absolute mean on $J$. In this case one gets full capture at sublinear rank by choosing $A_n$ slowly enough.

All fixed degrees up to $h$ can use **one** left projection. For instance concatenate with fixed positive relative weights, or use all nonempty subsets of $[h]$ as in [label product bands §1](label-product-bands.md). Use the span of the separate left heads at the available rank divided by the fixed number of families, then use optimality of the singular projection of the concatenation. For almost all tuples the residual has vanishing norm simultaneously for every unit linear combination of those products. This follows by summing squared errors of the finitely many columns and using Cauchy. These conclusions concern energy over the label axis, with no pointwise error guarantee at a prescribed label.

## 2. A matching average is compact

Pass to an extraction with $R_X,R_Z$ and their cut models $W_X,W_Z$ as in joint faces §§1,5–6. On $I\times B$ the models are bounded away from zero in probability, meaning the limiting upper mass below a fixed threshold tends to zero as the threshold decreases to zero. Off the mark use zero. Choose any directions $\epsilon_j\in\{X,Z\}$. Define
$$
  L_R(k,\mathbf s)=\frac1n\sum_{y:(y,k,P_k y)\in B}
            \prod_{j=1}^h R_{\epsilon_j}(s_j,y,P_k y)               \tag{2}
$$
and similarly $L_W$. Then
$$
                \|L_R-L_W\|_1=o(1).                                \tag{3}
$$
Both functions admit $L^1$ approximation at any fixed accuracy by bounded step functions on separate finite partitions of $k,s_1,\ldots,s_h$, with a uniform bound on complexity at that accuracy.

For $L_W$ this follows directly from step approximation across $s\mid(y,z)$, integrating each product of cell factors along the matching and quantizing the resulting coefficients in $k$. For $L_R$ first replace the selectors to fixed small $L^1$ error by binary unions as in joint faces §1. The error over $k,\mathbf s$ is at most the sum of their individual errors, since $(k,y)\mapsto (y,P_k y)$ is injective on the real domain. Expand into a bounded number of terms with a cell factor and, for each $s_j$, a single factor $a_j(s_j,y)$ or $a_j(s_j,z)$. Now approximate each such factor by a bounded step matrix in cut norm at a sufficiently small fixed accuracy **after** the expansion.

For example, freeze $k,\mathbf s_{\ne j}$ in the difference for one row factor. All other terms are bounded functions of $y$ alone. The absolute mean of the integrated difference over $s_j$ is at most the cut error, by testing with the sign of that integral in $s_j$. Here use the signed cut norm with both factors bounded by one. For a symbol factor change variables to $z=P_k y$ by partial injectivity. This proves the claimed approximation after quantizing the remaining coefficients and clipping. The cut approximations exist by the ordinary energy increment on two parts. This step uses separate probe indices even when two of their sampled values happen to agree.

To prove (3) test $L_R-L_W$ against any product of bounded functions of the individual variables. Telescope the $h$ factors. In a changed slot the test on $k$ is a cell test on $k(y,z)$, and after fixing the other probes all the remaining factors are cell tests too. Thus each term is $o(1)$ by the global cut estimate. Approximate the bounded difference itself by the step functions just proved and use it as test. This gives vanishing squared norm and hence (3).

In particular,
$$
  \lim_{\delta\downarrow0}\limsup_n
           \Pr\{k\in K_\eta,\ L_R(k,\mathbf s)<\delta\}=0 .         \tag{4}
$$
Indeed on $K_\eta$, if all $h$ models exceed $t$ except on fewer than $\eta n/2$ cells of the matching in total, then $L_W\ge\eta t^h/2$. Markov on the total exceptions, followed by (3), gives (4). A negligible deletion from each selector costs $o(1)$ in (2), so we can insist on successful sign prediction at the participating cells up to a vanishing mean error.

## 3. Recovering a sign on the label axis

Use the following class of functions on $Y\times I^h$,
$$
       H(k,\mathbf s)=\frac1n\sum_{y:(y,k,P_k y)\in B}
                a(\mathbf s,y)b(\mathbf s,P_k y)c(y,P_k y),        \tag{5}
$$
where all factors have absolute value at most one. For each fixed $\varepsilon>0$, $V$ is within $\varepsilon$ in $L^2$ of a linear combination of (5) with sum of absolute coefficients bounded independently of $n$. The bound can depend on the sequence and the accuracy.

First, $V L_R$ admits this approximation. On the selected region joint faces (1) and the prediction assertion there permit replacing a selected $q_s(k(y,z))$ by a bounded step function of the three pairs $(s,y),(s,z),(y,z)$ to any fixed mean accuracy. Explicitly one can use the slow model $S^*$ since
$\mathbb E R(q-S^*)^2=\mathbb E R(1-(S^*)^2)+o(1)$ on the mark by the three-pair test, approximating $RS^*$ at fixed complexity first. Approximate the selector as well. Products stay bounded, and averaging along the matching is an $L^2$ contraction by Cauchy and change of variables. Expanding the fixed joint partitions gives (5), absorbing the label mark $1_K(k(y,z))$ in $c$.

Next multiply by $1/\max(\delta,L_R)$ for fixed small $\delta>0$. By (4) this recovers $V$ to any prescribed small error for sufficiently small $\delta$. For fixed $\delta$ the multiplier has a bounded step approximation in $L^2$ by §2 and continuity, clipped at $1/\delta$. First approximate this multiplier against the bounded $V L_R$, then approximate the latter at accuracy small compared to $\delta\varepsilon$. A step atom in the multiplier is a product of a tuple test absorbed in $a$ and a label test absorbed in $c$. This proves the claim without any control on inverses on exceptional matchings.

## 4. The trace bound on the residual

Let $Z$ be the residual of $V$ off its first $r$ left singular directions. For any one term (5),
$$
               |\langle Z,H\rangle|
                      \le \left(\frac{\tau_B}{r+1}\right)^{1/16}.   \tag{6}
$$
Use the orientation attaining the smaller trace, exchanging the row and symbol roles if needed. Replace the matching matrices $M_z$ by $M_z^c$ with entries multiplied by $c(y,z)$. In the crossed operator $T^c$ every absolute entry is at most the corresponding entry of the unsigned $T_B$. Expanding the fourth trace gives $\operatorname{tr}((T^c)^4)\le\tau_B$ with the fourth power inside the trace. Write $Z_{\mathbf s}$ for a column. Then
$$
 |\langle Z,H\rangle|^2
       \le \mathbb E_{\mathbf s,z}|\langle a(\mathbf s,\cdot),
                            M_z^c Z_{\mathbf s}\rangle|^2=P .
$$
Each input column and each output test has norm at most one. The one-sided calculation in comparison traces §2 yields
$$
    P^8\le\tau_B\mathbb E_{\mathbf s,\mathbf s'}
                  \langle Z_{\mathbf s},Z_{\mathbf s'}\rangle^4
        \le \tau_B\,\|ZZ^*\|_{\rm op}\operatorname{tr}(ZZ^*)
        \le \tau_B/(r+1).
$$
Here $Z$ in the middle expression is the probability operator. This proves (6). With $r=\lfloor A_n(1+\tau_B)\rfloor$ (truncate at $n$), the fixed approximation in §3 gives
$\|Z\|_2^2=\langle Z,V\rangle\le\varepsilon+o_\varepsilon(1)$
in normalized entry norm. Send $\varepsilon$ to zero. Every contrary sequence admits the extraction used in §2, which proves (1).

In fact the test (6) only needs a residual with uniformly bounded column norms and $\tau_B\|ZZ^*\|_{\rm op}=o(1)$ after normalization. There is no need to choose a band with small relative energy at its boundary.

## 5. Stars on real cells

For each of a fixed number of tests suppose the joint law of its centre label $k$ and incident opposite probes $\mathbf s$ is dominated by a fixed constant times the independent uniform law, with $k\in K_\eta$. Different tests may be dependent. By (4) and a union bound, outside any prescribed small fraction of choices we can supply at least $c n$ actual cells of the centre matching in $B$ meeting all specified directions of that test, for some common $c>0$. We can also require the signs to be predicted correctly by the selected models. One can choose fresh rows and symbols avoiding all previously fixed vertices, since each forbidden row or symbol costs at most one position.

For instance sample two independent real row-symbol rectangles marked on the two halves, taking all labels of one in $I$ and the other in $J$. Marks of positive density suffice. At each position take any three of the four opposite labels, with any one direction per incidence. The law for each such star is bounded by the Latin forest count. Prescribing three labels on a rectangle leaves at most $n$ choices, by propagation on the three-edge path. The conclusion therefore includes all the stars of the complete four-by-four bipartite graph minus a perfect matching. The stars here use fresh cells, not necessarily the sampled corners. At all four opposite probes the argument by bounded loads would fail.

## 6. Checks

[DATA] [Finite checks](code/check_codex_matching_selectors.py) used 40 boards. The 560 signed cut tests include mixed row and symbol choices and all directions up to three probes. There were 123,840 inverse cutoff comparisons and 120 rational tests of the signed trace estimate before inserting the singular rank bound, including 104 nonzero scores. These tests use an arbitrary orthogonal residual. They check normalizations and do not prove the passage to the extracted selectors.
