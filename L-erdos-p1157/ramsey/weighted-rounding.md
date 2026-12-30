# A smaller interval for the two-pivot weighted maximum

[PROOF, provisional hand proof.] Use the finite formulation of [weighted pivots §4](weighted-pivots.md). The argument on the finite graph uses transitivity and a matching between adjacent fibres. The transfer to two actual four-position tests uses the additional inputs of [paired four](paired-four.md).

## 1. Statement

Fix $l\ge1$ and put $\lambda=\chi_{3,1}$, $a=\chi_{3,l}$ and $L=L_{3^l}$. Write $R(t)$ for $R_2(\mathcal A_{3^l};t)$. Recall
$$
     \max(\lambda,a^2)\le L\le B=B_\lambda(a)
           =a-\frac{a-\lambda}{2(1-2\lambda)},\qquad \lambda\le 2/9 .
$$
Define $\nu\in[\lambda,a]$ by $B_\lambda(\nu)=L$. For $t\in[0,1]$,
$$
      \max(L,t^2)\le R(t)\le\max(B,t^2).                           \tag{1}
$$
In fact $R(t)=t^2$ whenever $\sqrt L\le t\le\sqrt B$ and
$$
           (t^2-L)\big(1/2+t^2+B-2\nu\big)
                       \ \ge\ 2(t-\nu)(B-L).                        \tag{2}
$$
In particular when $a>\lambda$ this proves equality on an interval extending strictly to the left of $\sqrt B$. The strict inequality $L<B$ is from [ternary descent §4](ternary-descent.md). It is not known here that $a>\lambda$ ever occurs. At $t\le a$ we already have $R(t)=L$.

When $0<t<1/2$ and $R(t)>\max(L,t^2)$, one necessarily has
$$
                     t^2-L<4t(B-L).                                \tag{3}
$$
For $t\ge\sqrt L$ this follows from failure of (2) since
$$
      \frac{2(t-\nu)}{1/2+t^2+B-2\nu}
         \le\frac{2t}{1/2+t^2+B}\le4t .
$$
The first denominator is positive and the first comparison uses $1/2+t^2+B\ge2t$ for $t^2\le B$. For $t<\sqrt L$ the conclusion is immediate. The consequence at $t=\Lambda_D$ for $D>1$ prime to six concerns the mixed threshold at $3^lD$. By weighted pivots (3) and paired four (1) it equals $R(t)$ for crossed and actual counts respectively. This does not give a new numeric density without controlling $L,a,\lambda$.

## 2. Two completions

In dimension $k\ge2$ abbreviate the ordinary independent fraction of $P_k$ by $a$, the maximum of the squared fibre mean by $L$, and the independence fraction of the low graph by $\lambda$. For this section and §3 these are **finite** parameters. The low graph has vertices $v=(r,z+3Z_k)$, required row difference nonzero modulo three, and the prescribed centre change modulo $3Z_k$. It has the independence fraction of the field graph in the same dimension, by projection and the uniform random lifting of field rows. Hence $\lambda\le2/9$ by the plane calculation in ternary descent §6. All three graphs used for the maxima are transitive under horizontal translations with the appropriate centre. The low graph and the projected fibre walk are compatible under these translations.

Take disjoint $X,T$ with $X$ independent and no $X$ to $T$ edge. At a low vertex set
$$
     x=h_X,\quad u=h_T,\quad w=1-u,\quad y=w-x,\quad
                       r=x/w\ (w>0),
$$
using zero for $r$ when $w=0$. From now on $r$ is this fraction. Put $W=\mathbb E w$ and $F(t)=\mathbb E(x+t u)^2$. Uniformly translate an ordinary maximum independent set $O$ and take $X\cup(T\cap O)$. Independence gives
$$
                          \mathbb E x\le aW.                       \tag{4}
$$
If instead $O$ maximizes the squared moment and has ordinary density $\mu$, the same argument gives the stronger comparison
$$
            L\ \ge\ \mathbb E x^2+2\mu\mathbb E xu+L\mathbb E u^2.  \tag{5}
$$
To justify the last term first condition on the translated low vertex corresponding to $v$. The remaining uniform high translation makes the expected fibre overlap $u(v) h_O(v')$. Apply Jensen before averaging $v'$, which is uniform for each $v$.

There is also a completion preserving the conditional ratios. Draw an ordered uniform permutation of the translations by $3Z_k$ in the centre. Use this same order for every full vertex. Read a vertex under these translations until the first occurrence outside $T$, accepting precisely for $X$, and reject if there is no such occurrence. If adjacent vertices were both accepted, at the earlier accepting time the other would have to be in $T$ or $X$, which is forbidden. Thus the output is independent. At any vertex the acceptance probability is $r$ by the uniform order. Consequently
$$
                         \mathbb E r\le a,\qquad
                         \mathbb E r^2\le L.                       \tag{6}
$$
This common permutation matters. Independent orders at the two ends of an edge do not justify the same conclusion. Equation (6) alone does not give the needed comparison on weighting by $w$.

## 3. Low-vertex rounding with the original weights

On every low edge $v,v'$ we have $x(v)\le y(v')$ and $x(v')\le y(v)$ by the full matching of the vertical fibres. Thus
$$
            g=x+u/2,\qquad g(v)+g(v')\le1,\qquad
                        2g-1=w(2r-1).
$$
For $s\in(1/2,1)$ take all vertices with $g>s$ and on $1-s\le g\le s$ use a uniform translate of a maximum low independent set. This is independent. Integrating over uniform $s$ gives
$$
       \mathbb E(2g-1)_++2\lambda\mathbb E\min(g,1-g)\le\lambda .
$$
Writing $m_r=\min(r,1-r)$ gives
$$
          \mathbb E w m_r\ge
             (\mathbb E x-\lambda W)_+/(1-2\lambda).
$$
By (4), monotonicity of $B_\lambda$ and $r^2+m_r(1/2-m_r)=r-m_r/2$,
$$
         \mathbb E w\big(r^2+m_r(1/2-m_r)\big)\le B W,
         \qquad B=B_\lambda(a).                                   \tag{7}
$$
The zero case $W=0$ is immediate. In particular with $T$ empty for the moment maximizer in (5), $L\le B_\lambda(\mu)$, so $\mu\ge\nu$.

Write $C=\mathbb E xu$. Since $x+t u=w r+u t$,
$$
  F(t)-t^2\le (B-t^2)W
              -\mathbb E w\{m_r(1/2-m_r)+u(r-t)^2\}
           \le (B-t^2)W-2(1/2-t)^2 C.                             \tag{8}
$$
For the second inequality bound the braces from below by $u$ times $m_r(1/2-m_r)+(r-t)^2$. Subtracting $2(1/2-t)^2r$ from this last expression gives $t^2(1-2r)$ on $r\le1/2$ and $(1-2t^2)(r-1/2)$ on $r\ge1/2$. This works for $0\le t\le1/2$. The first inequality works for all $t$ and already yields (1).

For $D=t^2-L\ge0$, (5) gives a second inequality
$$
         F(t)-t^2\le -D W+(2(t-\nu)-D)C .                         \tag{9}
$$
Here $1-\mathbb E u^2=W+\mathbb E wu\ge W+C$. If $B>t^2\ge L$ and $F(t)>t^2$, the two bounds force
$$
                 (B-t^2)(2(t-\nu)-D)>2(1/2-t)^2D .
$$
Indeed $W>0$, $C>0$ and the coefficient of $C$ in (9) is positive. Rearrangement gives precisely failure of (2). The values $t$ needed are below $1/2$ whenever $B<1/4$. For the limit $a\le1/4$ by the elementary spectral estimate of ternary descent §4, and $B<1/4$ since $\lambda\le2/9$. In applying (8)–(9) one can first pass to a subsequence of optimizing masks with $C,W$ convergent, and then use the same algebra on the limits. This proves §1, including the equality case of (2). At $t=\sqrt B$, if $B>L$ the slack in (2) is $2(B-L)(1/2-\sqrt B)^2>0$.

## 4. Checks

[Exact local tests](check_weighted_rounding.py) checked 861 scalar cases of (7)–(8), and all 216 allowed pairs of three-point fibre labelings over a matching. All 1,296 common permutations worked. In 30 pairs independent orders would have positive probability of an edge. 

[Finite search](check_weighted_graphs.cpp) tested the stronger conjecture $R(\sqrt L)=L$ on the analogous problems for symmetric nonempty cyclic Cayley connection sets of composite order through 30, with all partitions into cosets of nontrivial proper subgroups. These are comparison graphs and need not have the same low graph or matching structure. Set $T$ to the full complement of the closed neighbourhood of $X$ by monotonicity. Translation makes it enough to enumerate nonempty $X$ through zero. Cases with zero cross term follow by (5), which only needs compatible transitivity and uniform fibre translation. For the other cases clear denominators, check the sign and compare integer squares. There were 78,969 graphs, 337,488 fibre systems, 291,038,383 rooted independent sets and 232,321,753 positive cross terms. No violation occurred. Of 14,033,444 ties none had $a^2<L<a$. The parameter here called $a$ is the ordinary largest independent fraction. This does not decide the conjecture.
