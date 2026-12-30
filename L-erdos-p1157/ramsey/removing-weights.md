# A sufficient condition for removing a positive modulus

[PROOF, conditional] The peer's [rotation weights](../rotation-weights.md) gives $V,fV$ approximable in normalized $L^2$ by real matrices of rank $n^{o(1)}$, with $0\le V\le1$, $f\in\{-1,1\}$ and
$$
      \lim_{\epsilon\downarrow0}\limsup_n
                        \Pr(V\le\epsilon)=0.                     \tag{1}
$$
The probability is for a uniform entry. This yields low rank for **sign prediction** outside $o(n^2)$ entries by thresholding an approximant of $fV$. We give a sufficient condition for approximation of $f$ in normalized $L^2$ itself. Neither the additional condition nor the unweighted conclusion is known here in general.

## 1. Controlled rank and range

Suppose $U,W$ are real matrices of ranks at most $k_n=n^{o(1)}$ and $r_n$, respectively, with
$$
       \|U-fV\|_2+\|W-V\|_2=o(1),\qquad
       |W_{ij}|\le B_n,\qquad
       B_n\log(2+r_n)=o(\log n),\quad B_n\ge1.                   \tag{2}
$$
There is **no** entry bound on $U$. Then $f$ is approximable by rank $n^{o(1)}$ matrices in normalized $L^2$.

Indeed for fixed $0<\delta<1$ put $j_\delta(x)=x/\max(x^2,\delta^2)$. It is bounded by $1/\delta$ on the whole line and is $\delta^{-2}$-Lipschitz. On $[-B,B]$ it has a polynomial approximant of degree $O_\delta(B)$ with uniform error at most $\delta$. To see this convolve the even periodic function $j_\delta(B\cos\theta)$ with the normalized kernel
$$
                     \left(\frac{\sin(m t/2)}{\sin(t/2)}\right)^4.
$$
This is a nonnegative trigonometric polynomial of degree $2m-2$ by the geometric series. On $[-\pi,\pi]$ its integral is at least $c m^3$ by restricting to $|t|\le1/m$, and its first absolute moment is at most $C m^2$ by the bound $\min(m,\pi/|t|)^4$. Thus the error after normalization is at most $C'B/(\delta^2 m)$. Take $m=\lceil C'B/\delta^3\rceil+1$. The convolution is an even trigonometric polynomial, hence a polynomial in $\cos\theta$ of the asserted degree by the cosine recurrence. Rescale to obtain $P$ on the stated interval.

All products below are entrywise. Then
$$
 \|U P(W)-f\|_2\le
    (\delta^{-1}+\delta)\|U-fV\|_2+\delta
        +\delta^{-2}\|W-V\|_2+\Pr(V<\delta)^{1/2}.
$$
Indeed $0\le Vj_\delta(V)\le1$ with equality to one for $V\ge\delta$. Expanding $W$ as a sum of rank-one matrices shows $P(W)$ has rank at most $(1+r_n)^{\deg P}$, by padding with the constant matrix and multiplying out. Hence $U P(W)$ has rank at most $k_n(1+r_n)^{O_\delta(B_n)}=n^{o(1)}$ at each fixed $\delta$. Now let $\delta$ decrease sufficiently slowly, using (1)–(2).

## 2. A condition on the modulus alone

It suffices that $V$ admit approximation in normalized $L^2$ by rank $r_n$ with
$$
             \sqrt{r_n}\log(2+r_n)=o(\log n).                    \tag{3}
$$
In particular this holds for $r_n=o((\log n/\log\log n)^2)$. Indeed assume $r_n\ge1$ and choose $\epsilon_n\downarrow0$ slowly so that (3) still holds after division by $\epsilon_n$. Use for $W$ the first $r_n$ singular directions of $V$ in which the singular value of $V/n$ is at least $\epsilon_n/\sqrt{r_n}$, restoring the original scaling. The optimal rank tail is $o(1)$ in normalized norm by hypothesis and the extra discarded norm is at most $\epsilon_n$. In an expansion $V=\sum_i\sigma_i u_i v_i^\top$ with singular vectors orthonormal in uniform measure,
$$
  |W(x,y)|\le \frac{\sqrt{r_n}}{\epsilon_n}
       \left(\sum_i\sigma_i^2 u_i(x)^2\right)^{1/2}
       \left(\sum_i\sigma_i^2 v_i(y)^2\right)^{1/2}
                     \le\frac{\sqrt{r_n}}{\epsilon_n}.
$$
The two sums are squared row and column norms of $V$. This gives (2). In the rotation result one may use any invariant modulus supplied there. For example, if it is asymptotically constant in $L^2$, condition (3) holds with rank one.

## 3. Why an unrestricted spectral argument still needs a step

Suppose $A$ is a singular truncation of $f$ with residual $R=f-A$, and $U,W$ are approximants as in §1 without the range condition. If
$$
                 \langle R,UW\rangle=o(1),\qquad
                 \langle R,AW^2\rangle=o(1),                     \tag{4}
$$
then $A\to f$ in $L^2$. Indeed $\|AW\|_2^2=\langle f,AW^2\rangle+o(1)\le\|AW\|_2\|W\|_2+o(1)$, whereas $\langle AW,U\rangle=\langle f,WU\rangle+o(1)=\|V\|_2^2+o(1)$. Thus $\|AW-U\|_2=o(1)$. By (1) this gives $A-f\to0$ in probability. Since $\|A\|_2\le1$, uniform integrability in $L^1$ implies $\langle f,A\rangle\to1$ and hence $L^2$ convergence. The first test in (4) can be forced by truncating the singular expansions of $V,fV$ to subpolynomial rank with subpolynomial maximum entries as in §2 and choosing a larger subpolynomial rank for $A$. In detail $\|R/n\|_{\rm op}\le1/\sqrt{\operatorname{rank}A}$ when the truncation is nonempty, and the normalized nuclear norm of $UW$ is subpolynomial by the rank and range bounds. If the rank of $f$ is smaller than the proposed cutoff use $A=f$.

[OPEN] The same reasoning does not force the second test, because $A$ itself occurs on the right. Removing a middle block with vanishing energy gives no control on its pairing against $AW^2$ when the latter has unbounded norm. Similarly, multiplication of two $L^2$ approximations directly gives $L^1$ error control, which alone is insufficient here. This leaves an explicit gap between §1 and the general invariant modulus.

