# Products on a matching under the length-three hypothesis

[PROOF, provisional hand argument] Work with the one-colour half hypotheses of [defect cover](defect-cover.md), assuming $K_3^Y=o(1)$ only. We obtain the distribution of an entire Gram matrix on the $X$-matching in terms of its column means. The same result holds on the $Z$-matching by interchanging $X,Z$. The output part $Y$ is unchanged throughout.

## 1. Conditional Gram identity

For $e=(i,b,t)$ let $u_e(x)=f(x,b)g(x,t)$, and put
$$
 m_i(j)=\frac2n\sum_{e:\,e_X=i}u_e(j),\qquad C(e,e')=\mathbb E_x u_e(x)u_{e'}(x).
$$
Thus $m_i(j)$ is $d_{ij}$ of [reverse words §5](../reverse-words.md) with $X$ as the label part. It lies in $[-2,2]$, with excess beyond $[-1,1]$ tending to zero in mean by degree concentration. We have $m_i(j)+m_j(i)=o_{L^1}(1)$ by that note. Equivalently, if $M_v$ is the partial matching from $X$ to $Y$ at $v$,
$$
 m_i(j)=\frac4n\sum_{v:G(i,v)G(j,v)=1} f(j,M_v i)+o_{L^1(i,j)}(1)
       =\frac4n\sum_{y:F(i,y)F(j,y)=1} g(j,L(i,y))+o_{L^1(i,j)}(1).
                                                                    \tag{1}
$$
Indeed expand $g=2G-1$ or $f=2F-1$ on the matching at $i$ and use the cut estimate on its endpoint set. The angle at $v$ gives skew from the first expression.

Take $e=(i,b,t), e'=(i,s,c)$ and orient them by requiring the cross $(j,s,t)\in E$. This orientation is unique on all but $o(n^3)$ pairs if one is free to interchange $e,e'$. Then
$$
                        C(e,e')=m_j(i)+o_{L^1}(1).                \tag{2}
$$
Here and below the mean is over the indicated ordered records. Each of $(i,j,t)$ and any three of $(b,s,t,c)$ has atoms $O(n^{-3})$. To see the latter, two given endpoints of one of $e,e'$ determine $i$ and then the known endpoint of the other determines its partner. Also the records number $(1/8+o(1))n^3$.

Use the $t$-matching and take another edge $(k,y,t)$ with $F(i,y)F(j,y)=1$. This gives the transitive triple $i\to j\to k,\ i\to k$, where $x\to p$ denotes $F(x,M_t p)=1$. Apply [reverse words (6)](../reverse-words.md) to
$$
             (k,y,t),\quad (j,s,t),\quad (j,y,L(j,y))
        \qquad\text{and the test }(i,s,c).
$$
We obtain
$$
                         g(k,c)=g(i,L(j,y)).                      \tag{3}
$$
Indeed the outer pairs of this triangle are absent by the three angle tests apart from $o(n^3)$ triangles, each with at most $n$ choices of $i$. The extra test satisfies $F(i,y)=1$. The record in (6) recovers all four parameters, including $b=M_t i$. Thus (3) costs $o(n^4)$ exceptions in total.

Sum (3) at each base record with weight $8/n$. On the right sum over $y$ with $F(i,y)F(j,y)H(y,t)=1$. At fixed $i,j$ remove the $H(y,t)$ factor at cost $o_{L^1}(1)$, replacing it by $1/2$ by cut discrepancy averaged in $t$, and use (1) to obtain $m_j(i)$. On the left sum over $k$ with $G(k,t)=1$ and $F(k,b)=F(k,s)=0$ by the two flips at $t$. An exceptional angle leaves at most $n$ choices of the third index on that matching. The resulting sum is
$$
            \mathbb E_k(1+g(k,t))(1-f(k,b))(1-f(k,s))g(k,c).
$$
Only the term using all four factors survives in the mean over records. For each lower term, the at most three endpoints used are diffuse, and the cut bound on $g(k,c)$ applies after fixing the others. The surviving term is exactly $C(e,e')$. This proves (2). Note the sign: the result is $-m_i(j)$, since the two edges meeting at $i$ have a cross labelled by $j$.

## 2. Distribution at a single edge

For any bounded Lipschitz $\psi$ on $[-2,2]$, at a uniform edge $e$ with $i=e_X$,
$$
 \frac2n\sum_{e':\,e'_X=i}\psi(C(e,e'))
     =\mathbb E_j (1-u_e(j))\psi(-m_i(j))+o_{L^1(e)}(1).           \tag{4}
$$
Indeed, for fixed $e=(i,b,t)$ each other edge $e'=(i,s,c)$ has a unique positive cross except for a negligible total fraction. If it is $(j,s,t)$, then $G(j,t)=1$, $F(j,b)=0$ up to the angle error at $t$. Conversely a $j$ of this kind gives $s=M_t j$ and then $c=L(i,s)$ by the angle flip at $t$. An occupied cross of the other type gives exactly the case $G(j,t)=0$, $F(j,b)=1$ by the angle at $b$. Each error lifts at most a bounded number of times since every additional edge in the reconstruction is specified by a pair. This identifies the partners with the negative entries of $u_e$, and (2) gives (4).

Average (4) over the matching at $i$ to get, in $L^1(i)$,
$$
 \frac4{n^2}\sum_{e,e':\,e_X=e'_X=i}\psi(C(e,e'))
    =\mathbb E_j(1-m_i(j))\psi(-m_i(j))+o_{L^1(i)}(1).            \tag{5}
$$
In the global law of two uniform edges at a uniform label, discarding empty labels, for every fixed $l\ge1$,
$$
       \mathbb E C^{2l-1}=\mathbb E C^{2l}+o(1)
            =\mathbb E_{i,j}m_i(j)^{2l}+o(1).                    \tag{6}
$$
This uses the skew of $m$ and the mean degree estimate. In particular vanishing mean square of $m$ is equivalent to vanishing mean square of the Gram entries, or to vanishing normalized operator norm of the matrix $(u_e(x))_{e_X=i,x\in X}$ in probability over $i$. For the last equivalence normalize the counting measures to probability, then the Gram second moment is the sum of fourth powers of the singular values and their squared sum is one.

This result does not yet show that the length-three assumption is impossible. In particular (6) permits negative Gram entries. Replacing the first moment by an absolute moment would not be justified.

## 3. No extreme bias in either input part

Under $K_3^Y=o(1)$,
$$
 \lim_{\epsilon\downarrow0}\limsup_n
        \Pr_{i,j\in X}(|m_i(j)|\ge1-\epsilon)=0.                  \tag{7}
$$
This holds on $Z$ as well. Indeed, the same statement for $|C|$ follows from the localized product obstruction [product columns §1](../product-columns.md) at the label part $X$. If a positive fraction of ordered pairs at the same label had $|C|=1-o(1)$, a projective ball about one edge per label would contain a positive fraction of all edges, using the bound $n$ on the number of possible centres per label. For any fixed even Lipschitz test $\psi$, nonnegative and supported near $\{-1,+1\}$, (5) and skew show
$\mathbb E\psi(C)=\mathbb E\psi(m_i(j))+o(1)$. Choose the test equal to one for $|x|\ge1-\epsilon$ and zero for $|x|\le1-2\epsilon$ on $[-2,2]$. This proves (7).

The overlay of two typical $X$-matchings thus has a linear number of three-edge paths of **each** order in the iterated lower-tail sense. The central counts in the two orders are $n(1\pm m_i(j))/8+o_{L^1}(n)$ by [reverse words §5](../reverse-words.md). This is separate from knowing their sum. In particular the second moment cannot concentrate its entire positive contribution in an exceptional near-extreme set.

If two different output parts have vanishing $K_3$, (7) holds in all three parts. For every such vanishing output part $P$, with normalized operator norm $\gamma$ of the sign matrix on the other two parts, the triangle multiplicity $m(a,b,c)$ satisfies
$$
          \lim_{\lambda\downarrow0}\limsup_n
             \Pr_\tau(m(a,b,c)\le\lambda/\gamma^2)=0.              \tag{8}
$$
In fact the test $Q_P$ of [reverse words §8](../reverse-words.md) stays away from zero in probability by its (15) and (7) here on $P$. The pair of indices tested in (15) has atoms $O(n^{-2})$ since a pair admits at most $n$ triangles. On the event in (8) the unnormalized second moment of $Q_P$ is at most $(32+o(1))\lambda$ by (16) there, summing over the outer triples with their weights. This proves (8) with no separation hypothesis. The single-output case still permits extreme indices in the output part itself.

