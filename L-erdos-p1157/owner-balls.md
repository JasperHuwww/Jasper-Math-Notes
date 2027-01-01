# Dense local tables at radii chosen separately at each vertex

[PROOF, provisional hand proof] The application is [three owners](owner-words.md). This is a finite packing argument. The key is to pay the number of local tables with disjoint balls on **only one** of their axes. The other two parts can have smaller preferred radii, even at the same entry.

## 1. Hypotheses and conclusion

Take three sets of size at most $n$, with a nonnegative extended pseudometric on each. Let $S$ be a partial Latin table on subsets of these parts. Assume that for every two entries of $S$ the three same-part distances satisfy
$$
                d_Z(z,z')\le 2+d_X(x,x')+d_Y(y,y')                 \tag{1}
$$
and its rotations. For some $r_0\ge 2$ and $m\ge1$ assume each part of $S$ has packing number at most $m$ at separation **strictly greater than** $r_0/2$. Distances and balls can be taken on the parts of $S$ even if measured using ambient data.

Fix $P\ge1$ and $0<\eta<1$. Put $h=\eta n/(12m)$. We can partition all but at most $\eta n^2$ entries of $S$ into pieces indexed by $j$, with possibly intersecting vertex sets. With each piece associate numbers $r_j\ge r_0$, $h_j=h(r_j/r_0)^P\le n$. Then
$$
 \begin{split}
       &|S_j|\ge c_\eta h_j^2,\qquad
       \text{each side has size at most }16^P h_j,\\
       &\text{each side has diameter at most }24 r_j,\qquad
         \sum_j h_j^2\le C_\eta n^2 .                               \tag{2}
 \end{split}
$$
All constants here are independent of $m,n$. No product measure on the entries and no density at individual starting vertices is assumed.

## 2. Last large balls

The points with $|B_{r_0}(v)|<h$ number at most $mh$ per part. Choose a maximal $r_0/2$-separated list among these points and cover them by the corresponding small balls. Drop all entries touching such a point at cost at most $3mhn=\eta n^2/4$. Continue to use the original balls.

For every other point choose the **last** scale $r(v)=2^k r_0$, $k\ge0$, such that
$$
                    |B_{r(v)}(v)|\ge h(r(v)/r_0)^P .
$$
This exists and is finite. For any dyadic scale $R\ge r(v)$, $H=h(R/r_0)^P$, and positive integer $l$,
$$
                       |B_{2^l R}(v)|<2^{lP} H .                  \tag{3}
$$
On each axis select a family of disjoint chosen balls, going in nonincreasing order of radius and taking a ball if it is disjoint from the previous choices. Each point can be assigned to a selected center $s$ with $R=r(s)\ge r(v)$ and $d(s,v)\le2R$, by intersection of the chosen balls. Over all centers on the three axes,
$$
                             \sum_s H_s\le 3n .                    \tag{4}
$$
Assign each remaining entry to one vertex with the largest of its three radii, ties broken arbitrarily, and then to that vertex's selected center. In a group assigned to $s\in X$, every $X$ point is in $B_{2R}(s)$ and all $Y,Z$ points have chosen radii at most $R$. Rotate the argument for the other groups.

## 3. Covering the opposite graph

Within one such group put $H=H_s$. Use the $YZ$ projection of its entries, a simple graph. For a common $Z$ neighbor the two $Y$ points are at distance at most $4R+2$ by (1). The same holds for two $Z$ points with a common $Y$ neighbor.

Drop entries at $Y$ vertices of degree below $\tau H$ in this graph, with $\tau=\eta/12$. The cost summed over groups is at most $\tau n\sum_s H_s\le\eta n^2/4$. Choose a maximal family of remaining $Y$ vertices with disjoint neighborhoods in $Z$. There are at most $n/(\tau H)$. Assign every remaining $Y$ vertex to a selected one whose neighborhood meets its own, and put all its entries there. In one resulting piece the $Y$ vertices lie within $4R+2$ of the selected vertex. All $Z$ vertices lie within $8R+4$ of any one neighbor of that selected vertex, via a shared neighbor. By (3) and $R\ge2$ all three sides have size at most $16^P H$, and the claimed diameter bound follows.

Over all pieces so far,
$$
          \sum_j h_j^2\le \sum_s H_s^2\frac{n}{\tau H_s}
                       \le 3n^2/\tau .
$$
Discard pieces of size below $(\eta\tau/6)h_j^2$ at cost at most $\eta n^2/2$. This proves (2). In particular $r_j\le r_0(12m/\eta)^{1/P}$, and for $P\ge1$ every piece has $r_j/h_j\le r_0/h$.

## 4. A useful loading convention

Suppose $h$ tends to infinity and $r_0$ is fixed. Each retained piece is a partial Latin table of fixed positive density after padding to side $\lceil16^P h_j\rceil$. Its tripartite pair graph contains $|S_j|$ edge-disjoint triangles. By the usual triangle removal lemma as in [marked octahedra §1](marked-octahedra.md) there are $\gg_{\eta,P} h_j^3$ triangles on its pair sets. Subtract the at most $O_P(h_j^2)$ actual ones. Each remaining triangle is the meeting triple of a loose triangle of three actual entries of the piece, and is missing even in any ambient partial Latin extension by pair uniqueness.

No meeting triple can occur in two pieces because its pair owners are unique and the pieces are disjoint as sets of entries. One specified entry can be an owner at at most $O_P(h_j)$ of these targets, by the remaining coordinate. Consequently the targets have mass $\gg_{\eta,P}|S_j|$ in a piece if each receives weight $1/h_j$, and each entry sees bounded total mass. A fixed vertex sees $O_P(n)$ across all pieces, by charging to one of the entries containing it. These estimates continue to hold if a vanishing fraction of assignments is lost separately in every piece.

The removal conclusion is the only external mathematical input in this note. In particular (2) uses no classification of word metrics or finite groups.
