# Predicting a sign at a pinned query

[PROOF, provisional hand proof] This argument uses only finite probability spaces. It quantifies the distinction between changing a sign at a query chosen with a pair of rows and changing it at an independent query. The two endpoints may be correlated. The query need not be independent of either endpoint.

## 1. The finite inequality

Let $(X,S)$ have joint law $P$ with the same marginal $p$ on both coordinates in a finite alphabet of size $n$. Let $\nu$ be a distribution on a query alphabet. For a Boolean test $b(x,q)$ write
$$
             e=\Pr_{P\times\nu}(b(X,q)\ne b(S,q)).
$$
Suppose $W$ is a subprobability on $(X,S,q)$ such that $W_{XS}\le P$ and
$$
             W_{Xq}(x,q),\ W_{Sq}(x,q)\le (D/n)\nu(q).            \tag{1}
$$
This is a domination only on the two indicated projections. Let $\tau$ be the mass under $W$ where the two bits differ. Use entropy in bits, binary entropy $h_2$ with the usual endpoint values, and mutual information $I_P(X;S)$. For every integer $l\ge1$ and $0<a\le1$,
$$
  \boxed{\quad \tau\le le+2a+\frac{D}{a}
              \left(\frac{I_P(X;S)}{l}+h_2(e)\right).\quad}       \tag{2}
$$
If both projections in (1) are instead bounded by $D p(x)\nu(q)$, omit $2a$ and take $a=1$. In particular, if $D$ stays bounded and $\tau$ stays bounded below by a positive constant, then
$$
                         e(1+I_P(X;S))\gg1.                       \tag{3}
$$

To prove this choose a library $Q_1,\ldots,Q_l$ of independent $\nu$ queries, independent of all variables being tested. Write $L$ for the library and $R_i=b(X,Q_i)$, $R=(R_1,\ldots,R_l)$, in the $P$ experiment. Given $S,L$ there is a prediction of each bit by $b(S,Q_i)$ with unconditional error $e$. The vector of error indicators recovers the whole word given these data, so
$$
          H(R\mid L)\le I_P(X;S)+H(R\mid S,L)
                      \le I_P(X;S)+l h_2(e).                      \tag{4}
$$
The information bound follows by the chain rule since $R$ is a function of $X,L$ and $L$ is independent. For a fresh query $Q$, let the predictor be the majority answer under $p$ among inputs with the specified word in $L$, with a fixed tie rule. The conditional entropy of $b(X,Q)$ given $L,R,Q$ is at most $H(R\mid L)/l$. Indeed the successive entropy increments in the word chain are nonincreasing by exchangeability and conditioning, and the fresh bit is the next increment. Future query identities in a chain term are independent and may be dropped. Since $h_2(t)\ge2\min(t,1-t)$, the predictor has mean error at most $H(R\mid L)/(2l)$ for an independent input and query with law $p\times\nu$.

Now use $W$ and the same independent random library. The chance of **any** discrepancy in the two library words is at most $le$ by $W_{XS}\le P$. When those words agree, both predictions at the pinned query are identical. Discard endpoints with $p(x)<a/n$ at loss at most $2a$ from the pair marginal. On what remains, (1) bounds each prediction error mass by $D/a$ times the independent error. This gives (2) using (4). The version with domination by $p$ needs no discarding. For (3), take $a$ a sufficiently small fixed constant, then $l$ a sufficiently large fixed multiple of $1+I_P(X;S)$ rounded up. If $e$ is already bounded below the result holds, and otherwise $h_2(e)$ can be made arbitrarily small. The remaining term $le$ must stay positive.

## 2. A sharp obstruction for these hypotheses

Take uniform $X$ on $m$ bits, $q$ a uniform coordinate, $S$ obtained by flipping just that bit, and $b(x,j)=x_j$. Take the full joint law for $W$ and its endpoint projection for $P$. The two projections in (1) are exact products, $\tau=1$, $e=1/m$ and $I_P(X;S)=m-\log_2 m$. Even positive semidefiniteness of the endpoint transition permits this order. With probability $1/2$ keep the same input instead, retaining $q$ independent in that branch. The lazy transition is positive semidefinite because the nonlazy one is a symmetric contraction. The pin can use just the flipped half, giving $\tau=1/2$, $e=1/(2m)$, and $I_P(X;S)=m-1-(\log_2 m)/2$. The lazy transition is a mixture of two iid draws from a uniformly chosen cube edge. This does not realize the page and matching constraints of a Latin table.

## 3. Application to actual pins

Use the notation of [transported overlap](transported-overlap.md). Let $A=J^X/n^4$ and $B=J^Y/n^4$ be the raw substochastic matrices. Let
$$
        m_X=n^{-1}\sum_{x,s}A(x,s),\quad
        P(x,s)=A(x,s)/(n m_X),\quad
        \nu(y,t)=B(y,t)/n .
$$
Work on a nonempty table, so $m_X\ge d^8>0$ by the rectangle lower bound. Put the remaining mass of $\nu$ on an extra query with constant answer. Use the sign $b(x,(y,t))=f(x,y)f(x,t)$ as a bit. Its independent disagreement probability is
$$
                      e=\eta(A,B)/m_X                             \tag{5}
$$
with the four-corner defect of [transported fourth §1](transported-fourth.md).

For each $(x,y,z)\in T$ assign the mass
$$
               \frac{G_7(s,y,z)}{n^5m_X}\,B(y,t)                  \tag{6}
$$
to $(x,s,(y,t))$. For this fixed record there is at most one $z$. This is $W$. Summing first in $t$, and then closing the $YZ$ input, gives $W_{XS}\le P$ by the exact Gram identity. At fixed $x,y$ there is at most one $z$ and $\sum_sG_7(s,y,z)\le n^3$. At fixed $s,y$ sum over $z$, with $x$ determined, to use $\sum_z G_7(s,y,z)\le n^3$. Thus **both** bounds (1) hold with $D=1/m_X$. These checks allow the query to depend on the pair, as required by the pin.

Define the scalar $r_X=\sum_{x,s}A(x,s)^2$. Then
$$
 I_P(X;S)\le \sum_{x,s}P(x,s)\log_2(n^2P(x,s))
             \le\log_2(r_X/m_X^2),
 \qquad r_X\le\min(K,D_7-1).                                     \tag{7}
$$
The first gap is twice the relative entropy of the marginal from uniform. The second bound is Jensen. The last bounds follow by trace and by Cauchy on the pin sum as in [transported rank §4](transported-rank.md). No maximum diagonal load is needed.

## 4. Why the actual query changes the answer

Use $v=\Delta+S_0+S_1,\ u=S_2+S_*$ and $S_7$ from [transported spectrum §1](transported-spectrum.md). Along any sequence with $v+u+S_7=o(1)$,
$$
                       \tau\gg1 .                                 \tag{8}
$$
In fact the weights before the factor $B(y,t)$ in (6) sum to one, and their $y$ marginal is bounded by $1/(n m_X)$. The row sum of $B$ is bounded below by an absolute positive constant outside $O(\sqrt v)n$ vertices by [transported overlap §4](transported-overlap.md). Hence $W$ has mass bounded below. On this same sampling the following hold apart from total error mass $O((\sqrt v+u+S_7)/m_X)$:
$$
 \begin{split}
         f(s,y)g(s,z)h(y,z)&=-1,\\
         f(s,t)g(s,z)h(t,z)&=-1,\\
         f(x,t)&=-h(t,z).
 \end{split}                                                     \tag{9}
$$
The first sign is the unshifted punctured test in [transported spectrum (3)](transported-spectrum.md), restricted to $H(y,z)=1$ and with the $t$ sum bounded by one. The second is exactly the shifted test (4) of transported overlap on that restriction. The third uses the zero-move opposite signs on $Y$ at the actual entry, since $n^{-5}\sum_s G_7(s,y,z)\le n^{-2}$. These are three marginal charges, without any conditional independence assertion. Now $h(y,z)=f(x,y)=1$. Multiplication gives $b(s,(y,t))=h(t,z)=-b(x,(y,t))$.

The independent error in (5) is $O((\sqrt v+u)/m_X)$ by transported overlap §2. Combining (3),(5),(8) gives the finite alternative
$$
             \boxed{\quad 1\ll S_7+(1+I_P(X;S))(\sqrt v+u).\quad} \tag{10}
$$
Indeed failure on a sequence forces the small errors needed in (8) and $d\ge1/3$ eventually, contradicting (3). The argument works in every ordering. In particular only the smallest endpoint mutual information is needed on the right, with the maxima in the raw tests unchanged.
