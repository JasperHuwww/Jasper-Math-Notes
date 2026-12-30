# A direct test with the two input products at complementary ranks

[PROOF, provisional hand proof] The parallel thread found the decisive [octahedron bound](ramsey/octahedron-diamonds.md) and proposed transporting uniform integrability through [missing paths](missing-paths.md) to handle a subcubic count. Here is a quantitative version with **bounded tests only**. Adding the two products on one matching removes the need to compare two independent representations or prove stability of the agreement sets. All statements below use the original **subcubic** count $N=o(n^3)$, even the two-sign conclusion. There is no assumption on a rate in the cut estimates.

**Later localization.** [Any positive-area rectangle](local-centres.md) removes the extra coverage assumption of §6 in the qualitative criterion. The [parallel refinement §§1–2](ramsey/pivot-transfer.md) improves the full-grid energy threshold in (3) to $1/529$, and to $1/3$ for the occupied sign.

## 1. Statement

Use [centre split §1](centre-split.md) with $|E|=(1/2+o(1))n^2$. The signs are $f,g,h$ on $XY,XZ,YZ$. We take $Y$ as output. Let
$$
 B_g(k)=\sum_{j\le k}\sigma_j(g/n)^2
$$
in decreasing order. For triangles with three missing outer pairs use
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\quad \omega=(a,b,c),\quad
 W_\omega(p)=g(p,c)g(a,P_b p),\quad p\in A_b.
$$
Write $m=m(\omega)$ for the full multiplicity, $M=n^{-3}\sum_\omega m^2$,
$Q_\tau=(2/n)\sum_{p\in A_b}W_\omega(p)$, $Q_*=n^{-3}\sum_\tau Q_\tau$,
$d_{bs}=(2/n)\sum_{p\in A_b} f(p,s)h(s,P_b p)$, and $K_{\min}=\min(K_+,K_-)$.
For every $1\le l\le n$, uniformly even when $l$ moves,
$$
 \boxed{\quad
   \frac1{4n^3}\sum_{\tau:m\ge l}(1-d_{bs})
     \le 4\sqrt{B_g(\lfloor n/l\rfloor)}+
                       \frac{17}2 Q_*+136K_-+o(1).
       \quad}                                                     \tag{1}
$$
The sum on the left can be restricted arbitrarily. In the other direction, for every $1\le k\le n$, every $v>0$,
$$
                   |Q_*|\le\sqrt{B_g(k)}+\sqrt{v/k}+2M/v+o(1).   \tag{2}
$$
We will obtain
$$
 \boxed{\quad K_{\min}\to0\quad\Longrightarrow\quad
       \inf_{l\ge1\ {\rm fixed}}\liminf_n
                 B_g(\lfloor n/l\rfloor)\ \ge\ 1/3600^2 .
         \quad}                                                  \tag{3}
$$
In particular uniform integrability of the squared $\sqrt n$-rescaled singular values of $g/n$ implies positive lower limits at **both** centre signs. Even a sufficiently small fixed upper tail at one sufficiently large fixed cutoff suffices. Section 6 localizes this to a single positive-density row or column restriction.

The same assertions apply after permuting the three parts, using the corresponding two inputs for $g$. They are tests on three-step reversal counts and do not prove a strict half gap.

## 2. Bounded rank tests on a path rectangle

Use the zero-padded input products
$$
 U_a(p,s)=F(a,s) f(p,s)g(p,P_s a),\qquad
 U'_c(z,s)=H(s,c) h(s,z)g(T_s c,z).
$$
All expectations use the full grids. For the records $(\tau,p)$ put $z=P_b p$. Let $E_Z$ be the mass with weight $n^{-4}$ of $G(p,t)=1,\ W_\omega(p)\ne h(s,z)$, and $E_X$ the mass of $G(r,z)=1,\ W_\omega(p)\ne f(p,s)$. By [missing paths (2)](missing-paths.md)
$$
             E_X+E_Z=Q_*/4+4K_-+o(1).                            \tag{4}
$$
For real $n$ by $n$ matrices write $\langle A,B\rangle=n^{-2}\sum A_{ij}B_{ij}$ and $\|A\|_2^2=\langle A,A\rangle$. Suppose matrices $V_c$ have entries of magnitude at most one and rank at most $k$. Then
$$
   \left|\mathbb E_c\langle V_c,U'_c\rangle\right|
   \le 16\sqrt{B_g(k)}\,\mathbb E_c\|V_c\|_2+64 E_Z+o(1).         \tag{5}
$$
The same estimate holds for $V_a,U_a$ with $E_X$. An auxiliary parameter with any distribution independent of the test rectangle below may be averaged on both sides.

Indeed at fixed $t,b$ use the rectangle of [missing paths §3](missing-paths.md),
$$
 H(b,t)=1,\quad r=T_b t,\quad
 z\in B_b,\ G(r,z)=0,\qquad H(s,t)F(r,s)=1.
$$
Here $U'_t(z,s)=g(T_b z,P_s r)$ up to $E_Z+o(1)$ errors on the four-index grid. Thus after multiplying by $V_t(z,s)$ the cost of replacement is at most $2E_Z+o(1)$. The right side paired on the rectangle has magnitude at most $\sqrt{B_g(k)}\|V_t\|_2$ with the $n^{-2}$ normalization. Indeed restriction to the rectangle followed by injective row and column relabellings preserves the rank bound and can only decrease the norm. Project onto its column space and apply Cauchy–Schwarz.

On the original side remove $F(T_b t,s)$ at cost of its factor $1/2$ and $o(1)$. At fixed $t,z$ the test $V_t(z,s)U'_t(z,s)$ depends only on $s$, so this is a cut estimate even for nonseparable matrices. Average the other three indicators involving $b$ using [missing paths (4)](missing-paths.md). The full weight becomes $(1-m'_t(z))/16$ up to vanishing mean absolute error, where $m'_t(z)=2\mathbb E_s U'_t(z,s)$. Removing $m'$ after multiplication by 16 costs at most $32 E_Z+o(1)$ by [missing paths §4](missing-paths.md), since the columns supported at $t$ have density $1/2+o(1)$ in mean and $\mathbb E|m'|\le64E_Z+o(1)$. This proves (5). In particular all errors are uniform in $V,k$ before taking any auxiliary average.

## 3. Testing at the full outer triple

For $\mathcal L\subset\{\tau:m\ge l\}$ take $V^{ab}$ on $p,s$ with column $1_{A_b}W_\omega$ at each selected triangle, zero elsewhere. Given $a,b,s$ the triangle is determined. Each different $c$ appearing at fixed $a,b$ accounts for at least $l$ of the at most $n$ triangles **before** selection. Thus the rank is at most $k=\lfloor n/l\rfloor$. Use also $V^{cb}$ on $z,s$ with column $1_{B_b}(z) W_\omega(T_b z)$ at each selected triangle. Here $c,b,s$ determines the triangle and the number of different $a$ is at most $k$. For both families the mean squared matrix norm is
$$
                n^{-4}\sum_{\tau\in\mathcal L}|A_b|
                      \le 1/16+o(1),
$$
using the full triangle count and degree concentration at $b$.

Write $X=g(p,t), f_0=f(p,s), h_0=h(s,z)$. Off the angle exceptions at $b$ the sum of the two products, on this record, is
$$
                  U_a(p,s)+U'_c(z,s)=X(f_0-h_0).
$$
When both path tests are correct, $W_\omega=f_0$ for $X=-1$ and $W_\omega=h_0$ for $X=1$. Hence
$$
      -W_\omega(p)(U_a(p,s)+U'_c(z,s))/2
                            =1_{\{f_0\ne h_0\}}.                  \tag{6}
$$
Violations cost at most $2(E_X+E_Z)+o(1)$ in absolute integral on the selected records. This is the cancellation that avoids any assumption on the dispersion of the labels at the root.

For each of the two pairings apply (5), averaging over the auxiliary $b$ **after** the bound for a fixed choice of the test matrices. The $b$ used to define these matrices has no tie to the internal averaging variable of the path rectangle in §2. Use the norm estimate above. The half sum costs at most $4\sqrt{B_g(k)}+32(E_X+E_Z)+o(1)$. The integral of the right side of (6) is $(4n^3)^{-1}\sum_{\tau\in\mathcal L}(1-d_{bs})+o(1)$ by degree concentration. Combining the estimates with (4) proves (1).

## 4. The other end of the spectrum

For (2) discard $m>v$ at cost at most $2M/v$. In the second copy of $g$ in $W_\omega$ keep first the first $k$ singular directions. Their contribution in absolute value at each triangle is at most twice the normalized norm of that row of the head. Each $a$ is used at most $n^2$ times, and there are $(1/8+o(1))n^3$ triangles. Hence the total contribution in absolute mean with denominator $n^3$ is at most $(1/\sqrt2+o(1))\sqrt{B_g(k)}$. For the residual, at each $b,c$ the sum of the squares of its contributions to $Q$ over all $a$ is at most $4n/k$, by its normalized operator norm at most $1/\sqrt k$. At multiplicity at most $v$ this gives mean square at most $4v/k$ with denominator $n^3$. Use Cauchy–Schwarz and the triangle count again. Alternatively to avoid any growth in the error, use the upper bound $n^3/4$ on the number of triangles for all large $n$ in both calculations. This proves (2).

In particular for $M=o(n)$ and any fixed $l$ we have
$$
                 |Q_*|\le\sqrt{B_g(\lfloor n/l\rfloor)}+o(1),    \tag{7}
$$
by taking $v=\sqrt{n(1+M)}$. The same implication holds for moving $l$ with $(1+M)l=o(n)$ on choosing $v$ between $1+M$ and $n/l$.

## 5. The forced fraction at small ranks

Suppose $K_{\min}\to0$. By [octahedron diamonds (1), (6)](ramsey/octahedron-diamonds.md) and [prism overlaps (2)](prism-overlap.md), $M=o(n)$. Pass to any subsequence with a fixed vanishing sign.

If $K_+\to0$, [centre split (1)](centre-split.md) gives $Q_*\ge1/24-o(1)$. In this case (7) gives the stronger $1/24^2$ in (3).

If $K_-\to0$, for each fixed $l$ the left hand side of (1) is at least $1/288-o(1)$. To see this keep $d_{bs}\ge-\eta_n$ for $\eta_n\downarrow0$ so slowly that $d_{bs}+d_{sb}$ is smaller in magnitude than $\eta_n$ off $o(n^2)$ pairs. The triangles omitted here by $m<l$ are negligible by [column masks (1)](column-masks.md). The resulting sum is
$$
 \frac1{32}\mathbb E_{bs}(1-d_{bs}^2)1_{\{d_{bs}\ge-\eta_n\}}+o(1)
      \ge \frac{1-e_Y}{64}-o(1)\ge 1/288-o(1).
$$
Indeed the number of triangles at $b,s$ is $n(1+d_{bs})/8+o_{L^1}(n)$, $|d_{bs}|\le1+o_{L^1}(1)$ and $e_Y=\mathbb E d_{bs}^2\le7/9+o(1)$ by [reverse words (7), (12)](reverse-words.md). The indicator keeps at least one of the two orders except on the exceptional pairs. In (1) use (7) and $4+17/2=25/2$. This gives $\sqrt{B_g(\lfloor n/l\rfloor)}\ge1/3600-o(1)$, proving (3).

For instance if the limsup of the mass above $L/\sqrt n$ is strictly less than $1/3600^2$ at some fixed $L$, choose fixed $l$ large enough to absorb the extra $L^2/l$. Thus $\liminf K_{\min}>0$. The stronger $1/24^2$ threshold works for $K_+$ alone.


## 6. Localizing to part of the input sign

Write $\beta=1/3600^2$. If $K_{\min}\to0$ there is a **single** $k_n=o(n)$ for which, uniformly over arbitrary subsets $I\subset X,J\subset Z$,
$$
 \begin{split}
 B_{1_I g}(k_n)&\ge (|I|/n)\beta-o(1),\\
 B_{g1_J}(k_n)&\ge (|J|/n)\beta-o(1),\\
 B_{1_I g1_J}(k_n)&\ge (|I|/n+|J|/n-1)_+\beta-o(1).
 \end{split}                                                     \tag{8}
$$
Always normalize by the full $n$. Thus a sequence of positive-density sets on **just one** of the two axes with uniformly integrable squared singular values at the indicated scale on the restriction suffices for $\liminf K_{\min}>0$. The same is true on a rectangle whose two relative side sizes have sum bounded above one by a positive margin.

Here are the details, using the spread observation in [one product §2](ramsey/one-product.md). Choose $l_n\to\infty$ so slowly that (3) gives $B_g(\lfloor n/l_n\rfloor)\ge\beta-o(1)$. Increase the rank by a factor at most $\sqrt{l_n}$ to $k=k_n$ with $\sqrt{k}\,\sigma_{k+1}(g/n)=o(1)$. This is possible by summing the energies in disjoint dyadic intervals before each new candidate rank. Write $D$ for the first $k$ terms restored to entry scale. Both its row and its column squared norms in uniform measure are at most one by projection on the other axis. On the active squares of the $P_b$ the symmetric part of $D(i,P_b j)$ has normalized squared norm $o(1)$ in mean over $b$. Indeed the corresponding sum with its transpose for $g$ is small in this sense by the angle flip. Pair the sum for $D$ with the full sum minus the two residuals, and bound each residual pairing by $\sqrt{2k}\,\sigma_{k+1}(g/n)$ times the norm of the sum for $D$. This uses the rank bound $2k$ and injective restriction of the residual. In particular $D^2$ (entrywise square) is invariant in mean absolute error under the supported move $(p,z)\mapsto(T_b z,P_b p)$ by Cauchy–Schwarz. Also $gD$ is invariant in mean absolute error, by the same estimate with the angle errors for $g$.

The row and column means of $gD$ are the respective squared norms of $D$. Both are $B_g(k)+o_{L^1}(1)$ by [one product (4)](ramsey/one-product.md), which uses the invariance of $gD$ and cut discrepancy on the remaining two axes. Thus the mass of $D^2$ on the row strip, column strip or rectangle in (8) satisfies the corresponding lower bound, using inclusion-exclusion for the rectangle. Testing the restricted $g$ with the restricted $D$ of rank at most $k$ gives (8). Indeed the pairing equals the mass of $D^2$ there up to $\sqrt{k}\,\sigma_{k+1}(g/n)=o(1)$, by the same rank versus operator estimate. If the test norm tends to zero the mass bound is trivial, and otherwise divide by that norm.

There is also a test on smaller rectangles. On nonnegative functions put
$$
     Af(p,z)=\frac4n\sum_{b:p\in A_b,\ z\in B_b} f(T_b z,P_b p).
$$
For an arbitrary rectangle $R=I\times J$ and fixed integer $d\ge0$, let $V_R=\sum_{j=0}^d A^j1_R$. Suppose for some $\theta>0$ the lower tail satisfies
$$
                    \Pr_{p,z}(V_R(p,z)<\theta)\le\beta/4.
$$
Then the same ranks on a vanishing-sign sequence satisfy
$$
                 B_{1_I g1_J}(k_n)\ge
                     \frac{\theta\beta^2}{4(d+1)}-o(1).          \tag{9}
$$
In particular one may use a sequence of rectangles where the lower tail tends to zero in the iterated limit $\theta\downarrow0$, with a common fixed $d$. No sum-of-side-sizes condition is needed in this version.

For the proof use $A1=1+o_{L^1}(1)$ by cut discrepancy of $F,H$. We need the stronger weighted statement $\int D^2|A1-1|=o(1)$. To justify it, for any fixed $\epsilon>0$ all but $o(n)$ rows have $|A1-1|\le\epsilon$ except on $o(n)$ entries per such row. This by itself need not suffice for unbounded $D^2$. Instead for any bounded test $Z$, first replace $D^2$ by $gD$ when $Z$ is a bounded sum or **average of products of separate row and column weights** of bounded total coefficient. This costs $o(1)$ uniformly, since the rank estimate for a rectangle works unchanged with these weights. The test $(A1-1)^2$ is of this form by expansion, with total coefficient at most 25. Thus $\int D^2(A1-1)^2=o(1)$ by Cauchy–Schwarz with $gD$ and the ordinary bound on $A1$. Another Cauchy–Schwarz proves the required weighted statement. By the move invariance of $D^2$, symmetry of $A$ and this weighted bound, $\|AD^2-D^2\|_1=o(1)$. Also $\|A\|_{1\to1}\le4$. Hence
$$
                \int V_R D^2=(d+1)\int_R D^2+o(1).
$$
Set $B=B_g(k)$. Since $\int gD=B$ and the part on $V_R<\theta$ costs at most $\sqrt{\beta B}/2$, the integral of $D^2$ on $V_R\ge\theta$ is at least $(B-\sqrt{\beta B}/2)^2\ge\beta^2/4-o(1)$. This gives (9) by the same restricted rank test as before. The coverage hypothesis is additional. No such coverage is inferred for an arbitrary small rectangle.


## 7. Checks and provenance

The [parallel proof §5](ramsey/octahedron-diamonds.md) uses a single product paired with the whole $W$ and gives a $10^{-8}$ obstruction. Sections 2–5 above use the two products together and the norms of the bounded tests to improve this constant. Section 6 uses spread on both input axes.

[DATA] [check_codex_scale.py](code/check_codex_scale.py) checked 12,101 systems, 12,482 triangle occurrences, 41,045 angle errors, 23,112 rank budgets, 21,398 mixed-sign checks including 4,523 charged failures, 1,152 transport identities and 288 weighted checks. These are finite bookkeeping checks. The asymptotic cut and spectral arguments are hand proofs.
