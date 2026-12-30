# Two directions of the length-four test at arbitrary density

[PROOF, provisional hand proof, 2026-12-29] The method is a four-face count as in [local diagonals §4](local-diagonals.md). It uses the two opposite outputs of **the same** pair of matching moves. It needs no group inverse theorem or half-density hypotheses.

**Main result.** [Section 8](#8-all-three-diagonal-directions-from-the-same-records) gives (16) for one prescribed letter and endpoint orientation versus the minimum of the three box counts. The direct proof uses §2, the first paragraph of §3, and §§6–8. The list strengthening uses §§2, 8–10 with the record supply in §3. The two-direction version in §§1–5 gives a separate check.

## 1. Statement

Let $E\subset X\times Y\times Z$ be partial Latin, of order $n$ and density at least $\delta>0$. Use $X$ as letters and write $P_x:Y\to Z$ for the partial matching. At an ordered pair $i=(x,b)$ put
$$
          M_i=P_b P_x^{-1}:Z\to Z,\qquad
          L_i=P_b^{-1}P_x:Y\to Y.
$$
Define $D_Y$ to be $n^{-5}$ times the number of ordered $i,j,r,c$ with
$$
                  M_i(r)=M_j(r),\qquad L_i(c)\ne L_j(c),          \tag{1}
$$
where all four evaluations must exist. Define $D_Z$ by reversing the two comparisons. These are precisely the two [even words (4)](even-relations.md) deficits at length four. Two moves with letters $x,b$ on $(r,c)$ give $(M_i(r),L_i(c))$. Pairing two such paths from the same start gives (1). In particular $D_Z$ can also be counted using $M_i^{-1},L_i^{-1}$ in place of $M_i,L_i$ by reversing both ordered pairs of letters.

Let $C_Z$ count ordered rectangles on $X,Y$ with distinct rows and columns, all four entries occupied and the off-diagonal entries equal. For each $\delta>0$ there is $c_\delta>0$ such that for all large $n$
$$
                       \boxed{C_Z/n^3+D_Y+D_Z\ge c_\delta .}      \tag{2}
$$
The result for any choice of letters or entry part follows by permutation. When $N(E)=o(n^3)$ the two deficits together stay bounded below for **each** choice of letters, also when the tests are carried out wholly in any positive-density mark. Put differently, one can find $\Omega(n^5)$ pairs as in (1) or its reverse. The stronger (16) below specifies both the letter and endpoint parts. The [even words §1](even-relations.md) count therefore gives $\Omega(n^2)$ cell-disjoint eight-edge signed relations in at least one of the two output parts. A fixed positive lower bound is obtained without the extra ordinary octahedron hypothesis in [even words §2](even-relations.md).

## 2. A criterion with two arbitrary predictions

Take records
$$
  (x,y,z),\quad (b,y,d),\quad (x,c,d),\quad
                   (x,t,r),\quad(b,t,s)                          \tag{3}
$$
in $E$. Repetitions are permitted. These records satisfy
$$
             M_i(r)=s,\qquad L_i(c)=y,\qquad M_i(z)=d.
$$
They are determined by $i,r,c$, or by $i,r,d$. Suppose on at least $\xi n^4$ records we have, for **arbitrary** partial functions,
$$
                       y=H(r,s,c),\qquad z=J(r,s,d).              \tag{4}
$$
Then $C_Z=\Omega_\xi(n^3)$.

Fix a single $r$ retaining at least $\xi n^3$ records. The remaining four positions are $(s,b,c,d)$. We now have
$$
 x=F(s,b)=G(c,d),\quad y=H_r(s,c)=I(b,d),\quad z=J_r(s,d).
$$
Indeed $b,s$ determine $t$ and then $x$ using $r$. The cell at $c,d$ determines $x$ and that at $b,d$ determines $y$. The four triples are keys. In order of the omitted position the recoveries are

* $b,c,d$ give $x$ and hence $s=M_i(r)$.
* $s,c,d$ give $x,y$ and hence $b$ from $y,d$.
* $s,b,d$ give $x$ and hence $c$ from $x,d$.
* $s,b,c$ give $x$ and hence $d=P_x c$.

By tetrahedron removal as in [five crosses §5](five-crosses.md), at least $\kappa(\xi)n^4$ tuples lie in all four projections. Their target cells form (4) of [local diagonals](local-diagonals.md), with one common off-diagonal. Each ordered image has at most $n$ preimages. Namely give $d$, use $G(c,d)=x'$ and $I(b,d)=y'$ to recover $c$ and $b$, and obtain $s$ from $r,x,b$. On new tuples this last recovery uses the face with $s,b$ where $x=F(s,b)$. If a row or column is repeated all four cells coincide. Thus
$$
                     n(|E|+C_Z)\ \ge\ \kappa(\xi)n^4.             \tag{5}
$$
No injectivity of $H,J$ is needed. Predictions from fixed-size lists at either slot also suffice by selecting a most frequent value at that slot and then at the other.

## 3. Obtaining the records

There are $\Omega_\delta(n^3)$ triples of cells in the first three slots of (3). For example apply graph triangle removal to the three shadows as in [circuit lifts §1](circuit-lifts.md), using their $\delta n^2$ edge-disjoint triangles. The row pair $i=(x,b)$ occurs at most $n$ times. Its number of triples is at most both $|\operatorname{dom} M_i|$ and $|\operatorname{dom} L_i|$, since $y$ and $d$ respectively recover the triple at fixed $i$. Thus for some $\lambda>0$ depending only on $\delta$ we have at least $\lambda n^3$ triples with both domain sizes at least $\lambda n$. Extend by each possible $r$ in the first domain to obtain at least $\lambda^2 n^4$ records. Call the resulting density in $n^4$ units $p$.

Given $r,s,c$ there are at most $n$ records, since $x$ determines $b$ using $r,s$. For each such bin of size $v$, keep the most frequent prediction $y=H(r,s,c)$, of mass $m$. Of the $v^2$ ordered pairs at most $vm$ agree and disagreements count towards $D_Y n^5$. Sum and apply Cauchy over the at most $n^3$ bins, using $v\le n$. The density $p'$ after this choice satisfies
$$
                             p'\ge p^2-D_Y.                       \tag{6}
$$

Now group the survivors by $r,s,d$. Again the size $v$ is at most $n$. Keep the most frequent $z=J(r,s,d)$, of mass $m$ in the bin. To compare two of these records insert an additional freely chosen $c_0$ in the intersection of their $L$ domains. The number of ordered pairs with such a choice in this bin is at least $\lambda^2 n v^2$ by Cauchy over $c_0$, including repeated pairs. Agreements at $z$ account for at most $nvm$.

For disagreements at $z$, if the values at $c_0$ differ we have (1), with $d$ still free. If they agree at $y_0$, then
$$
            L_i^{-1}(y_0)=L_j^{-1}(y_0),\qquad
            M_i^{-1}(d)\ne M_j^{-1}(d).
$$
This is the reversed-pair count of $D_Z$, with $r$ still free. In the first case $i,j,r,c_0,d$ recover the ordered pair of records and the probe. In the second case $i,j,y_0,d,r$ recover them. Thus these two cases together cost at most $(D_Y+D_Z)n^6$ over all bins. Using $v\le n$ and summing as before, the density $p''$ meeting both predictions satisfies
$$
                       p''\ge\lambda^2(p')^2-D_Y-D_Z.             \tag{7}
$$
If $D_Y+D_Z\le\lambda^{10}/8$ then $p'\ge\lambda^4/2$ and $p''\ge\lambda^{10}/8$. Apply §2. Otherwise the deficit alone suffices. This proves (2). The freely inserted probe is important. The actual $c$ in a record is already prescribed by $x,d$, and an error bound on unconstrained four-step paths does not permit imposing it as an extra equality at no cost.

## 4. Absolute tolerance for abelian labels

Give the three parts labels $u_x,v_y,w_z$ with
$$
                     \|u_x+v_y-w_z\|\le\epsilon                  \tag{8}
$$
on the cells, in any abelian group with translation-invariant metric. Suppose labels in just **one** part are internally separated by at least $\sigma>0$. Then
$$
                  10\epsilon<\sigma\quad\Longrightarrow\quad
                            C_Z=\Omega_\delta(n^3).               \tag{9}
$$
If all three parts are separated, $8\epsilon<\sigma$ suffices. These strict thresholds have no dependence on the density.

For the first assertion, remove cells incident to vertices of original degree less than $\delta n/6$ in any of the three parts. The leftover density is at least $\delta/2$. Obtain records as in §3 on the leftover table. On every record in (3)
$$
 \|(w_r-w_s)-(v_y-v_c)\|\le4\epsilon,\qquad
 \|(w_r-w_s)-(w_z-w_d)\|\le4\epsilon.                             \tag{10}
$$
Indeed each of the three differences is within $2\epsilon$ of $u_x-u_b$. At fixed $r,s,c$ the actual candidate $y$ labels thus have pairwise distance at most $8\epsilon$. The same holds for $z$ labels at fixed $r,s,d$. In the separated part there is at most one candidate. In either other part all candidates have disjoint original neighbourhoods in the third part outside the separated one. A common neighbour would give two vertices in the separated part at distance at most $10\epsilon$, forcing them equal and then forcing equality of the candidates by Latin uniqueness. Thus each list has length at most $6/\delta$. Apply §2.

If all three parts are separated the two lists are singletons already under $8\epsilon<\sigma$. In this case one can also use §1 since both four-step deficits vanish by (8). Each comparison is a sum of eight cell errors, with the matched endpoints cancelling.

Permutation of the parts with negations of labels gives the conclusion at every entry axis. In groups of exponent two the two occupied off-diagonal cells of a box having equal entry force equality of the two other entries up to $4\epsilon$ in label distance. With just one separated part, orient the count so that the separated part is the entry part. The rectangles counted in this direction are then intercalates.

## 5. Short abelian relations

In the notation of [binary labels §9](binary-labels.md), one may take $L=10$ in the alternative on **each** specified part. At fixed positive density, either each entry orientation has at least $c_\delta n^3$ ordered boxes, or on every prescribed part there are at least $c_\delta n^2$ length-at-most-ten relations with pairwise disjoint cell supports. For each part the packing can be different.

Indeed work at half the original density. In the free abelian group use word costs $1/11$ for signed cell relators and one for signed generators. Absence of a relation of length at most ten separating two vertices of that part gives internal separation at least one there. Negate the output labels to use (8) with $\epsilon=1/11$. By (9) every orientation has a cubic count. Otherwise greedily remove all cells of one such relation until the remaining density drops below half the original. This proves the alternative with a sufficiently small common constant. If $N(E)=o(n^3)$ and any two of the three parts are allowed for the endpoints of the packing, §§1–3 give the stronger length eight with $\Omega(n^5)$ supports at a suitable choice of letters, using the degeneracy accounting of even words §1.

The bounds in this section and their upgrades in §§6–8 strengthen the tolerance and relation length in [binary labels §§8–9](binary-labels.md). The four-face step uses partite hypergraph removal. It does not require the density Hales–Jewett theorem. It does not treat arbitrary noncommutative product labels or prove a lower bound for $C_Z$ without the alternative.

## 6. One direction suffices

The following improves (2) to either **specified** output. For every fixed $\delta>0$ there is $c_\delta>0$ such that at density at least $\delta$ and sufficiently large $n$
$$
                C_Z/n^3 + D_Y\ \ge\ c_\delta .                    \tag{11}
$$
Applying this statement after exchanging $Y,Z$ gives $C_Y/n^3+D_Z\ge c_\delta$. In particular if $N(E)=o(n^3)$ then **every one** of the six ordered choices of letters and endpoint has a length-four deficit bounded below. This includes arbitrary fixed positive-density marks, with the paths entirely in that mark. Only §2 and the initial record selection of §3 are needed.

For $i=(x,b)$ write $\bar i=(b,x)$. On **all** triples $i,r,c$ with both evaluations defined predict $L_i(c)$ from $r,s=M_i(r),c$ by a most frequent value $H(r,s,c)$. The number of prediction errors is at most $\sqrt{D_Y}n^4$. Indeed a bin of size $v$ and largest class $m$ has at least $v(v-m)\ge(v-m)^2$ disagreements. Sum these over $n^3$ bins and apply Cauchy. The same prediction estimates $c$ from $s,r,L_i(c)$ by reversing $i$.

Take the original (3) records in §3 with $|\operatorname{dom} L_i|\ge\lambda n$. Retain those where $H(r,s,c)=y$. Let their density in $n^4$ units be $p_0\ge\lambda^2-\sqrt{D_Y}$. For each of them we have
$$
                        M_i(z)=d .
$$
Group these records by this **other** ordered pair $z,d$. For a fresh $c_0$ let $k(z,d,c_0)$ count the records at $z,d$ with $L_i(c_0)$ defined. Then
$$
             \sum k\ge\lambda p_0 n^5,\qquad
             \sum k^2\ge\lambda^2 p_0^2 n^7 .
$$
In a pair keep the first record in full. Retain only the second path $j=(x',b')$, forgetting its anchor. At given $z,d,j$ there were at most $n$ choices, since its anchor and $j,d$ recover that record. Thus at least $\lambda^2 p_0^2 n^6$ different triples (first record, $j$, $c_0$) satisfy
$$
 M_i(z)=M_j(z)=d,\qquad L_i(c_0),L_j(c_0)\ \text{defined}.
$$
If the last two values differ, pay $D_Y n^6$ by (1) at $z,c_0$, allowing $n$ choices of $r$ in the first record. Otherwise put $y_0=L_i(c_0)=L_j(c_0)$. Discard triples for which
$$
                         c_0\ne H(s,r,y_0).
$$
They cost at most $\sqrt{D_Y}n^6$ by the full prediction estimate on $\bar i,s,y_0$. This last error key recovers $i,r,c_0$. There are at most $n$ choices for $d$ and then at most $n$ choices for $j$ since $z=M_i^{-1}(d)$ and $M_j(z)=d$. Using a prediction made only on the original records would not justify this step.

On each remaining triple put $v=P_{b'}y_0=P_{x'}c_0$. Now **fix** $b',v$. The data $r,s,d$ recover $z$ by successive partial evaluations.
$$
 y_0=P_{b'}^{-1}v,\qquad c_0=H(s,r,y_0),\qquad
 P_{x'}c_0=v,\qquad z=P_{x'}P_{b'}^{-1}d.                        \tag{12}
$$
The third step has a unique letter $x'$ when defined. Thus this is a partial function $J(r,s,d)$ with the two fixed parameters. Moreover at most one pair $j,c_0$ remains for each first record after fixing $b',v$. Averaging over the at most $n^2$ choices gives at least
$$
              \big(\lambda^2 p_0^2-D_Y-\sqrt{D_Y}\big)n^4        \tag{13}
$$
different first records satisfying **both** predictions (4). If $\sqrt{D_Y}\le\lambda^6/16$ the coefficient is at least $\lambda^6/8$, using $\lambda\le1$. Apply (5). This proves (11).

## 7. Consequences for one separated axis

If $Y$ alone is separated in (8) and $8\epsilon<\sigma$, then $D_Y=0$. Indeed on any path with the two endpoint comparisons defined,
$$
             \|(w_r-w_s)-(v_{L_i(c)}-v_c)\|\le4\epsilon
              \quad(s=M_i(r)).
$$
The two outputs in (1) must have $Y$ labels within $8\epsilon$. Thus (11) gives the cubic box count with entry part $Z$ and by exchanging the two other roles also with entry part $X$. Neither other part needs separation. This does not by itself give $C_Y$ at that tolerance. Section 4 still gives all three axes for $10\epsilon<\sigma$.

In the free abelian statement of §5, to obtain a cubic **four-set** count one may now take $L=8$ on a single prescribed part, using costs $1/9$ and the other two box orientations. More precisely, for a specified ordered choice of letter part and endpoint part $Y$, either $C_Z=\Omega_\delta(n^3)$ or at least $\Omega_\delta(n^5)$ distinct eight-cell supports give signed relations with endpoints in that very $Y$, and $\Omega_\delta(n^2)$ can be chosen cell-disjoint. This follows by (11) and [even words §1](even-relations.md), with the two tracks read from their common midpoint. The fixed-density lower bound is qualitative because of removal. This is a dichotomy, without an assertion of cubic boxes in the second case.

## 8. All three diagonal directions from the same records

In fact (11) holds with **any** of $C_X,C_Y,C_Z$ in place of $C_Z$, keeping $D_Y$ fixed. Consequently under the single separated part hypothesis of §7, $8\epsilon<\sigma$ suffices for **all three** directions. The abelian alternative of §5 holds with $L=8$ on the prescribed part, with all three cubic counts as its first alternative. For exponent two §4 now gives intercalates at the same tolerance. Here are the details of the upgrade.

Fix $r$ in §2 and suppose at least $\xi n^3$ records satisfy (4) at that $r$. We may take both maps $H_r(s,c)=y$ and $J_r(s,d)=z$ injective in their second variable on a common positive sublist. To see this, at fixed $s$ any one of
$$
                         x,\ b,\ c,\ d,\ y,\ z
$$
has at most $n$ records per value. Indeed $x$ and $b$ determine each other via $r,s$. Given either, the value of any one of $c,d,y,z$ determines all the others by the three triangle cells. Discard pairs $s,c$ or $s,d$ supporting less than $\xi n/4$ records, at total cost at most $\xi n^3/2$. For each $s,y$ there remain at most $4/\xi$ choices of $c$, and for each $s,z$ at most $4/\xi$ choices of $d$. Choose a most frequent inverse at the first kind of pair and then at the second, retaining at least $\xi^3 n^3/32$ records.

At fixed $s$ we now have three partial bijections between the coordinates in each of the pairs
$$
                             (x,b),\ (y,c),\ (z,d).               \tag{14}
$$
In the following array take the four inputs in the indicated order, named $A,B,C,D$. The three columns following the inputs give the two descriptions at $AB,CD$, the two at $AC,BD$, and the one at $AD$, as required by [local diagonals (1)](local-diagonals.md). For instance $x[s,b]$ denotes determination of $x$ from $s,b$. All the displayed descriptions use (14) or one of the three actual triangle cells.
$$
\begin{array}{c|c|c|c|c}
  \text{entry part}& (A,B,C,D) & AB,\ CD & AC,\ BD & AD\\ \hline
  Z &(s,b,c,d)&x[s,b]=x[c,d]&y[s,c]=y[b,d]&z[s,d]\\
  Y &(s,b,z,y)&x[s,b]=x[z,y]&d[s,z]=d[b,y]&c[s,y]\\
  X &(s,c,z,x)&y[s,c]=y[z,x]&d[s,z]=d[c,x]&b[s,x]
\end{array}                                                       \tag{15}
$$
The targets are respectively $(x,y,z),(x,c,d),(b,y,d)$ with the indicated entry orientation. In each line the last three inputs form a key. For the first line $c,d$ recover $x$, for the second $z,y$ recover $x$, and for the third $z,x$ recover $y$ and $c,x$ recover $d$, giving $b$. In each case $x,b$ give $s$ from $r$. Any two of the last three together with $s$ give two different pairs of (14). Given $(x,b)$ and either other pair, an actual triangle cell determines the third pair. From $(y,c),(z,d)$ obtain $x$ at $y,z$. This proves all four keys.

For an ordered lifted image the coordinate triple of the target is prescribed. Giving $s$ fixes all six variables of a witness for an old target by (14). More directly on the **new** tuple, the two side values and the diagonal value at $AB,AC,AD$ are known from the four ordered cells. Hence given $A=s$ each of $B,C,D$ is recovered separately using (14). As in (5) there are at most $n$ tuples per ordered image. Tetrahedron removal gives the cubic count in all three lines. This proof does not assert that a fourth cell closes all three triangle cells, or that a single rectangle realizes all three orientations.

Thus for all large orders at each fixed density, with any one prescribed letter and distinct endpoint part in the length-four test,
$$
            \boxed{\quad \min(C_X,C_Y,C_Z)/n^3+D_Y
                                  \ \ge\ c'_\delta>0.\quad}       \tag{16}
$$
Only the notation for $D_Y$ uses the choice of $X$ as letters. This result leaves the branch of large deficits in every orientation open.

## 9. Lists of unbounded fixed size

Here is a stronger alternative. Assume along a sequence of density at least $\delta$ that $\min(C_X,C_Y,C_Z)=o(n^3)$. Give each triple $r,s,c$ a list of at most $K$ possible values of $L_i(c)$, where $s=M_i(r)$. Count actual paths only. Then
$$
 \inf_{K\ge1}\liminf_{n\to\infty}
     \frac{\#\{\text{paths missed by an optimal size-}K\text{ list system}\}}{n^4}
                 \ \ge\ \eta_\delta>0 .                          \tag{17}
$$
In particular this lower bound on the loss is independent of the fixed list size. The order of limits matters. This also applies in any positive-density mark if the ambient table satisfies the hypothesis.

Use the record supply of §3. Choose $\eta_\delta=\lambda^3/8$. Suppose lists $H(r,s,c)$ miss at most $\eta_\delta n^4$ paths for some fixed $K$. With every record take all $c_0\in\operatorname{dom} L_i$ and put $y_0=L_i(c_0)$. We have at least $\lambda^3 n^5$ choices. Keep only those satisfying
$$
 y\in H(r,s,c),\qquad y_0\in H(z,d,c_0),\qquad
                         c_0\in H(s,r,y_0).                       \tag{18}
$$
Each failure costs at most $\eta_\delta n^5$. For the first leave $c_0$ free. For the second leave $r$ free and use $d=M_i(z)$ and $c=P_x^{-1}d$. For the third reverse $i$ and leave $d$ free.

Pair surviving choices at the common key $z,d,c_0,y_0$. There are at most $K n^3$ keys by the middle prediction in (18), so at least $\lambda^6 n^7/(4K)$ ordered pairs by Cauchy. As in §6 forget the second anchor at cost at most $n$. Order each list once. Fix $b',v$ as in (12), and also the two list indices used in the first and last predictions in (18). The same reconstruction gives $j,c_0$ from the first record and these choices, with no ambiguity. Thus one fixed choice yields at least $\lambda^6 n^4/(4K^3)$ first records with two single-valued predictions (4). Sections 2 and 8 give positive cubic density in every direction, a contradiction at that fixed $K$. This proves (17).

## 10. Longer paths and rooted relations

For the grid $Z\times Y$ let $A$ be the average of the partial involutions $(r,c)\mapsto(P_x c,P_x^{-1}r)$. Take any fixed $l\ge2$ and try to predict the final $Y$ from the starting grid point and the final $Z$ after $l$ moves. Equation (17) holds in units $n^{l+2}$, with constant depending only on $\delta,l$.

Indeed every row sum of $A$ is at most one. Repeatedly remove a grid vertex with remaining row sum less than $t=\eta_\delta/4$, deleting its incident entries in both directions. The total deleted mass is at most $2t n^2$ by symmetry. Thus all two-step paths starting at removed vertices have mass at most $2t$ in full units, using the original first row sums. On every remaining vertex $u$, $A^{l-2}1(u)\ge t^{l-2}$. Normalize the prefixes of length $l-2$ ending at $u$ to a probability law. From the list for a long path, predict a two-step continuation at $u$ by sampling such a prefix and using its original starting point with the prescribed final $Z$. If the long-path loss is $e$, the expected two-step loss is at most $2t+t^{2-l}e$, since the prefix mass at $u$ before normalization is $A^{l-2}1(u)$ by symmetry. Fix a choice at each $u$ by averaging. This proves the claimed loss with constant $\eta_\delta t^{l-2}/2$. There is no need to identify the two random prefixes when counting pairs of paths.

In particular the deficit of [even words (4)](even-relations.md) at every length $2l$ has positive lower limit. In a bin of $v$ paths, $m$ in the most frequent output class, at least $(v-m)^2$ ordered pairs disagree. Cauchy across the $n^3$ bins gives the square of the missed fraction in units $n^{2l+1}$. These are signed relations supported on $2l$ edges in a closed track and $2l$ in an open track. The degeneracies cost $O_l(n^{2l})$ by [even words §1](even-relations.md).

There is also a rooted version. Fix any position of the closed track. For any $\epsilon>0$, all but $\epsilon n^2$ actual cells can serve in that position in at least $c n^{2l-1}$ nondegenerate paths, with $c>0$ depending on $\epsilon,l$ for sufficiently large orders in the sequence. Otherwise apply the preceding result on the set of failing cells itself, of density at least $\epsilon$. Every path wholly within that set is counted at a failing root, and the lower bound within the set is independent of $c$. This also works inside the root's own colour in any fixed colouring by taking the union of the exceptions.

Through a root one may choose $\Omega_{\epsilon,l}(n)$ supports pairwise vertex-disjoint outside that cell. Parameterize by the $2l$ vertices of the closed track and the one starting vertex of the opposite track. A prescribed closed-track cell fixes two consecutive track vertices. Any additional prescribed vertex outside the root costs a further factor $n$. A new letter fixes at least one free vertex of the cycle once the others are given, by matching uniqueness. A vertex of the other track fixes its starting point by partial injectivity. This leaves $O_l(n^{2l-2})$ paths through that extra vertex. Greedy selection now suffices. One may do this simultaneously at a typical root for any fixed finite list of lengths and orientations by reducing the linear constants and apportioning the exceptional set. These are signed relations of length at least eight. No conclusion for length six follows here.

## 11. Finite accounting

The three checks use cyclic partial tables, a noncommutative group of order six and partial Latin packings. They audit the finite transformations, without assessing any removal constant.

* [Two directions](code/check_codex_paired_directions.py) tests 95 boards and 912,670 overlap probes in §3. It includes 10,741 signed abelian comparisons in (10). The two deficits differ on 55 boards.
* [One direction](code/check_codex_one_direction.py) checks 3,352,612 paired probes on 56 boards and 517,861 successful reconstructions in (12), also charging both error keys. In (15) the three reindexings give respectively 33,233, 33,360 and 32,741 noncollapsed tuples.
* [List and path checks](code/check_codex_direction_lists.py) exercise the two list indices and the reverse lookup in (18), with 336,363 reconstructions. The 1,080 prefix comparisons include lengths two through five, with all masses kept as integer counts.
