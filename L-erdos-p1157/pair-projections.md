# Projecting a split off two different pairs of labels

[PROOF, provisional hand proof] This strengthens [pair majority (1)–(2)](pair-majority.md) and avoids the separate equality argument. It uses [comparison components](comparison-components.md) through the separation assertion of pair majority §3. In particular there is no compactness or mixing hypothesis on the host beyond the half regime with quadratic witness count.

## 1. Bound

Write $c$ for the unique real root of
$$
                  2c^3-2c^2+2c-1=0,\qquad
                  0.64779887<c<0.64779888 .                       \tag{1}
$$
The polynomial is strictly increasing. Let $D$ be a symmetric indicator on the labels with $\mathbb E D K_3=o(1)$ in the notation of comparison components. Then
$$
                      \sup_{I,J\subseteq Y}
                     \sum_{i\in I,j\in J}(D(i,j)-c)=o(n^2).       \tag{2}
$$
In particular for **any** sequence $\lambda_n\to0$,
$$
              \limsup_n \Pr[K_3(i,j)\le\lambda_n]\le c/2.         \tag{3}
$$
Use the indicator of the low pairs and [universal switching (11)](universal-switching.md) to reduce to a single cut up to $o(n^2)$ edges. Its two rectangles have total size at most $n^2/2$. For example, for some fixed positive threshold the lower limiting fraction of pairs above it is at least $0.6761$, by diagonalization since $1-c/2>0.6761$. No individual-centre statement follows.

## 2. Selecting the rectangle and the four labels

We detail the small regularity input. Suppose (2) fails by a fixed positive multiple of $n^2$ along a subsequence. There are a fixed $\eta>0$ and, for every small fixed $\epsilon>0$ on further extraction, two sets $I,J$ of limiting positive densities and $d\in[c+\eta,1]$ as follows. In normalized mean over $J$, every conjunction of at most three row tests $D_a$ or $1-D_a$ at indices from $I$ has density within $4\epsilon+o(1)$ of the product of the corresponding $d$ or $1-d$ factors, outside $o(n^h)$ ordered $h$-tuples for $1\le h\le3$. Here $D_a(k)=D(a,k)$. The exceptional mass tends to zero **at fixed** $\epsilon$.

To see this use a bipartite cut limit $W$ of $D$, keeping the two initial sets as marks. One elementary construction starts the partitions with these marks and successively refines to cut errors $1/l$ by splitting on witnessing rectangles. At fixed $l$ the number of splits is bounded by the energy increment $1/l^2$ per split. Order the two sides separately by the nested labels and extract convergent part sizes and block integrals at every fixed depth. The limiting conditional means converge in $L^2$ by orthogonality of increments and bounded energy. With the indicated orderings the step kernels converge in cut norm to their limit $W$ by first using fixed depth and then sending the depth to infinity. Separate orderings only identify the two copies with intervals, and sets are pulled back to the original labels.

The region $W\ge c+2\eta$ has positive measure for sufficiently small $\eta$. Split its values into short intervals, retain a positive part with $|W-d|\le\epsilon/2$ there and choose a positive rectangle where the average of $|W-d|$ is below $\epsilon$. This follows e.g. by approximation by grid conditional expectations. Discard row types with row error over the chosen column set above $\epsilon$ (use a strictly smaller initial average), leaving positive measure. Use grid approximations of the resulting sets with vanishing symmetric differences to define $I,J$. In the tuple intersection averages replace the finite kernel by $W$ at cost $o(1)$ in absolute mean: fix the other rows in each telescoping term and test the cut norm with their product on the column variable and the sign of the error on the free row. The same holds for complements. Pass between the continuous and discrete laws using independent points in the grid cells. For $W$ the product error is at most $3\epsilon$ by the choice of rows. This proves the assertion (the case of a one-point top value allows $d=1$).

Remove negligible vertex sets if necessary and use the cross graph and its reversal for the comparisons. To ensure minimum nonzero degree on both sides, one may first require the column types of $W$ to have mean at least $d/2$ over the retained rows, discarding at most $2\epsilon/d$ of the column set. This only changes the per-row error bound to $\epsilon/(1-2\epsilon/d)$, so take $\epsilon$ small. The cuts then give the claimed degrees outside $o(n)$ atypical vertices. Removing these vertices from both sides costs only $o(n)$ per degree. Equivalently start with $\epsilon/2$ in the selection. We retain all within-rectangle estimates, treating the label parts as the original labels in the transports.

Use the record supply of [pair majority §4](pair-majority.md), which only needs positive density for the initial records. At fixed $t,u$ take rows $i,o$ of that table and their partners $l=M_uT_i t$, $m=M_uT_o t$. All four lie in $I$. Use
$$
        S_i=J\cap D_i\cap D_l,\quad S_o=J\cap D_o\cap D_m,\qquad
        K=S_i\cap S_o.
$$
Write $R_i,R_o$ for the two sets of record columns $j\in J$. The quadruples $(t,u,i,o)$ have the key property that **any three** of $i,l,o,m$ have at most $n$ lifts, by choosing the starting row of one complete pair. Each pair thus has at most $n^2$ lifts.

In the law weighted by $|R_i\cap R_o|$ the total weight is $\Omega(n^5)$ by Cauchy. By the pair estimates above, $|S_i|/|J|=d^2+O(\epsilon)$ off negligible mass. Jensen over each set of rows at $t,u,j$ with a record there gives mean $|K|/|J|\ge d^4-O(\epsilon)$, as in pair majority (8). Thus, for small fixed $\delta>0$ depending on this extraction, there is a family $\Omega_n$ of $\Omega(n^4)$ quadruples with
$$
 |R_i\cap R_o|\ge\delta n,\qquad |K|/|J|\ge d^4-20\epsilon,        \tag{4}
$$
on which every one-, two- and three-label estimate holds. Indeed $(d^2-4\epsilon)^2\ge d^4-8\epsilon$ and discarding the low common loads costs at most $\delta n^5$. No lower bound on $|I|/n, |J|/n$ or the retained mass in terms of $\epsilon$ is needed.

For $\omega\in\Omega_n$ take $U_\omega,V_\omega$ from pair majority (5). They agree in mean on the actual edges with $k\in K$. The $U_\omega$ stay separated from every bounded list depending on $t,u,o$, hence also from every bounded list depending only on $o,m$, since $m$ is determined there. Separation is at some fixed positive radius, and means the fraction within that radius tends to zero. This uses (4) and the quadratic bound through the bad-diagonal argument.

## 3. Three projection facts

Give $\Omega_n$ uniform probability. For definiteness take limits along a free ultrafilter on the subsequence. On the row side use the real Hilbert space obtained by taking all uniformly bounded arrays $r_\omega(x)$, with inner product the limit of their normalized inner products on $\Omega_n\times X$, quotienting by zero length and completing. Use the same construction for $s_\omega(z)$ on the symbol side. All operator estimates below hold first on bounded arrays and extend by continuity. In particular no pointwise representation of an arbitrary element of the completion is required.

For any subtuple $A$ of the four label positions let $\mathcal H_A$ on either side be the closed span of
$$
                    f(\omega)\,u(A(\omega),x)                     \tag{5}
$$
or its symbol analogue, with both factors uniformly bounded arrays. We use the same subscript for the direct sum. This space permits arbitrary bounded scalar dependence on the entire parameter. Every finite sum in (5) has, at any fixed accuracy, a bounded list of approximants depending only on $A$: quantize the scalar coefficients. Hence $(U,V)\notin\mathcal H_{om}$ by separation and Markov. Let $\Pi_A$ denote the orthogonal projection.

**Overlapping label sets.** For two pairs $A,B$ sharing one index we have
$$
               \Pi_A\Pi_B=\Pi_B\Pi_A=\Pi_{A\cap B}.              \tag{6}
$$
The same holds for two different singletons, with empty intersection. To prove this take a generator in $\mathcal H_A$ with $A=(a,b)$ and $B=(a,b')$. For each $a$ take the covariance of $u(a,b,\cdot)$ over **uniform** $b$, and project onto eigenvalues above a fixed $\zeta>0$. There are at most $\|u\|_\infty^2/\zeta$ such directions. They have uniformly bounded representatives: by the eigenvector equation a unit eigenfunction at eigenvalue $\lambda>\zeta$ is bounded by $\|u\|_\infty^2/\lambda$. Thus the projected generator lies in $\mathcal H_a$. The residual pairs against any fixed bounded generator of $\mathcal H_B$ by $O(\sqrt\zeta)$, with a constant depending on the two generators and the density lower bound in (4). Indeed remove the scalar weights by absolute values, dominate the three-label law by a constant times uniform, then use the residual covariance bound at each $a,b'$. As $\zeta\downarrow0$ the projections converge in the Hilbert space by nesting, orthogonality and bounded norm. The limiting remainder is orthogonal to $\mathcal H_B$. This proves (6) by density and adjoints. Omitting $a$ uses only the pair load. We make **no** assertion about two disjoint pairs.

**Moving label sets.** For any $L=L_\omega\subseteq Y$ the operator $M_L$ of pair majority §2 maps the symbol copy of $\mathcal H_A$ to the row copy, and its adjoint does the reverse. To see this on (5), at fixed $A$ the map
$$
         w\longmapsto n^{-1}\sum_{k\in N_F(x)}w(k)u(A,P_k x)
$$
has Hilbert–Schmidt norm bounded by $\|u\|_\infty$. Approximate all its images of $1_{L_\omega}$ simultaneously by finitely many singular modes above a fixed threshold. The left singular vectors have uniformly bounded entries by the singular equation and the threshold. Only their coefficients depend on $\omega$ outside $A$. Let the threshold decrease. The adjoint proof uses $T_k$. Thus the self-adjoint block matrix with off-diagonal entries $M_L,M_L^*$ commutes with every $\Pi_A$.

**Energy.** For $w=(r,s)$ define
$$
 C_L(w)=2\lim\mathbb E_\omega\langle r_\omega,M_{L_\omega}s_\omega\rangle,
 \qquad B_L(w)=\lim\mathbb E_\omega\frac{|L_\omega|}{2n}
                  (\|r_\omega\|_2^2+\|s_\omega\|_2^2).             \tag{7}
$$
Both extend as continuous quadratic forms. They are additive on disjoint label sets, with $|C_L|\le B_L$ because the cuts of $F,H$ make $B_L$ equal to the sum of the two squared terms on actual $L$-edges, in units of $n^2$. The cuts are uniform even for moving $L$ at bounded entries. The operator for $B_L$ commutes with every $\Pi_A$ by scalar multiplication in (5). Therefore equality $C_K=B_K$ is preserved by $\Pi_A$ and $1-\Pi_A$: the nonnegative difference splits into the sum of the two projected differences. Finally
$$
           w\perp\mathcal H_A,\quad L=L(A)
                         \quad\Longrightarrow\quad C_L(w)=0.      \tag{8}
$$
For such $L$, $M_L$ has Hilbert–Schmidt norm at most one at each $A$, so its image on **all** bounded arrays belongs to $\mathcal H_A$ by the same uniform singular approximation, now using the matrix with entries in $\{0,1\}$ in kernel scale. This proves (8) by continuity.

## 4. Paying for the omitted labels

By (5) of pair majority, $w_0=(U,V)$ satisfies $C_K(w_0)=B_K(w_0)$. Project off $\mathcal H_{om}$ and call the nonzero remainder $w_1$. It still satisfies the equality. For some $a\in\{i,l\}, b\in\{o,m\}$,
$$
                        w=(1-\Pi_{ab})w_1\ne0 .
$$
Otherwise (6) on the two reference choices gives $w_1\in\mathcal H_i\cap\mathcal H_l=\mathcal H_{\varnothing}\subseteq\mathcal H_{om}$. By (6) again $\Pi_{ab}$ commutes with $\Pi_{om}$, so $w$ is orthogonal to both spaces. Normalize to $\|w\|^2=2$. All these steps preserve equality on $K$.

Take the two label sets
$$
     H_0=J\cap D_o\cap D_m,\qquad L=J\cap D_a^c\cap D_b .
$$
By (8), $C_{H_0}=C_L=0$ on $w$. We have $K\subseteq H_0\setminus L$. Additivity and the capacity bound in (7) now give
$$
 \begin{split}
   B_K=C_K
       &=-C_{H_0\setminus(K\cup L)}+ C_{L\setminus H_0}\\
       &\le B_{H_0}-B_K-B_{H_0\cap L}+B_L-B_{H_0\cap L}.
 \end{split}                                                     \tag{9}
$$
With $\rho=\lim |J|/n>0$, the four quantities $B_K,B_{H_0},B_L,B_{H_0\cap L}$ divided by $\rho$ are respectively at least $d^4-20\epsilon$, and within $4\epsilon$ of $d^2,(1-d)d,(1-d)d^2$ for the last three. This uses the uniform estimates on the retained quadruples and the normalization of $w$, so the errors have absolute constants even when $\rho$ or the retained mass is tiny. Therefore
$$
            2d^4\le d-2(1-d)d^2+56\epsilon .                     \tag{10}
$$
For $d\ge c+\eta$ this is impossible at sufficiently small fixed $\epsilon$ by (1). This proves (2).

The proof uses the freedom to choose the omitted-label test after projecting off a crossing pair. It would be invalid to assume independence of all four labels in the original records. Only the lower bound on $|K|$ uses all four, and comes from a second moment.

## 5. Removing all six pair projections

[Strengthening] In fact (2)–(3) hold with $c$ replaced by $c_1$, where
$$
          6c_1^4-6c_1^2+4c_1-1=0,\qquad
                  0.59084025<c_1<0.59084026 .                     \tag{11}
$$
This is the unique root on $[1/2,1]$ since the derivative is positive and increasing there. We give the changes. Run §2 for $d\ge c_1+\eta$ with arbitrarily small fixed $\epsilon$. In the rectangle selection retain the row-wise estimate on the limit profile. More explicitly write $P_n$ for the grid averages of $W$. Then $D-P_n$ has cut norm $o(1)$ in normalized units on $I\times J$, and after removing $o(n)$ rows
$$
                \mathbb E_{k\in J}|P_n(a,k)-d|\le 3\epsilon
                            \qquad(a\in I).                       \tag{12}
$$
Indeed $P_n\to W$ in $L^1$ by approximation by rectangles, and the original row errors there were below $2\epsilon$ after restricting columns. All the preceding choices work with this addition. We continue to write $\rho=\lim|J|/n>0$.

For a pair of positions $a,b$ let $L=J\cap D_a\cap D_b$ and write $p,q$ for the two remaining positions. For $w\in\mathcal H_{ab}$ put $\mathcal E_L(w)=B_L(w)-C_L(w)$. The essential observation is
$$
  \mathcal E_K(w)\ \ge\ (2d-1)\mathcal E_L(w)
                          -12\epsilon\rho\|w\|^2 .                \tag{13}
$$
First take a finite sum of the generators of this space in both entries. The energy is the integral of $|r_\omega(x)-s_\omega(z)|^2$ on the indicated edges. For one remaining position, say $p$, we have
$$
 \mathcal E_{L\cap D_p}(w)
   =\lim\mathbb E_\omega n^{-2}
      \sum_{(x,k,z)\in E,\ k\in L}P_n(p,k)|r_\omega(x)-s_\omega(z)|^2.
$$
To justify the replacement expand the square. For each of its finitely many terms the outside scalar coefficient is bounded and may see the whole tuple. For fixed $a,b$ the test in $k$ after summing over the real matching depends only on $a,b,k$ and is bounded. Take the absolute error of the sum in $k$ before integrating the scalar, then use the triple load on $a,b,p$ and the cut bound on $D-P_n$. This costs $o(1)$ at each fixed approximation. Now (12) allows the lower bound $d\mathcal E_L(w)-6\epsilon\rho\|w\|^2$: at every $k$, the squared difference integrated over its actual matching in units of $n$ is at most twice the sum of the two vector norms squared. This bound does not depend on the complexity or the sup norms of the finite expansion. Repeat for $q$ and use
$1_{D_p}1_{D_q}\ge 1_{D_p}+1_{D_q}-1$ on $L$. This proves (13), which passes by continuity to the closed space. The triple load would not suffice for replacing both missing factors simultaneously.

Every vector in $\mathcal H_{ab}$ with zero $K$-energy lies in $\mathcal H_{\varnothing}$. Indeed subtract its projection onto $\mathcal H_a$. The residual still lies in $\mathcal H_{ab}$ and has zero $K$-energy. If it is nonzero, normalize its squared norm to two. Since $C_{J\cap D_a}=0$ by (8), it satisfies
$$
 \mathcal E_L\ge 2B_L-B_{J\cap D_a}
                   \ge \rho(2d^2-d-12\epsilon).
$$
For sufficiently small fixed $\epsilon$ this contradicts (13), since $d$ is bounded above $1/2$. Consequently the vector belongs to $\mathcal H_a$, and by the same argument to $\mathcal H_b$. Use (6) on the singletons.

Apply this conclusion to each $\Pi_{ab}w_0$. Each equals $\Pi_{\varnothing}w_0$ by nesting. Thus after subtracting the empty-index projection, the same nonzero vector is perpendicular to **all six** pair spaces. It is nonzero by separation, and still has zero $K$-energy. Normalize again to squared norm two.

## 6. A quadratic test in the number of missing labels

At each $k\in J$ let $j$ count the missing factors among $D_i,D_l,D_o,D_m$. Write $C_j,B_j$ for the forms (7) on that event for the last vector of §5. In particular $C_0=B_0=B_K$. For every polynomial $f$ of degree at most two,
$$
                           \sum_{j=0}^4 f(j) C_j=0.               \tag{14}
$$
Indeed expand into singletons and pairs and use (8). Take $f(j)=(j-2)(j-3)/2$ with values $3,1,0,0,1$. Then $3B_0\le B_1+B_4$. If $A_h$ sums $B$ on all intersections of $h$ positive factors within $J$, then $A_0=\rho$, $B_1=A_3-4B_0$, and $B_4=A_0-A_1+A_2-A_3+B_0$. Thus the third-order terms cancel and
$$
             6 B_K\le A_0-A_1+A_2,\qquad
             6(d^4-20\epsilon)\le 1-4d+6d^2+40\epsilon.          \tag{15}
$$
At $d\ge c_1+\eta$ this is impossible for sufficiently small $\epsilon$. This proves the strengthening. In particular at some fixed positive threshold the lower limiting proportion of good label pairs is at least $0.70457$.

Section 4 was retained because it needs only the basic projections, without (12)–(13). Neither argument requires a fixed rate in a cut approximation relative to the subsequent triangle-removal constant.
