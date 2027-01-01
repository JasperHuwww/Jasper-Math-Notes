# A single restriction beyond the cubic side length

The [iterated restriction](thin-iteration.md) strengthens this result to a gain over every fixed power of the logarithm.

[PROOF, provisional hand proof] For partial Latin tables on $a,n,n$ with $1\le a\le n$, let
$$
 d=|E|/(an),\qquad Q=Q_Y^\circ+Q_Z^\circ,\qquad
 \xi=1/a+(2/3-d)_++Q/(a^2 n).
$$
Use the two ordered distinct counts at vertices in the large parts, as in [thin deficit](thin-deficit.md). There are absolute $c,C>0$ such that, writing $H=\log(2n/a)$,
$$
 \boxed{\quad \xi^2 n/a\ \ge\ c H\exp(-C\sqrt{\log(2+H)}).\quad}    \tag{1}
$$
In particular at the exact optimum of [thin tables](thin-tables.md) we must have $n\gg_\epsilon a^3(\log(2a))^{1-\epsilon}$ for every fixed $\epsilon>0$ in **all** residues. The same side length is necessary already for $d\ge 2/3-O(1/a)$ and $Q=O(an)$, with the implied constant then depending on these allowances. No count at the small part is needed.

## 1. Three global estimates

Write $V=Y\sqcup Z$, $M_v(i)$ for the missing-label indicators, $P$ for the adjacency on $V$ divided by $a$, and $F_v=M_v-1/3$. Scalar products of label vectors use uniform probability on the $a$ labels. Put $g_z(v)=\langle F_z,F_v\rangle$ for $z,v\in V$. We use
$$
 \begin{split}
 \sum_{v\in V}(d_v-2a/3)^2 + U+B_Y+B_Z+Q &\ll \xi a^2n,\\
 \sup_{z\in V}\sum_{v\in V} |g_z(v)|^2 &\ll \xi n,\\
                         \operatorname{tr}P^4 &\ll \xi n/a .         \tag{2}
 \end{split}
$$
Here $U$ is the sum of common absences over unoriented edges and $B_Y,B_Z$ count ordered distinct pairs with neither cross present. The first line is [thin deficit (3)](thin-deficit.md). For the second apply its §1 variance estimate on each part to the missing labels of $z$ and to the full label set. Their centered counts divided by $a$ enter with coefficients $1,-1/3$.

For the third line, fix distinct same-side vertices $v,w$. Among their common neighbors $y$, let $p(v,w)$ count those where the label of $vy$ is missing at $w$. The codegree is at most
$$
                    p(v,w)+p(w,v)+q(v,w)
$$
where $q(v,w)$ counts neighbors where both crosses are occupied. Its sum over ordered $v,w$ is $Q$. Also $q(v,w)\le a$, and $\sum p(v,w)\le 2na^2$. To count ordered pairs $y,y'$ contributing to $p(v,w)(p(v,w)-1)$, consider the two labels of $vy,vy'$. If both crosses at $v$ are present, there are at most $a$ choices of $w$ per such ordered test. Otherwise, say label $i$ of $vy$ is missing at $y'$. This charges the common absence of $i$ on $wy'$. Per such absence, choose which vertex of this edge is $w$, which of the two orders to use, and one of at most $a$ neighbors $v$ of $y'$. Then $i,v$ determine $y$. Thus
$$
                \sum p(v,w)(p(v,w)-1)\le aQ+4aU .
$$
The diagonal contributes at most $2na^2$ to the sum of squared codegrees. Squaring the three-term bound and dividing by $a^4$ proves (2).

## 2. Finding internal edges

It suffices to treat $\xi$ smaller than a fixed positive constant. Use the scalar product with uniform vertices and uniform labels, with $P$ acting on vertices. As $\xi\to0$, we have
$$
                     \langle F,PF\rangle=-2/27+O(\sqrt\xi).
$$
Indeed on $vw$ the label product mean is the common missing fraction minus a third of the sum of the two missing fractions plus $1/9$. The first term contributes $U/(na^2)$, and each incident missing fraction can be replaced by $1/3$ at total cost $O(\sqrt{\xi})$ by (2). The ordered edge mass is $d=2/3+O(\xi)$.

Hence by two Cauchy inequalities and $\|F\|_2\le1$,
$$
 c_0\le \|P^2F\|_2^2
       =\mathbb E_z\sum_v (P^3)_{zv} (Pg_z)(v)                       \tag{3}
$$
for an absolute $0<c_0<1$. Set $\gamma=c_0/2$ and
$$
       C_z=\{v: |(Pg_z)(v)|\ge\gamma\},\qquad
       D_z=C_z\cup\{v: |g_z(v)|\ge\gamma/2\}.
$$
The entries of $P^3$ are nonnegative with row sums at most one. Since $|Pg_z|\le1$, the mean three-step mass in $C_z$ is at least $\gamma$. Cauchy and $\operatorname{tr}P^6\le\operatorname{tr}P^4$ give
$$
                 \mathbb E_z |C_z|\gg a/\xi.                        \tag{4}
$$
Every $v\in C_z$ sends at least $\gamma/2$ of its $P$-mass to $D_z$. The second line of (2) also gives the two bounds
$$
             \sup_z |D_z|\ll \xi n,\qquad
             \sup_v \#\{z:v\in D_z\}\ll \xi n.                       \tag{5}
$$
For the second, symmetry treats $g$, and $(Pg_z)(v)^2\le\sum_w P_{vw}g_z(w)^2$ treats $Pg$. In particular, with $P_D$ the principal restriction,
$$
 \mathbb E_z\operatorname{tr}P_{D_z}^4\ll \xi\operatorname{tr}P^4
              \ll L,\qquad L=\xi^2 n/a .                            \tag{6}
$$
The inequality follows by keeping only the start in $D_z$ in the nonnegative walk count. For the normalized errors $u_z,q_z$ of [thin neighbours](thin-neighbours.md) on $D_z$, the same argument gives
$$
           \mathbb E_z |D_z|(u_z+q_z)\ll \xi^2 n .                   \tag{7}
$$
Use zero products on empty sets.

The fixed-length calculation identifies a loss. The lower bound (4) and the upper bound on $|D_z|$ in (5) differ by a factor $O(L)$. We cannot assume constant internal density on this basis. We next use a variable number of steps to reduce the loss.

## 3. Restricting the walk

Delete vertices for which
$$
      (P^4)_{vv}>C_1\xi/a\qquad\text{or}\qquad
      Q_v+\sum_{w\sim v}\sum_i M_v(i)M_w(i)>C_1\xi a^2 .
$$
By (2) we can make the deleted fraction smaller than $10^{-4}$ by taking an absolute $C_1$ sufficiently large. Write $A$ for the remaining adjacency divided by $a$, with deleted rows and columns zero. None of the missing sets changes. The loss in $\langle F,PF\rangle$ is at most twice the deleted fraction, so $|\langle F,AF\rangle|\ge\beta$ with $\beta=1/25$ for sufficiently small $\xi$. For every even $l\ge4$,
$$
        \mathbb E_z(A^l g_z)(z)=\langle F,A^l F\rangle\ge\beta^l .
$$
This follows by convexity on the spectral weights of $F$, padded at eigenvalue zero to mass one. Choose a surviving $z$ with $(A^l g_z)(z)\ge\beta^l$. Set
$$
       \tau=\frac{\beta^l}{2(l+1)},\qquad
       D=\{v\text{ surviving}:\max_{0\le j\le l}|(A^j g_z)(v)|\ge\tau\}.
$$
We have $z\in D$ and, by (2) and contraction, $|D|\ll (l+1)\xi n/\tau^2\le C_2^l\xi n$ with $C_2$ absolute. Write $R=A_D$. Group all paths leaving $D$ by their first exit time and point. If they exit at $v$ after $i$ steps, the signed remaining contribution per unit of path mass is $(A^{l-i}g_z)(v)$, of absolute value below $\tau$ whenever the path has positive mass. The first exit masses sum to at most one by substochasticity. Therefore
$$
 \frac{\beta^l}2
 \le (R^l g_z|_D)(z)
 \le \sqrt{(R^4)_{zz}}\,\|R\|_{\rm op}^{l-2}\sqrt{|D|}
 \le C_3^l\sqrt L\,\|R\|_{\rm op}^{l-2} .                            \tag{8}
$$
In the middle expression $R^l$ acts on the restriction of $g_z$. The last step uses nonnegative walks and the diagonal trimming. We have also
$$
                     \operatorname{tr}R^4\le C_4^l L .              \tag{9}
$$

## 4. Using the local bound

There is a nonempty $D'\subset D$ with internal ordered edge mass per vertex in units of $a$ at least $\|R\|_{\rm op}^2/2$. In fact let $b$ be the maximum such mass over nonempty subsets. For a nonnegative Euclidean unit vector $x$, integrating level sets of $x_v^2$ gives
$$
     \sum_{v,w}R_{vw}\min(x_v^2,x_w^2)\le b,\qquad
     \sum_{v,w}R_{vw}\max(x_v^2,x_w^2)\le 2 .
$$
Cauchy gives $x^t R x\le\sqrt{2b}$, and taking absolute values of a maximizing vector suffices by entrywise positivity in the weak sense.

By trimming, [thin neighbours (6)](thin-neighbours.md) applies to $D'$ with $q+u\le C_1\xi$. Its fourth trace is at most (9). Using (8), for absolute constants independent of $l$,
$$
 \log(1/\xi)\ll
       (1+L)\exp\left(O\left(l+\frac{\log(2+L)}{l-2}\right)\right).
$$
Choose an even $l\ge4$ within four of $4+\sqrt{\log(2+L)}$. Then
$$
 \boxed{\quad \log(1/\xi)\ll (1+L)\exp(C_5\sqrt{\log(2+L)}).\quad}     \tag{10}
$$
To deduce (1), the cases $L\ge H$ and $\xi\ge(a/n)^{1/4}$ are immediate with suitable absolute constants. Otherwise $\log(1/\xi)\ge\tfrac14\log(n/a)$ and the exponential in (10) is bounded by the same expression with $H$ instead of $L$. For bounded $n/a$ use [thin deficit (1)](thin-deficit.md), which also gives an absolute positive lower bound on $L$. This proves (1).

In the thin regime $n/a\to\infty$ with $n/a^3$ bounded, (1) gives a genuine deficit from $2/3$ at zero count. At density at least $2/3-O(1/a)$ in this regime, $Q\gg a^2 n\sqrt{a/n}\, H^{1/2}\exp(-C_6\sqrt{\log(2+H)})$. Each ordered success gives an actual four-entry configuration, with at most twelve charges per unordered set by the choice of its two ordered matched entries. This does not distinguish six from seven vertices. The logarithm has a subpower loss. The argument does not give a new bound below $1/2$ on comparable parts.
