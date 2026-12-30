# Four consecutive powers forced to be sparse by doubled rows

[PROOF, provisional reduction with positive cases] This concerns the remaining multiplicity problem of [domino groups §§4–6](../domino-groups.md). It starts **after** the partial group representation there, and does not require either additional coverage test of §5. Its conclusion rules out multiplicity two if four-term progressions have a uniform density bound in the modelling groups. The newer [pointed rows §§1–4](../pointed-rows.md) reduces that requirement to three terms. No such input for arbitrary finite groups is assumed. Sections 4–5 below give a separate joint constraint using only square and cube control, and §6 gives further families with the progression input.

## 1. Local constraint

Consider a contrary sequence of partial Latin tables in the half regime, with $o(n^3)$ four-sets on at most seven points. Discard $o(n^2)$ incidences and $o(n)$ vertices per part as in domino groups §4. Suppose on all remaining incidences
$$
                     \alpha(x)\beta(y)=\gamma(z)
$$
in a group $L$ of order $(1+o(1))n$, with $\gamma$ injective and both other maps of multiplicity at most two. All retained vertices have degree $(1/2+o(1))n$ uniformly. The three active flips hold outside $o(n^3)$ ordered pairs: given two retained triples with a common vertex, exactly one of the opposite pairs is covered. This follows by [half cap §§1,7](../half-cap.md), also after these deletions since the three shadow cuts are unchanged up to vanishing errors.

Let $A$ be the set of row images of multiplicity two, $B$ the set of column images of positive multiplicity. For $b\in B$ take a single physical column $y_b$ with that image. For $a\in A$ the two rows above $a$ have disjoint neighbourhoods by column-symbol uniqueness and injectivity of $\gamma$. Their degrees sum to $n-o(n)$. Thus for all but $o(n^2)$ choices $a,b$ exactly one of the two rows meets $y_b$. Denote its index by $p_a(b)\in\{0,1\}$, numbering the rows arbitrarily. In particular $(y_b,ab)$ is covered in the column-symbol shadow, writing the symbol by its image. Absent symbols or columns cause no extra assumption here. They are either outside the tested domain or already included in the exceptional set.

For independent uniform $a,g,b\in L$ we claim
$$
   \mathbb E 1_A(ag^{-1})1_A(a)1_A(ag)1_A(ag^2)1_B(b)1_B(gb)
                                      =o(1).                       \tag{1}
$$
Work on a successful triple in this product and abbreviate $a_i=ag^i$, $b_j=g^j b$. In positions $(-1,1),(0,0),(0,1),(1,0),(1,1),(2,0)$ require the unique chosen rows. This costs $o(1)$ in ambient probability: for each fixed $g$ each pair of labels is uniform before requiring the product of indicators. All those positions use symbol $ag^{i+j}b$.

If the two choices at row label $a_0$ were the same physical row, the matched edges at that row in columns $b_0,b_1$ would have **both** opposite pairs covered by positions $(1,0),(-1,1)$. The row flip therefore forces different choices. At row label $a_1$ use positions $(2,0),(0,1)$ for the same conclusion. Now the two cells $(0,1),(1,0)$ use the same physical symbol by injectivity and $a_0 b_1=a_1 b_0$. The opposite row-column pairs are **both absent** by the two different choices and disjointness. This violates the symbol flip.

Each relevant row-flip sample determines the ordered columns and the row image. Hence it recovers $g=b_1 b_0^{-1}$ and $a$ in the indicated test. The symbol-flip sample also recovers the data. Thus exceptional active pairs cost $o(n^3)$ triples, with no division by the density of $A$ or a conditioning on a rare key. The identity step costs $O(1/n)$. This proves (1). The argument allows elements of order two or three and two columns of the same image outside the selected representatives.

## 2. Transfer from progressions

Suppose the group family satisfies, for every fixed $\delta>0$,
$$
  |S|\ge\delta|L|\quad\Longrightarrow\quad
  \mathbb E_{a,g}\prod_{i=-1}^2 1_S(ag^i)\ge c(\delta)>0.          \tag{2}
$$
If $A$ had positive density then for a positive fraction of $z\in L$ the set $S_z=A\cap zB^{-1}$ would have density bounded below, since $|B|\ge (1/2-o(1))n$. Apply (2) to these sets and average. Put $b=a^{-1}z$. The change from $(a,g,z)$ to $(a,g,b)$ preserves the uniform law. The requirements on $B$ from $i=0,-1$ are exactly $b,gb\in B$. Dropping the other two requirements gives a positive lower bound in (1), a contradiction. Thus $|A|=o(n)$. Apply the same proof to the transposed table with all three maps inverted to exclude doubled columns. Delete one vertex per remaining doubled image. Now [group gap](../group-gap.md) applies to the partial table embedded in $L$, contradicting the original count. The argument does not require a fixed pivot for that last theorem.

If both sets of doubled images have positive density, (2) can be replaced by its three-term version. Use the same averaging with $B$ now the doubled column set and $i=-1,0,1$. Use **both** physical columns over $b$ and one over $gb$. For a doubled row label $a$ the choices on the two columns over $b$ must be opposite since a fixed physical row cannot repeat symbol $ab$. At least one choice agrees with the choice over $gb$, contradicting the row flip using the two neighbouring doubled rows as in §1. The exceptional set counts have at most a fixed extra factor. This shorter argument alone does not exclude doubling on just one side.

## 3. Sufficient inputs for (2)

* If for every fixed positive integer $d$ the law of $g^d$ for uniform $g$ is uniformly absolutely continuous relative to uniform on the family, then (2) holds. The meaning is that sets of uniform mass tending to zero have power mass tending to zero. This applies, for example, along sequences with least prime divisor of the order tending to infinity. Indeed each fixed power is eventually a bijection by an inverse exponent modulo the group order. At density $\delta$, take an interval of fixed length $m$ in which every subset of density at least $\delta/2$ has a nonconstant four-term arithmetic progression. This finite consequence follows also from [exact histograms §2](exact-histograms.md) with one scale, matrices $0,1,2,3$, and removal of the $O(m)$ zero steps from the $\gg_\delta m^2$ pairs. A positive fraction of lists $a,ag,\ldots,ag^{m-1}$ visit $S$ in at least that density of indices. Some fixed index progression thus works with positive probability on a subsequence. Its starting group element is uniform independently of $g$, and its step has the fixed power law. If (2) failed, the uniform-step success function after averaging the starting point would tend to zero in $L^1$, hence also under this power law by level sets. This is a contradiction. This argument concerns uniform steps, including repetitions, even if a progression of indices revisits a group element.
* For arbitrary products of groups of bounded order and an unrestricted abelian group, (2) follows by the step schedule of [product steps §3](product-steps.md) with a different four-test comparison. On an abelian group $H$ a positive count for $A_i(x+i g)$, $0\le i<4$, at one prescribed step implies a positive count at uniform step. With independent $s_i\in H$ set $x=-\sum i s_i,\ g=\sum s_i$. Each test omits its own variable. The map onto $(x,g)$ has equal fibres since columns zero and one already give a bijection in their two variables. Prescribed-step successes give a positive density of face-disjoint tetrahedra on the $|H|^3$ scale. [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6) gives the uniform count. In a simultaneous round, the selected cyclic groups in different coordinates commute with the outside step. Condition on that step and on a left coset of the selected product. Thus the four changed tests have the indicated additive form inside this product. Move generators to zero in order of decreasing cyclic subgroup size as in the cited proof. Finally eliminate the abelian factor in one round. The number of rounds is bounded, and initial exponent $-1$ is just a change of uniform starting point.
* The same abelian comparison gives (2) if a mixture of uniform abelian subgroup laws satisfies [abelian steps (3)](../abelian-steps.md), by averaging over starting cosets and applying uniform integrability. This includes the random class-two examples in [isotropic steps](isotropic-steps.md) under their stated high-probability hypotheses.

The noncommuting two-sided multiplier comparison for **squares** in product steps §2 does not immediately extend to these four-term tests: $(u h v)^i$ need not separate into fixed outside words and $h^i$. Also (2) is a density assertion at the full $|L|^2$ scale. A single long progression or a fixed-palette theorem does not supply it.


## 4. A six-column obstruction using only square and cube control

[PROOF, provisional hand proof] Keep precisely the hypotheses and notation of §1. Suppose the square and cube laws of a uniform element are both uniformly absolutely continuous relative to uniform, with the meaning in §3. No hypothesis on higher powers is needed here. Then
$$
     \mathbb E_{a,g,b} 1_A(a)1_A(ag)\prod_{j=0}^5 1_B(g^j b)=o(1).
                                                                    \tag{3}
$$
In particular if one side has a positive density of doubled labels then the other has at least $1/6-o(1)$ doubled labels. More precisely, along any subsequence with the first density bounded away from zero, the lower limit of the second density is at least $1/6$. Indeed for fixed $g$ the probability over $b$ of six available columns is at least $1-6(1-|B|/|L|)$, and the two independent row labels both lie in $A$ with probability $(|A|/|L|)^2$. The missing and doubled fractions on one side differ by $o(1)$ by counting preimages. The same result applies after transposing. This rules out one-sided doubling under much less power control than the interval method in §3.

### The local calculation

Write $a_i=ag^i$, $b_j=g^j b$ and take one physical column $y_j$ over each $b_j$ for $0\le j\le 5$, with the representative chosen as a function of its label. At each position $(i,j)$ write $p_{ij}$ for the physical row over $a_i$ used in column $y_j$, or a blank if there is none. Write $v_{ij}$ for its nonblank indicator. Uniqueness follows from the same argument as §1. There are at most two possible nonblank values per row label. In rows $0,1$ there are exactly two copies per label and we require all six positions of each to be nonblank. The cost of this requirement is $o(1)$ before conditioning, as each tested pair of labels is uniform. Assume $g^r\ne1$ for $1\le r\le3$.

The following equations are simply the three flips. Here the brackets test equality of **physical** rows, and they compare against a nonblank value. Each row-flip target is a column-symbol shadow and therefore only tests existence of a row, not its index.

* If $p_{ij}=p_{i,j+r}$ is nonblank, then
  $v_{i+r,j}+v_{i-r,j+r}=1$.
* If $p_{ij}$ and $p_{i+r,j}$ are nonblank, then
  $[p_{ij}=p_{i,j+r}]+[p_{i+r,j}=p_{i+r,j-r}]=1$.
  If a target column label is outside the chosen interval, use the actual row-symbol shadow at that target instead. Inside the interval this displayed version requires **unique physical columns** at the targets. If the label is doubled, a second physical column there could also cover the pair.
* If $p_{i,j+r}$ and $p_{i+r,j}$ are nonblank, then
  $[p_{i,j+r}=p_{ij}]+[p_{i+r,j}=p_{i+r,j+r}]=1$.

For rows $0,1$ let $t_j,u_j$ indicate a change of copy from column $j$ to $j+1$. The last equation gives $t_j+u_j=1$ for $0\le j\le4$. The second gives $[t_j=0]+[u_{j-1}=0]\le1$ for $1\le j\le4$, since either equality suffices for actual coverage. Thus $t_j\ge t_{j-1}$. These conclusions hold for every choice of representatives, requiring the flips on the bounded union of all such tests.

There are five consecutive columns on which some choice makes $t$ constant on the four transitions. If all column labels are singletons then the last inequality is equality and $t$ is constant throughout. If some position $j$ is doubled, its two choices use different copies of each doubled row by Latin uniqueness. For $j\le2$ choose the copy making $t_{\max(0,j-1)}=1$, which makes the last four transitions all one by monotonicity. For $j\ge3$ choose the copy making $t_{\min(4,j)}=0$, so the first four are zero. No independence of the two row choices above a column is needed. Even if nonadjacent positions have equal labels we can choose representatives at the positions independently.

Renumber the five columns $0,\ldots,4$. We may take $t=1,u=0$ by reversing both axes if necessary, replacing $(a,g,b)$ on this interval by $(ag,g^{-1},g^4 b)$. The following argument uses only the first and third equations and the impossibility of two present crosses in the second.

1. The row flip in row $1$ at stride one gives $v_{2,j}=0$ for $0\le j\le3$. The row flip in row $0$ at stride two gives $v_{-2,k}=1$ for $2\le k\le4$.
2. Now $v_{-1,k}=0$ for $2\le k\le4$. Otherwise apply the symbol flip to $(-1,k),(0,k-1)$. Row $0$ changes copy, so the copy of row $-1$ must repeat at $k-1$. Its row flip would give $v_{-2,k}=0$ because row $0$ is present at $k-1$.
3. Row $1$ at stride two forces $v_{3,j}=1$ for $j=0,1,2$. Row $1$ at stride three forces $v_{4,j}=0$ for $j=0,1$.
4. Row $3$ must change copies at each of the steps $0\to1\to2$ since both opposite pairs would be absent at either repeat. It consequently uses the same copy at $0,2$. The column flip between rows $1,3$ at column $2$ fails because row $1$ repeats at $2,4$ and row $3$ repeats at $2,0$.

### Error accounting and scope

With fixed offsets each flip test of stride $r$ recovers $(a_i,g^r,b_j)$ from its physical pair. For a row or symbol flip, the two ordered column labels determine $g^r=b_{j+r}b_j^{-1}$ and one row image gives $a_i$. For a column flip, the two ordered row labels determine $g^r=a_i^{-1}a_{i+r}$ and the common column gives $b_j$. Reversals and shifts merely change the fixed offsets and can replace the power by its inverse. Therefore each bad test projects to a set of $o(n^3)$ triples in these coordinates. Conditional on $g$, the two outer coordinates are independent uniform, and the middle coordinate has the power law after averaging $g$. Uniform absolute continuity transfers the error by taking level sets of the conditional bad fractions. The excluded short orders also have negligible probability by the same hypotheses applied to the identity. This proves (3). There is no assumption of independence between tests.

More explicitly, even without the power hypothesis put
$$
      D_r(C)=\Pr_g\big\{\#\{h:h^r=g^r\}>C\big\}.
$$
For each fixed $C\ge1$ the left side in (3) is at most $D_2(C)+D_3(C)+o_C(1)$, by discarding those steps first, then using the fibre bound on the remaining steps. Inversion preserves these fibre sizes. Steps with $g^r=1$ among those kept cost $O(C/n)$ per test. It would be invalid to charge a stride-two or stride-three test with an absolute multiplicity bound on the original $(a,g,b)$ without such a restriction. This result leaves the simultaneous doubling case and highly concentrated powers open.

[DATA] [check_doubled_rows.py](check_doubled_rows.py) checks 65,536 initial axis patterns with singleton and doubled columns. Fourteen satisfy the symbol and interior column tests, including four whose best run has just four transitions. In the separate relaxed outer test 41,472 patterns leave three choices, giving 24 inner assignments. The six passing the stride-one row tests all fail the final column test. This finite enumeration is independent of the power-law transfer.

## 5. A quarter lower bound on both sides

[PROOF, provisional] The lower bound $1/6$ in §4 improves to **$1/4$**. Assume the same two power hypotheses and that $A$ has density bounded below. Let $D$ be the set of doubled column labels, $M=L\setminus B$ the missing labels and $S=B\setminus D$ the singletons. Write $\lambda=|D|/|L|$, so the three proportions are $\lambda,\lambda+o(1),1-2\lambda+o(1)$. Choose $a,c$ independently uniformly in $A$, $g=a^{-1}c$, and independently uniform $b$. The sequence of types at $g^j b$ is stationary, with no assertion of independence.

* Outside negligible probability, a run of nonmissing positions through the origin has length at most five by (3), taking a finite union of shifted tests. The same holds for any fixed finite neighbourhood.
* Two consecutive $D$ positions force a missing position on either side. Indeed at the first one, in each of the two physical columns, the copy of row $a$ used there has the symbol of row $c$ in some physical column above the next label. The column flip forces the copy of row $c$ there to miss the symbol of row $a$. The two columns use both copies of row $c$, so the preceding label must be missing, by full coverage for that doubled row at every available physical column in the test. Reverse to get the other side. Thus this whole run has length two.
* A finite run of singletons alone is impossible. A run of length one gives two missing targets in the column flip. For a longer run all internal column equations force the transition $t$ in §4 to be constant, whereas the first column with its missing predecessor forces $t=0$ at the start and the last column with its missing successor forces $u=0$, hence $t=1$, at the end. This argument includes a run of length two.

Let $v=\Pr(b,gb\in D)$. On a run other than the two-double run there are at most four singletons, and one can charge all of them to the first double of the run. The two-double runs use a density $2v+o(1)$ of positions. By stationarity,
$$
             1-2\lambda\le 4(\lambda-2v)+o(1).                   \tag{4}
$$
This charge only uses positions at distance at most four. Equivalently, sum the probabilities that position zero sends a charge to offset $k$ over $|k|\le4$, and translate each summand to make the receiver position zero. Thus rare long runs or exceptional flips cannot create an unbounded load.

The group orientation is important here. With independent uniform $z\in L$ take $b=c^{-1}z$. Then $gb=a^{-1}z$, whence
$$
          v=\mathbb E_z \left(\mathbb E_{a\in A}
                             1_D(a^{-1}z)\right)^2\ge\lambda^2.
$$
It follows that $8\lambda^2-6\lambda+1\le o(1)$, proving the quarter bound. By transposition the same holds for the row side. At equality $\lambda\to1/4$, $v\to1/16$, the conditional expectation in the last display converges in mean square to $1/4$ and almost all nonmissing positions lie in runs of type $DD$ or a single $D$ and four $S$. For the latter the double must be central by the four-transition contradiction of §4 if it lies elsewhere. At $\lambda\to1/2$ almost every nonmissing position lies in a $DD$ run.

There is also a useful exact balance in the limit. The row-symbol half cut, summed over both copies of each $a\in A$, gives vanishing cut norm for the kernel
$$
                 1_A(a)\big(1_D(a^{-1}z)-1_M(a^{-1}z)\big).
$$
Indeed the number of copies using $z$ is the number of available physical columns of label $a^{-1}z$ up to $o(n^2)$ exceptions in total. Injectivity of the symbol map and row coverage are both used. Testing the whole row set against arbitrary symbol sets gives $\mathbb E_{a\in A}(1_D-1_M)(a^{-1}z)=o_{L^1_z}(1)$. Hence each of $DD,DM,MD,MM$ has two-position probability $v+o(1)$ by the same conditioning on $z$. Every $DD$ forces a following $M$ and a preceding $M$. Therefore a $D$ outside a $DD$ run has a singleton on **both** sides, with probability $1-o(1)$ in the original law. These last adjacent-pattern deductions use only unit strides, even if the square or cube hypotheses are unavailable.


[DATA] The final test of [check_doubled_rows.py](check_doubled_rows.py) leaves precisely the words $1121,11211,121,1211,22$ after the boundary and adjacent flips and the four-transition exclusion. Here $1$ denotes a singleton and $2$ a double. These are necessary tests only.

## 6. Progressions through normalized subgroup factors

[PROOF, provisional hand proof] The newer [pointed rows §§1–4](../pointed-rows.md) reduces §1 to a **three**-term recurrence hypothesis even with just one doubled side. Its §7 treats highly quasirandom normal kernels and arbitrary extension classes. Here is a different sufficient input for any fixed length $l\ge3$. It concerns progressions. For matched squares the subgroup product argument of [product steps §2](product-steps.md) already permits more general factors.

Say a family has the length-$l$ property if every subset of density at least $\delta>0$ has probability bounded below of containing all $xg^i$, $0\le i<l$, for independent uniform $x,g$. Include repetitions. Suppose $L=N K$ for subgroups with $N$ normalized by $K$, and the groups $K$ have this property. No bound on $|N\cap K|$ is required. Then $L$ has the property in either case below.

1. $N$ is abelian, with **arbitrary** conjugation action of $K$.
2. $N$ has nilpotency class at most two with $[N,N]$ of odd order, and conjugation by every $k\in K$ on $N$ is trivial modulo $Z(N)$.

For the comparison take a uniform step $hk$ with independent uniform $h\in N,k\in K$. Every element has exactly $|N\cap K|$ such decompositions. Condition on $k$ and on the left coset $x_0 N$ of the starting point $x=x_0 u$. Let $\phi(h)=khk^{-1}$. On removing $x_0$ on the left and $k^i$ on the right, the tested points become
$$
                 u\,h\,\phi(h)\cdots\phi^{i-1}(h).
$$
The empty list gives $u$. In case 1 with additive notation these are $u+L_i h$ for endomorphisms $L_i=\sum_{j<i}\phi^j$, with $L_0=0$ and $L_1=I$.

In case 2 put $[u,h]=u h u^{-1}h^{-1}$. On $N$ define
$$
                     u+h=uh[u,h]^{-1/2}
$$
using the unique square root in the derived group. This operation is commutative by antisymmetry of the commutator and associative by biadditivity of central commutators (both parenthesizations have the three pairwise factors). Identity and inverse are unchanged, powers are integer multiples, and the original automorphisms preserve addition. In these coordinates the product $uv$ is $u+J_u v$ with $J_u v=v+[u,v]^{1/2}$. The central correction is additive and its square as an endomorphism is zero, so $J_u$ is invertible. Every $\phi^j(h)$ differs from $h$ by a central element, hence the factors after $u$ commute. Also $\phi$ fixes all commutators and $[u,\phi(v)]=[u,v]$. Thus $J_u$ commutes with $\phi$ and the displayed internal points are
$$
                         u+L_i h',\qquad h'=J_u h .
$$
Here $u,h'$ remain independent uniform, and the identity step in $N$ corresponds to $h'=0$. In particular the entire class-two odd-derived case with $K=1$ has precisely the progression law of an abelian group. Even order of $N$ itself causes no problem if its derived group has odd order.

For arbitrary subsets testing $u+L_i h'$ separately, a fixed positive success probability at $h'=0$ implies a fixed positive success probability at uniform $h'$. Indeed take $l$ independent variables $s_i$ in the additive group and set
$$
               u=-\sum_i L_i s_i,\qquad h'=\sum_i s_i.
$$
This has constant fibres of size $|N|^{l-2}$ by the first two endomorphisms. Each test omits its own $s_i$. At zero step the successful lists are face-disjoint and their number is the success fraction times $|N|^{l-1}$. Apply [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6) with constants independent of the action. This comparison therefore passes to averages over the conditioning variables by retaining the positive fraction above half the average.

At $h=1$ in the original group the step is simply uniform in $K$. Condition on a left coset of $K$ for the starting point and use its length-$l$ property on all sections of density at least $\delta/2$. This supplies the required positive average and finishes the proof. A bounded number of such normalized factors can be peeled in sequence. For example arbitrary iterated semidirect products with abelian normal layers of bounded depth over a family from pointed rows §7 inherit its three-term property. The argument for case 1 alone does not remove a nonsplit abelian kernel if the only available supplement $K$ is the whole group with no recurrence input.


[DATA] [check_progression_factors.py](check_progression_factors.py) tests the action cycling three binary coordinates and central shears on the Heisenberg groups of orders 27 and 125 in additive coordinates. There were 114,926 progression positions, 75,433 omitted-variable tests and 793 equal fibres checked. Omitting $J_u$ changed 61,728 positions.
