# The hyperplane containing the fewest errors

[Local proof modulo the cited hand and finite inputs, provisional. Independent review requested.] This strengthens [nonspanning](nonspanning.md), with unchanged notation. The result within [four-palette (7)](four-palette.md) is
$$
       \liminf a\ \ge\ 11/50,\qquad
       \boxed{\quad\frac{1661}{656100}\le
       \frac{s_\infty}{6\cdot3^7}\le\frac{1895}{746496}.\quad}        \tag{1}
$$
This is $425216/426375$ of the field construction. The host transfer still requires the random three-tag lifts of the projective binary systems and $o(N^3)$ monochromatic seven-point nonsails. There is no analogous assumption needed for the finite inequality on $f,B$.

## 1. The error range

As in nonspanning §1, [spanning columns](spanning-columns.md) handles any spanning seed. Otherwise suppose no column has one. The collision bound works up to $p=.37$ and the variance bound from $.37$ to $.67$. Thus suppose $p\ge.67$. By nonspanning (2) we have
$$
       \sum_c\tau_c^2\ge(9\cdot .67-2)/7>.69^2+.31^2
$$
so $\delta<.31$. To use the linear repair also at this larger deficit, note that **each** nonzero bit has failure $\delta_\lambda\le\delta$. The Fourier argument gives an approximating linear bit with mismatch $u\le\delta_\lambda$. Exactly one mismatch on a line makes that bit fail. Thus $\delta_\lambda\ge3u-6u^2$. The quadratic exceeds $.31$ on $[.15,.31]$, giving $u<.15$. The three errors now have sum below $1/2$, so the three approximating bits again form a common linear map. The vector error density $e$ is at most $\delta$ as before, and the same quadratic argument gives $e<.15$. These inequalities refer to subsequential limits.

For $1/25\le e\le.15$, [punctured pencils §3](punctured-pencils.md) gives $a\ge 7e-35e^2>11/50$. We may take $0\le e\le1/25$ in the rest of the proof. Use the same error set $E$ and $\beta=\min_H |E\cap H|/|V|$ throughout.

## 2. A joint seed and plane bound

In a nonspecial five-space let $m$ count the monochromatic planes of one column and $k$ count the seeds. Then
$$
                   k\le16,\qquad 16m\ge96+9k.                    \tag{2}
$$
When $k=0$ this is the five-space bound of [ternary sail energy §§2–4](ternary-sail-energy.md). Otherwise choose a seed. Its extension must use at most two colours, since the special case has been excluded. Use the normalization $(1,Q)$ on nonzero seed points. In the outside coset the first bit is constant and the second is arbitrary on the 16 points. Set only its value at the zero index to zero using a common flip. The remaining 15 bits are free.

The [enumeration](check_seed_extensions.py) verifies (2) on all 32,768 assignments. Here are the counting details. No monochromatic plane lies in the seed. Each other plane corresponds to one affine two-flat $F$ of the outside coset, with direction line $\{b,c,b+c\}$. The single inside line has second sum $Q(b)+Q(c)+Q(b+c)$. For every pair $x,y$ of $F$ check that the outside bits at these two points plus $Q(x+y)$ give this same bit. All six tests are required. The 140 flats give $m$. Each other hyperplane corresponds to one affine three-flat in the coset and is a seed exactly when it contains none of the successful two-flats. Count it together with the original seed to obtain $k$. The minimum $m$ is 14. At $k=16$ the observed $m$ values are 15 and 20, each with multiplicity 16.

Write $P$ for the probability of a clean special five-space, $R$ for a clean nonspecial one and $y=(1-32(e-\beta))_+$. The proof of nonspanning §2 gives
$$
    \mathbb E[k\,1_{\rm clean,\ nonspecial}]\ge16yP,\qquad R\ge yP.
$$
Here each special five-space contributes 16 seeds and a nonspecial one at most 16. By (2) the mean monochromatic plane count on clean five-spaces with the full denominator is at least $6R+9yP$. For $P+R$ fixed its minimum is at $P=0$ or $P=(P+R)/(1+y)$. Thus the total contribution of clean planes, after summing the three columns, is at least
$$
        C_*(e,\beta)=\frac{12}{155}F_5(e)
                           \min\left(6,\frac{15y}{1+y}\right),     \tag{3}
$$
where $F_5(e)=\prod_{i=0}^4(1-2^i e)$.

## 3. Two charges on dirty planes

The first charge $Q_1(W)$ is the right hand side of punctured pencils (4). The second is $Q_2(W)=j-2\binom j2+\sum_i\binom{j_i}2$ there. Both are zero on clean planes, dominated by $A$, and at most $3j$ pointwise. We use both, keeping the charge on every plane in the original average.

**A sharper continuation of the pencil bound.** For $0\le d\le .08$ use the function
$$
 t_*(d)=\begin{cases}
 1/16-3d/4+5d^2/4 & d\le1/16,\\
 21/1024-(37/32)(d-1/16) & d\ge1/16.
 \end{cases}
$$
To verify this continue the three cases of punctured pencils §1. For span at most $1/8$ the agreeing-pair quadratic differs from the first polynomial by $9(1/16-d)/16$ and is convex. Its tangent at $1/16$ is precisely the second line. In the outside-half case the first polynomial is still valid as $1/2-2d\ge1/4$. For index four the final comparison in that proof still holds since $d^2-d_i^2\le .16d_o$ and $d_o\le .08$. The first polynomial dominates the second for $d\ge1/16$. All slopes are at most $-19/32$, so the gain from the overlap $D_x$ in punctured pencils (5) remains valid.

**Retaining the three value frequencies.** Let $e_i$ be the three nonzero masses and $v=\max_i e_i-e/3$. For the hyperplane realizing $\beta$ let $\beta_i$ be the masses of these classes inside it, measured on the full space. The collinear error term in nonspanning (5) now satisfies
$$
                    L\le 3\sum_i e_i\beta_i\le(e+3v)\beta .
$$
For $g(w)=42w^2-56w^3$ we have $g''(w)/2\ge35$ on $[0,.04]$. Also $\sum_i(e_i-e/3)^2\ge3v^2/2$. Apply the first line of punctured pencils (5) with $t_*$ and keep the three masses. The loss beyond the penalty $(203/16)e\beta$ is at most
$$
           (609/16)v\beta-(105/2)v^2\le7\beta^2.
$$
Consequently the two full charges satisfy
$$
 \begin{split}
 \mathbb E Q_1&\ge D(e)-(203/16)e\beta-7\beta^2,\qquad
 D(e)=7e-28e^2-(56/9)e^3+14e\,t_*(2e),\\
 \mathbb E Q_2&\ge7e-35e^2.                                       \tag{4}
 \end{split}
$$

## 4. A second source of residual cost

For either charge $Q$ the nonnegative residual $A-Q$ has average at least (3) by keeping just clean planes. There is also the bound
$$
              \mathbb E(A-Q)\ge I(\beta)
                          :=(159/4096-(21/4)\beta)_+.               \tag{5}
$$
Restrict to the hyperplane attaining $\beta$. A uniform plane lies inside with probability $1/8+o(1)$. The error density there is $x=2\beta$. The column structure may change after restriction.

* If any column has a spanning seed **in the hyperplane**, the conditional mean of $A$ is at least $159/512-o(1)$ by spanning columns. Since $Q\le3j$, its conditional mean is at most $21x$.
* Otherwise use just clean planes inside that hyperplane. When the bound sought is positive, $x\le159/(512\cdot21)$. The original calculation of nonspanning §2, with the local hyperplane minimum replaced by zero, applies to the actual error set there. This calculation needs no local linearity test. It gives at least $(1056/(155\cdot19))(1-63x)$, using $F_5(x)\ge1-31x$ and $1-32x\ge0$. This linear bound is at least $159/512-21x$ on the stated interval by its endpoints.

This proves (5). In the first case (5) applies to the residual including dirty planes. The two estimates (3) and (5) overlap and we use their **maximum**.

## 5. Continuous verification

For $e\in[l,u]\subset[0,.04]$ the lower bound (3) decreases when $e$ is replaced by $u$, at each fixed $0\le\beta\le e$. Choose a split $b\in[(u-1/32)_+,u]$. Write $v_0=\min(C_*(u,b),I(b))$ if $b>0$, and $v_0=C_*(u,0)$ if $b=0$. On $[0,b]$ the inside bound suffices when $b>0$. On $[b,u]$ the outside bound $C_*(u,\beta)$ is increasing in the weak sense and concave, since $y$ is now affine. After subtracting $(203/16)u\beta+7\beta^2$ it is still concave. The endpoint test therefore gives
$$
 a\ge\max\left\{
   D_{\min}+\min\left(v_0-(203/16)ub-7b^2,\ 
                        C_*(u,u)-(203/16+7)u^2\right),
                   \ 7l-35l^2+v_0\right\}.                        \tag{6}
$$
Here $D_{\min}$ is the minimum over the two endpoints and the break $1/32$ if present. Each cubic piece is concave on the interval, by differentiating twice.

The [rational checker](check_clean_hyperplane.py) starts with the whole interval and bisects any interval not yet certified by (6). A separate 19 bisections choose a convenient rational split within the allowed range. They need no claim about finding an exact crossing. The checker verifies the final range and (6) at the actual split. The resulting 22 intervals, maximum depth seven, give $a\ge11/50$. The host conclusion in (1) follows from four-palette §§6,8–9. No sharpness is claimed without the extra spanning hypothesis.

