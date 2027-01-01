# Short witnesses up to half the component and the large-size tail

[PROOF, provisional, high priority independent review] Uses [request forest](request-forest.md), [independent forest](independent-forest.md) and [finite forest](finite-forest.md). The last arithmetic range in §4 is computer-assisted.

## 1. Statement

Keep the clean sources, components with tight closure of size below $k$ as vertices, cluster unions of **whole closures** and internal selections indexed by maximal tight independent families $I$ as in independent forest §4. Let $K$ have $m$ represented blocks. One may select **all** the following incidences simultaneously.

* External requests $(E,z)$ passing the two full exclusions, with a tight $S\subseteq K$ through a member angle at $E$ and using $z$, of size at most $\lfloor(m+2)/2\rfloor$.
* One internal edge for each $I$ with a tight $S\subseteq K$ through some member angle, $|S\cap I|\ge2$ and $2|S\setminus I|\le m-|I|+1$.

The inequalities [request forest (5)–(9)](request-forest.md) remain true, with the same $X,Y$. No vertex cover hypothesis is needed. Write $Z_*$ for the sum of these two local counts. They include all selections allowed by the earlier unrooted rule and its rooted refinement, since the cover avoiding a specified independent set $P$ has size at most $m-|P|$.

## 2. Transfer proof

Use a spanning tree on real vertices after replacing the auxiliary stars of unused pairs by labelled cliques as in request forest §4. The same traversals give the hereditary inequality (7) of that note for any whole connected subtree. Reverse external steps cost at most $b=|S|-1$ blocks. Reverse internal steps cost at most $b=|S\setminus I|$, since the target closure contains $I$. For an unused pair the cost refers to the source entered. The proof of (7) does not depend on the bound for $b$.

Here is the key comparison. Suppose a connected tree has union size at least $j$, every proper connected subtree has size below $j$ and **every proper connected subtree has tight union**. Then we can attain size $j$ with (7). For a single vertex take a closure prefix. For two vertices joined by a directed edge the target closure is contained in the source closure. For two sharing an unused pair the two short families together have at most
$$
             \lfloor(m_1+2)/2\rfloor+\lfloor(m_2+2)/2\rfloor-1
                      \le\max(m_1,m_2)+1\le j
$$
blocks. Proceed as in request forest §4.

For at least three vertices, if a leaf can be entered singly after building the rest, do this and stop at $j$. Otherwise remove two leaves. Write $D$ for the union of the remaining nonempty tree. For each removed leaf its parent is still present. No member angle of its source $K$ lies in $D$, since otherwise a single-step exploration could enter that leaf from the full remainder. The union of $D$ and this one leaf closure is a proper subtree union, tight and hence sparse by (7).

* At an external entrance $D$ contains the root $E$ and uses $z$. By [request forest (3)](request-forest.md), $D\cap K=\{E\}$. Thus the union with this leaf gains at least $m-1\ge2b-1$ blocks.
* At an internal entrance $D$ contains $I$. The intersection $D\cap K$ is tight by the two-block intersection identity and independent by absence of a member angle. By maximality it is exactly $I$. Thus the gain is at least $m-|I|\ge2b-1$ blocks.

These are two comparisons **separately against $D$**. No assertion about blocks exclusive of both the interior and the other leaf is needed. Since each comparison gives size below $j$,
$$
               j-|D|\ge2\max(b_1,b_2)\ge b_1+b_2 .
$$
Start both leaves by the reverse steps, then complete singly to $j$. This proves the comparison.

To exclude a cluster of size at least $k$, take a minimal tree attaining at least $k$. A single vertex cannot suffice. If any proper connected subtree fails tightness, take a leaf outside that subtree. The remainder contains its excess of at least one, by monotonicity on completing a traversal from the subtree. It also contains a clean source angle, since the nontight subtree contains an edge. At least one represented block of the leaf is already present in the remainder. For an edge traversed backwards use its root or a block of $I$. Forward entrance is redundant since the leaf closure is then contained in the remainder. Grow the leaf singly from a member angle on this common block, allowing the other endpoint to cost $\ell+1$ points. Every subsequent insertion costs at most $\ell$ and we can truncate at exactly $k$. The saved point pays for the first step, giving a witness through the initial clean angle. If all proper subtrees are tight use the comparison at $j=k$, again retaining a clean source angle by the cases of request forest §4. Thus every cluster has fewer than $k$ blocks.

For the exceptional-cluster count, in **each** nontight cluster choose a connected subtree of fewest vertices with nontight union $U_0$. Every proper connected subtree of this chosen tree has tight union. For each $2\le j\le|U_0|$ use a minimal subtree there attaining size at least $j$. Its proper connected subtrees are tight, so the comparison supplies a designation satisfying (7). At $j=|U_0|$ use the whole chosen tree. In the frequency proof of request forest §4 classify whole designations relative to $U_0$, start with $U_0$, and choose $j=\min(|U_0|,k-u+1)$ at current size $u$. The same labels give at most $2k-5$ groups. Distinct exceptional clusters give distinct designated member angles within each group. This proves the very same exception count. Discarding an entire such cluster still loses at most $\binom{k-1}2$ member angles, since its **full** union has size below $k$. Applying the sparse forest inside each remaining cluster proves §1.

## 3. Large components at arbitrary strength

For any integer $2\le w\le\lfloor(m+2)/2\rfloor$, put $h=m+4-2w$. Then
$$
                Z_*(K)\ \ge\ Z(B)-Q(m,h),                            \tag{1}
$$
where $B$ is any spanning tight subfamily on $w$ blocks, $Z(B)$ is the unrestricted sum of [finite forest §1](finite-forest.md), and $Q(m,h)$ bounds the number of subsets of an $m$-set of size at least $h$ with pairwise intersections of size at most one. Indeed apply monotonicity (4) there with the fixed cutoff $w$. An external count survives the comparison of cutoffs. An internal selection of cost at most $w-1$ passes whenever $|I|\le m+3-2w$. Larger maximal families have pairwise intersection at most one, giving (1).

In particular $Q\le\binom m2/\binom h2$ by disjoint pairs, with zero possible when $h>m$. Take $w=\lfloor2m/5\rfloor$ for $m\ge5$. Then $Q\le25$ and by finite forest (7)
$$
             Z_*(K)=\Omega_{t,r}(m^{3/2}),\qquad
             \frac{2A}{m+\theta(Z_*(K)-1)}
                           =O_{t,r,\theta}(m^{-1/2})                 \tag{2}
$$
for every fixed $0<\theta\le1$. This applies to **all** tight components. The earlier finite reduction to slopes above two is thus strengthened to every positive slope. No assertion of a sharp power is made.

One host consequence, with the omission costs $X,Y$ of request forest, is
$$
 \sum_{K\ {\rm retained\ clean}}m_K^{3/2}
                  \ll_{t,r}(n-r)M+X,\qquad
 \sum_{K:\,m_K\ge u} A_K
                  \ll_{t,r} u^{-1/2}((n-r)M+X)+X+Y .               \tag{3}
$$
Indeed $m^{3/2}\ll_{t,r}m+Z_*$ by (2), and the sums of $m$ and of distinct requested unused pairs are bounded by the outside budget. Apply request forest (6) to bound the sum of $Z_*$. For the tail use the induced estimate $A_K\le D_0m_K$ on retained clean components and charge all others to the omissions. This is a tail on represented blocks, not on closure size.

## 4. A numerical interval at strength four

For partial $S(4,5,n)$ take $\theta=3/4$ and $\rho=204/245$. The local sufficient test is
$$
                        82A\le204m+153(Z_*-1).                       \tag{4}
$$
It holds for $m\le10$ by [request forest §6](request-forest.md) using the enlarged selections, and for **every $m\ge175$** by the calculation below. The range $11\le m\le174$ is not settled by these tests. The six-colour theorem through $k=19$ uses the separate price proof and holds independently of (4).

Take an unrestricted prefix of size $w$. Write $L$ for the largest maximal family size or zero if none, $c=w-L$, $a$ for the number of member angles in the prefix and $Z$ for its unrestricted count. The [depth bound](depth-layers.md) has $L_4=5+\sqrt{25+40/3}<56/5$. Hence
$$
     a\le f(w)=\min\{\binom w2,1+\lfloor28(w-2)/5\rfloor\}.
$$
With $a_c=\min\{\binom c2,6c\}$, the number of angles across the largest family and its complement is at most
$$
       x=\min\{Lc,2a_c+c,f(w)\},\qquad L\le x
$$
by the disjoint projections argument of finite forest §3 and the fact that every block is represented. Thus $a\le\min(f(w),a_c+x,\binom w2-\binom L2)$. If $L=0$ we have $Z=w(w-1)-2a$. Otherwise put $b=\min(L,c+1)$ and use
$$
 \begin{split}
         Z&\ge L-1,\\
  (b+2)Z&\ge w(w-1)-2a-(L-1)(L-b),\\
        2Z&\ge Lc-x+L-1 .
 \end{split}                                                        \tag{5}
$$
For the middle bound write $w(w-1)-2a=Z+\sum_I(i-1)(i+1)$ by (1) of finite forest. All except the chosen largest family have size at most $b$, and $\sum(i-1)\le Z$. For the last bound, at most $Z-(L-1)$ cross pairs are together in another maximal family, and at most $Z$ are neither member pairs nor covered by any maximal family, as in finite forest (6).

For $q$ sets contributing to $Q(m,h)$, the sum of pairs of incidences at common points is at most $\binom q2$. Its minimum for $qh=am+b$, $0\le b<m$, is $m\binom a2+ab$ after reducing each size to $h$. Cauchy also gives $q(h^2-m)\le m(h-1)$ when $q>0$. These bound $Q$ by explicit integer arithmetic.

[Checker](check_forest_tail.py) minimizes the implied unrestricted lower bound over $L=0,2,\ldots,w-1$, then maximizes the lower bound (1) over $w$ at each $11\le m\le1000$. It proves (4) from $m=175$ through $1000$ with minimum integer slack $306$ at $175$. The relaxation at $174$ gives slack $-253$, which is not an actual counterexample.

For $m>1000$ take $w=\lfloor2m/5\rfloor$. If $Z<5w$ then finite forest (6) forces $L>(w-23)/5\ge w/6$. Also $L\le13c$ by the cross bound, so $L\le13w/14$. Concavity gives $Lc\ge13w^2/196$, contradicting $Lc\le6w+2Z<16w$ for $w\ge400$. Thus $Z_*\ge5w-25\ge2m-30$, which suffices for (4) by $A\le f(m)$. No asymptotic input is needed for this last arithmetic step.

## 5. Two neighbours, sorted sizes and the complement of the prefix

[PROOF with finite arithmetic, provisional] The following improvements extend (4) to all $m\ge104$. Thus the remaining interval of the sufficient test is $11\le m\le103$.

**An outside block has at most two member neighbours in a maximal family.** This works for every $r>t\ge2$. Let $D\in K\setminus I$. The star consisting of $D$ and all its member neighbours is tight by the connected projection identity. Its intersection with $I$, if of size $j\ge2$, is tight. But $D$ meets $V(I)$ in at most $t-1$ points by closedness. All $j$ neighbours in $I$ must contain the same $(t-1)$-face of $D$, so they span $t-1+(\ell+1)j$ points by packing. Equality to $t+1+\ell j$ gives $j=2$. In particular use the extra cap $x\le2c$ in §4. In finite forest (6) one may use $L\le2(m-L)$ at all strengths by counting incidences with the largest family.

**Prefix loss.** Let $B$ be the chosen spanning prefix of size $2\le w\le\lfloor(m+1)/2\rfloor$. We may sharpen (1) to
$$
                 Z_*(K)\ge Z(B)-Q(m-w,m+3-2w).                      \tag{6}
$$
Trace each counted item of the unrestricted prefix individually. An old maximal family extends into a unique final maximal $I$ meeting $B$ precisely in that family. If the intersection has size $j$, the certificate $B$ itself has cost $w-j$. An old external request remains selected or disappears at the birth of a new maximal pair. In the latter case the pair extends to a maximal family $I$ with $j=|I\cap B|=1$, since extensions only add the current new block. The prefix plus the block killing the request gives a return certificate of cost $w-1$. These assignments to final internal selections are injective by the no-merger property of [finite forest §1](finite-forest.md) and the one loss per new pair in §2 there. If such a certificate does not fit, $2(w-j)>m-|I|+1$, so $|I\setminus B|\ge m+2-2w+j\ge m+3-2w$. Their traces outside $B$ still meet pairwise at most once. This proves (6).

**Sorted prefix bound at $(4,5)$.** In the unrestricted family of size $w$ list the maximal families in decreasing size order and put $x_j=i_j-1$. Write $X_q=\sum_{j\le q}x_j$. Stop at the actual list length. We have $X_q\le Z$. For $v$ points and $q$ sets with pairwise intersections of size at most one, the number of incidences is at most
$$
                  B(v,q)=\left\lfloor
                  \frac{\binom q2+v\binom{a+1}2}{a}\right\rfloor,
 \qquad v\binom a2\le\binom q2<v\binom{a+1}2,\quad a\ge1.
$$
This follows by summing $\binom d2\ge ad-\binom{a+1}2$ over element degrees. For $L>0$ the first size is $L$. Set $U_0=L-1$, $B_0=0$ and use
$$
 U_q=\min\left(U_{q-1},\left\lfloor\frac{B(w,q)-q}{q}\right\rfloor,
                     w-L\ \text{if }q\ge2\right),
$$
$$
 B_q=\min\big(B(w,q)-q,\ B_{q-1}+U_q,\
                        L-1+B(w-L,q-1)\ \text{if }q\ge2\big).
$$
Then $x_q\le U_q$ and $X_q\le B_q$. Indeed the first $q$ sizes have total at most $B(w,q)$, and each set after the first uses at least $x_j$ elements outside the largest one. In particular these bounds can omit the conditional terms at $q=1$. No more than $\binom w2$ sets can occur.

Using $X_q\le Z$ and $U_q$ nonincreasing gives
$$
 w(w-1)-2a_{\rm angles}=Z+\sum_j x_j(x_j+2)
 \le 3Z+\sum_{q:U_q>1}(U_q-1)
            \big(\min(Z,B_q)-\min(Z,B_{q-1})\big).                  \tag{7}
$$
Indeed $x_j(x_j-1)\le x_j(U_j-1)$, and summation by parts allows replacing cumulative masses by their upper bounds. The summation uses the initial segment before $U_q\le1$. If there are fewer actual sets the tail contributes only nonnegative terms to the upper bound. The checker verifies monotonicity of the computed $B_q$ on the used segment. The right side increases with $Z$.

[Integer checker](check_forest_majorant.py) adds the two-neighbour cap and (7) to the lower bounds of §4, using binary search up to the best previous value for each $w$, then applies (6) at each final size. Over $104\le m\le174$ the minimum slack in (4) is $169$ at $104$. The scalar relaxation at $103$ gives $-155$ and supplies no construction. With only the sorted bound added to §4 the last unresolved size was $159$. An intermediate exterior-count test brought it to $136$, the two-neighbour cap to $111$, and (6) to $103$. Only the final calculation and the separate argument at $m\ge175$ are needed. The earlier cases $m\le10$ remain as in §4.

The extended [prefix checks](check_finite_forest.py) passed 20,344 tests of an outside block against a maximal family and 4,875 comparisons of the actual final count to the bound (6) from earlier prefixes. The loop in the first diagnostic referred to a local block index set by a missing name. Replacing it by the full range of prefix indices fixed the test. The tests use complete member graphs and explicit subsets of the sampled small families. They are separate from the proof of the two-neighbour cap.
