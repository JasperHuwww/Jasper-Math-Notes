# A variance bound for the four-colour optimization

[Local proof modulo the indicated finite checks and the previous comparison. Provisional, independent review requested.] Work with the finite aligned problem of [four-palette (7)](four-palette.md). There is no prescribed column. For a three-dimensional binary subspace $W$ write $A=S-33$, $J=1$ if one colour has zero line sum on every line of $W$, and $J=0$ otherwise. Thus $J$ denotes constancy of the function $\chi(L)$ which records the unique colour with zero sum at $L$. Let $p=\mathbb E J$, $a=\mathbb E A$ with uniform three-spaces. We obtain
$$
     a\ge p(1-p)-o(1),\qquad \liminf a\ge 7/64.                     \tag{1}
$$
In particular the interval for the limiting score in normalized sail units improves to
$$
               \frac{2119}{839808}\ \le\
                 \frac{s_\infty}{6\cdot3^7}\
                         \le\frac{1895}{746496}.                   \tag{2}
$$

## 1. Four-dimensional comparison

For each four-space $U$ let $m$ count its indicator-one planes. We claim
$$
                         8\sum_{W\subset U} A(W)\ge m(15-m).       \tag{3}
$$
Here and below the planes in a sum have dimension three. The case $m=0$ follows from the individual score bound. Otherwise choose a plane with $J=1$. Every other such plane has the same distinguished colour because it meets this one in a line. Translate that colour to zero in the colour set. The offset is additive on the chosen plane, so subtract a linear map to set it identically zero there, and at one generator outside.

For the restriction of the point matrices to the chosen plane, the line matrices are affine functions of line normals, with image of size at most two by four-palette §5. In the nonconstant case the three lines through a fixed point get one value and the other four get another. Number that point 1. By changing output and colour coordinates linearly, set the value on the four lines to identity and the other to a fixed representative of a transposition or three-cycle. Now the point matrices may be made identity except at point 1, which gets this same representative. The constant case also works with all points identity. Indeed these matrices give all required line sums, so any difference is linear. Subtract a linear matrix-valued function to realize them and also normalize the matrix at the next basis vector to zero.

Write $H_j$ for these inside point matrices, and $Y_j$ for the eight outside ones indexed by the coset of the chosen generator, with $Y_0=0$. The exact remaining tests are
$$
                   Y_i+Y_j+H_{i+j}\in GL(2,2)\quad(i\ne j).
$$
They give 636, 188, 188 possibilities for the three inside types respectively. For each there are $4^7$ normalized outside offsets. The [integer checker](palette_incidence.cpp) takes all of these. In the first step it precomputes the score of a single colour as a function of its eight outside values with the first fixed to zero. A plane other than the original one corresponds to an affine two-flat of those eight indices. Its seven line sums are one on the direction line and six from the pairs of that flat. The final loop takes the four lookups at one common offset and the corresponding matrix shifts. The $m$ count is recovered from the distinguished colour alone.

| $m$ | 1 | 2 | 3 | 4 | 8 | 15 |
|---|---:|---:|---:|---:|---:|---:|
| Minimum $\sum A$ | 2 | 6 | 24 | 8 | 7 | 0 |

This proves (3) subject to the integer enumeration, including equality at the intermediate value eight. It uses simultaneous colour compatibility, whereas the two individual list tests of four-palette §7 were sufficient there.

## 2. Intersecting planes

Choose two distinct planes $W,W'$ in a uniform four-space. Their joint distribution is uniform over ordered pairs meeting in a line. Thus (3) gives
$$
  a\ge \frac{14}{8}\Pr[J(W)=1,J(W')=0].                           \tag{4}
$$
To estimate this probability use the full independent law of four uniform vectors $x,y,z,z'$ in the ambient binary space $V$. Put $F(x,y,z)=J(\langle x,y,z\rangle)$ at full rank and zero otherwise. The function is invariant under invertible binary changes of the three arguments. Write $\mu=\mathbb E F$.

In the normalized Fourier expansion on $V^3$, the variance of $\mathbb E_z F$ is the squared mass on nonzero frequencies with third component zero. Within each orbit of a nonzero frequency triple of rank $r\ge1$ this proportion is
$$
                       \frac{2^{3-r}-1}{7}\le\frac37 .
$$
Indeed the third component of a uniform basis change of a frequency triple is the combination given by a uniform nonzero binary row. The rank gives the kernel size, and invariance makes the squared coefficients equal throughout the orbit, also for the inverse-transpose action. Hence
$$
 \operatorname{Var}_{x,y}\mathbb E_z F(x,y,z)
                              \le (3/7)\mu(1-\mu).
$$
This proves
$$
 \mathbb E\big[F(x,y,z)(1-F(x,y,z'))\big]\ge(4/7)\mu(1-\mu).
$$
Conditioning on independence of all four vectors costs $O(1/|V|)$ since the variables are bounded. The resulting subspaces have the law in (4), and $\mu=p+O(1/|V|)$. This proves the first assertion of (1). The small rank loss is kept here since the shared line of two actual distinct planes has full rank.

## 3. Combining the constraints

By four-palette §7, $a\ge p/8$. By [one column §3](one-column.md), $a\ge .9-1.8p-o(1)$ since its exceptional indicator $X$ is at most $J$. Taking a convergent subsequence for $p$, if its limit is at most $1/8$ the last lower bound suffices. If the limit is at least $7/8$, the first bound suffices. On the interval $[1/8,7/8]$ the variance comparison gives $p(1-p)\ge7/64$. This proves (1)–(2) using four-palette §§6,8–9.

There is just one possible limiting value at equality in this comparison, namely $p=7/8$. Then equality would be needed simultaneously in the six-space comparison $p\le8a$, in (3) in mean, and in the rank-one Fourier variance comparison. This is a restriction on a hypothetical low-score family, not a proof of attainability.

