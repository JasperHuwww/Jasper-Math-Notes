# Repeated rectangles at a cut of the label set

[PROOF, provisional hand proof for review] This addresses the bipartite obstruction in [pair centres §10](pair-centres.md). In the unsigned problem we can prescribe arbitrary dense edge marks at one endpoint of the allowed pairs. In the signed problem we get an analogous test on labels. In the complete bipartite case two successive cut replacements impose a parity constraint on the repeated rectangles. The two rectangle requirements alone are compatible, as shown in §5.

## 1. One marked edge of a triangle

Let $E$ be any partial Latin square on three parts $X,Y,Z$ of order $n$. As in [prism overlap §1](../prism-overlap.md), write $\nu_E=\mathcal N_E/n^5$ for the normalized number of ordered pairs of ordered rectangles with the same four entries, allowing repetitions. This count is independent of the entry axis. For any family of distinct triangles
$$
                 (a,s,t),(r,b,t),(r,s,c)
$$
write $m_0(a,b,c)$ for the number of retained representations at the outer triple. Suppose that a **specified one** of the three edges of every triangle lies in a fixed mark $B\subset E$. Then
$$
           \boxed{\quad \left(n^{-4}\sum m_0^2\right)^4
                                   \le \nu_B\nu_E .\quad}         \tag{1}
$$
This has no half or missing-pair hypothesis. To see it, permute the axes so the designated edge is $(a,s,t)$, the one containing the outer vertex in $X$. This preserves the moment. For ordered pairs of representations use the matrices $W_E,L_E,V_B$ of prism overlap (3). Explicitly the common row $a$ in $V_B$ has both edges $(a,s,t),(a,j,u)$ in $B$. The comparisons on the other two edges use $E$. Hence, with unnormalized Frobenius norms,
$$
  (\sum m_0^2)^2\le\|W_E\|_F^2\|L_E^\top V_B\|_F^2
       \le n^3\|L_E L_E^\top\|_F\|V_B V_B^\top\|_F
       =n^3\sqrt{\mathcal N_E\mathcal N_B}.
$$
This proves (1). When only membership of some edge is known one may split into three lists by choosing a designated edge. The restriction need not hold on any other edge.

## 2. A necessary condition at every dense edge mark

Use $|E|=(1/2+o(1))n^2$, $N=O(n^2)$ and the definitions of $K_3(b,s)$ and $K_\sigma(b,s)$ in [pair centres §1](pair-centres.md). Suppose $D\subset Y^2$ is a symmetric graph and
$$
                   \mathbb E_{b,s}1_D(b,s)K_3(b,s)=o(1).
$$
For any fixed $\delta>0$ put $S_\delta=\{b:\deg_D(b)\ge\delta n\}$. Every $B\subseteq E$ of size $\Omega(n^2)$ supported on labels in $S_\delta$ satisfies
$$
                             \liminf_n \nu_B>0 .                  \tag{2}
$$
In particular this does not just count overlaps on the union of the two label classes of a bipartite graph.

For each $b$ the mean over $t$ of the absolute difference between $\sum_{s\in D_b}H(s,t)$ and $|D_b|/2$ is $o(n)$ uniformly by cut. Thus there are at least $\delta n|B|/2-o(n^3)$ choices of
$$
                 (x,b,t)\in B,\qquad s\in D_b,\quad T_s t
                  \text{ defined}.
$$
Distinct labels at $t$ orient uniquely into a triangle with three outer holes apart from $o(n^3)$ exceptions. In particular any other failed hole determines an exceptional angle and its occupied crossing edge, with bounded multiplicity. After fixing one of the two orientations, a positive family of distinct graph triangles has a specified edge in $B$. By [pair centres §4](pair-centres.md), $m_D/n$ stays away from zero in probability in the full graph family. Retain at least half the selected positive mass on $m_D\ge\alpha n$ for a sufficiently small fixed $\alpha>0$. There are at most $n^2/\alpha$ such roots. Cauchy gives $\sum m_0^2=\Omega(n^4)$ for the selected occurrences alone, proving (2) by (1).

Consequently if each positive-density subset of labels carries **some** positive-density subset of its edges with $o(n^5)$ repeated rectangles, then $K_3(b,s)$ stays away from zero in probability. It suffices that this edge selection property hold after further extraction along each subsequence. Indeed any positive-density graph has a positive-density $S_\delta$ for some fixed $\delta$. Under either hypothesis of pair centres §9 with $S=Y$, the same criterion suffices for $\min_\sigma K_\sigma(b,s)$ by (18) there.

## 3. A one-sided test for a signed bit

Let $S\subset Y$ have positive lower density and $\mathcal N_{E_S}=o(n^5)$, where $E_S$ consists of just the edges at labels in $S$. At $N=O(n^2)$, if $g$ is flat, or if both $f,h$ are flat, then
$$
  \lim_{\epsilon\downarrow0}\limsup_n
    \Pr_{b,s}\big(b\in S,\ \min_\sigma K_\sigma(b,s)\le\epsilon\big)=0.
                                                                    \tag{3}
$$
Here $s$ ranges over **all** labels, and no global rectangle bound is imposed. If just one sign is flat, each prescribed product $S\times T$ with $T$ dense still has positive lower average for each sign separately.

For (3) the proof of [pair centres §2](pair-centres.md) restricts $b\in S$ before squaring and leaves the other label unrestricted. Its two boxes for $C_{bs}$ use $h$ or $g$. Apply the same argument after interchanging $X,Z$ to control $C_{sb}$ for the **same restriction** $b\in S$, using $f$ or $g^\top$. Hence both corrections vanish in mean absolute value. A contrary graph can be symmetrized since the statistics are symmetric. On a product $S\times T$ and its transpose, balance instead follows at each fixed $p,t$ by applying cut on the two eligible sets of arms separately. Their intersection product can be subtracted once. This explains why one flat sign suffices in the latter assertion.

Every graph triangle uses an edge from $E_S$ in at least one of the three positions. Split by one such position. By (1) each list has second moment $o(n^4)$, so the whole graph list does too by the sum-of-squares inequality. This supplies the sublinear cutoff for §§5–6 of pair centres and proves both assertions. In particular the fourth power in (1) is harmless at quadratic count.

## 4. A parity restriction on two disjoint classes

Assume only $N=o(n^3)$ in this section. Fix disjoint sets $S,T\subset Y$ and a sign $\sigma$. Suppose
$$
                  \mathbb E_{b,s}1_{S\times T}(b,s)K_\sigma(b,s)=o(1).
$$
In the orientation with $Y$ as entries, all but $o(n^5)$ repeated rectangles using entries from $S\cup T$ then have an **even** number of entries in $S$ in each copy. No spectral assumption or rate on the signed count is used.

Here are the activation details. For each of the four positions allow an arbitrary edge mark $B_{ij}\subseteq E$, required in that position in both copies. Write the first rectangle as
$$
 \begin{array}{c|cc}
     &u&w\\\hline
   y&s&c\\
   x&b&d
 \end{array}
$$
and take another with primed rows and columns and identical ordered entries. At tuple $\lambda=(s,c,b,d)$ let $r_\lambda$ count allowed single rectangles and $a_\lambda$ those with $F(x,s)H(s,w)=1$. Then uniformly over marks
$$
            \sum r_\lambda a_\lambda=\tfrac14\sum r_\lambda^2+o(n^5),
     \qquad \sum a_\lambda^2\ge\tfrac1{16}\sum r_\lambda^2-o(n^5). \tag{4}
$$
The second bound follows by the nonnegative sum of $(a_\lambda-r_\lambda/4)^2$. For the first bound, fix $u,w,u',w'$. Top and bottom rows are chosen independently from two sublists of the common list $J$ in [octahedron diamonds §2](octahedron-diamonds.md), using their own marks. The top choice supplies $s$ injectively and carries $H(s,w)$. The bottom supplies $x$ injectively. Replace $F(x,s)$ by $1/2$ by cut. The summed error is $o(n^5)$ since $\sum |J|\le n^4$, $|J|\le n$, and one can use the trivial bound $\eta n|J|$ at $|J|\le\eta n$ and the uniform cut error $o(n^2)$ on at most $n^3/\eta$ larger lists.

Now **fix the four rows** $y,x,y',x'$. Left and right column pairs are independent choices from the analogous common list with their respective marks. The left choice supplies $s$ injectively and the right supplies $w$ injectively. Replace $H(s,w)$ by $1/2$ with the identical error estimate on the transposed lists. This proves (4) without interchanging the marks in two positions.

Place the exceptional entry in the top left by symmetry. For example take $s\in S$ and $b,c,d\in T$, by the four marks. For each repeated pair active in both copies we have the three paired arcs of [octahedron diamonds §3](octahedron-diamonds.md). Each comparison is between a pivot in $S$ and a colour in $T$. Product balance as in §3 above gives the two baseline implications of pair centres (7) for this cut and its reverse. Hence only $o(n^4)$ arc pairs fail the diamond rule. The three required comparisons are inconsistent and each failing pair costs at most $n$ completions per placement. Thus $\sum a_\lambda^2=o(n^5)$, giving the result by (4), also after interchanging $S,T$.

Equivalently, writing $\chi$ as $+1$ on $T$ and $-1$ on $S$, the product of the four signs is $+1$ up to vanishing mass in the repeated-rectangle denominator $n^5$. This does not assert the parity of all single rectangles.


## 5. The two rectangle counts alone are compatible

[EXAMPLE, not a half-regime solution] Take the addition table $y=x+z$ on $\mathbb F_2^d$ with $n=2^d$, and split the labels by a nonzero binary linear functional. In every partial subtable, every rectangle has label sum zero, so the parity in §4 holds exactly. Furthermore any set $B$ of $\alpha n^2$ edges of the table has
$$
                         \mathcal N_B\ge\alpha^8 n^5 .
$$
Indeed it has at least $\alpha^4 n^4$ ordered rectangles by two Cauchy inequalities on the bipartite graph, including repetitions, and there are at most $n^3$ ordered tuples of label sum zero. Apply Cauchy again. This works even for arbitrary marks and gives (2) for both classes.

Retain each edge independently with probability $1/2$. Every one of the three shadows separately is an array of independent fair bits since its pairs are in bijection with the original table. Hence with probability tending to one all have cut discrepancy $o(n^2)$ in counting normalization, by the elementary exponential tail bound and a union bound over at most $3\cdot4^n$ rectangles. The two rectangle conclusions above still hold deterministically. However $N=\Omega(n^3)$ with high probability. The $n^2(n-1)$ ordered choices of a label and two distinct rows each specify an intercalate of four edges by taking both crosses. Each survives with probability $1/16$, and depends on only $O(n)$ other choices, since each specified edge is used by only $O(n)$ choices. The variance of the count is $O(n^4)$ and every support is counted a bounded number of times. Thus this example rules out deducing a contradiction from just (2), parity and the three cut estimates. Any further use of these two conclusions must retain other information such as the angle signs.


[DATA] [check_crossing_pairs.py](check_crossing_pairs.py) verified (1) with integer arithmetic in 1,188 marked families in all three placements. It checked the two successive cut-error identities and the square inequality of (4) in 396 systems of marks on 423,000 ordered rectangle pairs, including 3,818 pairs with a prescribed odd placement on the general boards. It checked (2)'s explicit binary lower bound and even parity on 54 binary subtable choices. The finite computations do not test asymptotic vanishing.
