# Local spectral concentration from the three-prime estimate

2026-12-27. The separate p1109 audit session supplied the Newton identity test and the two-step absolute tail argument. This note gives the proof and a version for shifted spectra. Use the hypotheses and notation $A,\rho,B,\nu,Q,P,R$ of [the shared-shift result](three-prime-shifts.md). All constants below are uniform for sufficiently large fixed $C$, with small $o(1)$ errors as $N$ tends to infinity for that choice.

## 1. Uniform test for small unit coefficients

Let $f_p(n)$ be arbitrary real, mean-zero functions modulo $p^2$, with local Fourier coefficients $c_p(a)$ having squared sum at most one. Require
$$
 |c_p(a)|\le R^{-1/2}\quad(p\nmid a).
$$
There is **no** extra coefficient restriction when $p\mid a$. Then
$$
 {1\over P}\mathbb E_\nu\left|\sum_p f_p(n)\right|
 \ll (B/P^3)^{1/6}+o(1). \tag{1}
$$
This remains valid for complex local tests up to an absolute factor by separating real and imaginary parts. Both parts have the same unit coefficient cap by reflection and the same squared-norm cap by Parseval.

Indeed write $S=\sum f_p$, $V=\sum f_p^2$, $W=\sum f_p^3$, $T=\sum_{p<q<r} f_pf_qf_r$. The identity $6T=S^3-3SV+2W$ and $|W|\le V^{3/2}$ give $|S|\ll |T|^{1/3}+V^{1/2}$. For example, when $|S|>4V^{1/2}$ the error $3|S|V+2V^{3/2}$ is less than $|S|^3/2$. For the second term,
$$
 \mathbb E_\nu V\le\sum_p p^2\|\nu_p\|_\infty=o(P^2)
$$
by the progression calculation in §2 of the shift note.

For the first term test the expansion of $T$ against the signed measure $\mu(n)=\nu(n)\operatorname{sgn}T(n)$. Then $\sum |\mu(n)|^2\le B/N$. The squared bin suprema of $F_\mu$ sum to $O(B)$ in $2N$ bins. Imprimitive triples are internally separated and cost $O((BP^3)^{1/2})$ by Cauchy–Schwarz. On the unit triples the squared bin-weight sum is
$$
 \ll P^3+{Q^{12}\over N}
       \left(\sum_{p,a:\ p\nmid a}|c_p(a)|^3\right)^2
 \le O(P^3+P^2Q^{12}/(NR))=O(P^3)
$$
by the [same two-label count](upper-eight-eleven.md). Thus $\mathbb E_\nu|T|\ll (BP^3)^{1/2}$ and (1) follows by Hölder.

The same argument allows each $f_p$ to depend arbitrarily on $h$ if the expectation on the left is replaced by $\sum_h d_h\mathbb E_{\nu_h}$. For the $T$ term use $\sum_h d_h N\|\nu_h\|_2^2\le B$ and Cauchy–Schwarz. For $V$ the progression estimate still works after averaging: each pushforward has maximum at most the maximum occupancy of one class in $A$ divided by $r_h$, and $\sum d_h/r_h=B/N$. This is a uniformity statement for averages, with no assertion for a prescribed small fibre.

## 2. Absolute tail bound

At each prime take the $K=2\lceil R/2\rceil$ largest unit coefficients in modulus of $F_\nu(a/p^2)$, respecting conjugate pairs and breaking ties arbitrarily within that rule. Let $L_p$ denote the $\ell^2$ norm outside this selection among **all nonzero** numerators. Then
$$
 {1\over P}\sum_p L_p\ll (B/P^3)^{1/6}+o(1). \tag{2}
$$
The selection is well-defined since $R=o(P)$ in this range. Indeed $R\ll1+B^{11/3}\log^{12}(2N)/N$ and $P\gg B^{1/3}$, with $B\le N^{0.29}$.

Choose the $K$ top unit coefficients of the test with magnitude $1/\sqrt K$, aligning their phases to pair nonnegatively with $F_\nu$. All others vanish. By (1) the average of the top $\ell^1$ norm divided by $\sqrt K$ is bounded as in (2). This controls the average of $\sqrt K m_p$, where $m_p$ is the maximum remaining unit modulus, taken as zero if none remain. Next choose the test supported on the entire remainder with coefficients
$$
 {\overline{F_\nu(a/p^2)}\over\max(L_p,\sqrt K m_p)},
$$
with zero test for zero denominator. It satisfies both restrictions. Its expectation is at least $L_p-\sqrt K m_p$. This proves (2).

The proof also works for $b_\nu$ in place of $F_\nu$ by taking the coefficients purely imaginary and odd. With the averaged variant of (1) it gives the analogous averaged bound for the spectra of $\nu_h$, allowing the $K$ retained labels to depend on $h$. For each real $\beta$ the same conclusion as (2) holds for the shifted array $F_\nu(\beta+a/p^2)$, now selecting $K$ entries without the conjugate-pair requirement. Use complex tests and multiply $\sum f_p$ by $e(n\beta)$ before taking its expectation. The right side in (1) remains unchanged. This is uniform in a single common $\beta$, and does not permit independently shifting each prime.

## 3. Application to the empirical scores

Use $g_p,D_p,w_{p,a}$ from [§2 of the shift note](three-prime-shifts.md). Retain only unit labels with $w_{p,a}\ge s=cR^{-1/2}$ for any fixed $0<c\le1$. Denote the retained polynomial by $g_p^*$. Applying (1) to the omitted part shows
$$
 \sum_p\mathbb E_\nu g_p^*
 \ge\sum_p D_p-O\big(P(B/P^3)^{1/6}\big)-o(P)
 \ge {3\over4}\sum_p D_p \tag{3}
$$
for $C$ large enough, since each $D_p\ge1$. No positivity of the truncated polynomial is presumed. This is the form needed for [the four simultaneous local tests](three-prime-marked-shifts.md).

