# A flag decomposition for every invertible line-sum system

[Provisional hand proof, independent review requested.] This is a deterministic statement about all the matrices in [four-palette (7)](four-palette.md). It does not impose a sail bound, a seed, or a constraint on any column. It also applies on the original binary space, independently of the probabilistic quotient arguments. The resulting matrices can use more than two line values globally.

## 1. Statement

Let $V$ be a binary space of dimension $d\ge2$ and let $B:V^*\to\operatorname{End}(\mathbb F_2^2)$ be any function on its nonzero points. Assume
$$
     M(x,y)=B(x)+B(y)+B(x+y)\in\mathcal G=GL(2,2)
      \qquad(x,y\ne0,\ x\ne y).
$$
Two such functions give the same line sums exactly when their difference extends linearly with value zero at zero. Call this change a shear. The following classification uses a flag of subspaces.

**Theorem.** Up to a shear there is a direct-sum expression $V=V_1\oplus\cdots\oplus V_l$ and functions $m_j:V_j^*\to\mathcal G$, each with at most two values, such that
$$
         B(x)=m_j(x_j),\qquad j=\max\{i:x_i\ne0\}.                \tag{1}
$$
Conversely every such expression works. The last space may be taken to have dimension at least two. The cumulative subspaces and the pairs of allowed values admit a canonical choice, specified below. The splittings into complements need not be unique.

Consequently up to a shear even the **point** matrices can all be taken invertible. Every pencil of incident line matrices contains one or two common values occurring at **every** point, and the sets of incident matrices at any two points are nested by inclusion. This last assertion concerns sets, not lists with multiplicities.

The only fact about $\mathcal G$ used below is that no four distinct elements sum to zero. The sum of its six matrices is zero since each nonzero column occurs twice in either position. A zero sum of four distinct entries would leave a zero sum of two different entries. The proof therefore works for any nonempty finite subset of a binary vector space with no zero sum of four distinct members.

## 2. Isolated sets and their order

Colour the edge $xy$ of the complete graph on $V^*$ by $M(x,y)$. A whole projective line has a single colour. There is no rainbow triangle, since for independent $x,y,z$
$$
             M(x,y)+M(y,z)+M(z,x)+M(x+y,y+z)=0.                  \tag{2}
$$
In a zero sum of four colours each has even multiplicity. For dependent distinct points all three edge colours are equal.

For a fixed label $a$ let $E(x,y)$ be the binary indicator of that colour, defining it to be zero for repeated points or a zero argument. It satisfies
$$
       E(x,y)+E(x+y,z)=E(x,y+z)+E(y,z)                           \tag{3}
$$
by the same cancellation for independent points. The dependent cases follow by the line rule and the zero convention. Put $H_a=\{h:E(h,y)=0\text{ for all }y\}$. This is zero together with the isolated points of colour $a$. By (3), $E(x+h,y)=E(x,y)$ for $h\in H_a$, and $H_a$ is a subspace. By symmetry one may translate either argument separately.

The colour-$a$ graph on $V\setminus H_a$ is connected whenever it is nonempty. Indeed suppose $v,z$ belong to different nontrivial components, and let $w$ be an $a$-neighbour of $v$. As $w+v$ belongs to the component of $v$, (3) gives $E(w,v+z)=1$. Thus $v+z$ lies in that component. Interchanging $v,z$ is impossible. In particular any one point of $H_a^*$ sees all points outside $H_a$ in a single colour other than $a$, by following a path and using the absence of rainbow triangles.

**Nesting.** If the two subspaces $H_a,H_b$ were incomparable, pick $x\in H_a\setminus H_b$ and $y\in H_b\setminus H_a$. The colour on $xy$ differs from both $a$ and $b$. Hence $x$ has no $b$-neighbour outside $H_a$ by the preceding paragraph. But any $b$-neighbour $u$ inside $H_a$ would give a $b$-neighbour $u+y$ outside by the translation property for $H_b$. This contradicts $x\notin H_b$.

## 3. The first layer

Let $A=\{a:H_a=\{0\}\}$. It is nonempty by nesting, since every point has an incident line. Each colour in $A$ connects all vertices. At most two colours can do so. For completeness, if three did, merge any other colours into the first. In a three-colouring with no rainbow triangle delete a vertex $v$ and by induction choose a disconnected colour $a$ on the remainder, the two-vertex case being immediate. Between any two $a$-components all edges have one common colour by paths. If $a$ connects the original graph each component has an $a$-neighbour of $v$. Any edge $vw$ of a different colour forces that colour on all edges between the component of $w$ and each other component. Thus two different colours other than $a$ cannot both occur at $v$, a contradiction. This is the elementary argument of [punctured pencils §1](punctured-pencils.md).

Let $H$ be the smallest nonzero $H_b$ for $b\notin A$, taking $H=V$ if there is no such label. At all nonzero points of $H$ the set of incident colours is exactly $A$. If $H=V$, all line sums lie in $A$. Project the point function modulo the difference of the two allowed colours, after adding one of them as a constant. For a singleton use the zero subspace. This projected function has zero line sums and hence extends linearly. Lift the linear map and remove it by a shear. This gives (1) with a single layer.

If $H$ is proper, take $b$ with $H_b=H$. At each $h\in H^*$ all joins to the outside have a common colour $m(h)\in A$ by connectivity in §2. Choose a complement $U$ of $H$. For every $u\in U^*$ we have
$$
            B(u+h)=B(u)+L(h),\qquad L(h)=B(h)+m(h)
$$
with $L(0)=0$. This formula holds with **any** starting point outside $H$, so $L$ is additive by translating twice. Remove $L$ by a shear extended by zero on $U$. The point function becomes $m$ on $H^*$ and is constant on each nonzero coset of $H$. On $U^*$ it again satisfies the initial hypothesis. Also every point of $U^*$ has an incident $b$-line in this restriction, since $b$ occurs at every outside point, never on a line meeting $H^*$, and the line sums away from $H$ descend. Thus $\dim U\ge2$. Iterating proves the theorem. The nested spaces in the original domain are obtained by taking preimages from the successive quotients. The common incident sets at each step are intrinsic to the line sums.

Conversely, on a line take the highest layer present. Either three positions occur in it with distinct nonzero projections, or exactly two have the same projection. In the first case three values from a two-element set sum to one of them. In the second the two equal values cancel, leaving the value at the third point. Thus every sum belongs to $\mathcal G$.

## 4. Sharp concentration on two matrix values

There is a single pair of matrices which, after a shear, covers at least $7/8-o(1)$ of the **points** and whose union of line classes covers at least $21/32-o(1)$ of the **lines**. Both fractions are best possible even if the two pairs are chosen separately and the point shear is optimized.

Take the canonical top space of order $q$ and denote by $K$ the direct sum of all the lower spaces. At least $1-1/q$ of points are in the top layer. The fraction of lines projecting with rank two is
$$
                 (1-1/q)(1-2/q)+O(1/|V|),
$$
by sampling two independent points, excluding dependent pairs at cost $O(1/|V|)$. For $q\ge8$ this suffices for both assertions. For $q=4$ the sole top line has a single label $A$, which can be used at every top point. In $K$, the highest remaining layer has some letter $C$ on at least $|K|/2$ points. Indeed among the $2^j-1$ nonzero projections in that layer a more frequent letter occurs at least $2^{j-1}$ times, including for $j=1$. If $K=0$ there is nothing to prove. The two letters cover at least $3/4+1/8$ of the points up to rounding. Besides the top lines, a line with exactly one point in $K^*$ of letter $C$ and two points outside $K$ has sum $C$. Its probability is at least $3(1/8)(3/4)-O(1/|V|)$. Adding $3/8$ proves $21/32$. If $C=A$ add any second letter.

For sharpness take four distinct labels $A,C,D,E$. On the outside of a codimension-two space $K$ use $A$. On $K$ use $C$ outside a hyperplane $J$ of $K$, then $D$ on $J$ outside a hyperplane $I$ of $J$, then $E$ on $I^*$. These layers obey (1). The point fractions tend to $3/4,1/8,1/16,1/16$. The line fractions tend to
$$
              3/8,\quad 9/32,\quad 9/64+3/128,\quad
                                    9/64+3/128+1/64.
$$
Indeed when a hyperplane splits a layer, lines with two outside points and one inside contribute the inside point label. Inside $K$, three quarters of its lines have two points outside $J$ and the remaining quarter are in $J$ with sum $E$. Hence the two most frequent line labels give exactly the asserted limit.

No linear shear improves the point bound in this example. If the tested pair contains $A$, project the shear modulo the span of the pair difference. A nonzero projected map misses at least $|V|/4$ of the outside points, since its support is at least half the space. If the projection is zero, membership in the pair is unchanged everywhere. For a pair omitting $A$, outside hits require the shear to take one of two specified nonzero values. At most half the full space can do this for a linear map of any rank. Even with all of $K$ included this covers at most three quarters.

For $q=4$ the largest layer accounts for three quarters of the points but only three eighths of the lines by rank two alone. Thus a direct substitution of a point exception fraction in [ownership bits §4](ownership-bits.md), where the input is a line exception fraction, is unjustified.

## 5. Counting the flags without multiplicity

The maximum number of distinct line matrices in dimension $d$ is $\min(6,d-1)$. Indeed a proper first layer of dimension $h$ adds at most $h$ colours, since at dimension one it has only one nonzero point. The terminal layer contributes at most its dimension minus one. For equality take a terminal two-space and add one-dimensional layers with fresh labels until the palette runs out. Each such layer contributes its label on joins to the outside, while the terminal lines keep theirs.

One can also count the possible line-sum functions exactly in arbitrary dimension. Let $G(d,h)$ count $h$-subspaces. For $r=0,1$ put
$$
     T_r(d)=2^{2^d-1-rd},\quad
     U_r(d)=T_r(d)-\sum_{h=1}^d G(d,h) U_r(d-h),
       \qquad W_r(d)=2U_r(d)-T_r(d).
$$
Here $T_r$ counts binary masks on the nonzero points with a fixed extension at zero, up to linear shears if $r=1$. The number with trivial period space is $U_r$. Use ordinary translation periods for $r=0$, and for $r=1$ the directions of constant derivative. Indeed one can cancel the derivative on the period space by a linear shear in the second case. For a given period space the mask then descends to a mask on the quotient with no further periods, modulo precisely the quotient shears in the second case. This gives the recursion. The counts for either choice at zero coincide by complementation.

In a proper first layer, the number of masks using a given pair as their common incident set is $W_0(h)$. For a point $x$ of the layer, its outside lines have label $m(x)$. An inside line through $x$ gives the other label exactly if $m(y)\ne m(x+y)$ for its other two points. Failure at some $x$ is equivalent to an ordinary nonzero period for the extension with value $m(x)$ at zero. The two failure events for opposite extensions are disjoint, since periods $x,z$ for opposite extensions would imply $m(x)=m(x+z)=m(z)$ when distinct, and cannot coincide. Subtracting both events yields $W_0$. This count includes no shear division, as the outside labels determine $m$ itself.

At a terminal layer of dimension $d\ge2$ the analogous number is $W_1(d)$. A point sees just one label exactly when its direction is a constant derivative for the extension by that label at zero. The two failure events are disjoint because any two such pencils share their joining line. Here equal line sums identify masks up to linear shears. For a singleton common set both counts are one.

Let $F_{d,a}$ count all line systems for a **specified** common set $A$ of size $a\in\{1,2\}$, using any of the six labels elsewhere. Put $w_r(d,1)=1$ and $w_r(d,2)=W_r(d)$. Then
$$
 F_{d,a}=w_1(d,a)+
     \sum_{h=1}^{d-2}G(d,h)\,w_0(h,a)
       \sum_{j=1}^2\left(\binom6j-\binom aj\right)F_{d-h,j}.        \tag{4}
$$
In the quotient at least one of the common labels must be outside $A$, precisely the subtraction in (4). Conversely this condition gives an outside label with isolated space exactly $H$. Along with the inside mask condition this makes the chosen first layer canonical. One quotient system and the map $m$ recover all line sums independently of a choice of section, and each is recovered from those sums. Thus (4) has no multiplicity from the splitting. The total is $6F_{d,1}+15F_{d,2}$.

| Dimension | Total modulo shears | Two labels both incident at every point |
|---:|---:|---:|
| 2 | 6 | 0 |
| 3 | 216 | 0 |
| 4 | 43,296 | 26,040 |
| 5 | 1,013,042,496 | 1,004,831,520 |
| 6 | 2,161,728,078,311,924,736 | 2,161,727,694,378,270,720 |

The [checker](check_matrix_flag.py) compares (4) with direct point assignments in dimensions two through four, counts binary masks through dimension four, and verifies the sharpness examples. The larger totals use only the recurrence.

## 6. Typical systems versus extrema

Under the uniform law on admissible point matrices, equivalently uniform on line systems since each has the same number of shears, with probability tending to one the whole space has just two labels and both occur at every point. Indeed $W_1(d)=(1-o(1))T_1(d)$ by a union bound over nonzero periods and the two extensions. For each fixed nonzero period, masks with constant derivative have at most $2^{2^{d-1}}$ choices before removing shears. Systems with a proper first layer are negligible. A flag, choice of complements and the pairs of labels contribute only $2^{O(d^2)}$ choices by an ordered basis and the break positions. A flag with at least two layers contributes at most $2^{\sum_j 2^{d_j}}\le 2^{2^{d-1}+2}$ further choices of masks, where $d_j=\dim V_j$. Divide by $T_1(d)$.

Thus for these typical matrices the stronger two-label lower bounds of [ownership centres](ownership-centres.md) apply for every offset and intrafibre colouring, subject to that note's assumptions. This sampling statement is separate from the independent Latin-table law. A colouring selected after exposure need not yield matrices uniform in this new sense. No unrestricted ownership minimum follows.

## 7. Relation to rainbow-free point colourings

[Chun, Douthitt, Ge, Huynh, Kroeker and Nelson, Theorem 6.8](https://arxiv.org/pdf/2505.13781#page=22) already characterize projective **point** colourings with no rainbow triangle by ordered joins of pieces using at most two colours. In the binary case such a join reads the colour in the last nonzero summand with the ordering convention of (1). See also the [journal version](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i4p5). For ordinary complete-graph Gallai colourings the typical two-colour phenomenon is studied by [Balogh and Li](https://arxiv.org/abs/1812.07747). The uniform ensemble in §6 imposes additional linear identities.

For a point map **already valued in** the permitted label set, admissible line sums are equivalent to having no rainbow line, by the four-distinct condition. Thus the representation in this special case belongs to the existing point-colouring theory. Our initial map is valued in the ambient binary space, and the hypothesis is on its line sums. The step needed before applying the point-colouring description is a single linear shear making all its values permitted. For example a map sheared to be zero on a basis is generally not such a colouring. Sections 2–3 derive this step from the line data, recover intrinsic layers from the isolated directions, and give the representation directly. Section 5 counts the line functions after identifying all shears. No claim is made here of priority for these additional conclusions.
