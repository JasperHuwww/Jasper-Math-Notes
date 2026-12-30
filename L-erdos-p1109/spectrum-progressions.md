# Arbitrary real progressions in the large spectrum of a squarefree-sum set

2026-12-27. Local proof draft. This addresses Stage II of [the programme](PLAN-spectrum-codex.md) using the actual set. Arbitrary transversals of fractions, without large Fourier coefficients on one common set, are outside this result. The progression steps in this note are arbitrary real numbers modulo one.

## 1. Restricting the spectrum by testing the integer set along a progression

Let $A\subseteq[1,N]$ be nonempty and have every pair sum, including doubles, squarefree. Write $M=|A|$, $F(\alpha)=M^{-1}\sum_{n\in A} e(n\alpha)$, $e(t)=\exp(2\pi i t)$. Let $\Lambda\subset\mathbb R/\mathbb Z$ be a $1/N$-separated set. For an integer $H\ge2$ and $1\le q\le N/H$ put
$$
 B(q,H)=\max_{x\in\mathbb Z} |A\cap\{x+qj:0\le j<H\}|.
$$
For every $\beta\in\mathbb R/\mathbb Z$,
$$
 \sum_{\substack{\alpha\in\Lambda\\\|q(\alpha-\beta)\|\le1/(8H)}}
            |F(\alpha)|^2
       \ll {N\over M}\,{B(q,H)\over H}. \tag{1}
$$
This step does not use squarefreeness. To see it, form the coefficients on $1\le n\le2N$
$$
 b_n=H^{-1}\sum_{0\le j<H} 1_A(n-jq)e(-jq\beta).
$$
Their Fourier polynomial at $\alpha$ is $MF(\alpha)H^{-1}\sum_{0\le j<H}e(jq(\alpha-\beta))$. On the specified window the last normalized factor has absolute value at least $1/\sqrt2$ by its real part. We have $\sum |b_n|\le M$ and $\max |b_n|\le B(q,H)/H$. Apply the interval sampling bound [§1, (2)](aggregate-spectrum.md) to this polynomial and divide by $M^2$. No sign or phase assumption on the selected Fourier coefficients is required.

**Progression density.** For each fixed $\xi>0$, uniformly when $N^\xi\le H\le N$, $qH\le N$,
$$
 B(q,H)\le H^{11/15+o(1)} . \tag{2}
$$
Here a translated progression need not itself have squarefree sums after changing coordinates. If $J=\{0\le j<H:x+qj\in A\}$, at every odd prime $p\nmid q$ the residue set $J\bmod p^2$ misses its reflection about $-x/q$, so its size is at most $(p^2-1)/2$. For the unnormalized polynomial $G(t)=\sum_{j\in J}e(jt)$ this gives $\sum_{0<a<p^2}|G(a/p^2)|^2\ge |J|^2$ by Cauchy–Schwarz on the residues.

Take the prime band $(Z/2,Z]$, $Z=\lfloor H^{4/15}\rfloor$, omitting the divisors of $2q$. Only $O_\xi(1)$ primes are lost since $q\le N$. With $H$ bins, [the published four-cluster input](spectrum-audit.md) bounds $\sum_{t\ge4} t^4\le Z^{1+o(1)}$. If $|J|>0$, the normalized squared suprema of $G/|J|$ sum to $O(H/|J|)$ and are at most 1. Therefore
$$
 Z^{1-o(1)}\ll H/|J|+Z^{1/4+o(1)}(H/|J|)^{3/4}
$$
by Hölder. This proves (2). In the absence of the four-cluster estimate one can use $Z=\lfloor H^{1/4}\rfloor$ instead. All fractions then have spacing at least $1/H$ and (2) holds with $3/4+o(1)$.

In particular, for $H$ in this range the right side of (1) is $\ll (N/M) H^{-4/15+o(1)}$. There is a parallel result with $-1/4$ in place of $-4/15$ requiring only the spacing argument.

## 2. Real steps in bounded rank

Let $\mathcal Q=\{\beta+\sum_{j=1}^d n_j\gamma_j:0\le n_j<L_j\}$ modulo 1 with $L_j$ positive integers, $\gamma_j$ arbitrary reals, and fixed rank $d$. Put $P=\prod L_j$. For any fixed $C\ge0$, let $\mathcal Q^+$ be its $C/N$-neighbourhood on the circle. Suppose $P\le N^{1-\xi}$ for fixed $\xi>0$. Then
$$
 \boxed{\quad
 \sum_{\alpha\in\Lambda\cap\mathcal Q^+}|F(\alpha)|^2
 \ll {N\over M}\left({P\over N}\right)^{4/(15(d+1))-o(1)} .
 \quad} \tag{3}
$$
No properness is needed. The estimate uses the parameter volume, which can exceed the cardinality.

Indeed take $H=\lfloor c_{d,C}(N/P)^{1/(d+1)}\rfloor$ with sufficiently small fixed $c_{d,C}$. For $d\ge1$ simultaneous pigeonholing in boxes of sidelength at most $1/(32dHL_j)$ gives an integer
$$
 1\le q\le\prod_{j=1}^d\lceil32dHL_j\rceil
 \le (33dH)^dP,\qquad
 \|q\gamma_j\|\le1/(32dHL_j).
$$
Take $q=1$ for $d=0$. Choose $c_{d,C}$ so that $qH\le N/(32(1+C))$. Every $\alpha\in\mathcal Q^+$ then satisfies the condition of (1), since $Cq/N+\sum L_j\|q\gamma_j\|\le1/(16H)$. Apply (2), using a smaller fixed exponent for the polynomial lower bound on $H$. This proves (3). For a union of $J_0$ progressions of these sizes one may sum the right sides, even if the steps and translates vary arbitrarily.

## 3. Application to the crowded prime-square spectrum

Take [the improved reduction](spectrum-audit.md), including the **full** squarefree-sum hypothesis. Let $Z$ be the separated set called $V$ there, on the profile $a,b,c,e$. In particular
$$
 \sum_{\alpha\in Z}|F(\alpha)|^2
 \ge X^{1+c-e-2b-o(1)}\ge X^{1-a-o(1)},\qquad
 {N\over M}\le X^{1-v}.
$$
Any subcollection of size at least $X^{-\lambda}|Z|$ for fixed $\lambda\ge0$ has at least $X^{1-a-\lambda-o(1)}$ squared mass. A cover of this subcollection by at most $X^\tau$ thickened real progressions of rank at most $d$ and parameter volume at most $X^w$ with $w<15/4-u$ would force
$$
 \boxed{\quad
 \lambda+\tau+a-v
 \ \ge\ {4(15/4-u-w)\over 15(d+1)}-o(1).
 \quad} \tag{4}
$$
The occupancy exponent $a$ is at most $4u/3+o(1)$. For instance for $u=10^{-4},v=u/10,w=1.1$, even rank 100 is excluded for $\lambda+\tau\le0.005$. For these parameters the right side exceeds $0.0069$ and the left side is below $0.00513$. The translations and steps need not have any small-denominator description. This excludes real progressions by using the information that all the frequencies see the same set of integers.

For the original one-per-prime selection (12) one may instead thin to a spaced subset at a further cost at most $X^{4u/3+o(1)}$ in cardinality. The profile argument is stronger for detecting concentrations of the full mass. In both versions the conclusion is a conditional exclusion of structure, not an inverse theorem saying that the structure must occur.

## 4. A formulation that does not require bounded rank

For any finite set of integers $T\subset[0,N]$ write $b(T)=\max_x |A\cap(x-T)|$. The proof of (1) gives
$$
 \sum_{\alpha\in\Lambda}|F(\alpha)|^2
 \left| |T|^{-1}\sum_{t\in T} e(t(\alpha-\beta))\right|^2
 \ll {N\over M}\,{b(T)\over |T|}.
$$
It also works for a probability measure supported on these integers, with the largest mass of a translate of $-A$ in place of $b(T)/|T|$. In particular a common approximately annihilating set for many selected frequencies must have an unusually dense translate in the original set. For a progression the upper bound follows from (2). An arbitrary such set need not possess a long progression. This is the point at which a dimension-free inverse approach must use more arithmetic than the calculation above.

