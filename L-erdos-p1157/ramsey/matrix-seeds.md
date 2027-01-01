# A sharp bound from a single near-linear omission

[Local proof with finite checks, provisional. Independent review requested.] Work with the deterministic optimization of [four-palette (7)](four-palette.md). Write $A=S-33$, $a=\mathbb E A$. A plane means a binary three-space. Use $p=\mathbb E J$ and the line matrices $M_L$ as in [palette variance](palette-variance.md).

**Result.** In growing dimension, suppose for some colour $c$ the omission $f+B c$ differs from a linear map on a fraction at most $.133+o(1)$ of the points. Then
$$
                  a\ge159/512-o(1).                               \tag{1}
$$
This is attained by the field example. Equality in the limit implies the stability conclusion of [spanning columns](spanning-columns.md). In fact if none of the three nonzero columns has a seed with special extensions spanning the quotient, the bound is at least $62377/200000-o(1)$, strictly larger.

In the random three-tag system of four-palette the statement applies after the simultaneous repair. Its hypothesis is on the repaired omissions. It allows arbitrary second columns, offset errors, and joint fluctuations of the four physical colour densities.

## 1. Plane gains at one error

By a colour translation and a linear shear, take $c=0$ and let $E$ be the set where $f$ is nonzero. Its full-space density is $e$, with $f(0)=0$. Write $j(W)=|W\cap E|$ and $j_i(W)$ for the counts of each nonzero value. The charge
$$
            Q(W)=j(W)-2\binom{j(W)}2+\sum_i\binom{j_i(W)}2
$$
of [punctured pencils §3](punctured-pencils.md) has $A\ge Q$ and
$$
                  \mathbb E Q\ge 7e-35e^2-o(1).                    \tag{2}
$$
Indeed at two errors of the same value $k_0=3$, giving cost at least two, at two different values the charge vanishes, and at three or more errors it is nonpositive. For the mean use the seven points, the 21 uniform pairs and the sum of three squared masses being at least $e^2/3$.

Use the following lower bounds on the **residual** $A-Q$. When $j=0$ this is the clean cost $C(W)$, four times the number of constant nonzero column readings among the seven line matrices. Thus the costs for identical matrices, two matrices with transposition ratio, and two with three-cycle ratio are respectively $12,4,0$. With one error $x$ use $T_x(W)$ given by
$$
\begin{array}{c|c}
\text{pencil at }x & T_x\\ \hline
\text{all three matrices equal, } C=0 & 6\\
\text{all three matrices equal, } C>0 & 2\\
\text{otherwise} & 0 .
\end{array}
$$
The charge is one here. These gains follow from the plane table by putting the error on exactly the three lines through $x$. In the first case the score excess is seven, for instance. The [checker](check_matrix_seeds.py) verifies the comparisons for the identity and every other matrix, every choice of the common pencil point, all possible single error positions and the three values. This normalization uses a common output change. When $j\ge2$ simply retain zero residual.

For a five-space $U$ write $R(U)$ for the sum of these lower bounds on its 155 planes. All single-error gains use the same matrices as the clean cost.

## 2. A local comparison in dimension five

Call a four-space a matrix seed if its line matrices use exactly two values of three-cycle ratio and every plane uses both. Thus it is a seed in each of the three nonzero columns. The three column directions are the nonzero inputs $v$ of $B$. For a five-space put
* $j=|E\cap U|$,
* $k$ equal to the number of **clean** matrix seeds in $U$,
* $q$ equal to the fraction of the three columns special in $U$, meaning that the line sums in the column have no monochromatic plane.

For $0\le y\le1$ let $b=180/(16(1+y))$ and $\kappa=\min(72,180y/(1+y))$. We claim
$$
 R(U)\ge \kappa\,1_{j=0}+22\,1_{j=1}+16\,1_{j=2}
                       + b k\big(1-2j/5-(1+y)q\big).              \tag{3}
$$
The right hand side is nonpositive for $j\ge3$. The rest of the proof of (3) follows. The code checks the stated auxiliary numbers, with the classification and interpolation argued here.

### 2.1 At least three matrices

Any three distinct invertible binary two-by-two matrices have some nonzero column direction with three distinct images. This follows by checking the 20 triples or by considering their permutations of the three nonzero elements. Make this direction the first. Its point values have nonzero sums on all lines. By [ternary sail energy §§3,3.2,3.4](ternary-sail-energy.md), some four-space already uses three images and up to coordinate changes and a linear shear the first column there is the unique three-colour representative. The checker verifies the orbit against all normalized four-spaces. Normalize the extra basis point to zero.

Enumerate the 207 extensions of the first column and all second columns vanishing on the basis whose line sums are nonzero and different from the first column sums. The search assigns points in increasing binary order. At a new nonbasis point $i$ check its pairs $x,y$ with $x+y=i$, where $x<i$ has the leading bit of $i$ and $y$ does not. This checks every completed line. The basis values can be subtracted independently because shears preserve every line sum. The following minima take all error sets of each indicated size. For $j=1$ the gain calculation subtracts all incident clean costs and adds the actual $T_x$. For $j=2$ it removes all contributions on planes containing both points.

| $3q$ | Matrices on normalized points, with multiplicity | Minimum $R$, no error | One error | Two errors |
|---|---:|---:|---:|---:|
| 0 | 2,368 | 72 | 56 | 16 |
| 1 | 24 | 140 | 70 | 80 |
| 3 | 8 | 0 | 24 | 24 |

If $q=0$ there is no matrix seed, since a column with all three line colours would have a seed and would have to be special by ternary sail energy §4. If $q=1$, all planes have cost zero and all matrices have the same parity, since incident lines can be linked by planes. In this case every column uses the three matrices bijectively and all 16 scalar seeds in that column are matrix seeds. At $j=0$ the term $-16by$ cancels at least $\kappa$, and for $j>0$ the seed term is nonpositive.

If $q=1/3$ then $k\le16$ by counting seeds in the special column. At $j=0$ the right side is at most
$$
         \frac{180}{1+y}\left(y+\frac{2-y}{3}\right)=120 .
$$
At $j=1$ it is at most $22+180(3/5-1/3)=70$. At $j=2$ the seed term is negative or zero. This proves (3) for at least three matrices.

### 2.2 At most two matrices

Here $q=0$ by the scalar two-colour five-space bound. If a matrix is constant or the ratio is a transposition there is no matrix seed and each clean plane costs at least four. Even with two errors at least $155-2\cdot35$ planes are clean. Otherwise the two values have three-cycle ratio. If there is no clean seed, use the following bounds.

* At $j=0$ the two-colour scalar bound gives at least eleven monochromatic planes, each costing twelve.
* At $j=1$ each hyperplane avoiding the error contains a monochromatic plane, so at least one clean plane costs twelve. The pencil of line matrices at the error is a two-colouring of 15 quotient points. At least seven lines are monochromatic, since there are at least $\binom72+\binom82=49$ agreeing pairs on the 35 quotient lines, each line contributing one or three. This gives another fourteen units.
* At $j=2$ fix either error and remove the quotient point of the other. The 28 quotient lines left have at least $2\binom72-7=35$ agreeing pairs, as the seven removed lines each lose just one pair of retained points. Hence at least four lines are monochromatic. Each error supplies at least eight units on planes avoiding the other.

Now take a clean seed. The two line matrices can be encoded by a bit, since composing with a linear functional separating them gives the line sums of a scalar function. On the seed this function has the form $Q_0(t)=t_1t_2+t_3t_4$ after linear shear and possibly interchanging the two bit names, by the seed classification. For the bit interchange one can add the constant one to the point function on nonzero points. This changes every line bit. Normalize the outside bit at the zero index to zero by a common flip. For $j=1$ place the error at the zero index of the outside coset by choosing the outside generator. For $j=2$ also take the difference of the errors as the first seed basis vector using a symplectic basis change. The change to $Q_0$ is linear and can again be removed on the seed. The remaining outside bit list is arbitrary.

For $j=0$, with $m$ the count of monochromatic planes, [clean hyperplane (2)](clean-hyperplane.md) gives $k\le16$ and $12m\ge72+(108/16)k$. This linear bound implies $12m\ge\kappa+bk$ by comparing at $k=0,16$.

For $j=1,2$ the 32,768 lists give respectively $R\ge130,112$. In more detail, the outside affine two-flats giving monochromatic planes are the same as in clean hyperplane §2. Keep cost twelve on each avoiding the errors. For each error take the mono lines of its two-coloured pencil avoiding any other error, giving six units each except on a monochromatic plane, where two units apply. With one error the quotient colouring has bits $a_0+a_t+Q_0(t)$ on the nonzero indices, with $a$ the outside list. With two errors use $a_i+a_t+Q_0(i+t)$ and triples of distinct outside indices $t$ avoiding both errors and summing to $i$, for $i$ the index of the chosen error. The checker performs these two calculations. Since $k\le16$, the right side of (3) is at most $22+180(3/5)=130$ or $16+180/5=52$. This finishes the local proof.

## 3. Averaging at the original seed

If any column admits a spanning seed, apply [spanning columns](spanning-columns.md). Otherwise let $e\le.067$ and put $y=1-64e/5$, so $0\le y\le1$. In a uniform incidence of a clean matrix seed and a five-space containing it, fix the seed first. Each of the three columns has special extension fraction at most $1/2$ because the special directions lie in a proper subspace of the quotient. Hence $\mathbb E q\le1/2$. The new coset has 16 points, so $\mathbb E j\le16e+o(1)$ uniformly, with no change of law. Consequently
$$
       \mathbb E[1-2j/5-(1+y)q]\ge 1-32e/5-(1+y)/2-o(1)=-o(1).
$$
Multiplying by the mean number of clean seeds per five-space when undoing the conditioning shows that the last term of (3) has nonnegative mean up to $o(1)$. This also holds if no clean seed exists. For $P_i=\Pr[j(U)=i]$ with a uniform five-space, (2)–(3) give
$$
       a\ge 7e-35e^2+\frac{\kappa P_0+22P_1+16P_2}{155}-o(1).      \tag{4}
$$
In particular the single and double errors are credited in the same comparison that pays for clean special spaces. No independence of the error positions is assumed.

## 4. Scalar check

Use limits of the densities, or pass to convergent subsequences. For $e\le .027$, $\kappa\ge70$. The probability $P_0$ is at least $F_5(e)=\prod_{i=0}^4(1-2^i e)$ by the successive coset bound. Each factor is nonnegative and decreasing here, so the second derivative of the product is nonnegative. Replace it in (4) by its tangent at $.027$ and minimize the resulting concave polynomial at the endpoints.

For $.027\le e\le .06$ we have $\kappa\ge33$, so the numerator in (4) is at least $11(3-31e)$ by the linear minorant $11(3-j)$ and $\mathbb E j=31e+o(1)$. For $.06\le e\le .067$ use $\kappa\ge18$ and the minorant $6(3-j)$. For $.067\le e\le .133$ use just (2). All three comparisons are again concave with minima at endpoints. The [rational check](check_matrix_seeds.py) gives minimum $62377/200000$, exceeding $159/512$ by $2141/1600000$. This proves (1), including the claimed strict alternative in the absence of spanning seeds. Where the error density approaches a cutoff, taking limits in the estimates on either side suffices.

The mathematical inputs on the host side are unchanged. In the finite optimization any hypothetical family strictly improving the field score must avoid **all** the near-linear omissions of (1). The old estimates that required a distinguished hyperplane of the error set can be set aside in this range. The dimension-five checks certify the local cost estimates, with the normalization, incidence law and transfer still hand arguments.

