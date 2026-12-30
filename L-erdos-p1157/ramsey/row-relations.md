# Two row relations with one common row

[PROOF, local, preliminary] This uses only the one-colour angle rule and cut estimate of [half cap §7](../half-cap.md). There is **no** reversal assumption. Work on a partial Latin square with parts $X,Y,Z$ each of size $n$, density $1/2+o(1)$ and $o(n^3)$ configurations of four edges on at most seven vertices. Write $G$ for its occupancy on $XZ$ and $g=2G-1$. The argument applies to any orientation and to dense rectangles inside a projection.

## 1. Sampling a relation

Fix $U\subset X,W\subset Z$ each of size $\Omega(n)$. For $y\in Y$ let $A_y$ be the set of rows $x\in U$ whose actual edge at $y$ has a symbol $T_y x\in W$. On this domain $T_y$ is injective and at each fixed $x$, the symbols $T_y x$ are distinct as $y$ varies. We have
$$
 \frac1n|\{y:x\in A_y\}|=\frac{|W|}{2n}+o(1)
 \quad\text{in mean over }x\in U.                                  \tag{1}
$$
This is cut discrepancy for $G$ against $W$. Also
$$
            g(x,T_y p)=-g(p,T_y x)\qquad(x,p\in A_y)                \tag{2}
$$
outside $o(n^3)$ choices of $x,p,y$, by the red angle rule.

Let $m\ge 2$ be a **fixed even** number. Consider a probability law $\pi$ on lists $L=(x_1,\ldots,x_m)\in U^m$. At any two distinct positions the joint law has atoms $O(1/n^2)$. Require that in expectation over $L$,
$$
          \min_{\sigma=\pm1}\Pr_{z\in W}
              \left(\prod_{\ell=1}^m g(x_\ell,z)\ne\sigma\right)=o(1). \tag{3}
$$
Then, with $y$ independent uniform,
$$
                 \Pr(L\subset A_y)=o(1).                           \tag{4}
$$
Here a list is contained if every position is in the set. The signs in (3) may vary with the lists.

**Proof.** Glue two copies $L,L'$ at their first position. Use the measure
$$
         n\,\pi(L)\pi(L')1_{\{x_1=x'_1\}}.
$$
It has bounded total mass and each list marginal is bounded by a constant times $\pi$. Each pair of positions other than the prescribed equality has atom bound $O(1/n^2)$, treating the first position as a single variable. For positions not at the root and on different lists, this follows by summing $n\cdot O(n^{-2})^2$ over all roots. Other cases follow from the list marginals. Thus accidental coincidences cost $o(1)$. Choose $y$ independently uniform. The mass with both lists in $A_y$ is
$$
       \mathbb E_y n\sum_{x\in U}\Pr_\pi(x_1=x,L\subset A_y)^2
                  \ \ge\ \Pr_{\pi,y}(L\subset A_y)^2.              \tag{5}
$$
All $m^2-1$ distinct-row comparisons between the lists obey (2) except on negligible mass. For every $p\in L'$ test (3) for $L$ at $z=T_y p$ on the event $p\in A_y$. Even the test at the common root costs negligible mass. Given both lists, each symbol occurs at most once as $y$ varies, and we have not renormalized after imposing activity. Use the same argument with the roles interchanged.

Multiply $g(x,T_y p)g(p,T_y x)$ over all $x\in L,p\in L'$. By (3) the product is $\sigma_L^m\sigma_{L'}^m=1$. By (2) it is $(-1)^{m^2-1}=-1$, since the one diagonal factor is a square. Thus the left side of (5) tends to zero, proving (4).

## 2. Positive kernels on binary labels

Assign arbitrary labels $a_x$ in a finite binary vector space $V$, of unrestricted dimension, to $x\in U$. Let $\mu$ be the label distribution of a uniform row of $U$. Let $\psi:V\to[0,1]$ be any function with nonnegative Fourier coefficients, writing characters as $\chi:V\to\{\pm1\}$. Define
$$
 P_j=\mathbb E_{x_1,\ldots,x_{2j}\in U}
               \psi\left(\sum_{\ell=1}^{2j}a_{x_\ell}\right)
     =\sum_\chi \widehat\psi(\chi)
                 \left(\mathbb E_{x\in U}\chi(a_x)\right)^{2j}.      \tag{6}
$$
Rows in this display are independent. Fix $k\ge2$ and $P_k>0$. Suppose (3) holds on lists of length $2k$ drawn with density $\psi(\sum a_{x_\ell})/P_k$ relative to independent uniform rows. Then
$$
                            P_k=o(P_{k-1}).                         \tag{7}
$$
In particular this condition is hereditary under replacement of $U,W$ by any dense subrectangle satisfying the relation hypothesis.

Indeed if $P_k/P_{k-1}$ stays bounded below on a subsequence, any two list coordinates are diffuse. With their values fixed, (6) on the remaining $2k-2$ rows has only the extra factor $\chi(a_{x_i}+a_{x_j})$ inside the sum. The result is bounded above by $P_{k-1}$ by nonnegativity. By (4) the weighted probability of joint activity must vanish.

On the other hand put $\mu_y(r)=|U|^{-1}|\{x\in A_y:a_x=r\}|$ without renormalization. The polynomial of the label measure on the right of (6) is convex because every even power is convex. Hence
$$
 \mathbb E_y\ \mathbb E_{x_1,\ldots,x_{2k}\in U}
   \psi\left(\sum a_{x_\ell}\right)\prod_\ell 1_{A_y}(x_\ell)
 \ \ge\
 \mathbb E_{x_1,\ldots,x_{2k}\in U}
   \psi\left(\sum a_{x_\ell}\right)\prod_\ell \Pr_y(x_\ell\in A_y).
$$
Divide by $P_k$. By diffuseness of individual coordinates under the weighted law, (1) and telescoping, the right side after division is $(|W|/(2n))^{2k}+o(1)$, a contradiction. In particular no common-neighbour estimate for a dependent $2k$-tuple is being assumed.

## 3. Character shadows and additive energy

Assume on $U\times W$ that for all but $o(n^2)$ pairs
$$
              g(x,z)=\sigma_x\tau_z(-1)^{a_x\cdot b_z}.           \tag{8}
$$
Both kinds of labels may repeat. They may also lie in a space of arbitrarily large dimension. For $\psi=1_{\{0\}}$, with all Fourier coefficients equal and positive, $P_j$ is the probability that $2j$ independent row labels sum to zero. Then (7) holds for every fixed $k\ge2$. Indeed on the only subsequence requiring proof, with ratio bounded below, each row marginal is diffuse by §2. Hence (8) can be used on each listed row against a uniform symbol. The label sum vanishes and the column sign cancels, giving (3) with $\sigma_L=\prod_{x\in L}\sigma_x$. Apply the same proof to the symbol labels by interchanging the sides.

Consequences include the following.

* For distinct row labels, $P_1=1/|U|$ and the number of ordered additive quadruples of these labels is $o(|U|^3)$. More generally $P_2=o(\sum_r\mu(r)^2)$.
* The support of the sum of $k$ independent labels has size at least $1/P_k$ by Cauchy–Schwarz. This is $\omega(1/P_{k-1})$. Thus a set of $M$ distinct labels each of multiplicity $O(|U|/M)$ cannot be contained in a coset of a binary subgroup of size $O(M)$, regardless of the labels on the opposite side. These statements exclude a dense partial Walsh table even with arbitrary changes of row and column signs and $o(n^2)$ errors.
* For any fixed sequence restrictions giving a positive lower bound on $P_k/P_{k-1}$ in (8) on dense rectangles, a diagonal contradiction using the half cap gives a strict density gap and cubic supersaturation near one half. The proof does not give a uniform numerical gap across varying restrictions.

## 4. A test with no prior algebraic labelling

Take $a_x$ to be the binary vector encoding the actual signs on $W$. For an integer $l\ge1$ put
$$
 \psi(a)=\left(\mathbb E_{z\in W}(-1)^{a(z)}\right)^{2l}.
$$
This has nonnegative Fourier coefficients by expanding the power. The statistic $P_{k,l}$ of (6) is now the signed density of $K_{2k,2l}$ in the rectangle, with repetitions. Whenever $P_{k,l+1}/P_{k,l}\to1$ along a choice of $l=l(n)$, one must have
$$
                      P_{k,l}/P_{k-1,l}\to0                       \tag{9}
$$
for each **fixed** $k\ge2$. Indeed the first ratio is exactly the weighted mean square of the column average of the row product, so it implies (3). The proof gives no assertion with unbounded $k$ and fixed error rates. The transpose applies as usual. A second example is the autocorrelation of a nonempty Hamming ball of radius $o(|W|)$ divided by its size, which has nonnegative Fourier coefficients by the square formula and forces the product to be nearly constant on its support.

## 5. A finite distance bound

The following version does not require the asymptotic notation in (1)–(2). Retain the partial matchings and $g$ on the rectangle. Write $N=|U|$, $\beta=|W|/n$, $d_x=\Pr_y(x\in A_y)$, and fix any $0\le d_0\le1$. Define
$$
 \xi=\mathbb E_{x\in U}(d_0-d_x)_+,\qquad
 \epsilon=\Pr_{y,x,p}(x,p\in A_y,\ g(x,T_y p)=g(p,T_y x)).
$$
The rows $x,p$ are independent uniform on $U$ here. Include the diagonal in $\epsilon$. For **any** model $\widetilde g(x,z)=\sigma_x\tau_z(-1)^{a_x\cdot b_z}$ let $\delta$ be its fraction of errors on $U\times W$. Use $\psi=1_{\{0\}}$ and $r=P_k/P_{k-1}$, $m=2k\ge4$. Then
$$
 \boxed{ \big(r d_0^m-m\xi\big)_+^2
              \ \le\ (m^2-1)(\epsilon+2\beta\delta).}             \tag{10}
$$

Take the subprobability $\pi$ of density $1_{\{\sum a=0\}}/P_{k-1}$ on the lists. It has mass $r$ and all two-position marginals bounded by the uniform law, by (6). The Jensen argument of §2 gives active mass at least $r d_0^m-m\xi$ by telescoping the negative deviations. Glue the two lists with weight $N$ instead of $n$ in (5). Each non-designated pair across the lists still has marginal bounded by the uniform pair law, since
$$
             N\sum_{\text{root}\in U}(N^{-2})^2=N^{-2}.
$$
The same bound for pairs including the root follows directly from the marginal bound on either list.

On the joint activity event the model product is always $+1$ by the two label sums, even with repeated rows. The prescribed diagonal contributes $+1$ automatically. At each of the other $m^2-1$ position pairs, failures of skew for the true entries have mass at most $\epsilon$. This includes accidental equalities. A model error for either entry costs at most $\beta\delta$ by the row marginal and injectivity of $y\mapsto T_y p$ with the lists fixed. If none of these errors occur the same model product is $(-1)^{m^2-1}=-1$. A union bound and (5) now prove (10).

For the half-density application, $d_0=\beta/2$ gives $\xi,\epsilon=o(1)$. For example, on the full square with exactly uniform row labels on a coset of a binary subspace, $r=1$ at $k=2$. The distance from **every** such signed character model is at least $1/7680-o(1)$ as a fraction of all entries. Neither the distribution of column labels nor the choice of column signs affects this lower bound.

## 6. A stronger distance bound from six positions

On the full square $X\times Z$, suppose the row labels of the sign model in §5 are exactly uniform on a coset of a binary vector space, allowing repetitions. There is no restriction on the column labels. Then
$$
      \delta\ \ge\ d_*-o(1),\qquad d_*=0.02459621745\ldots ,          \tag{11}
$$
where $d_*$ solves $2(1/2-d_*)^{5/2}/(1+\sqrt{1/2-d_*})=15d_*/2$ in $[0,1/2]$. This is an asymptotic lower bound on the **fraction of all $n^2$ entries** in error, with the original near-half and subcubic hypotheses. The proof uses the sign of the fifteen pairs in one list of length six instead of two four-lists.

Translate the coset to a vector space of size $M$, absorbing the constant translation into the column signs. At a fixed $y$ retain
$$
      B_y=\{x\in A_y:\widetilde g(x,T_y x)=1\},\qquad
      \alpha=|B_y|/n.
$$
Write $b_y$ for the number of ordered pairs $x,p\in B_y$ with $\widetilde g(x,T_y p)=\widetilde g(p,T_y x)$, divided by $n^2$. The diagonal is included. For $r$ in the label space let $\nu(r)$ be the number of rows of $B_y$ with label $r$, divided by $n$. Define $S_j=\nu^{*j}(0)$ using ordinary unnormalized convolution sums. Then
$$
                        S_6\le 15 b_y S_4.                          \tag{12}
$$
Indeed any six rows in $B_y$ with zero label sum have model product $+1$ on their six-by-six subarray. The diagonal is positive by construction. If every pair of positions were skew, the product would be $-1$. Given a bad pair, the remaining four choices have normalized count at most $S_4$ by Cauchy–Schwarz on the two pair sums. Repeated positions are covered by the same argument.

For $\alpha>0$ put $c=2\sqrt\alpha/(1+\sqrt\alpha)$ and $t_\chi=(\sum_r\nu(r)\chi(r)/\alpha)^2$. We have $0\le t_\chi\le1$, trivial term $1$, and $\sum t_\chi\le1/\alpha$ by character orthogonality and $\nu(r)\le 1/M$. Using $t^3-ct^2\ge-c^2t/4$ on the other terms,
$$
  \sum_\chi(t_\chi^3-ct_\chi^2)
      \ge 1-c-\tfrac14 c^2(1/\alpha-1)=0 .
$$
Thus $S_6/S_4\ge\alpha^2 c$ by the even-power identity (6). In particular
$$
              15 b_y\ge L(\alpha),\qquad
              L(a)=2a^{5/2}/(1+\sqrt a)                             \tag{13}
$$
also at $\alpha=0$. The function is increasing and convex, since its derivative $a^{3/2}(5+4\sqrt a)/(1+\sqrt a)^2$ is increasing.

On average $\alpha\ge1/2-\delta-o(1)$, because each deleted diagonal entry is a distinct error of the model on an actual edge. The true skew failures contribute $o(1)$ to the mean of $b_y$. To count the effect of an error in $\widetilde g(x,T_y p)$, fix the erroneous position $x,z$. All possible $y$ have $F(x,y)=H(y,z)=1$ where $H$ is the $YZ$ occupancy. For each such $y$ at most one $p$ has $T_y p=z$. The number of these $y$ divided by $n$ is $1/4+o(1)$ in mean absolute error over $x,z$, by the two shadow cut estimates, counting paths and four-cycles. This is valid on an arbitrary error set with the original normalization. Counting both orders gives
$$
                  \mathbb E_y b_y\le\delta/2+o(1).
$$
Averaging (13) and applying Jensen yields $L((1/2-\delta)_+)\le15\delta/2+o(1)$ and proves (11). The finite inequality (12) applies without any uniformity assumption on labels. Uniformity on the coset was used for the particular estimate on $\sum t_\chi$.
