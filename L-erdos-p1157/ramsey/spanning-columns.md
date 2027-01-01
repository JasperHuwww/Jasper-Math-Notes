# A seed with spanning special extensions suffices

[Local proof modulo finite certificates, provisional. Independent review requested.] Work in the deterministic optimization of [four-palette (7)](four-palette.md). Write $A=S-33$. For each of the three nonzero colour directions $v$, the function $g_v(x)=B(x)v$ has nonzero sums on all lines. In a fixed direction, a seed is a four-space with at most two line-sum values and no monochromatic Fano plane in these values. A special five-space has no monochromatic Fano plane. Use the definitions in [ternary sail energy §§2–5](ternary-sail-energy.md).

**Claim.** Suppose some direction admits a seed $E$ such that the nonzero elements of $V/E$ giving special extensions of $E$ span $V/E$. No lower bound on the fraction giving such extensions is assumed. The offsets are arbitrary. Then, with the probabilities of [field offsets (3)](field-offsets.md),
$$
              \mathbb E A\ \ge\ 12(p_0+p_1).                      \tag{1}
$$
In dimensions at least five equality forces the field example up to the changes in [one column §1](one-column.md) and a translation of the colours. There is linear stability for the normalized functions. This extends the exact-column result. The spanning hypothesis permits the chosen column to have energy strictly above the minimum.

## 1. Normalization

Take $q=|V/E|$. At $q=1$ the inequality follows from the plane table. For larger $q$ take a basis of special directions and use ternary sail energy §5. In coordinates $E\oplus K$ the first column can be made
$$
             g(t,k)=1+u Q(t)\quad(t\ne0),\qquad
             g(0,h)\in\{1,2,3\}\quad(h\in K^*).
$$
Use the field and code notation of field offsets and one column, with $2=u$ and $3=1+u$. The chosen basis of $K$ has $g(0,h)=2$. The alignment proof only needs that basis once the seed has been selected.

Every lift of a fixed projected line has the same matrix sum. Indeed change each of two lifted generators by the chosen basis vectors one at a time. At each step the old and new lifts span a three-space with a kernel point $h$ of first-column value 2. The four lines of projection dimension two have a common first-column value different from 2. At most two matrices occur on the plane, so all four coincide. Now use the section and connectivity proof of one column §2 to give matrices $M_1,M_3$ for the two projected line types. For **arbitrary** $h\in K^*$ take a plane of projection dimension two with kernel point $h$. Its four fully projecting lines have identical matrices. Affineness on the plane normals makes the other three matrices identical as well. This follows by constancy on the affine half of the normals which is disjoint from zero. Varying the projected line shows that the common matrix $D_h$ depends only on $h$, comparing two independent projections first. The same Pasch sum as in one column §2 determines lines in $K$.

Consequently up to a linear shear we have
$$
      B(t,k)=M_1+(M_1+M_3)Q(t)\quad(t\ne0),\qquad B(0,h)=D_h,
      \quad M_1=9,\quad M_3\in\{7,11\}.                            \tag{2}
$$
Allow **all six** invertible choices of $D_h$, subject to line invertibility inside the kernel. Rank denotes dimension of the projection to $E$.

For $M_3=11$, planes of rank three are excluded from the exceptional indicator $X$ of one column (2). Given $h$ in rank two, at most one projected type can make a three-cycle ratio with $D_h$ by parity. Keeping every lower rank gives $\mathbb E X\le (4/7)p_2+p_1+p_0\le946/4096$. With $b=8q-1$, one column (3) gives
$$
        \mathbb E A\ge .9-1.8(946/4096)-6.3/(b-1).
$$
At $q=2,4$ the respective lower bounds are $351/10240,14043/51200$, strictly above $0,12/93$. For $q\ge8$ this gives at least $121473/317440>12\cdot106/4096$. It remains to take $M_3=7$.

## 2. Costs in the two low ranks

Write $d=12-A$ on ranks zero and one with means $d_0,d_1$, using zero for absent ranks. Write $a_2,a_3$ for the conditional means of $A$ in the two higher ranks. The following comparisons use the [integer checker](check_spanning.cpp).

**Rank zero.** Fix a three-space $W$ in $K$ and an outside point $x$ projecting nontrivially. For $i\in W^*$ write $R_i$ for the affine permutation on the line through $i,x$. Its matrix part is $D_i$. For a line $L$ of $W$ write $P_L$ for its affine permutation. The difference
$$
                        \Delta_L=P_L+\sum_{i\in L}R_i
$$
is a constant output translation, because the matrix parts agree. In the plane spanned by $x,L$ the seven readings are $P_L$, the three $R_i$ and their three translates $R_i+\Delta_L$. This follows either from line sums or by comparing pencils. If $\Delta_L\ne0$, its rank-one loss is at least nine by the separate three-permutation check. Since the defects are line sums of a function on $W^*$ they are affine on the normals. Any nonzero defect gives at least three, so the sum of the seven losses is at least 27.

If there is no defect, normalize $R_1$ to identity by precomposing all permutations with one affine permutation of the colours. Enumerate the remaining six permutations subject to invertibility of each line sum. The 3,014,656 assignments give the following exact minima.

| $d(W)$ | 0 | 1 | 5 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum sum over seven extensions | 0 | 3 | 11 | 22 | 23 | 30 | 33 | 34 |

In both cases the sum is at least $(11/5)d(W)$. Uniform $W,x,L$ give a uniform rank-one plane, since the kernel line is uniform and the outside point is uniform. Thus
$$
                           d_0\le (35/11)d_1.                      \tag{3}
$$

**Rank one.** On rank-two planes with kernel point $h$, start with the price $w$ of one column §4. Use these changes when $D_h=9$ or 7.

* Give price 11 when $A=12$.
* Give price 9 when $A=0$ and $J=1$.
* Give price $19/6$ in all other cases with $A=0$.

The original table uses price 7 whenever $A\ge3$ before changes. In a rank-two four-space with three rank-one and twelve rank-two planes the checker proves
$$
             \sum_{\mathrm{rank}\ 1}d\ \le\
                 \sum_{\mathrm{rank}\ 2} w,\qquad d_1\le4\bar w.    \tag{4}
$$
Here $\bar w$ is the rank-two mean and the second inequality follows by uniform incidences. Normalize the projected line matrix to 9 by the transformation in one column §4 which interchanges 9 and 7, fixes 14 and permutes the odd matrices. This preserves the new price rule. Take all outside matrices equal to 9 after subtracting a linear map. The ordered kernel triples with invertible sum number 96, all with at least two equal entries. After permuting the kernel directions they are $(a,a,b)$, giving 36 cases. The checker uses $4^{11}$ offsets per case modulo linear additions. For the normal numbered $k+1$ the high two bits record its kernel functional. When these bits are 3 the kernel point is the third point, receiving $b$. The other nonzero functionals give $a$.

## 3. Coupling the fifteen local minimizations

We need
$$
                         14 a_2+24 a_3\ge(21/5)\bar w.             \tag{5}
$$
With $h\in K^*$ fixed and $\sigma$ one linear section of the whole projection, use the common derivative and section values
$$
 F(t)=f(\sigma(t))+f(\sigma(t)+h)+f(h),\qquad U(t)=f(\sigma(t)),
                 \qquad t\in E^* .
$$
For each hyperplane $T$ of $E$ consider $\sigma(T)+\langle h\rangle$. Its residual is
$$
        R_T=60\sum_{\mathrm{rank}\ 2} A
                +90\sum_{\mathrm{rank}\ 3}A
                -18\sum_{\mathrm{rank}\ 2}w,                       \tag{6}
$$
an integer. There are seven rank-two planes and eight rank-three planes. By the uniform sampling in field offsets §4, nonnegativity of $\sum_T R_T$ proves (5) after averaging over $h,\sigma$. The test for $D_h=14$ is unchanged. For any odd $D_h$ use the old test for 6, since conjugation by a field multiplication permutes the odd matrices transitively while fixing the even ones. The old tests are those of [check_one_column.cpp](check_one_column.cpp).

For $D_h=9,7$ first tabulate $\psi(F|_T)=\min R_T$ with the seven derivative values fixed. We use coordinates of a symplectic pair followed by the radical point as in field offsets §4. In addition keep the table with $U|_T$ specified modulo a linear map. There are $4^7\cdot4^4=4^{11}$ cells and each is filled exactly once, checked during enumeration. Indeed $f(h)$ can be set to zero linearly, and $F,U$ then determine both sections pointwise. The affine line sums of $U|_T$ encode its class modulo linear functions by the value at zero and the three basis normals. This is the chart on the plane with normal 8 in the four-dimensional enumeration, whose first three coordinates are the chosen basis on $T$.

A negative sum of local minima needs a negative first restriction after a symplectic change of basis. As in field offsets §4 enumerate all $4^8$ extensions of each negative first list. The local minima **can** sum to a negative number. Retain every extended list with sum at most zero in this enumeration. The following counts are direct integer tests.

| $D_h$ | Negative first lists | Extensions tested | Minimum sum of minima | Retained | Orbits represented | Minimum actual sum on these orbits |
|---|---:|---:|---:|---:|---:|---:|
| 9 | 1,488 | 97,517,568 | $-684$ | 6,336 | 3 | 5,598 |
| 7 | 900 | 58,982,400 | $-504$ | 3,168 | 3 | 4,068 |

For the last two columns, change the argument by any of the 720 symplectic maps, multiply the output by a nonzero field scalar and add a common constant to $F$. All these preserve the possible **joint** residual sums. A symplectic map changes $Q$ by a linear function and thus leaves the matrix line readings unchanged after transport. Scalar multiplication is implemented by the same output change and inverse colour change, since these matrices are field multiplications. Translation of $F$ is implemented by translating colours, which adds $D_h c_0$ to each derivative and the corresponding section change to $U$. In particular it is legitimate to translate the first value to zero in taking the least representative. There is no independent normalization on individual hyperplanes in this last step.

For each representative take all $4^{11}$ choices for $U$ on $E^*$ modulo a single linear function. On every hyperplane use the chart of its actual restriction together with the previously fixed derivative restriction. Add the fifteen entries in the coupled table. This gives the last column. Hence every negative possibility is excluded and (5) follows. The use of $U$ in addition to $F$ is essential for this certificate.

## 4. Conclusion

Let $H=p_2a_2+p_3a_3$ as in field offsets. The rank probabilities there give $p_0\le p_1/105$, $14p_1\le p_2$, $24p_1\le p_3$. Thus (3)–(5) imply
$$
        p_0d_0+p_1d_1\le
        \left(1+\frac{35}{11\cdot105}\right)4p_1\bar w
                     \le\frac{680}{693}H.
$$
This proves (1) with excess at least $(13/693)H$. At $q=2$ both low ranks are absent and no rank-one average is needed.

For $q\ge2$ the two high-rank probabilities are bounded below. If $D_h\in\{9,7\}$ the price at every rank-two plane over it is at least $19/6$. The fraction of such $h$ is therefore $O(H)$ by (5). For any odd $D_h$, the total $A$ over a rank-three four-space through it is at least two by one column §4 and the conjugation argument. The mean is $7a_2+8a_3$, so the fraction of these $h$ is $O(H)$ too. Replace all these kernel values by 14. This results in the field example's matrices, affecting only $O(H)$ of the planes. The offset conclusion and exact equality now follow from field offsets §5. In particular three nonzero colour directions simultaneously have the extremal column structure at equality. All assertions here use local hand arguments and integer checks, without a Lean verification of the full statement.

## 5. A separate finite consequence for one function

For a single sum-free graph function $g:V^*\to G$ in dimension at least five, its fraction $M$ of monochromatic Fano planes in the line sums satisfies $M\ge p_0+p_1$ exactly. To see this, take the matrix of multiplication by $g$ and zero offset, giving $\mathbb E A=12M$. If there is a spanning seed, (1) suffices. Otherwise every seed has at most half its extensions special, so ternary sail energy (8) gives $M\ge88/(19\cdot155)>106/4096\ge p_0+p_1$.

There is also a short proof of the spanning case here independent of the new certificate. In the aligned coordinates of §1 let $\eta$ be the fraction of $h\in K^*$ with $g(0,h)\ne2$. Rank two gives monochromatic planes with conditional probability at least $(3/7)\eta$, by the two polar frequencies and independence of the kernel point. The loss from the field rule in ranks one and zero is at most $3\eta$ and $7\eta$ conditionally by a union bound over the nonzero kernel points. Thus $M\ge p_0+p_1+((3/7)p_2-3p_1-7p_0)\eta$, which suffices by the rank probabilities. Equality holds for the field rule. This finite statement uses sampling of independent vectors in the linear algebra sense, as opposed to the full energy in ternary sail energy.

