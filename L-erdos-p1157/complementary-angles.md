# Mixed angles of the complementary square

[PROOF, provisional hand proof, 2026-12-28] We derive further consequences of the endpoint in [switching moment §§3–4](switching-moment.md). The main step concerns two cells that are **both** missing from the original host. It uses a four-cycle of failing pairs to avoid evaluating an averaged estimate on a prescribed exceptional diagonal.

**Update.** [Rectangle labels §§3–4](rectangle-labels.md) excludes the same-class failures in §6 and gives a strict moment improvement for quadratic witness counts.

## 1. Input and notation

Let $Q=E\sqcup W$ be a partial Latin square with all but $o(n^2)$ cells present, with the three pair shadows of the two tables disjoint. On each pair of parts write $F,G,H$ for the three occupancy indicators of $E$, and $f,g,h$ for their signs, with $+1$ on $E$ and $-1$ on $W$. Their cut norms after centring at density $1/2$ vanish. The three balanced vertex signs $\lambda_X,\lambda_Y,\lambda_Z$ multiply to $+1$ on $Q$ after $o(n^2)$ deletions. We may incorporate all such deletions in the uncovered pairs and keep the original signs there. Write $Q_a s$ for the symbol of a cell at row $a$, label $s$. We keep $P_s a$ for the original matching on occupied cells. The matching at a row in $Q$ is injective. For a symbol $t$ and a row $x$, let $N_t x$ be the label of their cell in $E$ if present.

A mixed angle at $a$ means
$$
             e=(a,s,t),\quad e'=(a,b,c)\ \in Q,\qquad
                                  \lambda_Y(s)\ne\lambda_Y(b).
$$
The symbols have different signs as well. If the two cells are in $E$, then $h(s,c)=-h(b,t)$ and their cross cells in $Q$ have the same row, with opposite membership in $E$. Use this hypothesis also in the other two orientations. It holds off $o(n^3)$ errors by switching moment §4. For two occupied cells in any angle, mixed or not, we still have the ordinary flip with the same aggregate error. We claim, in all three orientations,
$$
            h(s,c)h(b,t)=-f(a,s)f(a,b)
                                  \quad\text{on mixed angles}      \tag{1}
$$
apart from $o(n^3)$ exceptions. No coincidence of the two cross **entries** is asserted when the angle has no occupied cell.

## 2. At least one occupied cell

If $e\in W,e'\in E$ and $H(s,c)=1$, let $(p,s,c)\in E$. The mixed angle at $c$ with $e'$ gives the common entry $t$ at $(a,s)$ and $(p,b)$. The latter must be occupied. Conversely, if $H(b,t)=1$, use the mixed angle at $b$ with $e'$ to get $H(s,c)=1$. All reconstructions are unique. Each exceptional occupied angle therefore costs at most one assignment in each direction. This proves (1) here, with the original hypothesis covering $E,E$. It also shows that whenever a mixed angle includes a real cell and has both cross pairs occupied, the two additional cells and this real cell are part of the corresponding intercalate of $Q$.

## 3. Coactivation for two missing cells

Fix a mixed pair $e,e'$ in $W$ at $a$. Let $D_a$ be the row class opposite to $a$ and write
$$
 U_e(x)= f(x,s)g(x,t),\qquad
 L_e=\{x\in D_a:F(x,s)G(x,t)=1\}.
$$
For $x\in L_e$ put $s'=N_t x$, $t'=P_s x$. The two occupied cells at $x$ form a mixed angle. Their cross at $(s,t)$ has row $a$ and is missing, so $(a,s',t')$ is occupied. For $x\in L_e\cap L_{e'}$ do this also with $b'=N_c x$, $c'=P_b x$. The flip at $a$ and two at $x$ give
$$
             h(s',c')=-h(b',t'),\qquad
             h(s',c')=-h(b,t),\qquad h(b',t')=-h(s,c).
$$
Here $s'$ and $b$ have the same vertex sign. A coincidence such as $s'=b$ is allowed as an exception. At fixed $a,e,e'$ it fixes $x$ if possible.

The failures above cost $o(n^4)$ choices in total. For either preliminary mixed angle at $x$, its entries recover the missing cell uniquely, leaving at most $n$ choices of the other cell at $a$. For the flip at $a$, choosing $x$ recovers both original pairs by inversion. For the other two flips at $x$, choosing $a$ recovers both missing cells from one known coordinate of each. Thus for the family of pairs failing (1) in $W,W$,
$$
                         \sum_{\rm failing}|L_e\cap L_{e'}|=o(n^4).
                                                                    \tag{2}
$$

With averages on $D_a$, also
$$
        16\,|L_e\cap L_{e'}|/|D_a|
                =1+\mathbb E_{x\in D_a}U_e(x)U_{e'}(x)+o(1)       \tag{3}
$$
in absolute mean over mixed $W,W$ pairs, using the full $n^3$ denominator. Expand the four factors. For one or two terms use the two cuts on the fixed sign classes, applied successively to independent row tests on the common axis. In detail the indices in any pair from $s,t,b,c$ have at most $n$ lifts. For $s,t$ or $b,c$ the pair fixes $a$, and for one index from each cell one only has to choose $a$. Thus any exceptional set of $o(n^2)$ pairs is negligible. For three terms keep the complete pair from one cell fixed. The remaining coordinate runs injectively over the other cell at this $a$, so its cut estimate against that fixed product applies. Only the fourfold term remains. In particular
$$
           \sum_{\rm failing}
             \#\{x\in D_a: U_e(x)=U_{e'}(x)\}=o(n^4).              \tag{4}
$$
The statement only gives an average over $x$. We next use it on a row chosen from both cells.

## 4. A diagonal test through three other pairs

Suppose $\Omega(n^3)$ mixed $W,W$ pairs have $H(s,c)=H(b,t)=1$. Orient by the sign of the label. For each fixed $a$ these pairs form a bipartite graph between two lists of cells, one in each label class. Its ordered four-cycle count summed over $a$ is $\Omega(n^5)$ by two applications of Cauchy and convexity, even after removing coincidences. Write a cycle in order as $e_1,e_2,e_3,e_4$ where $e_1=e$ and $e_4=e'$. Let
$$
                         p\quad\text{be given by }(p,s,c)\in E.
$$
This is a row of $D_a$. At $s$ the cells $(a,s,t)$ and $(p,s,c)$ have different membership. By §2 and $G(a,c)=0$, we have $G(p,t)=0$. At $c$ the cells $(a,b,c)$ and $(p,s,c)$ also have different membership. Since $F(a,s)=0$ we have $F(p,b)=0$. Each of these two uses has just $o(n^3)$ exceptions in $(a,e,e')$ because the angle and these coordinates determine the remaining cell in $Q$. Consequently
$$
                    U_{e_1}(p)=U_{e_4}(p)=-1                      \tag{5}
$$
off $o(n^5)$ cycles.

Apply (4) only to the **other three edges** of the cycle. Given $a,e_1,e_2,p$, the relation $L(p,s)=c$ in $E$ fixes $e_4$ since $a,c$ determine its label. Only $e_3$ remains free. Given $a,e_3,e_4,p$, the same relation fixes $e_1$. Given $a,e_2,e_3,p$, choose $e_1$ and again $e_4$ is fixed. Each error from (4) therefore costs at most $n$ cycles in each of the three slots. This gives
$$
            U_{e_1}(p)=-U_{e_2}(p)=U_{e_3}(p)=-U_{e_4}(p),
$$
contradicting (5). This proves the claimed small count for two occupied crosses.

Finally the difference of the counts of double occupancy and double absence is the sum of $H(s,c)+H(b,t)-1$ over the two lists at each $a$. This is $o(n^3)$ by cut of $H$ and injectivity in each coordinate on the lists. Thus double absence is negligible as well, proving (1).

## 5. Period four

Take two rows $a,x$ of opposite vertex signs. Superpose their completed matchings from labels to symbols. For typical such pairs, almost every fixed-length segment along the alternating walk is defined. Count segments with initial edge, direction and row pair prescribed, with the full $n^3$ denominator. Every four consecutive edges have product of their four membership signs $-1$ off $o(n^3)$ exceptions. Indeed the middle pair meet at a label or a symbol and (1) gives precisely this product with the two edges before and after them. Each local error has boundedly many lifts over a fixed length by the two injections. Thus comparing consecutive products gives period four for the membership signs on any fixed window in this measure.

If there are at least two occupied positions among four consecutive edges, exactly three are occupied. Two of them must be consecutive. Their mixed angle then completes to a four-cycle in the overlay, by the entry equality of §1, since the entries at the two crosses in the third part agree. On all other windows the four-bit pattern is a rotation of $1000$. This last case can have a longer cycle and is not asserted to close.

For almost every row pair each row has $n/2+o(n)$ actual cells. Hence in mean each pattern type accounts for half the starting edges of that row pair, by the average occupation $1/2$. This conclusion is local to mixed pairs. It does not complete the square on the uncovered positions, classify the same-class angles or settle existence at the moment endpoint.

## 6. A restricted same-class transfer

The following further test uses the same-class suggestion of the parallel Ramsey thread. At row $a$, let $e=(a,s,t)$ and $e'=(a,b,c)$ have **equal** label signs, and write $\epsilon=f(a,s)$ and $\epsilon'=f(a,b)$. If precisely one is real, assume $\epsilon=1$ by exchange. For pairs failing
$$
                   h(s,c)h(b,t)=-\epsilon\epsilon',                \tag{6}
$$
one has, with $D_a,U$ as in §3,
$$
       \mathbb E_{x\in D_a} U_e(x)U_{e'}(x)
                         =-\epsilon\epsilon'+o(1)                  \tag{7}
$$
in absolute mean over those failing pairs, with full denominator $n^3$. For two real cells there are only $o(n^3)$ failures by the original flip.

For $x\in D_a$ define $s',t'$ by the completed matching at $x$, so $Q_x s'=t$, $Q_x s=t'$. If $e$ is missing, require $F(x,s)=G(x,t)=1$. This gives $(a,s',t')\in E$ as in §3. If $e$ is real, instead require $U_e(x)=-1$. Then exactly one of $(x,s,t'),(x,s',t)$ is occupied. Pair it with $e$. The two crossed entries at the shared coordinate agree, by mixed completion, and one is in each table. Hence again $(a,s',t')\in E$. Use the corresponding requirement for $e'$ to obtain $(a,b',c')\in E$. In (1) at $x$, the label $s'$ is opposite to $b$, and $b'$ is opposite to $s$. Thus
$$
       -1=h(s',c')h(b',t')
                       =U_e(x)U_{e'}(x) h(s,c)h(b,t).
$$
The lifting costs are $o(n^4)$ as in §3, using the completed injections. In particular with one real cell the fraction of $x$ meeting both requirements is
$$
             \frac18(1-\mathbb E_{D_a}U_e U_{e'})+o(1)
$$
by the same cut expansion as (3). For two missing cells it is $(1+\mathbb E_{D_a}U_e U_{e'})/16+o(1)$. On failures both fractions must be negligible, proving (7). The diagonal row of §4 would now lie outside $D_a$. Thus this calculation does not yet prove (6) on typical same-class pairs.

## 7. Checks

[DATA] [Finite accounting](code/check_codex_complementary_angles.py), seed 12229, used 180 squares with a binary quotient and arbitrary occupancy masks, checking 14,363 fourfold expansions, 7,841 coactivations and 488 diagonal four-cycles with flip exceptions retained. Exactly 32 cyclic masks of even lengths four through sixteen passed the four-slot odd-parity test, all with the stated period property. These are local checks only.
