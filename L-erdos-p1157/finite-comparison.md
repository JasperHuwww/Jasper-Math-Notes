# A finite one-sided comparison at the same box scale

[PROOF, provisional hand proof] The following proof bypasses the partition dichotomy in [trilinear compactness §6](trilinear-compactness.md) for the comparison criterion. It gives a quantitative result with no density parameter and transfers the independent contribution by one Gaussian experiment.

## 1. Statement

Use $A,L,L_0,b$ of [trilinear compactness §1](trilinear-compactness.md) on any partial Latin table of order $n$. Thus $L(f)$ and $L_0(f)$ are the averages of $b(f\cdot f_{s,t})$ on the common and independent matching laws respectively. A balanced sign has total sum of absolute value at most one on the full grid. With empty maximum interpreted as zero put
$$
 \begin{split}
 \Theta(t)&=\max_{\substack{g\ \mathrm{balanced\ sign}\\ b(g)\le t}}
                        (L(g)-L_0(g))_+,\\
 \Psi(t)&=\max_{\substack{g\ \mathrm{balanced\ sign}\\ b(g)+L_0(g)\le t}}L(g).
 \end{split}
$$
There is an absolute constant $C$ such that for any real $|f|\le1$, writing $u=b(f)+1/n$, there is a balanced sign $g$ with
$$
 \boxed{\quad b(g)+L_0(g)\le C u,\qquad
                   A(g)\ge e^{-1} L_0(f)-C\sqrt u .\quad}        \tag{1}
$$
Consequently
$$
             L(f)\le C\big(u+\Theta(Cu)\big)^{1/4}.               \tag{2}
$$
The scale $u$ inside the maximum in (2) loses only an absolute factor. Another version is
$$
             L(f)\le \Psi\left(C\big(u+\Psi(Cu)\big)^{1/4}\right)+C/n.           \tag{3}
$$
In (2)–(3) up to a further absolute multiplicative constant on the right, one may replace the left side by $\|W h_f\|_2^2$ for the original simultaneous walk on ordered rectangles and the four-corner product, allowing complex $f$ with the usual conjugations in $h_f$ and $b(f)$. Thus the estimates control the normalized eighth-power statistic of (H). Only the quantitative inequalities are claimed, with no assertion of sharpness of the fourth root.

## 2. A covariance with controlled pair terms

Take the slice experiment at $l=2$. Sample $\omega=(a,X_1,X_2)$ independently uniformly in $Z\times X^2$ and set
$$
 B_\omega(v)=\prod_{i=1}^2 f(v,M_a X_i),\qquad
 C_\omega(y)=\prod_{i=1}^2 f(X_i,y)
$$
with both functions zero if either image is undefined. Write
$\lambda_s(\omega)=n^{-1}\sum_{x\in{\rm dom} M_s} B_\omega(x)C_\omega(M_s x)$.
Integrating the two column variables gives exactly
$$
                         \mathbb E_{\omega,s}\lambda_s^2=L_0(f).
                                                                    \tag{4}
$$
Take the unit-ball vector $d(x,y)$ in $L^2(\omega)$ defined by $B_\omega(x)C_\omega(y)$ and its Gram kernel $K(p,q)$.

For independent $\omega,\omega'$,
$$
       \mathbb E\langle C_\omega,C_{\omega'}\rangle^2\le b(f),
       \qquad
       \mathbb E\langle B_\omega,B_{\omega'}\rangle^2\le b(f).
                                                                    \tag{5}
$$
For the first inequality discard the domain restrictions outside the square, then expand. The result is $\mathbb E_{y,y'}(\mathbb E_x f(x,y)f(x,y'))^4\le b(f)$. For the second, given $a$ the joint subprobability of the two images is dominated by uniform product. Apply the transposed calculation to the squared inner product.

In particular for **fixed** $x,x'$,
$$
           \mathbb E_{y,y'} K((x,y),(x',y'))^2\le b(f),             \tag{6}
$$
and similarly with axes interchanged. Indeed expand in $\omega,\omega'$ and use (5) with the four bounded $B$ factors removed. This includes $x=x'$ and the analogous same-column case.

## 3. Mean and variance on common moves

Take $F$ to be the Gaussian sine of [trilinear compactness §4](trilinear-compactness.md) with the new vector $d$ (use orthonormal coordinates in its span). The product identity there gives $\mathbb E_G F(p)F(q)=e^{-1}\sinh K(p,q)$. For any positive integer $j$, the mean of the $j$th power of $K$ on common moves equals the mean square of
$$
 n^{-1}\sum_{x\in{\rm dom} M_s}
         \prod_{i=1}^j B_{\omega_i}(x) C_{\omega_i}(M_s x)
$$
over independent $\omega_i$ and $s$. For $j=1$ it equals (4). Thus
$$
 \mathbb E_G A(F)\ge e^{-1}L_0(f),\qquad
      \mathbb E_G\big(b(F)+L_0(F)\big)\le C_0 b(f).              \tag{7}
$$
For the second inequality use (6) in place of $1/m$ in [trilinear compactness §5](trilinear-compactness.md). In particular when testing the original and the independently moved rectangle, condition on the original indices, dominate a moved position by uniform product, then average the original position as well.

For four fixed cells, possibly coincident, the same exponential formula yields
$$
 \left|\operatorname{Cov}_G(F(p_1)F(p_2),F(p_3)F(p_4))\right|
       \le C_1\sum_{a=1,2\,;\ b=3,4}|K(p_a,p_b)|^2.              \tag{8}
$$
Indeed expand only the exponential of the four cross terms, keeping the two internal terms intact. The constant term is the product of the two expectations. The linear term vanishes under simultaneous negation of the two signs at the first pair. The remaining terms obey (8) by Taylor and the uniform bound one on Gram entries. In $A(F)^2$ sample two independent common moves, putting their input and output positions in the two pairs. The measures of any one position from each pair are independent and each dominated by uniform. Apply (6) to obtain
$$
                         \operatorname{Var}_G A(F)\le C_2 b(f).    \tag{9}
$$
This concentration prevents a loss of a reciprocal power of the target correlation in the box error.

## 4. Rounding and comparison

By (7)–(9), Markov and Chebyshev select a realization with
$b(F)+L_0(F)\le C b(f)$ and $A(F)\ge L_0(f)/e-C\sqrt{b(f)}$.
Round independently to signs as in [trilinear compactness §5](trilinear-compactness.md) for a simultaneous $O(1/n)$ change. The absolute mean of the signs is at most $O(u^{1/4})$ by the box root bound, which by itself would cost too much for balance in (1). We give a sharper estimate before invoking balance.

In fact the mean of the **real** $F$ has second moment at most $C_3 b(f)$ in this experiment. By (5) of [trilinear compactness](trilinear-compactness.md), the linear contribution to this moment, apart from $e^{-1}$, is
$$
              \mathbb E_\omega
                   (\mathbb E_x B_\omega(x))^2(\mathbb E_y C_\omega(y))^2
              \le \mathbb E_{X_1,X_2}
                (\mathbb E_y f(X_1,y)f(X_2,y))^2=b(f).
$$
The higher powers cost $O(b(f))$ by (6). Include $|\mathbb E F|\le C\sqrt{b(f)}$ in the selection and $O(1/n)$ accuracy in mean in the rounding. Flip a fraction $O(\sqrt u)$ to balance. For $A$ this costs $O(\sqrt u)$. For $b,L_0$ use the following norm bounds. The changed matrix $R$ has $\|R\|_2=O(u^{1/4})$ and
$$
 b(R)^{1/4}\le\|R\|_2,\qquad
 \|(g g_{s,t})-(g' g'_{s,t})\|_{\square}\le2\|R\|_2
$$
for $R=g-g'$ between two signs, since the partial movements are contractions and the box norm is bounded by the normalized Hilbert–Schmidt norm. Apply the box triangle inequality and then Minkowski in $L^4(s,t)$. This proves (1).

It follows that
$$
 L_0(f)^4\le C(u+\Psi(Cu))\le C'(u+\Theta(C'u)),                 \tag{10}
$$
using $A(g)^4\le L(g)$ and $L_0(g)\le Cu$. Separately, by [one-step signs (3)](one-step-signs.md) one may round $f$ to a balanced sign preserving $b,L,L_0$ to $O(1/n)$, using row and column signs in that separate rounding. Thus $L(f)\le L_0(f)+\Theta(Cu)+O(1/n)$, giving (2). For (3) apply the separate rounding and use (10) to bound the sum of its box error and independent term by the new argument of $\Psi$. This nested scale allows $L_0(f)$ to decay slowly compared to the box error.

Finally [one-step signs (8)](one-step-signs.md) bounds $\|W h_f\|_2^2$ by $128\sup L(z)+O(1/n)$ on real unit-bounded $z$ with $b(z)\le b(f)$, for real $f$. Both right sides are nondecreasing. For a complex $f$ the same conclusion with a larger absolute factor follows by splitting into real and imaginary parts as in that proof. This gives the asserted extension.

One can also avoid the mean calculation in §4 if only (2)–(3) are desired. After the first rounding, use $L\ge A^4$ before multiplying by independent row and column signs to balance, preserving $b,L,L_0$ up to $O(1/n)$. That variant gives (10) directly.

[DATA] [Local finite checks](code/check_codex_independent_labels.py) include 720 Gram bounds and 480 numerical covariance cancellations. These test special identities and bounds only.
