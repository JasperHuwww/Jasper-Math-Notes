# Moving the centre in the overlap estimates

[Provisional hand proof.] The squared deviations in [ownership overlap (2)](ownership-overlap.md) and [ownership bits §§2–3](ownership-bits.md) can be centered below their means. This gives the following price bounds, up to $o(1)$.

| Permitted line matrices | Lower bound for $C$ |
|---|---:|
| Unrestricted | $.7965$ |
| At most two of three-cycle ratio, including a single matrix | $.8043$ |
| Two of transposition ratio | $.801$ |

Thus [pair ownership (2)](pair-ownership.md) gives, with high probability in the independent uniform Latin law on the three-tag binary-projective bases,
$$
     \left(\frac{2531}{72000}-o(1)\right)N^2
       \le \min B \le
     \left(\frac{985}{27648}+o(1)\right)N^2.                        \tag{1}
$$
The upper bound is the six-bit construction. The width in $N^2$ units is below $.000474$. The stronger lower bounds in the last two rows concern restrictions on the repaired rule and are not used in (1).

## 1. Common calculation for the first two rows

Use the notation of the respective notes. Put $w=\sqrt v$, $h=37/1000$, $c=P-h$, $\gamma=5/48$. We have $\mathbb E(t-P)^2=\mathbb E(t-c)^2-h^2$. For the claimed price $3/4+\delta$ assume $v\le\delta/3$. Thus $P^2-\sum_i\alpha_i^4\ge3/64$ by the cubic estimate in ownership bits §2. It suffices to find
$$
 F-\gamma(t-c)^2\le d L,\quad L=A+Bw+Jw^2,\quad
          (\delta-3v)L+2\gamma h^2\le3/128.                        \tag{2}
$$
Indeed then $2D L\ge3/128-2\gamma h^2$. In either case the second comparison follows from
$$
       \delta A + \frac{(\delta B)^2}{4(3A-\delta J)}
                    +2\gamma h^2 < 3/128,
$$
dropping the negative higher powers of $w$ and completing the square.

**Unrestricted.** Use $\delta=.0465$ and $a=3/4+h$. Take
$$
  A=5/8-2\gamma a^2,\quad B=3/4-4\gamma a^2,\quad J=4\gamma a .
$$
Apply ownership overlap §2 at the new centre. At a corner with two failing classes, use the tangent $r=2a$ in place of $3/2$. Both signs required there remain positive. Substituting $b\le1/2+w$ gives exactly $L$. For one failing class the bound is $1-2\sqrt\gamma(a-v)$, at most $L$ since $1-2\sqrt\gamma\,a<A$ and $2\sqrt\gamma\,w<B$ on $w\le1/8$. For three failing classes take the old tangent $r=1$ at the new centre, giving at most $27/64+9w/16+5v/24-2\gamma h<A$ for $w\le1/8$. Four failing classes cost at most $3/8$ by the unpenalized product bound.

**Three-cycle ratio.** Use $\delta=.0543$ and
$$
          A=31/72-5h/18,\quad B=13/18,\quad J=5/18.
$$
This is precisely the price in ownership bits §2 with $c$ replacing $P$ in the pointwise argument. It still exceeds $3/8$. This proves (2) in both cases.

## 2. Transposition ratio

Now $h=1/20$, $c=P-h$. With $\gamma=1/8$ the pointwise bound of ownership bits §3 becomes
$$
 F-\gamma(t-c)^2\le d\max(1/2+\sqrt{3v},(1+c)/2)
                         \le d(3/5+15v/2).
$$
The last inequality uses $\sqrt{3v}\le1/10+15v/2$. It suffices to check
$$
  2(.051-3v)(3/5+15v/2)\le1/16-2v^{3/2}-v^2-h^2/2 .
$$
For $v\le .051/3$, bound $2v^{3/2}+v^2$ by $v$ and expand. This proves the claimed price. Under a fraction $\eta<1/4$ of exceptional lines, the same arguments as in ownership bits §4 give losses bounded by $(9/5)\psi(\eta)$ for the three-cycle case and $(5/6)\psi(\eta)$ for transposition. Both remain stronger than the unrestricted bound at $\eta=1/100$.

## 3. Uniform permutations on a prescribed part

The same shift improves the coefficient of [chart prices §3](chart-prices.md) to $5411/540000$. This concerns the other random law and retains all hypotheses there.

For $r\le1/2$ use $c=P-1/25$ in the pointwise inequality of chart prices §3.1. The gain over $1/2$ in expected local cost is now at least
$$
 \frac76\frac{z(P)-(5/12)(1/25)^2}{1+P-1/25}
             +\frac{(1-3P)_+}6.
$$
The same derivative comparison holds with this smaller denominator. At its minimum $P=1/3$ the value is $539/13095>.0411$. For $r\ge1/2$ use the same final polynomial of chart prices §3.2, subtracting $.0411$ in place of $35/864$. In the determinant this subtracts
$4(7r/4+2/45)(.0411-35/864)$. The same split at $y=3/20$ works, with positive remaining margin already in the first three terms for $0\le y\le3/20$.

[Exact rational checks](check_ownership_centres.py) verify the displayed comparisons. The error bars in (1) come from the earlier transfer, not numerical rounding of the constants.
