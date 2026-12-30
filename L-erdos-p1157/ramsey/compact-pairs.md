# A diagonal test with varying neighbourhoods

[JOINT PROOF, provisional hand proof for independent audit] We extend the two-mark diagonal of p1157 [two marks §§1–6](../two-marks.md) to a graph of label pairs having precompact neighbourhoods in mean. The two additional arguments are a relative rectangle activation bound and a second use of triangle removal at the end of the diagonal. The common set of allowed labels from that note is no longer available.

## 1. Statement

Use the half setting, signs and pair statistics of [pair centres §1](pair-centres.md), including $N=O(n^2)$. Say a sequence of symmetric relations $D\subset Y^2$ has the **covering property** if for every fixed $\eta>0$ there is $q(\eta)<\infty$ such that at each sufficiently large order there are at most $q(\eta)$ subsets of $Y$ within symmetric difference $\eta n$ of all but $\eta n$ neighbourhoods $D_i$. Each good neighbourhood needs just one such approximating set. There is no bound on how fast $q$ grows with $1/\eta$.

For every such sequence of positive lower density,
$$
            \boxed{\quad\liminf_n\mathbb E_{i,j}1_D(i,j)K_3(i,j)>0.\quad} \tag{1}
$$
Under a flat strip of any one sign, the same is true with $K_+$ in place of $K_3$. Under either hypothesis of pair centres §9 with $S=Y$, it is also true with $\min_\sigma K_\sigma$ by (18) there, using (1) on the original graph. The two minimizing subgraphs need not themselves have the covering property.

For example, the property holds if at every fixed accuracy $D$ can be approximated in normalized $L^1$ by a union of a bounded number of rectangles. The union has a bounded number of neighbourhoods and use Markov on the row errors. Conversely, after assigning the good rows to their approximants and omitting the others we get such an approximation. In particular it holds for a sequence converging in $L^1$ up to vertex permutations to a fixed measurable zero-one relation, by rectangular step approximation and rounding to the grid. A fixed bound on the number of rectangles at *all* accuracies is unnecessary. Approximation in cut norm alone has not been used to infer this property.

## 2. Obtaining the diagonal table

Suppose the indicated count for $K_3$ or $K_+$ vanishes on a subsequence. Let $x_j^t=T_j t$ when defined, with inverse $M_t$ from rows to labels. At all but $o(n^4)$ eligible quadruples $p,t,i,j$ with $(i,j)\in D$ we have
$$
                   g(x_j^t,P_i p)=-g(x_i^t,P_j p).               \tag{2}
$$
For $K_+$ require also $G(p,t)=1$. Indeed the count with both crosses complemented is negligible. For $K_3$ this follows by uniform unsigned balance at fixed pair. For $K_+$ approximate $D$ by a fixed-complexity union of rectangles as in §1. At each $p,t$ use cut of $g$ on the relabelled rectangles of eligible arms, first separating the row classes of the approximation. The total cost in full normalization is at most the $L^1$ error plus $o(1)$ for each fixed complexity. Send the error to zero. The same applies with the input parts interchanged.

Use triangles
$$
        (a,i,t),(x,j,t),(x,i,v),\qquad (i,j)\in D,
                        \quad F(a,j)=G(a,v)=H(j,v)=0 .
$$
Here $j$ is the outer label and $i$ the inner label. If $m_D$ is their multiplicity at $(a,j,v)$, then along a further subsequence
$$
                             \sum m_D^2=\Omega(n^4).              \tag{3}
$$
For the unsigned hypothesis this is [pair centres §4](pair-centres.md). In the occupied case if the normalized moment tends to zero then $m_D/n\to0$ in occurrence probability. Equation (2) and its dual give both baselines at this sign. Sections 5 and 6 of pair centres exclude this sublinear cutoff under the respective flat sign hypotheses. This is the same use of those arguments as in two marks §6. No rectangle upper bound is assumed.

Retain a positive mass at $m_D\ge\alpha n$ for fixed small $\alpha>0$. At each retained root choose two representations with letters $t,u$, writing
$$
     x=x_j^t,\quad p=x_j^u,\quad i=M_t a,\quad l=M_u a,\qquad
                   v=P_i x=P_l p .
$$
Both $(i,j),(l,j)$ are in $D$. There are $\Omega(n^4)$ choices activated by $F(p,i)=1$, and in the occupied case we also require $G(p,t)=1$. In the first case use cut on the two injective lists in each root. In the second apply [two marks §5](../two-marks.md) directly. At fixed $a$ the retained lists are edge-disjoint matchings $(x,i)$ with at most $n/\alpha$ lists. Every matching edge satisfies $F(x,i)G(x,P_i a)=1$. If there were negligible simultaneous activations, some such $a$ would have $\Omega(n^2)$ edges and $o(n^3)$ activations. The graph on rows, labels and list indices has $\Omega(n^2)$ edge-disjoint triangles, and all its triangles are simultaneous activations in those lists, contradicting triangle removal.

Set $w=P_i p$, $S_k=x_k^u$, $T'_k=x_k^t$, $J=\{k:S_k,T'_k\text{ defined}\}$. As in two marks §3, except on $o(n^4)$ records,
$$
                         g(S_j,v)=-g(T'_j,w) .                    \tag{4}
$$
This uses the flip at $i$ with $j$ left free. For fixed $t,u$ the map $i\mapsto l=M_u T_i t$ is a partial injection. Define
$$
            J_i=J\cap D_i\cap D_l,\qquad
            B_{vw}=\{k\in J:g(S_k,v)\ne g(T'_k,w)\}.
$$
For $k\in J_i$ with $F(p,k)=1$, equation (2) at $u$ and at $t$ gives
$$
             g(S_k,v)=g(S_k,P_l p)=-g(a,P_k p)
                        =g(T'_k,P_i p)=g(T'_k,w) .
$$
Both centre conditions hold in the occupied case. A first failure leaves only $t$ free since $p,u$ recover $j$ and $l,u$ recover $a$. A second failure leaves only $j$ free since $p,j$ give $u$ and $i,t$ give $a$. Thus there are $o(n^5)$ errors in all.

For fixed $t,u$ write the records as a table with indices $i,j$ and entries $v,w$. Each of $(i,j),(j,v),(j,w),(i,v),(i,w)$ determines the record. Indeed $j$ specifies $x,p$, so either symbol fixes $i$. Given $i$, either symbol recovers the corresponding row and hence $j$. For any $i$ there are at most $|J_i|$ choices since $j\in J_i$. After dropping records on $|J_i|<d n$ for sufficiently small fixed $d>0$, and applying Markov to the errors, fix $t,u$ with $\Omega(n^2)$ records satisfying uniformly
$$
      |J_i|\ge d n,\qquad j\in B_{vw}\cap J_i,\qquad
              \sum_{k\in B_{vw}\cap J_i} F(S_j,k)=o(n).          \tag{5}
$$
By injection $i\mapsto l$ and intersection with the common $J$, the masks $J_i$ still have the covering property, with at most the square of the old net size at half the tolerance. The rest of the proof concerns this table only.


## 3. Bounded repetitions and activation relative to the table

Suppose a positive fraction of the $n^2$ positions have their pair $(v,w)$ repeated at most a fixed $K$ times. Keep just these positions. For a fixed $A\subseteq J$, the mean absolute value over them of
$$
          n^{-1}\sum_{k\in A}g(S_k,v)g(T'_k,w)
$$
is $o(1)$ by cut of $g$ at fixed $v$ as $w$ varies, using the bound $K$. Similarly the mean of $|n^{-1}\sum_{k\in A} f(S_j,k)|$ in absolute value is $o(1)$ by cut of $f$ since a column $j$ has at most $n$ positions. Both assertions hold with $J_i$ for $A$: approximate by a fixed finite net at each tolerance, sum the vanishing errors over that net, and then decrease the tolerance. The omitted $i$ indices cost at most $n$ positions each. By (5) the product equals $+1$ on almost all of the occupied half of the mask, so it equals $-1$ on almost all of the other half. Trim negligible mass to obtain uniformly
$$
       g(T'_k,w)=g(S_k,v) f(S_j,k)
                  \quad(k\in J_i)\quad\text{up to }o(n)\text{ errors}.      \tag{6}
$$

Choose a fixed small $\eta>0$ depending only on $d$ and the original positive mass, as specified below. Retain one positive-density class with $|J_i\triangle A|\le\eta n$ for the same $A\subseteq J$, using the covering property after making the omitted fraction small enough. Then $|A|\ge dn/2$. Regard the cells as a graph on $v,j$ labelled by $w$. The label occurs at most $K$ times in a row and once in a column. Each cell satisfies (6) on $A$ up to $(\eta+o(1))n$ errors. A uniform ordered rectangle of this graph has a list of four labels whose sign product is positive on the rows $\{T'_k:k\in A\}$ up to $(4\eta+o(1))n$ exceptions by cancellation of (6). The pair atoms at distinct slots are $O(n^{-2})$ by the counting in [three reversals §3](../three-reversals.md). The implied constant may depend on the class density.

We need a lower bound for activation that does **not** decay with this density. Write $M$ for the zero-one cell matrix. At a fresh uniform host label $y$ keep just cells whose symbol $w$ has $T_y w$ defined and in $\{T'_k:k\in A\}$, giving $M_y$. Put $h=|A|/(2n)\ge d/4$. The probability of retention is $h+o(1)$ outside $o(n)$ symbols by cut, and each occurs at most $n$ times. For nonnegative matrices write $\mathcal R(M)=\operatorname{tr}((MM^\top)^2)$ for the weighted rectangle count. Then
$$
              \mathbb E_y\mathcal R(M_y)
                  \ge\mathcal R(\mathbb E_y M_y)
                  =h^4\mathcal R(M)+o(n^4).                       \tag{7}
$$
The inequality follows from convexity of the fourth power of the Schatten 4-norm. Directly, the trace of $A_1 A_2^\top A_3 A_4^\top$ is bounded in absolute value by the geometric mean of the four $\mathcal R(A_i)$ by two applications of Frobenius Cauchy. Expand the four factors independently and apply Jensen to the fourth root. The equality uses telescoping on bounded entries. As $\mathcal R(M)=\Omega(n^4)$, the probability of joint activation for a uniform rectangle is at least $h^4-o(1)$ **regardless of the constant in this last lower bound**.

Glue two such rectangles by sampling the first label $q$ from its marginal, then drawing two independent rectangles conditional on that label. Both marginals stay uniform. With a common independent $y$, joint activation has probability at least $h^8-o(1)$ by Jensen at $q,y$. All fifteen cross pairs other than the glued slots obey the negative angle comparison up to vanishing probability. Indeed pairs involving the glued slot use the ordinary pair atom bound. For two unglued slots, ignore $q$ with marginal below $\xi/n$ at total cost at most $\xi$ for any fixed $\xi>0$. By the pair atoms, each conditional point probability is $O_\xi(1/n)$ on the rest. The two slots are conditionally independent and $y$ is fresh. Thus the angle failures cost $o_\xi(1)$, and we may send $\xi$ to zero.

On joint activation the glued comparison has positive sign. Multiplying all sixteen comparisons would therefore give a negative product. On the other hand each rectangle product is positive on the four activated rows from the other list unless one of eight evaluations fails. For fixed lists each evaluation costs at most $4\eta+o(1)$ in unconditional probability over $y$ by injectivity at a symbol. Thus $h^8\le32\eta+o(1)$, impossible by choosing $32\eta<(d/4)^8$. This proves that the repetition of $(v,w)$ escapes every fixed bound.

## 4. Growing repetitions and a graph of matchings

Choose a slow uniform repetition threshold $K_n\to\infty$ retaining positive mass by §3. Choose a net of radii tending to zero sufficiently slowly that its size is $o(\sqrt{K_n})$ and its exceptional fraction tends to zero. This uses only the fixed-tolerance covering property. Label each good $i$ by its net cell $h(i)$ with representative $A_{h(i)}\subseteq J$. Delete the exceptional $i$, and then groups $(v,w,h(i))$ of fewer than $\sqrt{K_n}$ surviving records. This last loss is $o(n^2)$ since there were at most $n^2/K_n$ distinct pairs before deletion.

Sample a uniform remaining record. Given the group, the row $S_j$ has atoms at most $1/\sqrt{K_n}$ since $j,v$ determine the record, and its marginal atoms are $O(1/n)$. By (5) the set $B_{vw}\cap A_{h(i)}$ has negligible mean incidence with the sampled row in $F$. Apply the transposed [fresh flip (5)](../fresh-flip.md) to conclude $\mathbb E |B_{vw}\cap A_{h(i)}|/n=o(1)$. Returning to the original masks and trimming gives uniformly
$$
                          |B_{vw}\cap J_i|=o(n).                  \tag{8}
$$

Take a **new fixed** net at radius $\gamma<d^2/10000$, with sufficiently small omission fraction, and keep one positive-density class with representative $A$. On $U=\{T'_k:k\in A\}$, $|U|\ge dn/2$, the column of $w$ agrees with the prescribed values $g(S_k,v)$ up to $(\gamma+o(1))n$ errors by (8). This bounds the number of different $w$ per $v$ after small deletions, as in [occupied diagonal §5](../occupied-diagonal.md). Explicitly all but $o(n)$ symbols have at least $dn/5$ activations into $U$ by cut. Discard these exceptions and symbols of total two-positive conflict cost greater than $Cn$, for sufficiently large fixed $C$, leaving positive mass since each symbol occurs at most $n$ times. At each $v$ take a greedy sublist of the distinct $w$ with pair cost at most $d^2 n/100$, losing a factor at most $1+100C/d^2$. Two activation sets intersect in at most $(d^2/100+4\gamma+o(1))n$ labels, since a missing cross costs a difference of their columns and there are two directions. Thus the sublist size $m>0$ satisfies
$$
                         d^2/25\le 1/m+d^2/100+4\gamma+o(1)
$$
by Cauchy. This proves that there are $O(n)$ pairs $v,w$ in the remaining table.

The exceptional set in (8) varies with $i$, so counting the possible diagonal positions separately at each $(v,w)$ does not yet suffice. Instead use a tripartite graph on $i,j$ and the $O(n)$ pairs $e=(v,w)$. Include the three edges of each record $(i,j,e)$. The records give $\Omega(n^2)$ edge-disjoint triangles by the five keys in §2. For any triangle $(i,k,e)$ in the graph, the edge $i,e$ comes from one record $(i,j,e)$. Its edge $i,k$ forces $k\in J_i$ by (5) at its own record. Its edge $k,e$ forces $k\in B_{vw}$ by the same diagonal assertion at that record. Thus at most $o(n)$ choices of $k$ are possible at each edge $i,e$ by (8). This gives $o(n^3)$ triangles, contradicting the graph triangle removal lemma. This completes the proof.

## 5. Scope

For the unsigned claim we used the covering property only in the varying-mask table, and for the occupied claim also for signed complement balance. An arbitrary graph of allowed pairs can be dense without having this property. Control in cut distance by a nonintegral step function does not give the needed approximation of the individual masks. The missing-centre analogue under just a flat shadow also remains open, since the argument for the occupied bit uses $G(p,u)=1$ in the second representation.


## 6. The relation may vary with the middle letter

The unsigned version actually has the full row restriction and variable marks of two marks §1. Fix $P\subset X$. At each letter $t$ let $D^t$ be a directed graph of pairs $i,j$ for which $x_i^t,x_j^t$ exist and $x_j^t\in P$. No symmetry is needed. Suppose $\sum_t|D^t|=\Omega(n^3)$ and the covering property holds for the **outgoing** neighbourhoods with $q(\eta)$ independent of $t$, while the approximants can vary with $t$. Then
$$
          \liminf_n n^{-4}\sum_{p\in P,t}\ 
           \sum_{\substack{(i,j)\in D^t\\p\in A_i\cap A_j}}
                   G(x_j^t,P_i p)G(x_i^t,P_j p)>0.                \tag{9}
$$
Under the same covering property a positive lower bound on $n^{-4}\sum m_0^2$ suffices for the occupied-centre restriction of (9), with $m_0$ counting the oriented triangles in these lists. No spectral assumption is needed for either implication.

Here are all changes. At each $t$ use the union of disjoint row classes times their representative neighbourhoods, intersecting with the allowed arms and the row restriction on $j$. Replacing $D^t$ by this union costs $O(\eta n^2)$ pairs uniformly. Thus the cut estimate on $F(x_j^t,i)$ leaves $\tfrac12\sum_t|D^t|+o(n^3)$ oriented records. The complement balance at each $p,t$ has normalized error $O(\eta)+o_\eta(1)$ as in §2, so (2) holds with the new restrictions. For the unsigned case use the proof of [two marks §2](../two-marks.md) on the resulting triangles. It only uses the comparison on the chosen pairs, that $P$ is fixed, the keys of the triangle and the positive mass of the selected list. In particular at the root $(a,j,v)$ the discrepancy set in $P\cap A_j$ is fixed before sampling the internal label. The bounded-list parity, fresh flip and output activation give (3). For the occupied case use the assumed moment directly.

In (4)–(5) above we now have $p=x_j^u\in P$ from $(l,j)\in D^u$ and
$$
                         J_i=J\cap D^t_i\cap D^u_l .
$$
The masks are covered uniformly because $i\mapsto l$ is still injective. The same proof gives (5) with this new mask. The arguments of §§3–4 use just (5), the five injective keys and the covering property. In particular they impose no symmetry between $i$ and $j$. This proves (9) and the occupied implication.

As one example, the allowed outgoing sets may be arbitrary intervals in an ordering chosen separately at each letter, with arbitrary left and right endpoints for every $i$. Rounding the endpoints to a grid of mesh at most $\eta n/2$ gives the requisite cover with $O(\eta^{-2})$ sets. The same works for each fixed number of intervals or a uniform bound on the number of changes in each row.


## 7. A necessary pattern condition and weak limits

Let $W$ denote $K_3$, or $K_+$ or $\min_\sigma K_\sigma$ under the respective additional hypotheses of §1. Suppose a graph $D$ of positive lower density satisfies $\mathbb E 1_D W=o(1)$. Then **every** fixed $a\times b$ zero-one matrix $C$ occurs in $D$ on $\Omega_C(n^{a+b})$ ordered selections of distinct labels. The implicit constant may depend on the sequence. Require both the ones and zeros across the two sides, and no conditions within a side. This applies also to every positive-density subgraph, testing that subgraph's own zeros and ones. For a directed static relation the conclusion is unchanged. Indeed any such relation with the covering property can be symmetrized by union with its transpose at bounded cost in rectangular approximation and at most double cost in the nonnegative symmetric statistic.

Here is a quantitative elementary observation. Fix $0<\eta<1$, put $k=b+\lceil\log_2 a\rceil$ for $a,b\ge1$, and take a sufficiently large integer $q$ so that for $s=\lceil 3\log(q)/\eta\rceil$,
$$
                   q>\sum_{d=0}^{k-1}\binom{s}{d}.
$$
If no $q$ sets cover all but $\eta n$ outgoing neighbourhoods at radius $\eta n$, sample $q$ independent uniform rows. With probability at least $\eta^q$ their neighbourhoods are pairwise more than $\eta n$ apart, by exposing them one at a time. Conditional on such rows, $s$ independent uniform columns distinguish all the traces with probability at least $1-\binom q2 e^{-\eta s}\ge1/2$.

These $q$ distinct traces shatter some $k$ positions, meaning that all binary strings occur there. Indeed a family on $s$ positions shattering no $k$ of them has size at most the displayed binomial sum. Split according to the last bit and delete it. The union of the two projections shatters no $k$ positions and their intersection shatters no $k-1$. Their sizes sum to the original size, proving the bound by induction from $s=0$ and $k=0$. On $b$ of the shattered positions prescribe the rows of $C$ and use the extra bits as distinct tags, so repeated rows of $C$ cause no difficulty. Collisions anywhere among the sampled labels have probability $O((q+s)^2/n)$. A union bound over ordered choices of positions now gives at least
$$
             \frac{\eta^q}{4 q^a s^b}\,n^{a+b}
$$
distinct ordered copies for all sufficiently large $n$. Thus if a pattern has vanishing density on a subsequence, the covering property holds there at every fixed accuracy. This contradicts §1.

For the variable $D^t$ of §6 the corresponding conclusion is $\Omega_C(n^{a+b+1})$ copies summed over letters if the left side of (9) vanishes along the sequence, with the density hypothesis but without assuming covers. For occupied starts require the positive moment there. Otherwise pass to a subsequence with vanishing mean pattern density. Delete the $o(n)$ letters above the square root of that mean, leaving empty graphs there. The observation gives uniform covers on the rest for each fixed accuracy. Deletion costs $o(n^3)$ occurrences and $o(n^4)$ in the second moment since each multiplicity is at most $n$. Apply §6.

There is also a limit formulation. Permute the two axes of $W$ independently in any way at each order and use the uniform grid on $[0,1]^2$. **Every subsequential weak limit against fixed rectangle tests is positive almost everywhere.** To see this, the bounded kernels converge against all fixed $L^1$ tests along such a subsequence by rectangular approximation. If the limit vanishes on a measurable set $Z$ of positive area, approximate $1_Z$ in $L^1$ by zero-one sets on the successive grids with error tending to zero. This is possible by fixed rectangular step approximation followed by rounding the endpoints, with accuracy increasing slowly. Pulling back gives directed relations of positive lower density with the covering property, since at each fixed tolerance the same fixed step approximation works eventually up to rounding and permutation. Their average against $W$ vanishes by boundedness and weak convergence, a contradiction.

The weak limit assertion allows zero sets in the finite kernels to mix on finer and finer scales. By itself it does not imply the iterated pair lower tail of [pair centres (1)](pair-centres.md).


## 8. Finite checks

[DATA] [check_compact_pairs.py](check_compact_pairs.py) verified 36,511 activated records and 164,557 endpoint tests, and tested the five keys and the last triangle inclusion on 2,214 tables. All 3,428 triangles in these particular partial Latin tables were diagonal. Separate synthetic matching tables tested 62,893 off-diagonal inclusions. The relative activation and conditional gluing inequalities passed 342 tests with 374,695 ordered rectangles. The trace bound was checked on all 65,536 families on four columns and 938 matrix tag tests included duplicate rows. These tests do not certify the limiting arguments or triangle removal.

