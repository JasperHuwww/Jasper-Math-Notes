# Angular support of the discrepancy and the two incident signs

[JOINT CONSEQUENCE, provisional hand proof] Use [step transfer §§1–4](step-transfer.md) and p1157 [discrepancy products §§1–4](../discrepancy-products.md). We work throughout in the half regime with $N=o(n^3)$. We obtain a pair of angularly invariant sets on which the actual incident signs have small-rank approximations, as well as a joint restriction valid along the real matchings. The invariant sets may have density strictly less than one. The argument does not require the lower tail of [rotation weights](../rotation-weights.md).

**Update.** [Three-input paths (1)](three-input-paths.md) now gives the unmasked discrepancy needed in §§5 and 7 for the entire half regime with $N=o(n^3)$. [Reused labels](reused-labels.md) allows labels of other independently sampled edges as tests in (8)–(9) under a simple orientation condition.

## 1. Multiplication and change of coordinates

Fix $M\to\infty$ with $M\le n$. In this note a bounded matrix sequence has the approximation property if for every fixed $\xi>0$
$$
                \sum_{j>\lceil M^\xi\rceil}\sigma_j(Y/n)^2=o(1).
                                                                    \tag{1}
$$
This is equivalent to vanishing normalized squared error at rank $M^{o(1)}$. We call $X$ a multiplier if it is uniformly bounded and $XY$ has (1) for every bounded $Y$ with (1), with multiplication entrywise. In particular $X$ has (1). For a family indexed by $b$ use the same definition with the mean over $b$ of the tail in (1). We record the closure details because multiplying two unrestricted approximants is unsafe.

* The bounded multipliers form a unital real algebra. They are closed under bounded $L^2$ limits in the sense $\lim_{j\to\infty}\limsup_n\|X-X^{(j)}\|_2=0$, provided $X$ is uniformly bounded. Indeed for any bounded $Y$ with (1), use the distance to the specified rank, first fixing $j$ and then increasing it. Thus they allow continuous functions on a common compact range by polynomial approximation. For a threshold at a continuity point of a limiting value law the same holds by continuous approximation. More generally one can threshold slowly near an atom if the resulting indicators are bounded $L^2$ limits as above.
* Any partial relabelling of both axes by injections, possibly transposing, preserves the multiplier property. Write $T$ for the pullback, extended by zero off its rectangular domain, and $T^*$ for the inverse pullback with zeros. Then $Y(TX)=T((T^*Y)X)$ and both pullbacks preserve (1) by rank and norm contraction. The same works for changes depending on the family index.
* A bounded sum with total absolute coefficient at most one of a varying number of matrices satisfying (1) **uniformly** again satisfies (1). Indeed for any tolerance in rank exponent $\xi$, approximate at $\lceil M^{\xi/2}\rceil$ by best approximants. Their normalized nuclear norms are $O(M^{\xi/4})$ by boundedness. Truncate the sum at $\lceil M^\xi\rceil$ with vanishing squared error. The same argument works for family means using Jensen on the squared nuclear norms. Consequently averages of relabelled copies of a multiplier are multipliers. For each fixed test $Y$ the individual bounds are uniform by choosing a contrary sequence of relabellings. The coefficients here are scalars independent of the two matrix coordinates.
* A single multiplier repeated at each $b$ is a family multiplier. Otherwise choose a positive fraction of $b$ with tail bounded below for the product at a fixed exponent on a contrary subsequence. By Markov and diagonal choice one can select $b$ there for which $Y_b$ satisfies (1) for every fixed exponent. Extend that test by zero off the subsequence. Conversely the mean over $b$ of a family multiplier is a single multiplier, by testing with the same $Y$ in every slice and using the preceding nuclear argument. The same proof allows bounded scalar weights depending on $b$.

Now use a list as in [step transfer (1)](step-transfer.md), with own multiplicities bounded by $M$. By [discrepancy products (3)](../discrepancy-products.md) the arrays
$$
     W_b(p,s)=n^{-1}\sum_{\tau:b,s}J(p,\tau),\qquad
                   W(p,s)=\mathbb E_b W_b(p,s)
$$
are respectively family and single multipliers. The same holds for bounded triangle weights. For the construction below take weights one. Let $A$ be the average of partial transpositions $T_t(p,s)=(M_t^{-1}s,M_t p)$ in [step transfer §2](step-transfer.md), with undefined terms zero. Then $A$ preserves multipliers. In particular any fixed product of arbitrarily moved counts has (1), even for $M$ growing more slowly than any power of $n$.

## 2. A least invariant support in mean

Pass to a further subsequence from any subsequence. There is a set with indicator $L(p,s)$ such that
$$
 \begin{split}
 &L,\quad fL\quad\text{are multipliers},\qquad f=2F-1,\\
 &\mathbb E(1-L)W=o(1),\qquad
   n^{-3}\sum_{p,s,t:\,T_t\ {\rm defined}}
                    |L(p,s)-L(T_t(p,s))|=o(1).
 \end{split}                                                       \tag{2}
$$
Moreover every other indicator satisfying the second line contains this set up to $o(n^2)$ entries. This minimality applies on every further subsequence even to indicators without the multiplier property.

Define
$$
                     V=\sum_{j\ge0}2^{-j-1} A^j W .
$$
It is in $[0,1]$ and is a multiplier by uniform convergence. So is $fV$. Indeed $fW=-W+o_{L^2}(1)$ by the first active test, and $f A D=-A(fD)+o_{L^2}(1)$ for any uniformly bounded $D$, by the angular flip. This proves the assertion term by term for a fixed number of moves before bounding the tail. We have $V\ge W/2$ and $AV=2V-W\le2V$.

Extract a limiting value law of $V$ and choose continuity points $a_i>0$ decreasing to zero. Write $L_i=1_{\{V>a_i\}}$. Both $L_i$ and $fL_i$ are multipliers, the latter by multiplying $fV$ by the bounded function $1_{\{V>a_i\}}/V$ with value zero at zero. Approximate this function continuously away from the single discontinuity. Take $i=i(n)\to\infty$ so slowly that $\mathbb E L_{i(n)}$ tends to the limiting mass of $(0,1]$, and put $L=L_{i(n)}$. By nesting, $\lim_{i\to\infty}\limsup_n\|L-L_i\|_2=0$, and likewise after multiplying by $f$. Thus the first line of (2) holds for all bounded tests, without any test-dependent diagonal choice. Since $(1-L)V\le a_{i(n)}$, the first condition of the second line follows. For each fixed $i$,
$$
       \langle 1-L,A L_i\rangle
             \le a_i^{-1}\langle 1-L,AV\rangle
             \le 2a_{i(n)}/a_i=o(1).
$$
Replace $L_i$ by $L$ after taking limits. Self-adjointness gives the other direction of the boundary, proving (2).

If $D$ is a second such indicator, $\mathbb E(1-D)A^j W=o(1)$ for every fixed $j$. For the induction pass a move from $A^j W$ to $1-D$ and use $A(1-D)=(1-D)A1+o_{L^1}(1)$ by its boundary condition, with $A1\le1$. Therefore $\mathbb E(1-D)V=o(1)$ and testing first on $L_i$ gives $\mathbb E(1-D)L=o(1)$. This proves minimality. It is an asymptotic assertion and makes no claim about connected components of a finite graph with a small number of spurious links.


## 3. Balance on the support

Put $d=\mathbb E L$. We have
$$
 \|\mathbb E_s L(\cdot,s)-d\|_2+
 \|\mathbb E_p L(p,\cdot)-d\|_2=o(1),\qquad
                            \|fL\|_\square=o(1).                   \tag{3}
$$
In particular the real and missing parts of the support each have mean $d/2+o(1)$ on almost all rows and columns, and their masses on every rectangle agree up to $o(n^2)$ in the full denominator. No constancy of $L$ on rectangles is needed.

Indeed for any bounded matrix $B$ we have
$$
 \mathbb E_s (AB)(p,s)
    =\mathbb E_t G(p,t)\mathbb E_x G(x,t) B(x,M_t p)
    =\tfrac14\mathbb E B+o_{L^2(p)}(1).
$$
For the second equality replace the inner $G$ by $1/2$. Its error has vanishing mean square over $t,y=M_t p$ by the cut of $G$ (hence vanishing operator norm of the normalized centred matrix), testing against $B(:,y)$ for each $y$. The real pairs $(p,t)$ map injectively into $(t,y)$. The remaining average is $\tfrac12\mathbb E_y F(p,y)\mathbb E_x B(x,y)$, giving the result by the cut of $F$. The column estimate follows by transposition. Also $A1=1/4+o_{L^2}(1)$ by the case of common neighbourhoods in $G,H$, or by applying the centred $G$ operator to the rows of $H$. Now $AL=L A1+o_{L^2}(1)$ by (2). This proves the first assertion.

In fact **every** bounded matrix $B$ with $AB=-B/4+o_{L^2}(1)$ has vanishing cut norm. Suppose otherwise and pass to (4) of [step transfer](step-transfer.md), giving bounded $P$ approximable by steps with $\|B-P\|_\square=o(1)$ and $\liminf\|P\|_2>0$. Cut contraction and step testing give
$$
                 \langle P,AP\rangle=-\|P\|_2^2/4+o(1).
$$
Thus the mean squared value of $P(p,s)+P(T_t(p,s))$ on defined steps, in the full $n^3$ denominator, is $2\langle P^2,A1\rangle+2\langle P,AP\rangle=o(1)$. Choose the sign of $P$ and a fixed positive continuity threshold such that its upper level set has positive lower density along a subsequence. By (5) of step transfer a positive mass of steps has both ends in this set. This contradicts the squared estimate. Since $A(fL)=-fL/4+o_{L^2}(1)$ by (2) and the flip, this proves (3). The argument uses boundedness and the real step return. It does not exclude small cut norm for the even part as well.

For every fixed $\xi>0$ the squared singular mass through rank $\lceil M^\xi\rceil$ of $f1_C$ on **any** column subset $C$ is at least
$$
                      d\, |C|/n-o(1).                             \tag{4}
$$
Indeed use the column restriction of a rank $M^{o(1)}$ approximant of $fL$ as a trial approximation of $f1_C$. Its squared error is at most $(1-d)|C|/n+o(1)$ by (3). The same holds for any row subset. The approximation may also be restricted on both sides, with the corresponding actual mass of $L$ in the rectangle as lower bound.

## 4. Simultaneous tests at a real matching

Use both orientations on the same extracted subsequence, with $L(p,s)$ as above and $L'(z,s)$ for the transposed list. Write $h(z,s)=2H(s,z)-1$, $d'=\mathbb E L'$. On $(p,b,z)\in E$ put
$$
       Q_b(p,s)=L(p,s)L'(z,s),\qquad
       \chi_{ij,b}(p,s)=f(p,s)^i h(z,s)^j,\qquad i,j\in\{0,1\}.
$$
Set $Q_b$ and all tests to zero off the matching domain. The four matrices $Q_b\chi_{ij,b}$ are family multipliers by §1, since $p\mapsto P_b p=z$ is a partial injection at each $b$. Moreover
$$
 n^{-4}\sum_{p,\tau}J(p,\tau)
    \left(1-Q_b(p,s)1_{\{f(p,s)=h(P_b p,s)=-1\}}\right)=o(1),       \tag{5}
$$
where terms off the domain are zero. This uses the two support assertions and the two active tests. Thus all discrepancies are covered in mean even though the supports were taken separately.

There is a simultaneous lower bound for all four independent sign tests. Fix $\xi>0$ and real coefficients $u_{ij}(s)$ bounded by one, allowed to vary with $n$. Define $Y_b=\sum_{i,j}u_{ij}(s)\chi_{ij,b}$. With $B_C(k)=\sum_{j\le\lceil k\rceil}\sigma_j(C/n)^2$,
$$
         \mathbb E_b B_{Y_b}(M^\xi)
               \ \ge\ \frac{dd'}{2}\mathbb E_s\sum_{i,j}u_{ij}(s)^2-o(1).
                                                                    \tag{6}
$$
Indeed $Q_b Y_b$ admits approximation by family multipliers, in fact is itself one since bounded column factors are multipliers. As in (4), use it to capture $\mathbb E_{b,p,s}Q_b Y_b^2$ of the energy. For fixed $s$ the Gram entry for two characters, with exponents added modulo two to give $a,e$, is
$$
     \mathbb E_{p,z} G(p,z)
                (Lf^a)(p,s)(L'h^e)(z,s).
$$
Here we used the unique label of each actual $(p,z)$. Replacing $G$ by $1/2$ costs $o(1)$ uniformly in $s$ by the cut. By (3) the result is $dd'/2$ for the diagonal and zero otherwise, up to $o(1)$ in mean absolute error over $s$. This proves (6). In particular all four sign patterns on $Q_b$ have mass $dd'/8+o(1)$ in the full denominator, also after allowing an arbitrary column set of density $\rho$ and multiplying the main term by $\rho$.

The following version allows coefficients in the other coordinate. Let $u_{ij}(p,b)$ be arbitrary real weights bounded by one on the edges, and use $Y_b=\sum u_{ij}(p,b)\chi_{ij,b}$ as before. Put
$$
      \Gamma(p,z)=\mathbb E_s L(p,s)L'(z,s).
$$
Then the right side of (6) may be replaced by
$$
             \mathbb E_{b,p}1_{A_b}(p)\Gamma(p,P_b p)
                                     \sum_{i,j}u_{ij}(p,b)^2-o(1). \tag{7}
$$
The diagonal is exact. Each off-diagonal entry is an average over $s$ of a product with at least one signed factor $fL$ or $hL'$. It has $o(1)$ mean square over $p,z$ by applying the vanishing normalized operator norm from (3) to each row of the other bounded factor. Restriction to real $(p,z)$ only reduces the sum of squares. This proves (7) by Cauchy. No lower bound uniform at a specified $b$ or assertion for arbitrary joint coefficients depending on $p,b,s$ follows.

## 5. Scope

If the original list has discrepancy mass at least $\delta>0$ in full normalization, then $d,d'\ge\delta-o(1)$ since both averaged weights are bounded by one. In fact (5) and the sign pattern count give $\delta\le dd'/8+o(1)$ using at most $n$ triangles at fixed $b,s$. The constants can be improved using further incidence restrictions. Formulae (4) and (6) give positive spectral mass for arbitrary dense row or column restrictions, including labels outside the original list, and for sign combinations that vanish on the double hole. The latter combinations cannot be tested directly by pairing with the discrepancy alone.

In particular suppose $N=o(n^3)$, $K(S)=o(1)$ for some $|S|\ge\rho_0 n$, and $R=1+N/n^2$. By [three-input paths §4](three-input-paths.md) extending [finite options (8)](../finite-options.md) there is a positive-mass list with positive discrepancy and own multiplicities at most $C R$ for a fixed constant. By [weighted descent §6](../weighted-descent.md), $R\to\infty$ on this sequence. We can take $M=\min(n,\lceil C R\rceil)$, increasing $C$ if needed. The spectral lower bounds at any fixed power of $R$ follow by first using half that exponent for $M$. The existence of the two support indicators was shown after extraction, whereas uniform positive lower limits under any fixed positive lower bound for the coefficient energy in (6) or density in (4) follow by applying the proof to a contrary subsequence.

The proof leaves open whether every positive-density asymptotically invariant set must meet $W$ in positive mass. By (2) this would suffice for $d=1$, and hence for (1) on the full incident sign. We have no such conclusion here, and have not shown a strict half gap.


## 6. From a missing test to a real marked triangle

There is more uniformity than just the four global counts. Regard $e=(p,b,z)$ as a real edge of mass $n^{-2}$, and $s$ as an independent label of mass $n^{-1}$. Write $Q(e,s)=Q_b(p,s)$, $W(e,s)=W_b(p,s)$, and let $Q_{\sigma,\tau}$ restrict $Q$ to the signs $f(p,s)=\sigma$, $h(z,s)=\tau$. For every choice of signs,
$$
             \|Q_{\sigma,\tau}-Q/4\|_{\square(e,s)}=o(1).
                                                                    \tag{8}
$$
In fact the three nonconstant terms in the character expansion are products $U(p,s)V(z,s)$ of bounded factors with at least one cut-small by (3). For any $|v(s)|\le1$ the mean square of $\mathbb E_s v(s)U(p,s)V(z,s)$ over $p,z$ is $o(1)$ uniformly, by applying the normalized cut-small operator to the rows of the other matrix multiplied by $v$. Restrict to actual $p,z$ and pair against an arbitrary bounded edge weight. This also proves (8) on any restriction of the edge axis. It does not give a cut bound uniform at one prescribed middle label $b$.

Define $T(e,s)$ to be the indicator of a triangle
$$
     (a,s,z),\quad (p,b,z)=e,\quad (p,s,c),
      \qquad F(a,b)=G(a,c)=H(b,c)=0,\qquad
                   L(a,b)=L'(c,b)=1 .
$$
Here $T$ uses the host, allowing triangles outside the original list. The outer marks are at the two **missing pairs** with label $b$. Then
$$
     \|T-Q_{+,+}\|_1=o(1),\qquad
      \sup_{0\le u(e),v(s)\le1}
           \int u(e)v(s)\,[4W(e,s)-T(e,s)]\ \le o(1).            \tag{9}
$$
For the first assertion the two positive tests supply the other edges, and each bad outer pair is a failed angle flip with bounded multiplicity. Coincidences cost $O(n^2)$ records. At symbol $z$ the move from $(p,s)$ ends at $(a,b)$, so $L(p,s)=L(a,b)$ except on $o(n^3)$ choices by (2). In the transposed orientation the move at $p$ transfers $L'(z,s)$ to $L'(c,b)$ with the same error. For the second assertion (5) puts $W$ on $Q_{-,-}$ up to vanishing mass. At fixed $b,s$ the number of triangles in the list is at most the number of common symbols of $b,s$. The latter divided by $n$ is $1/4+o(1)$ in mean absolute error over $b,s$ by the cut of $H$, using the common neighbourhood estimate. Thus $4W\le Q_{-,-}$ in mean positive excess. Apply (8) twice. This proves (9). It does not compare the two functions pointwise.

In particular, for any fixed simple bipartite graph on independent edge variables $e_i$ and label variables $s_j$, one can replace any subset of factors $4W(e_i,s_j)$ in a nonnegative product by $T(e_i,s_j)$ **without decreasing its integral by more than** $o(1)$. Other uniformly bounded nonnegative factors may be kept if no one of them uses both ends of a replaced pair. Freeze all variables except those of one replacement. The remaining factors separate, so (9) applies, and the number of replacements is fixed. For example, when the discrepancy has positive mass one obtains positive counts on any fixed complete bipartite pattern with arbitrary assignments of discrepancy and real marked triangle to its slots. Start with all slots carrying $W$ and apply Jensen twice, then replace the desired slots. This permits an actual edge to be both a discrepancy test and the middle edge of a marked triangle at a second label. The actual test and triangle at the very same slot remain incompatible up to the errors of (1) of step transfer.

## 7. A single pair of supports for all dense subsquares

Assume the setting of §5 with $N=o(n^3)$ and $K(S)=o(1)$. There is a convenient choice of list making the assertions simultaneous. Use all triangles on $b,s\in S$, then retain the entire tips with multiplicity at most $M=\min(n,\lceil R\log(2+R)\rceil)$ in this square. This loses $o(1)$ discrepancy mass. Indeed if the discarded mass were positive, draw each discarded tip proportional to its multiplicity and draw a uniform representation. Its internal label has conditional atoms at most $1/M$ and marginal atoms $O(1/n)$ by the Latin keys. The disagreement set is fixed given the tip and meets that label's occupied rows on vanishing mass by the first active test. This contradicts [fresh flip (5)](../fresh-flip.md) since $M/R\to\infty$. The two tests pass to the retained list, $M=R^{1+o(1)}$, and $R\to\infty$ as in §5.

Now fix any $\rho>0$. Uniformly for $C\subseteq S$ with $|C|\ge\rho n$, let $\Delta_C$ be the discrepancy mass of **all** triangles on $C^2$, with denominator $n^4$. It is bounded below by [three-input paths (1)](three-input-paths.md). Thus by (9) with $u=1_C(b),v=1_C(s)$,
$$
 \int 1_C(b)1_C(s)T(e,s)
       \ \ge\ 4\Delta_C-o(1),\qquad
 \int 1_C(b)1_C(s)Q(e,s)
       \ \ge\ 16\Delta_C-o(1).                                   \tag{10}
$$
The second inequality uses (8). Both supports are fixed before $C$ is chosen. The simultaneous pattern statement in §6 also holds inside every such subsquare. Here the two vertex classes of the pattern remain independent. Equating an edge's middle label with a different free label of the pattern need not preserve its count.

For instance, take any one of the four characters $\chi_{ij,b}$ restricted to $b,s\in C$, or any linear combination with constant coefficients having squared sum one. For each fixed $\xi>0$, the mean squared singular mass through rank $\lceil R^\xi\rceil$ of these restricted matrices is at least $16\Delta_C-o(1)$, by the trial approximation on $Q$, (8) and (10). The same proof allows coefficients depending on $b$ alone or $s$ alone with pointwise squared sum one, since the nonconstant terms still use separable weights on $e,s$. In particular the unweighted head energy is bounded below for all four independent combinations, including those with value zero at the double omission.


## 8. Finite accounting

[DATA] [Checks](check_angular_support.py) use the 192 boards of [local completion checks](check_local_completion.py), seeds 1157303 for boards and 1157331 for marks. The tests include 68,778 defined angular steps in the signed energy identity, 106,180 edge-label tests for the two transported marks, 3,072 character expansions, 768 one-sided comparisons with the actual codegree, angle, leakage, mark and signed correlation errors, and 576 boundary tests. The first test run incorrectly applied the infinite-series inequality in §2 to a finite polynomial. With $S_0=nA$, seed $D$ and $U=\sum_{j=0}^4(2n)^{4-j}S_0^j D$, the correct finite identity is
$$
                S_0 U=2n U-(2n)^5 D+S_0^5 D .
$$
The endpoint term was nonzero on the tested low set in 261 of the 576 checks. The corrected test includes it and all checks pass. After normalization the analogous endpoint at depth $j$ has norm at most $2^{-j}$ for a unit-bounded seed by substochasticity. Section 2 uses the convergent series, where the endpoint disappears. No inference about actual asymptotic existence or about a particular positive lower constant is drawn from the tests.
