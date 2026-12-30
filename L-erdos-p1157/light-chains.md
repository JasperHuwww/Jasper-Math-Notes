# Intermediate multiplicities on all intervals of a swap walk

[PROOF, provisional hand proof] The argument uses [binary six §2](binary-six.md), [correlated six §§1–3](correlated-six.md) and a finite colouring step. Its power assumption is just the **single** vanishing count $K_3$ for the lower bound. The upper bound and the existence of long chains of light two-step turns require no vanishing reversal count.

## 1. Statement

Let $U\subset E$ have density bounded below, with $\min(C_X,C_Y,C_Z)=o(n^3)$ for $E$. Use the $XY$ grid with letters in $Z$ as in correlated six. The $x$-move is $V_x(a,b)=(M_x^{-1}b,M_x a)$, where $M_x$ is the matching $X\to Y$. Its two arms must both exist. Set $\Gamma(v,w)=1/n$ on moves of $E$ and zero otherwise. The number of ambient paths of length $s$ between given ordered endpoints is
$$
          N_s^E(v,w)=n^s\Gamma^s(v,w),\qquad m_E=N_2^E .
$$
A directed path includes the grid positions and its successive letters. A letter together with either end determines one step, and two adjacent grid positions determine their letter. All lengths below are fixed before $n$ tends to infinity.

For every $d\ge2$ there is a family $\mathcal P$ of $\Omega_d(n^{d+2})$ paths $v_0,\ldots,v_d$ such that all moves use only $U$ and every even-numbered position is occupied in $U$. Every interval $[i,j]$ of length $s=j-i\ge2$ on every path satisfies
$$
                    N_s^E(v_i,v_j)=o(n^{s-1}).                    \tag{1}
$$
In particular this includes turns whose middle position is the occupied one. At $N(E)=o(n^3)$ one may take all odd-numbered positions missing in $E$. If desired omit any prescribed $O(n^3)$ ordered pairs of grid points as endpoints at each of the intervals.

Suppose also $K_3(X,Z;Y)=o(1)$. Use the subsequence, $R,C,B,f$ and the rank $j_U(\kappa)$ of [correlated six §1](correlated-six.md). There are fixed $c,\kappa>0$ such that in addition to (1), the following holds simultaneously at every such interval. Keep the **entire exterior** of the interval fixed, including $v_i,v_j$. Then at least
$$
                     c(1+j_U(\kappa))\,n^{s-2}                   \tag{2}
$$
different replacements of the interior still give paths in $\mathcal P$. The rank tends to infinity, and the normalization is that of the actual number of replacements. One can require
$$
 \begin{split}
 C(v_i,v_{i+1})&\le-c,\\
 C(v_i,v_{i+2})&\ge c,\qquad
       \langle f(v_i),f(v_{i+2})\rangle\ge B(v_i,v_{i+2})+c .
 \end{split}                                                     \tag{3}
$$
For each aligned dyadic interval of length at least two the second line holds at its endpoints too. Aligned means $[a2^h,(a+1)2^h]$ contained in the path. We do not assert that every positive-density thinning of all paths has these properties. In particular (2) is internal to one large family chosen for the conclusion.

## 2. A finite colouring observation

Take two copies of the grid. A marked edge in our bipartite graph joins an occupied position in copy 0 to a position in copy 1 by a move using $U$. In copy 0 we require occupation in $U$. At each letter $x$ the edge from $(a,M_x r)$ to $(r,M_x a)$ is indexed by the arc $a\to r$ on its matching rows. Omit loops on rows. Directions of traversal of this bipartite graph are independent of the indexing arc. For an integer $k\ge2$, count ordered transitive $k$-tuples in one matching with all earlier-to-later arcs present, summing over the matchings. The denominator is $n^{k+1}$.

We can start with positive transitive counts at **any fixed** $k$. Without the $K_3$ assumption use [oriented stars](oriented-stars.md). With this assumption keep only edges with $C(v,w)\le-\gamma$ for a sufficiently small fixed $\gamma>0$ depending on $k$, the density floor and the profile. For $k=2$ this is the strict negativity through any positive-density subtable in correlated six §2. For the induction, choose one uniform source row independently at each letter and keep its outneighbours, taking the empty set at an undefined source. They give a random subtable with positive expected density by the two-vertex assertion. With probability bounded below its density has a fixed positive lower bound. Apply the previous size assertion in that subtable, using the original $C$. Each tuple with the source adjoined costs $1/n$ for the source choice. Take the smaller of the two thresholds. This proves the claim uniformly over $U$.

If the edges have a bounded number of colours, a positive transitive count at a sufficiently large size gives a positive monochromatic transitive count at any required smaller size. Apply finite Ramsey on the unordered pairs of the large tuple coloured by their forward arcs. At most a constant times $n^{k-k'}$ large tuples extend one specified smaller tuple of size $k'$. All these assertions hold for subgraphs with the required starting count. Counts of positive density here mean a fixed lower bound in the indicated units.

## 3. A join at either endpoint

Consider a marked edge family with positive transitive triple count. Fix a side $b=0$ or $1$ as centre. A mark at $(q,x)$ means that the edge of letter $x$ at grid position $q$ on side $b$ belongs to this family. For each of finitely many tests attach to these marks vectors $L_{q,x}$ in a real Hilbert unit ball, with
$$
               \langle L_{q,x},u_q\rangle\ge\beta>0              \tag{4}
$$
for some common unit direction at each $q$, separately for each test. Dimensions can vary. There are $\Omega(n^4)$ choices of two marked edges at the same $q$, with letters $x,y$, for which
$$
  m_E(V_xq,V_yq)<\tau n,\qquad
      \langle L_{q,x},L_{q,y}\rangle\ge\beta^2/2                 \tag{5}
$$
in every test. The lower constant is independent of fixed $\tau>0$. The empty collection of tests is allowed.

Indeed, order the triple of rows $i,t,u$ with $i$ the source, put $d'=M_xt,\ v=M_xi$. On side 1 the marks at
$$
                    (t,v),\quad (u,v),\quad (u,d')
$$
are exactly the three forward arcs. On side 0 use the reverse order of the three rows in this display, which again accesses the original forward arcs. Thus either choice gives the hypothesis of binary six (2) on the marks.

For clarity the vector refinement is given here. At each $q$ and each test extend $u_q$ using an eigenbasis of the covariance over letters of the perpendicular parts, zero at absent marks. Pass to convergence of the grid means of each fixed eigenvalue in decreasing order, padding with zeros. Their limits have sum at most one. Choose a first fixed cutoff $k_0$ so that for every later fixed cutoff $k_1$ the intermediate band $(k_0,k_1]$ has sufficiently small limiting mean energy. Discard triples where at any slot in any test this band has squared norm above $\beta^2/8$. The load at $(q,x)$ in one slot is at most $n$, so we may keep half the starting lower bound. Partition the leading coordinates, including $u_q$, into finitely many bins of diameter $\beta^2/8$. Use a largest list of triples with specified bins at all three slots. Its lower bound is independent of $k_1$.

At fixed $u,v$ apply triangle removal to the edge-disjoint triples $(x,t,d')$ of this list as in binary six §2. In the new triangles $(y,t,d')$ the face $t,d'$ still recovers $x$, and the other two faces retain the tests for $y$ at the same slots. We get $\Omega(n^5)$ tuples in total, independently of $k_1$. For independent letters at a given $q$ the mean square of the tail inner product is at most $1/(k_1+1)$. The load of each $(q,x,y)$ is at most $n$ at each slot, including the last since $x,d'$ determine $t$. Choose $k_1$ now to lose less than half the count at tail absolute error above $\beta^2/4$. The leading inner product is at least $7\beta^2/8$, and the intermediate loss is at most $\beta^2/8$. This proves the vector part at all three slots. By [matched paths (2)](matched-paths.md) the number of these tuples with all three codegrees at least $\tau n$ is negligible. The slot with small codegree has the same load bound $n$, proving (5). Subsequence extraction in this argument is legitimate by applying it to any contrary sequence of families, including varying vector tests and fixed positive starting bounds.

## 4. Doubling a chain

Choose $\tau=\tau_n\downarrow0$ sufficiently slowly that the all-heavy count of matched paths (2) is still $o(n^5)$ for the ambient table, using the whole threshold graph. This is the only term needing the slow choice in §3. We can therefore use (5) with this same $\tau_n$ at every application, including after choosing a subgraph adaptively.

For dyadic $l$ we claim the following. From a subgraph with positive transitive count at a sufficiently large size $k_l$ one obtains $\Omega(n^{l+2})$ paths of length $l$ starting on a prescribed side. Every two-step turn is light in the sense of (5). In the vector version each edge has the original fixed negative bound, and the positive bound on $C$ in (3) holds on all two-step turns and all aligned dyadic intervals of length at least two, with a possibly smaller positive constant. The conclusion works with any fixed strictly negative threshold on the original edges when the starting count hypothesis holds. At length one take $k_1=2$. In this paragraph the subscript on $k_l$ refers to path length, separately from the spectral cutoffs in §3.

Given $k_l$, take $k_{2l}$ large enough for two colours and target size $\max(3,k_l)$. We will join two paths of length $l$ at a centre on side $b$, chosen so that their far ends lie on the desired starting side. Colour an edge good if, starting at its side $b$ endpoint and traversing it first, it gives at least $\zeta n^{l-1}$ paths of length $l$ as above. Fix the positive bound for their correlations and $\zeta$ as follows. If the bad edges have the monochromatic transitive lower bound of §2, the induction hypothesis applied just to that graph gives a fixed positive correlation threshold and a path count at least $\zeta_0 n^{l+2}$. Use this threshold for the colour test and $\zeta<\zeta_0$, chosen before actually colouring. There are at most $n^3$ edges. Thus that many paths in the bad family are impossible. The good edges must have positive transitive triple count. This use of Ramsey allows the first-edge restriction without any assertion about the distribution of paths on arbitrary marks.

Apply §3 to good edges. In the vector version use two tests. The first is $R(V_xq)$ with common direction $-R(q)/\|R(q)\|$. The second is the mean of $R$ at the far end of a uniform accepted length-$l$ continuation with this first edge. Its common direction is $(-1)^l R(q)/\|R(q)\|$ by the induction hypothesis, using the full length-$l$ interval when $l$ is even. Both satisfy (4) with a fixed positive constant, since $\|R(q)\|\le1$ and the strict negative edge bound excludes zero. The first test controls the new two-step turn. The second gives a positive expected inner product at the two far ends of independent accepted continuations. A fixed positive fraction of the continuation pairs therefore have actual inner product at least $\beta^2/4$. In the version without $K_3$ just omit both tests.

Reverse the first continuation and append the second. Each pair of initial edges gives $\Omega(n^{2l-2})$ choices. There is no unbounded overcount since the split point is fixed and its side and the neighbouring positions recover both indexed arcs. Reversal of a dyadic block preserves the family of aligned intervals, and each aligned proper dyadic interval of the result lies in one half. This proves the induction. First choose the final length and required transitive size, then obtain the initial edge threshold from §2. The induction only uses smaller fixed path constants after that choice.

## 5. Upper bounds simultaneously on every interval

For now take length $L$ a power of two at least two, starting at an occupied position. For fixed endpoints of any interval of length $s\ge2$ in the paths of §4, there are at most
$$
                       \tau_n n^{s-1}
$$
possible interiors, even allowing all exterior choices. Prescribe the last $s-2$ moves backwards from the right endpoint and use lightness of the first turn. This also shows that any list of $O(n^3)$ endpoint pairs at that interval costs $o(n^{L+2})$ paths, since the exterior costs at most $n^{L-s}$. More generally the ambient pairs with $N_s^E\ge\sqrt{\tau_n}\,n^{s-1}$ number at most $n^3/\sqrt{\tau_n}$ by counting all ambient paths. Discard these at each interval, proving (1).

If $N(E)=o(n^3)$, swaps between two occupied grid positions in $E$ number $o(n^3)$ including loops. Each step on such a swap costs at most $n^{L-1}$ choices of the other letters. In the vector version we may also insist that the actual probe correlations satisfy the second inequality of (3) at each interval with positive residual correlation. Indeed [correlated six (2)](correlated-six.md) holds in absolute mean on every fixed path length. Each subpath has at most $n^{L-s}$ extensions. Reduce the correlation threshold by a factor two.

For the assertion without $K_3$ take prefixes of length $d\le L$. There are at most $n^{L-d}$ extensions of a prefix. For the other assertion we first prove (2) at length $L$.

## 6. Lower bounds with a fixed exterior

The point of the following positive weight is to permit removal of all exterior restrictions when estimating a loss. Put
$$
    Y(v)=1_{\{v\ {\rm occupied\ in}\ U\}}R(v),\qquad
    B_0(v)=Y(v)\otimes Y(v),\qquad
    W(v,w)=\langle B_0(v),B_0(w)\rangle=\langle Y(v),Y(w)\rangle^2 .
$$
Here $B_0$ is unrelated to the two-point compact term $B$. We have $0\le W\le1$ on every pair. On the family of §5, $W(v_0,v_L)$ is bounded below by a fixed positive constant by the full-length comparison and occupancy at both ends. Let the total of these weights in units $n^{L+2}$ be at least $a>0$.

For an interval $[i,j]$ define
$$
     W_{ij}(v,w)=\langle (\Gamma^i B_0)(v),
                         (\Gamma^{L-j} B_0)(w)\rangle .
$$
It is the sum of the endpoint weights over all unrestricted exteriors, divided by $n^{L-s}$. In particular $0\le W_{ij}\le1$. Let $r=j_U(\kappa)$, using uniform Hilbert norms as in §1. Split the rows $Y$ by projection onto their first $r$ right singular directions and the orthogonal complement, denoting these components by $Y_0,Y_1$. Write $g(v)=\|Y_0(v)\|$. We have $\mathbb E g^2\le\kappa$. For
$$
   W'(v,w)=\langle Y_1(v),Y_1(w)\rangle^2
$$
the pointwise difference is at most $2g(v)g(w)$ in absolute value, and
$$
    \mathbb E_{v,w} W'(v,w)^2
      \le \mathbb E_{v,w}\langle Y_1(v),Y_1(w)\rangle^2
      =\sum_{t>r}s_t(Y_U)^4\le1/(r+1).
$$
The last inequality uses total squared singular mass at most one. After the same exterior averaging, $W'_{ij}$ still has squared norm at most $1/(r+1)$ by contraction. The error is at most $2(\Gamma^i g)(v)(\Gamma^{L-j}g)(w)$, whose total in the unrestricted interval law $n^{-2}\Gamma^s(v,w)$ is at most $2\kappa$ by Cauchy and contraction. These estimates include the end intervals with a zero power.

For a fixed small $t>0$ discard paths of the family with $W'_{ij}(v_i,v_j)\le t$. Their weight loss in full units is at most $t+2\kappa$. Indeed the entire exterior sum is an upper bound by nonnegativity of the **original** weight, and the remaining interior count is bounded by the unrestricted one. On the retained paths the number of possible ordered pairs at this interval is at most
$$
                        \frac{n^4}{(r+1)t^2}.                     \tag{6}
$$
Do this at all intervals of length at least two, choosing $t,\kappa$ small enough to leave weight at least $a/2$.

Now delete any nonempty class with a fixed exterior, including both interval endpoints, having fewer than $c(1+r)n^{s-2}$ remaining paths. Repeat as long as possible at any interval. For each interval there are at most (6) times $n^{L-s}$ possible exterior keys. Each key can be charged only once, since deletion empties the class. Thus the loss per interval is at most $c n^{L+2}/t^2$ paths in the entire process. Choose $c$ small enough to leave $\Omega(n^{L+2})$ paths. This proves (2) on the final family. Passing to prefixes preserves the bound with a fixed exterior, since we can use any one extension of a given prefix and hold the entire suffix fixed too. This proves §1.

The same counting permits a further fixed small fraction of arbitrary deletions followed by peeling anew, with smaller constants. It also permits a fixed finite set of extra forbidden pair lists in (1). All threshold choices are at fixed length. No quantitative convergence rate in the subcubic assumption is needed.

## 7. Disjoint alternatives and the shape of the paths

Before the peeling step the rows of the $L+1$ positions may be required to be pairwise distinct, and likewise their columns. For a repetition fix the left position and vary the last letter before the right position, conditioning on all the other letters. The row or the column at the right position is injective in this last letter. Hence each restriction costs $O(n^{L+1})$ paths. Require also all letters different at the same cost. The symbols at the occupied even positions are pairwise distinct by the forbidden endpoint lists of §5, since pairs of positions of equal symbol number at most $n^3$. To exclude equality of one of these symbols with a step letter, start at that occupied position and travel in both directions. The symbol there already prescribes that letter. All these exclusions work also in the first assertion without peeling.

Thus a length-$d$ path, retaining the occupied even cells and all arms, gives
$$
     2d+1+\lfloor d/2\rfloor\ \text{distinct cells on}\
     3d+3+\lfloor d/2\rfloor\ \text{vertices}.
$$
Indeed adjacent positions $(a,b),(a',b')$ use the two crossed positions $(a,b'),(a',b)$ for the arms with their common letter. These and the even positions are distinct by the row and column restrictions. There are $\Omega_d(n^{d+2})$ different sets by bounded descriptions.

Under the additional $K_3$ hypothesis, at every interval of length $s\ge2$ in the conclusion, any one prescription of an **internal row**, **internal column** or **step letter** at a specified place leaves at most $n^{s-2}$ replacements. For a letter, prescribe $s-2$ more letters, leaving a single gap. Travel inwards from both ends and use uniqueness of a step. For a coordinate at an internal position leave the two steps adjacent to this position unspecified. From either side that one coordinate determines the adjacent letter by injectivity, and the two answers must give the same grid position. Consequently one can choose $\Omega_d(1+j_U(\kappa))$ replacements with disjoint internal rows, internal columns and letters across the alternatives, also avoiding any fixed number of further vertices in these roles. Each previous choice rules out at most $O_d(n^{s-2})$ options in (2). We do not require the symbols of the internal even cells on different alternatives to be disjoint.

[DATA] [Finite checks](code/check_codex_light_chains.py) on 30 tables covered 8,948 corner orientations, 279,280 four-step walks, 127,944 exterior entries and 411,913 one-datum bounds. Thresholds on the partial tables alone could delete all paths in the small examples. Complete controls with no multiplicity cutoff were included to exercise survival as well. The combined tests found 19,500 removed classes and 48,524 surviving prefix keys. These checks cover finite accounting only.
