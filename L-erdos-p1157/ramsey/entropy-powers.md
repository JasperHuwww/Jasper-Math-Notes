# Sign packing by products of conditional prediction errors

[PROOF, provisional hand proof] We strengthen the quantitative walk estimate of p1157 [tensor slices §§1–5](../tensor-slices.md). Two ingredients are a dimension estimate at arbitrary fixed tensor degree for separated **sign** vectors and a change of degree in the contraction step. The final statement retains the error term, and is a necessary condition on low reversal counts. All logarithms are natural.

## 1. The packing estimate

Let $v_1,\ldots,v_N$ be signs on a finite probability space, in probability $L^2$. Suppose distinct vectors have mutual distance at least $\eta>0$. For fixed integer $q\ge1$ there are $\delta=\delta(q,\eta)>0$ and $C=C(q,\eta)$ such that
$$
 \boxed{\quad \mathbb E_i\operatorname{dist}(v_i^{\otimes q},V)^2
                  \le\delta,\quad \dim V\le D
        \quad\Longrightarrow\quad
            \log N\le C(1+D^{1/q}).\quad}                       \tag{1}
$$
The index is uniform. Tensor coordinates are sampled independently with replacement. No orthogonality or additional assumptions on the signs are needed.

### 1.1. A dimension test on a binary code

Let $X=(X_1,\ldots,X_m)$ be uniform on $N$ distinct sign strings with $\log N\ge c m$, $c>0$ fixed. Define
$$
  p_j=\mathbb E[X_j\mid X_1,\ldots,X_{j-1}],\qquad
                  b_j=X_j-p_j .
$$
Choose $+1$ at ties when predicting by the sign of $p_j$. Write $I$ for a $q$-element subset of $[m]$, $X_I=\prod_{j\in I}X_j$, $b_I=\prod_{j\in I}b_j$. For any scalars $a_I$,
$$
                  \mathbb E\left(\sum_I a_I b_I\right)^2
                                     \le\sum_I a_I^2.             \tag{2}
$$
Group terms by the last index. Different groups are orthogonal by conditioning on the past of the larger last index. Within the group ending at $j$, the coefficient of $b_j$ is measurable in the past, and the conditional second moment of $b_j$ is $1-p_j^2\le1$. Drop that last factor by conditioning and apply induction on $q$ to the coefficient. The empty product starts the induction. In particular no independence of the $b_j$ was used.

Every string is determined by the set of prediction mistakes. Run the deterministic predictions from the beginning and reverse them at precisely the indicated steps. Predictions at unreachable prefixes can be assigned arbitrarily. For $0<u<1$ and small $a>0$, the number of strings making at most $am$ mistakes is at most
$$
                \sum_{j\le am}\binom mj\le u^{-am}(1+u)^m.
$$
Choose $u$ then $a$ so the exponent per letter is below $c/2$. For large $m$ at least half the strings make at least $am$ mistakes. Now $X_jb_j=1-X_j p_j$ is nonnegative, and is at least one at every mistake. Thus for $m$ also large relative to $q/a$, with $L=\binom mq$,
$$
          L^{-1}\sum_I\mathbb E X_I b_I
                    \ge \tfrac12(a/2)^q=:\gamma.                \tag{3}
$$
Indeed count subsets of the mistakes on each such string.

Suppose the vector $(X_I)_I$ at every string is approximated by a vector $Y$ in a common subspace of dimension at most $D$, with $\mathbb E\|X_{\bullet}-Y\|_{\ell^2}^2\le e L$. Use the orthogonal projection for $Y$, so $\mathbb E\|Y\|_{\ell^2}^2\le L$. By (2) the expected squared norm of the projection of $(b_I)_I$ to this subspace is at most $D$, and its total expected squared norm at most $L$. Two uses of Cauchy in (3) give
$$
                         \gamma\le\sqrt e+\sqrt{D/L}.             \tag{4}
$$
Consequently $e\le\gamma^2/4$ forces $D\ge \gamma^2 L/4$.

### 1.2. Sampling coordinates

Assume $0<\eta\le2$ and $N\ge2$. Sample $m=\lceil 16\eta^{-2}\log(2N)\rceil$ coordinates independently. Each pair of vectors agrees at all positions with probability at most $(1-\eta^2/4)^m$. The probability of any collision is below $1/4$. For each $q$-element subset of the sampled **indices**, read the tensor at those coordinates in increasing index order. The underlying coordinate values may repeat. Each such evaluation has the full product law. Evaluating approximations in $V$ therefore gives expected mean squared error over strings and subsets at most $\delta$, in a common evaluation subspace of dimension at most $D$. With probability at least $3/4$ this error is at most $4\delta$ by Markov. Fix a sample meeting both requirements, and use (4) with $c>0$ depending only on $\eta$ since $\log N/m$ is bounded below. Set $\delta\le\gamma^2/16$. For large $m$, $D\gg_{q,\eta} m^q$. Bounded $m$ is included by the additive constant in (1). This proves (1).

## 2. A higher degree in the contraction

For $n$ unit sign vectors $v_i$ put
$$
       T_h(s)=\min_{\dim V\le s}\mathbb E_i
                       \operatorname{dist}(v_i^{\otimes h},V)^2 .
$$
Take $0<t,\eta\le1$, integers $h,q\ge1$ and $1\le s\le k\le l$. We claim that for some $c_{q,\eta,t}>0$,
$$
 \begin{split}
 T_h(s)&\ge t,\qquad T_{2h}(k)\le t^2/8,\\
 T_{(q+1)h}(l)&\le c_{q,\eta,t}\,s/k
 \end{split}                                                       \tag{5}
$$
imply that at least $tn/4$ of the original vectors can be covered in norm by
$$
                C_{q,\eta,t}\,k
                   \exp\big(C_{q,\eta,t}(kl/s^2)^{1/q}\big)       \tag{6}
$$
balls of radius $\eta$ centred at original vectors. The constants are independent of $h$. In particular the loss in the dimension occurs with exponent $1/q$. This uses an extra approximation at degree $(q+1)h$.

Write $w_i=v_i^{\otimes h}$, $u_i=Qw_i$ for the projection off a leading $s$-space, so $\mathbb E_i u_i u_i^*\preceq s^{-1}{\rm Id}$ and $\mathbb E_i\|u_i\|^2\ge t$. As in [tensor slices §1.1](../tensor-slices.md), on any set $B$ omitting at most $tn/2$ indices we have
$$
 \Pr_{i,j}\{i,j\in B,\ |\langle u_i,u_j\rangle|\ge\alpha\}
      \ge t^4/(128k),\qquad \alpha^2=t^4s/(128k).
$$
Indeed the mean squared norm of $u_i^{\otimes2}$ with indicator of $B$ is at least $t^2/4$ by Cauchy. The projected rank-$k$ approximation captures at least $t^2/8$ of this mass. The squared Hilbert-Schmidt norm of the restricted covariance is at least $t^4/(64k)$, and pairs below $\alpha$ cost at most $\alpha^2/s$ in this fourth moment. This step uses degree $2h$ only.

Now take a projection $P$ attaining the last tail of (5). Contract **one** copy of $w$:
$$
              A_j=(\langle u_j|\otimes{\rm Id})P
                           \quad\text{on the }q+1\text{ copies}.
$$
The output consists of $q$ copies. As in tensor slices (3),
$\mathbb E_j\|A_j\|_{\rm HS}^2\le l/s$. Choose $0<\xi\le1$ with $4\xi^2\le\delta(q,\eta)$ in (1). Discard indices with $\|A_j\|_{\rm HS}^2>8l/(ts)$ and those with $\|(1-P)w_i^{\otimes(q+1)}\|>\xi\alpha$. Their union costs at most $tn/4$ provided $c_{q,\eta,t}\le t^5\xi^2/1024$. For a retained $j$ the output singular space of $A_j$ above $\xi\alpha$ has dimension at most $8l/(ts\xi^2\alpha^2)$. For every retained $i$ with $|\langle u_j,u_i\rangle|\ge\alpha$,
$$
      \|A_j w_i^{\otimes(q+1)}
                  -\langle u_j,u_i\rangle w_i^{\otimes q}\|
                              \le\xi\alpha .
$$
The error of dropping the other output singular directions is also at most $\xi\alpha$. Divide by the correlation. Thus $w_i^{\otimes q}$ has distance at most $2\xi$ from this one space.

On the group of these neighbours choose a maximal $\eta$-separated family in the $w_i$ norm. Apply (1) to this family of sign vectors on the $h$-fold product. Its size is at most $\exp(C_{q,\eta,t}(kl/s^2)^{1/q})$ after increasing the constant. The same approximation to each member permits taking this subfamily before testing its mean error. Every neighbour lies within $\eta$ of a chosen $w$ centre. When $h$ is odd, $\langle v_i,v_j\rangle^h\ge1-\eta^2/2>0$ implies the same distance bound on the original vectors. When $h$ is even use either sign of the original centre. To ensure centres are drawn from the original list, one may throughout use separation and covering radius $\eta/2$ on the $w$ vectors and then choose a representative of each nonempty sign class, with final radius $\eta$. This uses $\delta(q,\eta/2)$ and the corresponding smaller $\xi$ in the preceding steps.

Until $tn/4$ indices have been covered the remaining good set misses at most $tn/2$. It contains a centre with at least $t^4 n/(128k)$ remaining neighbours by the pair estimate. Cover this group and remove it. There are at most $128k/t^4$ groups. This proves (6).

In the half regime, for the rows of any shadow sign restricted to a strip of relative size at least $\kappa>0$ in the column part, take $\eta=\kappa/100$. By the matching packing estimate of [tensor slices §2](../tensor-slices.md), covering a fixed positive fraction requires $\gg_{t,\kappa} n/R$ such balls, where $R=1+N/n^2$ and $N$ now denotes the four-edge count. Consequently (5) gives
$$
       \boxed{\quad n/R\le C_{q,t,\kappa}\, k
                   \exp\big(C_{q,t,\kappa}(kl/s^2)^{1/q}\big).\quad} \tag{7}
$$
For the packing estimate the centres can also be chosen among the typical covered rows by doubling the radius. The usual count of common inputs to their matchings inside the occupied strip of each centre still has a positive constant after subtracting the two error sets at that radius.


## 3. Every fixed logarithmic exponent in the walk bound

[JOINT CONSEQUENCE, provisional] In the half regime let $J,I$ be any sets of labels with relative sizes at least $\kappa_0>0$. Use $f,g,h_0$ for the signs on $XY,XZ,YZ$. Let $P_j$ be the matching at $j$, $M_j$ its pullback with zero padding, and
$$
 \begin{split}
 L_J&=n^{-1}\sum_{j\in J}M_j^{\otimes2},\qquad
       P_p=\sum_i\sigma_i(L_J)^p\quad(p>0),\\
 E_*&=\mathbb E_{j,e}1_J(j)1_I(e)K_3(j,e)
             +\|g/n\|_{\rm op}+\|f/n\|_{\rm op}^2
                                    +\|h_0/n\|_{\rm op}^2 .
 \end{split}
$$
Here $K_3(j,e)$ is the unsigned count on the fixed pair, with the normalization of [pair centres §1](pair-centres.md). The walk matrix uses ordinary partial permutations and ordinary singular values. Let $d$ be the least rank capturing $1-\epsilon$ energy of $g/n$, for $0<\epsilon<1$ fixed. For every fixed $A,B>0$ we obtain
$$
 \boxed{\quad 1+P_p/d\ \gg_{\epsilon,\kappa_0,p,A,B}
        \min\big(E_*^{-A},\ [\log(2+n/(dR))]^B\big).\quad}         \tag{8}
$$
This strengthens [tensor slices (11)](../tensor-slices.md) by permitting $B$ arbitrary. It uses no hypothesis that $J=I$ or that these sets are extremal. The rate still depends on the actual errors. In particular with $E_*\to0$ and $dR=o(n)$ the left side dominates every fixed power of $\min(E_*^{-1},\log(2+n/(dR)))$, in the sense of ratio tending to infinity by increasing the fixed exponents.

### 3.1. Strip inputs

We use the following two estimates from [synchronized support §8](../synchronized-support.md) and [tensor slices §§4–5](../tensor-slices.md). At row $x$ put $Z_x=\{P_e x:e\in I,\ x\in A_e\}$. Call $x$ typical if $|Z_x|\ge\kappa n$ with $\kappa=\kappa_0/4$. Define $T_{a,x}$ on the rows of $g$ restricted to $Z_x$, using probability there. Let $p_J(b)$ count singular values of $L_J$ greater than $b$. For every fixed positive integer $a$ and even for moving $0<b\le1$,
$$
            \mathbb E_x1_{\rm typ} T_{a,x}(p_J(b))
                               \le C_{a,\kappa_0}(E_*+b^2).       \tag{9}
$$
The proof pairs $a$ probes with the same transition, using the common row as the first position. There are $a$ scalar swap errors with cost bounded by the unsigned count and the input operator norm, $a$ mask removals by the $YZ$ cut operator, and two by the $XY$ cut operator. The output singular truncation error in mean square costs $b^2$. The coefficient to divide by is $|J|/(2^{a+2}n)$ and restriction to a typical strip costs at most $\kappa^{-a}$ in squared norms. The detailed product identity is synchronized support (17).

Also for fixed $a_0,t>0$ depending only on $\epsilon,\kappa_0$,
$$
      \Pr_x\{x\text{ typical},\ T_{1,x}(\lfloor a_0 d\rfloor)\ge t\}
                                    \ge t .                       \tag{10}
$$
Indeed typical strips cover almost every symbol with probability at least $\kappa$ by the cut of $H$, as atypical $x$ have negligible mass by the cut of $F$. Sample a fixed number $m$ of independent strips with $(1-\kappa)^m<\epsilon/4$. Assemble a matrix by using the first available typical strip on each column, with zero elsewhere. Its rank is at most $m\lfloor a_0d\rfloor<d$ for $a_0=1/(2m)$. The expected squared error is at most $\epsilon/4+o(1)+m\mathbb E_x1_{\rm typ} T_{1,x}(\lfloor a_0d\rfloor)$, so the latter mean is bounded below. Here $d\to\infty$ by cut.

### 3.2. Iteration with an additional high degree

Suppose (8) fails and put
$$
          L=\log(2+n/(dR)),\qquad M=1+P_p/d .
$$
We can take $M=o(L^B)$ and $M=o(E_*^{-A})$ simultaneously. Then $L\to\infty$ and $E_*\to0$. Also $M\to\infty$ by [tensor slices (8)](../tensor-slices.md), or by using the same two strip inputs with fixed truncation thresholds if $M$ stayed bounded. Fix $0<\lambda<\min(1,1/A)$, then an integer $q$ such that
$$
                 q>B\max(2\lambda,1+\lambda(1+p/2)).
$$
For $z=M^\lambda$ this gives
$$
            z\to\infty,\qquad zE_*=o(1),\qquad
                   (z^2+Mz^{1+p/2})^{1/q}=o(L).                  \tag{11}
$$
Fix an integer $b_0$ with $b_0\lambda>1$. Start with $s_0=\lfloor a_0d\rfloor$, $t_0=t$ and take
$$
     h_i=2^i,\quad s_{i+1}=\lceil z s_i\rceil,\quad
                       t_{i+1}=t_i^2/8\quad (i<b_0).
$$
All $s_i$ are at least a constant times $d$ and at most $d$ times a fixed power of $L$. Consequently $\log(n/(s_iR))=L-O(\log L)$.

At each stage we claim that on typical strips, except for a fraction at most $t/(2b_0)$ of all rows,
$$
          T_{h_i,x}(s_i)\ge t_i\quad\Longrightarrow\quad
                      T_{2h_i,x}(s_{i+1})>t_{i+1}.               \tag{12}
$$
Use $k=s_{i+1}$ and $b^2=c_i/z$ for a sufficiently small fixed $c_i>0$. Set $l=\max(k,p_J(b))$. By $p_J(b)\le P_p b^{-p}$,
$$
                  kl/s_i^2\ll_{i,c_i,\epsilon,\kappa_0}
                                   z^2+M z^{1+p/2}.
$$
Apply (9) at degree $(q+1)h_i$, so the last tolerance in (5), which is at least a fixed positive multiple of $1/z$, holds except on the allowed fraction by (11) and Markov. The degree and all its constants were fixed before choosing $c_i$. If (12) failed on any remaining typical strip then both other conditions in (5) would also hold. Equation (7) would give $\log(n/(kR))\le O(1+(kl/s_i^2)^{1/q})=o(L)$, a contradiction.

By (10) at least fraction $t/2$ now satisfy $T_{h_{b_0},x}(s_{b_0})\ge t_{b_0}$ on typical strips. But $s_{b_0}/(dM)\to\infty$, so for each fixed $b>0$, $p_J(b)=o(s_{b_0})$. Apply (9) at degree $h_{b_0}$, then decrease $b$ to zero. This contradicts the positive lower bound and proves (8).

### 3.3. Starting at a higher degree

In the admissible-square setting of [mixed power swaps (2)](mixed-power-swaps.md), take $I=S$ and $\rho>(1-1/H)\rho_*$ for a fixed positive integer $H$. One can replace $d$ in (8) by $d_\epsilon^{(H)}$, the rank capturing $1-\epsilon$ of the full degree-$H$ product. Indeed it suffices to obtain (10) at degree $H$. On a contrary subsequence there would be slowly decreasing $a_0,t$ with $a_0d_\epsilon^{(H)}\to\infty$ and vanishing mean strip tail at rank $\lfloor a_0d_\epsilon^{(H)}\rfloor$. This uses the fact that $d_\epsilon^{(H)}\to\infty$. To see that fact the squared Hilbert-Schmidt norm of the product covariance is the mean of $\langle v_i,v_j\rangle^{2H}$ for the full input sign rows, at most its version at $H=1$, which vanishes by cut. The full-denominator masked error also vanishes by the negligible atypical mass. Mixed power swaps (2) at $r=d_\epsilon^{(H)}-1$ gives a contradiction. Now use $h_i=2^i H$ in the iteration. In particular for $d_H=d_\epsilon^{(H)}$ we have
$$
     1+P_p/d_H\ \gg\ \min\big(E_*^{-A},[\log(2+n/(d_H R))]^B\big).
                                                                    \tag{13}
$$
Constants in this higher-degree application may depend on the sequence and the density margin. At maximal density it applies at every fixed $H$.


## 4. A power bound in the effective order

[PROOF, provisional] In fact for each fixed $A>0$ there is $c=c(\epsilon,\kappa_0,p,A)>0$ with
$$
      \boxed{\quad 1+P_p/d\ \gg_{\epsilon,\kappa_0,p,A}
               \min\big(E_*^{-A},\ (2+n/(dR))^{c}\big).\quad}     \tag{14}
$$
This strengthens (8) when the second term is limiting. The exponent is not uniform in $A$. We give the uniform-in-degree bounds before allowing a degree to grow.

### 4.1. Dimension and cover costs

For fixed $\eta$ and all $q\ge1$ we can take in §1
$$
      \delta(q,\eta)=\exp(-C_\eta q),\qquad
                   \log N\le C_\eta q(1+D^{1/q}).                \tag{15}
$$
Indeed $c$ in §1.1 is fixed by $\eta$ alone, as are $u,a$. For $m\ge C_\eta q$, the fraction with at least $am$ mistakes is at least half, and $\binom{\lceil am\rceil}q/\binom m q\ge(a/2)^q$. Use $\gamma=\tfrac12(a/2)^q$ and $\binom m q\ge(m/q)^q$ in (4). For $m<C_\eta q$ the second bound of (15) is immediate. The sample has no dimension-dependent exceptional probability, because the approximation test uses the **average** over sampled subsets.

Thus the last tolerance in (5) may be taken to be $\exp(-C_{t,\kappa}q)s/k$ for a strip of relative size at least $\kappa$. In fact take $\xi^2=\delta(q,\eta/2)/4$ with $\eta=\kappa/100$. The contracted dimension is at most $\exp(C_{t,\kappa} q)kl/s^2$. Taking its $q$-th root and applying (15), then allowing the two signs and the greedy group count, gives
$$
        \log\big(n/(kR)\big)
                   \le C_{t,\kappa} q(kl/s^2)^{1/q}.              \tag{16}
$$
This holds whenever the three tests of (5) hold with this tolerance. The only large-order qualification comes from the positive fraction of typical shadow rows in the packing argument, independent of both degrees. Enlarging $C_{t,\kappa}$ in the tolerance and in (16) is harmless.

### 4.2. Uniformity of the walk estimate

For a constant $C=C(\kappa_0)$ the right side of (9) is at most
$$
                          \exp(Ca)(E_*+b^2)                       \tag{17}
$$
for **all** integers $a\ge1$ and all $0<b\le1$. Here is a direct error check. For probe labels $\mathbf e\in I^a$, working with full product denominators, set
$$
 V_{\mathbf e}(x,y)=\prod_i F(x,e_i)g(y,P_{e_i}x),\qquad
 W_{\mathbf e}(u,v)=\prod_i H(e_i,v)g(T_{e_i}v,u)
$$
with undefined terms set to zero. Multiply $L_J W_{\mathbf e}$ on the output by $\prod_i F(x,e_i)$. A swap changes the product to $(-1)^a V_{\mathbf e}$ times its domain coefficient
$$
         C_{\mathbf e}(x,y)=
            \mathbb E_j1_J(j) F(x,j)F(y,j)\prod_i H(e_i,P_j y).
$$
This comparison is approximate. At a fixed pair $j,e$ the signed equality fails exactly when the two signs agree on the active domain. Its indicator there is twice the product of the two occupied indicators minus half the sum of the signs. The two single signs cost at most $\|g/n\|_{\rm op}$ each on averaging by separate injections. Hence the mean squared error in the product step is at most $4a(2\mathbb E1_J1_I K_3+\|g/n\|_{\rm op})$ by Jensen and a union bound, without deleting coincident probes.

Replacing the $H$ terms by $1/2$ one by one costs at most $\|h_0/n\|_{\rm op}/2$ each in probability $L^2$. Indeed fix $x,y$ and every other probe, and apply the operator estimate in $(e_i,P_j y)$ with a bounded weight on $j$. For the two $F$ terms use $x,j$ then $y,j$ and cost at most $\|f/n\|_{\rm op}/2$ each. The final coefficient is $(|J|/n)2^{-a-2}$. The squared error in this coefficient step is at most $(a+2)^2 E_*$. Truncating $L_J$ to singular values above $b$ costs at most $b$ in $L^2$, even with the output mask, since $\|W_{\mathbf e}\|_2\le1$. At fixed $x$, the output vectors in the $y$ variable as $\mathbf e$ varies belong to one subspace of dimension at most $p_J(b)$, also after the scalar mask at that $x$. Reindex $\mathbf e$ on the retained domain by $(P_{e_i} x)_i$. Division by the coefficient squared and restriction to a typical strip cost at most $2^{2a+4}\kappa_0^{-2}(4/\kappa_0)^a$. The squared triangle inequality and absorption of polynomial factors in $a$ give (17). This is a finite estimate with no implicit error depending on the degree.

### 4.3. Choosing the degree

Suppose no exponent in (14) is possible. Taking successively $c=1/j$ and proposed implicit constants $1/j$ in a contrary sequence gives
$$
        L=\log(2+n/(dR))\to\infty,\quad
          \log M=o(L),\quad M=o(E_*^{-A}).
$$
For a uniform assertion choose the orders tending to infinity and the half-regime errors tending to zero during this selection. In particular $E_*\to0$, and $M\to\infty$ by (8). Fix $0<\lambda<\min(1,1/A)$ and use the same $z=M^\lambda$, $b_0$, $s_i$, $h_i$, $t_i$ as in §3.2. Now $\log(n/(s_iR))=L-O(1+\log M)$ at every stage, since $b_0$ is fixed. Let $C_1$ dominate the constants in the exponents of all the tolerances of §4.1 at these finitely many $t_i$. Choose $C_2\ge 2C\max_{i\le b_0}h_i$, with $C$ from (17).

Choose $K>C_1+C_2+1$ and $\alpha>0$ small enough that $\lambda+\alpha K<1/A$. For large $n$ set
$$
       q=\lfloor\alpha\log M\rfloor,\qquad
       b^2=M^{-\lambda}\exp(-Kq),\qquad
       k=s_{i+1},\qquad l=\max(k,p_J(b)).
$$
The mean error at rank $l$ in degree $(q+1)h_i$ is at most
$$
 \exp(C_2 q)(E_*+b^2)
      =o\big(\exp(-C_1q)/z\big).
$$
For the first term use $E_*=o(M^{-1/A})$ and for the second use the strict choice of $K$. The tolerance of §4.1 is therefore met outside a vanishing fraction of typical strips by Markov. Moreover
$$
       kl/s_i^2\ll z^2+Mz^{1+p/2}\exp(Kpq/2)=M^{O(1)} ,
$$
since $p_J(b)\le P_p b^{-p}$ and $s_i\gg d$. Thus $(kl/s_i^2)^{1/q}=O(1)$ as $q\asymp\log M$. If (12) failed on any remaining typical strip, (16) would force
$$
                   L-O(1+\log M)\le O(\log M),
$$
which is impossible. The iteration now concludes as in §3.2 at the **fixed** degree $2^{b_0}$. Only the additional contraction degree grows. This proves (14).

The same proof applies with the higher initial rank of §3.3, on any given sequence under its additional hypotheses. The constants can then depend on the initial strip lower bound in that argument. Neither version supplies a rate of decay for $E_*$.


## 5. Checks and scope

[DATA] [Integer checks](check_entropy_powers.py), seed 1157363, used 318 codes including every nonempty subset of the sign cubes of dimensions one through three and dependent codes through dimension eight. They checked 1,937 reconstructions from the mistake sets, 933 positive semidefinite inequalities for the full Bessel matrix by integer Schur complements, 3,912 directions and 978 projected tests. There were 143 exact sampling laws and 980 higher contractions. In 293,076 walk coefficient tests through degree six, 289,551 involved repeated probes and 142,188 had nonzero swap error bounds. These finite checks concern the accounting. The dimension estimate, growing-degree argument and asymptotic implications remain hand proofs.

This argument starts from a genuine sign matrix. The prediction tests use sign entries and tensor powers with product sampling. They do not establish the same covering exponent for arbitrary real unit vectors. In (14) the contribution $E_*$ includes the actual swap and shadow errors and cannot simply be replaced by a function of $N/n^3$ without another estimate.
