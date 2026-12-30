# Signed spectrum. Audit and loss reduction

2026-12-27. Local work, no independent review. This checks [the first reduction](aggregate-spectrum.md) and improves its losses. Use its notation. Throughout $0<u<1/100$ and now one may take **any** fixed $0<v<4u/15$. The hypothesis is
$$
 M=|A|\ge N X^{-1+v},\qquad X=\lfloor N^{1/(15/4-u)}\rfloor .
$$
Only the indicated prime bands are needed for §§1–4. The [progression argument](spectrum-progressions.md) additionally uses other primes.

## 1. Inputs and audit

The weak (C4) needed here follows directly from [S. V. Konyagin, Problems on the set of squarefree numbers, Izv. Math. 68 (2004), §2, Lemmas 1 and 2, pp. 496–497](https://www.mathnet.ru/links/f8488604facb9dcb05d24cf5984121be/im486_eng.pdf#page=4). For every choice of four fractions in one half-open bin, order by increasing value. Distinct primes give distinct fractions since their denominators are coprime and both fractions are strictly between 0 and 1. Two numerators for a fixed prime cannot fit. All six determinants in this order are positive and at most $X^4/N\le Y=X^{1/4+u}$. Lemma 2 therefore bounds the sum of $\binom{t}{4}$ by $Y^4 X^{o(1)}$ with no coprimality condition on the numerators. This suffices for (C4), independently of the notebook's logarithmic refinement.

For the optional height deletion in §4 of the first reduction there is another direct check. The six determinants divided by their gcd give positive primitive minors $m_{ij}$. If $\max m_{ij}\le 2H$, the Plücker relation gives $O(H^{4+o(1)})$ possibilities by choosing $m_{12}m_{34}$ and $m_{14}m_{23}$ and factoring them and their sum. Each fixes at most $X^{o(1)}$ prime quadruples by Konyagin's Lemma 1, applied to the **primitive** minors. For $H\le\max m_{ij}<2H$ there are at most $Y/H$ scales. Two primes and their determinant determine the two numerators by reduction modulo the two prime squares. Hence this proof gives precisely the $Y^4 X^{-6u+o(1)}$ bound claimed there after summing up to $Y X^{-2u}$. It needs no uniform height estimate of our own.

Checks of [the original numbered displays](aggregate-spectrum.md):

* (1)–(3) hold as written at $v=u/10$. The forbidden relation includes the diagonal. The orthogonality identity uses the square of the complex coefficient, not its squared modulus. The derivative estimate is valid on half-open bins by continuity. The nonreduced fractions have at most one per bin **within that subcollection**.
* (4) uses the triangle of half-width $1/(2N)$ with circle distance. Its Fourier coefficients are bounded below by $2/(\pi^2N)$ up to $|n|=N$. Thus restriction to $A$ is legitimate even with arbitrary real signs on the frequencies. The signs in (4) are chosen using the imaginary part. (5) follows from (2) for $F^2$, which has degree at most $2N$. In (6) the general saving would be $(4u/15-v)/(15/4-u)$, with the old value recovered at $v=u/10$.
* In (7), the upper bounds for the two monotone counts are valid for either direction of the line. The proof uses the lower bound on $\|b\beta\|$ from the surviving prime after discarding divisors of $D$. It requires $3\kappa<\min(1,\sigma)$ and $1-\sigma+4\kappa<1-\kappa$, both true.
* (8)–(10) retain signed shifts, also for $h<0$ and $h=0$. The kernel at (10) is the square of $(1+e(h\alpha))/2$, whose phase is $e(h\alpha)$. For the original choice of $u',v'$, $(15/4-u')(1+20u)=15/4-u$ exactly. Taking floors alters the change of scale by a relative $o(1)$. The exceptional sets are controlled by incidence counting and are not identical for all $h$. A numerator for the aggregate (9) is not automatically one of those selected by (10).

## 2. A loss of $4u-3v$ in the energy of the integers

**Attribution.** The interpolation in this section coincides with [Cinna Davis, An energy bound by recursive slicing, §3](https://itsdavis.com/solved-conjectures/results/erdos-1109-squarefree-sumsets/slicing/). I found this overlap on checking the primary note after deriving (11). Use (11) as an existing input in our normalization. The fixed-$u$ bookkeeping here only requires Konyagin's subpower factor. Davis needs a sharper cluster factor for the saving with a varying exponent. No priority claim is made for this calculation.

Put $D=N/M$ and $\rho=E(A)/M^3$. For the bins define $b_I=\sup_I|F|^2$. The sampling estimate gives
$$
 \sum b_I\ll D,\qquad \sum b_I^2\ll D\rho.
$$
Since $3\sum b_I=o(|\mathcal P|)$, the sine identity implies
$$
 X^{1-o(1)}
 \ll\sum_{t_I\ge4}t_I b_I
 \le\left(\sum_{t_I\ge4} t_I^4\right)^{1/4}
        \left(\sum b_I\right)^{1/2}\left(\sum b_I^2\right)^{1/4}.
$$
The three factors in Hölder have exponents $4,2,4$. It follows that
$$
 \rho\ \ge\ X^{3-4u-o(1)}D^{-3}
 \ \ge\ X^{-4u+3v-o(1)}. \tag{11}
$$
This avoids selecting representatives entirely. The original loss was $10u-v$. In particular the averaged overlap $\sum_h |A_h|^2$ cannot be supplied by the diagonal. This calculation is also valid for an occupancy-only lower bound on the unsigned spectral mass.

## 3. Simultaneous selection with fewer losses

Write
$$
 B_0=4u-3v,\qquad v<4u/15 .
$$
In this section $o(1)$ in the cutoffs may be taken to be a sufficiently large constant times $(\log\log X)^{-1/4}$, which absorbs the published subpower factor. Discard bin sizes below $X^{v-o(1)}$ by (2), and above $X^{4u/3+o(1)}$ by (C4). In the upper deletion use $\sum_{t>H}t\le H^{-3}\sum t^4$. Discard nonreduced fractions as before. These deletions cost $o(|\mathcal P|)$ squared mass. There are at most $X^{1+B_0+o(1)}$ retained fractions. After Markov, for all but $o(|\mathcal P|)$ primes the pool size is at most $X^{B_0+o(1)}$ and the remaining squared imaginary mass is at least $1/2$. Consequently there is a one-per-prime selection with
$$
 |\operatorname{Im}F(\alpha_p)|\ge X^{-B_0/2-o(1)},\qquad
 E_N(R)\ge X^{3-8u+7v-o(1)} . \tag{12}
$$
The signed triangular version and the subset version still hold.

There is a different useful selection, using **all** frequencies at a chosen scale. First remove individual squared imaginary parts below $X^{-B_0-o(1)}$ with sufficient slack so the total removal is $o(|\mathcal P|)$. For each good prime group the remaining terms by dyadic occupancy $X^a$, dyadic absolute imaginary value $X^{-b}$ and sign. One group has squared mass $X^{-o(1)}$ or more. Pigeonhole also on the dyadic number $X^c$ of terms of this group per prime. There is a common profile and sign on $X^{1-o(1)}$ primes. Let $\mathcal R$ be the resulting collection of $X^{1+c+o(1)}$ fractions. Up to additive $o(1)$ errors, its parameters satisfy
$$
 0\le 2b\le c,\qquad c+3a\le4u,\qquad a\ge v+c-2b . \tag{13}
$$
The second bound charges each entry $t^3$ against (C4). The third follows since the collection meets at least $X^{1+c-a-o(1)}$ bins, each costing at least $X^{-2b}$ in $\sum b_I$. Thus $a\ge v$, $c\le4u-3v$, $a\le4u/3$. For any subset $U$ of the collection the unsigned triangular near-sum energy satisfies
$$
 E_N(U)\ \ge\ \sum_{\alpha,\beta,\gamma,\delta\in U}
       (1-2N\|\alpha+\beta-\gamma-\delta\|)_+
 \ \gg\ (M/N) |U|^4 X^{-4b}. \tag{14}
$$
There is no sign cancellation here because we kept only one sign and used the mean imaginary part.

Take one representative from every occupied bin and, if desired, retain a third of these by a cyclic three-colouring to get circular spacing at least $1/N$. Call the result $V$. Put $|V|=X^{1+c-e+o(1)}$, so $0\le e\le a$. By (2) we also have $e\ge v+c-2b-o(1)$. Then
$$
 \frac{E_N(V)}{|V|^3}\gg X^{-(4b+e-c-v)-o(1)}\ge X^{-B_0-o(1)}. \tag{15}
$$
Indeed $4b+e-c-v\le c+a-v\le 4u-2a-v\le B_0$. This saves more in normalized energy than (12), at the price of allowing up to $X^{c+o(1)}$ entries at one prime and a change of cardinality. These variants should not be interchanged.

**Zero-cost deletions at this resolution.** For $V$ the number of near-sum quadruples with any repeated prime is $O(|V|^2 X^{c+o(1)})$. Specify the positions of that pair, choose its first entry and then its second at the same prime, choose one more entry and use spacing for the last. The same proof with $O(1)$ choices for the second works if any two entries lie a bounded number of bins apart. For (12) one can instead fix two entries after specifying an index repeat and use the occupancy cap on the last entry. These costs are negligible in (14) for the full selected sets. Thus the lower estimates force many genuinely distinct-prime interactions.

## 4. A less expensive second scale

The improved (11) gives a stronger choice in §5 of the previous note. Let $s>B_0$ and let $w>0$ with
$$
 v+s-w>B_0,\qquad
 X'=\lfloor N^{1/(15/4-u')}\rfloor=X^{1+s+o(1)},\qquad
 u'={u+(15/4)s\over1+s},\qquad v'={w\over1+s}.
$$
Require $u'<1/100$ and $0<v'<4u'/15$. For any fixed $B_0<z<v+s-w$, the shifts with $|A_h|\ge M X^{-z}$ carry $1-o(1)$ of $E(A)$, and each fibre has size $\ge N(X')^{-1+v'}$ for large $N$. The mass estimate in (9) follows with a denominator $2(X')^{4u'-3v'+o(1)}$ by the new pool-size bound. For the deletion step sum the bin bounds over all $h$, paying at most $(X')^{v'-o(1)}NM^2=o(|\mathcal P'| E(A))$ at low occupancy because $w-v+B_0< s$. The weighted analogue of (10) on each large fibre follows by the same argument as before.

For example, at $v=u/10$ and $u\le10^{-4}$ one may take $s=4u,w=u/10,z=3.8u$, giving $u'=16u/(1+4u)$ in place of $76u/(1+20u)$. The scale cost is still too high to iterate without further input.

## 5. Diagnostics

[Exact near sums](code/check_spectrum_nearsums.py) uses a common denominator and binary search on the ordered circular pair sums. The two triangular sums use signed and unsigned prefix sums. The repeated-index counter first removes the within-pair diagonals, then handles the two possible shared endpoints by inclusion-exclusion. The direct four-loop check includes exact boundaries, repeated points and passage through zero. The test sign vectors are synthetic. At the small critical-width tests the selected samples have only diagonal contributions. At widened widths nontrivial contributions occur. Neither is evidence for an asymptotic saving.

