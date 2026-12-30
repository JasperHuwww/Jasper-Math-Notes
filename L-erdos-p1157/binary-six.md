# Six-cell binary relations at arbitrary positive density

[PROOF, provisional hand proof, 2026-12-29] We use [matched paths (2)](matched-paths.md) and ordinary graph triangle removal. The actual positions here are the **ends**, and the intermediate positions can be missing. See also [long dispersion §2](long-dispersion.md) for a restriction on the intermediate positions. The transitive-triple obstruction for high angles at half density was previously obtained in [octahedron angles §3](ramsey/octahedron-angles.md). The argument here works at arbitrary positive density even with a single subcubic box direction and yields an endpoint test for arbitrary small relations. See [binary prices](binary-prices.md) for a simultaneous inequality for parity cuts and [signed six](signed-six-spectrum.md) for a separate spectral criterion over the integers.

## 1. Statement

Let $E\subset X\times Y\times Z$ be partial Latin of order $n$, with $|E|\ge\delta n^2$ and $\min(C_X,C_Y,C_Z)=o(n^3)$. Fix $X$ as the prescribed boundary part. Use the grid notation of [matched paths](matched-paths.md), writing positions in $Y,Z$ order in this note. Thus for $t\in\operatorname{dom} P_x$ and $d\in\operatorname{im}P_x$ the letter $x$ sends the position $(t,d)$ to
$$
                      V_x(t,d)=(P_x^{-1}d,P_xt).
$$
This operation is an involution. Let $U$ be any set of at least $\delta_0n^2$ occupied $YZ$ positions. For **every** fixed $K$, let $\mathcal R\subset U\times U$ be an arbitrary relation of size at most $K n^3$. There are at least $c(\delta_0)n^4$ tuples $(x,b,t,d)$ with
$$
       V_x(t,d),V_b(t,d)\in U,\qquad
                   (V_x(t,d),V_b(t,d))\notin\mathcal R .           \tag{1}
$$
The lower constant is independent of $K$. One can require all four steps of the two matchings to come from cells above $U$ as well.

Consequently there are $\Omega_{\delta_0}(n^4)$ different six-sets of actual cells above $U$ on exactly ten vertices with incidence-vector sum modulo two equal to $\mathbf e_h+\mathbf e_j$ at two distinct vertices of $X$. There is an $\Omega_{\delta_0}(n^2)$ cell-disjoint packing for each prescribed boundary part. This gives length six in characteristic two. A signed relation of length six in the free abelian group with just the two boundary terms requires a different support. Sections 9–13 give the metric consequences, including a strict gain for normalized Hamming distance at fixed separation.

## 2. A transfer for arbitrary marks on single moves

Allow arbitrary zero-one marks $D_x(t,d)$ on defined moves, regardless of occupancy of either grid point. Set the marks to zero on undefined moves. Suppose along a subsequence
$$
 \sum_{x,t,d=P_xt}\sum_{u,v}
           D_x(t,v)D_x(u,v)D_x(u,d)\ge\alpha n^4                 \tag{2}
$$
for fixed $\alpha>0$. Then for every fixed $\tau>0$ the number of $(x,b,u,v)$ with
$$
   D_x(u,v)D_b(u,v)=1,\qquad m(V_x(u,v),V_b(u,v))<\tau n          \tag{3}
$$
is at least $c_\alpha n^4$ for large orders. Here $m$ is the full grid codegree. The particular names of the free grid coordinates in (3) have no significance.

Indeed fix $u,v$. Each summand in (2) gives an edge-disjoint triangle on the three vertices $x,t,d$ by Latin uniqueness. Use just the three projections of this list as the edges of a tripartite graph. Triangle removal, first restricting to $u,v$ with at least $\alpha n^2/2$ witnesses, gives $\Omega_\alpha(n^5)$ choices in total of $(u,v,b,t,d)$ lying in all three projections. Recover the old $x$ at $t,d$ from that face. We have
$$
 \begin{split}
       &D_x(t,v)D_x(u,v)D_x(u,d)=1,\qquad d=P_xt,\\
       &D_b(t,v)D_b(u,v)D_b(u,d)=1 .
 \end{split}                                                     \tag{4}
$$
The second line follows because the face $b,t$ already imposes the first two factors and $b,d$ imposes the last two. The edge $t,d$ recovers a genuine diagonal. In particular $t,u$ are common inputs, and $d,v$ common outputs, of $x,b$.

The three positions $(t,v),(u,v),(u,d)$ in (4) cannot all have codegree at least $\tau n$ except on $o_\tau(n^5)$ choices. This is exactly the three-step walk around the real diagonal in [matched paths (2)](matched-paths.md), using the matching at $x$. If one has smaller codegree, that marked two-move path leaves at most $n$ choices, since $d=P_xt$. Thus (3) follows. This argument uses neither mixing of the marks nor a conditional independence of the two letters.

In particular, on any such marked list satisfying (2), any $Kn^3$ ordered pairs of grid points miss at least $c_\alpha n^4/2$ marked paths. In (3) choose $\tau$ with $K\tau<c_\alpha/2$. This gives the last bound directly by summing the codegree over the proposed pairs.

## 3. Supplying the marked corners

Take the subtable above $U$ and work wholly in it. The subcubic assumption persists. When testing the ambient codegree in §2, extend the marks by zero to the whole table. Thus require both arms in that subtable and $V_x(t,d)\in U$. The diagonal in (2) may still be restricted to the subtable when supplying witnesses. To verify (2), at an actual cell $(x,t,d)$ choose $c,r$ such that
$$
      c\in\operatorname{dom} P_x,\quad r\in\operatorname{im} P_x,
                \qquad (c,d),(c,r),(t,r)\in U                    \tag{5}
$$
using just these restricted matchings. Set $u=P_x^{-1}r,\ v=P_xc$. The three marks are exactly those in (2).

There are $\Omega_{\delta_0}(n^4)$ choices. Here is a justification using only ordinary graph regularity, as in [long dispersion §2](long-dispersion.md). Apply the tripartite regularity lemma to the three restricted shadows with accuracy $\epsilon\ll\delta_0$. Delete exceptional vertices, irregular pairs and pairs of density below $\delta_0/10$. Each deleted shadow edge costs at most one actual cell. In every remaining regular triple discard the pairs whose common neighbourhood in the third part is smaller than $(\delta_0/10-\epsilon)^2$ of that cluster. These cost $O(\epsilon n^2)$ further cells in total, by applying the two degree estimates in succession. A regular triple with three linear cluster sizes retains $\Omega_{\delta_0}(n^2)$ actual cells. For each of these the choices of $c$ at $x,d$ and of $r$ at $x,t$ are linear, and regularity of the $YZ$ pair gives a positive density of edges $(c,r)$ between them. The estimates use the original restricted shadows for the choices of neighbours. This proves (5) with the required count. Applying §2 proves (1), with $m$ still allowed to count paths in the ambient table.

## 4. The boundary calculation

Take $\mathcal R$ in (1) to be all pairs of occupied positions with the same letter. Its size is at most $n^3$. With $V_x(t,d)=(c,r)$ and $V_b(t,d)=(y,s)$ we now have the cells
$$
 \begin{array}{lll}
       A=(x,t,r),&B=(b,t,s),&C=(x,c,d),\\
       D=(b,y,d),&E_1=(h,c,r),&E_2=(j,y,s)
 \end{array}                                                     \tag{6}
$$
and $h\ne j$. The conditions $x=b$, $t=c$ or $t=y$ each cost $O(n^3)$ choices. Indeed the last two give $d=P_xt$ or $d=P_bt$. All equalities among the three $Y$ positions or among the three $Z$ positions have now been excluded by Latin uniqueness. So have $h=x,j=b$. The condition $h=b$ costs $O(n^3)$ choices by fixing $x,t,d$, and $j=x$ by fixing $b,t,d$. Thus there are four different letters, three $Y$ positions and three $Z$ positions. The ordered records have bounded multiplicity per six-set by assigning its six roles.

Each vertex occurs twice apart from $h,j$, proving the binary claim. More precisely, writing $r_A$ for the incidence vector of a cell,
$$
      r_A-r_B+r_C-r_D-r_{E_1}+r_{E_2}
                  =2\mathbf e_x-2\mathbf e_b-\mathbf e_h+\mathbf e_j .       \tag{7}
$$
In the $YZ$ projection the six edges form one simple cycle. Alternation on this cycle is necessary to cancel those two parts in the integers, and gives exactly (7) up to sign. Thus this argument does **not** give the integer length-six relation of [binary labels §9](binary-labels.md). Nor does a witness give four edges on seven vertices. Its intersection graph consists of the triangles $A,C,E_1$ and $B,D,E_2$ with just the two further links $A,B$ and $C,D$. Any four of these vertices span at most four links, giving at least eight underlying vertices.

A fixed cell in one of $A,B,C,D$ leaves at most $n^2$ choices by fixing a letter and one grid coordinate. At $E_1$ fix $c,r$, choose $x$, recovering $t,d$, and choose $b$. The same holds at $E_2$. Greedy packing gives the stated cell-disjoint conclusion. A fixed number of orientations may be packed together by taking a sufficiently small fixed multiple in each round.

## 5. Low multiplicity of the actual tips

For a fixed triple $(h,t,d)$ let $m_0(h,t,d)$ count all $x$ with $V_x(t,d)$ an actual position of letter $h$. This is the triangle multiplicity at the three outer tips in the ambient table. For each prescribed $M$ the total count at $t,d$ over all $h$ is at most $n$, so there are at most $M$ values with $m_0\ge n/M$. We claim that in (6) **both** $m_0(h,t,d)$ and $m_0(j,t,d)$ may be required to be less than $n/M$, still with a constant independent of fixed $M$, for sufficiently large orders depending on $M$.

In fact the number of triples in (2) for the mark of §3 with the additional condition $m_0\ge n/M$ on each of the three positions is $o_M(n^4)$. If not, independently at every grid position select just one of its at most $M$ high letters, uniformly when the set is nonempty. Restrict its mark to moves whose endpoint has this selected letter. Repetitions among the three positions of (2) cost $O(n^3)$, since $x,t$ determine $d$ and a repetition fixes $u=t$ or $v=d$. Thus a positive fraction depending on $M$ of the alleged triples survive in expectation. But every pair of surviving moves at a common position now has endpoints with the same letter. This contradicts §2 with the relation of size at most $n^3$ from §4. This proves the claimed transitive-triple obstruction for high marks.

It follows that at least $c n^3$ single marked moves of §3 have low tips, with $c>0$ independent of fixed $M$. Indeed one low position costs at most $n$ triples in (2) at a specified slot. At each $(t,d)$ pair these low moves, obtaining at least $c^2 n^4$ ordered pairs in total. Those with the same letter at the two ends cost at most $n^4/M$ by the ambient multiplicity bound. Increase $M$ first if necessary. This proves the claim. One may even exclude any prescribed bounded list of second letters given $h,t,d$, by increasing $M$ relative to the list size. This argument on low tips is separate from the exclusion of arbitrary relations between the entire endpoints in §2.

When $N=o(n^3)$ a genuine triangle with any one of its three outer pairs occupied gives a four-set on at most seven vertices. Such triangles cost $O(N)$ since each four-set has boundedly many descriptions. Hence in this case all three outer pairs of each triangle in (6) may also be taken missing, losing $o(n^4)$ choices. In particular the two missing-tip triangles share the $t,d$ pair but have different remaining tips.

## 6. A six-error test for groups of exponent two

Give vertices values in an abelian group with a translation-invariant metric, negating an output label if needed, so that each cell sum lies within $\epsilon$ of zero. Suppose the $X$ values are separated by $\sigma>0$. If on the letters of a positive-density subtable the set of doubles has diameter at most $D$ with
$$
                          6\epsilon+D<\sigma ,                    \tag{8}
$$
then all three box counts are cubic. Indeed otherwise (7) within that subtable forces the distance from the value at $h$ to that at $j$ to be at most $6\epsilon+D$. The same result holds for a cover of the doubles by a fixed number of such sets by retaining a largest class in cell mass. The parameters may vary with the order subject to the strict inequality.

In the $X$-entry direction all these boxes in the retained table are intercalates. Subtract the two opposite-entry sums in a box to see that if the repeated entry has value $u$, the two other entries of values $v,w$ satisfy $\|v+w-2u\|\le4\epsilon$. Thus $\|v-w\|\le4\epsilon+D<\sigma$. For exponent two this improves the earlier eight-error test to six errors with separation on only the entry part. The criterion has no assertion for unboundedly many classes of doubles.

## 7. Rooted forms and two-step information

A prescribed root cell may be placed in any specified role of (6). For every fixed $\zeta>0$ all but $\zeta n^2$ root cells have $\Omega_\zeta(n^2)$ records through them at that role. The constants also work in any given positive-density subtable, with the error counted in the original $n^2$ units. Otherwise restrict to the set of failing roots and apply the result to that subtable, with the same ambient tip conditions as in §5. Its uniform lower constant contradicts the upper bound obtained by summing the small rooted counts. This argument also allows the bound in (1) for any prescribed sparse relation in place of the extra tip condition, provided the same-owner pairs are added to the relation.

For roles $A,B,C,D$ a typical root admits $\Omega_\zeta(n)$ records vertex-disjoint outside that cell. At $A$ fix $x,t,r$ and vary $b,d$. Prescribing any further vertex costs a factor of $n$. In particular, given $j$ and $b$, one gets $s=P_bt$ and then $y=P_j^{-1}s$, so $d=P_b y$. The other cases use the two symmetries exchanging the letters and exchanging the grid parts. A greedy choice gives the claim.

For a root at $E_1$ fix $h,c,r$ and vary $x,b$, where $x$ determines $t,d$. At fixed $x$, specifying the additional letter $j$ leaves at most $m_0(j,t,d)$ possibilities for $b$. Every other further vertex costs a factor $n$ as before. Thus through the low-tip conclusion of §5, one can take any fixed number of records vertex-disjoint off this root, on all but $o(n^2)$ cells. First fix the exceptional density and the resulting lower bound for the rooted count, then take $M$ large enough. This reasoning does not establish a linear packing at the boundary roles.

There is also a direct information consequence strengthening [long dispersion §9.2](long-dispersion.md). Give **only occupied positions** colours. Sample uniformly the valid two-move paths whose two ends are occupied, without any condition on the middle position. If the conditional entropy of the final colour given the initial colour is bounded, then for every $U$ of occupied positions and fixed $K$
$$
    \#\{a\in U:|\{b\in U:\phi(a)=\phi(b)\}|\le Kn\}=o(n^2).
$$
Indeed, a positive-density set of exceptions would itself be eligible for (1). Bounded entropy gives, at any fixed error tolerance $\eta$, a bounded list of final colours for each initial colour, missing at most $\eta n^4$ paths by the conditional information estimate of [long dispersion §9](long-dispersion.md). Among exceptions the resulting relation has size $O_{K,\eta}(n^3)$. This contradicts (1) for small enough fixed $\eta$ **because its lower constant does not depend on the relation budget**. Uniform tightness of the lists in place of bounded entropy suffices.

The same counting gives a metric form at fixed length two. Suppose values on occupied positions admit a fixed number of candidate final values from the initial value with error radius $a_n$ outside $o(n^4)$ paths. On every $U$ only $o(n^2)$ points have closed $2a_n$ balls containing at most $Kn$ members of $U$. A proposed ball meeting the exceptional set is contained in the doubled ball about any such exceptional point. The proof does not need Lipschitz maps or a metric on holes. For a finite choice of one-step $L$-Lipschitz predictions on the full grid of accuracy $\epsilon_n$ off $o(n^3)$ moves, use $a_n=(1+L)\epsilon_n$ since any bad move can spoil at most $2n$ paths.

## 8. Finite accounting

[Tests](code/check_codex_binary_six.py) cover 66 tables, 76,236 old triangles in the three mark tests and 278,944 lifts, of which 202,708 have changed letter. They check the marks on the two new faces, the three charging bounds and the transformation in (5). For 9,594 nondegenerate ordered records on 4,797 different supports they verify the integer coefficient vector, the intersection graph, the four-subset vertex counts and the six cell-load bounds. These are local identities. The asymptotic transfer uses graph and hypergraph removal and is not certified by these tests.

## 9. The boundary at one sixth for general invariant metrics

For $1/6\le\epsilon<1/4$ there is an exact characterization, at every finite order. The following two conditions are equivalent.

* In the $YZ$ table with entries from $X$, every occupied rectangle having one repeated diagonal entry has the other diagonal repeated as well.
* There is a translation-invariant metric on a group of exponent two with vertex labels separated by at least one within $X$, and every cell sum has norm at most $\epsilon$.

Necessity follows by summing four cells. For sufficiency take the binary vector space with basis the vertices of the three parts, using the basis as labels. Give each basis vector cost one and each cell incidence vector cost $1/6$. Use minimum total cost among representations for the norm. This defines a genuine translation-invariant metric. A relation with boundary at two distinct $X$ vertices of cost less than one could use at most five distinct cells and no basis generators. In the $YZ$ graph the chosen edges have all degrees even. Since this graph is simple and bipartite, a nonempty such selection with at most five edges is precisely a four-cycle. Equal labels cannot be adjacent. To have the indicated binary boundary one diagonal must be repeated and the other unequal, contrary to the condition. The same construction gives separation on any specified collection of parts when their corresponding rectangle conditions all hold.

Thus a positive-density BES counterexample with no four-set, if one existed, would automatically admit labels right at $\epsilon=1/6$ with all three parts separated. An extension of §6 admitting equality for **all** invariant metrics at this radius, even if it only forced a single forbidden configuration, would settle BES. This reduction uses a different metric at each order. It does not show that a counterexample exists or that an arbitrary such metric can be realized by Hamming distances.

More precisely the positive-density BES assertion for partial Latin tables is equivalent to the following endpoint implication with no quantitative count. Every sufficiently large positive-density table admitting these labels at $1/6$ with unit separation within **all three** parts contains an intercalate. In one direction use the construction on a counterexample. In the other direction, a four-set on at most seven vertices has at least two vertices in each part (a constant coordinate would force four distinct vertices in each other part). Thus two parts have size two, and Latin uniqueness fills their rectangle. The entry part has size at most three, giving a repeated diagonal. The endpoint hypothesis forces both diagonals repeated. This equivalence concerns existence, without a cubic lower bound.

For another formulation, under a subcubic box direction and the first condition above, give the binary space this particular word metric. For every fixed $M$, at $\Omega(n^2)$ different pairs $t,d$ the ball of radius $1/2$ centred at $\mathbf e_t+\mathbf e_d$ contains at least $M$ distinct $X$ labels at mutual distance **exactly one**. Indeed use the $\Omega(n^3)$ low moves of §5, first taking the multiplicity threshold sufficiently small relative to $1/M$. At a linear proportion of moves per such pair, the three cells of a triangle give a word for $\mathbf e_h+\mathbf e_t+\mathbf e_d$ of cost at most $1/2$. Distances and radii on these stars are forced by separation.

## 10. Large lists in balls and a Hamming estimate

Suppose vertex labels $U_x,V_t,W_r$ lie in a group with bi-invariant metric and $W_r$ is within $\epsilon$ of $U_x V_t$ on the actual cells. At a fixed $t,d$ consider the set
$$
              \{U_x V_t W_d^{-1} U_x : P_xt,P_x^{-1}d
                   \text{ are defined}\}.
$$
Suppose each such set is covered by $K$ balls of radius $a$ for a fixed $K$, allowing $o(n^2)$ exceptional pairs. Under a subcubic box direction, for every fixed $M$ at $\Omega(n^2)$ pairs some one of their centres has at least $M$ distinct $X$ labels, counted by index, within $3\epsilon+a$. Indeed on the left triangle of (6)
$$
       U_h\simeq_\epsilon W_r V_c^{-1}
          \simeq_{2\epsilon} U_x V_t W_d^{-1}U_x .
$$
Use the low moves as in §9 with $KM$ in place of $M$. Consequently a uniform list bound at this radius forces cubic box counts in all directions. In the abelian exponent-two case take $K=1,a=0$.

In particular for normalized weighted binary Hamming labels, coordinatewise addition modulo two, and internal $X$ separation at least $\sigma$, one has along any such subcubic sequence
$$
 \sigma\ \le\ 2r(1-r)+o(1),\qquad r=\min(3\epsilon,1/2).           \tag{9}
$$
In a ball take $M$ labels and sample two uniformly with replacement. Their mean distance is at least $(1-1/M)\sigma$. If $p_i$ is the fraction differing from the centre in bit $i$, the same distance is the weighted mean of $2p_i(1-p_i)$, at most $2r(1-r)$ by concavity. Let $M$ tend to infinity after the order. The weights may depend on the order and have sum one. For example, at separation $1/2-o(1)$ any fixed upper bound on $\epsilon$ strictly below $1/6$ forces all three counts to be cubic and, when $4\epsilon<\sigma$, the $X$ boxes to be intercalates. The same argument applies to labels in a metric space that embeds isometrically in such a Hamming space, provided the centres are also embedded.

For $q$-ary Hamming distance the corresponding bound is
$$
       \sigma\le 2r-\frac q{q-1}r^2+o(1),
       \qquad r=\min(3\epsilon+a,1-1/q).
$$
Here retain the group and cover hypothesis. At a coordinate use that the squared masses at the $q-1$ noncentral values sum to at least $p_i^2/(q-1)$.

There is also a four-error version for arbitrary abelian groups. Make the separated part the output $Y$ in [paired directions §9](paired-directions.md). The path labels satisfy $V_y\simeq_{4\epsilon} V_c+W_r-W_s$ in additive notation. By (17) there cannot be bounded lists of all indices in these balls. In fact at least a fixed positive fraction of the $n^3$ triples have unbounded list size in the iterated sense, since one triple carries at most $n$ paths. Thus the same Hamming estimates hold with $4\epsilon$ instead of $3\epsilon+a$, requiring no sets of doubles. For bi-invariant metrics in nonabelian groups the centre becomes $U_b^{-1}U_x V_c$. Since $W_r W_s^{-1}\simeq_{2\epsilon} U_x U_b^{-1}$ and $V_y\simeq_{2\epsilon}U_b^{-1}U_x V_c$, covering the conjugacy class of $W_r W_s^{-1}$ by a fixed number of balls of radius $a$ suffices with radius $4\epsilon+a$.

## 11. A strict improvement for normalized product Hamming metrics

Assume now that the bi-invariant group is a product of coordinate groups, using normalized weighted Hamming distance (weights sum to one). We can also use a subgroup with the restricted metric. The last assumption matters for tracking errors bit by bit. Let $s_0>0$ and suppose $\sigma\ge s_0$.

For $l=3$ take the three-error test of §10 with at most a fixed number of centres and $a=0$. In particular this covers arbitrary binary Hamming labels, with $X$ separated. For $l=4$ take the four-error test there, with $Y$ separated and $a=0$. This covers arbitrary abelian product groups without any bound on the set of doubles.

**Claim.** There is $\kappa=\kappa(\delta,s_0)>0$ such that in either case if a box direction is subcubic then, for every fixed $M$, some ball of radius $l\epsilon-\kappa$ contains at least $M$ separated label indices for all sufficiently large orders. Thus in (9) one can use
$$
                          r=\min(3\epsilon-\kappa,1/2).             \tag{10}
$$
In the $q$-ary version use $r=\min(l\epsilon-\kappa,1-1/q)$ if every coordinate has at most $q$ values. In particular with binary labels and separation $1/2-o(1)$ there is some $c_\delta>0$ such that $\epsilon\le 1/6+c_\delta$ forces all three box counts cubic. The intercalate inference still requires the separate comparison $4\epsilon<\sigma$.

**Proof.** In both cases we have the following list loss for every positive-density subtable, still using the same functions on the ambient vertex sets.

* At $l=3$, for the three cells $A,C,E_1$, predict $h$ from $t,d$ by any bounded lists. There are at least $b_\rho n^3$ misses on every subtable of density at least $\rho$. Indeed use §5 with $M'$ large relative to the list size. The low moves covered by lists of size $K'$ cost at most $K'n^3/M'$ and the supply is uniform in fixed $M'$. One may use the ambient $m_0$, as in §5. Alternatively, intersect the three marks of (2) with list success. A positive count would survive thinning to one choice per key with positive probability, contradicting §2 as in §5.
* At $l=4$, predict $y$ at $r,s,c$ by [paired directions (17)](paired-directions.md). The loss is at least $b_\rho n^4$.

Here $b_\rho>0$ is independent of every fixed list size, decreasing it if needed to pass from a lower limit to an eventual statement. Uniformity over all subtables at each order follows by taking a contrary sequence. There are at most $n^l$ records and at most $n$ records per list key. The exceptional keys of §10, if present, cost $o(n^l)$.

In the exact formula evaluated on a record, a coordinate with no cell errors has no prediction error at one of the proposed centres. More precisely, for $l=3$ use the actual product $U_xV_t W_d^{-1}U_x$, and for $l=4$ use the conjugate $U_b^{-1}(W_rW_s^{-1})U_b V_c$. In the second expression the comparison to $V_y$ uses $U_b^{-1} U_x V_c$. The chosen centre, depending on the record, belongs to the bounded set prescribed at its key. With $w_i$ the coordinate weights, write $L$ for the sum of $w_i$ over coordinates wrong at **every** cell of that record. Its output distance to the chosen centre is at most
$$
                    l\epsilon-(l-1)L.                            \tag{11}
$$
This follows by bounding the output error in a coordinate by the indicator of at least one error there. At an all-error coordinate the crude sum has counted $l$.

The unrefined list loss already gives $l\epsilon\ge \sigma/2$, using the triangle inequality. If at least $\delta n^2/2$ cells have error at most $s_0/(4l)$, apply that argument on those cells to obtain a contradiction. Hence the mean cell error in $n^2$ units is at least $\delta s_0/(8l)$. Put $\rho=\delta s_0/64$. Coordinates where the entire subtable of wrong cells has size at least $\rho n^2$ have total weight at least $\rho$.

Fix arbitrary bounded lists. On each of those error subtables apply the corresponding list loss to the **same** lists. Integrate with the weights $w_i$. Dropping exceptional keys, this gives
$$
        n^{-l}\sum_{\text{missed records}} L
                           \ \ge\ \rho b_\rho/2
$$
for large orders. There is no assumption of independence, and the number of coordinates need not be bounded. By (11) some missed record has output distance at most $l\epsilon-\kappa$, for example with $\kappa=\rho b_\rho/4$ (use the smaller $b_\rho$ for the two lengths). Indeed a positive fraction of the full record budget has $L\ge\rho b_\rho/4$. If all such balls at every key contained fewer than $M$ indices, listing their unions would contradict this. In fact a positive fraction of keys have a ball with at least $M$ indices, by retaining only keys with small lists in this argument and using the $n$-record cap at the others. Applying the mean-distance estimate proves (10).

This proof also works with a fixed radius $a>0$ cover by adding $a$ to (11) and to the final radius, provided $a\le s_0/8$. Indeed the small-error subtable would still violate separation. The gain is uniform only with a positive lower bound on separation, or another hypothesis ensuring a positive total weight of dense error subtables. It does not apply to the free word metric of §9.

## 12. Relative rigidity at vanishing Hamming scale

For binary Hamming labels, even if $\sigma\to0$, consider the regime
$$
     \min C=o(n^3),\qquad \epsilon>0,\qquad
                  \sigma\ge(6-o(1))\epsilon .                     \tag{12}
$$
In this section $X$ is the separated part. Under (12), for every fixed $R$ any ball of radius $R\epsilon$ contains only $o(n^2)$ cells counted at their $X$ vertex, uniformly in its centre. Also, for every fixed $L$ there are only $o_L(n^3)$ moves with occupied endpoint and $m_0\le L$. Thus the large lists of §9 in this regime are confined to sublinear letter sets after trimming low-degree vertices. For example, a bound $\sum_{h,t,d}m_0(h,t,d)^2=O(n^3)$ rules out (12), even though it allows arbitrarily large individual multiplicities.

Suppose the ball assertion fails. Restrict to a positive-density subtable in the ball about $U_0$. On its $YZ$ graph we have
$$
                        \|V_t+W_r+U_0\|\le (R+1)\epsilon .
$$
Pass to a further positive-density subtable on which all the $V_t$ are within $2(R+1)\epsilon$ of one value $V_0$. Indeed discard $Z$ vertices with degree less than half the current density times $n$. Some remaining vertex sees a linear number of $Y$ vertices of linear remaining degree, by discarding low $Y$ degrees as well. Use its neighbours and one of their labels for $V_0$. In the resulting subtable the $W_r$ are within $3(R+1)\epsilon$ of $U_0+V_0$. Translate the three parts by $U_0,V_0,U_0+V_0$ respectively, keeping every error unchanged. Extend by zero on unused vertices. Write $\delta'>0$ for a fixed lower bound on the resulting density. All labels have weight at most $C\epsilon$ with $C=3(R+1)$.

For coordinate $i$ let $a_i,b_i,c_i$ be the fractions of all vertices in the respective parts carrying a one there. Then
$$
                \sum_i w_i(a_i+b_i+c_i)\le 3 C\epsilon.
$$
Fix a small $\tau>0$. The coordinates with $\max(a_i,b_i,c_i)\ge\tau$ have total weight at most $3C\epsilon/\tau$. On the others the total weighted cost of a cell having at least two ones in a coordinate, in $n^2$ units, is at most
$$
          \sum_{\mathrm{others}} w_i(a_i b_i+b_i c_i+c_i a_i)
                              \le 3 C\tau\epsilon .
$$
This uses only the three Latin projections. Fix $\tau$ so small that fewer than $\delta'n^2/4$ cells have this cost above $\epsilon/2$. On each remaining cell the $X$ label restricted to these other coordinates has weight at most $3\epsilon/2$, since a one there is a cell error or shares its coordinate with another one. Any two used $X$ labels consequently have distance at least $(3-o(1))\epsilon$ on the first group of coordinates.

All but $o(n^2)$ cells have error at most $\epsilon/4$ on that first group. To see this suppose $\delta'' n^2$ cells have larger error. Among coordinates of this group whose error sets have density at least $\delta''\tau/(24C)$, the sum of weights is at least $\delta''\epsilon/8$, by subtracting the total contribution from the smaller error sets. Use the same length-three list loss on those dense subtables as in §11. Integration now gives at least $c\epsilon n^3$ weighted all-error misses for any bounded lists, with $c>0$ independent of their fixed budget. By (11) a missed triangle has distance to the binary centre at most $(3-2c)\epsilon$, decreasing $c$ if needed. But at each key at most one label fits this radius by (12), so these singletons could have been listed. This proves the assertion. These lists use the original full distances after translation.

Retain both cell restrictions. On this positive-density subtable project **all** labels to the first group of coordinates. The errors are at most $\epsilon/4$ and the $X$ labels on used vertices are separated by $(3-o(1))\epsilon$. This contradicts §6, or simply the length-three list loss. This proves the ball assertion.

Finally, if a positive mass of moves had $m_0\le L$, pair these moves at their common key $(t,d)$. Cauchy gives $\Omega(n^4)$ pairs with $X$ endpoints $h,j$ within $6\epsilon$ of one another. At fixed $h,j$ the number of such pairs is at most $Ln^2$, by giving the $h$ cell and the first letter. Hence some ball contains a linear number of different $X$ labels of linear cell degree. For the degree qualification first discard from the single moves those with $h$ of degree below $\eta n$, losing at most $\eta n^3$ by giving its cell and the letter. This contradicts the ball assertion. The second moment example now follows from the positive supply of moves in §5 and Markov. The proof does not rule out a hierarchy of sublinear clusters with diverging tip multiplicity.

## 13. Growth at every fixed radius for quadratic count

Under (12) impose in addition $N=O(n^2)$. Pass to any positive-density subtable of minimum nonzero vertex degree at least $\delta_1 n$ and bounded number of forbidden four-sets through each cell. Such a restriction exists. The sum of the cell loads is $4N$, so first discard cells of load larger than a sufficiently large fixed bound, then prune vertices of degree below $\delta_1 n$ for sufficiently small fixed $\delta_1$. All loads can only decrease.

For each part count used vertices with labels in a common ball of radius $R\epsilon$. Denote the largest possible count across the three parts, with arbitrary centre and counting vertices even when labels coincide, by $M(R)$. Then for every fixed $R\ge3$
$$
    M(3)\longrightarrow\infty,\qquad
    M(R)=o(n),\qquad \frac{M(2R+2)}{M(R)}\longrightarrow\infty.   \tag{13}
$$
In particular this excludes a bounded growth factor even at a **single** such scale. Only the $X$ labels need be separated.

The first assertion follows from §10 in the pruned table. For the other two let $k=M(R)$ and choose the attaining group of $k$ vertices in part $I$, with centre $u$. Let $J,K$ denote the other parts. Take all cells incident with the group and let $d_z$ be their count at each $z$ in $K$. Two cells at $z$ have $J$ labels within $(2R+2)\epsilon$ of one another. There are at least $\delta_1^2 n k^2$ ordered pairs at common $z$ by Cauchy. Group by the $J$ vertex of the first cell. That vertex and the second cell recover the first by Latin uniqueness. For some first vertex of label $v$ we therefore have at least $\delta_1^2 k^2$ distinct second cells, with labels in the three balls
$$
      B(u,R\epsilon),\quad B(v,(2R+2)\epsilon),\quad
      B(u+v,(R+1)\epsilon).
$$
The last radius uses the **first** cell through the common $z$. In fact $z$ ranges over at most $k$ vertices, one per possible first letter. If $k$ were linear this would contradict §12 on $X$. If $M(2R+2)=O(k)$ along a subsequence, the displayed subtable has order $O(k)$ after discarding unused vertices and padding to equal sizes. It has positive density in that order. Its number of forbidden four-sets is $O(k^2)$ by the cell-load restriction and the Latin property. As $k\to\infty$, §12 applies at this new order with the original error and separation. This again contradicts the common ball in $X$. A global estimate $N=o(n^3)$ alone does not justify this use of §12 at a smaller order.

More generally, start with **any** $k\to\infty$ vertices in a radius-$R\epsilon$ ball in $I$, for fixed $R$. In either of the other parts $J$, a positive fraction of the $n$ choices of first vertex gives at least $\delta_1^2 k^2/2$ second cells, since each first vertex gives at most $k^2$. For all these choices the radius-$(2R+2)\epsilon$ ball about the $J$ label must have $\omega(k)$ vertices, uniformly. In fact there are $\omega(k)$ different second vertices in $J$ in the actual count. Otherwise the same restriction to these second cells contradicts §12. In the graph on $J,K$ made of the cells with letter in the chosen group, this last conclusion implies that the sum of squared degrees into this two-step neighbourhood is $o(k^3)$ at every first vertex. Indeed a positive lower bound in those units gives $\Omega(k^2)$ paths ending at $O(k)$ second vertices by retaining multiplicity at least a small constant times $k$. The same smaller-order argument excludes this case.

This criterion does not preclude a sequence with unbounded growth at every fixed step. Nor does it assert that an arbitrary partial Latin table admits the labels required in (12).

[DATA] [Metric checks](code/check_codex_six_metrics.py) compare the binary boundary test on 36,549 short sums and the diagonal test, check 2,976 triangle and 15,191 path error expansions, and test the second-cell bounds at 1,156 centres. They also check 27,113 one-coordinate distance bounds and both exact product formulas on 1,296 tuples in the symmetric group on three letters. They do not test the order of asymptotic quantifiers.

**Continuation.** Under (12), [error walks](error-walks.md) give an upper list size $n^{o(1)}$ at each key after deleting an arbitrarily small cell fraction on the first arm. For the third arm [ball transport](transport-balls.md) gives a finite bound by common neighbours, even with no box hypothesis. At exact separation six times the error the upper list size in both arguments is $O(\log n)$ with constants depending on the deletion tolerance.

**Continuation.** [Linked six](linked-six.md) finds binary records with two families of signed length-eight relations through the same four arms and common real targets. It uses no spectral condition. [Correlated six](correlated-six.md) adds two simultaneous multiplicity bounds and a positive common-probe surplus at $K_3=o(1)$.
