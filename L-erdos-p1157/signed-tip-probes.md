# Testing the fourth entry with many near-minimum signings

[PROOF, provisional hand proof] Throughout, assume cut discrepancy $o(1)$ from a common fixed $d>0$ on the three shadows of a partial Latin table $T$. An admissible test assigns three signs to the pair shadows with product one on actual entries. Its answer $D(x,y,z)$ is the product of those three signs on a shadow triangle. A vertex signing as in [signed tip stability §6](signed-tip-stability.md) is allowed. All statistics of answers include actual triangles, which have probability $O_d(1/n)$.

A sequence of distributions on admissible tests is near minimum if the mean probability of a positive answer is at most $1/4+o(1)$. The distribution and its support size can vary arbitrarily with the table. The original BES problem does not supply near-minimum tests or separation.

## 1. Comparing the physical profiles

For two vertices of $X$ define the observable
$$
     L(x,x')=\mathbb E_{D}\frac{1}{n^2}\sum_{y,z}
         1_{\{(x,y,z),(x',y,z)\ \text{both shadow triangles}\}}
         1_{D(x,y,z)\ne D(x',y,z)}.                                \tag{1}
$$
This uses the **same test** on both inputs. Neither a name map nor a prediction on the missing pairs is needed to evaluate it. Fix $\tau,\gamma>0$. If
$$
     \left|\left\{x:\ |\{x':L(x,x')\le\tau\}|<b\right\}\right|
                         \ \ge\ \gamma n,                          \tag{2}
$$
then, writing $K=\mathcal N/n^4$ as in [eight count](eight-count.md),
$$
                              b K\gg_{d,\gamma} n.                 \tag{3}
$$
More strongly, at bounded $b$, or just with $\Omega(n)$ pairwise separated letters on one axis, there are $\Omega(n^3)$ **actual intercalates**, four entries on six vertices. This works at every fixed positive common cut density and inside any fixed positive-density mark on the separated letters. The transfer uses the exponent-two metric criterion [binary six §6](binary-six.md). Section 6 below gives a short independent proof for the vanishing errors needed here, using only triangle and tetrahedron removal.

## 2. Cube proof of (3)

For each test choose a triple of maps $i_D,j_D,k_D$ to $\mathbb F_2^2$ minimizing the sum of
* the fraction of actual entries violating $i_D+j_D+k_D=0$,
* the fraction of shadow triangles on which positivity differs from $i_D+j_D+k_D=0$.

The average of this minimum tends to zero by [signed tip stability §§1–5](signed-tip-stability.md). Indeed the universal lower estimate is uniform over the tests by subsequence selection, so almost all tests are within a vanishing tolerance of the minimum. No simultaneous pointwise agreement over the tests is required. Write $I(x),J(y),K_0(z)$ for the resulting vectors of names, one coordinate per test, and use the translation-invariant probability of inequality $\partial$ in the test distribution. There are finitely many distinct signings at each order. We may merge equal ones.

Delete $o(n^2)$ entries to have
$$
                  \partial(I(x)+J(y)+K_0(z),0)\le e_n\to0          \tag{4}
$$
on the remaining table, just by Markov. Outside $o(n)$ letters on $X$ we have simultaneously for all pairs of remaining letters
$$
                          L(x,x')\le\partial(I(x),I(x'))+o(1).     \tag{5}
$$
Indeed discard letters where the conditional answer error over tests and $y,z$ in the full denominator exceeds a slowly vanishing tolerance. When the names agree for a test, its two predicted answers agree.

Take the remaining letters $A$ from (2) and use only entries with $X$ letter in $A$. At least $(d\gamma-o(1))n^2$ entries remain by the cut on $XY$. Count ordered rectangles of this subtable in the $YZ$ plane, with repetitions. Their number is at least $(d\gamma-o(1))^4 n^4$ by Cauchy twice on the $YZ$ shadow. The four $X$ letters on any such rectangle have sum at distance at most $4e_n$ from zero by (4). Thus, for any three fixed letters, the fourth letters have pairwise distance at most $8e_n$. By (5) there are fewer than $b$ possibilities. Cauchy on at most $bn^3$ ordered words gives
$$
                 \mathcal N\ \ge\ (d\gamma-o(1))^8 n^5/b .
$$
This is (3), directly for the original table. Notice that no character limit with growing dimension has been interchanged with the cut limit.

## 3. Subcubic half and a packing variant

Suppose there is a subset of at least $\gamma n$ letters with $L(x,x')>\tau$ for all distinct members. By (5) these include $\gamma n-o(n)$ names separated by at least $\tau/2$ in $\partial$. The bounded-$b$ hypothesis of (2) implies this after a greedy thinning by a constant factor.

Restrict the original table to this separated set of $X$ letters and discard the exceptional incidences of (4). It still has positive density by the cut of $F$. One may first take any fixed positive-density subtable on those letters. The error deletions do not affect its positive density. The test vectors form an abelian group of exponent two with a translation-invariant metric, ignoring zero-weight tests. Thus (4) and separation on $X$ meet $6e_n<\tau/2$ in [binary six §6](binary-six.md). This gives cubic intercalate counts on the restriction. In particular these sets count toward BES on the original table. A proof with larger constant loss in the metric tolerance is in §6.

## 4. Finitely many simultaneous tests

For a fixed $l$ near-minimum signings (each individually near minimum), take their maps from the stability theorem simultaneously. On deleting $o(n^2)$ entries their concatenations give an exact sum-zero equation in $V=(\mathbb F_2^2)^l$. Along a subsequence take limits of the three name laws on uniform vertices. On a uniform actual entry the names have these same marginals, and each two are independent by cut convergence. If $U,V',W$ denote the random names, then for every binary character $\chi$ their real means satisfy
$$
     \alpha=\beta\gamma,\quad\beta=\alpha\gamma,\quad
     \gamma=\alpha\beta
$$
since $U+V'+W=0$. Thus either all three vanish or all three have modulus one. The latter characters form a subgroup with prescribed constant signs at each part, multiplying to one. Fourier inversion gives uniform laws on three translates of one subspace $L\le V$, with cosets summing to zero. Each coordinate map $L\to\mathbb F_2^2$ is onto by the one-test balance.

On a uniform shadow triangle all three name vectors are independent in the limit by the cut count with vertex restrictions. Their sum is **one uniform point of $L$**. The answers are positive precisely at the coordinates where this point is zero, up to an error tending to zero. In particular for two tests
$$
      \Pr(+,+)\in\{1/4,1/8,1/16\}+o(1),\qquad
      \Pr(\text{disagree})\in\{0,1/4,3/8\}+o(1).                    \tag{6}
$$
This is distance to the finite sets on the original sequence. Conversely every such $L$ occurs. Use a growing group base $L\times\mathbb F_2^k$ and the coordinate sign tests of [signed tip stability §6](signed-tip-stability.md), either on the full table or inside either colour in three stars. Three stars has independent fair pair occupancies on each projected triangle by its equation (3), with one fresh list on each endpoint of each pair. The joint answer distribution on shadow triangles, including actual ones, is then exact.

## 5. Scale examples

Take the full addition table of a binary vector space $W$ of size $m\ge4$. Sample a uniform surjection $\pi:W\to\mathbb F_2^2$ for the vertex signs $(-1)^{Q(\pi u)}$. On a triangle with base sum $s$ the test is positive exactly when $\pi s=0$. Hence the mean positivity is $1/4$ and for distinct $x,x'$ the observable (1) is
$$
                   \frac12\cdot\frac{3m}{4(m-1)} .
$$
Indeed, a fixed nonzero difference survives the projection with probability $3m/(4(m-1))$, in which case two of the four possible residues distinguish the answers.

On either colour of three stars over this base the same test reads just the base coordinates. For $x,x'$ of distinct base indices the observable is exactly $1/32$ times the preceding value. At fixed base $y,z$ the two $XY$ conditions constrain distinct independent bits of $y$, and similarly the two $XZ$ conditions constrain two bits of $z$. The remaining $YZ$ condition has its own lists. Within any one $X$ fibre the observable is zero. Thus a packing at any fixed separation less than $3/256$ has maximum size $m$, which tends to infinity although the physical four-entry count is subcubic. The linear-size hypothesis in §3 cannot simply be replaced by divergence. This example makes no claim at an arbitrary prescribed packing rate.

## 6. A short four-face proof for the application

Let any positive-density partial Latin table have names in a metric abelian group of exponent two, with translation-invariant metric and
$\|x+y+z\|\le e=o(1)$ on entries. Here letters also denote their names. Only the $X$ names need be separated by a fixed positive distance $\sigma$. We prove a cubic lower bound for intercalates. The two removal inputs are the ordinary and tetrahedral cases of the partite removal lemma used in [five crosses §1](five-crosses.md).

First trim all $Y,Z$ vertices of degree below a small fixed multiple of $n$, keeping positive density. For each of these parts, the vertices in a ball of radius $\sigma/8$ have pairwise disjoint neighbourhoods in the other part. A common neighbour would put their two $X$ partners at distance at most $\sigma/4+2e$, forcing equality and then the same original entry. Thus these balls have bounded size. Greedy colouring and retaining a dense colour pair gives positive density with all three name sets internally separated at scale $\sigma/8$.

Take records
$$
           (x,y,z)\in T,\qquad F(t,y)=G(t,z)=1,\quad t\in X.
$$
There are $\Omega(n^3)$ by triangle removal on the three shadows. We may require $x,t$ to have at least $\eta n$ common columns for a sufficiently small fixed $\eta>0$. Indeed at most $\eta n^3$ records fail, by choosing $x,t$ and one such column $y$. For all remaining pairs take a maximal list of $(4e)$-separated sums $x+t$ (strictly greater separation). Its size is at most $n/\eta$. Each pair yields at least $\eta n$ distinct ordered symbol pairs with sum within $2e$ of $x+t$, by using its common columns. Their lists are disjoint between selected sums. Choose once and for all a net point within $4e$ for each such pair.

Use four independent parts with vertices $q_0,q_1,q_2,q_3$, respectively an actual $Y$ name, a net point, an actual $Z$ name and an actual $X$ name. Each has size $O(n)$. On a record take
$$
   q_0=Y(t,z),\qquad q_1\simeq x+t,\qquad q_2=Z(t,y),\qquad q_3=t ,
$$
where $Y,Z$ indicate the actual unique completions in those parts. Thus $q_0$ is within $e$ of $z+t$ and $q_2$ within $e$ of $y+t$. Require on the four faces that the indicated pairs are within $6e$ coordinatewise of the names of an actual occupied cell in $XY$.
$$
\begin{array}{c|cc}
     \text{omitted vertex} & \text{row}&\text{column}\\ \hline
        0&q_1+q_3&q_2+q_3\\
        1&q_0+q_2&q_2+q_3\\
        2&q_1+q_3&q_0+q_1\\
        3&q_0+q_2&q_0+q_1
\end{array}
$$
All four faces of every generating record read its original cell. Any face determines that cell by separation. It also recovers $t$ directly when $q_3$ is present, and from $q_0,z$ by actual Latin uniqueness otherwise. Hence no face occurs twice among generators. Tetrahedron removal gives $\Omega(n^4)$ full quadruples.

On every full quadruple the repeated row or column expressions have identical physical readings. Opposite pairs on faces $1,2$ give the same physical symbol because their two name sums equal $q_0+q_3$ up to $12e$ each. The same holds for faces $0,3$ with sum $q_1+q_2$. Here $26e<\sigma/8$ eventually, including the two actual chart errors. Collapsed squares have all four cells equal. In fact **any** prescribed square has at most $O(n)$ preimages. Given $q_3$, face 0 fixes $q_2$ by separation and face 1 then fixes $q_0$. There may be multiple net points within $6e$ of the desired $q_1$. To bound this multiplicity, each such point has a generating pair with at least $\eta n$ ordered symbol pairs within $2e$ of the point. In the union of these disjoint lists the sums are all within $8e$ of a fixed name. At most one second symbol is possible for each first symbol, by separation. Thus there are at most $1/\eta$ choices. This argument also covers $e=0$.

The $O(n^2)$ collapsed squares account for only $O(n^3)$ quadruples. The rest give $\Omega(n^3)$ distinct intercalates after a bounded ordering factor. The proof uses the exponent-two hypothesis in both the record list and the second diagonal. It does not improve the finite tolerance of binary six.
