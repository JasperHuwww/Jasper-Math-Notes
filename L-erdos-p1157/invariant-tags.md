# From the cell walk to a four-edge criterion on partial Latin squares

[PROOF, provisional hand proof] The trace tags of [input spectrum](input-spectrum.md) suggest an intrinsic test. No coordinates or operations on the three vertex sets are used below. In particular *cut uniformity of the tags is a conclusion*. The proof works with missing cells, using the true matching domains.

## 1. Statement

Use parts of size $n\to\infty$ and a partial Latin table of density $\beta\ge\beta_0>0$. At pivot $s$ write $M_s:D_s\to I_s$ for the partial matching, and put
$$
 \int b\,d\mu=\mathbb E_{s,x}1_{D_s}(x)b(x,M_s x,s).
$$
Suppose the host satisfies the following three-variable discrepancy estimate (Q), uniformly for bounded unary factors,
$$
        \int u(x)v(y)w(s)\,d\mu
            =\beta\,\mathbb E u\,\mathbb E v\,\mathbb E w+o(1).
 \tag{1}
$$
This is an assumption on the host. There is no analogous assumption on its marks.

On the full cell space and full ordered rectangle space take the self-adjoint operators
$$
         S=\mathbb E_s T_s,\qquad W=\mathbb E_s T_s^{\otimes2},
 \qquad T_s(x,y)=(M_s^{-1}y,M_s x)
$$
by pullback, using zero outside $D_s\times I_s$. Let $d\ge1$ be fixed. Suppose

* there are $d$ real, uniformly bounded, asymptotically orthonormal functions $f_i$ of a cell in probability units with $\langle f_i,Sf_i\rangle=\beta^2+o(1)$,
* the $(d^4+1)$-st singular value of $W$ tends to zero.

Then every mark of fixed positive density has $\Omega(n^3)$ ordered boxes at that pivot on **exactly seven vertices**. Moreover exactly $d^4$ singular values tend to $\beta^4$ in the sense of difference $o(1)$. The second condition can be replaced by
$$
                  \operatorname{tr} W^{2l}\le d^4\beta^{8l}+o(1)      \tag{2}
$$
at any one fixed $l\ge1$. In fact the reverse inequality up to $o(1)$ follows from the first condition and (1). In (2) one may restrict to a region of rectangles of mass $1-o(1)$ by orthogonal compression on both sides. For a test uniform along subsequences this gives a necessary alternative for a dense marking with subcubic count. If the first condition and (1) hold, the next singular value must stay bounded away from zero even after any such compression.

For $d=1$ the first condition always holds under (1). At $d>1$ approximate invariance rather than just a large absolute eigenvalue matters. The uniform boundedness prohibits spending the dimension count on functions supported on vanishing sets.

## 2. The single-cell energy and partition

All expectations on vertex spaces below are normalized on the **whole** part. First
$$
              S1=\beta^2+o_{L^2}(1),\qquad W1=\beta^4+o_{L^2}(1).
 \tag{3}
$$
Indeed the two incidence matrices $1_{D_s}(x),1_{I_s}(y)$ have vanishing cut deviations from $\beta$ by (1). To compute the first or second moment of either left side use the complete bipartite graph of the two or four endpoint positions versus one or two independently sampled pivots. Replace one incidence at a time by $\beta$ after freezing all variables other than its two arguments. This proves (3), with no distinctness conditions on sampled positions.

For a bounded function $f$ the mean squared change on a defined move is
$$
 \mathbb E_{s,x,z}1_{D_s}(x)1_{D_s}(z)
           |f(x,M_s z)-f(z,M_s x)|^2
  =2\langle S1,f^2\rangle-2\langle f,Sf\rangle.                    \tag{4}
$$
For each $f_i$ this is $o(1)$. Pass to any subsequence with a weak limit of the joint distribution of $(f_1,\ldots,f_d)$, supported in a fixed compact box. Its second moment matrix is the identity, so its support contains at least $d$ points. Partition the box into $d$ continuity sets of positive measure, using small disjoint balls around $d-1$ support points with boundary of measure zero and leaving the last one outside. The preimages give a tag $T$ on all cells with frequencies $\pi_e$ bounded below. Equation (4) gives
$$
        T(x,M_s z)=T(z,M_s x)                                     \tag{5}
$$
except on $o(n^3)$ defined pairs. To check this, the starting marginal is dominated by uniform and a change of part requires a large move or a starting point near the fixed boundaries. Take the large-size limit first and then shrink the boundary neighbourhoods.

## 3. Why any almost invariant is cut uniform

Let $F$ be any uniformly bounded real function on cells, centred globally, with (4) tending to zero. We prove that $\|F\|_{\rm cut}=o(1)$ in normalized units.

Write $r(x)=\mathbb E_y F(x,y)$ and $c(y)=\mathbb E_x F(x,y)$. For $x\in D_s$, average the two entries of (4) before squaring over $z\in D_s$, with full normalization. The first is $\beta r(x)+o(1)$ in mean absolute error over $s,x$, by the cut of $1_{I_s}$ applied at each fixed $x$. The second is $\beta c(M_s x)+o(1)$ by the other cut and partial injectivity. Thus $r(x)-c(y)$ tends to zero in $L^2(\mu)$. Applying (1) to its square and using the zero means gives
$$
                    \mathbb E r^2+\mathbb E c^2=o(1).             \tag{6}
$$

Now put
$$
 G(x,x')=\mathbb E_v F(x,v)F(x',v),\qquad
 H(y,y')=\mathbb E_u F(u,y)F(u,y').
$$
Apply the same averaging to the product of two comparisons (4) with common $z$. The total error is $o(1)$ since both entries are bounded. The two cuts apply with a fixed pair $x,x'$ or $y,y'$, respectively, by injectivity in each coordinate. We obtain
$$
 \mathbb E_{s,x,x'}1_{D_s}(x)1_{D_s}(x')
       |G(x,x')-H(M_s x,M_s x')|^2=o(1).                         \tag{7}
$$
The mixed term without its coefficient in this square is precisely
$$
     \mathbb E_{u,v,s}
       \left|\mathbb E_x1_{D_s}(x) F(x,v) F(u,M_s x)\right|^2=o(1).
$$
For fixed $u,v$ the inner average differs from $\beta c(v)r(u)$ in $L^1_s$ by $o(1)$ uniformly, testing (1) against its signed error in $s$. Now use (6) and boundedness. Both nonnegative square terms of (7) must therefore vanish. The weight $\mathbb E_s1_{D_s}(x)1_{D_s}(x')$ tends in $L^2$ to $\beta^2$ by the same incidence calculation as (3). Hence $\mathbb E G^2=o(1)$. This is the fourth power of the normalized box norm, which controls the cut by two Cauchy inequalities.

Applying this argument to $1_{T=e}-\pi_e$ proves the assertion about the tags. The proof of §3 alone needs neither of the spectral multiplicity hypotheses.

## 4. Rectangles and the counting implication

The four tags on a uniform rectangle have independent law up to $o(1)$, by the four-cycle telescoping argument using §3. Thus their $d^4$ atom indicators are orthogonal with norms bounded below. On each defined rectangular move the tags are transposed except for total normalized mass $o(1)$ by (5), applied to the four pairs. By (3), $W$ applied to each atom indicator gives $\beta^4$ times the transposed indicator up to $o_{L^2}(1)$. These statements persist on compressing to a region of mass $1-o(1)$, since the functions are bounded, the dimension fixed and the operators contractions. Orthonormalize the restricted indicators by their individual norms.

Write $P$ for the projection onto these atoms in the compressed space, and $W'$ for the compression. Then $PW'P$ has $d^4$ singular values $\beta^4+o(1)$ and the two off-diagonal blocks are $o(1)$ in norm. By the min-max principle this gives the lower bound in (2). Under either upper hypothesis, $\|(1-P)W'(1-P)\|=o(1)$, by deleting the off-diagonal blocks first when using the singular-value test. In the trace version the first $d^4$ singular values already exhaust the indicated sum of powers.

For a bounded real crossed residual $k$ with vanishing cut on every tag, $\Box k$ has correlation $o(1)$ with every atom by fixing one row and one column as in [input spectrum §4](input-spectrum.md). Compression costs $o(1)$ in $L^2$ for the input and output since both are bounded. Thus $\|W\Box k\|_2=o(1)$. The same Cauchy bound as in [mixed lifts §2](mixed-lifts.md), using zero outside the matching domains, gives the tagged diagonal estimate in sequential form. Equivalently a common modulus tending to zero and a vanishing additive error exist, by a diagonal choice of tolerances.

Equation (5) plus tag cut uniformity supplies (1) of [input counting](input-counting.md) with any positive $\rho$ below the limiting minimum frequency. That criterion gives cubic counts. Equal crossed labels cost $o(n^3)$ by the independent pivot sign test of [tagged profiles §6](tagged-profiles.md), which uses only the tagged diagonal estimate. This proves the theorem along the chosen subsequence and hence by contradiction for the original sequence.

## 5. Relation to the twisted examples

At the exceptional input pivot the $d$ normalized trace-tag indicators satisfy (4) exactly. The orthogonal compression to $\mathcal U$ has the moment (2) at $l=5$ by [input spectrum](input-spectrum.md). This illustrates why one must allow the compression version. For this application the coefficient test (1) needs only the unweighted case of [input tag discrepancy](input-tag-discrepancy.md). The latter's weighted case is used for the sharper numerical bounds, not in this structural criterion. Excluding a dense sparse-count mark in general still requires controlling excess rectangular modes or dealing with failure of (1).

## 6. Only a positive spectral test is necessary

Here are two sufficient replacements for the second hypothesis in §1. They permit large negative eigenvalues.

**A local test.** Use the tags of §2. For each $e$, compress $W$ to rectangles with all four tags equal to $e$, acting on functions symmetric separately in the rows and columns. Require the second largest **positive** eigenvalue to be $o(1)$, using zero if absent. This test may be used along every convergent subsequence of §2. The constant on that sector is an approximate eigenvector of value $\beta^4$ by (3) and (5), and the sector has limiting mass $\pi_e^4>0$ (writing limiting frequencies here). If $k$ is supported on that tag and cut small, the rectangular product $h_k=\Box k$ is supported on that sector with inner product $o(1)$ against this constant. The spectral hypothesis gives
$$
          0\le L(k,k):=\langle h_k,W h_k\rangle=o(1).             \tag{8}
$$
In fact the constant approaches the positive top eigenspace by the spectral theorem. The lower bound in (8) follows from the one-step expression in [one-step signs (1)](one-step-signs.md).

For completeness, (8) on this class suffices for $\|W h_k\|_2=o(1)$. Write $k_s=T_s k$ with zero extension and $g_s=1_{T=e} k_s$. The mean $L^1$ error of this truncation is $o(1)$ by (5), so
$$
                \|W h_k\|_2^2=\mathbb E_s L(k,g_s)+o(1).
$$
Indeed $h_{k_s}=T_s^{\otimes2}h_k$ and all factors are bounded. For typical $s$, $g_s$ has vanishing cut norm since $k_s$ is just a transposed restricted permutation of $k$ and the truncation error is small. Polarize with $z(x,y)=(k(x,y)+r_x c_y g_s(x,y))/2$ and independent fair signs on the row and column parts. All such $z$ are still supported on the tag and cut small, uniformly on typical $s$. By [one-step signs (7)](one-step-signs.md),
$$
    2L(k,g_s)\le 2^8\mathbb E_{r,c} L(z,z)+O(1/n).
$$
This proves the claim. Normalize to unit bounds first if necessary. Test a general tagged residual one tag at a time by linearity in the single crossed position, then apply §4.

**A numerical test not requiring the tags.** Let $\mathcal H$ consist of real rectangular functions symmetric in each pair and of mean zero separately in each of the four coordinates with the others held fixed. Use the orthogonal compression $W_{\mathcal H}$. A sufficient test is
$$
  \boxed{\quad\lambda^+_{\,1+3\binom{d+2}{4}}(W_{\mathcal H})=o(1),\quad}     \tag{9}
$$
with positive eigenvalues ordered decreasingly and padded by zeros. The index is 1 at $d=1$, 4 at $d=2$, and 16 at $d=3$. The full singular test in §1 used index $d^4+1$. The argument below proves that the number of forced positive modes in this compression is at least $3\binom{d+2}4$. If (1) and the first hypothesis hold for a sequence with sparse-count marks of fixed positive density, the left side in (9) must stay bounded away from zero.

## 7. Counting and using the forced modes

Use an orthonormal basis $1,b_1,\ldots,b_{d-1}$ of real functions of the tag with respect to the empirical frequencies. These functions are uniformly bounded. Call entries other than the constant active. Products on the four corners are asymptotically orthonormal by §4, and $W$ acts on them up to $o_{L^2}(1)$ by transposition times $\beta^4$.

Keep just the patterns having an active corner at every row and every column. Each corresponding product differs by $o(1)$ in $L^2$ from its separately centred projection. Indeed, integrating in a given coordinate leaves the mean of one or two incident functions, times bounded factors on the untouched side. With one active function this mean tends to zero in $L^2$ by (6). With two active functions, the squared $L^2$ norm of the mean is an integral on a four-cycle with a cut-small edge, hence $o(1)$ by §3. Apply the four commuting centring projections. Take normalized sums over the orbits of the row and column swaps and transposition. Each gives a vector in $\mathcal H$ after centring, and the resulting vectors are asymptotically orthonormal approximate eigenvectors for $\beta^4$.

For $k=d-1$ active colours, the two-edge supports must be opposite corners, contributing $k(k+1)/2$ orbits. Three-edge supports contribute $k^2(k+1)/2$ by specifying the middle colour and the unordered pair of outer colours. Four active entries give $(k^4+2k^3+3k^2+2k)/8$ orbits by averaging fixed-colouring counts over the eight square symmetries. The sum is $k(k+1)(k+2)(k+3)/8=3\binom{d+2}4$.

Now take a bounded real $f$ of vanishing tagged cut. The product $h_f$ is separately symmetric. Its conditional means on deleting any coordinate tend to zero in $L^2$ by the same four-cycle test with the untagged cut of $f$. Thus passing to the $\mathcal H$ projection costs $o(1)$ in (8). It is asymptotically orthogonal to every forced mode by the tag-matrix test of §4. Under (9) the positive spectral contribution therefore tends to zero. To justify this even when some eigenvalues exceed $\beta^4$, project the approximate eigenvectors onto eigenvalues above $\beta_0^4/2$. This changes them by $o(1)$ and they exhaust that subspace by (9). All remaining positive eigenvalues are $o(1)$. Use (8) and the polarization of §6 on the separate tags to conclude.

In (9) one may also replace $W$ by $1_{\mathcal V} W1_{\mathcal V}$ before compressing to $\mathcal H$, for any subset $\mathcal V$ of rectangles of mass $1-o(1)$. The forced vectors and the tested products are bounded even after separate centring. Consequently the modifications in their images and quadratic forms tend to zero. The nonnegativity in (8) is always applied to the original operator.
