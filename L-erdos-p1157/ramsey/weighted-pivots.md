# An exact weighted reduction of the mixed crossed problem

[PROOF mod the crossed relative coset cap, provisional hand proof.] The exceptional family in [mixed pivots](mixed-pivots.md) need not have equal one-pivot and simultaneous thresholds. A one-parameter problem on that family alone gives the exact answer with the other factor present. The upper proof keeps a common cell throughout, including when three different centre forms occur. This concerns **crossed** positions.

## 1. Statement

Let $\mathcal A$ be a nonempty family of finite groups. On the table $ABC=1$ of each group let $M_d$ denote its crossed walk at pivot $d$, all recoded on that table. For each of $j$ specified pivots, $1\le j\le3$, take disjoint indicator functions $X_d,T_d$ on the table. Impose
$$
                  \langle X_d,M_d(X_d+T_d)\rangle=o(1).            \tag{1}
$$
In other words, the first set must avoid both sets along the walk. There is no condition on two points of the second set. For $0\le t\le1$ let $R_j(\mathcal A;t)$ be the supremum of limiting means
$$
                            \mathbb E\prod_d (X_d+tT_d)             \tag{2}
$$
under (1), with the **same table cell** in all factors.

Let $\mathcal P_D$ be the family of groups of class at most two with $\exp P'\mid D$, $D>1$ fixed and coprime to six. Put $b=\Lambda_D$. Then
$$
          \boxed{\quad \Gamma_j(\mathcal A\times\mathcal P_D)
                                   =R_j(\mathcal A;b).\quad}        \tag{3}
$$
Here products range independently over both families. The function in (2) is nondecreasing, convex and $j$-Lipschitz. Indeed each limiting vector of coefficients defines a polynomial with nonnegative coefficients of sum at most one, and one may pass to subsequences to extract all coefficients. Also $R_j(\mathcal A;0)=\Gamma_j(\mathcal A)$ by taking the intersection of the first sets, or thresholding any common fractional mark slowly. For $a=\Gamma_1(\mathcal A)$,
$$
          \max(\Gamma_j(\mathcal A),t^j)
                \le R_j(\mathcal A;t)\le\max(a,t^j).                \tag{4}
$$
The lower bound uses the two constant choices of which class to use. For the upper use [soft products (2)](soft-products.md) at a fixed penalty with $w=1-T_d$, then take the limiting penalty to infinity. This gives $\mathbb E X_d\le a\mathbb E(1-T_d)+o(1)$. Now apply the arithmetic-geometric mean inequality to the $j$th powers. No conjugacy among the $M_d$ is used in this argument beyond their identical one-pivot bound.

## 2. Lower construction

Take a sequence for (2) at $t=b$. On a common sequence in $\mathcal P_D$, at every pivot choose $O_d$ with mean tending to $b$ and crossed count tending to zero. This uses the free group example of [ring charts §1](ring-charts.md), rotated separately. Translate each $O_d$ by independent uniform left translations of its two inputs in its own chart. These preserve its own crossed count and give constant expected value across the table.

On the product use the common mark
$$
                        \prod_d(X_d+T_d O_d).
$$
At each pivot the crossed count is at most twice (1) plus the crossed count of $O_d$, by dropping the other factors and expanding. Averaging over the translations gives (2) up to $o(1)$, so suitable choices prove the lower bound. No assumption about joint independence of the three actual centre sums was made.

## 3. Upper bound without changing the slicing law

Use [mixed pivots §§2–3,5](mixed-pivots.md) on any sequence with a common mark $f$ of vanishing tested counts. The exceptional table cell is denoted by $a_0$. On the other factor take the enlarged cover there. Write $s$ for the projected cell and $w_d$ for the extra central sum in chart $d$, with affine offsets included. Each pair of sums is independent uniform given $s$ and all three satisfy $w_C+w_A+w_B=0$ in the unnormalized charts. Work first at fixed $\tau>0$. At pivot $d$ take
$$
          F_d=1_{\{\mathbb E(f\mid a_0,s,w_d)>\tau\}} .
$$
Each misses at most $\tau$ of the original mass and has vanishing crossed count. Split as in mixed pivots §3,
$$
           F_d=X_d+Y_d,\qquad T_d=1-W_d,\qquad
                   X_d\le W_d,\quad Y_d\le T_d .
$$
All these indicators depend only on $a_0,s,w_d$. With $M_d$ now acting only on $\mathcal A$, the first charge of the split gives
$$
                  \langle X_d,M_d(X_d+T_d)\rangle=o(1),             \tag{5}
$$
averaged over the **entire** second table cell. With $Q$ averaging over cosets of the common kernel of at most a fixed number of characters of the second centre in $w_d$ we have
$$
                         \mathbb E(Q(Y_d-bT_d))_+=o(1)              \tag{6}
$$
by mixed pivots (4). The choice of characters may depend on $a_0,s$. There is no need to impose (5) after taking $Q$.

We show that in the integral of the product one can replace each $F_d$ from above by $X_d+bT_d$ at cost $o(1)$. Freeze $a_0,s$ and write $g=Y_d-bT_d$. For $j=1,2$ the conditional product of the other factors averaged at fixed $w_d$ is constant, by pair independence. Then use (6) for the trivial partition.

For $j=3$ the other two factors are $[0,1]$ functions $u,v$ of their own forms, whether replaced already or still original. Given $w=w_d$, their conditional expectation is the nonnegative function
$$
                             H(w)=\mathbb E_y u(y)v(-w-y).
$$
Choose in $Q$ all characters where $|\widehat g|>\epsilon$, at most $\epsilon^{-2}$. The residual $g-Qg$ has all Fourier coefficients bounded by $\epsilon$. Since $\sum_\xi|\widehat H(\xi)|\le1$ by Cauchy and Parseval,
$$
              \mathbb E_w g(w)H(w)
                     \le\mathbb E_w(Qg(w))_++\epsilon .
$$
Average using (6) before sending $\epsilon$ to zero. Telescope the replacements. The conclusion is
$$
             \mathbb E f \le j\tau+
                     \mathbb E\prod_d(X_d+bT_d)+o(1).               \tag{7}
$$
The right side contains the **original** indicators, without the conditional projections. In particular it uses one common second cell. Replacing the whole product by a product of projected factors and then selecting independent representatives from cosets depending on $a_0$ would not justify (5).

By (5) and Markov, outside a set of second cells of vanishing probability all the first-factor charges are $o(1)$, with a uniform error tending to zero. Take a second cell there with first-factor mean of the product within $o(1)$ of or above its full mean. The resulting indicators meet (1) on $\mathcal A$. Thus (7) gives the upper bound in (3) by sending $\tau$ to zero.

## 4. Two pivots on the ternary family

Take $\mathcal A$ to be the class-at-most-two groups with derived exponent dividing $3^l$, $l\ge1$. On its finite primitive horizontal graph $P_k$ of [paired centres](paired-centres.md), maximize
$$
           R_{2,k}(t)=\max_{X,T}\mathbb E (h_X+t h_T)^2             \tag{8}
$$
over disjoint sets where $X$ is independent and there are no edges from $X$ to $T$. Here $h$ averages over $3Z_k$ at fixed full row and residue. Then
$$
                R_2(\mathcal A;t)=\lim_{k\to\infty}R_{2,k}(t)
                                   =\inf_k R_{2,k}(t).              \tag{9}
$$
For each $X$ one may take $T$ to be the complement of its closed neighbourhood. Thus the finite optimization uses one set. This holds pointwise on the full interval $0\le t\le1$, and convergence is uniform by the common Lipschitz bound and a finite mesh.

For the lower bound read the same maximizing pair of sets at the two normalized pivots (2) of paired centres. The primitive exclusion gives (1) with negligible nonprimitive error and the product mean is (8) by conditional independence. Coordinate inclusion and uniform left translation, followed by Jensen on the fibres as in paired centres §3, give monotonicity.

For the upper bound use the cover and write $p_d,q_d$ for the conditional means of $X_d,T_d$ at the conserved parameter, horizontal row and full central sum. The independence on the two ends of a crossed step gives vanishing horizontal mean of $p_d$ against $p_d+q_d$. At a slowly decreasing threshold $\epsilon$, use the horizontal sets
$$
                 X'_d=\{p_d>\epsilon\},\qquad
                 T'_d=\{q_d>\epsilon\}\setminus X'_d .
$$
These satisfy (1) on the horizontal walk. They bound the original weighted functions from above except for total mean positive excess at most $2\epsilon$ per pivot, since $t\le1$. The product is bounded in mean by the average of the two squared moments of $h_{X'_d}+t h_{T'_d}$ up to $o(1)$ by conditional independence given the projected cell and residue. On each conserved slice use the random pullback of paired centres (5) to a fixed $P_k$. The mean probability of any forbidden edge is $o(1)$ by the uniform edge laws and the finite union bound in both orientations. Jensen compares the squared moment to the expected source moment, which is at most (8) plus $o(1)$. This proves (9).

Write $a=\chi_{3,l}$ and $L=L_{3^l}$. We have
$$
     R_2(\mathcal A;t)=
       \begin{cases}
           L & 0\le t\le a,\\
           t^2 & \sqrt a\le t\le1 .
       \end{cases}                                                 \tag{10}
$$
For the first line take a near-maximizing pair from (8). Fill $T$ with an independent uniformly translated maximum ordinary independent set of $P_k$ whose density tends to $a$. The union with $X$ is independent. Jensen over translates gives $\mathbb E(h_X+a h_T)^2\le L+o(1)$. The reverse bound follows by omitting $T$. The other line is (4). Combining (3) and (9) gives an exact mixed two-pivot expression using only ternary graphs and one scalar from the nonternary component.

Whether $R_2(\mathcal A;t)=\max(L,t^2)$ throughout is equivalent to the single test $R_2(\mathcal A;\sqrt L)\le L$. Indeed monotonicity handles smaller $t$, and $R_2(\mathcal A;t)/t^2$ is nonincreasing for $t>0$ directly from (8). The case $L=0$ follows from $a^2\le L$ and (4). The test at $\sqrt L$ remains open when $a<\sqrt L<\sqrt a$.

## 5. Checks

[Checker](check_weighted_pivots.py), seed 11571169. In 320 cyclic convolution tests the relative coset bound with the Fourier tail charge sufficed, while only taking the overall mean failed eight times. A two-point matching illustrates why a representative chosen depending on the first input cannot be used for the final slicing step. The split cost passed 750 exact tests. On the cyclic graph of order 15 with a projection modulo five all 1,364 independent masks were enumerated. The analogues of $a,L$ were $7/15,2/5$, and the weighted estimates held across the rational grid. This last graph is a transitive toy model only. The same script checks the completion property used at [modulus nine](three-centres.md) and its failure for the corresponding singleton test at 27.
