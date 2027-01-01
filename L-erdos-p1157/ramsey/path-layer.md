# A sharp layer and a different whole-component bound

[PROOF, provisional, priority independent challenge] For $r=t+1$ and every fixed $t\ge2$ the coefficient
$$
                 L=2t+2+\frac{t}{t-1}
$$
of [tree charges](tree-charges.md) is sharp for the average load assigned to the blocks of **a single later mark time**. Here load counts two units per angle. For the whole tight component the construction below gives
$$
             \liminf_{d\to\infty}\frac{2A}{m}
                       \ge 2t+2+\frac{2t}{3t-2}.                     \tag{1}
$$
The second bound exceeds the [initial-layer optimum](initial-faces.md) and is smaller than $L$. This is an obstruction for local counting on one component. The construction imposes no ambient frequency, closure or density requirement.

## 1. A path and its old faces

Take a $t$-set $X$ and a path of $d\ge2$ edges on new points $y_0,\dots,y_d$. Give the edges letters $a_i\in X$ distinct on consecutive edges. For edge $uv$ of letter $a$ take the block
$$
                     H_{uv}=(X\setminus\{a\})\cup\{u,v\}.
$$
Explore these blocks along the path. Two consecutive blocks form an angle and their union exposes $X$. Each further path block gains one new point. It attaches at the preceding block because the letter omitted there is supplied by its predecessor. Two nonconsecutive edges share at most $t-1$ points. Next take $G=X\cup\{z\}$ with $z$ new. It joins the component since consecutive path blocks supply one another's omitted letters. All path blocks are now member neighbours of $G$.

In the rest of the construction each displayed $t$-set is completed by its own fresh point. For each $y=y_i$ and $p\in X$ cover
$$
                             (X\setminus\{p\})\cup\{y\}
$$
unless covered already by an incident path edge of letter $p$. Denote the resulting owner in either case by $J_{p,y}$. Newly inserted owners join at $G$ since $y$ occurs in its projection. The number of blocks now is $m_0=(t-1)d+t+1$. The number of member angles is at least
$$
                   A_0=(d+1)\binom{t+1}{2}+(t-2)d.                  \tag{2}
$$
In fact each $X\cup\{y\}$ supplies a clique on $G$ and the $t$ owners at $y$. Only the pairs of $G$ with path blocks appear twice. For an edge $uv$ of letter $a$ and each $p\ne a$, the owners $J_{p,u}$ and $J_{p,v}$ are distinct. They join through $H_{uv}$ on $(X\setminus\{p\})\cup\{u,v\}$. This gives another $(t-1)d$ pairs. They are distinct because for fixed $p$ the owners are disjoint singletons or edges on the path points, and contracting the edges of letter $p$ leaves a simple path. They share no path point, so they were absent from the vertex cliques.

Optionally, for every edge $uv$ of letter $a$ take
$$
                    (X\setminus\{b,c\})\cup\{u,v\},
                    \qquad \{b,c\}\subset X\setminus\{a\}.            \tag{3}
$$
There are $F=d\binom{t-1}2$ such marks. Each joins $H_{uv}$ through the letter $a$ supplied by $G$. On the two unions obtained by adjoining $b$ or $c$, the path block owns a face. This links each mark to the four owners with letters $b,c$ at $u,v$ and to the other marks of (3) on the same edge with one-letter swaps in $\{b,c\}$. The latter degree is $2(t-3)$ when these marks exist. Thus these $F$ blocks add at least $(t+2)F$ angles.

## 2. The layer with latest point $z$

Now add the marks
$$
\begin{array}{ll}
 (X\setminus\{b,c\})\cup\{z,y\},&
       y\text{ any path point},\quad \{b,c\}\subset X,\\
 (X\setminus\{a,b,c\})\cup\{z,u,v\},&
       uv\text{ of letter }a,\quad \{b,c\}\subset X\setminus\{a\}.
\end{array}
$$
There are $N=(d+1)\binom t2$ near and $F$ far marks respectively. Their mark time is exactly the insertion of $G$. All displayed marks are uncovered at their insertion. For (3) the two path points force their own path edge, missing $a$, and each later near or far mark uses $z$ along with a path point. All later insertions use distinct marks and a private point, so there is no further packing issue. The near marks join at $G$ via $y$ and the far marks at $H_{uv}$ via $z$. This gives a tight component with or without (3).

Let $A_1$ count the angles touching this last layer. We have
$$
             2A_1=(2t+2)N+(2t+4)F+2(t-1)d
                 =L(N+F)-t^2/2 .                                  \tag{4}
$$
For the lower bound each near mark has three partners $G,J_{b,y},J_{c,y}$ and $2(t-2)$ near partners by swapping one letter at fixed $y$. The links follow on adjoining $b$ or $c$, with $G$ owning a face. Across $uv$ of letter $a$, the same omitted pair $\{a,b\}$ at $u$ and $v$ gives a further angle through $H_{uv}$ for each $b\ne a$. Finally each far mark on $uv$ has the partner $H_{uv}$, the four near partners with omissions $\{a,b\},\{a,c\}$ at $u,v$, and $2(t-3)$ far partners by one-letter swaps on the edge. For these use the two unions formed by adjoining $b$ or $c$, with $H_{uv}$ owning a face. These counts give the first right side of (4), with same-type degrees halved before doubling $A_1$.

For the upper bound use [mark times §§3–4](mark-times.md) before the redistribution. Every angle touching this layer charges entirely within it and all other angles charge outside it. A far mark receives at most $2t+4$. A near mark gets at most $2t+2$ on the early and internal labels. For an external near-to-near charge the path edge through the two points has a letter in the common omitted pair, by [tree charges §3](tree-charges.md). Thus there are at most $t-1$ such pairs per path edge. A mixed pair gives zero to its near end under this rule. This proves equality, and the total assigned to the layer is invariant under the redistribution. Its average tends to $L$.

With (3) the total number of blocks is $m_0+N+2F$ and $A\ge A_0+(t+2)F+A_1$. Taking leading coefficients gives (1). Without (3) the corresponding lower bound is $2t+2+2/t$. In particular any improvement of the uniform coefficient by the current charging rule must account for other times or transfer part of the charge between times. Saturation of the last layer alone does not determine the optimum for whole components.

[DATA] [Checker](check_path_layer.py), seed 1492, tests 96 instances including both choices of (3) on alternating and random proper paths, $2\le t\le7$, $d=2,3,5,9$. Some sequences coincide. It recovers the member component directly and checks (4). The lower counts in §1 were exact in all tests. The full tree-charge check was also run on 36 instances with 21,106 angles. No formal certification.
