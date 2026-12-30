# Many growing prime slots in one small band

Local proof, 2026-12-27. This is a version of [the three-prime argument](upper-eight-eleven.md) for a band of polylogarithmic primes. It supplies a bound for common survivors of a sample taken from an actual integer set. It does not by itself prove a polylogarithmic bound for the set. A separate p1109 audit session independently obtained the same half-occupancy exponent by expanding elementary symmetric polynomials. Here a partition into groups avoids factorial losses. Keeping the original denominator even at imprimitive labels and using the divisibility of the signed integer handles every degree uniformly.

## 1. Weighted bound

Let $y\ge6$ and choose $r$ disjoint groups of $m\ge1$ primes each, all in $(y/2,y]$. At each prime choose a nonempty proper residue set $R_p$ modulo $p^2$ of density $\lambda_p\le v\le1$ and a sign $\epsilon_p\in\{1,-1\}$. Define
$$
 f_p(n)=\epsilon_p(1_{R_p}(n)-\lambda_p),\quad
 G_i(n)=\sum_{p\text{ in group }i} f_p(n),\qquad
 X=y^2(mv^2)^{1/3}.
$$
For any $S\subseteq[1,N]$ on which $|G_i(n)|\ge mw$ for every $i$, with $w>0$, one has for an absolute $C$
$$
 \boxed{|S|(mw)^{2r}\le C^r\big[N(mv)^r+y^2X^{2r}\big].} \tag{1}
$$
This is particularly useful both for occupation of few classes and for avoidance of a sparse collection of classes. The $m v$ in the first term, including when $v$ tends to zero, is important in the latter case.

Write $c_p(a)$ for the local normalized Fourier coefficients with $1\le a<p^2$. Then $c_p(0)=0$ and
$$
 |c_p(a)|\le v,\qquad
 \sum_{a\ne0}|c_p(a)|^2=\lambda_p(1-\lambda_p)\le v,\qquad
 \sum_{a\ne0}|c_p(a)|^3\le v^2. \tag{2}
$$
Moreover
$$
 f_p^2=\lambda_p(1-\lambda_p)+\epsilon_p(1-2\lambda_p)f_p. \tag{3}
$$
Use the triangular kernel $K(t)=(1-2N\|t\|)_+$ as in [the main proof §2](upper-eight-eleven.md). It suffices to bound the nonnegative average
$\sum_{n\in\mathbb Z}\widehat K(n)\prod_i G_i(n)^2$,
since $\widehat K(n)\ge 2/(\pi^2N)$ on $[1,N]$.

By (3) the expansion in each group has three types of terms: a constant of magnitude at most $mv$, one labelled prime times a scalar of modulus at most one, or an ordered pair of distinct labelled primes. Thus, for any fixed assignment of types to groups, the $n_0$ nonconstant slots have mutually distinct prime bases. Each slot ranges over one specified group. We use $n_0$ rather than $n$ for the number of slots. The only all-constant contribution is at most $(mv)^r$.

## 2. Completion bound with shortened denominators

For a fixed nonempty slot pattern put $l=n_0$. The kernel sees only terms with frequencies satisfying
$$
 \left\|\sum_{\alpha=1}^l a_\alpha/p_\alpha^2\right\|\le1/(2N).
$$
The sum cannot be an integer: after multiplication by $L=\prod_\alpha p_\alpha^2$, reduction modulo any $p_\alpha^2$ detects a nonzero label multiplied by a unit. The centered integer $\Delta$ is therefore nonzero and
$$
 |\Delta|\le y^{2l}/(2N),\qquad
 \Delta\equiv a_\alpha\prod_{\beta\ne\alpha}p_\beta^2\bmod p_\alpha^2. \tag{4}
$$
Take $j=\lfloor l/3\rfloor$. Freeze any $j$ specified slots, including their primes and labels. Among them let $u$ labels be divisible by their own prime. Then $\Delta$ must be divisible by the product of those $u$ distinct primes. This leaves at most $(2/y)^u y^{2l}/N$ nonzero signed candidates.

For a fixed such $\Delta$, let $b$ be the product of the $l-j$ unfrozen primes. At each frozen unit label (4) fixes $b^2$ modulo the prime square. At a frozen imprimitive label first divide by that prime. This fixes $b^2$ modulo the prime. All the right sides have to be units, because all primes are distinct. At most two roots are possible at each of these odd prime powers. Consequently $b$ lies in at most $2^j$ residue classes modulo a product of size at least $(y/2)^{2j-u}$. Since $1\le b\le y^{l-j}$, the number of products is
$$
 \le 2^j\left(1+{y^{l-j}\over (y/2)^{2j-u}}\right)
 \le C_0^l y^{l-3j+u}.
$$
Each product gives at most $2^r$ ordered lists, because its prime factors determine their own groups and there are at most two slots per group. Equation (4) uniquely determines all remaining numerators, whether primitive or not. This argument also applies with $j=0$ via the empty product. Multiplying the counts cancels the loss $y^u$, giving at most
$$
 C_1^r\, y^{l-3j}\,{y^{2l}\over N}
$$
completions of any frozen labels. There is no factorial factor and no independence assumption on the actual residues. The nonzero restriction on $\Delta$ is essential for the cancellation.

## 3. Paying for the labels

For $z_\alpha=|c_{p_\alpha}(a_\alpha)|$ we have
$$
 \prod_\alpha z_\alpha
 \le v^{l-3j}\binom lj^{-1}
        \sum_{|J|=j}\prod_{\alpha\in J} z_\alpha^3 .
$$
Indeed the geometric mean of the products on the right is $(\prod z_\alpha)^{3j/l}$ and $z_\alpha\le v$. Sum first over the completions, then pay the frozen slots by (2). The total for the nonconstant slots of this pattern is at most
$$
 {C_1^r y^2\over N}\,y^{2l}v^{l-3j}(mv^2)^j
 \le {C_1^r y^2\over N}X^l
$$
since $v^3\le mv^2$. Also $X\ge1$ and $X^2\ge mv$: indeed $v\ge y^{-2}$ from nonempty residue sets and $m\le y$. Including the constant groups gives at most $C_1^r y^2 X^{2r}/N$ per nonconstant pattern. There are at most $3^r$ patterns. The triangular average bound proves (1).

## 4. Polylogarithmic bands

Let $L=\log N$, $y=L^k$ for fixed $k>1$ and $\gamma=1-1/k$. Use any fixed positive proportion of the primes in $(y/2,y]$. With $r\asymp L/\log y$ one may take $m\asymp y/L=y^\gamma$ by the prime number theorem. Suppose $v\asymp y^{-a}$ for $0\le a\le2$. Put
$$
 d=4-(\gamma+a)/3,\qquad
 r=\lfloor L/(d\log y)\rfloor .
$$
Then $X^2/(mv)=y^4(v/m)^{1/3}\asymp y^d$. Thus (1) gives
$$
 |S|\le N\big(C_2 v/(mw^2)\big)^r y^2 ,
 \tag{5}
$$
with $C_2$ depending on the fixed parameters. In particular:

* If $S$ occupies at most $y^{-a}$ of the classes at each chosen prime and the density cap is at most $1/2$, use $R_p$ equal to the occupied set, $w=1/2$, $v$ equal to the cap. The same calculation with a constant multiple in the cap gives
$$
 |S|\le N^{1-3(\gamma+a)/(12-\gamma-a)+o(1)}.
$$
For half occupancy take $a=0,v=1/2$. The upper exponent becomes $(8k+4)/(11k+1)$.
* If $S$ avoids at least a fixed multiple of $y^{-a}$ of all classes at each prime, with $0\le a<\gamma$, choose subsets of the forbidden residues with density between $v/2$ and $v$ for a suitable $v\asymp y^{-a}$ and use $w=v/2$. Then
$$
 \boxed{|S|\le N^{1-3(\gamma-a)/(12-\gamma-a)+o(1)}.} \tag{6}
$$
The witnesses may be unrelated across primes. Only $S$ itself must be common.
* At the boundary, suppose the forbidden density is at least $c y^{-\gamma} g(N)$ with $g\to\infty$ and $\log g=o(\log y)$. Put $v$ a suitable fixed multiple of $y^{-\gamma}g$ and $w=v/2$. Take
$$
 r=\left\lfloor {L\over (4-2\gamma/3)\log y+(\log g)/3+C_3}\right\rfloor
$$
for a sufficiently large fixed $C_3$. Then $(X^2/(mv))^r\le N$ and $mv\asymp g$. Thus
$$
 \boxed{|S|\le N\exp\left[-\left({1\over 4-2\gamma/3}-o(1)\right)
                {L\log g\over\log y}\right].} \tag{7}
$$
In particular this applies with $g=\log y$ at the sample scale of [Stage IV](PLAN-spectrum-codex.md).

The bounds are uniform over choices of the residue sets; they can be applied after seeing a sample. At fixed $k$ the saving in (7) is subpower and the remaining number of candidates may be enormous relative to $y^2$. Bounds (5)–(7) alone do not contradict a Sidon counterexample.

## 5. Bounded weights and a robust deviation bound

Inequality (1) also holds when $f_p=\epsilon_p(g_p-\lambda_p)$, with $0\le g_p\le1$ any function on the square of that prime and $\lambda_p$ its mean, provided $\lambda_p\le v$ and $v\ge y^{-2}$. Indeed (2) follows from $g_p^2\le g_p$. In place of (3), a same-prime pair has constant coefficient at most $v$, and the nonconstant coefficients of $f_p^2$ have maximum at most $v$ and squared sum at most $\mathbb E f_p^4\le v$. Thus they satisfy (2) in the singleton slots. All projection and completion bounds are unchanged.

Suppose $P\asymp y/\log y$ usable primes and $c y^{-a}\le\lambda_p\le C y^{-a}$ with fixed $0\le a<\gamma$. Then, with sufficiently small fixed $\epsilon>0$,
$$
 \#\left\{x\le N:\sum_p g_p(x)\le \epsilon P y^{-a}\right\}
 \le N^{1-3(\gamma-a)/(12-\gamma-a)+o(1)} . \tag{8}
$$
Here and below candidates $x$ are positive integers. To see this, randomly permute the primes and use $r$ consecutive groups of size $\lfloor P/r\rfloor$ as in §4. For fixed $x$ with the displayed property, the moment generating function at 1 of the sum in each group is at most
$$
 \left(1+(e-1)P^{-1}\sum_p g_p(x)\right)^m\le
 \exp((e-1)m\epsilon y^{-a}).
$$
Indeed $e^z\le1+(e-1)z$ for $0\le z\le1$, and the mean product of $m$ distinct nonnegative entries is at most the $m$th power of their mean. The last fact follows by maximizing the elementary symmetric polynomial at fixed sum: averaging any unequal pair never decreases it, and among maximizers one of minimum sum of squares is therefore constant. Markov's inequality and a union bound show that with probability $1-o(1)$ every group has sum below $(c/2)m y^{-a}$, since $m y^{-a}\gg y^{\gamma-a}\gg\log r$. Consequently one partition works for at least half the exceptional candidates. Apply (1) to these candidates with $w=(c/2)y^{-a}$ and $v=\min(1,Cy^{-a})$. This proves (8).

The same argument for a fixed positive average of centered tests, with $w$ a fixed constant and local mean at most $v\asymp y^{-a}$, preserves the occupancy exponent in §4. One may apply the exponential estimate to $1-g_p$ when the average of $g_p$ is close enough to one, or use a sufficiently small positive exponential parameter for any fixed gap from the mean.

