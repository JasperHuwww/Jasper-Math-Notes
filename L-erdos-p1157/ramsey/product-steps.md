# Replacing step laws in direct products

[PROOF, local hand proof for independent audit] The density is fixed. All estimates allow completely arbitrary dependence of a subset on the coordinates of the product. The main new step here is to remove the generators of cyclic subgroups in parallel. The comparison on one abelian group is the removal argument in [abelian steps §1](../abelian-steps.md). For the application to varying simple factors we also give the representation argument, following [structure vs randomness §2](../structure-randomness.md) and [one row part](../one-part-counting.md).

## 1. Statements

For a finite group $G$ of order $n$ use the Latin table $L(x,y)=yx^{-1}$. A step $g$ gives the four cells
$$
     (x,y),\quad (xg,y),\quad (x,yg^{-1}),\quad (xg,yg^{-1}).       \tag{1}
$$
The middle two have the common entry $yg^{-1}x^{-1}$. For a subset $A$ of the table, let $Q_G(A)$ be the probability that all four cells are in $A$, for uniform independent $x,y,g$. More generally $Q_G(\mathbf A;\mu)$ uses four different tests $A_{ij}$ at $(xg^i,yg^{-j})$ and a step of law $\mu$, independent of the two uniform starting points. For a family of groups call the following the uniform square bound:
$$
           \forall\delta>0\quad\inf_{G,A:\ |A|\ge\delta |G|^2}
                               Q_G(A)>0.                         \tag{2}
$$
The identity step is included. This convention handles bounded orders and the trivial group. It has probability $1/n$ and can be dropped for large orders.

**Results.**

1. For every fixed $b$, all products of arbitrarily many groups of order at most $b$ satisfy (2). In particular this covers $H^m$ for every fixed nonabelian $H$ and unbounded $m$. The single abelian-subgroup sampling test in [abelian steps §3](../abelian-steps.md) can fail on every such family.
2. Any direct product of finite simple groups, with both orders and multiplicities unrestricted, satisfies (2) with one common bound. More generally one may use any family of factors in which the nonabelian factors have minimum nontrivial complex representation dimension tending to infinity with their order, and any abelian factors. One can also add arbitrary bounded-order factors as in part 1.
3. At a fixed positive density (2) gives $\Omega(n^3)$ distinct four-cell sets on at most seven vertices. A set has boundedly many descriptions by ordering its cells. It spans six vertices exactly when $g^2=1$ for $g\ne1$, and otherwise seven. If the proportion of elements squaring to the identity tends to zero, the span can be required to be seven. Any fixed finite colouring works by using a largest colour class of the dense subset. There is also a link application in §6.

The question after [Solymosi, Theorem 6, p. 6](https://arxiv.org/pdf/1309.0133#page=6) asks for the cubic order uniformly in the group. That theorem gives a bound of order $|H|n^2$ using an abelian subgroup $H$. Here transposing and inverting an input changes (1) into a repeated-diagonal rectangle of the usual product table. The existence result for all fixed sizes in [Nenadov–Sudakov–Tyomkyn](https://arxiv.org/abs/1902.07614) uses different bounds and spans. No priority claim is made. We do not obtain (2) for arbitrary finite groups.

## 2. A comparison for four unrelated tests

Suppose a family satisfies (2) with nondecreasing lower bound $c(\delta)$, for $0<\delta\le1$. Then for $G$ in the family
$$
          Q_G(\mathbf A;\mu)\ge\delta
                     \quad\Longrightarrow\quad
          Q_G(\mathbf A;U_G)\ge c(\delta)                          \tag{3}
$$
for **every** probability law $\mu$ on $G$. Choose a step $t$ with success at least $\delta$. Then
$$
          D'=\{(p,q):(p t^{i-1},q t^{-j})\in A_{ij}
                       \text{ for all }i,j\in\{0,1\}\}
$$
has density at least $\delta$, by taking $x=p t^{-1}$ and $y=q$ in the fixed-step count. Apply (2) to $D'$ with parameters $p,q,h$. From each of the four memberships choose its corresponding test $A_{ij}$. The selected row coordinates are $p t^{-1},ph$, the selected column coordinates are $q,qh^{-1}t^{-1}$. The common step is $t h$. The map $(p,q,h)\mapsto (p t^{-1},q,t h)$ preserves the uniform law. The initial shift of the row by $t^{-1}$ is important when $h,t$ need not commute. This proves (3). Conversely (3) implies (2) by testing a single set with $\mu$ concentrated at the identity.

We will use the conditional form of (3). For any collection of outside parameters with arbitrary joint law, suppose the remaining four tests can depend on the outside data. If the averaged success with a replacement law is at least $\delta$, a set of outside parameters of probability at least $\delta/2$ has conditional success at least $\delta/2$. Thus the averaged success with uniform step is at least
$$
                  \Phi_c(\delta)=(\delta/2)c(\delta/2).            \tag{4}
$$
The inner starting points must be uniform and independent given the outside data, and the step conditionally independent of them. There is no assumption of independence between tests. In particular vanishing success before a fixed number of such replacements forces vanishing afterwards.

For reference, the abelian input in (2) follows from [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6) on a four-partite tetrahedron. In additive notation take independent $s_{ij}\in G$, set $p=-s_{10}-s_{11},q=s_{01}+s_{11},h=\sum s_{ij}$. The face $(p+ih,q-jh)$ omits $s_{ij}$. The parametrization of $(p,q,h)$ has exactly $n$ preimages by fixing $s_{11}$. At $h=0$ the tetrahedra with all faces in the same set of density $\delta$ number at least $\delta n^3$ and are face-disjoint, since any three parameters then determine the fourth. Partite removal gives $\gg_\delta n^4$ tetrahedra and (2). Bounded orders are covered by the identity step. This argument also proves (3) directly for abelian groups by using any one prescribed $h$.

### Subgroups and products of steps

If $H\le G$ satisfies (2) uniformly and the step has the form $u h v$ for fixed $u,v\in G$, (3) compares any prescribed law for $h\in H$ with its uniform law. Partition $x u$ and $y v^{-1}$ into cosets $x_0 H,y_0 H$. Write $x=x_0 p u^{-1}$ and $y=y_0 q v$. The other two coordinates are $x_0 ph v$ and $y_0 qh^{-1}u^{-1}$. Each of the four tests is therefore a fixed test on the corresponding unshifted or shifted coordinates of $H$, as required in (4). The factors $u,v$ and the subgroup may depend on earlier outside samples. In particular the test functions can incorporate all the positions on unrelated outside coordinates.

A useful consequence is closure of (2) under a bounded number of independent subgroup factors. If $G=H_1\cdots H_d$ with unique representation, for $d$ bounded and subgroups from families satisfying (2), its uniform step is the product of independent uniform steps on these subgroups. Replace them by identities one at a time, conditioning on the other steps. More generally one may start with a mixture of such product laws having uniformly integrable densities relative to $U_G$, with no uniqueness requirement. If the uniform-step count vanishes, so does the mixture count by truncation, so (4) gives the same contradiction. Each drawn product must be reducible to the identity by these replacements, or to a step law already giving a uniform positive lower bound. This includes arbitrary semidirect products of two families satisfying (2). The bound obtained by this argument depends on $d$.

## 3. Bounded orders with no bound on the number of factors

Let $G=\prod_{\ell=1}^m G_\ell$, $|G_\ell|\le b$. In each factor order the nontrivial cyclic subgroups by nonincreasing order, padding with idle rounds to a total of $b$ rounds. There are at most $|G_\ell|-1$ such subgroups because their nonempty generator sets are disjoint. Start with independent uniform steps in all coordinates.

In the current round, at a coordinate processing $H\le G_\ell$, every element of $H$ still has at least $1/|G_\ell|$ mass. Indeed the only points previously reduced there are generators of earlier, distinct subgroups. Such a generator inside $H$ would generate a subgroup contained in $H$, impossible by the order of processing. The identity has only gained mass. Consequently the current law contains the subprobability
$$
                    (|H|/|G_\ell|)\,U_H.                          \tag{5}
$$
In this subprobability move the **generators of $H$ only** to the identity. Leave all other mass as it was. This removes exactly the initial mass at the generators, including when $H$ has proper nontrivial subgroups. The final law of every coordinate is the point mass at its identity.

Here is why one round costs just one application of (4), independently of $m$. Use independent flags selecting (5) with probability $|H|/|G_\ell|$, otherwise taking the normalized residual law. Idle coordinates are never selected. Ignore branches with zero probability. Condition on the flags and all unselected steps. Before the round the selected step is uniform on the **single abelian group** formed by the product of the selected cyclic subgroups. After the round the selected step has a law on the very same group. The unselected steps form a fixed outside multiplier. Apply the subgroup comparison, conditioning on cosets as above. Both laws have the same outside distribution. In particular this procedure need not select all coordinates at once, an event that could have vanishing probability.

At the end the count is the density of $A$ for a common test. Thus (2) holds with lower bound $\Phi_{c_{\rm ab}}^{\circ b}(\delta)$, where $c_{\rm ab}$ is any common bound on abelian groups. The proof also gives the uniform comparison with the identity step for four different tests on $G$.

An outside Latin table can be retained throughout. For a full Latin table on an independent coordinate, sample its ordered rectangle with matched antidiagonal uniformly, including trivial choices. This leaves four fixed tests on the product coordinates after conditioning, so the replacement is still valid. At the end, for every fixed starting cell of $G$, the remaining test on the outside table is the same at all four slots. Thus a uniform square bound on the outside table transfers to its direct product with $G$. One may eliminate a separate abelian coordinate of unrestricted size in one more round. The same proof in one fixed orientation holds for partial outside tables with the count normalized by the cube of their ambient order, by using a zero test for an undefined sampling branch and retaining the ambient denominator.

## 4. Checking the large-degree input

We record the precise uniformity used in the proof. If every nontrivial complex irreducible representation of $G$ has dimension at least $D$, then for each fixed $\delta>0$ the lower bound in (2) holds at that density provided $D\ge D_0(\delta)$. The proof here rederives the local argument with normalized inner products and real unit-bounded tests. The usual product convention $L_0(a,c)=ac$ is obtained from $L(x,y)=yx^{-1}$ by $(a,c)=(y,x^{-1})$. This is an exchange of input axes with bijections, preserving the ordered rectangle count for a common test.

Write $T_s(a,c)=(s c^{-1},a^{-1}s)$ for the opposite cell when the two intervening cells have symbol $s$. For real $k$ put
$$
 \Box k(a,a',c,c')=k(a,c)k(a',c)k(a,c')k(a',c'),\qquad
             U(k)=\mathbb E\Box k .
$$
Let $W$ act on the four-variable functions by averaging the pullbacks of $T_s$ on both diagonally indexed cells. It is self-adjoint since each $T_s$ is involutive. The rectangle form with three other real unit-bounded functions and $k$ on the opposite cell satisfies
$$
       |\mathcal R(f,g,h,k)|^8\le\|W\Box k\|_2^2
                 \le U(k)+D^{-1}+D^{-2}.                        \tag{6}
$$
For the first inequality write the form as
$\mathbb E_{a,c,s} f(a,c)g(s c^{-1},c)h(a,a^{-1}s)k(T_s(a,c))$.
Cauchy removes $f$, doubling $s$. At fixed $s,s'$ the other two tests become bounded functions of $a$ and $c$ separately. Two more applications of Cauchy bound this pairing by $U((k\circ T_s)(k\circ T_{s'}))^{1/4}$. Take the fourth power after averaging over $s,s'$. The box product commutes with the exchange of the two axes, giving the first inequality.

For the second, the random permutation averaged in $W^2$ is simultaneous left multiplication of both rows by $z$ and simultaneous right multiplication of both columns by $w^{-1}zw$, where $z,w$ are independent uniform group elements. This follows by composing $T_{s'}T_s$ with $z=s's^{-1},w=s$. On row and column isotypic components one can use the left action by the inverse on row arguments and the right action on column arguments. Averaging over $w$ gives the normalized character $\chi_\sigma(z)/d_\sigma$ of the column representation by Schur's lemma. Averaging against the row representation at $z^{-1}$ gives zero for inequivalent types and the scalar $1/d_\sigma^2$ on the matching type by character orthogonality. In particular apart from the two invariant types together, the operator norm is at most $D^{-2}$. The projection onto those two invariant spaces together averages independently over row and column translations. Its functions depend on $r=a^{-1}a'$ and $t=c'c^{-1}$.

At fixed $r$ the value of the projection of $\Box k$ is
$$
       Q_r(t)=\mathbb E_{a,c} m_a(c)m_a(tc),\qquad
                   m_a(c)=k(a,c)k(ar,c).
$$
This is a positive definite function. Indeed it is an average of autocorrelations of the left regular action, with inversion harmless for this real autocorrelation. With Fourier transform $\widehat Q(\pi)=\mathbb E_t Q(t)\pi(t)^*$ its matrices are positive semidefinite, and $\sum_\pi d_\pi\operatorname{tr}\widehat Q(\pi)=Q(1)\le1$. For a nontrivial type the largest eigenvalue is at most $1/D$. Thus Plancherel bounds the nonconstant squared mass by $1/D$. The constant part contributes $(\mathbb E_a|\mathbb E_c m_a(c)|^2)^2$, bounded by $\mathbb E_a|\mathbb E_c m_a(c)|^2$. Averaging over $r$ gives $U(k)$, proving (6).

For a real unit-bounded test, $U(k)\le4\|k\|_{\rm cut}$ in the normalized rectangle cut norm. Freeze the opposite corner and test against two functions with values in $[-1,1]$, splitting each into its positive and negative parts and integrating level sets. Hence either of the two diagonal inputs can be estimated with modulus $\omega(z)=(4z)^{1/8}$ and additive error $\eta=(D^{-1}+D^{-2})^{1/8}$.

For completeness here is the positivity step of [one row part](../one-part-counting.md). Write $F=1_A$, $b_0=\delta/2$, $\tau=\delta b_0^4/64$. For a partition of the rows use the average of $F$ over the row part separately at each column. Starting with $m$ parts, choose $\epsilon(m)>0$ with $2\omega(\epsilon(m))\le(b_0^4/8)(\delta/(4m))^2$. Refine by splitting along a row side of a rectangle witnessing cut error $>\epsilon(m)$ until the residual has cut norm at most $\epsilon(m)$. Each split raises the normalized squared norm of the average by at least $\epsilon(m)^2$ by orthogonal projection. The new partition has at most $m2^{\lceil\epsilon(m)^{-2}\rceil}$ parts. Repeat, beginning from one part. Within at most $\lfloor\tau^{-2}\rfloor+1$ stages there is a start/end pair of averages $P,P'$ with $\|P'-P\|_2\le\tau$ and $\|F-P'\|_{\rm cut}\le\epsilon(m)$. Here $m$, the starting number, is bounded in terms of $\delta$ alone.

Some starting part $X$ has mass $\alpha\ge\delta/(4m)$, density of $F$ at least $b_0$ and conditional mean of $|P'-P|$ at most $b_0^4/8$. Indeed parts failing the three tests account for at most $\delta/4,\delta/2,\delta/8$ of the total normalized marked mass respectively. Restrict both rows to $X$. Replacing the two diagonal slots by $P'$ there costs at most $2(\omega(\epsilon(m))+\eta)$, since row masking cannot increase cut norm. Replacing these by $P$ costs at most $2\alpha^2 b_0^4/8$, by uniformity of each diagonal cell conditionally on the two row restrictions. The resulting average with the row masks, writing $p(c)=P(a,c)$ for $a\in X$, is
$$
       \mathbb E_s\big(\mathbb E_a 1_X(a) F(a,a^{-1}s)
                                    p(a^{-1}s)\big)^2
            \ \ge\ \alpha^2(\mathbb E_c p(c)^2)^2
            \ \ge\ \alpha^2 b_0^4 .
$$
Take $D_0(\delta)$ large enough to have $2\eta\le(b_0^4/8)(\delta/(4m))^2$ for all possible starting $m$. The original count is at least $\alpha^2 b_0^4/2$. This gives the asserted uniform positive bound. This implication uses no assumption on a quotient.

## 5. Splitting at one fixed representation threshold

Let $S$ be a nonabelian finite simple group. Any nontrivial irreducible unitary representation of dimension $d$ is faithful. In its image the nearest nonidentity element $u$ to the identity has operator distance $r\ge1/2$. Otherwise any two conjugates $v,w$ of $u$ have commutator distance at most
$$
   \|vw-wv\|=\|(v-I)(w-I)-(w-I)(v-I)\|\le2r^2<r,
$$
so they commute. The conjugates generate a nontrivial abelian normal subgroup, a contradiction. Thus the image is $1/2$-separated in $U(d)$, whose compactness bounds its size in terms of $d$ only. This avoids any classification of simple groups.

Fix the requested density $\delta$. Use $D_0(\delta/2)$ from §4 and choose a size cutoff $b=b(\delta)$ past which every nonabelian simple factor has minimum dimension at least that threshold. In the more general family of §1 this follows by hypothesis. All the large nonabelian factors together have the same dimension lower bound, since a nontrivial representation restricts nontrivially to at least one factor and decomposes there into irreducibles. Thus the product of those factors has the §4 lower bound at density $\delta/2$, including the case of the empty product.

First replace all bounded nonabelian factors by the identity law using §3, and replace the whole abelian product by identity in one further step. Now average over their starting points. On at least a $\delta/2$ fraction of these choices the subset on the large product has density at least $\delta/2$. Section 4 gives a fixed positive lower bound on the resulting count. Use (4) backwards through at most $b+1$ rounds. The cutoff was chosen from the **original** density, before any losses. There is no need to have a growing degree threshold on a moving tail of the product. This proves part 2 of §1.

## 6. Consequences in other hosts

* A product of any number of alternating groups of degrees at least five is allowed. All products of symmetric groups are allowed as well: split off the product of the alternating groups as a normal subgroup and use the complement generated in each coordinate by one transposition. The finitely many smaller degrees can instead be included directly in §3. These bounds also cover arbitrary permutation actions in semidirect products of two such families, by §2.
* Suppose in a partial $S(t,r,n)$ that on $\Omega(n^{t-2})$ links at $(t-2)$-sets there is an injective projection of $\Omega(n^2)$ distinct link blocks to triples in three disjoint parts of a group table from a family as in (2) of order $O(n)$. More precisely the three parts admit separate injective reindexings and the projected triples are cells in the group coordinates. For a fixed finite palette the largest colour among the union of the chosen blocks has $\Omega(n^2)$ cells at each of $\Omega(n^{t-2})$ links by bounded multiplicity, as in [outer support §1](outer-support.md). Apply (2) to this colour in each link. A projected four-set lifts to a set of four blocks spanning at most $(t-2)+7+4(r-t-1)=4(r-t)+t+1$ points. At a given link there is no duplication since we selected one cell per block and one block per cell. Across links there are at most $\binom{r}{t-2}$ descriptions per output. Thus the count is $\Omega(n^{t+1})$. This hypothesis does not presume abelian charts or a lower bound for grid density.
* For example, take any group $G$ as in part 1 or 2, of order $n$. On three disjoint copies use its transversal triples with one point from each copy. Inside each copy put any Steiner triple system of order $n$ when available. This gives a Steiner triple system of order $3n$ by checking within-copy and between-copy pairs. The transversal part already gives the asserted cubic bound for all fixed palettes. This construction only concerns those orders admitting the inside systems.

## 7. A four-cell result with only a palette bound on one factor

Suppose $G=H K$ as a set, with $H$ a subgroup satisfying the uniform density bound (2) and $K$ a subgroup having only a uniform monochromatic square bound for each fixed palette, including trivial choices. For example $K$ can be nilpotent of fixed class by [nilpotent palettes §§1–2](nilpotent-palettes.md). No normality is required. Then $G$ has the latter palette bound as well.

Indeed independent uniform $h\in H,k\in K$ give a uniform step $hk$ since every fibre has size $|H\cap K|$. For each colour, (4) and the two-sided translate comparison allow the replacement $hk\to k$ when testing for vanishing, conditioning on $k$ first. After replacement partition $x,y$ into left cosets of $K$. With $x=x_0 p,y=y_0 q$ the four cells project to the same square pattern for $p,q,k$ in $K$. On each pair of cosets use the palette bound and sum over colours before averaging over cosets. Some colour then has a fixed positive lower bound after replacement, hence also before. The same argument for $G=K H$ uses the multiplier on the other side. Removing a sufficiently small fixed fraction of cells does not affect the conclusion for an otherwise full colouring: fill the holes and subtract at most four times their relative density by the uniformity of each slot. This proof does not transfer a density conclusion from a palette hypothesis. For the input on $K$ at size four, in the notation of nilpotent palettes the step of (1) is $g_1^{-1}$.

## 8. Finite tests

[DATA] [check_product_steps.py](check_product_steps.py), seed 1157764. The tests checked the abelian tetrahedron parametrization on 60,710 tuples, including every cyclic order from one to twelve. They checked 388,641 noncommutative pullback identities and the same number of operator compositions, as well as 22,400 two-sided translate identities. The reversed order in the step would fail on 281,208 of the pullback tests. In 16 schedules the 72 cyclic subgroup stages included 30 nonidentity nongenerators that had to be retained. The four direct products tested 15 simultaneous rounds and 115 conditional distributions with integer weights. The masks in these product experiments depend jointly on the coordinates. The tests do not certify the uniform constants or the representation-theoretic estimates.

