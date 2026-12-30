# Correlated endpoints on the binary six-cell supports

[PROOF, provisional hand proof] Only $K_3=o(1)$ is required from the reversal side. The three corners, the real diagonal and the multiplicity throughout are on the $XY$ grid. The letters acting on that grid are symbols in $Z$. In particular the ambient hypotheses do not include simultaneous loss of longer odd words. Use [binary six §§1–4](binary-six.md) with the parts permuted accordingly.

## 1. Statement

Let $E$ have density bounded below and $\min(C_X,C_Y,C_Z)=o(n^3)$. Suppose $K_3(X,Z;Y)=o(1)$. Write $v=(a,b)$,
$$
  V_z(a,b)=(M_z^{-1}b,M_z a),\qquad
  f_p(a,b)=F(p,b)G(a,P_b p).
$$
Here $M_z:X\to Y$ is the partial matching, undefined moves are omitted, and the second formula is zero if $P_b p$ is undefined. For any positive-density subtable $U\subset E$, use a superscript $U$ on moves restricted to its own matching. Define $m_U(v,w)$ as the number of two-step paths from $v$ to $w$ in that table, with both moves restricted. Equivalently it counts ordered $(q,x,y)$ with $V_x^U q=v,V_y^U q=w$. It does not impose occupation of $v,w$. Write $m_E$ for the ambient value.

Work on a subsequence of convergence of each fixed squared singular value of $G/n$. Use the clipped head $H$ and bounded residual arrays $R_p$ of [swap colours (3)](swap-colours.md). Specifically, $h_p(a,b)=F(p,b)H(a,P_b p)$ and $R_p=f_p-h_p$. Write
$$
     C(v,w)=\langle R(v),R(w)\rangle_p,\qquad
     B(v,w)=\langle h(v),h(w)\rangle_p
$$
in uniform probability normalization on the test $p$. Define the rectangular matrix
$$
     Y_U(v,p)= n^{-3/2}1_{\{v\ {\rm occupied\ in}\ U\}} R_p(v),\qquad
     j_U(\kappa)=\max\left\{0\le j\le n:
                       \sum_{i\le j}s_i(Y_U)^2\le\kappa\right\},
$$
where $s_i$ denotes ordinary singular values.

For each fixed density floor on $U$ there are $c,\kappa>0$ such that at least $c n^4$ ordered paths $(q,x,y)$ have $v=V_x^U q,w=V_y^U q$ **both occupied in $U$**, the six cells form the distinct binary support of [binary six (6)](binary-six.md), and
$$
 \begin{split}
 C(v,w)&\ge c,\qquad
        \langle f(v),f(w)\rangle_p\ge B(v,w)+c,\\
 c\, (1+j_U(\kappa))&\le m_U(v,w)\le m_E(v,w)\le o(n).           \tag{1}
 \end{split}
$$
The last cutoff tends to zero relative to $n$ sufficiently slowly. Equivalently the same constants work with any fixed $\tau n$ in its place for all large orders depending on $\tau>0$. The input $f$ for the extra common probes in (1) is ambient. All six cells of the binary support are in $U$. In addition $j_U(\kappa)\to\infty$ uniformly. Thus the endpoints have many representations even inside the chosen subtable, and a linear number of common probes in a test exceeding its compact contribution.

## 2. Negative edges and an induced count

For $\ell=1,2$ and the measure on ordered $\ell$-step grid paths with mass $n^{-2-\ell}$ per path, the following equality holds in absolute mean at their endpoints $v,w$,
$$
             \langle f(v),f(w)\rangle_p=B(v,w)+C(v,w)+o_{L^1}(1).
                                                                    \tag{2}
$$
Fix the entire list of $\ell+1$ column coordinates. Each row path is determined by its initial row via partial injections. This follows since a step from $(a,b)$ to $(r,s)$ has $r=T_b P_s a$ if defined. The test $p$ is free. To sum the absolute values of the mixed products use the signs of those inner products as row multipliers. With the unclipped head the two normalized operator and nuclear bounds on the initial-row by test rectangle are $\sigma_{k+1}(G)$ and $\sqrt k$ respectively. By (3) of swap colours this suffices. Clipping costs $o(1)$ by Cauchy and endpoint domination. This procedure works also for any fixed path length.

At length one the nonnegative left side has integral $K_3=o(1)$. Thus
$$
                         C(v,w)=-B(v,w)+o_{L^1}(1)                 \tag{3}
$$
on the move measure. We need many edges with *strict* negativity through every dense subtable. For any $J\subset E$ of density at least $\xi>0$, there exist $\gamma,\nu>0$ depending on $\xi$ and the profile such that at least $\nu n^3$ ordered pairs
$$
             (a,s,z),\ (r,b,z)\in J
$$
have $v=(a,b)$ occupied in $J$ and $C(v,(r,s))\le-\gamma$.

Indeed in [swap colours §2](swap-colours.md) take $W$ the indicator of the $XY$ positions in $J$. Restrict the sum for $\langle W h,P h\rangle$ also to swaps **using two arms in $J$**. Its lower bound persists. For the initial diagonal count take graph removal on the three shadows of $J$, giving many $(s,a,b)$ with $(a,b)$ occupied in $J$ and both $(a,s,z),(r,b,z)$ real in $J$. The two true scores at $(a,P_b a),(r,z)$ still exceed the fixed cutoff on enough triples by (5) there. Require both good triples $(s,a,b),(s,p,b)$ in this restricted count. The two error bounds use injectivity over $b$ with arbitrary further restrictions. This proves a uniform positive lower bound for the integral of $B$ on these edges. Apply (3) and threshold.

In each symbol matching of $U$, direct an arc from row $a$ to row $r$ when $(a,M_z r)$ is occupied in $U$ and
$$
 C((a,M_z r),(r,M_z a))\le-\gamma .
$$
Delete loops at negligible cost. At a sufficiently small fixed $\gamma>0$, there are $\Omega(n^4)$ ordered transitive triples over the matchings. First take the constants for $J=U$. Choose independently one uniform source row at each symbol, using an empty neighbourhood for an absent row. Retain its outneighbours in that matching. Their expected combined size is at least $\nu n^2/2$. With probability bounded below the resulting subtable $J$ has density at least $\nu/4$. Apply the same result to $J$ with its own fixed constants. Those new arcs lie inside the outneighbourhoods. Their expected total number is $\Omega(n^3)$, and each triple pays a factor $1/n$ for the chosen source. Take the smaller threshold in the two applications. This proves the claimed transitive count without an assumption about fixed individual symbols.

## 3. A simultaneous Gram restriction through a real diagonal

In grid coordinates write $d=M_x t$. The preceding triples, using the three rows $M_x^{-1}v,t,u$ with $M_x^{-1}v$ the source and $u$ the sink, give $\Omega(n^4)$ tuples $(x,t,u,v)$ with the three positions
$$
           q_1=(t,v),\qquad q_2=(u,v),\qquad q_3=(u,d) .           \tag{4}
$$
At each position $q$, the image $V_x^U q$ is occupied in $U$ and
$$
                   \langle R(q),R(V_x^U q)\rangle_p\le-\gamma.      \tag{5}
$$
For example the three images in order are $(M_x^{-1}v,d)$, $(M_x^{-1}v,M_x u)$ and $(t,M_x u)$.

We claim there are $\Omega(n^5)$ tuples $(x,y,t,u,v)$ still satisfying these conditions for $x$, with the same three conditions for $y$ at the positions (4) using the **original** $d=M_x t$, and in addition
$$
          C(V_x^U q_i,V_y^U q_i)\ge\gamma^2/2
                                   \qquad (i=1,2,3).               \tag{6}
$$
The argument refines [binary six §2](binary-six.md). It uses the two-cutoff idea of the list Gram comparisons in [mixed to full](ramsey/mixed-to-full.md).

For each $q$ take the vectors $z_{q,x}=R(V_x^U q)$, zero if undefined. Use a first unit direction along $R(q)$ whenever nonzero. Resolve the perpendicular part in an eigenbasis of its covariance over the uniform letters $x$ at this $q$. Write $\lambda_i(q)$ for the decreasing eigenvalues of that perpendicular covariance. They sum to at most one. After further extraction each fixed $\mathbb E_q\lambda_i(q)$ converges, with summable limits. Use the same coordinates for all slots referring to $q$.

Retain the first direction and the first $k_0$ perpendicular eigenvectors. Compare these coordinates by a finite partition of the unit ball with diameter at most $\gamma^2/8$. Use a second fixed cutoff $k_1>k_0$ for the perpendicular coordinates. Delete from the starting tuples all those where at any one of the three slots the intermediate band $(k_0,k_1]$ has squared norm above $\gamma^2/8$. The loss in $n^4$ units is at most
$$
                \frac{24}{\gamma^2}\sum_{k_0<i\le k_1}
                                           \mathbb E_q\lambda_i(q).
$$
Indeed at each slot the pair $(q,x)$ has load at most $n$. Choose $k_0$ large enough that for every later **fixed** $k_1$ this leaves at least half the initial lower bound for large enough $n$. Pigeonhole one of the finitely many triples of leading bins with positive surviving density. Its lower bound is independent of $k_1$.

At fixed $u,v$ make triangles on $(x,t,d)$ from the selected tuples. They are edge-disjoint by $d=M_x t$ and Latin uniqueness. Graph triangle removal on the three projections, as in binary six, gives $\Omega(n^5)$ tuples with $(y,t),(y,d),(t,d)$ in the projections. The last face recovers the original $x$. The first two faces retain (5), occupation, the bin and the intermediate tests at all three positions for $y$. In fact $q_1,q_2$ use just the first face and $q_2,q_3$ just the second. The uniform lower bound still does not depend on $k_1$.

At each slot the two leading vectors are within $\gamma^2/8$ and have norms at least $\gamma$ by (5). Their inner product is at least $7\gamma^2/8$. The intermediate loss is at most $\gamma^2/8$. For independent uniform letters at a given $q$ the mean squared scalar product of the tails is
$$
                \sum_{i>k_1}\lambda_i(q)^2\le 1/(k_1+1).
$$
The tuples at each slot have load at most $n$ on $(q,x,y)$, even at $q_3$ where $x,d$ recover $t$. Hence the loss where any tail inner product exceeds $\gamma^2/4$ in magnitude is at most $48/(\gamma^4(k_1+1))$ in $n^5$ units. Choose $k_1$ after the removal lower bound. This proves (6). The extraction is harmless since a subsequence with the count tending to zero would have the same contradiction.

## 4. Paying both multiplicity bounds on the same paths

In (6) use [matched paths (2)](matched-paths.md) on the **ambient** table, with the grid axes $X,Y$ and letters $Z$. For every fixed $\tau>0$ the mass with all three ambient multiplicities at least $\tau n$ is negligible. The three positions go round the real diagonal $d=M_x t$. Thus at least a fixed positive mass, independent of $\tau$, gives a slot with $m_E<\tau n$. At any specified slot $(q,x,y)$ recovers all but at most one free index. This yields at least $\zeta n^4$ different two-step paths obeying the upper bound and $C(v,w)\ge\gamma^2/2$. Apply (2) to these paths to retain the same surplus over $B$ up to a factor of two, losing $o(n^4)$ paths. These bounds are uniform over $U$ since the error estimate in (2) uses the entire graph and the transitive count was hereditary.

For the other direction the ordinary matrix of $C$ restricted to the occupied rows of $Y_U$, with zeros outside, equals $n^2 Y_U Y_U^\top$. Split this positive semidefinite matrix into $C_0+C_1$ at $j=j_U(\kappa)$. Then
$$
      \mathbb E_v C_0(v,v)\le\kappa,\qquad
      \mathbb E_{v,w} C_1(v,w)^2
                  =\sum_{i>j}s_i(Y_U)^4\le1/(j+1) .                \tag{7}
$$
In the last bound use the squared Hilbert-Schmidt norm of $Y_U$ at most one. Under the two-step path law in $U$, $|C_0(v,w)|$ costs at most $\kappa$ in the full denominator, by the diagonal inequality for a positive semidefinite matrix and endpoint domination. The path mass where $m_U\le a(j+1)$ and $|C_1|\ge\gamma^2/4$ is at most $16a/\gamma^4$. Indeed each ordered pair carries $m_U$ paths, and its uniform probability is $n^{-4}$. The mass with $|C_0|\ge\gamma^2/4$ is at most $4\kappa/\gamma^2$. Choose $\kappa$ and then $a$ sufficiently small relative to $\gamma,\zeta$. This retains a fixed positive mass.

The lift estimate [signed six (7)](signed-six-spectrum.md) and (3) of swap colours imply $\|Y_U\|_{\rm op}\le\sigma_{k+1}(G)+o(1)=o(1)$. Thus $j_U(\kappa)$ diverges. We can make $\tau$ tend to zero sufficiently slowly in the preceding upper bound. Any relation consisting of $O(n^3)$ ordered endpoint pairs now costs $o(n^4)$ paths, in particular the pairs with the same letter at the two occupied endpoints. The other degeneracies in binary six §4 cost $O(n^3)$ paths. This proves (1).

## 5. Consequences and limits

* The binary witnesses persist after imposing the two opposite multiplicity bounds and a positive common-probe surplus simultaneously. The surplus only uses the two endpoints. It implies a linear number of common probes, since $B\ge0$. At each such probe there are two activated moves from the endpoints to the same row. This gives an even return path. Its parity supplies no odd reversal.
* The scale $j_U(\kappa)$ is $o(n)$ for every dense $U$. More precisely one can use the least $j$ capturing a sufficiently small fixed amount of the escaping shadow energy in the following sense. If $\sum_{k<i\le k+j}\sigma_i(G)^2\le\kappa/4$, then $j\le j_U(\kappa)$ eventually for $j\le n$, by the same lift inequality and the $o(1)$ clipping cost in Hilbert-Schmidt norm. Thus in particular the first rank where the displayed sum exceeds $\kappa/4$ is $o(n)$. To get a threshold beyond **every fixed offset** it is important to keep the $k=k_n$ in (3).
* Given any fixed number of fixed-density floors, the result holds with common constants by taking the smallest floor. All but an arbitrarily small fixed fraction of real cells in $U$ have a positive lower bound times $n^2$ on the number of records through them at a given one of the six roles, if the rank threshold is set using the common **ambient** shadow sum in the preceding bullet and constants are allowed to depend on the exception. Otherwise restrict to the failing cells as a subtable and use the theorem there with the same ambient $H$. Its internal multiplicities are bounded above by those in $U$. Divide by the number of cells to contradict failure. No individual guarantee for a prescribed cell follows.

The upper bound uses the subcubic box direction only through matched paths. The endpoint lower bound does not require the stronger ordinary-octahedron scarcity assumption. The proof does not give a four-edge set or contradict the possibility that the escaping threshold diverges sublinearly.

[DATA] [Checks](code/check_codex_correlated_six.py) cover 27,622 path identities with mixed defects kept, 595 transitive triples, 599 lifts through the three projections and 320 numerical spectral tail bounds. In checking the orientation the row $M_x^{-1}v$ is the source. Auxiliary signed tests as well as actual residuals are included. The finite computations do not supply a removal bound.
