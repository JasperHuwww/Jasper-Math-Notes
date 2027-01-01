# A trace test on the two open ends of a punctured cube

[PROOF, provisional hand proof] The same three letters occur on a
closed page and an open path. The estimate below allows an arbitrary
test on the two physical ends of the path. It gives an elementary
alternative to the bounded-load tetrahedron removal step of
[five and seven §6](five-seven.md), including a range of unbounded
word multiplicities with no name hypothesis. It also recovers the
three-owner count from cut-uniform shadows with an explicit error
depending on the ordinary cube statistic.

## 1. The path test

All three axes have size $n$. On an arbitrary partial Latin table
write $T_a$ for the $Y,Z$ partial permutation matrix at $a\in X$,
and $F,G,H$ for the Boolean $XY,XZ,YZ$ shadows. For $D=(a,b,c)$
uniform put
$$
 R_D=T_a T_b^\top T_c,\qquad
 \lambda_D(s)=n^{-1}\sum_{y,z}R_D(y,z)T_s(y,z),\qquad
 K=n\mathbb E_D\sum_s\lambda_D(s)^2.
$$
Thus $\sum_s\lambda_D(s)\le1$. For $U$ on $Y,Z$, $B$ on $X,Y$
and $g$ on $X,Z$ let
$$
 \Phi(U,B,g;w)=\mathbb E_D n^{-1}\sum_{y,z} R_D(y,z)U(y,z)
                    \sum_s\lambda_D(s)w(D,s)B(s,y)g(s,z).
$$
Allow **any** $U,B,w$ of absolute value at most one. For real $g$,
$$
 |\Phi(U,B,g;w)|\le K^{1/2}K_6^{1/4}\|g\|_{\Box}
                  \le K^{3/4}\|g\|_{\Box},                         \tag{1}
$$
where $\|g\|_{\Box}^4=\mathbb E_{s,t}(\mathbb E_z g(s,z)g(t,z))^2$.
The same bound tests the other arm by reversing the path.

Indeed let $C=\mathbb E_a T_a\otimes T_a$ from pairs of $Z$ letters
to pairs of $Y$ letters. This is a contraction. Then
$$
 \mathbb E_D R_D\otimes R_D=CC^\top C,\qquad
 \operatorname{tr}(CC^\top)^2=K,\qquad
 K_6=\|CC^\top C\|_F^2\le K .
$$
Here and below the trace of a power means the power is taken first.
For the trace identity expand in the four letters. The trace on
each copy is the matching rectangle count $n\lambda_D(s)$ in
cyclic order. Squaring and averaging gives $K$.

Apply Cauchy in uniform $D,s$ to the factor $n\lambda_D(s)w(D,s)$.
Its mean square is at most $K$. The remaining mean square is
$$
 n^{-2}\sum_{y,y',z,z'}(CC^\top C)_{yy',zz'}
   U(y,z)U(y',z')\,\mathbb E_s B(s,y)B(s,y')g(s,z)g(s,z').
$$
The last array, even before multiplication by the two $U$ factors,
has squared Frobenius norm
$$
 n^4\mathbb E_{s,t}(\mathbb E_y B(s,y)B(t,y))^2
                      (\mathbb E_z g(s,z)g(t,z))^2
                     \le n^4\|g\|_{\Box}^4 .
$$
A second Cauchy proves (1). In particular a difference $g$ of
$[0,1]$ functions of normalized cut norm $\xi$ costs at most
$K^{3/4}(4\xi)^{1/4}$, by fixing the opposite corner in the box.
The path endpoint test $U$ is outside the average over $s$.
Allowing it to depend on $s$ would invalidate this proof.

## 2. Three owners

The fraction in $n^5$ units of ordered punctured cubes with **all
three** target pairs occupied is exactly
$$
                                  \Phi(H,F,G;1).                  \tag{2}
$$
The page on $s,a,b,c$ contributes four entries. The path on
$a,b,c$ contributes three. The target $syz$ has cost at most
seven by replacing $s$ by $cb^{-1}a$ and using the path, with
word convention $xyz=1$. The three tests concern actual owners.
In particular for density $d$,
$$
 \left|\Phi(H,F,G;1)-d^2\mathbb E_D\left(\sum_s\lambda_D(s)\right)^2\right|
 \le K^{3/4}\big(\|F-d\|_{\Box}+\|G-d\|_{\Box}\big).                \tag{3}
$$
Use (1) twice. The sum inside the square is also
$n^{-1}\sum R_D H$. Its mean is the rectangle density of $H$,
at least $d^4$. Thus (3) gives a lower bound $d^{10}$ less the
displayed error, with no cut assumption on $H$. If all three
shadows have cut error $o(1)$ and the displayed error vanishes
in all orientations,
the squared mean expression $\mathbb E_D(\sum_s\lambda_D(s))^2$
is $d^8+o(1)$. For clarity, in this last assertion one can use
the same estimate (1) after rotation, replacing the test $H$
by $d$ in the unweighted count with only $H$ tested. Then the untested count is
$d^7+o(1)$ by [seven angles §1](seven-angles.md).

For $K=o(n)$ the cost of actual targets is $K/n$, restoring the
missing entry. Restoring any one owner at a missing target gives
the split cube in the corresponding orientation. Noninjective
splits cost $O(1/n)$ by [eight count §3](eight-count.md), for
each of the three choices. These deductions apply also to any
subfamily of the diagrams.

## 3. No cut assumption at positive density

Suppose $d\ge\delta>0$ and put $\kappa=\max(2,K)$. Define the
page entropy statistic (natural logarithms)
$$
 \mathcal I=\mathbb E_D\sum_s\lambda_D(s)\log(n\lambda_D(s)),
             \qquad 0\log 0=0 .
$$
There is a deterministic increasing bound $M=M_\delta(\kappa,\mathcal I_+)$,
which can be taken $\ge100\kappa^2$, such that
$$
 \boxed{\quad \Phi(H,F,G;1)\ge1/M,\qquad
  \log^* M\le\log^*\kappa+O_\delta(1+\mathcal I_+)
                        \le O_\delta(1+\log\kappa).\quad}           \tag{4}
$$
In the last inequality use Jensen for $\log$ with page mass
$b=\mathbb E_D\sum_s\lambda_D(s)\in[\delta^4,1]$ to get
$\mathcal I\le b\log(K/b)$. In particular the statistic may be
kept bounded even if the second moment grows. The lower bound
for (2) includes repeated vertices until the subtraction in §2.

For a row partition $\mathcal P$ with $m$ classes let
$\alpha_I=|I|/n$, $l_I=\lambda_D(I)$, with dependence on $D$
implicit. The potential
$$
                 \mathcal L=\mathbb E_D\sum_I l_I\log(l_I/\alpha_I)
$$
is nondecreasing under refinement and bounded by $\mathcal I$.
Start at one class, when $\mathcal L\ge-1$. Given $\mathcal P$ let
$F_0,G_0$ be the row averages at individual columns or symbols.
Refine to $\mathcal P'$ with corresponding averages $F_1,G_1$ and
cut errors at most $\xi$, to be set in §5. This needs at most
$2/\xi^2+1$ successive binary splits by the sum of the two squared
energies. We require
$$
 \begin{split}
 \mathbb E|F_1-F_0|+\mathbb E|G_1-G_0|&\le\eta,\\
 \mathbb E_D\sum_{\text{high children }I'} l_{I'}&\le\tau,\qquad
 I'\text{ high if } l_{I'}/\alpha_{I'}>2l_I/\alpha_I,
 \end{split}                                                       \tag{5}
$$
where $I$ is the parent of $I'$. Otherwise continue with $\mathcal P'$.
A failure costs either $\eta^2/2$ in squared energies or
$(\log 2-1/2)\tau$ in potential, by the tangent calculation of
[pivot loads (4)](pivot-loads.md). Thus with positive constants
$\eta,\tau$ depending only on $\delta$ this terminates within
$O_\delta(1+\mathcal I_+)$ refinements.

## 4. A normalized two-page experiment

Use the successful step of (5). For each $D$ sample an open path
$y,z$ with mass $R_D(y,z)H(y,z)/n$. Let $x$ be the actual owner of
$y,z$ and let $I$ be its coarse class. The total mass at $I$ for
this $D$ is exactly $l_I$. Discard $l_I<\tau/m$. Sample $s\in I$
with probability $\lambda_D(s)/l_I$ and discard high children of $s$.
The remaining subprobability, averaged over $D$, has mass at least
$\delta^4-2\tau$. Denote integration under it by brackets. Then
$$
 [\,|F_1-F_0|(s,y)\,]\le2\mathbb E|F_1-F_0|,\quad
 [\,|G_1-G_0|(s,z)\,]\le2\mathbb E|G_1-G_0|.                       \tag{6}
$$
Indeed at a fixed path the probability of a retained child $I'$
is at most $2\alpha_{I'}/\alpha_I$, and the errors are constant
on each child. At fixed $I,y$ the path mass over $D$ is at most
$\alpha_I/n$. For each of the $|I|$ possible owners $x$ there is
at most one $z$ and the two free inner letters of the path give
at most $n^2$ choices for $D$, each of mass $n^{-4}$ including the
choice of $y$. The same proof fixes $I,z$. This proves (6).
It is essential that one trims on the refinement of the **second**
page and retains the actual first page for the projection bound.

Take $\tau=\beta=\delta^4/16$, $\eta=\delta^4\beta^2/32$.
The paths on which $F_0(x,y)<\beta$ or $G_0(x,z)<\beta$ have total
mass at most $2\beta$. Indeed each original entry supports at most
$n^2$ choices of the other two letters, and the number of such
entries is at most $2\beta n^2$ by the class averages. On the other
paths the same two coarse values apply at $s$. Thus
$$
       [F_1(s,y)G_1(s,z)]\ge
          \beta^2(\delta^4-2\tau-2\beta)-2\eta
                                      \ge\delta^4\beta^2/2.         \tag{7}
$$

## 5. Returning to the two actual pairs

For each parent $I$ use $U_I(y,z)$ equal to the indicator of an
actual owner in $I$. Set
$$
 w_I(D,s)=\frac{\tau}{m l_I}\,
       1_{\{l_I\ge\tau/m,\ s\in I,\ s\text{ in a retained child}\}}
$$
with value zero at $l_I=0$. These are bounded by one. The bracket
applied to any product on $s,y$ and $s,z$ is $m/\tau$ times the
sum of the corresponding $\Phi(U_I,\cdot,\cdot;w_I)$ over $I$.
In particular the conditional path experiment involves exactly
the separation required by (1).

Take $\xi$ to satisfy
$$
       (4\xi)^{1/4}=\tau\delta^4\beta^2/(16m^2\kappa^{3/4}).
$$
Replacing both factors in (7) by the actual shadows costs at most
$2m^2\kappa^{3/4}(4\xi)^{1/4}/\tau$ by (1). Since the $U_I$ have
disjoint supports, the unweighted count (2) is at least
$\tau\delta^4\beta^2/(4m)$. Each refinement takes $m$ to at most
$m2^{1+2/\xi^2}$ classes, a bounded increase in iterated logarithm
for fixed $\delta$ when tracking $\max(m,\kappa)$. This proves (4)
by using the largest possible class count in the step bound of §3.
It does not use a tetrahedron removal theorem.

## 6. Consequences and limits

For instance if $\log(2+K)=o(\log^* n)$, then $M=n^{o(1)}$.
Indeed $\log^*M=o(\log^*n)$ implies $M<n^\epsilon$ eventually
for every fixed $\epsilon>0$. By §2 at least $n^5/(2M)$ injective
diagrams survive with three actual owners of an originally missing
target. The square bound of [five and seven (2)](five-seven.md)
gives at least $n^3/(4KM^2)$ different targets, all of cost at most
seven in the original table. More generally the same argument
works whenever $M(1+K)=o(n)$. When $K$ stays bounded we recover
positive constant fractions depending on the bound and the density.
For growing $K$ there is no assertion of a constant fraction from
(4). The actual tip pair needed for a fourth entry is not tested
by (2).

[DATA] [Exact path checks](code/check_codex_seven_transfer.py)
verify 144 paired trace identities, 432 signed tests of (1), 18,772
rotated target counts and 89,698 retained conditional pairs in
(6) on orders two through seven. Of 176,645 ordered diagrams passing
the three owner tests, 18,102 had missing targets. These include
coincidences outside the target. No limit statement was tested.
