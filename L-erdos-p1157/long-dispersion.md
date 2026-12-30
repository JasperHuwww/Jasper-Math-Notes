# Vanishing bounded-list success for long walks at half density

[PROOF, provisional hand proof, 2026-12-29] We use only the three-step obstruction [matched paths (2)](matched-paths.md), not the stability argument in that note. First we localize its error at the middle grid point. A power argument then gives decay in the path length and a spectral consequence.

## 1. Statement

Use the symmetric grid graph on $Z\times Y$ joining $(r,c)$ to $(d,t)$ for a letter $x$ with $(P_xt,P_x^{-1}d)=(r,c)$. Denote its adjacency matrix divided by $n$ by $A$, allowing loops. Write $H(t,d)$ for the shadow on $Y\times Z$, identifying its support with the corresponding grid positions. Use uniform probability measure on the $n^2$ grid positions when averaging vectors. The matrix power convention uses ordinary products. The codegree of grid positions $v=(r,c)$ and $w=(s,y)$ is
$$
                  m(v,w)=n^2 A^2(v,w).
$$

Suppose $N=o(n^3)$ and $|E|/n^2\to1/2$. Let $p_l(K)$ be the largest fraction of actual walks of $l$ moves for which the endpoint belongs to a list of at most $Kn$ grid points specified by the starting point. For each fixed $l,K\ge1$,
$$
  \boxed{\quad\limsup_n p_l(K)\le
        \left(1+\frac{\lfloor(l-1)/4\rfloor}{192}\right)^{-1}.\quad} \tag{1}
$$
In particular $\lim_{l\to\infty}\sup_{K\ge1}\limsup_n p_l(K)=0$. This includes lists predicting one final coordinate from the start and the other final coordinate. The budget $K$ may depend arbitrarily on the fixed length. All the limits are in the indicated order.

## 2. A loss at occupied middle points

For now assume only $\min(C_X,C_Y,C_Z)=o(n^3)$. Fix $\tau>0$. Call a two-step path light if the codegree of its ends is less than $\tau n$. For any $U\subset H$ of density $\rho=|U|/n^2$ bounded below by a fixed positive number, there are $\Omega_\rho(n^4)$ light paths centred in $U$. In the half regime of §1 we have the explicit uniform lower bound
$$
             \#\{\text{such paths}\}/n^4\ge \max(\rho^4/192,\rho^2/768)-o(1).     \tag{2}
$$

Count choices $x,b,t,d,u,v$ with $(x,t,d)\in E$, all of
$$
   (t,d),(u,d),(t,v),(u,v)\in U,\qquad
   F(b,t)G(b,d)F(x,u)G(x,v)F(b,u)G(b,v)=1,                       \tag{3}
$$
where $F,G$ are the $XY,XZ$ shadows. The four $U$ tests involve actual shadow pairs, with no prescriptions on their letters except at $t,d$. At $i=(x,b)$ the last three grid points of the square are centres of two-move paths with letters $x,b$. If all three paths are heavy we get exactly the three factors of [matched paths (2)](matched-paths.md) on the real diagonal $d=P_x t$, with the roles of the displayed free variables adjusted. Thus this case costs $o_\tau(n^5)$. A particular light path in any one of these three positions costs at most $n$ extensions. At $(u,d)$ use $x,d$ for $t$ and leave $v$ free. At $(t,v)$ leave $u$ free. At $(u,v)$ leave $t$ free.

For the qualitative lower bound restrict to the table of actual cells above $U$ and use its three shadows. We detail the standard graph regularity step. Apply the tripartite graph regularity lemma with parameter $\epsilon\ll\rho$ to the three shadows together. Discard cells meeting exceptional vertices, irregular pairs or pairs of density less than $\rho/10$. Each deleted shadow edge costs at most one cell of this table, so a positive fraction remains. Some three clusters of sizes $\Omega_\rho(n)$ support $\Omega_\rho(n^2)$ of the remaining cells and all three pairs are regular of density at least $\rho/10$. Except for $O(\epsilon n^2)$ cells in total over all clusters, each of the three pairs of a cell has a linear common neighbourhood in the third cluster. Indeed inside any regular triple, for all but an $\epsilon$ fraction of the first vertices the degree to the third cluster is typical from below. For each such neighbourhood all but an $\epsilon$ fraction of the second vertices see the required proportion of it. One can discard these exceptions before selecting the triple. Given a remaining cell $(x,t,d)$, the common neighbourhoods of $(t,d),(x,d),(x,t)$ supply the three sets for $b,u,v$. Each has relative size at least $(\rho/10-\epsilon)^2$. Regularity gives a positive density of triangles there by choosing a typical first vertex and counting edges between its two neighbourhoods. These are choices in (3). This proves the qualitative assertion.

At half density there is a direct count. The sum over $b$ contributes $(1/16+o_{L^1}(1))n$ on $t,d,u,v$ by the cuts of $F,G$, since the four probes are independent in the full denominator. For example, expanding the second moment in $b,b'$ uses just the two pair codegrees of $b,b'$. A given $t,d$ admits at most one $x$. To remove $F(x,u)$ with factor $1/2$, fix $d,v$ and use its cut on $x,u$. Here $t=P_x^{-1}d$ is a function of $x$ and all $u$ tests are separate. To remove $G(x,v)$ with factor $1/2$, fix $t,u$ and use $d=P_xt$. This leaves the four-cycle density of $U$ divided by $64$, up to $o(1)$ in $n^5$ units. The four-cycle density is at least $\rho^4$ by two applications of Cauchy. The three error positions give (2).

For the stronger small-set bound, require only $H(t,d)=1$ at the first corner. Put $a(u)=\mathbb E_v U(u,v)$ and $b(v)=\mathbb E_u U(u,v)$, using $U$ also for its indicator. Weight (3) by
$$
                 \frac1{\max(a(u),b(v),\epsilon)}
$$
for fixed $\epsilon>0$. At an error on $(u,d)$ the sum of weights over $v$ is at most $n$ by the condition $U(u,v)=1$. At an error on $(t,v)$ use the other degree. At $(u,v)$ there are at most $n\min(a(u),b(v))$ choices for $t$ since $d=P_xt$, $U(t,v)=U(u,d)=1$. Thus each error still costs at most $n$. The all-heavy term remains negligible at fixed $\epsilon$.

The previous replacements apply because the new weight depends only on $u,v$ and is bounded. Now remove $H(t,d)$ by cut at fixed $u,v$. The weighted count in $n^5$ units is
$$
       \frac1{128}\mathbb E_{u,v}
           \frac{U(u,v)a(u)b(v)}{\max(a(u),b(v),\epsilon)}+o(1).
$$
Replacing the quotient without $U$ by $\min(a(u),b(v))$ costs at most $\epsilon$. By Cauchy, $\mathbb E U\min(a,b)\ge\rho^2/2$, since $\mathbb E U/\min(a,b)\le\mathbb E U(1/a+1/b)\le2$ with zero summands off $U$. Divide by three and send $\epsilon$ to zero to prove (2).

## 3. Keeping only heavy two-step blocks

In the rest of the proof assume the half regime. All grid degrees divided by $n$ are $1/4+o(1)$ in absolute mean, by the two shadow cuts applied to $\sum_x F(x,t)G(x,d)$. Off $o(n^3)$ directed edges the two endpoints have opposite $H$ values by the angle flip at $x$. Hence there is a symmetric, nonnegative, substochastic matrix $P$ supported on edges between $H$ and its complement $J$ with
$$
        P\le4A,\qquad \sum_{v,w}|P(v,w)-4A(v,w)|=o(n^2).          \tag{4}
$$
Delete the exceptional edges and vertices with row sums in $4A$ exceeding $1+\epsilon_n$, where $\epsilon_n\downarrow0$ sufficiently slowly, then divide by $1+\epsilon_n$. For any fixed power the total mass changes by $o(n^2)$, by telescoping using the uniform row and column bound four. The average row sum of $P^l$ is $1-o(1)$ at each fixed $l$. Thus counts in the probability scaling for $P$ give fractions of actual walks up to $o(1)$ even for path-dependent selections.

For $u\in H$ write
$$
       \ell(u)=\sum_{v,w}P(u,v)P(u,w)1_{\{m(v,w)<\tau n\}} .
$$
By (2) and (4), for every $0\le g\le1$ supported on $H$,
$$
                    \mathbb E g\ell\ge(\mathbb E g)^2/48-o(1).    \tag{5}
$$
Indeed use upper level sets and Jensen. Define the symmetric matrix on $J$, extended by zero,
$$
                T(v,w)=P^2(v,w)1_{\{m(v,w)\ge\tau n\}} .
$$
For $0\le f\le1$ supported on $J$ and $g=P(f^2)$ we have
$$
 \langle f,Tf\rangle\le\mathbb E_{u\in H}^{\rm full}
                   g(u)\sqrt{1-\ell(u)}
        \le \|f\|_2^2-\|f\|_2^4/96+o(1).                          \tag{6}
$$
The superscript retains the original denominator $n^2$. At each $u$ apply Cauchy under $P(u,v)P(u,w)$ to $f(v)f(w)$ and the heavy indicator. The latter has second moment at most $1-\ell(u)$. Use (5), $\sqrt{1-t}\le1-t/2$ and monotonicity of $b-b^2/96$ on $[0,1]$ for $b=\mathbb E g\le\|f\|_2^2$.

Put $f_j=T^j1_J$ and $a_j=\|f_j\|_2^2$. Since $0\le f_{j+1}\le f_j$ pointwise, (6) gives
$$
      a_{j+1}\le a_j-a_j^2/96+o(1),\qquad
      \limsup_n a_j\le (2+j/96)^{-1}.                            \tag{7}
$$
The latter follows by induction from $a_0\to1/2$ and $(1-t)^{-1}\ge1+t$. Equivalently, on paths starting in $J$ the original mass surviving $2j$ consecutive heavy blocks of length two is at most the right hand side of (7), in full units, by symmetry of $T$.

## 4. Endpoint lists and the spectrum

For walks starting in $J$ test the first $2j$ two-step blocks with $j=\lfloor(l-1)/4\rfloor$. For walks starting in $H$ skip the initial step before testing the same number of blocks. The density at the new start in $J$ is at most one by the column sums. Thus (7) bounds the total surviving mass by $2a_j$. The part where a specified block is light has kernel with entries at most $16\tau/n$ by (4). Preceding and following it by any numbers of $P$ steps preserves this cap, using both row and column sums. A list of size $Kn$ therefore catches at most $16K\tau$ mass per tested position. Send $\tau$ to zero after taking the upper limit to obtain (1).

For each fixed $l\ge2$ there is also a trace bound
$$
 \limsup_n \frac1n\operatorname{tr}(4A)^{2l}
       \le 4\left(1+\frac{\lfloor(2l-2)/4\rfloor}{192}\right)^{-1}. \tag{8}
$$
Replacing $4A$ by $P$ costs $o(n)$ in the trace by telescoping (4) and using the $O_l(1/n)$ entry bound on the other $2l-1$ factors in cyclic order. For $P$ impose the same block tests in the first $2l-1$ steps. The closing step costs at most $4/n$ on the surviving mass and a light block costs at most $16\tau/n$ per starting point on all closed walks containing it at that location. This proves (8). In particular
$$
 \limsup_n n^{-1}\#\{j:|\lambda_j(4A)|\ge1-\eta\}=O(\eta)
 \quad (0<\eta<1/4)
$$
by choosing $l=\lceil1/\eta\rceil$. This concerns the fraction in units of $n$, although the grid has $n^2$ positions. It does not assert a uniform spectral gap on the orthogonal complement of the two shadow signs.

## 5. All positive densities, starting on an actual pair

At general density use the ordinary random walk on the grid, choosing uniformly from the available letters at every step. Suppose $|E|\ge\delta n^2$ for a fixed $\delta>0$ and $\min(C_X,C_Y,C_Z)=o(n^3)$. Let $p_l^{\rm real}(K)$ be the largest success probability with a uniform starting point in $H$ and lists of at most $Kn$ grid points per start. Then
$$
          \lim_{l\to\infty}\sup_{K\ge1}\limsup_n p_l^{\rm real}(K)=0 .       \tag{9}
$$
This formulation uses transition probabilities, whereas (1) counts walks uniformly. The start restriction matters to the proof.

Let $P$ now be the ordinary walk matrix on nonisolated positions and $\pi(v)=\deg(v)/n^3$ its reversible subprobability measure. All points of $H$ are nonisolated. Define $\ell$ as in §3 on the entire nonisolated grid. From the qualitative part of §2,
$$
             \sum_{u\in U}\pi(u)\ell(u)\ge c(\rho)>0                \tag{10}
$$
in lower limit for every sequence $U\subset H$ of density at least $\rho>0$. Each light path costs $1/(n^3\deg u)\ge1/n^4$ in this sum. The constant may be taken independent of the fixed threshold $\tau$ since only the all-heavy error in §2 depended on it.

Keep $T(v,w)=P^2(v,w)1_{\{m(v,w)\ge\tau n\}}$ on the whole nonisolated grid and put $f_j=T^j1$. As in (6), with $g_j=P(f_j^2)$ and norms for $\pi$,
$$
        \|f_j\|_2^2-\|f_{j+1}\|_2^2\ge\tfrac12\sum_u\pi(u)g_j(u)\ell(u).
$$
Here $f_j$ and $g_j$ decrease pointwise. Summing from zero through $j$ bounds the rightmost sum without the half by $2/(j+1)$. By (10), for every fixed $\xi,\rho>0$ the set in $H$ where $g_j\ge\xi$ has density below $\rho$ once $j$ is sufficiently large in terms of just $\xi,\rho$ and $n$ sufficiently large also in terms of $\tau,j$. In particular the uniform $H$ mean of $P f_j\le\sqrt{g_j}$ tends to zero in this order of limits, with the length requirement independent of $\tau$.

For walks of length $l$ skip the initial step and test $j=\lfloor(l-1)/2\rfloor$ two-step blocks. The last estimate bounds the chance of surviving all tests. We verify carefully that a list cannot catch appreciable mass by using a light block. First work in starting measure $1_H\pi$. Visits to vertices of degree below $\epsilon n$ cost at most $(l+1)\epsilon$ by stationarity. For a light block with all three degrees at least $\epsilon n$, its transition matrix $B$ satisfies
$$
      B(v,w)\le\tau/(\epsilon^2 n)\le n\tau\pi(w)/\epsilon^3 .
$$
The second bound holds even at lower-degree $w$, since the block then has zero entry. The bound by $n\tau\pi(w)/\epsilon^3$ is preserved by all preceding and following powers of $P$. Since $\pi(w)\le n^{-2}$ a list captures at most $K\tau/\epsilon^3$ per block.

For uniform starts in $H$ fix $\rho_0>0$ and choose $b>0$ so small that fewer than $\rho_0n^2$ occupied points have degree below $bn$, for all large orders. This follows from (10) since $\ell\le1$, using for example $\tau=1/2$. Such points cost at most $\rho_0/\delta$ in probability. On the rest the uniform starting law is dominated by $\pi/(\delta b)$. Thus for each fixed $l,K$ we may take the upper limit in $n$, then send $\tau$ to zero, then $\epsilon$ and finally $\rho_0$ to zero in the list error. The bound for survival is independent of these choices in upper limit. This proves (9).

In particular for every fixed tolerance there is a fixed length at which almost all of the resulting probability (up to that tolerance) goes to endpoints outside any prescribed bounded lists for one coordinate given the other. The argument gives no bound on the same event at length three.

## 6. Why the two-move and long-walk questions differ

A proposed strengthening of [matched paths (3)](matched-paths.md) at arbitrary density would make the successes $o(n^4)$ for every fixed budget, already for two moves with all starts. For subcubic $N$ this universal statement is equivalent to the vanishing of the **ordinary** octahedral density for all such tables.

Indeed even a single-valued predictor succeeding on $\Omega(n^4)$ paths forces $\sum m^2=\Omega(n^5)$ by Cauchy over the $n^3$ prediction keys, and likewise for each bounded budget. Conversely if $\sum m^2\ge\eta n^5$, at least $(\eta/2)n^4$ paths have $m\ge(\eta/2)n$ and bounded lists capture these. The identity [even words (3)](even-relations.md) identifies this sum with $O^\top\le O$.

For the other direction take a table $E$ and make an order-$2n$ table $E'$ using the same letters $X$ and $n$ unused letters. The row and column parts are the disjoint unions $Y\sqcup Z$ and $Z\sqcup Y$ respectively. Insert the actual $YZ$ table and its transpose as the two diagonal blocks, keeping the letters unchanged. Any occupied rectangle uses just one block. Moreover four cells meeting both blocks use at least six row and column vertices, since each set of $k=1,2,3$ cells in a block uses at least $k+1$ such vertices. If all letters coincide the eight row and column vertices are distinct, and otherwise at least two letters must be added. Thus
$$
       N(E')=2N(E),\qquad O^\top(E')=2O^\top(E)+2O(E).              \tag{11}
$$
The second identity follows by adding the two rectangle multiplicity functions, one with transposed indices. The density of $E'$ is half that of $E$. Cross-block paths giving the new term $2O(E)$ start on missing grid positions. This last assertion follows directly since the two occurrences of the common letter in a first step lie in different blocks. Thus (9) does not give the proposed two-move strengthening. This reduction neither supplies a counterexample to BES nor presupposes one.

## 7. Rooting between the tracks

Here is a short configuration consequence at arbitrary positive density. It differs from [paired directions §10](paired-directions.md), where the root is itself an edge of the closed track. For any $U\subset H$ of fixed positive density under the hypotheses of §2 there are $\Omega(n^5)$ pairs
$$
 \begin{array}{llll}
  (x,t,r),&(b,t,s),&(x,c,d),&(b,y,d),\\
  (x',t',r),&(b',t',s),&(x',c,d'),&(b',y',d')
 \end{array}                                                     \tag{12}
$$
with $y\ne y'$ and **both** $(t,d),(t',d')\in U$. We can demand distinctness of the four $X$ vertices, five $Y$ vertices and four $Z$ vertices. Also the first real cell at $(t,d)$ can have a letter distinct from all four letters in (12).

Indeed keep only paths centred in $U$ with $m<\tau n$. By §2 these have mass at least $c(U)n^4$ with the coefficient uniform for any fixed lower density and independent of the fixed $\tau$. Pair at $r,s,c$. There are at least $c(U)^2 n^5$ pairs by Cauchy, and at most $\tau n^5$ with the fourth coordinate also equal. Choose $\tau$ sufficiently small. In the half regime the lower limit in $n^5$ units is at least $\rho^4/768^2$ for $\rho=|U|/n^2$, by (2) and then taking $\tau$ to zero.

To check distinctness use $t,d,x,b,x'$ as parameters. For fixed $t,d,x,b$ the quantities $t',b',d'$ are each injective functions of $x'$. For $b'$ use $t'$ and the fixed $s$. For fixed $t,d,x,x'$, varying $b$ varies $s,b',y'$ injectively. The first path by itself has $O(n^3)$ choices with any repeated coordinate in its own part, by matching uniqueness, and $t'=y'$ forces $d'=s$ or a repeated input of a matching. Thus repetitions in (12) with $y\ne y'$ cost $O(n^4)$, also by [even words §1](even-relations.md). The four comparisons to the owner of $t,d$ cost $O(n^4)$ by the same parameters.

Writing $r_e$ for the incidence vector of a triple, the alternating sum $+,-,-,+$ in the first line minus the corresponding sum in the second gives $\mathbf e_y-\mathbf e_{y'}$. The ninth cell at $(t,d)$ is outside this relation, joining an internal vertex of each track. For any $\epsilon>0$, all but $\epsilon n^2$ of the actual pairs in $U$ can serve as the first centre in at least $c_\epsilon n^3$ records. Otherwise apply (12) to the failing set as both marks. The constant may be chosen using only $\epsilon$. For such a root, prescribing any one additional vertex costs a factor $n$ by the injectivities just proved, including variation of $x$ for $r,c$ and of $b$ for $s,y$. Hence one can choose linearly many supports disjoint outside the root's vertices. The second mark specifies membership of a pair in $U$ only. The letter covering that pair need not be included in the support.

## 8. Finite checks

[Matched paths audit](code/check_codex_matched_paths.py) checks the three weighted extension caps in (3) and 1,020 power comparisons before using the asymptotic lower bound. [Variable-degree audit](code/check_codex_long_dispersion.py) tests (11) on 31 boards, with a strict difference between the two rectangle counts on 23. It checks 880 weighted power inequalities and 20,221 light endpoint bounds. These programs retain repetitions and do not test the asymptotic claims of removal or regularity.

## 9. Transition information of an arbitrary grid colouring

Here is a structural consequence at **every** fixed positive density under the single subcubic direction hypothesis of §5. It does not require the marks to come from a group. Use any colouring $\phi$ of the whole grid, with no bound on its palette. Take a uniform directed grid edge $(V,W)$, including loops. If the one-step conditional Shannon entropy is bounded,
$$
                     \mathsf H(\phi(W)\mid\phi(V))=O(1),
$$
then for every $U\subset H$ and every fixed $K$,
$$
   \#\{v\in U:\#\{w\in U:\phi(w)=\phi(v)\}\le Kn\}=o(n^2).          \tag{13}
$$
This is uniform in $U$. Equivalently, if for some fixed $K$ a positive fraction of the actual pairs belong to colour classes of size at most $Kn$ in the actual set, then the transition entropy must tend to infinity on those orders.

Write $B$ for the set on the left of (13). If $|B|\ge\rho n^2$, then $\pi(B)\ge c(\rho)>0$ for large orders by (10). Start the available-letter walk in $\pi$, without normalizing its total mass to one. For every fixed even $l$,
$$
   \langle 1_B,P^l1_B\rangle_\pi
     =\|P^{l/2}1_B\|_{2,\pi}^2\ge\pi(B)^2/\pi(1)\ge c(\rho)^2.      \tag{14}
$$
Stationarity gives the directed-edge law after normalization at each step. For every $\epsilon>0$ the conditional distribution of the next colour admits a list of size at most $\lceil\exp(C/\epsilon)\rceil$ from the current colour, with error at most $\epsilon$ in that edge law if $C$ bounds the entropy. Indeed retain conditional atoms of mass at least $\exp(-C/\epsilon)$ and use Markov on the information content. For zero entropy use the deterministic rule. A path of length $l$ with both endpoints in $B$ and none of these errors ends in at most $\lceil\exp(C/\epsilon)\rceil^l$ possible classes, each containing at most $Kn$ members of $B$. Here colours not meeting $B$ can be omitted from the final list. The total error in (14) is at most $l\epsilon$. Choose a large fixed even $l$ for (9), then $\epsilon<c(\rho)^2/(2l)$. Since $\pi(v)\le1/n^2$ on $B\subset H$, the captured probability with uniform start in $H$ is at least $c(\rho)^2/2$, contrary to (9).

In fact the entropy assumption can be replaced by tightness of the one-step lists. For every fixed $\epsilon>0$ one may have a different fixed bound on the number of proposed next colours, missing at most $\epsilon$ in upper limiting edge probability. Conversely, at a positive mass of small classes there is a fixed positive **one-step** error for every fixed budget, independent of that budget. This follows by the same choice of $l$ in (14). Thus the entropy obstruction does not arise merely from a vanishing mass of extremely unlikely transitions.

### 9.1. A local metric version

Give the grid values in any metric space, denoted again by $\phi(v)$. Permit a fixed number $k$ of maps on that space of Lipschitz constants at most $L$, with the space and maps allowed to change with the order. Suppose that outside $o(n^3)$ directed edges the value at the end is within $e_n$ of at least one of the proposed images of the value at the start. The choice of map may depend on the entire edge. For every $\rho>0$ there is an even $l=l(\rho,\delta)$ such that with
$$
                R_n=2 e_n(1+L+\cdots+L^{l-1})
$$
and for every $U\subset H$ and fixed $K$, the upper limiting fraction in $n^2$ units of $v\in U$ whose closed $R_n$ ball contains at most $Kn$ members of $U$ is at most $\rho$. In particular, if $e_n\to0$, at every fixed positive radius the exceptional fraction is zero.

To prove this choose $l$ from (9) as in (14). The exceptional directed edges cost $o(1)$ along this fixed walk in $\pi$. The $k^l$ compositions give balls of radius $R_n/2$ covering the endpoints of every good path. If such a ball meets the exceptional subset $B$ of $U$, one member of $B$ has its radius-$R_n$ ball covering the intersection, so the smaller ball contains at most $Kn$ members of $B$. Now use (14). The choice of $l$ is uniform over sequences at fixed $\rho,\delta$, since the regularity bound in §2 and threshold-independent lower limit in (10) are uniform at fixed densities.

For example, suppose all but $o(n^2)$ occupied pairs are assigned values separated by $\sigma_n$ within each fixed row, counting distinct positions even if their assigned values coincide. If $e_n=o(\sigma_n)$ the preceding finite-choice transport rule is impossible. Otherwise use the separated set as $U$ and choose $\rho<\delta$. Every ball of radius less than $\sigma_n/2$ has at most $n$ such members. This forces a positive cubic count in each direction whenever the separation and transport conditions hold along a sequence of positive-density tables, by applying the contradiction on a subsequence with a vanishing direction. Values are needed also on the missing pairs for this transfer.

### 9.2. A two-step test using actual positions only at half

At half density with $N=o(n^3)$ the same entropy obstruction (13) requires colours only on $H$. Use the actual two-step walks starting and ending in $H$, uniformly counted, for the conditional entropy of the final colour given the initial one. By (4) these walks have total mass $1/2+o(1)$ with the $4A$ step weights in full grid units, and restricting to $P$ costs $o(1)$ (here $P$ is the cleaned matrix of §3). On $H$, powers of $P^2$ preserve the full counting measure up to $o(1)$ total variation in $n^2$ units for each fixed number of steps. For a set $B\subset H$ of density at least $\rho$, the mass between its endpoints after $2j$ such blocks is $\|P^{2j}1_B\|_2^2\ge \rho^2-o(1)$ by symmetry and the row sums in mean. Iterating the lists for these blocks, with an arbitrarily small fixed error per block, contradicts (1) at large fixed $4j$. No first-return assumption on holes is needed in this half regime.
