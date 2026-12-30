# Several starting rows and a common set of tests

[PROOF, provisional hand proof] This is a quantitative variant of [sparse walks §1](sparse-walks.md) for several paths using the same letters. The results only need the half regime with $N=o(n^3)$. The number of rows needed for the near-full exponent is fixed independently of $n$. Two rows suffice for a smaller exponent on positive mass. These assertions are about the joint law.

## 1. A mask paid for once

Use [one-test powers §1](one-test-powers.md) and base-two logarithms unless specified. In particular $v=n/(1+N/n^2)\to\infty$ and $g$ is the sign on $X\times Z$. Start with a parameter $\omega$, having an arbitrary probability distribution, and $k$ independent uniform rows $\mathbf a$, independent of $\omega$. Keep a subprobability, by any thinning on this space. Additional output randomness is permitted. The endpoint $y$ takes values in a finite probability space with reference law $\rho$. Write $L(\mathbf a,y)$ for the density of the retained joint law relative to $\mathrm{Unif}(X^k)\times\rho$, assumed absolutely continuous.

Suppose $D_\omega\subseteq Z$ has size at least $\kappa n$ with $0<\kappa\le1$, apart from negligible retained mass. Let $Y_i(y,z)$ be prescribed signs. Assume that on $D_\omega$
$$
                g(a_i,z)=\xi_i Y_i(y,z) u(z)\quad(1\le i\le k)        \tag{1}
$$
apart from $o(1)$ errors in the retained law and an independent uniform $z$. The individual signs $\xi_i$ may depend arbitrarily on the record but are constant in $z$. The common sign function $u$ can depend on the whole record. Use $e=1$ when allowing $u$, and $e=0$ if $u\equiv1$.

For every fixed
$$
      k>C>\frac{2}{\kappa}\big(\log_2(1/\kappa)+e\big)
$$
we have
$$
             \boxed{\quad\int L\,1_{\{L\le v^{k-C}\}}=o(1).\quad}    \tag{2}
$$
The mask need not be known at the endpoint. If there is a known superset $D_\omega\subseteq D'_y$ with $|D'_y|/|D_\omega|\le B$ off negligible retained mass, replace $\log_2(1/\kappa)$ by $\log_2 B$.

### 1.1. A collision and entropy inequality on a strip

Fix any strip $D$ of relative size $d\ge\kappa$ and any partition of $X$. Call a class $A$ large if $|A|/n\ge v^{-1+\epsilon}$, for fixed $0<\epsilon<1$. Put
$$
 \theta_A(z)=\Pr_{a\in A}[G(a,z)=1],\quad
 t_A=n^{-1}\sum_{z\in D}\theta_A(z),\quad
 H_A=|D|^{-1}\sum_{z\in D}H_2(\theta_A(z))
$$
where $H_2$ is binary Shannon entropy. Uniformly in the partition and strip,
$$
       \sum_{A\ {\rm large}}\frac{|A|}{n} (d/2-H_A)_+=o(1).          \tag{3}
$$

Take two independent uniform rows in $A$ and a fresh uniform label. The probability both rows are mapped into $D$ at that label is at least $t_A^2$ by Jensen. When an opposite incidence is missing, charge that direction by dropping the other row's activation. The two charges sum to $2 n^{-1}\sum_{z\in D}\theta_A(z)(1-\theta_A(z))$ by injectivity. Let $E_A$ count full ordered double-positive angles between the rows of $A$ including diagonal, summed over all labels. Thus
$$
            t_A^2\le dH_A/2+E_A/(n|A|^2).                           \tag{4}
$$
Here $H_2(p)\ge4p(1-p)$. For example expand $1-H_2((1+x)/2)$ in even powers of $x$ with coefficients $1/((2j)(2j-1)\ln2)$ for $j\ge1$. They are positive and sum to one by continuity at $x=1$.

The total weighted last error on large classes is at most
$$
             \frac{(12N+n^2)v^{1-\epsilon}}{n^3}=O(v^{-\epsilon})
$$
by the disjoint charge in [one-test powers (16)](one-test-powers.md). Also $\sum_A (|A|/n)|t_A-d/2|=o(1)$ by cut of $G$ uniformly in $D$, using the union of the positive classes and its complement. This proves (3).

### 1.2. The size of the observed class

Fix $\alpha>2/\kappa$ and $m=\lceil\alpha\log_2 v\rceil$. Draw $m$ independent uniform probes in $D$. For an independent uniform row $a$, let $A_j$ be the class of rows agreeing with its first $j$ signs. Then
$$
               \Pr[|A_m|/n>v^{-1+\epsilon}]=o(1)                  \tag{5}
$$
uniformly over strips. The information increment $I_j=\log_2(|A_{j-1}|/|A_j|)$ has conditional mean $H_{A_{j-1}}$ given the previous probes and signs. Its conditional second moment is bounded by an absolute constant because $\sum_{p\in\{\theta,1-\theta\}}p\log_2^2(1/p)$, counting both terms, is bounded. The sum of the centered increments has second moment $O(m)$ by orthogonality. By (3) the sum of the positive deficits from $d/2$ while the preceding class is large is $o(m)$ in expectation. Indeed fix the previous probes to obtain a partition, then average the observed class with its size weights. If the event in (5) holds, every preceding class was large. Off probability $o(1)$ this would require
$$
             (1-\epsilon)\log_2 v \ge \sum_j I_j
                       \ge m(\kappa/2-o(1)),
$$
impossible. In particular the predictor has not learned which rows survived any thinning.

### 1.3. Coding the output

Suppose the light records of (2) have positive mass. Choose $\alpha>2/\kappa$ and $\epsilon>0$ with $\alpha(\log_2 B+e)+k\epsilon<C$, taking $B=1/\kappa$ by default. After choosing a record draw common probes in $D_\omega$. By (5) almost every record and probe sample has all $k$ class fractions at most $v^{-1+\epsilon}$, since this can be tested before thinning at every fixed $\omega$. By (1) and Markov the number of erroneous probe positions in each coordinate is $o(m)$ off negligible mass, with a deterministic slowly vanishing relative tolerance. No convergence rate in (1) is required.

The event that the $k$ strings meet these size bounds and admit the predicted values up to the tolerance for **some** signs and permitted common bit string depends only on $\mathbf a,y$ and the probes. For an upper bound replace the probe law by independent uniform probes in $D'_y$ at cost $B^m$, and then integrate out $\omega$. Replace the joint density of the light records by $v^{k-C}$. At fixed $y$ and probes there are at most
$$
                 2^{k+em+o(m)}
$$
possible tuples of strings by the binary Hamming ball bound, using fixed $k$. Each tuple meeting the size bound costs at most $v^{-k+k\epsilon}$ under independent uniform rows. Hence the mass under consideration is at most
$$
        B^m v^{k-C}2^{k+em+o(m)} v^{-k+k\epsilon}
            =v^{-C+\alpha(\log_2 B+e)+k\epsilon+o(1)}=o(1).
$$
This proves (2). The possible output dependence of the proposal law on $D'_y$ does not change the class definition for a fixed probe sample.

## 2. Two inputs suffice for a positive fraction

Let the retained single-row law be given by $\omega$, an independent uniform $a$, a survival rule and endpoint $y$ with sign predictor $Y(y,z)$. Assume the single-coordinate version of (1). Here $u=u_\omega$ is fixed conditional on $\omega$ and is shared, and $\xi$ may vary per record. Draw $k\ge2$ copies independently given $\omega$ and require all to survive. Write $L_k$ for their joint input and endpoint density against uniform rows and a probability law on their joint output (which may encode shared data). Suppose $\int L_k\ge\delta>0$. There is $c_\kappa>0$ independent of $k,\delta$ with
$$
        \boxed{\quad\int L_k\,1_{\{L_k\ge v^{c_\kappa\lfloor k/2\rfloor}\}}
                         \ge\eta_{\kappa,k,\delta}>0 .\quad}        \tag{6}
$$
The output reference law need not factor over the copies. Each individual predicted sign must be available from the joint output and current probe, and computed from the corresponding individual output. The conditional product before testing the density is important.

**Proof.** Put $m=\lfloor\ln v\rfloor$, using the natural logarithm here. Use independent uniform probes on **all** $Z$, held common within each disjoint pair of coordinates. At each step $j$ form
$$
        X_j(a)=g(a,z_j),\qquad d_j(a)=X_j(a)-\mathbb E_a[X_j\mid X_{<j}]
$$
at fixed probes with the uniform prior. Put $B_j=d_j(a)\xi Y(y,z_j)$. For two copies the product $B_j B'_j$ has conditional mean a square at fixed word and probes, under the conditional single-row law given survival. It is nonnegative in mean even off the mask.

Let $p_\omega$ be the single-row survival probability. On words with $p_\omega\ge\delta/4$, $|D_\omega|\ge\kappa n$ and sufficiently small single-row error, for every probe prefix,
$$
  \mathbb E_{z_j}1_{D_\omega}(z_j) u_\omega(z_j)
          \mathbb E[B_j\mid \omega,\mathbf z,\text{survival}]
                                  \ge\lambda/2,\qquad \lambda=\kappa^2/200 .
$$
Indeed $d_jX_j\ge0$ and it is at least one on a prediction mistake. There are at most $2^m$ predicted strings on this strip. Apply [innovation walks §2](innovation-walks.md) at the fixed prefix. The exceptional $o(n)$ rows have negligible conditional mass since $p_\omega\ge\delta/4$, and each comparison error costs at most four. By Cauchy the expectation of the square over the current probe is at least $s=\lambda^2/4$. The words meeting these conditions carry joint mass at least $\delta/2$ by trimming and (1).

For each pair use the product of $1+t B_j B'_j$ over $j$, with $t=s/64$. Multiply over $r=\lfloor k/2\rfloor$ pairs to get $P$. The preceding estimate and $\ln(1+x)\ge x-x^2$ yield conditional mean $\mathbb E \ln P\ge mr s^2/128$ on those words, since $|B_j B'_j|\le4$. Everywhere $\ln P\le mr\ln 2$. Discarding all records of density above $v^{rs^2/1024}$ at cost less than $\delta s^2/1024$ in mass would leave a sublaw of the good words with mass at least $\delta/4$ and integrated log product at least $\delta mr s^2/512$. Its normalized mean log product is at least $mr s^2/256$ for large orders. To see the last bound, if the original good mass is $p\ge\delta/2$, the loss is at most $2p mr s^2\ln 2/1024$, and the normalizing mass is at most $p$.

By Jensen this forces integral of $P$ at least $(\delta/4)\exp(mr s^2/256)$. But at fixed outputs and probes, after fixing the $k$ scalar signs, this product integrates to one under independent uniform rows. Integrate first in one row of each pair, removing the last factor by conditional centering and iterating. Dropping restrictions, summing over at most $2^k$ scalar assignments and bounding the light density thus gives an upper bound $2^k v^{rs^2/1024}$, a contradiction. This proves (6).

## 3. Application to one-test paths

At each step use two possibly different lists as in [one-test powers §5](one-test-powers.md) satisfying just its (1), with $b,s,s'$ independent uniforms and a single initial row. Follow the partial injection $a\to c\to a'$ forward then backward through the two lists. Use $h$ such steps with fresh letters and let $\omega$ be the entire word. Apply exactly the same word to $k$ independent starting rows, requiring success on every row. The endpoint space for $2h$ half-steps is $X^k$ with uniform reference. The common strip is
$$
          D_\omega=\bigcap_{j=1}^h
                  (B_{b_j}\cap B_{s_{2j-1}}\cap B_{s_{2j}}).
$$
It has relative size $2^{-3h}+o(1)$ in probability. For example compute its mean with the column degrees of $H$, and its second moment with the common-neighbour densities of two columns, all by cut and fixed powers. On this strip $g(a,z)=g(a',z)$ in the single path law up to $o(1)$ errors, by canceling the intermediate signs at every step. Each exception costs at most its original full mass by partial injectivity of the prefix. This is the transposed version of [sparse walks §2](sparse-walks.md).

For odd length $2h+1$ append one forward step with fresh $b,s$ and include the last $b$ with the $k$ final symbols in $y$, with uniform reference on $Y\times Z^k$. Use $Y_i(y,z)=g(T_b z,c_i)$ with arbitrary sign padding off $B_b$. Add $B_b\cap B_s$ to the intersection. Now the limiting strip density is $2^{-3h-2}$ and $D'_y=B_b$ has density $1/2+o(1)$ in probability. All signs $\xi_i,u$ can be taken to be one. Thus (2) holds for the joint density of these paths whenever $k>C$ and
$$
 \begin{array}{ll}
 C> 2^{3h+1}(3h) & \text{at length }2h,\quad h\ge1,\\
 C> 2^{3h+3}(3h+1) & \text{at length }2h+1,\quad h\ge0.
 \end{array}                                                       \tag{7}
$$
In each case choose $\kappa$ slightly below the limit and the relative mask cost slightly above its limit. In the special branch of [one-test powers §5](one-test-powers.md) where $W_\tau\simeq h(s,\cdot)$ on $B_b$, remove all the $B_s$ conditions by (12) there. Allow a common $u(z)=\prod_i h(s_i,z)$ at cost $e=1$. The two right sides in (7) then become $2^{h+1}(h+1)$ and $2^{h+2}(h+1)$ respectively.

At every $k\ge2$ (6) applies with the original masks, whenever the total path mass is bounded below. In particular take the same list of mass at least $\delta_0>0$ at every half-step. For clarity write
$$
 S_k(\mathbf a,(b,\mathbf c))
      = n^{k-1}\#\{s:(a_i,b,c_i,s)\text{ is listed for every }i\}.
$$
This is a substochastic probability kernel, since a fixed $(b,s)$ acts as a partial injection in each coordinate. Its mean is at least $\delta_0^k$ by Jensen. The above path densities are exactly the alternating powers $S_{k,[l]}$ in the convention of [one-test powers §4](one-test-powers.md). Their mass is at least $\delta_0^{2k\lceil l/2\rceil}$ by spectral Jensen at the next even length. Therefore for each fixed $p>0$, any fixed integer $h\ge1$ with $4h\ge p$ and any $k\ge2$,
$$
          \sum_j \sigma_j(S_k)^p \gg_{k,h,\delta_0}
                        v^{c_\kappa\lfloor k/2\rfloor},
                        \qquad 0<\kappa<2^{-3h}.                  \tag{8}
$$
Indeed square the density of $S_{k,[2h]}$ and integrate. For $k>C$ as in (7), the exponent on the right can be replaced by $k-C$. This is a joint assertion for synchronized copies of a **single** active test. For independent letters between copies the common-mask hypothesis must be checked anew.

## 4. Why a marginal argument alone cannot work

Take a uniform translation $w$ in a binary vector space of size $n=2^d$ and let $a'=a+w$. The one-input endpoint density is identically one while the joint density for $k$ common inputs is $n^{k-1}$ on its support. Even the formal agreement on a common half-strip can be arranged with $g(a,z)=(-1)^{a\cdot z}$ and $D_w=\{z:w\cdot z=0\}$. This example concerns the marginal inference and the abstract mask relation alone. No partial Latin realization satisfying the angle hypotheses is asserted. For an actual host [sparse walks §1](sparse-walks.md) already excludes a bounded one-coordinate density on positive path mass. The missing step at general subcubic count is its upgrade to a power in $v$ for the averaged one-coordinate returns with just one active test.


## 5. Checks

[DATA] [Small tests](check_shared_probes.py), seed 1157378, include 280 double-positive entropy charges, 2,305 posterior expectations, 1,680 telescoping information tests, 280 joint string bounds, 1,120 conditional squares, 1,680 exact product normalizations, 5,271 synchronized endpoint counts and 5,036 translation records. The logarithm checks use floating point, and the counting and normalization checks use integers. They do not prove the asymptotic bounds.

