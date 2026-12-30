# Crossed pairs at the three pivots

[PROOF mod LIT, provisional hand proof.] Use the sharp relative cap of [horizontal squares §§1–7](horizontal-squares.md) with its stated external inputs. The crossed-pair upper bounds below only need the elementary graph part and the scalar character version of the cap. Section 5 uses the box inverse theorem.

## 1. Two thresholds

Fix an odd prime $p$. Take growing finite groups of exponent $p$ and class at most two, and a mark $0\le f\le1$ on their tripartite tables. Write a cell as
$$
                  (A,B,C),\qquad ABC=1 .
$$
For the $C$ pivot take group inputs $x=A,y=B^{-1}$ and label $xy^{-1}=C^{-1}$. Rotate cyclically for the other pivots. A random square consists of the matched positions $(x,y),(xg,yg)$ and the crossed positions $(xg,y),(x,yg)$ for independent uniform $x,y,g$. At a pivot write $\mathcal T$ for the mean product of all four marks and $\mathcal C$ for the mean product of the two crossed marks alone. Steps of order one contribute at most $1/|G|$.

Put $\lambda=\lambda_p^\infty$ as in horizontal squares, and denote by $\Delta_j,\Gamma_j$ the suprema of limiting densities with $\mathcal T=o(1)$, respectively $\mathcal C=o(1)$, simultaneously at $j$ specified pivots. By symmetry the list does not matter. One may use indicators or fractional marks. We prove
$$
\begin{array}{c|c|c}
 &\Gamma_j&\Delta_j\\ \hline
 j=1&\lambda&\lambda\\
 p=3,\ j=2,3&\lambda&\lambda\\
 p>3,\ j=2,3&\lambda^j&\lambda^j\le\Delta_j\le\lambda
\end{array}                                                       \tag{1}
$$
where in the last column of the last row the upper bound is **strict if $\lambda>0$**. In particular at three the passage to all three actual four-cell tests costs nothing in the limit. For $p>3$ equality $\Delta_j=\lambda^j$ is open here if $\lambda>0$. By [horizontal lifts §3](horizontal-lifts.md), $\Delta_3$ concerns all unordered four-sets on at most seven points of an actual tripartite table.

## 2. Equality of the three crossed walks at exponent three

This step works in any finite group. Starting at a uniform cell $(A,B,C)$, the other crossed endpoint at pivot $C$ has the form
$$
             (Ag,gB,B^{-1}g^{-2}A^{-1})                            \tag{2}
$$
for uniform $g$. Indeed the two intermediate cells at the matched pair have products $(Ag)B=A(gB)$. The law is the ordered crossed-pair law, after reversing the step if necessary.

If $g^3=1$, the same endpoint is obtained at pivot $A$ by the step $h=B^{-1}gB$, since $Bh=gB$ and $hC=B^{-1}gA^{-1}$. It is also obtained at pivot $B$ by cycling again. Conversely the $B$ coordinate determines $h$, so coincidence at these two pivots requires $g^{-2}=g$. Consequently the three crossed walks in every exponent-three group are identical, including their transition probabilities, even when the matched pairs are different. In any finite group the overlap fraction of any two of their neighbour lists at a fixed cell, with the original vertex included, is exactly $|\{g:g^3=1\}|/|G|$.

On the free horizontal group $G_m=V_m\oplus\wedge^2V_m$ use the indicator of a largest independent set evaluated at
$$
                       (i-j,2(u+v)),\qquad
                  x=(i,u),\quad y=(j,v).                            \tag{3}
$$
Its mean is $\lambda_m$ by uniformity. As in horizontal squares §1 its $\mathcal C$ at pivot $C$ is at most $p^{-m}$. At three, (2) gives the same bound at both other pivots. This proves all assertions for $p=3$ in (1), using $\mathcal T\le\mathcal C$ and the one-pivot upper bound. For any odd $p$ one can intersect $j$ copies of (3) after independent uniform left translations of each pair of group inputs in its own chart. Each such pair of translations preserves the crossed walk in that chart. The mean surviving density is $\lambda_m^j$, proving the general lower bounds.

## 3. Saturating the fibres of a crossed pair

Use the coordinates of [central sampling](central-sampling.md), with underlying spaces $V,Z$ and alternating cocycle $B_0$. At pivot $C$, the walk in (2) on $(x,y)$ is $(x,y)\mapsto(xg,yg^{-1})$. For $g=(h,t)$ the two projected rows and columns are $(i,j)$ and $(i+h,j-h)$, and
$$
             u'=u+t+B_0(i,h),\qquad v'=v-t-B_0(j,h).
$$
Thus $w=u+v$ evolves to $w'=w+B_0(i-j,h)$. Given $i,j,h,w$, the central inputs at the two ends are independent uniform on their respective sum fibres, because $u,t$ are independent uniform. Write $a_s(w)$ for the mean of the mark given the projected cell $s$ and that central sum in this chart. The crossed average is exactly the average of $a_s(w)a_{s'}(w')$.

At any pivot $d$ and fixed $\tau>0$ put
$$
              E_{d,s}=\{w_d:a_{d,s}(w_d)>\tau\}.
$$
The new mark $1_{E_{d,s}}(w_d)$ on the whole board has crossed average at this pivot at most $\tau^{-2}\mathcal C_d(f)$. Also the original mark has total mass at most $\tau$ outside this new mark. In particular for the crossed-pair problem we may invoke the relative one-pivot bound on each enlarged support separately. We record here a direct proof of the required special case so as to identify the inputs more precisely.

For each projected cell select a subspace $K_s\le Z$ of codimension at most $b$ fixed. The claim for the enlarged marks $E$ at one pivot is
$$
   \mathbb E_{s,w}\left(\mathbb E_{k\in K_s}1_{E_s}(w+k)
                              -\lambda\right)_+=o(1).              \tag{4}
$$
This follows immediately from horizontal squares §6 since the event of positive excess is a union of atoms of $b$ linear forms in $u+v$. In fact it uses only the graph sampling and linear corrections, as follows.

In these coordinates put $q=i+j,\ r=i-j,\ z=2w$. Then $q$ is constant on the walk and the transition is
$$
              (r,z)\mapsto (r+d,z+B_0(r,d)),\quad d=2h
$$
with all starting coordinates and $d$ independent uniform. Write $E(q,r,z)$ in the new coordinates. We give an elementary sampling argument with the abelian homomorphism counting input [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6). We use the common sample idea of [orbit cap §7](ramsey/orbit-cap.md). If $\dim V$ is bounded, the zero projected step already proves the claim. Otherwise let $\dim V\to\infty$.

Suppose (4) fails. Then on a positive fraction of $(q,r,z)$ the average on $z+K_{q,r}$ exceeds $\lambda+2\eta$ for a fixed $\eta>0$. Choose $k$ so $\lambda_k<\lambda+\eta$, and let $J=\mathcal H_k$ with $n_0$ vertices $(r_i,b_i)$. Put $D=p^{b n_0}$. Choose a list $t_1,\ldots,t_M$ of independent uniform central elements. At each good point the probability they all belong to $K=K_{q,r}$ is at least $p^{-bM}$. Conditional on this, the empirical average
$$
               M^{-1}\sum_j E(q,r,z+y+t_j)
$$
approximates the coset mean with expected $L^1(y\in K)$ error at most $1/\sqrt M$, by variance. For fixed sufficiently large $M$ the error is at most $\eta/(2D)$ with probability at least half. Freeze one list leaving a positive fraction of accepted points, requiring all these conditions. Acceptance depends only on the coset at that row.

At fixed $q,z$ denote the accepted rows by $A$, and choose $b$ linear forms $\psi_r$ defining $K_{q,r}$, padding with zeros. On $A\times V^k$ record the bounded list
$$
             \psi_r(B_0(r,u_j)),\quad \psi_r(B_0(u_j,u_l))
                                   \quad(1\le j,l\le k).
$$
For a positive fraction of $q,z$ one colour has fixed positive density. Sample independent uniform $r,u_1,\ldots,u_k,h_1,\ldots,h_k$. Define $L$ by $Le_j=h_j$. With positive probability, bounded below independently of dimension, all points
$$
      (r+Lr_i,\ (u_j+\epsilon_j h_j)_j),\qquad
                   i\in J,\quad\epsilon\in\{0,1\}^k
$$
have that colour by homomorphism counting. At each row $r+Lr_i$ take a single difference in the first list, and a double difference in the second for $j\ne l$. Alternation supplies the case $j=l$. Thus every $B_0(h_j,h_l)$ and every $B_0(r,h_j)$ belongs to **each** of the selected kernels. In particular with $e_i=(B_0\circ\wedge^2 L)b_i$, all vertices
$$
           (q,r+Lr_i,z+B_0(r,Lr_i)+e_i)
$$
are accepted and lie in the same respective cosets as the tested points.

Translate all vertices by a common $t_j+y$, where $j$ is uniform and $y$ uniform in the intersection of the selected kernels. Its index is at most $D$, so at each vertex the empirical error after averaging over $y$ is at most $\eta/2$. Consequently the expected fraction occupied by $E$ on this draw exceeds $\lambda_k+\eta/2$. By the independence number, the expected number of occupied edges is at least $n_0\eta/2$. On the other hand, the common translation law is dominated by $D$ times the uniform measure on $Z$. Drop the selection event after using this domination. Each fixed edge has the original walk law by the uniform starts and the uniform projected difference $L(r_i-r_j)$, since $r_i\ne r_j$. Thus the expected number of occupied edges times the event indicator is $o(1)$, a contradiction. This proves (4) without a box inverse.

## 4. The independent linear readings for $p>3$

In the original $(x,y)$ chart, writing $b_0=B_0(i,j)$, the three central sums in cyclic order are
$$
       w_C=u+v,\qquad w_A=u-2v-b_0,\qquad w_B=v-2u+b_0.             \tag{5}
$$
This follows by taking the inputs $(B,C^{-1})$ and $(C,A^{-1})$ in the other two charts. Their projected data are bijective recodings of $(i,j)$. Each pair of the linear forms in (5) has determinant $\pm3$, and the three values sum to zero. At $p>3$ the values are uniform pairwise independent given the projected cell. At three they differ only by offsets, in agreement with §2.

Suppose $\mathcal C_d(f)=o(1)$ at each of the $j$ pivots. Up to $j\tau$ of its mass, $f$ lies inside the intersection of the enlarged supports from §3. For $j=2$ the intersection has density at most $\lambda^2+o(1)$ by (4) with codimension zero and pair independence.

For $j=3$ write $a,b,c$ for the three support indicators as functions on $Z$ at a fixed projected cell. The intersection has conditional density
$$
            \mathbb E_{s,t} a(s)b(t)c(-s-t).
$$
Replace $a$ by its conditional mean on the cosets of the common kernel of all characters on which its normalized Fourier coefficient exceeds $\epsilon$ in modulus. There are at most $\epsilon^{-2}$ such characters. The absolute error is at most $\epsilon$ by Fourier expansion and Cauchy on the coefficients of $b,c$. By (4), the excess of this conditional mean above $\lambda$ costs $o(1)$ in the original average, with $\epsilon,\tau$ fixed. The remaining two supports have intersection at most $\lambda^2+o(1)$ as before. Let $\epsilon$ and then $\tau$ tend to zero. This proves $\Gamma_j\le\lambda^j$ using only the elementary sampling step of §3. It does not impose any structure on the original marks.

## 5. A strict separation from the one-pivot threshold

Suppose at $p>3$ that $\lambda>0$ and a sequence with at least two vanishing four-cell tests has mean tending to $\lambda$. At each tested pivot the relative conclusion of [horizontal squares §6](horizontal-squares.md) gives
$$
       \mathbb E_s\sup_{H_s}
        \left|\mathbb E_{u,v}(f_s-\lambda)H_s\right|=o(1)
$$
over the bounded tests in [central cap §1](central-cap.md). For absolute values use complements and the global mean, or first take the constant test separately in each projected cell. By the three-direction inverse argument of central cap §3, the mean plus box norm of $f_s-\lambda$ tends to zero. Indeed any fixed failure gives positive correlation with a bounded-complexity phase, whose binned real and imaginary parts are linear combinations of permitted indicators with bounded coefficient sum.

Replace the two matched factors one at a time by $\lambda$. At each projected square the other three factors are arbitrary bounded fields, so the first single-slot bound of central cap §2 applies. The two matched slot marginals are uniform. It follows at each tested pivot that
$$
                \mathcal T_d(f)=\lambda^2\mathcal C_d(f)+o(1).
$$
Thus the crossed averages also vanish. But the limiting density is now at most $\lambda^j<\lambda$ by §4, since $\lambda\le1/(p+1)$. If the supremum $\Delta_j$ were $\lambda$, diagonal selection would give such a sequence. This proves the claimed strict alternative. It provides no numerical gap without quantitative control of the relative cap. There is no assumption here that a positive $\lambda$ is known to exist.

## 6. A uniform local hole at each excess cell

There is a stronger necessary condition, giving a gap even at a single projected cell in the mean-excess sense. Fix $p>3$, $j=2$ or $3$, and $\eta>0$. There is an $a>0$ depending only on these parameters such that for every fixed $\delta>0$ a bounded complexity suffices for the following assertion. If the $j$ four-mark averages vanish along a sequence, then **except at a vanishing fraction of all projected cells**, every projected cell of mark density above $\lambda^j+\eta$ has a test $H_s$ of central cap §1 satisfying
$$
             \mathbb E H_s\ge a,\qquad
             \mathbb E f_s H_s\le\delta\,\mathbb E H_s .            \tag{6}
$$
Tests here are indicators. They read finitely many colours of each of the three true central axes, together with finitely many quadratics. This class is identical at all three pivots, by (5) and the cyclic input formulas preceding it: the two **inputs and matched label** change only by signed permutations of the three axes, and the coordinate changes on a fixed projected cell are affine. The mark density threshold in (6) refers to the original projected cell, with no conditioning by that test.

To prove this choose $c>0$ such that at density above $\lambda^j+\eta$ on any sufficiently large group as here, some tested crossed average is at least $c$. This follows by the sequence formulation of §4, or by taking a subsequence of any proposed counterexamples with maximum crossed average tending to zero. Set $a=c/4$, and take $0<\delta<1$. At each projected cell and pivot take the conditional mean $M_s$ of $f_s$ on a bounded partition by the allowed tests such that the plus box norm of $f_s-M_s$ is at most $\epsilon<c\delta^2/8$. The bounded complexity depends only on $\epsilon,p$ by the energy increment in central cap §3. Choose the complexity in (6) to include every union of atoms of these partitions.

If a fixed positive fraction of cells violate the assertion, on each such cell and for every tested pivot we have
$$
                    \Pr(M_s<\delta)<a.                             \tag{7}
$$
Otherwise that lower tail itself is a witness. We localize to these violating cells **before** using (7). For bounded projected dimension there cannot be such a sequence, by the zero projected step and additive counting at any cell of density bounded below. Otherwise for fixed $k$ choose uniform independent $i_0,j_0\in V$ and a uniform linear map $L:\mathbb F_p^k\to V$. With probability bounded below all
$$
                      (i_0+Lu,j_0+Lv),\qquad u,v\in\mathbb F_p^k
$$
violate the assertion. This is the abelian homomorphism counting input on $V^2$ with parameters the $k$ columns of $L$. We may insist on injectivity since $k$ is fixed.

The restricted table with these projected inputs and **all** the central coordinates is a translated copy of the group on $L\mathbb F_p^k\oplus Z$. Indeed the subgroup is normal, and with fixed left translates $x_0,y_0$, the label of inputs $x_0x,y_0y$ is $x_0xy^{-1}y_0^{-1}$. On each projected cell the change of central coordinates is just by translations. Every original four-mark average remains vanishing after suitable choices with $k$ increasing slowly. To verify this, use local uniform starts and a common step with projected coordinate $Lh$ and uniform central coordinate at the pivot under consideration. For uniform starts in the two restricted input cosets, the projected starts are uniform independent in the ambient space before selection, conditionally on $L,h$, since the two projected translates in each chart are an invertible linear change of $i_0,j_0$. The local step may be conjugated by a fixed translating element on returning to the ambient chart. At the two rotated pivots the right factors on both inputs are the same, by cancellation in $ABC=1$. Thus its projection is unchanged and the central coordinate stays uniform. Equivalently model each ordered square by independent projected starts and step in the new chart and then uniform central starts and step directly in the ambient group. For every $h\ne0$, before selection this is the ordinary ambient law. When $L$ is not injective one can still use the latter sampling formula for the upper estimate. The contribution $h=0$ costs at most $p^{-k}$ **after** conditioning. This proves the assertion by positivity, first fixing $k$ and then taking a diagonal sequence.

The restricted groups have growing orders, density above $\lambda^j+\eta$ and (7) on every cell. Choose a pivot with crossed average at least $c$. Replacing the two matched factors by their $M_s$ costs at most $2\epsilon$ by the plus box bound. Their bad sets have total probability at most $2a$, so the four-mark average is at least
$$
                    \delta^2(c-2a)-2\epsilon>0 .
$$
This contradiction proves (6). In particular $a$ does not shrink as $\delta\downarrow0$, although the test complexity can grow.

Finally take $\eta=(\lambda-\lambda^j)/2$ if $\lambda>0$, and $\delta=\lambda/2$. Apply the one-pivot relative cap at $\lambda$ to the complements of the detected holes, allowing the choice to vary with the cell. It gives the local upper bound
$$
  \mathbb E_s\left(\mathbb E f_s-
          \max\{\lambda^j+\eta,\ \lambda(1-a/2)\}\right)_+=o(1).
                                                                     \tag{8}
$$
This strengthens the last assertion of (1). The shorter argument of §5 does not require the strip localization in this section.

## 7. Checks

[Local checker](code/check_codex_horizontal_pivots.py). On the noncommutative groups on two projected coordinates and one central coordinate it checked every move at three and 20,000 sampled moves at each of five, seven and eleven, for 79,683 total. It also checked the three pair laws of (5) on 612 central pairs counted with multiplicity. For the [partial Latin comparison](crossed-pivots.md) it checked every deletion in the cyclic order-three table, including open patterns, 160 sampled deletions on larger cyclic tables and the full symmetric group of degree three. These tests do not check selection, removal or inverse-theorem inputs.
