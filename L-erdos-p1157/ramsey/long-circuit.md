# An odd circuit and a simplex in nilpotency class three

[PROOF modulo partite removal, provisional hand proof. See also the independent derivation of the mixed terms in the peer [review](../third-circuit-review.md).] The first three-face failures are in [third cycle](third-cycle.md). The target is the analogue of [seven cycle §§1–4](../seven-cycle.md) with a fixed longer odd length. Indices run from $0$ to $n-1$, with $n$ the length. The two directions of each edge are tested, together with the loop $(0,0)$. A face is written $e=(s_e,t_e)$, with $X_{s_e}$ the row and $Y_{t_e}$ the column. Faces different from the loop are called ordinary. All vector and tensor identities for the construction are over the integers.

**Statement.** For every $\delta>0$ there is $c(\delta)>0$ with the following property. In every finite group of class at most three there is a joint law of $(X_i,Y_i)_{i\in\mathbb Z/n}$ for $n=465$, independent of the tests, such that each
$$
          (X_i,Y_{i+1},X_{i+1},Y_i)
$$
has exactly the law $(x,y,xg,yg)$ for independent uniform $x,y,g$. Given one cell set per face whose common intersection has density at least $\delta$ in $G^2$, the probability that all $931$ readings $(X_{s_e},Y_{t_e})$ belong to their respective sets is at least $c(\delta)$. The intermediate diagonal cells need not pass the tests. Section 9 gives the comparison consequence.

## 1. Binary rows and the alternating moment

Take the 31 binary coefficient rows $b_j$ from [third cycle §5](third-cycle.md) and put $b_{31}=b_0=0$. Concatenate 15 paths, each of 31 edges, with rows
$$
                          r_{31h+j}=\lambda_h\otimes b_j .
$$
Here the $\lambda_h$ are all 15 nonzero binary vectors of length four in alternating order of odd and even weights, starting odd. Thus $n=465$, and $r_0=r_n=0$. The vertices at the joins are distinct formal vertices sharing only their first-layer coefficient. Never equate their full lifts. For $0\le i<n$ write
$$
             d_i=r_{i+1}-r_i,\qquad l_i=r_{i+1}+r_i,\qquad
             K_i=l_i-l_{i-1}\quad(1\le i<n).
$$
All $d_i$ are distinct nonzero modulo two, since a nonzero binary tensor of rank one determines both factors. In particular each step has a coordinate occurring in exactly one of its endpoint rows and every two different edge sums $l_i$ differ modulo two.

Within each tile the adjacent pair of rows has equal joint bit counts through degree three on reversing the pair. This survives replication and zero padding. Therefore for arbitrary direction vectors $a,b,c$ of length 20
$$
  \sum d_i^b=0,\quad\sum l_i^a d_i^b=0,\quad
                    \sum l_i^a l_i^c d_i^b=0                     \tag{1}
$$
both in each tile and globally. Superscripts denote evaluation on a direction. Define the symmetric matrix in $a,c$ (with parameter $b$)
$$
       M_i(a,c)=\sum_{j<i}(l_j^a-l_i^a)(l_j^c-l_i^c)d_j^b .
$$
Only the current tile contributes to $M_i$ by (1). Thus
$$
       P_0=0,\qquad P_{i+1}=-M_i-P_i,\qquad P_n=0.               \tag{2}
$$
Indeed the final alternating sum of the 15 copies of the same trilinear tensor is zero since $\sum_h(-1)^h\lambda_h^{\otimes 3}=0$. Each coordinate is the alternating sum over the subsets of four letters containing a given nonempty subset of size at most three. This uses the odd length of each tile.

## 2. Extra layer-two coordinates

Let $G$ be any finite group of class at most three, $D=G'$ abelian, $E=\gamma_3G$ central. A parameter comprises $t\in G^{20}$, $z\in D^k$ and $w\in E^{n-1}$. Map the $z$ coordinates to $z_i\in D$, $1\le i<n$, by a fixed integral matrix whose columns generate the kernel of
$$
     (q_1,\dots,q_{n-1})\longmapsto\sum_{i=1}^{n-1}K_i q_i
$$
over $\mathbb Z$. Set $z_0=w_0=1$, and take
$$
    R_i=\left(\prod_{\nu=1}^{20} t_\nu^{r_{i\nu}}\right)z_i w_i,
    \quad C_0=1,\quad C_{i+1}=C_i R_{i+1}^{-1}R_i,\quad R_n=1.
$$
This closes exactly. As in third cycle §5, $C_n$ is the product of $R_i^{-1}R_{i+1}^{-1}R_iR_{i+1}$. The ordered part closes by the adjacent reversal counts in each tile. The $w$ do not enter. Inserting a fixed $z_i$ adds the central commutator with the projected difference $r_{i+1}-r_{i-1}=K_i$ (the earlier neighbour enters with opposite sign). Thus all the extra terms cancel by the kernel condition. Use $X_i=xR_i,\ Y_i=yC_i$. A step $R_i^{-1}R_{i+1}$ has uniform law on independent uniform parameters: one $t_\nu$ occurs exactly once with sign $\pm1$ in the two products together. Conditional on the parameters both starting translations are free.

## 3. Correction plan

Take one independent copy of the whole parameter for each face. Begin by multiplying copies in fixed order in each coordinate, using two additional outside starts $x_*,y_*$. Multiply the first start by inverse ordered row products of the face's own $t$ at $r_{s_e}$ and the second by the positive products at $r_{t_e}$. In the first layer, the coefficient of face $e$ along direction $a$ is therefore $r_i^a-r_{s_e}^a$ in $X_i$ and $r_{t_e}^a-r_i^a$ in $Y_i$. We want each face to omit its own copy, by higher corrections.

In layer two one can add arbitrary constants to the starts, and the motions $(q_i,-q_i)$ to the vertices with $q_0=0,\ \sum K_i q_i=0$, times any elementary commutator or layer-two input. In the top layer one can add arbitrary constants to the starts and arbitrary opposite motions at every nonzero vertex. The corresponding parameters have the same size as the input copies, which is essential for the root count.

The ordering convention at the two higher layers is by **support of faces**, with the two exterior starts not counted. Ordinary two-face layer-two corrections need only hit at most four specified vertices. At any vertex hit in both roles the sum of the two targets must agree, a condition automatic for a reversed pair by the matched label. There is then ample room to restore the kernel equation away from the specified vertices. The loop paired with an ordinary face needs a special choice in §4. For a triple with no loop hitting two vertices in both roles, the adjacent compatibility requires the common right factor proved in §7. The only possible distant comparison involves the loop and two ordinary faces hitting some vertex $v$ as row and column. The loop also paired with both orientations of one edge can hit both ends, but the comparison across that edge is automatic. This leaves just one distant comparison per such triple.

## 4. The mixed coefficient with the loop in the middle

For the three distinct faces use letters $a$ at ordinary face $e$, $b$ at the loop, and $c$ at ordinary face $f$, in arbitrary single coordinate directions. Work in the noncommuting expansion to degree three, using $1+a,1+b,1+c$ for the letters. Put
$$
        J_i^e(a,b)=[ab]X_i,\quad
        h_i^e(a,b)=\sum_{j<i}(l_j^a-l_e^a)d_j^b,\quad
        l_e=r_{s_e}+r_{t_e}.
$$
The coefficient of $ab$ in $X_i+Y_i$ is $h_i^e$, by (5) of third cycle and the loop omission. Thus $J_0^e=J_n^e=J_{s_e}^e=0$ and $J_{t_e}^e=h_{t_e}^e$. Also $[bc]X_i=(r_i^c-r_{s_f}^c)r_i^b-J_i^f(c,b)$ by the coefficient shuffle identity for group words.

Define $P_v^e(a;c)=\sum_{1\le i<v} K_i^c J_i^e(a,b)$. Require
$$
                   P_{s_e}^e(a;c)=P_{s_e}(a,c),\qquad P_n^e=0.    \tag{3}
$$
These are compatible with the pins. The first target lies in the span of $K_i$ with $1\le i<s_e$ in the $c$ coordinate by (2). For $t_e=s_e-1$ the last column $K_{s_e-1}$ is already pinned: the part of $-M_{s_e-1}$ along it is exactly $h_{s_e-1}^e$ modulo the span of earlier columns. Likewise on the suffix use $M_i=-\sum_{j>i}(l_j^a-l_i^a)(l_j^c-l_i^c)d_j^b$ by (1), and the terminal value zero. For the two faces on the last edge use the representatives $(n-1,n)$ and $(n,n-1)$, whereas the first edge uses $(0,1)$ and $(1,0)$. In particular the row of the incoming wrap from vertex zero to $n-1$ must use $s_e=n$ when locating the pin. The global vertex is unchanged. More explicitly, a solution for the face with row $s=s_e$ is $J_s=0$ and
$$
 J_i=
 \begin{cases}
  -\sum_{j=i}^{s-1}(-1)^{s-j}h_i^{(j,j+1)}(a,b)&(i<s),\\
   \sum_{j=s}^{i-1}(-1)^{s-j}h_i^{(j,j+1)}(a,b)&(i>s).
 \end{cases}
$$
In the second line $h_i^{(j,j+1)}=-\sum_{m\ge i}(l_m^a-l_j^a)d_m^b$ by (1). The formula follows by expanding $l_m^c-l_j^c$ in the consecutive $K_i^c$ in (2), and also shows the two neighbouring pins directly. These statements require only integer linear combinations, without divisibility. See also the shorter expression in [peer review (1)](../third-circuit-review.md), obtained by telescoping the alternating sums of adjacent rows. The raw sequence of $J_i^e$ has $\sum K_i J_i^e=0$ because before the extra motions the reading is a polynomial of degree at most two in the bits of $r_i$ (and zero at $i=0$); the two neighbour sums cancel by the reversal counts. Therefore changes to achieve (3) are among the allowed motions in §2.

Suppose $e$ leaves $v$ and $f$ enters it. At a cut $v$ write $F_v=[abc](X_v+Y_v)$. Direct expansion from (5) of third cycle gives
$$
 \begin{split}
 F_v=\sum_{i<v}\big[
   (l_i^a-l_e^a)((r_i^c-r_{s_f}^c)d_i^b-(J_{i+1}^f-J_i^f))
       +(J_{i+1}^e+J_i^e-h_i^e)d_i^c\big].
 \end{split}
$$
Summing by parts gives
$$
 F_v=P_v^e(a;c)+P_v^f(c;a)
       -(l_{v-1}^a-l_e^a)h_v^f+
                  \sum_{i<v}(l_i^a-l_e^a)(l_i^c-l_f^c)d_i^b .
$$
Here $J_v^e=0$ and $J_v^f=h_v^f$. Move the incoming partial sum to $s_f$ using the pin there and the pin at $v$. The result is
$$
                F_v=P_{s_e}(a,c)+P_{s_f}(c,a)+M_{\min(v,s_f)}(a,c)
$$
when the edge does not wrap. At the wrap take vertices $0,n$ with the common value in (2) and use the index $n-1$ for the last edge. Thus $F_v=0$ by (2).

## 5. Overview of the last coordinate

For distinct letters the top multilinear term has two Lie coordinates. Once the coefficient with loop in the middle is zero, the remaining obstruction is a multiple of $[[a,c],b]$. Vary the layer-two correction of the pair $e,f$ by $q_i[a,c]$ at the row and the negative at the column, zero at all vertices of those faces. Include $q_0$ by opposite start shifts. Its effect on $[acb](X_v+Y_v)$ is the pairing with the sum of $(q_i+q_{i+1})d_i^b$ for $i<v$. In the interior this uses columns $K_i$ and at zero $d_0$. On a short prefix the accessible span is all $r_1,\ldots,r_v$ unless $v-1$ is pinned, when it is $r_1,\ldots,r_{v-1}$ (if zero itself is pinned check separately). The details of this inclusion, the reversal and the kernel adjustment are in §6.

## 6. Resolving the two ordinary faces

Here and below the explicit order of the four-bit masks in §1 is
$$
          13,3,7,15,4,9,14,6,11,10,1,12,8,5,2 .
$$
The first four and last four are each unimodular in four dimensions. In the 31-cycle the five rows $b_{i+1}-b_{i-1}$ for $1\le i\le5$ are unimodular in five dimensions. Thus columns $K_i$ strictly inside just the first four tiles, or just the last four, span $\mathbb Z^{20}$. This also works for a correction away from a few prescribed vertices: the first four and last four are disjoint, and the prescribed vertices for an ordinary pair lie in two edges. In general, on deleting the interiors of any two tiles at least thirteen of the fifteen different masks remain. All unit masks that remain are available, and a missing unit mask is the difference of two remaining masks differing in that bit: the seven disjoint nonzero pairs in that direction cannot all have been hit. A single edge meets the strict interior of at most one tile. Therefore we can always restore the total kernel condition away from two edges.

Fix $e$ leaving $v$ and $f$ entering $v$, and take a nonzero vertex with $1\le v\le n/2$ first. Let $a,c$ correspond to these faces in that order. Write
$$
 Z_i=[ac]X_i,\quad G_i=[ac](X_i+Y_i),\quad
 G_i=-\sum_{j=i}^{v-1}(l_j^a-l_e^a)d_j^c\quad (i\le v).
$$
Indeed $G_v=0$ by the two layer-two omissions. We have $Z_v=0$. Expanding (5) of third cycle with $b$ last, and summing the term containing $J^f$ by parts, gives
$$
\begin{split}
 [acb](X_v+Y_v)
   &=(l_f^a-l_e^a)h_v^f(c,b)-P_{s_f}(c,a)\\
   &\quad+\sum_{i<v}
     \left(Z_{i+1}+Z_i-G_i-(l_i^a-l_e^a)(r_{i+1}^c-r_{s_f}^c)\right)d_i^b .
                                                               \tag{4}
\end{split}
$$
In the first line we used $J_v^f=h_v^f$, the zero at $s_f$, and (3). In particular all dependence on the loop direction $b$ is through the differences $d_i^b$ with $i<v$. When $s_f=v+1$ the term $P_{v+1}$ uses $M_v$, which still involves only $i<v$.

If the vertex $v-1$ belongs to either face, the coefficient of $d_{v-1}^b$ in (4) is zero. Here are the details.

* For the first line, if $s_f=v-1$ then $l_f=l_{v-1}$, so $h_v^f$ has zero last coefficient and $P_{v-1}$ has none. Otherwise $s_f=v+1$ and $e$ goes to $v-1$. Then $l_e=l_{v-1}$. The last coefficient in the first product is $(l_v^a-l_{v-1}^a)(l_{v-1}^c-l_v^c)$, which cancels the last coefficient from $-P_{v+1}=M_v+P_v$.
* For the last summand, if $e$ goes to $v-1$, we have $Z_{v-1}=G_{v-1}$ by the column omission there and $l_{v-1}=l_e$. Otherwise $f$ starts at $v-1$, so $Z_{v-1}=0$ and $-G_{v-1}=(l_{v-1}^a-l_e^a)d_{v-1}^c$, cancelling the last product.

Now vary $Z_i$ by an integer $q_i$ by adding the corresponding power of the commutator of $a,c$ to $X_i$ and its negative to $Y_i$ in layer two. Leave $q_i=0$ at the vertices of the two faces. This respects the pins. Such a change uses opposite start motions of size $q_0$ and motions of size $q_i-q_0$ on $R_i$. Thus it is available if
$$
               \sum_{i=0}^{n-1} (l_i-l_{i-1}) q_i=0,               \tag{5}
$$
using cyclic subscripts. Its effect on (4) is
$$
             q_0 d_0^b + \sum_{i=1}^{v-1}q_i(d_{i-1}^b+d_i^b).
$$
Without a pin at $v-1$, these columns generate all of $d_0,\dots,d_{v-1}$ over the integers by successive subtraction. With that pin they generate all of $d_0,\dots,d_{v-2}$. This includes $v=1$, where if zero is pinned the residual is already zero. There are no earlier pins in this interval. Hence (4) can be killed for **all** $b$ with one choice of $q$ per $a,c$. Restore (5) using the last four tiles, which are disjoint from this prefix and its incident edges. These changes do not affect (3) or the coefficient with $b$ in the middle: a change involving $a,c$ together can affect a multilinear top word only with these letters consecutive.

For $v>n/2$ traverse the circuit in reverse from zero. The new $d_i,l_i$ are $-d_{n-i-1},l_{n-i-1}$ respectively. The new $M_i$ is $M_{n-i-1}$ by (1), and the sequence in (2) becomes $P_{n-i}$. For a face with row $s_e$, the reversed partial sum at its row equals the old sum through index $s_e$ since the full sum is zero. This is the old sum strictly before $s_e$ as $J_{s_e}^e=0$. The reversed $h$ at a vertex is the original $h$ there by (1). Thus (3) and (4) apply in that orientation, now restoring (5) on the original first four tiles. A reversed pair of ordinary faces can produce two nonzero comparison vertices. Use the correction for just one: the two comparisons agree by the adjacent compatibility in §7. When one end is zero the other comparison already follows from the same compatibility.

## 7. Why the layer corrections suffice

Work first in words of class at most three. Regard the outside starts and the basic $t$ letters as having weight one. Realize each formal letter of weight two by a commutator of fresh letters, and each letter of weight three by a triple commutator of fresh letters for the coefficient calculation. Equivalently use independent formal inputs in the indicated filtration levels. In an actual group arbitrary elements of $D,E$ are allowed because these subgroups are generated by the corresponding commutators and any weight-two input appears only linearly and in commutators with weight-one inputs through weight three.

We give the bookkeeping more explicitly. In class three one may collect a word by commuting letters into a fixed order, then collecting weight-two errors and finally central weight-three errors. Commuting a weight-two term past a letter introduces one central commutator. The weight-two terms commute with one another. Consequently if a reading already omits its prohibited input modulo weight $j$, the change on erasing that input is in weight $j$. Modulo the next weight, it is a sum of integral commutator expressions of total weight $j$ involving that input. This can be seen by collecting in the same fixed order before and after erasure, taking commutators at weight two in a fixed orientation. At weight three antisymmetry and the Jacobi identity follow from centrality of triple commutators and the group commutator identities. In particular there are at most two generators involving three distinct letters once each. The expansions of $[[a,b],c]$ and $[[a,c],b]$ have coefficients $(1,0),(0,1)$ at $abc,acb$ respectively, with commutators taken as $x^{-1}y^{-1}xy$. Hence these two coefficients detect zero in this component over the integers. No rational division is involved. At weight two the coefficient of $ab$ similarly gives the corresponding integer commutator coefficient. The product expansions used here substitute $1+a$ and its truncated inverse for a letter and its inverse. Any commutator of weight greater than three contributes nothing through degree three.

At the second layer, for a term with just one face in its support, use the two starts to correct the row and column of that face. This includes all effects of its own $z$ coordinates. For support on two distinct faces, a specified row needs the same correction at all its occurrences, and likewise for a column. Write the corrections as $u+q_i$ on rows, $v-q_i$ on columns, with $q_0=0$ and extra coordinates from §2. At a vertex hit in both roles this prescribes $u+v$. Two such vertices for a pair of faces require a reversal. In that case the products $X_iY_{i+1}^{-1}$ and $X_{i+1}Y_i^{-1}$ agree by (2) of third cycle, and at orders below the one under consideration each already omits the variable of its own face. Thus the mixed nonlinear contributions vanish and the prescribed sums agree. Choose $u,v$ and the pinned motions accordingly. At a zero vertex that is hit, the corresponding start correction is prescribed. Restore the total kernel condition at the unpinned vertices as in §6. For a loop and an ordinary face use §4 instead. The loop itself needs no start motions involving its variables, since its original two starts omit them. Pair corrections of §6 are made before proceeding to weight three.

At the third layer the same prescription works without the kernel constraint. Singletons include any $w$ readings from a single face, and use only start translations. If two vertices are hit in both roles we must check equality of the two prescribed sums. For support on two faces the reversal argument applies exactly as above. For support on three faces with two reversed faces it also applies at the ends of that edge: on each side of the label equality the proper-degree expressions omit the variable of the corresponding face.

Here is the remaining adjacent case, which needs more than the equality of labels alone. Suppose faces of a triple cover both roles at the two ends of an edge, including one direction of that edge but without the reverse. Relabel the direction as $(i,j)$ with variable $b$. The opposite row $X_j$ omits a second face variable $c$ through degree two, and the opposite column $Y_i$ omits the third variable $a$ through degree two. Restrict to these three letters for the mixed coefficient, setting other inputs to identity. The matched label $X_jY_i^{-1}$ is independent of $b$ through degree two by its equal reading $X_iY_j^{-1}$. Consequently through degree two
$$
             X_j(a,b)=X_j(a,0)D(b),\qquad
             Y_i(b,c)=Y_i(0,c)D(b)
$$
with the same right factor. Indeed their right increments agree and depend respectively only on $a,b$ and $b,c$. Using the products on the right as representatives in degree three creates no $abc$-support term in either input, since each uses only two letters. The common factor cancels exactly in the label. On the other side both proper-degree readings omit $b$, so they too introduce no mixed nonlinear label term. Thus equality of labels implies equality of the required sums. The argument is for the full three-letter component, independent of the order of the letters.

Two distinct vertices covered in both roles by three faces must share one of those faces unless one of the vertices is the loop with its own face. This follows by counting the four needed incidences. In the remaining case use §§4,6. At $X_v$ and $Y_v$ the lower terms each omit at least one of the three letters, so the component containing all three is exactly the additional weight-three commutator part there. The two coefficients computed detect its sum. These verifications suffice for every support, including when both a loop and a reversed pair occur. The available top motions are independent at every nonzero vertex, so all specified omissions can now be imposed.

## 8. The parameter law and the simplex count

The parameter space is $\mathcal T=G^{20}\times D^k\times E^{n-1}$, with independent uniform inputs. Order the coordinates of the resulting parameter and the starts by the following layers:
1. the projections of $t,x,y$ to $G/D$,
2. their remaining components modulo $E$ and the projections of $z$ to $D/E$,
3. the remaining central components of $t,x,y,z$ and all $w$.

The $t$ output is the ordered product of the face copies. The $z$ output is their componentwise sum plus the mixed weight-two corrections depending only on the first layer modulo $E$. No singleton involving the input $z$ itself was corrected by changing this sum. The $w$ output is the componentwise sum plus the mixed top corrections, which do not use input $w$ since any term involving such an input has support on that single face. Likewise changes of the two starts are by products of the face variables and higher corrections. On each layer and for fixed lower coordinates, recover a missing face parameter from the output parameter and the other face parameters, in order $t,z,w$ within that layer. The linear part in the missing coordinate is identity: in the central layer even changes of the weight-two corrections by central shifts do not change any commutator. With the outside starts free their current components are recovered last by translating back. Corrections can involve the outside starts only in strictly higher weight than their occurrence in the correction. Equivalently, perform this argument one central quotient at a time with fixed set sections. None of the extensions need split.

Thus for fixed outside starts, the root condition that the corrected parameter is identity uniquely determines any missing face copy from the rest. With uniform outside starts, the output starts and parameter are independent uniform, also jointly with all but one face input. At the root all $X_i,Y_i$ agree with their respective starts. Each of the $2n+1$ required cells now omits its own variable. The argument of [seven cycle §4](../seven-cycle.md) applies with $|\mathcal T|$ vertices per part: there are $|\mathcal T|^{2n}$ roots for each fixed exterior, no two sharing a face. Their expected successful fraction is the common density of the desired set of cells (or the density of the intersection of different tests). At least half that density of exteriors have at least half the density of successful roots. Apply [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6) on each such exterior, using a total deletion bound strictly less than the fraction of successful roots. Averaging proves a positive simultaneous probability, uniform in the finite group, using the correction argument above.

## 9. Comparison at an arbitrary step

[PROOF modulo §§1–8] The family of all finite groups of class at most three satisfies (L) of [adjacent transfer §1](../adjacent-transfer.md). In detail, suppose the absolute mean at the uniform step goes to zero. A failure at a moving step reduces to failure at the identity by absorbing the step on the right of the shifted readings. Choose a fixed $\alpha>0$ with identity violation exceeding $\alpha$ in absolute value on a set of density bounded below. Set $\eta=\alpha/(100n)$. By uniform tightness and uniform continuity, pass to a subset of density bounded below on which the two matched readings can be replaced by constants in each term with error at most $\eta$ uniformly in the remaining input. Write $U,V$ for the resulting two one-cell functions of the crossed readings. Then $|U+V|\ge\alpha-2\eta$ on this subset.

Apply the statement at the start of this note with this same subset at every face. With probability bounded below all specified readings pass. For both orientations of each edge the original test has absolute value at most $\eta$ with probability tending to one by its step law. Thus some sample passes all these requirements. With $D_i=(X_i,Y_i)$, this gives
$$
     |U(D_i)+V(D_{i+1})|,\quad |U(D_{i+1})+V(D_i)|\le 3\eta.
$$
Add and alternate around the odd circuit. This yields $2|(U+V)(D_0)|\le 6n\eta$, a contradiction. This argument uses the additive separation of the two crossed readings.

[COROLLARY modulo the peer transfers] By [adjacent transfer §§3–5](../adjacent-transfer.md), this gives vanishing mean squared conditional colour bias on the base cells for full Latin lifts of such groups whenever the monochromatic matched-square probability tends to zero. The same comparison persists under bounded products of independent uniform subgroup steps with the stated domination hypothesis there. Applying [third layer §§2–3](../third-layer.md) at $k=4$ on the joint image through degree seven and [coset cycles §§6–7](../coset-cycles.md), the sufficient hypothesis at each of $p=2,3$ for a uniform strict half gap with cubic supersaturation on group tables now reads
$$
      \text{some bounded-index subgroup }P\text{ of a Sylow }p
      \text{-subgroup has bounded generator number for }\gamma_4P/\gamma_5P .
$$
Indeed the lower central quotient passes onto the corresponding quotient in the image. The matrix-image argument gives class at most three after another bounded-index change, and intersection with any subgroup preserves that class and index bound. This supplies both comparisons required by the two-prime argument. It gives the two-colour cubic theorem at one prescribed matching direction. The comparison alone does not give the positive-density square theorem, and the Sylow hypothesis has not been removed. See also [peer review §5](../third-circuit-review.md).


## 10. Matrix model and tests

[DATA] [Integer tests](check_long_circuit.py) checked the spanning minors, all pairs of discarded tiles, the signed outer tensor, reversal of the pinned formula, the kernel and prefix identities, and the two mixed expansions. The latter tests took two independent triples of dense integer direction vectors and all relevant cuts in both traversals, with 932 pin sequences and 3,712 mixed triples.

The [matrix experiment](check_circuit_parameters.py) implements a separate additive-coordinate version on $UT_4(\mathbb Z/q)$, at $q=2,3,4,5,8,9$. It uses the same $465$ vertices. It keeps first-superdiagonal parameters in three lists of length 20. For each of entries 13 and 24 take an independent kernel vector, and for entry 14 an unrestricted list, all zero at vertex zero. These give the increments of $X_i$ from $X_0$ in matrix coordinates. The column sequence follows from the actual group equation. This choice absorbs the ordered-product lifts into the auxiliary motions. Indeed the entries of the unshifted ordered product at 13 and 24 are polynomials of degree at most two in the vertex bits, hence pairing with $K$ gives zero by the reversal counts. The pivot block is unimodular, so in these models the integral generators reach the entire kernel modulo $q$. Free central shifts absorb the top entries.

For three or four active face inputs, set the others to identity. Compute the mixed middle entries and the corrections at ordinary pairs for both orders with loop first or last, using unit increments in the short prefix. Extract the terms at entry 14 by subset differences. At every vertex prescribed in both roles check agreement of the required sums, then choose the shifts. Multiply matrices along the entire resulting path. Suppressing each active face in turn tests literal omission. Recover the missing parameter for the original target and for zero, using the same fixed outside starts. The tests include reversals, adjacent triples without a reversal, both representative choices at the wrap, the middle cut and a tile join. On reversing a cut the kernel-restoring columns must also be reversed.

The runs passed 690 closures, 320,850 matched identities, 1,116 ordinary-pair adjustments, 780 comparisons on triples, 228 active-face omissions, 66 original-parameter recoveries and 66 completions to the zero parameter. These counts include intermediate evaluations in the recovery test. They do not enumerate all supports, test arbitrary groups, or check the removal or spectral inputs.

