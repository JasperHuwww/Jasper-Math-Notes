# Products of label tests on arbitrary dense tuple lists

[JOINT PROOF, provisional] We use [marked comparison characters §7](../marked-comparison-characters.md) as input. Sections 1–3 are independent finite arguments. The key is to average signed row and column tests, then square the average before applying an assertion for nonnegative marks. A second step uses tests with a fixed positive correlation to prevent a loss depending on the size of a net.

## 1. The setting and result

Use uniform averages on two finite parts $X,Z$ of order $n$ and a fixed allowed set of cells $E_0\subseteq X\times Z$. A mark $B$ is a subset of $E_0$, identified with its indicator. We will also use weights $0\le B\le 1_{E_0}$. For a rectangle $\mathcal R=(y,y',z,z')$, with replacement, use $B_{\mathcal R}$ for the product of the four entries. For a table $f$ put
$$
      \mathcal C(f)=\mathbb E_{\mathcal R} f_{\mathcal R}.
$$
It is nonnegative, by taking a square after fixing the two columns. It is convex on real matrices. Indeed it is the fourth power of the Schatten 4-norm of $f/n$, or apply Cauchy twice to the four-linear expansion. Multiplication by a row sign and a column sign leaves it unchanged.

A probe is a sign table $q_i$ defined on $E_0$, extended by $1$ elsewhere. For a finite probability law $U$ on probes write
$$
  \chi_i(\mathcal R)=(q_i)_{\mathcal R},\quad
  c_U(\mathcal R)=\mathbb E_{i\sim U}\chi_i(\mathcal R),\qquad
  \Delta_U(B)=\mathbb E_{\mathcal R} B_{\mathcal R} c_U(\mathcal R)^2
            =\mathbb E_{i,j\sim U}\mathcal C(Bq_iq_j).
                                                                    \tag{1}
$$
The two draws are independent. In particular every entry of the pair kernel in (1) is nonnegative, including when the two probes are different. If $U$ and $V$ are independent families, denote the product probe by $U V$ with mean rectangle function $c_U c_V$.

Suppose that along a sequence, for every fixed $\eta,\delta>0$, any subset of at least an $\eta$ fraction of the index set, with uniform law $U$, has
$$
            \inf_{\mathbb E B\ge\delta}\Delta_U(B)\gg_{\eta,\delta}1     \tag{2}
$$
on indicator marks, uniformly for large $n$. The same condition may be given for several different families on the same allowed cells.

**Theorem.** For any fixed $a\ge1$ take $a$ families having (2), allowing repeated families. For every list $\Lambda$ of tuples of density at least $\eta$ in the product of the index sets, take the law of the probe
$$
                 q_{\mathbf i}=\prod_{j=1}^a q_{i_j}
                           \qquad(\mathbf i\text{ uniform on }\Lambda).
$$
Then (2) holds for this law with constants also depending on $a$ and the families. The list may impose arbitrary dependencies among its coordinates, including conditions chosen after seeing the tables and the mark. The two tuples in (1) are still independent samples from that list.

## 2. A product estimate that does not lose the size of one list

For any probe law $U$ and indicator mark $B$ put $d=\Delta_U(B)$. There exists a weight $0\le W\le B$, depending on $U,B$ only, with
$$
 \boxed{\quad \mathbb E W\ge d^2,\qquad
                 \Delta_V(W)\le\Delta_{UV}(B)
                  \quad\text{for every probe law }V .\quad}        \tag{3}
$$
Take $v=q_iq_j$ for two independent $U$ probes. Choose signs $s_v(y),t_v(z)$ with
$$
           \mathbb E Bv s_v t_v\ge\mathcal C(Bv).
$$
Fixing $y',z'$ in the rectangle supplies bounded separated tests, absorbing the remaining corner as a scalar. At least one choice attains the average, and independent sign rounding can only increase the best value. Let $M=\mathbb E_v v s_v t_v$ and put $W=B M^2$. Then $\mathbb E BM\ge d$ and $\mathbb E BM^2\ge d^2$ by Cauchy. For any probes $q,q'$ from $V$, convexity and the sign invariance give
$$
 \mathcal C(Wqq')\le\mathbb E_{v,v'}\mathcal C(Bvv'qq').
$$
Here $M^2$ is the average with **independent** copies $v,v'$ and their row and column signs. The signs cancel in each rectangle without any independence between their values at its vertices. Average in $q,q'$ to obtain
$$
        \Delta_V(W)\le\mathbb E_{\mathcal R} B_{\mathcal R} c_U^4 c_V^2
                          \le\Delta_{UV}(B) .
$$
A single copy of $M$ could change sign and would not give the needed weight.

A lower bound in (2) extends to $W$ of mass at least $\delta$ using the lower bound for indicator marks of mass $\delta/2$, up to $o_\delta(1)$. Retain each cell independently according to $W$. Repeated axes have probability at most $2/n$, and on distinct axes the expected product is the product of the probabilities. The fraction retained has variance at most $1/(4n^2)$, proving the assertion by Chebyshev. In particular (3) turns a fixed lower bound on $d$ into a lower bound for $\Delta_{UV}(B)$ depending only on that bound and the constants for $V$. No minimum individual atom or lower list density for $U$ enters this step.

## 3. Correlated tuples

Proceed by induction, with the case $a=1$ given. Split the first index $i$ from the other coordinates and let $\Lambda_i$ be its fibre. A set $I'$ of at least an $\eta/2$ fraction of all first indices has fibre density at least $\eta/2$. Fix the mark $B$ of mass at least $\delta$. Use
$$
        \langle F,G\rangle_B=\mathbb E_{\mathcal R}B_{\mathcal R}F G
$$
and its seminorm. With $U'$ uniform on $I'$, we have $\Delta_{U'}(B)\ge d_0>0$ uniformly by hypothesis. Keep the indices with
$$
               \langle\chi_i,c_{U'}\rangle_B\ge d_0/2.
$$
This retains at least a $d_0/2$ fraction inside $I'$, since the average is at least $d_0$ and each term is at most one. For **any** nonempty subset of these indices with uniform law $U$, Cauchy now gives $\Delta_U(B)\ge d_0^2/4$, regardless of the subset size.

Let $\phi_i$ be the rectangle mean function of the product probes on $\Lambda_i$. For every retained $i$ and every such $U$, by (3), the thinning step and induction applied to $\Lambda_i$ on the resulting mark,
$$
                        \|c_U\phi_i\|_B\ge b>0                     \tag{4}
$$
uniformly. The weight supplied by (3) has mass at least $d_0^4/16$. In particular $b$ is fixed **before** choosing the following approximation accuracy.

The functions $\phi_i$ have an $L^2(\mathcal R)$ net of bounded size at every fixed accuracy. In fact they are the images of the normalized fibre indicators, of $L^2$ norm at most $\sqrt{2/\eta}$, under the averaging operator from the full remaining tuple space to rectangles with kernel the product of its $\chi$ functions. Its Hilbert–Schmidt norm is at most one. Truncate at a fixed rank so the operator error times $\sqrt{2/\eta}$ is at most $b/8$, then cover that finite-dimensional ball to accuracy $b/8$. Thus retain a positive fraction of the indices so that their profiles are within $b/2$ of the profile $\phi_{i_*}$ of one of them. Write $U$ for the uniform law on this bin. Then
$$
 \left\|\mathbb E_{i\sim U}\chi_i\phi_i\right\|_B
       \ge\|c_U\phi_{i_*}\|_B-
            \mathbb E_{i\sim U}\|\phi_i-\phi_{i_*}\|_B\ge b/2 .
$$
The law on tuples here first chooses $i$ uniformly in the bin and then samples the fibre uniformly. Compared with the uniform law on $\Lambda$ its density is bounded by $2/(\eta\cdot\text{bin fraction})$, with bin fraction relative to the whole first index set. By entrywise nonnegativity in (1), the uniform law on $\Lambda$ therefore has $\Delta$ at least $(b\,\eta\cdot\text{bin fraction}/4)^2$. This proves the theorem.

The initial correlation test in this argument avoids circular dependence of the net accuracy on the eventual bin density. Positivity on product sets alone would not have justified passing to an arbitrary dense tuple list.


## 4. Local saturation and a single spectral head

Take the half regime, $N=O(n^2)$ and the assumptions of [marked comparison characters §7](../marked-comparison-characters.md). In particular $I,J$ have positive lower densities and the symmetric negligible unsigned graph $D$ has density $1/2+o(1)$ on $I\times J$. Use all actual cells with label in $J$ as $E_0$, writing $k(y,z)$ for the label. Take $q_i(k)=2D(i,k)-1$ on $J$ for $i\in I$, with cell lift $q_i(k(y,z))$. Then (2) holds by that result. Thus it holds for every fixed product order $a$ and **every dense tuple list** in $I^a$. One may also take different locally saturating rectangles with the same $J$ and different first sets, even from different symmetric negligible graphs on the host. Apply the result separately to each input family.

For the identical family case let
$$
      V(k,\mathbf i)=1_J(k)\prod_{\ell=1}^a q_{i_\ell}(k)
$$
use the uniform laws on all labels $Y$ and the full tuple space $I^a$. Extend the signs by 1 before multiplying by $1_J$. All singular values $\lambda_j$ use probability scaling, dividing entries by $\sqrt{n|I|^a}$. Fix a singular system **of the full matrix** and write $H_r$ for the matrix of the first $r$ terms in entry units, $R_r=V-H_r$. Thus each $H_r$ column and each $R_r$ column has probability norm at most one, and $\sum\lambda_j^2\le1$. Let $\tau_B$ be the smaller of the two traces in [comparison traces (1)](../comparison-traces.md) on any cell mark $B$ of density bounded below. Denote the tuple-list density by $\eta'>0$. For a label subset $K\subseteq J$ containing all labels used by $B$, we have the following finite estimate with $U$ uniform on $\Lambda$:
$$
 \boxed{\quad
   \sqrt{\Delta_U(B)}
    \le\left(\mathbb E_{\mathbf i\in\Lambda}\mathbb E_{k\in Y}
                     1_K(k) H_r(k,\mathbf i)^2\right)^{1/2}
          +\left(\tau_B\lambda_{r+1}^2/\eta'\right)^{1/16}.
 \quad}                                                         \tag{5}
$$
This avoids selecting a new spectral projection on each restricted tuple set.

Indeed by (1) choose a single partner $\mathbf j$ so the mean of $\mathcal C(B q_{\mathbf i}q_{\mathbf j})$ over the list is at least $\Delta_U(B)$. Write $S$ for the diagonal sign of the fixed partner, and use the orientation giving $\tau_B$. Let $M_z$ be the operator $(M_z v)(y)=B(y,z)v(k(y,z))$. With an independent uniform $t$, input $S1_K V_{\mathbf i}$ and output probe $u_{\mathbf i,t}=M_t S1_K V_{\mathbf i}$, the mean square pairing with $M_z$ is exactly that mean of $\mathcal C$. The output and input norms are bounded by one. Split the input into $S1_K H_r$ and $S1_K R_r$, **keeping the output unchanged**. Contraction pays the first term of (5). The covariance of the restricted residual input has operator norm at most $\lambda_{r+1}^2/\eta'$ by comparison with the full tuple covariance, then contraction on labels. Its trace is at most one. Hence its fourth inner product moment is at most the second, bounded by $\lambda_{r+1}^2/\eta'$. Apply [crossed spectrum (3)](crossed-spectrum.md) to this residual to get the second term. If using the transpose orientation exchange the cell axes before the calculation.

The same unsplit estimate gives
$$
       \tau_B\,\mathbb E_{k_1,\ldots,k_4\in Y}
       \left|\mathbb E_{\mathbf i\in\Lambda}
            \prod_{\nu=1}^4 V(k_\nu,\mathbf i)\right|^2
                         \ \ge\ \Delta_U(B)^8 .                  \tag{6}
$$
For this take $K=J$ before splitting. The output is as above. The fourth moment uses two independent tuples in the given list, and the common diagonal sign drops out. Formula (6) does not need the tuple density in its coefficient.

For each fixed density floor $\eta$ on both $K$ relative to $Y$ and $\Lambda$ relative to $I^a$, take $B$ to be all actual cells over $K$. Its density is $|K|/(2n)+o(1)$ uniformly by the degree cuts. Write $\tau_0$ for the trace on $E_0$ in the better orientation. Since the trace expansion is nonnegative, $\tau_B\le\tau_0$, and $\tau_0=o(n)$ by [comparison traces §3](../comparison-traces.md). Since $\lambda_{r+1}^2\le1/(r+1)$, (5) gives a constant $C_\eta$ and a positive $d_\eta$ such that simultaneously on all such rectangles
$$
       \mathbb E_{Y\times I^a}1_K1_\Lambda H_r^2\ge d_\eta
                   \quad(r\ge C_\eta(1+\tau_0)).                 \tag{7}
$$
In particular at this scale all but at most an $\eta$ fraction of tuples have projected squared norm bounded below on any given such set of labels. The exceptional set can depend on that label set. The choices of bases and retained ranks need no dependence on either mark. In (7) the rank can be increased even though the **restricted** squared norm need not be monotone, because (5) still applies.

## 5. A signed conclusion on the same rectangles

Choose a single sequence $r=r_n$ with $1+\tau_0=o(r)$, $r=o(n)$ and $\sqrt r\,\lambda_{r+1}=o(1)$. Such a choice follows by summing $r\lambda_{r+1}^2$ over dyadic $r$ in a range with diverging number of scales between $1+\tau_0$ and $n$, dropping the first and last thirds of the scales. Since the total squared mass is bounded, the dyadic sum is bounded. For finitely many fixed degrees and families use the sum of their squared singular values and the largest of the corresponding traces. Then
$$
 \sup_{K,\Lambda}
 \left|\mathbb E_{Y\times I^a}1_K1_\Lambda H_r(V-H_r)\right|
                      \le\sqrt r\,\lambda_{r+1}=o(1).             \tag{8}
$$
Indeed the matrix $1_K H_r 1_\Lambda$ in probability units has rank at most $r$ and Frobenius norm at most one. Pair its trace norm with the operator norm of the full residual. This step uses separate restrictions on the two axes. It would fail for a general mask on their product.

At local saturation $\lambda_1=o(1)$ by [comparison traces §3](../comparison-traces.md), using the label cut estimate and conditioning on all but one factor. Hence $\mathbb E1_K1_\Lambda H_r=o(1)$ uniformly as well. Together with (7) and (8) this proves, for each $\sigma=\pm1$,
$$
  \inf_{K,\Lambda}
    \mathbb E_{Y\times I^a}1_K1_\Lambda1_{\{V=\sigma\}}\sigma H_r
                               \ge d_\eta/2-o(1)                  \tag{9}
$$
at fixed positive density floors. Thus each of the two signs agrees with the sign of the **same** retained matrix with a fixed positive margin on a positive proportion of every such rectangle. For instance keep $\sigma H_r\ge d_\eta/8$ and apply Cauchy with the squared norm at most one to the remaining positive integral. One may also impose $|H_r|\le 8/d_\eta$ since larger values cost at most $d_\eta/8$ in absolute mean.

For $a=1$ the signs here specify edges and nonedges in the negligible graph. For higher $a$ they specify the product of those signs even on dense correlated lists. This neither forces the sign at almost all entries nor rules out a large squared norm beyond the retained rank. It concerns a locally saturating rectangle of the unsigned graph at quadratic configuration count, a separate setting from the one-bit subcubic estimates in [marked probes](marked-probes.md).


## 6. Interpolating on the original label subspace

This complements the independent proof in [label product bands §12.294](../label-product-bands.md) with a conclusion on arbitrary label subsets using the **same projections** and controlling signed cross terms. That proof also gives a per-tuple band assertion which we do not need.

Fix $h\ge1$. For a uniform tuple $\mathbf i\in I^h$ and $S\subseteq[h]$ let $V_S=1_J\prod_{\ell\in S} q_{i_\ell}$, including $V_\varnothing=1_J$. For each nonempty $S$ take $H_S=P_{|S|}V_S$ where $P_a$ is the left projection used in §5 for degree $a$. Set $H_\varnothing=1_J$. All these columns belong to the space
$$
      \mathcal H=\operatorname{span}(1_J)+\sum_{a=1}^h\operatorname{im}P_a,
                            \qquad \dim\mathcal H\le 1+hr=o(n).
$$
The space depends on the system, $I,J$ and $h$. It does not depend on the tuple or the further label mark.

For every fixed $\eta,\epsilon>0$ there is $C<\infty$ with the following property. For every $K\subseteq J$ with $|K|\ge\eta n$, outside at most $\epsilon |I|^h$ tuples, every pattern $\sigma\in\{\pm1\}^h$ has a real function $p_\sigma$ of full label probability norm at most $C$ in $\operatorname{span}\{H_S:S\subseteq[h]\}$ satisfying
$$
 \boxed{\quad
     \mathbb E_{k\in Y}1_{K_\omega}(k)p_\sigma(k)
                  =1_{\{\omega=\sigma\}}\,|K_\omega|/n
               \qquad(\omega\in\{\pm1\}^h).\quad}               \tag{10}
$$
Here $K_\omega=\{k\in K:(q_{i_\ell}(k))_{\ell\le h}=\omega\}$. Each of these cells has size at least $|K|/2^{h+1}$ on the same good tuples. The exceptional set may depend on $K$, and the functions can depend on both $K$ and the tuple. There is no sign or pointwise bound on these interpolants.

**Proof.** Form the matrix on subsets
$$
                 A_{ST}(\mathbf i)=\langle 1_K V_S,H_T\rangle_Y .
$$
For each nonempty $S$, the average of $|\langle1_K(V_S-H_S),H_S\rangle|$ is $o(1)$ uniformly in $K$ by (8), using the positive and negative tuple sets. It only depends on the slots in $S$. Also $\|1_K H_S\|_2^2$ is bounded below outside an arbitrarily small exceptional proportion by (7), applied to this degree and the set of low-norm tuples. Thus all diagonal entries are bounded below by a common positive constant outside an arbitrarily small fraction. The constant entry equals $|K|/n$.

If $S\ne T$, fix every index except one in the symmetric difference. For an index in $S\setminus T$ the expression is an inner product of that one sign column with a fixed vector of norm at most one. For an index in $T\setminus S$ move $P_{|T|}$ to the first argument before doing this. Multiplication by the other signs and $1_K$ is contractive. In either case
$$
            \mathbb E_{\mathbf i}|A_{ST}|\le\lambda_1(V_1)=o(1).
$$
Here $V_1$ denotes the global single-label matrix and the bound follows from its covariance. The argument includes the constant row and column. Since there are only finitely many entries, outside the stated allowance the matrix has smallest singular value bounded below, by the diagonal estimate and the Frobenius norm of the off-diagonal part.

On $K$, the indicator of each pattern is $2^{-h}\sum_S (\prod_{\ell\in S}\omega_\ell)V_S$. The nonconstant moments on $K$ are $o(1)$ in tuple absolute mean by the same single-index argument. Hence all pattern masses are $|K|/(2^h n)+o(1)$ in probability. For each $\sigma$ solve
$$
       \sum_T A_{ST} c_T=\frac{|K_\sigma|}{n}\prod_{\ell\in S}\sigma_\ell
                            \quad (S\subseteq[h]).
$$
The coefficients have bounded norm by the lower singular estimate. Then $p_\sigma=\sum_T c_T H_T$ has bounded norm and (10) holds exactly by the pattern expansion. In particular for every function constant on these patterns the inner product against $1_K p_\sigma$ extracts its value at $\sigma$ times $|K_\sigma|/n$. This conclusion does not apply to a function varying inside the patterns.

**Transfer with fewer independent indices.** More generally choose any fixed family of subsets $\mathcal S$ containing the empty set. It suffices that each tuple marginal on $S\cup T$, $S,T\in\mathcal S$, have density bounded by a fixed constant against its uniform product. Indeed all diagonal and off-diagonal tests just used are functions only of those marginals. One obtains bounded interpolation of the linear tests in that family. In particular for the four labels of a rectangle of actual cells the laws on up to three slots have bounded load in the full rectangle denominator. The labels of any three slots and one vertex determine the path, and for fewer slots the same estimate follows by allowing arbitrary labels on the remaining path slots. Thus on a positive-density family of such rectangles with labels in $I$, one can use all subsets of any three positions for (10). One can also interpolate the constant, all four singleton tests and all three pair tests at a common position together, since any two sets in this family use at most three positions. Explicitly one may prescribe any eight bounded right-hand sides in the corresponding restricted linear system. The four-label distribution is not assumed to be diffuse, and (10) for all sixteen patterns on those rectangles does not follow.


## 7. The parity term on actual rectangles

There is a different transfer even for all **four** slots at once. It preserves signed pattern counts in mean on actual rectangles. It does not assert an invertible interpolation problem for sixteen patterns.

Use §4 with $a=1$, and extend the label matrix by zero to the full square, writing $q(i,k)=1_I(i)1_J(k)(2D(i,k)-1)$. Fix a single SVD head $H$ of $q$ of rank $r=o(n)$ dominating the crossed trace on the full actual mark over $I$, in the sense $\tau_I=o(r)$. We may take the rank in §5 increased to handle both sides at the dyadic choice step, since [comparison traces §3](../comparison-traces.md) applies also with the two sets exchanged. Padding and transposing change the scaling uniformly, so the degree-one head can be the same as in §6.

Let $\mathcal R$ run over row-symbol rectangles with all four actual cells labelled in $I$, in the full denominator $n^4$. Write $i_j$ for their labels and $q_j=q(i_j,k)$, $H_j=H(i_j,k)$. Uniformly for $|b(k)|\le 1$ supported on $J$, for $S\subseteq[4]$ and $U\subseteq S$,
$$
 \boxed{\quad
   \mathbb E_{\mathcal R}
    \left|\mathbb E_{k\in Y} b(k)
       \left(\prod_{j\in S} q_j
             -\prod_{j\in U}H_j\prod_{j\in S\setminus U}q_j\right)\right|
                                                  =o(1).\quad}     \tag{11}
$$
This remains valid in a positive-density restriction of the rectangles, including a restriction depending on all four labels. The weight $b$ is common to the rectangles. The error need not be small after normalizing a sparse restriction of the rectangles or of the tested labels.

**Proof.** Each row and column of $H$ and of $R=q-H$ has probability norm at most one by orthogonal projection on the corresponding side. We first prove the following bound on the cell lift of $R$. Write $A$ for the actual cell mark over $I$, $i(y,z)$ for its label, and use zero off the mark. Then
$$
 \sup_{|U_0|,|P|,|T|\le 1}
 \left|\mathbb E_{k,y,z} A(y,z) R(i(y,z),k)
                      U_0(y,z)P(k,y)T(k,z)\right|
             \le \left(\frac{\tau_I}{r+1}\right)^{1/16}.          \tag{12}
$$
Use the orientation of $A$ attaining $\tau_I$, interchanging the cell axes if needed. Absorb $U_0$ in the matching operators. The fourth trace with these real weights is at most the unsigned trace by taking absolute values in its expansion. Use $P(k,\cdot)$ as the output probe and $R(\cdot,k)$ as input. The input covariance has trace at most one and operator norm at most $1/(r+1)$ under full probability normalization. Apply Cauchy against $T$ and [crossed spectrum (3)](crossed-spectrum.md). Its finite proof uses the adjoints and tensor squares and works for signed matching entries. This proves (12).

Telescope (11) one slot at a time. At each step the target slot has $R$ and all other slots have $1,q$ or $H$ on $A$. Clip the latter at a fixed $L\ge1$ in absolute value. Indeed at each fixed $k$ every lifted factor has row and column probability norms at most one by matching injectivity. The absolute removed tail on any one slot therefore has absolute row and column means at most $1/L$, and operator norm at most $1/L$ by Cauchy with these two bounds. The absolute rectangle integral with this tail and the other three factors is at most $1/L$. It is a cyclic trace of four normalized matrices, two of which can use Hilbert–Schmidt norms at most one, the tail its operator norm and the last factor operator norm at most one. This includes the unbounded target slot. The total clipping cost is at most $3/L$ in integrated absolute mean per step.

With the other three slots bounded by $L$, square the $k$-average with an independent copy $k'$. In the second copy clip the target $R(i_j,k')$ at $M\ge1$. The integrated error is at most $L^6/M$ since at each fixed $i_j$ the first absolute $k$ mean is at most one and the removed $k'$ mean is at most $1/M$. Freeze $k'$ and the row and symbol opposite the target. All remaining factors of the second copy are functions of the target row and symbol. The non-target slots of the first copy depend on at most one of the target row and symbol together with $k$. Thus after rescaling, (12) bounds the remaining integral in absolute value by $M L^6(\tau_I/(r+1))^{1/16}$. First take the order limit, then $M\to\infty$ at fixed $L$, then $L\to\infty$. Cauchy gives (11). We only claim an absolute first moment for an unrestricted product of heads.

For example, write $\kappa=|K|/n$ for $K\subseteq J$ and $\Gamma_H(\mathcal R)=\mathbb E_k1_K\prod_{j=1}^4 H_j$. In rectangle absolute mean for any $\sigma\in\{\pm1\}^4$ we have
$$
   \frac1n\#\{k\in K:q(i_j,k)=\sigma_j\ (j\le4)\}
       =\frac{\kappa+(\prod_j\sigma_j)\Gamma_H(\mathcal R)}{16}
                  +o_{L^1(\mathcal R)}(1).                       \tag{13}
$$
All nonempty proper terms vanish by the three-slot loads in §6 and the single-label operator bound. The last term uses (11). In particular $|\Gamma_H|\le\kappa$ up to vanishing mean positive excess. The signal cannot disappear on dense marks when $|K|/n$ stays positive. For the true product $\Gamma_q$ its mean square on rectangles of any dense actual mark over $I$ is bounded below by (2) in the reverse orientation times $\kappa^2$. Since $|\Gamma_q|\le1$, its absolute mean there is bounded below and so is that of $\Gamma_H$. This last assertion concerns all rectangles of the mark, not an arbitrary dense sublist of those rectangles. Formula (13) does not give a new lower bound on $1-|\Gamma_q|/\kappa$.

## 8. Finite checks

[DATA] [Test script](check_tuple_boxes.py), seed 1157426. On 24 signed tables there were 216 separated sign tests, 101 fractional cells after squaring and 24 comparisons of the fibre argument including 20 with unequal sizes. The first integer test of (3) used a denominator for a single squared cell where the rectangle needed its fourth power. With the full denominator it passed. On 24 thinned binary translation tables there were 48 correlated-list traces, 336 rank comparisons, 86 nonvacuous tail comparisons and 59 nonzero restricted cross terms. The two-label systems gave 560 exact pattern functions on 140 invertible tuples. There were also 820 singular tuples, skipped for interpolation. No asymptotic invertibility statement follows from these examples.


[DATA] For §7 the same script also tests 240 signed residual pairings and 23,547 four-slot telescoping identities on the finite translation examples. The parity integral changed on 14,978 rectangles and 44 integrated clipping losses were nonzero. These checks cover normalization and the finite telescoping step. They do not certify convergence with $n$.

