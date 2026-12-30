# Small cyclic sections at every strength

[Proof, provisional, priority independent review] For every fixed $2\le t<r$ there are constants $c,C>0$ such that at **every sufficiently large admissible order** $N$ there is a full $S(t,r,N)$ and a colouring in at most $C$ colours with at most
$$
             N^{t+1}\exp(-c\log N/\log\log N)                    \tag{1}
$$
monochromatic four-block sets of span at most $4(r-t)+t+1$ having exactly $t-2$ common points. For $t=2$ these are all targets. This strengthens the rate of [anchored stars](anchored-stars.md). Sections 1–5 construct a partial design on all $t$-sets with affinely independent projections and estimate its witnesses without any external existence theorem. Section 6 uses [Keevash, Theorem 1.4](https://arxiv.org/pdf/1401.3665#page=2) for the complete and typical host cases. The cyclic section method originates in the peer [circle stars](../circle-stars.md), with the pair-design version in [circle design](circle-design.md).

## 1. A finite refinement of any regular block cover

Let a fixed $t$-graph $G$ have a multiset of $r$-cliques in which every edge occurs exactly $\lambda>0$ times. For some fixed $b_1$ there is a decomposition after replacing each vertex by a fibre of $b_1$ points. More precisely, every $t$-set projecting bijectively to an edge of $G$ lies in exactly one lifted block and every lifted block projects bijectively to one of the cliques.

To prove this, when $\lambda=1$ take $b_1=1$. Otherwise repeat every clique $\lambda^{a-1}$ times to obtain multiplicity $L=\lambda^a$ with every maximal prime power in $L$ larger than $2\binom rt+1$. Identify a set of $L$ labels with the product of those finite fields. At each edge index its containing clique occurrences bijectively by the labels, independently for different edges.

At every base vertex use one label slot for each incident edge. Pad to a common number $s$ of slots by free coordinates. Thus $b_1=L^s$. At a given clique occurrence $D$, on the $r$ points imposed over it, require for each $T\in\binom Dt$ that the sum of its $t$ slots addressed by $T$ equals the label of $D$ at $T$. Work in each field separately. These equations use disjoint coordinates. For a fixed $t$-set of positions $U\subset D$ their solution space projects onto **exactly** the assignments on $U$ satisfying the one equation at $U$, since every other equation has a free slot outside $U$.

We may restrict this solution space further so that each such projection is one-to-one as well as onto. In its homogeneous translation space, of dimension $rs-\binom rt$, each projection has rank $ts-1$. Sample $ts-1$ independent uniform random vectors (with replacement). Under any one projection the probability their images fail to span the full target is at most $\sum_{j\ge1} |F|^{-j}=1/(|F|-1)$, by sequential exposure in the field $F$. The choice of field sizes gives positive probability of success simultaneously. Take the span of a successful list and translate by one solution. Do this for every occurrence and field separately. Given actual points above $T$, their slot sum first identifies the unique occurrence, then the projection isomorphisms recover one entire block. This proves the refinement.

## 2. Affine geometry and the base

Fix a prime $R>r$, set $V=\mathbb F_R^d$ and $M=R^d$. Use the $t$-graph of affinely independent $t$-sets. Every edge determines one affine $(t-1)$-flat $F$. Inside each such flat take all $r$-sets in which every $t$ points are affinely independent, called arcs here. A tuple of distinct field parameters $a$ gives such an arc via $(a,a^2,\ldots,a^{t-1})$, by the Vandermonde determinant. Affine changes of coordinates are transitive on affine bases. Thus the fixed finite geometry on a flat has a positive common covering multiplicity. Apply §1 **inside each flat** with its own identification of the same $b_1$ labels at each point. Reuse these labels from flat to flat. No two flat refinements could cover the same eligible $t$-tuple since its flat is unique. The finite size $b_1$ is independent of $d$.

We will further enlarge the points by independent formal coordinates. The geometric block of an occurrence is its $r$-point arc $B\subset F$. Every eligible $t$-tuple of actual points first specifies the unique flat and the unique refined occurrence from §1, and then the remaining coordinates are completed with any $t$ inputs in that occurrence. The following construction supplies the latter property.

## 3. Sections on a flat

Let $q=1+R!K d$ with $K$ a large fixed integer, and write $A=\mathbb Z/q$. All positive integers up to $R$ are units. In particular $R^{t-1}$ is a unit. Use the same formal group $W$ as [circle design §2](circle-design.md) for $m=O_{t,r,\eta}(d)$ independent linear forms into $\mathbb F_R$. Substitutions $w\mapsto \lambda w+v$ for any $v\in V$ and any $\lambda\ne0$ in $\mathbb F_R$ act by additive automorphisms, by the same componentwise composition and constant adjustment. Those preserving $F$ preserve the kernel $W_F$ of restriction.

For every fixed $\eta>0$ take $K$ and then $m/d$ sufficiently large. We have simultaneous sections
$$
       R_F(v)|_F=v,\qquad |R_F(v)(w)|_q\le\eta q\quad(w\notin F)
          \qquad(v\in A^F).                                      \tag{2}
$$
For details, write $F=p_0+U$ with $\dim U=t-1$ and choose one representative $g$ of each one-dimensional subspace of the dual of $U$. Include also $g=0$. Group the forms by their exact restriction to $U$, using the lists for these representatives. For every $F$ each such list has at least $q$ elements with probability tending to one by the binomial tail and union bound over $O_{R,t}(M^t)$ flats, taking $m/d$ sufficiently large. At $w\notin F$, with $p\in F$, the variables $R[\ell_j(w)=\ell_j(p)]-1$ are independent centred even conditional on the restrictions for this particular flat. Thus by the same bounded range estimate the sums over all prefixes up to $q$ have absolute value at most $\eta q/C_0$ simultaneously, using a constant $C_0$ larger than the total number of pairs of a point and a representative per flat plus one. The failure probability is at most $O_{R,t}(M^{t+1}q)\exp(-2\eta^2q/(C_0 R)^2)$ apart from the list lengths. This tends to zero by choosing $K$ first.

For $u,p\in F$, putting $f=|F|=R^{t-1}$, the sum over the nonzero representatives satisfies
$$
       \sum_g \big(R[g(u-p)=0]-1\big)= f[\,u=p\,]-1.
$$
Indeed for a nonzero difference the kernel has $(R^{t-2}-1)/(R-1)$ projective directions among the $(R^{t-1}-1)/(R-1)$ directions. For each $p$ use the prefix length representing $v_p/f$ modulo $q$ in each nonzero representative list with that $p$ as centre. This gives $v-\bar v$ on $F$, with $\bar v=\sum_p v_p/f$. The zero-restriction list at $p_0$ with prefix length representing $\bar v/(R-1)$ gives the missing constant. All summands are formal functions in $W$. Their number of prefixes is at most $C_0$, proving (2) including surjectivity.

## 4. Selected positions and all tests

Use one sail coordinate $L$ and independent pairs of formal coordinates $X_\theta^+,X_\theta^-$ on each actual point. The finite index $\theta$ consists of the following choices.

* Two permutations $\sigma_+,\sigma_-$ taking roles $0,\ldots,r-1$ to the positions of a sorted geometric block.
* For every leaf role $j=t-1,\ldots,r-1$ and each sign, a tuple $(\lambda,\mu_0,\dots,\mu_{t-2})$ in $\mathbb F_R$ with $\lambda\ne0$ and $\lambda+\sum_i\mu_i=1$.

Use all such choices. At a fixed block $B$ and sign use $\sigma_\pm$ to put the points in roles and denote the first $t-1$ of them by $a_0,\ldots,a_{t-2}$. The first leaf $c_B$ is the point at role $t-1$ for that ordering. For each leaf role the given tuple supplies the automorphism induced by
$$
                         w\mapsto\lambda w+\sum_i\mu_i a_i .
\tag{3}
$$
This map preserves $F$ and is a bijection on it. The two signs have their own orderings and hence their own reference points.

As in [circle design §3](circle-design.md), first prescribe the restrictions of **every** formal coordinate to the full flat $F$, including positions not in $B$. Fix a deterministic ordering of each flat. For each formal coordinate and each evaluation point use a polynomial of degree less than $t$ on the $r$ positions of $B$ in its ordinary sorted order. Use the integer roles $0,\ldots,r-1$ in the ring $A$. Any $t$ rows determine all by the invertible Vandermonde matrix. The colour records all these selected values in a fixed fine interval partition. Write $\mathcal U$ for the set of bin representatives occurring in the colour record. Its cardinality is bounded only in terms of $R,t,r$ and the number of formal coordinates, independent of the number of bins.

For each raw expression $Z$ below, replace it by $Z^\circ=Z-R_F(Z|_F)$ in $W_F$. Each test requires these corrected expressions to be evaluations of one polynomial in its roles of degree below $t$ with coefficients in $W_F$. This is an $A$-module, so interpolation applies.

* On the ordinary sorted roles $j$ the sail test uses $L-j^t D\mathbf1$, with $D$ depending only on the colour.
* For each $\theta$ and both signs, at a shared role $i<t-1$ use
$$
                   X_\theta^\pm-X_\theta^\mp(c_B)\mathbf1
                            +[i=0]C\mathbf1 ,
\tag{4}
$$
  where the **current sign's** ordering specifies $c_B$, and both coordinates belong to that point. At a leaf role use $X_\theta^\pm$ composed with (3). Here $C$ also depends only on the colour.

Every raw restriction is known from the selected inputs, including the opposite coordinate evaluation in (4). On the remaining variables each test uses exactly one free coordinate per point and each coordinate once. The transformations on their fibres are bijective onto $W_F$ after correction. Thus all the choices give a transversal design of the required strength. Its full fibre size, including §1, is
$$
                   b_0=b_1|W|^{1+2|\Theta|}
                       =\exp(O_{t,r}(d\log d)).
$$

## 5. Exclusion in a common link

Fix an actual anchor of size $t-2$. In its link use the linear classification of [design stars §1](design-stars.md). We show every monochromatic witness contains an angle whose two geometric blocks span the same flat.

For a sail let $F$ be the flat of the transversal and $w$ the base centre. If $w\in F$, every spoke uses $t$ independent points of $F$ (the anchor, centre and hit), and thus lies over $F$. Otherwise at the three hits and the $t-2$ anchor positions, every $L(w)$ is selected in a spoke containing the relevant actual point and the actual centre. Thus at $t+1$ distinct roles the raw values $L(w)$ are close to $\mathcal U$. After subtracting $j^tD$ they are evaluations of a polynomial of degree below $t$ up to error $\eta q$. The signed minors of the $(t+1)$-by-$t$ matrix of powers $0,\ldots,t-1$ annihilate these polynomial values. Applied to the column $j^t$ they give a nonzero integer determinant. Hence as in [circle design §5](circle-design.md) choose $D$ avoiding all these finitely many approximate relations.

For the other case consider the universal pair, with geometric flats $F$ and $G$. If these differ, they intersect in exactly the $(t-2)$-flat spanned by the $t-1$ common base points. Choose the two orderings in $\theta$ to put the common actual points in the same initial roles, using plus for $F$ and minus for $G$. Put the two disjoint crossed pairs at the same two leaf roles. The two references $c_F,c_G$ are outside the other flat. In the plus test choose (3) at each matched leaf to send $c_G$ to its mate in $G$. This is possible because $c_G$ together with the common points is an affine basis of $G$ and the mate is outside the common span. Use the reverse choices in the minus test. All these choices occur among the indices in §4.

Evaluate plus at $c_G$ and minus at $c_F$ and add. At the $t-1$ common roles the raw sums are exactly $2[i=0]C$ by (4). At the two matched roles each raw sum consists of two selected values on the respective completing block. Thus the sum polynomial is specified to bounded errors at $t+1$ roles. Applying the same signed minors gives a relation with coefficient twice a nonzero minor at role zero. Choose $C$ to avoid all such relations. More explicitly, all coefficients are bounded integers depending only on $t,r$, and at most $2(t+1)$ representatives enter any right side. The avoidance principle in [circle design §5](circle-design.md) supplies a positive separation proportion first, uniformly over sets of this bounded size. Then choose the number of bins sufficiently large and $\eta$ sufficiently small that the total error after applying the minors is smaller than this separation. There is no circular dependence on $d$ or the number of forms.

Each projected anchor lies in $O_{R,t}(M^2)$ possible flats since specifying two additional points suffices. Each flat uses constantly many base points. Therefore, for fixed actual anchor, it supports $O_{R,t,r}(b^3)$ angles in the link inside it when the fibre size is $b$. Each extends in $O_r(1)$ ways. The total is $O_{t,r}(N^{t+1}/M)$, including after any independent transversal padding.

## 6. Completion on all admissible orders

Take $d=\lfloor c_*\log N/\log\log N\rfloor$ with $c_*>0$ sufficiently small for $b_0\le N^{1/2}$. Use the independent prime-factor padding of [anchored stars §5](anchored-stars.md) to obtain $b=b_0u$ and at most $N^{2/3}$ unused points. The resulting partial system covers precisely the $t$-sets avoiding unused points and projecting to affinely independent points of $V$.

The proof of [anchored stars §§4–5](anchored-stars.md) applies with this new definition of good. Here are the changes in the estimates. A good set of fewer than $t$ points has only $O_{R,t}(b+N^{2/3})$ bad choices of one additional point, by the size of its affine span. Thus the number of bad $t$-sets is $O(N^t/M)$, and each nongood $(t-1)$-set has no good extension. Retain all blocks of a randomly permuted auxiliary full design containing at least one bad $t$-set. At a fixed good witness $T$ the extra points in its auxiliary completion are uniform apart from the already exposed entries in the independent-sublist proof. At each reveal, a new bad $t$-set could only arise by hitting the affine span of one of constantly many $(t-1)$-subsets or an unused point. The cost is $O(1/M)$ at each step, since all previously seen subsets within that block of size at most $t$ are good up to the first failure. The probability of encountering one of the previously exposed images outside $T$ remains $O_r((\log N)^2/N)$. As $M=N^{o(1)}$, the independent-sublist bound and union bound are unchanged. This gives a combined packing with maximum missing $(t-1)$-degree $O(N/M)$.

Delete its blocks independently at rate $\delta=M^{-\gamma}$ with the same small fixed $\gamma$ as in that proof. The bounded-differences exponent is $\Omega(N/M^2)$, still sufficient for simultaneous estimates. The remaining graph is divisible and typical with error $o(\delta^{h^2})$ and density $N^{-o(1)}$ as required by the cited theorem. This costs $O(\delta N^t)$ exceptional blocks. Each belongs to at most $O_{t,r}(N)$ anchored targets in the final design. Since $M^{-\gamma}=\exp(-\Omega_{t,r}(\log N/\log\log N))$, this proves (1).

The method makes no claim about the order of magnitude without the prescribed intersection size when $t>2$.


## 7. Finite checks

[Data] [check_circle_anchors.py](check_circle_anchors.py), seed 11571061, tested $(t,r)=(2,3),(2,5),(3,5),(4,5)$. Over the field of order 53 with one padded slot it checked 1,484 projection ranks and the corresponding affine slot sums for 53 occurrences per case. Full rank checks the completion for every allowed input at that projection. The test on the two arcs over the field of order seven checked the affine substitutions by coordinate interpolation on independent roots, 5,600 reconstructions from sets of $t$ roles over a cyclic ring, and 1,100 signed-minor tests. Separate tests of (2) used all possible values of the last coefficient in cycles above a codimension-one flat, with 1,484 restriction tests and 360 exterior samples. Full cycles sum to zero outside, so the final partial cycle has absolute sum at most $R-1$ per prefix. These tests check algebraic steps. They do not sample the simultaneous random choice across all flats, the palette separation or the final design decomposition.

