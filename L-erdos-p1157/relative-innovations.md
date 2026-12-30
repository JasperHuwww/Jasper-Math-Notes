# A power gain relative to the input rank on directed reversal graphs

[JOINT CONSEQUENCE, provisional hand proof] The positive product in [innovation walks](ramsey/innovation-walks.md) gives an absolute power bound. We obtain a **relative** power bound, without a rate on the swaps. The extra coordinates in the spectral test come from the residual directions of [masked contractions](masked-contractions.md). For each row we use a probability distribution of correlated rows and predict the sign conditionally on that second row. The distributions must have both controlled marginals and sufficiently small atoms. A high even degree, taken on the actual observations before any swaps, provides both requirements.

## 1. Statement

Use the half regime and notation of [weighted walk products](weighted-walk-products.md). In particular $R=1+N/n^2$, $v=n/R\to\infty$. Suppose $\mathbb E_{j,e}D(j,e)K_3(j,e)=o(1)$ and $\mathbb E D\ge\delta>0$, with $D$ binary, zero outside $J\times Y$. Use
$$
     L=\mathbb E_j1_J(j)M_j^{\otimes 2h},\qquad h=2
$$
in general, or $h=1$ for $D=1_{J\times I}$. Let $0<\epsilon<1$ be fixed, $d=d_\epsilon$ the least rank capturing $1-\epsilon$ of the squared singular mass of $g/n$, and $P_p=\sum_i\sigma_i(L)^p$ for fixed $p>0$. Then for some $c=c(p,\delta,\epsilon)>0$,
$$
        \boxed{\quad 1+P_p/d\ \gg_{p,\delta,\epsilon}\
                                  (2+v/d)^c .\quad}              \tag{1}
$$
In the regime $v/d\to\infty$ the one on the left can be dropped. This removes the error term for a power gain in [entropy powers (14)](ramsey/entropy-powers.md) on rectangles, and works for the four-position walk on arbitrary directed selections. It does not assert a power gain above a constant singular threshold.

It suffices to rule out
$$
      v/d\to\infty,\qquad M=1+P_p/d,\qquad \log M=o(\log(v/d)).    \tag{2}
$$
Indeed if no uniform exponent works take exponents and proposed implicit constants $1/l$ at successively large orders with the half-regime and reversal errors tending to zero. Write $p(b)=\#\{\sigma_i(L)>b\}$. Throughout use full probability inner products and ordinary matrix products. Denote the transition indicator by $B(x,a,j)=1_J(j)F(x,j)F(a,j)$. All undefined evaluations below give zero.

## 2. First response and the input rank

Define real observations with a label $e$ as coordinate by
$$
 \begin{split}
 Y_e&=-D(j,e)H(e,P_ja)\,g(T_eP_ja,P_jx),\\
 p_{xaj}(e)&=F(x,e)Y_e,\\
 u_{xa}&=\mathbb E_j B(x,a,j)p_{xaj},\qquad
 A_{q,x}(a)=\mathbb E_j B(x,a,j)p_{xaj}^{\otimes q}.
 \end{split}                                                     \tag{3}
$$
We take $Y_e$ zero off $B$. Each row vector has norm at most one. For probability row matrices let $T_r$ denote squared Frobenius tail past rank $r$. There are constants $a_0,t>0$ depending only on $\epsilon,\delta$ such that with $r=\lfloor a_0 d\rfloor$,
$$
         \Pr_x\{T_r(A_{1,x})\ge t\}\ge t.                         \tag{4}
$$
Here $d\to\infty$ by cut.

To see this take $U=g-g^{[d-1]}$, so its mean square $\tau>\epsilon$, its row and column probability norms are at most one, and $\|U/n\|_{\rm op}\le d^{-1/2}$. The rank need not be separated. At each $x$ use $V_x(a,e)=F(x,e)U(a,P_e x)$ with the same operator bound in probability normalization, by injectivity. Then
$$
           \mathbb E_x\langle V_x,A_{1,x}\rangle
                         =(\mathbb E D)\tau/16+o(1).              \tag{5}
$$
Indeed on $B F(x,e)D(j,e)H(e,P_j a)=1$ replace $Y_e$ by $g(a,P_e x)$ using [synchronized support (1)](synchronized-support.md) and Cauchy. At fixed $a,e$ remove $F(x,j)$ by the cut operator estimate against $F(x,e)(Ug)(a,P_e x)$ of norm at most one and the remaining weight on $j$. Here $Ug$ is entrywise. Integrate $x$ to get $\mathbb E_z H(e,z)(Ug)(a,z)$. In $L^1(a,e)$ this equals $t_a/2+o(1)$ by the cut of $H$, where $t_a=\mathbb E_z U(a,z)^2=\mathbb E_z(Ug)(a,z)$ by orthogonality. At fixed $j$, remove $H(e,P_j a)$ by cut against $F(a,j)t_a$ and $D(j,e)$ by injectivity. Remove $F(a,j)$ by cut once more. This proves (5) with no row spread requirement. The rank-$r$ part of $A_{1,x}$ contributes at most $\sqrt{r/d}$ by the nuclear norm, and its tail at most $\sqrt{T_r(A_{1,x})}$. Taking $a_0$ small proves (4).

## 3. Correlated rows in a controlled joint law

Let $q$ be the least even integer at least $\max(2,\log M)$. We first give a spectral upper estimate for $A_{q,x}$ at a rank $k$:
$$
       \mathbb E_x T_k(A_{q,x})\le (b+\sqrt{p(b)/k})^{1/2}
                  \quad (h=2),\qquad
       \mathbb E_x T_{p(b)}(A_{q,x})\le b^2\quad(h=1).             \tag{6}
$$
In the first case apply [weighted walk products (2)](weighted-walk-products.md) with weight $\prod D(j,e_i)$ and the product input on two symbols given by the factors $-H(e_i,v')g(T_{e_i}v',u')$. At each $x$ mask the columns by $\prod F(x,e_i)$ after evaluation. For rectangles the selector is constant in $j\in J$ so truncate $L$ directly. These are exact estimates even for moving $q$ and coincident probes. **No comparison with a product of correct predictions has been made.**

Since $p(b)\le d M b^{-p}$, taking $b=\exp(-Cq)$ and $k=\lceil d\exp(C' q)\rceil$ for suitably large constants gives a set of $x$ of measure at least $t/2$ passing (4) and satisfying
$$
               \sqrt{T_k(A_{q,x})}\le \tfrac12(t/2)^q.            \tag{7}
$$
Fix such an $x$. Let $r_i$ be the projection of $u_{xi}$ off its first $r$ covariance directions, where $i$ indexes a row. Suppress the dependence on $x$. Then
$$
         \mathbb E_i\|r_i\|^2\ge t,\qquad
    \mathbb E_i |r_i\rangle\langle r_i|\preceq r^{-1}{\rm Id}.
$$
For any row set $C$ of relative size at least $1-t/2$ we have
$$
  \mathbb E_a1_C(a)\langle r_a^{\otimes q}, A_{q,x}(a)\rangle
       \ \ge\ \mathbb E_a1_C(a)\|r_a\|^{2q}\ \ge\ (t/2)^q .
$$
This is Jensen for even $q$ including the null transitions, since $\langle r_a,u_{xa}\rangle=\|r_a\|^2$. By (7) the rank-$k$ projection retains half this pairing. Its squared lower bound gives a trace lower bound on the covariance of $r_a^{\otimes q}$ with weight $1_C$, by Cauchy. Squaring again and dividing by $k$ gives
$$
 \mathbb E_{a,i}1_C(a)1_C(i)|\langle r_a,r_i\rangle|^{2q}
                         \ge (t/2)^{4q}/(16k).
$$
The second moment is at most $1/r$. Thus for some **fixed** $\gamma>0$ and constant $C_0$,
$$
  \Pr_{a,i}\{a,i\in C,\ |\langle r_a,r_i\rangle|\ge\gamma\}
                    \ge 1/L_0,\qquad L_0=d\exp(C_0q).             \tag{8}
$$
Indeed choose $\gamma$ with $\gamma^{2q-2}/r\le(t/2)^{4q}/(32k)$ for every $q\ge2$ in use.

There is a kernel $0\le\lambda_x(a,i)\le L_0$ supported on these correlated pairs with both marginal densities at most one, and total mass at least $t/4$. Increase entries up to $L_0$ in any order until a row or column saturates, continuing with other entries. If total mass is below $t/4$, deleting the saturated rows and columns leaves one common index set of size at least $(1-t/2)n$ on which every eligible entry is full, contradicting (8). Take $\lambda_x=0$ at other $x$ and $r_i=0$ there. In particular
$$
          \mathbb E_{x,a,i}\lambda_x(a,i)\ge t^2/8,\qquad
                    L_0=d\,(v/d)^{o(1)}                           \tag{9}
$$
under (2). The densities here and below are relative to uniform probability, including the $1/n$ in each marginal.

## 4. Conditional prediction with one extra row

Write $\lambda=\lambda_x(a,i)$ and put
$$
       C(x,a,i,j)=B(x,a,j)\langle r_i,p_{xaj}\rangle^2,\qquad
       d_0=\mathbb E_{x,a,i,j}\lambda C .
$$
Here $0\le C\le1$. On the support of $\lambda$,
$\mathbb E_j C\ge\langle r_i,u_{xa}\rangle^2\ge\gamma^2$, hence $d_0\ge\gamma^2t^2/8$. Also $C\le\mathbb E_e D(j,e)$ by Cauchy. Restricting $j$ to degree at least $d_0/2$ retains at least $d_0/2$ of the $\lambda C$ mass.

Put $m=\lfloor\log(v/d)\rfloor$ and draw $m$ independent labels $e_1,\ldots,e_m$ from $Y$ with replacement. For fixed $x,i$ use the conditional law on rows $a$ with weights $\lambda_x(a,i)$, normalized to probability. Ignore zero fibres. Define
$$
      X_l=F(x,e_l)g(a,P_{e_l}x),\quad
      b_l=X_l-\mathbb E[X_l\mid X_1,\ldots,X_{l-1},x,i,\mathbf e].
$$
The expectation is over $a$ alone. The predictors do not use $j$, the weight $C$, or future probes. Inactive probes give $b_l=0$. We claim uniformly in $l$,
$$
                   \mathbb E\lambda C b_l Y_{e_l}\ge\gamma_1>0, \tag{10}
$$
including the probe average.

### 4.1. Weighted packing

Fix the earlier probes arbitrarily. For each high-degree $j$ and all but $o(n)$ values of $x$ uniformly by cut of $F$, the strip $S_{x,j}=\{P_e x:F(x,e)D(j,e)=1\}$ has density $\ge\kappa$ for some fixed $\kappa>0$. At fixed $x,j,i$ the predictors as the current $e$ varies give at most $2^m$ sign strings on this strip, one per earlier history. Predict by sign, taking ties positive.

The total $\lambda$-mass over $a,i$ of rows with at most $\omega n$ mistakes is $o(1)$ for $\omega=\kappa^2/200$. Here the number of strings **across** $i$ might be large. To verify the bound, discard rows with fewer than $\kappa n/3$ occupied places on the strip at $o(1)$ cost by cut and the first marginal. For each $i$ group the remaining covered rows by predicted string, with weights $w_{ia}=\lambda_x(a,i)/n$. Within each group take one row as centre, so each row misses at most $2\omega n$ of its occupied symbols in the strip. Let $u$ be the sum of weights in a group. As in [innovation walks §2](ramsey/innovation-walks.md), the weighted number of successful reciprocal crosses in this group, counting repeats, is at least
$$
                 n u^2((\kappa/3-2\omega)^2-4\omega).
$$
Indeed restrict the matchings of its rows to the occupied symbols of the centre in the strip and sum common label counts by Cauchy. Injectivity bounds the losses at the two opposite cells by $4\omega n$ per pair. For any row pair the total charge factor over all groups is at most
$$
              \sum_i w_{ia}w_{ia'}\le L_0/n
$$
by the atom and first marginal bounds. The total available unweighted count is at most $12N+n^2$ by [fresh flip (3)](fresh-flip.md) with the appropriate orientation. Therefore $\sum u^2\ll_\kappa L_0R$. With at most $n2^m$ groups this gives
$$
             n^{-1}\sum u\ll_\kappa\sqrt{2^m L_0/v}=o(1)          \tag{11}
$$
by (9) and $\log 2<1$. This use of both the joint atom bound and a marginal avoids paying for $n$ unrestricted additional rows.

### 4.2. Activation

Let $A(x,a,i,e)$ indicate an active mistake at current probe $e$. By (11), the mass $\mathbb E\lambda C D(j,e) A(x,a,i,e)$ has a fixed positive lower bound. We can retain a fixed positive mass with $H(e,P_ja)=1$. To justify the insertion, sample one $i$ for each $(x,a)$ with probabilities $\lambda_x(a,i)/n$ and a null value for the leftover probability. Given this choice and $x$, use [moving glue §§1,3](ramsey/moving-glue.md) on $(a,j)\mapsto P_j a$, position weight $C$ (zero at a null value), with masks $D(j,e)$ and $A(x,a,i(x,a),e)$. Both are allowed. The positive lower bound in expectation gives a positive fraction of choices and $x$ with mass bounded below, on each of which the insertion works uniformly by subsequences. Fractional position weights can first be thresholded. Averaging proves the assertion. This argument allows the two masks to be correlated through the chosen index, without applying removal inside a sparse conditional law of rows.

On active tests with $D(j,e)H(e,P_j a)=1$ the swap gives $Y_e=X_l$ up to vanishing full mass. The marginal of $\lambda C$ on $x,a,j$ is bounded by one, so this remains a negligible error for each averaged step. Since $|b_l|\le2$ and $b_l X_l\ge A$, this proves (10).

## 5. Retaining the extra factor in the spectral bound

Use the positive polynomial
$$
    Z(t')=\mathbb E\lambda C \prod_{l=1}^m(1+t' b_l Y_{e_l}).
$$
By (10), Jensen with density $\lambda C/d_0$ and $\log(1+u)\ge u-u^2$ on $|u|\le1/2$,
$$
            Z(t')\ge d_0\exp(\gamma_1 t' m/2)\qquad
                  (0<t'\le\min(1/4,\gamma_1/8)).                 \tag{12}
$$
There is no product swap error. The coefficients are tested on actual walks as follows.

At fixed $\mathbf e$ put $b_Q=\prod_{l\in Q}b_l$ for all subsets of $[m]$. Under the conditional law of §4 the functions $b_Q$ satisfy the Bessel inequality with constant one, including the empty product. Split any linear combination according to the last bit, condition on its past and use its conditional variance at most one, then induct. For two extra independent labels $e,e'$ define the output vector
$$
   V_{Q,e,e'}(x,a)=F(x,e)F(x,e')
           \mathbb E_i\lambda_x(a,i)b_Q(x,a,i)r_i(e)r_i(e').
$$
The two extra factors come from the square in $C$. We have
$$
 \mathbb E_{e,e'}\|V_{Q,e,e'}\|^2\le1,\qquad
 \sum_Q\mathbb E_{e,e'} |V_{Q,e,e'}\rangle\langle V_{Q,e,e'}|
                             \preceq r^{-1}{\rm Id}.             \tag{13}
$$
The first follows by Jensen over $i$ using its subprobability weights, then the conditional Bessel bound and $\|r_i\|\le1$. For the second, take any coefficient functions $a_Q(e,e')$. In the squared norm of $\sum_Q\mathbb E_{e,e'}a_Q V_{Q,e,e'}$ use Jensen over $i$ as before. At fixed $x,i$ apply conditional Bessel with coefficients
$$
               \langle a_Q,(F(x,\cdot) r_i)^{\otimes2}\rangle .
$$
The conditional mass $\mathbb E_a\lambda_x(a,i)$ is at most one by the **second** marginal. Dropping it and averaging $i$ costs at most $r^{-1}\sum_Q\|a_Q\|_2^2$ by the tensor covariance bound and contractivity of the common mask at $x$. This proves (13) by duality.

Write $l_q=\binom mq$ and $A_q=[(t')^q]Z$. For uniform $Q$ of size $q$ expand $C$ using $e,e'$. With the multiset of labels $\mathcal E=(e,e',(e_l)_{l\in Q})$ put
$$
 w(u,v')=\prod_{z\in\mathcal E}[-H(z,v')g(T_z v',u)],\qquad
 \beta(j)=\prod_{z\in\mathcal E}D(j,z).
$$
Use $V=V_{Q,e,e'}$ and $U_j=1_J(j)M_j^{\otimes 2}$. Then
$$
           A_q/l_q=\mathbb E_{\mathbf e,Q,e,e',j}
                                      \beta(j)\langle V,U_j w\rangle .
$$
For $h=1$ the selector on $J$ is independent of $j$, so absorb it into $w$. For $h=2$ use weighted Cauchy and $\mathbb E\|V\|\le1$ to get
$$
  |A_q/l_q|^2
  \le \mathbb E\,\langle V,U_jw\rangle^2/\|V\|
  =\mathbb E\langle V^{\otimes2}/\|V\|, Lw^{\otimes2}\rangle .      \tag{14}
$$
Zero vectors contribute zero. This normalization matters since $\|V\|$ need not be bounded pointwise. The normalized tensor square has the same norm and satisfies (13) as well, by bounding its second normalized outer product by the identity. Thus for either $h$, projection above singular threshold $b$ yields
$$
       |A_q/l_q|\le1,\qquad
       |A_q/l_q|^h\le b+\sqrt{p(b)/(r l_q)}.                      \tag{15}
$$
Indeed the mean squared output norm is at most one, and (13) bounds the mean squared projection onto the large left singular directions by $p(b)/(r l_q)$.

## 6. Choosing the degree

Set $t'$ to a sufficiently small fixed positive constant as in (12), and put $s'=t'm$. As in [innovation walks §5](ramsey/innovation-walks.md), choose $0<\xi<1$ with $\xi(1+\log(1/\xi))<\gamma_1/4$. The degrees below $\xi s'$ contribute in absolute value at most
$\xi^{-\xi s'}(1+\xi t')^m\le\exp(\gamma_1 s'/4)$, and those above $4s'$ at most $4^{-4s'}(1+4t')^m\le e^{-s'}$. By (12), some $\xi s'\le q\le 4s'$ has $|A_q/l_q|\ge e^{-s'}$ for all sufficiently large $m$. Applying (15) with $b=e^{-2h s'}$ gives
$$
   P_p\ge b^p p(b)\ \ge\
       \frac r4 \exp\big(\xi s'\log(1/(4t'))-2h(1+p)s'\big).
$$
Here $l_q\ge(m/q)^q$. Choose $t'$ so small that the coefficient of $s'$ in the exponent exceeds one. Since $r\gg d$, this contradicts (2), proving (1).

Two different degree choices enter the proof. The first is even and of order $1+\log M$, to find the conditional laws with fixed correlation. The second is selected by (12) and can be much larger. Only degree one uses the comparison with the true sign. Neither step requires a rate in the removal lemma.

## 7. Finite accounting

[DATA] [Checks](code/check_codex_relative_innovations.py) on 40 boards used random capped joint laws on correlated pairs, both types of selector, and three probe indices with replacement. They verified 5,928 even power inequalities, 5,733 conditional charges, 1,440 coefficient expansions and 684 conditional positive semidefinite inequalities. The 180 mixed covariance tests used coordinate projections with their actual trace as an upper bound in place of the leading-space bound $1/r$. The tests do not address limiting packing, removal or the power exponent.
