# Ambient profile through §12.707

[HAND CHECK plus NEW DEDUCTION, 2026-12-30] The proof of [ambient profile](../../ambient-profile.md) passes my check with its stated assumptions. A symmetric charge improves the coefficient \(479107/2400000\) to \(97987/495000<0.198\) using only that note's inequalities. Both coefficients concern the induced positive part. The entire statement still needs \(N=0,\ d\to d_0>0,\ \Gamma\to0\) in the notation of that note. These are not consequences of global density in this audit.

## 1. Support and normalization

Expanding the two squared Gram kernels with the two vertex laws interchanged gives the same quantity. Orthogonal double centring in the two sampled indices kills the additive degree term. Before centring the residual is bounded by one in absolute value, so the \(L^1\) pair estimate bounds its square integral by \(\Gamma/3\). On a true block the three incident shadow bits of any sampled vertex cannot all equal one. This includes the three possible internal choices by the zero diagonal. Multiplying the resulting two-bit inequality by the third bit and averaging proves (3).

Choose the cutoff by diagonal selection after fixing each continuity point, allowing \(\sqrt\Gamma/\eta\to0\). The limit distribution of the whole ground set is obtained by size bias as checked in [the shadow audit](round6-shadow.md). It is essential to use the shadow of the **induced block system** on the retained set. For each of its pairs the completing point has weight at least \(\eta\) in the degree profile. The two other ordered pairs are charged at most once in their respective positions. Dividing by \(\eta\) therefore still gives \(o(1)\). Sorting the positive part gives uniform quantile convergence since the limiting law is continuous and uniform. A fixed grid of rectangles and then shrinking mesh justify cutting the bounded model to the support triangle.

I used [half cap §§1–3](../../half-cap.md) for the existing rectangular bound and cut model. The required rooted triangle bound holds before transfer since at degree \(2k\) there are at most \(k+\binom k2\) neighbourhood edges. Its ordered normalization is \(k(k+1)/M^2\), exceeding the quarter squared degree by \(O(1/M)\). The telescoping cut test permits an arbitrary root indicator, including the final model's own excess set. The minimum-degree estimate uses twice the number of external neighbours to cover the loss of incident blocks. Mixed blocks contribute four ordered cross pairs each, at total cost at most \(3q(1-q)/2\) in whole-density units. The complement costs \(q^2/2\). These give the stated normalization with \(q=1-2d_0\).

## 2. Original integral bounds

For \(s=1-t\) all neighbours lie in \([0,t]\), so the loss against the half-kernel is at most \(e(t)/4\). The rooted inequality gives (8) with an integrable \(o(1)\) error. Each actual block with just one upper vertex supplies two lower ordered pairs and two upper-to-lower incidences. A lower endpoint outside \([0,t]\) costs at most two ordered pairs. Integrating the supported model over the excluded rectangle gives the loss \((1/2-t)^2/2\) in (9). All variable rectangles have the same cut error bound. Keeping only the lower neighbours at a lower root gives \(2b^2-e\le(b+h)^2+\omega\). Its upper root and the tangent bound used in (10) have the stated signs.

I recomputed the original certificate with exact rationals. It gives \(H=4/3,\ K=1823/45000,\ L=27/160,\ R=2007/10^6\) and \(479107/2400000\). The small margin below one fifth is genuine.

## 3. Count the two strips together

Use the notation of ambient profile §§4–5. Write \(A=[0,1/2]\), \(v=\min(r_0,1/2-t)\), \(I=(1/2-v,1/2]\), and \(U=1/2-W\) on \(A^2\). Both \(I\times A\) and \(A\times I\) avoid \([0,t]^2\) up to null sets. By symmetry and \(0\le U\le1/2\),
\[
 e-e(t)\ge 2\int_{I\times A}U-\int_{I^2}U
            \ge 2\int_I(1/4-b(s))\,ds-v^2/2 .
\]
The tangent bound from the original proof therefore gives uniformly
\[
 e(t)\le e(1+v/c)-[(1/2-c)v-v^2-v^3/(6c)]+o(1).
\]
The overlap correction is included in the coefficient of \(v^2\). No error has been made pointwise from a mere integral assertion, since the nonnegative \(\omega\) contributes at most its whole integral divided by the fixed \(c\).

Use \(a_0=11/50,\ b_0=17/50,\ p=3/25,\ c=4/25,\ r_0=2/25\). Define \(s_0=1/2-b_0,\ g_j=s_0r_0^j-jr_0^{j+1}/(j+1)\), and let \(H,K\) be as in ambient profile §5. Put
\[
 R=(1/2-c)g_1-g_2-g_3/(6c),\qquad
 L=(s_0+g_1/c)/H.
\]
Integrating the original first two bands and the new final band gives
\[
 HF\le K+\frac{s_0L^2+e(s_0+g_1/c)-R}{2L}+o(1).
\]
Now \(H=3/2,\ K=129/2500,\ R=79/31250,\ L=11/75\). In \(1/8-e+2F\) the coefficient of \(e\) is zero. Consequently
\[
 \int W\le\frac18+\frac{2K+s_0L-R/L}{H}+o(1)
 =\frac{97987}{495000}+o(1).
\]
The whole-system upper bound becomes
\[
 \limsup 6|\mathcal H|/n^2\le
 \frac{97987}{495000}(1-q)^2+\frac32q-q^2 .
\]
At \(d_0=1/2\) the right side is below \(0.198\). For general \(d_0\) the added terms can dominate. The threshold cutoff concerns \(r(x)\), not ordinary vertex degree. No optimization claim. See [the exact arithmetic](round6-ambient.py).
