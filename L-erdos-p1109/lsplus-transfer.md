# An arithmetic transfer for LS₊ via the variance of square divisors

Local proof draft, 2026-12-27. Self-audit only. Depends on §§1–2 and (5) of [the finite lifting lemma](lsplus-fibres.md). All counting and Fourier estimates below are derived here.

**Theorem II.** For fixed $1\le s<2$ and $0\le r\le(\log N)^{s+o(1)}$,
$$
\operatorname{LS}_+^r(G_N)\ \ge\ N^{(2/5)(2-s)-o(1)}.
$$
This strengthens I. In particular at $r=\lfloor\log N\rfloor$ the exponent is $2/5$ up to a vanishing loss. The proof has no distributional assumptions.

## 1. Product counts modulo a square

Write $m=d^2$ with $d$ odd, $d\le\sqrt N$. The following energy bound is uniform for $1\le B,T\le 4N$. Let $\mathcal B$ be any set of integers in $[1,2B]$ coprime to $d$. For $\sigma=\pm1$,
$$
\#\{ b_1^{2\sigma}z_1\equiv b_2^{2\sigma}z_2\bmod m:
     b_i\in\mathcal B,\ 1\le |z_i|\le T\}
\ \le\ N^{o(1)}BT(1+B/d)(1+T/d). \tag{1}
$$
Inverses are taken in the unit group. For $d=1$ the result follows at once by counting all quadruples.

**Proof.** Group by $g=\gcd(z_1,m)=\gcd(z_2,m)$. For $g\mid m$, divide by $g$ and work in the unit group modulo $n=m/g$, with $z'_i=z_i/g$ of size at most $T/g$. When $n=1$ use the trivial group. For two lists $X,Y$ in an abelian group, the number of $x_1 y_1=x_2 y_2$ is at most $\sqrt{E(X)E(Y)}$ by Cauchy–Schwarz on ratios. Here $E(X)$ counts $x_1 x_2=x_3 x_4$ with list multiplicity.

For $X$ the list of $b^{2\sigma}$ modulo $n$, any first two factors force $b_3 b_4$ into at most $2^{\omega(n)}$ classes: a unit square has at most two roots per odd prime power since an odd prime cannot divide both the sum and the difference of two unit roots of the same square modulo that prime. CRT completes the count. Each possible integer product has at most $N^{o(1)}$ representations by the elementary divisor bound in §4 of the companion note. Hence
$$
E(X)\le N^{o(1)} B^2(1+B^2/n),\qquad
E(Y)\le N^{o(1)}(T/g)^2(1+(T/g)^2/n)
$$
for $Y$ the signed list of $z'$ (the sign choices cost a constant). After taking the square root the contribution per $g$ is at most
$$
N^{o(1)}{BT\over g}(1+B\sqrt g/d)(1+T/(d\sqrt g))
\le N^{o(1)}BT(1+B/d)(1+T/d).
$$
There are at most $\tau(m)=N^{o(1)}$ choices of $g$. This proves (1), including nonunit $z_i$. $\square$

## 2. A variance estimate with no loss from a long second variable

For an integer $1\le V\le 2N$ define
$$
F(c)=\#\{(b,v):b\in\mathcal B,\ 1\le v\le V,\ b^2v\equiv c\bmod m\},
\qquad \bar F=|\mathcal B|V/m.
$$
Then
$$
\sum_{c\bmod m}|F(c)-\bar F|^2
  \le N^{o(1)}BV(1+B/d). \tag{2}
$$

For $V\le d$ use (1) with $T=V$, $\sigma=+1$ to bound the uncentred second moment. For $V>d$ and $m>1$ let $e_m(u)=\exp(2\pi i u/m)$ and $S(h)=\sum_{v=1}^V e_m(-hv)$. Orthogonality gives
$$
F(c)-\bar F=m^{-1}\sum_{h\ne0\bmod m} S(h)\sum_{b\in\mathcal B} e_m(h b^{-2} c).
$$
Choose representatives $0<|h|\le(m-1)/2$. On a dyadic block $T/2<|h|\le T$, $|S(h)|\ll\min(V,m/T)$ by geometric summation. The squared $\ell^2$ norm over $c$ of this block including the $1/m$ factor is bounded by (1) with $\sigma=-1$ times $\min(V,m/T)^2/m$ up to an absolute constant. Indeed only $h_1b_1^{-2}=h_2b_2^{-2}\bmod m$ survives summing over $c$. The factor
$$
{T\over m}\min(V,m/T)^2(1+T/d)
 \ \ll\ V
$$
follows by using $\min(V,m/T)^2\le Vm/T$ on the first term and $\le(m/T)^2$ on the second, since $m/d=d<V$. Cauchy–Schwarz over $O(\log N)$ blocks costs at most a power of $\log N$. For $m=1$ the variance is zero. $\square$

## 3. Simultaneous pruning from (2)

Use the integer vertex set $W$ of §3 in the companion note. Set
$$
X=N^{3/5},\quad H=N/X=N^{2/5}.
$$
At $q\le H$ we will keep all supports $t\le X/q$ in the diagonal estimate. A higher active $t=ab$ with witness $j\ne i$ satisfies, for $d=qa$,
$$
d^2\mid i-j,\qquad b^2\mid i+j,\qquad (b,d)=1,\qquad b>X/d. \tag{3}
$$
Thus $d\le\sqrt N$ and $n=i+j=b^2v\le2N$ satisfies $n\equiv 2i\bmod d^2$. A fixed $i,d,b,v$ determines $j$ and also $t$ at fixed $q$. The crucial simplification is that the bad set can be chosen **once for $d$**, independently of the decomposition $d=qa$.

For $d\le H$, split $b>X/d$ into intervals $B<b\le 2B$ with $B=2^\ell X/d$, $\ell\ge0$. Use (2) with the coprime $b$ in this interval and $V=\lfloor 2N/B^2\rfloor$, discarding empty ranges. The mean is $\ll N/(Bd^2)\le N/(Xd)\ll X/d$. For fixed $\varepsilon>0$ remove vertices $i$ where, for some such $d,B$, the absolute deviation at $c=2i\bmod d^2$ exceeds $N^\varepsilon X/d$. Since $d$ is odd and $d^2\le N$, a residue occurs at most $2N/d^2$ times. The fraction removed, measured relative to $N$, is bounded by
$$
{N^{-2\varepsilon+o(1)}\over X^2}
\sum_{d\le H}\sum_B (N/B+N/d)
\ \ll\ N^{-2\varepsilon+o(1)}
\left({NH^2\over X^3}+{N\over X^2}\right)=o(1). \tag{4}
$$
Here $\sum_B 1/B\le 2d/X$ and the number of blocks is logarithmic. The exponent balance is $NH^2=X^3$. For retained $i$ each $d\le H$ therefore contributes $O(N^\varepsilon(X/d)\log N)$ possibilities in (3).

For $H<d\le\sqrt N$, there are at most $2N/d^2$ choices for the different vertex $j$ in (3). For each $j$, the possible $b$ number at most $\tau(i+j)=N^{o(1)}$. This gives $\le N^{o(1)} X/d$ because $d>H$. Summing the two bounds over multiples $d=qa$ costs only a harmonic factor. Together with the low supports,
$$
A_q(i)\le N^{\varepsilon+o(1)} X/q
\quad(q\le H)
$$
on the common retained set, which has size $\gg N$. There is no need to change $i$ during the union bound or to control all classes with no deletion.

By (5) in the companion note the missing equality cost is $T_q\ll X/q$. Now $X/q\le X H^{s-1}/q^s$. Apply (4) of that note with the additional fixed loss $\varepsilon$ and then let $\varepsilon\downarrow0$. This gives
$$
\operatorname{LS}_+^r(G_N)\ge {N^{1-o(1)}\over X H^{s-1}}=N^{(2/5)(2-s)-o(1)}.\qquad\square
$$

## 4. Where the half exponent would enter

For general $X=N^\gamma$, $1/2\le\gamma\le 3/5$, put $H=N/X$. The same proof reduces the half-exponent target to bounding the fraction of vertices where some block $F(2i)$ exceeds $N^\varepsilon X/d$, at $\gamma=1/2$, for every fixed $\varepsilon>0$. More precisely, it suffices that $N^{1-o(1)}$ vertices avoid the union. A centred moment estimate of *every fixed even order* with a square-root saving in the block mean would suffice. Such an estimate has not been used in Theorem II. At $\gamma=1/2$ the contribution of an individual scale of $d$ can be much larger than its mean at a few residues. The union over $d$ is essential. The next estimates should target simultaneous large deviations or a way of paying for a bad fibre only when it is actually visited.


### 4.1. A smaller large-deviation problem

Fix $X=H=\sqrt N$, $L_d=\sqrt N/d$. In this subsection $d$ is odd squarefree and at most $\sqrt N$. Put $B=2^\ell L_d$ with integer $\ell\ge0$, use the full coprime interval $(B,2B]$ and $V=\lfloor 2N/B^2\rfloor$ in $F=F_{d,B}$. Ignore empty blocks. Then $\bar F\ll L_d$.

The following regions already work at the half exponent.

1. For $d\le N^{1/4}$, (4) restricted to this range bounds the removed fraction by
   $N^{-2\varepsilon+o(1)}((N^{1/4})^2/\sqrt N+1)=o(1)$.
2. For $B\ge d$ at any $d$, the same argument gives at most $N^{-2\varepsilon+o(1)}$, since $N/B+N/d\le 2N/d$.
3. For $B<d$ and $V\le L_d$, no removal is needed. Given $i\in W$, $c=2i\bmod d^2$ satisfies $g=\gcd(c,d^2)\mid d$ since $i$ is squarefree. Each $v$ counted must have $\gcd(v,d^2)=g$. Then $b^2$ is prescribed in the unit group modulo $d^2/g\ge d$. The odd prime power root count in §1 gives at most $N^{o(1)}$ possible $b$ per $v$ in this interval.
4. For $B\le L_d N^{\varepsilon/2}$ the block count is $O(B)$ since $V\le 2d^2$ and $b$ is a unit. Also for $d\ge\sqrt N N^{-\varepsilon/2}$, there are $O(L_d^2)$ possible integers $b^2v\le8N$ in the required class, each with $N^{o(1)}$ representations.

Consequently it is enough for each fixed small $\varepsilon>0$ to show
$$
\#\{i\in W:\ \exists (d,B)\in\mathcal R_\varepsilon,\quad F_{d,B}(2i)>N^\varepsilon L_d\}=o(N), \tag{5}
$$
where
$$
\mathcal R_\varepsilon=\{N^{1/4}<d<\sqrt N\, N^{-\varepsilon/2},\
   L_d N^{\varepsilon/2}< B<d,\quad V>L_d\}.
$$
Under (5), §3 gives $A_q(i)\le N^{\varepsilon+o(1)}\sqrt N/q$ simultaneously for a positive density set and all $q\le H$. Formula (4) of the finite lift then gives the half exponent for $r\le\log N$ after sending $\varepsilon$ to zero. This condition is sufficient. Its failure alone would not rule out more adaptive lifts.

One explicit **unproved** sufficient input for (5) is the family of bounds, for arbitrarily large fixed integers $j$,
$$
\sum_{\substack{c\bmod d^2\\(c,d^2)\mid d}}
 |F_{d,B}(c)-\bar F|^{2j}\ \le\ N^{o_j(1)} d^2 L_d^j \tag{6}
$$
uniformly on the remaining blocks. Here $(c,d^2)$ denotes a gcd. For $j=1$ this follows from (2) since $B<d$ and $N/B\le d^2 L_d$. If (6) holds, the excluded fraction is at most
$N^{1/2-2j\varepsilon+o_j(1)}$
by using the same residue multiplicity bound as before, $\bar F\ll L_d$, $L_d\ge1$ and at most $O(\sqrt N\log N)$ blocks. Taking $j>1/(4\varepsilon)$ suffices. In fact (5) needs only control of the **union**, and (6) may overcharge a small exceptional residue set.

