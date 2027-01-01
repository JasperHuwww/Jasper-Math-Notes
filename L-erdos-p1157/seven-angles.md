# Two physical pair owners without word multiplicity bounds

[PROOF, provisional hand proof] This is a second use of [five and seven](five-seven.md), independent of the box and group hypotheses in [seven names](seven-names.md). We count a particular angle and its actual reverse, so the criterion concerns physical vertices.

## 1. Marginals of the seven slots

Let $T$ be partial Latin on three $n$-sets, of density tending to $\delta>0$. Assume the three Boolean pair shadows converge in normalized cut norm to $\delta$. Let $G(q)$ count punctured cubes at target $q$ with repetitions allowed for now. Write $h(q)$ for the number of the target's three pairs in the shadows of $T$. Then
$$
          \sum_q G(q)=(\delta^7+o(1))n^5,\qquad
          \sum_q h(q)G(q)\ \ge\ (3\delta^8-o(1))n^5 .             \tag{1}
$$
In fact the second assertion holds with the appropriate single term on each pair. Consequently if $\delta>1/3$, at least
$$
               \left(\frac{3\delta-1}{2}-o(1)\right)               \tag{2}
$$
of the mass has $h\ge2$. The choice of which two is not fixed in advance.

Take the output axis $X$ and for a word $d=(a,b,c)$ there use its three matching steps from $Y$ to $Z$ to $Y$ to $Z$. Let $D_d$ count defined paths. Let $B_d$ count those for which the start and end have occupied $YZ$ pair. These numbers lie in $[0,n]$. Pairing an open and a closed side gives
$$
     \sum_q G(q)=\sum_d D_d B_d,\qquad
     \sum_{q:\ YZ\ {\rm occupied}}G(q)=\sum_d B_d^2 .               \tag{3}
$$
The sum of $B_d$ counts all ordered rectangles in the $YZ$ shadow, hence is $(\delta^4+o(1))n^4$. Here and below a fixed simple bipartite graph count in cut-uniform shadows follows by telescoping the edges and conditioning on the other vertices, leaving a product of two unary tests at the replaced edge.

In fact $D_d/n$ tends in mean square to $\delta^3$. For the mean, average the three successive partial matching matrices with independent outputs. The resulting matrices are the shadow divided by $n$ and its transpose, giving the three-edge path count. For the second moment use
$$
                 A_{(p,y),(w,z)}=\sum_s T(s,p,w)T(s,y,z).
$$
Then $\sum_d D_d^2$ is the sum of all entries of $AA^\top A$. The normalized row sums of $A/n$ here mean the ordinary sums over the second pair, equal to normalized common degrees of $p,y$ in the $XY$ shadow. The column sums are the corresponding common degrees in the $XZ$ shadow. Both tend to $\delta^2$ in mean square by counting two-edge stars and rectangles, and are at most one. Thus $A/n$ and its transpose are contractions in the uniform $L^2$ norm and send one to $\delta^2+o_{L^2}(1)$. Applying three successive steps gives $\sum_d D_d^2=(\delta^6+o(1))n^5$. This proves the claimed concentration. Now (3), boundedness and Cauchy give (1) by rotation. The inequality $h\le 1+2\,1_{h\ge2}$ proves (2).

If $K=\mathcal N/n^4=o(n)$, we may throughout discard actual targets and require each occupied pair owner to complete the punctured cube to an injective split cube. This costs $o(n^5)$ as in five and seven §6. No removal theorem is needed for (1)–(3).

## 2. Turning the angle

Suppose now that $K=o(n)$ and $\delta>1/3$. For a target counted by (2), either all three pairs are occupied, or, up to naming the axes, precisely the two pairs with $x$ are occupied. In the latter case write
$$
        q=(x,y,z),\qquad (x,y,w),(x,p,z)\in T,\qquad
        q'=(x,p,w).                                                \tag{4}
$$
Both $p\ne y$ and $w\ne z$, and $q'$ is missing by linearity. For the specified pivot this is an involution on missing targets with the two indicated pairs. In the group presentation, two additional actual words convert a seven-slot proof of $q$ to a proof of $q'$ at cost at most nine. Indeed
$$
             (xpz)(xyz)^{-1}(xyw)=xpw .
$$
Cyclic rotation and conjugation allow the other pivots.

If the pair $p,w$ is occupied, $q'$ has all three pair owners. Otherwise (4) is a **double negative**, an angle with neither of its two crossed pairs occupied. Split the mass from (2) among the case $h=3$ and the six cases of $h=2$ by pivot and reverse bit. Some one case carries $\Omega_\delta(n^5)$ seven-slot diagrams. In particular either there are $\Omega_\delta(n^3/K)$ double negatives or there are $\Omega_\delta(n^3/K)$ distinct loose triangles with proofs of cost at most nine at the meeting triples. Use (2) of five and seven and Cauchy on the support, with bounded multiplicity for the passage to unordered objects. The proof count at a turned target refers to seven slots and the **two stated extra slots**.

## 3. Separating the costs in one subtable

For any $\epsilon>0$ the conclusions below hold simultaneously after at most $\epsilon n^2$ deletions. The cases and the choices of pivots may depend on the table. The selected family has $\Omega_{\delta,\epsilon}(n/K)$ members on disjoint protected vertex sets, each retaining $\Omega_\delta(n^2)$ injective seven-slot realizations at the specified starting target. At least one of the following families exists.

1. Loose triangles with meeting triples of both costs exactly seven.
2. Loose triangles with meeting triples of both costs in $\{7,9\}$, obtained by (4) from two-pair targets of both costs exactly seven. Both costs at each meeting triple are at least seven. The two costs need not be equal by the proof.
3. Double negatives (4) with both costs exactly seven at one of their missing targets and both costs in $\{7,9\}$ at the reverse.

Here the protected points include both targets of a turn and all their pair owners. If $K=o(\sqrt n)$ we can also require the maximum lost degree to be at most $\epsilon n$. As in [seven names §3](seven-names.md), the seven-slot lists can be made internally vertex-disjoint outside their roots at size $\Omega(n/K)$ per target.

We give the additional conflict check needed to use five and seven §4. For a missing $v$ neither centre in a five-slot proof can contain a **tip** of one of its pair owners. Indeed every centre coordinate is used on a spoke with a root of a different axis. Paired with that root a tip forces the third point to be the remaining root, impossible since the centres avoid all roots. In (4) the noncommon coordinates of either target are tips at the other. Thus $D_q\cup D_{q'}$ avoids all five points of the turn, and in particular the three slots of the seven-proof containing a root cannot be lost. In case 2 also protect the owner of $p,w$. It contains two roots of $q'$ and two tips of $q$, so is automatically safe from this same-target deletion.

For one fixed case use these unions as deletion sets, or just $D_q$ without turning. Their summed size is at most $2n^4$ by injectivity of the turn at a fixed pivot. Thus the same Cauchy calculation at the four nonroot slots in five and seven (4)–(5) gives total loss $o(n^5)$. All target marginal bounds and the normalized single-sample squared-degree bound of that note hold with at most fixed factors, again by injectivity. This proves the selection by §§4–5 there. For each chosen $q'$ the two actual words in (4) survive. Neither missing target admits an integral proof of cost five, so oddness gives the stated possibilities. No lower bound of nine is claimed.

## 4. At half

If density tends to $1/2$ and the four-entry witness count is $O(n^2)$, the cut hypothesis follows from [half cap §1](half-cap.md). The needed $K=o(n)$ follows subject to [ordinary scarcity §1](ordinary-scarcity.md) with its cited inputs. Thus (2) gives $1/4-o(1)$ and the conclusions of §§2–3 apply. If the total double negatives are $o(n^3/K)$ then the third alternative is excluded even before deletion by the support estimate. This additional rate does not follow from the cut assumption here. Conversely double negatives of order $n^3/K$ are superquadratic in this range, although they may still be subcubic.

A pair at the tips of a **loose triangle** would complete the desired four-set. Two actual arms in (4) and an occupied reverse cross still supply just three entries. No positive lower bound for the fourth follows from the conversion.

## 5. Sharp length controls on individual angles

Nine really occurs even when the reverse triple has all three pair owners. Start with a punctured cube at $q=(x,y,z)$ using fresh internal variables. Add $(x,y,w),(x,p,z)$ with fresh $p,w$, and then $(r,p,w)$ with fresh $r$. The missing target $q'=(x,p,w)$ is the meeting triple of the three added entries. Both costs at $q$ are seven and both at $q'$ are nine.

Indeed in an integral proof for $q'$ the coefficient of $(r,p,w)$ is zero by $r$. The first two added entries have coefficient one by $w,p$, leaving exactly $-q$ to be proved inside the punctured cube. There every internal edge of the connected graph on seven slots forces its endpoint coefficients to be negatives. One of the three root coordinates fixes the common magnitude to one. This costs seven terms, giving nine in total, attained by (4). For $q$ the three added coefficients are all zero instead. Omitting $(r,p,w)$ gives the same cost pair for a double negative. Taking arbitrarily many punctured cubes disjoint outside the same $q$ works too. Their signed integer multipliers must sum to the required coefficient and thus have total absolute value at least one.

All these systems are free. Apart from the three added entries no loose triangle exists. In a punctured cube the diagram graph is triangle-free, no slot contains two roots, and no two slots holding different roots meet. Between different copies any meeting is at a root. These facts exclude a mixed triangle using two old slots and one new slot or vice versa, and a triangle meeting two different punctured copies. The three tips of the added triangle are $r,y,z$, with every pair absent. The examples are sparse. They test the word costs and the local obstruction only.
