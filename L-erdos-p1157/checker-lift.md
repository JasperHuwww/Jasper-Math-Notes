# A parity criterion for half tables with four-point classes

[PROOF, provisional hand proof for independent audit] We give an equivalence at the subquadratic scale for a particular model of the three shadows. This addresses a potential limiting case of [ambiguity cost §10](ambiguity-cost.md). A four-point class has two independent binary coordinates, one for each incident shadow.

## 1. Statement

The following two existence statements are equivalent along sequences of growing orders.

1. There are partial Latin tables $E$ of order $n$ at density $1/2+o(1)$ with $N=o(n^2)$ and the following property. Outside $o(n)$ vertices per part the parts are partitioned into four-point classes. Write a row as $(a,i,j)$, a column as $(b,k,l)$ and a symbol as $(c,p,q)$ with the small letters after the class indices in $\mathbb F_2$. For bits $f_{ab},g_{ac},h_{bc}$ the shadows coincide outside $o(n^2)$ pair errors with
$$
          i+k=f_{ab},\qquad j+p=g_{ac},\qquad l+q=h_{bc}.         \tag{1}
$$
2. There are partial Latin tables $T$ of order $m$ with $(1-o(1))m^2$ cells and a bit at each occupied position of **each** of the three projections. Every matched rectangle in every orientation with all four positions occupied, using distinct rows and columns, has **odd** bit sum on its four positions in that projection. The three arrays need not be the same colouring of the cells.

Here e.g. a matched rectangle in the $YZ$ projection has rows $b,b'$, columns $c,c'$ and two opposite entries of the same $X$ label $a$. We use the sum of the four $h$ bits. If the other two labels agree too, this test still applies. In 2 one may equivalently permit $o(m^2)$ failures counted as ordered matched pairs. Delete one cell per failure. In 1 one can likewise delete cells to achieve $N=0$.

The proof yields more. In 1 one can delete just $o(n^2)$ cells to leave a table exactly given by the lift in §2. If the three numbers of four-point classes differ, pad to the largest with isolated classes. In particular any such sequence gives a two-colouring with no monochromatic matched rectangles in any **one** chosen convention on a near-full partial table. No existence of either sequence is proved here.

## 2. A finite lift and exact crossing count

For any partial Latin table $T$ with assigned bits, lift each of its cells $(a,b,c)$ to the eight triples satisfying (1) on its three four-point classes. The bits $i,j,l$ are free, and any pair of lifted vertices in an actual cell determines the third. Thus this is a partial Latin table of order $4m$, with density half that of $T$.

Let $D_X$ count ordered pairs of distinct base cells at a common $a$ whose two crossed $YZ$ positions are occupied and have **even** four-bit sum with the original positions. Use the other two orientations for $D_Y,D_Z$. If $N',P'$ count witnesses and intercalates in the lift, then
$$
                   2(N'+5P')=8(D_X+D_Y+D_Z).                     \tag{2}
$$
In fact the two lifted cells over a single base cell at a fixed lifted row have opposite $l$ and opposite $q$. Both crosses fail the last equation of (1). For two different base cells at the same $a$, fix one of the four lifted rows. Of the four possible choices of $l,l'$ exactly two give both crosses if both base crosses occur and
$$
         l+l'=h_{bc}+h_{b'c}=h_{b'c'}+h_{bc'} .
$$
Otherwise no choice succeeds. Each such pair uses distinct lifted cells and this reasoning counts all the ordered both-positive angles, by permutation of the roles. Use the four-set classification of [class records §2](class-records.md) to obtain (2). In particular all three negative parity conditions suffice to give $N'=0$.

When the sum on a fully present base rectangle is odd, each of the four choices at any fixed lifted row gives exactly one positive cross. No assumptions on the other two sign arrays are used for that orientation.

## 3. Returning from approximate checkerboards to actual fibres

In 1 first remove all witnesses at cost $o(n^2)$, and drop the exceptional vertices. Deleting a cell can cost only one position per shadow. We retain the notation $F,G,H$ for the actual shadows on $XY,XZ,YZ$. We may ignore cells meeting the $o(n^2)$ positions of disagreement with the model, and all but $o(n)$ vertices in each part have both incident shadow errors uniformly $o(n)$. We use the three flips of [half cap §7](half-cap.md). In particular at almost every actual cell each of the three tests of [half records (2)](half-records.md) fails on only $o(n)$ arguments.

We first record a separation property on symbols. Take two typical symbols with $H$ neighbourhoods at distance $o(n)$. Then their $G$ neighbourhoods have intersection $o(n)$ if they are distinct. Indeed every common input row supplies two images, which belong to the common column set except for $o(n)$ such rows by injectivity. This would give both crosses at the row, impossible in the cleaned table. Thus no three distinct typical symbols can have pairwise $H$ differences $o(n)$ since their three row degrees are near $n/2$. Here and below entire classes meeting atypical vertices can be excluded at a vanishing cost.

Consider an actual cell $(x,y,z)$ and let $\widetilde y$ be obtained by flipping just $l$ in $y=(b,k,l)$. For all but $o(n^2)$ initial cells there is an actual cell $(x,\widetilde y,\widetilde z)$. Indeed (1) has the same $F$ value. We can require both cells typical for every estimate used below, since the partial transformation is injective on the initial cells. By the flips at $x$, for almost every such pair,
$$
                H(t,z)=1-H(t,\widetilde z)
                \quad\text{for all but }o(n)\text{ columns }t
                      \text{ with }F(x,t)=1.                      \tag{3}
$$
In detail, for the actual cell $(x,t,w)$ the two predictions on the left and right before complementing come from $H(y,w),H(\widetilde y,w)$. These are opposite except for $o(n)$ inputs by the checkerboard model and injectivity in $w$.

Replacing the three tested rows or columns of the shadows by their model values costs $o(n)$. In the model the domain $F(x,t)=1$ uses exactly one value of the first column bit in every column class and both values of the second bit. The two $H$ columns in (3) depend only on the second bit and the class. Thus the number of failures on the domain is exactly **half** the number of failures over all column vertices. It follows that $H_{\widetilde z}$ is close to the global complement of $H_z$.

Both symbols in the original class $c$ with second bit $1-q$ already realize that complement up to $o(n)$ errors, by (1). By separation $\widetilde z$ must be one of them. The requirement $G(x,\widetilde z)=1$ at the actual cell then dictates that the first symbol bit is still $p$. This proves that changing $l$ together with $q$ preserves the actual table outside $o(n^2)$ errors.

Apply the same argument to the other two orientations to flip $i,k$ together or $j,p$ together. These three ambient permutations generate a group of order eight. By a union bound over words of length at most three, almost every actual cell is in a full orbit of actual cells. Each such orbit is precisely the eight triples in (1) over one base triple, since the cell may be required to agree with the shadows in (1). Two such orbits cannot share the same two class indices because they would both use the same eight pairs at that position. Hence the retained orbits descend to a partial Latin table $T$ of order $m=(1/4+o(1))n$ with density tending to one. The retained system is a subtable of the cleaned table. Equation (2) forces all the required parities. This proves §1.

## 4. An implication for small quadratic budgets

Suppose the bound [ambiguity cost (1)](ambiguity-cost.md) is saturated in the sense of §7 there at a sequence of positive budgets tending to zero. Then the equivalent statements above hold. Indeed take successively one sufficiently large instance per budget with the estimates of ambiguity cost §§7–10, using the relative accuracy needed at that fixed budget. The paired regions have vanishing relative size, and in the remaining four-point classes the proportion of noncheckerboard blocks tends to zero by §10 there. The witness count is subquadratic along this diagonal. This gives 1.

Consequently any obstruction to near-full negative parity as in 2 would yield strict improvement over the stated small-budget bound at every sufficiently small fixed positive budget. This conditional implication does not assert such an obstruction.
