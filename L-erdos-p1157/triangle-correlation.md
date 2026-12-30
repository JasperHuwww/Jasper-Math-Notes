# A cyclic triangle forces correlation in the sign extension

[PROOF, local draft, unrefereed] Work in the half-density regime of [reverse words](reverse-words.md), with $K_5(X,Z;Y)=o(1)$ in just **one** orientation. Use the full signs $Z_p(x,y)$ of [odd extension](odd-extension.md), with $p,x\in X$. Write
$$
 V_p(x,y)=-\widehat F(x,y) Z_p(x,y).
$$
They are approximately invariant under the diagonal steps. At a red cell $(x,y)$ with original letter $u=L(x,y)$ we have
$$
 V_p(x,y)=\widehat G(p,u)\qquad\text{if } F(p,y)=1
 \tag{1}
$$
apart from $o(n^3)$ choices, by the formula for $Z$ and the flip at $y$. Our claim is that there must be substantial agreement on the other half too.

**Theorem.** Under these assumptions
$$
 \mathcal R=\mathbb E_{(x,y,u)\in E}\mathbb E_p
    V_p(x,y)\widehat G(p,u)
 \ \ge\ \frac{2+\sqrt 2}{12}-o(1).
 \tag{2}
$$
No second labelling, separation, operator norm rate or second reversal test is assumed. The proof uses the triangles of a tournament on each original matching. We give first the shorter argument with constant $1/6$, then the improvement using ordered row pairs.

## 1. Three signs

On the matching of $t$ index the edges by $i$ and call them $(x_i,y_i,t)$. Orient $i\to j$ when $F(x_i,y_j)=1$. All but $o(n^3)$ ordered pairs over all matchings lie in genuine tournament pairs by the original flip. We may correct the remaining pairs arbitrarily and ignore all triples meeting them, at cost $o(n^4)$.

Given three different indices $i,j,k$, put
$$
 D_i=V_{x_i}(x_j,y_k),\qquad
 D_j=V_{x_j}(x_i,y_k),\qquad
 D_k=V_{x_k}(x_i,y_j).
$$
Each sign is unchanged if the other two indices are swapped, with $o(n^4)$ total exceptions, by the invariance along $t$. For example, $(x_j,y_k)$ and $(x_k,y_j)$ are a step at $t$. Fixing the step and the extra row $x_i$ specifies the triple.

Consider a directed triangle $i\to k\to j\to i$. Then $(x_i,y_k)$ is red, $(x_j,y_k)$ blue. By the defining agreement of $Z$ at the latter,
$$
 D_i=\widehat G(x_j,L(x_i,y_k)).
$$
Thus the event $D_i=D_j$ is precisely
$$
 V_p(x,y)=\widehat G(p,L(x,y)),\qquad
 (x,y,p)=(x_i,y_k,x_j),\quad F(x,y)=1,\quad F(p,y)=0 .
 \tag{3}
$$
The exceptional estimates in the defining agreement concern $o(n^3)$ choices of the three displayed vertices. For each such choice there are at most $n$ possibilities for $t$, and then everything is determined. We apply the same argument to the two cyclic rotations. Among the three pairs of signs at least one pair agrees.

The number of ordered choices of $t,i,j,k$ with the indicated orientation is
$$
 (1/64+o(1))n^4.
$$
Indeed, the three active-row and active-column sets on each matching are copies of its two vertex sets, of size $n/2+o(n)$ for typical $t$. For fixed $t$ the matrix $F(x_i,y_j)$ has cut discrepancy $o(n^2)$ from $1/2$, uniformly on arbitrary subsets of indices, by injectivity at both ends. The directed triangle count follows by telescoping the three indicators with the third index fixed. Coincidences and arbitrary tournament corrections cost $o(n^4)$ overall. Consequently (3) holds on at least $(1/192-o(1))n^4$ such cyclic choices.

Let $N$ count all $(x,y,p)$ satisfying (3). For typical triples of vertices the number of $t$ incident with both $x,p$ and with $y$ is $n/8+o(n)$ by the first two moments, using cut counting in $G,H$. Exceptional vertex triples cost at most $n$ choices of $t$ each. Hence $N\ge(1/24-o(1))n^3$. By (1) and the near-half degrees,
$$
 \mathcal R=4N/n^3+o(1),
 \tag{4}
$$
which proves the first bound $1/6-o(1)$.

## 2. Balancing the extended signs on each row

We will need
$$
 \mathbb E_y F(x,y)V_p(x,y)=o_{L^1(x,p)}(1).
 \tag{5}
$$
For each $p$ both $Z_p$ and $V_p$ are approximate eigenfunctions of $A$ in mean over $p$, with eigenvalues $-\beta$ and $\beta$ respectively. This follows from the sign flips, invariance and the mean row-sum estimate. Since $A$ maps mean-zero row or column functions to functions with norm smaller by a factor $o(1)$ by [reverse words §2](reverse-words.md), self-adjointness shows that both row and column averages of these eigenfunctions equal their respective global means up to $o_{L^2}(1)$ averaged over $p$. For example, with $R_0$ the projection on mean-zero row functions we have $\|R_0 A\|_{\rm op}=\|A R_0\|_{\rm op}=o(1)$.

Now $F V_p=(V_p-Z_p)/2$ on the whole grid, so the same projection statements hold for $F V_p$. To see that its global mean is also small, test the column average on $F(p,y)$. This gives the global mean times $1/2$ up to $o_{L^1(p)}(1)$. But on $F(p,y)=1$ we have $V_p(x,y)=-\widehat F(x,y)\widehat G(x,L(p,y))$ apart from $o(n^3)$ exceptions. The mean over $x$ of $F(x,y)\widehat G(x,t)$ is $o_{L^1(y,t)}(1)$ by cut counting of its square. An occupied pair $(p,y)$ maps injectively to $(y,L(p,y))$. Thus the tested column average tends to zero in mean absolute value. This proves (5).

## 3. Correcting for the orientation of the last edge

For ordered rows $x,p$ put
$$
 a_{xp}=\#\{t:G(x,t)=G(p,t)=1,\ F(p,M_t x)=1\},\qquad
 q_{xp}=8a_{xp}/n-1 .
$$
Let $e_{xp}$ be $4/n$ times the number of $y$ satisfying (3) at these two rows. All the quantities are bounded. In this section errors in estimates on $x,p$ may be taken in mean absolute value. We have
$$
 q_{px}=-q_{xp}+o(1),\qquad
 |q_{xp}|\le e_{xp}+o(1),\qquad 0\le e_{xp}\le 1+o(1).
 \tag{6}
$$
Indeed $a_{xp}+a_{px}=n/4+o(n)$ by the flip and the common-neighbour estimate in $G$. On the $n/4+o(n)$ columns with both rows red the number of positives for $\widehat G(p,L(x,y))$ equals $a_{xp}$, and for $V_p(x,y)$ it is $a_{xp}+o(n)$ by (1). Over all red cells of row $x$ the two positive counts are $n/4+o(n)$ by common neighbours in $G$ and (5), respectively. Thus on the $n/4+o(n)$ mixed columns tested in (3) both signs have positive fraction $(1-q_{xp})/2+o(1)$. Two such signs agree on at least fraction $|q_{xp}|-o(1)$. This proves (6).

In counting the cyclic choices missed in §1 we can now enforce the orientation $j\to i$ as well. Given $x,p$, the eligible set for $t$ is exactly that counted by $a_{xp}$, with the additional condition $H(y,t)=1$. The cut discrepancy in $H$ tested on this set and the set of columns satisfying (3) gives
$$
 \frac1{192}-o(1)
 \ \le\ \frac{1}{n^4}\sum_{x,p}
    \frac{a_{xp}}2\frac{ne_{xp}}4+o(1)
 \ =\ \frac1{64}\mathbb E_{x,p}(1+q_{xp})e_{xp}+o(1).
 \tag{7}
$$
The orientation $i\to k$ holds by redness of $(x,y)$ and $k\to j$ by blueness of $(p,y)$ and the flip. Degeneracies or bad angles cost $o(n^4)$.

For $0\le a\le b\le1$,
$$
 a(b-a)\le (3-2\sqrt2)(a+b).
$$
For $b>0$ divide by $a+b$ and maximize $v(1-v)/(1+v)$ on $0\le v=a/b\le1$. Applying this with the minimum and maximum of $e_{xp},e_{px}$, clipped to one, and using (6),
$$
 \mathbb E q_{xp}e_{xp}
 =\tfrac12\mathbb E q_{xp}(e_{xp}-e_{px})+o(1)
 \le (3-2\sqrt2)\mathbb E e_{xp}+o(1).
$$
Since $\mathcal R=\mathbb E e_{xp}+o(1)$ by (4), (7) proves (2). In the additional case $\mathbb E|q_{xp}|=o(1)$ it proves the stronger bound $1/3-o(1)$.

## 4. Consequences for two Latin labellings

Assume now the equivalent conditions of [even relations §6](even-relations.md). For any of the second labellings $C$ there we have
$$
 V_p(x,y)=\widehat B(p,C(x,y))
 \tag{8}
$$
in mean Hamming distance, with the usual negligible unlabelled set. Indeed the right side is invariant up to the allowed step errors, and its product with $-\widehat F(x,y)$ agrees with the prescribed values of $Z_p(x,y)$ when $F(p,y)=1$ by [even relations (15)](even-relations.md), exchanging $p,x$. Apply uniqueness of the sign extension. Thus (2) holds for the mean correlation of the old $G$ columns and new $B$ columns at a red edge. It also holds for $H$ and $J$ by the other orientation.

Write $m_{us}$ for the number of red cells labelled $u$ by $L$ and $s$ by $C$, and $\gamma_G,\gamma_B$ for the operator norms of the normalized sign kernels. Both tend to zero. Set $\delta=\min(\gamma_G,\gamma_B)$ and $c=(2+\sqrt2)/12$. With $h_{us}=\mathbb E_p\widehat G(p,u)\widehat B(p,s)$,
$$
 \sum_{u,s} h_{us}^2\le n^2\delta^2,\qquad
 \frac{1}{|E|}\sum_{u,s}m_{us}h_{us}\ge c-o(1).
$$
The first bound follows by the operator norm times Hilbert–Schmidt norm inequality, or just by applying one kernel to each column of the other. In particular
$$
 \frac1{|E|}\sum_{u,s}m_{us}^2\ge (c^2/2-o(1))\delta^{-2}.
 \tag{9}
$$
More strongly, a positive fraction of red cells lie in classes with both $h_{us}\ge c/2$ and $m_{us}\gg\delta^{-2}$. Indeed the first test alone holds on at least $(c/2-o(1))|E|$ cells. There are at most $4n^2\delta^2/c^2$ qualifying pairs, so classes smaller than $(c^3/64)\delta^{-2}$ account for at most $c n^2/16$ cells. In particular one cannot even obtain bounded pair multiplicity by discarding $o(n^2)$ cells. The conclusions hold separately with the two other kernels $H,J$ as well. Large correlation on both projections at the **same** cells has not been used or deduced here.

Only the raw correlations and the signed identities (14)–(16) are tested on the edge distribution. A step estimate with $o(n^3)$ errors under independent uniform choices of $s,u$ and a row does not automatically hold with the same relative error when the pair $(s,u)$ is weighted by $m_{us}$. This distinction matters precisely in view of (9).

## 5. A two-scale counting lemma for oriented graphs

We can improve the scope of the correlation bound from a global mean to **every** fixed positive density subfamily. First we give a general counting lemma for use at arbitrary density. It is important that no unordered vertex pair of the pattern carries two arcs.

Let $D$ be any partial Latin square on $X,Y,Z$ of order $n$ and density at least $\alpha>0$. Use $D(x,y)$ also for its occupancy. Fix an oriented simple graph $P$ on $r\ge2$ vertices with $h$ arcs. Then there are $\Omega_{\alpha,P}(n^{r+1})$ choices of a letter $t$ and $r$ distinct cells $(x_i,y_i,t)$ in $D$ such that
$$
 D(x_i,y_j)=1\qquad (i\to j\text{ in }P).
 \tag{10}
$$
In particular all the matching edges and all the specified crosses belong to the same chosen subfamily. The reverse crosses are unrestricted. A digon would ask directly for the sought box, and is excluded.

**Partitions.** Take a partition of the columns with $m$ nonempty parts $Q$, writing $B(x,y)$ for the mean in the part of $y$ in the individual row $x$. Take a refinement with corresponding means $C$. We may arrange
$$
 \|C-B\|_1\le\epsilon,\qquad
 \|D-C\|_\square\le\epsilon/m^2,
 \tag{11}
$$
where both norms use the normalization $n^{-2}$ and $m$ is bounded in terms of $\epsilon$ alone. Indeed for any coarse partition, successively split the columns by a set witnessing cut error above $\epsilon/m^2$ for the current refined means. Each split increases their mean square by at least $(\epsilon/m^2)^2$ by orthogonal projection. The resulting refinement has bounded size in terms of $m,\epsilon$. If the first inequality fails, replace the coarse partition by this refinement and start again. Each such replacement increases energy by more than $\epsilon^2$. Starting with one part gives (11).

**Counting.** Set $b_Q=\max(|Q|,n/m)$ and
$$
 I_{tQ}=\{i:(x_i,y_i,t)\in D,\quad y_i\in Q,\quad B(x_i,y_i)\ge\alpha/2\},
$$
where indices here range over the matching at $t$. Write $d_{tQ}=|I_{tQ}|$. Then $\sum_{t,Q}d_{tQ}\ge\alpha n^2/2$, because the excluded row parts have total occupancy at most $\alpha n^2/2$. Also $d_{tQ}\le b_Q$ and $\sum_{t,Q} b_Q\le2n^2$. Thus
$$
 \sum_{t,Q}\frac{d_{tQ}^r}{b_Q^{r-1}}\ge c_{\alpha,r}n^2
$$
by weighted Jensen, for example $c_{\alpha,r}=2(\alpha/4)^r$. Count ordered $r$-tuples in $I_{tQ}$ with weight $b_Q^{1-r}$, initially allowing repetition. With $B$ in place of each arc indicator this gives at least $(\alpha/2)^h c_{\alpha,r} n^2$.

Replacing $B$ by $C$ costs at most $\epsilon n^2$ per arc. Indeed the error after dropping the other factors is at most
$$
 \sum_{t,Q}\frac1{b_Q}\sum_{i,j\in I_{tQ}} |C(x_i,y_j)-B(x_i,y_j)|.
$$
For prescribed $x_i,y_j$ the latter vertex specifies $Q$. The possible letters $t$ are among the at most $|Q|$ entries in row $x_i$ over that part, and each fixes both indices. This gives the claimed cost by (11).

Now replace $C$ by $D$. With all but the two indices of an arc fixed, the other factors split into a product of two $[0,1]$ tests and a constant, since there is no other arc on this pair. Both index maps into the two parts are injective. The cut norm via layer cake therefore bounds the total cost per arc by
$$
 \frac{\epsilon n^2}{m^2}\sum_{t,Q}\frac{d_{tQ}^{r-2}}{b_Q^{r-1}}
 \le \epsilon n^2 .
$$
Take $\epsilon$ sufficiently small in terms of $\alpha,P$. Repeated indices cost $O_r(nm)=o(n^2)$ in weighted count since $d_{tQ}\le b_Q$. Each tuple has weight at most $(m/n)^{r-1}$, and its matching and columns determine $t,Q$. This proves (10).

## 6. Positive correlation outside arbitrarily small exceptional sets

For each red cell $e=(x,y,u)$ define
$$
 r_e=\mathbb E_p V_p(x,y)\widehat G(p,u).
$$
Under just the hypotheses of (2) we have
$$
 \lim_{\lambda\downarrow0}\limsup_n
 \Pr_{e\in E}(r_e\le\lambda)=0.
 \tag{12}
$$
Indeed, if not, pass to a positive-density family $D$ of red cells with $r_e\le o(1)$. By (1) and the near-half column degrees, the number of triples $(x,y,p)$ satisfying (3) and $(x,y)\in D$ is $o(n^3)$. For clarity, $r_e$ equals twice the fraction of all $p$ giving (3), up to a mean absolute error $o(1)$ over red cells. This follows by splitting at $F(p,y)=1$ and using (1) there.

Apply §5 to $D$ with a directed triangle. Every matched triple counted has the three desired red crosses in $D$. Except for $o(n^4)$ choices their reverse crosses are blue by the flip in the **original** system. All exceptions in §1 still cost $o(n^4)$. Hence each remaining triple gives an instance of (3) on $D$ by a cyclic rotation. Each such instance costs at most $3n$ choices, contrary to (10). This proves (12). The lower threshold for $r_e$ in (12) can depend on the tolerated exceptional density. We do not obtain a positive essential infimum.

## 7. A multiplicity bound with no separation hypothesis

Use the triangle notation of [reverse words §4](reverse-words.md). For a uniform triangle $\tau=(a,s,t),(r,b,t),(r,s,c)$ with missing outer pairs and $m=m(a,b,c)$, let $\gamma_G$ again be the normalized operator norm of $\widehat G$. Then
$$
 \boxed{\displaystyle
 \lim_{\lambda\downarrow0}\limsup_n
 \Pr_\tau(m\le\lambda/\gamma_G^2)=0.}
 \tag{13}
$$
This strengthens [approximate labels (10)](binary-labels.md) under the longer reversal assumption. It needs no separation and no external density theorem.

In fact the edge $(r,s,c)$ has mass $O(n^{-2})$ in this law, and the step at $t$ gives $V_p(a,b)=V_p(r,s)$ in mean Hamming distance by invariance. Consequently
$$
 h(a,b,c)=\mathbb E_p V_p(a,b)\widehat G(p,c)
$$
satisfies (12) under the triangle law. For each fixed $a,b$ we have $\sum_c h(a,b,c)^2\le n\gamma_G^2$. For any fixed $\eta>0$ the triangles with $h\ge\eta$ and $m\le\lambda/\gamma_G^2$ therefore number at most
$$
 n^2(n\gamma_G^2/\eta^2)(\lambda/\gamma_G^2)=n^3\lambda/\eta^2.
$$
There are $(1/8+o(1))n^3$ triangles. First choose $\eta$ to suppress the exceptional probability in (12), then take $\lambda$ small. This proves (13).

Likewise, under §4 the pair multiplicity at a uniform red cell satisfies
$$
 \lim_{\lambda\downarrow0}\limsup_n
 \Pr_{(x,y,u)\in E}\left(m_{u,C(x,y)}\le\lambda/\delta^2\right)=0
 \tag{14}
$$
by (8), (12) and the sum of squares in §4. The same holds for the other projection, so both conclusions now apply on a common set of arbitrarily high probability. Neither statement justifies testing an arbitrary exceptional angle estimate on a pair chosen with these multiplicities.

## 8. What survives at length three

Suppose now only $K_3^Y=o(1)$. For a triangle $\tau=(a,s,t),(r,b,t),(r,s,c)$ with missing outer pairs use
$$
 Q_Y(a,b,c)=\frac2n\sum_{(p,b,z)\in E}\widehat G(p,c)\widehat G(a,z).
$$
Call $(r,s,c)$ its central edge in this orientation. Then for each $\alpha>0$ there is $\kappa>0$ such that **every** $D\subset E$ of size at least $\alpha n^2$ has at least $\kappa n^3$ triangles with central edge in $D$ and
$$
 Q_Y(a,b,c)\ge\kappa,\qquad m(a,b,c)\ge\kappa/\gamma_G^2 .
 \tag{15}
$$
This formulation controls the number of such neighbours at typical red cells. It does not assert (13) for triangles under the shorter test.

To see this define $L_\tau$ to count $(p,b,z)$ with $F(p,s)=0$ and $\widehat G(p,c)=\widehat G(a,z)$. Then
$$
 Q_Y=4L_\tau/n+o_{L^1(\tau)}(1).
 \tag{16}
$$
Indeed, the two halves $F(p,s)=1,0$ of the $b$-matching each have size $n/4+o(n)$ in this mean by common-neighbour counting (a pair $b,s$ has at most $n$ choices of triangle). In the first half disagreement costs $o(n)$ in this mean by [reverse words (6)](reverse-words.md). The second half gives the displayed correction.

Apply §5 with $P$ a directed triangle on $D$. For any resulting $i\to k\to j\to i$ at $t$, use the three signs
$$
 \widehat G(x_j,L(x_i,y_k)),\quad
 \widehat G(x_i,L(x_k,y_j)),\quad
 \widehat G(x_k,L(x_j,y_i)).
$$
The first and last being equal says exactly that the triangle with
$$
 (a,b)=(x_k,y_i),\qquad (r,s)=(x_i,y_k),\qquad c=L(x_i,y_k)
$$
contributes to $L_\tau$ at $(p,z)=(x_j,L(x_j,y_i))$, since $F(x_j,y_k)=0$. All three reverse crosses are absent and all three outer triples are valid except for $o(n^4)$ choices by the ordinary angle estimates. At least one of the three equalities holds, and each can be rotated into the specified equality. A triangle with the extra edge specifies all indices and $t$ up to these rotations. Hence $\sum_{\tau:(r,s,c)\in D}L_\tau\gg_\alpha n^4$. By (16) at least $\Omega_\alpha(n^3)$ such triangles have $Q_Y$ bounded below by a positive constant. Use $\sum_c Q_Y(a,b,c)^2\le4n\gamma_G^2$ as in [reverse words (16)](reverse-words.md) to exclude the small multiplicities just as in §7. This proves (15).

The three-sign count of $\sum L_\tau$ used no reversal test. It is the passage through (16) that uses $K_3^Y$. For instance, for any fixed tolerance $\alpha$ in this regime, all but at most $\alpha n^2$ red cells have at least $\kappa n/2$ neighbours satisfying (15). Otherwise choose $D$ among the deficient cells. This still leaves open a positive proportion of low-multiplicity moves spread among cells with many high-multiplicity neighbours.
