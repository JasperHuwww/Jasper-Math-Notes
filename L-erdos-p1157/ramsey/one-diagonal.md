# Finite tests on cells with exactly one diagonal coordinate

[PROOF, provisional hand proof for independent audit] This continues [binary factors §§1–3](binary-factors.md) and [parallel fillings §§1,4](parallel-fillings.md). The question is uniform four-cell density, not just fixed finite colourings. At the finite test it matters whether extra coordinates may use linearly independent triples.

## 1. A finite equivalent

Let $P_d=\mathbb F_2^d\setminus\{0\}$, $a=2^d-1$, $d\ge2$. Write $B(x,x)=x$ and $B(x,y)=x+y$ otherwise. Use a matched rectangle with the order
$$
             (x,y),\ (u,y),\ (x,v),\ (u,v),\qquad B(u,y)=B(x,v).
$$
A product rectangle uses the rule separately at each coordinate. On a single coordinate the possibilities and their names here are as follows.

| Type | Condition | Diagonal positions |
| --- | --- | --- |
| $T$ | $x=u=y$ | all |
| $O$ | $x=u\ne y$ | none |
| $A$ | $x\ne u,\ y=x$ | 1 and 4 |
| $D$ | $x\ne u,\ y=u$ | 2 |
| $C$ | $x\ne u,\ y=x+u$ | 3 |
| $J$ | $x,u,y$ linearly independent | none |

Let $V_h(a,L)$ be the set of ordered cells of $P_d^L$ with exactly $h$ coordinates where the row and column agree, $1\le h\le L$. Thus
$$
             |V_h|=\binom Lh\,a^L(a-1)^{L-h}.
$$
Let $\alpha_h(a,L)$ be the largest proportion of $V_h$ containing no matched rectangle with **no** $T$ coordinate. Each tested rectangle has exactly $h$ positions of each of $A,D,C$, on disjoint supports. At other coordinates it may use **either** $O$ or $J$. All four cells are different.

Let $\Delta$ be the supremum of possible upper limiting densities of cell subsets on arbitrary products of binary projective systems along sequences whose normalized uniform matched-rectangle count tends to zero. This count includes trivial rectangles and is divided by the cube of the product order. Equivalently $\Delta=0$ is the uniform square bound for these products at every fixed positive density. Singleton factors need not be included.

We have
$$
 \boxed{\quad
 e^{-1}\limsup_{d\to\infty}\alpha_1(2^d-1,2^d-1)
        \ \le\ \Delta
        \ \le\ \inf_{d,L,h}\alpha_h(2^d-1,L)
        \ \le\ \inf_{d,L}\alpha_1(2^d-1,L).
 \quad}                                                         \tag{1}
$$
In particular, it suffices to find **one finite** pair of parameters with $\alpha_1<\eta$ for each $\eta>0$. Conversely if the uniform bound is true, the one-diagonal independence ratios tend to zero on $L=a$. The same statement with $h$ fixed and $L=ha$ uses the constant $h^h e^{-h}/h!$ instead of $1/e$.

This criterion uses arbitrary tests on ordered cells. The resulting density theorem would imply the analogous cubic supersaturation on arbitrary positive fractions of unordered blocks by taking all six orientations. A counterexample on ordered cells need not be invariant on those orientations. For the reverse implication from one-diagonal sets invariant on orientations one can instead use the orientation-invariant version in §4 below.

## 2. Transfer from a fixed finite test

Fix $a,L,h$ and let $\alpha=\alpha_h(a,L)$. Suppose a subset $E$ on a product has density at least $\alpha+\epsilon$. Choose a cutoff $M\ge\max(7,a,L+3)$. Eliminate factors below $M$ by [cyclic subsquares §§2–5](cyclic-subsquares.md). We will compare to a law on the remaining factors. In particular all small factors in that law use independent common uniform cells. The comparisons are uniform in the number of such factors because $M$ was fixed before the input product.

Use the following random map on **all** of $V_h$. At a small factor use its common cell. At a large factor of size $b=2^r-1$ choose, independently at each such factor,

* a common uniform diagonal cell with probability $1/b^2$,
* otherwise, with conditional probability $L/[h(b+1)]$, a uniform coordinate of the input word and a uniform injective linear map $\mathbb F_2^d\to\mathbb F_2^r$, applied to both letters at that coordinate,
* a common uniform off-diagonal cell on the remaining branch.

Each fixed input cell has uniform image, since its diagonal probability at that factor is
$$
             b^{-2}+(1-b^{-2})\frac{L}{h(b+1)}\,\frac hL=1/b,
$$
and ordered unequal pairs have uniform images by transitivity. Therefore the expected proportion of the preimage of $E$ is at least $\alpha+\epsilon$. With probability at least $\epsilon$ it is above $\alpha$, giving a successful tested rectangle. There are at most $a^{3L}$ possible ordered rectangles. Some **fixed** tested rectangle has success probability at least $\epsilon a^{-3L}$.

For such a rectangle let $j$ be the number of its $J$ coordinates. Its joint image at order $b$ is uniform within each of the six types, with masses in units of $b^{-2}$ as follows:
$$
\begin{array}{c|rrrrrr}
 \text{type} &T&O&A&D&C&J\\ \hline
 \text{original}&1&b-1&b-1&b-1&b-1&(b-1)(b-3)\\
 \text{image}&1&(b-1)(b-2-j/h)&b-1&b-1&b-1&(b-1)j/h .
\end{array}                                                       \tag{2}
$$
Transitivity on ordered independent triples is used for the last column. Here $0\le j/h\le b-3$. The choice of $j$ can vary between applications. The law in (2) is a product for each fixed rectangle.

[Binary factors §1](binary-factors.md) permits precisely this **partial** conversion of $J$ to $O$. In that proof with $k=(b+1)/4$ one can increase the current off-diagonal trivial mass by up to a factor $k$ at a round, capped at the sum of the two masses. Stop at the desired mass in (2), allowing the final round to be fractional. Three rounds suffice since $k^3\ge b-2$. Perform them in parallel on all large factors. The conditional four-test comparison in [product steps §2](product-steps.md) transfers the fixed positive probability in the image law back through these three rounds and the bounded list of small-factor rounds. This yields a positive original probability depending only on the finite test and $\epsilon$, proving the right side of (1). In particular there is no requirement that every candidate use the same number of independent coordinates.

## 3. The converse

Use $L=ha$ factors of size $a$ and take a maximizing subset of $V_h$, regarded as a subset of the entire table. Its density in that table is
$$
      \alpha_h(a,ha)\binom{ha}{h}a^{-h}(1-1/a)^{ha-h}.
$$
Every successful rectangle has some $T$ coordinate. Under the original law that has probability at most $ha/a^2=h/a$. For fixed $h$ this tends to zero while the binomial mass tends to $h^h e^{-h}/h!$. This proves the remaining claim. With $h=1$, the forbidden rectangles are exactly those with diagonal indices $i,j,k,i$ at the four slots for three **different** indices $i,j,k$. The only other possibility in the layer is the common index at all four slots.

## 4. Orientation invariance and the actual block question

There is a corresponding finite equivalence for subsets of **unordered** blocks. Here the distinction between one orientation and all three matters. Permuting the three entries $(x,y,B(x,y))$ of a cell always gives another valid cell. A change of convention applies the same permutation to each of the four cells, simultaneously in every coordinate.

Write $\beta_h(a,L)$ for the independence ratio in the same layer when **every** convention is forbidden, without assuming that the subset itself is invariant. Write $\iota_h(a,L)$ for the independence ratio when the set is invariant under every convention. For an invariant set it suffices to forbid one convention. Thus $\iota_h\le\beta_h\le\alpha_h$.

Let $\Delta_{\rm bl}$ be the analogous upper limiting density among unordered block subsets having $o(n^3)$ four-sets on at most seven points, with product order $n\to\infty$. Let $\Delta_{\rm all}$ be the upper limiting density among arbitrary ordered tests with vanishing matched probability in every convention. Then
$$
          \Delta_{\rm bl}\le\Delta_{\rm all}
             \le\inf_{d,L,h}\beta_h(2^d-1,L),\qquad
          \Delta_{\rm bl}\ge\frac23\Delta_{\rm all}.              \tag{3}
$$
In the infimum one may use $h<L$. For the first inequality take all orientations of each chosen block and reject diagonal cells. By [cyclic subsquares §5](cyclic-subsquares.md) every nontrivial matched rectangle then gives four distinct blocks, with bounded multiplicity. For the upper bound on $\Delta_{\rm all}$ use §2 in the convention of a successful candidate, with an extra factor of six in the union bound. Linear injections respect the Steiner operation. At a constant coordinate the permuted image cell is again a uniform cell of its chosen type. The original comparison applies to the target test written in the successful convention. This argument does **not** assume an invariant pullback, which would be unjustified because the common background coordinates are fixed on each draw.

For the other direction of (3), take an arbitrary ordered subset of a product of order $n$ and adjoin a factor of order three. Retain the unordered triples with their three ordered vertices tagged by $0,1,2$ respectively. The number of retained blocks equals the original number of ordered cells, including any diagonal cells. The new density is asymptotically $2/3$ times the original. In this transversal system four different blocks on at most seven points give a matched rectangle in some convention. Indeed the smallest two part sizes must both be two, by the pair bound, and the four positions use at most three different entries. Project away the tag (keeping the three axes as separate parts). The four cells remain different and give one of the tested rectangles. Hence a vanishing count in every convention transfers.

The layer versions satisfy, for $1\le h<L$,
$$
         \iota_h(a,L+1)\ \ge\
           \frac{6((a+1)/4)^2}{a(a-1)}\frac{L+1-h}{L+1}
                    \,\beta_h(a,L).                              \tag{4}
$$
Adjoin one coordinate of the **same** order. Use two distinct nonzero cosets of a codimension-two subspace as row and column tags, and the third as symbol tags. Include every row and column tag on each chosen ordered cell from a maximizing set for $\beta_h$. Then take all six orientations. These copies are disjoint by the tag classes. The tag is off-diagonal and counting the resulting cells gives (4).

To check independence, suppose four marked cells form a matched rectangle in the enlarged table with no $T$ coordinate. The two row tags must belong to the same class. Otherwise both column tags have to be in the remaining class, and the entries at the two middle cells are in different classes. This contradicts their equality. Likewise both column tags are in one class. Thus one global convention restores the original axis order. Projecting away the tag gives a matched rectangle in that convention on the original words, with no $T$ coordinate. Since $h\ge1$, the projected rectangle cannot be trivial. This is forbidden by the definition of $\beta_h$.

To conclude, take $L=a$ and $h=1$. If $\Delta_{\rm bl}=0$, the invariant version of §3 gives $\iota_1(a,a)\to0$. For this direction, the $T$ bound treats matched rectangles. The unordered four-sets need not all be matched rectangles in a single Steiner vertex set, since sails can occur. To avoid this issue, take the invariant test as an ordered one on three disjoint parts. All conventions have the same $T$ bound, so (3) and §3 apply first to $\Delta_{\rm all}$. Conversely if $\iota_1(a,a)\to0$, (4) makes $\beta_1(a,a-1)\to0$, hence $\Delta_{\rm bl}=0$ by (3). Equivalently, $\inf_{d,L>1}\iota_1(2^d-1,L)=0$ suffices by the same argument (at $L=2$ no forbidden rectangle is possible).

## 5. Why the independent coordinates cannot simply be frozen

[COUNTEREXAMPLE to the one-diagonal restriction without $J$] Remove $J$ from the list of allowed coordinate types of the test with $h=1$. The resulting independence ratio is at least $3^{-5}$ for **all** $a,L$, even when every convention is forbidden. This concerns word tests with one diagonal and says nothing against the fixed-palette theorem of [parallel fillings §3](parallel-fillings.md), which uses a larger number of diagonal coordinates.

Order each three-point block of $P_d$ once and for all. Encode an off-diagonal cell by the permutation in $S_3$ describing the ordered triple formed by the row, column and entry relative to that order. For a word ignore the singleton and record the histogram of the six permutations modulo three. There are at most $3^5$ possible histograms since their sum is fixed. Under a simultaneous permutation of the three axes the six bins are just permuted.

Suppose four tested words have the same histogram and no $J$ occurs. All $O$ contributions cancel. At the $D$ coordinate let $d$ be the frame, in permutation notation, at slot 1. Its frame at slot 4 is $R d$ where $R$ sends a list $(b,a,c)$ to $(a,c,b)$. Its frame at slot 3 is $T d$ where $T$ swaps the last two entries. At the $C$ coordinate write $e$ for the frame at slot 4. Its frame at slot 1 is $R e$, and at slot 2 is $T e$. This uses the same actions on positions of the lists in every labelling. Thus equality of histograms at slots 1 and 4 means
$$
                          \{d,R e\}=\{R d,e\}
$$
as multisets. Congruence suffices since there are only two entries on either side. As $R$ has no fixed frame, $d=e$. Consequently $T d=T e$. Equality at slots 2 and 3 now requires the frames contributed by the $A$ coordinate to coincide. Those frames exchange the first two entries and cannot coincide. This proves the claimed obstruction. By (4) applied to this more restrictive family it even gives a positive uniform lower bound for invariant tests after one extra coordinate. A rectangle with no $J$ retains that property under reordering the axes of the cell triples, since every projected coordinate is inside a single three-point subsystem.

Two other elementary obstructions apply even with $J$ allowed. Requiring a fixed first singleton value in the coordinate order gives proportion $1/a$, since the two opposite singleton values in an $A$ slot must differ. Requiring the mask to meet a prescribed coordinate gives proportion $h/L$, since the three required masks are disjoint. Thus an asymptotically successful sequence of finite tests has to send $a$ and $L/h$ to infinity.

## 6. Monotonicity and the cost of the $J$ coordinates

For fixed $h$ the ratios $\alpha_h,\beta_h,\iota_h$ are nonincreasing in the dimension $d$ of the alphabet when the other parameters are fixed. To see it, embed a smaller alphabet in a larger one independently in each coordinate by uniform linear injections. These embeddings preserve the table rule and all six types. The expected density in the smaller test is exactly the original density, by the uniformity of the image conditional on the mask. The map commutes with the common permutation of the axes. For $\alpha_h,\beta_h$ one also has monotonicity in $L$. Choose a uniform sublist of coordinates of the desired smaller length, and fill the remaining coordinates with independent uniform off-diagonal constants. The average over the sublist and fillers gives the original density. The latter restriction need not preserve orientation invariance.

It is possible to reduce the **number** of independent coordinates needed in the one-diagonal test to a constant depending on the target density, if a finite test at that density is available. Indeed keeping the length of a given test on a random sublist, as above, leaves all other positions frozen. Thus $\alpha_1(a,L_0)<\eta$ implies the same bound on all longer words and larger dimensions even if only $L_0-3$ coordinates of type $J$ are allowed. Conversely every one-diagonal test of density $\eta$ failing the bound with all $J$ allowed also fails with such a restriction. The open point is obtaining small independence ratios in the first place.
## 7. Exact checks and a collision

[DATA] [Finite checker](check_one_diagonal.py) checks the six coordinate types and the coset-tag argument at orders $3,7,15,31$, all $6^3$ frame choices in §5, and 1,861 rational instances of the mass and three-round formulas. In increasing order on the binary block labels at order seven, a single additional $J$ does not give a histogram collision in the tested $A,D,C,J$ pattern. Two do. The following array gives a direct example, using the usual positive integer labels of nonzero binary vectors.
$$
\begin{array}{c|rrrr}
   & x&u&y&v\\\hline
 A & 7&6&7&6\\
 D & 3&7&7&4\\
 C & 6&1&7&6\\
 J & 2&1&4&7\\
 J & 6&5&4&7
\end{array}
$$
In each coordinate the middle entries agree. Each of the four words has one diagonal, and their off-diagonal frame histograms agree modulo three. Thus the obstruction in §5 cannot be used unchanged in the actual finite test. This is a counterexample for the indicated block ordering, with no universal assertion over choices of orders.
