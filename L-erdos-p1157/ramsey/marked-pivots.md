# Arbitrary marks on the two edges meeting at the first symbol

[PROOF, provisional hand proof for audit] We extend [visible pivots](visible-pivots.md). The marked shadow is allowed to be very far from cut-uniform. All norms of arrays use uniform probability on their indices unless a set cardinality is displayed.

## 1. Statement

Use the single-colour half regime on $X,Y,Z$ each of size $n$, $N=O(n^2)$ and $K_3^Y=o(1)$ as in [visible pivots §1](visible-pivots.md). Write the triangles with missing outer pairs as
$$
                 (a,s,t),\quad(r,b,t),\quad(r,s,c).               \tag{1}
$$
For each fixed $\delta>0$ and arbitrary marks $D\subseteq E$ of size at least $\delta n^2$, we have
$$
 \sum_{\substack{\text{triangles (1)}\\(a,s,t),(r,b,t)\in D}}
       \#\{p\in A_b:g(p,c)\ne g(a,P_b p)\}=\Omega(n^4).           \tag{2}
$$
Here $A_b$ is the row domain of the matching $P_b$ at $b$, and $g=2G-1$ on $XZ$. Exchanging $X,Z$ gives the corresponding assertion with the last two edges marked. The two marks in (2) refer to the **same** arbitrary set $D$.

In particular, for a single cutoff $M_n=o(n)$ every fixed positive-density mark set has $\Omega(n^3)$ triangles with the first two edges marked and $m(a,b,c)\le M_n$. This follows by [reverse words (18)](../reverse-words.md): at $m\ge\rho n$ for fixed $\rho>0$ the total disagreement over all triangles is $o(n^4)$. Choose $\rho_n\downarrow0$ sufficiently slowly and use $M_n=\lceil \rho_n n\rceil$. Consequently in each of the three positions the number of such sublinear triangles per actual edge divided by $n$ stays away from zero in the iterated lower-tail sense. For example, take $D$ to be any positive-density set of edges with vanishing such count in the first position, and use (2). In particular $D$ can consist of all edges whose label lies in an arbitrary positive-density subset of $Y$. This controls **internal** labels $s$ as well as middle labels $b$.

We assume for contradiction that (2) fails along a subsequence. Use the marked visibility matrix
$$
     M(a,t)=1_{\{(a,s,t)\in D\text{ for some }s\}},\qquad V_t=\{a:M(a,t)=1\}.
$$
A letter at $b$ now means a $t$ with $(x_b^t,b,t)\in D$, where $x_b^t=P_b^{-1}t$. For such a letter on $a\in V_t$, set $C_b^t(a)=P_b a$ for actual $a\in A_b$ and $C_b^t(a)=P_s x_b^t$ for a hole, with $s$ the label giving $M(a,t)=1$. Fill undefined exceptional values arbitrarily. Extend on actual rows whether visible or not by the actual symbol. Put
$$
                  W_b^t(a,p)=f(a,b)g(p,C_b^t(a)).
$$
The identities of [visible pivots §2](visible-pivots.md) give
$$
 \begin{split}
      W_i^t(x_j^t,p)&=-W_j^t(x_i^t,p),\\
      W_b^t(a,p)&=-W_b^t(p,a) .                                   \tag{3}
 \end{split}
$$
The first holds for all $p$ outside $o(n^3)$ choices of marked $i,j,t$. The second holds on two visible rows or one visible and one actual row, with $o(n^4)$ exceptions. Indeed the only use of agreement in that proof is for a visible hole tested at an actual row: now the two relevant edges in (1) are both marked. For two holes the auxiliary triangle is unmarked and uses $K_3^Y=o(1)$ on the whole square, exactly as there. This is why the marks need not be propagated to any further edge.

## 2. Separation on arbitrary dense sets of rows

We need an additional property of the short lists in [visible pivots §3](visible-pivots.md). As there we can replace $C_b^t(a)$ on visible holes by representatives from a list of size at most four at each $b,a$. Denote the new choices by $R_b^t(a)$. They change $o(n^4)$ evaluations of $W$ in total, so the second line of (3) still holds at the same error scale for $\widetilde W$ made with $R$. At actual rows make no change. Distinct options at a hole have full $g$ distance greater than $1/6$ and agree on $A_b$ outside $o(n)$ rows. For any **fixed** $\lambda>0$ the lists can be made to have this extra property, with $\kappa=\lambda^2/1000$:
$$
 \begin{gathered}
 \text{uniformly for }U\subset X,\ |U|\ge\lambda n,\ \text{all but }o(n^2)
      \text{ positions } b,a\\
 \text{have every distinct option pair differing on at least }
                      \kappa n\text{ rows of }U .                 \tag{4}
 \end{gathered}
$$
The exceptions may depend on $U$. In particular we may apply (4) separately to each $V_t$ and each $V_t\cap V_u$ of sufficient size.

Here are the details. For fixed small $\epsilon>0$ trim rows as well as symbols of high conflict degree, so that each surviving row and each surviving symbol has sum of pair costs at most $C_\epsilon n$. The cost $e(c,d)$ for symbols counts common labels giving two occupied crosses, and the row cost is its dual. This deletes at most $2\epsilon n$ vertices and costs $O(\epsilon n^3)$ triples. Require typical degrees, typical sizes $|Y_c(A_b)|=n/4+o(n)$ for allowed $b,c$ and the dual size for $a,b$, and the profile condition
$$
          \#\{p\in A_b:g(p,c)\ne g(a,P_b p)\}\le\tau_n n
$$
at each allowed $a,b,c$, with $\tau_n\to0$ slowly. Here $Y_c(U)$ denotes the labels whose actual row at $c$ is in $U$. All extra losses are $o(n^3)$ by the cut bounds, our contrary assumption and the outer pair bounds. Use the other deletions and maximal separated lists of [active gap §2](../active-gap.md), on the remaining positions. A dummy singleton suffices when no candidate remains. Only discarded or exceptional triples can then use a dummy. There is no need to have a visible row at every hole.

For fixed $b,c$, at most $O_\epsilon(1)$ rows $a$ have $c$ as a genuine option. Indeed the corresponding rows of $g$ agree within $2\tau_n n$ entries on $B_b=P_b A_b$. Each row has $n/4+o(n)$ labels taking it into $B_b$ by the dual size requirement. The sets of labels of two such rows intersect in at most their row cost plus $4\tau_n n$ by injectivity. On any growing list one could select a growing sublist with all pair costs at most $n/100$, by the trimmed degree bound and greedy selection. The mean intersection divided by $n$ for independent members of this sublist is at least $1/16-o(1)$ by Cauchy–Schwarz. This is impossible.

For a prescribed $U$ as in (4), all but $o(n)$ symbols have $|Y_c(U)|\ge\lambda n/3$, uniformly by the cut discrepancy of $G$. The excluded symbols occur in only $o_\epsilon(n^2)$ genuine option positions by the preceding paragraph. Among the others each retained symbol has only $O_{\epsilon,\lambda}(1)$ partners within $\kappa n$ differences on $U$. Indeed any two members of that ball differ on at most $2\kappa n$ rows of $U$. Their activation sets $Y_c(U)$ intersect in at most their cost plus $4\kappa n$. The same growing sublist argument with costs at most $\kappa n$ would give $\lambda^2/9\le 5\kappa$, a contradiction. Thus there are $O_{\epsilon,\lambda}(n)$ close pairs to consider. For a pair of full distance greater than $1/6$ only $o(n)$ labels $b$ have agreement up to $2\tau_n n$ on $A_b$, uniformly by the cut bound on $F$. There are at most $O_\epsilon(1)$ possible rows per such $b$ by the preceding paragraph. This proves (4) for fixed trimming parameters. Send the parameters to zero sufficiently slowly, preserving the uniform bounds for this $\lambda$ and the earlier list properties. All losses then have the asserted little-oh orders.


## 3. Finite tests, before partitioning visibility

Set $d=\delta/32$, $\lambda=d^2/4$, and use (4) at this $\lambda$. Discard letters with $|V_t|<d n$, costing at most $dn^2$ marks. We can retain a set $D'$ of at least $\delta n^2/2$ marks coloured with some fixed number $q$ of colours, so that whenever $t,u$ are retained at the same $b$ with the same colour and $|V_t\cap V_u|\ge\lambda n$,
$$
      R_b^t(a)=R_b^u(a)\quad(a\in V_t\cap V_u)                    \tag{5}
$$
apart from $o(n^4)$ choices in total.

Indeed set $\xi=\kappa/4$. For each $b$ choose $h$ independent uniform test rows. A letter at $b$ records the choice at each visible test row and zero for invisibility, hence $q=5^h$ suffices. By (4) on $V_t$, the expected sum over marked $b,t$ of the number of rows with two indistinguishable options on the visible tests is at most
$$
             6(1-\kappa)^h n^3+o(n^3).
$$
Choose $h$ fixed so this is below $\delta\xi n^3/16$ for large $n$. The total skew errors for visible rows against visible tests have expectation $o(n^3)$ by (3). Thus after averaging and Markov one can retain at least the claimed number of marks with at most $\xi n$ indistinguishable rows and $o(n)$ such errors per mark at one vanishing tolerance. At equal colours the tests are visible on both sides or neither, and the two outputs at a visible test coincide. By skew, at most $\xi n+o(n)$ common rows can have different choices. By (4) at $U=V_t\cap V_u$, every such differing choice outside $o(n^4)$ cases has at least $\kappa n$ distinguishing common rows. At least $(\kappa-\xi-o(1))n$ of these have identical choices, so each incurs a skew failure at one letter. The total such failures with the other letter specified is $o(n^5)$, proving (5).

## 4. Finding a common set of letters with enough third letters

We record the selection argument explicitly because a cut estimate on the original $G$ does not give a cut estimate on $M$. Set $\gamma=d/q$, a fixed positive number. After taking a subsequence we obtain a set $T$ of letters of size $\Omega(n)$, a row set $R$, and a set $D''\subseteq D'$ of size $\Omega(n^2)$ with the following properties.

* Each retained mark $(x,b,t)$ has $t\in T$, $x\in R$, and its colour class at $b$ in $D''$ has size at least $\gamma|T|$.
* For every retained letter $t$, at most $\gamma|T|/8$ letters $z\in T$ fail $|V_t\cap V_z|\ge\lambda n$.
* For any $S\subset T$ of size at least $\gamma|T|/2$, all but $o(n^2)$ row pairs $a,p\in R$ have at least $d^2\gamma|T|/16$ common visible letters in $S$. The error is uniform in $S$.

To prove this choose a sufficiently small fixed $\varepsilon>0$ depending only on $d,\gamma$. Use a bounded matrix $P$ with $0\le P\le1$ and $\|M-P\|_\square=o(1)$ and a matrix $Q$ constant in the letter on each of a bounded number of letter classes, $0\le Q\le1$, with $\|P-Q\|_2^2\le\varepsilon$ and $Q$ a block average of $M$. Here the cut norm is the largest absolute rectangular sum divided by $n^2$. For a direct construction, on each side build nested finite partitions for stages $k=1,2,\ldots$ whose pairwise block averages $P_k$ have cut error at most $1/k$. At a failed cut refine both partitions by its two sets. The squared norm of the average increases by at least $1/k^2$ by orthogonal projection onto functions constant on refined blocks, so stage sizes are bounded for fixed $k$. Pass to a subsequence along which $\|P_k\|_2^2$ converges for each fixed $k$. Choose a fixed stage $k_0$ with limiting energy within $\varepsilon/3$ of the supremum of these limits. Let $Q=P_{k_0}$ and $P=P_{k(n)}$ for $k(n)\to\infty$ sufficiently slowly. Orthogonality gives the asserted approximation. All partitions may depend on the square.

For each coarse letter class $T$ define
$$
 R=R_T=\{a: Q(a,T)\ge d,\quad
      \#\{z\in T:P(a,z)<d/2\}\le\gamma|T|/32\}.
$$
Across all classes, the marks on rows failing the first condition number at most $dn^2$ since $Q$ is a block average on the coarse row and letter classes. Those failing just the second cost at most $128\varepsilon n^2/(\gamma d^2)$ by squared error. Choose $\varepsilon$ so this is at most $dn^2$. Discard also marks at letters $t$ with $|V_t\cap R_T|<dn$, costing at most $dn^2$ additional marks on these row sets. Removing, for each class $T$ and each $b$, all remaining colour classes smaller than $\gamma|T|$ costs at most $q\gamma n^2=dn^2$. There are still at least $(\delta/2-4d)n^2$ marks. Some coarse class $T$ has $\Omega(n^2)$ remaining marks since the number of classes is bounded. Keep its marks as $D''$. In particular $|T|=\Omega(n)$.

Fix any retained $t$ and put $U=V_t\cap R$. Since $|U|\ge dn$, summing the defining exceptions of $R$ shows that all but $3\gamma|T|/32$ letters have at least $2|U|/3$ rows $a\in U$ with $P(a,z)\ge d/2$. These have $\sum_{a\in U}P(a,z)\ge d^2 n/3$. By the cut bound for $M-P$, uniformly for every $U$ only $o(n)$ letters have error larger than $d^2 n/12$ on this sum. This proves the second property.

For the third property the weighted common count $\sum_{z\in S}P(a,z)P(p,z)$ is at least $(d/2)^2(|S|-2\gamma|T|/32)$ for every $a,p\in R$. Its difference from the count with $M$ is $o(n^3)$ in sum of absolute values over $a,p$, uniformly in $S$. Indeed replace one factor at a time, fixing the other row and using the cut norm with weights in $[0,1]$ on the letters and signs on the free rows. This weighted cut bound follows by decomposing a weight into its level sets. Markov's inequality proves the claim with the stated slack. Neither $R$ nor $T$ needs a lower bound fixed before the choice of $q$.

## 5. The mixed comparison and the diagonal

For each $b$ and same-colour $t,u$ of $D''$ at $b$ use only $a\in V_t\cap R$ and $p\in V_u\cap R$. Then
$$
                       W_b^t(a,p)=-W_b^u(p,a)                     \tag{6}
$$
apart from $o(n^5)$ choices. Indeed start with the common colour class at $b$ and delete the letters with insufficient intersection with either $V_t$ or $V_u$. By §4 the remaining set $S$ has size at least $\gamma|T|/2$. For each $b,t,u$, all but $o(n^2)$ row pairs in $R$ see $\Omega(n)$ common letters $z\in S$, with uniform bounds. At each such letter apply (5), (3), (5) in sequence:
$$
 \widetilde W_b^t(a,p)=\widetilde W_b^z(a,p)
             =-\widetilde W_b^z(p,a)=-\widetilde W_b^u(p,a).
$$
Any bad (5) leaves at most two free indices (the other letter and row), and any bad skew relation leaves at most the two letters. The error over sextuples is $o(n^6)$, proving (6) for the representatives and then for the original choices by the total evaluation error. This use of a third letter allows $V_t\cap V_u$ itself to be small.

For completeness the remaining diagonal argument of [visible pivots §6](visible-pivots.md) works as follows. There are $\Omega(n^3)$ directed choices of two distinct marks at $i,t$ and $j,t$ in $D''$ with $F(x_j^t,i)=1$, by summing squared degrees at $t$ and using the angle flip. Squaring again at fixed $i,j$ and colour at $j$ gives $\Omega(n^4)$ choices of $i,j,t,u$ with both directed pairs, $t\ne u$, and equal colour at $j$. Put $x=x_j^t$, $p=x_j^u$, $v=P_i x$, $w=P_i p$. Require $g(p,v)=-g(x,w)$, losing $o(n^4)$ choices by the angle at $i$ and one free $j$. Set
$$
 J_{tu}=\{k:\ t,u\text{ are both in }D''\text{ at }k
                            \text{ with the same colour}\}.
$$
For $k\in J_{tu}$ use (3) and (6) to obtain
$$
 \begin{aligned}
 g(x_k^u,v)&=W_i^t(x_j^t,x_k^u)
       =-W_j^t(x_i^t,x_k^u)= W_j^u(x_k^u,x_i^t)\\
       &=-W_k^u(x_j^u,x_i^t)= W_k^t(x_i^t,x_j^u)\\
       &=-W_i^t(x_k^t,x_j^u)= W_i^t(x_j^u,x_k^t)=g(x_k^t,w)
 \end{aligned}                                                    \tag{7}
$$
apart from $o(n^5)$ total choices. All rows used in (6) are endpoints of marks of $D''$, hence in $R$, with the required visibility. At $i$, the row $x_j^u$ is actual, so does not need visibility at $t$. With $t,u$ fixed the two row indices at either mixed comparison are separate injective images of the two remaining column indices. Each use of the first part of (3) leaves at most two indices free, and its second part at $i$ leaves one free $u$. This verifies the costs before any substitution for $k$.

For small fixed $\zeta>0$ discard $|J_{tu}|<\zeta n$, losing at most $\zeta n^4$ rectangles since $j\in J_{tu}$. Retain the uniform $o(n)$ upper bound on exceptions in $k$ to the endpoint equality of (7), costing $o(n^4)$ rectangles by Markov. Set $X_{tu}=\{x_k^t:k\in J_{tu}\}$. For each $t,u$ impose $|Y_w(X_{tu})|\ge \zeta n/3$, excluding $o(n)$ possible $w$ by cut discrepancy of $G$. For given $t,u,w$ the value of $j$ determines $i$ by $p,w$, so this costs $o(n^4)$ choices. Discard a sufficiently small fixed fraction of symbols $w$ of highest conflict degree, retaining $\Omega(n^4)$ rectangles with degrees $O(n)$.

For fixed $t,u,v$, all surviving $w$ have columns agreeing up to $o(n)$ errors on $X_{tu}$ by (7). By the same activation argument as in §2 there are only $O(1)$ such $w$: growing sublists with pair costs at most $\zeta^2 n/100$ contradict the lower bound $\zeta^2/9$ on mean normalized intersection. There are $O(n^3)$ possible arrays $t,u,v,w$. In each such array every realizing $j$ is an exceptional $k$ for the endpoint equality by the actual angle at $i$. There are only $o(n)$ possible $j$ per array, uniformly, and $j$ determines the rectangle. This contradicts the retained count and proves (2). The error bound on (7) alone would not have justified substituting $k=j$.

