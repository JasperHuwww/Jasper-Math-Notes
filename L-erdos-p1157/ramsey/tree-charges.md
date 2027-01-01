# Redistributing the charges through a projection tree

[PROOF, provisional, priority independent challenge] Keep all hypotheses and notation of [mark times](mark-times.md). For $s=r-t+1$ and $t\ge2$ set
$$
      e=\frac{2(t-s)_+}{2t+s(t-2)},\qquad
      L=st+6-\min(s,t)-2e.
$$
Then $0\le e\le1/2$, and on every tight angle component
$$
                           2A\le 2+L(m-2).                            \tag{1}
$$
This strengthens the coefficient $s(t+2)$, with agreement at $s=t=2$. The new bound is on the sum. In general some individual loads after redistribution exceed $L$.

## 1. Which angles can be moved

Start with mark times §§1–2. The only changes will be on angles whose two endpoints have the same mark time $j$ and both have index greater than $j$. For such an angle the two marks form a $(t+1)$-set $W$. Write $G$ for block $j$, including $G=1$ in the initial case. A near mark has one point $y$ outside $G$.

Consider a near mark at $E$ on an angle where $W\setminus G=\{y,y'\}$ has size two. There is an owner $H$ with index strictly below $j$ because $G$ cannot own a face. It lies in $\mathcal H_E$ from mark times (2) and $H\setminus G$ contains $y,y'$. In particular $H,G$ are member neighbours. All these assertions hold also at $j=1$ with $H=0$. For fixed $E$ and $y'$ this $H$ is unique. Indeed when $j>1$ the projected sets $H\setminus G$ at $G$ in the prefix ending at $G$ form a tree in the incidence graph. They are connected by [old points §7](old-points.md) and $d$ such sets have $(s-1)d+1$ points. Two of them cannot share two points. At $j=1$ there is just one possible $H$.

For $j>1$ root that incidence tree at any point node. In each projected set $H\setminus G$ one point is its parent and the other $s-1$ points are its children. For two distinct points of this set define
$$
 f(y,y')=\begin{cases}
 0& y\text{ is the parent},\\
 1& y'\text{ is the parent},\\
 1/2&\text{both are children}.
 \end{cases}
$$
At $j=1$ take $f=1/2$ throughout. Always $f(y,y')+f(y',y)=1$. Redistribute only the angles specified above, as follows.

* If the two near endpoints have different outside points $y,y'$, give $2 f(y,y')$ to the one at $y$, and the complement to the other.
* If the other endpoint is far, give $e f(y,y')$ to the near endpoint at $y$, and the complement to the far one.

This includes every mixed pair being split at equal time. Its far mark contains both $y,y'$, and its near mark contains one. All other allocations are unchanged. In a row at $G$ a fixed $y$ is a child in at most one projected set. There the sum of $f(y,y')$ over the other points is $1+(s-2)/2=s/2$.

## 2. Far roots

The argument of mark times §4 bounded the far load by $2+s(t-1)+4$. The last four are potential extra units at at most two labels. At each such label the two potential near partners omit different members of the same pair $\{y,y'\}$. They use the same earlier $H$, unique by §1. If both are present the sum of extra units is $2-e$. With at most one present it is at most $1\le 2-e$. This reduces the bound to
$$
                   st+6-s-2e\le L.                                  \tag{2}
$$

## 3. Near roots at $j>1$

Fix $G$ and let $G_0=T_G$ be its $t$ old points. Every near mark of time $j$ contains at least one of the fresh points $G\setminus G_0$. With two or more, $q=0$ in mark times §1. There are no external labels and no internal lower-time charges. The load is at most $2+s(t-1)$.

For the other near marks fix their unique fresh point $z$ of $G$ and their point $y$ outside $G$. Within this group each mark has the form
$$
                   (G_0\setminus\{a,b\})\cup\{z,y\}.
$$
Index it by the unordered pair $\{a,b\}$ of $G_0$. Each index occurs at most once by packing. Let $d_E$ count **absent** indices of the group sharing one letter with the index of $E$. There are $2(t-2)$ possible adjacent indices.

**Internal and early charges.** Start with $2+2q$ for all partners of index at most $j$. For the $s-2$ labels $x\in G\setminus(G_0\cup\{z\})$, the latest birth in $W=T_E\cup\{x\}$ is repeated. Thus the bound at each label is $t-1$ instead of $t$. At $x=a,b$ the faces other than those of $E,G$ and the one omitting $z$ correspond exactly to the other indices obtained by changing the letter $x$ in the omitted pair. To see this, at $x=a$ the set $W$ contains $G_0\setminus\{b\},z,y$. Omitting $c\in G_0\setminus\{a,b\}$ gives the index $\{b,c\}$. A late partner there has that face as its mark. Thus each absent index removes one potential charge. The $q$ reserved labels of mark times (3) lie among $a,b$ and remove the possible two units at the face omitting $z$. Therefore early and internal charges total at most
$$
               2+2q+(s-2)(t-1)+2t-2q-d_E
                    =st+4-s-d_E.                                   \tag{3}
$$

**External charges.** They can be positive only when $y$ has a parent set $H\setminus G$ in the rooted tree, and $H$ meets $E$ as in (2) of mark times. The old face $H\cap G$ is $G_0\setminus\{p\}$ for one $p\in G_0$. Necessarily $p\in\{a,b\}$ since $G_0\setminus\{a,b\}\subset H$. Call an index selected if it contains this $p$. At a point with no parent set choose any $p\in G_0$ as an upper bound convention.

For each other point $y'$ of the parent set there is at most one other near partner, with the same index and point $y'$ instead of $y$. There are at most $t-2$ far partners, since $E,H$ occupy two faces and only the $t-2$ letters in $W\cap G$ other than $z$ can be omitted by a far partner of time $j$. Hence only selected indices get external charges, each of total at most
$$
                     w=s\left(1+\frac{(t-2)e}{2}\right).             \tag{4}
$$
Here we used the sum $s/2$ in §1. Every external angle is counted in this description. A late partner at such a label cannot have lower mark time because $H$ is already an owner below $j$.

**Summation.** If the numbers of present selected and other indices are $u,v$, respectively, then
$$
                 \sum_E d_E\ge (t-2)u-2v.
$$
Indeed each selected index has $t-2$ possible neighbours outside the selected class, and each other index has just two neighbours in it. For $b_0=\min(1,w/t)$, nonnegativity allows us to subtract $b_0$ times this bound in (3). Thus the group average is at most
$$
            st+4-s+\max\{w-(t-2)b_0,\ 2b_0\}=L.                     \tag{5}
$$
For $t\le s$ one has $e=0$, $w=s$, $b_0=1$. For $t>s$ one has $w\le t$ and $2w/t=2-2e$ by the choice of $e$.

## 4. Near roots at $j=1$

Here $G$ is the second initial block and $H$ the first. Write $Q=G\cap H$ of size $t-1$. At fixed $y\in H\setminus G$ a near mark consists of $y$ and a $(t-1)$-subset $U$ of $G$. It must use at least one point of $G\setminus H$, or it would be contained in $H$. Select the indices $U$ using exactly one such point. Only these can have $H$ as a neighbour, or participate in an external charge. There are no lower-time charges.

The baseline from the first neighbour and internal labels is $2+s(t-1)$. For a selected index the second early neighbour adds at most two, and if present uses one of the internal slots by (3) of mark times. The net increase is at most one. At each of the $s-1$ external labels the partner with the other near mark can contribute at most one, and at most $t-2$ far partners can contribute $e/2$ each. Put $D=(s-1)(t-2)$. The excess over baseline at a selected index is thus at most $s+eD/2$.

Each selected index has $D$ potential internal neighbours obtained by swapping a point of $U\cap Q$ for another point of $G\setminus H$. Each of these has exactly two points outside $H$ in its index, and at most four reverse swaps. Every missing such neighbour reduces the selected bound by one. Indeed its face uses two points outside $H$ and thus is distinct from the face reserved for $H$. For $u,v$ present selected and other indices there are at least $Du-4v$ missing incidences. Use the fraction $1-e/2$ of this lower bound. This gives average at most
$$
        st+2-s+\max\{s-(1-e)D,\ 4-2e\}\le L.                        \tag{6}
$$
For $t=2$ use $D=e=0$ directly. For $3\le t\le s$ use $D\ge s-1$ and $e=0$. For $t>s$ use $D\ge(s-1)^2$, $e\le1/2$, and $s-(s-1)^2/2\le3$. This completes the proof of (1), including the two units at the initial blocks.

## 5. Consequences and checks

In [mark times §5](mark-times.md) use the present $L$ both in $b_k$ and in the simultaneous exponential lower bound. For $S(3,7,n)$, $s=5$, $L=18$, and
$$
            \frac{\binom72}{5}(4+1/18)=\frac{511}{30}.
$$
Thus even in a partial system with fixed missing triple fraction $\eta<1/511$, a largest class in any seventeen-colouring has at least $\delta n^4\lambda^k$ unordered $k$-block sets spanning at most $4k+4$ points, simultaneously for $3\le k\le\delta n^3$. One can take any fixed $1<\lambda<(1-\eta)511/510$ and then some $\delta>0$ depending on $\eta,\lambda$. Other full-system examples are 159 colours in $S(7,10,n)$ and 307 in $S(13,15,n)$. At $S(4,5,n)$ the growing-range threshold is $185/34$, still below six.

[DATA] [Direct checker](check_tree_charges.py), seed 1490, computes the allocations from the actual overlap graph, rooting the projection at its smallest point. It also plants all eligible faces on two initial blocks at small sizes. It checked the scalar inequalities on 9,801 parameter pairs, and found 3,749 components, 65,372 angles and 13,360 groups. Of 1,749 external near pairs, 425 received unequal weights. Of 3,617 mixed pairs, 2,104 transferred positive weight. There were 145 near roots exceeding the new individual threshold. All group sums passed. This is diagnostic only. No formal certification or priority claim.
