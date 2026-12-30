# A four-label sign on an aligned block

[PROOF, provisional hand proof] This is a refinement of [paired boxes](paired-boxes.md) at the one-quarter endpoint. One input can be measured on just one block. It is the average squared bias of a rectangle when read by one opposite label. Its vanishing has a consequence quite different from the vanishing of the four-variable box norm there.

## 1. Statement

Assume the aligned endpoint of [block diagonal §6](block-diagonal.md). In particular $N=O(n^2)$, the host approaches density $1/2$, the graph $D$ of negligible unsigned pairs satisfies $\mathbb E DK_3=o(1)$ and has density tending to $1/4$. Use the cleaned graph crossing $I,J$ as in paired boxes, and the same two blocks
$$
              (X_1,I,Z_0),\qquad (X_0,J,Z_0).
$$
All six parts have order $(1/2+o(1))n$. Each block has half density and all three shadow cuts tend to half in the local normalization. The choices of order, opposite blocks and transposition are unrestricted. Write $q_i(k)=2D(i,k)-1$ on $I\times J$. Let $B(y,z)$ be the whole row-symbol shadow of the second block, and let $k(y,z)$ be its label. In the first block allow **any** dense mark $A(a,t)$, with label $i(a,t)$. We may take the opposite label sample $I_0$ to be any positive-density subset of $I$, restricting $A$ to its labels.

Use uniform averages on the indicated local parts, except for the full denominators in the record counts. For a rectangle $\mathcal R$ in the second block set
$$
   c(\mathcal R)=\mathbb E_{i\in I_0}
                     \prod_{(y,z)\in\mathcal R}q_i(k(y,z)).
$$
The following hypothesis is on just the labels in $I_0$ and the block $B$:
$$
 \mathbb E_{y,y'\in X_0,\,z,z'\in Z_0}
              1_{\{\mathcal R\subset B\}}c(\mathcal R)^2=o(1).
                                                                    \tag{1}
$$
Under (1), there are $\Omega(n^4)$ ordered marked rectangles $\omega=(a,a',t,u)$ in $A$ such that their four labels $i,l,o,l'$ in row order give
$$
 \begin{split}
 Q_\omega(k)&=q_i(k)q_l(k)q_o(k)q_{l'}(k),\\
 Q_\omega(k(y,z))&=r_\omega(y)s_\omega(z)
                          \quad\text{on almost all of }B .         \tag{2}
 \end{split}
$$
The factors and $Q_\omega$ are signs of mean $o(1)$ on their respective parts. The tolerances are uniform over the chosen rectangles. In addition the signs $r_\omega$ escape any fixed-size list of balls of some fixed small radius in normalized Hamming distance, in the sense of §4.

Consequently $B$ admits arbitrarily many independent binary coordinates, with label bits of the specific form (2). Also the $q_i$ for $i\in I_0$ admit coverings of size $o(n)$ at every fixed radius **modulo row and symbol signs on $B$**. See §§4–5 for precise statements. We have no hypothesis forcing (1) on an arbitrary aligned block.

## 2. Selecting compatible rectangles of large common degree

Start with the records of paired boxes §2, using $R=X_0$. After restricting $A$ as above its density should still be bounded below. At fixed $t,u,j$ let $m$ count the choices of first row $a$, and let $m(k)$ count those also satisfying $D(i,k)D(l,k)=1$, with $i=i(a,t), l=i(a,u)$. The labels $j,k$ are in $J$. Then
$$
 \sum_{t,u,j} m\gg n^4,\qquad
 \sum_{t,u,j} m^2\gg n^5,\qquad
 \sum_{t,u,j}\mathbb E_{k\in J}m(k)^2
                  \ge \tfrac1{16}\sum_{t,u,j}m^2-o(n^5).           \tag{3}
$$
For the last inequality, $\mathbb E_k D(i,k)D(l,k)=1/4+o(1)$ in absolute mean on $I^2$ by the cut of $D-1/2$ twice. A prescribed $i,l$ has at most $n^2$ lifts to a record, by choosing $a,j$. Thus $\mathbb E_k m(k)=m/4$ up to total absolute error $o(n^4)$. Use Jensen and $m\le n$.

Write $R_\omega$ for the common record labels $j$ and $K_\omega\subseteq J$ for the common neighbourhood of the four labels. Thus the last inequality in (3) compares the sum of $|R_\omega||K_\omega|/|J|$ with that of $|R_\omega|/16$. For **each fixed** $\xi>0$, there are $\Omega_\xi(n^4)$ rectangles with
$$
              |R_\omega|\ge\delta_\xi n,\qquad
              |K_\omega|/|J|\ge 1/16-\xi                           \tag{4}
$$
for some $\delta_\xi>0$. We will first show that the total weight of $|K_\omega|/|J|>1/16+\xi$ is negligible. This order matters for keeping a fixed separation tolerance later.

## 3. The lower products and the capacity bound

For any nonempty proper subset $S$ of the four positions put
$$
              L_{\omega,S}(y,z)= B(y,z)\prod_{b\in S} q_b(k(y,z)),
$$
where $b$ denotes the label in that position. In absolute mean on marked rectangles (denominator $n^4$), the cut norm of each such matrix tends to zero. Indeed for $h=|S|$ independent uniform labels from $I_0$, the expected fourth power of the two-variable box norm is exactly
$$
                   \mathbb E_{\mathcal R}1_{\{\mathcal R\subset B\}}
                                              c(\mathcal R)^h .
$$
For $h=1$ use Cauchy and for $h=2,3$ use (1) directly. These fourth powers are nonnegative and bound the fourth powers of the cut norms. Any three positions in an ordered rectangle of $A$ are a path. Their labels and one vertex determine it, so any $h\le3$ positions have at most $n^{4-h}$ lifts. This proves the claimed transfer. In particular (1) is equivalent to the vanishing mean fourth power for two independent labels. It does not justify deleting the product of four labels.

In the rest of the proof use $U=U_\omega,V=V_\omega$ from paired boxes (5), at any **fixed** $\delta>0$ with $|R_\omega|\ge\delta n$ on a positive proportion. Only their restrictions to $X_0,Z_0$ will be used. Except on negligible parameter mass,
$$
     \mathbb E_{y,z} B(y,z)1_{K_\omega}(k(y,z)) |U(y)-V(z)|=o(1).
$$
The fixed-list separation from paired boxes §3 holds on every such positive family. In particular both $U$ sides have positive mass bounded below, after deleting negligible mass, by using the list of the two constants. Write $p=\mathbb E U$ and $v=\mathbb E V$. On the two off-diagonal rectangles the full expansion of $16\,1_{K_\omega}$ now gives
$$
       \mathbb E B(1+Q_\omega(k)) |U-V|=o(1).                      \tag{5}
$$
Here and below we trim to uniform vanishing errors. On the full block the same expansion and the degree cut on labels give
$$
        16 |K_\omega|/|J|=1+\mathbb E_k Q_\omega(k)+o(1).          \tag{6}
$$
For every rectangle of row and symbol sets $C,E$, the degree cuts on $X_0\times J$ and $J\times Z_0$ give
$$
 \begin{split}
  \mathbb E B 1_C(y)(1+Q_\omega(k))&=|C|_{X_0}(1+\mathbb E Q_\omega)/2+o(1),\\
  \mathbb E B 1_E(z)(1+Q_\omega(k))&=|E|_{Z_0}(1+\mathbb E Q_\omega)/2+o(1).
 \end{split}
$$
Here $|C|_{X_0}$ denotes a relative size. By (5), the mass supplied by rows of either $U$ side must go to the corresponding $V$ side. The kernel is bounded by $2B$, so the local row-symbol cut bounds its mass on that rectangle by the product of the two relative sizes plus $o(1)$. Divide by the positive row-side sizes to obtain
$$
             (1+\mathbb E Q_\omega)/2\le\min(v,1-v)+o(1).
$$
Thus the excess above $1/16$ in (6) vanishes on each fixed positive seed level. Its weighted sum with weights $|R_\omega|$ is $o(n^5)$ by letting the seed level tend to zero. By (3) the negative part vanishes in the same weighted sum.

Now fix just one sufficiently small $\delta>0$ leaving $\Omega(n^4)$ rectangles with $|R_\omega|\ge\delta n$, and use the comparison sets for that $\delta$. We have $\mathbb E Q_\omega=o(1)$ on all but a negligible part. The same inequalities imply $v=1/2+o(1)$, then $p=1/2+o(1)$ by transposition. In (5) almost every off-diagonal edge has $Q_\omega=-1$. Since the two off-diagonal rectangles together contain half the edges up to vanishing error and $Q_\omega$ has mean $o(1)$ on edges, almost every diagonal edge has $Q_\omega=1$. This proves (2) with $r=2U-1$, $s=2V-1$. No compact approximation of the individual $q_i$ is involved.

## 4. Independent bits and a common partition in the second block

For each fixed $h$ there are $\Omega_h(n^{4h})$ ordered $h$-tuples of the rectangles in §3 such that
$$
     \mathbf r(y)\mathbf s(z)=\mathbf Q(k(y,z))
               \quad\text{off }o(n^2)\text{ edges of }B,             \tag{7}
$$
where each of the three strings is asymptotically uniform on the $2^h$ values. All label coordinates on the right are products of four rows of the **original** cross sign. The $4h$ labels can be taken pairwise distinct since every individual label has bounded density and equality within one rectangle costs $O(n^3)$ by the two-position load.

Indeed for any product of a fixed number of the chosen triples of signs, write $R,S,Q$ for the products on the three sides. The means $a,b,c$ satisfy
$$
              a=bc+o(1),\qquad b=ac+o(1),\qquad c=ab+o(1).
$$
For example average $R(y)=S(z)Q(k)$ on the actual cells. The first side has near constant degree and the other two have their half cut. All errors are uniform for a fixed number of factors. Consequently either all three means are $o(1)$ or all have modulus $1-o(1)$, by the three scalar equations and compactness. In the latter case the row product is close to a constant sign. For any fixed list of previous choices, this locates $r_\omega$ of the next choice close to some signed product of those previous row functions. The separation of paired boxes §3 at our fixed seed threshold excludes a positive fraction near any such list, uniformly even for lists chosen at each order. Thus all but a vanishing fraction of $h$ independent choices from the retained family give the small means for every nonempty product. Fourier inversion on the binary cube proves (7).

The same proof shows that $Q_\omega$ and $s_\omega$ each escape any bounded list at some fixed radius. If two such signs on the same axis are within $1/8$, their product has mean at least $3/4$, so the product on the row axis is within vanishing distance of a constant sign by the scalar equations. Apply separation against one representative and its negative per occupied ball of radius $1/16$.

Identifying signs with bits, (7) gives a full table of classes on the second block with addition on $\mathbb F_2^h$. For each fixed $h$ each hit triple has half density with respect to the class size, by the local shadow cuts and (7). The three restricted shadow cuts tend to half, since cells with any prescribed two classes have their third class prescribed outside the same negligible error. A slow choice $h=h_n\to\infty$ retains these conclusions with vanishing relative errors and growing class size. There is no assertion of a simultaneous partition on the other three blocks here.

## 5. A metric restriction on the opposite labels

Give sign arrays on the edges of $B$ normalized Hamming distance, with denominator the edge count of $B$. Divide by the subgroup of restrictions of products of row and symbol signs. Thus the distance between two opposite labels $i,i'$ is
$$
  d_B(i,i')=\min_{r,s}\Pr_{(y,z)\in B}
             [q_i(k(y,z))q_{i'}(k(y,z))\ne r(y)s(z)] .            \tag{8}
$$
This is the pullback of a translation-invariant metric on a finite abelian group of exponent two. Write $b(i)$ for the class of the sign array of $i$ there.

For each fixed $\epsilon>0$ the maximal size of a pairwise $\epsilon$-separated subset of $I_0$ for (8) is $o(n)$. Otherwise take a positive-density separated subset $I_1$ on a subsequence and let $A$ be all first-block edges with label in $I_1$. This has positive density by the local cuts. Use §§2–3 with this $A$ and the original $I_0$. Fix $a',u$ leaving $\Omega(n^2)$ successful choices of $a,t$ in (2). For each of these,
$$
     b(i(a,t))\, b(i(a,u))\, b(i(a',t))\, b(i(a',u))=1+o(1)       \tag{9}
$$
in quotient distance to the identity. Give the first-block row $a$ the group value $b(i(a,u))$, and symbol $t$ the value $b(i(a',t)) b(i(a',u))$. Undefined values off this subtable may be filled arbitrarily. This makes (9) an approximate abelian labelling of the successful subtable with its labels separated by $\epsilon$. Rescale the metric and extend unused labels by independent binary coordinates to pad all parts to size $n$. By the dimension-one case of [the metric theorem](ramsey/metric.tex), the subtable has $\Omega(n^3)$ intercalates. Each gives four edges on six vertices, contradicting $N=O(n^2)$.

A maximal separated set gives the stated covering. A slow diagonal gives $o(n)$ balls of vanishing radii. For every fixed $L$ one can discard $o(n)$ labels to have at least $L$ labels per occupied part of the resulting partition. This conclusion concerns (8), not raw Hamming distance. In fact (1) implies that two independent labels have $d_B\ge 1/2-o(1)$ in probability. The maximum absolute pairing of their product on $B$ against row and symbol signs is bounded by four times its cut norm, which tends to zero in mean by §3. Hence boundedly many small balls could not suffice.

## 6. Consequences and limits

At this endpoint if the second block has no nonconstant balanced binary relation along any subsequence, then (1) is bounded away from zero on every opposite label set of fixed positive density. More generally the same holds if the number of independent balanced binary coordinates stays bounded in the sense of (7). If instead (1) holds, multiplying **all four** labels on the selected first rectangles gives a nonconstant character on the second block. The proper products have vanishing cut norm there in mean. In particular dropping a label from the expansion without retaining the term of degree four would lose the conclusion.

The arguments supply neither raw neighbourhood closeness inside a common block partition nor the simultaneous hypotheses of block diagonal §1. The branch in which (1) is bounded below is unrestricted by the character conclusion. No exclusion of the aligned endpoint is claimed here.

## 7. A boundary example and subsequent exclusion

For the purely algebraic part let both tables be addition on a binary vector space $V$, with
$$
      q_i(k)=(-1)^{\langle \phi(i),k\rangle+\langle i,\psi(k)\rangle}
$$
where the two maps from $V$ to $V$ are independent uniform functions. On a nondegenerate rectangle of the second table with four distinct labels, $c$ is the indicator that the sum of the four $\psi$ values is zero when $I_0=V$. This has probability $1/|V|$. Repeated labels have probability at most $3/|V|$ by the three possible coincidences of the two differences. Thus (1) can hold. Yet on every first rectangle the product $Q$ is the linear character indexed by the sum of the four $\phi$ values, so it factors exactly on the second table. The tables have many intercalates and do not meet the host hypotheses.

[DATA] [Integer checks](code/check_codex_rectangle_characters.py) on 60 partial table pairs verified 180 box moments, 27,858 projected load bounds, 15,402 fourth expansions, 30,804 capacity inequalities retaining the errors, and 1,080 second moment estimates. On the binary examples 52,416 of 69,904 tested products were balanced and all passed the character identity.

[Subsequent result] [Comparison characters](comparison-characters.md) now excludes (1) under the original assumptions, using the orientations of the row factors from §3 and the repeated-entry sign separation lemma. Sections 4–5 describe intermediate structural implications of (1). They are not additional hypotheses for the exclusion.
