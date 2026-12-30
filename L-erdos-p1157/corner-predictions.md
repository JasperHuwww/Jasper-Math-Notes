# Predicting the fourth slot, including holes

[PROOF, provisional hand proof for priority review] This is an intrinsic condition with no group input on the table and no lower-tail assumption on completely filled rectangles. It is important to predict **whether the fourth slot exists**, as well as its value if present. The proof uses the endpoint in [missing pivots](missing-pivots.md). It does not need the full-image two-colour theorem.

## 1. Statement

Consider partial Latin tables $E$ on three parts $X,Y,Z$ of order $n$ whose three shadows $F,G,H$ on $XY,XZ,YZ$ have cut error $o(1)$ from $1/2$. For the ordered array
$$
                      \begin{pmatrix}a&u\\ b&*\end{pmatrix}
$$
use every actual occurrence of the first three slots. Count repeated rows or columns as well. A prediction from $a,b,u$ takes values in $Z\cup\{\bot\}$, with $\bot$ denoting a hole. If there are $o(n^4)$ mistakes, there is a group of order $(2+o(1))n$ and a representation by injective maps on all but $o(n)$ vertices per part,
$$
                     \alpha_x\beta_y=\gamma_z,                    \tag{1}
$$
outside $o(n^2)$ cells. In this group all three image indicators have vanishing centred convolution norm. This reconstruction only needs the cuts.

Consequently, in the subcubic half setting **every** prediction makes $\Omega(n^4)$ mistakes in each orientation. Also the ordinary octahedron density satisfies
$$
            \nu=n^{-5}\sum_{a,b,u,v\in Z}N(a,b,u,v)^2
                    \le 1/128-c+o(1)                             \tag{2}
$$
for an absolute $c>0$, with $N$ the number of ordered filled arrays with fourth entry $v$. Both conclusions have fixed tolerances by contradiction along sequences. A rule tested only on filled rectangles, as in [domino groups](domino-groups.md), has a different error statistic.

## 2. Three shape counts

At a cell $(x,y,a)$ the extra bottom entry $b$ requires $H(y,b)=1$ and the extra right entry $u$ requires $G(x,u)=1$. All other vertices are determined once these tests hold. Write $T(a,b,u)$ for this corner count. Also allow a second extra right entry $w$ in a third column, or a second bottom entry $c$ in a third row. The three counts divided by $n$ satisfy, in absolute mean on their respective **independent** keys,
$$
 \begin{array}{c|c}
 (a,b,u)&1/8+o_{L^1}(1)\\
 (a,b,u,w)&1/16+o_{L^1}(1)\\
 (a,b,c,u)&1/16+o_{L^1}(1).
 \end{array}                                                       \tag{3}
$$
Indeed in the second moment use two independent positions in the $a$-matching. Each shared extra letter on one side contributes the common-neighbour fraction for the two physical vertices on that side. These fractions are $1/4+o(1)$ in mean absolute error by the two-star and four-cycle counts for the corresponding cut. Averaging over the matching label costs at most $n$ uses of a prescribed ordered pair on either side. Use denominator $n$ for each position even in short matchings. The degree first moments give the stated means and the remaining squared degree of $a$ averages to $1/4+o(1)$. This proves (3). The number of filled rectangles is $(1/16+o(1))n^4$ by the cut of $F$.

To check the implication for (2), put $m_{abu}=\max_v N(a,b,u,v)$ and $S_{abu}=\sum_v N(a,b,u,v)$. We have
$$
 \sum_{a,b,u,v}N^2\le\sum_{a,b,u}m_{abu}S_{abu}
       \le\sum_{a,b,u}T(a,b,u) S_{abu}
       =(1/128+o(1))n^5.
$$
Equality in the limit forces $\sum (T-m)S=o(n^5)$. On a key predict a maximizer or a hole, whichever has larger multiplicity. The number of errors there is $\min(T-m,S)\le\sqrt{(T-m)S}$. Cauchy gives $o(n^4)$ errors in total. Thus the rest of the proof gives a strict improvement, with an absolute constant by subsequence contradiction.

## 3. Partial permutations and two implications

Call a filled rectangle good if the prediction is correct from every corner convention, by independently interchanging the rows and columns. All but $o(n^4)$ filled rectangles are good. Form a graph on ordered pairs of entries by joining $p=(a,b)$ to $q=(u,v)$ if there is at least one good rectangle with these two columns. It is symmetric and invariant under reversing both pairs. Write $N_p$ for its neighbourhood, allowing loops. This is the graph of a partial permutation from $u$ to $v$ by the two horizontal predictions. Use the resulting table $P_{ab}$, predicting a hole off its domain. It still makes $o(n^4)$ errors on actual corners. Indeed each good filled rectangle is correct and a wrong prediction on an actual hole was already wrong under the original rule.

Let $I(a,b,u)=1_{\{P_{ab}(u)\ {\rm defined}\}}$. Then
$$
       \mathbb E_{a,b,u} A(a,b) B(a,u)\big(I(a,b,u)-1/2\big)=o(1)    \tag{4}
$$
for arbitrary unit-bounded real masks. Insert the actual number of corners divided by $n$ using (3), which multiplies the mean by $1/8$ up to $o(1)$. On these corners replace $I$ by presence of the fourth cell. At a fixed $(x,y,a)$ the extra bottom and right entries are injective functions of the extra row and column separately. Thus the $F$ cut bounds the resulting centred integral. In particular $|N_p|=(1/2+o(1))n$ in probability by taking the sign of the degree error.

There are only $o(n^4)$ failures in each of the following implications, counted on independent four-letter keys. Unspecified partial values in the antecedents must be defined.
$$
 \begin{array}{ll}
 P_{ab}(u)=v,\quad P_{ab}(w)=t
                 &\Longrightarrow P_{uv}(w)=t,\\
 P_{ab}(u)=v,\quad P_{bc}(v)=w
                 &\Longrightarrow P_{ac}(u)=w.
 \end{array}                                                       \tag{5}
$$
For the first use the second line of (3). In the three-column shape both completions hold outside $o(n^5)$ errors, as any erroneous corner has at most $n$ extensions. Then the rectangle made from the last two columns is good outside another $o(n^5)$ errors, by adjoining a first column. For the second use the last line of (3). First complete with $v$. Then at the second and third rows use $v$ in the actual top right slot to complete with $w$. An error here can be extended by at most $n$ choices of the original first row. The rectangle on the first and third rows is good at the same cost. This proves (5) without any conditional independence claim about $v$.

## 4. About twice as many classes as entries

The first line of (5) says $\sum_{p\sim q}|N_p\setminus N_q|=o(n^4)$. Here each pair of neighbours at $p$ is indexed by the two first entries $u,w$. By symmetry the same holds with symmetric difference. We detail the resulting partition because the graph has order $n^2$ and degree of order $n$.

Retain a set $U$ of $n^2-o(n^2)$ vertices on which the degrees are uniformly $(1/2+o(1))n$, and for each $p\in U$ all but $o(n)$ neighbours have $|N_q\triangle N_p|=o(n)$ uniformly. This follows by choosing slow tolerances in Markov. Require also that all but $o(n)$ neighbours are in the initial good set by removing a further $o(n^2)$ vertices, since the maximum degree is $n$. More explicitly, take the initial good set $U_0$ with the degree and difference tests, then $U\subset U_0$ with few neighbours outside $U_0$. Use sets invariant under reversal throughout. On $U_0$ two neighbourhoods at distance less than $n/4$ have a common neighbour close to both, hence distance $o(n)$ uniformly. Thus this closeness is an equivalence on $U_0$. Every class meeting $U$ has size $(1/2+o(1))n$. For the lower bound use a vertex in $U$ and its close neighbours in $U_0$. For the upper bound count from the class into the neighbourhood of such a vertex. Each member has $(1/2+o(1))n$ neighbours there and all but $o(n)$ vertices in that neighbourhood have degree $(1/2+o(1))n$.

Keep those entire classes. They partition almost all ordered pairs into a set $\mathcal D$ of $(2+o(1))n$ classes, and each kept class $D$ has $|N_p\triangle D|=o(n)$ uniformly for $p\in D$. This follows first for the chosen vertex in $U$ by the size estimate, then throughout the class. Denote the class at $(a,b)$ by $C(a,b)$, leaving exceptional pairs unassigned. Reversal gives an involution $D\mapsto\bar D$ on classes. For each class choose a partial matching $M_D\subset D$ of size $(1/2+o(1))n$ by intersecting with a representative neighbourhood. In particular the $M_D$ are disjoint, and their union captures $n^2-o(n^2)$ pairs. They need not be chosen compatibly with reversal. Their domain and range incidence matrices against the entry set have cut error $o(1)$ from $1/2$. For domains this follows from (4) with $A$ any function of the class and $B$ any function of $u$, since replacing $N_p$ by $M_{C(p)}$ costs $o(n)$ per retained $p$, and all classes have asymptotically equal size. For ranges use reversal, since $M_D^{-1}$ and $M_{\bar D}$ differ in $o(n)$ places.

## 5. Multiplication and cancellation on the classes

Call $a\to b\to c$ a path of type $(D,E)$ when $(a,b)\in M_D,(b,c)\in M_E$. For almost all independent $D,E$ the number of such paths is $(1/4+o(1))n$ by the two incidence cuts in §4. In fact for almost all independent $D,E,J$ the number of paths with one further step in $M_J$ is $(1/8+o(1))n$. To see this, condition on the first two classes, take the set of endpoints of their paths and use the domain cut in $J$. The error is uniform in the chosen subset, in absolute mean over $J$, and all the endpoints are distinct.

For almost all triples of entries $a,b,c$, all three directed pairs belong to the chosen matchings. On such triples put $D=C(a,b), E=C(b,c), U=C(a,c)$. The second implication in (5) gives
$$
                 |(M_E\circ M_D)\setminus M_U|=o(n)               \tag{6}
$$
in probability, viewing compositions as sets of ordered pairs. Indeed the three replacements of partial permutations cost $o(n)$ each, with the second using injectivity of the first matching. Consequently for almost all class pairs $D,E$ there is some path with (6), and their composition has size $(1/4+o(1))n$. The output $U$ is unique for these paths since the matchings are disjoint. Denote it by $E*D$, completing the operation arbitrarily elsewhere. The exceptional paths and exceptional class pairs cost $o(n^3)$ paths in total since each pair has at most $n$ paths. Thus
$$
          C(a,c)=C(b,c)*C(a,b) \quad\text{for almost all }a,b,c.   \tag{7}
$$
The pair $(C(a,b),C(b,c))$ on uniform entry triples has total variation distance $o(1)$ from independent uniform classes. This follows by the path counts, since $(2n)^2(n/4)=n^3$ and the unassigned or unmatched pairs cost $o(n^3)$. The same statement holds after permuting $a,b,c$. In particular the product of two uniform independent classes is asymptotically uniform by (7). By reading (7) also on $a,c,b$ and $b,a,c$, we have
$$
                 \bar E*(E*D)=D,\qquad (E*D)*\bar D=E              \tag{8}
$$
outside $o(1)$ of independent class pairs.

For independent $D,E,J$ the operation is associative with probability $1-o(1)$. Indeed apply (6) in its class-pair form to $(D,E),(E,J),(E*D,J),(D,J*E)$ in path order, using the product marginal just proved. Both bracketings then give matchings containing all but $o(n)$ pairs of the length-three composition. Each lost intermediate position can affect at most one path by the matching property. The composition has positive linear size with probability tending to one, so its two output classes coincide.

## 6. Rounding and reconstruction

For each $E$ let $L_E$ be a permutation of the class set agreeing with $D\mapsto E*D$ where the first identity in (8) holds. This is possible by injectivity there. The second identity in (8) gives right cancellation on good inputs. After dropping $o(n)$ indices, the $L_E$ for retained indices are pairwise at normalized Hamming distance $1-o(1)$ uniformly, since for each retained index almost all inputs are good in both comparisons. Associativity and the product marginal give
$$
            \mathbb E_{E,D}\operatorname{dist}(L_E L_D,L_{E*D})=o(1),
               \qquad
            \mathbb E_D\operatorname{dist}(L_D^{-1},L_{\bar D})=o(1).
$$
For the first equation apply the permutation approximations to a uniform third input and the intermediate products. For the second use the first cancellation identity at the good inputs and outputs, which are asymptotically uniform together with the retained index by the near-permutation property. Thus for almost every pair $E,D$ the difference $L_E L_D^{-1}$ is within $o(1)$ of a retained permutation. Here $E*\bar D$ is asymptotically uniform. Dropping indices costs $o(1)$.

Apply the elementary Hamming rounding of [domino groups §3](domino-groups.md) to this list. More explicitly, after uniform trimming the permutations take almost all of the inverse list to near the list. Each difference thus takes almost all of the list back to near the list. Distances of differences are either $o(1)$ or $1-o(1)$ by comparing at a common good list element. Products of two differences round to a difference by the same test. This gives an actual group of classes $\Gamma$ of order $(1+o(1))|\mathcal D|$: for the upper bound count pairs of a difference class and a good input, as the input and rounded output determine the class. The lower bound follows by using a fixed denominator in the differences. Almost all $L_E$ are close to some difference, since $E*\bar D$ is asymptotically uniform and $L_E L_D^{-1}$ approximates $L_{E*\bar D}$ for almost all pairs. Thus we get distinct labels $j_E$ on almost all indices, taking arbitrary defaults, and
$$
                   j_E j_D=j_{E*D}
$$
on almost all pairs. This last assertion follows by the product marginal and the Hamming distance dichotomy.

Define $d_{ab}=j_{C(a,b)}$ with arbitrary defaults. By (7), $d_{bc}d_{ab}=d_{ac}$ on almost all triples. Fix a typical first entry $o$ and put $\gamma_a=d_{oa}$. This gives
$$
                        \gamma_b\gamma_a^{-1}=d_{ab}              \tag{9}
$$
for almost all $a,b$. We can choose $o$ so that $\gamma$ is injective on all but $o(n)$ entries: almost every pair $(o,a)$ lies in a selected matching with a distinct retained class label, and each matching has at most one edge from $o$.

On almost all filled rectangles in $n^4$ units we now have $\gamma_b\gamma_a^{-1}=\gamma_v\gamma_u^{-1}$. Indeed almost all are good, and the graph pairs counted outside the common class cost $o(n^3)$ edges by §4, with at most $n$ rectangles per edge. A pair exceptional in (9) costs at most $n^2$ rectangles. By the plurality argument of [domino groups §4](domino-groups.md), (1) follows outside $o(n^2)$ exceptions. Briefly, at two rows the difference is almost constant over their common columns on average. For almost every row triple these differences compose by reading a common column. The required common degrees are $(1/4+o(1))n$ and $(1/8+o(1))n$ in probability by the cut on $F$. Fix a typical reference row to give the $\alpha_x$, then use plurality in each column for the $\beta_y$.

## 7. The order and the missing-pivot endpoint

The differences in (9) are asymptotically uniform in total variation on $\Gamma$ by the class sizes, the injection of almost all classes and the order estimate. Thus the symbol probability $R$ has centred convolution operator norm $o(1)$ by applying the estimate on $RR^*$ and taking square roots. The cuts give $P\simeq RQ^*$ and $Q\simeq P^*R$ in convolution operator norm for the two input probabilities, by [chart compression (2)](chart-compression.md). Hence both enjoy the same uniformity. Removing the exceptional cells and trimming atypical vertices as in [row images §1](row-images.md) leaves multiplicity at most two on both input axes. A positive density of doubled values on either side would force $|\Gamma|\sim n$ by the last argument of [chart compression §4](chart-compression.md) applied directly in $\Gamma$, contradicting $|\Gamma|\sim2n$. Indeed the uniform list of doubled values has bounded scaled $L^2$ density and its product with the opposite input law would lie on the symbols with probability tending to one instead of $1/2$. This completes the reconstruction from the cuts.

In the subcubic half setting we are now exactly at $p=1/2$ of [missing pivots §§2–6](missing-pivots.md). Invert the symbol labels and apply that contradiction. The separate case of an almost full image, the finite Ramsey selection for pointed rows and the reflection estimate are all unnecessary in this application. This proves §1. The conclusion is a strict upper bound at one end of the range of ordinary octahedron density. It does not imply that this density tends to zero.

## 8. Extremizers for an arbitrary fixed cut density

The reconstruction has a density-independent interpretation. Fix $0<\lambda\le1$ and assume that the three shadows differ from $\lambda$ by $o(1)$ in cut norm. Do **not** assume any small four-count. Then $\nu\le\lambda^7+o(1)$ and the following are equivalent along the sequence.

1. $\nu\to\lambda^7$ in one orientation.
2. There is a fourth-slot prediction with $o(n^4)$ errors on actual corners, including the holes, in one orientation.
3. Up to discarding $o(n)$ vertices per part and changing $o(n^2)$ cells the table is the full induced product on three subsets of a group of order $(1/\lambda+o(1))n$, with injective labels. Each centred subset indicator has convolution operator norm $o(1)$ in group probability units.

These conditions then hold in every orientation. The third condition means that **all** products in the symbol list are used, after the changes. The proof gives no classification merely from a positive lower bound on $\nu$.

Here are the changes in the proof. In (3) the means are $\lambda^3,\lambda^4,\lambda^4$, and the filled rectangle count is $(\lambda^4+o(1))n^4$. Thus §2 gives the upper bound and the first implication. The centre in (4) becomes $\lambda$. All typical neighbourhoods and classes have size $(\lambda+o(1))n$, with the threshold $n/4$ in §4 replaced by $\lambda n/2$. Consequently $|\mathcal D|\sim n/\lambda$. The typical path counts in §5 are $\lambda^2 n$ and $\lambda^3 n$ up to $o(n)$, and $(n/\lambda)^2\lambda^2 n=n^3$. All arguments in §§5–6 apply with common physical neighbourhood counts $\lambda^2 n,\lambda^3 n$ as well. This gives (1) with symbol injection in a group of order $(1/\lambda+o(1))n$. The two uses of $\lambda^2,\lambda^3$ here are for different bipartite graphs, each having the corresponding cut estimates.

As in §7 the difference law gives convolution uniformity. Each input multiplicity is bounded by $2/\lambda$ after uniform degree trimming since rows with the same label have disjoint column supports, and conversely. If positively many row labels have multiplicity at least two, their fibres jointly cover at least $2\lambda-o(1)$ of physical columns per such label. The product of a uniform such label with the column law puts mass only $\lambda+o(1)$ on the symbol set by the convolution estimate, a contradiction. Similarly for columns. With injections on the retained sets the number of available products is $(\lambda+o(1))n^2$, by the same estimate, so only $o(n^2)$ available cells are missing. This proves the third condition. It is harmless for these arguments that the sets of vertices kept at intermediate steps are smaller by $o(n)$.

In the induced table the product or division law determines the remaining label from the three known ones, and the slot exists exactly when this label belongs to its list. This works in all orientations by writing $xyz=1$. Changes at $o(n^2)$ cells affect $o(n^4)$ arrays since each changed slot has at most $4n^2$ extensions. Discarded vertices cost $o(n^2)$ cells. Thus the third condition gives the second in all orientations. Finally, for the second to imply the first, on a key with $e$ mistakes one has $TS-\sum_v N^2\le 2ne$. For a hole prediction this uses $S=e$, and for a filled prediction use the term $(T-e)^2$. Sum and apply (3) with the new constants.

[DATA] [Finite checker](code/check_codex_corner_predictions.py) passed on 90 boards with 29,987 keys. It tests the two charges in (5), including 22,472 and 19,631 actual failure extensions, respectively. On induced group boards it also checked 9,900 two-step compositions, 85,610 three-step compositions and 42,591 rectangle differences. The classification and strict gap are asymptotic hand proofs.
