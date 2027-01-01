# Comparing a crossed shadow to the profiles on the opposite matching

[PROOF, provisional hand proof] This is an independent-cell calculation. It uses no angular flip, half-density assumption, box inverse or repeated-entry bound. The positive-count application uses the projection lift in [five crosses §1](five-crosses.md). That earlier result also implies the existence part of [Latin three links §1](latin-three-links.md) by dropping two tests. The latter proof uses only ordinary graph removal.

## 1. The finite estimate

Let $A$ be a partial Latin table on $X,Y,Z$ of size $n$ per part. Give each cell mass $1/n^2$. Letters $B,C,D$ denote real matrices bounded by one on $XY,XZ,YZ$, respectively, regardless of occupancy. Use probability norms on each full axis. Write $\lambda_i(U)$ for the singular values of $U/n$ on a square board, or of $U/\sqrt{mn}$ on an $m$ by $n$ board, with zero padding. Write $B_U(k)=\sum_{i\le k}\lambda_i(U)^2$.

For an arbitrary $R$ on $XY$ use the two roles
$$
                  e=(p,b,t),\qquad f=(x,s,z) .
$$
Let $T_b t=p$ and $N_z s=x$ in the two partial matchings of $A$. Define the following matrix for each $z$, with missing columns zero,
$$
                   Q_z(t,s)=C(N_z s,t)D(s,t).                  \tag{1}
$$
In the product integral
$$
 I=\int R(p,s) C(x,t) D(s,t) \,
       u(e,z) v(f,b)\,d\mu(e)d\mu(f)
$$
the two additional factors are arbitrary of modulus at most one. In particular they can carry the other three crosses $C(p,z), B(x,b), D(b,z)$, an arbitrary mark on each cell and any selector on $b,z$. The first two masks can even use different functions of $b,z$. Then
$$
 |I|\le\mathbb E_z \sum_i \lambda_i(R)\lambda_i(Q_z).            \tag{2}
$$
The mean absolute value of the **conditional integral at fixed $b,z$**, in denominator $n^2$, obeys the same bound.

Indeed, at fixed $b,z$ the free variables are $t,s$. The first matrix on them is $R(T_b t,s)$ extended by zero, with the two masks acting by row and column multiplication. Its singular values are at most those of $R$ term by term, by composition with contractions. The other matrix is (1). For completeness, on expanding two singular decompositions the absolute trace pairing is bounded by the sum of products of singular values with weights $|\langle a_i,c_j\rangle\langle b_i,d_j\rangle|$ from the left and right singular bases. The weights have row and column sums at most one by Cauchy. On any initial rectangle of indices their sum is at most the shorter side, attained by the diagonal. Summing over levels of both decreasing lists gives (2). The bound remains true with $R$ restricted to rows active at $b$ and columns active at $z$ inside the double mean. All denominators are ambient ones.

## 2. A comparison using only three board spectra

Write $J(t;(x,s))=C(x,t)D(s,t)$ on the full product. With $k,l\ge0$ put $\Delta_U(k)^2=\sum_{i>k}\lambda_i(U)^2$. We have
$$
\begin{split}
 \mathbb E_z\sum_i\lambda_i(R)\lambda_i(Q_z)
 &\le \sqrt{B_R(k)B_J(k)}+\|R\|_2\Delta_J(k)
 ,\\
 \Delta_J(kl)&\le\Delta_C(k)+\Delta_D(l).                       \tag{3}
\end{split}
$$
For the first bound, decompose $J$ at rank $k$ **before** selecting columns. For either piece $U$ its restrictions $U_z$ as in (1) satisfy
$$
                   \mathbb E_z\|U_z\|_2^2\le\|U\|_2^2,
$$
because $(x,s)$ determines at most one $z$. The singular pairing with a fixed nonnegative decreasing list is subadditive. Indeed by the trace argument it is the supremum of trace pairings over the two free singular bases, with the aligned bases attaining the supremum. The head restrictions have rank at most $k$. Apply Cauchy to each sum and then to the average in $z$. This proves the first inequality without identifying the spectrum of the restricted head with the leading singular values of the restriction.

For the second bound take the rank $k,l$ truncations $C_0,D_0$. Approximate $J$ by $C_0(x,t)D_0(s,t)$, of rank at most $kl$ by expanding both decompositions. Its error is the sum of $(C-C_0)D$ and $C_0(D-D_0)$. At fixed $t$ the two column variables $x,s$ are independent. The column of $C_0$ has probability norm at most one by orthogonal projection, and so does the column of $D$. This proves the claim by least squared error of singular truncation. No entrywise bound on a truncated matrix is needed.

In (2) there is also a second choice of the conditioning. Interchange the two roles and $X,Y$. Explicitly use the transpose $R^\top$, first role $(s,x,z)$ and second role $(b,p,t)$ on $Y,X,Z$. The new fixed coordinates are $x,t$ and the new profile is
$$
                 \widetilde Q_t(z,p)=D(M_t p,z) C(p,z),
                     \qquad M_t p=b .
$$
The alternative applies to separate role marks and the other three ordinary cross factors, with any joint selector that separates at these new fixed coordinates. For the other direction of the $XY$ cross just swap the original roles.

## 3. Completing all crosses

Let $F,G,H$ be the $XY,XZ,YZ$ shadows of $A$ with $|A|\ge\delta n^2$. One can also enlarge $F$ to any indicator containing the first shadow. Take $C=G,D=H$. Let $P$ be a $[0,1]$-valued predictor of $F$, approximable in probability $L^2$ to each fixed accuracy by rectangular steps of bounded complexity, with $\|F-P\|_{\rm cut}=o(1)$. Write $R=F-P$. These assumptions are available after subselection by [six at density §2](six-at-density.md). Define
$$
 \gamma_F=\min\left(\mathbb E_z\sum_i\lambda_i(R)\lambda_i(Q_z),
                  \mathbb E_t\sum_i\lambda_i(R)\lambda_i(\widetilde Q_t)\right).
$$
For any fixed $h$ draw $h$ roles from $\mu$ and test all $6\binom h2$ crosses, one in each direction per plane per pair. With arbitrary separate unit-bounded role factors, the cost of replacing **all** $F$ tests by $P$ is at most
$$
                              h(h-1)\gamma_F.                    \tag{4}
$$
Indeed telescope the $F$ tests one at a time. Freeze all but the two roles in a changed test. All factors involving a frozen role become constant or separate restrictions. The two other planes are still actual. The opposite $XY$ position, whether predicted or actual, is a unary at either of the conditionings in §§1–2. The masses of the frozen roles are at most one. For a joint mark on the entire list of one coordinate use the conditioning leaving at most one of those two coordinates free and its own cost instead of the minimum. The first conditioning works for $Y,Z$, the second for $X,Z$.

If $\gamma_F=o(1)$ then the unmarked count has a positive lower limit in the $n^{2h}$ denominator. In fact (4) compares it with precisely the positive main term of [six at density §2](six-at-density.md). There the proof takes a positive set of common-symbol stars with both predictor values large per pair and applies [five crosses §1](five-crosses.md) to their face projections. Its lower bound precedes the comparison (4). No small count hypothesis is needed. For the actual three shadows, if $A$ lies in a possibly larger host with $o(n^3)$ unordered witnesses, all prescriptions of the bits then have positive density, with zeros missing even in that host, by [five crosses §3](five-crosses.md). These are assertions on independent roles only.

A sufficient test using just the board spectra is the existence of positive integers $k,l$ depending on $n$ such that
$$
 \Delta_G(k)+\Delta_H(l)=o(1),\qquad
 \lim_{j\to\infty}\limsup_n ( B_F(kl)-B_F(j) )_+=0 .             \tag{5}
$$
Indeed for a rank at most $kl$ left projection $\Pi$ adjoin the first $j$ left singular vectors of $P$, obtaining $\Pi'$. Then
$$
 \|\Pi R\|_2^2\le\|\Pi'R\|_2^2
   \le B_F(kl+j)-B_P(j)+2\Delta_P(j)+o_j(1).
$$
To see the last step use $\Pi'F=\Pi'P+\Pi'R$, testing the first $j$ terms of $P$ against $R$ by nuclear norm times $\lambda_1(R)=o(1)$ and the rest by Cauchy. The operator bound follows from the cut by truncating unit singular vectors, or [Latin three links §4](latin-three-links.md). For fixed $j$, $B_P(j)=B_F(j)+o_j(1)$ by singular value perturbation. To bound the extra $j$ terms use $B_F(kl+j)-B_F(2j)\le (B_F(kl)-B_F(j))_+$ by decreasing increments. Also $\lim_{j\to\infty}\limsup_n\Delta_P(j)=0$ by step approximation. Take the supremum over $\Pi$, then the two limits. This proves $B_R(kl)=o(1)$ and (3) finishes.

Equivalently for a sufficient test, at each fixed $\epsilon>0$ take the least positive ranks $k_G(\epsilon),k_H(\epsilon)$ with tails at most $\epsilon$. Use the second condition of (5) at their product for each such accuracy and then diagonalize. One can instead use the effective rank of $J$ at that accuracy. Its squared singular values are the eigenvalues of the row Gram kernel
$$
         (\mathbb E_x G(x,t)G(x,t'))(\mathbb E_s H(s,t)H(s,t'))
$$
acting with normalized measure on $Z$. Thus (5) can be checked without any label permutations. The matching-specific (2) also detects mismatches in the other spectral direction.

## 4. Simultaneous necessities

Suppose a fixed $h$-role all-cross count tends to zero. On a common subsequence take predictors on the three planes. Then in **each** order and at **both** conditionings the sum in (2) for the corresponding residual stays bounded below. For instance at the first conditioning, for some $c>0$ a fraction at least $c$ of labels $z$ satisfy
$$
                        \sum_i\lambda_i(R)\lambda_i(Q_z)\ge c .
$$
This follows by (4) and the upper bound one. For each such $z$, defining $a_i=\lambda_i(R)^2$, $b_i=\lambda_i(Q_z)^2$, Cauchy gives
$$
                   \sum_i\min(a_i,b_i)\ge c^2/2.                 \tag{6}
$$
Indeed $\sum\max(a_i,b_i)\le2$. Any fixed number of initial indices costs $o(1)$ in (6). In particular one needs substantial overlapping squared mass, even if it is spread over many different rank intervals.

There is a coordinatewise improvement in the choice of labels. On the active matching at $z$ give column $s$ the weight
$$
  \left(\sum_i\lambda_i(R)\lambda_i(Q_z)\right)
                \quad\text{at }f=(N_zs,s,z).
$$
For the other conditioning, and for each plane, assign its analogous cost to the cell on the conditioning matching. For a vanishing all-cross count **each** of these six functions stays bounded away from zero in probability on $\mu$. If one has a positive mass of cells with cost tending to zero, take them as a smaller table $A'$ of roles, keeping all original shadows and predictors as cross tests. The proof of positivity with the predictor still works, since the two other planes contain the shadows of $A'$. In (2) keep the original matrices and simply restrict the roles by masks. On every matching with any retained cell that cost is small, proving a contradiction. Thus for every fixed loss one can enforce all six overlap bounds simultaneously outside that loss of actual cells. The matrices in these assertions are those of the original table.

The rank test also has a hereditary version. Failure forces, for each plane $F$, constants $\epsilon,c>0$ such that along the vanishing subsequence
$$
 \liminf_n B_R(k_G(\epsilon)k_H(\epsilon))\ge c .
$$
This follows directly from (3) and (4), choosing $2\epsilon$ below half the strictly positive lower bound for the cost. The two other shadows may instead be taken on any given dense submark of $A$, since failure persists after that restriction and $F$ still contains its projection. The constants can be chosen uniformly over submarks of any fixed density floor by taking a contrary sequence. The predictor of $F$ stays unchanged.

## 5. All three raw label tests can fail in (5)

Here is a sequence illustrating a distinction from the sufficient tests of [independent crosses §2](independent-crosses.md) and [six at density §1](six-at-density.md). Take binary vector spaces $V_i$ of even dimensions with orders $m_1=m_2=m$, $m_3=m^3$, $m\to\infty$, and let $V=\prod_i V_i$ have order $n$. On each factor take $q_i$ to be the sum of products on disjoint consecutive pairs of bits and put $a_i=(1+(-1)^{q_i})/2$. Each mean is $(1+m_i^{-1/2})/2$ by the two-bit sum. The matrix $(-1)^{q_i(u+v)}$ has orthogonal rows by nondegeneracy of the polar form.

In the table $z=x+y$ keep exactly the cells with
$$
                       a_1(x_1)a_2(y_2)a_3(z_3)=1 .
$$
Their density tends to $1/8$. The first projection is
$$
           F(x,y)=a_1(x_1)a_2(y_2)a_3(x_3+y_3).
$$
Use $P=a_1(x_1)a_2(y_2)/2$. The residual is a rank-one tensor in the first two factors times a signed flat spectrum in the third. Its $m_3$ nonzero singular values equal $\sqrt{\mathbb E a_1\,\mathbb E a_2}/(2\sqrt{m_3})$. The two other projections have ranks at most $m_2,m_1$, respectively, by the corresponding permutations. Thus $k=l=m$ in (3) gives error $O(m^{-1/2})$ per replacement. Equivalently (5) holds, since the rank-one predictor can cost only one index and $m^2/m^3\to0$. This example has $T_h$ bounded below at every fixed $h$.

However in each order the actual residual $R$ has independent-label fourth power bounded below, even using just the restricted table. To see it for $F$, at fixed labels $z,w$ and in the domain of the two matchings the product is
$$
        R(x,y)R(y+w,x+z)
         =\tfrac14(-1)^{q_3(x_3+y_3)+q_3(x_3+y_3+w_3+z_3)} .
$$
The four unary indicators are all one by the two domain restrictions. The exponent is affine in $x,y$ and hence the sign separates. The domain is a rectangle, the two side densities each equal to $\mathbb E a_1\,\mathbb E a_2$ whenever $a_3(z_3)=a_3(w_3)=1$. Its box fourth power is $4^{-4}(\mathbb E a_1\,\mathbb E a_2)^4$ there. Permuting axes gives the other two assertions. In particular these residuals are cut-small but the small independent-label moment assumption fails on every plane.

For the repeated-rectangle test, each occupied rectangle of the full binary table has the same ordered entries after simultaneous translation of both inputs by any $v\in V$. A positive fraction of choices of rectangle and translation leave **both** rectangles occupied in the restriction. On factor 1 ask that $x_1,x_1',x_1+v_1,x_1'+v_1$ all lie in the first support. Its probability is at least $(\mathbb E a_1)^4$ by two Cauchy applications to autocorrelations. Factor 2 is the column version. On factor 3 the four labels form a uniform parallelogram, untouched by translation, giving at least $(\mathbb E a_3)^4$. This works in all three orders. Hence there are $\Omega(n^5)$ pairs, forcing the multiplicity cutoff of six at density (1) to be of order at least $n$ since multiplicities are at most $n$. The corresponding spectral-tail condition fails by the displayed flat spectra and rank-one perturbation. These comparisons concern the stated sufficient tests. The example is abelian and is not an obstruction to group counting methods.

For negative and positive tests on the same actual root see [three root tests](three-root-tests.md).
