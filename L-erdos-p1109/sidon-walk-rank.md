# A weighted walk bound and its application to every squarefree-sum set

> **Stronger global form.** Under the full hypothesis including doubles, [the odd-prime surplus](sidon-odd-surplus.md) allows the dyadic population parameter to be the size of the whole set throughout, with adjusted absolute constants.

Local proof. The weight $\log p$ at a marked edge and normalization at each vertex remove the need for uniform degrees. This gives many independent square classes **after** allowing arbitrary endpoint factors. The rank statements are unconditional. They are necessary conditions, with no bound here excluding the predicted ranks for unrestricted integer sets.

## 1. Weighted walks

Let a finite bipartite multigraph on $n$ nonisolated vertices have positive edge weights $w_e$, weighted degrees $d_i$ and total vertex mass $V=\sum_i d_i$. Each edge has a positive integer label $a_e$ and a marked prime $p_e$ to odd valuation in $a_e$. Only the coordinates in a chosen set of primes $\mathcal R$ need be kept, provided they include every mark. Write $c_e\in\mathbb F_2^{\mathcal R}$ for the parity vector of those valuations.

For a step from $i$ to a neighbour along $e$, give it probability $w_e/d_i$. Suppose the total transition probability to any single neighbour is at most $\mu$. Also assume, for any vertex $i$ and any edge label $a$ elsewhere or here,
$$
 \frac1{d_i}\sum_{e\ni i:\ p_e\mid a} w_e\le\lambda .
 \tag{1}
$$
In a closed walk of length $2s$ define the weight to be the product of the $2s$ transition probabilities, with arbitrary root, no initial probability. Let $Z$ sum these weights over all rooted oriented closed walks with $\sum c_e=0$. For every integer $s\ge2$,
$$
 \boxed{ Z\le 4s\,n\mu\, \binom{2s-1}{s-1}(2s\lambda)^{s-1}. } \tag{2}
$$

As in [the marked-walk count](sidon-marked-walks.md), each position points to another whose label its mark divides. Reserve a position of indegree at most one for closure. In a suitable direction along the remaining path at least $s-1$ arrows point from a later position to an earlier one. The weight is unchanged under reversal and rotation since it is $\prod w_e/\prod d_i$ over the visited edges and vertices counted with multiplicity. There are at most $4s$ choices for the change of root and direction. Choose $s-1$ later positions in the path. At each, it suffices to require the mark to divide *some* earlier label, at transition cost at most $2s\lambda$. Other steps cost one. Closure costs $\mu$. This proves (2). It is important here to count the constrained positions only, without paying for a whole arrow map when $s$ grows.

## 2. Rank after removing vertex factors

For an open length-$s$ path $\gamma$ from $i$ to $j$ put
$$
 W(\gamma)=\prod_{\{u,v\}=e\in\gamma}\frac{w_e}{\sqrt{d_ud_v}} .
$$
Let $P_{ij}(c)$ be the sum of these weights on paths of parity vector $c$, and $P_{ij}$ the sum over all vectors. The closed-walk identity gives $\sum_{ijc}P_{ij}(c)^2=Z$. The normalized adjacency matrix has eigenvector $v=(\sqrt{d_i})_i$ of eigenvalue one, so $\sum_{ij}v_iv_jP_{ij}=V$.

If each endpoint pair is allowed a list $\mathcal C_{ij}$ of at most $h$ vectors, Cauchy–Schwarz gives
$$
 \frac1V\sum_{ij}v_iv_j\sum_{c\in\mathcal C_{ij}}P_{ij}(c)\le\sqrt{h Z}.
 \tag{3}
$$
The left side is precisely coverage probability for the walk from the stationary distribution $d_i/V$. In particular, if for some arbitrary vertex vectors $b_i$ all $c_e+b_i+b_j$ lie in a space of dimension $r$ for $e=ij$, then every path is covered with $h=2^r$. Hence
$$
 r\ge\log_2(1/Z).
 \tag{4}
$$
One may take $r$ to be the dimension of the span of all cycle vectors in the graph: given a spanning forest, use the path from the tree root to $i$ to define $b_i$. Then the adjusted labels on the non-tree edges are fundamental cycle vectors, and the tree labels vanish.

A useful parameter form follows. Suppose $\lambda\le1/R$ with $R$ sufficiently large. Taking $s=\lfloor R/64\rfloor$ yields $Z\le n\mu\exp(-cR)$ for an absolute $c>0$ (use $\binom{2s-1}{s-1}\le2^{2s-1}$). Thus the cycle rank is $\gg R$ as soon as $R\ge C\log(2n\mu)$ for a sufficiently large absolute $C$. The same length can be chosen even by taking a preceding even integer.

## 3. Actual dyadic populations

Let $A\subseteq[1,N]$ be a true squarefree-sum set, including doubles, and take any $m\ge2$ distinct elements in one dyadic interval. Put $L=\log(2N)$. Then, when $m\ge C L\log(2L)$, the span over $\mathbb F_2$ of the parity vectors of the positive integers
$$
 (x+z)(x+z')(x'+z)(x'+z') \tag{5}
$$
for $x,x',z,z'$ in the block has dimension $\gg m/L$, **even keeping only primes larger than $c_0m$**, for some absolute $c_0>0$. This applies also to the values of any fixed subpopulation satisfying the size hypothesis. Over the whole set of size $M\ge C' L^2\log(2L)$ we obtain dimension $\gg M/L^2$ by taking a largest dyadic block.

Here is the construction. Start with the actual pair comparison from [the private-prime argument §2](sidon-private-primes.md):
$$
 \binom m2\log 3\le\sum_{p\ {\rm odd}}(S_p-D_p)\log p ,
$$
where $S_p,D_p$ count the unordered distinct pairs divisible on the sum or the difference respectively. For two opposite nonzero residue counts $a,b$ the contribution to $S_p-D_p$ is
$$
 ab-\binom a2-\binom b2
   =\frac{a+b-(a-b)^2}2\le\min(a,b).
$$
The zero class cancels. Hence a matching between the two sides at each opposite residue, of size the smaller count, dominates this contribution. Take all these matchings. Each vertex occurs at most once per prime. Discard primes $p\le c_0m$. The loss is at most $(m/2)\sum_{p\le c_0m}\log p$, less than half the displayed surplus for sufficiently small absolute $c_0$ and large $m$ by the prime number bound. In particular the remaining matchings have total weight $\gg m^2$ with edge weight $\log p$.

Put both orientations into a bipartite graph on two copies of the block. The label is $a_e=x+z$ and the mark is the prime that gave the matching. Multiple primes may give the same pair. Repeatedly delete vertices of current weighted degree below $\eta m$ with $\eta>0$ sufficiently small. Since at most $2m$ vertices are deleted and each lost edge is charged once, the remaining graph still has weight $\gg m^2$. The total weight between any two vertices is at most $\log(x+z)\le L$. Likewise at any vertex the weight of edges marked by divisors of **one prescribed label** $a$ is at most $\sum_{p\mid a}\log p\le L$, using the matching property at each prime. The assumed squarefreeness gives odd valuation at every mark. Thus one may take
$$
 \mu=\lambda=L/(\eta m),\qquad R=\eta m/L,\qquad
 n\mu\le 2L/\eta .
$$
Apply (4) and the displayed parameter form. The full bipartite graph on the two copies with every possible pair, including the doubles, contains the cycles of the pruned graph. The labels of two parallel edges are identical, and any even cycle in the full bipartite graph is a sum modulo two of four-cycles by inserting chords, or by fixing one base row and column. This proves (5). The use of two copies means that the four integers need not all be distinct. Only distinct rows and distinct columns are needed.

## 4. A quantitative sign consequence

Let $s$ be fixed and even, and let $\psi$ be as in [§3 of the marked-walk result](sidon-marked-walks.md), using full square classes for the sign test (the projected zero count bounds the full count). For the weighted graph of §1 and arbitrary fixed edge multipliers $|g_e|\le1$,
$$
 \frac1V\mathbb E\sup_{\alpha,\beta}
 \left|\sum_e w_e g_e\alpha(x_e)\beta(z_e)\psi(a_e)\right|
 \le(\sqrt Z+\sqrt\epsilon)^{1/s}. \tag{6}
$$
Use the Hermitian dilation with normalized entries $w_e g_e\psi(a_e)/\sqrt{d_id_j}$ and endpoint vectors of absolute values at most $v_i$. After taking path second moments the sum over $i,j$ is weighted by $v_iv_j$. The equal-class term is at most $V\sqrt Z$ by Cauchy–Schwarz, and the remaining term is at most $\sqrt\epsilon V$ by $\sum v_i v_j P_{ij}=V$. This proves (6).

In the dyadic graph (2) gives $Z\ll_s L(L/m)^{s-1}$. Thus whenever $m\ge L^{1+\delta}$ for fixed $\delta>0$, choose even $s>1+1/\delta$. The normalized bound in (6) is then $o(1)$ for quadratic characters at primes of size $L^k$, $k>2$, under quadratic GRH. The same proof with equal alternating products gives unconditional cancellation averaged over the characters of a prime or prime square at $Q/L\to\infty$ as in §6 of the companion result. The gap between these two kinds of tests matters. Neither requires that the matching edges have private primes.

## 5. What this does not bound

The graph in §3 is constructed from all prime factors of the same integer sums. Its marked primes can be large. In particular the statement does not force any of these witnesses to lie in a specified polylogarithmic band. Large cycle rank is compatible with a Sidon population. The point of the rank conclusion is that even the square-class labels after arbitrary multiplicative factors at each endpoint retain many independent directions. It does not assert a contradiction for the open problem.

## 6. A direct argument with two fixed columns

The rank assertion alone admits a stronger form with a smaller size threshold. Suppose $m\ge C L$. There is a set of at least $m/2$ columns $z$ in the block with the following simultaneous property. For **each** such $z$, **every** $c\in[1,N]\setminus\{z\}$ and **every** $u\in[1,N]$, consider the parity vectors, on primes above $c_1m$, of
$$
     (x+z)(x+c)(u+z)(u+c),\qquad x\text{ in the block}. \tag{7}
$$
Their rank is $\gg m/L$. For the rectangle conclusion it suffices to take $c,u$ in the block. The row set supplying a basis can depend on the comparison columns. In particular the threshold on $M$ in §3 for the full-set rank $\gg M/L^2$ can be reduced to $C' L^2$. No information about small test primes is needed here.

Here is a version allowing more columns and giving control over low-dimensional subspaces. Construct the matchings of §3 on a current subpopulation of size $m'\ge m/2$. As the total weight is $\gg(m')^2$, some column $z$ has weight $\gg m$ in these matchings. Record the matchings at $z$ and remove that column's integer from the subpopulation. Repeat until at least $m/2$ columns have been recorded. All recorded marks exceed $c_1m$, with $c_1=c_0/2$. For one recorded $z$, let $w_z(x)$ be the sum of $\log p$ over its marks at row $x$, zero off the recorded rows. Then
$$
 \sum_x w_z(x)\gg m,\qquad
 \sum_{x,p\ {\rm recorded\ at}\ (x,z):\,p\mid n}\log p\le\log|n|
 \quad (n\in\mathbb Z\setminus\{0\}).\tag{8}
$$
The second bound holds since any given prime marks at most one row at this column.

Choose any $a$ other columns $c_1',\ldots,c_a'$ in $[1,N]$ different from $z$, and put $F(x)=(x+z)\prod_{i=1}^a(x+c_i')$. For any affine subspace $E$ of dimension $r$ in the indicated parity coordinates,
$$
 \sum_{x:\ [F(x)]\in E} w_z(x)
   \le \big(a+(r+1)(a+1)\big)L . \tag{9}
$$
Here $[\,\cdot\,]$ means projected parity. If the selected rows are nonempty, take a basis of the **linear** span of their projected vectors among those vectors. It has at most $r+1$ members. Every prime occurring in any selected vector occurs in one of these basis vectors. Each recorded $p$ on such a row divides $x+z$ exactly once, so either it divides a nonzero $c_i'-z$ or it occurs in the vector. Apply (8) to the product of those differences and the at most $r+1$ basis values of $F$. This proves (9). With $a=1$, multiplying by the fixed factor $(u+z)(u+c)$ translates the whole set of parity vectors. Using (9) on that translate of the linear span proves (7) for sufficiently large $C$.

In particular, for a list of $h$ predicted classes the covered weight is $O_a(hL)$, with the same guarantee even if all the predicted classes lie in a space of dimension $h$ instead. For each column and each comparison one may choose the predictions independently. The larger transition thresholds in §§2–4 still apply if a conclusion about the **walk distribution** is wanted.
