# Fixed palettes with subcubic monochromatic counts in full Steiner triple systems

[PROOF, provisional, independent review requested] This is a lift of the star method of [three stars](../three-stars.md), adding the second cross matching, a choice of lists compatible at both ends, and a separate test for sails. All counts concern unordered sets of four distinct blocks spanning at most seven actual points. No absence assertion is intended.

## 1. Statement and negligible exceptions

For infinitely many orders $N$ there is a Steiner triple system and a colouring of **all** its blocks with 64 colours in which the total number of monochromatic sets in question is $O(N^3/\log N)$. Thus the cubic conclusion for three colours in [half cap](../half-cap.md) cannot extend to all fixed numbers of colours. This leaves the existence question at larger palettes open.

Take any base Steiner triple system of order $M$ tending to infinity, for instance the nonzero binary vectors with third point $F(u,v)=u+v$. Replace each point by a fibre of size $b=2^{4M-5}$ and introduce one common point $\infty$. Hence $N=Mb+1$. Over each base block use the transversal triples of §§2–4. In each fibre together with $\infty$ put a Steiner triple system, using any of the same colours. Indeed $b+1=3q$ for odd $q$. On $\mathbb Z/q\times\mathbb Z/3$ take all vertical triples, and for $a\ne c$ unordered at level $j$ add the point $((a+c)/2,j+1)$ to their pair. At successive levels the other first coordinate is recovered uniquely by reflection about the later one, with equal first coordinates handled by the vertical triple. This covers all pairs once within the enlarged fibre. The enlarged fibres overlap only at $\infty$.

In any linear system three distinct triples span at least six points. A fixed intersecting pair (an angle) is in at most $10\cdot 15$ of our four-sets. Its union has size five, and at least one of the other triples uses two of these five points, since otherwise both would use the same two new points. That triple is determined by such a pair and increases the span to six. The last triple is determined by a pair among those six. Each triple in a four-set meets another one, so it lies in $O(N)$ such sets by linearity. The $O(Mb^2)$ internal blocks therefore cost $O(N^3/M)$ sets, even without testing colours.

At one base block there are at most $3b\binom b2$ intersecting pairs of transversal blocks over it. Thus the sets containing any angle projecting to a single base block cost another $O(M^2b^3)=O(N^3/M)$. In the rest every angle is between different base blocks. Their projections intersect in exactly their common pivot, and the five projected points are distinct.

## 2. Coordinates and selected tests

Use binary addition throughout. Name a point by its base index $u$ when its actual coordinates are understood. It has three lists
$$
          A^0_u(v),\quad A^1_u(v),\quad L_u(v) \qquad(v\ne u),
$$
two potentials $P^0_u,P^1_u$ on the $d=(M-1)/2$ pairs matched through $u$, each with its last coordinate fixed to zero, and one padding bit. Fix total orders of the base points and of the pairs through each pivot. This gives $3(M-1)+2(d-1)+1=4M-5$ independent bits.

Within a base block $B$ require, for $i=0,1$, that
$$
           A^i_u(v)+A^i_v(u)=t_i \qquad(\{u,v\}\subset B).
\tag{1}
$$
In each list any two input points specify $t_i$ and then both selected bits of the third point. For $p\in B$ write $l_p$ for the vector of the two $L_p$ bits indexed by the other points of $B$ in increasing order. Require $\sum_{p\in B}l_p=0$ and let $\ell$ be the two vectors at the first two points of $B$ in increasing order. Again any two points determine all three vectors. Colour by $C=(t_0,t_1,\ell)$, six bits. Require the padding bits to sum to zero.

For every pair $p,x$ with $p\ne x$ let $f_\ell(p,x)$ be the bit prescribed at $p$ towards $x$ by $\ell$ applied **in the base block through $p,x$**. For each $x\notin B$ require
$$
                \sum_{p\in B} L_p(x)=1+\sum_{p\in B} f_\ell(p,x).
\tag{2}
$$
This defines one external bit at the unknown point for every $x$. It precludes a monochromatic sail whose transversal is over $B$ and whose centre projects to $x$ outside $B$. Indeed the three spokes would prescribe all three summands on the left with sum opposite to (2).

## 3. Two pairings and shared list indices

For each unordered base pair $\{x,u\}$ remove $x,u,F(x,u)$ from the base. On what remains both $z\mapsto F(x,z)$ and $z\mapsto F(u,z)$ are fixed-point-free involutions. They preserve the remainder by uniqueness of the block on each pair, and never agree at a point. Their union consists of even cycles. Choose a proper binary colouring of these cycles and denote it by $\alpha_z(x,u)=\alpha_z(u,x)$. In particular
$$
            \alpha_z(x,u)+\alpha_{F(x,z)}(x,u)=1.
\tag{3}
$$

For a pivot $z$ in a base block write $a$ for its pair of other points. For every other pair $c$ through $z$ let $J_0(a,c)$ match first to first and second to second in increasing order and let $J_1(a,c)$ match first to second and second to first. Regard a matching as two unordered pairs, so $J_r(c,a)=J_r(a,c)$. Put
$$
       T_r(z,a,c)=\sum_{\{x,u\}\in J_r(a,c)} t_{\alpha_z(x,u)} .
$$
For each $r=0,1$ impose
$$
  \sum_{\substack{\{x,u\}\in J_r(a,c)\\ x\in a,\,u\in c}}
       A^{\alpha_z(x,u)}_x(u)
  =P_z^r(a)+P_z^r(c)+[a<c]+[c<a]T_r(z,a,c).
\tag{4}
$$
Use all three pivots of each base block. The bracket is the indicator of its condition.

## 4. Unique completion and opposite crosses

Fix a base block $B$ and its selected bits from two actual input points as in §2. For $x\in B$ and $u\notin B$ there are exactly two appearances of a coordinate of $A_x(u)$ on the left sides of (4). For each pivot $z\in B\setminus\{x\}$ there is exactly one $c$ containing $u$ and one $r$ matching $x$ to $u$. The two pivots are interchanged by $F(x,\cdot)$, so (3) uses each bit exactly once. For a fixed $z,r,a$ the star $(P_z^r(a)+P_z^r(c))_{c\ne a}$ gives independent coordinates in bijection with the potential by the final zero. Hence (4) consists, after known translations, of parity equations taking one coordinate from each point, each coordinate used exactly once. This solves uniquely for the remaining bits of any unknown third point. Together with §1 and the base pair property this proves the full Steiner assertion.

Suppose two actual triples of colour $C$ share an actual pivot over $z$ and project to $\{z\}\cup a$ and $\{z\}\cup c$ with $a\ne c$. Add (4) for the two orders of $a,c$ and the same $r$. The potential terms cancel because the actual pivot is common. The result on the right is $1+T_r(z,a,c)$. If both cross pairs of $J_r(a,c)$ were covered in the same colour, (1) at those two pairs would give $T_r(z,a,c)$ on the left, a contradiction. This works even if the two completing base blocks coincide.

## 5. Exhaustion

In a remaining four-set, a point on three blocks forces those blocks to use all seven points. The fourth must be a transversal of the three disjoint pairs off that centre by linearity. The projected centre lies outside the projected transversal, since every spoke meets the transversal and is a transversal block itself. Equation (2) excludes this case. Four blocks through one point would use nine points.

If all degrees are at most two, at least five of the twelve incidences beyond first appearances are required, so at least five of the six pairs of blocks intersect. Two blocks meet each other and both remaining blocks. At their common pivot the other two blocks join distinct ends of the first pair on each side, since no point has degree three. This is one of the two matchings excluded in §4. The only possible monochromatic sets are therefore among the exceptions counted in §1. Since $\log_2 N=4M+O(\log M)$ this proves the bound.

The 64 colours each cover exactly $1/64$ of transversal blocks, as can be seen by sampling the first two points of a base block uniformly and independently. Internal blocks can be allocated arbitrarily, including to make total class sizes differ by at most one.


## 6. Finite checks of §§1–5

[Data] [Checker](check_steiner_stars.py) uses seed 11571043. It solves from randomized input pairs in binary projective bases of orders $3,7,15,31$, affine ternary bases of orders $9,27$ and a cyclic base of order $13$. It passed 15,198 oriented completion tests including recovery in all six orders, 32,080 external sail obstructions, and 48,120 direct tests of the two opposite matching sums. In the last tests the common actual pivot is conditioned to allow both initial blocks to have the sampled colour and all four crosses are completed. At most one has that colour. This is not exhaustive on the fibres.

## 7. Sixteen colours by including a functional at the centre

[Proof, provisional] Take the nonzero vectors of $\mathbb F_2^k$, $k\ge2$, as base, so $M=2^k-1$ and the three points in a block sum to zero. Replace the four colour bits $\ell$ by just two bits $s_+,s_-$. Each actual point over $p$ now has one more independent coordinate $g_p$, an arbitrary linear functional on $\mathbb F_2^k$. Use padding of zero or one bit to make the total exponent $4M-6+k+\mathrm{pad}$ odd. Each base block has a fixed cyclic orientation, with $\sigma(p,x)$ denoting the direction $+$ or $-$ from $p$ to $x$ in the unique base block on that pair.

In place of the selected $L$ tests impose
$$
          L_p(x)+g_x(p)=s_{\sigma(p,x)}
          \qquad(p,x\in B,\ p\ne x).                               \tag{5}
$$
In each $B$ extend the first two points in increasing order to a fixed basis. On each of the last $k-2$ basis vectors require the three functionals to sum to zero. Given any two actual points in $B$, the two directed readings determine $s_+,s_-$. If $w$ is the missing point, (5) determines both selected bits of $L_w$ and the values of $g_w$ on the two known base points. These form a basis of the same plane as the first two in increasing order. The remaining evaluations therefore complete $g_w$ uniquely, with no restriction on the input pair.

Use (2) with $f_\ell(p,x)=s_{\sigma(p,x)}$. A monochromatic sail requires, for the actual centre over $x$,
$$
    \sum_{p\in B}L_p(x)=\sum_{p\in B}s_{\sigma(p,x)}
                          +g_x\left(\sum_{p\in B}p\right)
                       =\sum_{p\in B}s_{\sigma(p,x)},
$$
which still contradicts (2). All disjoint tests are unchanged. The colour $(t_0,t_1,s_+,s_-)$ is uniform on sixteen values in each transversal table. The exception count of §1 applies without change.


## 8. Four lifts instead of potentials

[Proof, provisional] Still in the binary projective base, keep (1), (2) as modified in §7 and (5). Drop both potentials, both sets of star tests and the list choices (3). Write $A_p(u)$ for the pair of bits at $p$ towards $u$, and $t$ for the pair of colours in (1). For $h\ne0$, quotient the base vector space by $\langle h\rangle$. Each two-dimensional subspace of the quotient has exactly four two-dimensional lifts projecting isomorphically to it. Indeed each lift is the graph of one of four linear maps into $\langle h\rangle$ relative to a fixed section. Assign the four distinct labels of $\mathbb F_2^2$ to these four lifts. Write $b_B(h)$ for the label of the plane of a base block $B$ with $h\notin B$. For each such $h$ impose
$$
                       \sum_{p\in B} A_p(p+h)=b_B(h).             \tag{6}
$$
This uses every external $A$ coordinate exactly once and gives unique completion. Use a padding bit if needed to make $3(M-1)+k+\mathrm{pad}$ odd.

For a matched angle over $B=\{x,y,z\}$ and $D=\{u,v,z\}$ with the actual pivot over $z$, consider the crossed pairs $xu,yv$. Set $h=x+u=y+v$. It belongs to neither block because the five points are distinct and $x+y=u+v=z$. These are different lifts of the same quotient plane. Thus the sum of (6) at $B,D$ has nonzero right side. The two $A_z(z+h)$ cancel, and the left side is zero if both crosses have colour vector $t$. Swapping $u,v$ gives the other matching. This proves §7 without any stars, also decreasing the fibre exponent.

There is a sharp local obstruction to using just a single binary coordinate in (6). Any two different lifts agree at a nonzero quotient vector, since a nonzero map from the plane to the line has a one-dimensional kernel. They therefore give exactly the angle and disjoint pairing just used. Distinguishing every such pair by the right side alone amounts to properly colouring a complete graph on four vertices. This is a restriction on this sufficient test only.


## 9. Exact transversal count and the seven-point distinction

[Proof, provisional] In §8 consider only the transversal blocks. No sail is monochromatic. Its centre cannot project onto any point of its transversal, because it shares a spoke with each point of that transversal. Thus (2) applies with no exceptions. In the case of maximum degree two take the two universal blocks from §5. They must be over one base block by §8. The two crosses also lie over this block by the base pair property. Indeed the two crossed ends in a transversal have different base points. All four blocks therefore lie in one transversal table.

Within that table the selected data at each vertex consist of two groups of four bits, one for each of the other points. The group at $p$ towards $u$ is
$$
                 (A_p(u),L_p(u),g_p(u)).
$$
The two groups are independent coordinates because the two other points are a basis of the plane. At fixed colour the data at one end of a pair determine those at the other by (1),(5), swapping the two scalar positions and translating. Thus there are $2^{12}$ choices of the selected data on the three pairs. In each choice the remaining $b/256$ states per vertex, in the coordinates of §§7–8, form a binary additive table up to fixed translations. The choices partition the triples.

At a fixed common pivot the selected data on the two pairs incident to it agree for both matched blocks. Success of both crosses forces agreement also on the remaining pair by the bijection just described. In the completing blocks the two known points recover the very same selected data at the third. Thus all four triples belong to a single additive table. Every nonrepeating such square is a Pasch, as the opposite labels agree in characteristic two. In a binary table of order $a$ there are $a^2(a-1)/4$ Pasches by counting ordered pairs at one fixed pivot part, with two orders and two diagonals. Therefore in total over all sixteen colours the **exact** transversal count is
$$
 \frac{M(M-1)}6\cdot16\cdot 2^{12}\cdot\frac{(b/256)^2(b/256-1)}4
 =\frac{M(M-1)b^2}{24}(b/256-1).
$$
All are on six points. In particular the order of magnitude of the total bound cannot improve in this specific example.

If a seventeenth colour is allowed, reserve it for all internal blocks of §1. A four-set consisting only of internal blocks must lie in one enlarged fibre. Indeed in a split across at least two fibres the union of any local one, two or three blocks has size at least three, five or six respectively, with intersections only at $\infty$. The smallest resulting total is $6+3-1=8$. Thus all monochromatic sets on **exactly seven** points together cost only $O(Mb^3)=O(N^3/(\log N)^2)$ by the fixed-angle bound. This estimate uses the separate colour. It is not a bound for the at-most-seven count.


## 10. Iteration for exact sevens on the orders $2^T-1$

[Proof, provisional] For every fixed positive integer $r$ there are full systems on every sufficiently large order $N=2^T-1$ with $16r+1$ colours having
$$
     O_r(N^3/\log N)\quad\text{monochromatic sets on at most seven points},
     \qquad
     O_r(N^3/(\log N)^{2r})\quad\text{on exactly seven}.
$$
Here is a compatible recursive filling. It also removes the parity and congruence restrictions from the transversal construction on these new orders.

A gluing fact will be useful. Suppose a union of linear triple systems has a common subsystem on $S$ covering the pairs of $S$, the systems otherwise have disjoint vertices and no further triples are added. Every four-set on at most seven vertices lies in a single system. Any edge outside the subsystem uses at least two private-to-that-system points. If one system contributes exactly one such edge and another contributes some, the other three edges span at least six and we gain at least two more points. In the remaining split two systems contribute two outer edges each. The two five-point-or-larger unions can intersect in at most two points of $S$, again giving at least eight.

Take $k=\lfloor\log_2(T/8)\rfloor$, $M=2^k-1$. Define the construction at a node on the nonzero binary vectors of length $D$ with a specified first coordinate. At the root $D=T$. Use the first $k$ coordinates as a projection and write $b=2^{D-k}$. Each nonzero base vector has a fibre of size $b$. The zero fibre $S$ has $b-1$ points. At this node put the transversal design of §§7–8 on the nonzero fibres, padding with independent zero-sum coordinates up to dimension $D-k$. There is room since $D\ge T-r(k-1)$ and $3(M-1)+k\le 3T/8+k$. Use the sixteen colours reserved for this depth.

For each nonzero base point $p$ fill its fibre together with $S$ by the same next construction in dimension $D-k+1$. Its first bit is zero on $S$ and one on the fibre, and its remaining coordinates are the unchanged suffix. At depth $r$ use the ordinary binary projective system, with one final colour. At every depth the first-bit-zero points form a full subsystem with the induced colouring. This holds at the bottom by addition. At a higher node, two points whose first bits vanish have projections whose sum still has first bit zero in the different-nonzero case. A child indexed by a first-bit-zero point lies wholly inside that hyperplane. The shared set $S$ is a subsystem by induction. All children agree there including colours, by using identical rules and identifications. Keep their common triples only once. This proves both the subsystem property and the Steiner assertion by induction.

A monochromatic witness at a node uses only transversal blocks, or only child blocks by separation of the palettes. In the second case the gluing fact confines it to a child. In the first case §9 confines it to six points. At depth $j$ there are at most $M^j$ nodes of order less than $2^T(2/(M+1))^j$. The sum of the cubes of their orders is $O_r(N^3/M^{2j})$. The transversal count per node is at most a constant times the cube of its order divided by $M$, and the terminal cost is at most a constant times the sum of the final cubes. This proves the claims. The top-level Pasch contribution remains of order $N^3/\log N$.


## 11. Independent Latin factors give arbitrary fixed logarithmic savings

[Proof, provisional, using the peer construction] Let $\kappa=1/\log_2(7/4)$. Fix $r\ge1$ and nonnegative integers $a_0,\dots,a_{r-1}$. On every sufficiently large order $N=2^T-1$ there is a Steiner triple system with a colouring in
$$
          1+16\sum_{j=0}^{r-1}2^{a_j}\quad\text{colours}
$$
for which the total at-most-seven count is
$$
  O\left(N^3(\log N)^{-\lambda+o(1)}\right),\qquad
  \lambda=\min\left(2r,\min_{0\le j<r}(2j+1+\kappa a_j)\right).
\tag{7}
$$
In particular 33 colours give $O(N^3/(\log N)^2)$, 49 give exponent $1+\kappa$ up to $o(1)$, and fixed palettes can achieve every fixed power by increasing the palette with the desired power only. For the 33-colour conclusion the basic two-colour Latin lift of [three stars](../three-stars.md) suffices.

Here are the changes to §10. At depth $j$ reserve $a_j$ independent groups of $L=\lfloor T/(4(1+\max_j a_j))\rfloor$ of the padding bits at every point. There is room by the same dimension estimate. In place of binary addition on each group take independently the two-coloured Latin table of order $2^L$ from [compressed stars §§1–3](../compressed-stars.md), in the increasing order of the three base points. Include its colour bit for each group. This operation is only used inside each transversal table, with a fixed role identification. Each pair still completes uniquely. The first-bit-zero subsystem argument and the gluing proof are unchanged.

The colour restricted to the original sixteen values still excludes every sail and every disjoint crossing between different base blocks by §§7–8. Inside one base block, a four-set on at most seven gives an ordered matched square in some pivot as in §9. Sampling the common pivot point and the two points in one other part independently and uniformly includes repetitions and is product sampling over all additional Latin factors. For a single additional table of order $n=2^L$ with base order $m$, the probability of a monochromatic ordered square at each specified pivot, summing both colours, is $1/(4m)$ by (4) of the peer note. This includes all projected repetitions. Consequently each node has at most
$$
          3\frac{M(M-1)}6 b^3\,(4m)^{-a_j}
$$
monochromatic four-sets using transversal blocks, without needing any independence of the *three* pivot tests. The dyadic construction gives $m\ge T^{\kappa-o(1)}$. Using §10 for the sum over nodes proves (7). With the basic lift use $m=\lfloor L/3\rfloor$ and pad its remaining bits, which gives the exact power two for $r=1,a_0=1$.

For clarity, the inputs from the peer note can be checked directly. The half-subset expansion paired with its toggle supplies the full product of the difference coordinates, vanishing on the diagonal for size at least two by even parity. Singleton terms use $i_j u_j$. Multiplication by $v_C$ preserves the top monomial $v_{C\cup T}$ and supplies a triangular basis of functions vanishing at the fixed label. In the covering estimate write $l=d-|A|$, $q=d-|C|$. The union bound on random cores costs a factor $O(d)$ over $\binom{d}{l}/\binom{q}{l}$. At $q=\lfloor5l/3\rfloor$ the log ratio of the lower binomial tail to $\binom ql$ is $l\log_2(3/4)+O(\log d)$ by the binomial mode bound. For $l>3d/5$ one empty core for the whole range costs only the tail through $d/5$. This proves the claimed dimension upper estimate and the dyadic padding step. In the table itself evaluation at the opposite base point determines the colour and potential. Opposite evaluations toggle the colour sum for different base cells. Within one cell each colour partitions into eight additive tables of order $n/(4m)$, and a successful square stays in one of them. Their ordered counts give the probability used above.

## 12. Checks of the small palette

[Data] [Checker](check_four_lifts.py) uses seed 11571045, groups all quotient lifts independently by sorted pairs of representatives and enumerates the possible missing functionals. In dimensions two through six it passed 12,000 ordered inverses, 41,600 external sail obstructions, 3,200 opposite matching tests with the initial colour fixed at the actual pivot, and 1,600 Pasch reconstructions. The test covers the local table of §§7–9. It does not enumerate the recursive systems.


## 13. Sails alone

[Corollary, provisional] If only the four-edge sail is counted, §7 works with four colours. Omit the $A$ lists, the potentials and all disjoint crossing tests. The selected tests (5), the remaining functional evaluations and the external tests (2) still define a transversal table. No sail within all the transversal blocks can be monochromatic, including over a repeated base block. Indeed its centre must project outside its projected transversal. In the actual link to the centre all three predictions use the very same functional. At all sufficiently large admissible orders the filling in [anchored stars §6](anchored-stars.md) now gives a four-colouring with $O(N^3/\log N)$ monochromatic sails. On the explicit subsequence in §1, with the exponent adjusted to $M-1+k+\mathrm{pad}$ odd, the same statement is self-contained.

With $4d+1$ colours one can get $O_d(N^3/(\log N)^{2d})$ monochromatic sails at every sufficiently large admissible order. Use the gluing schedule of [anchored stars §8](anchored-stars.md) with $d$ levels, one four-colour palette at each and one reserved colour. All sails are forced down into a terminal node by induction. In contrast with §11, no independent Latin factor is needed.

In particular, for cubic supersaturation of the sail in a full Steiner triple system, this gives failure with four colours. The positive two-colour statement is discussed in the [two-colour audit](../audits/codex/round5-sails.md). These two results leave three colours undecided. The arbitrary-system question of existence of a single sail is separate. A cubic bound for some four-block configuration in three colours does not specify the sail.

