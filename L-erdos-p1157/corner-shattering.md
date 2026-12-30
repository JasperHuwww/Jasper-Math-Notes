# Growing query sets with all marked three-state answers

[PROOF, provisional hand proof] The query length here increases with the host. A ternary splitting argument replaces the regular partition in [corner patterns §3](corner-patterns.md). The cost is a restriction on the upper family, expressed through the total number of positive responses. No cut or inverse theorem is needed for the estimate in its two-statistic form.

## 1. Statement

Use [corner patterns §1](corner-patterns.md) with its separate upper and lower marks. The three states are $+$ (a marked bottom pair), $-$ (a marked third cell but no fourth cell in the host), and $*$ (the query letter is absent at the first column of the upper wedge, even in the host). A position with none of the states cannot witness any answer. Assume at least $\delta n^4$ positive responses for a fixed $\delta>0$. As in [corner overlap §1](corner-overlap.md) take $R$ equal to the ordered both-positive count in the $XY$ projection divided by $n^2$, with repetitions, and $\nu$ equal to the ordinary repeated-rectangle count divided by $n^5$. Use $R_H$ for the analogous ordered count in the column-letter projection $H$, matched by row. Set
$$
          D=\max(R\nu,R_H/n),\qquad q=\lfloor D^{-1/6}\rfloor .
$$
Suppose $D\to0$. In particular this follows under the assumptions of corner patterns, since $R_H\le1+4N/n^2$. Both $R,R_H\ge\delta$ by the diagonal, so $q\to\infty$, $q^6\le n/\delta$ and $\nu\le q^{-6}/\delta$.

There are constants $c_\delta,C_\delta>0$ with the following properties for sufficiently large orders along this sequence.

1. For at least $c_\delta n^2$ ordered pairs of upper letters $(a,u)$, a uniform sample of $m=\lfloor C_\delta\log q\rfloor$ distinct query letters contains, with probability tending to one uniformly on those pairs, a set of $d=\lfloor c_\delta\log q\rfloor$ queries on which **every** one of the $3^d$ words is realized by at least $n/\sqrt q$ different eligible upper wedges of that key. Having a word means realizing every specified state on that same wedge.
2. One can choose **one common set** of $d$ queries working for at least $c_\delta n^2/2^{m+1}$ keys. From those keys one can take $q$ with disjoint letters, or a full $l$-by-$l$ grid of keys for any prescribed fixed $l$ upon decreasing the two constants depending also on $l$. The grid has keys $(a_i,u_j)$, with the $2l$ letters distinct.
3. For either selection in item 2, take a wedge for every word for every chosen key. All the upper rows, all their columns, the new rows at $+,-$ and the new letters at $+$ can simultaneously be taken fresh and distinct within each part. Only the key and query identifications are prescribed.

In a cell mark of size $\alpha n^2$ take $\delta=\alpha^4$. In an arbitrary family of $\alpha n^3$ ordered wedges take $\delta=\alpha^2$, requiring upper and positive bottom pairs to belong to that family as in [corner patterns §6](corner-patterns.md). At $N=O(n^2)$ and fixed positive density the required $D\to0$ follows via [ordinary scarcity §1](ordinary-scarcity.md), including that note's inverse-theorem input. There is no asserted power rate for $\nu$ from that input. If $\nu\le n^{-\xi}$ at quadratic count with fixed $\xi>0$, then $d\gg_{\delta,\xi}\log n$.

## 2. Splitting every large subfamily after a deletion

Keep only wedges with at least $\rho n$ positive responses, $\rho=\delta/2$. There remain at least $\delta n^3/2$ wedges. Put
$$
 \gamma=\frac{(\rho\delta/8)^4}{1024},\qquad
 \theta=\gamma/64,\qquad \beta=\gamma/2 .
$$
At each key greedily remove disjoint subfamilies $\mathcal U$ of size at least $n/q$ for which fewer than $\gamma n$ letters each give $+$ and $-$ on at least a $\gamma$ fraction of $\mathcal U$ apiece. Stop when no such subfamily remains. At most $q$ deletions occur at each key since its wedges are indexed injectively by their first column $y$.

The total number removed is below $\delta n^3/8$ for large $n$. Otherwise apply [corner patterns (1)](corner-patterns.md) to the union of the removed families with the **original** bottom test. It has at least $\rho\delta n^4/8$ positives. Each deleted family uses just one string by taking the majority of the two states at each query. Its error count is at most $2\gamma n|\mathcal U|$, including the lost queries. Thus
$$
        (\rho\delta/8)^4/16
        \le 4\gamma+2(4q^2 R\nu/(\rho\delta/8)^2)^{1/3},
$$
impossible since $q^2R\nu\le q^{-4}$. Ignored and unavailable answers cost nothing in this step. Discard equal-letter keys and remaining families smaller than $\delta n/8$. At least $\delta n^2/8$ keys still have families of size at least $\delta n/8$.

For **each** remaining subfamily of size $r\ge n/q$, at least $\beta n$ queries have each of the three states on at least a $\theta$ fraction. Otherwise at least $\beta n$ of its two-way splitting queries have fewer than $\theta r$ unavailable answers. Let $Y_0$ be the $r$ first columns and $B$ these $b_0\ge\beta n$ queries. On $Y_0\times B$ the density of $H$ is at least $1-\theta$. The number of ordered pairs in this rectangle matched by the same row is at least $(1-\theta)^2r^2 b_0^2/n$ by Cauchy. A missing cross costs at most $r$ pairs per hole in each direction since that letter occurs at most $r$ times on $Y_0$. Thus
$$
       (1-\theta)^2 b_0/n\le 2\theta + R_H n^2/(r^2 b_0)
                         \le 2\theta+q^2 R_H/(\beta n).
$$
This contradicts $2\theta=\beta/16$ for large $n$. No control on the density of $H$ on an arbitrarily small cut was used.

## 3. A common sample, adaptive splits and all words

Take $m=\lfloor C_\delta\log q\rfloor$ with $0<C_\delta\le1/(4\log(1/\theta))$. In particular $3^m\le q^{1/4}$. For a fixed retained key sample $m$ letters without replacement. On a node carrying the current family of wedges, at the next letter split into the three state classes if all have relative size at least $\theta$. In a split discard the ignored class. Otherwise keep the whole family in a single child, with that letter unused on this branch. All families reached have size at least $(\delta/8)\theta^m n\ge n/\sqrt q$ for large $n$.

Traverse this tree by an independent uniform choice among three children at each split. In the joint law of letters and choices, the conditional probability of a split at every step before seeing the next letter is at least $\beta/2$ by §2 and $m=o(n)$. Denote the number of splits along the random path by $J$. Then
$$
         \mathbb E 2^{-J}\le(1-\beta/4)^m .
$$
Consequently with probability at least $1-\exp(-\beta m/8)$ over the sample, the conditional path average of $2^{-J}$ is at most $\exp(-\beta m/8)$. On such a sample the path mean of $J$ is at least $\beta m/(8\log 2)$.

Fix the sample. At every node count the subsets of the remaining query positions on which all words occur with multiplicity at least $n/\sqrt q$ in that node. At leaves the empty set counts. At a skip the parent count dominates its child count. At a split the parent realizes the union of the three child collections, and also the intersection with the current position adjoined to every set in it. The two collections at the parent are disjoint. Their total size is at least half the sum of child counts, by considering membership in one, two or three children. Thus the root count dominates
$$
     \mathbb E_{\rm path}(3/2)^J
         \ \ge\ \exp\left(\frac{\beta\log(3/2)}{8\log 2}m\right)
$$
on the good samples. This step keeps the witness multiplicity because each extended word uses just one of the three children. It does not require the different branches to split at the same later positions.

For $0<z<1/2$ the number of subsets of size at most $zm$ is at most $\exp(m[-z\log z-(1-z)\log(1-z)])$, by the binomial theorem. Choose $z$ with this exponent coefficient strictly below the one just obtained. A set of at least $zm$ positions works. Reducing the set preserves multiplicities, so take $0<c_\delta<\min(\delta/16,z C_\delta/2)$. This proves item 1. The proof uses the same $m$ positions at every node at a given depth. In particular no union bound over the nodes is required.

## 4. Synchronization and fresh vertices

Write $h_{aubv}$ for the number of ordered positive rectangles $[a,u\,;\,b,v]$. Then $\sum h_{aubv}^2\le\nu n^5$. For a uniform sample as in §3 the expected number of keys with **any** sampled letter $b$ having $\max_v h_{aubv}>n/q^2$ is at most
$$
                 \frac mn \frac{q^4}{n^2}\nu n^5
                    \le \frac{m n^2}{\delta q^2}=o(n^2).
$$
Keys meeting the sample in one of their two letters cost at most $2mn$. By averaging, one sample works in §3 for at least $\delta n^2/16$ keys even after both exclusions. Pigeonhole one $d$-subset among at most $2^m$. There are at least $\delta n^2/(16\cdot 2^m)$ remaining keys. Removing keys incident to $2q$ previous letters costs at most $4qn$, so we may greedily take $q$ disjoint keys.

For a prescribed grid size $l$ require in addition $C_\delta\log 2\le1/l$, retaining $2^m\le q^{1/l}$. Randomly separate the two letter roles into disjoint parts, retaining at least one quarter of the keys. Choose $l$ distinct first letters. The average number of common second letters is at least $c_{\delta,l}n/q$ for some positive constant. Indeed sum the falling factorials of the second degrees, discarding degrees below half the mean and using that the mean is at least $\delta n/(64q^{1/l})$. This finds a grid. The assertion here concerns a complete bipartite graph of keys. It does not impose any identity between a first letter and a second letter.

For either selection of keys reserve all their letters and all the sampled queries. Choose successively one upper wedge per key and word from the $n/\sqrt q$ candidates. At every step at most $O((m+1)q^{5/4})$ vertices are reserved or used in each part, since $l$ is fixed, $q\to\infty$ and $3^m\le q^{1/4}$. At a fixed key the upper row and each column are individually injective functions of the wedge. Each new row $T_b y$ is also injective in the wedge at a fixed query. For a fourth letter the preimage bound is $n/q^2$ by the choice of sample. Hence the number of candidates lost to a previous vertex or a reserved letter is at most
$$
          O\left((m+1)^2 q^{5/4}(1+n/q^2)\right)=o(n/\sqrt q).
$$
The two upper columns are different. Within the new wedge the new rows are distinct and different from the upper row by distinctness of the query letters and exclusion of the first letter. The positive fourth letters are distinct by the Latin property at the second column. This proves the simultaneous freshness assertion.

The construction permits different upper columns for every key and every word. It still leaves open whether the same query can equal a key letter while forcing the two opposite cells of a genuine matched pair. The omission of this diagonal is essential to the counting argument.

## 5. Checks

[DATA] [Finite checks](code/check_codex_corner_shattering.py) passed. There were 22,049 comparisons with complete enumeration of multiplicity-sensitive shattered subsets, 9,384 ternary splits, 20,057 skips, 666 sample orders in the conditional-probability test, 4,000 subrectangle tests for the hole charge and 180 bounds on the expected number of keys with repeated fourth letters. The enumeration includes ignored symbols as well as a genuinely unavailable state. This checks the finite steps, without testing the asymptotic extraction of good keys.
