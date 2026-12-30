# Concentrated moves in a host with a grid-sparse mark

[PROOF, provisional hand proof] The mark is imposed at just one actual cell. The remaining moves, the predictions and all degrees of concentration use the ambient partial Latin table. The inputs are [three brackets](three-brackets.md), [matched paths §2](matched-paths.md), [light moves §§1–3](light-moves.md) and the elementary switching argument of [universal switching §3](universal-switching.md). The last two sections below give the marked changes to those arguments.

## 1. Two predictions force grids in a single marked role

Use the notation of [paired directions §§2,8](paired-directions.md). Suppose the five cells
$$
          (x,y,z),\quad (b,y,d),\quad (x,c,d),\quad
                      (x,t,r),\quad (b,t,s)
$$
are actual in a partial Latin table $T$ of order $m$. Let
$$
                y=H(r,s,c),\qquad z=J(r,s,d)                    \tag{1}
$$
on $\Omega(m^4)$ such records. Bounded-size lists suffice by fixing their slots. If any **one** of the first three cells is required in a mark $E$, then $E$ has $\Omega(m^4)$ grids. A positive fixed fraction of the records with the mark suffices.

Fix $r$ retaining $\Omega(m^3)$ records. The seven variables support the six relations
$$
    (x,y,z),\ (b,y,d),\ (x,c,d),\
                 (s,b,x),\ (s,c,y),\ (s,d,z).                    \tag{2}
$$
Here $x$ is determined by $s,b$ via the two cells at $t$ and the fixed $r$. Each pair of the triple $(s,b,x)$ determines the third, by the Latin property. At a fixed $s$ any one of $b,x,c,y,d,z$ has at most $m$ records per value. Indeed $x$ determines $b$, and either one together with any of $c,y,d,z$ recovers the triangle. Thus we can trim $s,c$ and $s,d$ of load below $\rho m$ to make the two maps in (1) bounded-to-one at fixed $s$, with bounded loss for small fixed $\rho$.

The other inverse directions need care. For fixed $c,y$ the letter $x$ recovers $z,d$ and then $b$ and $s$, so there are at most $m$ records. For fixed $d,z$, use $x$ to recover $y,c$ and then $b,s$, with the same bound. Thus the same trimming makes the last two triples in (2) bounded in **every** pair codegree. The four degree-three variables of (2) are $s,x,y,d$, with the three opposite pairings using $b,c,z$ as their values. This is exactly the six-line diagram of [three brackets §4](three-brackets.md). The actual role in the mark gives the conclusion. There is no need to test whether $(b,c,z)$ is actual.

## 2. A marked endpoint on an odd path

Let $E\subseteq T$ have $o(m^4)$ grids. Work on any chosen projection. Use the indices $i=(x,b)$, domains and graphs $W_i$ of [matched paths §1](matched-paths.md), built using the **whole** table $T$ at a fixed positive multiplicity threshold. In [matched paths (2)](matched-paths.md), restrict the actual diagonal $e=P_b u$ to cells $(b,u,e)$ in $E$. The conclusion there still holds, including the version for every fixed odd length $\ell\ge3$. The version on diagonal $P_x u$ follows on reversing the letters.

Indeed, the reconstruction at length three has $y=u$, $d=e$, so the mark at $(b,u,e)$ is at the second cell of (2) above. The first path edge predicts $u$ from $r,s,c_1$ with $c_1=P_x^{-1}e$. The rest predict $z$ from $r,s,e$ by freezing one coordinate per internal pair as in matched paths §2. Explicitly one moves along the alternating path of pairs from $(r,s)$ to $(z,e)$, with the first components of all internal pairs fixed. Three known coordinates at an edge leave only boundedly many choices for the last, including at the final edge with $e$ given. There are $\ell-2$ such fixed parameters, and the five cells and these parameters recover the entire walk for fixed indices. Thus a positive count in $m^{\ell+2}$ units gives a positive count in $m^4$ units at one choice of parameters. This contradicts §1. The proof uses the mark on the diagonal, without any requirement on the internal path.

## 3. Odd walks through the mark

Let $S$ be the symmetric switch on all $m^2$ positions from [cyclic load §4](cyclic-load.md). At label $b$ make a simple graph $G_b$ on the actual cells of its matching. Two different cells are adjacent when the switch between their crosses $q,v$ has
$$
                        m S^3(q,v)\ge\beta .                     \tag{3}
$$
For each fixed $\beta>0$ and fixed odd $\ell\ge3$, the total number over all $b$ of ordered closed walks of length $\ell$ **starting at a marked cell** in $G_b$ is $o(m^{\ell+1})$.

Here are details of the transfer from [light moves §2](light-moves.md). A closed walk gives an alternating path of row and column vertices from a row $u$ to its column $e=P_b u$ at the first cell. That cell is marked. Each of the $\ell$ consecutive positions $q_j$ has unit-ball vectors
$$
        L_{q_j,b}=\sqrt m\, S(V_b q_j,\cdot),\qquad
        U_{q_j}=\sqrt m\, S^2(q_j,\cdot),
$$
with scalar product at least $\beta$. Here $V_b$ is the switch with letter $b$. We explain the simultaneous replacement of the letter to specify which restrictions are inherited. At each position take the direction of $U$ first and diagonalize the covariance of the perpendicular parts of $L$ over the letters, using zero off (3). For a hypothetical positive count pass to limits of the averages over positions of each ordered perpendicular eigenvalue. The sum of limits is at most one. Choose a large fixed cutoff $k_0$ so that for any later fixed $k_1$ the mean energy on $(k_0,k_1]$ is sufficiently small. A position and its letter fix two consecutive arm vertices and have at most $m^{\ell-2}$ preimages. Thus discarding any intermediate squared norm above $\beta^2/8$ still retains a fixed positive fraction, uniformly in the choice of later fixed cutoff for large enough $m$. Bin the leading coordinates, including the common direction, to diameter $\beta^2/8$ and retain a common tuple of bins. The retained fraction is bounded below independently of $k_1$.

Fix the $\ell-1$ internal row and column vertices. The retained walks give edge-disjoint triangles $(b,u,e)$, by the Latin property and recovery of all arms from the path and $b$. For a positive fraction of the internal choices the count is $\Omega(m^2)$. Graph triangle removal gives $\Omega(m^{\ell+2})$ records of a new triangle $(x,u,e)$ on the three projections in total. The edge $(u,e)$ recovers the original **marked** cell at $b$. The other two edges supply the first and internal position tests and the last position test at $x$, respectively. Each test is in the same bin at exactly the same position as for $b$.

The mean square of the inner product of tails beyond $k_1$ for independent letters at a position is at most $1/(k_1+1)$ by the covariance trace bound. For fixed position and both letters at most $m^{\ell-2}$ of these new records are possible. Therefore choose $k_1$ large enough to keep positive mass with absolute tail terms at most $\beta^2/4$ at every step. The leading inner products are at least $7\beta^2/8$ and the middle costs at most $\beta^2/8$. Thus $m S^2(V_x q_j,V_b q_j)\ge\beta^2/2$ throughout. This is the multiplicity threshold in §2, because both coordinates of the two ends of the step are obtained from the two letters on the common vertex pair. The resulting paths give the forbidden count there. The diagonal is at $b$, the letter recovered by the face $(u,e)$, even if the reconstruction first names $x$.

## 4. A cut on the part accessible from marks

Choose $\beta=\beta_m\downarrow0$ slowly so that §3 holds at every fixed odd length. One can split the matching of each $b$ into three classes $+,-,R$, with **all marks outside $R$**, so that apart from $o(m^3)$ ordered edges in total, every edge of $G_b$ joins $+$ to $-$ or has both endpoints in $R$.

Here is a proof. Work first with a single sequence of graphs on at most $m$ vertices, with $o(m^\ell)$ marked-root counts for every fixed odd $\ell$. Starting with the marked set $A_0$, fix $\theta>0$ and repeatedly adjoin vertices with at least $\theta m$ neighbours in the preceding set, forming $A_j$. At each fixed stage, rooted odd counts on $A_j$ still vanish in the same units. If a positive fraction of walks start at vertices having that many neighbours in $A_{j-1}$, fix the other $\ell-1$ vertices. Average the old choices of first vertex and a neighbour in $A_{j-1}$. Squaring their count at each such neighbour and summing gives $\Omega(m^{\ell+2})$ walks of length $\ell+2$ rooted in $A_{j-1}$, by using two choices of first vertex at the ends of the fixed path. This is impossible by induction.

For some $j<\lceil2/\theta\rceil$ the next layer has size at most $\theta m$. The edge boundary of $A_j$ costs at most $2\theta m^2$ unordered edges. On $A_j$ apply [universal switching §3](universal-switching.md) with all edge signs negative to obtain a bipartition with $o(m^2)$ internal edges. Put its complement in $R$. Send $\theta$ to zero. This single-graph conclusion gives the claimed total loss by minimizing the error on each matching. Otherwise one could select a sequence of matchings with positive normalized loss but all the required vanishing rooted counts by §3 and slow diagonal selection.

In particular for $E=T$ the residual class is empty. With $E$ arbitrary, $|R|$ is at most the unmarked degree of its label. This conclusion requires only grid scarcity **inside $E$**, including the case of a dense mark in an ambient table rich in grids.
