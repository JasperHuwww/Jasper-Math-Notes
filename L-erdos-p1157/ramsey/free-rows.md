# Quadratically many selections and a short window at every insertion

[PROOF, provisional, high priority independent review] Uses [independent forest §§1–2](independent-forest.md), [finite forest §§1–2](finite-forest.md) and [half requests §§1–5](half-requests.md). The last finite range is computer-assisted. The local counting in §§1–2 does not use a host transfer.

## 1. A row inside a tight component

Fix a tight angle component $K$ on $m$ blocks with $A$ member angles, in a partial $S(t,r,n)$ with $\ell=r-t\ge1$, $s=\ell+1$. Write $\mathcal I$ for the maximal tight subfamilies with no member angle. A block outside any $I\in\mathcal I$ has at most two member neighbours in $I$, by the tight star intersection argument of half requests §5.

At a block $D$ write $S$ for its member neighbours, $d=|S|$, and put
$$
     W=\bigcup_{I\ni D}(I\setminus\{D\}),\qquad
     Y=K\setminus(\{D\}\cup S\cup W),\quad g=|Y|,\quad q=|\{I:D\in I\}|.
$$
Call $Y$ the free blocks in this row. The displayed groups in $W$ are disjoint. The supports of the groups off $D$ are pairwise disjoint and avoid the projection of $S$. With $r_D$ the unrestricted request count at this root, the partition gives
$$
                 r_D=\ell g-q,\qquad
   \ell\sum_D g_D=R+\sum_I |I|\le 2Z,\quad Z=R+|\mathcal I|,           \tag{1}
$$
where the last step uses [finite forest (3)](finite-forest.md). All geometric neighbours of $D$ belong to $S\cup W$.

For $F\in W$ let $I$ be its group together with $D$. A member neighbour $G$ of $F$ outside $Y$ must be in $S$ or in a different group, so
$$
                     F\cap G=F\cap D=G\cap D=P                       \tag{2}
$$
with $|P|=t-1$. Indeed the first intersection lies in $D$, and all the displayed pair intersections have size at most $t-1$. Thus at $F$ these neighbours project to disjoint $s$-sets by packing.

Each $F\in W$ with a member neighbour in $Y$ is counted as a direct contact. A fixed $B\in Y$ accounts for at most $2(s+1)$ direct contacts. Put $u=|B\cap D|\le t-2$. Each group touched through such an angle needs at least $t-1-u$ points of $B$ off $D$. These costs are disjoint. Their number is at most $(r-u)/(t-1-u)\le s+1$, with at most two neighbours per group.

If $F$ has no such neighbour then it has exactly one member neighbour $G$, since its nonempty member projection is connected and (2) makes the entries disjoint. Its angle with $G$ is linked at $G$ to another member angle $\{G,B\}$, since this component has more than two blocks. Some $z\in F\setminus D$ lies in $B$. In particular $B\in Y$. Indeed any other block in the row using $z$ outside $Y$ would be in $I$, and the neighbours of $G$ in $I$ all contain the same $(t-1)$-face of $G$, so their projections off $G$ are disjoint. Charge $F$ as a leaf to one such $B$. At fixed $B$, at most $r\binom r{t-1}$ leaves can be charged, since $P\cup\{z\}$ determines $F$ by packing.

We conclude that with $C=1+2(s+1)+r\binom r{t-1}$,
$$
            m-1-d\le Cg,\qquad
            Z\ge\frac{\ell}{2C}\big(m(m-1)-2A\big).                 \tag{3}
$$
In particular $Z=\Omega_{t,r}(m^2)$ by the linear angle bound. Taking $w=\lfloor2m/5\rfloor$ in [half requests (1)](half-requests.md) loses at most 25 selections. Thus the same quadratic lower bound holds for the **admissible** sum $Z_*$ there, for all sufficiently large $m$. The local effective coefficient $2A/(m+\theta(Z_*-1))$ is $O_{t,r,\theta}(1/m)$ for fixed $0<\theta\le1$.

Under the host transfer the first bound of half requests (3) holds with $m_K^2$ in place of $m_K^{3/2}$, and the tail factor becomes $u^{-1}$. These bounds concern the represented sizes and retain all omission costs. In particular with $M$ blocks and $N_k$ witnesses,
$$
       \sum_{K:\,m_K\ge u} A_K\ \ll_{t,r}\ (n-r)M/u+O_k(M+N_k)
$$
in the sense of a leading constant independent of $k$ and additive constants allowed to depend on $k$.

## 2. A last root at strength four

Now let $t=4,r=5$. Assume $D$ was inserted last in a spanning growth of at least three blocks. Its four old points form a mark $T$. Then
$$
                  |W|\le 6g,\qquad g=1\ \Longrightarrow\ |W|\le3.    \tag{4}
$$
We count direct contacts at $B\in Y$ and the leaves charged there. Use $u=|B\cap D|\le2$. Put $b_0=|B\cap(V(S)\setminus D)|$ and $b_I=|B\cap(V(I)\setminus D)|$ for the groups. Their sum is at most $5-u$. By closedness of $I$, $b_I\le3-u$, and a direct contact needs equality. Each such group supplies at most two direct contacts.

For a leaf $F$ with sole neighbour $G$ charged at $B$, $B$ cannot be a geometric neighbour of $F$. Otherwise $F,B$ would have a member angle as well. Indeed they are linked through $G$ by a point off $G$, the two three-faces in $G$ are different, and if $F,B$ form an angle then a point of $(G\cap B)\setminus F$ links their angle to $F,G$ at $F$. By (2) and the shared $z\in F\setminus D$ this forces $|P\cap B|\le1$. Since $G,B$ meet in three points and $|G\setminus D|=2$, it follows that
$$
                   |P\cap B|=1,\qquad G\setminus D\subset B.          \tag{5}
$$
In particular $u\ge1$. For fixed $G\in S$ there is at most one such leaf in each group, since $D$ itself is a member neighbour of $G$ in that group. For every $G$ the number of such leaves is at most the number of available points $z$ outside its own group by packing.

**Restriction on two groups.** If $I,J$ are different maximal families through $D$, a free block $B$ contained in $V(I)\cup V(J)$ cannot have a member neighbour in $I\cup J$. Indeed $I,J$ meet in just $D$ and their supports intersect in precisely $D$. Thus $|V(I\cup J)|=|I\cup J|+6$. Adjoining $B$ without adding a point gives a tight subfamily. If it contains a member angle, it must have a spanning member component by [independent forest §1](independent-forest.md). But $D$ has no member neighbour there, since both families are independent and $B$ is free. This is impossible. Without a member angle the tight union would be independent and strictly extend $I$, also impossible. Thus no free block is contained in this union of supports.

* At $u=0$ there are only direct contacts, at most two.
* At $u=2$ any $G$ in (5) lies in $S$, since every $b_I\le1$. If there is a leaf, at least one group point $z$ is used and $b_0=2$. At most one $G$ has that projected pair by the projection tree, and at most one leaf uses the remaining point. Only one group can then give direct contacts, hence at most three charges. Without leaves there are at most six.
* At $u=1$, a group supplying direct contacts has $b_I=2$. If $G\in S$, the possible projected pairs $G\setminus D$ are edges of the projection tree on the $b_0$ available points and number at most $(b_0-1)_+$. For $b_0=3$ there is at most one point left for leaves and there are no direct contacts. For $b_0=4$ no leaf is possible. For $b_0=2$ there is only one possible $G$ in $S$ with at most two leaves, and at most two direct contacts. A $G$ in a group would then leave no point for a leaf in a different group. For $b_0\le1$ any $G$ of (5) must be in a group with $b_I=2$. At most one such $G$ per group is possible. Indeed their projections off $B$ in a fixed group are disjoint, and each consists of two points in the three-set $T\setminus B$, since $D$ was last and $P$ contains $B\cap D$. If two groups have $b_I=2$, the two-group restriction excludes all direct contacts and all such supporting blocks $G$, since $B$ is entirely in the union of their supports. If only one group has $b_I=2$, there are at most two direct contacts and at most two leaves. If none do, neither kind occurs.

Thus at most six incidences are charged per $B$. At $g=1$ there is at most one group by (1). In the case $u=1$ only $G\in S$ can support a leaf. If there are also direct contacts then $b_0\le2$, so at most one leaf and two direct contacts are possible. Without direct contacts there are at most two leaves by the tree bound and the one leaf per group at each $G$. The other cases also give at most three. This proves (4).

Correction in item 1511. The first version applied the one-leaf-per-group argument also to $G\in W$. Such a $G$ does not have $D$ as a member neighbour. The two-group argument above removes the only case where this extra assertion was used. The bounds in (4) are unchanged.

## 3. Short windows

Fix $3\le w\le\lfloor(m+1)/2\rfloor$. Grow $K$ from a member angle, writing $K_j$ for its prefix on $j$ blocks. At each $j>w$ with new block $D$, choose a spanning tight family $B_j$ of size $w$ in $K_j$ in which $D$ can be inserted last. Such a choice always exists. At the insertion, some angle of $D$ is linked at an old block to an earlier angle by nonmerger. This old angle supplies all $t$ points of the mark. Explore the old prefix from the old angle to size $w-1$, then insert $D$. In particular all fresh points of $D$ are still fresh here. Windows at different steps need not be nested.

Let $g_j$ count free blocks in the row of $D$ in $B_j$. For each of its free blocks $E$ and each fresh point $z$ of $D$, $(E,z)$ is a short request in the **actual prefix $K_j$**. In the window a member neighbour through $z$ would have to be $D$ itself, and an independent tight subfamily through $E,z$ would contain both $E,D$. These are excluded by freeness. In the prefix, any independent tight subfamily through $E,z$ would still contain $E,D$, and its intersection with the window would be tight and independent by the intersection identity. This also excludes every nonmember geometric neighbour through $z$. The short certificate is the window itself. The same argument permits the union of free blocks over all choices of the window at that step.

Trace the initial unrestricted count in $K_w$ and all these new requests throughout the rest of the growth as in [half requests §5](half-requests.md). They are distinct at creation, since the new points have just appeared. Once a request disappears it is assigned to its own newly born maximal pair, which then persists or extends. The internal certificate at that loss has cost at most $w-1$. A failing final family has size at least $m+4-2w$, and at most one of its blocks was in the initial prefix, since it was born strictly later. For internal items of the initial prefix use the original bound there, retaining its original intersection size in the cost. Consequently
$$
 Z_*(K)\ \ge\ Z(K_w)+\ell\sum_{j=w+1}^m g_j
                    -Q(m-w,m+3-2w).                                 \tag{6}
$$
This strengthens the prefix comparison without replacing the initial equality by an assumption of independence of the windows.

## 4. Integer check at strength four

With $a=A(K_w)$, let $d_j$ be the earlier degree of $D$ in the chosen window. Since it is at most its earlier degree in the full order,
$$
    1\le d_j\le w-1,\qquad
    \sum_{j>w}d_j\le A-a\le f(m)-a,\qquad
    g_j\ge\max\left(\left\lceil\frac{w-1-d_j}{7}\right\rceil,
                       2{\bf1}_{d_j<w-5}\right) .                    \tag{7}
$$
Here $f$ is the angle bound of half requests §4. Use (4) and $w-1-d_j=|W|+g_j$. The second term rules out both zero and one free block in the indicated range.

[Integer checker](check_window_five.py) retains $a$ for the prefix relaxation in half requests §§4–5. For each largest independent size use the simultaneous lower bounds on $Z(K_w)$ and restrict the cross angle count also by $a$. Equation (7) is minimized recursively by removing one degree and reducing the remaining upper budget by its value. For each $w$ take the minimum over the possible initial angle counts, then maximize over $w$ in (6). The result proves
$$
                  82A\le204m+153(Z_*-1)
$$
for $44\le m\le103$, with minimum slack $334$ at $44$. With [half requests §5](half-requests.md) this suffices for all $m\ge44$. The relaxation at $43$ gives slack $-296$. This fails to prove the test there and supplies no actual obstruction. The separate earlier computations cover $m\le10$.

[Direct checks](check_window_growth.py), seed 1508, cover 152 growths, 8,560 rows, 207 leaves, 12,340 windows and 488 score comparisons. They compute the maximal families by enumerating all subsets. The first run checked the one-step fresh count even for the seed pair, which adds $\ell+1$ points. The corrected test starts the fresh check after the seed. The largest observed charge to one free block in the last-root quintuple tests was three and the largest $|W|$ at $g=1$ was one. These are sample statistics only. Neither the finite searches nor the new analytic deductions have been formally verified.
