# Both-absent pairs on lists of rectangles

[PROOF, provisional hand proof for independent audit] We give a restriction on how the exceptions in [exceptional angles](exceptional-angles.md) could be distributed. A sparse matrix of bounded normalized degrees cannot explain a positive fraction of the exceptional pairs if it has a short rectangle description. The proof uses the **positive** first-moment estimate on both incident signs, including at a complexity chosen after the list size.

## 1. A two-pivot estimate

Use (1) of [dyadic angles](dyadic-angles.md) with all three part sizes $a,b,c$ in $[n/5,n]$. Keep $h=\log^*v-\log^*\max(K,n/a)$ there. On $X\times X$ let
$$
  B(x,u)=\frac1c\sum_{z:\,x,u\in\operatorname{dom}P_z}
                  (1-F(x,P_z u))(1-F(u,P_z x))
$$
and let $Q(x,u)$ be the analogous averaged both-present indicator. Thus $\mathbb E Q=O(1/v)$. Suppose $D:X\times X\to[0,1]$ is a sum of at most $K$ product tests of two functions bounded by one in absolute value. The total must satisfy $0\le D\le1$ pointwise. Write $d_1(x)=\mathbb E_uD(x,u)$, $d_2(x)=\mathbb E_uD(u,x)$ and
$$
                        w(x)=-\mathbb E_y f(x,y) .
$$
Then
$$
    \boxed{\quad \mathbb E D B
         \le \frac{b}{8c}\mathbb E_x (d_1(x)+d_2(x))w(x)+o(\epsilon).\quad} \tag{1}
$$
In particular this is $o(\epsilon)$ if the two maximum relative degrees of $D$ are $o(1)$. We keep the signed row deficit. Expanding the second shadow factor saves a factor two.

Let $T_z$ be the inverse of $P_z$ and $H$ the $YZ$ shadow. Denote by $L(D)$ the mean over $x,u,z$ of $D(x,u) G(x,z)G(u,z) f(x,P_z u)$, with missing terms zero. The exact identities are
$$
 \begin{split}
   2\mathbb E D(Q-B)&=L(D)+L(D^t),\\
   2 L(D)&=\frac1{a^2 c}\sum_{x,y,z} D(x,T_z y)H(y,z)
                                      f(x,y)(1+g(x,z)).
 \end{split}                                                        \tag{2}
$$
Take one-sided models $f_0,g_0$ with cut error at most $\xi=\epsilon^2/K$ by splitting row classes. The iterated logarithm of their sizes is at most $\log^* K+o(h)$, using $2^{O(1/\xi^2)}$ classes. Hence by dyadic angles (2),
$$
          \mathbb E(f_0)_++\mathbb E(g_0)_+=o(\epsilon),\qquad
                                      \mathbb E |f_0|=O(\epsilon).
$$

For the term containing $fg$, replace $f$ by $f_0$ at fixed $z$ and replace $g$ by $g_0$ at fixed $y$. In either case expand $D$ first. Each summand is a bounded separated test across the cut, so the normalized total error is $O(K\xi)=o(\epsilon)$. Restore the sum $D$ before using nonnegativity. The negative part of $f_0 g_0$ is bounded by the sum of their positive parts. Hence this term contributes at least $-o(\epsilon)$.

For the other term sum over $z$ first to obtain
$$
            \frac{b}{c}\mathbb E_{x,u,y} D(x,u)F(u,y)f(x,y).
$$
Expand $2F(u,y)=1+f(u,y)$. In the product of two signs replace $f(x,y)$ by $f_0(x,y)$ at fixed $u$, then $f(u,y)$ by $f_0(u,y)$ at fixed $x$. This costs $O(\xi)$ even for arbitrary $D$. Again the resulting product has negative mass $o(\epsilon)$. Hence the linear term in (2) is at least
$-(b/(2c))\mathbb E_x d_1(x)w(x)-o(\epsilon)$.
Insert both orders in (2) to obtain (1). Also $\mathbb E |w|=O(\epsilon)$ since the absolute row-sum error from $f_0$ is at most $2\xi$ in mean.

## 2. A consequence for the exceptional graph

Use [exceptional angles §§1–2](exceptional-angles.md). Fix one part $A_j$ and write $J$ for the symmetric zero-diagonal adjacency matrix of $J_j$ on $a=|A_j|$ vertices. It has at most $\ell n=O(\partial n)$ ones per row. With the original $t$ in that note, allow any sequence $K\ge1$ with
$$
 H_*=t-\log^* K\to\infty,\qquad
                     \log(1/\partial)=o(H_*).                     \tag{3}
$$
For any $D$ as in §1 satisfying $\mathbb E D=o(1)$,
$$
                   \boxed{\quad\mathbb E J D=o(\partial).\quad}    \tag{4}
$$
Both expectations are uniform on the original $A_j^2$. No lower bound on $\sigma_j$ is required.

Take $A_j$ as $X$, $A_i$ as the pivot part $Z$ and $A_k$ as $Y$. The height for the crossing table outside $L$ is at least $H_*-O(1)$. We have
$$
                       \mathbb E J(1/4-B)_+=o(\partial).           \tag{5}
$$
Indeed the lower bound (6) in exceptional angles applies with its same additive error on every sublist of ordered pairs in $J$, including the list $B<1/4$. The occupied-cross exceptions on that list are $O(N)$ by its first charge. The normalized common count on the remaining pairs is exactly $B$.

If $\mathbb E D>0$, set $\rho=\sqrt{\mathbb E D}$ and discard rows with $d_1>\rho$ and columns with $d_2>\rho$. On each side this costs at most an $O(\rho)$ fraction of the vertices, so changes $\mathbb E JD$ by $O(\rho\partial)$. The remaining product representation keeps its length and its two maximum relative degrees are at most $\rho$. Apply (1) at scale $\epsilon=\partial$ and then (5), using $D\le1$. This proves (4). The zero-mass case is immediate.

In particular for every partition of $A_j$ into at most $K$ classes, let $p_R(u)$ be the fraction of $x\in R$ with $J(x,u)=1$. Then
$$
                            \mathbb E_{R,u} p_R(u)^2=o(\partial).  \tag{6}
$$
Use $D(x,u)=p_{R(x)}(u)$, which has mean $O(\partial)$, at most $K$ distinct rows and $\mathbb E JD=\mathbb E p_R(u)^2$. This works for adaptive classes and for every maximizing partition. For a union of $K$ rectangles one may first split by the $K$ row memberships, since replacing $K$ by $2^K$ in (3) loses only one level.

## 3. Spectral and probability forms

Write $\sigma_l(J/a)$ for the ordinary singular values in decreasing order. Then
$$
             \sum_{l\le K}\sigma_l(J/a)^2=o(\partial)              \tag{7}
$$
under (3). Project the rows onto the first $K$ right singular directions using uniform probability norm. Each vector lies in the unit ball. A nearest net of mesh $\partial$ uses at most $(1+2/\partial)^K$ points by volume comparison. This group count still satisfies (3), since the extra height is $O(1+\log^*(2/\partial))=o(H_*)$. The squared loss on taking class averages of the projected rows is at most $\partial^2$, and the energy of their averages is at most that of the averaged full rows, bounded by (6). This proves (7). When $\sigma_j\gg\partial$ with a fixed positive lower ratio, this excludes capturing any fixed fraction of the total squared energy at these ranks.

There is also a normalization that does not involve sets of vanishing uniform measure. Suppose $\sigma_j\ge c_*\partial$ for fixed $c_*>0$, and choose an ordered edge of $J$ uniformly. For any deterministic partition of size $K$ as above, if the class of its first endpoint has a designated list of $o(a)$ possible second endpoints uniformly in the class, the success probability tends to zero by (4). The same holds for a randomized message of at most $K$ values from the first endpoint. The array of conditional acceptance probabilities is the sum of the $K$ channel probabilities times the list indicators. Its uniform mean is $o(1)$. This does not bound the best success on lists of fixed positive relative size by that size, and it does not apply when the first endpoint can be transmitted in full.

The fixed-positive-size list conclusion under equality is in [critical transport (1)](critical-transport.md).

[DATA] [Finite checks](code/check_codex_critical_transport.py) include 540 two-pivot inequalities, including the cut and positive-mass errors and the actual $Q$, and 180 exact class projection identities.
