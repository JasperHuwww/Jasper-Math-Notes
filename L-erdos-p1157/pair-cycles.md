# Arbitrarily long cycles in the comparison of two transports

[PROOF, provisional hand proof] We obtain the following bound with no neighbourhood or host covering assumption. We use [comparison components §§2–6](comparison-components.md) for the transports and the fixed-strip argument, [pair majority §4](pair-majority.md) for the activated record supply, and [pair projections §§2–3,5](pair-projections.md) for the Hilbert space argument. The numerical estimates from those notes are unnecessary.

## 1. Statement

In the half regime with $N=O(n^2)$ let $D$ be symmetric on $Y$, $0\le D\le1$ and $\mathbb E D K_3=o(1)$ for the unsigned label-pair count of comparison components (2). Then
$$
     \boxed{\quad\sup_{I,J\subseteq Y}
                \sum_{i\in I,j\in J}\big(D(i,j)-1/2\big)=o(n^2).\quad} \tag{1}
$$
In particular for **every** $\lambda_n\to0$,
$$
     \limsup_n\Pr_{i,j}[K_3(i,j)\le\lambda_n]\le1/4 .                \tag{2}
$$
For (2) apply (1) to the indicator and use [universal switching (11)](universal-switching.md): apart from $o(n^2)$ ordered pairs this graph lies across one cut. This gives a fraction at least $3/4-o(1)$ above a vanishing threshold, or at least $3/4-\xi$ in lower limit above a fixed positive threshold for each fixed $\xi>0$. No assertion at either centre sign separately is made.

It suffices to prove (1) for indicator graphs: otherwise threshold $D$ at a sufficiently small fixed positive value preserving a fixed excess, since the total loss compared to $D$ is at most that value times $n^2$. The new graph still has negligible weighted $K_3$. Delete loops.

## 2. A closed chain of records

Suppose (1) fails. Fix $\eta>0$ from the positive excess as in pair projections §2, here with $1/2$ in place of its original cap. Choose a large even $L\ge 4$, and write $m=2L$. We take it so large that uniformly in $1/2+\eta\le d\le1$,
$$
             d^m>(m-1+d)(1-d)^{m-1}.                             \tag{3}
$$
This is possible since $d/(1-d)$ is bounded strictly above one from below for $d<1$. Choose sufficiently small fixed $\epsilon$ **after** $L$.

Use the rectangle selection of pair projections §2 and (12) there. Thus for sets $I,J$ of limiting positive densities and such a $d$, on $I\times J$ we have $D=P_n+o_\square(1)$ and each row of $P_n$ is within $3\epsilon$ of $d$ in mean absolute error over $J$. We may take the cross graph and its reversal with positive minimum nonzero degree as there. For each $1\le h\le m-1$, outside $o(n^h)$ ordered tuples in $I^h$ their common degree in $J$ divided by $|J|$ differs from $d^h$ by at most $4h\epsilon$. Indeed replace the $h$ factors one at a time by $P_n$ by cut after fixing all other rows, then telescope the row errors. This is an absolute-mean argument on the full product before restriction. Only finitely many $h$ are used.

Take $\Omega(n^4)$ activated records of the form
$$
 (a,i,t),(x,j,t),(x,i,v),\qquad (a,l,u),(p,j,u),(p,l,v),\qquad
 (p,i,w)\in E,\qquad i,l\in I,\ j\in J,\ ij,lj\in D              \tag{4}
$$
with $g(p,v)=-g(x,w)$, as in pair majority §4 before its filtering by (7). This uses positive cross density, the two ordered angle tests, the list second moment and the cut of $F$ at each heavy tip. Delete the exceptional pairs $i,l$ in the common-degree estimate, costing $o(n^4)$ since $a,j$ determine the remaining indices at fixed $i,l$.

For a fixed $j$ let $M_j(t,u)$ count the retained records at $t,u,j$. For $k\in J$ define $M_{j,k}$ by additionally requiring $D(i,k)D(l,k)=1$. They are nonnegative and
$$
       \mathbb E_{k\in J} M_{j,k}\ \ge\ (d^2-8\epsilon) M_j
$$
entrywise. With $L=2h$ count ordered alternating cycles by
$$
       \mathcal C(M)=\operatorname{tr}((MM^\top)^h)
          =\sum_{t_1,u_1,\ldots,t_h,u_h}
             \prod_{b=1}^h M(t_b,u_b)M(t_{b+1},u_b),\quad t_{h+1}=t_1 .
$$
Each factor has its own record. Repetitions are permitted. By the largest singular value against the constant vectors, then Jensen in $j$, the total $\sum_j\mathcal C(M_j)$ is $\Omega(n^{2L+1})$. Indeed $\mathcal C(M_j)\ge(\sum_{t,u}M_j(t,u)/n)^L$. By convexity of the Schatten $L$-norm raised to the $L$-th power, followed by entrywise monotonicity on nonnegative matrices,
$$
 \mathbb E_{k\in J}\sum_j\mathcal C(M_{j,k})
       \ge (d^2-8\epsilon)^L\sum_j\mathcal C(M_j).                 \tag{5}
$$
Thus the gain is relative to the actual cycle count, however small its density constant.

A parameter $\omega$ stores all $L$ symbols around the cycle and the first label $i$ at each of its $L$ record positions. At a position $(t,u)$ recover $a=T_i t$ and $l=M_u a$ in the notation of comparison components (here $M_u a$ denotes the unique label of $(a,u)$). This gives $m$ label positions $b_1,\ldots,b_m$ in $I$. They form the consecutive steps of the closed alternating walk on symbols and starting rows $a$, traversing $i,l$ or $l,i$ as appropriate. For fixed $\omega$ a choice of $j$ determines every record. Let $R(\omega)$ be the set of such choices and
$$
                         K(\omega)=J\cap\bigcap_{\nu=1}^m D_{b_\nu}.
$$
Every $j\in R(\omega)$ lies in $K(\omega)$ and is active at every symbol of the cycle.

**Load.** Prescribe any $m-1$ label positions. Deleting the side of the omitted label leaves a path. Choosing its starting vertex in at most $n$ ways fixes all its vertices by the partial Latin property and also fixes the remaining label by its endpoints. This gives at most $n$ parameters, including with coincidences. Hence any $a\le m-1$ label positions have at most $n^{m-a}$ lifts per assignment. There are also at most $n^m$ parameters directly.

The two total counts in (5) are $\sum_\omega |R(\omega)|\,|K(\omega)|/|J|$ on the left and a multiple of $\sum_\omega |R(\omega)|$ on the right. Consequently there are $\Omega(n^m)$ parameters for which, at some fixed $\delta>0$,
$$
         |R(\omega)|\ge\delta n,\qquad
         |K(\omega)|/|J|\ge d^m-(8L+1)\epsilon,                   \tag{6}
$$
and every proper subtuple satisfies the common-degree estimate. Indeed $|R|\le n$, the mean gain is at least $d^m-8L\epsilon$, and the load bound allows us to discard exceptional subtuples before choosing $\delta$ small. Pass to uniform probability on this family.

## 3. Comparing a single step and the remaining path

Distinguish the position $(t_1,u_1)$, denoting its symbols by $t,u$ and its labels by $i,l$. The direct transport on row sign vectors is $A=W_l V_i$ and its companion on symbol vectors is $B=V_l W_i$, with (3) of comparison components. Along the other path **from $t$ to $u$**, use these two products at each successive position, interchanging $i,l$ at a reverse traversal. Let $A_0,B_0$ be their compositions in traversal order, first step acting first. Put
$$
 K_0=J\cap\bigcap_{\text{other label positions}}D_{b_\nu},
 \qquad C_0=\{k\in K_0:k\text{ is active at every cycle symbol}\}.
$$
For each $k\in C_0$ the reference has
$$
                         A_0 X_{T_k t}\simeq X_{T_k u} .           \tag{7}
$$
For $k\in C_0\cap K$ the direct product has the same property. The formulas use just (5) of comparison components on each step. For a reverse step this comparison starts at $u$ on its own edge and ends at $t$ on that edge. No invertibility of a completed map is used.

For precision about errors, the reference path is specified by its starting symbol and $m-2$ labels. Along a real path they determine all vertices. These variables together with the first direct label determine the whole parameter. One may instead specify any one path vertex with the same labels by propagation both ways. Hence with a free $k$ the law for each use of the seed identity, including all prefix substitutions, is dominated by the product law of that step's starting symbol, all reference letters and $k$. For the direct path use the starting symbol and the two direct labels, leaving at most $n^{m-3}$ further choices by omitting one label on the complementary path. Uniform integrability under the fixed number of substitutions is exactly the one used in comparison components §§2–4.

For an actual edge $(y,k,z)$ with $k\in K$, both paths satisfy
$$
                   B Z_z\simeq V_k A X_y,\qquad
                   B_0 Z_z\simeq V_k A_0 X_y .                   \tag{8}
$$
For the second identity first substitute $Z_z\simeq V_k X_y$, then pass $V_k$ through each two-letter block by the two swaps of comparison components (10). The input after earlier blocks is a signed row sign vector up to vanishing mean error by the single transports (3) there. Its index has a uniformly integrable law with all letters retained. Each word separately has product-dominated letter law by the load bound, with independent test $y,k$ before restriction. This justifies every swap, even though all $m$ letters jointly need not have such a law.

Apply comparison components (11) to the two identities on the real matching. The common thresholds of the two distances
$\|AX_y-A_0X_y\|_1,\|BZ_z-B_0 Z_z\|_1$ give indicators $U_\omega(y),V_\omega(z)$ for which
$$
 \mathbb E_\omega n^{-2}\sum_{(y,k,z)\in E,\ k\in K}
                         |U_\omega(y)-V_\omega(z)|=o(1).          \tag{9}
$$
Use threshold interval $[\alpha/2,\alpha]$ with $\alpha=\delta^3/10^6$. Also $U_\omega(T_k t)=1$ on all but $o(n)$ seeds $k\in R(\omega)$ in mean by (7) and the direct seed identity.

The $U_\omega$ are separated at radius $\alpha$ from every fixed-size list of indicators depending on the reference path. Here is the full fibre check. Fix all symbols and all the first labels except the direct one. A positive mass near such lists would give some typical fixed reference with $\Omega(n)$ direct indices near one centre $U$. The full parameter has $n^m$ denominator and there are at most $n^{m-1}$ reference choices. We may impose vanishing errors in (7), in the seed count, and in comparison components (6)–(8) on the direct records. Indeed at each $t,u,i$ the other symbols and first labels give at most $n^{m-3}$ choices, and at fixed $t,u$ the record table is the original one with the same five keys. Keep only direct records with $j\in R(\omega)$, retaining at least $\delta n$ per direct index before negligible deletions. The fixed strip
$$
                         \{k\in C_0:T_k t\in U\}
$$
has at least $(\delta-\alpha-o(1))n$ members, and the sum of the first distance over its $T_k t$, divided by $n$, is at most $3\alpha$. Comparison components §§5–6 apply verbatim with (7) as the reference identity. This is impossible by packing and triangle removal. In particular the pair $(U,V)$ is outside the empty-index compact space of pair projections §3.

## 4. Every projection missing two letters is constant in label space

Use the Hilbert spaces, projections $\Pi_A$ and forms $B_P,C_P,\mathcal E_P=B_P-C_P$ of pair projections §3, with $A$ any subset of the $m$ label positions and $P=P_\omega$ a moving label set. An empty-index space here still allows arbitrary scalar dependence on $\omega$ in finite sums of fixed spatial functions. Every projection preserves zero $K$-energy by the moving-set argument there. The identity
$$
              \Pi_A\Pi_B=\Pi_{A\cap B}\quad (|A\cup B|\le m-1)     \tag{10}
$$
uses only the load on the union of the positions. In its covariance proof take the common subtuple as the shared index and the two disjoint remaining subtuples as independent uniform positions after dominating the joint mass. All norms are on the retained parameter family.

Take $|A|=m-2$ and $P=J\cap\bigcap_{\nu\in A}D_{b_\nu}$. For $w\in\mathcal H_A$ the two omitted labels give exactly as in pair projections (13)
$$
       \mathcal E_K(w)\ge(2d-1)\mathcal E_P(w)
                                      -12\epsilon\rho\|w\|^2,     \tag{11}
$$
where $\rho=\lim |J|/n$. Indeed the cut step for each omitted label separately needs the load of $m-1$ letters, with the whole $A$ fixed in the column test. This is the reason to omit two letters.

Suppose $w\in\mathcal H_A$ has zero $K$-energy. For each $\nu\in A$ subtract $\Pi_{A\setminus\{\nu\}} w$ from the original $w$. The remainder still lies in $\mathcal H_A$ and has zero $K$-energy. If it is nonzero normalize it to squared norm two. For $P'$ omitting that one test from $P$ its $C_{P'}$ vanishes by pair projections (8). Thus on this remainder
$$
       \mathcal E_P\ge 2B_P-B_{P'}
           \ge\rho\big(d^{m-3}(2d-1)-12m\epsilon\big).
$$
This contradicts (11) at sufficiently small $\epsilon$ fixed in terms of $m,\eta$. Hence $w$ belongs to each of the smaller spaces, and to $\mathcal H_\varnothing$ by (10) within $A$.

Now (9) gives zero $K$-energy for $w_0=(U,V)$. Each $\Pi_A w_0$ with $|A|=m-2$ therefore equals $\Pi_\varnothing w_0$. Subtract this common projection. The difference is nonzero by §3, has zero $K$-energy and is perpendicular to every $\mathcal H_A$ with $|A|\le m-2$. Normalize to squared norm two. This avoids any assumption about commuting projections whose union contains all $m$ positions.

## 5. The polynomial with two unconstrained end values

Let $j$ count the missing factors among the $m$ label tests at $k\in J$, and write $B_j,C_j$ for the forms on the event of exactly $j$ misses, on the last normalized vector. Then $B_0=C_0=B_K$ (the notation $C_0$ here is a scalar). Every polynomial $f$ of degree at most $m-2$ satisfies
$$
                       \sum_{j=0}^m f(j) C_j=0
$$
by expanding in the indicators and using orthogonality. Since $m$ is even take
$$
          f(j)=\frac{\prod_{a=1}^{m-2}(j-a)}{(m-2)!}.
$$
It is one at $0$ and $m-1$, is $m-1$ at $m$, and is zero elsewhere on this grid. Thus
$$
                         B_0\le B_{m-1}+(m-1)B_m .               \tag{12}
$$
Put $b_j=B_j/\rho$. For each $0\le h<m$, averaging the sum of all $h$-fold intersections gives
$$
             \sum_{j=0}^m \binom{m-j}{h} b_j
                    =\binom mh d^h+O_m(\epsilon).
$$
This uses the uniform estimates on retained parameters, rather than a count with a further exceptional-set loss. At $h=m$ the left side is $b_0$. By binomial inversion or Taylor expansion of $\sum b_j s^{m-j}$ at $s=1$, for $a=b_0-d^m$ we have
$$
 b_j=\binom mj d^{m-j}(1-d)^j+(-1)^j\binom mj a+O_m(\epsilon).
$$
In (12) the net coefficient of $a$ on the right is $-1$, while $a\ge-(8L+1)\epsilon$ by (6). Hence
$$
             d^m\le (m-1+d)(1-d)^{m-1}+O_m(\epsilon),
$$
contradicting (3) by our order of choices. This proves (1)–(2).

At $d=1/2$ the argument in (11) loses its positive coefficient. The moment comparison alone also permits $b_j=2^{-m}\binom mj$ and $C_j=(-1)^j B_j$. No exclusion of that regime, let alone all positive-density bad graphs, follows here.

## 6. Finite accounting and reading order

[DATA] [Cycle checks](code/check_codex_pair_cycles.py), seed 1157282, tested 540 trace comparisons on 24 small boards (520 positive), with 232,788 individual cycle assignments checked against their marked and unmarked expansions. There were 23,296 reconstructions with one letter omitted in paths with repeated labels and 11,996 on paths with distinct labels. The integer tests also covered 6,552 proper moments, the polynomial in the binomial basis through $m=48$, and 50 degree choices. The two shorter arguments have 1,326 median checks, 840 finite energy identities with defects, 400 tail bounds and 400 list-load checks. A preliminary check incorrectly applied finite differences to a product of two polynomials beyond the available degree. The final test expands the polynomial itself in the intersection basis and verifies the reconstruction at each grid point. A separate [transport check](code/check_codex_comparison_components.py) covers the single blocks with their actual errors. These checks do not prove the limiting cuts, projection identities in the completed Hilbert space, or the triangle removal input.

A short reading order for the argument is comparison components §§2–6, the record supply in pair majority §4, the rectangle selection and projection facts of pair projections §§2–3, then the present note. The saturation proof and the two numerical four-label bounds are separate intermediate results.

## 7. Simultaneous tests and positive semidefinite weights

There is a useful version retaining auxiliary label restrictions. Put $D=1_{\{K_3\le\lambda_n\}}$ and $U=1-D$. Choose a cut $A,A^c$ containing all but $o(n^2)$ of $D$ by universal switching. With $C$ its ordered crossing indicator, set $P=1-C/2$. By (1),
$$
                \sup_{0\le f,g\le1}\mathbb E (P-U)f(i)g(j)=o(1).
$$
Indeed use (1) on the two crossing rectangles and the deletion bound off the cut, followed by layer cake. More generally on any fixed simple graph with independent uniform label variables, require $U$ on some edges and multiply by arbitrary $[0,1]$ vertex weights and arbitrary such kernels on **other pairs**. The resulting average is bounded below by the average with $P$ replacing every required $U$, minus $o(1)$. Replace one edge at a time, freezing all other vertices, so the remaining factors separate. There is no test depending on both endpoints of the edge being replaced.

In particular for $a$ required edges and fixed positive-density vertex sets the conditional density is at least $2^{-a}-o(1)$. For unrestricted vertices one has the stronger lower bound $2^{-\operatorname{maxcut}(H)}-o(1)$ where $H$ is the graph of required edges and the cut size counts edges. By taking thresholds slowly to zero in a contrary sequence, every fixed loss in either bound permits a fixed positive threshold. This concerns simultaneous **label pairs**, with separate witnesses for each pair.

For a real positive semidefinite matrix $W$ with entries in $[0,1]$ we also have
$$
                   \mathbb E W U\ge \tfrac34\mathbb E W-o(1).
$$
Indeed $W$ admits $L^1$ step approximations of bounded complexity at every fixed accuracy uniformly in $n$. Its normalized eigenvalues sum to at most one, so truncation after $r$ costs at most $1/\sqrt{r+1}$ in normalized Frobenius norm. Quantize the retained Gram vectors in their Euclidean unit ball and clip the entries. Thus the product test extends to $W$, proving $\mathbb E W U\ge\mathbb E W P-o(1)$. The crossing weight is at most half the total by testing $W$ on the sign of the cut. This gives the last bound. It does not cover arbitrary entrywise masks on the tested pair.
