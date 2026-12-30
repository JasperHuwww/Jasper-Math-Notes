# A sharp palette for selected readings in the binary four-lift host

[Proof modulo the finite vector-space Ramsey theorem, provisional, priority independent review]

## 1. Scope and assertion

Take [Steiner stars §§7–8](steiner-stars.md) in a binary projective base of order $M=2^k-1$, with transversal fibre size $b$. Use the following cyclic orientation. For each base line take the unique two rows in reduced row echelon form for its plane, say $X,Y$ in increasing pivot order, and use the cyclic order
$$
                            X,Y,X+Y .
$$
Call the forward direction $+$ and the reverse direction $-$. All choices of the four distinct labels of the lifts at each external index are allowed. Complements of the line planes in §7 there may also be chosen arbitrarily. Any additional binary additive padding is allowed.

Let the colour of an actual transversal block depend arbitrarily on

* its base line, with any separate rule on each line,
* the six directed readings of $A_p(u)\in\mathbb F_2^2$ and $L_p(u)\in\mathbb F_2$ with $p,u$ in the line, $p\ne u$,
* the **entire** three functionals $g_p$, and the entire additive padding at its three points.

Then 15 colours force $\Omega(M^3b^3)$ monochromatic four-sets spanning at most seven points. The constant is independent of the dimension of the padding. Together with the 16-colouring this determines the threshold for this observation rule. In particular any attempt to merge or reassign the 16 colours separately per base line fails. The result also holds within a completion that leaves the transversal tables unchanged. It neither asserts this threshold for unrestricted colourings of this host nor for other Steiner triple systems.

## 2. Profiles and the common data

Write $P=(t,s_+,s_-)$ for one of the 16 old colours. At a line $B$ give $P$ the following particular selected data on each directed pair of distinct points of $B$:
$$
           A_p(u)=[\sigma(p,u)=+]t,\qquad
           L_p(u)=s_{\sigma(p,u)}.                               \tag{1}
$$
This is consistent when $g_u$ vanishes on the plane of $B$. Indeed the two $A$ entries sum to $t$, and $L_p(u)+g_u(p)=s_{\sigma(p,u)}$. On every other index the equations of the host are
$$
 \sum_{p\in B}A_p(p+w)=b_B(w),\qquad
 \sum_{p\in B}L_p(w)=1+\sum_{p\in B}s_{\sigma(p,w)}
                     \qquad(w\notin B,\ w\ne0).                 \tag{2}
$$
For each of the two arrays these are disjoint groups of entries, one from each point. At every external $w$ the labels $b_B(w)$ are all four different two-bit values on the four planes projecting bijectively to a given plane modulo $w$.

Sample independent uniform linear maps $G$ from the base vector space to its dual and $H$ to the padding space. Give a point over $p$ functional $Gp$ and padding $Hp$. On a subspace $U$ on which
$$
                          (Gp)(u)=0\quad(p,u\in U)              \tag{3}
$$
these are compatible with all the chosen profiles at every line. The three functionals sum to zero globally on any such line, so in particular on its chosen complement. The padding sums to zero as well.

Fix $G,H$. On each eligible line in (3), the 16 profiles give two distinct profiles $P,Q$ with a common new colour. Record an ordered such pair with that colour. The number of records is at most $16\cdot15\cdot15$. Choose $D$ fixed so that the [Graham–Leeb–Rothschild theorem](https://doi.org/10.1073/pnas.69.1.119) gives a three-dimensional subspace with constant line record in every eligible $D$-space. If $U$ is a uniform $D$-space then (3) has probability $2^{-D^2}$ over $G$. On this event at least one of the constantly many three-spaces in $U$ has the required property. A random three-space in a random $D$-space is uniform. Thus, jointly over $G,H$ and a uniform three-space $W$, with probability bounded below we have (3) on $W$ and common $P,Q$ and new colour on its seven lines. This argument allows the colour rule to depend on the maps' values in arbitrarily high dimension. The maps themselves are auxiliary random choices.

## 3. Different directed bits force a sail

Suppose $s^P$ and $s^Q$ differ in direction $e$. Use the reduced basis $a,b,c$ of $W$. If $e=+$ put $h=c$ and $T=\langle a,b\rangle$. If $e=-$ put $h=a$ and $T=\langle b,c\rangle$. For every nonzero $p$ of $T$, the direction from $p$ to $h$ in its spoke is $e$. Indeed the reduced pair is $p,h$ or $h,p$ respectively. This uses the pivot columns of the ambient reduced rows. Switching $p$ to $p+h$ reverses the direction.

Choose the transversal $B$ among the four lifts of $T$ modulo $h$. Each is obtained from the three nonzero vectors of $T$ by adding $h$ according to a linear functional. Thus either zero or two directions reverse. Use profile $P$ on the transversal and $Q$ on all three spokes through $h$. The $L_p(h)$ prescribed by the spokes automatically give the right sum on $B$ since
$$
        \sum_{p\in B}(s^Q_{\sigma(p,h)}+s^P_{\sigma(p,h)})=1 .
$$
The three values $A_p(p+h)$ prescribed by the spokes sum to a vector independent of the lift. The number of forward directions from $p$ to $p+h$ changes by an even number. We may therefore choose the unique lift with this sum as $b_B(h)$.

To realize the choices, sample one actual transversal with the prescribed data, and an independent point over $h$ with its entries to all six neighbours prescribed by $Q$. At the three hits on $B$ the extra requirements from the spokes concern $L_p(h),L_p(p+h),A_p(h),A_p(p+h)$. In (2) the groups at $h$ have just been checked. In each remaining affected group at $p+h$ only the entry from $p$ is prescribed, hence it extends. No selected entry of $B$ was changed. On each spoke the two inputs at the centre and the hit have the full pair of selected rows of $Q$. The third row is forced to be exactly (1) by the unique selected completion. Its functional and padding are the prescribed ones by §2. The remaining entries on the three private vertices are free to be determined by the host. This gives a sail.

## 4. A difference only in the two-bit reading forces two crosses

Now $s^P=s^Q=s$ and $t_P\ne t_Q$. Fix any $h\in W$ nonzero. Choose two of the four lines avoiding $h$, denoted by $B,D$, with
$$
                   b_B(h)+b_D(h)=t_P+t_Q.
$$
Write $B=\{x,y,z\}$ and $D=\{u,v,z\}$ where $u=x+h$, $v=y+h$. Give them profile $P$. They share one actual point over $z$. Give the cross on $x,u$ profile $P$ and the cross on $y,v$ profile $Q$. Their respective third points over $h$ are allowed to be different.

At the shared point the two sets of selected entries are disjoint. The two equations for $A_z(z+h)$ from (2) agree because the other four terms add to $t_P+t_Q$. Those for $L_z(h)$ agree because the prescribed $L$ entries to $h$ match the same $s$ on both crosses, so each equation requires $1+s_{\sigma(z,h)}$ there.

For clarity, outside group $h$ in (2) on $B$, the only external indices are $u,v,z+h$. At $u$ the $A$ entries at $x,z$ are prescribed by the first cross and $D$ respectively, while the entry at $y$ is free. At $v$ interchange $x,y$. At $z+h$ the two leaf entries are free. The same description works for $L$ at $u,v$ and the two free leaves at $z+h$. On $D$ interchange the sides. Outside $W$ there are no selected constraints, and after fixing the pivot each equation has two available leaves. This proves consistency with a single actual pivot. Both cross completions have the requested full selected rows and functionals as in §3. There are four distinct blocks on six or seven points.

## 5. Counting with full functionals

In §3 take as free points the centre and two hits. In §4 take the pivot and one leaf on each matched block. In each case their **three base vectors are independent**. Before any conditioning, the three images under $G$ are therefore independent uniform functionals and those under $H$ independent uniform padding vectors. Independently sample all $A,L$ coordinates of these three points uniformly. This gives exactly the uniform law on three point fibres. For each fixed plane $W$ there are only constantly many choices of these ordered base inputs. A choice can depend on $G,H$ by summing over the fixed choices and retaining the indicated event for each, without conditioning the uniform input law on being chosen.

On the successful event of §2, the constructions in §§3–4 impose only constantly many binary conditions on these inputs inside $W$. Every such prescription is feasible as checked above. For instance, fixing all directed $A,L$ entries within $W$ of the three free points to one successful assignment costs at most 54 bits. The host then completes the four blocks deterministically. All unconstrained outside entries may be arbitrary. Thus averaging over the maps gives at least a constant times $M^3b^3$ successful ordered samples, since the number of three-spaces is $\Theta(M^3)$. An actual four-set determines its three-space by the span of its projections and has boundedly many orders and input choices. This proves §1.


## 6. Finite tests

[Data] [check_sixteen_readings.py](check_sixteen_readings.py) takes all 240 ordered pairs of distinct profiles and all 24 permutations of the labels at the distinguished index. For a difference in both directed bits it tests both choices of direction. For the crossed case it uses all seven possible distinguished indices and both eligible unordered lift pairs per permutation. Other label permutations are sampled with seed 11571063. Independent binary elimination on the four prescribed blocks, followed by forward reconstruction from the three free point traces, passed 3,072 forward-direction sails, 3,072 reverse-direction sails and 16,128 crossed tests. The two outputs at the external index of a crossed test are permitted to agree. The crossed case has six projected points, with the extra projected index $z+h$ still used in the equations.


## 7. A simultaneous extension to bounded common linear observations

[Proof modulo the same finite vector-space Ramsey theorem, provisional, priority independent review]

There is a choice of the lift labels for each dimension for which the threshold in §1 is still sharp after additionally allowing any fixed number $m$ of common binary linear observations at each point. The observations can be chosen **after** the host. The lower bound is $\Omega_m(M^3b^3)$, uniform in all choices of their coefficients. Here the observed vector at a point over $p$ has slots
$$
     Z_p(w)=(A_p(p+w),L_p(w))\in\mathbb F_2^3
        \quad(0\ne w\ne p),\qquad Z_p(p)=0 .
$$
The observations are one common linear map $\pi$ on these vectors into $\mathbb F_2^m$. They may mix the two arrays and have arbitrarily large supports. Finitely many common external indices are a special case. This does not allow an arbitrary choice of a different map for every point or line. Finite adaptive choices among a common bounded library are covered by concatenation.

### 7.1. A local prescription compatible with extra readings

At each line $B$ of a three-space satisfying (3), and profile $P$, there is a known vector $F_B(P)$ with
$$
                          \sum_{p\in B}Z_p=F_B(P).
$$
At external $w$ use the two right sides of (2). At $w\in B$ the value is $(t_P,s^P_++s^P_-)$ by (1). In each line the term "role" now means the position 1, 2 or 3 in the reduced cyclic order. The finite record of a profile will put extra observations only at **role 2**, putting zero at the other two roles. The following Fano arrangements make these requirements agree when one prescribed vector per profile is the same across all seven lines.

Let $a,b_*,c$ be the reduced basis of the three-space, using $b_*$ here to distinguish the vector from the fibre size. Suppose first that $s^P,s^Q$ differ in direction $e$.

* For $e=+$ put $h=a$. For $e=-$ put $h=a+b_*+c$.
* Take as transversal $B=\{b_*+h,c,b_*+c+h\}$ with profile $P$. The second role is $c$, since the other two points have the earlier leading bit $a$.
* The three spokes are through $h$ and the three hits in the displayed order. Give the first spoke $Q$ and the others $P$.

On every spoke the centre has role 1 for $e=+$ and role 3 for $e=-$. Indeed for $p=b_*,c,b_*+c$, in the first case the reduced pair is $h,p$. In the second it is $h+p,p$, since $h$ has a one in both possible second pivot columns. The hit $c$ has role 2 in its spoke. The other hits have role 3 in the first case and role 1 in the second. Thus the first hit has direction $e$ towards $h$, so changing just its spoke to $Q$ gives the required parity in (2). The observations agree at all shared vertices, including identical role-2 profile $P$ at $c$ and zero at all other intersections. For the $A$ equation we need **one** label $b_B(h)$ equal to the sum of the three prescribed $A_p(p+h)$. This succeeds with probability $1/4$ under a uniform bijection of lift labels. All other within-plane checks are those of §3, which only used the prescribed sum at group $h$.

If the directed bits agree, put $h=c$ and take
$$
              B=\{a,b_*,a+b_*\},\qquad D=\{a+h,b_*,a+b_*+h\}.
$$
Both matched profiles are $P$. The common pivot $b_*$ has role 2 in both. The two crosses on the $a,a+h$ and $a+b_*,a+b_*+h$ pairs have profiles $P,Q$ respectively. On both crosses $h$ has role 2 and the two hits have roles 1 and 3. Thus again every shared observation agrees. The label-difference test of §4 succeeds with probability $1/3$. Earlier checks of the $L$ equations still apply.

### 7.2. Fixing the labels before the observations

For each three-space and each distinguished nonzero vector in it, choose an independent uniform bijection from the four lines avoiding that vector to the four labels. This specifies the whole host since the pair of a line and an external vector spans a unique three-space. With probability tending to one the following deterministic property holds, simultaneously for every fixed finite record complexity and fixed positive proportion in the asymptotic sense made precise below.

Assign to each base line either a dummy symbol or one of $R$ records specifying at least an ordered pair of distinct profiles and a colour. Among all three-spaces whose lines have identical nondummy records, if there are at least $\xi$ times the number of three-spaces, then at least a fifth of them pass the prescribed test of §7.1. Indeed, for any *fixed assignment* the tests are independent between the three-spaces with success probabilities at least $1/4$. The probability of failure is $\exp(-\Omega(\xi M^3))$. The union bound costs at most $(R+1)^{O(M^2)}$, taking the profile pair as part of the fixed alphabet. One may for example allow $R=M$ (enumerating extra symbols for each possible profile pair and colour costs a constant factor) and $\xi=M^{-1/4}$. Fix any successful sequence of label choices. This step makes no independence assumption on the actual records chosen after seeing those labels.

### 7.3. Prescribing and correcting the observations

Write $\pi_w$ for the map on slot $w$. Starting with $S=\varnothing$, whenever deleting at most seven more slots lowers
$$
                   U_0=\sum_{w\notin S}\operatorname{im}\pi_w ,
$$
add these slots to $S$. At termination $|S|\le7m$ and the remaining image is unchanged by deleting any further seven slots. Declare all lines meeting $S$ ineligible. In a random $D$-space the probability of hitting $S$ is $o(1)$ for fixed $m,D$.

Use the maps $G,H$ in §2. For every eligible line and every profile $P$ give the three points the target readings zero, $\pi F_B(P)$, zero in role order. At the indices of $S$ give them the actual slots zero, $F_B(P)|_S$, zero in the same order. For an individual line these data are attainable. Choose the selected data and these slots first, then solve the other external sums arbitrarily. The desired changes of the three observations lie in $U_0$ and sum to zero. A common linear right inverse supported outside $S$ and the line exists by the stopping condition. Apply it separately to the three desired changes. The external sums persist by linearity.

Record all the vectors $\pi F_B(P),F_B(P)|_S$ for all 16 profiles, plus the pair of colliding profiles and their colour using these targets. The ordered list of $S$ is common to all lines. Hence the number of different records is bounded solely in terms of $m$, even for full functional and padding dependence of the colour functions. By §2, averaged over $G,H$, at least a fixed proportion depending only on $m$ of the three-spaces are homogeneous and eligible. By §7.2, averaged over the same maps there is still a positive proportion passing the required test. Indeed for any assignment failing the size cutoff we lose at most $\xi$ as an absolute proportion.

On a passing three-space $W$, realize the prescribed selected data by §7.1 and §§3–4. At $S$ the new slot prescriptions agree at every intersection by the role check in §7.1 and homogeneity. At all external slots outside $S\cup W$ the equations may first be solved by arbitrary choices on the three free vertices and then by completion. On each actual vertex the needed change in observation belongs to $U_0$, because the slots at $S$ were fixed to the role prescriptions. The changes sum to zero on every actual block by the displayed identity in §7.1. Apply **one** common linear right inverse on $U_0$ supported outside $S\cup W$ to every needed change. This preserves all four equations exactly, including on distinct vertices with the same projection. It touches no selected entry or prescribed slot and does not change $G,H$.

For counting, after restricting the free input coordinates on $W$ and $S$ to feasible values, all remaining slot equations and target observations are affine over the binary field with the profile choices fixed. They are consistent by the right-inverse construction. At most $7m$ further linear equations are imposed on the three free inputs after deterministic completion of the blocks. Thus the probability cost is at worst a constant depending only on $m$. The unrestricted random images under $G,H$ of each fixed independent base triple still have their original law. The summation of §5 proves the assertion. This argument uses a host with suitable lift labels, a narrower host class than the unrestricted labels of §§1–5.


## 8. Additional lists chosen separately at each base point

[Proof modulo the same finite vector-space Ramsey theorem, provisional, priority independent review]

There is a sequence of hosts as in §7 for which one may additionally choose, for every base point $p$, its own list $J_p$ of at most $K$ slots. In a block with base $B$ one may read

* $L_p(w)$ for $w\in J_p$ at each $p\in B$,
* $A_p(p+w)$ for $w\in\bigcup_{u\in B}J_u$ at **all** $p\in B$.

Use the zero padding convention of §7. The lower bound is $\Omega_{m,K}(M^3b^3)$, uniform in the lists and the common map. The list may even be a function of its base point's own functional and additive padding, since these data are fixed by $G,H$ in the sampling argument. We do not allow $J_p$ to depend on arbitrary data at the other two points of the current block. The asymmetry of the two arrays matters in this extension. All four sampled lines have the same earliest pivot column.

### 8.1. A two-stage choice of labels

Here are details to avoid any requirement that the lists be chosen independently of the host. For fixed $m,K$ the argument below needs a fixed Ramsey dimension $D$ and a fixed finite record alphabet $R$. These depend only on $m,K$. For the common linear map remove slots $S$ as in §7.3 using cutoff $7+7K$ in place of seven, so $|S|\le m(7+7K)$. Remove $S$ and the point itself from each list, remove duplicates and order each remaining list. Queries at the removed slots will be supplied by the common prescriptions or the zero convention. In particular at the removed slots allow direct access to all three components from the start.

For each label permutation indexed by a three-space and a nonzero vector in it, toss a fair coin. Expose that permutation in stage one on heads, reserving it for stage two on tails. Fix any assignment of lists, any $S$ within the bound and any $G$ with at least $\zeta=2^{-D^2-1}$ of all $D$-spaces satisfying (3). For a fraction at least $\zeta-o(1)$ of all $D$-spaces $U$ we have (3), $U$ misses $S$, and
$$
                J(U)=\bigcup_{p\in U\setminus\{0\}}J_p
                     \quad\text{is disjoint from } U.             \tag{4}
$$
This follows by conditioning on each $p\in U$ for the last estimate, using that a different nonzero list index lies in $U$ with probability $O_D(1/M)$ given $p\in U$. No independence between $G$ and the lists is needed.

For each such $U$ ask for all permutations internal to $U$ to be reserved, and all labels
$$
         b_B(w)=0\qquad (B\text{ a line of }U,\ w\in J(U))        \tag{5}
$$
to be exposed at stage one with the indicated value. This has probability bounded below by a positive constant depending on $D,K$. For a fixed $w\notin U$, two different planes of $U$ cannot be two lifts from the same quotient plane because projection is injective on $U$. Different distinguished vectors index independent permutations. There are only boundedly many requests for a fixed $U$ and none is in conflict with reserving its internal variables.

With positive probability at least a constant proportion of all $D$-spaces meet these requirements, **simultaneously** for all the indicated lists, sets and maps $G$. For the concentration argument use the fraction of good $D$-spaces among all $D$-spaces. For each permutation together with its coin, let its influence bound be the fraction of $D$-spaces requesting it, counting only eligible spaces. The sum of the bounds is $O_{D,K}(1)$ by counting requests. The maximum is $O_D(M^{-2})$ since a requesting space must contain at least one of the four lines of that permutation. The sum of squared bounds is $O_{D,K}(M^{-2})$, giving failure probability $\exp(-\Omega_{D,K}(M^2))$ by bounded differences for losing half the expectation. The number of assignments is $\exp(O_{D,K,m}(M\log M+k^2))$, including $G$. This proves the simultaneous assertion. Fix such a first stage.

Given any of these assignments and **any** hypothetical line records in the fixed alphabet, suppose on each good $D$-space every line has a nondummy record. There is a homogeneous three-space by the choice of $D$. Thus a positive proportion of all three-spaces are homogeneous and belong to at least one good $D$-space. This follows by the same averaging as §2. For all these three-spaces the test of §7.1 is still reserved. For fixed hypothetical records the tests are independent at stage two and pass with probability at least $1/4$. The failure probability for losing more than four fifths is $\exp(-\Omega_{D,K,m}(M^3))$, enough for the union bound also over all $R^{O(M^2)}$ line assignments. Consequently we may use the records actually defined after both stages. The argument works simultaneously for finitely many $m,K$ and hence for every fixed pair along one sequence by increasing the finite range sufficiently slowly. In that diagonal choice the lower bounds for a fixed pair use its original constants. The common linear map and padding dimension do not enter either union bound.

Finally, by averaging (3) over uniform $G$, the maps with the required proportion at least $\zeta$ have probability at least $\zeta$. Thus restricting attention to such maps loses only a fixed factor. For each $G,H$ the point lists are fixed. The stage-one assertion was uniform over precisely these possible assignments.

### 8.2. The line record and the classification of list intersections

At a line record the list lengths and every equality of list positions between the three roles. Call the slots in the intersection of the first and third lists the common slots of that line, ordered by position on the first list. In addition to the data in §7.3 record $F_B(P)$ at all these slots for each $P$. Do not record the numerical indices. Give those slots the same role prescription as $S$ (the vector at role 2 and zero elsewhere). For any other queried slot prescribe zero on each requested component. Include the colliding pair and new colour computed on these data. Use a dummy record for a failure of the local prerequisites, namely (3), avoiding $S$ and the line's own lists, (5) for its own lists, and feasibility of these observation prescriptions. No line in a good $U$ needs a dummy record. Indeed its extra queried $A$ entries may all be zero by (5), and for each slot outside the common slots and $S$ at most two of the three $L$ entries were requested, so the third can always be used to achieve the sum. The linear correction in §7.3 can avoid these lists by the increased cutoff. This describes a bounded alphabet in terms of $m,K$ as promised.

On a homogeneous three-space $W$ with reduced basis $a,b_*,c$, any coincidence between lists at two different points uses the same position in both lists. Indeed for any of the three ordered role pairs one can take three points realizing that same ordered type for each of the three comparisons, in order. For types $(1,2),(1,3),(2,3)$ respectively use
$$
         (a,b_*,c),\quad(a,a+b_*,a+b_*+c),\quad
                    (c,b_*+c,a+b_*+c).
$$
The middle list would have the same index twice if the positions were different. Moreover a coincidence of type $(1,2)$ implies one of type $(1,3)$ by comparing $a$ and $a+b_*$ with $c$. For type $(2,3)$ compare $a+c$ and $a+b_*+c$ with $c$. In the latter pair the two vectors indeed have the same leading bit. Once type $(1,3)$ and one more type are present, transitivity on each line gives all three types.

Thus at any shared position the index is constant on all points, or constant on each of the three classes of common leading column, with different indices across those classes. This follows since two distinct vectors have the same leading column exactly when they are roles 1 and 3 of their line, in some order. Other slots occur at just one point. In particular the common slots of the four lines in §7.1 are **identical**, since all four lines have first leading column that of $a$. Both their order and the recorded vectors agree. Their required role prescriptions therefore extend exactly as for $S$ in §7.3.

### 8.3. The remaining slots and the doubled base point

It remains to check the other queried slots. By (5) one can set every $A$ entry at these indices to zero. Each such $L$ index is prescribed zero at either one base point or within the class $\{b_*,b_*+c\}$. In the sail all seven vertices project distinctly. For a fixed external slot, the scalar $L$ entries after fixing the three free ones are affine functions of these three bits. The linear part at any vertex is precisely its base vector expressed in the three free base vectors, by the zero sum of a binary line and the affine completion (2). Thus any requirements on one or two distinct projected points are simultaneously feasible.

For the two crosses the class $\{b_*,b_*+c\}$ contributes only $b_*$, since $b_*+c$ is the unused point. The only possible doubled request is at the two outputs over $c$. Their two $L$ values at an external slot $w$ agree automatically. Adding (2) over the four lines cancels every other vertex. The four constant ones sum to zero and the four copies of the same directed pair $s$ contribute zero since every projected point occurs twice. Either output has nonzero linear part as a function of the three free bits, so both can be set to zero together. This equality uses $s^P=s^Q$, not equality of the two-bit $t$ readings.

Finally the right inverse in §7.3 may be supported off $S$, the seven points of $W$ and all lists of those seven points. The slot prescriptions just verified are unchanged. Fixing the additional slots of the three free points costs at most $63K$ extra bits. The earlier uniform-input argument proves the bound, including when a point's list uses its own $Gp,Hp$. Both a fixed common observation set and a point-specific query set are handled in the same sampling law.


## 9. Checks of the extensions

[Data] [check_sixteen_probes.py](check_sixteen_probes.py) uses the elimination checker of §6 on the second-role arrangements, for all ordered profiles and all label permutations meeting the required tests. It passed 768 sails in each direction and 384 crossed completions, checking role consistency with a symbolic vector per profile. Among all 877 partitions of the seven points only three have a homogeneous equality pattern at a given position, exactly the three possibilities in §8.2. The doubled output agreed in 2,048 checks of all external direction assignments on the six points, both bits of the common directed profile and all three free scalar bits. Neither the concentration argument nor vector Ramsey is certified by these finite checks.

