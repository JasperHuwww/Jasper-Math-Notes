# Localizing the two-representation diagonal to a growing Latin block

[PROOF, provisional hand proof] We work at quadratic four-edge count. The aim is to use the diagonal of [compact pairs §2](ramsey/compact-pairs.md) when there can be an unbounded number of distinct neighbourhoods. We first prove a general obstruction. Its application excludes the connected equality case of [neighbour paths §7](neighbour-paths.md).

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin table with parts of size $n$, $|E|=(1/2+o(1))n^2$, and $N\le Cn^2$ unordered sets of four edges on at most seven vertices. Use the shadows $F,G,H$ on $XY,XZ,YZ$, signs $f,g,h$ equal to twice these indicators minus one, and the partial matching $P_i:x\mapsto z$ at label $i$, with inverse $T_i$. Write $M_z x$ for the label of an occupied $(x,z)$. Use the unsigned count $K_3$ of [pair centres §1](ramsey/pair-centres.md).

Assume the following on a sequence, allowing deletion of $o(n)$ vertices per side and $o(n^2)$ occupied cells.

* The three parts have classes of size $(1+o(1))m$ uniformly, $m\to\infty$. The hit triples of classes form a partial Latin table. Within each retained triple the edge count is $(1/2+o(1))m^2$ uniformly.
* $D$ is a symmetric graph of positive lower density on labels. Each label class has a bounded number of subdivisions, called types within that class. Uniformly for labels $j,k$ in the same type of the same class, $|D_j\triangle D_k|=o(n)$, where $D_j$ denotes the neighbourhood.

Then
$$
                        \liminf \mathbb E_{i,j} D(i,j)K_3(i,j)>0.      \tag{1}
$$
In the type assumption it even suffices to cover the possible **outer** labels of a positive-density directed sublist of $D$ by a bounded number of such subdivisions per class. For this variant keep the full symmetric graph for the completion and restrict the initial triangles to that directed sublist.

Work with the remaining table, with deleted vertices isolated. The unsigned statistic can only decrease. All arguments below use the signs of this one table. Its global cuts and angle flips follow from [half cap §7](half-cap.md). Within a hit triple the shadows are the restrictions of the global shadows by class uniqueness. Almost every class pair is hit by the count of cells. We may assume uniform local $o(m^2)$ cut errors and $o(m^3)$ angle errors, since $\sum N_0\le Cn^2$ for the within-block counts $N_0$. Indeed discard the negligible mass of blocks with $N_0>m^{5/2}$ and apply half cap after padding each remaining block to its maximum side length. A pair of classes belongs to just one block on any given two axes.

Suppose (1) fails on a subsequence. Peel to minimum nonzero degree $\delta n$ as in [local completion](ramsey/local-completion.md), losing at most $2\delta n^2$ ordered pairs for small fixed $\delta$. Restrict the sublist as well. Neighbourhood differences on the retained vertices only decrease. Use just nonisolated labels for the types below.

## 2. Records and a thin family of tests

Keep the triangles
$$
 (a,i,t),(x,j,t),(x,i,v),\qquad D(i,j)=1,\qquad
                  F(a,j)=H(j,v)=G(a,v)=0.
$$
They have positive $n^3$ mass. For a directed sublist, the count at fixed $i,j$ before enforcing the holes is the number of cells $(x,i,v)$ with $F(x,j)H(j,t)=1$ where $t=P_j x$ and $H(i,t)=1$. Equivalently it is the size of the intersection of $A_i$ with $T_j(B_i\cap B_j)$, where $A_i,B_i$ are the domain and image of $P_i$. To see positivity on **any** dense directed sublist, start with the actual cells $(x,j,t)$ and the test $i$ in the sublist at $j$. Requiring $F(x,i)=1$ preserves positive mass by the $F$ cut at each $j$. Requiring $H(i,t)=1$ then preserves positive mass by [moving glue §§1,3](ramsey/moving-glue.md) on $(x,j)\mapsto t$ with test $i$ and separate masks on $(x,i),(j,i)$. The three holes cost $o(n^3)$ by the three angle flips.

Let $m_D(a,j,v)$ count these representations using the full peeled graph. By [word repetitions (2)](word-repetitions.md),
$$
       \lim_{\epsilon\downarrow0}\limsup_n n^{-3}
          \sum_{m_D\le\epsilon n}m_D=0.                            \tag{2}
$$
The same lower tail holds for the own multiplicity on the sublist by [pair Gram (3)](ramsey/pair-gram.md). Retain tips of own multiplicity at least $\alpha n$ for small fixed $\alpha$. Choose two representations and activate $F(p,i)=1$. As in compact pairs §2 this gives $\Omega(n^4)$ records
$$
 \begin{array}{lll}
 (a,i,t),&(x,j,t),&(x,i,v),\\
 (a,l,u),&(p,j,u),&(p,l,v),\\
 (p,i,w).&&
 \end{array}                                                       \tag{3}
$$
Indeed at each tip the lists of $i$ and of $p$ are injective, so the cut keeps half the ordered choices up to $o(n^2)$ per retained tip. There are $O_\alpha(n^2)$ such tips. Discard coincident representations. By the flip at $i$, with $j$ the only additional choice at fixed $i,x,p$, we can also require
$$
                         g(p,v)=+1,\qquad g(x,w)=-1.               \tag{4}
$$
At fixed $t,u$, the map $i\mapsto l=M_u T_i t$ is a partial injection. Each of $(i,j),(i,v),(i,w),(j,v),(j,w)$ determines the record. For example $i,v$ give $x$ and hence $j$, while $j,w$ give $p$ and hence $i$.

For each record test just the labels $k$ of the same type in the same class as $j$ with both
$$
                         S_k=T_k u,\qquad U_k=T_k t
$$
defined. Thus $S_j=p,\ U_j=x$. We claim that on this family
$$
       F(S_k,l)=1\quad\Longrightarrow\quad g(S_k,v)=g(U_k,w)
               \qquad\text{except on }o(n^4m)\text{ tests}.       \tag{5}
$$
An error of order $o(n^5)$ on unrestricted labels would be insufficient when $m=o(n)$. We use the completed swap on the $t$ side and a local angle on the $u$ side.

## 3. Paying for the restrictions in (5)

First require $D(i,k)D(l,k)=1$. There are at most $2nm$ choices of $j,k$, then $o(n)$ bad choices of $i$ or $l$ and at most $n^2$ choices of $t,u$. This costs $o(n^4m)$ by the keys in §2. On the left of (5), put $z=P_l S_k$. Use the actual triangle
$$
                      (a,l,u),\quad(S_k,k,u),\quad(S_k,l,z).      \tag{6}
$$
The three outside pairs are missing, up to $o(n^3)$ errors in $(u,l,k)$ by the flips, each with at most $2m$ choices of $j$ and $n$ of $t$. In particular $f(a,k)=-1$.

**The completed swap.** Use [word repetitions (3)–(4)](word-repetitions.md) on the peeled graph. Write $X_p=g(p,\cdot)$, $Z_w=g(\cdot,w)$. The completed operators are
$$
 (V_i b)(y)=-f(y,i)b(\Phi_i y),\qquad
 (W_i b)(s)=-h(i,s)b(\Psi_i s)
$$
with $\Phi_i,\Psi_i$ extending $P_i,T_i$. At coordinate $t$ we have
$$
   -g(U_k,w)\ \simeq\ (W_k V_i X_p)(t)\
       \simeq\ -(W_i V_k X_p)(t)
       =(V_k X_p)(a)=g(p,\Phi_k a).                               \tag{7}
$$
For the first comparison use $V_i X_p\simeq Z_w$ since $P_i p=w$, with the actual injection $t\mapsto U_k$. The second uses $D(i,k)=1$. Both have $o(n^4)$ errors in $(p,t,i,k)$ with full denominators. Given these four coordinates there are at most $2m$ choices for $j$, whence $u=P_j p$ and the record follows. Thus (7) costs $o(n^4m)$.

**Evaluation at a dependent row.** The conclusion $Z_{\Phi_k a}\simeq Z_z$ of word repetitions (3) is averaged on (6) and a free row. Here the row $p$ is constrained. We claim that
$$
                            g(p,\Phi_k a)=g(p,z)                 \tag{8}
$$
except on $o(n^4m)$ tests. Use the full multiplicity $m_D(a,k,z)$ of (6). Discard tips with $m_D<\epsilon n$ at cost bounded by $2mn$ times their occurrence count, since $j,t$ suffice to complete (6). This is negligible in the iterated limit by (2). For the other tips, word repetitions (3) gives
$$
     \sum_{a,k,z,p}m_D(a,k,z)\,1_{\{g(p,\Phi_k a)\ne g(p,z)\}}
                       =o(n^4).
$$
Hence only $o_\epsilon(n^3)$ failing quadruples survive. At fixed $(a,k,z,p)$, the row $S_k$ lies in the class of $p$ because $k,j$ share a label class and $u$ is common. There are at most $2m$ possible $S_k$, each determining $l=M_z S_k$, $u=P_l a$ and $j=M_u p$. Only $t$ is still free. Thus the retained cost is $o_\epsilon(n^4m)$. Let $\epsilon$ decrease. The weight $m_D$ in this argument is essential because the number of usable choices of $l$ is bounded by the local class size.

**The internal flip.** The two actual edges at $l$ on $p,S_k$ lie in a single hit block. Thus
$$
                          g(p,z)=-g(S_k,v)                       \tag{9}
$$
except on $o(n^2m)$ triples $(p,S_k,l)$, by the local $o(m^3)$ bound summed over $O(n^2/m^2)$ blocks. Each triple costs at most $n^2$ lifts, since $k,t$ suffice and $u=P_k S_k$. This includes the diagonal failures at $k=j$. Combining (7)–(9) proves (5).

## 4. A single block of the diagonal table

Group records by $t,u$, the class of $i$ and the class and type of $j$. There are $O(n^4/m^2)$ groups and each contains at most $4m^2$ records. In any nonempty group the classes of all seven cells in (3) are prescribed. Indeed the class of $a$ follows from $i,t$, that of $l$ from $a,u$, and those of $x,p$ from $j,t$ and $j,u$. Write these last two row classes as $\mathcal X,\mathcal P$, the class of $l$ as $\mathcal L$, and those of $v,w$ as $\mathcal V,\mathcal W$. The latter two follow from $p,l$ and $p,i$. The available set $J_*$ of test labels in §2 is constant across the group, with $U_k\in\mathcal X$, $S_k\in\mathcal P$.

We need the hit block $(\mathcal P,\mathcal L,\mathcal V)$ and also the block on the class pair $(\mathcal X,\mathcal W)$, with $N_0\le C'm^2$ for a fixed sufficiently large $C'$ on both. The second pair can be missed despite the prescribed classes in (3). The fraction of row-symbol pairs in missing or excessive blocks is $o(1)+O(C/C')$ by §1. Both $(p,v)$ and $(x,w)$ have at most $n^2$ extensions apiece. For the former choose $j,t$, giving $l=M_v p$, $x=T_j t$, $i=M_v x$, $u=P_j p$. For the latter choose $i,j$, giving $p=T_i w$, $t=P_j x$ and $u=P_j p$. Consequently these block restrictions leave positive $n^4$ mass.

There is therefore a sequence of groups with $\Omega(m^2)$ records and $o(m^3)$ failures in (5) in each chosen group. Indeed discard groups with fewer than a small fixed multiple of $m^2$ records, then use the total error bound. In particular $|J_*|\ge c m$ for some $c>0$ since each $j$ has at most $2m$ records. Define
$$
           B_{vw}=\{k\in J_*:g(S_k,v)\ne g(U_k,w)\}.
$$
Every record has $j\in B_{vw}$ by (4).

Apply [local completion §1 (2)](ramsey/local-completion.md) inside $(\mathcal P,\mathcal L,\mathcal V)$ padded to order $(1+o(1))m$. Use the law of $(l,v,w)$ of a uniform record in the chosen group. Each of $(l,v),(l,w)$ has atoms $O(m^{-2})$ by the keys in §2. Use $y=S_k$ as the independent row test, with $k$ recovered from $y$ on the image of $J_*$. The discrepancy splits into two products of masks on $(y,v)$ and $(y,w)$, the latter using $U_k$ as a function of $y$. Masks vanish outside the image, and $w$ may index an arbitrary second set of size at most the padded order, increasing the padding by $o(m)$ if necessary. The local shadow test is exactly $F(y,l)$. By (5) the lemma removes this test. Hence
$$
                       \sum_{\rm records}|B_{vw}|=o(m^3).          \tag{10}
$$
Discard $o(m^2)$ records to have $|B_{vw}|=o(m)$ uniformly on all remaining records.

## 5. Bounded possibilities and the final contradiction

Use the hit block on $(\mathcal X,\mathcal W)$, with third class $\mathcal B$. Put $U=\{U_k:k\in J_*\}$, of size at least $cm$. For $w\in\mathcal W$ take the set of labels
$$
              L_w=\{b\in\mathcal B:T_b w\in U\}.
$$
By the local cut, all but $o(m)$ symbols have $|L_w|\ge cm/3$. Also the ordered number of distinct symbol pairs and common labels in the block with both crosses occupied is at most $12C'm^2$ by the double-positive charge. Discard symbols with cost more than $C''m$, with $C''$ sufficiently large. Each discarded $w$ costs at most $2m$ records, since $i,w$ is a key. We still have $\Omega(m^2)$ records.

For a fixed $v$, all its remaining $w$ have columns $g(\cdot,w)$ at pairwise distance $o(m)$ in number of positions on $U$, by (10) after trimming. If two such distinct symbols share at least $\xi m$ labels of their $L$ sets, then at least $\xi m-o(m)$ of these common labels have both crosses occupied. Indeed the two row maps on the common labels are injective into $U$, and each uncrossed position is occupied. Take $\xi=c^2/100$. The graph of these large intersections has maximum degree at most $2C''/\xi$. Any independent set of size $b>0$ has
$$
                     (c/3)^2\le (1+o(1))(2/b+\xi)
$$
by Cauchy on the loads on $\mathcal B$. This bounds the independence number, and hence the number of $w$ at fixed $v$. There are only $O(m)$ surviving pairs $(v,w)$.

Make a tripartite graph on $i$, $j$ and $(v,w)$ by inserting all three edges of each record. It has $O(m)$ vertices and $\Omega(m^2)$ edge-disjoint triangles by the keys in §2. But every recombined triangle on $i,k,(v,w)$ has $k\in B_{vw}$ by the edge joining $k$ to $(v,w)$ and (4). The edge joining $i$ to $(v,w)$ has just $o(m)$ such completions, uniformly. Thus there are $o(m^3)$ triangles, contradicting triangle removal. This proves (1).

## 6. Consequence at the endpoint

Assume $\mathbb E DK_3=o(1)$ and $\mathbb E D\to1/4$. Use the label halves of [pair cycles](pair-cycles.md). If both half projections in [neighbour paths §7](neighbour-paths.md) had connected limits, [profile shifts](profile-shifts.md) and [profile blocks](profile-blocks.md) would supply the hypotheses of §1, contradicting (1). Thus only the disconnected alternative can occur.

Equivalently, on the one-quarter subsequence, up to switching names of halves there must be balanced binary signs on $X,Z$ whose product agrees with the **given** label cut on all but $o(n^2)$ actual edges. This follows by the disconnected case there and subsequence extraction. It is stronger than existence of some binary factor. No lower bound on an individual signed centre, no exclusion of the aligned binary case, and no strict half-density gap is inferred here.

## 7. Finite accounting

[DATA] [Local diagonal checks](code/check_codex_block_diagonal.py) used 108 small partial Latin tables with a binary quotient and cyclic, binary or permuted local tables. The checks kept 19,421 records in 16,193 groups. They tested the five keys, the two class-pair loads, the bounds on the four error projections, and the recombined triangles. On 29,352 charged comparisons the four actual errors in (7)–(9) were nonzero 5,201, 3,543, 41 and 25,057 times respectively. On every diagonal the sum of the four error indicators was odd. In an initial test a clique of a simple graph was treated as if its neighbourhoods agreed exactly. The missing loops were then counted as type exceptions, as allowed by §3. The test also includes 2,000 scalar size and short-distance estimates for the preceding two notes. It does not check the analytic or removal inputs.
