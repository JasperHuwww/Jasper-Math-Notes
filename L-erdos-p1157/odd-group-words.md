# An odd identity for squares in any group

[PROOF, provisional hand proof] This argument uses a single prescribed matching convention. The algebraic identity needs no finiteness assumption and no representation theory. The density consequence in §5 uses the companion local complement estimate.

**Update.** [Group crossing §§2–7](ramsey/group-crossing.md) uses (3) and the spectrum in §4 to improve $e\ge1/31$ to $e\ge1/16$, and the dimension criterion to $D\ge5$. For a sufficient condition on a quotient accounting for degrees two through seven, see [quotient vectors](quotient-vectors.md).

## 1. Statement

Let $G$ be a finite group and $f:G\times G\to\{\pm1\}$. For independent uniform $x,y,g$ put
$$
          S(x,y;g)=f(x,y)f(xg,y)f(x,yg)f(xg,yg).
$$
Then
$$
                       \Pr[S=+1]\ge 1/31.                         \tag{1}
$$
This includes trivial steps. Nontrivial steps with even parity have unconditional probability at least $1/31-1/|G|$. The matched diagonal in the table $L(x,y)=xy^{-1}$ is $(x,y),(xg,yg)$. This is an ordinary group table after relabelling columns. Positive parity includes the two-against-two splits.

## 2. A path with both products trivial

For arbitrary $a,b,c\in G$ put $d=cba$ and take the list
$$
     (u_1,\ldots,u_7)=(a d,\ d^{-1}b,\ c d,\ d^{-1},\
                              c^{-1},\, b^{-1},\, a^{-1}).
$$
The first four terms have product $abc$ and reverse product $d^{-1} c d d^{-1} b a d=d$. Consequently
$$
                      u_1\cdots u_7=u_7\cdots u_1=1 .            \tag{2}
$$
For independent uniform $a,b,c$ each individual $u_j$ is uniform. In the first four terms there is always a variable appearing exactly once. No independence between different $u_j$ is required.

## 3. Crossing two steps

For $i,j\in G$ write
$$
          R(x,y;i,j)=f(x,y)f(xi,y)f(x,yj)f(xi,yj).
$$
For a further $t\in G$ direct cancellation gives
$$
 \begin{split}
 R(x,y;i,j)R(xt,yt^{-1};j,i)
     ={}&S(x,yt^{-1};t)\ S(x,yt^{-1};tj)\\
       &{}\cdot S(xi,yt^{-1}i;i^{-1}t)\
                  S(xi,yt^{-1}i;i^{-1}tj).                     \tag{3}
 \end{split}
$$
Indeed use the four indices $1,i,t,tj$ in the array with entries $f(xp,yt^{-1}q)$ at $(p,q)$. Multiply the squares joining either of the first two indices to either of the last two. The four diagonal entries cancel in pairs. The remaining two cross blocks give the left side, including when indices coincide.

Start at $x,y;i,j$, successively updating to $xt,yt^{-1};j,i$ for $t=u_1,\ldots,u_7$. By (2) this ends at $x,y;j,i$. Multiplying (3) along the path leaves just $R(x,y;i,j)R(x,y;j,i)$. The same product is obtained in one application at $t=1$. The first factor of the latter right side is identically one. Thus the product of **31** square signs, with multiplicity, is identically one.

Take $x,y,i,j,a,b,c$ independent uniform. On each long-path step the current pair of directions is either $i,j$ or $j,i$, independent of $t$. All four individual step labels on the right of (3) are uniform. The three final step labels at $t=1$ are $j,i^{-1},i^{-1}j$, each uniform too. For each of the 31 readings the start is independent uniform on $G^2$ even conditional on all five direction variables, by the original two translations. Every reading therefore has the law in (1). At least one of the odd number has positive sign, proving the bound.

## 4. A one-orientation obstruction to two colours

Let $p$ be the monochromatic probability, $e$ the positive parity probability and $\ell_X,\ell_Y,\ell_Z$ the mean squares of the three line means of $f$. Write
$$
    R_0 h(x,y)=\mathbb E_g h(xg,yg^{-1}),\qquad
    r=\langle f,R_0 f\rangle .
$$
Then by the pair expansion as in [Ramsey switch (1)](ramsey-switch.md),
$$
                 8p=2e+r+2\ell_X+2\ell_Y+\ell_Z .               \tag{4}
$$
Indeed the opposite diagonal consists of $(xg,y),(x,yg)$ and changing $g$ to its inverse identifies its mean product with $r$. Each pair of positions on one line is independent uniform on that line conditional on its line index. 

By finite-group Schur orthogonality the simultaneous average of $\pi(g)\otimes\rho(g^{-1})$ in the right regular representations vanishes for inequivalent irreducibles, and is the interchange divided by their common dimension for identical unitary models. This can also be checked entrywise, since the second matrix is the adjoint of $\rho(g)$. All one-dimensional contributions are nonnegative. Let $D$ be the least dimension greater than one occurring in $G$, taking $1/D=0$ if none. We obtain
$$
                     8p\ge 2/31-1/D .                            \tag{5}
$$
More precisely if $p=o(1)$ along a sequence, write $w_d$ for the squared norm of the component of $f$ on all negative interchange subspaces of dimension parameter $d$, using normalized counting measure. Then
$$
 \sum_{d\ge2} w_d/d\ge 2/31+2\ell_X+2\ell_Y+\ell_Z-o(1),
 \qquad
                  \sum_{2\le d\le15}w_d\ge1/217-o(1).            \tag{6}
$$
For the second inequality bound the sum on the first range by half its mass and on the remaining range by $1/16$ times the remaining mass. Thus (5) covers groups with arbitrarily many linear characters provided all nonlinear dimensions are at least 16. In particular it uses no lower bound on the index of the derived subgroup.

## 5. Half density

For groups with $D\ge16$, there is an absolute strict half gap with cubic supersaturation on marks at this **one** pivot. Indeed on a contrary sequence with vanishing matched count the [local flip argument §§1–5](local-flips.md) gives $p=o(1)$ for the membership colouring, contrary to (5). The other two pivots are not used in that argument. The same necessary condition (6) thus holds for a hypothetical one-pivot half counterexample on arbitrary groups.

An earlier invocation of [group gap §§2–3](group-gap.md) alone would need an extra incident cut hypothesis. The reweighted restricted averaging in local flips removes it.

## 6. Partial signings and checks

Suppose a sign is defined on a subset of the cells with missing fraction $h$. Let $e_0$ be the unconditional probability of a nontrivial square with all four positions present and positive sign product. Then
$$
                         61h+31(e_0+1/|G|)\ge1.                  \tag{7}
$$
In the word in §3 there are at most 61 distinct positions. To see the saving directly, the product uses 124 positions with multiplicity, all multiplicities even. The common initial and final corner $(x,y)$ occurs at least four times. Indeed it occurs in the two end applications of (3) and twice at $t=1$ after removing the trivial square. Each position is individually uniform. Charge a missing cell once per distinct formal position, and use (1)'s union argument on the square events in the absence of holes. Thus $\liminf h\ge1/61$ along growing orders if $e_0=o(1)$.

[Integer checks](code/check_codex_odd_group_words.py) give 61 formal positions after free reduction, with even multiplicities, and check uniform step marginals on 44,969 direction tuples, including two nonabelian groups. There were 217 uniformity checks and 1,540 pair expansions. These checks do not certify the limiting argument.
