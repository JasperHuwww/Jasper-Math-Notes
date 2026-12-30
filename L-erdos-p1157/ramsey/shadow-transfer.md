# One spectral input for all three angle counts

[PROOF, provisional hand proof] This combines the scalar identity of [prism containers (4)](prism-containers.md), a pointwise version at a cell, and a signed version of the test in [strip transfer](../strip-transfer.md). The new estimate uses truncation of the **source** sign. The large singular directions are charged against the size of the correlations being bounded. The proof is finite and uses no removal or limit input.

## 1. Statement

In a partial Latin table $E$ on $X,Y,Z$ of order $n$ write $F,G,H$ for the three occupied shadows on $XY,XZ,YZ$, and $f,g,h$ for their signs, with $f=2F-1$. Use uniform expectations over full parts. Normalize the ordered both-absent and both-present counts of distinct cells at each pivot part $U$ by $n^3$, writing $b_U$ and $p_U$ respectively. Write
$$
 \nu=2|E|/n^2-1,\qquad v_U=\mathbb E_{u\in U}(2d(u)/n-1)^2,
 \quad C(x,y)=\mathbb E_z g(x,z)h(y,z),\quad S=\mathbb E C^2,
 \quad D=\mathbb E fC .
$$
Let $\lambda_i=\sigma_i(f/n)$ in ordinary matrix notation. Set
$$
 \Phi(f)=\min_{0\le t\le1}\left(t+\sum_{\lambda_i>t}\lambda_i^2\right),
 \qquad
 \eta=\frac1n+(-\nu)_++p_X+\Phi(f).
$$
The following hold with absolute constants.
$$
 \begin{split}
 S+|D|+|\nu|+\sum_U v_U+b_X &\lesssim\eta,\\
 b_U &\lesssim p_U+\eta\qquad (U=Y,Z),                         \tag{1}\\
 D_4(h)&\lesssim \eta,\qquad
 D_4(g)\lesssim\eta+p_Y ,
 \qquad D_4(k)=\sum_i\sigma_i(k/n)^4 .
 \end{split}
$$
In the first line either pivot part incident with the known shadow suffices, by symmetry. In particular with $N$ four-cell sets spanning at most seven points, $p_U\le 12N/n^3$ for all parts. In that case the common right side up to constants is
$$
                 \frac1n+(-\nu)_++N/n^3+\Phi(f).
$$
We have $\Phi(f)\le\|f/n\|_{\rm op}$ and $\Phi(f)\le 2D_4(f)^{1/3}$ by taking $t=D_4(f)^{1/3}$. More generally a decomposition $f=f_0+f_1$ with $\|f_0/n\|_{\rm op}\le r$ and $\mathbb E f_1^2\le r$ suffices with $r$ in place of $\Phi(f)$ in (1). In the proof take $r\le1$, using trivial bounds otherwise.

## 2. A cell identity and control of the mixed kernel

For a cell $e=(x,y,z)$ let $D^\pm(e,x)$ count distinct positive and negative partners at $x$, respectively. Put
$$
 \alpha_y=\mathbb E_x f(x,y),\quad
 \alpha_z=\mathbb E_y h(y,z),\qquad
 L(x,z)=\mathbb E_u f(x,u)h(u,z)\quad(u\in Y).
$$
Each $\alpha$ is the corresponding signed degree. The exact equality at $e$ is
$$
    C(x,y)+L(x,z)+\alpha_y+\alpha_z
                 =\frac4n\big(1+D^+(e,x)-D^-(e,x)\big).         \tag{2}
$$
Indeed sum the two opposite indicators minus one over the whole matching at $x$, including $e$. The total is
$\sum_u F(x,u)H(u,z)+\sum_w G(x,w)H(y,w)-d(x)$.
Expanding just $H$ to signs first gives (2). In particular the $1$ is necessary.

For reference the scalar count [prism containers (4)](prism-containers.md) is
$$
           b_X=|E|/n^3+p_X-\tfrac14(\nu+D+v_Y+v_Z).             \tag{3}
$$
Equivalently sum (2) over actual cells and use the matching property. The same formula holds cyclically. Thus
$$
        4b_X+v_Y+v_Z\le 4/n+4p_X+(-\nu)_++|D|.
$$
Also $\nu_+\le 4/n+4p_X+|D|$ and $v_X,v_Y\le\|f/n\|_{\rm op}^2\le4r$. The squared mean of $L$ is at most $4r$, by applying $f/n$ to each column of $h$. Write $\eta_r=1/n+(-\nu)_++p_X+r$. Using injectivity of each shadow pair on the cells, (2) implies
$$
             \mathbb E_{x,y} F(x,y) C(x,y)^2
                  \le 64(1/n+p_X+b_X)+4(4r+v_Y+v_Z)
                  \le 128(\eta_r+|D|).                          \tag{4}
$$
For the first inequality square the right side of (2) using
$(1+D^+-D^-)^2\le n(1+D^++D^-)$, and bound the square of a sum of four terms by four times the sum of their squares. The second follows by (3), grouping $64b_X+4(v_Y+v_Z)\le16(4b_X+v_Y+v_Z)$ with care about the diagonal and $p_X$ terms.


The passage from the occupied pairs in (4) to all pairs is the important step. Both $C$ and its **entrywise** square are averages of products of two bounded functions, one on each side. For the square use independent $z,z'$. Also $|C|\le1$. Therefore for $j=1,2$,
$$
             |\mathbb E f C^j|\le r+\sqrt{rS}.                    \tag{5}
$$
In detail use the product representation on $f_0$ and the ordinary normalized operator norm. On $f_1$ use Cauchy and $\mathbb E C^{2j}\le S$. In particular $|D|\le r+\sqrt{rS}$. Since $1=2F-f$,
$$
             S\le256(\eta_r+|D|)+r+\sqrt{rS}
                \le 513\eta_r+257\sqrt{rS}.
$$
Thus $S\le 68000\eta_r$ by Young's inequality, and $|D|\le262\eta_r$. Substitution in (3) and its permutations proves the angle and variance claims. To realize $\Phi(f)$, take $f_1$ on the singular values above the minimizing threshold and $f_0$ on the rest.

## 3. Fourth moments of the other shadows

We give the transfer to $g$ using the pivot part $Y$. Put
$$
 A(x,u)=\mathbb E_z g(x,z)g(u,z),\qquad R=\mathbb E_{x,u} A(x,u)^2=D_4(g).
$$
At each $y$ sum over pairs of cells $(x,y,z),(u,y,w)$, including equal cells. The signed quantity
$$
  T=n^{-3}\sum_{(x,y,z)\in E}\sum_{u\in X} A(x,u)F(u,y)g(u,z)
$$
satisfies $|T|\le 1/n+b_Y+p_Y$. Indeed in the two orders the signs $g(u,z),g(x,w)$ cancel unless the pair has equal bits. The weight is symmetric and bounded by one. This uses the new bound on both signs of the angle.

Expand $F(u,y)=(1+f(u,y))/2$. The constant part of $T$ equals
$$
   \tfrac12\mathbb E_{x,z,u}G(x,z)A(x,u)g(u,z)
      =\tfrac14\big(R+\mathbb E_{x,u}A(x,u)\alpha_u\big),
      \qquad \alpha_u=\mathbb E_z g(u,z).
$$
The second term in parentheses has magnitude at most $\sqrt{R v_X}$. The $f_0$ part costs at most $r/2$. For fixed $z$ write $x=x_y$ at each available $y$. Then
$A(x_y,u)=\mathbb E_{z'}g(x_y,z')g(u,z')$.
For each $z'$ this gives a product test on $y,u$, zero on unavailable $y$. For the $f_1$ part use Cauchy over actual cells and $u$ with denominator $n^3$. The squared weight $A(x,u)^2$ has mean at most $R$ because there are at most $n$ cells through $x$, and the squared $f_1(u,y)$ mean is at most $r$ for the same reason at $y$. Thus
$$
       R\le4(1/n+b_Y+p_Y)+\sqrt{Rv_X}+2r+2\sqrt{rR}.              \tag{6}
$$
Use $v_X\le4r$ and absorb the square roots. The proof for $h$ exchanges $X,Y$, hence uses only $p_X$ beyond the source assumptions. This proves (1).

## 4. Consequences for extension and centre tests

* Use the full denominator $M=n^{-3}\sum m^2\to\infty$ of [prism containers](prism-containers.md), for **any** retained list of triangles at three original holes. If
$$
          N/n^2+n(-\nu)_++n\Phi(f)=O(M),                        \tag{7}
$$
  then $B=n^3\sum b_U=O(n^2M)$ by (1). Thus both $A_7,A_8=\Omega(n^3M)$ with exact spans and internal triangle coverage. Only one shadow is needed. There is no separate hypothesis on intercalates or on the adjacent signs in (7).
* At half density with $K_+^Y=o(1)$ and $D_4(g)=O(n^{-3/4})$, the input [centre split (12)](../centre-split.md) gives $M\gg n^{3/4}$ for prisms kept in any fixed positive-density edge subfamily. Thus $N=O(n^{11/4})$ and $(-\nu)_+=O(n^{-1/4})$ suffice for **both** sizes with that marked prism. Use $g$ as source in (7). For the full list and $N=O(n^2)$ either bit vanishing gives the same conclusion under the displayed fourth moment and deficit rates by [local descent (1)](../local-descent.md). The later [prism failure (5)](prism-failure.md) removes the deficit rate in both applications and allows $N=O(n^{45/16})$ in the marked occupied case. For seven alone [prism spectral §5](prism-spectral.md) still works under the weaker qualitative rate assumptions there.
* Conversely take the quadratic-count half regime with either centre bit vanishing at output $Y$. Suppose an **adjacent** shadow has $\Phi(f)+(-\nu)_+=O(n^{-\gamma})$ for some $0<\gamma\le1$. By (1), $D_4(g)=O(n^{-\gamma})$. Apply local descent (1) on the full input sign to infer $M\gg n^\gamma$, hence $\Omega(n^{3+2\gamma})$ ordered Latin octahedra by [prism overlap (2)](../prism-overlap.md). For $\gamma=1$ the conclusion contradicts $M=o(n)$ there. For example $D_4(f)=O(n^{-\alpha})$ and $(-\nu)_+=O(n^{-\alpha/3})$ permit $\gamma=\alpha/3$. The estimate from applying a cut test to the whole sign via its operator norm alone would give $\alpha/4$ in this example. All assertions involving the centre tests are conditional on the cited local proofs.

No hypothesis in this note asserts that a simultaneous family at the half threshold exists.

## 5. A better transfer when the density deficit is larger

In fact only the positive count at the target pivot $Y$ is needed for the following one-direction estimate. Use the same decomposition with parameter $r$. Put
$$
          \xi=1/n+p_Y+r,\qquad \delta=(-\nu)_+ .
$$
For $A$ as in §3,
$$
  \boxed{\quad \mathbb E A^4\lesssim\xi,\qquad
             D_4(g)=\mathbb E A^2\lesssim \xi+\sqrt{\xi\delta}.\quad}       \tag{8}
$$
The first power is entrywise on the Gram kernel. There is no density or degree assumption in either inequality. For the other direction exchange $X,Y$. If $r=\Phi(f)$, then $\delta\le\|f/n\|_{\rm op}\le2\sqrt r$. In particular with $d=D_4(f)$, one may take $r\le 2d^{1/3}$ and $\delta\le d^{1/4}$. For $p_Y=O(d^{1/3})$ this gives
$$
                         D_4(g)=O(d^{7/24}).                     \tag{9}
$$
Here $1/n\le d$ by the sum of squared singular values. At $N=O(n^2)$ and a vanishing centre sign at output $Y$, polynomial decay $d=O(n^{-\gamma})$ on the adjacent sign therefore gives $M\gg n^{7\gamma/24}$ on the full list by local descent, without any further rate on the deficit. The $1/3$ transfer in §4 is stronger under its additional deficit hypothesis.

**Proof.** Write $T(W)$ for the sum in §3 with $A$ replaced by a symmetric real kernel $W$ on $X^2$. If $W$ is a polynomial in the entries of $A$ with sum of absolute coefficients at most $K$, the same calculation as in §3 yields
$$
 \left|4T(W)-\mathbb E W A\right|
               \le 2Kr+4\sqrt{r\,\mathbb E W^2}.                 \tag{10}
$$
Indeed, the term with $\alpha_u$ is bounded by $2\sqrt{r\,\mathbb E W^2}$. Any nonnegative integer power of $A$ is an average of products of two bounded functions using that many independent probes. The estimates on the $f_0,f_1$ parts follow exactly as in §3. Also
$$
           T(W)=T_{\rm diag}(W)+P_Y(W)-B_Y(W),
$$
where $P_Y(W),B_Y(W)$ are the sums over the positive and negative ordered angles with weight $W(x,u)$, divided by $n^3$. The diagonal term has magnitude at most $\|W\|_\infty/n$. For $W\ge0$ entrywise, $T(W)\le \|W\|_\infty(1/n+p_Y)$.

First take $W=A^2(1+A)$, nonnegative and at most two. We have $\mathbb E A^3\ge0$, by averaging the square of the mean of the three-probe product. Put $J=\mathbb E A^4$. Then $\mathbb E W A\ge J$ and $\mathbb E W^2\le4J$. Thus $J\le8(1/n+p_Y)+4r+8\sqrt{rJ}$, giving $J=O(\xi)$.

Next take $W=A^2$. Again $\mathbb E W A\ge0$, so $T(W)\ge-O(\xi)$ by (10). Consequently
$$
                          B_Y(A^2)=O(\xi).                       \tag{11}
$$
Finally for $W=A$ the **signed** negative term has absolute value at most $\sqrt{b_Y B_Y(A^2)}$. By (1) with source parts exchanged, $b_Y=O(\xi+\delta)$, using $p_Y$ only. Apply (10) once more and absorb $4\sqrt{r\,\mathbb E A^2}$ to prove (8). This uses the moment of the Gram kernel **on the actual negative angles**, not just the uniform fourth moment.

## 6. Finite tests

[DATA] [Checker](check_shadow_transfer.py) covers the single-cell and full-angle equalities, the expansion with signed test, and integer Cauchy and product-test bounds for trial splittings. On 444 boards it checked 14,088 cell identities, 1,332 scalar identities, 888 product tests and 888 Gram tests. There were 29,418 negative and 210,534 positive ordered angles across the boards. The test suite includes empty and full tables and order one. It does not check the asymptotic applications.

[DATA, extension] The same checker also verifies the signed and expanded identities at the first three entrywise powers of $A$ in 1,332 tests, including the diagonal, the nonnegative third moment and Cauchy on the actual negative-angle restriction in §5.

