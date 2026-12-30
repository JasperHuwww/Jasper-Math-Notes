# Putting whole records in compatible partial Latin tables of classes

[PROOF, provisional hand proof] We use [three-axis tiles](three-axis-tiles.md) and the tip estimate of [cross tiles (5)](cross-tiles.md). The new step is to choose a common partition on the **middle labels** by sampling edges in a bipartite graph of pairs of classes. The covers at the two outside cells can be different.

## 1. Statement

Use the half regime, $N=O(n^2)$ and local saturation of a graph $D$ of negligible unsigned reversal pairs, with $I,J$ as in cross tiles §1. Fix a scale $m=\lfloor n/r\rfloor$ of label tiles and its groups $\mathcal A$ on $I$, of union $I_0$. Here $m,r\to\infty$ and all groups have size $\Theta(m)$. Consider any $\Omega(n^3)$ list of triangles
$$
          (a,i,t),\quad (x,j,t),\quad (x,i,v),
        \qquad i\in I_0,\ j\in J,\ D(i,j)=1,                     \tag{1}
$$
with all three outside pairs of $(a,j,v)$ missing. Such lists exist even with the middle cell in an arbitrary dense mark by [cross tiles §2](cross-tiles.md) and the angle flips.

On a further positive-density sublist there are six families of classes on the six roles $a,x,i,j,t,v$, each family disjoint, with $O(r)$ classes of sizes $\Theta(m)$. The $i$ classes are original groups from $\mathcal A$. The classes give four partial Latin tables
$$
 \begin{array}{c|c|c}
       \text{table}&\text{roles}&\text{incidences}\\ \hline
       Q & a,i,t &\text{first cell}\\
       P & x,i,v &\text{third cell}\\
       R & x,j,t &\text{middle cell}\\
       S & a,j,v &\text{missing tip}.
 \end{array}                                                       \tag{2}
$$
All three actual tables here are submarks of the real table. The fourth is a list of tips, each of **original** multiplicity at least $\alpha n$ for a fixed $\alpha>0$. Each table has $\Theta(r^2)$ hit triples, each supporting $\Omega(m^2)$ distinct incidences on original vertices. We only require the partial Latin property of $S$ on classes. The two partitions of the physical row part may differ, as may the two partitions of the symbol part.

There are $\Omega(n^4)$ records
$$
 (a,i,t),(x,j,t),(x,i,v),\quad
 (a,l,u),(p,j,u),(p,l,v),\quad (p,i,w)                             \tag{3}
$$
with the first and second representations in this sublist, the seventh cell in the **same table $P$** as the third and sixth cells, and $G(p,v)=1,G(x,w)=0$. Here $G$ denotes the global row-symbol shadow. In particular with $t,u$ fixed and the classes of $i,j$ fixed, the classes of all remaining variables in (3) are prescribed. The classes in (2) are used consistently, so $p$ has the role of $x$, $l$ of $i$, $u$ of $t$ and $w$ of $v$.

## 2. A sparse graph on pairs of classes

Cover the $I_0$ cells by the bounded list from three-axis tiles with sufficiently small fixed loss. Each specified outside cell extends to at most $n$ occurrences, by choosing $j$. Keep the tips of multiplicity at least $\alpha n$ using cross tiles (5). By pigeonholing the cover, we can require the two outside cells to lie in two particular members $Q,P$, in that order. Their label partitions agree. All losses so far preserve $\gg n^3$ occurrences.

Write $B,C$ for the classes of $x,t$ in $P,Q$, and $U,V$ for those of $a,v$ in $Q,P$. The symbol $V$ in this note denotes a class. Use a bipartite graph $\mathcal G$ on the two pairs of classes
$$
                       b=(B,C),\qquad d=(U,V).
$$
Join them when there is an $i$ class $A$ with $(B,A,V)\in P$ and $(U,A,C)\in Q$ at the class level. That $A$ is unique. Given either pair and $A$, the other pair is determined. Moreover, **the neighbours of each vertex form a matching** between the two components of the opposite vertex. For example at $d$ either $B$ with $V$, or $C$ with $U$, determines $A$ and then the other component. These are all partial Latin lookups. Each part of $\mathcal G$ has $O(r^2)$ vertices, its degrees are $O(r)$ and its edge count is $O(r^3)$.

For each $j$ define $e_j(b)$ to count its different middle cells at $b$, and $h_j(d)$ its different retained tips at $d$. Both are $O(m)$, and
$$
 \sum_b e_j(b),\ \sum_d h_j(d)=O(n),\qquad
 \sum_j e_j(b),\ \sum_j h_j(d)=O(m^2).                             \tag{4}
$$
The assertions about real cells follow from partial Latin uniqueness. For the tips any two of $a,j,v$ have at most $1/\alpha$ possible values of the third because their heavy representations are separated by the inner label. To check the last case, at fixed $a,v,i$ the incident symbols and rows give $t=P_i a$ and $x=T_i v$, then $j$ is determined by $x,t$.

We may retain only occurrences with
$$
                         e_j(b),h_j(d)\ge\kappa m                 \tag{5}
$$
at small fixed $\kappa>0$. Indeed at fixed tip and group $A$, all representations use the same $b$ and have different middle cells. There are $O(n^2 r)$ choices of tip and group. Thus $e_j(b)<\kappa m$ costs $O(\kappa n^3)$. Conversely at fixed middle cell and group $A$, all tips are at the same $d$, and they are distinct since $x,v$ determine $i$. This gives the other bound. Use the original counts in (5) for both tests.

For each $j$, let $G_j$ consist of the edges $bd$ of $\mathcal G$ still used by that label. Both parts of $G_j$ have size $O(r)$ by (4) and (5). Each edge in this graph accounts for at most $O(m^2)$ occurrences at $j$, by choosing a middle cell and an $i$ in the uniquely determined $A$. In particular
$$
                         \sum_j |G_j|\gg n r^2                     \tag{6}
$$
where graph size denotes edges. We can retain only the edges accounting for at least $\lambda m^2$ occurrences, at cost $O(\lambda n^3)$, and still have (6) for the resulting graphs.

## 3. Grouping the middle labels with a sampled rectangle

For an edge $bd$ of $G_j$ a possible centre is an edge $b_0d_0$ of $G_j$ with $b d_0,b_0 d$ also in $G_j$. There are $\Omega(nr^4)$ choices in total of $j,bd,b_0d_0$. Indeed a positive fraction of the $j$ have $\gg r^2$ edges, then use two Cauchy steps for ordered four-cycles on $O(r)$ vertices per side. Each edge at $j$ has at most $O(r^2)$ possible centres. Thus $\gg nr^2$ choices of $j,bd$ have at least $\xi r^2$ possible centres, for some fixed $\xi>0$. These carry $\gg n^3$ original occurrences by the last trimming in §2.

Independently sample each edge of $\mathcal G$ with probability $r^{-2}$. For any one of these choices of $j,bd$, a possible centre is sampled with probability at least $1-\exp(-\xi)$. Control the following degrees of the sample:
* at $j$, the number of sampled edges of $G_j$,
* at $b$, the number of sampled $b_0d_0$ with $b d_0\in\mathcal G$,
* at $d$, the number of sampled $b_0d_0$ with $b_0 d\in\mathcal G$.

Each has bounded expectation. For the last two there are at most $O(r^2)$ candidates by the maximum degree of $\mathcal G$. Discard all choices with any of the three degrees above a sufficiently large constant $K$. By Markov and the union bound the probability of success for each choice is still bounded below. Assign each $j$ to one of the sampled edges of $G_j$ uniformly, skipping empty lists. With probability bounded below its assigned centre works for the given edge. Linearity gives a deterministic outcome with $\gg n^3$ occurrences. We may impose also at most $C r$ sampled edges in total: the probability of exceeding that bound is $O(1/C)$, and the total occurrence count never exceeds $n^3$.

Use the assigned centre as the name of the $j$ class. Each class contains $O(m)$ labels since its labels all have $e_j(b_0)\ge\kappa m$ and (4) applies. For table $R$, at fixed $B,C$ there are at most $K$ possible classes of $j$, by the second degree test. At a fixed class of $j$ the pairs $B,C$ form a submatching of the neighbours of $d_0$ in $\mathcal G$. For $S$ the third degree test and the neighbours of $b_0$ give the same conclusion. Thus the four tables have bounded pair loads, and the only possible class conflicts are multiple middle-label classes over one $b$ or one $d$.

For each $b$ choose one of the used classes of $j$ uniformly. Independently do the same at each $d$. Requiring both choices retains at least a $K^{-2}$ fraction in expectation. Now all four tables are partial Latin on the classes. Each has $O(r^2)$ hit triples. Discard triples with fewer than $c m^2$ distinct incidences for small fixed $c$, in each table using counts before this deletion. Each incidence lies in at most $n$ occurrences. Thus the total loss is $O(cn^3)$. To be precise about the lower bounds after deletion, either retain those pre-deletion incidence lists as the tables in (2), restricted to hit triples of the surviving list, or repeatedly remove a current low triple, charging each removed triple only once. The latter method gives the same bound and makes all incidences used. This proves the first assertion including the size bounds by (4) and the corresponding real pair loads. For example a class of $j$ used in $R$ has size $\gg m$ since one $j$ has only $O(m)$ middle cells there.

## 4. Recovering the seventh actual cell

For $\gg n$ fixed labels $j$ there are $\gg n^2$ retained occurrences. At one such $j$ form a tripartite graph on $x$, $i$ and $(a,v)$, using the three edges of each triangle of the list in (1). The third part has $O(n)$ vertices by (4). The generating graph triangles are edge-disjoint. Indeed $x,i$ give $t=P_j x$ and both $a,v$; at fixed $a,v$ the label $i$ determines $t,x$, and conversely $x,v$ give $i$.

Graph triangle removal gives $\gg n^3$ graph triangles per such $j$. For any graph triangle $(p,i,(a,v))$ use the generating occurrences on the edges $(i,(a,v))$ and $(p,(a,v))$ as the first and second representations of (3). The edge $p,i$ supplies its own generating occurrence, whose third cell gives the seventh edge $(p,i,w)$ in $P$. The data are recovered from the record, so there is no multiplicity loss. The $O(n^3)$ single-representation choices in total are negligible. Always $G(p,v)=1$, and $G(x,w)=1$ costs $O(N n)=O(n^3)$ on distinct representations by the double-positive charge at $i$, since only $j$ is free after specifying $x,p,i$.

Finally fix $t,u$, the class $A$ of $i$ and the new class $J_0$ of $j$. In $Q$ first recover the class of $a$ from $A,t$, then that of $l$ from $a,u$. In $R$ recover the classes of $x,p$ from $J_0$ and $t,u$. In $P$ use $i,x$ and $i,p$ to obtain the classes of $v,w$. These are unambiguous in each role, including when $Q$ and $P$ use different partitions. The statement of §1 follows.

## 5. The relative multiplicity obstruction

For each retained record let $\omega=(t,u,A,J_0)$ be the parameter in §4. Write $q_\omega(v,w)$ for the number of retained records at this parameter and this ordered pair. Then
$$
     \sum_{\omega,v,w} q_\omega(v,w)^2=o(n^4m).                  \tag{7}
$$
In fact any list of $O(m)$ candidate pairs at each $\omega$ captures $o(n^4)$ records. This is [prism separation §2](ramsey/prism-separation.md) at the new scale. We use a one-sided angle charge to save the required factor $n/m$. There is no local flip assumption.

At fixed $\omega$ the table of records has indices $i,j$ and entries $(v,w)$. The label $l=M_u T_i t$ depends only on $i$ there, where $M_z y$ denotes the label at $(y,z)$. Write $x_k=T_k t,\ p_k=T_k u$. Each of $(i,j),(i,v),(i,w),(j,v),(j,w)$ determines the record by the actual matchings. In particular $q_\omega(v,w)\le C m$.

Keep just records on the candidate lists. Make a graph on the three parts $i,j,(v,w)$ as in prism separation. There are $O(m)$ vertices because of (2) and the list bound, and the generating triangles are edge-disjoint. For any graph triangle $(i,k,(v,w))$, use the record at the edge $(i,(v,w))$, writing $j$ for its actual middle label. The edge $i,k$ means that at this same $i,l$ we have $v_k=P_i x_k=P_l p_k$. The edge $k,(v,w)$ gives
$$
                   G(p_k,v)=1,\qquad G(x_k,w)=0.                 \tag{8}
$$
There are two cases.

1. If $G(p_j,v_k)=1$ there is a double positive at $l$, with $v=P_l p_j$. This includes the repeated case $p_j=p_k$. There are $O(n^2+N)$ choices of $(l,p_j,p_k)$. Given these, specify $i,u$. Then $v,v_k$ are known, $x_j,x_k$ follow by inverting $P_i$, the middle labels follow from $u,p_j,p_k$ and $t=P_j x_j$. This costs $O(n^4)=o(n^4 m)$.
2. If $G(p_j,v_k)=0$ there is a double negative at $i$, since $w=P_i p_j$ and $v_k=P_i x_k$. By the global angle estimate there are $o(n^3)$ choices of $(i,p_j,x_k)$. Specify $j,k$ from a common middle class in at most $O(nm)$ ways over all classes, since the classes are disjoint of size $O(m)$. They give $u=P_j p_j,\ t=P_k x_k$, determining the parameter and both generating records at $i$. This costs $o(n^4m)$ as well.

This ordering of the charges is essential. The double-negative estimate with $n^2$ choices for a further pair gives no such conclusion.

There are at most $O(n^2r^2)=O(n^4/m^2)$ parameters and at most $O(m^2)$ records at each. Positive retained mass on candidate lists would thus give $\gg n^4/m^2$ parameter graphs with $\gg m^2$ edge-disjoint triangles. Graph triangle removal at order $O(m)$ gives $\gg n^4m$ graph triangles in total, a contradiction. Taking as candidates the pairs with $q_\omega(v,w)\ge\delta m$ for fixed $\delta>0$ proves (7) by the maximum bound and then $\delta\downarrow0$.

In particular, at positive mass of parameters the number of distinct pairs exceeds every fixed multiple of $m$, while both single sets of entries are of size $O(m)$. The conclusion is relative to the list and the specified parameters. It does not bound the full original multiplicity by $o(m)$.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_record_classes.py) used 82 small cyclic and binary partial tables, testing 40,979 class-pair squares, 16,200 successful sampled centre choices on fibres, 31,815 recombinations and the keys at 3,815 records. The random sample alone exercised only one off-diagonal charge. Two forced binary examples were added to test both cases in §5. In total the checks included three off-diagonal graph triangles, two with a double positive and one with a double negative. The finite examples use quotient middle classes for the recombination checks and test the sampled-centre construction separately. They do not verify the removal lemma or any limiting hypotheses.
