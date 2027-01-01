# Two answers at almost every actual entry

[PROOF, provisional hand proof] The following consequence of
[matching trace tests](matching-trace-tests.md) keeps the actual
entry fixed while averaging an alternative row. It works for a
general transition, including a product of two independently chosen
kernels. The one-pivot conclusion is conditional on the actual
availability of the second row in that matching. Two pivots give
the four joint probabilities.

## 1. Two projections

Write $F,G$ for the $XY,XZ$ shadows, $f=2F-1,g=2G-1$, and
$\delta=(1/2-d)_+$. Use a nonnegative $P$ on rows with both sums at
most one, $a_x=\sum_s P(x,s)$, $m=\sum a_x/n$. At each actual
$(x,y,z)$ write
$$
     b_{xz}=\sum_s P(x,s)G(s,z),\qquad
     c_{xyz}=\sum_s P(x,s) F(s,y)G(s,z).
$$
Use brackets $[\,\cdot\,]=n^{-2}\sum_{(x,y,z)\in T}$ and shadow
averages $\mathbb E_{x,y}$ in uniform measure. For the one-pivot
bounds let $v=n^3/Q_Z$ with repetitions included. Define
$$
 h(R)=(\log^*v-\log^*\max(1,R))_+,\qquad
 E(R)=C(\delta+\exp(-c\sqrt{h(R)})).
$$
The following estimates are uniform, for suitable absolute constants:
$$
 \begin{split}
 \mathbb E_{x,y}\left|\sum_s P(x,s)f(s,y)\right|
                      &\le E(\|P\|_F^2),\\
 [\,|2c_{xyz}-b_{xz}|\,]&\le E(\|P\|_*).                           \tag{1}
 \end{split}
$$
In the second line $2E$ is unnecessary since the signs already use
$2F-1$. The first line uses the **squared** Frobenius norm. To prove
it make the cut approximation in matching trace tests §1 at
$R=\max(1,\|P\|_F^2)$. The model costs at most its absolute mean
by the column sums. For the residual use
$$
     n^{-1}\|P(f-f_0)\|_F\le\|P\|_F\|(f-f_0)/n\|_{\rm op}.
$$
For the second line at $z$ take the matrix with entry
$P(x_i,x_j)$ multiplied by the sign of $2c-b$ at arm $i$.
The test reads $D_z(j,i)$, so use the transpose in (2) there.
The column sum of $P$ bounds the tested load, since for fixed
$x_j,y_i$ every $x_i$ gives at most one $z$ and hence one $j$.
The trace norm does not increase under restriction, sign changes
on whole rows or transposition. This proves (1).

In fact at a single pivot, at almost every entry in the mean-error
sense of (1), the four answer weights in the order $11,01,10,00$,
where the first bit is $F(s,y)$, are
$$
  \frac12\left(b_{xz},b_{xz},a_x-b_{xz},a_x-b_{xz}\right)           \tag{2}
$$
up to bracketed total absolute error $O(E(\|P\|_*))$.
Indeed $\|P\|_F^2\le\|P\|_*$, the first two weights sum to
$b_{xz}$ and the weights with first bit one have sum within the
first error of $a_x/2$ on the entries by uniqueness on $XY$.

If the $Y$ count is available too, use $v=n^3/(Q_Z+Q_Y)$ throughout.
Then (2) becomes
$$
 \boxed{\quad\left[\sum_{i,j=0}^1
         \left|\sum_s P(x,s)1_{\{F(s,y)=i,\ G(s,z)=j\}}
                              -a_x/4\right|\right]
            \le C'\big(\delta+e^{-c' h(\|P\|_*)}\big).\quad}       \tag{3}
$$
Apply the first line of (1) with $g$ and uniqueness on $XZ$.
For the stated exponential error use the two-pivot model bound
of matching trace tests §1 in both lines of (1), taking
$u=\exp(-h)$ there. The height accounting is unchanged.

## 2. A one-pivot lower bound

Let $S(P)=[c_{xyz}]$. If $P$ is positive semidefinite, then
$$
                     S(P)\ge m/8-O(E(\|P\|_*)).                   \tag{4}
$$
Indeed $[b]=n^{-1}\mathbb E_z G_z^\top P G_z$ with $G_z=G(\cdot,z)$,
so it is at least $n^{-1}\mathbf d^\top P\mathbf d$ for the vector
of row densities. Their mean absolute error from half is at most
$E(1)$ by the first line for the constant averaging matrix applied
on the other side, or directly by the rectangle estimate on rows
of degree above half and the global mean. In the first argument
one uses the transposed board with the same $Z$ count. Hence
$[b]\ge m/4-O(E(1))$ by the sum bounds. Use the second line of (1).
The same lower bound holds without positive semidefiniteness under
the hypotheses of (3), directly from the $11$ term and the row
degree estimate.

A prescription using only row and label tests is now available.
For a row law $P$ with $m\ge m_0>0$, $S(P)\le m/8-\epsilon$ and
$\delta$ small enough in terms of $\epsilon$, a positive semidefinite
$P$ forces
$$
           \log^*(n^3/Q_Z)
                 \le \log^*\max(1,\operatorname{tr}P)+O_\epsilon(1).
                                                                    \tag{5}
$$
Thus bounded trace forces cubic **actual** four-sets, using only
the specified pivot. For unbounded trace (5) may allow $Q_Z$ to
consist entirely of repeats. For the two-step law $P=U^\top U$,
both sums of $U\ge0$ at most one, the cost is $\|U\|_F^2$.
The criterion is uniform in the chosen law.

## 3. Application to the two page lengths

Take the raw row matrix $A=n\mathbb E\lambda\lambda^\top$ of
[negative capacity §1](negative-capacity.md). It is positive semidefinite,
nonnegative and substochastic. Write $M=\sum A/n\ge d^8$,
$K=\operatorname{tr}A$ and $r=\operatorname{tr}A^2$.
Suppose $\delta=o(1)$ and use just the $Z$ count. If $h(r)\to\infty$,
then
$$
       S(A^2)\ge M^2/8-o(1),\qquad
                   U_{17}\gg n^3/\operatorname{tr}A^4 .           \tag{6}
$$
If $h(K)\to\infty$, one also has
$$
       S(A)\ge M/8-o(1),\qquad U_9\gg n^3/r .                      \tag{7}
$$
The second input is stronger as $r\le K$. Here $U_j$ counts distinct
originally missing targets whose three pairs are occupied and whose
word cost in the original host is at most $j$.
For (6) use $\sum A^2/n=n^{-1}\|A\mathbf1\|_2^2\ge M^2$,
where the sum on the left denotes the sum of all matrix entries.
For (7) use (4) directly. Each comparison uses respectively two or
one eight-slot substitutions. For either $P$ the diagonal loss in
$S(P)$ is at most $\operatorname{tr}P/n=o(1)$ since
$v\le n/d$ and $h(\operatorname{tr}P)\to\infty$. A prescribed
target $(s,y,z)$ has weight at most $P(x,s)/n^2$, with $x$ determined
by $y,z$. If $x\ne s$, it is originally missing. The squared sum
of all these weights is at most $\operatorname{tr}P^2/n^3$,
giving the counts by Cauchy. No injectivity of the proof slots
is required here.

With both pivots and $h(r)\to\infty$ the following more local
assertion holds for $P=A^2$. Apart from $o(n^2)$ actual entries
the four weights are each $a_x/4+o(1)$ and the $11$ weight can
exclude $s=x$. The same statement holds for $P=A$ under $h(K)\to\infty$.
For any fixed $\beta>0$ restrict to $a_x\ge\beta$ and
$(P^2)_{xx}\le L\operatorname{tr}P^2/n$. The latter restriction
excludes at most $n/L$ rows. On each remaining typical entry
the $11$ answers alone supply
$\gg \beta^2 n/(L\operatorname{tr}P^2)$ different missing targets,
by row Cauchy. All of them keep exactly the indicated owner of $y,z$.

These statements differ from [negative returns §6](negative-returns.md),
which assumes near equality of two minus budgets. In particular
[one source (1)](one-source-nineteen.md) in the regime
$U_{17}=o(n^3/r)$ now requires bounded $h(r)$ whenever the density
tends to half. None of these criteria forces an occupied tip pair
of a particular missing target.
