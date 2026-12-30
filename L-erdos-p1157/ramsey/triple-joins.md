# Same-set hitting when triple joins are connected

[PROOF, provisional, priority independent review] For every fixed finite number $p$ of slots the same-set conclusion of [pinned transfer](pinned-transfer.md) holds if **every triple** of letter projections has connected join. Pair joins may all be disconnected. There is also an ordered elimination version in §4. The proof below aims only at rational lifting and uses the action of squaring the free generators, not the group power function. This extends the pair-surjective argument in [round 5 track 03 §2](../literature/round5/03-correlations.md). The three-normal-subgroup case is closely related to [Belhia's colouring lemma, pp. 4–5](https://hexagonmath.org/pdf/2612.06077v1#page=4). We do not assume an integral intersection identity in higher arity.

## 1. Normal subgroups and an endomorphism

Let $F$ be free on a finite basis and let $\phi$ send each basis element to its square. Suppose $A_1,\ldots,A_k$ are normal subgroups with $A_iA_j=F$ whenever $i\ne j$. Each quotient $F/A_i$ is free on a finite basis and the quotient map takes each basis element to a basis element or the identity, so $\phi$ preserves all the kernels. The application uses identifications of letters with a distinguished base letter erased.

For a nonempty index set $I$ let $J_I$ be the product over all orderings of $I$ of the subgroups
$$
          [A_{i_1},[A_{i_2},\ldots,[A_{i_{h-1}},A_{i_h}]\ldots]]
$$
with $J_{\{i\}}=A_i$. These are normal, preserved by $\phi$, and contained in every indicated kernel. Write $J=J_{[k]}$ and $J_{-i}=J_{[k]\setminus\{i\}}$. For $k\ge3$ work in $G=F/J$ with images denoted by the same symbols. Put $r=k-1$ and denote by $\gamma_j$ the lower central series starting with $\gamma_1 G=G$. We have
$$
   \gamma_r G=\prod_i J_{-i},\qquad [A_i,J_{-i}]=1.              \tag{1}
$$
Indeed for $h\le k-1$ the term $\gamma_h G$ is the product of $J_I$ over $|I|=h$. For $h=1$ use the pair product. For the next step, given a bracket with $h$ distinct indices and $h+1\le k-1$, choose two indices still unused. They generate $G$, so the next outer commutator is in the product of the two enlarged subgroups. The reverse inclusion is automatic. This uses $[X,YZ]=[X,Y][X,Z]$ for normal subgroups. The second assertion follows by definition of $J$.

Fix $i$, and put $U=F/A_i=G/A_i$, $M=J_{-i}$ and $K=M\cap A_i$. Then $M$ maps onto $L=\gamma_r U$, since every $A_j$ for $j\ne i$ maps onto $U$. Its kernel $K$ centralizes $M$ by (1). In particular $K$ is abelian. The map $M\to L$ splits as an abstract group extension because a subgroup of a free group is free, even at infinite rank. Thus abelianization gives an exact sequence
$$
                 0\longrightarrow K\longrightarrow M_{\rm ab}
                          \longrightarrow L_{\rm ab}\longrightarrow0.      \tag{2}
$$
The maps are natural for $\phi$. We use no equivariance of a splitting. The conjugation action on (2) factors through
$$
                           P=U/\gamma_r U
$$
since $A_i$ centralizes $M$ and $M$ acts trivially on its abelianization. Both $A_i$ and $M$ act trivially on $K$.

An element of $\gamma_r G$ lying in all the $A_i$ is a product of elements from the corresponding $K$'s. In fact use any decomposition in (1). Its projection modulo $A_i$ kills all factors except $J_{-i}$, hence that factor belongs to $K$. Different such kernel factors commute, since each lies in every $A_i$. We will show that on the rationalization of each such $K$, the endomorphism $\phi$ has an annihilating polynomial all of whose roots are powers $2^h$ with $h\ge2$.

## 2. Coinvariants and the third homology term

Use rational coefficients throughout this section. Say that a vector space with endomorphism has weights at least $a$ if it is killed by a finite product of polynomials $X-2^h$ with integers $h\ge a$. Multiplicities are allowed, and no diagonalizability or finite-dimensionality is required. This property passes to subquotients and extensions. The tensor product of two such spaces has the sum of the two lower bounds, by the finite filtrations with scalar action obtained from the polynomial factors.

Taking $P$-coinvariants of (2) gives an exact segment
$$
       H_1(P;L_{\rm ab}\otimes\mathbb Q)\ \longrightarrow\
       (K\otimes\mathbb Q)_P\ \longrightarrow\
       (M_{\rm ab}\otimes\mathbb Q)_P.                            \tag{3}
$$
Here and below the maps on homology use both the group endomorphism and its compatible coefficient map. In particular (3) commutes with the maps induced by $\phi$, for instance by the bar construction.

Use induction on $k$ for the following companion assertion:
$$
           H_2(F/J_{[k]};\mathbb Q)\ \text{has weights at least two}.
                                                                  \tag{4}
$$
In the case $k=2$, the homological five-term sequence of $1\to [A_1,A_2]\to F\to F/[A_1,A_2]\to1$ gives $H_2(F/[A_1,A_2])\cong ([A_1,A_2]/[F,[A_1,A_2]])\otimes\mathbb Q$ since $F$ is free and the kernel lies in $[F,F]$. The commutator pairing is biadditive in this last quotient and invariant under simultaneous conjugation. It is invariant in the first entry under $A_1$, and in the second under $A_2$ by additivity. Thus it is invariant in each separately under $A_1 A_2=F$. Each $A_i/[F,A_i]$ embeds in $F_{\rm ab}$ since $F/A_i$ is free, again by the five-term sequence. Therefore the scalar is four on the pairing, which spans. This proves the base.

Suppose $k\ge3$ and (4) holds for $k-1$. The right hand term of (3) is a quotient of the rationalization of $J_{-i}/[F,J_{-i}]$ formed in the **original** free group. The latter is exactly the second homology in (4) for the shortened list by the same five-term sequence. Thus the right term has weights at least two. This avoids assuming that an arbitrarily nested commutator is separately additive modulo $[F,J_{-i}]$.


For the left term of (3) use the natural homological Lyndon–Hochschild–Serre sequence of $1\to L\to U\to P\to1$,
$$
          E^2_{a,b}=H_a(P;H_b(L;\mathbb Q))
                         \ \Longrightarrow\ H_{a+b}(U;\mathbb Q).
$$
Only rows zero and one are present since $L$ is free. The differential from $(3,0)$ to $(1,1)$ is an isomorphism: neither entry has another differential and both vanish at infinity since $U$ is free. Thus the left term of (3) is naturally $H_3(P;\mathbb Q)$. For the spectral sequence and free nilpotent setup see [Szymik, §§1.3–2](https://arxiv.org/pdf/1401.5215#page=5). For clarity the weight calculation used here follows directly by adjoining the successive central lower central quotients of $U$. On $\gamma_j U/\gamma_{j+1}U$ the action is scalar $2^j$ by commutator multilinearity in the associated graded. On its rational homology of degree $b$ it is scalar $2^{jb}$ by exterior powers for abelian groups. The central extension spectral sequence then gives weights at least $a+b$ on each term of total degree $a+b$, inductively starting at the trivial quotient. This gives weights at least three for $H_3(P)$ and applies to any free nilpotent quotient by a lower central term. No degeneration statement is needed.

It follows that $(K\otimes\mathbb Q)_P$ has weights at least two. To pass to $K$ itself, let $K_0=K$, $K_{j+1}=[G,K_j]$. Then
$$
                          K_{k-1}=1.                               \tag{5}
$$
Indeed $K$ lies in every $A_l$. At the first outer bracket split $G$ into two of the $A_l$ and use one index in each term. At each subsequent bracket choose two indices not yet used on that term. For the last of the $k-1$ outer brackets two indices still remain. The innermost element of $K$ can be assigned the sole unused index in each resulting term. Formally one keeps the innermost subgroup $K$ in every iterated subgroup commutator until the last expansion, so one is free to choose its index separately in each term. The resulting terms lie in $J=1$.

The abelian group $K$ is a $G$-module. Each successive quotient $K_{j+1}/K_{j+2}$ is an equivariant image of $G_{\rm ab}\otimes_{\mathbb Z}(K_j/K_{j+1})$, using the action difference $g-1$. This follows by expanding $gh-1$ modulo products of two differences. Here $G_{\rm ab}=F_{\rm ab}$ has scalar two. The initial quotient is the coinvariant term already bounded in (3). Thus $K\otimes\mathbb Q$ has weights at least two and its filtration by action differences terminates, as claimed, **conditional so far on (4) for shorter lists**.

## 3. Closing the induction

Restore indices $U_i=F/A_i$, $L_i=\gamma_r U_i$, $K_i=J_{-i}\cap A_i$ in $G$. Set
$$
        Z=\gamma_r G\cap\bigcap_i A_i=\prod_i K_i,
        \qquad B=G/Z,\qquad D=F/\gamma_r F .
$$
Here $Z$ is abelian because each $K_i$ centralizes every $K_j$. Its rationalization has weights at least two and admits a finite filtration with trivial $B$ action on each piece by (5) or by taking the images of the direct sum filtrations. We use $Z$ only as the indicated intersection **inside** $\gamma_r G$. There is no assumption on relations in lower degrees.

We have exact sequences
$$
  1\to Z\to G\to B\to1,\qquad
  1\to\prod_i L_i\to B\to D\to1.                                 \tag{6}
$$
For the second, $J\subseteq\gamma_k F\subseteq\gamma_r F$ and $\gamma_r G$ maps onto precisely $\prod_i L_i$ by (1). Its kernel there is $Z$. The action of $D$ on $V_i=H_1(L_i;\mathbb Q)$ factors through $P_i=U_i/L_i$ by conjugation. Each map $D\to P_i\times P_j$ for $i\ne j$ is onto because $A_i A_j=F$.

We verify that $H_2(B;\mathbb Q)$ has weights at least two by checking **all three** terms in total degree two for the second extension of (6).

* The term $(2,0)$ is $H_2(D;\mathbb Q)$, already covered by the central filtration calculation.
* For $(0,2)$ the Künneth decomposition consists only of $V_i\otimes V_j$, $i<j$, because all $L_i$ are free. The $D$-coinvariants are the tensor of the separate coinvariants by pair surjectivity. Each $(V_i)_{P_i}$ is the rationalization of $\gamma_r U_i/\gamma_{r+1}U_i$ with scalar $2^r$.
* For $(1,1)$ consider $H_1(D;V_i)$. Put $Y=\ker(D\to P_i)$. The terms of total degree one for this extension are $H_1(P_i;V_i)$ and $(H_1(Y;\mathbb Q)\otimes V_i)_{P_i}$ since $Y$ acts trivially on $V_i$. The first is $H_3(P_i;\mathbb Q)$ as in §2. Filter $Y$ by $Y\cap\gamma_j D$ and take the images in $Y_{\rm ab}$. The filtration is finite, with trivial conjugation action on the graded pieces and scalar $2^j$ by restriction from $\gamma_j D/\gamma_{j+1}D$ and passage to a quotient. After tensoring with $V_i$ and taking coinvariants, each graded piece of the image filtration is a **quotient** of the tensor of the old piece with $(V_i)_{P_i}$, by right exactness. This proves weights at least $1+r$ there. Injectivity after taking these coinvariants is neither required nor asserted.

For the first extension of (6), the three terms are now $H_2(B;\mathbb Q)$, $H_1(B;Z\otimes\mathbb Q)$ and $(\bigwedge^2(Z\otimes\mathbb Q))_B$. The last is a quotient with weights at least four. The middle term has weights at least three by the filtration of $Z$ and the homology exact sequences for its successive pieces. Indeed $H_1(B;\mathbb Q)$ is a quotient of $F_{\rm ab}\otimes\mathbb Q$ with scalar two, and each piece has trivial $B$ action and weights at least two. This proves (4) for $k$ and closes the induction. In particular there is no use of (4) for $k$ to bound $K_i$ at that same step.

## 4. Application to free cancellation

Let $E$ be a finite nonempty labelled clause set with surjective letter maps $x_1,\ldots,x_p$. The join of several maps is the equivalence on clauses generated by equality at any one of these maps. Say it is connected when there is just one class. For now suppose every triple join is connected. We prove that every integral vector $v$ with zero sums on all letter fibres has a positive multiple realized by a signed word cancelling freely at all slots.

Choose a base clause and erase it and its letters to form pointed free groups. For two projections the assertion even holds integrally by decomposing the signed bipartite graph into alternating circuits. For one projection it is immediate. Inductively obtain a word of a positive multiple of $v$ cancelling at all but the last slot and erase the base. Write $D_0$ for the pointed clause group, $p_i$ for the pointed projections and $N_i$ for the corresponding kernels. Let $F$ now be the last letter group, with projection $p_*$, and set $A_i=p_*(N_i)$ for the $k=p-1$ earlier slots. The quotient by $A_i$ is free on the pointed join classes of that pair since the relations only identify letters. Taking two such kernels gives the quotient on the triple join, so $A_i A_j=F$. These are exactly the hypotheses above, including the compatibility of the squaring maps. The last projection $z$ of the word lies in every $A_i$ and in $\gamma_2 F$ by the counts.

For $k=2$ one has $A_1\cap A_2\cap\gamma_2 F=[A_1,A_2]$. In the quotient by the right side the two subgroups commute. Lift the free basis of the quotient by one into the other, in both directions. Each subgroup is generated by its section and their central intersection. Thus the derived subgroup is the product of the derived groups of the two sections, detected separately by projection. For $k\ge3$ first raise the depth of $z$ to at least $r=k-1$. At depth $j<r$ replace the pointed clause word $w$ by
$$
                         w^{2^j}\phi(w)^{-1}.
$$
The projected depth increases because the graded action is $2^j$, and the counts multiply by $2^j-2>0$. No earlier identity is disturbed.

Now modulo $J$ the last projection belongs to $Z$ from §3. Choose an integer polynomial $Q$ killing $Z\otimes\mathbb Q$ under $\phi$ with $Q(2)\ne0$, as supplied above. For $Q(X)=\sum q_j X^j$ replace the word by the product of $\phi^j(w)^{q_j}$ in increasing order. Its counts multiply by $Q(2)$, its earlier projections still vanish and its last projection has torsion image in the **abelian** group $Z$. Take a positive power to put that projection in $J$ itself, inverting the word if necessary to correct the sign of the multiple.

Finally every generator of $J$ lifts by choosing its inputs in the $N_i$ separately. The resulting bracket cancels at all earlier slots and has zero counts. Remove such a lift of the last projection. Undo pointing by substituting $e o^{-1}$ for each nonbase clause generator $e$ with base clause $o$, restoring the erased count by total sum zero. This proves the claimed rational lifting.

The same argument permits an ordering in which, at each elimination of a last slot, only triples containing it in the current list have to be connected. One can stop with any sublist already known to admit rational lifting, for instance four arbitrary projections by [Belhia, Theorem 2](https://hexagonmath.org/pdf/2612.06077v1#page=3). Equivalently for that version one can start with four slots and append any number of further projections, provided every triple involving an appended projection is connected. Duplicated slots may first be erased. This does not cover all disconnected joins.

Apply rational elimination and [pinned transfer §§1–3](pinned-transfer.md) to a finite equal-marginal law with positive diagonal satisfying these join hypotheses. This proves its uniform positive same-set hitting assertion. The same proof gives the interior-law comparison there for different tests. The external analytic input is [Costa v2, Lemma 3.1 and Proposition 3.2](https://arxiv.org/pdf/2612.39308v2#page=6), not a higher-arity statement attributed to that paper.

## 5. A nonabelian example with all pairs disconnected

Let $G$ be a fixed finite group, let $a_1,\ldots,a_p\in G$ be distinct and take the random array
$$
                  (U a_i^D)_{i=1}^p
$$
with $U$ uniform, and $D$ taking values zero and one with equal probabilities independently. For a set $I$ of slots the join classes correspond to the left cosets of
$$
            \langle a_i^{-1}a_j: i,j\in I\rangle.
$$
Indeed, the diagonal clause at a letter identifies it across all slots in $I$. A nonconstant clause then allows precisely the moves from $x$ to $x a_i^{-1}a_j$. The marginals are uniform. If each triple generates in this sense, for every fixed $\delta>0$ and all sufficiently large $d$, every subset of $G^d$ of density at least $\delta$ contains $\gg (2|G|)^d$ ordered arrays of this form with a common nonzero bit mask in place of $D$. Distinct choices give distinct arrays since the equality pattern in each coordinate determines the bit, then the first slot determines $U$. The empty mask costs $|G|^d$ arrays.

For example, for any fixed $p\ge3$ choose a prime $\ell\ge\max(p,3)$, and use the Heisenberg group with product
$$
       (x,y,z)(a,b,c)=(x+a,y+b,z+c+xb)\qquad\text{over }\mathbb F_\ell .
$$
Take $a_t=(t,t^2,0)$ at $p$ distinct parameters. The two differences from the first to the other two in any triple project onto independent vectors by the Vandermonde determinant. Their commutator generates the centre because its last coordinate is that nonzero determinant up to sign. Thus that triple generates the whole group. Every pair generates a cyclic subgroup of order $\ell$ and has $\ell^2$ components. This shows a strict enlargement of the support condition alone. It does not assert a separation between all available methods of proving recurrence.

[DATA] [check_triple_joins.py](check_triple_joins.py) checked all joins of two and three slots at $\ell=p=5,7$ by connecting the actual shifted letters. For an application to six cells see [grid entropy](grid-entropy.md).
