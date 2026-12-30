# Making a repeated comparison produce two occupied crosses

[PROOF, local, provisional] Continue in the one-colour half regime with $K_3^Y=o(1)$. Write $N$ for the number of actual four-edge sets on at most seven points and $q=N/n^3$. Write $D(J)=\sum_i\sigma_i(J)^4$ in normalized conventions. Unlike the failed-angle fraction $\Delta_Y$ of [concentrated pairs](concentrated-pairs.md), $q$ need not account for a pair of missing crosses. Both $q$ and the three fourth sums tend to zero in this regime.

## 1. Statements

Put $a=q+D(f)+D(g)$. Then at a uniform triangle
$$
      \lim_{\lambda\downarrow0}\limsup_n
           \Pr_\tau(m(a_{\rm out},b,c)\,a\le\lambda)=0.            \tag{1}
$$
In particular, suppose the first partner condition of [two preimages](two-preimages.md) holds on columns of $f$ with scale $L\ge1$. If $L(D(f)+D(g))=o(1)$, then along a sequence with $K_3^Y=o(1)$,
$$
                           N=\Omega(n^3/L).                       \tag{2}
$$
This has no extra rate requirement on $\Delta_Y$ or $D(h)$. For instance
$$
         nD(f)(D(f)+D(g))=o(1)\quad\Longrightarrow\quad
                          N=\Omega(n^2/D(f)) .                   \tag{3}
$$
Equivalently, if the fourth-sum hypothesis in (3) holds and $N=o(n^2/D(f))$, then $\liminf K_3^Y>0$. There is a dual result interchanging $f,h^\top$.

## 2. One potentially concentrated comparison

It suffices for (1) to exclude positive mass with $m\le M=M_n$ whenever $M\ge1$ and $Ma=o(1)$. Use [concentrated pairs §3](concentrated-pairs.md) through the construction of the dense labelled graph. Only $MD(g)=o(1)$ is needed up to that point. Namely, truncate $g$ to normalized operator norm $o(1/\sqrt M)$ up to $o(1)$ normalized Frobenius error to get $Q_Y=o(1)$ in mean absolute error on the event. The active test at each triangle then yields a fixed $b$, a set $A=\{p:F(p,b)=1\}$ with $|A|=n/2+o(n)$ and $\Omega(n^2)$ records $(a_{\rm out},s,c)$ satisfying
$$
            g(x,c)=g(a_{\rm out},L(x,b)) f(x,s) \qquad(x\in A)     \tag{4}
$$
outside $o(n)$ positions at a common tolerance. For brevity write $r=a_{\rm out}$. The pair $r,s$ determines $c$, the pair $s,c$ determines $r$ and the pair $r,c$ determines at most $M$ choices of $s$.

Take a uniform ordered rectangle with two rows $r,r'$ and two indices $s,s'$, allowing repetitions. Its labels in row order will be written
$$
                   \begin{pmatrix}c_0&c_1\\c_2&c_3\end{pmatrix}.
$$
There are $\Omega(n^4)$ rectangles. Each label has atoms $O(1/n)$. Its root $c_0$ with either $c_2$ or $c_3$ has pair atoms $O(1/n^2)$, whereas $c_0,c_1$ have atoms $O(M/n^2)$. In addition the triple $c_0,s,s'$ has atoms $O(1/n^3)$ since $c_0,s$ fixes $r$ and only $r'$ remains free.

Glue two such rectangles independently at $c_0=\tilde c_0$ with weight $n$ on equal roots and zero otherwise. The total weight is bounded, as are both marginals with respect to the original law. Call a label $c$ active at a fresh uniform $y$ if $T_y c$ exists in $A$, where $T_y$ maps symbols to rows in the actual $y$-matching. The glued mass with all labels active is bounded below. Indeed the active subgraph has positive mean density by the cut bound on $G$ at $A$ and the $O(n)$ occurrences of a label. The rectangle count is bounded below in mean by convexity, then apply Cauchy–Schwarz at the common root and $y$ as in [row relations §1](row-relations.md).

Except at the designated root pair and the pair $c_1,\tilde c_1$, every comparison between the two lists has diffuse pair law **provided the root is not one of its entries**. This follows by bounding one root-pair atom by $O(1/n^2)$ and summing the other using its singleton bound. A comparison involving the root and $c_1$ or $\tilde c_1$ can itself be concentrated. We next make explicit how these comparisons are handled.


At fixed $c_0,y$ partition the active rectangles into two classes by
$$
                   g(T_y c_0,c_1)g(T_y c_1,c_0).
$$
Keep the glued pairs in the same class. At least half the joint active mass remains by the sum-of-squares inequality. The two comparisons involving the root and either $c_1$ or $\tilde c_1$ now cancel in the product. The designated root comparison is a square. The twelve remaining comparisons other than $(c_1,\tilde c_1)$ have diffuse pair laws, including the ones involving the root and the second row. Each has sign $-1$ apart from negligible mass by the angle condition with independent $y$. The product of all sixteen comparisons is $+1$ up to negligible mass: multiply (4) around each rectangle and test at the matched row of each opposite position. Given the two rectangles, any prescribed test row has at most one possible $y$ for a fixed label. We obtain on the retained sample
$$
                     g(T_y c_1,\tilde c_1)=g(T_y\tilde c_1,c_1)    \tag{5}
$$
apart from negligible mass. All restrictions have been imposed without renormalizing.

## 3. Balance on the two classes

We claim the integral of the left sign of (5) over retained pairs is $o(1)$. Write $x=T_y c_1$. By (4) twice on the first row of the second rectangle, outside negligible mass as above,
$$
             g(x,\tilde c_1)=g(x,c_0) f(x,\tilde s)f(x,\tilde s').  \tag{6}
$$
At each fixed $y,c_0$ and bit class use on **each** rectangle the measure $n$ times the original rectangle law restricted to that root, activity and class. The product of these measures averaged uniformly in the root gives exactly the desired weighted gluing at that $y$ and class. The two measures have bounded mass. On the first side each $x$ has mass $O(M/n)$ by injectivity at $y$ and the $c_0,c_1$ bound. On the second side $(\tilde s,\tilde s')$ has mass $O(1/n^2)$ by the triple bound. These estimates do not require any lower bound on the mass of a particular class.

Use the rectangular kernel
$$
                P(x;s,s')=f(x,s)f(x,s')
$$
on uniform spaces. The normalized Gram kernel $PP^*$ has entries $\langle f^x,f^{x'}\rangle^2$, nonnegative with mean $D(f)$. For any fixed $\delta>0$ discard at most $\delta n$ rows so the remaining row means are at most $D(f)/\delta$. The contribution of these discarded rows to (6), averaged over the roots, classes and $y$, is $O(\delta)$ by injectivity of $y\mapsto T_y c_1$ on its domain and bounded total unconditioned glued mass. On the retained rows, with zeros elsewhere, the operator norm of $P$ is at most $\sqrt{D(f)/\delta}$ by the maximum row sum of the symmetric nonnegative Gram kernel. The signed density of $x$ with the factor $g(x,c_0)$ has normalized $L^2$ norm $O(\sqrt M)$, and the density of the pair on the second side has norm $O(1)$. Thus the remaining integral is $O(\sqrt{MD(f)/\delta})=o(1)$ for fixed $\delta$. Sending $\delta$ to zero proves the claim.

The retained mass is bounded below. By (5) and the claim a positive mass has both crosses **occupied**. The pair $c_1,\tilde c_1$ has atoms $O(M/n^2)$ in the original gluing by the one-factor estimate of [concentrated pairs §2](concentrated-pairs.md). Its diagonal costs $O(M/n)=o(1)$ since $D(f)\ge1/n$. At independent $y$ every ordered angle with distinct symbols and both crosses occupied gives a configuration, and a configuration specifies only boundedly many such angles. Therefore the positive mass costs at most $O(MN/n^3)=o(1)$, a contradiction. This proves (1).

## 4. Returning to the original configuration count

For (2), suppose on a subsequence $LN/n^3=o(1)$. Then (1) gives $m/L\to\infty$ in probability. The partner bound implies active agreement by [concentrated pairs §4](concentrated-pairs.md). The same bound with $LD(g)=o(1)$ gives the column-product dichotomy at [synchronization (2)](synchronization.md). Thus [synchronization §§1–3](synchronization.md) supplies both signed permutations and switches on a linear set of labels. Now [paired switches §6](../paired-switches.md) applied on the dual side, with the $f$-column near-duplicate bound at scale $L$, gives $N=\Omega(n^3/L)$, contradicting this subsequence. Taking $L=nD(f)$ gives (3). These statements concern the vanishing length-three regime only. They are not an unconditional lower bound on $N$ in the half regime.

