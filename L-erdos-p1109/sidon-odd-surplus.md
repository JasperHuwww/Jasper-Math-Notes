# An odd-prime surplus on every subpopulation

Local correction strengthening several earlier statements on #1109. The independent collaboration thread observed that retaining the full valuation of the differences at two eliminates the dyadic loss. All sums here include doubles. Set $L=\log(2N)$.

## 1. The source of a uniform surplus

Let $A\subseteq [1,N]$ have squarefree sums, and take any $m\ge 2$ of its elements. They are odd since $4\nmid 2x$, and all lie in a single residue class mod four since two different odd classes would have a sum divisible by four. Thus for $x<z$,
$$
 v_2(x+z)=1,\qquad v_2(z-x)\ge2.
$$
Write $S_p,D_p$ for the numbers of unordered distinct pairs with sum or difference divisible by $p$. For odd $p$ the sum contributes its exact indicator and the difference valuation dominates its indicator. Therefore
$$
 \sum_{p\ \mathrm{odd}}(S_p-D_p)\log p
 \ \ge\sum_{x<z}\left(\log\frac{x+z}{z-x}
                      +(v_2(z-x)-1)\log 2\right)
 \ \ge {m\choose2}\log 2.                                         \tag{1}
$$
This strengthens the global application of [private primes, (3)](sidon-private-primes.md). The earlier $\log 3$ bound remains valid and slightly larger on a dyadic block. In (1) the valuation of the differences is used **before** replacing the odd-prime valuations by indicators. Discarding all powers first would miss the gain.

For example, (1) also gives the stronger uniform lower bound $(2-o(1)){m\choose2}\log 2$ as $m\to\infty$. Indeed the pairs coinciding mod $2^h$ for $h\ge3$ contribute at least $m^2/(2\cdot2^{h-2})-m/2$ each level by Cauchy, using the single class mod four. Sum to $\lfloor\log_2 m\rfloor$ and include the first guaranteed level. We will use the additional odd-prime terms to locate the actual witnesses.

For each odd $p$ and each $h\ge2$ the support modulo $p^h$ has size at most $p^{h-2}(p^2-1)/2$ by antipodal exclusion at $p^2$. Thus at least
$$
      m^2/(p^{h-2}(p^2-1))-m/2
$$
unordered distinct pairs coincide modulo $p^h$. These pairs supply the excess in the odd valuations of the differences over the first powers. In fact (1) before the first inequality has an additional term on its right equal to the sum of **all** these higher coincidence counts times $\log p$. This uses the exact odd valuations of the squarefree sums. Taking any fixed truncations, passing to the lower limit as $m\to\infty$ and then increasing the truncations gives the lower coefficient of $\binom m2$
$$
    2\log 2 + \sum_{p\ \mathrm{odd}}\frac{2p\log p}{(p-1)(p^2-1)} .
$$
For the present proof it suffices to keep $p=2,3,5,7$ and $2\le h\le 10$. The resulting coefficient before the $O(1/m)$ loss is
$$
  \sum_{h=2}^{10}\left(2^{2-h}\log 2+
     \sum_{p=3,5,7}\frac{2\log p}{p^{h-2}(p^2-1)}\right)>2.056.
$$
This last inequality also follows with the first 32 positive terms of $\log p=2\sum_{j\ge0}((p-1)/(p+1))^{2j+1}/(2j+1)$. In particular the odd surplus is at least $2.05\binom m2$ for all sufficiently large $m$.

## 2. A direct rank bound for switches on different vertices

For some absolute $c,C>0$ the binary rank of the prime valuation parities of
$$
          (x+z)(x+c')(u+z)(u+c')
$$
on the primes above $2.04m$, over **four distinct** vertices in the subpopulation, is at least $c m/L$ if $m\ge C L$. Here $c'$ denotes a vertex.

For an odd prime the zero class contributes zero to $S_p-D_p$. Each pair of opposite nonzero classes of sizes $a,b$ contributes $(a+b-(a-b)^2)/2\le\min(a,b)$. Match that many pairs in the sense of taking the smaller class size, with weight $\log p$ per matched pair. Each vertex occurs at most once per prime. Primes at most $2.04m$ cost at most $(m/2)\sum_{p\le 2.04m}\log p=(2.04+o(1))m^2/2$ by the prime number theorem. The improved surplus in §1 leaves a fixed positive margin. The remaining matched pairs have total weight $\gg m^2$.

Some $z$ has incident weight $\gg m$. Fix any $c',u$ distinct from each other and $z$. Discard the at most two rows $x\in\{c',u\}$ at cost $\le2L$. Every remaining incident mark divides $x+z$ exactly once. If it does not occur in the rectangle parity vector then it divides $(c'-z)(u+z)(u+c')$. All marks at $z$ are distinct. If a binary basis for the resulting row vectors has size $r$, every prime occurring in any row occurs in one of those basis rows. The product of their rectangle labels and the three fixed factors therefore contains all remaining marks. Its log absolute value is at most $(4r+3)L$, proving the claim by enlarging $C$. This applies on every remaining population, including one obtained by deleting vertices used in earlier switches. The primes are actual divisors and need not be in any predetermined short band.

## 3. Other consequences with no dyadic partition

The identical lower bound input is the only use of a dyadic interval in the proofs below. Use (1) in place of its dyadic analogue, decreasing constants in the prime cutoffs and increasing absolute size thresholds as needed.

* [Prime witnesses](sidon-private-primes.md) give $\lfloor c\sqrt{M/L}\rfloor$ vertices with $\gg t(t-1)/L$ private pairs for $M\ge CL$, where $t$ is the chosen number of vertices. For the latter conclusion to ensure at least one pair take $t\ge2$.
* [The weighted walk rank and cancellation proof](sidon-walk-rank.md) uses $m=M$ throughout. The sign estimates requiring a quadratic GRH input keep that hypothesis.
* [The common-anchor argument](sidon-weighted-anchors.md) for each fixed $b\ge1$ uses $M\ge C_b L^b$, $M/L^b$ in the first estimate and $\sqrt{M/L^b}$ for full privacy, up to constants depending on $b$. Its comparison options in §§6–7 use the same substitution. All marks there exceed $c_0 M$.

These statements are about true squarefree sums. Half occupancy alone gives neither the common odd class nor the odd-prime valuation identity.
