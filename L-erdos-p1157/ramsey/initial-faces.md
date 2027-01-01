# Exact average for a layer on two initial blocks

[PROOF, provisional, priority independent challenge] Use $s=r-t+1$ and the angle graph of [old points](old-points.md). Start with an angle $H,G$. The initial layer consists of arbitrary new blocks whose $t$ old points lie in $H\cup G$ and meet at least one of $H,G$ in exactly $t-1$ points. No old $t$-set is contained in either seed or repeated. Each inserted block has its own $s-1$ fresh points. This family is tight and every insertion joins the original component. We count just its member angles.

## 1. Statement

Put
$$
 f=\binom r{t-1}-1,\quad B=s^2(t-1),\quad N=2sf-B,\quad
 d_0=s(t-1)+2,\qquad d_*=d_0+(d_0-t)B/N .
$$
For any choice of $m-2$ blocks of this layer, the number $A$ of member angles satisfies
$$
                    2(A-1)\le d_*(m-2).                              \tag{1}
$$
Equality holds on taking the full layer, with $m=N+2$ and
$$
 A=1+2sf+s^2\binom{t-1}2+
             2s\left(\binom rt-s\right)\binom t2 .                    \tag{2}
$$
In particular at $s=2$ the exact constant is $2t+2$. At $t=2$ it is $2s+2$. This gives a lower bound for any general estimate of the form (1) on tight components. A repeated attachment need not have this freedom of choice.

## 2. The layer graph

Write $Q=G\cap H$, $X=G\setminus H$, $Y=H\setminus G$. A new mark meeting $G$ in $t-1$ points is $U\cup\{y\}$ with $y\in Y$ and $U\ne Q$ a $(t-1)$-subset of $G$. Its angle at $G$ is linked to the initial one through $y$. Interchange $G,H$ for the other side. There are $sf$ marks per side and $B$ common marks, giving $N$ in total.

Between two marks of union size $t+1$ there is a member angle precisely when the union has a seed owner. Necessity follows from [birth labels §2](birth-labels.md), since the entire union is born initially. Sufficiency follows because a pair of owners with the seed is in the component and the owners form a linked clique. Thus two marks are joined exactly by changing one letter of $U$ on one side at fixed $y$, or the analogous operation on the other side. For (2) count the $2sf$ angles to seeds. A set of the form $Q\cup\{x,y\}$ has $t-1$ new owners. For a unique seed owner, choose the side, its $t$-face with at least two points outside $Q$, and the extra point from the other side. There are $2s(\binom rt-s)$ choices and $t$ new owners for each.

Stratify the marks by $i=|U\cap X|$ on this side and symmetrically on the other. The sides meet at level one only. With $h=\min(s,t-1)$, the sizes are
$$
       n_1=B,\qquad n_i=2s\binom si\binom{t-1}i
                           \quad(2\le i\le h).
$$
Charge two units at each mark per incident seed angle, and split the two units at each new pair equally. On the full layer a level $i\ge2$ mark gets $d_0$ since there are $s(t-1)$ swaps. A level-one mark gets $2d_0-t$ since there are four early units, the $s(t-1)$ swaps on each side overlap in $t-2$ common swaps, and the swap to $Q$ is forbidden on both sides. This gives mean $d_*$.

## 3. Equalizing the full layer

Between levels $i$ and $i+1$ each lower vertex has
$$
     D_i=(s-i)(t-1-i)\begin{cases}2&i=1,\\1&i>1\end{cases}
$$
upward neighbours, and each higher vertex has $(i+1)^2$ downward neighbours. For $i<h$ write $S_i=\sum_{j>i}n_j$. Transfer along every such edge from the lower to the higher endpoint the amount
$$
             w_i=\frac{(d_*-d_0)S_i}{n_iD_i}
                 =\frac{d_*-d_0}{(i+1)^2}\frac{S_i}{n_{i+1}}.        \tag{3}
$$
By subtraction of consecutive transfers each higher level now has constant load $d_*$. At the first level this follows from conservation or directly from $d_*-d_0=(d_0-t)B/N$.

The $w_i$ are at most one. For $h=1$ there is nothing to check. Otherwise the ratios $n_{i+1}/n_i=D_i/(i+1)^2$ decrease, hence $S_i/n_{i+1}$ decreases by expanding it as a sum of products of consecutive ratios. It suffices to check
$$
        w_1=\frac{(d_0-t)S_1}{ND_1}\le1 .
$$
For $t\ge4$, $D_1-(d_0-t)=(s-1)(t-3)-1\ge0$. At $t=3$ we have $h=2$, $n_2/n_1=(s-1)/2$ and $w_1=(2s-1)/(2(s+1))<1$. Thus each final charge at an endpoint is nonnegative. Keeping the same charges on an arbitrary induced subgraph and deleting the missing incidences proves (1).

## 4. Link to mark times

In an arbitrary component the $j=1$ portion of [mark times](mark-times.md) is covered by this argument. Any noninitial recipient at time one either meets a seed in $t-1$ points or shares a marked union owned by a seed, which implies the same condition. Its mark is among the $N$ indices above. A real time-one angle is among the charged pairs just considered. Other insertions need not have disjoint fresh sets relative to the seeds, but marks are distinct by packing and this comparison uses only the marks. Noneligible marks get zero at time one. Charges sent to later times are handled separately.

In particular this gives an alternative to [tree charges §4](tree-charges.md) for the initial step alone. When $t\ge3$,
$$
       d_*-d_0\le\frac{(s-1)(t-1)+1}{1+(s-1)(t-2)/2}.
$$
For $t\ge4$ this is at most three. For $t=3$ it is below four, and is two at $s=2$. These bounds and the direct case $t=2$ give $d_*\le st+6-\min(s,t)-2e$ with $e$ as in that note. At $s=2$ the gap between the full initial mean and the current uniform coefficient is $1+1/(t-1)$. Later mark times are still needed to determine whether this gap can be closed.

[DATA] [Checker](check_initial_faces.py) checks (2)–(3) and conservation at every level for 3,481 parameter pairs. It constructs eleven full families and recomputes the original member graph, then tests the rooted redistribution in tree charges with the initial exploration and twelve different starting angles for each family, seed 1491. There were 143 checks, 52,936 angles, 1,324 groups and 1,076 individual charges above the group threshold. The $t=3,s=5$ example has 152 blocks and 1,126 member angles. No formal certification.
