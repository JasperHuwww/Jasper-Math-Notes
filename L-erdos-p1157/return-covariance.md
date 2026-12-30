# A covariance criterion for (H) on arbitrary partial Latin squares

**Template version.** [Partial packets](partial-packets.md) sums bounded pairing discrepancies across many tables to constrain agreement of matchings in a different partial table.

**Update.** [One-step signs](one-step-signs.md) only needs a one-sided comparison on structured balanced tests. [Parity counting](parity-counting.md) gives a counting converse for full squares.

[PROOF, local draft] A refinement of [cyclic-symmetric.md](cyclic-symmetric.md). This trace test permits arbitrarily large individual return terms. The quantity that must vanish is the **difference** between the joint return moment and the product of the two single-side moments. The more general criterion in §2 only uses bounded tests on the two ends of a move. No auxiliary regularity assumption on the host is required.

## 1. Counts

Let the three parts of a partial Latin square have size $n$. As in [centred returns](centred-returns.md) write $R_w,C_w$ for the partial injections on rows and columns given by a word of length $2l$ of alternating forward and inverse matchings, in the two opposite orientations. The word is uniform with replacement. Let
$$
g(\pi)=\binom{|\operatorname{Fix}\pi|}{2}+c_2(\pi)
$$
where $c_2$ counts the two-cycles, so $g$ counts fixed unordered pairs of different points. Put
$$
D_l=\mathbb E g(R_w)=\mathbb E g(C_w),\qquad
S_l=\mathbb E g(R_w)g(C_w),\qquad
\Delta_l=S_l-D_l^2.
$$

**Theorem.** For every $l\ge1$ one has $\Delta_l\ge0$. If $\Delta_l=o(1)$ for some fixed $l$ in a sequence of positive lower density, then (H) holds in that orientation, in the normalized form of (3) below, for real and complex tests. In particular every subset of density at least a fixed $\kappa>0$ has $\Omega_{\kappa,l}(n^3)$ nontrivial ordered boxes for all sufficiently large $n$. Equivalently, for each fixed $l,\kappa$ there are $\eta,c>0$ so that at sufficiently large $n$, if $\Delta_l\le\eta$, every such subset has at least $cn^3$ nontrivial ordered boxes.

This compares **absolute** errors, not a relative ratio when $D_l$ grows. The score $g$ counts fixed **sets**, so interchanges of the two points contribute. Unlike a cyclically reduced word test this subtraction is stated with the full word average.

## 2. Operators and the bounded test criterion

Write $M_s$ for the single matching pullback from column vectors to row vectors, zero on missing inputs. Put $M=\mathbb E_s M_s$. Let $A_s$ be the corresponding pullback from unordered pairs of distinct columns to unordered pairs of distinct rows, and $A=\mathbb E_s A_s$. On unordered row pairs times unordered column pairs put
$$
U=\mathbb E_s (A_s\otimes A_s^*)\Sigma,\qquad
U_0=(A\otimes A^*)\Sigma ,
$$
where $\Sigma$ swaps the factors. Thus $U$ is the usual simultaneous move and $U_0$ uses independent symbols on the two sides. Normalize all underlying measures to be uniform. Let
$$
\zeta=\sup_{|h|,|k|\le1}|\langle h,(U-U_0)k\rangle|
\tag{1}
$$
using arbitrary real functions on the unordered-pair product. It suffices that $\zeta=o(1)$. Two useful facts are
$$
\zeta\le\|U-U_0\|_{\rm op}\le
(2^{2l-1}\Delta_l)^{1/(2l)}
\tag{2}
$$
and, for every real or complex cell function $|f|\le1$,
$$
\|\widetilde W\Box f\|_2^2
\le C_{\kappa_0}\left(\|f\|_\square^4+\zeta+1/n\right)
\quad\text{if the host density is at least }\kappa_0>0 .
\tag{3}
$$
Here $\widetilde W$ is the original simultaneous walk on all ordered row and column pairs, including repeated positions. The complex four-corner product is $f(i,j)\overline{f(i,J)f(I,j)}f(I,J)$ and its mean is $\|f\|_\square^4$. The estimate for $|f|\le2$ follows by scaling. The left side is the normalized eighth power in (H), by expansion using that all matching domains are rectangles.

## 3. A quantitative tensor comparison

By §3 of [cyclic-symmetric.md](cyclic-symmetric.md), $D_l=\operatorname{tr}(A^*A)^l$, $S_l=\operatorname{tr}U^{2l}$. Also $U_0^2=AA^*\otimes A^*A$, so $\operatorname{tr} U_0^{2l}=D_l^2$. The midpoint $(U+U_0)/2$ is the same tensor average for a random matrix that equals $A$ half the time and otherwise equals $A_s$ for a uniform $s$. Its mean is $A$. Applying (3) of the cyclic-symmetric note to this family gives
$$
\operatorname{tr}((U+U_0)/2)^{2l}\ge D_l^2 .
$$
For real self-adjoint $B,C$ and any positive integer $l$ one has
$$
\operatorname{tr}((B+C)/2)^{2l}+\operatorname{tr}((B-C)/2)^{2l}
 \le (\operatorname{tr}B^{2l}+\operatorname{tr}C^{2l})/2.
$$
Indeed put $P=((B+C)/2)^2$ and $Q=((B-C)/2)^2$. For positive matrices $\operatorname{tr}P^l+\operatorname{tr}Q^l\le\operatorname{tr}(P+Q)^l$. To see this, diagonalize $P$ and apply scalar Jensen to the power $l-1$ on the spectral measure of $P+Q$ at each eigenvector to get $\operatorname{tr}P(P+Q)^{l-1}\ge\operatorname{tr}P^l$, and do the same for $Q$. For $l=1$ the result is immediate. Finally $P+Q=(B^2+C^2)/2$ and trace convexity for the $l$-th power follows by diagonalizing this average and applying scalar Jensen to the two spectral measures on each eigenvector. This proves the claimed inequality. Consequently
$$
\operatorname{tr}(U-U_0)^{2l}\le 2^{2l-1}\Delta_l,
\tag{4}
$$
which proves (2). In particular no error term depending on the sizes of $D_l$ or $S_l$ is lost.

## 4. Recovering a single matching test from two unordered points

For $|u|,|v|\le1$ on unordered row and column pairs,
$$
\operatorname{Var}_s\langle u,A_s v\rangle
=\langle u\otimes v,(U-U_0)(u\otimes v)\rangle\le\zeta.
\tag{5}
$$
We claim that for any real unit-bounded row and column tests $b,c$,
$$
\operatorname{Var}_s\langle b,M_s c\rangle
\le C_{\kappa_0}(\zeta+n^{-2}).
\tag{6}
$$
This does not require the host shadow to approximate a constant.

Put $d_s=\langle1,M_s1\rangle$, $r_s=\langle b,M_s1\rangle$, $t_s=\langle1,M_s c\rangle$ and $z_s=\langle b,M_s c\rangle$. Test in (5) with constants and with the functions $(b(i)+b(I))/2$, $(c(j)+c(J))/2$, in all four pairings. Their single-symbol inner products differ by $O(1/n)$ from
$$
d_s^2,\quad d_s r_s,\quad d_s t_s,\quad
(d_s z_s+r_s t_s)/2
$$
respectively. This follows by sampling two rows with replacement and removing the equal-row event of probability $1/n$. On defined moves distinct rows have distinct images. Each displayed variable therefore differs from its mean in $L^2(s)$ by $O(\sqrt\zeta+1/n)$.

Since $\bar d=\mathbb E d_s\ge\kappa_0$, the same estimate with constants depending on $\kappa_0$ applies to $d_s$ itself, by comparison to $\sqrt{\mathbb E d_s^2}$ and division by $d_s+\sqrt{\mathbb E d_s^2}\ge\kappa_0$. Replace the multiplier $d_s$ by $\bar d$ in the second and third tests, using boundedness. This gives the estimate for $r_s,t_s$, hence for $r_s t_s$. The last test now gives it for $z_s$. Squaring proves (6).

## 5. The independent part kills four-corner products of cut-small tests

First take real $f$. Write $A^{\rm ord}=\mathbb E_s M_s^{\otimes2}$ on **all** ordered pairs including repeats. Define $U_0^{\rm ord}$ by the formula for $U_0$ with this operator. Its restriction to separately symmetric functions on the distinct-pair region is the unordered $U_0$.

For a real unit-bounded column vector $v$, the tensor $A^{\rm ord}(v\otimes v)$ is a positive kernel on the rows, with decomposition
$$
A^{\rm ord}(v\otimes v)=(Mv)\otimes(Mv)+K_v,\qquad
K_v=\mathbb E_s w_s\otimes w_s,\qquad w_s=M_s v-Mv.
$$
By (6) and $|w_s|\le2$,
$$
\|K_v\|_2^2
=\mathbb E_s\langle w_s,K_v w_s\rangle
\le 4 C_{\kappa_0}(\zeta+n^{-2}).
\tag{7}
$$
Indeed the quadratic form on any unit-bounded vector is precisely the variance in (6). No estimate of all unbounded $L^2$ tests is needed.

Set $v_{iI}(j)=f(i,j)f(I,j)$. Each slice of $\Box f$ in the two column coordinates is $v_{iI}\otimes v_{iI}$. If $F$ denotes the host occupancy, $M$ has matrix entries $F(x,j)/n$ by linearity. Therefore
$$
\begin{aligned}
\mathbb E_{i,I}\|M v_{iI}\|_2^2
&=\mathbb E_{x,j,J}F(x,j)F(x,J)
        (\mathbb E_i f(i,j) f(i,J))^2\\
&\le \|f\|_\square^4 .
\end{aligned}
\tag{8}
$$
Applying $A^{\rm ord}$ to these slices and using (7), $\|M v_{iI}\|_2^4\le\|M v_{iI}\|_2^2$, and contraction on the other pair, yields
$$
\|U_0^{\rm ord}\Box f\|_2^2
\le 2\|f\|_\square^4+8 C_{\kappa_0}(\zeta+n^{-2}).
$$
By (1), $(U-U_0)\Box f$ on the unordered region has $L^1$ norm at most $\zeta$, and its pointwise absolute value is at most two, giving squared $L^2$ norm at most $2\zeta$. The repeated-side region is invariant and has mass at most $2/n$. This proves (3) for real tests.

## 6. Complex tests and counting

For real $f,g$ put $f_s=f\circ T_s$ on the matching domain and zero elsewhere, likewise $g_t$. Rectangularity of the domains gives
$$
\mathbb E_{s,t}\|f_s g_t\|_\square^4
=\langle\widetilde W\Box f,\widetilde W\Box g\rangle .
$$
For complex $f=f_1+\mathrm i f_2$ the squared norm in (3) is $\mathbb E_{s,t}\|f_s\overline{f_t}\|_\square^4$. By the triangle inequality for the box norm (the normalized Schatten four norm), the fourth power is bounded by $4^3$ times the sum for the four real products $(f_i)_s(f_j)_t$. Apply the displayed identity and Cauchy–Schwarz. Also $\|f_i\|_\square\le\|f\|_\square$ by conjugation invariance and the triangle inequality. This proves (3) with a changed absolute factor. In particular real symmetric pairs suffice even for the complex conclusion.

Finally, if a mark of density $\kappa$ is present, the host density is at least $\kappa$, so take $\kappa_0=\kappa$. Use (2)–(3) and the diagonal Cauchy–Schwarz estimate followed by the partial version of [one-part counting](one-part-counting.md), as in [centred returns §3](centred-returns.md). This yields the stated supersaturation and the uniform fixed-tolerance version by contradiction along a sequence. It also proves the same conclusion from $\zeta=o(1)$ alone.

## 7. Scope

A host can have strong dependence between the movement of the two sides. This theorem gives no general reason for the covariance to vanish. A one-cell mixing assumption alone is insufficient by [the skew example](qh-counterexample.md). In the new test the common pivot is compared with two independent pivots on the *pair* representations. Its content is that the entire predictable one-sided part of the uncentred walk can be left in the comparison. The only required smallness is an absolute error in that comparison.


## 8. Positive and negative witnesses for the covariance gap

For the **actual** partial system with few boxes, there is a direct link between the new gap and [pattern compression](pattern-compression.md). Besides giving a lower bound it distinguishes the two signs of the dependence on the common letter.

Use the same real $Z$ as in (2) of that note. In particular $|Z|\le1$ and $\|Z\|_{\rm cut}=o(1)$ in normalized cut norm. Regard $Z$ as an operator with normalized measures, so $\|Z\|_{\rm op}\le\|Z\|_\square=o(1)$. For ordered tuples of distinct vertices define the independent version of the $a$ by $b$ move, using $M_s$ to send all the rows to columns and a separately uniform $M_t^{-1}$ to send all columns to rows. Write this averaged pullback as $W^0_{a,b}$. At shape two by two the restriction to separately symmetric functions is $U_0$.

For patterns $D,D'$ as in (6) of the pattern note,
$$
\langle u_D,W^0_{a,b} u_{D'}\rangle=o(1)
\quad\text{if }D'\ne D^t
\quad\text{or if }D\text{ has a vertex of degree one}.
\tag{9}
$$
In the unequal case the same unmatched-cell cut argument applies at fixed $s,t$. For equal transpose patterns each selected position contributes
$$
K_{s,t}(i,j)=Z(i,j) Z(M_t^{-1}j,M_s i)
$$
on the domain, zero elsewhere. For a row leaf, first average $i$ there. All other factors are independent of $i$, and the following bound is decisive:
$$
\mathbb E_{s,t,j}\left|\mathbb E_i K_{s,t}(i,j)\right|^2
\le \|Z\|_{\rm op}^2 .
\tag{10}
$$
Indeed at fixed $s,j$, form the column vector $v(h)=Z(M_s^{-1}h,j)$ where defined and zero elsewhere. Its norm is at most one. For each defined $t$ the inner average is $(Zv)(M_t^{-1}j)$. These evaluation points are all distinct as $t$ varies by linearity, giving the inequality. A column leaf is handled by transposing the entire calculation. Repeated positions in unrestricted samples cost $O_{a,b}(1/n)$. This proves (9). It also applies on any matched restriction with the same cut-small $Z$.

In the centred symmetric-symmetric space, consider the two matching patterns summed and normalized, and the four three-edge patterns summed and normalized. They project to asymptotically orthonormal vectors as proved in [pattern compression §5](pattern-compression.md). All these patterns have leaves. Thus the independent operator has vanishing compression on their span. The actual operator has one positive and one negative direction with absolute gaps bounded away from zero. These quadratic forms are therefore witnessed on the **difference** $U-U_0$, already on centred symmetric pairs. The analogous two directions in the antisymmetric-antisymmetric space apply to the corresponding signed-pair operator. The full four-edge pattern need not have vanishing independent term by this argument.

For example, when the shadow $F$ has vanishing cut discrepancy from a constant $\delta>0$ and $\beta=\lim_{n\to\infty} \mathbb E_s d_s^4$ denotes a subsequential limit of the fourth matching-density moment, put $\rho=\delta/(1-\delta)$. The two normalized limiting quadratic forms of $U-U_0$ are $\beta\rho^2$ and $-\beta\rho^3$ by (8) of the pattern note. Consequently (4) and Jensen give
$$
\liminf\Delta_l\ \ge\
2^{1-2l}\beta^{2l}(\rho^{4l}+\rho^{6l}).
\tag{11}
$$
Here and in this formula the limit inferior is along the stated subsequence. At half density $\beta=1/16$, $\rho=1$. The argument gives a common-letter obstruction even after subtracting the one-sided averages, without claiming that the residual is an eigenfunction.

Finally, by [coloured-stars §6](coloured-stars.md) at $N=4$, one may arrange the two witnesses on a **common subfamily** $G_n$ with the generating $Z$ orthogonal to all compatible colours of the original system. Use (9) with the restricted matchings and apply (6) of the pattern note in its localized form. Thus small covariance on such a subfamily cannot be deduced merely by detecting and conditioning on already compatible colours.


## 9. An example with diverging single-side and joint counts

For clarity take the group product table of $G=\mathrm{SL}_2(\mathbb F_p)$, $p$ an odd prime tending to infinity, $n=p(p^2-1)$. Write $d_*$ for its smallest nontrivial complex representation dimension. As recalled in [the skew note §5](qh-counterexample.md), $d_*\ge(p-1)/2$. Indeed the upper unipotent subgroup has a nontrivial character in any nontrivial irreducible representation, as its conjugates generate the group. Diagonal conjugation multiplies that character's frequency by all nonzero squares.

For any finite group, $M_s$ uses $x\mapsto x^{-1}s$. Thus the averaged unordered-pair map $A$ is inversion between the two pair spaces composed with the projection onto functions invariant under simultaneous right translations on the columns. By inversion the corresponding row space consists of functions invariant under simultaneous left translations. The rank $r_*$ equals the number of orbits of unordered distinct pairs under left translation. These are indexed by nonidentity group elements up to inversion, hence $(n-1)/2\le r_*\le n-1$. Consequently $D_l=r_*$ for every $l$. On the product of the two invariant spaces $U$ is the same isometry as $U_0$ and $U_0$ vanishes on the orthogonal complement.

On the complement $\|U\|\le1/d_*$. Indeed the two-step action is simultaneous left translation by $g$ on the rows and right translation by $t^{-1}g t$ on the columns, for independent uniform group elements $g,t$. On any pair of irreducibles the conjugacy average gives the normalized character on one side, then Schur orthogonality gives zero or the reciprocal product of the paired dimensions. Only the trivial pair has eigenvalue one. This is the same calculation as [structure-randomness §2](structure-randomness.md), now on the unordered-pair actions. It gives $\zeta\le1/d_*$ without a polynomial dimension requirement.

For the trace criterion, the squared Hilbert–Schmidt norm of $U$ is at most $2\binom n2^2/n$: on unordered states at most two letters give any particular output, by the image of the first row, and each row sum is one. Hence for these special linear groups,
$$
0\le\Delta_l=\operatorname{tr}((U-U_0)^{2l})
\le 2\binom n2^2 n^{-1} d_*^{\,2-2l}=o(1)\qquad(l\ge6).
$$
Here $D_l$ has order $n$ and $S_l$ has order $n^2$. The new subtraction can therefore make the trace diagnostic small when the projected symmetric trace from the centred-returns note diverges quadratically, by (6) of [cyclic-symmetric.md](cyclic-symmetric.md). This example illustrates the criterion. Supersaturation for this group family was already available by other methods.

