# Three cells of a separated metric piece

[PROOF, provisional hand proof] The intermediate multiplicity test of [record translations](record-translations.md) has a version that uses only three cells. This removes the exceptional-pair graph, the completion and the quadratic bound from the implication *given* a metric piece. The new parameter is a cluster of left quotients. The upper scale is the order of the host.

## 1. Hypotheses and count

Let $E$ be partial Latin on $X,Y,Z$ of order $n$. At $i\in Y$ the matching is $P_i:X\to Z$ with inverse $T_i$. Write $G$ for the global $XZ$ shadow. Assume that the two counts
$$
 C_b=\#\{(i,x,p):G(p,P_i x)=G(x,P_i p)=b\},\qquad b=0,1,        \tag{1}
$$
including diagonal terms on the common domain, are $o(n^3)$. For instance it suffices to have density $1/2+o(1)$ and $o(n^3)$ four-edge sets spanning at most seven points, by [half cap §7](half-cap.md). Only one orientation of the angle errors is needed below.

Suppose $A\subseteq E$ has $\ge \delta n^2$ cells for a fixed $\delta>0$ and admits group coordinates with a bi-invariant metric, separation at least one within each axis, and
$$
               \operatorname{dist}(X_x Z_v,Y_i)\le\eta=1/256
                       \quad((x,i,v)\in A).
$$
A corner consists of the three cells
$$
                  (x,i,v),\quad (p,l,v),\quad (p,i,w)\in A .      \tag{2}
$$
They are determined by $(x,p,i)$ and also by $(p,i,v)$. The number of corners is $\Omega_\delta(n^3)$. Indeed take the tripartite graph of the three projections of $A$ on $p,i,v$. Its triangles include the $|A|$ edge-disjoint generating triangles, so graph removal gives the count. The three edges of each triangle recover (2). All but $o(n^3)$ corners have $G(x,w)=0$ by (1).

## 2. A bounded number of classes per row in the count

The following construction works on **any** family of $\ge\epsilon n^3$ corners. Retain the ones with $G(x,w)=0$. Discard row pairs $(x,p)$ used fewer than $\epsilon n/4$ times and put
$$
           d(x,p)=X_p X_x^{-1},\qquad d'(i,l)=Y_lY_i^{-1}.
$$
At a corner these differ by at most $2\eta$. The ordered label pairs attached to a row pair are distinct. Hence a maximal $1/16$-separated family among the remaining $d(x,p)$ has at most $4n/\epsilon$ elements. Its members have disjoint lists of label pairs since $4\eta<1/16$. Assign each remaining row pair to one centre at distance at most $1/16$, breaking ties once per pair. Denote the classes by $d$.

Inside one class the row pairs form a partial matching $x\mapsto p_d(x)$, since the quotient diameter is at most $1/8$. The label pairs also form a partial matching $i\mapsto l_d(i)$, since their quotient diameter is at most $1/8+4\eta$. Both assertions follow by separation, fixing first one coordinate and then the other. We use $j=x$ as colour and write $x_j=j$, $p_j=p_d(j)$, $l_i=l_d(i)$. At fixed $d$ the records are
$$
            (i,j,v,w),\qquad v=P_i x_j=P_{l_i}p_j,\quad
                                    w=P_i p_j.                    \tag{3}
$$
All pairs of positions except possibly $(v,w)$ determine the record, using the two row injections and the actual Latin rules. There are at most $n^2$ records per class.

## 3. Global accounting for the three tests

Let $A_d(i,k)$ mean that a record uses $(i,k)$ in this class. For each class use
$$
 \mathcal S_d=\sum_{(i,j,v,w)}\sum_k A_d(i,k) G(p_k,v)(1-G(x_k,w)).
$$
The diagonal $k=j$ always contributes. We have the finite estimate
$$
                       \sum_d\mathcal S_d\le n(C_0+C_1).           \tag{4}
$$
For an accepted pair put $v_k=P_i x_k=P_{l_i}p_k$. There are two possibilities.

* If $G(p_j,v_k)=1$, charge $(l_i,p_j,p_k)$ to $C_1$. Given also $i$, recover $v,v_k$ from $l_i$, then $x_j,x_k$ by $T_i$, then $w$. The pair $(x_j,p_j)$ determines the class.
* If $G(p_j,v_k)=0$, charge $(i,p_j,x_k)$ to $C_0$. Given also $l_i$, obtain $v_k=P_i x_k$, $p_k=T_{l_i}v_k$, $v=P_{l_i}p_j$, $x_j=T_i v$, and $w=P_i p_j$. Again the class is determined.

Thus no additional class factor is paid, including for errors occurring in many classes. This is the reason for assigning each row pair only once. The estimate persists on arbitrary thinnings within classes.

## 4. Consequences

Let $h_d(v,w)$ count records of any further thinning, using its own multiplicities. Uniformly on such thinnings,
$$
  \sum_{d,v,w:\ h_d(v,w)\le H_0} h_d(v,w)=o(n^3)
                  \quad(H_0\text{ fixed}),\qquad
  \sum_{d,v,w}h_d(v,w)^2=o(n^4).                                 \tag{5}
$$
For the first claim, retain only the low keys. On a positive list one could select a sequence of classes with $\Omega(n^2)$ records and $\mathcal S_d=o(n^3)$ by (4) and the class count. Apply [record projections (6)](record-projections.md) at $M=n$ to $L(i,v)=w$. Its hypotheses are exactly the keys, the three diagonal ones and the small sum in (4) for that class. The ordinary octahedron count is $o(H_0n^5)$. But $Z_w$ is within $2\eta$ of $Z_v D_i$ for $D_i=Y_{l_i}^{-1}Y_i$, giving $\Omega(n^5)$ by [record translations §2](record-translations.md). The two statements contradict each other.

For the second claim keep keys of multiplicity at least $\xi n$ for fixed $\xi>0$. There are at most $n/\xi$ of them per class. If this kept positive mass, select dense classes with small star sum as above. Make a tripartite graph on $i,j,(v,w)$ from their generating triangles. The keys give edge disjointness. A triangle with parts $i,k,(v,w)$ requires a generating record at $i,(v,w)$ and the three tests in (4) at $k$, hence there are $o(n^3)$ triangles. Graph removal contradicts a positive density of generators. Now let $\xi$ decrease.

On a dense sequence of small-star classes every restriction of multiplicity $\le H$ also satisfies the quotient growth bound [record translations (9)](record-translations.md) with $M=n$. In particular, boundedly many $1/16$-balls covering the conjugates $Y_i^{-1}d^{-1}Y_i$ on a positive sublist are impossible. Indeed $D_i$ is within $1/16+2\eta$ of this conjugate, so within each ball one $v$ gives at most one $w$ by separation. This would give only $O(n)$ keys in a dense class. The left translations $X_{p_j}^{-1} X_{x_j}$ give the corresponding assertion with $X_{x_j}$. Thus even without an exceptional-pair graph there is no such dense piece in abelian groups or in groups with uniformly bounded conjugacy class sizes.

[Scope] This argument uses both signs of (1). In particular, a low number of actual four-edge sets in a sparse host alone does not give the second charge. We do not conclude that a general half-density host contains a dense metric piece. The separate sufficient hypothesis of positive ordinary octahedron density is discussed in [neighbour octahedra §3](neighbour-octahedra.md).
