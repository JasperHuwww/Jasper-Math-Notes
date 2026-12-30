# Squared contractions recover the relative rank bound for directed pairs

[PROOF, provisional hand proof] We prove [weighted walk products (9)](weighted-walk-products.md) without a spectral exclusion. We do not prove that the weights in that note are constant. The argument estimates the first weighted array at small rank, then pairs it with an unweighted residual. For the covering step, a squared contraction of the third array makes the new weights nonnegative. They may depend on the assigned centre.

## 1. Statement

Use the hypotheses and notation of [weighted walk products §1](weighted-walk-products.md), in particular $D(j,e)=0$ outside $j\in J$, $\mathbb E D\ge\delta>0$, $\mathbb E D K_3=o(1)$ in the half regime and $R=1+N/n^2$. Suppose
$$
          sR=o(n),\qquad p_J^{(4)}(b)=O_b(s)
                          \quad\text{for every fixed }b>0.        \tag{1}
$$
Then $B_g(\lceil cs\rceil)\to1$ for every fixed $c>0$. Consequently for $d=d_\epsilon$ with $0<\epsilon<1$ and $dR=o(n)$,
$$
        \boxed{\quad \lim_{b\downarrow0}\liminf_n
                  \frac{p_J^{(4)}(b)}d=\infty.\quad}             \tag{2}
$$
Indeed failure gives (1) with $s=d$ on a diagonal subsequence. In particular every fixed positive spectral moment of this walk is $\omega(d)$ in this range. The two-position version for rectangles is [tensor slices (7a)](tensor-slices.md).

## 2. A mixture on each strip

Fix $x\in X$, use all $e\in Y$ with normalized measure and define
$$
 \begin{split}
 v_a(e)&=F(x,e)g(a,P_e x),\\
 p_{aj}(e)&=v_a(e)F(a,j)D(j,e)H(e,P_j a),\\
 Y_{q,x}(a)&=\mathbb E_j p_{aj}^{\otimes q},\qquad u_a=Y_{1,x}(a).
 \end{split}
$$
Missing terms are zero. For an array of row vectors write $T_r$ for the least mean squared distance to an $r$-dimensional subspace of their ambient space. By [weighted walk products (2)–(3)](weighted-walk-products.md), for $q=2,3$,
$$
          \lim_{C\to\infty}\limsup_n
                          \mathbb E_x T_{\lceil Cs\rceil}(Y_{q,x})=0.       \tag{3}
$$
In fact after fixing $x$ the restriction by all $F(x,e_i)$ acts only on columns, and the evaluation of a rank approximation at $x$ cannot increase its rank. The errors in (2) of that note can first be made small by choosing $b$ small and then $C$ large in view of (1). We will show
$$
              \mathbb E_x T_{\lceil cs\rceil}(Y_{1,x})=o(1)
                                  \quad(c>0).                     \tag{4}
$$
We can suppose $s\to\infty$ by [synchronized support (5)](synchronized-support.md) and cut of $g$.

## 3. Finding centres

If (4) fails, after a subsequence take $r=\lceil cs\rceil$ and a fixed $0<t<1$ such that a proportion at least $t$ of the $x$ have $T_r(Y_{1,x})\ge t$. For such an $x$ suppress the $x$ subscript. Let $r_a$ be the projection of $u_a$ off its leading $r$ covariance directions. Then $\mathbb E_a\|r_a\|^2\ge t$ and its uncentred covariance is at most $r^{-1}{\rm Id}$. Choose $k=\lceil C_1s\rceil\ge r$ by (3) so that except on fewer than $t/4$ of all $x$,
$$
                        T_k(Y_2)\le t^4/64 .
$$
For each set $B$ of rows of relative size at least $1-t/2$,
$$
 \mathbb E_a 1_B(a)\langle r_a^{\otimes2},Y_2(a)\rangle
      =\mathbb E_{a,j}1_B(a)\langle r_a,p_{aj}\rangle^2
      \ge\mathbb E_a1_B(a)\|r_a\|^4\ge t^2/4 .
$$
Project $Y_2$ onto the approximating $k$ directions at cost at most $t^2/8$. Cauchy, with $\|Y_2(a)\|\le1$, shows that the covariance of $r_a^{\otimes2}$ with weight $1_B$ has trace at least $t^4/64$ there. Its squared Hilbert-Schmidt norm is thus at least $t^8/(4096k)$. Equivalently
$$
    \mathbb E_{a,i}1_B(a)1_B(i)|\langle r_a,r_i\rangle|^4
                      \ge t^8/(4096k).
$$
The second moment on all pairs is at most $1/r$. Fix $\gamma>0$ with $\gamma^2\le t^8 r/(8192k)$ uniformly for large $n$. Then at least $t^8/(8192k)$ of all pairs are in $B^2$ with $|\langle r_a,r_i\rangle|\ge\gamma$.

We will choose a small fixed accuracy $\zeta>0$ in §4. Use (3) to take $l=\lceil C_2s\rceil$ such that $T_l(Y_3)\le t\zeta^2/16$ except on fewer than $t/4$ of all $x$. Fix one $x$ passing all three tests. Let $P$ attain the latter approximation, and use the operators
$$
               A_i=(\langle r_i^{\otimes2}|\otimes{\rm Id})P .
$$
By the tensor covariance bound of weighted walk products §2,
$\mathbb E_i\|A_i\|_{\rm HS}^2\le l/r$. Discard indices of squared Hilbert-Schmidt norm above $16l/(tr)$ or $Y_3$ approximation error in norm above $\zeta$. At most $t/8$ are discarded. While fewer than $tn/4$ rows have been assigned, apply the preceding pair bound to the remaining undiscarded rows. Choose a centre $i$ and assign all its neighbours there at threshold $\gamma$, including itself if applicable. This assigns at least $t^8 n/(8192k)$ rows per choice, requiring $O_t(k)$ centres.

For each assigned row $a$, with centre $i=i(a)$, define
$$
 \begin{split}
 B(a,j)&=F(a,j)\langle r_i,p_{aj}\rangle^2,\qquad
 d_a(e)=\mathbb E_j B(a,j)D(j,e),\\
 m_a(e)&=\mathbb E_j B(a,j)D(j,e)H(e,P_j a),\\
 w_a(e)&=v_a(e)m_a(e)
       =\big((\langle r_i^{\otimes2}|\otimes{\rm Id})Y_3(a)\big)(e).
 \end{split}                                                      \tag{5}
$$
Take $B=0$ on unassigned rows. The last vector is within $\zeta$ of $A_iY_3(a)$. Moreover, since $|\langle r_i,p_{aj}\rangle|^2\le\|p_{aj}\|^2$,
$$
 \mathbb E_e F(x,e)d_a(e)\ \ge\
 \mathbb E_e F(x,e)m_a(e)
   =\mathbb E_j\langle r_i,p_{aj}\rangle^2\|p_{aj}\|^2
   \ \ge\ |\langle r_i,u_a\rangle|^4\ge\gamma^4 .                 \tag{6}
$$
Here $\langle r_i,u_a\rangle=\langle r_i,r_a\rangle$. Squaring is important for both (5) and (6).

## 4. Recovering a fixed symbol strip

For **all** arrays $0\le B(a,j)\le F(a,j)$ the $d_a,m_a$ of (5) satisfy
$$
     \lim_{\eta\downarrow0}\limsup_n\sup_B
               \mathbb E_{a,e} d_a(e)1_{\{m_a(e)<\eta\}}=0 .       \tag{7}
$$
This is [moving glue §§1,3](ramsey/moving-glue.md) on $(a,j)\mapsto P_j a$ with independent test $e$, position weight $B$, and masks $D(j,e)$ and $1_{m_a(e)<\eta}$. On a contrary sequence one can first threshold $B$ at a small fixed positive level, retaining positive mass while the mass with $H(e,P_ja)=1$ still vanishes. The choice of $x$ and all assignments can precede this argument, since the supremum is uniform.

Put $\kappa=\gamma^4/2$ and $\theta=\kappa/20$. Every assigned row has at least $\kappa n$ labels in
$$
                        S_a=\{e:F(x,e)=1,\ d_a(e)\ge\kappa\}
$$
by (6). Choose $\omega>0$ with $4\sqrt{\omega/\kappa}<\theta/3$. By (7) choose $\eta>0$ such that fewer than $tn/16$ rows have more than $\omega n$ entries with $d_a\ge\kappa/2$ and $m_a<\eta$. Now choose $\zeta>0$ with $9\zeta^2/\eta^2<\omega$. These choices involve $t,\gamma$ but do not use $l$ or the assignment, so the order of §3 is valid.

The vectors $d_a$ have an $L^2$ cover of bounded cardinality at every fixed radius. They are images of vectors of norm at most one by the probability operator of $D^\top$, whose Hilbert-Schmidt norm is at most one. Truncate to rank above the inverse squared radius times four and cover the projected ball. Partition the remaining assigned rows accordingly, with within-class squared distances below $\omega\kappa^2/4$. Keep a class of positive relative size. Take $S=S_{a_0}$ for one row of this class. For each row in the class at most $\omega n$ entries of $S$ have $d_a<\kappa/2$, and at most another $\omega n$ have $m_a<\eta$ on the complement.

At each centre truncate $A_i$ to singular values above $\zeta$. It has retained rank at most $16l/(tr\zeta^2)=O(1)$ and norm at most one. Use a $\zeta$-net on the unit ball of its range. Thus each $w_a$ is within $3\zeta$ of one of $O(1)$ vectors per centre. Its signs on $S$, interpreted as $g(a,P_ex)$ even at zero amplitude, agree with those of the approximating vector except on at most $3\omega n$ entries. Indeed outside the first $2\omega n$ exceptions a mistake costs at least $\eta^2$ in unnormalized squared error. The normalized norm error between signs on $S$ is at most $2\sqrt{3\omega/\kappa}<\theta/3$.

Consequently $O(k)$ balls of radius below $\theta/3$ cover a positive fraction of rows of $g$ on the **same** symbol strip $P_S x=\{P_e x:e\in S\}$ of density at least $\kappa$. The row packing in [tensor slices §2](tensor-slices.md) requires $\gg n/R$ such balls. This contradicts $k=O(s)$ and proves (4).

## 5. From a weighted tail back to the full sign

If $B_g(\lceil cs\rceil)$ stays below $1-\epsilon$ on a subsequence, (4) gives an $r_0=o(s)$ with $\mathbb E_x T_{r_0}(Y_{1,x})=o(1)$ there. Choose a separated $r_0\ll k\le cs$ with $r_0/k\to0$, $\sqrt k\lambda_{k+1}(g)=o(1)$ by the dyadic budget. Take $U=g-g^{[k]}$ and $\tau=1-B_g(k)\ge\epsilon$. For fixed $x$, the probability matrix
$$
              V_x(a,e)=F(x,e) U(a,P_e x)
$$
has operator norm at most $\lambda_{k+1}(g)$ by injectivity, and normalized Frobenius norm at most one. Thus $\mathbb E_x\langle V_x,Y_{1,x}\rangle=o(1)$ by pairing with the best rank-$r_0$ approximation, using $\sqrt{r_0}\lambda_{k+1}(g)$, and then Cauchy on the error.

On the other hand, expanding gives
$$
   \mathbb E_{a,x,j,e}D(j,e)F(a,j)F(x,e)H(e,P_j a)
                           (Ug)(a,P_e x)
             =(\mathbb E D)\tau/8+o(1),                           \tag{8}
$$
where $Ug$ is entrywise. For each $a,e$, integrate $x$ first, giving $\mathbb E_z H(e,z)(Ug)(a,z)$. In mean absolute error over $e$ this is half the full row average by the cut operator estimate for $H$ and the row norm bound one. The full row average equals the residual row energy by orthogonality and hence is $\tau+o_{L^1(a)}(1)$ by [adaptive triangles §2](adaptive-triangles.md). The remaining mean over $a$ is $|B_j\cap B_e|/n=1/4+o_{L^1(j,e)}(1)$ by cut. This proves (8) and the contradiction. No profile of $D$ was fixed, and (8) used no model for the amplitude on individual entries.

## 6. Checks

[DATA] [Exact tests](code/check_codex_weighted_walk_products.py) used 6,200 centre contractions with 4,341 nonzero correlations on 40 partial tables. They test (5), (6), the square charge and the first reindexing in (8) with coordinate projections and arbitrary integer probes. They do not address the limiting cut, removal or packing steps.
