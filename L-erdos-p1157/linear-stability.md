# Density and stability at the symmetric threshold with a shorter recursion

[PROOF, provisional hand proof for independent audit] We combine the qualitative tripartition of [half cap §6](half-cap.md), the two incident shadows in [paired refinement §6](paired-refinement.md) and the thin-row version of [one shadow splits §3](one-shadow-splits.md). The last input is used only at a fixed positive relative excess. This argument concerns ordinary linear triple systems. It does not show that the threshold cannot be approached.

**Update.** [Exponential stability](exponential-stability.md) replaces the error in (1) by $\exp(-ct)$, and extends §§6–7 to $\log(1/\partial)=o(t)$. Section 5 below retains the linear cut estimate at the earlier rate.

## 1. Statement

Let $\mathcal H$ have $n$ vertices, let $N$ count its four-edge sets spanning at most seven vertices and put
$$
      d=6|\mathcal H|/n^2,\qquad v=n/(1+N/n^2),\qquad t=\log^* v
$$
with binary iterated logarithms stopped at one. Use a tripartition $X_1,X_2,X_3$ maximizing the number of crossing triples. Let
$$
    \sigma=\frac{\#\{\text{noncrossing triples}\}}{n^2},
   \quad \Delta=\max_i\big||X_i|/n-1/3\big|,\quad
   \partial=(1/3-d)_+ .
$$
There exist absolute $c,C>0$ such that
$$
        \boxed{\quad \sigma+\Delta+(d-1/3)_+
                         \le C(\partial+e^{-c\sqrt{t}}).\quad}     \tag{1}
$$
In particular this improves the $O(1/\log^*v)$ error of [sampled angles §7](sampled-angles.md) in the upper bound on the number of triples. The constants in (1) are not optimized or made numerical. The dependence on $\partial$ in the stability estimate is linear.

We record the sequential version that suffices. There is no sequence with
$$
 s=\sigma+\Delta+(d-1/3)_+>0,\quad t\to\infty,\quad
         \partial=o(s),\qquad \log^2(1/s)=o(t).                   \tag{2}
$$
Indeed, failure of (1) for $C=j,c=1/j$ as $j\to\infty$ would give (2), since $s$ is bounded. We may assume $s\to0$ in (2). The qualitative density bound gives $d\to1/3$, and the qualitative stability of half cap gives $\sigma\to0$ by maximality. For the chosen partition the crossing shadow between the two smaller parts must have at least $(1/18-o(1))n^2$ pairs. The one-sided qualitative half cap on that rectangle of the symmetric shadow gives $\Delta\to0$. This also explains why using a maximizing partition need not assume any uniqueness of the qualitative partition.

## 2. Three input bounds

Write $\mathcal C$ for the crossing table and $F_{ij}$ for its $X_i,X_j$ shadow. The symmetric matrix $F$ denotes the **full** shadow of $\mathcal H$. In particular the degree $D(v)=\sum_w F(v,w)$ is twice the triple degree. The letter $v$ within a sum over vertices will denote a vertex.

* Every shadow of $\mathcal C$ has density at least $1/2-O(s)$, since $|\mathcal C|/n^2=d/6-\sigma$ and the sizes are $n/3+O(sn)$. Thus by [paired refinement (10)–(11)](paired-refinement.md) each $F_{ij}$ is within $o(sn^2)$ in cut norm of a matrix bounded between zero and $1/2$. In particular for $x\in X_i$, writing $k_x$ for the crossing triple degree,
$$
            \sum_{x\in X_i}\big|k_x-|X_j|/2\big|=O(sn^2).               \tag{3}
$$
Indeed the positive part is $o(sn^2)$ by the cut bound and the signed sum is $O(sn^2)$. Also $F_{ij}$ is within $O(sn^2)$ in cut norm of the constant $1/2$, by the same total-mass estimate.
* Outside $o(sn)$ vertices, simultaneously for all $i$,
$$
                      \sum_{w\in X_i}F(v,w)\le .17 n .            \tag{4}
$$
Here the constant is strictly above $1/6$. Otherwise there would be a set of $a\ge c_0 sn$ rows of the symmetric shadow, for a fixed $c_0>0$, with density at least $1/2+.005$ on $b=|X_i|$ columns. In the symmetric Latin table each ordered occupied pair has its unique third vertex as label, with $n$ possible labels. The reciprocal count including repetitions is $O(n^2+N)$ even if the row and column sets overlap. For pairs from different triples through the label, the two joining pairs are disjoint, so their two completions are distinct from each other and the original triples. Pairs from one triple cost $O(n^2)$. Restrict this table to the indicated rectangle. Apply the last bound of [one shadow splits §3](one-shadow-splits.md) with $m_0=1$, $c=n$ in that notation. Its number of stages is bounded by an absolute constant, and $n/a=O(1/s)$. The reciprocal of its lower bound for $Q_Z/(a^2 b)$ has iterated logarithm $O(1+\log^*(1/s))=o(t)$. But $Q_Z/(a^2 b)=O(1/(s^2 v))$ where here $v=n/(1+N/n^2)$. This contradicts (2). The fact that the number of stages is independent of the thin width is used here.
* At any vertex the link consists of disjoint pairs. For two distinct link edges the sum of the four joining shadow indicators is at most one, with a total positive error $O(N)=o(sn^3)$ over all angles. Indeed two joining pairs with completions give two new triples. If the pairs meet they cannot have one common completion since that would use two vertices of a link edge. For disjoint pairs a common completion is impossible by size. The four triples span at most seven points, with bounded multiplicity. We also use this estimate for any selected subset of ordered angles.

In the following take $\tau=10^{-4}$. Call $x$ regular if $k_x\ge (1/6-\tau)n$. The other vertices form a set $B$ of size $O(sn)$ by (3), since $\Delta=o(1)$. Triples containing at least two members of $B$ cost $O(s^2 n^2)=o(sn^2)$ by linearity.

## 3. A pair within one part

Take triples $(x,u,v)$ with $x,u$ regular and in the same part $X_i$. We claim that, with $X_j,X_l$ the other parts, all but $o(sn^2)$ such triples satisfy
$$
                  \sum_{w\in X_j\cup X_l} F(v,w) < .02 n.        \tag{5}
$$
Suppose a contrary list has $D_0\ge c_0 sn^2$ ordered triples. At pivot $x$ compare the link edge $(u,v)$ to each of the $k_x$ crossing link edges $(y,z)$. Denote the sum of all four joining indicators over the list and the crossing edges by $T$. Then
$$
                            T\le\sum_{\rm list} k_x+o(sn^3).      \tag{6}
$$
Here and below the notation $\sum_{\rm list}$ counts each ordered triple once.

For the term $F(u,y)$ the sum is at least the sum on the list of
$\sum_y F_{ij}(x,y)F_{ij}(u,y)$. Replace both factors by one common model $P$ between zero and $1/2$ from §2. The integrated error is $o(sn^3)$ since the list gives a zero-one mask on $(x,u)$ by linearity. In the first replacement fix $u$, and in the second fix $x$, using layer cake in the cut bound. Since $P(x,y)P(u,y)\ge(P(x,y)+P(u,y))/2-1/4$, returning the two linear terms to the original shadow at the same error cost gives the lower bound
$$
             \sum_{\rm list}\left((k_x+k_u)/2-|X_j|/4\right)
                        -o(sn^3).
$$
Use the other part as well. The combined lower bound for the $u$ terms is at least $\sum_{\rm list}(k_x-2\tau n)-o(sn^3)$ by regularity of $u$ and $\Delta=o(1)$.

For the term $F(v,y)$ replace only $F_{ij}(x,y)$ by $P$, now using the mask on $(x,v)$. For $0\le w\le1$,
$$
                       P(x,y)w\ge w/2-(1/2-P(x,y)).
$$
Keeping the original $F(v,y)$ as $w$, and returning the linear $P$ term, gives at least the list sum of
$$
             \tfrac12\sum_{y\in X_j} F(v,y) + k_x-|X_j|/2
$$
up to the same integrated error. The two $v$ terms together contribute at least $(.01-3\tau)nD_0-o(sn^3)$. This contradicts (6) and proves (5). In particular even pairs of regular vertices chosen for anomalous codegrees are covered in the full list estimate.

Let $B_0=\{v:D(v)\le .19 n\}\subseteq B$. By (4) and (5) all but $o(sn^2)$ triples with two regular vertices in the same part have their third vertex in $B_0$. An exceptional vertex in (4) costs at most $n$ triples. The small triple degree of vertices in $B_0$ will pay for their deletion.

## 4. A single exceptional vertex with two different regular parts

For $v\in B\setminus B_0$ group its link edges with regular endpoints in **different** parts by unordered pair of parts. Apart from $o(sn^2)$ edges in total, one pair of parts suffices at each $v$.

Indeed for any fixed $\eta>0$ there are only $o(sn)$ vertices having two such types each of size at least $\eta n$. For two types $ij,il$ compare every edge of one to every edge of the other at $v$. Three of the four joining pairs are across different parts. Each contributes at least half the product of the two sizes minus $O(sn^2)$, using the constant cut approximation of §2 on the two endpoint sets. The sets are genuine sets because a link is a matching. Thus for large $n$ the angle excess is at least $\eta^2 n^2/4$ at each such vertex. Apply §2. Since $|B|=O(sn)$, letting $\eta$ decrease proves the assertion.

Move each $v\in B\setminus B_0$ into the part complementary to its largest type, arbitrarily if all are empty. Keep the regular vertices in their original parts. Delete $B_0$ for the moment, writing $b=|B_0|$ and $n'=n-b$. By §§2–4 the number of noncrossing triples on the remaining vertices is $o(sn^2)$. In detail, triples of three regular vertices were already crossing except for the loss in §3. With one vertex in $B\setminus B_0$ the two regular endpoints can coincide in part only in the same loss, and otherwise the present largest-type argument applies. With two in $B$ use the pair bound of §2. The new part sizes are $n/3+O(sn)$.

## 5. Closing the estimate

At most $.095nb$ triples meet $B_0$ by the shadow degree bound there. The new crossing table thus still has size at least $n^2/18-O(sn^2)$, and each of its three shadow densities is at least $1/2-O(s)$. Apply [paired refinement §6](paired-refinement.md) again to this actual table with the same error scale and the original upper bound on $N$. The product of its two smallest part sizes is at most $(n'/3)^2$. Therefore
$$
       (1/18-o(s))n^2
       \le |\mathcal H|\le (n-b)^2/18+.095nb+o(sn^2).
$$
As $b=O(sn)$ and $.095<1/9$, it follows that $b=o(sn)$. Reinsert these vertices arbitrarily. This proves $\sigma=o(s)$ by the original optimality of the partition, and also $(d-1/3)_+=o(s)$.

Finally in the original maximizing partition the largest part has size at least $n(1/3+\Delta/2)$. Its two smaller parts have product at most $n^2(1/3-\Delta/4)^2$. Using their positive cut cap of §2 and the just-proved bound on $\sigma$ gives
$$
           1/18-o(s)\le \tfrac12(1/3-\Delta/4)^2+o(s).
$$
Thus $\Delta=o(s)$, contrary to (2). This proves (1).

In the maximizing partition, each crossing shadow differs from $1/2$ in cut norm by $O((\partial+\exp(-c'\sqrt t))n^2)$ for some $c'>0$. To see this if the bound fails for every constant and exponent, adjoin the largest normalized crossing cut discrepancy to $s$ in (2). It too tends to zero by [half cap §6](half-cap.md) or by its rectangle bound and the crossing mass. The same proof applies and §2 now bounds the positive discrepancy by $o(s)$. With $\sigma,\Delta,\partial=o(s)$ and the crossing mass this also bounds the negative one by $o(s)$. This proves the claimed extension. It is an estimate on cuts, not an edit-distance approximation of a zero-one matrix by the constant $1/2$.

## 6. The first-order location and price of the exceptions

Suppose now that $d=1/3-\partial$ with
$$
             0<\partial\to0,\qquad
             \log^2(1/\partial)=o(t).                            \tag{7}
$$
This is conditional on such a sequence existing. In **any** maximizing partition there is a set $L$ of $\ell n=O(\partial n)$ vertices such that

* outside $L$ there are $o(\partial n^2)$ noncrossing triples,
* each $x\in L$ has at most $(1/6+o(1))n$ neighbours in the full shadow, of which all but $o(n)$ lie in a single part that can depend on $x$,
* the full system has $o(\partial n^2)$ crossing triples meeting $L$.

The errors within individual links are uniform on the chosen set. Put
$$
        \alpha=\max_i |X_i\setminus L|/n-(1-\ell)/3 .
$$
Then
$$
   \boxed{\quad 12\sigma\le\ell+o(\partial),\qquad
          \ell+6\alpha\le6\partial+o(\partial).\quad}              \tag{8}
$$
In particular $\sigma\le(1/2+o(1))\partial$ and $\Delta\le(4+o(1))\partial$. There is no assertion of sharpness. If the minimum triple degree exceeds $(1/12+c_0)n$ for any fixed $c_0>0$, all but $o(\partial n^2)$ triples cross without deleting a vertex.

**Proof.** By (1) the original $\Delta,\sigma$ are $O(\partial)$. Run §2 at scale $\partial$ in place of $s$. For every fixed $\eta\in(0,.01)$, outside $o_\eta(\partial n)$ exceptional vertices every vertex has at most $(1/6+\eta)n$ neighbours in each individual part. Indeed the excess in the thin rectangle argument is bounded below by a positive constant depending on $\eta$. Call a vertex regular when $k_x\ge(1/6-\tau)n$ with $\tau=\eta/20$. Equations (3) and (7) leave at most $O_\eta(\partial n)$ irregular vertices. At most $o_\eta(\partial n^2)$ triples contain two irregular vertices.

In (5) replace $.02$ by $\eta$. The two terms contributed by $v$ on a contrary list are now at least $(\eta/2-3\tau)nD_0-o_\eta(\partial n^3)$, while the possible slack in the two terms from $u$ is only $2\tau nD_0+o_\eta(\partial n^3)$. Therefore, apart from $o_\eta(\partial n^2)$ triples, whenever two regular vertices in one part occur together the remaining vertex has at most $\eta n$ neighbours outside that part. We also discard triples meeting the exceptional vertices of the thin rectangle test. Let $L_\eta$ consist of all vertices passing the individual part bounds and having at most $\eta n$ neighbours outside some one part. They have full shadow degree at most $(1/6+2\eta)n$. Each has crossing degree at most $\eta n$, since one of the other endpoints of a crossing triple must be outside the chosen part, and these endpoints are distinct across the link. Thus $L_\eta$ consists of irregular vertices, and in fact $|L_\eta|=O(\partial n)$ with the constant **independent** of $\eta$, by (3).

For a vertex outside $L_\eta$ with two regular link endpoints of different parts, the argument of §4 applies whenever the vertex is irregular. Move the irregular vertices outside $L_\eta$ to the parts specified there. Only $o_\eta(\partial n^2)$ noncrossing triples remain on the complement of $L_\eta$. In the original partition at most $o_\eta(\partial n^2)+\eta n|L_\eta|$ triples there could have been noncrossing, by maximality applied to the entire system. The second term accounts for every originally crossing triple touching $L_\eta$, even if it is lost in the move. Choose $\eta$ decreasing sufficiently slowly to zero and put $L=L_\eta$. This proves all three assertions on its location.

The number of triples meeting $L$ is at most $(1/12+o(1))\ell n^2$ by summing half the shadow degree. This gives the first inequality of (8). The crossing table outside $L$ still has all three densities at least $1/2-O(\partial)$. Apply paired refinement §6 to the product of its two smaller parts, bounded above by $n^2((1-\ell)/3-\alpha/2)^2$. Hence
$$
 \frac1{18}-\frac{\partial}{6}
 \le\frac12\left(\frac{1-\ell}3-\frac{\alpha}2\right)^2
                  +\frac{\ell}{12}+o(\partial)
 =\frac1{18}-\frac{\ell}{36}-\frac{\alpha}{6}+o(\partial).
$$
This gives the second inequality of (8). Reinserting $L$ gives
$$
   \max_i\left(1/3-|X_i|/n\right)\le 2\alpha+\ell/3
          \le 2\partial+o(\partial),\qquad
   \max_i\left(|X_i|/n-1/3\right)\le \alpha+2\ell/3
          \le 4\partial+o(\partial).
$$
This proves the claimed bound on $\Delta$.

## 7. A common exceptional set for competing partitions

Under (7) keep **one** maximizing partition $\mathcal P$ and its set $L$ as in §6. Let $\mathcal R$ be any other tripartition. Relabel its parts optimally and let $A$ be the set of vertices assigned differently. With $\deg$ denoting triple degree, we have
$$
 \#\operatorname{cross}(\mathcal P)-\#\operatorname{cross}(\mathcal R)
     =o(\partial n^2)
 \quad\Longleftrightarrow\quad
 \sum_{x\in A\setminus L}\deg(x)=o(\partial n^2).                 \tag{9}
$$
In the implication from right to left it suffices to have the degree bound for any permutation. In particular every arbitrary reassignment of $L$ costs only $o(\partial n^2)$ crossings. At minimum triple degree $(1/12+c_0)n$ all near-maximizers coincide outside $o(\partial n)$ vertices up to permutation, in the pairwise sense.

First suppose the left side of (9) holds. There are $O(\partial n^2)$ noncrossing triples in $\mathcal R$. Within any one part $R$ of $\mathcal R$ and for any distinct $i,j$, the crossing shadow for $\mathcal P$ between $R\cap X_i$ and $R\cap X_j$ has at most this many pairs. The cut estimate after (3) gives
$$
                  |R\cap X_i||R\cap X_j|=O(\partial n^2).
$$
For each $X_i$ some $R$ contains at least $|X_i|/3$ vertices from it. These choices must be distinct and the remaining intersections all have size $O(\partial n)$. Hence $|A|=O(\partial n)$.

For the converse, the degree condition by itself gives $|A|=O(\partial n)$, since $|L|=O(\partial n)$ and all but $O(\partial n)$ vertices have crossing degree at least $n/7$ by (3). Thus in either case we may assume this bound on $A$.

Triples meeting both $L$ and a **different** moved vertex cost at most $|L||A|$ by linearity. On all other triples touching $L$, crossing for either partition requires at least one endpoint outside the single part supporting almost the entire link in §6. Hence $o(\partial n^2)$ triples touching $L$ cross in either partition. Outside $L$, triples with two moved vertices cost at most $\binom{|A|}2$, and the noncrossing triples for $\mathcal P$ cost $o(\partial n^2)$. Every crossing triple there with exactly one moved vertex ceases to cross. Consequently whenever $|A|=O(\partial n)$ the loss of crossing triples is
$$
               \sum_{x\in A\setminus L}\deg(x)+o(\partial n^2).
$$
This gives both implications. It also shows that the sets of crossing triples for competing near-maximizers have symmetric difference $o(\partial n^2)$ even if a positive fraction of the exceptional vertices can be reassigned.

Here is one finite version of the last error bound. For each vertex $x\in L$ let $z(x)$ be the minimum, over the three parts, of the number of neighbours outside that part, let $a_0=|A\setminus L|$, and let $M_0$ count old noncrossing triples avoiding $L$. The absolute error is at most
$$
      \sum_{x\in L}z(x)+\binom{|A\cap L|}2+3a_0|L|+3\binom{a_0}2+4M_0 .              \tag{10}
$$
In the first term, a triple with just one moved vertex in $L$ must use an outside neighbour to change status. Charge triples with two moved vertices in $L$ and none elsewhere by the second term. Among all remaining triples meeting $L$ and a moved vertex outside $L$ the absolute error per triple is at most three. Outside $L$ an originally crossing triple with two or more moved vertices costs at most three and any originally noncrossing one costs at most four.

## 8. Vertices forced by local optimality

This last consequence does not need (7). Keep a maximizing partition $\mathcal P$, let $k_x$ count the crossing triples through $x$, let $N_x$ count the configurations whose support contains $x$, and write $\chi$ for the largest unnormalized cut discrepancy from $1/2$ of the three crossing shadows for $\mathcal P$. If a second partition $\mathcal R$ is locally maximal under moving a single vertex and differs, after relabelling, at $m$ vertices, every moved vertex satisfies
$$
                      k_x(k_x-2m)_+\le 24 N_x+6\chi.              \tag{11}
$$
In fact fix such an $x$ and count the link pairs of the type that would make $x$ cross at its new position while keeping the old parts of its neighbours. Let their number be $b$. Changing the positions of all other moved vertices affects at most $m$ pairs since the link is a matching. Local optimality gives $b+m\ge k_x-m$. The two old types are distinct. As in §4 the sum of the four joining indicators on all $k_x b$ comparisons is at least $3 k_x b/2-3\chi$. Its upper bound is $k_x b+12 N_x$ because the excess over one is bounded by the number of unordered pairs of occupied joins. The two ordered initial triples can be selected in at most twelve ways in each configuration and the remaining two triples specify the joins. This proves (11).

In particular, suppose $t\to\infty$ and $d\to1/3$. For each fixed $\kappa>0$, all maximizing partitions can be aligned to a common one so that, **simultaneously** on the set $k_x\ge\kappa n$, at most $672N/(\kappa^2 n^2)$ vertices can ever change part. Indeed the intersection argument of §7 now gives $m=o(n)$ uniformly, since $\chi=o(n^2)$ and $\sigma=o(1)$. For large $n$, any such moved vertex must have $N_x\ge \kappa^2 n^2/96$. Sum over the common exceptional set using $\sum_x N_x\le7N$. This bound also works for a family of single-vertex local optima each with $o(n^2)$ noncrossing triples, provided the latter error is uniform. At $N=o(n^2)$ every vertex with $k_x\ge\kappa n$ is fixed, and if all vertices pass that test the maximizing partition is unique up to relabelling.

For maximizing partitions, put $\lambda=\partial+\exp(-c\sqrt t)$ with $c$ small enough for both (1) and the cut conclusion of §5. The same argument gives $m=O(\lambda n)$ and $\chi=O(\lambda n^2)$. Thus the simultaneous bound also holds when $\kappa$ varies with $\kappa\ge C\sqrt{\lambda}$ for a sufficiently large absolute $C$. All these criteria use the crossing degree in one reference partition. A large total degree alone is not being substituted for that test.
