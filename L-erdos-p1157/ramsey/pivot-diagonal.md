# The exceptional diagonal in the mixed-pivot identity

[PROOF, joint, provisional hand audit] In the one-colour half regime, if the number $N$ of actual four-edge sets on at most seven points is $o(n^2)$, **active agreement is impossible**. No separate hypothesis on a reversal probability is needed. This combines the peer's [four options](../four-options.md), [finite actions](../finite-actions.md) and [mixed pivots](../mixed-pivots.md) with a final diagonal test. We include the support conditions at the second column explicitly. We need neither the extension to $K_{tu}$ nor the octahedron estimate of that last note.

Use $X,Y,Z$ for the three parts of size $n$, $F,G,H$ for the projections on $XY,XZ,YZ$, and $f,g,h$ for their signs (twice the bit minus one). The edge density relative to $n^2$ is $1/2+o(1)$. Write $P_i$ for the actual matching from rows to symbols at $i\in Y$. The original cut estimates and the opposite signs on almost every actual angle in each orientation follow from [half cap](../half-cap.md). Active agreement means that at all but $o(n^4)$ choices of a loose triangle
$$
             (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all three outer pairs missing and an extra actual edge $(p,b,z)$ one has $g(p,c)=g(a,z)$.

## 1. Input from the simultaneous completions

Under active agreement we have an edge colouring by a fixed number $q$ of colours and, for each $i\in Y$ and colour $l$, a permutation $\Phi_{i,l}:X\to Z$ extending $P_i$. The two properties needed from [finite actions §§1–3](../finite-actions.md) are as follows.

* Write $x_i^t=P_i^{-1}t$ for actual $i,t$, $l_i^t$ for the colour there and $\Phi_i^t=\Phi_{i,l_i^t}$. At a pair of edges of symbol $t$ in columns $i,j$,
$$
       \Phi_i^t x_j^t=\Phi_j^t x_i^t,\qquad
       f(x_j^t,i)=-f(x_i^t,j)                                    \tag{1}
$$
apart from $o(n^3)$ choices. The second assertion is the ordinary angle flip. Exactly one of the outputs of the first formula is then an actual symbol. The other is predicted by the triangle rule of that note. Bad outer pairs cost $o(n^3)$ since the failing angle determines the triangle.
* For $W_{i,l}(x,p)=f(x,i)g(p,\Phi_{i,l}x)$ we have
$$
                     W_{i,l}(x,p)=-W_{i,l}(p,x)                   \tag{2}
$$
with $o(n^3)$ total exceptions over $i,l,x,p$. Write $W_i^t$ for the choice at $i,t$. On $F(x,i)=1$ its value at $x,p$ is independent of the chosen colour, exactly.

## 2. A positive mass of supported rectangles

Use $t,u,i,j$ such that both symbols occur in both columns, and write $x=x_j^t$, $p=x_j^u$. Require also
$$
      F(x,i)=F(p,i)=1,\qquad l_j^t=l_j^u,\qquad
                      v=P_i x,\quad w=P_i p .                    \tag{3}
$$
The row array in columns $j,i$ is $(t,v),(u,w)$. The requirements $H(i,t)=H(i,u)=1$ are **additional** to having the four cells of the array.

There are $\Omega(n^4)$ choices. Indeed, count $x,i,j$ with $F(x,i)=F(x,j)=H(i,P_j x)=1$. For each $x$, the last test is that of $H$ between the sets of its actual columns and actual symbols, with $j\mapsto P_j x$ bijective onto the latter. By cut discrepancy and degree concentration the total is $(1/8+o(1))n^3$. Group by $i,j$ and the colour at $x,j$. Squaring and summing gives at least $(1/(64q)-o(1))n^4$ rectangles by Cauchy–Schwarz. Coincidences $i=j$ or $t=u$ cost $O(n^3)$. Require
$$
                           g(p,v)=-g(x,w).                        \tag{4}
$$
The actual angle at $i$ gives this outside $o(n^4)$ rectangles, since given the angle one need specify only $j$. Denote the retained family by $\mathcal R$.

## 3. The second test index

Let $J_{tu}=\{k:H(k,t)H(k,u)=1,\ l_k^t=l_k^u\}$. In particular $j\in J_{tu}$. For a rectangle of $\mathcal R$ and $k\in J_{tu}$, the mixed-pivot computation gives, apart from $o(n^5)$ choices in total,
$$
 \begin{aligned}
 g(x_k^u,v)&=W_i^t(x_j^t,x_k^u)
       =-W_j^t(x_i^t,x_k^u)= W_j^u(x_k^u,x_i^t)\\
       &=-W_k^u(x_j^u,x_i^t)= W_k^t(x_i^t,x_j^u)\\
       &=-W_i^t(x_k^t,x_j^u)= W_i^u(x_j^u,x_k^t)=g(x_k^t,w).
 \end{aligned}                                                    \tag{5}
$$
Each first sign change in a line uses (1) at a single symbol. Each second change uses (2), switching the superscript by equal colours at $j,k$ and by $F(x_j^u,i)=1$ at the last output. Each failure in (1) costs at most $n^2$ lifts. At each skew step fix $t,u$. The other two matching indices parametrizing the tested rows are separate and injective. Thus the total skew error for that step is $o(n^5)$, summing over all possible colours and the two free symbols. This counts errors before imposing any coincidence.

**Directly substituting $k=j$ in this estimate would be invalid.** All $n^4$ such choices could be exceptional at this stage.

## 4. Counting exceptions by the four symbols

Fix $\delta>0$ small enough that removing rectangles with $|J_{tu}|<\delta n$ costs at most half the lower bound of §2. Indeed $j\in J_{tu}$ and $i$ has at most $n$ choices, so the loss is at most $\delta n^4$. By Markov remove $o(n^4)$ more rectangles so that for each remaining one
$$
       B(t,u,v,w)=\{k\in J_{tu}:g(x_k^u,v)\ne g(x_k^t,w)\}
                 \quad\text{has size }o(n)                       \tag{6}
$$
at a common vanishing tolerance.

For fixed $t,u$, the set $X_{tu}=\{x_k^t:k\in J_{tu}\}$ has size $|J_{tu}|$. By the cut bound on $G$, for all but $o(n)$ values $w$ uniformly in $t,u$,
$$
              \#\{y:P_y^{-1}w\in X_{tu}\}
                   =\sum_{x\in X_{tu}}G(x,w)=|J_{tu}|/2+o(n)
$$
where undefined inverse images are ignored. For fixed $t,u,w$ at most $n$ rectangles occur, since $j$ determines $p$ and $p,w$ determine $i$. Thus the exceptions cost $o(n^4)$. As in [four options §1](../four-options.md), also discard $o(n)$ symbols $w$ so every two distinct surviving ones have only $o(n)$ common middle labels with both crossed pairs positive, uniformly. The sum of such failures is $O(N)=o(n^2)$, so remove both endpoints of pairs above a sufficiently slowly vanishing threshold times $n$.

Fix $t,u,v$. Any two surviving possibilities $w,w'$ have their $g$ columns agreeing on $X_{tu}$ up to $o(n)$ exceptions by (6). The two displayed sets of $y$ therefore meet in only $o(n)$ points. Otherwise there are two actual edges in column $y$ giving both crosses positive, except at the deleted profile errors, each row costing at most one $y$ per symbol. Each set has size at least $(\delta/2-o(1))n$. Taking a fixed number of sets greater than $2/\delta$ in the two-term inclusion-exclusion bound shows there are only $O_\delta(1)$ possibilities for $w$.

There are consequently $O_\delta(n^3)$ surviving symbol arrays. Fix one such array. By (4) every realizing $j$ belongs to the **same** exceptional set $B(t,u,v,w)$ of (6), since $x_j^u=p,x_j^t=x$. And each $j$ gives at most one rectangle, since $x_j^t,v$ recover $i$. Thus only $o(n)$ rectangles realize that array, uniformly. Summing gives $o_\delta(n^4)$ rectangles, contrary to §2. This finishes the proof.

## 5. Scope

For $N=o(n^2)$ this excludes $Q_Y\to1$ in triangle probability by its definition and the degree bound. By [reverse words (18)](../reverse-words.md), if $K_3^Y=o(1)$ there must be a positive mass at uniformly sublinear multiplicity (on an appropriate subsequence). With [activation cap](activation-cap.md) and [overlay moments §5](overlay-moments.md) the intermediate interval $[q_0,7/9]$ remains to be excluded. There is no conclusion here that all multiplicities are sublinear, that $K_3^Y$ is positive, or that the half regime itself is impossible.
