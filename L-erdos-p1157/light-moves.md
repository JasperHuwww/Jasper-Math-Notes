# A two-colouring for the moves that concentrate paths

[PROOF, provisional hand proof] The whole ambient table $E\subset X\times Y\times Z$ has order $n$ and $\min(C_X,C_Y,C_Z)=o(n^3)$. This last assumption needs only one direction, also when the working grid is permuted. All counts allow repetitions unless excluded. The key input is the **odd length** extension in [matched paths §2](matched-paths.md). We use ordinary triangle removal even for long odd walks.

## 1. Statement

On $X\times Y$ let $M_x:X\to Y$ be the matching at $x\in Z$ and
$$
 V_x(a,b)=(M_x^{-1}b,M_x a),\qquad \Gamma(q,V_xq)=1/n
$$
on defined moves with all other matrix entries zero. The endpoints determine the letter. At a move $(q,v)$ the two cells of the matching used to make it are called the arms. Define
$$
 p(q,v)=n\Gamma^3(q,v),\qquad
 m(v,w)=n^2\Gamma^2(v,w).
$$
Thus $p(q,v)$ counts three-step alternatives divided by $n^2$. Both kernels use the entire ambient table.

There is a colouring of the cells with **two** colours for which
$$
      \sum_{(q,v)\ {\rm move\ with\ like\ coloured\ arms}} p(q,v)=o(n^3).
                                                                   \tag{1}
$$
In particular all but $o(n^3)$ such moves have $p\le\epsilon_n$ for one $\epsilon_n\downarrow0$. This includes arms in different rows of any one letter, regardless of occupancy of $q,v$. In the three grid directions use the three colour bits together. Inside every $U\subset E$ one class has at least $|U|/8$ cells and works in all three directions. The colours can be chosen before $U$ is given.

## 2. Odd cycles on the arms

Fix $\beta>0$. At each $x$ put an undirected graph on the rows of $M_x$, joining different $a,c$ if
$$
               p((a,M_xc),(c,M_xa))\ge\beta.
$$
This is symmetric. For every fixed odd $l\ge3$, the number of ordered closed walks of length $l$ in these graphs, summed over $x$, is
$$
                              o_\beta(n^{l+1}).                   \tag{2}
$$

To see this, write the arm vertices as $a_0,a_1,\ldots,a_l=a_0$. Turn them into an alternating path in the row and column parts by writing $a_i$ at even indices and $M_xa_i$ at odd ones. Its ends are $t=a_0,d=M_xt$. Each consecutive pair gives a grid position $q_i$ in row-column order for $1\le i\le l$. At every position attach the Euclidean vector
$$
 L_{q,x}=\sqrt n\,\Gamma(V_xq,\cdot),\qquad u_q=\sqrt n\,\Gamma^2(q,\cdot).
$$
Their norms are at most one by substochasticity, symmetry and the entry bound. On a marked position (one of the above edges at $x$) their scalar product is $p(q,V_xq)\ge\beta$. The scalar product of two $L$ vectors at $q$ is $m(V_xq,V_yq)/n$.

Suppose the left side in (2) exceeds $a n^{l+1}$ along a subsequence for some $a>0$. We will duplicate the letter on the whole path, keeping all these last scalar products at least $\beta^2/2$. We include details of the dimension issue.

At each $q$ take the normalized common direction $u_q$ first, then an eigenbasis of the covariance of the perpendicular parts of $L_{q,x}$ over uniform letters, setting unmarked vectors to zero. At an empty position the choice is immaterial. Pass to limits of the grid averages of each ordered perpendicular eigenvalue. The sum of the limits is at most one. Choose a first fixed cutoff $k_0$ so the limiting energy between $k_0$ and any later fixed $k_1$ is sufficiently small. In fact the load at a given $(q_i,x)$ in the original walks is at most $n^{l-2}$ since two arm vertices are specified. We can discard walks with intermediate squared norm above $\beta^2/8$ at any position and retain at least half the lower bound. This holds for each fixed $k_1$ and sufficiently large $n$. Bin the leading coordinates including the common direction to Euclidean diameter $\beta^2/8$. Keep a frequent tuple of bins for the $l$ slots. Its lower count is uniform in the later cutoff.

Fix the $l-1$ internal row and column vertices of the alternating path. The retained walks give edge-disjoint triangles on $(x,t,d)$, by the Latin property and recovery of all arm vertices from the path and $x$. A positive fraction of the $n^{l-1}$ choices have $\Omega(n^2)$ such triangles. Use their three projections as a graph. Triangle removal supplies $\Omega(n^{l+2})$ tuples in total, with a new triangle $(y,t,d)$ in that graph. The face $(t,d)$ still recovers $x$. The face $(y,t)$ supplies the first and all internal marks for $y$, and $(y,d)$ supplies the last. Each is in the same bin as its $x$ counterpart at that very position and satisfies the intermediate norm bound.

The mean square of the inner product of tails for two independent letters at a position is at most $1/(k_1+1)$ by the covariance trace bound. For fixed $(q_i,x,y)$ at most $n^{l-2}$ of the new tuples are possible, by recovering the two specified arm vertices at $x$ and choosing the rest. Hence for $k_1$ large enough we lose less than half the count at tail absolute error above $\beta^2/4$ on any slot. Leading inner products are at least $7\beta^2/8$, and the intermediate absolute cost is at most $\beta^2/8$. On the remaining tuples all $l$ positions satisfy
$$
                         m(V_xq_i,V_yq_i)\ge \beta^2 n/2 .
$$
They give walks in the graph $W_{(x,y)}$ of matched paths, joining the ends of the real diagonal $d=M_xt$. Both ends are in the common domains by the two end marks. The odd length estimate there gives $o(n^{l+2})$, a contradiction. This proves (2). The proof did not require a separate arm matching for the internal slots of the traded triangle.

## 3. From walks to a single cut

Choose $\epsilon_n\downarrow0$ sufficiently slowly that (2) holds at cutoff $\epsilon_n$ for every fixed odd length. Apply the elementary colouring argument of [universal switching §3](universal-switching.md) with all edge signs negative. To detail the averaging, if the sum of the minimal numbers of uncut edges were not $o(n^3)$, a positive fraction of letters would each require $\Omega(n^2)$ uncut edges. Choose one such letter at each order with $o(n^l)$ odd closed walks at every fixed odd $l$, by averaging and diagonal selection. On these single graphs the cited argument makes all but $o(n^2)$ edges cross the cut, a contradiction. Assign the cut bit to the actual cell of the matching at that row. Loops cost at most $n^2$ moves. This proves (1).

In particular for **any** one colour class $D$, the transposed octahedron moment of its own grid is $o(n^5)$ in counting units. Indeed $n^4\operatorname{tr}\Gamma_D^4$ is at most $n^2$ times the sum in (1). The bound even holds with the last three matrices unrestricted and only the first move required to use $D$. It gives no corresponding bound on ordinary octahedra. See [long dispersion §6](long-dispersion.md) for the distinction.

## 4. Simultaneous prediction estimates

Fix $v$ and any $S\subset N(v)$ consisting of moves with $p(v,q)\le\epsilon$. For every $s\ge2$ the subprobability vector for the first move into $S$ followed by $s-1$ unrestricted steps satisfies
$$
 \left\|\frac1n\sum_{q\in S}\Gamma^{s-1}(q,\cdot)\right\|_2^2
       \le \frac{1}{n^4}\sum_{q,q'\in S}m(q,q')
       \le \frac{|S|\epsilon}{n^2}.                              \tag{3}
$$
The norm uses counting measure. The first step is contraction from $s=2$, and the second uses $\sum_{q'\in N(v)}m(q,q')=n^2p(v,q)$. Thus **every** list of $Kn$ grid points costs at most $\sqrt{K\epsilon |S|/n}$ in this scaled walk law. Even if the list is specified first and we select only the $q$ from which at least $\delta$ mass arrives on that list, at most $K\epsilon n/\delta^2$ such light choices survive. A different list for each $q$ is not allowed in this inference.

Write $A$ for the matrix of all moves with like coloured arms, still divided by $n$. We have
$$
          \|A\Gamma\|_{\rm HS}^2\le
          \operatorname{tr}(A\Gamma^3)=o(n),                      \tag{4}
$$
by $0\le A\le\Gamma$ entrywise and (1). For paths of any length $s\ge2$ require just one specified step to have like coloured arms. The scaled endpoint matrix is $\Gamma^i A\Gamma^{s-1-i}$ and its squared Hilbert-Schmidt norm is $o(n)$ by (4), symmetry and contraction. The same holds for any thinning of the paths. All these estimates are uniform, with the same bound even for varying $s,i$.

In units $n^{s+2}$, a relation of size at most $Kn^3$ on the ordered endpoints therefore captures $o(1)$ for every fixed $K$, by Cauchy. There is also the bound
$$
  n^{-2}\sum_{v,w} (\Gamma^i A\Gamma^{s-1-i})(v,w)\,n\Gamma^s(v,w)=o(1)
                                                                   \tag{5}
$$
since $\|\Gamma^s\|_{\rm HS}^2\le n$. The ambient path multiplicity at the endpoints is consequently $o(n^{s-1})$ outside negligible mass. For a fixed longer walk, the interval estimates hold in the full denominator by at most $n$ choices per exterior step. They also allow a forbidden list **depending on the exterior letters** provided its size is at most $Kn^3$ after those letters are fixed. Each fixed word extends given endpoints at most once in either direction.

At half or at any other density the normalization above is the count of paths divided by $n^{s+2}$. The statements do not estimate the success probability conditional on a family of vanishing mass.

## 5. Relation to the coordinate signs

[All switches §§1–4](all-switches.md) gives another proof of (1). When $C_Z=o(n^3)$ the existing transposed pair rule of [universal switching §6](universal-switching.md) already suffices for the $XY$ grid. The new point in (1) is that this direction need not itself have subcubic count. The proof in §§2–3 also works verbatim with any unit vectors in place of the displayed $L_{q,x}$ and $u_q$ for which a fixed positive scalar product between the two letter vectors implies membership of the output pair in a common relation of size $O(n^3)$. In that case delete the low-$m$ pairs in the relation as in all switches §1. For this variant require the threshold at **both** orders of an arm pair so the graph is undirected and the needed test is available at each position of the alternating path.

[DATA] [Checks](code/check_codex_light_moves.py) on 44 boards covered 72,352 distinct-letter trades at lengths three and five, 6,320 list estimates and 210,031 transposed arrays, including repetitions. The finite computations do not prove removal or the asymptotic graph colouring.
