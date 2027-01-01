# Ordering tips at the three pivots

[PROOF, local hand draft] The density is arbitrary and fixed. We do not assume ordinary scarcity, a cut limit or any group structure. The conclusion forces a choice of two directions on the **same** loose triangle. Which two parts realize the directions can depend on the table and on the orders.

## 1. Statement

Let $T\subset X\times Y\times Z$ be a partial Latin table with parts of size $n$, at least $\delta n^2$ entries, and three arbitrary strict linear orders, one per part. Write $F,G,H$ for the indicators of its pair shadows on $XY,XZ,YZ$. Count sextuples with three actual entries
$$
                 (a,y,z),\quad (x,b,z),\quad (x,y,c),                \tag{1}
$$
using distinct letters within each part. Call a part positive when its meeting vertex precedes its tip, i.e. $x<a$, $y<b$ or $z<c$, respectively. Then at least $c_\delta n^3$ sextuples have at least two positive parts for all sufficiently large $n$. In fact their positive gaps can both be required to exceed $c'_\delta n$ in the given ranks. Each order can of course be reversed independently.

Equivalently, on the matched arms at one of the pivots we get cubically many inverted pairs with the cross on the two **earlier** endpoints occupied. If the opposite cross is also occupied we have a witness. In a free table all the later crosses in this conclusion are missing, for **every** choice of the three orders. The same holds with a loss of $o(n^3)$ sextuples if the total four-entry count is $o(n^3)$, since each witness admits only boundedly many designations.

Two limitations already occur on the table of integer solutions to $x+y+z=n+1$ in $[n]^3$, of density tending to $1/2$. For the natural orders $a-x=b-y=c-z$. Reversing the $X$ order rules out both three positives and a prescribed positive pair involving $X$. Thus radius one around a prescribed sign vector is optimal.

## 2. A one-sided partition for the two shadows

For nonempty $A\subseteq X$ of size $r$ put
$$
           p(y)=r^{-1}\sum_{a\in A}F(a,y),\qquad
           g(z)=r^{-1}\sum_{a\in A}G(a,z).
$$
At $z$ let $y_i$ be the mate of $i\in A$ with symbol $z$, when defined. Set
$$
 E_F(A)=\sum_z\max_{S,D}
     \left|\sum_{i\in S,\,y\in D}(F(i,y)-p(y))\right|,               \tag{2}
$$
where $S\subset A$ and $D$ is a subset of the mates at this $z$. Define $E_G$ with $Y,Z$ exchanged.

For each $\xi>0$, there is $a_0(\delta,\xi)>0$ such that some $A$ satisfies
$$
  r\ge a_0 n,\qquad \sum_{i\in A,y}F(i,y)\ge(\delta/2)rn,\qquad
  E_F(A),E_G(A)\le\xi r^2 n .                                       \tag{3}
$$
Here and below thresholds depending only on the density may be very small. We include the finite argument because using three small vertex classes simultaneously need not leave a dense table on those classes.

Suppose $E_F(A)>\xi r^2n$. Take maximizing rectangles $S_z\times D_z$ and signs to make their discrepancies nonnegative. Draw $k=\lceil n/r\rceil$ independent uniform symbols, refining $A$ by their $S_z$'s. Write $Q(i,y)$ for the sum of the $k$ signed indicators and $p'$ for the new fibre means. In unnormalized inner products on $A\times Y$,
$$
  \mathbb E\langle p'-p,Q\rangle=\mathbb E\langle F-p,Q\rangle
       > k\xi r^2\ge\xi rn,\qquad \mathbb E\|Q\|_2^2\le6rn.
$$
Indeed any given column $y$ is a mate for at most $r$ symbols by pair uniqueness, so the count covering a cell has second moment at most $kr/n+(kr/n)^2\le6$. Cauchy gives a refinement raising the normalized squared norm on this part by at least $\xi^2/6$. The other shadow cannot lose energy. The same argument applies when $E_G$ is large.

Start with one class, and at each round refine all failing parts of size at least $\delta n/(4M)$ and density at least $\delta/2$, where $M$ bounds the current number of parts. The small and low-density parts carry at most $3\delta n^2/4$ entries in total. Unless (3) is available, at least $\delta/4$ of the row mass is refined. The sum of the two global energies is at most two, and $M$ can be updated to $M2^{\lceil4M/\delta\rceil}$. This proves (3) in boundedly many rounds.

## 3. Comparisons in one matching

Use a part as in (3). For any sublist of arms in each $z$, the test of $F(i,y_j)$ on $i>j$, or on $i<j$ and $y_i>y_j$, can be replaced in the sum by $p(y_j)$ with absolute error at most
$$
                \lambda r^2n,\quad
          \lambda=L^4\xi+2/L+2/r                                  \tag{4}
$$
for any positive integer $L$. Indeed at each $z$ partition the list into at most $L$ consecutive bins by each of the two orders with maximum size $\lceil r/L\rceil$. Drop pairs tied in either bin. The others are covered disjointly by at most $L^4$ products of arm sets. Each uses one rectangle of (2) by injectivity. Unary restrictions such as $p(y_j)\ge s$ are free. The same estimate applies at $y$ to $G$.

Let $P$ denote the number of sextuples in (1) with at least two positives. Write $d=\delta/2,\ t=d/2,\ u=t^3/4$ and $s=u/8$. Use the arms with $i\in A$ and $p(y_i)\ge t$, at least $trn$ arms in total. Of their pairs at each $z$ take the later row as $x$ and the earlier as $a$, so that $x>a$, $y=y_a$, $b=y_x$. Test $F(x,y)$ to supply the third entry. By (4) and Cauchy we get at least
$$
                 \left(\frac t2(t^2-1/r)-\lambda\right)r^2 n        \tag{5}
$$
distinct sextuples. Their first two entries recover the arm pair. The third cannot share a further letter. Require $g(c)\ge s$ as well, at a cost at most $s r^2 n$, since there are at most $srn$ possible third entries with a light symbol and at most $r$ choices of $a$ per third entry.

If now $y<b$ and $z<c$, charge to $P$. If $y>b$, the arms $(a,y,z),(x,b,z)$ are inverted. On the whole list of such inversions with $a,x\in A$ and $p(b)\ge s$, the earlier cross $F(a,b)$ supplies a sextuple counted by $P$ whenever present. Thus by (4) there are at most $(P+\lambda r^2n)/s$ such inversions. The count here uses no restriction on the other cross. If $z>c$, use the arms $(a,y,z),(x,y,c)$ at $y$ and test $G(a,c)$ with $g(c)\ge s$, obtaining the same bound. In each charge the two arms determine the initial sextuple if it exists. Consequently
$$
          \frac t2(t^2-1/r)-\lambda
          \ \le\ s+(1+2/s)\frac P{r^2 n}+2\lambda/s .              \tag{6}
$$
Take $L$ sufficiently large, then $\xi$ sufficiently small, then $n$ sufficiently large so that $\lambda\le su/8$ and $1/r\le t^2/2$. This gives $P\ge u r^2 n/(2(1+2/s))$. Finally the number of sextuples with $|x-a|\le\alpha n$ in ranks is at most $2\alpha n^3$, by choosing $x,a,z$. The other two parts satisfy the same estimate, proving the assertion on gaps.

## 4. Comparisons specified by tournaments

Put a tournament on each part. A part is positive if the arrow points from the meeting letter to its tip. Say that a class of tournaments admits uniform finite partitions if for every $\epsilon>0$ the members on at least $m_0(\epsilon)$ vertices admit a partition with at most $L(\epsilon)$ classes such that a function of the ordered pair of classes predicts the arrow on all but $\epsilon m^2$ ordered pairs on $m$ vertices, and require this on every induced subgraph too. No transitivity is required of the predictor. Linear orders satisfy the condition by equal intervals. Another example uses several arbitrary orders and a fixed odd majority rule, by intersecting the interval partitions.

The conclusion on $P$ holds for any three such classes. On each matching in §3 take the two induced tournaments on the two endpoint sets of its arms in $A$, form their partitions and intersect. For at most $m_0$ arms just take singletons. Products of class pairs cost at most $\max(L,m_0)^4$ rectangles, and the two masks together have at most $2\epsilon r^2$ errors per matching. We can assign zero to the diagonal with additional cost $r$. The half-pair count in (5) uses only antisymmetry. In particular (6) holds with
$$
          \lambda=\max(L,m_0)^4\xi+2\epsilon+1/r.
$$
This argument needs accurate comparisons only on the indicated arm lists. Ordinary cut approximation of a tournament in place of its pairwise prediction is insufficient for the replacement step.

## 5. Leaving an entire part arbitrary

Here is a second version. It uses only one of the opposite shadows and the two corresponding tournament classes. Suppose that a sequence of positive-density tables admits $Y_0,Z_0$ carrying at least $\delta_0 n^2$ entries and such that, for every fixed $\gamma>0$,
$$
  \liminf_n\ \min_{\substack{B\subseteq Y_0,\ C\subseteq Z_0\\
                    |B|,|C|\ge\gamma n}}
         \frac{\sum_{B\times C} H}{|B||C|}>0 ,                     \tag{7}
$$
where a minimum over no pairs is one. Allow any tournaments at all on $X$. For linear orders on $Y,Z$ there are still $\Omega(n^3)$ sextuples with two positive parts. The conclusion also holds for the tournament classes of §4 if the positive lower bound in (7) can be taken independent of $\gamma$.

Restrict to the entries on $Y_0,Z_0$. By [five crosses §1](five-crosses.md), with two roles and $X$ as the label part, there are $\Omega(n^4)$ ordered pairs
$$
          (a,y,z),\ (x,u,v),\qquad
          F(x,y)G(x,z)F(a,u)G(a,v)=1
$$
in this restriction. This step uses the hypergraph removal input there. Discard $x=a$, costing at most $n^3$. By swapping the two roles we may require $x\to a$, losing at most a factor two after forgetting the fifth cross. The first entry and $x$ determine (1) with $y,b\in Y_0$ and $z,c\in Z_0$, and have at most $n$ choices of the second entry. We have $\Omega(n^3)$ triangles with $X$ positive. If $P=o(n^3)$, all but $o(n^3)$ give $b\to y$ and $c\to z$.

At a fixed $x$, take the matching in this restriction, and ordered pairs of its arms $(b,z),(y,c)$ allowing $b\to y$ and $c\to z$. There are $\Omega(n^3)$ such pairs over $x$. A **single** hit $H(b,c)=1$ on such a pair already supplies two positives, at $Y,Z$, using the two arms and the new entry. To justify the lower bound here one must handle the cost of the missing predicate $H(b,c)$. The following suffices for linear orders. Every positive-density family of inversions between two orders on a matching contains a complete rectangle of linear side sizes. Partition the two orders into equal consecutive bins and discard ties at a loss arbitrarily small compared with the given density. On the surviving bins the comparisons are exact. Use (7) on such a rectangle for each of the linearly many matchings with $\Omega(n^2)$ inversions.

For the last assertion of the statement take the approximating partitions, discarding also products with a class of size below $\gamma n$, at a loss at most $2L^2\gamma n^2$ per matching. If the total inversion count is at least $\beta n^3$ and the common lower bound in (7) is $2\kappa>0$, choose $\epsilon<\kappa\beta/32$, then $\gamma<\beta/(16L^2)$. The predicted inversions on large products have mass at least $\beta n^3/2$, and the errors remaining after testing $H$ have mass at most $2\epsilon n^3+o(n^3)$. This proves the claimed contradiction. Subsequence selection converts exclusion of $P=o(n^3)$ to a positive lower bound.

In particular the strengthened (7) on the full sets holds under the [half cap §7](half-cap.md) hypotheses of density tending to half with $o(n^3)$ configurations. At that endpoint, a purported choice of comparison rules avoiding all simultaneous positives must have at least **two** parts outside the uniform finite partition condition, on the same sequence after passing to subsequences. No such restriction on arbitrary tournaments has been deduced from scarcity alone.

## 6. At half, a single directed rectangle is enough

[PROOF conditional on the half cap and moving glue] Assume $|T|/n^2\to1/2$ and $N=o(n^3)$. Fix arbitrary tournaments on all three sets. For **any** disjoint $U,V\subset Y$ of sizes at least $\alpha n$, write
$$
          D(U,V)=|\{(u,v)\in U\times V:v\to u\}|.
$$
Then, uniformly,
$$
             P/n^3 + D(U,V)/n^2 \gg_\alpha 1 .                      \tag{7a}
$$
This does not require the other two comparisons to admit any approximations. It also holds with the roles of the parts permuted. It rules out a transitive comparison on even a positive fraction of just one part if $P=o(n^3)$.

Suppose the left side tends to zero. There are at least $(1/8-o(1))|U||V| n$ loose triangles (1) with $y\in V$, $b\in U$. Indeed the number of ordered arm pairs $(x,b,z),(a,y,z)$ is
$\sum_z |N_H(z)\cap U|\,|N_H(z)\cap V|=(1/4+o(1))|U||V| n$
by the cut at half. The test $F(x,y)$ costs a further factor $1/2+o(1)$ by the cut at each $z$. Discard the at most $nD(U,V)$ cases where $y\to b$.

On each of the remaining triangles the $Y$ direction is negative. Except for at most $P$ of them, $a\to x$ or $c\to z$. If the former holds, the two arms at $z$ with **reversed** cross $F(a,b)$ satisfy
$$
           (x,b,z)\in T,\quad b\in U,\quad
           a\to x,\qquad M_z a\in V,                               \tag{8}
$$
where $M_z a$ is required to exist. Among all records (8) the test $F(a,b)=1$ has at most $P+nD(U,V)$ successes, since these give the positives $a\to x,b\to M_z a$ except at the wrong-way pairs. Now use [moving glue §§1,3](ramsey/moving-glue.md). Its position is $(x,z)$, the partial Latin output is $b=M_z x$ restricted to $U$, and the independent query is $a$. The two masks $1_{a\to x}$ and $1_{M_z a\in V}$ are legal separately. Thus the vanishing positive mass forces vanishing **total** mass of (8), in $n^3$ units. Each record admits at most one original triangle. The case $c\to z$ uses position $(z,x)$ with the same output $b$, independent query $c$, and masks $1_{c\to z}$ and $1_{\{y'\in V:(x,y',c)\in T\}\ne\varnothing}$. Apply the result to $H(b,c)$. This contradicts the preceding lower bound. All applications use the stated half and configuration hypotheses, including the implication from vanishing *positive* mass in moving glue §3.
