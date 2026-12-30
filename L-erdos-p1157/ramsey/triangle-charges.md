# Quantitative two-colour supersaturation using marked triangles

[PROOF, provisional] This is a research continuation of [clusters.tex](clusters.tex) and [the flag account](flags.tex). It uses no numerical enumeration. All systems here are linear triple systems. Fix $k\ge4$. For one colour let $M$ be the number of blocks, $A$ the number of unordered angles, $J=\sum_a j(a)$ three times the number of loose triangles, and $N=N_k^\triangle$ the number of unordered $k$-block sets spanning at most $k+3$ points **and containing a loose triangle**. For shorthand write $v(D)$ for the size of the union of a block set $D$.

We prove
$$
 J\le (2-\sigma)A+2200 kN+16 k^{7/2}M,\qquad \sigma=1/(3k).          \tag{1}
$$
In particular for a two-coloured partial Steiner triple system, using the sum of the two $N$'s and writing $\eta$ for the fraction of uncovered ordered pairs including the diagonal,
$$
 n\ge576 k^{9/2},\qquad \eta\le1/(144k)
 \quad\Longrightarrow\quad N\ge n^3/(422400 k^2).                 \tag{2}
$$
Section 6 reduces the order requirement to $288 k^3 H_{k-2}$ for the same conclusion. The new dependence on $k$ is useful asymptotically. The previous constants of [two.tex](two.tex) remain preferable in part of the range when counting all witnesses.

## 1. Which marked triangles can be charged?

Call a witness $W$ admissible if either $v(W)<k$ or $|D|-v(D)\le3$ for **every** $D\subseteq W$. For a loose triangle its three outer tips are the points belonging to only one of its three blocks. A triangle of $W$ is active if

* a different loose triangle of $W$ shares an angle with it, or
* a further block of $W$ covers two of its outer tips.

Let $B$ be the sum of the numbers of active triangles in admissible witnesses. For $M\ge2k^4$ we claim
$$
                            B\le 200 kN.                          \tag{3}
$$
A fixed angle has at most four joins by linearity. Therefore a fixed block is in at most $2(k-1)$ triangles of a witness, and each triangle has at most nine neighbours sharing an angle.

First consider the hereditary condition $|D|\le v(D)+3$. Give each block all three common dummy options in addition to its points. By Hall's marriage theorem we can assign distinct points to the blocks after leaving at most three blocks unassigned. Call an assigned block the owner of its assigned point. At most $6k$ triangles contain an unassigned block. At most $12k$ have a block owning one of the triangle's intersection points. Indeed choose the other block at this intersection, choose its point, recover the owner, and allow four joins. Thus at most $18k$ triangles fail to own all their tips, meaning each participating block owns its own tip.

Two triangles both owning all tips cannot share an angle. Each of its two arms has a specified tip, so the third block must cover a fixed pair and is unique. Hence at most $9\cdot18k$ further triangles are active by adjacency. For the other type, choose the extra block, a pair on it, the two owners determined by the pair, and at most four joins. This gives another $12k$, for a total of at most $192k$.

For $v(W)<k$ fix one loose triangle of $W$. At least three points have multiplicity at least two, so at least $k-v(W)+3\ge4$ blocks have no private point. Select one outside the fixed triangle, by a deterministic rule. Replace it by any of the $M-k$ outside blocks. The new set still has the triangle and spans at most $k+2$ points. For each output, guess the added block in at most $k$ ways. The removed block lies entirely on the remaining support of size less than $k$, giving at most $k^2$ possibilities by linearity. There are therefore at most $k^3 N/(M-k)\le N/k$ such dense witnesses. Each has at most $2k^2$ triangles, proving (3).

For $M<2k^4$, (1) follows immediately from
$$
 J\le (6M)^{3/2}/2\le12k^2M.
$$
Indeed the unweighted shadow has $3M$ edges. Its triangle count is the trace of the cube of its adjacency matrix divided by six and at most $(6M)^{3/2}/6$ by the sum of squares of eigenvalues. Every loose triangle corresponds injectively to a shadow triangle on its intersection points. In §§3–4 one may still use the structural construction at small $M$, using the trivial bound $O_k(M)$ on the number of angles if necessary when $k$ is fixed and $M<2k^4$.

## 2. Admissibility is preserved by the required gluing

An ordinary growth piece starts with an angle and inserts one block at a time through at least two old points. We also allow the three-triple steps of [clusters.tex](clusters.tex), Lemma jump, under precisely its hypotheses. Either type satisfies
$$
 v(P)\le |P|+3,\qquad v(P)-v(D)\le |P|-|D|\quad(D\subseteq P,\ |D|\ge2).       \tag{4}
$$
A piece reaching $k$ and containing a loose triangle is admissible. For the hereditary assertion if $v(P)\ge k$, apply (4) and handle smaller $D$ directly.

One may instead start with a whole piece of positive slack $v(P)\le|P|+2$ and append pieces each sharing at least one previous block, adding at most as many points as new blocks, except possibly one extra point in the final step. If the result $W$ has size $k$ and contains a loose triangle then it too is admissible. Its span is at most $k+3$. For $D\subseteq W$, charge lost points of $V(W)\setminus V(D)$ at their first appearance. In the first piece the loss is at most the number of omitted blocks by (4) if at least two are retained, and at most that number plus two otherwise. In any subsequent piece let $I$ be all its previously present blocks and $R$ its newly added blocks retained by $D$. New points in $V(I\cup R)$ cannot contribute a loss at this stage. Apply (4) to $I\cup R$ to charge at most the newly omitted block count if $|I\cup R|\ge2$. Otherwise all new blocks are omitted, so use the actual increment, with at most one extra point at the end. Hence
$$
                       v(W)-v(D)\le k-|D|+3.
$$
This suffices if $v(W)\ge k$. The alternative $v(W)<k$ was included precisely for unions where the absolute slack has grown too large.

## 3. Bad closures and deleted arrows

The two-point closure of an angle depends only on its full bow-tie component $K$, since each angle reaches the whole component by triangle growth. Call $K$ good if its closure has size below $k$ and is tight (span equal to size plus three). A tight closure is sparse by [many.tex](many.tex), Lemma glue. Components with two or three blocks have $J_K-(2-\sigma)A_K\le0$ because each angle has at most one join. We use only this sign for them in (1).

In a bad component on at least four blocks every member angle belongs to a triangle adjacent to another one. This follows by connectivity, since a single triangle accounts for only three blocks. Starting at the given angle one can insert these triangles first, on four blocks. When the closure reaches $k$, continue this order up to $k$. By §2 the angle is in an active triangle of an admissible witness.

For smaller bad closures with positive slack, consider just the angles in components on at least four blocks not yet captured by an active triangle of any admissible witness. At most $k-2$ such angles can use a fixed block. Otherwise start with the whole closure of one of them. At each size below $k$ take an angle at the same block with partner still outside and attach its whole closure if it fits, or its growth prefix stopped on first reaching size $k$. A whole closure of positive slack adds at most as many points as new blocks by (4) or the single shared block. The last prefix may add one extra point. Section 2 applies and the initial closure contains the required adjacent triangles, a contradiction. Counting both ends gives at most $(k-2)M/2$ uncaptured angles. Thus the bad contribution to $J-(2-\sigma)A$ is at most
$$
                   3\big(3B+(k-2)M/2\big),                       \tag{5}
$$
using $j(a)\le4$ and $\sigma<1$.

For good $K$ with $E_K=J_K-2A_K\ge-1$ draw one arrow for each triangle with $g(T)\ge2$, using [flags.tex](flags.tex), Lemma leafcost, and [forest.tex](forest.tex). The two or three blocks covering pairs of outer tips are called arms and belong to $H_K$ since each creates a joining triangle. Their angles determine a single target $J'$ distinct from $K$. Its closure lies in the sparse closure of $K$, so is tight by growth and sparsity and is smaller than $k$. These assertions use only the source closure. Fix two of the arms and let $S$ be the five blocks consisting of them and the triangle. **Delete the arrow** if any admissible witness contains $S$. There are at most $B$ deletions, since its triangle is active by the second test and specifies the arrow uniquely.

## 4. Clusters of retained arrows

Take all good components and form undirected connected classes under the remaining arrows. Denote by $U$ the block union of one class, $u=|U|$. Its member components are full ambient angle components. No assumption is made that every angle within $U$ belongs to a member.

We give details about the uses of [clusters.tex](clusters.tex) to ensure that the altered rule for arrows suffices.

* Lemmas cover, jump and fill apply unchanged. They require a tight source with $E_K\ge-1$, an arm angle in the target, and the sparse five-block set $S$, all still available. If $u\ge k$, apply fill at $k$. Its chosen tree cannot have one vertex. For two it includes the entire source. When removing a single leaf from a larger tree, the remaining tree has an edge and includes its whole source. When removing two leaves, the construction reinserts the two corresponding $S$'s before single growth. Thus a full retained $S$ occurs in a size $k$ piece of (4), contradicting retention. Hence $u<k$.
* Traversing the class constructs all of $U$ by jump and ordinary steps, so (4) holds. Suppose $v(U)\le u+2$. Then a singleton class is impossible by tightness, and $U$ contains a retained $S$. For each $2\le l\le u$, fix a fill of size $l$ and designate a member angle in it with one arm as root. Group these designations by $l$ and the bit $l=u$. In each of at most $2k-5$ groups the angles are distinct across clusters. At most $(2k-5)(k-2)M$ clusters have a designation with fewer than $k-1$ uses of its root in its group.
* Any other such class could start a gluing with all of $U$. At current size $s<k$ use its original designation at $l=\min(u,k-s+1)$ to find a fill from the same group sharing the root and bringing a new partner. If at least two blocks are shared, (4) bounds the increment. If only one is shared and the size stays below $k$, the added piece must be a whole positive-slack union by the grouping bit. At the final step one extra point is allowed. Section 2 again gives an admissible witness containing the retained $S$, impossible. The total cost of all positive-slack classes in $J-(2-\sigma)A$ is thus at most
$$
            (2k-5)(k-2)M(6k)^{3/2}/2\le15 k^{7/2}M,                \tag{6}
$$
by the shadow triangle bound in §1 applied separately to each union. Each triangle contributes to just one member.

In each remaining class $v(U)=u+3$ and (4) gives sparsity. Use stars for sums over its $h$ members and $b$ for the number of deleted arrows from them. Every retained arrow is an arrow of the sparse system $U$, since its source and target are fully present. Lemma forest bounds these by $h-1$. There is no need to have the entire targets of deleted arrows in $U$. At a source Lemma leafcost gives $E_K\le-2+2\,\mathrm{outdeg}_{\rm before}(K)$, while at a nonsource $E_K\le-2$. Consequently
$$
 E_*\le -2+2b,\qquad A_*+2E_*=3F_*-3h\le6u.
$$
The second identity follows from [cross trees §1](cross-trees.md), or its upper bound from Lemma birth of flags.tex using $Z\ge1$. Each fan occurs in at most one member, and the star bound in the sparse union gives $F_*\le2u$. Hence
$$
     A_*+3kE_*\le6(k-1)+(3k-2)(-2+2b)\le6kb.
$$
The total cost for these classes is at most $2B$. Combining this with (5), (6) and (3) gives (1), since $3(k-2)/2\le k^{7/2}$.

For fixed $k$ and $N=o(n^3)$ we may discard *all* bad components, all positive-slack unions and all classes with deleted outgoing arrows at the cost of $o(n^3)$ angles. For the small bad components omitted in (5), apply the original tight closure argument in many.tex with $N_k^\triangle$, as the first insertion at any angle gives a triangle. Remaining classes with bounded $u$ have bounded angle count. These clean classes give exactly the hypotheses used in [cross trees §3](cross-trees.md).

## 5. Two colours

Now $M,N$ are totals over both colours. Complete the missing ordered entries of the shadow symmetrically in blue. Let $D'$ be the sum of the mean squares of the two completed normalized shadow degrees, so $D'\ge1/2$. Goodman's mixed wedge identity gives total original monochromatic ordered shadow triangles at least $(3D'/2-1/2-3\eta)n^3$, with repetitions allowed in the completion. For the upper bound there are $6M+2\sum_i J_i$ such ordered triangles before completion, and at most $n^3D'/8-3M/2$ monochromatic angles since the original shadow degrees are twice block degrees. Substitution of (1) gives
$$
 (1/(24k)-3\eta)n^3\le 4400 k N+(32k^{7/2}+3\sigma)M
              \le 4400 kN+6 k^{7/2}n^2.
$$
Here $M\le n^2/6$. Under the conditions of (2) the left side is at least $n^3/(48k)$ and the final error is at most $n^3/(96k)$. This proves (2). For example a complete Steiner triple system has $\eta=1/n$, so $k$ can grow as far as $(n/576)^{2/9}$ in this estimate.

For a complete two-coloured $S(t,t+1,n)$, $t\ge2$, put $q=n-t+2$. Each of its $\binom{n}{t-2}$ indicated links is a Steiner triple system. If $q\ge576 k^{9/2}$ the bound is at least
$$
             \binom n{t-2}\,\frac{q^3}{422400k^2}
$$
unordered monochromatic sets on at most $k+t+1$ points. A loose triangle in a link has empty common intersection there, so the common intersection of all $k$ original blocks determines the link uniquely. No assertion for three colours and arbitrary $k$ follows.

## 6. A smaller order requirement, replacing the positive-slack count

The following refinement supersedes the order requirement in (2). Let $H_j=\sum_{i=1}^j1/i$ be a harmonic number. Then
$$
 J\le (2-\sigma)A+2200kN+6 k^2H_{k-2} M,\qquad
 \boxed{n\ge288 k^3 H_{k-2},\quad\eta\le1/(144k)
       \ \Longrightarrow\ N_{\rm red}+N_{\rm blue}\ge n^3/(422400 k^2).}       \tag{7}
$$
The first inequality refers to one colour, the implication to two colours. The same replacement in the link statement of §5 holds. Here are the details.

First (3) still holds at $M\ge k^4/2$ since $k^3/(M-k)\le3/k$ for $k\ge4$, giving $192kN+6kN$. Below this cutoff $J\le3\sqrt3 k^2M$ suffices. Keep all arrows and classes defined as in §§3–4. A class has slack $z=u+3-v(U)\ge0$. Only (6) is being replaced.

**Classes of slack at least two.** Any given block is in at most $k-2$ distinct member angles of such classes altogether. Otherwise start with the whole union of one of their classes. Use any other such angle with the same root and partner outside the current union. Traverse its class starting at this angle. Append its whole union if it fits. With at least two shared blocks use (4), and with a single shared block use its slack. If it does not fit, stop on first reaching size at least $k$, retaining exactly enough new blocks of the last step. Whole jumps are handled as in §2. For a partially retained final jump of three, the single or the pair of retained triples adds at most two or three points respectively. All three triples of such a jump have been absent from the traversed prefix, but some may already occur in the initial union. For clarity, if a block of the jump is already present in the aggregate, use it for free. Each other block then has at most one new point, since they meet pairwise and each has an old tip. Thus partial retention costs at most one more than the number of selected new blocks, including when counting losses after omissions.

More explicitly, the last piece before a truncated jump is a complete growth prefix sharing at least the root. It can cost one extra point in span and in the loss estimate of §2. In the truncated jump, one omitted block loses at most one new point if another selected one is retained and at most two if it is the only one selected. Omitting both loses at most three. Hence the final fragment costs at most one further extra point in either estimate. The initial piece spans at most its size plus **one** and loses at most the initial omissions plus **one** (use (4) if at least two retained blocks are present). Thus the total span and the total loss bounds still have allowance three. The resulting size-$k$ witness is admissible and contains a retained $S$ of the initial class, impossible. Since $j-2+\sigma\le3$, these classes cost at most $3(k-2)M/2$ in total.

**Classes of slack one.** By (4), every subfamily with $d\ge2$ blocks spans at least $d+2$ points. At a centre of degree $a\ge3$, the star spans $2a+1$ points and all transversals add none. There are at most $a-1$ of them. Hence $F_*\le3u-v(U)=2u-2$. Even without sparsity of the whole union, (1) of cross-trees.md applies member by member. Therefore
$$
 E_*+\sigma A_*=(1-2\sigma)E_*+3\sigma(F_*-h)\le(1+\sigma)(2u-2)\le2u .
$$

Use the two types of size-$l$ groups of §4, now just among classes of slack one. For each chosen fill of size $l$ record **all** its member angles, at both ends. There are at least $l-1$ such angles. The initial pair is one. Each ordinary insertion in an exploration contributes a new member angle. When adjoining a witnessing $S$ in reverse, the two arms are already present and all missing blocks are in its triangle. Adding $b=1,2,3$ missing blocks creates respectively $2,3,3$ new member angles on the triangle. This counts the whole reverse step including any single insertions in it. The fills of Lemma fill only stop at an exploration prefix or after completing these steps.

If at every size the initial class has a recorded angle with a root of frequency at least $k-1$ in that group, the gluing proof in §4 works with those roots. Indeed an angle cannot be recorded by two different classes in the same group, so at a fixed root the partners are distinct. Therefore some size group for that class has all its recorded roots infrequent. In each such group the total number of records at infrequent roots is at most $(k-2)M$. The cost of the classes charged to that group is at most
$$
               \frac{2(k-1)}{2(l-1)}(k-2)M.
$$
Summing the two possible group types over $2\le l\le k-1$ gives at most $2(k-1)(k-2)H_{k-2} M$. With (5) and the higher-slack classes this is sufficient for the first bound of (7). For two colours, the final error in §5 becomes $(12k^2 H_{k-2}+3\sigma)M\le3k^2H_{k-2}n^2$, proving (7).

[DATA] [check_triangle_charges.py](check_triangle_charges.py) tested 3,770 systems with loose triangles, including 3,283 satisfying the Hall deficiency test. It checked 62,359 choices of triangles in dense replacements, 308 source selections with 1,147 target incidences, and 70,528 retained subfamilies from gluing tests, including both partially retained jumps. There were 168 gluing cases, 108 truncated and 54 with a second shared block. The test intentionally includes fragments reaching $k+3$ points exactly. These are local checks only. The proof of the global bound is combinatorial.
