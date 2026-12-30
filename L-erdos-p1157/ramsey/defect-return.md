# Returning from two sampled triples to a marked pair

[CANDIDATE PROOF, depends on the middle projection for the unprojected assertion] Use the law, symbols and bounds of [sparse defects §§1–3](sparse-defects.md). This argument modifies [quadratic return §§2–7](quadratic-return.md). The last comparison will use only a common distribution of row, column and quadratic sum labels. It does not require the pair marginal of the entire reference law to have bounded density.

## 1. Labels and phase separation

Suppose the expectation in sparse defects (2) tends to zero. Pass to the limiting convention of [common unaries §3](common-unaries.md). Let $G$ be the projection of $f$ under $\nu$ onto [defect projection (1)](defect-projection.md), represented in $[0,1]$. Thus
$$
             \mathbb E F(x,y)F(u,v)G(B')G(C')=0.                 \tag{1}
$$
This is the only use of the projection theorem. Take countably many generating products approximating $G$ in $L^2$. Choose a basis $M_l$ of their binary span of bilinear forms modulo bounded alternating rank along the ultrafilter. Each remaining bounded-rank difference splits into common unary terms and private scalars by defect projection §2. Use vector notation
$$
 M=(M_l)_l,\quad Q(t)=M(t,t),\quad P(w,t)=M(w,t)+M(t,w),
 \quad D_j(p)=Q(j)+P(j,p)
$$
in the finite or countable binary product $E$ indexed by the basis, with Haar law $\lambda$. The empty basis is allowed. All nontrivial continuous characters correspond to nonempty finite sums of basis indices with alternating rank tending to infinity.

Form labels $R(r),C(c),S(s),Y(\alpha)$ on the row, column, symbol and private data from all bounded unary and private coordinates needed for the approximation. Use compact metric product ranges and real and imaginary parts. Include $Q(s)$ in $S$. Use the following countable list of frequency sequences, with ties broken arbitrarily at each finite index.

* Include all top $m$ Fourier modes of each test from a countable dense family of continuous symbol cylinder tests for every fixed $m$.
* For every finite bit combination $b$, include each of the top $m$ atoms in the distribution of the linear form $\ell_b(j)=b\cdot P(j,\cdot)$, for every fixed $m$. Use the private law of $\alpha$. Close the list under finite sums.

Write $\pi$ for the label of their bit values, and add $\pi(r),\pi(c),\pi(s),\pi(j)$ to the respective four labels. Add $Q(j)$ and all equality indicators between $\ell_b(j)$ and the listed sequences to $Y$. New symbol bits are deterministic from the conditioning data in the symbol calculations below. These lists suffice, with no iterative enlargement. Denote the limiting private label law by $\rho$.

The limiting joint laws are specified by continuous cylinder moments. Write
$$
     G=g(R,C,S,Y,\beta),\qquad \beta=M(r+j,c+j),\qquad 0\le g\le1.
$$
This is also the conditional expectation of $f$ given these labels. Their bounded cylinder products lie in the closed space being projected onto, and the approximation makes $G$ measurable there. Single-cell identities involving $f$ in the limit include $f$ itself as a further real random variable. Whenever using a measurable function of limiting labels we use its limiting law, with bounded approximation under its true marginal.

## 2. Word and phase laws

Define
$$
 \begin{split}
 B_1&=M(x,y)+Q(x)+Q(y)+Q(j)+M(z,j),\\
 B_2&=M(u,v)+Q(u)+Q(v)+Q(k)+M(z,k),\\
 W_1&=(R(x),C(y),F(x,y),Y(\alpha),B_1),\\
 W_2&=(R(u),C(v),F(u,v),Y(\alpha'),B_2).
 \end{split}
$$
The phase identity checked in [ZeroedMiddles.lean](ZeroedMiddles.lean), theorem sides, uses just $s=u+y+j=x+v+k$ and $z=x+y+j$. It gives
$$
                  \beta_1+\beta_2=B_1+B_2+Q(z)+Q(s).             \tag{2}
$$

In a single reference triple, $R,C,Y$ have product law. Indeed at fixed private data the free row and column are independent. For a centered bounded word test its mean squared projection onto the letters of $J$ is at most $\epsilon$ times its squared norm by orthogonal tensor supports. This applies individually to each word using the required uniform marginal. It suffices to test products, so no independence of $a,b,d$ is needed.

In that triple given $R,C,Y$, the law of $S$ is the uniform-word symbol law conditional on $\pi(s)=\pi(r)+\pi(c)+\pi(j)$, and $\beta$ is an independent Haar draw. In the matched sample given both $W_i$ and $\pi(z),Q(z)$, the common symbol label has the same sampler at
$$
            \pi(s)=\pi(x)+\pi(u)+\pi(z),
$$
and $\beta_1$ is an independent Haar draw. The other phase is given by (2).

To verify the symbol assertions, subtract from each original symbol test its conditional expectation on the first $m$ listed bits on the finite uniform word. The maximum absolute Fourier coefficient of the residual tends to zero in the iterated limit by [unary return (4)](unary-return.md), here just orthogonality and the inclusion of every large frequency. Its mean Fourier maximum after the random freeze also tends to zero by [box slices §3](box-slices.md) applied to the two-direction $U^2$ fourth moment. The frozen symbol on $J$ or $J\cup K$ has the required uniform marginal given the masks. On the free space in a single triple use Parseval on $r,c,r+c$. In the matched setting also fix the ordinary part of $p$. Then $z$ is fixed, $x,u$ on the ordinary part are independent and uniform, and the tests of the two sides separate in them. Apply Parseval to $x,u,x+u+p$ there. The bounds after dropping scalar factors use only the frozen symbol marginal. This proves the claimed kernels by bounded cylinder testing.

For the phase assertions apply [box slices (2)](box-slices.md) to any nonempty finite sum of basis forms on the free space. A fixed minor of any fixed rank survives deletion with probability tending to one. In the matched setting with ordinary $p$ fixed, the cross term of $\beta_1$ is $M(u,x)$ there, other tests including the symbol are separated in $x,u,x+u$. The rank bound gives the required vanishing. Finally $Q(s)$ on a uniform word is Haar independently of $\pi(s)$ since the squared correlation of each nontrivial quadratic combination with a linear character is bounded by the proportion of the radical of its polarization, by differencing once. Use a measurable symbol sampler $\mathcal S(l,q,U)$ given its linear and quadratic labels and a uniform seed $U$.

## 3. Comparing forced and free rows

The joint limiting law of $W_1,W_2,\pi(z),Q(z)$ is given by the following independent-side experiment. Draw $z$ uniform. Given $z$, independently on each side draw private data by their original law, use $p=z+j$ on the first side, and draw a fresh uniform $x$, setting $y=x+p$. On the second side use $p'=z+k$ and fresh $u$ with $v=u+p'$. Compute the displayed side labels using these values.

Indeed, by [sparse defects (4)](sparse-defects.md), at disjoint masks $z$ is already independent uniform given both private data. On each side the only discrepancy is in the rows at the frozen positions. Test by products of cylinder functions of the individual labels and characters of $B_i$. At fixed $p$ the row-dependent part on the first side is a function just of $x,p$, since $y=x+p$ and the private part $Q(j)+M(z,j)$ of $B_1$ is scalar. The forced letters are
$$
             x_J=p_J+b,\qquad x_K=a'.
$$
These are jointly uniform given $p$ and the disjoint masks after averaging the private data. In fact $p$ is uniform independently of those data. Thus the mean absolute error in replacing that conditional row test by the full row mean is at most $\sqrt{2\epsilon}$ for unit bounds, by tensor supports on $J\cup K$ averaged with the disjointness indicator under independent masks. Drop other bounded factors **before** this estimate. For the other row use $p'$ with $u_J=a$ and $u_K=p'_K+b'$. Discard intersections at cost $o(1)$. This proves the claimed identity of limiting laws. A general test coupling the private letter and the row before using tensor supports would be invalid.

Take a limit of the random conditional side measure given $z$, jointly with $\pi(z),Q(z)$, and call this parameter $Z$. Given $Z$ the sides are iid and each row label has its unconditional law, since the finite conditional row is exactly uniform. Unconditionally one side is also obtained by taking independent uniform $x,y$ and independent fresh private data, then $z=x+y+j$. Thus $R,C,Y$ have product law and
$$
              Q(z)\text{ is Haar independently of } (R,C,Y).      \tag{3}
$$
For (3) fix the private data. Any nontrivial character of $Q(x+y+j)$ has cross term given by the polarization in $x,y$, of diverging ordinary rank $r_0$. The associated normalized bilinear sign operator has norm $2^{-r_0/2}$ by orthogonality. This suffices against row and column tests, without the mark.

We will also use a different consequence. Under the original single-triple law write $\gamma$ for its private data, $i$ for its padded defect, and $p=r+c$. Then
$$
        Q(p)\text{ is Haar independently of }(R,C,Y(\gamma),D_i(p)).
                                                                    \tag{4}
$$
At fixed private data the derivative test is a character of $p$ up to a scalar. The same operator argument works on the free space by a surviving minor. Neither (3) nor (4) includes independence of a mark. In particular $(R,C,Q(p))$ has exactly the same limiting product law under the reference triple and under an independent uniform pair.

## 4. Row and phase changes of measure

In the limit draw independent $q,T\sim\lambda$ and a uniform seed $U$, independent of the two sides. By §2, (1) is the mean of the product of the outer marks and the following two evaluations of $g$,
$$
\begin{split}
 &(R_2,C_1,\mathcal S(\pi(u)+\pi(y)+\pi(j),q,U),Y_1,T+B_1),\\
 &(R_1,C_2,\mathcal S(\pi(x)+\pi(v)+\pi(k),q,U),Y_2,T+B_2+Q(z)+q).
\end{split}                                                       \tag{5}
$$
The two frequency arguments agree. Use the two bounded tilts of [quadratic return §5](quadratic-return.md). Here are the details to fix the conditioning order.

First tilt by $\sum_B1_{\{R_1,R_2\in B\}}/\mu(B)$ over positive bins of increasing finite generating partitions of the row law $\mu$. At fixed partition this is bounded so the nonnegative integral stays zero. Given $Z$, one can equivalently choose a bin by $\mu$, then take two independent sides conditioned on that bin. Single-side marginals are unchanged. Replace the row of each evaluation including its frequency argument by its own row, so both new frequency arguments equal $\pi(z)$. The cost tends to zero as the bins refine. In the individual error use Haar translation to regard the last input as independent of all other inputs and drop other bounded factors. The two rows given the bin, own column and own private label are iid in the bin. This follows from the constant conditional row marginal on the opposite side given $Z$ and the product single-side law. Apply conditional variance convergence to the resulting fixed bounded function of row, column, private label and independent seeds.

For fixed $h$ further tilt by the reciprocal probability of agreement of $q,Q(z)$ in the first $h$ available bits times the indicator of agreement. First let the row bins refine at fixed $h$, since the bound for this tilt depends on $h$. Replace $q$ by $Q(z)$ in both symbol functions and the second phase. The error tends to zero with $h$, uniformly in the first tilt. In each single-side marginal, given $R,C,Y$, the two values are independent Haar completions of the same uniform prefix by (3). For the symbol change apply conditional variance convergence with these prefixes, treating the phase input as independently Haar. For the final phase change use approximation by conditional expectation on the phase prefix and all other arguments, since the two phase inputs agree on that prefix and have the same independent Haar marginal. The tilts preserve the single-side laws throughout.

Now the product is that of identical evaluations on two iid sides given $Z$, the row bin and the independent seeds $T,U$. Jensen bounds it from below in mean by the square of the single-side mean. The latter is independent of both tilts. Absorb $B_1$ into $T$ in this single mean. Put
$$
 h_{r_0,c_0,y_0}(q)=
    \mathbb E_{U,T} g(r_0,c_0,\mathcal S(l+\pi(j),q,U),y_0,T),
       \qquad l=\pi(r)+\pi(c)
$$
where $r_0,c_0,y_0$ denote labels with the indicated frequency bits. The conclusion is
$$
     \mathbb E_{\rm pair,fresh} F(x,y)
                h_{R(x),C(y),Y(\alpha)}(Q(p)+D_j(p))=0,         \tag{6}
$$
for an independent uniform pair $x,y$, $p=x+y$ and independent fresh $\alpha$. On the **original** reference triple, §2 and the conditional expectation property give
$$
 \mathbb E_\nu[f\mid R,C,Y(\gamma),Q(s)]
                  =h_{R,C,Y(\gamma)}(Q(p)+D_i(p)).               \tag{7}
$$
The two evaluations of $h$ are under its natural product marginals by (3),(4).

## 5. Conditional derivatives only on the uniform pair

Say $b$ is recorded at a private label $y_0$ when the linear form $\ell_b(j)$ is one of the listed sequences there, using the equality bits of §1. Define the affine set
$$
 K(y_0,l)=\{d_0\in E:\ b\cdot d_0=b\cdot Q(j)+\ell_b(j)(p)
                 \text{ for every recorded } b\},                \tag{8}
$$
where $l=\pi(p)$ supplies all recorded evaluations. On the uniform pair in (6), given $R,C,F,Q(p)$ the fresh private label has law $\rho$. Given also this label the conditional law of $D_j(p)$ is Haar on (8). On the original reference triple we need only
$$
                       D_i(p)\in K(Y(\gamma),\pi(p)).             \tag{9}
$$

To see the Haar assertion fix $b$ and discard the top $m$ atoms of $\ell_b(j)$. On the rest for any private test $|d|\le1$ the average of $d(Y(\alpha))(-1)^{b\cdot D_j(p)}$ with the remaining indicator over fresh data has Fourier coefficients of total absolute mass at most one and maximum at most $1/(m+1)$. Since $p$ here is **exactly uniform**, its mean square is at most $1/(m+1)$. This bounds the pairing with every bounded old test of $x,y$. Pass to the limit then let $m$ grow. Outside this countable union the chance of equality to any other listed frequency is zero by the atom bound. Hence the conditional mean of the sign is zero on the unrecorded set. Recorded constraints hold identically, also giving (9). The recorded combinations form a subspace up to null events by closure under sums. Finite Fourier inversion on each prefix gives Haar measure on (8), denoted by $\lambda_{y_0,l}$, with full support there. In particular no equality of the old and fresh derivative laws is assumed.

## 6. Overlap on the three pair labels

Put
$$
 H_{r_0,c_0}(q)=\int \rho(dy_0)\int_{K(y_0,l)}
                h_{r_0,c_0,y_0}(q+d_0)\,d\lambda_{y_0,l}(d_0).
$$
All conditional kernels are used up to their natural null sets. By §5, (6) becomes $\mathbb E_{\rm pair} F H_{R,C}(Q(p))=0$. On the original reference triple one has almost surely
$$
           H_{R,C}(Q(p))=0\quad\Longrightarrow\quad
                    h_{R,C,Y(\gamma)}(Q(p)+D_i(p))=0.            \tag{10}
$$
Indeed, for typical $r_0,c_0$ let $B$ be the zero set of $H_{r_0,c_0}$. By nonnegativity and Fubini, for $\rho$-almost every $y_0$,
$$
        \int_B h_{r_0,c_0,y_0}(q+d_0)\,d\lambda(q)=0
$$
for $\lambda_{y_0,l}$-almost every $d_0$. The left side is continuous in $d_0$ by continuity of translations in $L^1(E,\lambda)$, so it vanishes on the whole support (8). The original private label has law $\rho$ independently of $R,C$. Apply (9), then (4), proving (10). This use of support does not assert absolute continuity in infinitely many bits. By (7), the right side of (10) can hold only on $f=0$ up to null sets, by nonnegativity.

Consequently zero integral forces **mutual singularity** of the two finite measures
$$
 \mathcal L_{\nu,f}(R,C,Q(r+c))\quad\text{and}\quad
 \mathcal L_{\rm pair,F}(R,C,Q(x+y)),                            \tag{11}
$$
where the subscripts mean weighting by the indicated mark before taking the label law. The first is supported where $H>0$ and the second where $H=0$. Sparse defects (1) gives domination of the first by $L$ times the second on these labels. Indeed it gives that inequality on all nonnegative continuous tests at every finite index, hence on Borel sets of the limiting compact label space. This contradicts positive mass of the first measure. Together with [defect projection](defect-projection.md) this proves the candidate.

The stronger obstruction (11) did not use any pointwise comparison of the two marks. Both measures have densities at most one on the **same product probability** by (4). In particular even without sparse defects (1), a sum of the two densities in the original experiments bounded above one by a fixed positive margin forces positive return. Another consequence is a uniform structured separation test, developed separately. The proof gives no explicit bound on the number of labels.
