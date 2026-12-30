# Eleven oriented copies for the single-loop moments

[PROOF, provisional, priority independent review] This is a partial class-four lift. We solve the separate prefix moments in [leading loop (4)](leading-loop.md), retaining the two-loop comparisons. In particular with $a$ on an outgoing ordinary face, $d$ on an incoming one at the same vertex, $b$ on another ordinary face and $c$ on the loop, it gives $G_v(abcd)=G_v(acbd)=0$. This only treats the stated orders. Additional fourth-order equations remain.

## 1. A coefficient system on eleven blocks

Let $L=217$ and use the whole circuit of [parity circuit §§4–6](parity-circuit.md) in the order of [double loop §9](double-loop.md) as a block. Repeat it eleven times, reversing every second copy. Use the same first-layer parameters on every copy. The global length $n=11L=2387$ is odd. Global vertex parity always agrees with reference vertex parity within a block. A reversed block changes the sign of a first difference, and changes the parity of the global edge index from that of the corresponding reference edge.

The following six-bit rows in low-bit order go on the twelve joins:
$$
           R_0,\ldots,R_{11}=0,8,3,32,7,40,3,56,4,48,3,0 .
$$
Here $R$ denotes an integer bit row, not a group element. Define
$$
          Q_j=(-1)^j(R_{j+1}-R_j)\qquad(0\le j<11).
$$
We record the exact properties.
1. $\sum(-1)^jQ_j=0$ and $\sum(-1)^jQ_j^{\otimes2}=0$. Also for either parity $p$,
$$
       \sum_{\substack{0<j<11\\j\equiv p\ (2)}}
                      (R_{j+1}-R_{j-1})\otimes R_j=0.            \tag{1}
$$
Indeed on the two disjoint groups of three bits the even rows have masks $0,3,7,3,4,3$ and the odd rows have masks $1,4,5,7,6,0$. The sum of the successive even differences tensored with the intervening odd rows is zero by multiplication. Summation by parts gives the other parity, and the symmetric part gives the signed second moment.
2. The eleven $Q_j$ are nonzero and distinct modulo two. For every pair a minor is a unit over the integers: some minor is odd and all entries belong to $\{0,1,-1\}$. This permits independent prescriptions in any two blocks.
3. On one block $j<10$ there is an integer direction $w$ with $Q_j w=1$ and $\sum_{i<j}(-1)^iQ_i w=0$. On two consecutive blocks $j,j+1$ with $j<9$ one may impose $Q_j w=0,Q_{j+1}w=1$ with the same earlier zero sum. For the reverse assertions one can select the left block with all later sum zero when $j>0$, on either one or two consecutive blocks. Indeed the prefix is $R_j w$ and the suffix is the negative of the row at its first join. Two consecutive nonzero rows use disjoint coordinate triples, and three consecutive nonzero rows have a unit minor since the outer two are distinct nonzero binary rows in the same triple. Omit a zero row at an end. The qualification on the index ensures that the terminal probe row for the requested unit value is nonzero.

## 2. Allowed layer-two motions

Retain the base quadratic mask sequences of parity circuit repeated in reference order, and add two further kinds of integral sequences:
* at each strict reference interior position $1,\ldots,L-1$ independently, the entries across copies can be $Q_j w$ with an arbitrary six-vector $w$, using the reversed position in the reversed copies,
* at joins the entries can be $R_j w$ for an independent six-vector $w$.

Every sequence vanishes at the two ends of the full path. In the group construction each new column means one more free input in $\gamma_2 G$ read with those integer exponents, in fixed order. The independent layer-three motions still use the full kernel of $K$ on the new circuit, and the central layer still has arbitrary motions. Here $K_i=r_{i+1}-r_{i-1}$ refers to the actual first-layer rows $r_i$ on the repeated path. In particular $K=0$ at the inner joins.

### Closure

Without the join motions, consider the group-valued closure error of a single forward copy at the reference parameters, including the new interior motions in that copy. It is in $\gamma_3G$ by the wedge calculation. Compared with the error without the new motions, it is a product of commutator powers with exponents linear or quadratic in the components of $Q_j$. Here is a direct justification without a polynomial division assumption. A layer-two input against a first-layer word makes a weight-three error, and conjugating this error can introduce only weight-four terms against first-layer letters. These contributions are linear in each exponent. Commutators of two layer-two inputs are central, with bilinear dependence on the two exponents. Thus negative or repeated exponents introduce no further terms. Equivalently in an edge commutator $[Ax,By]$ with $x,y$ of weight two, use the product identities and keep $[x,B],[A,y]$, the central commutators with lower factors and $[x,y]$. Powers of $x$ commute with $[x,B]$. This proves the claimed degree for each edge and allows the errors against different edges to commute. The unperturbed block closes. Reversing inverts the block error. Property 1 therefore cancels the perturbed errors.

At a join the original row word is identity. The two neighbouring row words have the same first-layer word and base motions, with only the new interior motions possibly different. Inserting a layer-two word $z$ at this join inserts consecutive factors $[A,z][z,B]$, where $A,B$ are the neighbours. This is central and depends bilinearly on $z$ and the difference of the two new interior motions, since $A^{-1}B\in\gamma_2 G$. For joins of given parity the reference position of those neighbours is fixed. Their coefficient difference is $Q_j-Q_{j-1}=(-1)^j(R_{j+1}-R_{j-1})$. Now (1) cancels the entire contribution. Free layer-three motions with zero $K$ pairing and central motions preserve closure as in parity circuit §5. The single occurrence giving the uniform step is unchanged.

### Lower comparisons

Every second or third moment used in parity circuit §§5–7 with at most one replacement by a new interior motion vanishes by the signed linear sum of the $Q_j$. At a join the neighbours are identical in the first layer, so a single join insertion cancels between its two edges, also for the alternating second and third moments. The skew pairing of two new interior motions vanishes by the signed quadratic sum. The pairing with join motions is (1). Old motions and the parity primitives retain their reference formulas on every block, because all earlier complete blocks have zero prefix contributions for their defining integrals. In particular the pinned $J$ and the primitive of a dual ordinary pair with one shared nonzero vertex remain in the allowed layer-two space. For the latter the parity choice is made in global indices and is unchanged on reflection. The short-edge argument at a reversal touching zero can still use its other end.

For a nondual ordinary pair the raw second-order sum at any join equals its start value. Single-role pins at interior positions can be assigned arbitrarily on the two faces, by property 2 and the independent reference positions. At joins one may use the two starts alone if needed, since all row prescriptions there agree and likewise all column prescriptions. More specific choices for opposite parities appear in §4. Raw third-order row coefficients with an independent loop letter, after subtracting their initial values, retain zero $K$ pairing. The old terms in a reference block have the old mask proof. Terms involving a new interior sequence have a single factor from $Q_j$ and cancel by the first signed sum, and $K$ is zero at the joins. A third-order motion at ordinary pairs or triples can still restore the kernel away from pinned vertices by choosing an intact block. This checks the inputs to the earlier comparisons including the terms with an independent higher-layer input. The first and last complete blocks give full spanning sets for either traversal.


## 3. The interval criterion

Write $e=(v,t),g=(r,h)$ and let $a,b$ be their respective letters. In the case of two opposite parities let the earlier edge have endpoints at $j-1,j$ and the later at $k,k+1$, with $j<k$. For adjacent edges sharing an endpoint the opposite-parity case is already dual. Distinguish $0,n$ when assigning the parity of the first and last edges. Both lower readings involving a loop letter at their common physical vertex will be zero.

Use $X_i(ab)$ for the coefficient in the row, with the analogous convention for the columns. For a loop letter $c$ put $H_i=G_i(cab)$, so
$$
     H_i=\sum_{m<i} l_m^c L_m,\quad
     L_m=\Delta X_m(ab)-(a_{p_{v\bmod2}(m)}-a_v)\Delta b_m .     \tag{2}
$$
This is (1) of leading loop before imposing its primitive. In particular $H_0=H_n=0$. We need the identities
$$
                      \sum_{i\equiv u\ (2)}K_i H_i=0
                                      \qquad(u=0,1).             \tag{3}
$$
Summing by parts on that parity gives the negative sum of the opposite endpoint rows against $l_m^c L_m$. The relation follows for old second-order motions and the subtracted primitive by the degree-four signed mask sum on each reference block. For a new motion supported on strict interiors it follows by the first signed $Q_j$ sum, since the parity of a selected endpoint is unchanged on reversal. For a join motion the two selected endpoint rows agree at its two incident edges, and their $l_m^c$ agree as well. This proves (3). It applies also with the order $a,b$ interchanged.

For a fixed source $u$ let $\Phi_i^u=1_{i-u\ {\rm odd}}H_i$. The prescription $X_i(cab)=\Phi_i^u$ makes the reading on that face's parity path zero. By (3) it meets the global kernel constraint. The same holds for $cba$ using its own $G$. On the path of a face carrying $a$, we have $D_i^v(ca)=0$. Thus the shuffle of $b$ with $ca$ shows that killing both leading orders $cab,cba$ in the prefix moment on this path suffices for both orders in [leading loop (4)](leading-loop.md). The same applies on the path of $b$.

If the two sources have equal parity the two prescriptions coincide and work on the entire circuit. At the two pins of either face the path picks the reading required to omit that face. Thus both Lie coefficients are correctly pinned there. When a pin is physically zero both readings are zero regardless of parity. For opposite parities we have $G_i(cba)=-H_i$ by the two-letter shuffle. The dual case was handled by leading loop §§1,5. For the disjoint case prescribe $\Phi^v$ through $j$ and $\Phi^r$ from $k$ on. Both pins on each edge are satisfied. To meet the global kernel we may set the remaining values to $\Phi^r$ and then correct on $j<i<k$. This is possible over the integers precisely when
$$
        \sum_{0<i\le j}(-1)^{i-v} K_i H_i
           \ \in\ {\rm span}_{\mathbb Z}\{K_i:j<i<k\}.           \tag{4}
$$
The prefix moments for the first face hold directly. For the second face they follow from the global kernel together with the suffix prescription, (3), and the row pin at its source. Use the same rule with the other leading order. Thus (4) is sufficient. Conversely the two prefix moments for $cab$ together with the pins imply (4) by subtraction, regardless of the choice of values away from the segment. We will realize the sufficient version.

## 4. Two displacement requirements

Use the primitive
$$
        Z_i^0=\sum_{m=v}^{i-1}(a_{p_{v\bmod2}(m)}-a_v)\Delta b_m,
        \qquad X_i(ab)=Z_i^0+z_i .
$$
Here $Z^0-Z_0^0$ is an old allowed motion, including when $v$ is at a join. It has zero increments on summing through any full reference tile. Put $Y_i^0=\sum_{m=t}^{i-1}(a_{p_{t\bmod2}(m)}-a_t)\Delta b_m$. Then $G_i(ab)$ can be set to $Z_i^0+Y_i^0$ plus an arbitrary constant by the starts. The four pins require just
$$
       z_r-z_v=-Z_r^0,\qquad z_h-z_t=Y_h^0,\qquad z_v=0.         \tag{5}
$$
The last condition is enforced by an overall constant shift. The column constant cancels $-z_t$ there. The increments in (2) are now $L_m=\Delta z_m$. At the first two pins where both roles meet the physical zero in different representatives the start conditions are consistent because both primitives have equal endpoint values.

For clarity a short segment means that the open interval $j<i<k$ has not already been handled by a full set of rank-fifteen columns. If there is a complete intervening block, all its strict interior columns are free. If an edge uses the first edge of a block and the other edge meets the far end of that block or lies beyond it, the interval contains the strict interior columns of the middle tiles, and similarly at the other end. Even after losing the first and last tile, every missing unit mask is a difference of two intact masks. Their internal differences supply all of $\mathbb Z^{15}$. In these full-span cases use any solution to (5): the strict interior values on the two edges are independent by property 2, and the join values can all be set equal. When both row positions are joins $Z_r^0$ vanishes automatically, and the same holds for $Y_h^0$ when both column positions are joins.

In the other cases the two edges lie in one block or two consecutive blocks. We can make the expression on the left of (4) zero, or instead the corresponding sum on the suffix $i\ge k$ zero. The latter suffices by (3). Here are the details.

1. To modify only the later edge use one of the directions in property 3 with earlier signed sum zero. Put independent amounts of that direction at each required strict reference position. For edges in consecutive blocks, the earlier block receives zero in full. For two edges in the same block the modification in that block starts after $j$. On all earlier complete blocks the weighted coefficients sum to zero. Consequently $H$ returns to zero at their end, by (2). The pairing in (4) accumulated on these complete blocks is zero as well. Indeed summation by parts gives a signed sum of the reference values of $r_{p_0(m)}-r_{p_1(m)}$ against $l_m^c\Delta z_m$, with a possible common sign and a boundary term proportional to the terminal $H$ which is zero. Thus contributions from earlier copies cancel with the same signed sum. Until vertex $j$ there is no further change to $H$. This proves (4). The reflected argument works when modifying only the earlier edge and the later signed sum is zero.
2. Within one block other than the first or last, either choice is available. If just one edge touches a join, modify the other. If both do, the interval was already full-span. In the first block a later modification is available. If that later edge touches the join at the end of the block, choose a join direction with $R_1w$ the desired integer as well as a strict interior direction. There is no earlier join change, and the other nonzero joins are all later. In the last block use the reverse choice, using $R_{10}$ if needed.
3. On consecutive blocks numbered $u,u+1$ with $1\le u\le8$ both choices are available. In a short segment only the common join can be touched, and at most one edge touches it because the edges are disjoint. Modify the other edge. On blocks $0,1$ modify the later edge. If it touches their common join the other edge ends strictly earlier, so the join direction with prescribed $R_1w$ works as before. On blocks $9,10$ modify the earlier edge with the reflected rule.

This gives both independent displacement values in (5), using either the row and column of the later edge, or those of the earlier one with the two signs changed. When using a join direction, the only nonzero value in the protected range could be at the common join itself. In the indicated cases this join is strictly outside that range. The construction depends only on the ordinary pair and its two input coordinates. It works for all $c$ together. The subsequent interior solve (4) is a third-layer coefficient involving $c$, so can use its own solution for each $c$.

## 5. Conclusion and boundary

All prescribed moments (4) of leading loop are now available for the indicated ordinary directions. They use the actual shared lower choices, including the dual-pair primitive. Corrections of different third-order supports can be made separately. The first- and second-layer laws, closure and double-loop orders remain valid. In particular the $524$ failures in the old binary moment probe do not extend to this enlarged construction.

For the single-loop term, (3) of leading loop applies to orders with the two outside letters on the two faces at the comparison vertex, and the inside letters on the remaining ordinary face and the loop. There is no claim here that this accounts for a basis of the fourth Lie component. In particular the orders having the extra ordinary letter at an end and the choices of third-order motions among three ordinary faces need further work. Four ordinary occurrences also remain. This is a local progress result, not a proof of (L) at class four.

[DATA] [Checker](check_outer_copies.py) verifies the signed and join identities, the two-block minors, one-sided choices of directions, global and partial pairings, and the group path. It passed 238 one-sided choices including repeated sampling, 20 global and 200 partial moment tests, and 28,644 matrix steps in 12 complete closures at moduli $2,3,4,5,8,9$. The coverage of all placements of prescribed edges is by the case argument, not enumeration of all matrix assignments.

