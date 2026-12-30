# Fourth labels with a common activated record

[PROOF, provisional hand proof] The line estimate in §2 was suggested in the local cross-thread handoff. We verify its normalization and combine it with the original high-tip records, word repetition and the quadratic bound on actual double positives. In §4 two rectangles will share two diagonal labels. No estimate uniform over sparse marked tables is used.

## 1. Setting

Use the half regime, $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$ saturating $I\times J$ as in [label product bands §1](label-product-bands.md). Use $M_z y$ for the label at an actual cell $(y,z)$ when writing records. For operators in §2 reserve $M_z$ for the corresponding partial permutation matrix. Trim an exceptional $o(n)$ labels as there. Take a fixed positive integer $h$ and **any** dense list $\Lambda\subseteq I^h$. Let
$$
     v_{\mathbf i}(k)=\prod_{a\le h}q_{i_a}(k),\qquad
     \Gamma(a,b,c,d)=\mathbb E_{\mathbf i\in\Lambda}
               v_{\mathbf i}(a)v_{\mathbf i}(b)v_{\mathbf i}(c)v_{\mathbf i}(d).
$$
Here $q_i=2D(i,\cdot)-1$ on $J$, extended by zero. The same proof works with any probe family bounded by one if the marked rectangle lower bounds used below hold. Use $\tau$ for the smaller of the two crossed fourth traces of the full host in the label-input orientations, which is $o(n)$ and diverges by [comparison traces](comparison-traces.md). Transpose rows and symbols before the proof if necessary to use this orientation.

Use any list of $\Omega(n^4)$ records
$$
 (A,i,t),(x,j,t),(x,i,v),\quad(A,l,u),(p,j,u),(p,l,v),\quad(p,i,w)
 \quad\text{actual},\qquad
   i,l\in I,\ j\in J,\ D(i,j)D(l,j)=1,\ G(x,w)=0 .               \tag{1}
$$
Such lists exist by [negative faces §2](negative-faces.md) with the full first-label test, or [pair majority §4](pair-majority.md). Write $\rho=(t,u,i)$ for a fibre, $R_\rho$ for its labels $j$, and $x_j,p_j,v_j,w_j$ for the moving coordinates. The two anchor cells $(A,i,t),(A,l,u)$ are fixed by $\rho$, with $l=M_u T_i t$. Every moving coordinate is injective on the fibre. We may prescribe in addition a mark $B$ of actual cells labelled in $J$ if
$$
          \mathbb E_\rho n^{-2}\#\{e\in B:k(e)\in R_\rho\}\gg1 .    \tag{2}
$$
Without a prescription use all cells labelled in $J$. Then (2) holds by their typical label degrees and the record count. One can use the trace of the prescribed mark in place of the host trace by choosing the orientation at the outset and using (2) in that orientation.

## 2. A finite line estimate

Take a submark $B_0\subseteq B$ and its matching matrices $M_z$ from labels to rows. Write
$$
   T=\mathbb E_{z,t} M_z^*M_t\otimes M_t^*M_z,\qquad
        R=T^2,\qquad \tau_0=\operatorname{tr}T^4=\sum_{ab,cd}R_{ab,cd}^2 .
$$
Each matrix acts by ordinary sums, without further $n$ factors. Both are symmetric nonnegative and doubly substochastic. With independent uniform rows and symbols let
$$
        \Delta=\mathbb E_{\mathcal R}1_{\{\mathcal R\subset B_0\}}
                     \Gamma(k_1,k_2,k_3,k_4)^2
$$
for the four labels of the ordered rectangle. In fact
$$
        n^{-2}\sum_{a,b,c,d} R_{ab,cd}\Gamma(a,b,c,d)^2\ \ge\ \Delta^2 .
                                                                    \tag{3}
$$
Take two independent probes from $\Lambda$, multiply them entrywise to get $v$, and put $w=v\otimes v$. With probability inner products on both coordinates, $\mathbb E\langle w,Tw\rangle=\Delta$ exactly. The rectangle has diagonal $a,b$ and other diagonal $c,d$, and all four positions have a factor $v$. As $\|w\|\le1$, Cauchy gives $\mathbb E\langle w,T^2w\rangle\ge\Delta^2$. Expanding gives (3). The weaker lower bound $\Delta^4$ from the squared-score derivation works too. Keeping both probes random is important.

Every line of $T$, meaning one variable free among $a,b,c,d$, has sum at most $1/n$. At fixed $t$ one specified full factor $M_z^*M_t$ or $M_t^*M_z$ determines $z$ if it hits, by the Latin property. The other factor sums to at most one. For $R$ this passes by substochastic composition on the opposite pair of variables. In particular $R/n^2$ is a subprobability with each triple marginal bounded by $1/n^3$.

More generally if $0\le R'\le R$, and
$$
            n^{-2}\sum R'_{ab,cd}\Gamma(a,b,c,d)^2\ge g>0,
$$
keep just $|\Gamma|\ge\sqrt{g/2}$ in $R'$. This keeps mass at least $g/2$ and hence at least $g^2n^4/(4\tau_0)$ distinct quadruples by Cauchy. In any chosen direction at least $g/4$ of the triples have retained line sum at least $g/(4n)$, by the line cap. For the length bound a stronger argument is to count all the short lines at once. The retained entries on lines of length less than $g^2n/(16\tau_0)$ occupy fewer than $g^2n^4/(16\tau_0)$ positions. By Cauchy their total $R'/n^2$ mass is at most $g/4$, since $\sum(R')^2\le\tau_0$. Thus at least $g/4$ of the triples have at least
$$
                              \frac{g^2 n}{16\tau_0}                \tag{4}
$$
fourth labels by the line mass cap. This improves the earlier $g/8$ fraction and $g^3 n/(128\tau_0)$ length. The two $g/4$ assertions, about line mass and length, need not select the same triples. The argument works as written for subprobabilities.
All these statements are exact. In particular in the unrestricted case one can set $g=\Delta^2$. If the hypotheses give positive mass the trace is nonzero.

## 3. Anchoring the path at actual records

We show that there are constants $\alpha,\eta>0$ with the following properties. There are $\Omega(n^3)$ fibres $\rho$ and in each of these $\Omega(n^3)$ triples $(a,b,c)$ in $R_\rho^3$ admitting **at least $\eta n/\tau$ distinct fourth labels** $d\in R_\rho$. For each of these $d$,
* the values $\Gamma(a,b,c,d)$ all have a common sign within the list and modulus at least $\eta$,
* there exist labels $s,r\in R_\rho$ such that both ordered arrays
$$
                      \begin{pmatrix}a&s\\r&b\end{pmatrix},
               \qquad \begin{pmatrix}s&c\\d&r\end{pmatrix}          \tag{5}
$$
  have at least $\alpha n$ copies **each** in the cells $B_\rho=\{e\in B:k(e)\in R_\rho\}$. The six labels can be taken distinct.

We will further thin the lists in §4. In (5) the two copies need not share actual row or symbol vertices. There is also a version with any of the four exterior labels free, by the four line bounds.

Here are the details. One may start by deleting any small fixed fraction of the records in units $n^4$, provided (2) keeps a positive bound. By (2) a positive proportion of fibres has $|B_\rho|\ge\xi n^2$ at some fixed $\xi>0$. For every such fibre we have $\Delta\ge\delta>0$ for its mark $B_0=B_\rho$, uniformly for all sufficiently large $n$. This is (2) of label product bands with the single full product on $\Lambda$, followed by Cauchy in the three axes. Equivalently use [tuple boxes](ramsey/tuple-boxes.md). A failure would select a contrary sequence of dense marks. The trace of the submark is at most $\tau$ by monotonicity of the expansion in the chosen orientation.

Expand $R$ at this fibre as two rectangles of (5). Indeed a single entry of $T$ counts rectangles with the prescribed diagonals divided by $n^2$. For the first rectangle take the columns in the order $z,t$ for $(M_z^*M_t)_{a,s}(M_t^*M_z)_{b,r}$. At fixed $\rho$, discard paths where either array has fewer than $\alpha n$ copies in this submark. By the row and column sums of $T$, the lost mass in $R/n^2$ is at most twice the proportion of such light rectangles with denominator $n^4$.

The average of that proportion over $\rho$ tends to zero as first $n\to\infty$ in limsup and then $\alpha\downarrow0$. To see this, every array here has the common neighbour $i$ of the fibre. By [word repetitions (1)](word-repetitions.md) the ones with fewer than $\lambda n$ copies in the whole host have negligible average mass as $\lambda\downarrow0$. Indeed at fixed $i$ each occurrence has at most $n^2$ choices of $t,u$. The other words number at most $n^3/\lambda$ in the whole host. Those with fewer than $\alpha n$ marked copies cost at most $\alpha/\lambda$ per fibre. Choose $\lambda$ and then $\alpha$ small. No uniform assertion about one given $i$ was used.

Coincidences within a rectangle cost $O(1/n)$ by the forest load on two positions and the substochastic bound on the other rectangle. A coincidence between one of $a,b$ and one of $c,d$ costs $O(1/n)$ by the exterior line cap. We can therefore keep a positive fraction of the dense fibres with $g=\delta^2/2$ in §2 after all deletions. The matrix $R'$ here counts just the retained paths. Apply (4), and take the more frequent sign on each list. This proves the assertions with smaller constants. At fixed $(a,b,c)$, each chosen $s$ has at most $1/\alpha$ possible $r$ in the first array and each such $r$ allows at most $1/\alpha$ choices of $d$ in the second. Indeed three labels in a rectangle have at most $n$ lifts in total. So one can also insist on distinct intermediate $s$ at a constant factor loss.

## 4. Simultaneous sparse angles and correlations

We can require, on each list in §3 after a constant-factor thinning, that between **different** $d,d'$ in the list:
* there are no double positives between any of their five moving cells meeting at a common vertex,
* no two such moving cells coincide,
* their probe columns have positive mutual correlation bounded away from zero for all but any prescribed small fraction of ordered pairs.

The last correlation is
$$
          \mathbb E_{\mathbf i\in\Lambda}
                     v_{\mathbf i}(d)v_{\mathbf i}(d').
$$
The exceptional fraction is fixed in advance and changes the lower bound on list size by a constant. For $\Lambda=I$ this is a signed agreement on the original neighbourhoods. The pair restriction on angles does not control two missing crosses.

For the first two claims, call two actual cells in conflict when they are distinct, share a vertex, and both opposite pairs on the remaining axes are occupied in the full host. Their two incident and two crossed edges are distinct and span at most seven vertices. There are at most $12N$ ordered conflicts. Delete records with any moving cell in more than $L$ conflicts for a sufficiently large fixed $L$. This is allowed at the start of §3. Each of the five moving cells in (1), at any specified slot, belongs to at most $n^2$ records. For the two $j$ cells choose $i,l$, for the cell $(x,i,v)$ choose $j,l$, for $(p,l,v)$ choose $j,i$, and for $(p,i,w)$ choose $j,l$. The real inverses recover the rest. Hence the loss is at most $60N n^2/L$. In a fixed fibre each moving slot is injective in $d$. Thus a chosen $d$ excludes at most $25(L+1)$ other choices by the two restrictions. Greedy selection suffices. For example, on any two retained positions we have
$$
          G(p_d,v_{d'})+G(p_{d'},v_d)\le1,\qquad
          G(x_d,v_{d'})+G(x_{d'},v_d)\le1                         \tag{6}
$$
from labels $l,i$, as well as both corresponding tests of the label pairs at the symbols $t,u$. The wrong diagonal $G(x_d,w_d)=0$ holds on every position, with $G(p_d,v_d)=1$. No accumulated flip error on an $o(n)$ label set was discarded.

For the last claim let $h_d$ be the vector of the $v_{\mathbf i}(d)$ on $\Lambda$ and let $h_*$ be the common triple vector multiplied by the chosen sign of $\Gamma$. Then $\langle h_d,h_*\rangle\ge\eta$ and the norms are one. This remains true under arbitrary thinning. In particular every sublist has average pair correlation at least $\eta^2$ by Jensen. For the stronger almost-pairwise version in the assertion, let $\epsilon>0$ be fixed. Partition a list into classes by successively refining if necessary, with energy the average squared norm of the class mean. Within each class with mean $m$, test a unit direction $s$ and split according to the sign of $\langle h_d-m,s\rangle$. If the conditional mean absolute projection exceeds $\gamma$, the conditional energy gain is at least $\gamma^2$ by Cauchy. At each round split all classes where such a direction exists. Within $\lceil 2/\gamma^2\rceil+1$ rounds at least half the mass is in classes with no such direction, since total energy is at most one. Choose a large such class. For independent uniform $d,d'$ there, the expected absolute difference between $\langle h_d,h_{d'}\rangle$ and $\|m\|^2$ is at most $2\gamma$, by testing at $h_{d'}$ and at $m$. Take $\gamma<\epsilon\eta^2/4$. The new class has size at least a constant times the previous size and all but $\epsilon$ of its pairs have inner product at least $\eta^2/2$. This uses the local mass, not the global density of the pair relation.

## 5. A joint version over many fibres

Here is a version allowing repeated use of the same four labels. Write $T_B,R_B$ for the operators on the original mark in the chosen orientation. After the initial high-conflict deletion and the path deletions of §3 average the retained matrices $R'_\rho$ over fibres, putting zero on unused fibres. The result $\overline R$ satisfies
$$
  0\le\overline R\le R_B,\qquad n^{-2}\sum\overline R_{ab,cd}\Gamma(a,b,c,d)^2\gg1 .
$$
For each specific path of **actual** rectangles in the expansion, let $f$ be the fraction of all fibres retaining it. We may discard all paths with $f<\zeta$ for a small fixed $\zeta>0$. Indeed in the full mark the total path mass is at most one. Apply §2 to the remaining matrix dominated by $R_B$. On $\Omega(n^3)$ triples, at least $c n/\tau$ distinct fourth labels now have a choice of two actual rectangles as in (5) with a common set of at least $\zeta n^3$ fibres retaining that path. The fibre set may depend on $d$. Keep a single sign of the exterior correlation.

On each of these lists at least $\zeta/2$ of the fibres contain at least a $\zeta/2$ proportion of the list with their chosen paths. Thus any fixed number of independent fourth labels on the list have mean joint fraction of fibres at least $\zeta^b$ for $b$ draws, by Jensen over fibres. In particular a positive fraction of the $b$-tuples have a positive joint fraction. Repeated labels have vanishing probability because $\tau=o(n)$. We may take the correlation thinning of §4 before this conclusion, since each retained $d$ still has its own lower bound $\zeta$. At each common fibre the number of conflicting ordered pairs from the list of size $m$ is $O_L(m)$, counting only labels whose paths it retains. Hence in the joint draw of $b$ labels and a fibre, conflicts cost $O_{b,L}(1/m)$. The positive joint fraction can be required to have all pair restrictions of (6) and its analogues. This does not select one positive fraction of fibres containing the **entire** growing list.

All six labels of a chosen path have the two neighbours $i,l$ of every retaining fibre. They thus have $\Omega(n)$ common neighbours from the first label $i$ alone, by the $n^2$ choices for $t,u$. The same follows for the union of paths on the positive fraction of fixed tuples just obtained. No assertion of uniqueness for a fourth label, or of a full signed orientation on the sparse pair law, is involved.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_fourth_lists.py) enumerated 22,512 two-rectangle path types, 30,720 nonempty lines and 21,724 selected-line inequalities in all four directions. The stronger square bound was strict on 27 of 30 tests. Separately 1,038 wrong diagonals and 219 common record pairs on cyclic thinnings tested the five moving slots and the global load bounds, without assuming vanishing angle errors. The common-neighbour lower tail for marked words and the asymptotic fibre densities require the hand arguments.
