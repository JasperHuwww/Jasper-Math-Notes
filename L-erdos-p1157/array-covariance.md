# Exponential growth after subtracting the independent matching law

[PROOF, provisional hand proof] This combines the nonnegative test of [ambient moments](ambient-moments.md) with a single-coordinate comparison inspired by [return covariance §§4–5](return-covariance.md). It works directly with a containing table. Section 5 proves the unweighted version on arbitrary hosts. The selected-label proof also allows changing the comparison law with the shape as in §6.

## 1. Statement

Use the notation and hypotheses of [ambient moments §1](ambient-moments.md), including the density-$\delta$ mark with subcubic ordered reciprocal crossings in the specified orientation. Use distinct tuples on each axis. At square shape $k,k$ let $U_{st}$ pull back by
$$
          (\mathbf x,\mathbf y)\longmapsto
                       (M_t^{-1}\mathbf y,M_s\mathbf x).
$$
Use zero off the domain. For a nonempty label set $J$ write
$$
 D_k(J)=\mathbb E_{s\in J}U_{ss}
                 -\mathbb E_{s,t\in J}U_{st},\quad
 L_k(J,p)=\sum_{j\le 2^{k^2}}\sigma_j(D_k(J))^p.                 \tag{1}
$$
In the second average draw independently. For a criterion involving the host alone put
$$
 \mathcal B_p=\lim_{\xi\downarrow0}\liminf_{k\to\infty}
    \left(\limsup_{n\to\infty}
              \max_{|J|\ge\xi n} L_k(J,p)\right)^{1/k^2}.
$$
Then for every $p\ge2$,
$$
                     \mathcal B_p\ge 1+(\delta/(1-\delta))^p.     \tag{2}
$$
The limit in $\xi$ exists by monotonicity and the norm bound $2$. The local rectangle version of [ambient moments §6](ambient-moments.md) holds as well. If the mark has all three projection cuts $o(1)$ from $1/2$, the **single** choice $J=Z$ suffices for the bound $2$ in (2). In this last case if the unweighted growth is less than two on a host family then a strict half gap with cubic supersaturation follows for the simultaneous three-orientation problem by [half cap §7](half-cap.md). We do not assume the ambient table has small unmarked angle count.

## 2. A common set of labels

Take the subsequence, bounded real $S$ of vanishing cut norm, and $0<r<r_0$ of [ambient moments §§2–3](ambient-moments.md). Let $J$ consist of the resulting positive fraction of labels. It is fixed before the shape is chosen. Put $z=r^{p-1}$. In the independent-index convention define
$$
 Z_k(s,t)=\mathbb E_{\mathbf x,\mathbf y}
   1_{\rm defined}\prod_{i,j=1}^k
     (1-z S(x_i,y_j) S(M_t^{-1}y_j,M_s x_i)).
$$
It is nonnegative, bounded by a constant depending on $k,r_0$. Here and below changing to distinct tuples in a fixed bounded integral costs $o(1)$ for fixed $k$. By the per-label calculation in [ambient moments §4](ambient-moments.md),
$$
                 Z_k(s,s)\ge c^{2k}(1+r^p)^{k^2}\quad(s\in J).   \tag{3}
$$
The same arguments work if (3) holds on all but $o(n)$ labels of $J$. In the half case use $S=2F-1$. The marked matching sizes are $(1/2+o(1))n$ apart from $o(n)$ exceptions, and the mean of $-SS'$ on the marked rectangle is $1-o(1)$ apart from $o(n)$ exceptions, by the cut of $F$ and scarcity. Thus $J=Z$ works for every fixed $r<1$.

## 3. Slices of a product test

For each fixed $l\ge1$ sample a parameter $\omega=(s,x_1,\ldots,x_l)$ with $s$ uniform in $J$ and the rows independent uniform. On the event $M_s x_i$ all exist use the vertex functions
$$
 b_\omega(v)=\prod_i S(v,M_s x_i),\qquad
 c_\omega(y)=\prod_i S(x_i,y).
$$
Otherwise use zero. They are bounded by a constant depending on $l$. Define
$$
        \lambda_t(\omega)=n^{-1}\sum_{v\in{\rm dom} M_t}
                   b_\omega(v)c_\omega(M_t v).
$$
For each fixed $l$ we have
$$
    \mathbb E_\omega
       |\mathbb E_{t\in J} h(t)\lambda_t(\omega)|=o(1)
                          \qquad\text{uniformly for }|h|\le1.    \tag{4}
$$
Indeed the matrix representing this weighted average between $b,c$ relative to uniform vertex measures has entries bounded by $n/|J|$ since at most one label matches any given two vertices. Take absolute values after summing in $y$, paying the uniform bound on $b$ and dropping the domain constraint on $s,\mathbf x$. For each $v$ and all fixed $x_i$ except the first, the mean over $x_1$ of the absolute average in $y$ is $o(1)$ by cut smallness of $S$. The sign selecting the absolute value is a row test. This proves (4).

Consequently
$$
             \mathbb E_{t,t'\in J}
              |\mathbb E_\omega\lambda_t(\omega)
                         \lambda_{t'}(\omega)|^2=o(1).             \tag{5}
$$
Indeed expand with an independent parameter $\omega'$. This gives the mean over $\omega,\omega'$ of the square of $\mathbb E_t\lambda_t(\omega)\lambda_t(\omega')$. Fix $\omega'$ and use (4) and boundedness. No independence of the two test functions within one $\omega$ was used.

## 4. Two alternatives

Pass to a further subsequence where $\mathbb E_{\omega,t\in J}\lambda_t(\omega)^2$ converges for each fixed $l$.

**All these limits vanish.** For every fixed $k$,
$$
                      \mathbb E_{s,t\in J} Z_k(s,t)\le1+o(1).     \tag{6}
$$
Expand over subsets of the $k^2$ positions. The empty subset contributes at most one. For each nonempty subset take a nonempty column. Fix $s,t$ and all the rows, then sum in that column variable. Its contribution including its domain is exactly $\lambda_t(\omega)$ for the incident list of rows, with the other row domain restrictions still to be imposed. All remaining factors are bounded for fixed $k$. The mean absolute contribution vanishes by the assumption. This proves (6).

Apply the expansion and trace inequality in [ambient moments §4](ambient-moments.md) with $D_k(J)$ in place of the host walk. Hölder gives
$$
 c^{2k}(1+r^p)^{k^2}-1
       \le (1+r^p)^{k^2/p'}\limsup_n L_k(J,p)^{1/p},\qquad
                  p'=p/(p-1).                                   \tag{7}
$$

**Some limit is positive.** Fix such an $l$ and call the limit $a>0$. For fixed $k$ compare instead
$$
  \mathbb E_{\omega,s\in J}\lambda_s(\omega)^2 Z_k(s,s)
      -\mathbb E_{\omega,s,t\in J}
                  \lambda_s(\omega)\lambda_t(\omega) Z_k(s,t).
                                                                    \tag{8}
$$
The dummy labels $s,t$ here are independent of the label inside $\omega$. The second term is $o(1)$ by (5) and boundedness at fixed $k$. The first term is at least $(a-o(1))c^{2k}(1+r^p)^{k^2}$ by (3), including when (3) has $o(n)$ exceptions.

For each fixed $\omega$ realize the difference by adjoining **one** row and **one** column to the arrays. Multiply each input test in the expansion of $Z_k$ by
$b_\omega(x_{k+1})c_\omega(y_{k+1})$ and each output test by the same function of the two output vertices. On $U_{st}$ their integral on the two fresh variables is $\lambda_s(\omega)\lambda_t(\omega)$, because the fresh row uses $M_s$ and the fresh column uses $M_t^{-1}$. It is a square on the common-label term. The replacement of the full independent integral by distinct tuples costs $o(1)$ uniformly in $\omega$ at fixed shape.

The test maps of [ambient moments §2](ambient-moments.md) have norms bounded by a constant depending on $l,r_0$ times $1+o(1)$ after this multiplication. In the independent convention this is tensoring with a bounded vector. The Gram errors from coincidences are uniform at each fixed $k$. Apply the trace bound **before** averaging $\omega$. There are just $2^{k^2}$ test columns, at most the cutoff in shape $k+1$. We get
$$
       a c^{2k}(1+r^p)^{k^2}
       \le C_{l,r_0}(1+r^p)^{k^2/p'}
                   \limsup_n L_{k+1}(J,p)^{1/p}.                  \tag{9}
$$
In (7) or (9), take roots as the shape grows. The shift of one in (9) does not change the rate. Both alternatives give rate at least $1+r^p$ on this same sequence of label sets of positive lower proportion. Taking the maximum in (2) accommodates the dependence of $J$ on $r$. This proves (2). The proof gives no upper estimate for general hosts.

## 5. Removing the label selection altogether

In fact (2) holds for the **unweighted** operator $D_k(Z)$ of every containing partial table. Neither a degree floor on all its matchings nor a regularity assumption on the mark is needed. This section supersedes the restriction on $J$ in §1. It also covers the local rectangle version of [ambient moments §6](ambient-moments.md).

Write $d_s=|M_s|/n$ for the host degree fraction and
$$
     B_p^\circ=\liminf_{k\to\infty}
       \left(\limsup_{n\to\infty} L_k(Z,p)\right)^{1/k^2}.
$$
We prove
$$
                    B_p^\circ\ge 1+(\delta/(1-\delta))^p.         \tag{10}
$$
In (3) work on the good labels as before. In **all** averages below and in the slice experiment (4)–(5) use every label, with uniform law. Write $b=1+r^p>1$. We have $\mathbb E_s Z_k(s,s)\ge c_0^{2k} b^{k^2}-o(1)$ by nonnegativity and (3), for one $c_0>0$ on the chosen subsequence.

Fix $1<b_1<b$. If for every fixed $k$ one has
$\limsup_n\mathbb E_{s,t} Z_k(s,t)\le b_1^{k^2}$
on this subsequence, use (7) with $b_1^{k^2}$ instead of one on the left. This proves $B_p^\circ\ge b$.

Otherwise fix a side $m$ where that upper bound fails. On a further subsequence a fixed positive fraction of ordered pairs $s,t$ have
$$
                         Z_m(s,t)> b_1^{m^2}.                    \tag{11}
$$
Indeed $Z_m$ is bounded independently of $n$. We use three facts.

**Persistence.** For $k\ge m$,
$$
                       Z_k(s,t)\ge Z_m(s,t)^{k^2/m^2}.           \tag{12}
$$
This is for independent draws with replacement. Incorporate the domain by setting the single-position nonnegative kernel to zero outside it. This gives exactly the desired product for rectangular shapes with both sides nonempty. Holding one side fixed, the integral is the moment of a nonnegative function at the exponent given by the other side. Apply power-mean monotonicity successively in the two sizes. Also (11) forces $d_s,d_t$ bounded below by a positive constant, since $Z_m\le(d_s d_t)^m(1+z/r_0)^{m^2}$.

**Detection.** For some fixed $1\le l\le m$, there is a positive fraction of pairs satisfying (11) on which
$$
                      A(t)=\mathbb E_\omega\lambda_t(\omega)^2
                                         \ge a_0>0.             \tag{13}
$$
For each pair in (11), expand at size $m$ as for (6). The empty term is at most one. A nonempty term must contribute at least $(b_1^{m^2}-1)/2^{m^2}$ in absolute value. Integrating a nonempty column first bounds this by a fixed constant times the mean of $|\lambda_t(s,\mathbf x)|$ over its incident rows. Thus the mean of the square at that fixed $s,t$ is bounded below. Pigeonhole $l$ on a positive fraction of pairs, taking a subsequence. Keep those $t$ with a positive fraction of the corresponding $s$. This retains a positive fraction of pairs and proves (13), with the parameter label inside $\omega$ now averaged independently over all labels. By (12) we obtain for all fixed $k\ge m$
$$
                \mathbb E_{s,t} d_s^2 A(t) Z_k(s,t)
                                       \ge c_2 b_1^{k^2}.        \tag{14}
$$
Here $c_2>0$ is independent of $k$. Detecting at one fixed size **before** sending $k$ to infinity permits this uniform lower prefactor.

**Two comparisons with the same diagonal.** At shape $k+2$ append two new rows and two new columns to the signed tests in (7) of [ambient moments](ambient-moments.md). On an appended row one may test $b_\omega$ on its input row and $c_\omega$ on its output column, giving $\lambda_s$. On an appended column reverse the two tests, giving $\lambda_t$. The unused tests put ones on both ends and give $d_s$ or $d_t$. The parameter $\omega$ is independent of the actual labels. Use these two choices:
$$
\begin{array}{c|c|c}
  &\text{two row factors}&\text{two column factors}\\ \hline
  I   & d_s^2                 &\lambda_t^2\\
  II  & d_s\lambda_s          &d_t\lambda_t
\end{array}                                                       \tag{15}
$$
For each choice take the common-label minus independent-label pairing with $Z_k$ and average over $\omega$. Exactly as in §4 each absolute pairing is bounded by
$$
          C_{l,r_0} b^{k^2/p'} L_{k+2}(Z,p)^{1/p}+o(1).
$$
The two common-label terms are identical. The independent term of $II$ tends to zero by (5), Cauchy and boundedness of $Z_k$ for fixed $k$. The independent term of $I$ is (14). Subtraction gives
$$
          c_2 b_1^{k^2}\le 2 C_{l,r_0} b^{k^2/p'}
                         \limsup_n L_{k+2}(Z,p)^{1/p}.             \tag{16}
$$
The passage from independent tuples to distinct tuples is made for **each** bounded test, with $k$ fixed and $n$ tending to infinity. In particular no exact independence of the two new coordinates is asserted under distinct sampling.

Taking roots in (16) gives $B_p^\circ\ge b_1^p/b^{p-1}$. In either case this last bound holds for every $b_1<b$ exceeding one. Let $b_1\uparrow b$, then $r\uparrow\delta/(1-\delta)$. The right sides involve no subsequence-dependent constants. This proves (10).

Thus $B_p^\circ<2$ suffices for a strict half gap already for **one** pivot orientation. At any positive density the smaller threshold in (10) gives cubic supersaturation on all marks. No general upper bound excluding equality has been proved here.

## 6. Other comparison distributions

For a probability law $\nu_n$ on $Z^2$ replace the second term of $D_k(Z)$ by $\mathbb E_{\nu_n} U_{st}$. Suppose the law is uniformly absolutely continuous with respect to the uniform product: every sequence of sets of $o(n^2)$ pairs has $\nu_n$-mass $o(1)$. No independence or symmetry is required. Then (10) holds for the new difference operators, assuming the **same comparison law at every shape**.

Indeed (5) kills the independent term of $II$ also under this law, by boundedness for fixed $k$. If (11) has positive mass for the new law it has positive mass for counting measure. For the detection step, first pigeonhole $l$ in the new measure. In this fixed event drop all $t$ with fewer than $\epsilon n$ corresponding $s$. This loses at most $\epsilon n^2$ pairs, so for sufficiently small fixed $\epsilon$ leaves positive mass for the new law. This gives (13) with the original independently chosen uniform label in $\omega$. Use (12) on these same pairs at all larger shapes. This proves the claimed extension.

Two variants allow the comparison distribution to vary arbitrarily with the fixed shape, keeping uniform absolute continuity only as $n\to\infty$ at each shape.

* In the selected-label version of §§2–4 use any such laws supported on $J^2$. If the slice limits vanish, all nonempty terms in (6) tend to zero in absolute mean under uniform independent labels, so also under the new law. Otherwise (5) suffices in (8). This includes $J=Z$ at the subcubic half endpoint.
* If the **host** satisfies [box concentration §4](box-concentration.md) in the form (19) of [two probes](two-probes.md), use $J=Z$ at **every** marked density. In fact (6) always holds then. For any fixed $l$ take the sign of $\lambda_t(\omega)$ as a function of $t$ at fixed $\omega$. The mean absolute slice is an average of trilinear tests of the host with factors $b_\omega,c_\omega$ and this sign. Approximate $n1_T$ to any fixed accuracy on bounded product tests by a step function on boundedly many bins with bounded values. To do this use box concentration §2 with $L$ large enough for (19) to make the heavy loss small, and a small fixed cut tolerance. Now each term of the approximation is negligible in $\omega$-mean: the integral of $c_\omega$ on any one bin is small in absolute mean by freezing all rows but $x_1$ and using the cut norm of $S$. Thus $\mathbb E_{\omega,t}|\lambda_t|\to0$ and the vanishing alternative applies. Here the estimate (3) is needed on just a positive fraction of the labels. Nonnegativity on the rest suffices because the fresh-variable comparison (8) is unnecessary.

In particular the latter class admits a criterion in terms of **arbitrarily accurate approximation at each fixed shape**. If at every fixed square shape the common move can be approximated arbitrarily closely in operator norm in upper limit by comparators of the above kind, choose errors, for example, $\exp(-k^2)$ at size $k$. Then all positive-density marks have cubic supersaturation. For this corollary the errors need only go to zero at a rate making the moment threshold strict.

## 7. Calibration on a group

For a full multiplication table of a finite group of order $n$, at every shape $k,k$ the raw walk has at least $((n-1)_{k-1})^2$ singular values one. The two sets of relative coordinates are unchanged up to bijection and interchange, independent of the matching. This explains why growth of the uncentered singular moments alone has limited scope.

More precisely, for $x'_j=t y_j^{-1}$ and $y'_i=x_i^{-1}s$, the relative coordinates $(x'_1)^{-1}x'_j=y_1y_j^{-1}$, $y'_i(y'_1)^{-1}=x_i^{-1}x_1$ are independent of $s,t$. They are uniform and independent of the two first coordinates in either tuple space. Thus up to isometries a comparison of the two laws is a direct sum of $((n-1)_{k-1})^2$ identical first-coordinate comparisons.

For uniform independent labels the latter operator subtracts the constant projection from
$$
                      f\longmapsto
          \mathbb E_u f(u,x^{-1}u y).
$$
Its nontrivial singular values are $1/d$, $d^4$ times for each nontrivial irreducible of degree $d$. Indeed expand $f(u,v)$ in the orthonormal basis $\sqrt d\,\pi(v)_{ij}$. For a coefficient $f_{ij}(u)$ the output coefficients on $\sqrt d\,\pi(x^{-1})_{ia}\sqrt d\,\pi(y)_{bj}$ are $d^{-1/2}\mathbb E_u f_{ij}(u)\pi(u)_{ab}$. The extra factor $d^{-1/2}$ follows by Schur orthogonality in $u$, and the outputs for distinct indices and irreducibles are orthogonal. Thus along growing group orders $B_p^\circ=0$ if the least nontrivial degree tends to infinity, and $B_p^\circ=2$ if it stays bounded on a subsequence. In the latter case the multiplicity at each fixed $k\ge2$ already exceeds the cutoff for large $n$ on that subsequence.

The more flexible comparison of §6 removes this particular obstruction when for each fixed $D$ the number of irreducibles of degree at most $D$ stays bounded. Here is a direct check.

1. For a symbol function $w$ bounded by one, the convolution kernel $w(xy)$ has, outside degrees $\le D$, operator norm at most $1/\sqrt D$ by Schur orthogonality and the regular representation decomposition. Equivalently expand in the same matrix coefficients and bound each Fourier matrix by its Hilbert–Schmidt norm. On the low degrees the absolute value of the projected function is bounded by a constant depending on $D$ and the number of these irreducibles, by Cauchy. Thus on a vertex box of proportions $u,v,w_0$ the mass of the table in $n^2$ units is at most $C_D u v w_0+1/\sqrt D$ by applying this to the symbol indicator (each coefficient is bounded by $\sqrt d\,w_0$). This estimate on a single box does **not** by summation give (19), since the number of boxes could depend on $D$. Instead, for each fixed accuracy use the preceding Fourier truncation directly on the trilinear tests in §6: each term in low degree separates in the two vertices, and the number and norms of the vertex factors are bounded at this accuracy, independently of the varying symbol test. The cut estimate on $c_\omega$ kills these terms, while the error is $O_l(1/\sqrt D)$. This proves (6) without (19).
2. Draw $s$ uniformly and $t=s g$ with $g$ uniform in the simultaneous neighborhood $\|\pi(g)-I\|_{\rm op}\le\epsilon$ for all degrees $\le D$. Its size is a positive fraction uniformly in $n$ by a finite covering of the bounded product of compact unitary groups. Indeed two elements in the same small bin have quotient in this neighborhood. This law has bounded density relative to the product. At the first coordinates the operator now evaluates $f(u,x^{-1}u y g^{-1})$, using $u=t y^{-1}$. On degrees $\le D$ it differs from the common operator by norm at most $\epsilon$. On higher degrees the difference has norm at most $2/D$ by the singular values above and contraction of translation averages. The same holds at every fixed shape by the relative coordinate identity.

Choosing $D$ large and $\epsilon$ small separately for each fixed shape proves cubic supersaturation by this route on those families. It does not settle the fixed-density problem for unrestricted groups. This calibration uses only the finite group representation inputs of [group gap](group-gap.md).

[DATA] [Finite checks](code/check_codex_array_covariance.py) include 1,032 power inequalities, 188 strict detections, 5,160 literal extra-coordinate sums and 240 weighted comparisons. They include the second and fourth spectral moments and 5,473 translation and relative-coordinate identities on $C_3,S_3,D_8$. The asymptotic implications are hand arguments.
