# Clean word relations on fourteen and eighteen entries

[PROOF, provisional, priority independent review] We use the ordered-pair graph from [clean ladders §3](../clean-ladders.md) with a different gluing argument. Let $T$ be a partial Latin table on three $n$-sets $X,Y,Z$, and $K=\mathcal N/n^4$ the ordinary ordered cube statistic including repetitions. The extra assumption here is $K=o(n)$. We make no claim of requiring this assumption for the ladders of length $4k$.

## 1. Statement

For $s=14,18$ and each fixed $\eta>0$, all but at most $\eta n^2$ entries belong individually to
$$
                   \gg_\eta \sqrt{n/(1+K)}                         \tag{1}
$$
copies of a fixed $s$-entry pattern. Each copy is injective on its $3s/2$ names, and the copies at an entry are pairwise vertex-disjoint off that entry. We can prescribe that entry's role as specified below. In the full pattern every vertex occurs twice. Deleting the prescribed slot proves its word using each of the $s-1$ remaining entries once up to conjugation and inversion. The graph linking these remaining slots by the names outside the deleted triple is connected and bipartite.

A dense subtable of $T$, with a separate forbidden list of at most $c_\eta\sqrt{n/(1+K)}$ vertices outside each entry $e$, has $\gg_\eta n^{7}$ ordered copies for $s=14$ and $\gg_\eta n^{8}$ for $s=18$ avoiding the list at the prescribed entry. Here dense means at least $\eta n^2$ entries and $c_\eta$ is sufficiently small. In particular, if (1) fails on a dense set, take that set as the subtable and forbid the vertices outside $e$ in a maximal packing at each $e$. This contradicts the dense statement and proves (1).

## 2. Two types of path

A row of the construction is an ordered pair $(a,d)\in X\times Y$. A column is a word of length one or three over $Z$. An incidence consists of the following actual entries in the subtable:
$$
 \begin{array}{c|l|l}
 \text{word}&\text{entries}&\text{expression for }ad\\ \hline
 z&(a,d,z)&z^{-1}\\
 z_1 z_2 z_3&(a,b,z_1),(c,b,z_2),(c,d,z_3)&z_1^{-1} z_2 z_3^{-1}.
 \end{array}
$$
The second equality telescopes $ab(cb)^{-1}cd=ad$. The auxiliary $b,c$ are private to the incidence. Each incidence with specified row and word is unique by pair uniqueness.

Use rows $P_1,P_2,Q$. The central column has length $s_0=1$ or $3$, meeting $P_1,P_2$. Two other columns have length three, one meeting $P_1,Q$ and the other $P_2,Q$. The prescribed entry is the first slot of $P_1$ in the central column. This six-cycle of incidences uses $s=2s_0+12$ entries. Each row has distinct names on its two parts, each column has its own labels, and all private names are distinct from these and one another on each part. In a physical occurrence these distinctness requirements are what we prove below.

For the free word claim, assign the expression $ad$ to each row and the expression in the last column of the display to each word. The difference between the two expressions at any incidence is a product of conjugates of its cell relators with signs, one each. This follows by successively replacing $ab,(cb)^{-1},cd$ by the indicated letters or inverse letters. Differences telescope around the incidence cycle, giving an identity in the free group. Isolate the prescribed relator. This proof works in any order of noncommuting letters consistent with the cyclic cell words.

Every name occurs twice, and alternate signs within each path, assigning opposite first signs at the two incidences of every row or column, give the bipartition. Deleting the first slot of the central $P_1$ path leaves a connected graph even if its three names are ignored. Indeed the four noncentral paths are joined through their column labels and the two ends of row $Q$. The central $P_2$ path attaches at that row and the remaining segment, if any, of the central $P_1$ path attaches through its last endpoint. In particular the three slots adjacent to the deleted one have the same sign.

## 3. Diffuse completions of actual three-step paths

Build the simple bipartite graph on ordered pairs of distinct $X$ vertices and ordered pairs of distinct $Y$ vertices. An edge $(a,e)(b,f)$ has a common label $z$ if both $(a,b,z),(e,f,z)$ occur in the dense subtable. Its adjacency matrix $A$ has maximum degree at most $n$. Prescribing a label or either coordinate of the next vertex determines at most one neighbor. At either starting side a closed four-walk is a pair of rectangles with the same four labels. Thus
$$
         \operatorname{tr}A^4\le 2n^4K,\qquad
         \operatorname{tr}A^6\le 2n^6K.                            \tag{2}
$$
For $u=(a,e),v=(d,f)$, the count $h_{uv}=(A^3)_{uv}$ is the number of common length-three words at the two rows $(a,d),(e,f)$. Distinct endpoints on the starting side imply distinct corresponding vertices along the two paths by injectivity at each label.

For each endpoint pair count walks specifying one of the first neighbor, the last neighbor, or the middle label. The sum of the **squares** of these counts over pairs and specifications is at most $3n\operatorname{tr}A^4$. For the first neighbor the sum is bounded by
$$
               \sum_{u,w,v} A_{uw} ((A^2)_{wv})^2
                      \le n\operatorname{tr} A^4 .
$$
For the last neighbor reverse the walk. For the middle label $z$ the count matrix is $A A_z A$ with $A_z$ a partial matching. Its squared Frobenius norm is at most $\operatorname{tr}A^4$ by Cauchy applied to $A^2,A_z A^2 A_z$ and contraction. Sum over $z$.

In units of $n^5$ walks one can discard arbitrarily small fixed mass, depending on $\eta$, to impose all of the following on the remaining endpoint pairs:
$$
 \begin{gathered}
    h_{uv}\ge c n,\qquad
    \text{every specified count above is at most }\gamma h_{uv},\\
    \gamma=C\sqrt{(1+K)/n},\qquad
    \text{at least half the walks are internally clean}.
 \end{gathered}                                                     \tag{3}
$$
Indeed low pairs cost at most $cn^5$. Among the others the second failure costs at most $3n\operatorname{tr}A^4/(\gamma^2 cn)$, so take $c$ small then $C$ large. Internally clean requires distinct names in each part within these two paths, except the three prescribed common labels. Nonclean walks cost $O(n^4)$ by starting with two distinct inputs and exposing the three labels in order. Any new collision with an earlier vertex on the same part or with an earlier label costs only a bounded number of choices by partial injectivity. This also pays for removing the pairs with fewer than half clean walks.

On a retained pair one may avoid any set of $r$ names away from the endpoints at cost $O(r\gamma h_{uv})$ walks. An internal vertex fixes one coordinate of the first or last neighbor. The two end labels are controlled by those same neighbors, and the middle label has its separate test. Thus for $r\le c'/\gamma$ and sufficiently small $c'$ one retains $\gg h_{uv}$ clean walks. Throughout, the endpoints of the two paths stay fixed.

## 4. A single central label

The $XY$ shadow of the dense subtable has $\gg_\eta n^4$ walks of length three from $a$ to $d$ with $(a,d)$ occupied, by the four-cycle inequality including repeats. Pair these paths by their length-three words, obtaining $\gg_\eta n^5$ ordered pairs by Cauchy over at most $n^3$ words. Equal starts cost at most $n^4$ by uniqueness. These are pair-graph walks counted with weight $h_{uv}$, where both endpoint rows are occupied. Retain the pairs of (3) and drop the second occupancy requirement if desired. The retained total weight is still $\gg_\eta n^5$.

Group these weights by the central label $z$ on $(a,d)$ and by the row $Q=(e,f)$. There are at most $n^3$ keys. Keep only keys of total weight at least $c'' n^2$, still carrying $\gg_\eta n^5$. We need two different choices $P_1,P_2$ of the first row at this same key. It is important that one endpoint pair cannot carry nearly the whole key mass. Cap the individual weights at $C' n(1+K)$ by discarding larger ones **before** the key cutoff. By (2) this loses at most $2n^5/C'$, sufficient for large fixed $C'$. Thus even $O(1/\gamma)$ excluded first rows cost $o(n^2)$ at any key. Here we used $K=o(n)$.

The list $D_e$ at the prescribed central entry $e=(a,d,z)$ can be imposed as follows. Discard first choices where $Q$ uses a vertex from $D_e$. At list size $r\le c'/\gamma$ there are $O(r n^3)$ such endpoint pairs, costing $O(\sqrt{r K/n}\,n^5)=o(n^5)$ by (2). After choosing $P_1$ the same list excludes at most $r$ choices of $P_2$ by the matching at $z$. Also exclude $P_1$ itself. The pairs already have coordinates distinct from $Q$. The available products of weights therefore sum to $\gg_\eta n^7$.

For each product, choose the completion at $P_1,Q$ to avoid $D_e$, $z$ and the names of $P_2$. Next choose the completion at $P_2,Q$ avoiding $D_e$ and all earlier names except the required endpoints. The bounds (3) preserve a fixed fraction of each product. The output is precisely the clean fourteen-slot pattern with its rows and columns designated.

## 5. Three central labels

There are $\gg_\eta n^5$ ordered three-step pair walks by Cauchy over the words of all three-step paths in the shadow, discarding equal starts as in §4. Impose (3), internal cleanness, and the list at the first entry $e$ of the first track. Here the walk itself gives a candidate shared central column, the first track being $P_1$ and the second $Q$. Outside the prescribed entry, a collision with $D_e$ on the first track costs $O(r n^4)$ walks by exposing the last two labels. On the second track, fixing the first track fixes its three labels and leaves at most $n$ starts. Any prescribed vertex on this track fixes its start by partial injectivity, again costing $O(r n^4)$ walks. The two tracks share precisely the labels.

Group by first track, of which there are at most $n^4$. Retain groups of size $\gg_\eta n$ carrying $\gg_\eta n^5$ walks in sum. At such a group choose **two** second tracks $P_2,Q$ avoiding each other's $X,Y$ names. They share the central labels with $P_1$, and the exclusions cost only $O(1)$ starts per first choice. This yields $\gg_\eta n^6$ ordered choices. Use (3) to complete $P_1,Q$ and then $P_2,Q$ by two further length-three words. For the second completion we need (3) on the endpoints of $P_2,Q$. The grouping so far imposed it on $P_1,Q$ and $P_1,P_2$ only. To ensure the third test, **discard all triples with a bad ordered pair of tracks**. For any one of the three positions of this bad pair, at most the small discarded mass in (3) times $n$ triples are lost, since the word fixes the third track given its start. The positive lower bound before this discard may be taken independent of the small error budget in (3), using half the original walk mass at the preceding cutoffs. Choose the budget accordingly.

Each completion avoids all previously used names outside its endpoints and the fixed list. They contribute $\gg_\eta n^2$ choices. Finally drop the central track at $Q$, keeping its endpoints only. Its private vertices are uniquely recoverable from the central word and the row $Q$, so the projection loses no multiplicity. This gives the claimed $\gg_\eta n^8$ ordered eighteen-slot patterns. Equivalently, one can retain $P_1$ as the common row of the two completions and drop its central track, but that choice would not preserve the prescribed first slot.

## 6. A ten-entry binary relation

[PROOF conditional on graph triangle removal] For the binary cost alone we can also use $s=10$. Glue two copies of [tip turns (1)](tip-turns.md) on the same target $(i,l,c)$. Each half has entries
$$
     (i,j,t),(r,b,t),(r,j,v),(x,b,c),(x,l,v).
$$
All six private variables $r,j,t,x,b,v$ of one copy are to avoid all names on their own axes of the other copy, apart from the three intended identifications which involve no private variables. We prescribe the first entry $(i,j,t)$ of the first copy. The graph linking slots remains connected after this slot is omitted. Each surviving private or shared name outside the omitted entry occurs twice. They force all nine coefficients equal over the binary field, proving the omitted triple at exact binary cost nine on the pattern. The second triangle forces zero over the integers. This gives no word substitution.

Work in any subtable of density at least $\eta$. At each grid position $(b,v)$ the number of applicable final turns $x$ is at least $\sum_i m(i,b,v)$ by uniqueness of the owner after turning at the first pivot $r$. Thus
$$
       \sum W\ge\sum_{b,v}\left(\sum_i m(i,b,v)\right)^2
                  \gg_\eta n^4
$$
by the dense triangle count of [tip replacements §2](../tip-replacements.md). The formulas of [tip turns (3)–(4)](tip-turns.md) apply at arbitrary density. Put $D=n^{-3}\sum m^2\le\sqrt{nK}$ by [prism pages (2)](prism-pages.md) and Cauchy. Restrict each half to injective choices. At fixed first triangle each collision with the new $x,l,c$ costs only boundedly many $x$. To avoid a list of $r_0$ vertices outside the first slot in the first half, fix this slot then vary $r$, which makes $b,v$ individually injective. Next vary $x$. This costs $O(r_0 n^3)$ choices in total.

For any private role let $W_a(q)$ be the number of choices at $q$ with value $a$ there. We claim
$$
          \sum_{q,a} W_a(q)^2\ \le\ n^{9/2}\sqrt K .              \tag{4}
$$
For $x$ use $n\sum m^2$, since each turn is a partial permutation. At fixed target either $b$ or $v$ determines $x$ and conversely. For any one of $r,j,t$ split the rows of the genuine tip matrix $M$ according to this value, giving $M'$ indexed by $(i,a)$ against $(b,v)$. Its entries are zero or one since each internal meeting point fixes the triangle at fixed $b,v$. Each column sum is at most $n$, and so is each row sum. For $r$ one can specify the matching entry at $i$, and for either $j,t$ that entry is already fixed so it suffices to specify $r$. For $V$ the symmetric grid reflection matrix of tip turns §2,
$$
  \sum_{q,a} W_a(q)^2=\|M' V\|_F^2
       \le \|(M')^\top M'\|_F\|V^2\|_F
       \le n\cdot n^{3/2}\cdot n^2\sqrt K.
$$
This proves (4), also as an upper bound after restrictions.

At targets with at least $c n$ available first halves, let $H_q$ count the injective second halves before any list restrictions. We have $H_q\ge cn$. Discard targets with some private value contributing more than $\gamma H_q$, where
$$
                 \gamma=C((1+K)/n)^{1/4}.
$$
By (4) the discarded first-half mass is at most $6n^{9/2}\sqrt K/(cn\gamma^2)$, an arbitrarily small fraction of $n^4$ for large $C$. Choose $c$ small first so that low targets cost little. For every remaining first half the second can avoid the list and the six private names, retaining at least half the choices when $r_0\le c'/\gamma$ for small $c'$. This gives $\gg_\eta n^5$ ordered clean ten-slot patterns. The maximal packing argument of §1 gives reserves of size
$$
                       \gg_\eta (n/(1+K))^{1/4}                   \tag{5}
$$
off almost every entry with the same exceptional budget convention. No half-density or small-shift input enters this ten-slot statement.

## 7. Prescribing many exact lengths in one small deletion

[PROOF conditional on the cited supply theorems] Assume $K=o(n)$ and
$$
            \liminf [d^2(1-d)^2-d(1-2d)]>0,\qquad d=|T|/n^2.
                                                                    \tag{6}
$$
Fix $\epsilon>0$. Choose **any finite list** of the following demands, allowing repetitions. The triple of costs is ordered as binary, integral and unpinned word.
$$
 \begin{array}{c|c}
 \text{odd }L & \text{costs}\\ \hline
 L\ge21 &(L,\infty,\infty)\\
 L\ge27 &(L,L,L).
 \end{array}                                                       \tag{7}
$$
There is **one** deletion of at most $\epsilon n^2$ entries satisfying all demands on separate families. Each has $\gg n^3/K$ distinct originally missing targets with all three owners present. Each family contains $\gg n$ vertex-disjoint six-point owner triangles, and the linear subfamilies may be taken disjoint across the list. Every target has $\gg n^2$ injective ordered shortest binary certificates in the first case and $\gg n^3$ injective ordered shortest word certificates in the second. Constants may depend on the list, $\epsilon$ and the margin in (6). The lengths are prescribed independently of the table and the minimum is measured after deletion. We do not assert optimal starting lengths.

**Allowed increments.** Replacing a proof slot by the puncture of a relation on $s$ entries adds $s-2$. In both cases use $s=4k$, $k\ge3$, from [clean ladders §§1–4](../clean-ladders.md), and $s=14,18$ above. The former are two cycles of length $2k$ joined by the matching of corresponding positions. After any puncture the remaining internal graph is connected bipartite, and §4 of the cited note proves the word substitution. In the first row one may additionally use $s=10$. Thus the elementary increments include $10,12,14,16,18$ and all $10+4j$ for $j\ge0$. Every even increment at least ten uses at most two of these. Indeed for multiples of four at least twenty take $10+(10+4j)$. In the first row one may also add eight.

**Supply before naming.** Remove temporarily every entry without the individual diverging reserves for these finitely many punctures, with the total exceptional budget a sufficiently small fixed multiple of $n^2$ that the remaining table still satisfies (6). This temporary restriction only selects the initial occurrences. The substitutions use the original table. All the reserves can be taken to diverge uniformly by (1), (5) and [clean ladders §1](../clean-ladders.md).

Use [prism pages §§1–4](prism-pages.md) for the binary row, in its injective, trimmed, pre-deletion form. Its length $l$ is seven or thirteen. For the other row use the last case of [letter exact §§2–5](../letter-exact.md) before the random labelling, with $l$ nine or seventeen. In both cases the retained occurrence measure has constant mass bounded below, target atoms $O(K/n^3)$, six-point individual vertex masses $O(1/n)$ and individual occurrence weights $O(n^{-(l+3)/2})$. The statistics of the smaller table are bounded by the original $K$ by nonnegativity and the prism estimate. Even targets in the original table but outside the temporarily restricted table cost $O(K/n)=o(1)$ and may be discarded. For prism pages the stated single-occurrence weights are $O(n^{-5})$ and $O(n^{-8})$.

All pattern names, including owner tips, have mass $O(1/n)$ per physical vertex in their specified role. For the six points use the pair projections in the cited proofs. For each interior name note that a branch has at most $n^4$ assignments in the prism case and $n^5$ in the split-cube case. A fixed name saves one factor of $n$. Indeed choose one page by three free meeting points or four free rectangle inputs, and the other by one starting point. For a first-page output, fixing the output imposes a matching on the corresponding two free inputs. Exchange pages for a name on the second. The center contributes at most one more free choice on a single branch, and is determined by the two starting endpoints on two branches. For a two-branch base output $z$, use its target marginal. These bounds with the occurrence weights prove the assertion for every role.

Choose the required increments for $L-l$ as above. Substitute at distinct branch slots away from all three owners, using at most two slots. In particular a center that is also an owner is left alone. There are enough slots in every initial pattern. Each desired clean relation is attached along the three names of its removed slot, with disjoint new names. At each old occurrence the replacement can avoid every old name outside the slot and the previously used fresh names. A bounded list excludes at most a bounded number of the available reserve copies, by disjointness off the slot.

**Costs on names.** Each new internal name occurs twice, so every binary solution on a punctured piece has constant coefficients there. It projects to that coefficient on the replaced slot. Conversely that coefficient lifts using all the slots of the piece if it is one. On the initial prism pattern the coefficient of every proof slot is forced to be one and extra owners have coefficient zero, as in prism pages §4. The same binary assertion on the two word patterns follows by the connected split-cube comparisons and the private tips in [letter exact §2](../letter-exact.md), reducing the coefficient equations there modulo two. Hence the binary minimum on each enlarged pattern is exactly $L$.

Over the integers every bipartite piece projects by alternating coefficients to a common coefficient on its three incident stubs, because the neighbors of the puncture lie on the same side. The ten-slot puncture forces zero and likewise projects, with coefficient zero. Thus in the first case an integral proof would give one on the impossible original pattern. In the second case the original word and every substitution use each required relator only once, giving the word upper bound $L$. Binary lower bounds apply also to the integral and word costs by reduction and abelianization. This proves both rows of (7) on names.

**One table.** Give the finitely many demands disjoint name alphabets, with a common blank. For each old occurrence choose each of its replacements uniformly from eligible members of a preselected reserve, in order, and transfer its weight by this probability law. Old names still have the same marginals. Each new name has mass $o(1)$ at any specified physical vertex, because conditional on the old occurrence and previous choices at most one reserve member uses that vertex outside the slot. Thus independently drawing one expanded occurrence per demand has vanishing collision probability after normalizing the constant masses.

Label physical vertices independently by the pattern names of their own axis with a small fixed probability per name and otherwise by the blank. Keep every all-blank entry and all entries mapping to one of the enlarged patterns, with their designated owner edges. The expectation of the **product** of correctly named masses is bounded below. Indeed the pairwise disjoint choices just proved have bounded-below product mass and each realizes its prescribed names with the same fixed positive probability. Since each mass is bounded, all demands simultaneously retain positive constant mass with probability bounded below. With probability tending to one the nonblank vertices number at most $\epsilon n$, ensuring the deletion budget. Projection to any one pattern sends all other patterns and blanks to zero in the additive settings and to the identity for words. Thus the costs on names give matching lower bounds even in the presence of the other retained families.

An expanded ordered certificate recovers the original assignment by contracting the designated punctures. All old proof vertices survive on its stubs, and any owner outside the proof is uniquely determined by the target. Thus its weight is at most a constant times the old individual bound. Discarding targets with fewer than a small constant times $n^{(l-3)/2}$ certificates costs little by summing over at most $n^3$ targets. The target atom and vertex mass bounds remain valid. They give the stated target counts and the joint disjoint selections, by taking a sufficiently small linear number from each family greedily.

These conclusions concern different missing triples in the same subtable. They do not prove that the two types coexist at one prescribed target, and they yield no four-set from the three owners.

## 8. Checks

[DATA] [Integer checker](check_ladder_lengths.py) used 544 tables with 112,308 three-step pair walks and 3,264 private-role second-moment checks. It tested the endpoint pairing with and without both occupancies, all three interference bounds, 574 punctured graphs and 98 expanded templates through length 71. On the templates it verified linearity, the binary target sum and full column rank modulo two, and the rank after adjoining the target modulo 1009. A nonzero minor supplies a rational lower rank bound. These computations do not certify the universal counts, the random naming argument or the free word upper bounds.

## 9. Stronger reserves by summing the forbidden loads

[PROOF, provisional] The summed exclusion argument of [grid lists §3](../grid-lists.md) improves (1) and (5). In the same hypotheses, the respective lower bounds on the number of copies disjoint off each typical entry become
$$
 \boxed{\qquad
       c_\eta\, n/(1+K) \quad (14,18),\qquad
       c_\eta\,\sqrt{n/(1+K)} \quad (10\text{ binary}).
          \qquad}                                                  \tag{8}
$$
The corresponding private list sizes in the dense counting statements increase to these scales with small enough constants. The output exponents $7,8,5$ in those counting statements are unchanged.

For §3 put $D_{uv}$ equal to the sum of squares of all three kinds of specified counts at $(u,v)$. We have $\sum D_{uv}\le6Kn^5$. Instead of the individual cap in (3), retain pairs with $D_{uv}\le C(1+K)h_{uv}$, discarding at most $6n^5/C$ walks. Keep the two other tests of (3). Each forbidden vertex rules out at most a bounded number of specifications, for these **fixed endpoints**. For either internal vertex position its prescribed coordinate fixes the neighbor. The two end labels also fix the respective neighbors, and the middle label is its own specification. Thus $r$ exclusions cost at most
$$
           O\big(\sqrt{rD_{uv}}\big)
               \ll_C h_{uv}\sqrt{r(1+K)/(cn)}.
$$
This suffices at the first scale of (8).

For §4 keep the cap $C'n(1+K)$ before the key cutoff. The $O(r+1)$ excluded first rows at the final choice now cost $O((r+1)C'n(1+K))$, which can be made less than half of $c'' n^2$. The loss for a forbidden $Q$ is $O(\sqrt{rK/n}\,n^5)$ as before. Both are sufficiently small for $r\le c_\eta n/(1+K)$ after fixing the earlier constants. For §5 the loss $O(r n^4)$ is sufficiently small on the same range. One may choose the group cutoff from the lower bound on the untrimmed walk count first, then the small loss budget for each bad ordered pair of tracks, and finally the list coefficient. The argument for the third pair of tracks is unchanged.

For §6 sum (4) over the six roles. Retain the targets whose total squared load is at most $C\sqrt{n(1+K)} H_q$. The cost in first halves is at most $6n^4/C$. As $H_q\ge cn$, the second-half fraction lost to $r+6$ forbidden vertices is at most
$$
          O_{C,c}\big(\sqrt{(r+6)\sqrt{(1+K)/n}}\big)
$$
by the same Cauchy bound. This proves the second scale. In both applications choose the packing coefficient smaller by the number of vertices in one copy to pay for the maximal-packing list. No assertion about independence of the lists and the marked subtable is used.
