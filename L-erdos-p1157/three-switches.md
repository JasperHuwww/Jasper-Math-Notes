# Three independent matching steps return to the mark

[PROOF, provisional hand proof] We use the two auxiliary indices in [triangle switches §§1–3](triangle-switches.md). A different use of the remaining faces reduces the odd length to three, for the ordinary independent-step law. The additional input is [Tao, Corollary 1.14, p. 6](https://arxiv.org/pdf/math/0503572v2#page=6) for the four faces of a tetrahedron. The separate seven-step proof uses graph removal alone.

## 1. The probability

Let $E$ be a partial Latin table on three sets of order $n$, padding with isolated vertices if needed. Also write $E$ for its set of filled row-column positions. Its crossing graph has all $n^2$ positions as vertices. Join $(x,y)$ to $(u,v)$ when $(x,v),(u,y)$ are both in $E$ and have the same label. We allow a loop of weight one at each filled cell. Write $T$ for the adjacency matrix divided by $n$. It is symmetric and substochastic, as a specified label determines the move at a position uniquely if available. Use the uniform inner product.

Suppose $E$ has at least $\delta n^3$ representations by one triple of auxiliary Latin tables as in [triangle switches §1](triangle-switches.md). In particular $\mathcal N_E\ge\delta n^5$ suffices. Then
$$
                w_3(E)=\langle 1_E,T^3 1_E\rangle
                               \ge c_\delta>0 .                    \tag{1}
$$
This is a probability for a uniform starting position and three independent uniform labels. It requires the starting and final positions to be filled and both matched cells at each move to be filled, a total of eight positions counted with multiplicity. There is no requirement that the two intervening positions be filled. By a union bound, the probability of repeated step labels is at most $3/n$, and loops cost at most $3/n$. We may also delete a sufficiently small fixed fraction of the $n^3$ directed moves. Indeed the starting law for each step, before imposing any endpoint tests, is dominated by uniform. These losses do not change the asymptotic conclusion. The statement concerns the crossing operator of [odd walks §1](odd-walks.md).

## 2. Two more faces

Use $A:I\times J\to X,B:J\times K\to Y,C:K\times I\to Z$ and $G(i,j,k)$ from triangle switches. For $h=(j_1,j_2)$ let $\alpha,\beta$ be the two partial injections there, so
$$
                   A(p,j_1)=A(\alpha p,j_2),\qquad
                   B(j_1,r)=B(j_2,\beta r).
$$
By triangle switches §2 there are at least $\gamma n^5$ roots $(h,p,r,j)$, for some $\gamma>0$ depending only on $\delta$. Their tests are
$$
      G(p,j,r),\quad G(\alpha p,j,r),\quad G(\alpha p,j,\beta r),
                     \qquad C(r,p)=C(\beta r,\alpha p).
$$
Set $u=A(p,j),v=B(j,r)$. For fixed $h$ any three of $(p,r,u,v)$ recover the root.

For free $p,r,u,v$ at fixed $h$ use the same two faces as in triangle switches. Both check that $t=C(r,p)=C(\beta r,\alpha p)$ and $s=C(r,\alpha p)$ exist. The first face $p,r,u$ uses $j_u$ with $A(p,j_u)=u$ and checks $G(p,j_u,r),G(\alpha p,j_u,r)$. The second face $p,r,v$ uses $j_v$ with $B(j_v,r)=v$ and checks $G(\alpha p,j_v,r),G(\alpha p,j_v,\beta r)$. These require actual cells
$$
       E(u,c)=E(b,w)=t,\qquad E(a,c)=E(b,v)=s,
$$
where
$$
   a=A(\alpha p,j_u),\quad c=B(j_u,r),\quad
   b=A(\alpha p,j_v),\quad w=B(j_v,\beta r).
$$
They give a two-step path
$$
                  (a,v)\ \xrightarrow{s}\ (b,c)\
                                \xrightarrow{t}\ (u,w).          \tag{2}
$$
At a root $c=v,\ a=b$, and $(a,v)$ is filled. Thus the last arrow already joins $(u,w)$ to a filled cell.

Write $d=T1_E$ and fix $\lambda=\gamma/2$. Add the two face tests
$$
            (p,u,v):\ (a,v)\in E,\qquad
            (r,u,v):\ d(u,w)\ge\lambda.                           \tag{3}
$$
They depend only on the indicated coordinates and $h$. In particular the definition of $a$ does not use $r$ and the definition of $w$ does not use $p$. Unavailable inputs fail. At least $(\gamma/2)n^5$ roots pass all four tests. Indeed fewer than $\lambda n^3$ directed moves from a filled position reach a vertex with $d<\lambda$. A given directed last arrow has load at most $n^2$ among the roots. The arrow gives $t,v,w,u$ at a root. Leave **$r,j_1$** free. Then $t,r$ give $p$, $v,r$ give $j$, and $w,j$ give $\beta r$. Now $B(j_2,\beta r)=B(j_1,r)$ gives $j_2$. This gives the required bound.

## 3. Independent parameters and independent steps

For at least $\gamma n^2/4$ environments $h$, the passing roots have at least $\gamma n^3/4$ elements. Their three-coordinate projections are injective. By tetrahedron removal the four tests then have at least $\eta n^4$ successes under free $p,r,u,v$, with $\eta>0$ depending only on $\gamma$. Otherwise one could cover all successes by fewer than $\gamma n^3/4$ deleted faces in total, each covering at most one root. Thus there are at least $\xi n^6$ records in (2)–(3), with $\xi=\gamma\eta/4$.

Each of the two directed steps now has load at most $n^3$. For either step keep $h,r$ free. The first arrow gives $s$ and hence $\alpha p$, then $p$. The second arrow gives $t$ and hence $p$ directly. Both give $c$ and therefore $j_u$ and $u$. The first supplies $v$ and the second supplies $w$, from which $j_v$ and $v$ follow by $\beta r$. All recoveries use only Latin uniqueness.

The first arrow starts in $E$. Hence at most $(\xi/2)n^6$ of the records have $d(b,c)<\xi/2$. The remaining second arrows give at least $(\xi/2)n^3$ distinct directed moves with $d(b,c)\ge\xi/2$ and $d(u,w)\ge\lambda$. This proves
$$
                  w_3(E)=\langle d,Td\rangle
                             \ge \lambda\xi^2/4 .                 \tag{4}
$$
In particular there are many independent choices at **both** ends after fixing a suitable middle move. This last counting step is needed because the auxiliary records in (2) themselves need not give independent labels.

## 4. Longer returns

Write $a=\min(\xi/2,\lambda)$. Keep the unoriented edges of the second-arrow graph on $\{d\ge a\}$, discarding loops. For large $n$ they have at least $(\xi/8)n^3$ members. Delete vertices of remaining degree below $(\xi/16)n$ until stable. The deletion cost is at most $(\xi/16)n^3$ edges. Thus at least a fixed positive fraction of the board remains with linear minimum degree and $d\ge a$. For every fixed $j\ge3$, take $j-2$ moves there, and extend by one arbitrary move to $E$ at each end. This gives $w_j(E)\gg_{\delta,j}1$ with the ordinary independent steps, with repeated labels or loops dispensable. There is no proof of $w_1(E)\gg_\delta 1$ here. In the group case $w_1$ is exactly the dense common-step square problem.

## 5. Checks

The [checker](code/check_codex_three_switches.py) independently enumerates label words, compares their counts to the two quadratic forms, checks the four face projections and the load keys, and uses the actual root count for $\gamma$. On 24 boards including $S_3$, missing cells and trades, it obtained 33,398 roots, 174,761 surviving two-step records including 141,363 off the root relation, and 1,732 distinct rich middle moves summed over boards. The direct three-step numerator summed to 39,623. It also checked the alternating identity of [universal adjacent §1](universal-adjacent.md) on 1,500 cyclic walks. These are finite checks of the counting identities. The removal implications are hand arguments.
