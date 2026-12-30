# Lifting supersaturation with internal rectangles assigned by letter

**Scope update.** For the count with a single mark in a same-letter lift, [extension counting §6](extension-counting.md) already suffices and needs weaker hypotheses. The relative test for different inputs is separate. See [varying column model](varying-column-model.md) and [independent internal tables](independent-internal-tables.md) for blocks that differ within a base letter.

[PROOF, provisional] This proof subsumes [all scalar assignments](all-scalar-assignments.md) and removes (1) of [abelian coordinates](abelian-coordinates.md). It uses neither the additive graph inverse theorem nor phase selection.

## 1. Statement

Use the table of [relative row counting (1)](relative-row-counting.md), of order $mr$, with one internal Latin table $L_s$ at each base letter. Assume the base of growing order $m$ is either of the two kinds in [all scalar assignments §1](all-scalar-assignments.md). The internal tables satisfy the uniform dense box lower bound of relative row counting §1, with no condition on $r$ relative to $m$.

For an internal Latin square $L$ write $U_L$ for its rectangle operator. It averages over the internal symbol $t$ the pullback of both cells by the same crossing $(x,y)\mapsto(K_t^{-1}y,K_t x)$, with $K_t$ the symbol matching. Suppose the $U_{L_s}$ have a common representation
$$
     U_{L_s}=\sum_{j=1}^b C_j
                    \left(\sum_\theta d_{sj\theta} P_{j\theta}\right)D_j ,
                                                                    \tag{1}
$$
where $b$ is bounded, $|d_{sj\theta}|\le1$, the outer maps are fixed contractions independent of $s$ and for each $j$ the $P_{j\theta}$ are mutually orthogonal projections. The summands may use different auxiliary Hilbert spaces. Then every positive-density subset contains $\Omega((mr)^3)$ ordered boxes on exactly seven vertices.

One may allow a remainder of mean operator norm $o(1)$ in (1). For the good-set and return hypothesis it is important to use the **same partition** for all summands, as the positivity used below need not hold separately for them.

## 2. A relative diagonal estimate

Take real unit-bounded full arrays $f,k$ with $\Delta(f)\to0$ in [relative row counting (2)](relative-row-counting.md). Write $X=\Box f$, $Y=\Box k$ on base and internal rectangles, taking the product over all four corners. For any assigned table and any base letter define
$$
                    B(s,t)=\langle X,(T_s\otimes U_{L_t})Y\rangle.
$$
This is nonnegative. It is the average, over a uniform internal letter of $L_t$, of the box fourth power of the product of $f$ with the pullback of $k$ under the associated crossing and the base crossing at $s$. Independent base and internal choices here are auxiliary permutations on the full square.

The base-rectangle mean $\overline X(x,X',y,Y')$ has $L^1$ norm at most $\Delta(f)$. Indeed multiply it by its sign and integrate. Before integrating, fix the second base row and column $I,J$ and the second internal row and column $X',Y'$. The other three factors are
$$
           f(i,x,J,Y'),\qquad f(I,X',j,y),\qquad f(I,X',J,Y').
$$
The sign depends on the remaining variables only through $x,y$. The product gives exactly the three allowed test types. Thus $\|\overline X\|_2^2\le\Delta(f)$.

Under the good-set assumption the independent mean of $B$ tends to zero by the base gap after projection off the base constants. The good set has relative complement $o(1)$ and the inputs are bounded, so the change in their means and the lost pairing cost $o(1)$ uniformly in $t$. Use [covariance traces](covariance-traces.md) on the good set. For (1) take the intersection of the $b$ partitions supplied by its §1 using $(1\otimes D_j)Y$ for the respective inputs. Refining a partition decreases the residual second moment in the positive semidefinite order. Thus the residual bound (4) there holds for each summand, with the constants in the limit chosen after fixing $b$. The common class average is a coupling of the original $B$, including any negligible remainder and omitted part. Nonnegativity and the independent mean give
$$
                         \mathbb E_s B(s,s)=o(1).                   \tag{2}
$$

For group bases use the relative-index projection $P$ of [scalar extensions §4](scalar-extensions.md) on base rectangles. It commutes with the moves and $\|P X-\overline X\|_2=o(1)$ by that variance proof at each fixed internal rectangle. The four base arrays used there may differ. The inner average over the first base column is a correlation of two bounded functions under translation in the relative column, of variance at most the reciprocal of the minimum nontrivial representation degree after subtracting the constant. Similarly for rows. Hence the projected pairing is $o(1)$. On the complementary space each summand in (1) costs $o(1)$ in operator norm by (5) there and simultaneous block diagonalization. This proves (2) in this case too.

The diagonal pairing in relative row counting now follows since at every fixed full letter the two antidiagonal marks separate into a full row and a full column test. The box inequality and Hölder cost at most the fourth root of (2). The base three-vertex test and negligible base coincidences were verified in [all scalar assignments §2](all-scalar-assignments.md). Relative row counting proves the statement.

## 3. Application with unrestricted commuting automorphisms

Let $A$ be any finite abelian group and $a_s$ any list of commuting automorphisms. Use $L_s(x,y)=y-a_s x$. Each internal table has the uniform count bound by [abelian steps §1](abelian-steps.md) on the whole group after relabelling. The labels can also be relabelled separately on each $L_s$ since they are paired with $s$.

For the internal rectangle use starting points $x,y$ and differences $u,v$. At starting frequencies $\xi,\xi'\in\widehat A$ the average of
$$
       (x,y,u,v)\mapsto (a^{-1}(y-t),a x+t,a^{-1}v,a u)
$$
over $t$ annihilates the frequency unless $\xi=a^*\xi'$, in which case it preserves the pair. Thus in this Fourier decomposition the full operator is the product of the starting-frequency selector and the difference move $S_a K(u,v)=K(a^{-1}v,a u)$. The selectors are diagonal and the differences use a commuting unitary dilation family composed with one fixed swap. This gives (1) with $b=1$, **including** all nonconstant starting frequencies, with no orbit bound. This proves the claimed improvement. The same applies to a bounded union of lists, each reduced to a commuting family by common left and right changes of variables within that list. Put zero coefficients outside the corresponding list in (1). Different lists may even use different abelian groups of the same order.

The base hypothesis is met by the fixed-exponent twisted family under [fixed exponents](fixed-exponents.md) and [weighted scalar estimates §5](weighted-scalar.md), using one return length ten. This yields a class of Latin tables with arbitrary assignments of these internal group actions at every base letter. The large internal dimension, internal group exponent and the common fixed subgroups of the assigned actions are unrestricted.

## 4. A limitation of the transfer

Nonnegativity and small independent mean do not suffice in the abstract transfer with arbitrary unitary families. Take base permutations $T_s$ satisfying the good-set hypotheses on the good space of dimension $M\to\infty$ and the auxiliary family $\overline{T_s}$. With a real permutation basis put $X=Y=M^{-1/2}\sum_{i=1}^M e_i\otimes e_i$. Then $B(s,t)=M^{-1}\operatorname{tr}(T_s^*T_t)\ge0$ and $B(s,s)=1$, while the independent mean is at most $1/M$ plus the squared base gap. These inputs are general vectors. They need not be the rectangle products of bounded cell arrays required in §2. Hence this example only obstructs a stronger abstract Hilbert-space argument.

## 5. A noncommuting obstruction with genuine cell inputs

Even the relative diagonal estimate itself can fail for a list of arbitrary linear automorphisms. Use any base of order $m$ and the group $A=\mathbb F_2^m$. Index the coordinates on the input side of $a_s$ by base columns and its output coordinates by base rows. Set
$$
                       (a_s X)_i=X_{H_s i}.
$$
For the actual box variables of [relative row counting §1](relative-row-counting.md), let
$$
    f(i,x,j,y)=(-1)^{y_i},\qquad k(I,X,J,Y)=(-1)^{X_J}.
$$
Since $J=H_s i$, $y=a_s X+t$ and $Y=a_s x+t$, we have $f_1 k_4=(-1)^{t_i}$. This is a function of position 2 alone since $s=B(i,J)$ and $t=Y-a_s x$. In fact it is $(-1)^{Y_i+x_J}$. Multiply by this test at 2 and the constant one at 3. The integrand equals one everywhere.

Yet $\Delta(f)\le m^{-1/2}$ in the relative test. At fixed $x$, the functions $(-1)^{y_i}$ of the uniform $y$ are orthonormal, so $\mathbb E_y|\mathbb E_i U(i,x)(-1)^{y_i}|^2\le 1/m$, sufficient by Cauchy. The same obstruction works with the two indicators of positive signs at 2 and 4, using the constant at 3. Expanding gives the normalized value $1/4$ since $t_i,X_J$ are independent uniform bits. Thus even a base with both gap and uniform integrability does not imply the relative diagonal test for arbitrary letterwise coordinate permutations. This does not imply a scarcity of boxes.

For a concrete family of noncommuting permutations, use a growing nonabelian group base with a multiplication table. In coordinates common to both group parts the permutations $H_s:i\mapsto i^{-1}s$ cannot all commute, since composing with inversion on the two sides gives different maps for elements of order greater than two. The obstruction uses the varying coordinate permutations inside the abelian internal space. It makes no claim that all families failing (1) violate the relative test.
