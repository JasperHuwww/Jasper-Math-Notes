# Ordinary octahedra obstruct a binary flip on the crosses

**Update, 2026-12-30.** [Triangle switches](triangle-switches.md) now gives the ordinary-octahedron conclusion by graph removal alone and the metric conclusion under row separation at any error below $1/8$. The original net proof is kept here for comparison.

[PROOF, provisional hand proof for independent review] The exact group proof is in [seven switches](seven-switches.md). Here the two labels of a face pair may only be predicted by a metric chart. We use the elementary covering step of [rounded directions §1](rounded-directions.md) and give the needed details below. No approximate-group structure or density Hales–Jewett input is needed for this proof.

## 1. Statement

Let $E$ be a partial Latin table with parts of size at most $n$. Fix a matching orientation and colour the **whole** row-column board by any two colours $F$, including positions unoccupied in $E$. Count ordered pairs of distinct edges of $E$ with the same label, such that the two crossed positions have equal $F$-colour. Write $L(E,F)$ for this count.

Suppose that $E$ has a subtable $A$ of size at least $\delta n^2$ with row, column and label coordinates in a group with bi-invariant distance, separately one-separated, satisfying
$$
           d(X_i Z_j^{-1},Y_k)\le e=10^{-15}
                         \quad ((i,j,k)\in A).                    \tag{1}
$$
Then $L(E,F)\ge c_\delta n^3$ for all sufficiently large $n$. The witnesses may have both matched edges in $A$. Coordinates for any chosen orientation satisfying (1) are obtained by inversion and rearrangement if necessary. There is no condition on the colours of the matched edges themselves.

Consequently, writing $\mathcal N_E$ for the ordinary count of ordered pairs of rectangles with all four labels equal in corresponding slots,
$$
        L(E,F)=o(n^3)\quad\Longrightarrow\quad
                             \mathcal N_E=o(n^5).                  \tag{2}
$$
Indeed use [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9) at the fixed integer $b=10^{15}$ on a contrary subsequence. It gives (1) with some fixed positive $\delta$. See [neighbour octahedra §2](neighbour-octahedra.md) for the orientation of the ordinary count. Repetitions cost $O(n^4)$ and do not affect the threshold. Only this deduction needs the inverse theorem.

## 2. Bounded covers

We retain a positive-density subtable and write its vertices as their coordinates. We arrange, for a one-separated set $D$ of $\Omega_\delta(n)$ points and $B=D\cup D^{-1}\cup\{1\}$, that
$$
  X\subseteq D,\quad Z\subseteq(B^2)_{2e},\quad
  Y\subseteq(B^3)_{3e},\qquad
  B^j\text{ is covered by }O_\delta(n)\text{ balls of radius }48je
                                      \quad(1\le j\le 9).         \tag{3}
$$
Subscripts denote metric neighbourhoods. Here and below keep only coordinates incident to retained entries when writing inclusions.

For completeness discard rows of degree below $\delta n/2$. In the row-column incidence call a row pair poor if they share fewer than $\xi n$ columns, $\xi=\delta^3/1024$. The sum of poor ordered pair counts over column neighbourhoods is at most $\xi n^3$. Neighbourhoods of size at least $\delta n/4$ have total size at least $\delta n^2/4$, so some such neighbourhood of size $l$ has at most $l^2/8$ poor pairs. Keep the rows there with at most $l/4$ poor partners, a set $U$ of size at least $l/2$. Between any two rows of $U$ there are $\Omega_\delta(n^3)$ length-four walks, since at least $l/2$ middle rows in the original neighbourhood have at least $\xi n$ common columns separately with the endpoints. Their label quadruples are distinct for fixed endpoints by Latin uniqueness. The alternating product approximates the outer row difference $xy^{-1}$ to $4e$. A maximal list of these differences at pairwise distances $>8e$ uses disjoint quadruple sets and has size $O_\delta(n)$.

Group all pairs by covering centre. Cauchy yields $\Omega_\delta(n^3)$ coincidences
$$
        d(ab^{-1},a'b'^{-1})=d((a')^{-1}a,(b')^{-1}b)\le16e .
$$
Each fixed $a',a$ contributes at most $n$ by separation. Thus for some $a_*$ there are $\Omega_\delta(n)$ partners $a$ whose $a_*^{-1}a$ have $\Omega_\delta(n)$ representations $x^{-1}y$ with $x,y\in U$ to error $16e$. These partners give $D$ by left translating the rows by $a_*^{-1}$ and doing the same to the labels. Every member of $B$ has the stated representations using $U$ in its old coordinates. For a fixed product of $j$ such members choose the representations independently. Record $x_1,y_j$ and the $8e$-centres of $y_i x_{i+1}^{-1}$ for $1\le i<j$. Given the factors the record reconstructs the representations successively by one-separation. It locates the product to error $(16j+8(j-1))e$. With $\Omega_\delta(n^j)$ records per product and $O_\delta(n^{j+1})$ in total, maximal separation gives (3)'s covers.

On the retained rows keep columns of degree at least $\delta |D|/4$, leaving $\Omega_\delta(n^2)$ edges. Select a maximal list of these columns with pairwise disjoint sets of incident labels. It has bounded size. Each column shares a label with some listed column of coordinate $z_0$ and hence $Z_j^{-1}$ is within $2e$ of $B^2 z_0^{-1}$ by (1). Choose one list member accounting for a positive density, multiply inverse column coordinates and label coordinates on the right by $z_0$, and keep this subtable. This finishes (3).

Set $\rho=10^{-7}$. For $j=4,8$ choose a maximal $>\rho$ separated net in $B^j$, denoted by $D_j$. It has $O_\delta(n)$ points by (3), and at most $O_\delta(1)$ in **any** ball of radius $1/4$. For the local assertion multiply the points in the ball on the right by every element of $D$. With a common right factor distances are preserved, and with distinct factors the resulting distance is at least $1-1/2$. Use (3) for $j+1$ and $|D|=\Omega_\delta(n)$. This local bound is used at a tolerance larger than the net spacing.

## 3. Actual face tests

Use $P\in D$, $R\in D_4$, and a fixed environment $h\in D_8$. Let $u$ be an actual row and $v$ an actual column, using their normalized coordinates. Predict two labels by $PR,PhR$. Read the unique labels of the retained subtable within $10\rho$ of these predictions, failing if either is missing. Write $t_{PR},s_{PR}$ for the actual labels so read. Impose two tests as in [seven switches (3)](seven-switches.md), now with all four positions required in the retained subtable with their stated labels:
$$
 \begin{array}{lll}
 (P,R,u): & (u,c_{PR})\text{ has }t_{PR},&
                       (a_{PR},c_{PR})\text{ has }s_{PR},\\
 (P,R,v): & (b_{PR},w_{PR})\text{ has }t_{PR},&
                       (b_{PR},v)\text{ has }s_{PR}.
 \end{array}                                                       \tag{4}
$$
The required vertices are unique on successful faces by Latin uniqueness. The letter tests need only $P,R$ and the fixed environment. We have
$$
 \begin{array}{ll}
 d(c_{PR},R^{-1}P^{-1}u)\le11\rho,&
 d(a_{PR},PhP^{-1}u)\le22\rho,\\
 d(b_{PR},PhR v)\le11\rho,&
 d(w_{PR},R^{-1}hR v)\le22\rho .
 \end{array}                                                       \tag{5}
$$
Thus on all passing corners sharing $P$, the actual row $a_{PR}$ is **identical**, by one-separation. Similarly the column $w_{PR}$ depends only on $R$. Write them as $a_P,w_R$ on those corners. We do not postulate existence of either vertex off the faces.

## 4. Counting coupled roots and extending them

As in seven switches §3, triangle removal gives $\Omega_\delta(n^3)$ corners from the retained table:
$$
                 (u,v;t),\quad (x,v;s),\quad (x,w;t).
$$
For each choose any $p\in D$. Round $p^{-1}t$ to a point $r$ of $D_4$, and $p^{-1}s t^{-1}p$ to a point $h$ of $D_8$. Here $s,t$ also denote the label coordinates. By (3) the errors are at most $\rho+3e$ and $\rho+6e$, respectively. Make a deterministic choice in case of ties. Thus $pr$ and $phr$ predict $t,s$ to within $10\rho$. Both faces pass at $p,r,u,v$ with $c_{pr}=v$, $a_p=b_{pr}=x$, and $w_r=w$. In particular
$$
                                d(u,prv)\le11\rho.                \tag{6}
$$
All $\Omega_\delta(n^4)$ records $(h,p,r,u,v)$ are distinct, since the predicted labels and the original corner are recovered.

At fixed $h$ any three of $p,r,u,v$ determine the fourth up to $O_\delta(1)$ possibilities by (6) and bi-invariance. When the unknown is $r$, use the local net bound in §2. For each of the other unknowns use separation. Thus each environment has at most $O_\delta(n^3)$ roots and there are $\Omega_\delta(n)$ environments with $\Omega_\delta(n^3)$ roots each. For these environments use the uniform root probability, whose three-coordinate marginals are bounded by a constant depending only on $\delta$ times the individual products of uniform laws. The four domains have linear sizes, either by construction or by the face load bounds.

Apply [rooted duplication](seven-switches.md) §2 to $p,r$ with fresh $p',r'$. The two tests in (4) omit $v,u$ respectively. All four mixed corners now pass on
$$
                  \Omega_\delta(n^6)\ \text{distinct records }\
                          (h,p,p',r,r',u,v) .                    \tag{7}
$$
Indeed each original root survives as one choice with probability weight $O_\delta(n^{-3})$ at fixed environment, and each extra pair costs $O_\delta(n^{-2})$. We still have the exact three-cell root as well as (6).

## 5. The comparison and its load

Use the seven-step table in [seven switches §4](seven-switches.md) with the **actual** vertices and labels. It is an exact sequence of crossing moves, by (4), the shared vertices in (5) and the two root identities $c_{pr}=v$, $a_p=b_{pr}$. In particular no approximate equality of two physical positions is used as a flip. Some step has equal crossed colours.

Fix a step, its actual matching label and its two ordered matched columns $c,w$. We claim that they have load $O_\delta(n^3)$ in (7). To see this, write $P,R$ for the indices of its corner. The first column $c$ is $c_{PR}$, the second is $w_R$ for a $t$ step and $v$ for an $s$ step. By (5)–(6),
$$
       wc^{-1}\ \text{is within } 44\rho\text{ of }\
       \begin{cases}
          R^{-1} h R\, r^{-1}p^{-1} P R & (t),\\
          r^{-1}p^{-1} P R & (s).
       \end{cases}                                                \tag{8}
$$
For steps one through seven respectively, the following variables occur exactly once after free reduction in (8) and are absent from the label prediction:
$$
                            h,\ p,\ p,\ r,\ h,\ r,\ r .
$$
Choose this private variable and one variable appearing once in the label prediction, for example $P$. Fix the other three of $h,p,p',r,r'$, at cost $O_\delta(n^3)$. The label locates $P$ to within $10\rho$, hence determines it uniquely. Then (8) locates the private variable to within $44\rho$, with $O_\delta(1)$ possibilities by the local bounds. The known $c$ recovers $u$ by (5), and then (6) recovers $v$, again up to bounded multiplicity. This proves the claimed load. In particular equal columns cost $O_\delta(n^5)$ records across all seven steps, since there are at most $n^2$ choices of a label and one column.

By (7) there must be $\Omega_\delta(n^3)$ nontrivial matched pairs with equal crossed colours. This proves §1. The proof never completes a partial multiplication law and never asks for a table entry at the two crosses.

## 6. Consequences at subcubic count

Use a partial Latin table $T$ of order $n$ and a mark $E\subset T$. All the following tests can use one prescribed matching orientation.

1. If $|E|\ge(1/2-o(1))n^2$ and $E$ has only $o(n^3)$ nontrivial matched rectangles wholly marked, then $\mathcal N_E=o(n^5)$. Indeed $F=1_E$ on the position board gives $L(E,F)=o(n^3)$ by [seven switches §5](seven-switches.md) using only [half cap §1](half-cap.md). This rules out even a fixed positive-density metric subtable of the mark with the absolute accuracy in (1).
2. If $T$ has $o(n^2)$ ordinary holes and a two-colouring with only $o(n^3)$ monochromatic nontrivial matched rectangles, then $\mathcal N_T=o(n^5)$. Each colour is a mark of density tending to half by the half cap. Apply part 1 and the folding observation below. Alternatively take a larger colour in a metric subtable and use §1 with the indicator of its ambient colour class, whose equal-cross count is negligible.
3. The same conclusion holds when $T$ has $o(n^2)$ holes and a signing with $o(n^3)$ positive products, since monochromatic tests are positive. In particular $I=o(n^3)$ by [intercalate trace (3)](intercalate-trace.md). This supersedes the qualitative intercalate bounds of [helper components](helper-components.md) and [noisy helpers](noisy-helpers.md) given the inverse theorem. No hypothesis on row correlations or on other sign arrays is needed. It also improves the quadratic error threshold in intercalate trace for this near-full two-colour situation.
4. For fixed $\delta>0$ there is a uniform strict half gap in any family with $\mathcal N_E\ge\delta n^5$ **in the mark**, by a contrary sequence in part 1. This applies in particular to all mark densities tending to half inside group tables, since the mark itself then has (1) without using the inverse theorem. For arbitrary hosts, an octahedron count entirely outside $E$ does not give the hypothesis.

Here is the folding observation. If $Q$ counts ambient ordinary octahedra in $T$ with one specified slot restricted to $E$, then
$$
                     Q^8\le\mathcal N_E\,\mathcal N_T^7 .          \tag{9}
$$
Index the eight slots by three bits giving rectangle copy, row index, column index. A variable is attached to each cube edge, since a row is shared along the column bit, a column along the row bit and a label along the copy bit. For a cut along any bit, fix all crossing variables and sum the two halves independently. Cauchy in the crossing variables bounds the square of the count by the product of the counts obtained by duplicating each half by reflection. Apply this first to the one-slot test and then to the two-slot and four-slot tests along the unused bits. At each step the other factor is the unrestricted count. This proves (9) with repetitions allowed and also shows that the ordinary count is unchanged by permuting the axes.

It follows in part 1 that only $o(n^5)$ ambient octahedra can touch the mark even once. Likewise only $o(n^3)$ ambient intercalates can touch it, by [mixed four-table tests §1](mixed-four-tables.md) with one constrained role. The same reasoning applies to any three auxiliary Latin tables in the other roles of that test. These are restrictions on a hypothetical nearly half-dense mark. No lower bound on its ordinary octahedron density has been assumed or proved in general.

## 7. Numerical checks and replacement proof

The [metric checker](code/check_codex_metric_switches.py) uses a partial table in $S_3\times C_3\times\mathbb R$ with exact integer distance units of $10^{-17}$. It permits several points of each net within one local ball. It checked the face readings and the root projections on 822 records, the synchronizations, all seven displacements and the closed walks on 37,206 passing records, with 3,726 having all steps nontrivial. There were 116,520 individual displacement errors strictly above the net spacing, so replacing the local packing bound by uniqueness merely at the net spacing would not be justified by this calculation.

For a **shorter and stronger proof** see [triangle switches §§1–7](triangle-switches.md). It starts with ordinary octahedra and uses triangle removal alone. Its §6 gives the metric claim at every $e<1/8$ using row separation only. In particular neither the covers in §2 nor the external inverse theorem in §1 is required for the conclusions of this note.
