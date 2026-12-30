# Exact first residues below the local energy threshold

Local proof, 2026-12-27. The argument applies to the positive support of an energy optimizer. It does not imply the same congruences for the entire original set.

## 1. Point masses in a prime quotient

Take the setting of [Freiman information, §1](freiman-information.md), including the exact four-linear inequality (1), with $\beta\to0$, $\alpha=(3-\beta)/4$, and positive support $B$. Fix $\epsilon>0$. There exist $p_0(\epsilon)$ and $\beta_0(\epsilon)>0$ with the following property. For any prime $p\ge p_0(\epsilon)$, $0<\beta<\beta_0(\epsilon)$, and any map from $B$ to $\mathbb Z/p$ preserving all additive quadruples, either the map is **constant on all of $B$**, or its largest atom under $\mu$ is below $\epsilon$.

Let $\eta$ be the image law and $m$ its largest atom. A nonconstant map satisfies $m<7/10$ by the slot count $4m\le 2+2m^{4\alpha}$ as in [§4 there](freiman-information.md). Suppose $m\ge\epsilon$ along a counterexample sequence with $p\to\infty$ and $\beta\to0$. For a largest atom $b$, the same argument with four indicators gives
$$
 m^\beta\le T_b=\sum_{b+x=y+z}(\eta(x)\eta(y)\eta(z))^{2/3}\le1.
$$
Thus $T_b\to1$. On this equation the three pair-product measures are probabilities. Just as for the integers, near equality in their geometric-mean bound forces their pairwise affinities to tend to one. In particular
$$
 \mathbb E_{x\sim\eta}\mathrm{TV}(\eta,R_{b+x}\eta)=o(1),
 \qquad
 \mathbb E_{x,x'\sim\eta}\mathrm{TV}(\eta,\tau_{x-x'}\eta)=o(1),
$$
where $R_s$ is reflection $y\mapsto s-y$ and $\tau$ denotes translation. Since $\Pr(x\ne x')\ge 1-m>3/10$, some nonzero shift $h$ has total variation error $o(1)$. For every fixed $J$ the atoms at $b,b+h,\ldots,b+Jh$ have mass at least $\epsilon-o(1)$ by the triangle inequality. These atoms are distinct once $p>J$. Taking $J>1/\epsilon$ is impossible.

For a fixed small prime the identical argument allows a nonconstant image tending to uniform. The large-prime qualification cannot simply be dropped.

## 2. A forced progression

Suppose now that $A$ has half occupancy modulo every odd prime square, as holds for squarefree sums. Let $\delta_0$ be the small fixed cap in [the local threshold theorem, (9)](sharp-slicing-next-term.md). For large primes use its transition $\beta_{\rm loc}(p)$ **with the half-support hypothesis**, with the cap fixed to $\delta_0$. For all sufficiently small $\beta$,
$$
 p\ge p_0,\quad\beta<\beta_{\rm loc}(p)
 \quad\Longrightarrow\quad B\text{ is contained in one residue modulo }p .
 \tag{1}
$$
Indeed, otherwise §1 gives cap $\le\delta_0$ for the law on first residues. The actual optimizer projected modulo $p^2$ satisfies $1\le\mathcal E(\sigma^\alpha)$ by the four-linear inequality. This contradicts the definition of the transition. The strict comparison is needed.

Write $w=c_* /(2\beta)$ with $c_*=\log(3\sqrt3/4)$. An absolute $c>0$ exists such that for every sufficiently small $\beta$, (1) holds simultaneously for
$$
 p_0\le p\le Y_\beta=c\,e^w(\log w)^{1/4}. \tag{2}
$$
To check the inversion, (9) gives $\beta_{\rm loc}(p)\ge c_* /(2u-\tfrac12\log\log u+K)$ for a fixed sufficiently large $K$, $u=\log p$ sufficiently large. The denominator is eventually increasing, and at $u=w+\tfrac14\log\log w+\log c$ it equals $2w+2\log c+K+o(1)$. Choose $2\log c+K<0$. Enlarge $p_0$ to include the starting cutoff.

Let $D_B$ be the gcd of the nonzero integer differences of $B$, for $|B|\ge2$. Then
$$
  \prod_{p_0\le p\le Y_\beta}p\mid D_B,\qquad
  \log D_B\ge (1-o(1))Y_\beta. \tag{3}
$$
This uses the prime number theorem. For genuine squarefree sums, if the single residue at one of these primes is zero then $B$ even lies in a single residue modulo $p^2$. Indeed divide the elements by $p$. Their residues modulo $p$ avoid opposite pairs, hence occupy at most half the field. A nonconstant law would have vanishing cap along any sequence $p\to\infty,\beta\to0$ by §1. The prime-field comparison in [the common-law inverse, §3](sharp-slicing-inverse.md) and Hölder give
$$
 1\le p^\beta(\kappa+o(1))^{1-\beta/3}\le\sqrt{\kappa}+o(1)<1 ,
$$
since $\beta\log p\le c_*/2+o(1)$ in (2). Increasing the absolute cutoffs covers the full range in (2).

## 3. Relation to the size problem

For any nonempty $A\subseteq[1,N]$ as in §2 and positive optimizing support $B$, write $D=\prod_{p_0\le p\le Y_\beta}p$. If $|B|\ge2$, then $D\le N$ and
$$
 |B|\ll (1+N/D)^{8/11}(\log(2N))^{36/11}.
 \tag{4}
$$
In fact the occupied progression reindexes into an interval of length $\le 1+N/D$. When this length is too short to put the three-prime band above $Y_\beta$, one can use the trivial bound for polylogarithmic lengths with an adjusted logarithmic factor as detailed below.

In the regime $Y_\beta=o(L)$, $L=\log(2N)$, the reindexed length is $N^{1-o(1)}$, so the [three-prime estimate](upper-eight-eleven.md) applies directly at primes coprime to $D$. More generally if $D\le N$ then $Y_\beta=O(L)$. Put $H=\lceil N/D\rceil$. If $\lfloor(H/\log(2H))^{1/11}\rfloor>2Y_\beta$, use that same argument. Otherwise $H\ll L^{11}\log(2H)\ll L^{12}$. Then $H^{3/11}\ll L^{36/11}$ so even the trivial bound $|B|\le H$ gives (4).

At the inverse hypothesis in [the simultaneous lift theorem](exact-lift-dimension.md), $\beta=(c_* /2+o(1))/\ell$ and $|B|=N^{8/11-o(1)}$, where $\ell=\log L$. Equations (2)–(4) require
$$
 \log D_B\ge L^{1-o(1)},\qquad \log D_B=o(L).
$$
For the upper assertion, if $D_B\ge N^\epsilon$, some divisor or the full gcd may be used. Directly reindex by $D_B$. For $N/D_B<N^{1/2}$ the trivial bound already contradicts the size of $B$. For $N/D_B\ge N^{1/2}$ omit the $O(\log N)$ prime factors of $D_B$ in the three-prime band, a negligible fraction. Estimate (1) of [the energy alternative](three-prime-energy.md), or the original three-prime calculation, gives the same exponent $8/11$ with $H=\lceil N/D_B\rceil$, a contradiction. This proves the claimed upper assertion.

Consequently, any such optimizer must satisfy
$$
 \beta=\frac{c_*}{2\ell-\tfrac12\log\log\ell}
              +\frac{\omega(1)}{\ell^2}.
$$
Indeed $Y_\beta=o(L)$ forces $w+\frac14\log\log w-\ell\to-\infty$. This statement is about the parameter of a maximizer with support of size $N^{8/11-o(1)}$. It gives no further correction to the size bound for $A$ without control of that support at a tighter parameter. In particular an optimizer can discard vertices even though the uniform test on $A$ is large.
