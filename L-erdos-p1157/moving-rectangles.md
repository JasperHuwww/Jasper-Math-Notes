# Two rectangles with varying test sets

[PROOF, provisional hand proof for audit] This extends [nested rectangles §§2–4](nested-rectangles.md) in a different direction. The multiplicities within the auxiliary table are bounded. The allowed tests now depend on **both** coordinates of a position. Only the column masks need a finite list approximation. The row masks are cut-uniform. The initial comparison uses the six-cycle idea of [product columns §1](product-columns.md).

**Continuation.** [Occupied diagonal §§1–5](occupied-diagonal.md) excludes (10) here under $K_+=o(1)$ and $N=O(n^2)$. Section 7 there gives the local strengthening of (9) without a spectral rate.

## 1. Statement

Use the half regime with $N=o(n^3)$. We need the cut bound on $F$, injectivity of $c\mapsto T_y c$ and $y\mapsto T_y c$ where defined, and the angle sign
$$
              g(T_y c,d)g(T_y d,c)=-1                             \tag{1}
$$
apart from $o(n^3)$ triples $y,c,d$ on joint definition. Write $A_b=\{p:F(p,b)=1\}$. All index sets have size at most $n$, and a missing entry or undefined test fails any condition requiring it.

Suppose there is a table with $\Omega(n^2)$ occupied positions $(b,s)$ and entries $C(b,s)\in Z$, where $b\in Y$. A given symbol appears at most once in each column $s$ and at most $K$ times in each row $b$, for a fixed $K$. There are sets $D_s\subset X$ such that for every fixed $\epsilon>0$ they can be approximated in mean normalized symmetric difference within $\epsilon$ by a list of bounded size independent of $n$. There are signs $a_b(p),d_s(p)$ such that
$$
            g(p,C(b,s))=a_b(p)d_s(p)
                \qquad(p\in A_b\cap D_s)                         \tag{2}
$$
apart from $o(n^3)$ choices. Finally assume
$$
       \sum_{(b,s)\text{ occupied}}\#\{y:T_y C(b,s)\in A_b\cap D_s\}
                            =\Omega(n^3).                         \tag{3}
$$
Then these properties are inconsistent.

Restrict to positions with $o(n)$ errors each in (2), losing $o(n^2)$ positions by slow trimming. We will count two rectangles with the same upper left symbol $q$. Write the two rows on the left as $b,w$ and the two rows on the right as $B,W$. Their first columns are $s,S$ and their second columns will be $j,J$. For any position put
$$
                       Z_{v,k}=T_y C(v,k).
$$
All eight evaluations use the same $y$. To apply (2) to all four entries of a rectangle at a test from the other rectangle, that test must belong to both row masks and both column masks of the first rectangle. We call this the cross condition. There is no requirement that every test belong to all the masks on its own side.

## 2. Two initial columns

A single initial column is given by $y,q,s,w$. The root $q=C(b,s)$ determines $b$ at $s$. Require $(w,s)$ to be occupied and
$$
       z=T_y q\in A_b\cap A_w\cap D_s,\qquad
                   x=Z_{w,s}\in D_s .                            \tag{4}
$$
There are $\Omega(n^4)$ such records. Indeed for fixed $s,y$ take the set of rows $b$ whose occupied entry passes the test in (3). For $w$ in the same set, imposing $F(z,w)=1$ retains half the square up to $o(n^2)$ uniformly, since $b\mapsto z$ is injective. Sum and apply Cauchy–Schwarz.

Take two such records at the same $y,q$, with $X'=Z_{W,S}$ on the right. We claim that $\Omega(n^6)$ pairs satisfy
$$
    X'\in D_s,\quad x\in D_S,\qquad
           X'\in A_b\cap A_w,\quad x\in A_B\cap A_W .             \tag{5}
$$
The two tests at $z$ are already in (4).

Fix $y,q$. View each record as an edge $e=(s,w)$ with $b=b(s)$ and label $x_e=x$. For fixed $s$ a given $x$ occurs at most once, for fixed $w$ at most $K$ times, and at most $n$ times in all. Given $x$, a particular $b$ or $w$ occurs at most $K$ times. Indeed $q$ occurs at most $K$ times in a row. Define
$$
 H_e(p)=f(p,b)f(p,w),\qquad
 M(e,e')=1_{\{x_{e'}\in D_s,\ x_e\in D_S\}},\qquad
          \xi(e,e')=H_e(x_{e'})H_{e'}(x_e).
$$
We have the count
$$
 16\#\{(e,e')\text{ satisfying }(5)\}
       =\sum_{e,e'} M(e,e')(1+\xi(e,e'))+o(n^4)                 \tag{6}
$$
uniformly at fixed $y,q$.

To check (6), expand the four indicators in (5) after the two column masks. In any term with exactly one $f$ from the left edge, first fix $x_e=x$. Approximate $D_s$ by a fixed list and separate that edge by list entry. The other mask now depends only on the right edge at fixed $x$. The sum is a cut test of $f(x_{e'},b)$ or $f(x_{e'},w)$ with bounded weights, up to multiplicities $n$ on the first coordinate and $K$ on the second. Its cost is $o(n^3)$ for each $x$ and list entry. Sum over $x$. The list replacement costs at most $n^2\sum_s|D_s\triangle D_s^{\rm list}|$ since $x_{e'}$ has multiplicity at most $n$, and can be made arbitrarily small in $n^4$ units. The right-edge version is identical.

For a term with both factors from the left and none from the right, approximate both masks by lists. Fix the two list indices. The $x_e$ mask simply restricts left edges and the $x_{e'}$ mask restricts right edges. The right labels have multiplicity at most $n$, and the left pairs $b,w$ at most $K$. Use
$$
     \sum_{b,w}\left|\sum_p a(p)f(p,b)f(p,w)\right|=o(n^3)
                          \quad (|a|\le1),
$$
uniformly by the cut bound on $f$ after fixing $w$. Thus the term is $o(n^4)$. Exchange the sides for the other such term. This leaves exactly (6).

If the claim fails, pass to a subsequence and choose $y,q$ giving $\Omega(n^2)$ edges and $o(n^4)$ pairs violating $\xi=-1$ among pairs with $M=1$. This follows from (4), (6) and averaging. Retain one sign of the diagonal $H_e(x_e)$ on at least half the edges. Call the resulting density lower bound $\gamma>0$ in $n^2$ units.

Choose a fixed small $\epsilon>0$ depending only on $\gamma$. Group the $s$ by a finite list so that aside from at most $\gamma n/4$ columns, each $D_s$ differs from its list entry on at most $\epsilon n$ points. This follows by taking the mean tolerance small enough. Some group $I$ of size $\Omega(n)$ has edge density at least $\gamma/2$ on $I\times[n]$. Indeed groups below that density account for at most $\gamma n^2/2$ edges, and there are only boundedly many groups. There are at least $(\gamma/2)^6 |I|^3 n^3$ ordered homomorphisms of a six-cycle in this bipartite graph. For example, count pairs of three-step paths by Cauchy–Schwarz, using the bound on three-step paths from the edge density, or use the sixth power of the largest singular value of the incidence matrix. Repeated vertices within a part cost $o(|I|^3n^3)$.

On almost all the required cycles, in the sense of losing at most $60\epsilon |I|^3n^3$, we have $M=1$ for every edge pair. Indeed $x_e\in D_s$ already, and after fixing the three column indices, a specified $w$ coordinate can give at most $2\epsilon n$ failures of membership in another such mask, by injectivity at $s$. There are at most fifteen unordered pairs. For pairs sharing their column there is no failure, and for each two different columns there are four edge pairs and two tests per pair. Choose $\epsilon$ so the retained count is still positive on the scale $n^6$.

Any incompatible sign pair on these cycles costs $o(n^6)$ choices. For nonadjacent pairs use the $o(n^4)$ error count at cost at most $n^2$ each. **Adjacent pairs require a separate check** since there are only $O(n^3)$ such pairs. We give that check below.


For each $(x,p)$ and each sign $\sigma$ take the bucket of edges $e$ with $x_e=x$, $p\in D_s$ and $H_e(p)=\sigma$. A pair with $M=1$ and $\xi=+1$ uses a bucket at $(x,p)$ and the same sign at $(p,x)$. At fixed $\tau>0$ the number of $(x,p)$ admitting two such buckets of sizes at least $\tau n$ is $o_\tau(n^2)$, by the product count. These pairs cost $o_\tau(n^3)$ adjacent pairs by the bounds on the labels at a common vertex. Buckets of size below $\tau n$ account for at most $2\tau n^3$ choices of $(e,p)$, each with at most $1+K$ adjacent edges labelled $p$. Use both orders and let $\tau$ decrease to zero. This proves an $o(n^3)$ bound on the bad adjacent pairs with mutual masks, and they have at most $O(n^3)$ extensions each.

On a surviving cycle the product of the fifteen $\xi$ is negative. Yet for any fixed $p$ the product of $H_e(p)$ over the cycle equals one, since each $w$ occurs twice and each $s$ contributes the same $b(s)$ twice. Multiply at the six test labels and remove the six equal diagonal signs. This gives a positive product, a contradiction. It proves (5).

## 3. Extending one side

The following counting step addresses the dependence of the masks on $s,S$. Throughout the initial data consist of
$$
      y,b,B,w,W,s,S,\qquad C(b,s)=C(B,S)=q ,
$$
with (4) on both sides and (5). They have six free indices up to a constant factor. In addition one may keep $h$ arbitrary auxiliary indices, each with at most $n$ choices, and impose arbitrary further restrictions. Suppose the resulting family has size at least $\delta n^{6+h}$.

We can pair $\Omega(n^{7+h})$ members of the family over the same
$y,b,B,w,W$ and auxiliary indices. Write the two pairs of first columns as $(s,S),(j,J')$ and their corresponding tests as $(z,x,X'),(\widetilde z,\widetilde x,\widetilde X)$. We may insist on
$$
           \widetilde z,\widetilde x\in D_S,\qquad z,X'\in D_j .    \tag{7}
$$
This allows us to keep column $j$ on the left. The row masks for this new column are already supplied by its own initial data. The symbol $C(b,j)=C(B,J')$ need not equal $q$.

To prove this fix $b,B,y$ and let $L$ be the list of all pairs $(s,S)$ with $C(b,s)=C(B,S)$ and $z$ defined. This list ignores $w,W$, the auxiliary indices and all other restrictions. A given $s$ or $S$ occurs at most $K$ times. A given $z$ occurs at most $K^2$ times. Use the measure assigning each list member weight $1/(Kn)$ and pad to a probability with a null outcome. The other free indices are uniform, so the family has probability at least $\delta/K$.

First trim $s,S$ to those within $\epsilon n$ of fixed list approximations to $D_s,D_S$, with $\epsilon>0$ to be chosen using only $\delta,K$. Make the total loss at most $\delta/(2K)$, using the multiplicity bound for each column index. Partition the remaining pairs by both approximations into at most $H$ classes. Null outcomes are kept separate. The strength of these approximations is chosen before the next partition.

Order the $X$ vertices on the aligned interval and further refine by the cell of $z$ in a fixed fine equal-interval partition of size $m_0$, rounded to vertices. For this part of the proof we need the masks approximable **by unions of such intervals** in mean, with arbitrarily small error as the partition is refined. This is automatic after a compatible ordering of $X$. Indeed take a sequence of finite lists at errors $2^{-l}$, order the vertices by the common refinement of the first $l$ lists down to depth tending to infinity, and observe that every entry of a fixed list is then a union of boundedly many intervals. In the application the aligned order already suffices.

Sample the first pair with the above probability and a second independent pair conditional on its refined class. Conditional on $y,b,B,w,W$ and the auxiliary indices, the chance of both satisfying the trimmed family is at least the square of the one-draw chance by Jensen. Hence the overall probability is at least $\delta^2/(4K^2)$. We estimate the errors **before** imposing joint success.

The two tests $\widetilde x\in D_S$ and $X'\in D_j$ cost at most $4\epsilon$ together on joint success. Indeed $\widetilde x\in D_{J'}$ and $X'\in D_s$ already, and the two pairs of sets have differences at most $2\epsilon n$. The variables $w,W$ are still independent uniform before imposing success. The relevant maps from $w,W$ to $\widetilde x,X'$ are injective where defined. Choose $\epsilon$ small enough to make this cost at most $\delta^2/(32K^2)$.

Discard refined classes with probability below $\tau/m_0$. This costs at most $H\tau$, so take $\tau$ sufficiently small after fixing $H$. Within any remaining class each possible $\widetilde z$ has conditional probability at most $K m_0/(\tau n)$. The chance of $z\in D_S$ but $\widetilde z\notin D_S$ on these classes is thus bounded, up to a constant depending on $K,\tau$, by the average within-cell disagreement of $1_{D_S}$. For clarity, in this estimate the first draw has no class restriction after dropping the small-class indicator. At fixed $b,B,s,S$ in the unconditioned list count, $y$ is free and the defined $z=T_y q$ has atoms at most $1/n$. Also each $S$ has multiplicity at most $K$ in the list. Thus the bound is at most
$$
 \frac{K}{\tau}\,\frac1n\sum_S
      \frac{m_0}{n^2}\sum_{\text{cells }I}
            \sum_{p,p'\in I}|1_{D_S}(p)-1_{D_S}(p')| .
$$
This tends to zero as $m_0$ increases after the upper limit in $n$, by the interval approximation. By symmetry of the two draws the error $z\notin D_j,\ \widetilde z\in D_j$ has the same bound using the other column index. These are exactly the remaining errors for (7) on joint success.

Take $m_0$ sufficiently large. A fixed positive probability survives. Each refined-class draw after the first has atoms at most $m_0/(Kn\tau)$ on the retained classes. This turns the probability into $\Omega(n^{7+h})$ pairs as claimed. In particular no accuracy needs to be smaller than the reciprocal of its own list size.

## 4. Closing the two rectangles

First use §3 with $h=0$. Drop $J'$ at a cost of at most $K$ choices since $B$ and $C(b,j)$ are fixed. We obtain $\Omega(n^7)$ records consisting of the two initial columns and a second left column $j$, with the cross condition between the left rectangle and the initial right column.

Now apply §3 with the roles reversed, keeping $j$ as one auxiliary index, and using these records as the entire restricted family. The new column $J$ on the right satisfies the cross condition with the initial left column by (7) in that orientation. It also satisfies the cross condition with column $j$, since the second member of the pair contains this very same $j$ as its left extension. The unused new first column on the left again costs at most $K$ choices. This gives $\Omega(n^8)$ ordered pairs of full rectangles with the cross condition.

To finish, take the eight independent indices
$$
                       y,q,s,S,w,W,j,J .
$$
They determine the records, with $b,B$ specified by $q,s,S$. Before imposing success each nonroot symbol in the left list
$$
           q,\quad C(b,j),\quad C(w,s),\quad C(w,j)
$$
has conditional atoms at most $K/n$ given $q$, by exposing $j$ or $w$ last. The right list has the same property and is conditionally independent given $q$. Thus each of the fifteen comparisons across the lists other than root against root has joint symbol atoms $O_K(n^{-2})$. The free $y$ permits (1) at all fifteen, outside $o(n^8)$ choices. The root against itself gives positive product by actual incidence.

On the other hand the product of each rectangle's four $g$ columns on a test from the opposite list is one by (2), up to $o(n^8)$ choices. The two row and two column signs cancel. Each evaluation on an error of the trimmed table costs $o(1)$ over $y$ by injectivity, and the cross condition supplies the domains. Multiplying over the eight tests makes the product of all sixteen comparisons positive. This contradicts the preceding signs, proving §1.


## 5. Application at a positive atom

Use [arm symmetry §9](arm-symmetry.md) with $N=o(n^3)$, $K_+=o(1)$ and a converging typical sequence of $i$ with $\beta=P\{1\}>0$. Then for every fixed $K$
$$
           \#\{\tau:a=i,\ m_{ibc}\le K\}=o(n^2).                  \tag{8}
$$
In fact (16)–(19) of that note for $M_n=K$ use only $D_4=o(1)$ and the comparison errors, so they apply here at subcubic count. If (8) fails, restrict to this positive-density table $b,s$ with $C(b,s)=c$. The multiplicities hold because $s,c$ recover $r$, hence $b$ from $t=P_s i$, and at fixed $b,c$ there are at most $K$ representations. The sets $D_s$ there have the required approximation property by (16). Identity (19) is precisely (2), with
$$
                  a_b(p)=g(i,P_b p),\qquad d_s(p)=f(p,s)
$$
on the required sets. Extend the first sign arbitrarily outside $A_b$.

For (3), the number of $y$ at a position is the number of $p\in D_s\cap A_b$ with $G(p,c)=1$. This equals $\beta n/4+o(n)$ in table mean. Indeed the size of the test set is $\beta n/2+o(n)$ there. The sum of $a_b(p)f(p,s)$ over that set is $o(n)$ in mean absolute error by replacing $D_s$ by a fixed finite list and using the cut bound on $F$ with each $b$ and list entry fixed. Then use (2). This proves (3), contradicting §1.

Assume additionally $N=O(n^2)$. Combining (8) and [arm symmetry §9](arm-symmetry.md) gives
$$
  \lim_{\epsilon\downarrow0}\limsup_n
        n^{-2}\#\{\tau:a=i,\ D_4m_{ibc}\le\epsilon\}=0              \tag{9}
$$
on every such converging sequence. If this fails, take a contrary diagonal family of positive mass with $D_4m_{ibc}=o(1)$, then remove bounded multiplicities up to a slowly diverging cutoff by (8). This violates (15) there.

## 6. A uniform set of input rows on a subsequence

Suppose $K_+=o(1)$, $N=O(n^2)$ and $D_4=O(1/n)$. Every subsequence has a further subsequence on which there are $\delta>0$ and sets $I_n\subset X$ of size at least $\delta n$ such that
$$
 \lim_{\epsilon\downarrow0}\limsup_n\max_{i\in I_n}
             n^{-2}\#\{\tau:a=i,\ m_{ibc}\le\epsilon n\}=0 .       \tag{10}
$$
The same conclusion holds for the outer symbols after exchanging $X,Z$ and passing to a further subsequence if necessary. The two sets are not required to have common triangles. The row version still holds if one restricts the triangles to those with $a,r\in I_n$ and uses the multiplicities **within** that restriction.

Here is an elementary selection proof. For odd $q$ write $h_q(i)=\mathbb E_x m_i(x)^q$ as in arm symmetry §8. If for some fixed $q$ the mean positive part has positive upper limit, pass to a subsequence and choose a positive fraction of typical rows on which $h_q$ is bounded below by a positive constant. Then (14) there ensures $\beta>0$ in every cut limit of every selection from these rows. Otherwise the mean absolute value tends to zero for every odd $q$ by global skew. Take the positive fraction of rows with a negative rectangle from centre split §9, and delete $o(n)$ rows to have all fixed odd moments tending to zero uniformly by a slow diagonal. In every cut limit, $\alpha=P\{-1\}>0$ by arm symmetry (12). The symmetry of the row mean law and §6 there imply $\beta>0$ as well, including the case $L=1$ by the mean-zero column law. In both cases failure of (10) would provide a convergent sequence contradicting (9).

For the last assertion of the first paragraph, among triangles with $m_{ibc}>\epsilon n$ there are at most $n/\epsilon$ distinct pairs $b,c$ at $i$. Those pairs contributing at most $\epsilon' n$ representations within the restriction therefore account for at most $(\epsilon'/\epsilon)n^2$ restricted triangles. Send $\epsilon'$ to zero first. The same calculation works for any further restriction. In particular there are $\Omega(n^3)$ triangles with both $a,r\in I_n$, by summing the squares of the counts at each $t$ and applying the angle flip. Their restricted multiplicities satisfy the claimed lower tail.

These results force a linear multiplicity regime on a common positive fraction of rows. They do not prove that the discrepancies of those triangles vanish.

