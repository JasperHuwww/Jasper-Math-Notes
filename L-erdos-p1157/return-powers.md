# A power threshold on the mass of return paths

[JOINT CONSEQUENCE, provisional hand proof] The endpoint results of [synchronized support](synchronized-support.md) and [sparse walks](ramsey/sparse-walks.md) concern paths of every fixed length. Here we retain a power gain at every such length on a positive proportion of the paths. The proof uses the polynomial filter of [rectangle innovations §6](ramsey/rectangle-innovations.md), conditional packing as in [relative innovations §4](relative-innovations.md), and a second application of positivity to the **whole return operator** before taking the product. A large spectral moment by itself might be carried on negligible path mass.

## 1. Statement

Use probability kernels, so $T w(a)=\mathbb E_\xi T(a,\xi)w(\xi)$. All spaces have uniform probability. A density between two spaces means the entry of this kernel, i.e. the ordinary matrix entry times the size of the input space. We allow distinct part sizes. A nonnegative kernel with both marginals at most one is called substochastic. Write $T_l=T T^* T\cdots$ with $l$ alternating factors. Use the half regime, $N=o(n^3)$, $R=1+N/n^2$ and $v=n/R$.

Consider the following operators.

1. For a list of distinct triangles of mass at least $\delta$ satisfying [tip innovations (1)](ramsey/tip-innovations.md), take the kernel $T(a,(b,c))=m(a,b,c)$, the list multiplicities. It is substochastic by the two keys $(a,b,s),(b,c,s)$ for inner label $s$. In particular $T_2(a,a')=n^{-2}\sum_{b,c}m(a,b,c)m(a',b,c)$.
2. On a dense rectangle $J\times I$ of negligible unsigned reversal mass take $T=L_J^{(2)}$ as an operator from functions on $Z^2$ to functions on $X^2$. Both relative sizes are at least $\delta$. The density is $n^2$ times the ordinary matrix.
3. For an arbitrary directed selector $D$ of negligible reversal mass, with $\mathbb E D\ge\delta$ supported on $J\times Y$, take $T=L_J^{(4)}$, with density $n^4$ times the ordinary matrix.

In all three cases put $d=d_\epsilon$ for any fixed $0<\epsilon<1$ and assume $v/d\to\infty$. The directed case uses the conditioning and asymmetric clipping in §8. For each fixed $l\ge1$ there are $c,\eta>0$ with
$$
      \boxed{\quad \int T_l\,1_{\{T_l\ge d(v/d)^c\}}\ge\eta .\quad}     \tag{1}
$$
This uses the full denominator even when the kernel is substochastic. It holds in both orientations by interchanging $X,Z$ in the definition of the systems. In case 1 this interchanges which outer coordinate is resampled. For example, for $l=2h$ in that case, the ordinary count of length-$2h$ walks between a given pair of rows, including parallel-edge choices, is $n^{3h-1}T_l$.

For all three cases the assertion also holds with $d=1$ unconditionally. Only positive **mass** is asserted. For $l=1$ in case 1 the argument on arbitrary sublists gives a lower tail as in §6. For $l=2$ in case 2 see [rectangle innovations](ramsey/rectangle-innovations.md) for lower tails under further hypotheses.

## 2. A test at the first step

Write $s$ for a state on the output side, $y$ for a state on the input side. The first two relative cases will use an auxiliary probability coordinate $z$ and observations $W_y(z)$ of absolute value at most one. Under a contrary sequence for (1) with $d=d_\epsilon$, there are row vectors $U_s$ of norm at most one satisfying
$$
          \langle U,TW\rangle\ge\tau>0,\qquad
          \|U\|_{\rm op}\le1/\sqrt{k},\qquad
                  d/k\le (v/d)^{o(1)} .                            \tag{2}
$$
Operator norms use probability measures.

**Paired walk.** Here $s=(x,a)$, $y=(u,w)$ and the probe is a label $e$. Use
$$
   W_y(e)=-1_I(e)H(e,w)g(T_e w,u),\qquad
   U_s(e)=F(x,e)(g-g^{[d-1]})(a,P_e x).
$$
Equation (5) of [relative innovations](relative-innovations.md) gives the pairing. For fixed $x$ the last matrix has probability operator norm at most $1/\sqrt d$ by injectivity. Average its squared action over $x$.

**Tips.** Here $s=a$, $y=(b,c)$ and the probe is a symbol $z$. Take
$$
    W_y(z)=H(b,z)g(T_b z,c),\qquad U=g-g^{[k]} .
$$
Choose a separated dyadic rank between $d/L$ and $d-1$, with $L=\min(\sqrt d,\exp(\sqrt{\log(v/d)}))$. The dyadic budget gives $\sqrt k\,\sigma_{k+1}(g/n)=o(1)$ and the residual energy is at least $\epsilon$. Use [residual masks (4), (5), (7)](residual-masks.md). On a listed triangle and independent test $z=P_b p$ put $U_1=U(p,c), U_2=U(a,z)$ and use $\int$ here with denominator $n^4$, restricting to active $z$. Then
$$
 \langle U,TW\rangle=\int U_1U_2+o(1)
      \ \ge\ \int (1-H(s_0,z))F(p,s_0)U_2^2-o(1),                 \tag{3}
$$
where $s_0$ is the inner label. To see the lower bound, use $-(U_1^2+U_2^2)/2$ everywhere and gain $U_1^2+U_2^2$ on the union of the two active tests, up to half their integrated squared difference there. The term with $H(s_0,z)-1/2$ vanishes by (7) of residual masks. None of these three cited estimates uses the bound on tip multiplicity in (6) there.

The right side is bounded below. In fact $\int U_2^2$ is at least $\delta\epsilon/2-o(1)$ by [adaptive triangles (5)](adaptive-triangles.md) and the bounded $(a,b)$ marginal. The same integral with $U_2g(a,z)$ differs by $o(1)$ by the rank estimate. Thus $\int |U_2|$ stays positive. At a small fixed threshold $|U_2|\ge\omega$ retains positive mass by Cauchy. Insert $1-H(s_0,z)$ by cut at fixed $a,b$ and then $F(p,s_0)$ by [moving glue](ramsey/moving-glue.md) on $(b,z)\mapsto p$ with test $s_0$ and $a$ frozen. The list uses $(b,s_0)$ and the negative test $(z,s_0)$, while the threshold is a position restriction. This proves (2). The bound $\int U_1U_2=o(1)$ of residual masks (6) is not being invoked.

## 3. Obtaining the conditional law from a return

If (1) fails, pass to a subsequence and truncate $T_l$ above $Q=d(v/d)^{o(1)}$, with $Q\ge d$ and discarded mass $o(1)$, by taking successively smaller exponents and masses. Multiplication on the right by a substochastic kernel preserves the upper bound $Q$ and does not increase the discarded mass. Thus for an even length $2h\ge l$ we have
$$
                    A=(TT^*)^h=\lambda+E,\qquad
             0\le\lambda\le Q,\quad E\ge0,\quad\int E=o(1).      \tag{4}
$$
For cases 1 and 2 with relative scale define, with $P=TT^*$,
$$
            R_i=\big(f(P)U\big)_i,\qquad
                f(t)=\bigg(\sum_{j=0}^{b-1}(1-t)^j\bigg)^h
$$
for a sufficiently large **fixed** $b$. We use $i$ for an auxiliary output state. Then
$$
      \langle\lambda R,TW\rangle\ge\tau/2,\qquad
       \sup_i\|R_i\|\le C,\qquad \|R\|_{\rm op}\le C/\sqrt k .     \tag{5}
$$
Indeed $t^hf(t)=(1-(1-t)^b)^h$, so
$\|({\rm Id}-Af(P))T\|\le h/\sqrt{2b+1}$. This follows on each singular direction by maximizing $\sqrt t(1-t)^b$. Use (2), and note that $P$ is substochastic, so the sum of absolute coefficients of $f$ bounds the row norms and the error on discarding $E$ is $o(1)$. Increase $C$ if needed. Importantly the kernel in the conditional law is $\lambda$, which is nonnegative, rather than the signed polynomial $f(P)$.

Define
$$
                 C(i,y)=C^{-2}\langle R_i,W_y\rangle^2 .
$$
Here $C$ without arguments is the constant in (5). By Cauchy and (5), $\int\lambda(s,i)T(s,y)C(i,y)\gg1$. For the absolute versions in cases 1 and 2 use a **single** auxiliary index with $\lambda(s,i)=1$, $R_i=W_y=1$ in the extra coordinate only and $k=1$. In these versions $W_y$ in the actual prediction continues to be the original observation. The rest of the proof uses (4) also as an upper bound on the return, even when the conditional law is trivial.

## 4. One conditional prediction

Draw $m_0=\lfloor\log(v/d)\rfloor$ independent probes with replacement. Let the input signs be
$$
          X_j=g(a,z_j)\quad\text{for tips},\qquad
          X_j=F(x,e_j)g(a,P_{e_j}x)\quad\text{for pairs}.
$$
For each $i$, and also at fixed $x$ for pairs, use the law on $a$ proportional to $\lambda(s,i)$. The weight $T$ and the extra factor $C(i,y)$ are **not** included in this law. With the probes fixed define $b_j(s,i)=X_j-\mathbb E[X_j\mid X_{<j}]$ in that law. Ignore zero fibres. Then uniformly at every step
$$
   \mathbb E\,\lambda(s,i) T(s,y) C(i,y)b_j(s,i)W_y(z_j)
                           \ge\gamma>0,                           \tag{6}
$$
where $z_j$ denotes the probe, renamed $e_j$ for pairs.

For pairs this is [relative innovations §4](relative-innovations.md) with $D=1_{J\times I}$. The extra index space can have any size. At fixed $x$ the only packing inputs are $\lambda(s,i)\le Q$ and $\mathbb E_i\lambda(s,i)\le1$. In fact group the covered rows for each $i$ by their at most $2^{m_0}$ predicted strings, with weights $\lambda(s,i)/n$. For a given strip, (11) there bounds the covered mass after averaging over $i$ by $o(1)+O_\kappa(\sqrt{2^{m_0}Q/v})=o(1)$. This uses $\mathbb E_i\lambda(s,i)\lambda(s',i)\le Q$. At fixed $x$ the transition from $a$ to $y$ on a letter in $J$ is determined, so $C$ is an allowed position weight after sampling $i=i(x,a)$ with the indicated subprobabilities. The moving-glue insertion and the single swap apply unchanged.

For tips repeat [tip innovations §§2–3](ramsey/tip-innovations.md) with this same weighted packing. For each typical $b$ the strip is $B_b$ of size at least $n/4$. The weight of listed triangles at each $a,b$ is at most $n$ before dividing by $n$, since the inner label determines the triangle. Thus the $o(1)$ packing loss at fixed $b$ costs $o(1)$ in the full law, even with $C(i,y)$. There is positive mass of active mistakes. To perform the signed estimate sample $i=i(a)$ according to $\lambda(a,i)$ with a possible null value. Now the mistake is a mask on $(a,z)$, and $C(i(a),(b,c))$ is an arbitrary weight on the listed positions, since $c$ is determined by $a,b,s_0$. On $H(b,z)=1$ use
$$
 g(a,z)g(T_b z,c)
       \ge h(s_0,z)+2(1-H(s_0,z))F(T_b z,s_0)
$$
outside the two-test errors. Multiply by $b_j X_j\ge0$, bounded by two and at least one on a mistake. At fixed $a,b$ remove the signed term by cut. The extra term retains positive mass by the same two insertions as in (3) with the mistake in place of the threshold. This applies to every sampled choice with initial mistake mass bounded below, a positive fraction by averaging. Other choices still have lower bound $-o(1)$. This proves (6).

## 5. From prediction to return mass

Write $r_i=R_i/C$ in the extra coordinate. In cases 1 and 2 at relative scale, at a step with current probe $z_j$ and two fresh independent auxiliary probes $e,e'$ on the same probe space, put
$$
      V(s)=\mathbb E_i\lambda(s,i)r_i(e)r_i(e')b_j(s,i),\qquad
      W'(y)=W_y(e)W_y(e')W_y(z_j).
$$
For the absolute versions set the two extra factors on each side to one. In either case $\mathbb E\langle V,TW'\rangle\ge\gamma$ and $\mathbb E\|V\|^2\le4$ by Jensen and the row bounds. Thus
$$
              \mathbb E\langle V,A V\rangle\ge c_h>0              \tag{7}
$$
by Cauchy and convexity on the spectral measure of $P$. Explicitly $\mathbb E\langle V,P V\rangle\ge\gamma^2$ and the bound in (7) can be $\gamma^{2h}/4^{h-1}$.

Use independent endpoint names $s,s'$ and auxiliary indices $i,i'$. Expand (7) over the two extra probes. It says
$$
 \mathbb E\,A(s,s')\,\lambda(s,i)\lambda(s',i')\,
              \langle r_i,r_{i'}\rangle^2\, b_j(s,i)b_j(s',i')\ge c_h ,
$$
with the inner product replaced by one in the absolute case. The weight before the two $b_j$ is nonnegative, independent of the probes and has total mass at most one. Truncate $A$ to its light part $A_0$ of (4), losing $o(1)$ by boundedness of the remaining factors after averaging $i,i'$. Denote the resulting weight by $D_0$. In particular its mass is bounded below. For small fixed $t>0$, Jensen as in [innovation walks (7)](ramsey/innovation-walks.md) gives
$$
   \mathbb E\,D_0\prod_{j=1}^{m_0}(1+t b_j(s,i)b_j(s',i'))
                         \gg\exp(c'_h m_0).                       \tag{8}
$$
Here $|b_j b_j'|\le4$, so take $t<1/8$ sufficiently small in terms of $c_h$. There is no conditioning of the innovations on the joint endpoint law.

For the upper bound replace only $A_0$ by $Q$, using positivity. At fixed $i,s',i'$, probes, and also $x$ in the paired case, the product integrates to one under the conditional probability of $a$ given $i$ (and $x$). Remove the last factor by conditioning on the previous signs and iterate. In the original denominator the integral carries the corresponding mass of $\lambda$. Hence (8) is at most
$$
  Q\mathbb E_{i,i'}(\mathbb E_s\lambda(s,i))
             (\mathbb E_{s'}\lambda(s',i'))\langle r_i,r_{i'}\rangle^2
       \le Q/k.                                                  \tag{9}
$$
Use the second marginal bound after integrating **all** of $s$, and the Hilbert-Schmidt bound on $r r^*$ from (5). For a single auxiliary index this is simply $Q$. But $Q/k=(v/d)^{o(1)}$, a contradiction.

## 6. Consequences for a triangle list

For $l=1$ the result holds on every positive-density sublist, using its own multiplicities and with constants determined by its lower density bound. Thus for every fixed $\delta'>0$ there is $c>0$ such that
$$
       n^{-3}\#\{\tau:m(a,b,c)\le d(v/d)^c\}<\delta'              \tag{10}
$$
for large orders with $v/d\to\infty$. Otherwise take those occurrences as the new list, halving the exponent from (1). We can also use $d=1$ as in [tip innovations](ramsey/tip-innovations.md). A consequence at $K(S)=o(1)$ on a square $S$ of density at least $\rho>0$ is
$$
                   R\gg_{\epsilon,\rho} d(v/d)^c
                      \qquad(v/d\to\infty).                     \tag{11}
$$
Indeed use [three-input paths (1)](ramsey/three-input-paths.md) with discrepancy lower bound $\Delta(\rho)>0$ on this list. The two active tests hold by [adaptive triangles §7](adaptive-triangles.md). Use (10) with $\delta'=\Delta/4$. If the ratio in (11) tends to zero, retain whole tips above the threshold and choose the inner label uniformly at such a tip, sampling tips in proportion to multiplicity. The conditional atom bound is $1/(d(v/d)^c)$, and the marginal atoms are $O_\Delta(1/n)$. Thus [fresh flip (5)](fresh-flip.md) eliminates all but vanishing discrepancy there, impossible. With $d=1$ this recovers the positive power count range of tip innovations (3).

For every fixed $p>0$, (1) at a sufficiently large even $l$ gives $\sum_j \sigma_j(T)^p\gg d(v/d)^c$, since the squared Hilbert-Schmidt norm of $T_l$ equals the $2l$ moment and the operator is contractive. The same applies after deleting any fixed number of modes. This strictly increases the strength of the divergence assertion [sparse walks (5)](ramsey/sparse-walks.md) under the two tests. The one-test assertion of that note is separate.

## 7. Four positions

For case 3 use (4) with $d=1$, and the unconditional innovations $b_j(x,a)$ of [innovation walks §§2–3](ramsey/innovation-walks.md) on $m_0=\lfloor\log v\rfloor$ independent labels. Their one-step bound is
$$
      \mathbb E_{\mathbf e,i}D(i,e_j)
       \langle b_j,1_J(i) M_i^{\otimes2}W_{e_j}\rangle\ge\gamma ,
\quad W_e(u,w)=-H(e,w)g(T_e w,u).
$$
By squaring and dropping the selector by Cauchy this gives
$\mathbb E_{\mathbf e}\langle b_j^{\otimes2},T W_{e_j}^{\otimes2}\rangle\ge\gamma^2$.
Use $V_j=b_j^{\otimes2}$ in (7). It is bounded pointwise by four. Thus after dropping the heavy part of $A$ the expectation of $V_j(s)V_j(s')$ is still bounded below in this measure. As before the positive product with factors $1+t V_j(s)V_j(s')$ has exponentially growing integral for sufficiently small fixed $t$. Replacing the return density by $Q$, integrate in the row $a$ of the first pair of $s$ only. At fixed other coordinates and probes, the three other prediction errors at each step are constants, and the same conditional expectation proof normalizes the product exactly. This contradicts $Q=v^{o(1)}$.

This proof works unchanged for any transition weights of [innovation walks (1)](ramsey/innovation-walks.md), in the corresponding operator of that note. It gives the absolute power in (1). The argument in §5 for the relative power uses an input observation independent of the current letter, which the arbitrary selector does not supply in two positions.

## 8. Relative mass for directed selectors

The selector can be arbitrary. The key is to condition on **one more starting pair** as well as a terminal state in the light return. We will not condition the prediction on a letter. In two separate squarings clip only the second copy. This keeps the first copy's covariance bound intact.

Write $s=(x,a)$ for **two** positions, $B(s,j)=1_J(j)F(x,j)F(a,j)$, $U_j=1_J(j)M_j^{\otimes2}$, $T=\mathbb E_j U_j^{\otimes2}$. Use $W_e$ of §7. Let
$$
 u_s(e)=\mathbb E_j D(j,e)(U_jW_e)(s).
$$
There is no $F(x,e)$ mask in $u$ here. Take $k=\lfloor c_0d\rfloor$ with small fixed $c_0>0$ and let $r_s$ be the orthogonal projection of $u_s$ off its first $k$ right singular directions. Then
$$
 \mathbb E_s\|r_s\|^2\ge t>0,\quad
 \|r_s\|\le1,\quad \mathbb E_s r_s(e)^2\le1,\quad
 \mathbb E_s|r_s\rangle\langle r_s|\preceq k^{-1}{\rm Id}.             \tag{12}
$$
Indeed the pairing with $F(x,e)(g-g^{[d-1]})(a,P_e x)$ is unchanged from [relative innovations (5)](relative-innovations.md), since this test already carries the mask. Its operator norm is at most $d^{-1/2}$ as in §2. Hence the head costs at most $\sqrt{k/d}$. The column estimate uses the equivalent left projection, and the covariance bound follows from unit total squared norm.

### 8.1. A conditional mean with positive norm

Set $A=(TT^*)^h$ and let $\Lambda$ denote its light part from (4). Write $[w]_L$ for truncation to $[-L,L]$, with $L$ a large fixed constant. Set
$$
       V_e(s,s_2)=r_s(e)[r_{s_2}(e)]_L.
$$
By (12) the numbers $a_{je}=\langle r_\cdot(e),U_j W_e\rangle$ have $\mathbb E D a_{je}\ge t$. Thus $\mathbb E a_{je}^2\ge t^2$. Clipping the second factor costs at most $1/L$ by the column bound, since $|a_{je}|\le1$ and the other test is bounded. Consequently
$$
 \mathbb E_e\langle V_e,T W_e^{\otimes2}\rangle\ge t^2/2,
 \qquad
 \mathbb E_e\langle V_e,\Lambda V_e\rangle\gg1.                       \tag{13}
$$
For the second inequality use (7), with $\mathbb E_e\|V_e\|^2\le1$ by the column bound. The discarded mass costs at most $L^2\int(A-\Lambda)$ by taking the inner product in $e$ first and using the row bound. There is no uniform entry bound on the first factor.

Use $i=(s_2,s_3,s_4)$, with the three states independently uniform in the reference measure, and set
$$
 \lambda(s,i)=\Lambda((s,s_2),(s_3,s_4)),\qquad
 m_i=\mathbb E_s\lambda(s,i),\qquad
 w_i=m_i^{-1}\mathbb E_s\lambda(s,i)r_s
$$
with zero on null fibres. We know $\lambda\le Q$ and $\mathbb E_i\lambda(s,i)\le1$. We **do not** need $m_i\le1$. The last pairing in (13) is
$\mathbb E_i m_i\langle w_i,[r_{s_2}]_L r_{s_3}[r_{s_4}]_L\rangle$.
The vector on the right has norm at most $L^2$. Therefore
$$
    \mathbb E_i m_i\|w_i\|^2\gg1,\qquad
    \|w_i\|\le1,\qquad
    \mathbb E_i m_i |w_i\rangle\langle w_i|\preceq k^{-1}{\rm Id}.     \tag{14}
$$
The last estimate is conditional Jensen followed by the first marginal and (12).

### 8.2. Conditional innovations and a second squaring

On an actual transition $s\mapsto y=(P_j x,P_j a)$ put $p_{sj}(e)=D(j,e)W_e(y)$, zero otherwise. Use the weight
$$
                  C(s,i,j)=B(s,j)\langle w_i,p_{sj}\rangle^2 .
$$
We have $\mathbb E\lambda C\gg1$. Indeed the first moment of the unsquared inner product with weight $\lambda B$ is $\mathbb E_i m_i\|w_i\|^2$, by projection orthogonality. Also $C\le\mathbb E_e D(j,e)$. Use the conditional innovations of §4 with $x,i$ fixed and probes $e_\nu$, $1\le\nu\le \lfloor\log(v/d)\rfloor$. Exactly as in [relative innovations §4](relative-innovations.md),
$$
               \mathbb E\lambda C b_\nu(s,i)D(j,e_\nu)W_{e_\nu}(y)
                         \ge\gamma>0 .                             \tag{15}
$$
Only $\mathbb E_i\lambda(s,i)\le1$ and $\lambda\le Q$ enter the packing and mask insertion. Explicitly at each $x$ the mean over $i$ of the charge on two rows is bounded by $Q$ before normalization. Thus the loss is $o(1)+O(\sqrt{2^{m_0}Q/v})$. After sampling $i$ at each $s$ the transition weight is a function of $s,j$ only. Nothing here requires two independent selected transitions conditional on the original light return.

For independent pilot labels $e,e'$ and fixed probe list define
$$
 V(s)=\mathbb E_i\lambda(s,i)b_\nu(s,i)w_i(e)w_i(e'),\qquad
 \widetilde V(s)=\mathbb E_i\lambda(s,i)b_\nu(s,i)[w_i(e)]_M[w_i(e')]_M,
 \quad W=W_e W_{e'} W_{e_\nu}.
$$
Here $M$ is another large fixed clipping constant. Equation (15) is $\mathbb E\beta(j)\langle V,U_jW\rangle\ge\gamma$, with $\beta(j)=D(j,e)D(j,e')D(j,e_\nu)$. By Cauchy the mean squared pairing is at least $\gamma^2$. To clip just its second factor observe that
$$
  \max\{\mathbb E_s |V(s)|,\mathbb E_s|\widetilde V(s)|\}
              \le 2\sqrt{d_1(e)d_1(e')},\qquad d_1(e)=\mathbb E_i m_i w_i(e)^2\le1 .
$$
This is Cauchy with weight $\lambda$, applied to the row averages. The last inequality follows by conditional Jensen and the column bound of (12). The mean $L^1$ cost of clipping $V$ is at most $4/M$ by the row norms of $w_i$. Thus
$$
       \mathbb E\langle V\otimes\widetilde V,T W^{\otimes2}\rangle
                                           \ge\gamma^2-8/M>0 .       \tag{16}
$$
The mean squared norm of $V\otimes\widetilde V$ is bounded in terms of $M$ by Jensen for $V$ and pointwise boundedness of $\widetilde V$. Use (7) again.

### 8.3. Closing the return estimate

In the resulting return pairing write $s_1,\ldots,s_4$ for the four two-position states. Give each $s_j$ a **new independently integrated** index $i_j$ with weight $\lambda(s_j,i_j)$. After integrating the two pilots the weight is
$$
 A((s_1,s_2),(s_3,s_4))\prod_{j=1}^4\lambda(s_j,i_j)
     \left\langle w_{i_1}[w_{i_2}]_M,\ w_{i_3}[w_{i_4}]_M\right\rangle^2 .
$$
The squared factor is at most $M^4$, so we can replace $A$ by $\Lambda$ at vanishing cost. This fixed nonnegative weight pairs to a positive constant with $\prod_{j=1}^4 b_\nu(s_j,i_j)$ at every step. Its mass is bounded above and below. As in §7 the product of $1+t'\prod_j b_\nu(s_j,i_j)$ therefore has exponentially growing integral for sufficiently small fixed $t'>0$.

Replace the outer $\Lambda$ by $Q$. At fixed $x_1,i_1$ and all other states, indices and probes, normalize by integration in $a_1$. The other three innovations are constants at each step. After integration of the remaining states the upper bound becomes
$$
  Q\mathbb E_{i_1,\ldots,i_4}\bigg(\prod_j m_{i_j}\bigg)
       \left\langle w_{i_1}[w_{i_2}]_M,\ w_{i_3}[w_{i_4}]_M\right\rangle^2
                      \le Q M^4/k .
$$
Use (14) in $i_1$ with test vector $[w_{i_2}]_M w_{i_3}[w_{i_4}]_M$ of norm at most $M^2$, and $\mathbb E m_i\le1$. This contradicts $Q/k=(v/d)^{o(1)}$. Keeping one factor unclipped in each copy of the pilot vector is what permits (14) here. This proves case 3 of (1).

## 9. Finite accounting

[DATA] [Exact rational checks](code/check_codex_return_powers.py) verified 84 return truncations including 44 with nonzero loss, the corresponding 84 polynomial identities and remainder bounds, and 24 instances of (13)'s change of indices and (14)'s covariance inequality. The new auxiliary law had 52 column masses above one and 122 zero columns. The code also checked 49,152 terms in the integrated pilot bound, 24 mixed pilot identities and 420 one-coordinate product normalizations. These are small synthetic kernels. The tests do not certify packing, removal, the choice of constants or asymptotic implications.
