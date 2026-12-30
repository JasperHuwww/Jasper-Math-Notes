# A one-step test on balanced cell signs for (H)

**Further consequence.** [Parity counting](parity-counting.md) gives a lower or upper test at a single density in full Latin hosts.

[PROOF, local draft] This simplifies [return-covariance.md](return-covariance.md) in a different direction. The test only uses ordinary two-colourings of the complete row-column grid. The comparison is one-sided and uses a single movement, without a long-word count. We also give an equivalent one-step formulation of (H) that does not require the independent comparison.

## 1. Definitions

Take any partial Latin square on three parts of size $n$. Let $M_s$ send an incident row to the column matched to it by symbol $s$. For real $f$ on **all** cells put
$$
f_{s,t}(i,j)=f(M_t^{-1} j,M_s i)
$$
when defined and zero otherwise. Write $f_s=f_{s,s}$. Use normalized box norm, so
$$
b(f)=\|f\|_\square^4=\mathbb E_{i,I,j,J}f(i,j)f(i,J)f(I,j)f(I,J)
$$
for real $f$, and use conjugation on the off-diagonal factors for complex $f$. Define for real $f,g$
$$
L(f,g)=\mathbb E_s b(fg_s),\qquad
L_0(f,g)=\mathbb E_{s,t} b(fg_{s,t}).
$$
All superscripts and expectations here include repeated positions. Both forms are nonnegative, symmetric, and homogeneous of degree four separately. Indeed, writing $h_f=\Box f$ for the pointwise four-corner product, we have
$$
L(f,g)=\langle h_f,W h_g\rangle,\qquad
L_0(f,g)=\langle h_f,W_0 h_g\rangle
\tag{1}
$$
where $W,W_0$ are the simultaneous common and independent symbol walks on all ordered rectangles. The domains of both moves are rectangles and the inverse of the $(s,t)$ move is the $(t,s)$ move. Hence the operators are self-adjoint contractions.

A balanced sign is an array $\varepsilon\in\{-1,1\}^{n\times n}$ with $|\sum\varepsilon|\le1$. In particular balance is on the full grid, with colours assigned even to absent cells.

**Theorem A.** For host density at least $\kappa_0>0$, put
$$
\theta=\max\left(0,\ \max_{\varepsilon\ {\rm balanced}}
[L(\varepsilon,\varepsilon)-L_0(\varepsilon,\varepsilon)]\right).
$$
Then for every real or complex $|f|\le1$,
$$
\|W h_f\|_2^2\le C_{\kappa_0}\big(b(f)+\theta+n^{-1}\big).
\tag{2}
$$
In particular $\theta=o(1)$ implies (H) and positive-density supersaturation, with no restriction on the marks. Each test simply compares the mean product of eight signs at an initial and a moved rectangle, using either one common letter or two independent letters, with a value of zero for undefined moves.

**Theorem B.** On arbitrary sequences of partial hosts the following are equivalent.

1. For all complex $|f|\le1$, $b(f)\to0$ implies $\|W h_f\|_2^2\to0$, including on every subsequence.
2. For every sequence of balanced signs with $b(\varepsilon)\to0$ one has $L(\varepsilon,\varepsilon)\to0$, including on every subsequence.

The first assertion is the sequential formulation of (H) with a vanishing additive error. The second uses just one nonnegative statistic of one real colouring.

## 2. Rounding and balancing

For every real $|f|\le1$ there is a balanced sign $\varepsilon$ with
$$
|b(\varepsilon)-b(f)|+
|L(\varepsilon,\varepsilon)-L(f,f)|+
|L_0(\varepsilon,\varepsilon)-L_0(f,f)|
 \le C/n.
\tag{3}
$$
Independently round each entry to a sign of its given expectation. For $b$, the expected discrepancy costs $O(1/n)$ from repeated positions. For $L,L_0$ the product involves eight entries. At fixed $s,t$ the chance of repeated rows or columns of the original rectangle is at most $2/n$, and if they are distinct so are the moved ones whenever defined. An original row coincides with any specified moved row with probability at most $1/n$ since the latter comes from an independent column. Thus overlaps also cost $O(1/n)$. On all other defined terms the eight rounded signs are independent.

Each of the three statistics changes by $O(n^{-2})$ upon altering one cell. Every single occurrence is dominated by uniform measure because the four moved and four unmoved marginals are, using partial injectivity. Revealing the $n^2$ independent signs one at a time gives variance $O(n^{-2})$ for each statistic by orthogonality of the martingale increments. Thus one outcome has total absolute error $O(1/n)$.

Multiplication by arbitrary row and column signs leaves all three statistics unchanged, by (1). For independent fair row and column signs the new sum of entries has second moment $n^2$. Choose signs making the absolute sum at most $n$. Changing at most $n$ entries now makes the sign balanced, at further cost $O(1/n)$. This proves (3). In particular the comparison in Theorem A holds for all real unit-bounded tests with additive error $\eta=\theta+O(1/n)$.

## 3. The independent single-step contribution

Write $\langle u,M_sv\rangle=n^{-1}\sum_i u(i)v(M_si)$ on defined rows. For $1/2\le u,v\le1$ put $f(i,j)=\sqrt{u(i)v(j)}$. If $a_s=\langle u,M_s v\rangle$, then
$$
L(f,f)=\mathbb E_s a_s^4,\qquad
L_0(f,f)=(\mathbb E_s a_s^2)^2.
$$
Indeed $h_f=u(i)u(I)v(j)v(J)$, which factors across the two input sides. Thus $\operatorname{Var}(a_s^2)\le\eta$. Since $\sqrt{\mathbb E a_s^2}\ge\kappa_0/4$, comparison with this constant gives
$$
\operatorname{Var}(a_s)\le 16\eta/\kappa_0^2.
$$
Every real unit-bounded row test $b$ equals $2[(3+b)/4-(3-b)/4]$, and similarly for columns. Bilinearity and the triangle inequality for the centred $L^2$ norms give
$$
\sup_{|b|,|c|\le1}\operatorname{Var}_s\langle b,M_s c\rangle
 \le C_{\kappa_0}\eta.
\tag{4}
$$
This avoids a loss from squaring at zero.

Put $A=\mathbb E_s M_s^{\otimes2}$ on all ordered pairs, using the pullback convention. As in (7)–(8) of [return covariance](return-covariance.md), (4) gives
$$
\|(I\otimes A)h_f\|_2^2\le C_{\kappa_0}(b(f)+\eta).
\tag{5}
$$
Briefly, at each fixed row pair take $v(j)=f(i,j)f(I,j)$. Then $A(v\otimes v)$ is the outer square of the mean of $M_sv$ plus its covariance kernel. The latter has squared norm at most four times (4) by testing against each centred $M_sv$. The mean term averaged in squared norm over the two rows is bounded by $b(f)$ by expanding the nonnegative square in (8) there.

With $\Sigma$ the factor swap, $W_0=(A\otimes A^*)\Sigma=(I\otimes A^*)\Sigma(I\otimes A)$. The intermediate swap acts on two copies of the row-pair space. Therefore
$$
0\le L_0(f,f)\le\|(I\otimes A)h_f\|_2^2.
$$
Together with (3), this proves
$$
0\le L(f,f)\le C_{\kappa_0}(b(f)+\eta).
\tag{6}
$$

## 4. Polarizing the single-step estimate

For any real unit-bounded $f,g$, let $r_i,c_j$ be independent fair signs and set
$$
z(i,j)=(f(i,j)+r_i c_j g(i,j))/2.
$$
Then
$$
2^8\mathbb E L(z,z)
 = L(f,f)+2L(f,g)+L(g,g)+O(1/n).
\tag{7}
$$
To check this, at a rectangle with distinct sides the only choices of $g$ terms in the expansion having nonzero sign expectation are the empty set and all four corners. This holds independently on the second rectangle if their respective row sets are disjoint and their respective column sets are disjoint. The overlap exception has probability $O(1/n)$ by the same domain argument as in §2. Use symmetry of $L$ for the two cross terms. No absolute cancellation is needed on the right, since all three contributions are nonnegative.

For fixed $t$ put $g=f_t$. Partial permutations and truncations on the two sides imply $b(g)\le b(f)$, since the box norm is a normalized Schatten four norm. Thus $b(z)\le b(f)$ for every realization by the triangle inequality and invariance under row and column signs. From (7),
$$
\|W h_f\|_2^2
=\mathbb E_t L(f,f_t)
\le 128\sup_{\substack{|z|\le1\ {\rm real}\\ b(z)\le b(f)}} L(z,z)+O(1/n).
\tag{8}
$$
The equality holds because $h_{f_t}$ is the simultaneous partial pullback of $h_f$, and $W$ is self-adjoint. Inserting (6) proves Theorem A for real tests.

The complex reduction of [return-covariance §6](return-covariance.md) applies verbatim. Expand $f_s\overline{f_t}$ into four real products of real and imaginary parts, apply the box triangle inequality, and use $\mathbb E_{s,t}b(g_s h_t)=\langle W h_g,W h_h\rangle$ for real $g,h$. Each part has box norm at most that of $f$. This finishes (2).

For Theorem B the implication from 1 to 2 is Cauchy–Schwarz in (1). Conversely for any sequence of real tests with $b(f)\to0$, (3) and condition 2 force the supremum in (8) to tend to zero, since otherwise a violating subsequence can be rounded and balanced. Then use (8) and the same complex reduction. No density assumption is needed in this equivalence.

## 5. Relation to the covariance test

For real signs, $h_\varepsilon$ is a symmetric sign on each unordered-pair product off the repeated-side region. Thus $\theta\le\zeta+O(1/n)$ with $\zeta$ as in (1) of [return covariance](return-covariance.md). This gives an alternative proof of the counting implication there, testing only the upper discrepancy on the same structured sign in the two slots. Conversely Theorem B uses the size of $L$ only for box-small signs. No equivalence to the unrestricted comparison on every balanced sign is claimed.

