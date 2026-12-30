# An energy alternative for the three-prime amplifier

Local proof draft, 2026-12-27. The counting input is [§§3–4 of the three-prime argument](upper-eight-eleven.md). The energy upper bound used for the last corollary is due to [Cinna Davis, An energy bound by recursive slicing, §§1–2](https://itsdavis.com/solved-conjectures/results/erdos-1109-squarefree-sumsets/slicing/). The interpolation below uses the six-label completion count. It needs no estimate on four-fraction clusters.

## 1. Statement

Let $A\subseteq [1,N]$ be nonempty, of size $M$. Write $F(\theta)=M^{-1}\sum_{n\in A} e(n\theta)$, $E=\#\{a+b=c+d:a,b,c,d\in A\}$ and $\rho=E/M^3$. For $Q^{10}\le N$ let $\mathcal P$ consist of $P\ge 4$ odd primes in $(Q/2,Q]$ at which $A$ occupies at most half the classes modulo $p^2$. Then
$$
 \boxed{\quad M\ll N/P^3\quad\text{or}\quad M\ll {\rho Q^{36}\over N^2P^6}.\quad} \tag{1}
$$
Under opposite-residue avoidance at these primes, $\rho$ can be replaced in (1) by the smaller quantity $\rho_- = M\int_0^1|\operatorname{Im}F|^4$. For a squarefree-sum set with $M\ge N^{7/10}(\log(2N))^4$, choosing $Q$ gives
$$
 \boxed{\quad \rho\ \ge\ \rho_-\ \gg\
             {M^{11}\over N^8(\log(2N))^{36}}.\quad} \tag{2}
$$
Equivalently the total squared size of translate intersections must be large. This conclusion applies to every subset in the same size range.

## 2. A weighted sampling estimate

Take arbitrary real, mean-zero local functions $\phi_p(n)=\sum_{a=1}^{p^2-1} c_p(a)e(na/p^2)$ with $\sum_a|c_p(a)|^2\le1$. Use $G$, $T$, $z_T$ and $\theta_T$ as in the [original proof](upper-eight-eleven.md). Let $U_T=|z_T|$. Then $\sum_T U_T^2\le\binom P3$. We show for every trigonometric polynomial $f$ of degree at most $N$ that
$$
 \sum_T U_T|f(\theta_T)|
 \ll P^{3/2}\Big(N\int|f|^2\Big)^{1/2}
   +\left({P^2Q^{12}\over N}\right)^{3/4}
        \Big(N\int|f|^4\Big)^{1/4}. \tag{3}
$$
Integrals use probability measure on the circle. Partition it into $2N$ half-open bins of length $1/(2N)$. Put $B_I=\sup_I|f|$. Then for $j=2,4$,
$$
 \sum_I B_I^j\ll N\int |f|^j.
$$
Indeed, for $g=f^{j/2}$ use $2N\int_I |g|^2+2\int_I|gg'|$ as the upper bound on the squared supremum, then Cauchy–Schwarz and $\|g'\|_2\le4\pi N\|g\|_2$.

Treat separately all triples containing a numerator divisible by its prime. Their reduced denominators are at most $Q^5$, and the distinct frequencies among these triples have spacing at least $Q^{-10}\ge1/N$. Equality of frequencies determines the entire triple even with imprimitive labels. Thus their contribution is bounded by the first term of (3) by Cauchy–Schwarz. This separation is internal to that subcollection, with no assertion about distances to all-unit triples.

For the remaining triples put $d_I=\sum_{T\in I}U_T^2$ and $o_I=\sum_{T\ne V\in I} U_T U_V$ with ordered distinct terms. Each such pair has six distinct primes since a shared one would give spacing at least $Q^{-10}$. By subadditivity and then the original weighted completion calculation **with local weights $|c|^{2/3}$**, we have
$$
 \sum_I o_I^{2/3}
 \le\sum_I\sum_{T\ne V\in I} (U_T U_V)^{2/3}
 \ll {Q^{12}\over N}\left(\sum_{p,a}|c_p(a)|^2\right)^2
 \le {P^2Q^{12}\over N}. \tag{4}
$$
To be explicit, after reflection the contribution per sextuple is $\prod_i w_i^{2/3}$ for $w_i=|c_{p_i}(a_i)|$. This is at most the average of $(w_1w_2)^2,(w_3w_4)^2,(w_5w_6)^2$. Fixing the indicated two full labels costs $O(Q^{12}/N)$ completions exactly as before. No bound on a sum of powers below two of the local coefficients is needed.

Now $\sum_{T\in I}U_T=(d_I+o_I)^{1/2}\le d_I^{1/2}+o_I^{1/2}$. Against $B_I$ apply Cauchy–Schwarz to the first sequence and Hölder with exponents $4/3,4$ to the second. This proves (3). The proof applies unchanged to any subset of the labelled triples.

## 3. Application

For occupancy alone choose the centered indicator in §1 of the original proof. Then $\mathbb E_A G=\binom P3$, so the left side of (3) at $f=F$ is at least $\binom P3$. With disjointness of $R_p$ and $-R_p$, choose instead
$$
 \phi_p=1_{R_p}-1_{-R_p}.
$$
These are odd, supported on disjoint halves within each difference of indicators and bounded by one. They have mean zero, squared coefficient sum at most one, and value one on $A$. All local Fourier coefficients are purely imaginary, and so are the triple products. Taking the real part of $\mathbb E_A G$ now gives the same lower bound for $f=\operatorname{Im}F$.

In both cases $\int |f|^2\le 1/M$, and $\int |f|^4$ is $\rho/M$ or $\rho_-/M$ by definition and orthogonality. Thus, writing $\rho_*$ for the appropriate parameter,
$$
 P^3\ll P^{3/2}(N/M)^{1/2}
   + (P^2Q^{12}/N)^{3/4}(N\rho_*/M)^{1/4}.
$$
If the second term dominates, its fourth power gives $P^{12}\ll P^6Q^{36}\rho_* /(N^2 M)$. This proves (1).

For a squarefree-sum set take $Q=\lceil C(N/M)^{1/3}\log(2N)\rceil$ and all primes in that band. Here $C$ is an absolute constant chosen large enough to rule out the first alternative using $P\gg Q/\log(2N)$. For $M\ge N^{7/10}\log^4(2N)$, $Q^{10}\le N$ eventually, for any fixed $C$. Substitute into (1) to obtain (2), since $Q^{36}/P^6\ll Q^{30}\log^6(2N)\ll (N/M)^{10}\log^{36}(2N)$. In particular the elementary $\rho\le1$ recovers $8/11$ with log exponent $36/11$ by a different argument.

## 4. Consequences and external input

If $\rho\le M^{-\beta}$ with $0\le \beta\le1/4$, the two size ranges just considered give
$$
 M\ll N^{8/(11+\beta)}(\log(2N))^{36/(11+\beta)}.
$$
Indeed $8/(11+1/4)>7/10$. For the full squarefree-sum problem use only the energy part of [Davis's recursive slicing result, §§1–2](https://itsdavis.com/solved-conjectures/results/erdos-1109-squarefree-sumsets/slicing/), which supplies $\beta\gg1/\log\log N$ at sufficiently large $N$. It follows that for some absolute $c>0$,
$$
 \boxed{\qquad |A|\le N^{8/11-c/\log\log N}.\qquad} \tag{5}
$$
The logarithmic losses are absorbed since $\log\log N=o(\log N/\log\log N)$. This corollary needs the additional small-prime hypotheses of that slicing argument. It does not assert (5) for one isolated band of primes near $N^{1/11}$.

Input check for (5). The cited estimate uses the half-support condition at primes of size $\asymp\log N$, valid for every subset by heredity. At each recursive stage with at least two elements, averaging divisibility of differences supplies a prime with no mod-$p$ class carrying more than $3/4$ of the probability. The resulting finite convolution gap and interpolation over the at most $p^6$ compatible quadruples allow the uniform power loss $\eta/(6\log(2P_0))$ with $\eta=1/20000$, $P_0=100\log(2N)$. The proof there needs no four-fraction hypothesis for this part. We use its mathematical argument, with no assumption that the local Lean files verify it.

For a concrete translation consequence put $A_h=\{x:x,x+h\in A\}$. Since $\sum |A_h|=M^2$ and $\sum |A_h|^2=\rho M^3$, the shifts with $|A_h|\ge \rho M/2$ carry at least half the squared mass. There are at least $\rho M/2$ such shifts. If $M\ge N^{8/11-\delta}$ for small fixed $\delta>0$, (2) forces $\rho\gg N^{-11\delta}(\log(2N))^{-36}$. The case $h=0$ alone cannot supply this mass.

