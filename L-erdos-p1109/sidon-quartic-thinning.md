# Simultaneously keeping the endpoint caps and the initial prime interval

2026-12-27. Local strengthening of [the quartic obstruction](sidon-quartic-obstruction.md), §8. The argument uses the random half-pair covariance underlying earlier construction work in this notebook. It deliberately tests the growing sample theorem under its full endpoint cap condition.

## 1. Result

Use either parameter choice of the quartic note, $X=\exp(\sqrt{\log T\log\log T}/100)$ or $X=T^{1/40}$. Write $\mathcal X$ for all prime inputs in $[X/2,X]$ equal to $1\bmod8$, $n=|\mathcal X|\asymp X/\log X$, and $S\subseteq\mathcal X$ for the subset already giving squarefree doubles at a fixed successful parameter $a$. Thus $|S|\gg n$. The original Sidon and nonsplitting conclusions hold on $S$, and the smaller choice of $X$ also gives full privacy for all pairs.

Take a small-prime interval of all odd primes $q\le z$, with $2\le z\ll\log X\log\log X$ and count $\ell$ such that $2^\ell\le X^{1/40}$. For any fixed $K>0$ there is $S'\subset S$ of size $\asymp n2^{-\ell}$ such that:

* All sums of the outputs $F_a(S')$, including doubles, avoid every $q^2$ in this interval.
* For **every** prime $z<p\le(\log X)^K$ the number of retained inputs in **any** one residue class modulo $p^2$ is at most $C |S'|/p^2$.
* For the same primes, after discarding at most $C'|S'|/p$ inputs for each individual $p$, no output class contains more than $C'|S'|/p^2$ retained inputs. These discards are for computing the bound only. They are not imposed simultaneously on the set.

In particular the caps of [the distinct-endpoint theorem](sidon-distinct-endpoints.md) hold at $a_{\rm cap}=0$ in every fixed number of adjacent bands at $y=(\log N)^k$ for fixed $k>1$ by choosing $K$ large enough. The sample of size $\lceil y^2\rceil$ in §6 of the quartic note can also be taken from this thinned set. The small-prime interval can reach $c\sqrt{\log N\log\log N}\log\log N$ or $c\log N\log\log N$ respectively, with an absolute sufficiently small $c>0$.

## 2. Coupling to the full input set

Choose independently one side of each nonzero pair $\{r,-r\}$ modulo $q^2$ for every tested $q$. On an input $x$ put $W_q(x)=2$ if its output has a chosen label, $0$ for the other label and **one** if its label is zero. Set $W(x)=\prod W_q(x)$. The value at zero ensures a mean-one process on all input primes. On $S$ that case never arises, and $W/2^\ell$ is exactly the indicator of surviving.

For any inputs $x,x'$,
$$
 \mathbb E W(x)=1,\qquad
 \mathbb E W(x)W(x')=\prod_{q\le z,\ q\ {\rm odd}}(1+K_q(x,x')),
$$
where
$$
 K_q=1_{F_a(x)\equiv F_a(x')\bmod q^2}
       -1_{F_a(x)\equiv-F_a(x')\bmod q^2}.
$$
This includes the cases where one or both labels are zero. For products $d$ of distinct tested primes put $K_d=\prod_{q\mid d}K_q$, including $K_1=1$.

## 3. Uniform control of the expanded kernel

Among units $x,x'$ modulo $q^2$ there are $\le24q^2$ ordered pairs with $K_q\ne0$. Indeed either target for $x$ has the form
$$
 (x^2-2a)^2\equiv 2a^2\pm F_a(x')\bmod q^2.
$$
For each sign the right side is a nonzero polynomial of degree four modulo $q$ because the leading coefficient is $\pm1$. Unless it vanishes modulo $q$, there are at most four unit solutions for $x$ by twice taking square roots. The remaining at most $4q$ choices of $x'$ modulo $q^2$ give at most $2q$ solutions each. Summing both signs proves the count uniformly in the parameter.

Let $\mathbb E_{\rm in}$ denote the uniform average over two independent inputs from $\mathcal X$. We claim that for every fixed $A>0$ one may take $D=(\log X)^{C_A}$ with $C_A$ sufficiently large that
$$
 \sum_{d>D}\mathbb E_{\rm in}|K_d|\ll_A(\log X)^{-A}. \tag{1}
$$
In this sum and below $d$ runs only over squarefree products of the tested odd primes. For $d\le X^{1/4}$, CRT gives at most $24^{\omega(d)}d^2$ pairs of unit classes modulo $d^2$. The trivial interval bound per input class and $n\gg X/\log X$ give
$$
 \mathbb E_{\rm in}|K_d|\ll (\log X)^2\,24^{\omega(d)}/d^2.
$$
The sum of $24^{\omega(d)}d^{-3/2}$ over squarefree $d$ is finite by its Euler product. This proves (1) up to $X^{1/4}$. If any larger product occurs at a pair, one of its divisors $e$ with $X^{1/8}<e\le X^{1/4}$ occurs there as well, since $z<X^{1/8}$. The sum of the probabilities for this intermediate range is $O((\log X)^2 X^{-1/16})$. At most $2^\ell\le X^{1/40}$ products occur at any pair. This bounds the entire remaining tail and proves (1).

For $d\le D$ use [Siegel–Walfisz in the form of Theorem 5.6 here](https://www.ms.uky.edu/~xsh228/MA761_FA18/riemann-zeta.pdf#page=34) for the input primes. Their distribution modulo $d^2$, conditional on $1\bmod8$ as above, is uniform on the units up to an error smaller than any fixed inverse power of $\log X$ in total variation. The same holds jointly modulo $d^2 p^2$ for $z<p\le(\log X)^K$, with a uniform error since all moduli including 8 are bounded by a fixed power of $\log X$. The two residues at $d^2$ and $p^2$ are independent in the comparison distribution.

In particular
$$
 \mathbb E\left(n^{-1}\sum_{x\in\mathcal X}W(x)\right)^2\ll1. \tag{2}
$$
Indeed expand by $K_d$, use (1), and for $d\le D$ use the unit-class estimate with local factors at most $24q^2/\varphi(q^2)^2=O(q^{-2})$. The errors of comparison remain negligible after summing at most $D$ terms.

## 4. Centered classes and selection

For a unit class $b\bmod p^2$ with $p$ in the asserted range put $h(x)=1_{x\equiv b\bmod p^2}-1/\varphi(p^2)$. Uniformly for all these classes,
$$
 \mathbb E\left(n^{-1}\sum_{x\in\mathcal X} h(x) W(x)\right)^2
 \ll_{A,K} (\log X)^{-A} . \tag{3}
$$
The same expansion applies, and the large-$d$ estimate is unchanged since $|h|\le1$. For each $d\le D$ the comparison average of $h(x)h(x')K_d(x,x')$ is exactly zero by the independence just noted. Use the prime progression estimate with errors smaller than $(\log X)^{-A}/D$.

There are at most $(\log X)^{3K}$ such tests. Chebyshev and a union bound, using $A>7K+2$, show that with probability $1-o(1)$ every centered average is bounded by $(\log X)^{-2K}$. The inputs exceed the tested primes, so nonunit classes never occur. By (2) and the mean of $W$, the normalized sum over $S$ with denominator $n$ has a positive first moment bounded away from zero and bounded second moment. By Cauchy–Schwarz it exceeds a fixed positive constant with probability bounded below. Simultaneously we may bound the normalized sum over $\mathcal X$ above by a large constant, since its expectation is one. Fix an orientation realizing these events and (3)'s indicated deviations. The input class bound follows by positivity, since the survivors in $S$ have weight $2^\ell$ and $|S'|\asymp n2^{-\ell}$.

The derivative and nonsingular lifting argument of [§6 of the quartic note](sidon-quartic-obstruction.md) now gives the last assertion. In particular for the smaller parameter the large shared surviving set on the nonsplitting bands persists even after imposing the full initial prime interval, all true double conditions, and private factors on all pair sums. This still leaves the split primes in the intermediate range untreated.

