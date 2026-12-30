# A bound from the support of the repeated rectangles

[PROOF, provisional hand proof for independent audit] In the half regime with $N=o(n^3)$, write $P=n^{-4}\sum_{a,j,v}m(a,j,v)^2$ for the moment of triangle representations with all three outer pairs missing, as in [prism separation §4](prism-separation.md). Then
$$
                        \boxed{\quad P\le 1/64+o(1).\quad}          \tag{1}
$$
This strengthens (9) there and does not assume any centre probability vanishes. It is an upper bound on the moment, leaving the strict half-density problem open.

The key quantity is the *number of single rectangles* that have linearly many repetitions. We use both an upper bound from the diagonal obstruction and a lower bound from the two projections of a bipartite graph. In the lower bound a cut estimate applies inside the neighbourhood of each vertex of that graph.

## 1. Cutting inside a multiplicity range

An ordered rectangle with entries in $Z$ is given by $x,p,j,i$, with
$$
           P_j x=t,\quad P_j p=u,\quad P_i x=v,\quad P_i p=w .
$$
Let $q=q_{tu}(v,w)$ count all rectangles with these ordered entries, and use $B=G(p,v)H(i,t)$ for the two corner tests. Denote the collection of rectangles by $\mathcal R_Z$. For each fixed continuous $\psi$ on $[0,1]$,
$$
        n^{-4}\sum_{R\in\mathcal R_Z}(B-1/4)\psi(q/n)=o(1).      \tag{2}
$$
In fact the two bits are jointly uniform in this weighted mean, by applying the same proof to complemented tests.

For the monomial of degree $k$ use $k+1$ ordered copies with identical four entries. Count with denominator $n^{4+k}$. Fix all $k+1$ column pairs. The choices of top and bottom tuples of rows are independent selections from one list. The list consists of tuples yielding identical entries across copies in both columns. Its projection to each row coordinate is injective by the Latin property. The sum of the lengths of all these lists is at most $n^{3+k}$, since one may prescribe the row and both columns of the first copy and the first column of every further copy. Remove the $G$ test by cut between the first row coordinates of the two tuples, with the $H$ weight on the top tuple. Lists of length below $\eta n$ cost at most $\eta n^{4+k}$ and the rest cost $o(n^2)$ per list on at most $n^{2+k}/\eta$ lists. Now fix all row pairs and remove the $H$ test by the transposed argument. This proves (2) for every monomial, including the constant. Uniform polynomial approximation gives (2) since the total mass of single rectangles is bounded by one.

Put
$$
       h_Z(\delta)=n^{-4}\#\{R\in\mathcal R_Z:q(R)\ge\delta n\}
$$
and define $h_X,h_Y$ by permutation of the parts. For every fixed $0<\delta<1$ and each $U\in\{X,Y,Z\}$,
$$
                       h_U(\delta)\le 1/16-2P+o_\delta(1).        \tag{3}
$$
For $U=Z$ take $0\le\psi\le1$ equal to one above $\delta$, zero below $\delta/2$, and linear between. The total mass of $B=1$ is $1/64+o(1)$ by (2) and the rectangle count on $F$. It contains the injective image of the activated pairs of representations, of mass $P/2+o(1)$. By [prism separation (5)](prism-separation.md) those rectangles make a negligible contribution to the weighted count. Thus
$$
        h_Z(\delta)/4\le n^{-4}\sum_R B\psi(q/n)+o_\delta(1)
                            \le 1/64-P/2+o_\delta(1).
$$
The other two choices follow by permuting the axes, since the triangle moment is symmetric. No assertion about a discontinuous cutoff in (2) is needed.

## 2. Two support projections

Use three pair classes
$$
                  e=(x,p),\qquad d=(i,l),\qquad z=(t,u).
$$
Write $L_d=\{e:P_i x=P_l p\}$, $W_z=\{e:\exists j,\ P_j x=t,\ P_j p=u\}$ as in [prism overlap §1](../prism-overlap.md), requiring every map to be defined. At each fixed $e$ let
$$
                D_e=\{d:e\in L_d\},\qquad Z_e=\{z:e\in W_z\}.
$$
Each side has size at most $n$, with either coordinate injective. Between them put an edge if there is $a$ with $P_i a=t,P_l a=u$ and the resulting common outer triple $(a,j,P_i x)$ has the three missing pairs. These edges, summed over $e$, are in bijection with the ordered pairs of representations counted by $P n^4$. In particular **every edge satisfies $H(i,t)=1$**.

Let $a_d$ be the degree at $d$ and $b_z$ the degree at $z$, with dependence on $e$ suppressed. Define
$$
 \begin{split}
      J_z&=\{z'\in Z_e:|W_z\cap W_{z'}|\ge\delta n\},\\
      I_d&=\{d'\in D_e:|L_d\cap L_{d'}|\ge\delta n\}.
 \end{split}
$$
We have the exact identities
$$
           \sum_{e,z\in Z_e}|J_z|=n^4 h_Z(\delta),\qquad
           \sum_{e,d\in D_e}|I_d|=n^4 h_Y(\delta).               \tag{4}
$$
In the second sum each $e,d,d'$ gives the rectangle with rows $x,p$, columns $P_i x=P_l p$ and $P_{i'}x=P_{l'}p$, and entries $i,i';l,l'$. Its multiplicity is exactly $|L_d\cap L_{d'}|$. The first identity is the original orientation. Both identities allow repeated coordinates.

For an edge $dz$, count the neighbours of $d$ outside $J_z$ and the neighbours of $z$ outside $I_d$. The combined count over all edges and all $e$ is at most
$$
                              2\delta\, n^5.                  \tag{5}
$$
For the first sum, fix $z,z'$. The number of eligible $e$ is at most $q=|W_z\cap W_{z'}|$. The number of choices for $d$ is at most $r=|V_z\cap V_{z'}|$, where $V_z=\{(i,l):\exists a,\ P_i a=t,\ P_l a=u\}$. Each incidence matrix has degrees at most $n$ on both sides, so $\sum r\le n^4$. Hence $\sum_{q<\delta n}qr\le\delta n^5$. The other sum follows with $L_d$ in place of $W_z$ and $V$ transposed in the $d,z$ coordinates.

## 3. Paying for the incidence test

At fixed $e,z$, let $E_z$ be the number of ordered choices of $d\in N(z)$ and $z'\in N(d)\setminus J_z$. Then
$$
 \sum_{d\in N(z)} a_d
      \le E_z+\sum_{d\in N(z),\ z'\in J_z} H(i,t')
      \le E_z+\tfrac12 b_z |J_z|+\gamma_n n^2,                  \tag{6}
$$
where $\gamma_n=o(1)$ is the normalized cut discrepancy of $H$ from $1/2$. Indeed $d\mapsto i$ and $z'\mapsto t'$ are injective. Apply the same estimate with $d,z$ exchanged, retaining the incidence $H(i',t)$.

Fix $\tau>0$. Sum (6) divided by $b_z+\tau n$ and its counterpart divided by $a_d+\tau n$. On each edge the two left terms satisfy
$$
       \frac{a_d}{b_z+\tau n}+\frac{b_z}{a_d+\tau n}
          \ge 2-\frac{\tau n}{b_z+\tau n}-\frac{\tau n}{a_d+\tau n}
$$
by the arithmetic-geometric mean inequality. The losses total at most $2\tau n^4$, since summing one reciprocal over the edges at a vertex costs at most one and there are at most $n^3$ vertices of each type across the graphs. Using (4) and (5) gives
$$
           2P\le \frac{h_Z(\delta)+h_Y(\delta)}2
                      +2\tau+\frac{2\delta+2\gamma_n}{\tau}.      \tag{7}
$$
The same inequality holds for any two distinct entry parts. Apply (3), take the upper limit first at fixed $\delta,\tau$, then put $\tau=\sqrt\delta$ and let $\delta$ decrease. We obtain $4P\le1/16+o(1)$, proving (1).

## 4. A separate second-moment bound and checks

Keeping the missing incidence test in the Cauchy step of [prism overlap (3)](../prism-overlap.md) improves the lower bound on the ordinary repeated-rectangle moment. In its notation put $V_z=\{d:V_{dz}=1\}$. Then
$$
      P^2 n^8\le \#\{(d,e):e\in L_d\}
       \sum_{z,z'}\sum_{\substack{e\in W_z\cap W_{z'}\\
                                 d\in V_z\cap V_{z'}}}1_{e\in L_d}.
$$
Indeed square the number of eligible $z$ at each actual $d,e$, dropping the outer-hole conditions for the upper bound. The first factor is $(1/4+o(1))n^3$. For fixed $z,z'$ put $q=|W_z\cap W_{z'}|,r=|V_z\cap V_{z'}|$. The test on the right requires $F(x,i)=1$ where $x$ and $i$ are injective in the two lists. Replace it for an upper bound by $1/2$ with aggregate error $o(n^5)$: lists with $\min(q,r)<\eta n$ contribute at most $2\eta n^5$, and the others have $o(n^2)$ error on at most $n^3/\eta$ choices. As $\sum q^2=\sum r^2=\nu n^5$ by the two orientations, Cauchy yields
$$
                       8P^2\le \nu+o(1).                         \tag{8}
$$
This strengthens only the lower side of [prism separation (9)](prism-separation.md).

[DATA] [check_prism_support.py](check_prism_support.py) checked 222 systems with 9,125 pairs of representations. It tested both support projections, the omitted-path bound and reciprocal degree accounting at 787 thresholds, including 26,177 dropped paths. It regrouped 173,289 paths for (8) and checked the synchronized list expansion through the second power of $q$ with 2,327,638 two-test records at that power. The limiting cut estimates are separate arguments.

[UPDATE] [Angle separation](angle-separation.md) uses the common-neighbour sampling directly at an angle and gives a stronger numerical bound on $P$ than (1), with a new restriction on dense marks.

