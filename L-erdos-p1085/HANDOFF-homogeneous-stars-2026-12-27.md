# P1085. Local weighted bounds and extensions from actual sides

Continues [the four-weight handoff](HANDOFF-four-weights-2026-12-27.md).
**The full upper bound is open.** No new ProofMesh action here.
The most recent direct upper bounds are in §§1–2 below.
For independent review please prioritize the companion deletion
in §1, the three-row double count and support selection in §2,
and the return to the original denominator in §3.

Use the [original notation](rank-four-quadrangles.md):
$I=nw$, $K_0=w^3/n$, $L=\max(1,\log\log n)$,
$K_0/L^3\to\infty$, $\lambda=w^5/n$. The original family
has total weight $\gg w^6=n^2K_0^2$ and load $O(\lambda)$
per gap copy. The target is $O(n^2L^6)$ after admissible
deletions, or a contradiction to this excess sequence. The
new results below do not require the Chan–Zheng preprint.

## 1. Conditional upper bound on the two connector lists

[Connector codegrees](quadrangle-connector-codegrees.md).
After a lens cutoff $R=A n^{1/3}w^{-2/3}$ and removing
$D_x>\sqrt n$, losses are $O(I/A^{3/2}+o(I))$. For each
oriented gap $ap$ on $C$ consider an arbitrary relation between
the physical $pb$ and $aq$ copies. If one shore has codegrees
at most $r$ the total **original** weight with that relation
at any anchor is $O(A n^2(1+\sqrt r))$. The orientation can
depend on the anchor. There is an analogous estimate using
only pairs with different second endpoints on the chosen shore.
Take $A=L,r=L^{10}$ for the target order. Uses the exact
moment bound $\sum D_x^2\ll I n^{2/3}w^{-5/6}$ below the cutoff.
This covers nonsingular bilinear tests of the two affine
circle centers, and §5 gives a separate $O(s^2 n^2)$
estimate for a pair of algebraic curves of degrees $\le s$
when the anchor and opposite copy cross.

The strongest quantitative pruning is §7. At each individual
surviving event, at each of its four sides, with the other
connector $aq$ fixed, the connector $pb$ has companions
$pb'$ sharing that same $aq$ and also a large common list
of possible $aq'$ copies. Force at least $J$ **different**
$b'$ and more than $r$ common copies for each. Impose the
reflected condition too. Iterated failures cost
$O(J R^2 I n^{2/3} w^{-5/6}+A n^2\sqrt r)$ in total,
using the earlier deletion of two edges for each common
neighbor. Can take $A=L,J=\lfloor n^{1/18}\rfloor,r=L^{10}$
or fixed large $A$ and small constants times
$n^{1/18} K_0^{43/18},K_0^4$ respectively while retaining
$\gg w^6$. The shared copies can concentrate at the same $q$.

## 2. A second upper bound using actual distinct endpoints

[Triple extension](quadrangle-triple-extension.md).
In the current simple endpoint graph of the parts take a root
$a,p,b,q$. Put $h=|N(p)\cap N(q)|$. Test for small $h<T$
or for at least $\theta h$ third rows $c\in N(p)\cap N(q)$
different from $a,b$ with $\le M$ columns shared by $a,b,c$.
A third row with many shared columns gives a complete
bipartite extension. With maximum part size $S=B^2 O(n/w^2)$
and the preceding $R$, take $T=(SM^2/\theta)^{1/3}$.
The deficient original weight on either shore is at most
$$
 O(n R^4 S^{5/3}M^{4/3}\theta^{-2/3})
 =O(n^2 A^4 B^{10/3} K_0^{-2} M^{4/3}\theta^{-2/3}).
$$
Use $A=B=L^{1/4}$, $\theta=L^{-2}$, $M=L^6$ to get
$O(n^2 L^{31/6})$ after $o(I)$ deletions. The proof uses
only the triples with **small** common neighborhoods and
does not require a bound on the maximum codegree.

At fixed large $A,B$ retain weight $\gg w^6$ with
$T\asymp n^{1/9}K_0^{16/9}$ and $M\asymp K_0^3$.
Use the deep survivor graph of §3 below and prune small
multiplicities. At the level of each fixed vertex tuple
choose extensions independent of the four physical copies.
Discard the small fraction of root choices with extra
incidences at the new vertices. Choose new supports greedily.
This gives induced $K_{3,2+j}$ from the original rectangle
in either orientation, separately, $j\asymp K_0$. Every
noncyclic four-cycle can be made rank four simultaneously.
Here induced refers to the marked incidence matrix, with one
support for each edge. Every triple of columns has a crossing
by parity, but this could occur on a cyclic rectangle.

At $K_0\ge n^{8/223+\epsilon}$ the last caveat can be
removed for a diverging $j$ by a sharper medium cutoff
$u'=n^{8/63+\delta/3}K_0^{-34/63}$ and greedy choice of
conflict-free columns. At $K_0\ge n^{1/20+\epsilon}$ take
$j\asymp K_0$ with no caveat. This by itself gives no
contradiction. The companion pruning may be applied last
to the roots without shrinking the extension pools.

## 3. Constant signs and induced extensions

* [Homogeneous stars](quadrangle-homogeneous-stars.md).
  At each usable column of one branch choose two separated
  row groups with a constant comparison sign. Retain one
  sign globally, then color the rows once to make the mixed
  signed sums exact. Strip squares force $\gg w^6$ actual
  four-factor full-rank crossed events in **every** fixed
  dense restriction after cleaning including the matching.
  This removes the $K_0/R$ loss in the previous handoff.
* [Occurrence bound](quadrangle-occurrence-tail.md) and
  [role iteration](quadrangle-role-depth.md) give the first
  versions of a two-role deletion test. In the stronger
  [adaptive proof](quadrangle-adaptive-lists.md), reclip
  weights in each part after selecting the common failure
  round and role. This removes the depth restriction.
  Earlier choices can condition new forbidden lists.
* [Induced extensions](quadrangle-induced-trees.md).
  For $c$ supports, $j$ rounds and a budget of $m$ extensions,
  test both roles on actual original gaps with total weight
  $>t$ at each step. The number of occurrences with neither
  adjacent gap permitting the induced construction is
  $O_B(n+(mj)^{1/3}(nc)^{2/3}+(j^3tn^4c^2)^{1/5})$.
  Each conditional last-support rule costs $O(m W_i^2)$
  per gap with local degree parameter $W_i$. Remove own
  supports with too many marks in the part to handle the
  reverse incidences.
* Most importantly §§4–5 there give $\gg w^6$ **original**
  weight on quadrangles whose **four actual sides** all
  admit a common adaptive construction, with $mj\le c K_0$
  and $t\le c'\lambda/j^3$. Recount both paths using only
  those sides and stricter eligibility, then apply Cauchy
  with the frozen $W_{ab}$. This bypasses the $I/2$ loss
  of the large-carrier matching. Each added rectangle is
  full rank with a prescribed crossing or completing role
  for the attachment side. The entire incidence pattern
  can be induced. The root need not itself be crossed.

## 4. Literature, status and reproducibility

The independent audit identified [Janzer, Janzer, Methuku and
Tardos, Corollaries 1.8, 1.11, 1.12 and Lemmas 2.3, 2.7](https://arxiv.org/pdf/2411.07188).
Their signed square and quantitative pair counting are relevant
precursors. The log-free cutting bound through
[the hereditary transfer](quadrangle-cutting-transfer.md)
and true-circle incidence bound are used in §§1–3. The audit
also supplied the partwise clipping idea, the log-free budget
calculation and the alternative weighted separator reference.
See induced extensions §1 for the latter and homogeneous stars
§1 for the point-line partition references. The earlier abstract
parity-cover route is insufficient: as the audit noted, blow
up both shores of a dense $K_{3,3}$-free graph, and mark just
the rectangles with a repeated base vertex on some shore.
The count on each $K_{3,3}$ is odd because the number of
unequal-base pairs on a shore is 0, 2 or 3 and at least one
shore has a repetition. This has no known realization here
as the geometric crossing relation.

Local Lean 4.36.0 checks in
[stars](review-lean/P1085StarsOrder.lean),
[induced](review-lean/P1085Induced.lean) and
[connector](review-lean/P1085Connector.lean) cover seven finite
lemmas with only propext, Classical.choice and Quot.sound.
No full geometric or asymptotic formalization. Scripts
[stars](check_homogeneous_stars.py),
[adaptive](check_adaptive_lists.py),
[connector](check_connector_codegrees.py) and
[triple](check_triple_extension.py) passed locally, including
131072 grouped graph tests, 198296 ordered rectangles and
20443 charged edge deletions. No Host verification.
The independent audit had checked through the first adaptive
proof and the induced Lean file at writing time.

## 5. Next obstruction

Focus first on small $K_0$. In a three-row extension, the
bad additional columns for a fixed pair of old columns are
on at most six generalized circles through a pair of the
three rows and one old column, once all three old row-pair
tests are noncyclic. A simple size bound on a carrier currently
exceeds the guaranteed $K_0^3$ common columns. Look for an
averaged bound exploiting repeated use of such carriers for
many different third rows. Distinguish a carrier through
$a,b$ from one through $a,c$ or $b,c$ when $c$ varies.
A parallel direction is to use the two-sided companion
condition of §1 on the same roots, keeping the opposite
gap's cyclic order. Even with all cycles noncyclic one still
needs an upper bound on the dispersed crossings. The root
measure does not automatically transfer to whichever
subrectangle the parity argument charges.
