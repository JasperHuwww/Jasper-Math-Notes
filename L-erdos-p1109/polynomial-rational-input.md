# Rational preimages with no loss in the fixed-degree exponent

2026-12-27. Unconditional extension of [the integral input estimate](polynomial-three-prime.md). The point of the congruence calculation is to avoid a factor exponential in $\log N/\log\log N$ from counting possible denominators. Such a factor could consume the energy saving.

## 1. Statement

Fix $d\ge1$ and $C>0$. Let $f\in\mathbb Q[T]$ have degree $d$ and coefficient heights (maximum of absolute numerator and denominator in lowest terms) at most $N^C$. It suffices that this hold after a rational affine change of input of nonzero slope. If $A\subseteq f(\mathbb Q)\cap[1,N]$ is a set of integers with all its pair sums squarefree, including doubles, then
$$
 \boxed{|A|\le N^{8/(11d)-c_{d,C}/\log\log N}} \tag{1}
$$
for sufficiently large $N$ and some $c_{d,C}>0$. In particular rational values produced by integer-valued or nonmonic parametrizations are covered. The rational height hypothesis can be used after choosing the comparison polynomial.

## 2. A weighted congruence cover

Let $G$ be any monic integral polynomial of degree $d$, $K\ge1$ an integer, and $0<\alpha\le1$ fixed. The integer solutions of $K\mid G(t)$ admit a disjoint cover by residue classes $b\bmod h$ (possibly containing extra points), with $h\mid K$, $h\ge K^{1/d}$, and
$$
 \sum_{(b,h)} (K^{1/d}/h)^\alpha\ll_{d,\alpha}1,\qquad
 \#\{(b,h)\}\le(d^2)^{\omega(K)}. \tag{2}
$$

For $p^e\Vert K$, set $k=\lceil e/d\rceil$. At most $d$ classes modulo $p^k$ can occur. Otherwise interpolate at $d+1$ solutions from distinct classes. Every denominator has valuation at most $d(k-1)<e$, so each summand for the leading coefficient is divisible by $p$ in $\mathbb Z_{(p)}$, a contradiction. When $d\nmid e$, each class costs at most $p^{-\alpha/d}$. When $d\mid e$ and only one class is occupied, the cost is one. When $d\mid e$ and at least two classes occur, refine each occupied class one further digit. There can be at most $d-1$ subcells occupied in each. Indeed $d$ distinct lifts and one solution from a different original class would have all interpolation denominators of valuation at most $(d-1)k+(k-1)<e$. Here $d\ge2$ and $k+1\le e$. Thus the total local cost is at most $d(d-1)p^{-\alpha}$ in this last case. Each of the local bounds is at most one for sufficiently large $p$ depending only on $d,\alpha$, and is at most $d^2$ for the remaining finitely many primes. Multiply by CRT. For $K=1$ use the sole class modulo one.

## 3. From rational points to progressions

Clear denominators by a positive integer $B\le N^{O_{d,C}(1)}$, put $F=Bf\in\mathbb Z[T]$, and let $c\ne0$ be its leading coefficient. Then
$$
 G(t)=c^{d-1}F(t/c)
$$
is monic integral. If $f(r)=n\in[1,N]\cap\mathbb Z$ for rational $r$, then $t=cr$ is rational and solves $G(t)=c^{d-1}Bn$, so is integral. Put $K=|c|^{d-1}B\le N^{O_{d,C}(1)}$. Every selected $t$ satisfies $K\mid G(t)$ and $|G(t)|\le KN$. Choose one such $t$ for each output.

By the product of distances to the complex roots of $G$, the selected $t$ lie in at most $d$ intervals of length $2(KN)^{1/d}$. In each progression $b+h\mathbb Z$ of (2) and each such interval, the new indices lie in an interval of
$$
 H=\lceil 2N^{1/d}K^{1/d}/h+2\rceil
$$
consecutive integers. At a prime not dividing $K$, two indices giving a sum of $G(b+hX)$ values divisible by $p^2$ would give an actual forbidden output sum. The new leading coefficient $h^d$ is a unit at every such prime. The same holds after translating the index interval.

## 4. Summing the index estimates

Use $\alpha=8/11$ in (2). The number of progressions is $N^{o_{d,C}(1)}$ since $K\le N^{O_{d,C}(1)}$ and $\omega(K)!\le K$. Thus intervals with $H<N^{1/(2d)}$ are harmless by their total length. On the remaining ones $\log K\ll_{d,C}\log H$. Apply the proof of [§§2–4 of the integral estimate](polynomial-three-prime.md) directly on this interval of indices. The only required prime exclusions are the divisors of $2K$, which cost $O_{d,C}(\log H/\log Q)$ in a band at $Q$. For the slicing argument take a sufficiently large multiple of $\log H$ depending on $d,C$. In particular this application does not assume $G(b+hX)$ is itself squarefree on sums. It uses precisely the occupancy inequalities at the primes retained.

The number on each such interval is at most
$$
 H^{8/11-c'_{d,C}/\log\log H}
 \ll_{d,C} N^{8/(11d)-c''_{d,C}/\log\log N}(K^{1/d}/h)^{8/11},
$$
using $H\ge N^{1/(2d)}$ for the saving and $H\ll N^{1/d}K^{1/d}/h$ in this range. Sum by (2), allowing the $d$ root intervals. This proves (1).

The conditional [Dickson local-to-global argument](polynomial-dickson-inverse.md) produces precisely two rational images of bounded height. No prime-distribution hypothesis beyond the unconditional inputs of the integral estimate is needed for (1) itself.
