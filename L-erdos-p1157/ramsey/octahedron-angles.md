# Ordinary and transposed rectangles see different angles

[PROOF, provisional hand proof for independent audit] Use the partial Latin square $E$ at half density with $N=o(n^3)$ as in [angle separation](angle-separation.md). In particular we use the three shadow cuts and the three angle flips of [half cap §7](../half-cap.md). For an angle its first load is the multiplicity $m$ of its unique completed triangle with three missing outer pairs, set to zero on failures as in angle separation §1. Call a triangle or angle high at cutoff $\epsilon$ if $m\ge\epsilon n$, for fixed $\epsilon>0$. We prove

* All twelve angles of an ordinary Latin octahedron have sublinear first load in the measure with denominator $n^5$.
* Any positive mass of high triangles gives many **transposed** rectangle pairs, with four high angles. Two high arcs in the same direction at a vertex of a pivot graph force a low angle between the two other vertices, except on negligible mass.
* For $P=n^{-4}\sum m^2$ we have $P\le325/41472+o(1)$ by §§6–7, strengthening the intermediate estimate in §4 and the bound $3/320$ of angle separation. This is a triangle moment bound only.
* With $N=O(n^2)$, strictly more than half of the label pairs have unsigned reversal counts bounded below by a common positive constant in the limit. See §8 for the quantifiers. The arbitrary-pair lower tail remains open.

## 1. Sampling a synchronized pair of columns

For $d=(j,i)$ let
$$
      U_d=\{(P_j x,P_i x):x\in A_j\cap A_i\},\qquad
      C(d,d')=|U_d\cap U_{d'}|.
$$
Each ordered symbol pair is in at most $n$ such lists by choosing its row, so $\sum_{d'}C(d,d')\le n^2$ and $C(d,d')\le n$. For $z=(t,v)\in U_d$ put
$$
      L(d,z)=\sum_{d':z\in U_{d'}} C(d,d').
$$
This is exactly the number of ordered pairs of rectangles with identical ordered entries and first top row $(t,v)$ at these columns $j,i$. The row $x$ is specified by $d,z$. We allow repetitions. We have
$$
      \sum_{d,z\in U_d} 1_{\{\text{angle at }x\text{ high}\}} L(d,z)
                               =o_\epsilon(n^5).                  \tag{1}
$$

Indeed sample a pair $d'$ at each $d$ with subprobabilities $C(d,d')/n^2$, doing nothing with the remaining probability. At fixed $j$ mark the cell $(x,i)$ if its angle is high with $H(i,t)=1$ and the sampled $U_{d'}$ contains $z$. Its marking probability on this domain is $L(d,z)/n^2$. The two orders have identical load after swapping both columns in both rectangles. Thus failure of (1) gives $\Omega(n^3)$ marks in expectation on a subsequence.

Use exactly the graph on $x,i,(a,j,v)$ of [angle separation §2](angle-separation.md). The marked cells at each $j$ are edge-disjoint triangles since $a=T_i t$ and the cells in a given root form a matching. The number of roots at $j$ is at most $n/\epsilon$ by summing their multiplicities. With probability bounded below the number of marked cells is $\Omega(n^3)$, and then $\Omega(n)$ choices of $j$ have $\Omega(n^2)$ cells each. Graph triangle removal therefore gives $\Omega(n^4)$ graph triangles in expectation summed over $j$.

Conversely every graph triangle $(p,i,(a,j,v))$ uses marks at $(x,i),(p,l),(p,i)$ for some $x,l$, with the first two in the indicated root. This is an activated pair
$$
    (a,i,t),(x,j,t),(x,i,v),\qquad
    (a,l,u),(p,j,u),(p,l,v),\qquad (p,i,w)
$$
and determines the rectangle with rows $x,p$, columns $j,i$ and entries $t,v;u,w$. The graph triangle is recovered from this rectangle. The first and third marks use the same sample at $d$. Their joint probability is at most
$$
 \frac1{n^2}\sum_{d':(t,v),(u,w)\in U_{d'}} C(d,d')
        \le \frac{q_{tu}(v,w)}{n},
$$
where $q$ counts all rectangles with these ordered entries. The sum of this bound over activated pairs is $o(n^4)$ by [prism separation (5)](prism-separation.md). This proves (1).

Swapping copies and rows gives all four row angles. Interchanging the row and column parts gives all four column angles. For clarity write the two arrays with rows $x,p$ and $x',p'$ at columns $j,i$ and $j',i'$ respectively. In the board with symbols as rows, labels as columns and original rows as entries, use rows $t,u$ at $j,j'$ and rows $v,w$ at $i,i'$. Both now have entries $x,x';p,p'$. This is an invertible reindexing of ordered records. It handles the four symbol angles too. Repetitions cost $O(n^4)$ if discarded. In particular with denominator $n^4$, among single rectangles of multiplicity at least $\delta n$ there are only $o_{\delta,\epsilon}(1)$ with any one of the four row or column angles high.

## 2. A contrasting supply of transposed copies

Take an arbitrary triangle list $\mathcal F$ with the three missing outer pairs. At each $c$ use a bipartite graph between middle cells $(r,s)$ with $P_s r=c$ and roots $(a,b,c)$. An edge is precisely an occurrence
$$
                  (a,s,t),(r,b,t),(r,s,c)\in E
$$
on the list, where $t=P_b r=P_s a$. The graph is simple. Write $M=n^{-4}\sum_\omega m_{\mathcal F}(\omega)^2$. Count ordered squares, allowing repetitions. Across $c$ there are at most $n^3$ ordered pairs of middle cells, and the sum of their codegrees is $M n^4$. Thus at least $M^2 n^5$ squares occur. This part is finite and does not use half density.

With the two middle cells $(r,s),(r',s')$ and roots $(a,b,c),(a',b',c)$ the entries are
$$
 \begin{array}{c|cc}
     & b & b'\\\hline
   r &t&t'\\
   r'&u&u'
 \end{array}
 \qquad
 \begin{array}{c|cc}
     &s&s'\\\hline
    a &t&u\\
    a'&t'&u'
 \end{array}.
$$
This is an injection into the transposed pairs of [transposed collisions §1](../transposed-collisions.md), since $c=P_s r$. If the list consists of high triangles, all four angles **between** the arrays at equal symbols are high. On the other hand, only $o_\epsilon(n^5)$ transposed pairs can have a high row or column angle **within** either array. In fact at most $\delta n^5$ transposed pairs have first array of ordinary multiplicity below $\delta n$, by fixing the second rectangle. On the rest use §1 and at most $n$ partners per rectangle. Exchange the copies and let $\delta$ decrease. The two kinds of angles must be distinguished even if all four inter-array angles have linear load.

## 3. Two arcs in the same direction at a pivot

Fix $\epsilon>0$ and use all high triangles for $\mathcal F$, so that at each $c$ the graph of §2 has at most $n/\epsilon$ root vertices. Consider ordered wedges with two roots sharing a middle cell. For fixed $\eta>0$ the number of wedges with fewer than $\eta n$ common middle cells at the two roots is at most $\eta n^4/\epsilon^2$ by counting ordered root pairs over $c$. All other wedges extend to at least $\eta n$ squares each. Hence for any fixed $\lambda>0$ only $o_{\epsilon,\lambda}(n^4)$ wedges have the angle between $(r,b,t)$ and $(r,b',t')$ at $r$ high at cutoff $\lambda$, by §2 and then sending $\eta$ to zero. The same holds for the two edges through $s$.

At any pivot $r$ consider the graph of actual edges at $r$, orienting each completed angle by the two roles $Y,Z$ of its edges in the triangle. More precisely an edge is in role $U$ when its vertex in part $U$ is outer. Draw an arc from the edge in role $Z$ to the one in role $Y$ if the triangle is high. The wedge just counted is exactly a pair of outgoing arcs from the edge $(r,s,c)$, as the two angles recover the two roots uniquely. Interchanging $Y,Z$ treats a pair of incoming arcs, and we may permute all parts. In particular the total number of transitive triples of high arcs is $o_\epsilon(n^4)$ over the pivots. A cyclic triple has no two arcs oriented out of the same vertex. This argument alone gives no bound on cyclic triples.

## 4. The moment

Use the scores $s_U=\min(1,4\alpha_U/n)$ and uniform edge average of [angle separation §§3,5](angle-separation.md), with $\alpha_U$ the number of retained high triangles in role $U$. Put $S=\sum_U s_U$ and $Q=\sum_U s_U^2$. For the directed graph there at a typical pivot, let $A$ be twice the high arc indicator, $T$ twice the eligible arc indicator, and $a_0,b_0$ the outgoing and incoming means of $A$ respectively. Its nonnegative test gives
$$
 0\le \mathbb E A(u,v)(T-A)(u,z)(T-A)(z,v)
   =\mathbb E a_0-\mathbb E a_0^2-\mathbb E b_0^2+
             \mathbb E A(u,v)A(u,z)A(z,v)+o(1).
$$
The last triple term vanishes after averaging by §3. The displayed equality uses the cut estimate on each explicit $T$, fixing the third index at each replacement. The pivot order is $n/2+o(n)$ except on negligible mass. Thus for each pair of roles
$$
       \mathbb E_E(s_U^2+s_V^2)\le\tfrac12\mathbb E_E(s_U+s_V)+o_\epsilon(1),
       \qquad \mathbb E_E Q\le\tfrac12\mathbb E_E S+o_\epsilon(1).
$$
Averaging [angle separation (4)](angle-separation.md) in the three roles now gives
$$
\begin{aligned}
 96P &\le \mathbb E_E(S-S^2/2+Q/2)+96\epsilon+o_\epsilon(1)\\
     &\le 25/32-\tfrac12\mathbb E_E(S-5/4)^2+96\epsilon+o_\epsilon(1).
\end{aligned}
$$
In particular $\boxed{P\le25/3072+o(1)}$ on letting $\epsilon$ decrease.

## 5. Consequence for prescribed pairs

Assume now $N=O(n^2)$ as in [pair Gram §1](pair-gram.md). For $j\ne i$ define $O_X(j,i)=n^{-3}\sum_{z\in U_{(j,i)}}L((j,i),z)$ and define $O_Z$ by interchanging $X,Z$. Set both diagonals to zero. Then
$$
       \mathbb E_{j,i}(2^{-37}\max(O_X,O_Z)-K_3(j,i))_+=o(1).      \tag{2}
$$
For $O_X$ take just the angles with $L\ge\delta n^2$. By (1) the sum of the **host** first loads on this list is $o_\delta(n^4)$, by splitting at $\epsilon n$ and letting $\epsilon$ decrease. Drop exceptional angles in $o(n^3)$ positions. Include each triangle just once. The two orders of the angle have the same $L$ and the unique orientation recovers the triangle. Thus $O_X\le l(j,i)/n+\delta$ up to vanishing mean positive excess in the notation of [pair Gram (3)](pair-gram.md). Use that bound and send $\delta$ to zero. Interchanging inputs preserves $K_3$. The two conclusions combine by summing positive parts.

If $D$ is a symmetric relation with $\mathbb E1_D K_3=o(1)$, only $o(n^5)$ ordinary octahedra can contain an angle with its two labels in $D$. This statement refers to pairs of labels on intersecting edges. A pair of opposite labels without an incident angle is outside this conclusion.

## 6. All three restrictions from a transitive triple

The rest of this note returns to $N=o(n^3)$. We sharpen §4 using a local version of the argument. Write $E_U$ for the actual edge in role $U$ on a high triangle, and $s_V(E_U)$ for its score in any role $V$. For $U\ne V$ we have all three inequalities
$$
 \begin{split}
       s_U(E_U)+s_V(E_V)&\le1,\\
       s_U(E_U)+s_U(E_V)&\le1,\\
       s_V(E_U)+s_V(E_V)&\le1
 \end{split}                                                       \tag{3}
$$
up to mean positive excess $o_\epsilon(1)$ in units of $n^3$ over high triangles.

At the remaining pivot use the directed graph in §4 with $u$ in role $U$ and $v$ in role $V$ on the arc $u\to v$. Let $0\le W\le A$ be arbitrary. Take one of the three ordered pairs of slots
$$
       (uz,zv),\qquad (uz,vz),\qquad (zu,zv).
$$
For each choice $(e,f)$, the nonnegative test
$\mathbb E W(u,v)(T-A)(e)(T-A)(f)$ is equal, up to vanishing error after averaging, to
$$
             \mathbb E_{u,v} W(u,v)(1-d(u)-d'(v)).
$$
The degrees $d,d'$ are the means of $A$ in the two slots over $z$. In each expansion the two-$A$ term is negligible by §3 since all three digraphs are transitive. In the other terms replace each explicit $T$ by one using cut at the fixed third vertex, valid for arbitrary $W$. Choose $W=A1_{\{d(u)+d'(v)>1\}}$. The change from the degrees to the corresponding scores costs $o_\epsilon(1)$ by degree concentration and the bounded incidence of each vertex, as in §4. This proves (3). The fourth ordered pair $(zu,vz)$ would ask for a cyclic triple and is unused.

We also use
$$
     q_\tau=4m_0(\tau)/n\le t_U(E_U),\qquad
     t_U(E)=1-\tfrac12\sum_{V\ne U}s_V(E),                         \tag{4}
$$
in the same positive-excess convention. Here $m_0$ counts retained high representations at the root of $\tau$. This is the localized cap [angle separation (10)](angle-separation.md), which precedes and does not use any equality assumption there. Explicitly at each actual edge take just the roots violating the cap using half the number of available partner edges. Apply the same cut at that edge to this sublist. The excluded partners have negligible total mass by angle separation §1. Degrees and truncations can then be replaced in mean. In particular $n^{-4}\sum m_0^2\ge P-\epsilon-o_\epsilon(1)$.

## 7. A weighted estimate using the other roles on both partner edges

We obtain
$$
                   \boxed{\quad P\le 325/41472+o(1).\quad}          \tag{5}
$$
This is approximately $0.007837$. The following continuous adjustment $\phi_U(E)$ is measured per high occurrence in role $U$. In its definition all scores refer to $E$. Set $y_V=(1/2-s_V)_+$.

* For $s_U\le1/2$ use
$$
      \phi_U=-\frac{y_U \sum_{V\ne U} y_V}{2\max(s_U,1/3)}.
$$
* For $s_U=1/2+x>1/2$ use
$$
      \phi_U=\frac{x\max(x,2t_U-1)+4x^3}{1/2+x}.
$$

### 7.1. Payment on a triangle

Under the exact constraints (3) and (4) we claim
$$
           3q_\tau\le\sum_U \big(t_U(E_U)-\phi_U(E_U)\big).         \tag{6}
$$
There can be at most one diagonal score $s_U(E_U)>1/2$ by (3). With none, (4) suffices. Otherwise write this score as $1/2+x$. On each other edge $E_V$ we have $y_V,y_U\ge x$ by (3), and
$$
       \sum_{W\ne V} y_W \ge 2t_V-1\ge 2q_\tau-1 .
$$
Thus the two negative adjustments pay at least
$$
    -\sum_{V\ne U}\phi_V(E_V)
       \ge\frac{x\max(x,2q_\tau-1)}{\max(1/2-x,1/3)}
       \ge\frac{x\max(x,2q_\tau-1)+4x^3}{1/2+x}.                 \tag{7}
$$
For the last inequality use $(1+4x)\max(1/2-x,1/3)\le1/2+x$ for $0\le x\le1/2$. Replacing $q_\tau$ by $t_U$ on the right increases it by at most $t_U-q_\tau$, since $2x/(1/2+x)\le1$. This proves (6).

In the actual application (6) holds in mean positive excess. All variables are in a fixed compact box, including $0\le q_\tau\le4$, and both formulas for $\phi$ give zero at the join. For every fixed positive violation of (6), some violation of (3) or (4) is bounded below by a positive constant by compactness. Apply the mean bounds and decrease the violation threshold.

### 7.2. Accounting at an actual edge

With $S=\sum s_U$, expansion about $1/2$ gives
$$
 \begin{aligned}
 \sum_U s_U t_U &= S-\sum_{U<V}s_Us_V
   =\tfrac34-\sum_{U<V}(s_U-1/2)(s_V-1/2).
 \end{aligned}
$$
The total contribution from the negative adjustments in $-\sum s_U\phi_U$ is at most $\sum_{U<V} y_U y_V$, cancelling at most the loss from two scores below $1/2$. With all scores on the same side of $1/2$ the resulting total is at most $3/4$. With one above, of excess $x$, we have $2t_U-1=\sum_{V\ne U}y_V$ at that index. Its positive adjustment multiplied by $s_U$ pays at least $x\sum_{V\ne U}y_V$, again giving at most $3/4$.

With two scores above by $x,w$ and the remaining one below by $y$ (possibly zero), the excess of $\sum s_U(t_U-\phi_U)$ over $3/4$ is at most
$$
 \begin{aligned}
      y(x+w)-xw-x\max(x,y-w)-w\max(w,y-x)-4(x^3+w^3)
       &\le xw-4(x^3+w^3)\\
       &\le xw-8(xw)^{3/2}\le 1/432.
 \end{aligned}
$$
The last maximum occurs at $\sqrt{xw}=1/12$. This proves the pointwise bound.

Sum (6) with denominator $n^3$. Its left side is $12n^{-4}\sum m_0^2$. The right side differs by $o_\epsilon(1)$ from $\mathbb E_E\sum_U s_U(t_U-\phi_U)/8$ since each edge occurs $\alpha_U$ times in that role, the adjustments are bounded and the score truncation costs vanishing mean. Therefore
$$
          96P\le3/4+1/432+96\epsilon+o_\epsilon(1).
$$
This gives (5) after decreasing $\epsilon$. Nothing in the weighted estimate forces $P$ to vanish.


## 8. Neighbour degrees on an arbitrary fixed pattern of label pairs

Assume a symmetric loopless graph $D$ of labels such that at **row** pivots the first load on its angles divided by $n$ stays away from zero in probability, with full denominator $n^3$. For example this holds at $N=O(n^2)$ if $\mathbb E 1_D K_3=o(1)$ by [pair Gram (3)](pair-gram.md), as explained in [triangle overlays §1](../triangle-overlays.md). For the underlying combinatorial result only $N=o(n^3)$ and the row hypothesis are needed. We have reviewed [triangle overlays §§1–4](../triangle-overlays.md). The complementary sign profiles and subdivided-star description there use both pivots. Below we give a different restriction from the row pivot alone.

Let $J$ be any simple graph on $[k]$ with fixed nonnegative weights $w_1,\ldots,w_k$. Write $\alpha_w(J)$ for the maximum weight of an independent set. Let $B\subseteq Y$ be arbitrary, possibly varying with $n$, fixed before choosing the $k$ labels. Put $D_i=\{j:ij\in D\}$. In units of $n^k$ over ordered copies $(i_1,\ldots,i_k)$ of $J$ in $D$ (extra edges allowed) we have
$$
     \boxed{\quad \sum_{a=1}^k w_a |B\cap D_{i_a}|/n
                    \le \alpha_w(J) |B|/n .\quad}                \tag{8}
$$
This and subsequent inequalities on copies allow a mean positive excess of $o(1)$. In particular with $d_i=|D_i|/n$,
$$
     d_i+d_j\le1\quad(ij\in D),\qquad
     d_i+d_j+d_l\le1\quad(ijl\text{ a triangle of }D).            \tag{9}
$$
The second bound uses cyclic triples as well. On any fixed odd cycle of length $2r+1$ the degree sum is at most $r$ in the same sense.

### 8.1. The test at one row

At row $x$ use $Y_x=\{i:F(x,i)=1\}$. On it put
$$
         T(i,j)=2H(j,P_i x),\qquad A(i,j)=T(i,j)1_D(i,j).
$$
All sums at this pivot use full denominators or ordinary counts. The cut of $T-1$ on $Y_x^2$ is $o(n^2)$ uniformly by the two injections. Also $T(i,j)+T(j,i)=2$ apart from $o(n^3)$ exceptions summed over $x$. The orientation is by role on each completed angle, up to reversing all arcs. By §3 there are $o(n^4)$ transitive triples of $A$ over all $x$. Indeed at a fixed load cutoff this holds for triples of high angles. Every remaining triple uses an angle below cutoff, leaving at most $n$ choices, and we can send the cutoff down.

Give copies of $J$ in $D[Y_x]$ arbitrary weights $0\le W\le1$ depending on $x$ and the whole tuple, independent of a fresh $z\in B\cap Y_x$. For each $I\subseteq[k]$ sum
$$
        W\prod_{a\in I} A(i_a,z)
                 \prod_{a\notin I}(T-A)(i_a,z)
$$
over these copies, $z$ and $x$. If $I$ contains an edge of $J$, its sum is $o(n^{k+2})$ by the transitive triple bound, since either orientation between its endpoints gives a transitive triple with common target $z$. A missing orientation costs an angle exception with the other $k-2$ indices and $z$ free. Repetitions cost $O(n^{k+1})$.

Therefore the sum weighted by $\sum_{a\in I} w_a$ over all $I$ is at most $\alpha_w(J)$ times the unweighted sum up to $o(n^{k+2})$. The unweighted expression uses $\prod_a T(i_a,z)$, and each marginal uses just $A(i_a,z)$ and all the other $T$ factors. In both expressions replace all explicit $T$ by one. For each such replacement freeze the other $k-1$ indices. The remaining factors separate between $i_a,z$ for the slot being replaced, since the tuple weight is independent of $z$. The total error is $o(n^{k+2})$.

Run the same test with all slots reversed, using common sources, with identical tuple weights. Add and divide by two. By the angle flip the resulting marginal at $a$ is $1_D(i_a,z)$ in the sum up to negligible error. Choosing $W$ to be the indicator of positive excess proves, on copies in $D[Y_x]$,
$$
          \sum_a w_a |B\cap D_{i_a}\cap Y_x|/n
                       \le \alpha_w(J)|B\cap Y_x|/n
$$
with mean positive excess $o(1)$ in units of $n^{k+1}$ including $x$.

### 8.2. Removing the pivot and a density consequence

For each label $i$, cut of $F$ at $B\cap D_i$ replaces $|B\cap D_i\cap Y_x|$ by $|B\cap D_i|/2$ with absolute error $o(n^2)$ summed over $x$, uniformly in $i$. Use also the test at $B$ alone. The total cost after filling the other slots is negligible. Each tuple has $2^{-k}n+o(n)$ common rows in mean absolute error over all tuples, by successively imposing the columns of $F$ using cut at the preceding intersection. The weight measuring positive excess now depends only on the tuple, so this gives (8).

Let $\beta=n^{-2}|D|$ for ordered pairs. Summing the first part of (9) gives
$$
                2\beta^2\le2\mathbb E_i d_i^2\le\beta+o(1).
$$
Thus $\beta\le1/2+o(1)$. If $\beta\to1/2$, the degrees converge to $1/2$ in mean square. The triangle bound of (9) then gives $o(n^3)$ triangles. For completeness choose a vertex of degree $(1/2+o(1))n$ on $o(n^2)$ triangles. Its neighbourhood $U$ contains $o(n^2)$ edges. Its degree sum is $(1/4+o(1))n^2$, so all but $o(n^2)$ crossing pairs are present and there are only $o(n^2)$ internal edges in the complementary class. In particular $D$ is within $o(n^2)$ pairs of a complete bipartite graph.

At $N\le Cn^2$ for a fixed $C$, [compact pairs §1](compact-pairs.md) excludes this last case under $\mathbb E1_D K_3=o(1)$. Consequently there are $\eta,c>0$ depending only on $C$ such that at half density
$$
         \liminf_n\Pr_{i,j}\{K_3(i,j)\ge c\}\ \ge\ 1/2+\eta.     \tag{10}
$$
Indeed otherwise choose a sequence with half errors tending to zero and at least $1/2-o(1)$ of the pairs below thresholds tending to zero, by a diagonal over orders and candidate constants. Remove the diagonal pairs. This is a graph contradicting the preceding result. The constants are not effective here. A positive-density bipartite graph with varying neighbourhoods and density bounded below $1/2$ has not been excluded.

### 8.3. The same majority on every dense subset and under bounded sampling weights

In (10) both labels may instead be sampled independently from **any common law** $\pi=\pi_n$ with $\max_i\pi(i)\le L/n$, for a fixed $L$. The constants may depend also on $L$. In particular this covers every label square of relative side length at least $1/L$.

Here are the changes. Integrate (8) on the sets $B_t=\{i:n\pi(i)\ge t\}$ for $0\le t\le L$. All the errors in (8) are uniform in $B$ by arbitrary choice along sequences, and the positive part is convex. Thus (9) holds for degrees $\pi(D_i)$ with the same mean positive-excess convention. Sampling the tuple by $\pi$ only increases the errors by a bounded factor. The Cauchy and triangle arguments give weighted density at most $1/2+o(1)$ and at equality weighted degrees $1/2+o(1)$ in mean square and negligible weighted triangle count. Choose a neighbourhood $U$ as before, now with $\pi(U)=1/2+o(1)$ and weighted internal edge mass $o(1)$. Again the crossing rectangle is full up to vanishing **weighted** error. Its weighted $K_3$ sum tends to zero since the original graph sum does, by domination from the uniform small-pair sum. Both sides contain positive linear sets of vertices of weight at least $1/(8n)$, since the total mass below that threshold is at most $1/8$. The unweighted $K_3$ sum on their product divided by $n^2$ therefore tends to zero, contradicting [compact pairs §1](compact-pairs.md).

Under either additional hypothesis of [pair centres §9](pair-centres.md) on $S=Y$, the same argument gives the weighted majority for $\min_\sigma K_\sigma$ along the given sequence, using its implication (18) on the symmetric sublevel graphs. Here the constants can depend on the sequence because a uniform modulus for the spectral assumptions has not been specified. The two labels must have the same sampling law in this majority argument.

## 9. Finite checks and scope

[DATA] [check_octahedron_angles.py](check_octahedron_angles.py) ran on 306 systems. It counted 95,922 marginal tests, 456,902 joint tests and 1,497,716 rotations. Across 74,619 wedges it checked 165,779 transposed squares including 26,544 with both pairs of vertices distinct. The finite pivot graphs had 10,041 transitive triples. Their limiting exclusion needs the removal and cut arguments.

For (6) on each of the $1/6,1/12,1/24$ score grids the script computed exact rational minima using two-dimensional prefix minima for the off-diagonal entries independently on each edge. Given the three diagonal scores and $q$ on the half-step grid, (3) bounds each off-diagonal score separately by one minus the other corresponding diagonal score. The cap (4) applies within each row. This checked 219,981 triangle minima and 18,165 single-edge triples. The single-edge maximum $325/432$ was attained on the last two grids. This is not a sharpness example for $P$. The slot expansions at 376,800 directed pattern tests with two through four vertices retained the finite transitive and cut residuals.

The results do not give a four-edge counting bound from a reversal, an arbitrary-pair lower tail, or a strict gap in edge density.


## 10. A forbidden pattern of two actual arrows

Here add the symbol-pivot hypothesis of [triangle overlays §1](../triangle-overlays.md) to §8. For each pair of rows $x,r$ take the partial permutation $i\mapsto k$ given by $P_i x=P_k r$. Then in units of $n^4$ over $x,r,i,j$ there are negligibly many pairs of arrows $i\mapsto k,j\mapsto l$ with
$$
                   ij,ik,il,jk,jl\in D .                           \tag{11}
$$
This uses no condition on $kl$.

Indeed with $t=P_i x$ and $u=P_j x$ we have $k,l\in D_i\cap D_j$. By [triangle overlays (5)](../triangle-overlays.md) $h(k,t)=-h(k,u)$ and $h(l,t)=-h(l,u)$ up to $o(n^4)$ errors. An error indexed by $x,i,j,k$ fixes $r=T_k t$, then $l$, with the other direction identical. But $H(k,t)=H(l,u)=1$ by the arrows, so both opposite cells are missing at the angle through $r$. There are $o(n^3)$ such angles and $x$ recovers $i,j$ from $t,u$. This proves (11). The one-cross result for a sampled matching does not directly force the two crossed tests in (11).

