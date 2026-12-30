# A size restriction is needed for the switched-path test

Local manuscript complementing [the switching lemma](rank-four-switching.md).

## Statement [PROOF, manuscript]

In the **circle-row** orientation there are rank-four examples with
$nd/e\to1$, $d\to\infty$ and row codegrees at most two such that the
following holds. Allow a step between **any** two points marked on the
same circle, and allow changes of circle at any marked point. For any
fixed $A,C>0$, any family of nontrivial paths with different endpoints
on each path, pair multiplicity at most $CL^A$ and total steps at most
$Ce$ has size $o(e)$. The paths need not be edge-disjoint.

The point shore here is very small relative to the circle shore.
Degrees on the point shore can be large. This is a counterexample to
an unrestricted selection assertion, with $d=o(n^{1/3})$. It has no
adverse implication for the node estimate.

## 1. An elementary supply of radii

Let $X$ be a large integer, $T=\log X$, and
$r(N)=|\{z\in\mathbb Z[i]:|z|^2=N\}|$. We use

$$
 \sum_{1\le N\le X^2}r(N)^2\gg X^2T,\qquad
 \sum_{1\le N\le X^2}r(N)^3\ll X^2 T^7 .
$$

For the first inequality take $h=a+i b$ with $1\le a,b\le Y$,
$\gcd(a,b)=1$ and $\max(a,b)>Y/2$, for dyadic $2\le Y\le X/8$.
There are $\gg Y^2$ choices. The union bound for common divisors
discards at most $Y^2\sum_{j\ge2}j^{-2}<0.65Y^2$, and the smaller
square costs at most $Y^2/4$. For each such $h$ and nonzero Gaussian
integer $w$ with $|w|\le X/|h|$, count the ordered pair
$(hw,\bar h w)$. It determines $h/\bar h$, hence the primitive
first-quadrant $h$ and then $w$. Each scale contributes $\gg X^2$.

For the second inequality $r(N)\le4\tau(N)$ by unique factorization
in the Gaussian integers. For a rational prime of exponent $a$, a
split pair has $a+1$ possible allocations, while inert and ramified
factors have at most one. There are four units. Also
$(a+1)^3\le\binom{a+7}7$ by induction, so $\tau(N)^3\le\tau_8(N)$.
Count ordered octuples of product at most $X^2$ by summing the first
seven reciprocal factors and bounding the last count by division.

The second moment below $r<T^{2/5}$ is $O(X^2T^{2/5})$ by counting
all lattice points. Above $T^{10}$ it is $O(X^2 T^{-3})$ by the
third moment. Pigeonhole the remaining $O(\log T)$ dyadic bins. For
some $T^{2/5}/2\le R\le T^{10}$ there are $M$ distinct positive
integers $N\le X^2$ with $R\le r(N)<2R$ and

$$
 M R^2\gg X^2 T/\log T. \tag{1}
$$

## 2. Compress each template by a common modulus

Put $B=\lfloor T^{1/5}\rfloor$ and let $q$ be the largest power of
two at most $R/(4B)$. For large $X$ this is at least two and
$q\asymp R/B$. Each norm in (1) has at most $4q$ possible residue
pairs of its actual representations modulo $q$.

To check the last assertion for odd norm, at least one coordinate
is odd. Choose which, and fix the other coordinate in $q$ ways.
An odd number has at most four square roots modulo $2^j$. Indeed,
for two odd roots of the same residue one of their sum and difference
has 2-adic valuation one and the other is divisible by $2^{j-1}$
for $j\ge3$. The count so far is at most $8q$. To obtain $4q$,
the other coordinate must be even, leaving $q/2$ choices.
For norm twice an odd number both coordinates are odd and the same
bound follows by fixing one of them. For a norm divisible by four,
both are even. Divide both by two and reduce the modulus from $q$
to $q/2$, with no increase in the number of residue pairs. For $q=1$
the assertion is immediate. This argument counts only residues lifted
by actual equalities of integers.

Choose $B$ distinct representations from one common residue $u_N$
for each $N$. Represent the residue by coordinates in $[0,q)$.
The points $(z-u_N)/q$ of this template are integral and lie on the
circle of center $-u_N/q$ and radius $\sqrt N/q$. Their coordinates
have magnitude at most $S=\lceil X/q\rceil+2$. Crucially,

$$
 \frac{M}{S^2}\gg \frac{T}{B^2\log T}\gg\frac{T^{3/5}}{\log T}.
 \tag{2}
$$

## 3. Translations and path counts

Use all $H^2$ integer translations from $[0,H)^2$, with $H=\lceil X^{3/2}\rceil$,
for each template. The circles are distinct since the template radii
are distinct. There are $c=MH^2$ circles and $H^2\le m\le(H+2S)^2$
points. Lift to unit distances as in
[the repeated-chord construction](rank-four-repeated-chords.md),
orienting from centers and using only the $B$ marked points on each.
Then $d=B$, $e=B M H^2$, $n=m+c$, $L\asymp\log T$ and $nd/e\to1$.
Both slack factors have rank four by the same grid argument, applied
to one translated point and one translated center. Two rows have
at most two common neighbors. Also $m\asymp X^3=o(n^{2/3})$ since
$M\gg X^2/T^{20}$ and $n\gg X^5/T^{20}$. Thus §4 of the switching note settles the desired
inequality here even without using the given $d$.

In the planar coordinates before the lift every step changes each
integer coordinate by at most $2S$. A path of at most $s$ steps has
only $O(s^2S^2)$ possible displacements. At most $O(H^2s^2S^2)$
unordered point pairs are available. For a family as in the statement
the number of paths divided by $e$ is therefore at most

$$
 O_C\left(\frac{L^A s^2 S^2}{B M}+\frac1s\right).
$$

Take $s=\lfloor T^{1/5}\rfloor$ and use (2). The bound tends to zero
for every fixed $A$. The obstruction concerns locality. In fact
$m^2/e\gg X/B\to\infty$ because $M\le X^2$ and $H^2\ge X^3$.
