# Both-absent angles forced by the exceptional triples

[PROOF, provisional hand proof for independent audit] We improve the first-order bounds for an arbitrary linear triple system near the symmetric threshold. Section 2 gives the numerical improvement with no use of the new endpoint $p=1$. Sections 3–4 use [dyadic angles](dyadic-angles.md) to prove a local statement about **full** vertex degrees. All error estimates are conditional on the existence of such a sequence. No sharpness is asserted.

## 1. Statement

Use $d=6|\mathcal H|/n^2$, $\partial=1/3-d>0$, $N$ for the number of four-edge sets on at most seven points and $t=\log^*(n/(1+N/n^2))$. Assume
$$
             \partial\to0,\qquad \log(1/\partial)=o(t).               \tag{1}
$$
In particular $N+n^2=o(\partial n^3)$. Fix any tripartition $X_1,X_2,X_3$ maximizing the number of crossing triples. Write $\sigma n^2$ for the number of noncrossing triples, $\Delta=\max_i\big||X_i|/n-1/3\big|$. Take $L$ from [exponential stability §5](exponential-stability.md). Put
$$
     \ell=|L|/n,\quad A_i=X_i\setminus L,\quad
      a_i=|A_i|/n=(1-\ell)/3+\alpha_i,\qquad \sum_i\alpha_i=0.
$$
We already know $\ell,\Delta,\sigma=O(\partial)$. Outside $L$ all but $o(\partial n^2)$ triples cross, and only $o(\partial n^2)$ crossing triples meet $L$. Each vertex of $L$ has triple degree at most $(1/12+o(1))n$ and all but $o(n)$ of its neighbours in a single part, uniformly on $L$.

Let $\sigma_i n^2$ count triples with one vertex in $L$ and the other two in $A_i$. These triples always fail to cross. Those with at least two vertices of $L$ cost $O(\ell^2 n^2)$ by linearity. Therefore
$$
             \sum_i\sigma_i=\sigma+o(\partial),\qquad
                         12\sigma\le\ell+o(\partial).                 \tag{2}
$$
We claim the three new inequalities
$$
       \boxed{\quad \alpha_i+2\ell/3\le\partial+6\sigma_i+
                                        o(\partial)\quad(i=1,2,3).\quad} \tag{3}
$$
In particular
$$
 \boxed{\quad
    \ell\le2\partial+o(\partial),\qquad
    \sigma\le\partial/6+o(\partial),\qquad
    \Delta\le2\partial+o(\partial).\quad}                              \tag{4}
$$
Indeed summing (3) gives $2\ell\le3\partial+6\sigma+o(\partial)$, so (2) gives the first two bounds. Reinserting $L$ gives
$$
 \begin{split}
      |X_i|/n-1/3 &\le \alpha_i+2\ell/3
           \le\partial+6\sigma_i+o(\partial),\\
      1/3-|X_i|/n &\le\ell/3+\alpha_j+\alpha_k
           \le 2\partial-\ell+6(\sigma_j+\sigma_k)+o(\partial)
           \le 2\partial-\ell/2+o(\partial).
 \end{split}
$$
Here and below $i,j,k$ are distinct. These improve the earlier coefficients $6,1/2,4$ respectively in [linear stability (8)](linear-stability.md).

## 2. Total count at each pivot

Let $E$ be the crossing table outside $L$ and put
$$
              m=|E|/n^2=1/18-\partial/6-\sigma+o(\partial).
$$
All three shadow densities are $1/2+O(\partial)$. At pivot part $A_i$ write $B_i,Q_i$ for the **counts** of ordered matched pairs with neither or both opposite crosses occupied in $E$. Use repetitions in $Q_i$. Equation (10) of [quadratic refinement](quadratic-refinement.md) gives
$$
      B_i\le \frac{a_i n^3}{2}\big(a_j a_k/2-m\big)
                                                +o(\partial n^3).     \tag{5}
$$
Indeed the signed degree products in that equation are bounded below by $-O(\partial^2)$ by the degree identities for unequal parts, and the signed triangle term is $O(\partial^{3/2})$ by (8) and the squared bounds there. Also $Q_i=O(n^2+N)$.

Let $J_j$ be the ordinary graph on $A_j$ formed by the pairs completed by a vertex of $L$. It has $\sigma_j n^2$ edges, maximum degree at most $|L|$ and a unique completion for each edge. At an ordered pair of distinct matching edges $(z,x,y),(z,x',y')$ with $z\in A_i,x,x'\in A_j,y,y'\in A_k$ mark the events $xx'\in J_j$ and $yy'\in J_k$.

* If either mark occurs and **either** cross $(x,y')$ or $(x',y)$ is occupied in $E$, the two matching edges, one exceptional completion and one cross completion form a counted four-set. They have five initial vertices and at most two new ones. The exceptional completion meets $L$, and the cross completion is distinct from both matching edges by linearity.
* If both marks occur, the two matching edges and the two exceptional completions already form a counted four-set. Their exceptional vertices may coincide. The two completions are distinct even then.

For each of these charges the four-set has at most twelve ordered choices for its first two edges. These determine the matching positions. Thus the sum of the two ordered mark counts is at most $B_i+O(N)$. This uses the **whole** system in the error term, even though (5) uses only $E$.

For the first mark its count is
$$
    \sum_{(x,x')\in J_j^{\rm ord}}\sum_{z\in A_i}
                       F_{ji}(x,z) F_{ji}(x',z)
        \ \ge\ \frac{a_i n}4\,2\sigma_j n^2-o(\partial n^3).           \tag{6}
$$
Here $F_{ji}$ is the crossing shadow in $E$. To verify the bound, use [exponential stability (3)–(4)](exponential-stability.md) on this table at scale $\partial$. The list has $O(\partial n^2)$ distinct ordered pairs, so replace both factors by the truncated models at cost $o(\partial n^3)$. Use $ab\ge (a+b)/2-1/4$ on $[0,1/2]^2$ and restore the linear terms. Each endpoint has load at most $\ell n=O(\partial n)$ and the total absolute degree error from $a_i n/2$ is $o(n^2)$ by the crossing degree bound. This proves (6).

Applying (6) also on $A_k$ gives
$$
  \frac{a_i n^3}2(\sigma_j+\sigma_k)-o(\partial n^3)
                   \le B_i \le
          \frac{a_i n^3}2(a_j a_k/2-m)+o(\partial n^3).
$$
Expand $a_j a_k/2=1/18-\ell/9-\alpha_i/6+O(\partial^2)$ and use (2). The result is (3).

## 3. A conditional bound at a crossing edge

Write $k_x$ for the crossing degree in $E$, $j_x$ for the degree in $J_j$ at $x\in A_j$, and $d_{\mathcal H}(x)$ for its full triple degree. Define
$$
               R_j(x)=d_{\mathcal H}(x)/n-a_j/2.
$$
For **independent uniform** $x\in A_j$ and $y\in A_k$ we claim
$$
             \boxed{\quad\mathbb E (R_j(x)+R_k(y))_+
                                             =o(\partial).\quad}       \tag{7}
$$
The correction to $k_x$ here is the whole missing degree, including the $J_j$ edges. In fact $d_{\mathcal H}(x)=k_x+j_x$ up to $o(\partial)$ in normalized mean absolute error after division by $n$, by the discarded counts of §1.

Use the following two consequences of [dyadic angles (2)](dyadic-angles.md) for the crossing table $E$.

1. For each sign $f_{ji}=2F_{ji}-1$ the mean over $x\in A_j$ of $(k_x/n-a_i/2)_+$ is $o(\partial)$. Take the partition with one class on $A_i$, predicting at $x$.
2. There is a bounded model $f^0_{ji}\in[-1,1]$ within normalized cut error $\partial^3$ of $f_{ji}$, with $\mathbb E(f^0_{ji})_+=o(\partial)$. Split row classes by witnessing rectangles as in dyadic angles §3. At most $2^{O(\partial^{-6})}$ classes suffice. Their iterated logarithm is $o(t)$, so dyadic angles applies. In particular for two such signs sharing a summed variable $w$, with different remaining variables $x,z$,
$$
          \mathbb E_{x,z}\big(\mathbb E_w f(x,w)g(z,w)\big)_-
                                                   =o(\partial).      \tag{8}
$$
To see this, test against an arbitrary $[0,1]$ mask in $x,z$. Fix $z$ for the first cut change, then $x$ for the second. The negative product of the models is bounded by the sum of their positive parts.

At a fixed crossing edge $e=(z,x,y)$ let $B_i(e),Q_i(e)$ count partners in its matching with the indicated status. Directly summing the two cross signs gives
$$
  2(B_i(e)-Q_i(e))=
  -\sum_{d\in A_k} F_{ik}(z,d) f_{jk}(x,d)
  -\sum_{p\in A_j} F_{ij}(z,p) f_{jk}(p,y).
$$
Expand the two indicators. Their product terms are bounded from below by (8) with mean negative error $o(\partial n)$ over actual $e$, since both $(z,x)$ and $(z,y)$ have bounded density in the full pair law. Hence
$$
   2 B_i(e)\le (a_k n/2-k_x)+(a_j n/2-k_y)+o_{L^1,+}(\partial n),     \tag{9}
$$
where this notation means that the positive part of the excess has mean $o(\partial n)$. The average of $Q_i(e)$ is $o(\partial n)$.

The two mark counts at $e$ are $\sum_{u\in J_j(x)} F_{ij}(z,u)$ and $\sum_{u\in J_k(y)} F_{ik}(z,u)$. The first equals $j_x/2$ with absolute error $o(\partial n)$ on average. For the upper error, at fixed $x$ test the set $J_j(x)$ against any set of $z$ by the model in item 2. The signed sum has positive excess $o(\partial n^2)$ uniformly, so the positive error in the formula averages to $o(\partial n)$ on uniform $x,z$. The signed error averages to $o(\partial n)$ by the maximum degree of $J_j$ and the $o(n^2)$ total absolute degree error on $A_j$. This also controls the negative error, and the transfer to actual edges uses the same bounded pair density. The other mark is identical in form.

The two charges of §2 show that $B_i(e)$ is at least the sum of the mark counts up to mean deficit $o(\partial n)$. Insert this in (9) to prove (7) on the law of crossing edges.

## 4. Removing the edge restriction and testing equality

By item 1, the bound $j_x\le\ell n$ and the $O(\partial)$ part imbalances, each $R_j$ can be capped above at $C\partial$ with $o(\partial)$ mean error for some fixed $C$. Do this on both parts, then cap below at $-C\partial$ without changing the positive sum test. For $r,s\in[-C\partial,C\partial]$,
$$
             (r+s)_+=\int_{-C\partial}^{C\partial}
                                   1_{r>u}1_{s>-u}\,du.
$$
The cut error of $F_{jk}$ from half is $o(1)$ in probability normalization by either of the model proofs and the density. Therefore the cost of replacing $F_{jk}$ by half in the capped test is $o(\partial)$. This proves (7) on independent vertices.

Write $\overline R_j=\mathbb E_{A_j} R_j$. Then
$$
 \overline R_j=\frac{m+2\sigma_j}{a_j}-a_j/2+o(\partial)
          =-\partial/2-3\sigma+6\sigma_j+\ell/3-\alpha_j+o(\partial).
$$
Thus the three mean inequalities in (7) give (3) again. At either endpoint
$\sigma=\partial/6+o(\partial)$ or $\ell=2\partial+o(\partial)$, both equalities hold by (2)–(3). The sum of the three means is $o(\partial)$ and each pair sum is at most $o(\partial)$. Hence all three means are $o(\partial)$. Jensen in (7) now gives
$$
           \mathbb E_{x\in A_j}\left|d_{\mathcal H}(x)/n-a_j/2\right|
                                                    =o(\partial)       \tag{10}
$$
for all three parts. Also all but $o(\partial n)$ exceptional vertices have degree $(1/12+o(1))n$ in the usual diagonal sense. This follows by saturation of the uniform degree upper bound on $L$.

For a uniform version, for each fixed $\eta>0$ there exist $\delta_\eta,C_\eta,c_\eta>0$ such that whenever $(1/3-d)_+\le\delta_\eta$,
$$
   \sigma\le(1/6+\eta)(1/3-d)_+ + C_\eta e^{-c_\eta t},\qquad
   \Delta\le(2+\eta)(1/3-d)_+ + C_\eta e^{-c_\eta t}.                \tag{11}
$$
For example if the first inequality failed for $C_\eta=j,c_\eta=1/j$, the earlier exponential stability bound would give $\sigma\to0$ provided the deficit tends to zero. To impose precisely this local scope, take the claim for $(1/3-d)_+\le\delta_\eta$ with some fixed $\delta_\eta>0$ and use $\delta_\eta=1/j$ in the contradiction. The exponential bound then forces $(1/3-d)_+\gg \sigma$ on the failure sequence, with the reverse comparison given by the alleged failure, so (1) holds. This contradicts (4). The same proof applies to $\Delta$. The restriction to small deficit is essential to the statement here. No existence of near-threshold examples is assumed.

The distribution of the exceptional pairs is treated in [sparse angles](sparse-angles.md), with stronger conclusions at the endpoints of (4) in [critical transport](critical-transport.md).

[DATA] [Finite checks](code/check_codex_exceptional_angles.py) passed 8,450 distinct ordered angles with 3,234 overlapping marks and 6,412 occupied-cross exceptions, 3,603 root expansions over 330 pivots and 140 rational first-order cases. The overlap and occupied-cross events need not be disjoint.
