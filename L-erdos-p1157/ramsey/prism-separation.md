# Repeated rectangles avoid the activated prism

[PROOF, provisional hand proof for independent audit] This uses only the angle flips in the half regime, so $N=o(n^3)$ suffices. No spectral, centre-count or compactness assumption is needed. The diagonal triangle graph of [compact pairs §4](compact-pairs.md) applies directly to a different mask supplied by an **actual coincidence**. The resulting separation concerns the full rectangle multiplicity in the host, even if the input prisms lie in a restricted list. The strongest numerical consequence is (9) in §5.

## 1. Two overlaps cannot both be large at an active corner

Use the notation of [pair centres §1](pair-centres.md). Allow repetitions. An ordered rectangle has entries
$$
 \begin{array}{c|cc}
     &j&i\\\hline
     x&t&v\\
     p&u&w
 \end{array}
 \qquad
 P_j x=t,\quad P_j p=u,\quad P_i x=v,\quad P_i p=w .
$$
Call it active if $G(p,v)=1$, and in that case write $l=M_v p$, so $P_l p=v$. Let
$$
 W_{tu}=\{(x,p): \exists j,\ P_j x=t,\ P_j p=u\},
 \qquad L_{il}=\{(x,p):P_i x=P_l p\}.
$$
Require all indicated maps to be defined. Both sets have size at most $n$. Define
$$
             b_{tu}(i,l)=|W_{tu}\cap L_{il}|,\qquad
             q_{tu}(v,w)=|W_{tu}\cap W_{vw}|.
$$
The second overlap is the number of **all** ordered rectangles with these four entries in this order. The first is a mixed product in the notation of [prism overlap §1](../prism-overlap.md).

For every fixed $\delta>0$ the number of active rectangles satisfying both
$$
                    b_{tu}(i,l)\ge\delta n,\qquad
                    q_{tu}(v,w)\ge\delta n                       \tag{1}
$$
is $o(n^4)$. More generally we may replace the two tests by
$$
                 d=(i,l)\in D_{tu},\qquad z=(v,w)\in Z_{tu},      \tag{2}
$$
for arbitrary lists of size at most $Cn$ each, with $C$ fixed, varying with $t,u$. Indeed (1) is a special case since $\sum_d b_{tu}(d),\sum_z q_{tu}(z)\le n^2$. For the first bound fix a member $(x,p)$ of $W_{tu}$ and choose $i$, recovering $l$ whenever possible. For the second choose the other column.

## 2. A triangle graph using only two flips

Discard active rectangles with $G(x,w)=1$. This costs $o(n^4)$ since $(i,x,p)$ is a failed angle and $j$ is the only free label. At fixed $t,u$ write $x_j=T_j t,p_j=T_j u$. For every retained active rectangle passing (2) put a triangle on the three vertices
$$
                         d=(i,l),\quad j,\quad z=(v,w)
$$
in a tripartite graph. Each pair determines the whole record. Given $d,j$ evaluate $P_i$ on the rows. Given $j,z$ the row $x_j$ and $v$ give $i$, then $p_j,v$ give $l$. Given $d,z$ invert $P_i$ to recover the rows, then $x_j,t$ give $j$. Thus the generating triangles are edge-disjoint.

Consider **any** graph triangle $(d,k,z)$. From its edge $d,z$ recover the generating record $(d,j,z)$. Its edge $d,k$ gives another record with
$$
                       v_k=P_i x_k=P_l p_k .
$$
Its edge $k,z$ certifies
$$
                        g(p_k,v)=+1,\qquad g(x_k,w)=-1.           \tag{3}
$$
But $v=P_l p_j$ and $w=P_i p_j$. The two flips at $l$ and $i$ would give
$$
                 g(p_k,v)=-g(p_j,v_k)=g(x_k,w),                 \tag{4}
$$
contradicting (3).

Here is the error count **summed over** $t,u$. For a failure at $l$, prescribe $(l,p_j,p_k)$ and then $i,u$. The two images at $l$ are known, so inverting $P_i$ gives $x_j,x_k$. The prescribed $u$ gives $j,k$ from $p_j,p_k$, and $t=P_j x_j$ is fixed. For a failure at $i$, prescribe $(i,p_j,x_k)$ and then $t,u$. Now $p_j,u$ give $j$, $x_k,t$ give $k$, and $x_j,p_k$ are determined. Hence $v=P_i x_j$ gives $l$ at $p_j$. This bounds the number of graph triangles by $o(n^5)$, including any repeated indices. Only the two indicated angles are used.

If the original mass were $\Omega(n^4)$ along a subsequence, some $t,u$ would have $\Omega(n^2)$ generating triangles and $o(n^3)$ total triangles by averaging, since there are at most $n^2$ records per $t,u$. The graph has at most $(2C+1)n$ vertices. This contradicts graph triangle removal and proves both forms.

## 3. Application to representations with a common tip

Take any two representations of $(a,j,v)$,
$$
 (a,i,t),(x,j,t),(x,i,v),\qquad
 (a,l,u),(p,j,u),(p,l,v).
$$
An activated pair also has $(p,i,w)\in E$. These seven edges give an active rectangle as in §1. The extra constraint
$$
               d\in D_{tu}=\{(i,l): \exists a,\ P_i a=t,\ P_l a=u\}
$$
has at most $n$ choices, and $a$ is recovered from $i,t$. Consequently (2) gives the uniform bound
$$
       \boxed{\quad\sum_{\text{activated pairs}}q_{tu}(v,w)=o(n^5).\quad}       \tag{5}
$$
Indeed use $Z_{tu}=\{z:q_{tu}(z)\ge\delta n\}$ and then let $\delta$ decrease. There are at most $n^4$ pairs, including degenerate ones. The same bound holds with any fixed choice of sublists at the tips. Exchanging the representations treats activation in the other direction.

Conversely, in the full repeated-rectangle count $\sum q^2$ the contribution with the first rectangle active and $d$ lying in **any** prescribed $O(n)$-list at each $t,u$ is negligible. In particular take $D_{tu}$ from the first test in (1). Thus on active copies in the repeated-rectangle measure the normalized mixed overlap $b_{tu}(i,l)/n$ tends to zero in mean with denominator $n^5$. No lower bound on the number of repeated rectangles is required for these unnormalized conclusions.


## 4. Tournament constraints on the triangle moment

In the same half regime let $m$ count the three-edge representations of §3 with all three outer pairs missing. Define
$$
      P=n^{-4}\sum_{a,j,v}m(a,j,v)^2,\qquad
      \nu=n^{-5}\sum_{t,u,v,w} q_{tu}(v,w)^2.
$$
We first obtain the following estimate, strengthened in §5.
$$
          \boxed{\quad P\le\frac{\sqrt{69}-5}{128}+o(1).\quad}     \tag{6}
$$
This gives an explicit bound in place of the unspecified gap below $1/32$ in [angle completion §5](../angle-completion.md). The proof works with subcubic $N$. It does not show that $P=o(1)$.

### 4.1. The tournament of the two representations

Use the ordered pairs in §3 **before** requiring activation. Their internal triples are $(x,i,t)$ and $(p,l,u)$. Orient the triangle of part names $X,Y,Z$ from $A$ to $B$ if the vertex of part $A$ in the second triple and the vertex of part $B$ in the first have occupied pair. Thus
$$
       X\to Y:\ F(p,i)=1,\qquad X\to Z:\ G(p,t)=1,\qquad
       Z\to Y:\ H(i,u)=1 .
$$
Each reverse direction has complementary status by the flips at $v,j,a$ respectively. Discard all failures and repeated representations at cost $o(n^4)$. Indeed one failed angle determines the two internal coordinates in each of two parts and the shared outer vertex. One coordinate in the third part determines all remaining vertices by Latin uniqueness. Swapping the representations reverses every arrow. Write $T$ for the mass of transitive tournaments in units of $n^4$, so the cyclic mass is $P-T+o(1)$.

Count the pairs with $X\to Y$ and $Z\to X$. For fixed $x,p$ put
$$
         A=\{i:F(x,i)F(p,i)=1\},\quad
         B=\{i\in A:G(p,P_i x)=1\}.
$$
We must have $i\in B$ since $P_i x=v=P_l p$, and $j\in A\setminus B$ since $P_j x=t$. Furthermore $H(i,P_j x)=1$ since $P_i a=t$. The four indices $x,p,i,j$ determine the pair if it exists. By cut of $H$ and injectivity in $j$, the number at $x,p$ is at most
$$
              \tfrac12 |B|(|A|-|B|)+o(n^2)
                    \le |A|^2/8+o(n^2)
$$
uniformly. Summing gives at most $(1/128+o(1))n^4$ since $\sum_{x,p}|A|^2=(1/16+o(1))n^4$ by cut of $F$. Reversing the two representations gives the same bound on the opposite way for $X$ to have outdegree one. Permute the parts, noting that a triangle consists of its three internal vertices and the three edges on their pairs, hence this operation preserves the occurrence law. A cyclic tournament contributes three vertices of outdegree one, a transitive one just one. Therefore
$$
                         3P-2T\le 3/64+o(1).                      \tag{7}
$$

### 4.2. Counting distinct rectangles of small multiplicity

Let $\mathcal A$ be the set of activated rectangles of §3 from these ordered pairs, so $X\to Y$. Its mass in units $n^4$ is $P/2+o(1)$ and its transitive subset $\mathcal A_{\rm tr}$ has mass $T/2+o(1)$. The map to ordered rectangles is injective, as $a$ is recovered from $i,t$ and $l$ from $p,v$. We may insist on both column flips at $i,j$ and both row flips at $x,p$ on the ordered rectangle. Each bad angle costs at most $n$ choices of the other line. In terms of the extra cross tests we have
$$
          G(p,v)=1,\quad G(x,w)=0,\quad G(x,u)=1-G(p,t),
          \qquad H(i,t)=1,\quad H(j,v)=0,\quad
          H(j,w)=1-H(i,u).
$$
Write $r$ for exchanging the two rows and $c$ for exchanging the two columns. The following four sets are pairwise disjoint:
$$
        \mathcal A,\qquad r\mathcal A,\qquad
                    c\mathcal A_{\rm tr},\qquad rc\mathcal A_{\rm tr}.
$$
First, $\mathcal A$ and $r\mathcal A$ are disjoint by $G(p,v)=1,G(x,w)=0$. This also separates the third and fourth sets. Given a transitive member, $c$ cannot produce a member of $\mathcal A$ since $H(j,v)=0$. For $rc$ to produce a member would require $G(x,u)=H(j,w)=1$, hence $G(p,t)=H(i,u)=0$. Together with $X\to Y$ this gives $Y\to Z\to X\to Y$, impossible. Applying $r$ gives the remaining disjointness. Swapping rows or columns permutes the four-entry tuples without changing their multiplicity. By (5) the resulting union has mass $P+T+o(1)$ and contributes $o(1)$ to $\nu$.

### 4.3. An upper bound for the other rectangles

For fixed $t,u,v$, all rectangles with these three entries are indexed injectively by $j$ and require
$$
               H(j,t)H(j,u)G(T_j t,v)=1.
$$
The number of such eligible $j$ is $n/8+o(n)$ in mean absolute error over $t,u,v$. Indeed the number of $j$ with both $H$ incidences is $n/4+o(n)$ in pair mean by cut counting. At fixed $t,u$ their $T_j t$ are distinct, and cut of $G$ gives the remaining factor $1/2$ in mean over $v$. Each triple supports at most $n$ rectangles, so $q_{tu}(v,w)\le n/8$ up to $o(n)$ positive-part error in rectangle mean with denominator $n^4$.

The total mass of rectangles is $1/16+o(1)$ by cut of $F$. By §4.2 and [prism overlap (2)](../prism-overlap.md) with $\sum_j|A_j|^2=(1/4+o(1))n^3$,
$$
          32P^2\le 8\nu+o(1)\le 1/16-P-T+o(1).                  \tag{8}
$$
Combining with (7) gives $32P^2+(5/2)P\le11/128+o(1)$. Its positive endpoint is (6). In particular this is a joint restriction on the two moments and the cyclic part, even in ranges where (6) alone gives no information.

## 5. A sharper joint bound by testing two different corners

In fact
$$
     \boxed{\quad 4P^2\le\nu+o(1)\le \frac{1}{128}-\frac P4+o(1),
           \qquad P\le\frac{\sqrt3-1}{32}+o(1).\quad}              \tag{9}
$$
This avoids the transitivity estimate. It needs the activation count $|\mathcal A|/n^4=P/2+o(1)$ from §4.2, but no row or column exchanges. The numerical upper bound is about $0.0228766$.

Take the set $\mathcal B$ of ordered rectangles satisfying
$$
                         G(p,v)=H(i,t)=1.
$$
Both tests are necessary for the activated prism, so $\mathcal A\subseteq\mathcal B$. We claim
$$
            |\mathcal B|/n^4=1/64+o(1),\qquad
       n^{-5}\sum_{R\in\mathcal B} q_{tu}(v,w)=\nu/4+o(1).         \tag{10}
$$
These are two cut replacements, related to [crossing pairs §4](crossing-pairs.md) but with the tests at different entries. For a single rectangle fix $j,i$. The rows $x,p$ are independent choices from the common support. The test $G(p,P_i x)$ can be replaced by $1/2$ at uniform cost $o(n^2)$ even with the weight $H(i,P_j x)$ on $x$. Now fix $x,p$ and vary $i,j$ independently on their common support to replace $H(i,P_j x)$ by $1/2$. This gives the first identity.

The second sum counts two rectangles with identical ordered entries, imposing both tests in just the first one. Fix $j,i,j',i'$. Each of the two row pairs is an independent choice from the list of $(y,y')$ with $P_j y=P_{j'} y'$ and $P_i y=P_{i'} y'$. Both projections on this list are injective. Again use cut of $G$ across the two choices, including the $H$ weight on the top pair. The list lengths sum to at most $n^4$, by choosing $y,j,i,j'$ and recovering $y',i'$. Thus lists shorter than $\epsilon n$ cost at most $\epsilon n^5$ in total, and the rest cost $o(n^2)$ each on at most $n^3/\epsilon$ lists. After removing $G$, regroup by $x,p,x',p'$ instead. The two column pairs are now independent choices from the transposed list, with the same length estimate. Cut of $H$ removes the second test, proving (10).

The contribution of $\mathcal A$ to the sum in (10) is negligible by (5). Use the typical bound of §4.3 only on $\mathcal B\setminus\mathcal A$ to obtain
$$
             \nu/4\le \tfrac18(1/64-P/2)+o(1).
$$
The lower bound on $\nu$ in (8) gives $16P^2+P\le1/32+o(1)$ and proves (9).

In particular, when $P$ has positive lower limit, activated prisms produce $\Omega(n^4)$ ordered rectangles whose multiplicities are sublinear in occurrence probability. At the same time the global lower bound in (9) forces $\Omega(n^5)$ pairs of rectangles with identical entries. The separation in (5) explains why one cannot simply take the latter to be copies of the former. It remains open whether the two populations can coexist at half density. A gap in $P$ from its elementary upper bound is distinct from a strict gap in edge density.


## 6. Checks and status

[DATA] [check_prism_separation.py](check_prism_separation.py) passed on 534 systems including the small companion boards, cyclic and binary addition and seeded partial boards. It checked the diagonal graph keys, both injective error charges on 230,430 triangles including 10,853 recombinations, and the orientation conditions in §4 on 9,612 valid tournaments. The 3,301 retained activations, including 1,439 transitive ones, gave 9,480 distinct ordered rectangles summed over the boards. The independent list expansions in (10) matched direct counting on 5,224,226 ordered pairs of rectangles, including 3,130,164 with both tests on the first. The finite counts need not have the limiting ratios. The checks concern the combinatorial identities and error accounting, not graph removal, the cut limits or the existence of half-density examples.
