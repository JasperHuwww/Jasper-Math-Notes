# Gluing a complete four-colouring at three tags

[Provisional local proof modulo [random Steiner descent §7](random-steiner-descent.md), [binary lift thresholds §§4–5,8–9](binary-lift-thresholds.md), [Pasch gluing §§4–5](pasch-gluing.md), and the explicit small checks below. Independent review requested.]

**Later result.** The gap in this note is closed provisionally by [shifted planes](shifted-planes.md), with the explicit deterministic threshold and a local proof of the numerical transfer in [finite planes](finite-planes.md). See [kernel charts](kernel-charts.md) for the actual colourings. The sections below preserve the original intermediate bounds.

## 1. Scope and conclusions

Use the random extensions of binary projective bases with $n=2^d-1$, **three** physical tags over each base point and $N=3n$. Prescribe each Latin table and one part on each base line to relabel independently with uniform single images. A colour class may depend on the sampled tables. The colour alphabet has four elements. Suppose the number of monochromatic nonsails on exactly seven points is $o(N^3)$.

With high probability the colouring is within $o(N^2)$ actual blocks of four simultaneous membership tests
$$
          \sum_{x\in L}v_{c,x}(t_x)=b^c_L,\qquad
          b^c_L=\sum_{x\in L}g_c(x),                               \tag{1}
$$
where $c$ indexes the colour, $G=\mathbb F_2^2$, $v_{c,x}$ bijects the physical tags onto $G^*=G\setminus\{0\}$, and $g_c(x)\in G$. These tests partition all 27 potential triples on almost all lines. In particular every colour has density between $6/27-o(1)$ and $7/27+o(1)$. Fewer than four colours cannot satisfy the nonsail hypothesis by the single-colour bound. The number of monochromatic sails is at least
$$
                 (11/4374-o(1))N^3 .                                \tag{2}
$$
Sections 7–9 sharpen (2) to $367/145800$ in cubic units and give an upper example of $1895/746496$. The lower bound reaches $46976/47375$ of this example. The example is optimal when one colour has the smallest possible asymptotic density $2/9$. The unrestricted minimum in this model remains open. No restriction is placed on the colours of the intrafibre blocks. These blocks together meet $O(N^2)$ relevant configurations.

## 2. A local cover of the cube

Use the bounded-fibre comparison simultaneously on all four colours, including the split tests with actual unequal tags. At a slow decreasing cutoff the four potential supports cover every cell. Each is partial Latin with the crossed-cell property on almost all lines by the single-colour argument, so has size at most seven. A size-seven table has form
$$
                         \sum a_x(t_x)=b\ne0                       \tag{3}
$$
in its own three bijections to $G^*$. Thus at least three tables have size seven. We can choose **three disjoint** such tables. If all four have size seven the single excess occurrence is just one double cover, so omit one of its two tables.

Here are the precise finite checks in [check_four_palette.py](check_four_palette.py). Normalize the first role in (3) to the identity by a common linear change, since all permutations of the three letters extend to $GL(G)$. There are $6^2\cdot3=108$ different seven-tables and $6^2=36$ different six-tables obtained by also permitting $b=0$. Each has just one presentation with this normalization. By permutations of the physical tags the first of the three disjoint seven-tables can be taken to have all roles identity and constant 1. Among the 26 seven-tables disjoint from it, there are 31 disjoint pairs, ten leaving a partial Latin complement of size six. Every such complement is itself of form (3) with $b=0$, and none lies in any seven-table. Thus all four supports partition the cube with sizes $7,7,7,6$. This last part did not require a separate crossed-cell test on the six-table.

Two other properties are checked for every such partition.

* At each role $x$, the four letters $a_{c,x}^{-1}(b_c)$ are a permutation of $G$ when inverse charts are extended by fixing zero. This also follows from row degrees. Each seven-table has a single row of degree three at this letter and the other rows have degree two. Each row of the six-table has degree two.
* For two roles $x,y$, set $R_c=a_{c,y}^{-1}a_{c,x}$. In the above normalization the four $R_c$ coincide or form two equal pairs differing by a transposition. This holds for arbitrary names of the physical tags because changing them multiplies all four maps on the left and right by common permutations. In particular the product of their signs is positive.

## 3. Why the six-table exceptions disappear

For one colour on a Pasch, four charts as in (3) may now have zero constants. Normalize the three transitions from line 1 to identity as in Pasch gluing §3. The same [checker](check_four_palette.py) runs the full split test for all $6^3 4^4=55,296$ remaining chart and constant choices. Of the systems with no split, 64 have identity remaining transitions and zero sum of the four constants. Precisely nine others survive. In each, **all four constants are zero and the remaining three maps are odd**. Thus any triangle of the four lines has negative product of transition signs in these nine cases, including the triangle missing line 1.

Consider now all four colours on one good Pasch. At most one colour can have zero constant on all four lines by §2. On any triangle of lines, the product of its transition signs over all four colours is positive. Indeed regroup the signs by line, obtaining at each line the sign product for the two roles in that triangle, positive by §2. Hence none of the nine exceptions can occur. Every colour has consistent transitions and zero sum of transported constants.

The proportion of base Pasches having a defective table or a split in any colour is $o(1)$ as in Pasch gluing §6. Apply its §§4–5 separately to the four colours. The argument after the local lemma requires no nonvanishing of the constants, only consistent transitions and the four-term equation. This yields (1) on almost every line. The four support probabilities at each potential triple have sum one. Where supports partition, the unique high probability is at least one minus three cutoffs. The linear marginal tests for all families of (1) have log size $O(n)$ and give actual agreement except at $o(N^2)$ blocks, by the same comparison. The simultaneous assertion concerns the four membership indicators, without needing any agreement on the exceptional lines. Independent concentration on the actual tables gives the density bounds in §1.

## 4. Simultaneous alignment on one Fano plane

Take a plane all of whose lines satisfy the good cover with the coordinates of (1). These planes have proportion $1-o(1)$. We show that after a fixed linear change per colour **for this plane**, the $b^c_L$ are a permutation of $G$ on every line of the plane. No global common chart is assumed.

Use colour zero to identify every tag set with $G^*$, making $v_{0,x}=I$. Make $v_{c,p}=I$ for all colours by independent linear changes at one fixed base point $p$ of the plane, applied to each colour throughout. For each other point $x$, §2 on the pair $p,x$ says its tuple of maps is either all identity or a single transposition in precisely two positions among the three nonreference colours. Any two such two-subsets intersect. Therefore all nonidentity maps are the same transposition $T$, since two different transpositions would give a nontrivial even map at their common position on the pair $x,y$, impossible by §2 with the identity at position zero.

Write $D_x$ for the subset of positions with $T$ at $x$, including the possibility of the empty subset. Extend $T$ linearly with fixed nonzero letter $a$ and let $\pi:G\to\mathbb F_2$ have kernel $\{0,a\}$. If there are no such maps we are done. On any line $L$ through $x,y$ with $D_x\ne D_y$, the two role permutations of constants from §2 differ by applying $T$ exactly on $D_x\triangle D_y$. For both to be permutations, the two moved letters occur either both there or both outside it. Thus the four bits $\pi b^c_L$, modulo common complementation, give the class of $D_x\triangle D_y$. In particular no line has three different $D$ values, since the nonempty differences omit position zero and so cannot differ just by complementation.

There are at most three $D$ values on this plane by generating from a basis. If there are three, the no-rainbow argument of [ternary sail energy §3.2](ternary-sail-energy.md) puts them in classes of sizes $1,2,4$, with the first two making a line. All lines are mixed and all three pairwise differences occur. The vectors $(\pi b^c_L)_c$ modulo complementation therefore give all three nonzero letters of the binary plane of even four-bit vectors modulo the all-ones vector. But the sum over lines missing any fixed point is zero by (1). Thus all pencil sums are equal. As in ternary sail energy §2, nonzero line labels with this property use at most two values. This rules out three classes.

For two classes normalize the majority class to use identity by applying $T$ to its two positions if needed. If every line meets it, the role permutation there proves the desired conclusion. Otherwise the minority class is exactly a line $L_0$. Let its two positions with $T$ be $c,d$. On all six mixed lines $\pi b^c_L=\pi b^d_L$ by the difference rule. Their sum over a Pasch containing $L_0$ gives equality also at $L_0$. Hence $T$ acts on those two letters together or fixes both. Reversing that action in the minority role permutation still gives a permutation. This proves the claimed alignment in all cases.


## 5. The plane score

Index lines of this plane by their nonzero normals $u\in\mathbb F_2^3$. For each colour the function $u\mapsto b^c(u)$ is affine, with value at zero given by the sum of all seven omissions. Indeed the indicator of the line on nonzero $x$ is $1+u\cdot x$ over the binary field. For the aligned colours even the four values at zero are a permutation. If any two agreed there their difference would be a linear map from dimension three to dimension two, hence vanish somewhere nonzero.

Let $k_c,z_c$ count the nonzero normals where $b^c(u)$ is respectively zero or equal to $b^c(0)$. Thus $z_c$ counts zero-sum complements of lines, including when some line sums vanish. The number $S_c$ of potential successful tag assignments for a sail of colour $c$ is the number of linear maps on this plane avoiding its seven omissions, by the basis argument of [Pasch omissions §3](pasch-omissions.md). There is no nonvanishing hypothesis in that argument up to the map count. For the following table subtract a linear function to fix the three basis values at zero, then try the $4^4$ remaining omission lists and $4^3$ linear maps as in the checker.

| $(k_c,z_c)$ | $(0,3)$ | $(0,7)$ | $(1,1)$ | $(2,1)$ | $(3,3)$ | $(4,3)$ | $(7,7)$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $S_c$ | 11 | 15 | 9 | 8 | 8 | 6 | 0 |

For completeness, simultaneous alignment reduces all joint cases to a small list. Identify colours with $G$ so $b^c(0)=b^0(0)+c$. Every permutation of $G$ is affine, so write $b^c(u)=b^0(u)+D_u c$ with $D_u\in GL(G)$ and $D_0=I$. Each matrix entry depends affinely on $u$. Its image has at most two matrices. In fact for each nonzero input the set of outputs is affine and avoids zero, hence has size at most two. If the two basis outputs varied independently their two possible sets of size two in a three-element set would intersect, allowing a singular matrix. The same issue rules out a fixed output lying in the variable set. Thus the whole matrix depends on at most one bit.

After conjugation the two options for the nonidentity matrix are a transposition or a three-cycle. Both must be included. Test the $4^4$ possibilities for the affine term, eight linear bit functions and these two conjugacy classes. The bit zero repeats the constant-matrix cases, harmlessly. For $S=\sum S_c$ and $Z=\sum z_c$ the [integer checks](check_four_palette.py) give the following list.

| $(S,Z)$ | $(33,4)$ | $(33,16)$ | $(34,8)$ | $(35,8)$ | $(36,12)$ | $(37,20)$ | $(40,16)$ | $(44,20)$ | $(45,28)$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tests | 1848 | 28 | 840 | 840 | 392 | 28 | 84 | 28 | 8 |

**Obstruction.** The stronger pointwise inequality $4S\ge128+Z$ suggested by the transposition check fails in 28 cases for a three-cycle. For example take $b^c(u)=R^{u_1}c$ where $R$ cycles the three nonzero letters. One colour then has $(k,z)=(7,7)$ and the others have $(0,3)$. This is an actual local rule with common charts. Any affine function of the normal is obtained from seven point omissions, since the seven vectors $(1,x)$ for nonzero $x$ span dimension four. In contrast the transpositions in §4 come from comparing physical tags across points and do not constrain this new matrix in the same way.

## 6. Transfer and construction

There are $n(n-1)(n-3)/6$ base sails. As in Pasch omissions §3, each successful potential tag assignment costs a factor $3^{-4}$ in actual occupancy. Concentration over rule families of log size $O(n)$ allows all such rules to be tested simultaneously, even with arbitrary choices resolving ambiguities on exceptional lines by one fixed priority order. Those lines and $o(N^2)$ further changes cost $o(N^3)$ sails. Thus the normalized answer is $(\mathbb E S)/(6\cdot3^7)+o(1)$ and the lower bound follows from $S\ge33$.

For an upper example take a common bijection on each tag set to $G^*$, and add an independent uniform shift from $G$ at each base point. Colour each actual transversal block by the sum of its shifted labels. Four blocks of one colour sum to zero after including the base coordinates. Thus the nonsail on seven points would identify two different leaves, impossible. Intrafibre blocks may be coloured arbitrarily at negligible cost. At a fixed sail with distinct projected points the four colour variables are independent uniform since each spoke has its own private leaf and the transversal gives a fourth independent form. The probability of a monochromatic sail is $1/64$. Averaging over shifts gives the upper example for every choice of the Latin tables. The induced palette avoids monochromatic nonsails only up to the negligible intrafibre contribution.


## 7. A gain by comparing neighbouring planes

We can improve the 33 in §6 to $33+3/100$. Retain the joint counts $k_c,z_c$ from §5 and write $A=S-33$, $J=1_{\exists c:\ k_c=7}$. The same enumeration gives
$$
 Z-4\le 12 J +4 A.                                                \tag{4}
$$
If some $k_c$ is three, then $A\ge2$. If some $k_c$ is four, then $A\ge1$. At $A=0$, the sorted $k$ list is either $(1,2,2,2)$ or $(0,0,0,7)$. Our claim on each six-space all of whose planes are good is
$$
                      \mathbb E J\le8\mathbb E A .                 \tag{5}
$$
All averages inside a space are uniform over its three-dimensional subspaces. In what follows a plane with $J=1$ has a unique colour $c$ of zero constant throughout that plane.

**A four-space.** If the 15 planes are not all of indicator one, the number $m$ of planes of indicator one is at most $8/7$ times the number with $A\ge1$. This needs proof only if there is such an indicator-one plane $W$. Every other such plane has the same distinguished colour $c$, since they meet in a line. By subtracting a linear function we can make $g_c$ vanish on the nonzero points of $W$. On the outer coset write its list as $a_x$, $x\in W$. Fix $a_0=0$ by another linear shift. The other fourteen planes correspond to the fourteen affine two-flats $F$ of this coset and satisfy
$$
                    k_c=1+\#\{\{x,y\}\subset F:a_x=a_y\}.
$$
Indeed their inside line has constant zero and their six other lines use exactly the six pairs of outer points. Over the $4^7$ lists, for $2\le m<15$ the number of these fourteen planes with $k_c=3$ or $4$ is at least $7m/8$. The [two integer tests](check_four_palette.py) in neighbours check this and the following singleton case.

Suppose $m=1$ and $A(W)=0$. Another colour $d$ on $W$ has $(k_d,z_d)=(0,3)$. By §2 of [ternary sail energy](ternary-sail-energy.md) its line constants take two values according as a line goes through one fixed point $w$ or avoids it. Thus after a linear target change and subtracting a linear function, $g_d$ on $W\setminus\{0\}$ equals 1 except for value 2 at $w$. These point values have the required line constants, so their difference from the given values is additive. On each outer affine two-flat the value $k_d$ is now the number of pairs with
$$
                    a_x+a_y=\begin{cases}
                    2&x+y=w,\\ 1&x+y\ne w
                    \end{cases}
$$
using the new outer list for $g_d$. Over its $4^7$ possible normalized lists at least one of the fourteen counts is outside $\{1,2\}$. This forces $A\ge1$ there since $m=1$. The argument uses individual colour lists only, so no independence between the lists is needed.

**A six-space without a full set of indicator-one planes.** First suppose every plane of indicator one belongs to some four-space not entirely of indicator one. Each plane is in seven four-spaces. Summing the preceding bound over the latter spaces and allowing each positive $A$ up to seven uses proves (5).

Otherwise fix a plane $W$ with indicator one and every four-space containing it entirely of indicator one. The distinguished colour is always the same $c$. On each such four-space $g_c$ is linear off zero by (1). Extend at zero by zero for this argument. After a linear shear killing its restriction to $W$, it is constant on every coset of $W$. Thus $g_c$ factors through the quotient of dimension three. If the quotient function is not linear, choose a quotient line with nonzero sum. There are exactly $7\cdot16=112$ planes with this two-dimensional image and kernel of dimension one. Choose the kernel point in $W$, then one of the 16 linear maps from the fixed image space to the two-dimensional quotient of $W$ by that kernel, using any splitting. Each such plane has $k_c=3$, from its three lines through the kernel point, and hence $A\ge2$. Since there are 1,395 planes in a six-space, $\mathbb E A\ge224/1395>1/8$. If the quotient is linear, all planes have indicator one.

**A six-space with all indicators one.** The distinguished colour is common to all planes by moving between bases one vector at a time, keeping two shared points spanning a line. Its score is zero. Each other colour has nonzero constants throughout. Its individual score is 11 plus four times the indicator of a monochromatic Fano plane for its line constants. We show that each of these three colours has at least 15 monochromatic planes.

Apply the five-space lemma and the seed analysis of [ternary sail energy §§3–5](ternary-sail-energy.md). If a seed has all three five-space extensions special, they are all of exceptional type (7) there. Consequently (10) there holds, and all nonzero directions of the two-dimensional complement are exceptional. In the aligned coordinates the function is $(0,1)$ at each nonzero point of the kernel, since the first bit is zero and the value is nonzero. Thus each plane spanned by the kernel and any one of the 15 nonzero quotient points is monochromatic. Otherwise each seed is in at most twice as many special extensions as nonspecial ones. As in (6)–(8) there, a fraction $P$ of special five-spaces satisfies $16P\le44(1-P)$. Every nonspecial five-space contains at least six monochromatic planes. Averaging gives at least $1395\cdot6(4/15)/155=14.4$ monochromatic planes, hence at least 15. This proves $\mathbb E A\ge 3\cdot4\cdot15/1395=12/93>1/8$, completing (5).

**Conclusion.** Almost all six-spaces have only good planes, by the fixed dimension and a union bound. Moreover $\mathbb E Z\ge7-o(1)$ since each $g_c$ has parallelogram agreement at least $1/4$ by Cauchy on the four derivative values. The fraction of linearly dependent input triples is negligible and the identification with $z_c/7$ needs no avoidance condition. From (4)–(5),
$$
              3-o(1)\le12\mathbb E J+4\mathbb E A
                         \le100\mathbb E A+o(1).
$$
Hence (2) strengthens to
$$
         \#\{\text{monochromatic sails}\}\ \ge\
            \left(\frac{33.03}{6\cdot3^7}-o(1)\right)N^3 .         \tag{6}
$$
The arguments here use the affine constants per colour across an entire six-space. The extra alignment in §4 is used within individual planes only. The three-cycle obstruction survives locally. The random-shift example remains above this lower bound and is improved in §9.


## 8. Global alignment for counting and an exact finite optimization

The limit of the optimum subject to the subcubic nonsail constraint can be computed to arbitrary additive accuracy by finite problems with **no random host**. This statement concerns the sail count. It need not preserve which actual triple has which colour.

**Exact repair.** Use as a point colour the tuple of the four $v_{c,x}$ and $g_c(x)$ in (1), with a fixed numbering of the three physical tags. The alphabet is fixed. Forbid each ordered pattern of three such colours on $x+y+z=0$ for which the four tests fail to partition the potential cube into one six-table and three seven-tables. Its density is $o(1)$ by §§2–3. Apply [Fox, Tidor and Zhao, Example 1.11 and Theorem 1.14](https://arxiv.org/pdf/1911.03427#page=5) as in Pasch omissions §1. Changing $o(n)$ point tuples gives exact partitions on every base line and costs $o(N^2)$ actual memberships. This is a fixed-alphabet use only.

Normalize the charts as in §4 but throughout the whole space with a single reference point. Each pair lies on a line, so the common transposition argument applies unchanged. There are globally at most two patterns $D_x$. Indeed three points with distinct patterns cannot form a line and would generate a plane violating §4. Normalize the majority pattern to identity. For a line in the minority class, let the two altered positions be $i,j$. The scalar label
$$
                          \pi(b^i_L+b^j_L)
$$
is zero on all mixed lines. If it is one on a minority line $L$, its support in any Fano plane through $L$ consists of three lines through a point, four lines avoiding a point, or all seven lines, by affineness on the nonzero normals. All supported lines intersect $L$ and must be entirely minority. They cover at least six points of that plane. Therefore every four-point coset outside the two-space of $L$ contains at least three minority points. Together with $L$ this contradicts the choice of the majority. The scalar is thus zero also on all minority lines. As in §4, the four $b^c_L$ are now a permutation on **every** line in this common normalization.

Identify the colour set with $G$. Since $\sum_c b^c_L=0$, the point function $\sum_c g_c$ extends linearly with zero at the origin. Add this linear map to one $g_c$, leaving all constants unchanged. On the four colours, functions to $G$ with sum zero are affine, by evaluating at zero, two basis vectors and their sum. Thus we can now write
$$
               g_c(x)=f(x)+B(x)c,\qquad
               f:V^*\to G,\quad B:V^*\to\operatorname{End}(G),
                    \quad \sum_{x\in L}B(x)\in GL(G).              \tag{7}
$$
This classification applies to the omissions up to the allowed changes. The physical tag charts can still differ by the transpositions. For counting sails they can all be replaced by identity, since each colour uses its own bijection at each point and the score is the number of linear maps avoiding its omissions. Conversely any pair $f,B$ in (7) gives a complete partition with common identity charts, selecting the unique colour $c$ such that the sum of the three physical nonzero letters is the sum of $f+B c$ on the line. In that colour use the injective labels $(x,t+f(x)+B(x)c)$. All its selected transversal blocks sum to zero. Thus these rules have no monochromatic nonsails of seven points among transversal blocks, independently of the Latin tables.

**Finite optimization.** For $r\ge3$ let $s_r$ be the minimum mean $S$ over the three-spaces of $\mathbb F_2^r$ among the finite choices (7). The means use the score in §5. Restriction to random linear subspaces makes $s_r$ nondecreasing. By §§6–7 and the independent-shift construction,
$$
 33.03\le s_\infty=\lim_r s_r\le 2187/64 .
$$
For the last upper bound one can also take $B$ constant identity and $f$ independent uniform directly in the finite problem. Indeed each of the $3^7$ potential assignments is monochromatic with probability $1/64$. The sharp asymptotic minimum in $N^3$ units is **exactly** $s_\infty/(6\cdot3^7)$ for the random lifts with the stated nonsail constraint. The upper direction uses a minimizing rule at each dimension, with concentration as before. The lower direction is the simultaneous comparison, repair and alignment just proved, followed by (7).

There is an explicit convergence estimate. Extend a minimizing pair at rank $r$ to zero using any $B(0)\in GL(G)$ and any $f(0)\in G$. Pull back along a uniform linear map from a larger binary space to $\mathbb F_2^r$, without requiring surjectivity. Lines mapping degenerately have matrix sum $B(0)$ and still work. For a fixed three-space its image has rank three with probability $\alpha=(1-z)(1-2z)(1-4z)$ where $z=2^{-r}$. On this event the image space is uniform. Rank two has probability $\beta=7z(1-z)(1-2z)$ by choosing the kernel point, and the remaining probability gives rank at most one.

At rank two the three lines through the kernel point have the same permutation $c\mapsto f(0)+B(0)c$. The four others use the image line permutation. Choose the former uniformly at random from the 24 permutations. After relabelling the colours to make the latter identity, the counts of $S=33,36,37,40,44,45$ are respectively $2,9,3,6,3,1$ by §5. Thus the mean at rank two is $153/4$. At lower rank it is 45. Averaging proves
$$
   0\le s_\infty-s_r
       \le \beta(153/4-s_r)+(1-\alpha-\beta)(45-s_r)
       \le 84\cdot 2^{-r}.                                        \tag{8}
$$
The last estimate just charges 12 for each rank loss and uses $1-\alpha\le7z$. The finite search grows quickly, so (8) alone is not an efficient algorithm.

This formulation separates the class with constant $B$ from the case where two different invertible matrices can alternate on a plane. In particular a three-cycle from §5 is allowed by the actual global rules, for instance $B(x)=I+(R-I)h(x)$ for any binary function $h$. Then every line sum is either $I$ or $R$.

## 9. Attaining three of the single-colour optima simultaneously

Identify $G$ additively with the field of order four and take a function $g:V\to G$ with sum-free graph. In (7) take $f=0$ and let $B(x)$ be multiplication by $g(x)$. The line matrix multiplies by $b_L=\sum_{x\in L}g(x)\ne0$, so is invertible. This gives the particularly simple actual colouring
$$
                  c=\frac{\sum_{x\in L} t_x}{b_L}
$$
where $t_x$ are the physical tags numbered by the three nonzero field elements. As in §8 no monochromatic nonsails of seven points occur among its transversal blocks.

Colour zero has density $6/27+o(1)$ and sail score zero on every plane. The other three colours have density $7/27+o(1)$ each, and their omissions are $c g(x)$. Thus their sail scores are identical. In particular with $M$ the monochromatic plane fraction for the line sums of $g$, the total plane mean is $33+12 M$. Choose the sharp rank-four function of [ternary sail energy (3)](ternary-sail-energy.md). Combining (4) there with the negligible dependence probability in the growing dimension limit gives
$$
 s_\infty\le24+21\cdot227/512=17055/512.
$$
After the factor $1/(6\cdot3^7)$ we obtain the interval
$$
           \boxed{\qquad \frac{367}{145800}\ \le\
                 \frac{s_\infty}{6\cdot3^7}\ \le\
                         \frac{1895}{746496} .\qquad}               \tag{9}
$$
If any one colour has density $2/9+o(1)$, the other three must all attain their upper endpoint up to $o(1)$ since the densities sum to $1+o(1)$. Applying the sharp single-colour bound to each in turn proves the upper example is optimal under this extra hypothesis. This uses the individual endpoint results only, without assuming independent choices of the three omission functions. The construction provides actual compatibility of the simultaneous equality examples.

For the finite problem $s_3=s_4=s_5=33$. Indeed the same four-dimensional example pulled back to dimension five has no monochromatic Fano plane in its line sums. A three-space maps injectively to a seed or contains the kernel point, in which case the lines through the point have colour $(0,1)$ and all others have first bit one. Use restriction for the smaller orders. In dimension six the pullback has exactly 15 monochromatic planes, the planes containing the kernel. Thus $s_6\le33+12/93$. The asymptotic $33.03$ lower bound uses the growing-dimension estimate on $Z$. To see a finite bound at dimension six, for each point and colour the 31 lines have four possible constants. Two distinct such lines agree with probability at least $(3\cdot8\cdot7+7\cdot6)/(31\cdot30)=7/31$. As in ternary sail energy §2, the agreement probability is the mean of $z_c/7$. Thus $\mathbb E Z\ge196/31$ and $s_6\ge33+72/3100$ by (4)–(5). The [checker](check_four_palette.py) verifies the four field values, the partitions and plane counts through dimension six, the rank-two histogram in §8 and the two rational constants in (9).
