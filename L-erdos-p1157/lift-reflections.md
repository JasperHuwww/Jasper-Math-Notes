# Conditional degrees in a partial Latin lift

**Update, 2026-12-30.** Simultaneous saturation with all three conditional variances zero occurs over every sequence of growing Latin bases. The positive-variance question remains separate. See [three stars](three-stars.md).

[PROOF, provisional hand proof] The three pivot conditions give two different estimates for the same signed product. Their difference acts on the vector of internal degrees at a single actual vertex. We use [triangle lift cap (2)](triangle-lift-cap.md) only on the part opposite this vertex.

## 1. Statement

Use parts $X,Y,Z$ each of size $n=mb$ and a full base $B$ of order $m$, with fibres $X_i,Y_j,Z_s$ all of size $b$. Only actual triples over $s=B(i,j)$ are allowed. The partial Latin tables above the individual cells are arbitrary. Assume density tending to half and $o(n^3)$ ordered occupied squares, including repetitions, in **each** of the three orientations. Let $F,G,H$ be the occupied-pair indicators on $XY,YZ,XZ$ respectively, with signs $f,g,h$ obtained by doubling and subtracting one.

Fix the part $Y$. Assume the following discrepancy tends to zero, uniformly in actual sets $R\subset X,S\subset Z$:
$$
              \mathbb E_{i,s}\left|
                 \mathbb E_{X_i,Z_s} 1_R(x)1_S(z)h(x,z)\right|=o(1).
                                                                  \tag{1}
$$
This follows if the base has (L) with $Y$ as label by [triangle lift cap §§1–5](triangle-lift-cap.md). For $y\in Y_j$ write
$$
          d_i(y)=\mathbb E_{X_i} F(x,y)
                =\mathbb E_{Z_{B(i,j)}} G(y,z),\qquad r_i(y)=2d_i(y)-1.
$$
The equality holds because both quantities count the actual triples at this column over one base cell. We have $\mathbb E_i d_i(y)=1/2+o_{L^1(y)}(1)$ by the global cut estimate of [half cap §1](half-cap.md).

For fixed $j,i$ define a permutation of the base rows
$$
     R_i^j(k)=i',\qquad B(k,l)=B(i,j),\qquad B(i',j)=B(i,l).      \tag{2}
$$
Indeed $k\mapsto l\mapsto B(i,l)\mapsto i'$ are bijections. Then
$$
         \mathbb E_{y,i,k} d_i(y)
                   |d_k(y)-d_{R_i^j(k)}(y)|=o(1),\qquad y\in Y_j.
                                                                  \tag{3}
$$
Here $i,k$ are independent uniform base rows. The errors in this note are in mean over the base cells.

If the base group has **odd order**, in any isotopic presentation, (1) implies
$$
                    \mathbb E_{y,i}|d_i(y)-1/2|=o(1).             \tag{4}
$$
This strengthens (1) to an individual degree conclusion on a different pair of parts. For instance one may test $f$ against an arbitrary bounded function of $(i,y)$, allowing a different column restriction in every base cell. A corresponding statement holds on $YZ$. When (L) holds in all orientations, all three vertex degrees in a uniform base cell are concentrated, in normalized mean over the corresponding fibres. There is no claim of a separate cut bound inside each base cell. Odd-order groups with (L) include those of class at most two by [adjacent transfer](adjacent-transfer.md), and those of class at most three subject to [third circuit review](third-circuit-review.md). Odd order alone is used only for the deduction from (1), with (1) still required.

## 2. Two angular comparisons

Use independent uniform $i,j,l$ with $s=B(i,j), t=B(i,l), k$ as in (2). Let $y$ be uniform in $Y_j$. Choose any submark $C$ of the actual triples. Define a measure of mass at most one by
$$
     \int a\,d\mu=\frac1b\sum_{x\in X_i,\,z\in Z_s}
                       1_C(x,y,z)a(x,z),\qquad c=\int 1\,d\mu .
$$
It depends on $i,j,y$, independently of $l$. Its two marginal densities relative to their fibres are zero or one by linearity. Write
$$
             K_l(x,z)=\mathbb E_{v\in Y_l} f(x,v)g(v,z).
$$
We will prove both estimates
$$
       \int K_l\,d\mu = - c r_k(y)+o_{L^1}(1)
                       = - c r_{i'}(y)+o_{L^1}(1) .                \tag{5}
$$
The two errors refer to the full average over $i,j,l,y$. For the full submark $c=d_i(y)$ and (5) gives (3) since $l\leftrightarrow k$ is bijective. Restrictions in $C$ may be arbitrary, with the same restriction for all $l$.

At each pivot the two cross signs are opposite except on $o(n^3)$ matched pairs. Indeed the error of double presence is part of the hypothesis, and the total signed sum over angles is negligible by the half-density cut estimate applied to the incident rectangle of each pivot. Thus double absence also has negligible mass.

Match the chosen actual edge at $z$ with a second edge whose $Y$-vertex $v$ is in $Y_l$. Its $X$-vertex $u$ then lies in $X_k$. Summing the two crossed signs using the two parametrizations of the second edge gives
$$
   \int\left(\mathbb E_{v\in Y_l}G(v,z) f(x,v)
          +\mathbb E_{u\in X_k} H(u,z) f(u,y)\right)d\mu=o_{L^1}(1).
                                                                  \tag{6}
$$
For the pivot $x$ use $v\in Y_l$ or its mate $w\in Z_t$ to get
$$
   \int\left(\mathbb E_{v\in Y_l}F(x,v)g(v,z)
          +\mathbb E_{w\in Z_t} H(x,w)g(y,w)\right)d\mu=o_{L^1}(1).
                                                                  \tag{7}
$$
All three base choices and the three internal choices use the full denominator $n^3$. Thus a restriction to selected first edges does not enlarge the total error.

## 3. Replacing the terms

For each fixed actual $y$, functions on $X$ or $Z$ depending on $y$ may be used in (1). Bounded signed functions cost a factor at most four by layer cake. An arbitrary sign depending on the pair of base vertices is also permitted outside the internal average.

In (6) replace $H(u,z)$ by $1/2$. For fixed $y$ the map $(i,l)\mapsto(k,s)$ is bijective. The test on $X_k$ is $f(u,y)$, and the test on $Z_s$ is the $z$-marginal density of $\mu$. This is a single function on $Z$ since $s$ determines $i$ at $j$. Thus the replacement has $o(1)$ error in the required absolute mean. Similarly in (7) the map $(i,l)\mapsto(i,t)$ is bijective and the tests are the $x$-marginal density and $g(y,w)$. The resulting terms are $c r_k(y)/2$ and $c r_{i'}(y)/2$.

Twice the first integrands in (6),(7) give $K_l$ plus the mean of $f(x,v)$ or $g(v,z)$ over $v$. The latter means can be written
$$
      \mathbb E_{w\in Z_t} h(x,w),\qquad
      \mathbb E_{u\in X_k} h(u,z)
$$
respectively, by counting the two ends of the same matching. Both integrate to $o_{L^1}(1)$ by exactly the same two applications of (1) with a constant on the free end. This proves (5). No test depending on both a free internal coordinate and the opposite base vertex is needed in (1).

## 4. A reflection lemma

Here is a finite estimate on a set $I$ with permutations $R_i$ satisfying
$$
          R_i R_k=R_{R_i(k)}R_i,\qquad
                  R_i(k)\text{ uniform for uniform }i
                                 \text{ at each fixed }k .        \tag{8}
$$
In the group table $B(i,j)=ij$, (2) reads $R_i(k)=ik^{-1}i$, independent of $j$. The first identity follows by multiplication. For the second, $ik^{-1}i=(ik^{-1})^2 k$, and squaring is bijective in a group of odd order by taking the power $(|G|+1)/2$. Independent permutations of the three base alphabets leave the assertion unchanged. Permuting roles in a group table again gives a group table up to such bijections, using inversion and, as needed, the opposite group.

For $d:I\to[0,1]$ put $r=2d-1$, $m_0=\mathbb E r$, $t_0=\mathbb E r^2$ and
$$
               \eta=\mathbb E_{i,k}d_i |r_k-r_{R_i(k)}|.
$$
Then
$$
              t_0|t_0-m_0|\le 10(\sqrt\eta+\sqrt{|m_0|}).         \tag{9}
$$
Indeed $c_i=\mathbb E_k r_{R_i(k)} r_k$ has mean $m_0^2$ by (8). Since $r_i=2d_i-1$ and $2\mathbb E d=1+m_0$,
$$
 \begin{split}
 \mathbb E_{i,k}|r_{R_i(k)}-r_i r_k|^2
   &=(1+t_0)t_0-4\mathbb E_i d_i c_i+2m_0^2\\
   &=(t_0-1-2m_0)t_0+2m_0^2+
                         2\mathbb E_{i,k}d_i |r_{R_i(k)}-r_k|^2\\
   &\le 4|m_0|+4\eta .
 \end{split}
$$

Apply this estimate to the two expressions for $r_{R_i R_k(a')}$ with $i,k,a'$ independent uniform. On the left of (8) two substitutions approximate $r_i r_k r_{a'}$. On the right three substitutions approximate $r_i^2 r_k r_{a'}$. Each uses the preceding $L^2$ error since the arguments of every substitution are independent uniform, including $(R_i(k),R_i(a'))$ by conditioning on $i$. All remaining factors are bounded by one. The distance between the two products is
$$
             t_0\|r_i(1-r_i)\|_2\ge t_0|m_0-t_0|.
$$
This proves (9). In (3) the mean of $\eta$ over actual $y$ is $o(1)$ and the mean of $|m_0|$ is $o(1)$. Thus the mean of $t_0^2$ is $o(1)$, proving (4). A binary elementary abelian group has $R_i(k)=k$ identically, so (3) alone cannot prove (4) there.

## 5. A variance estimate from two pivots

Now allow **any** Latin base. Put $T_y=\mathbb E_i r_i(y)^2$, $\tau=\mathbb E_y T_y$. We prove
$$
      \mathbb E_j \sup_{|a|\le1}\mathbb E_i
              \left|\mathbb E_{y\in Y_j}a(y)r_i(y)\right|=o(1)
                                                                  \tag{10}
$$
implies
$$
               \mathbb E_y(T_y+\tau-1)_+=o(1).
                                                                  \tag{11}
$$
In this section it suffices to have density tending to half and subcubic counts at $Z$ and **either** $X$ or $Y$. We do not assume (1). Condition (10) follows from [triangle lift cap (2)](triangle-lift-cap.md) with $Z$ as label. In fact for each $j$ choose the maximizing function on its own fibre, then combine the choices to one actual column test. Signed functions follow by layer cake. Equally one can use the relative cut on $YZ$ by reindexing at $j$.

In particular $\tau\le1/2+o(1)$. The dependence on $\tau$ inside the positive part also rules out concentration of all positive variance on a small but fixed positive density of almost binary profiles.

To prove this fix any function $0\le w(y)\le1$ with $\alpha=\mathbb E w$. In the following notation
$$
   \int_{\mathcal T} A=\frac1{n^2}\sum_{(x,y,z)\text{ actual}}A(x,y,z).
$$
Independently draw $v$ uniformly in $Y$. The base indices of $x,y,z,v$ are $i,j,s,l$. In particular $k$ is the unique base row with $B(k,l)=s$. We need
$$
  \int_{\mathcal T}\mathbb E_v w(y)r_k(y)f(x,v)g(v,z)
                   =-\tfrac12\mathbb E_y w(y)T_y+o(1).           \tag{12}
$$
Under (1) this follows directly from (5). For the two-pivot proof apply (6) alone with the full submark and test against $w(y)r_k(y)$. The second term becomes
$$
          \mathbb E_{u,y,z} w(y)r_{\pi_X(u)}(y) f(u,y)H(u,z)G(y,z),
$$
where $\pi_X(u)$ is the base row of $u$. Indeed for fixed $j$ the pair $(k,s)$ is uniform and independent. If the second pivot is $Y$, replace $H$ by half by global cut at fixed $y$. Then average $G$ at $y$, giving $1/2+o_{L^1(y)}(1)$ by the global $XY$ degrees. If the second pivot is $X$, replace $G$ at fixed $u$ then use the global row degrees on $H$. Either way this term equals $\mathbb E w T_y/4+o(1)$.

Twice the first term of (6) gives the left side of (12) plus an error from using $1$ in place of $g$. Its absolute value is at most
$$
   \mathbb E_{x,j,k}\left|\mathbb E_{y\in Y_j}
                    w(y) F(x,y) r_k(y)\right|=o(1)
$$
by (10). Indeed for fixed $x,j$, the index $k$ is determined by $l$ and runs through all rows, independently of the internal choice of $y$. This proves (12).

Replace just $f(x,v)$ by $f_0(x,v)=f(x,v)-r_i(v)$. The cost from $r_i(v)g(v,z)$ is at most
$$
  \mathbb E_{z,l,i}\left|\mathbb E_{v\in Y_l} g(v,z)r_i(v)\right|=o(1).
$$
This time fix $z,l,j$ and use that $k$ is fixed by $z,l$ while $i$ runs bijectively as $j$ varies. There are at most $b$ triples for each $z,j$. Apply (10).

By Cauchy and $g^2=1$ the absolute value of this new integral is at most the geometric mean of
$$
   \int_{\mathcal T} w(y)\mathbb E_v f_0(x,v)^2,\qquad
   \int_{\mathcal T} w(y)\mathbb E_v r_k(y)^2.
$$
The first is $\alpha(1-\tau)/2+o(1)$ by the global $XY$ cut with $w$ and the indicated bounded function of $x$, since the unconditional squared norm of $f_0$ is $1-\tau$. The second is $\mathbb E w T_y/2+o(1)$ by uniform $k$ at fixed $z$ and the actual column degrees. Hence $\mathbb E w T_y\le\alpha(1-\tau)+o(1)$ uniformly, proving (11).

## 6. A counting criterion on the base

Return to the three-pivot hypotheses of §1, including (1), and assume (10) too. Define the stochastic matrix on the base rows and the correlation at an actual column by
$$
 A_j(k,p)=m^{-1}\#\{i:R_i^j(k)=p\},\qquad
             \omega_y=\mathbb E_k r_k(y)(A_j r(y))_k,\quad y\in Y_j.
$$
The matrix is doubly stochastic, being an average of permutations. Equivalently define $P_l$ by $B(P_l(k),j)=B(k,l)$. Then $A_j$ samples $P_l^2(k)$ with uniform $l$, since $i=P_l(k)$ and $p=P_l(i)$. We use no symmetry assumption.

The expansion before (9) now has $2\omega_y$ in place of $2m_0^2$. Nonnegativity of its left side gives
$$
          \mathbb E_y T_y(1-T_y)\le 2\mathbb E_y\omega_y+o(1)
$$
using (3) and global column degree concentration. By (11) its left side is at least $\tau^2-o(1)$. Thus
$$
                      \boxed{\quad \tau^2\le2\mathbb E_y\omega_y+o(1).\quad}
                                                                  \tag{13}
$$

For every fixed $L$ one consequently has
$$
          \tau^2 \le 2\Pr_{i,j,k}\{m A_j(k,R_i^j(k))>L\}+o_L(1). \tag{14}
$$
Indeed average $\omega_y$ over $Y_j$. For entries with $m A_j(k,p)\le L$ the absolute cost is at most
$$
 L\mathbb E_{j,k,p}
           \left|\mathbb E_{y\in Y_j}r_k(y)r_p(y)\right|=o_L(1)
$$
by (10) with $a=r_k$. The other entries have cost at most their sampling probability.

Thus tightness of the number of centres giving the sampled output suffices for (4). A bounded expected number of centres, equivalently bounded $\mathbb E_j\sum_{k,p} A_j(k,p)^2$, is a special case. For a group base $A_j$ samples $q^2 k$ with $q$ uniform, so this counting condition asks for tightness of the number of square roots of a sampled square. The matrix criterion only requires sampling according to actual outputs, and includes bases with some exceptional outputs of high multiplicity. For the elementary abelian binary table the sampled multiplicity is $m$ everywhere.

There is also a spectral test. For each fixed $\epsilon>0$ form the span of eigenvectors of $(A_j+A_j^\top)/2$ with eigenvalue at least $\epsilon$. If the dimensions are tight for uniform $j$, the right side of (13) has limsup at most $2\epsilon$. On the good $j$ the total projected energy tends to zero by (10), since a unit vector in normalized $L^2$ has mean absolute value at most one. More explicitly, for any unit vector $u_j$,
$$
   \mathbb E_{Y_j}|\mathbb E_i u_j(i)r_i(y)|^2
       \le \mathbb E_{Y_j}|\mathbb E_i u_j(i)r_i(y)|
       \le\left(\sup_{|a|\le1}\mathbb E_i
                         |\mathbb E_{Y_j}a(y)r_i(y)|\right)^{1/2}.
$$
Use the sign of the inner product for $a$, Cauchy in $i$ and $|r_i|\le1$. A fixed dimension cutoff suffices before discarding an arbitrarily small fraction of $j$. Hence the spectral condition for every $\epsilon$ also gives (4).

## 7. A group test needing only the first relative cut

In (8) the first identity holds in all groups. The proof of (9), now with $\omega_y$ in place of $m_0^2$, gives at each actual $y$
$$
           T_y^2(T_y-m_0)^2\le
                     25(2|m_0|+4\eta+2\omega_y).
$$
Here $m_0,\eta$ are as in §4 for that vertex. Thus under the three-pivot hypotheses of §1, including (1) but independently of (10),
$$
                          \tau^4\le 50\mathbb E_y\omega_y+o(1).
                                                                  \tag{15}
$$
In the group convention of §4 the operator is the average of left translations by uniform squares, independent of $j$. For any fixed integer $D\ge1$ let $P_D$ be orthogonal projection in the regular representation onto the coefficient spaces of irreducibles of dimension at most $D$ admitting an invariant symmetric nondegenerate complex bilinear form. Then
$$
      \tau^4\le 50\left(\mathbb E_y\|P_D r(y)\|_2^2
                                    +\frac{\tau}{D+1}\right)+o(1).
                                                                  \tag{16}
$$
Indeed the square average is central and its scalar on each irreducible $\pi$ of dimension $d$ is
$$
  \frac1d \mathbb E_u\operatorname{tr}\pi(u^2)
  =\frac1d\operatorname{tr}\left(\operatorname{swap}
                      \mathbb E_u(\pi(u)\otimes\pi(u))\right).
$$
The average inside the trace is projection onto the invariant tensors, of dimension at most one by irreducibility. The sign is positive only in the symmetric case. This gives (16) by the orthogonal decomposition. Under (10) the left side in (16) can be replaced by $\tau^2$ and the factor $50$ by $2$, by (13).

In particular, if for each fixed $D$ the number of these symmetric-type irreducibles up to $D$ is bounded, (4) follows from (1) at global saturation. The projection then has bounded rank. For each unit vector $u$ on the base rows, the mean square of $\langle u,r(y)\rangle$ is $o(1)$ by the global $XY$ cut. Indeed the scalar is bounded by one, and in the mean absolute value use its sign on $Y$ and truncate $u$ at height $M$ with $L^1$ error at most $1/M$. The lift of $u$ to the actual rows is independent of $j$. This proves vanishing of the first term for fixed $D$, after which $D$ can increase. Equivalently a nonvanishing $\tau$ under these hypotheses requires positive mass spread across unboundedly many of the indicated bounded-degree representations, with any bounded list negligible.

## 8. A strict variance bound already with two pivots

Assume only the hypotheses of §5, including (10). On the base $XY$ board put
$$
                 a_{il}=\mathbb E_{v\in Y_l} r_i(v)^2 .
$$
Thus $0\le a\le1$ and $\mathbb E a=\tau$. Use the uniform ordered base square with matched positions $(i,j),(k,l)$ and crosses $D=(i,l),D'=(k,j)$. We claim
$$
                   \mathbb E a_D a_{D'}\le 2(1-2\tau)+o(1).
                                                                  \tag{17}
$$

In fact (12) with $w=1$ and its replacement by $f_0$ give the exact asymptotic loss
$$
   2\int_{\mathcal T}\mathbb E_v
                 |f(x,v)-r_i(v)+r_k(y)g(v,z)|^2=1-2\tau+o(1).
                                                                  \tag{18}
$$
This uses the two squared terms calculated after (12). The following scalar inequality avoids assuming independence of the sign and the degree on the other side. Put $r=|r_i(v)|$, $q=(1-r^2)^{1/2}$, $b'=|r_k(y)|$, and $\sigma=f(x,v)\operatorname{sign}(r_i(v))$ with $\operatorname{sign}(0)=1$. By the reverse triangle inequality the integrand in (18) is at least
$$
 \begin{split}
             (1-\sigma r-b')^2
               &\ge (1-q)(b')^2+L(\sigma,r),\\
 L(-1,r)&=r^2-(1-q),\\
 L(1,r)&=-(1-q)(1-r)^2/q\quad(q>0),\qquad L(1,1)=0 .
 \end{split}                                                     \tag{19}
$$
Indeed subtract $(1-q)(b')^2$ and minimize over $0\le b'\le1$. For the negative sign the minimum is at one, and for the positive sign at $(1-r)/q$ when $q>0$. At each fixed $i,v$ the mean of $L$ over $x\in X_i$ is zero, since the sign probabilities are $(1\pm r)/2$ and $q^2=1-r^2$. The term is bounded, so its contribution to (18) is negligible by the global row degrees on $XY$.

Use $1-q\ge r^2/2$. Integrating the first term on the right of (19) with the factor two in (18) gives at least
$$
                  \mathbb E_{i,j,l} a_{il}
                           \mathbb E_{y\in Y_j}d_i(y)r_k(y)^2 .
$$
This is $\mathbb E a_D a_{D'}/2+o(1)$ by (10), since $i,k$ are independent uniform given $j$. For each $j,k$ choose $a(y)=r_k(y)^2$ in (10), allowing the choice to depend on $k$ **before** the average in $i$. This proves (17).

If the base has (L) with $Z$ as label, there exists a uniform $\xi>0$ depending on the family such that
$$
                             \tau\le1/2-\xi+o(1).                 \tag{20}
$$
Otherwise take a sequence with $\tau\to1/2$. Equation (17) gives both $\mathbb E a_D a_{D'}=o(1)$ and $\mathbb E (1-a_D)(1-a_{D'})=o(1)$. Their sum controls $\mathbb E a(1-a)$ by expanding the square of $a_D+a_{D'}-1$. Thus the thresholded sign $S=2\,1_{a\ge1/2}-1$ satisfies $\mathbb E|S_D+S_{D'}|=o(1)$. This contradicts the identity comparison on the base, which only needs two cross readings here. In this application (L) has two uses, first to give (10) at $Z$, then to exclude an approximately alternating sign on the unweighted base moves.

For a group table, (10) under the two-pivot assumptions suffices for the explicit bound
$$
                     \tau\le(\sqrt{97}-7)/6+o(1)<0.475+o(1).
                                                                  \tag{21}
$$
Indeed in the convention $xy^{-1}$ the cross transition is $(x,y)\mapsto(xg,yg^{-1})$ for uniform $g$. Its bottom eigenvalue is at least $-1/2$ by [odd group words §4](odd-group-words.md). On two right irreducible factors Schur orthogonality gives zero for inequivalent types and interchange divided by their common dimension otherwise. Thus the left side in (17) is at least $\tau^2-\tau(1-\tau)/2$. Rearrangement gives $3\tau^2+7\tau-4\le o(1)$. On abelian tables the same operator is nonnegative, giving $\tau\le\sqrt6-2+o(1)$, including elementary binary bases. These estimates concern the variance of the signed internal degree. They do not give a strict bound below half on the density of the lifted mark.

## 9. A single pivot with arbitrary label degrees

At the cost of the strict margin one can use only $Z$ as pivot. Assume density tending to half, $Q_Z=o(n^3)$ and (10), for instance from (L) at $Z$. There is no cut hypothesis on $G,H$. Write
$$
      D_z=\mathbb E_u H(u,z)=\mathbb E_y G(y,z),\qquad
                  q(u,y)=\mathbb E_z H(u,z)G(y,z).
$$
Use the same notation $k=B_l^{-1}(s)$ with $B_l(k)=B(k,l)$. Then
$$
 \boxed{\quad \tau+4\mathbb E_z(D_z-1/2)^2+
     2\int_{\mathcal T}\mathbb E_v (1-G(v,z))|f_0(x,v)|
                          (1-r_k(y)f(x,v))=1/2+o(1).\quad}       \tag{22}
$$
In particular $\tau\le1/2-4\mathbb E_z(D_z-1/2)^2+o(1)$. The same holds for the mean squared signed degree on the other axis if the transpose of (10) is available, also implied by (L) at $Z$. A nontrivial label-degree variance therefore gives a strict gain using just one pivot.

Indeed test (6) by $r_k(y)$. Its second term is
$$
             \mathbb E_{u,y} q(u,y) R(u,y),\qquad
                  R(u,y)=r_{\pi_X(u)}(y) f(u,y).
$$
In the first term replace $f$ by $f_0$ as in §5 using $G$ in place of $g$. Also
$\int_{\mathcal T}\mathbb E_v r_k(y)f_0(x,v)=o(1)$ by the two replacements there, first with the constant $1$ in place of $g$, then subtracting the mean in $x$ on $X_i$. These replacements use only (10). Consequently
$$
     \mathbb E qR = \int_{\mathcal T}\mathbb E_v
                                  r_k(y) f_0(x,v)(1-G(v,z))+o(1).
                                                                  \tag{23}
$$
Since $f=\pm1$ we have $|f_0|=1-R$ and $f_0=f|f_0|$ pointwise. Removing the last factor $1-r_k(y) f(x,v)$ in the integral of (22) gives
$$
 \begin{split}
   \int_{\mathcal T}\mathbb E_v(1-G(v,z))|f_0(x,v)|
       &=\mathbb E_{x,v}\left(\mathbb E_z H(x,z)-q(x,v)\right)
                                                        (1-R(x,v))\\
       &=(1-\tau)/2-\mathbb E q(1-R)+o(1).
 \end{split}
$$
Here only the actual $XY$ cut is used for the row degree. Subtract (23). The two overlap terms combine into $-\mathbb E q=-\mathbb E_z D_z^2$, which proves (22) by the total density. In particular at $\tau\to1/2$ an actual first edge and a missing $v,z$ with $|f_0(x,v)|$ bounded below force $r_k(y)$ close to $f(x,v)$ except on vanishing full mass.

This argument avoids factoring a weighted mean of $r_k(y)^2$ times a function of $v,z$. Even after projecting to bounded rank, $k$ depends on the base vertices of $v,z$ and the weight does not in general separate.

## 10. Checks and scope

[DATA] [Reflection checks](code/check_codex_lift_reflections.py) verified the product identity in (8) on 1171122 triples across all six orientations of relabelled group tables including a nonabelian group of order 21. They checked 22140 three-valued profiles for (9), 100878 rational scalar cases for (19), and the permutation-square description on 9898 samples. A switched cyclic table of order eight gives 64 asymmetric incidences for the matrices of §6. The elementary binary negative control gives the identity permutation.

On 36 randomly thinned lifts the two angular expansions with their actual remainders held in 338868 blocks with 1102491 and 1103624 ordered angles respectively. The two uncorrected degree terms differed in 185924 blocks. [Vacancy checks](code/check_codex_lift_vacancy.py) used 120 further boards with 1350438 first-edge samples and 958792 ordered angles. They checked the finite remainder of (22) before passing to any limit. In the normalization of (23) the integral in (22) without its coefficient two equals
$$
   \mathbb E_{x,v}\left(\mathbb E_z H(x,z)\right)(1-R(x,v))
            -\mathbb E q - L + A - B_0 ,
$$
where $L=\int_{\mathcal T}\mathbb E_v r_k(y)f_0(x,v)$, $A$ is the signed left side of (6) averaged with weight $r_k(y)$ on the full submark and $B_0=\int_{\mathcal T}\mathbb E_v r_k(y)r_i(v)G(v,z)$. All three signed remainders were nonzero on 63 boards.

The limit arguments have no formal certification. Equations (3), (11), (13), (17), (22) are restrictions on a hypothetical half-dense sequence. The numerical gaps in §§5–9 apply to a squared conditional degree and do not rule out such a sequence. For example (3) alone gives no information at all on an elementary binary base. The obstruction with $\tau$ bounded away from zero in that setting remains open here. See [three stars](three-stars.md) for saturation with all three conditional variances vanishing.
