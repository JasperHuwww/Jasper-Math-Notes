# A local entropy bound from the two large parts

[PROOF, provisional hand proof] This argument uses a partial Latin table with $a$ labels and two vertex parts of any sizes. Write $V$ for the union of the two parts. View a cell as an edge labelled by its third letter. The graph is simple, the labelling proper. Let
$$
 M_v(i)=1_{\{i\text{ is absent at }v\}},\qquad
 Q_v=\#\{(w,w'): w,w'\sim v,\ w\ne w',\
           M_{w'}(i)=M_w(j)=0\},
$$
where $i,j$ label $vw,vw'$ respectively. In this display the two neighbors vary independently subject to being distinct.

## 1. Statement

Let $D\subset V$ be nonempty, $s=|D|$, and $P$ its induced adjacency divided by $a$. Use ordered edges in all sums below. Put
$$
 \delta=\frac1s\sum_{v,w\in D}P_{vw},\quad
 u=\frac1{sa^2}\sum_{v\sim w\text{ in }D}\sum_i M_v(i)M_w(i),\quad
 q=\frac1{sa^2}\sum_{v\in D}Q_v .
$$
For each fixed $\delta_0>0$ there is $C=C(\delta_0)$ such that
$$
 \boxed{\quad\delta\ge\delta_0\quad\Longrightarrow\quad
      \log\frac1{1/a+u+q}\le C(1+\operatorname{tr}P^4).\quad}       \tag{1}
$$
In $q$ we may keep just the pairs with both neighbors in $D$. Absence in $M$ is always measured in the original table. There is no condition on the label-pivot count, no near-regularity assumption and no bound needed on the number of pairs where both crosses are absent.

The small objects to cover are the $a$ columns of $B=PM$. The neighborhoods of $v$ give the averages $B_v(i)$, with the original denominator $a$. Two uses of the same crossing inequality give a lower bound on the number of small balls needed to cover these columns up to a small mean-square error.

## 2. Two counts with the same labels

For any sublist of $b$ edges at $v$ with label set $I$ and opposite ends $w_i$ we have
$$
          b^2\le b+Q_v+2\sum_{i\in I}\sum_{j\in I} M_{w_i}(j).       \tag{2}
$$
Indeed, an unordered pair outside the both-present test needs at least one absence. One can charge only the corresponding restricted part of $Q_v$.

First take all induced edges at $v$ with $B_v(i)<\tau$ at their own label. The double sum in (2) is at most $a\sum_{j\in I}B_v(j)\le\tau a^2$. If $\ell$ is the total number of these directed edges divided by $sa$, Cauchy gives
$$
                    \ell^2\le 1/a+q+2\tau.                          \tag{3}
$$

Now partition the labels into $J$ nonempty classes $C$, and denote the column averages within classes by $\bar B$. Write
$$
        e^2=\frac1{sa}\sum_{v,i}|B_v(i)-\bar B_v(i)|^2.
$$
Reverse all the edges left by the first count. At $w$ take the edges $wv$ of each class $C$ whose label $i$ satisfies $B_v(i)\ge\tau$. Let $b_{wC}$ be their number. Apply (2) separately, enlarging the inner sum of absences to the full class. Divide by $a|C|$, sum over $C$, then average over $w$. The left side dominates $(\delta-\ell)^2$ by weighted Cauchy. The linear term costs at most $J/a$ since $b_{wC}\le |C|$. For the pair term let $Q_{wC}$ be its restricted ordered count. Then $Q_{wC}/|C|\le\sqrt{Q_{wC}}$ and $\sum_C Q_{wC}\le Q_w$. Cauchy over $w,C$ gives a total cost at most $\sqrt{Jq}$. This gives
$$
 (\delta-\ell)^2\le J/a+\sqrt{Jq}+2T,\qquad
 T=\mathbb E_{v,i}\mathbb E_{j\in C(i)}
           1_{\{B_v(i)\ge\tau\}} M_v(j),                             \tag{4}
$$
where $v,i$ are uniform independent in $D$ and the label set. Indeed, after reversing back, each pair $(v,i)$ is used at most once by properness.

The sampled $j$ is uniform too. If $B_v(j)\ge\tau/2$ then the contribution to $T$ is at most $2u/\tau$ since $\mathbb E B_v(j)M_v(j)=u$. Otherwise a contributing pair has squared difference at least $\tau^2/4$, while the mean squared difference is $2e^2$. Therefore
$$
                   T\le 2u/\tau+8e^2/\tau^2.                       \tag{5}
$$
This is where it matters that the same label partition serves all vertices. Both estimates use true edges only.

## 3. Covering the columns

Use the Euclidean norm divided by $\sqrt s$. All $M(\cdot,i)$ lie in the unit ball. The symmetric matrix $P$ is a contraction by the degree bound. Project its range to the eigenspaces of absolute eigenvalue at least $\epsilon$. The dimension is at most $\epsilon^{-4}\operatorname{tr}P^4$. On the ball the omitted image has norm at most $\epsilon$. An $\epsilon$-net on the projected ball of size at most
$$
                (1+2/\epsilon)^{\epsilon^{-4}\operatorname{tr}P^4}
$$
exists by taking a maximal separated set and comparing volumes of disjoint balls of radius $\epsilon/2$. Group columns by a nearest net point, deleting empty classes. The within-class means minimize squared error, so $e\le 2\epsilon$.

Take $\tau$ sufficiently small in terms of $\delta_0$ and $\epsilon$ sufficiently small in terms of both. If $1/a+q+u$ is small enough in terms of these constants, (3) gives $\ell\le\delta_0/4$ and (5) gives $2T\le\delta_0^2/8$. Thus (4) requires $J(1/a+q)\gg_{\delta_0}1$. The net bound proves (1), enlarging $C$ for the discarded range. In fact for $u$ below a constant depending only on $\delta_0$ one may omit $u$ on the left of (1).

## 4. Allowing a vanishing internal density

The following polynomial dependence will suffice:
$$
        \log\frac1{1/a+u+q}\ll \delta^{-13}(1+\operatorname{tr}P^4)
                          \qquad(\delta>0).                         \tag{6}
$$
Indeed set $\tau=\delta^2/128$ and $\epsilon=2^{-15}\delta^3$. If $1/a+q+u>2^{-16}\delta^4$, (6) is immediate. Otherwise (3) gives $\ell\le\delta/4$ and $2T\le4u/\tau+64\epsilon^2/\tau^2\le\delta^2/8$. Thus $J(1/a+q)\gg\delta^4$. Take logarithms of the covering estimate in §3 and use $\log(1+2/\epsilon)\ll 1/\delta$.

## 5. Residual energy for a fresh restriction

The proof of §4 gives a stronger fact, used in [iterated caps](thin-iteration.md). Put $t=\log(1/\kappa)$, where $1/a+q+u\le\kappa$. For all sufficiently large $t$, if $\log(2/\delta)\le\log t$, then for **every** orthogonal projection $\Pi$ in the label space of rank at most $t/(\log t)^2$,
$$
            \mathbb E_{v,i}|(PM(I-\Pi))_v(i)|^2
                         \ \ge\ 2^{-30}\delta^6 .                   \tag{7}
$$
Indeed, project the columns of $PM$ in the vertex space onto the column span of $PM\Pi$. Their squared mean residual is at most the left side of (7). Each original column has norm at most one with the normalization of §3. If (7) fails, the same net argument with radius $\epsilon=2^{-15}\delta^3$ gives $e\le 2\epsilon$ with $\log J\le (t/(\log t)^2)\log(1+2/\epsilon)=O(t/\log t)$. But $1/a+q+u\le e^{-t}\le 2^{-16}\delta^4$, so §4 gives $\log J\ge t-O(\log t)$, a contradiction. Both the ambient condition and the compressed-column estimate are uniform over all nonempty induced sets satisfying the budgets.
