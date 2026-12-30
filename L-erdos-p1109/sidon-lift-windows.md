# Conditional character tests on actual prime-square lift windows

Local draft. This keeps the joint requirement $p\mid x+z$ and the high digit $(x+z)/p\bmod p$ while testing a second prime $q$. The allowed window can move with $q$ and the first endpoint residue, and the vertex weights are arbitrary. There is a genuine distinction between a test on a populated high-digit window and one on a single digit in the sparse regime. See [the matching obstruction](sidon-lift-matching.md).

## 1. Statement

Let $A\subseteq[1,N]$ have $M>0$ elements. Write $L=\log(2N)$, fix any odd prime $p$, and let $q$ range over the primes in $(Q/2,Q]$ excluding $p$, with $Q$ sufficiently large. Define
$$
 C_p=\sum_{a\bmod p^2}|A\cap(a+p^2\mathbb Z)|^2,
 \qquad T_p=C_p/M.
$$
This is the actual mean occupancy seen from a vertex, with $T_p\ge\max(1,M/p^2)$.

Fix an integer $1\le H\le p$. For each $q$ allow a separate interval $I_r\subseteq\mathbb Z/p$ of at most $H$ consecutive digits, possibly wrapping, for each first residue $r\bmod p$. Form the **ordered** pair set
$$
 E(I)=\{(x,z)\in A^2:p\mid x+z,\quad (x+z)/p\bmod p\in I_{x\bmod p}\}.
$$
Allow endpoint weights $\alpha,\beta:A\to\mathbb C$ of absolute value at most one. Let $K_q$ be any of
$$
 \chi_q(x+z),\quad\chi_q(x-z),\quad\chi_q(x^2-z^2).
$$
The first can equally well be $\chi_q((x+z)/p)$ on these edges since $q\ne p$. Put
$$
 D_{p,q}(H)=\sup_{I,\alpha,\beta,K_q}
       \left|\sum_{(x,z)\in E(I)}\alpha(x)\beta(z)K_q(x,z)\right|.
$$
Then
$$
 \boxed{\quad \mathbb E_q D_{p,q}(H)
  \ll M\sqrt Q(1+\log H)+\frac{L}{\sqrt Q}H C_p.\quad} \tag{1}
$$
More precisely at any power of two $1\le b\le H$ one can replace $1+\log H$ by $1+\log(H/b)$ at the cost of adding $O(b C_p)$ when $b>1$. The modulus $p$, population and scale $H$ are fixed outside the average. All the choices inside the supremum can depend arbitrarily on $q$.

In particular, at the exact scale $H=1$ the first restriction with $I_r=\{0\}$ for all $r$ is **exactly** $p^2\mid x+z$. At this scale the estimate is
$$
 \boxed{\quad \mathbb E_q D_{p,q}(1)\ll
          M\sqrt Q+\frac{L}{\sqrt Q}C_p.\quad} \tag{2}
$$
Section 2 proves the same estimate for arbitrary partial bijections of residue classes. For an original squarefree-sum set the zero digit alone contributes nothing. The same test applies to all other digits, to $p^2\mid x-z$ by replacing the second list of residues by its negative, and to a candidate population before imposing the zero-digit exclusion.

## 2. A fixed partition and arbitrary matching of its cells

Partition each first residue into blocks of consecutive high digits of length $s$ (last block possibly shorter), with starts at $0,s,\ldots$ in $[0,p)$. Use $x=r+p i$ on the first side and $z=-r+p j$ on the second, taking $r\in[0,p)$ and $i,j$ modulo $p$. This convention includes the carry in the second digit. In these coordinates the high digit of the sum is $i+j$. The resulting two partitions of $A$ can differ. They are fixed independently of $q$.

For either partition $\mathcal B_s$ let
$$
 B_s(q)=\sum_{B\in\mathcal B_s}\sum_{a\bmod q}|B\cap(a+q\mathbb Z)|^2 .
$$
Here $B$ denotes the actual subset of vertices. By the integer difference budget and Cauchy–Schwarz inside a block,
$$
 \mathbb E_q B_s(q)\ll M+(L/Q)\sum_B |B|^2
                 \le M+O((L/Q)s C_p).
 \tag{3}
$$
Indeed each nonzero difference contributes at most $L/\log(Q/2)$ prime divisors, and each block has at most $s$ complete residue classes modulo $p^2$. The diagonal is $M$.

On a full rectangle $B\times B'$ the weighted kernel sum is at most
$$
 2\sqrt q \left(\sum_a n_{B,q}(a)^2\right)^{1/2}
           \left(\sum_a n_{B',q}(a)^2\right)^{1/2}
$$
in absolute value. This follows by collecting weights modulo $q$ and using the elementary matrix norm in [the graph proof §2](sidon-prime-graph.md). If every block on either side belongs to at most $D$ such rectangles, summing and using $2uv\le u^2+v^2$ gives the bound
$$
 D\sqrt q\,(B_s^{\rm left}(q)+B_s^{\rm right}(q)).
$$
The rectangles, weights within them and even the kernel among the three choices may vary after seeing $q$. The partitions themselves are the only fixed objects in (3). For $s=1$ a single allowed digit per first residue is a partial matching of the fine cells. In fact **any** partial matching of the fine cells is allowed here. This proves (2).

## 3. Dyadic decomposition and truncation

Begin with $s$ the largest power of two $\le H$. For each first residue consider the pairs of high-digit blocks. Discard empty intersections with the desired condition, keep entirely contained rectangles, and subdivide each partial rectangle by halving the block length. Use the fixed partitions from §2 throughout. At the top level each row or column block meets $O(1)$ relevant blocks, since $H<2s$ and the digits in a block are consecutive. At a finer level only children of partial rectangles were visited. Each partial rectangle of parent scale $2s$ must meet one of the two boundaries of the cyclic interval in its range of sums. In a fixed parent row the possible column blocks for a given boundary meet an interval of length $O(s)$, hence are bounded in number, even with the last short block and wrap-around. The column argument is identical. This proves a uniform degree bound per scale.

Sum the estimate of §2 on all kept rectangles down to scale $b$, using $\sum_s s\le2H$. When $b=1$ no partial rectangle remains, proving (1). When $b>1$ bound all partial rectangles there trivially by the sum of their sizes, at most $O(b C_p)$ by bounded degree and the block estimate in (3). This proves the claimed truncation.

## 4. Quantitative interpretation

The natural upper scale is $H C_p$, since any prescribed digit has at most $C_p$ edges by the matching bound on occupancies. Put $R=HT_p$. For $R/L\to\infty$ take $Q=LR$ and $b$ the largest power of two below or equal to $\max(1,H\sqrt{L/R})$. Then
$$
 \frac{\mathbb E_q D_{p,q}(H)}{H C_p}
 \ll (1+\log(R/L))\sqrt{L/R}=o(1).
 \tag{4}
$$
Thus the three nonconstant quadratic sign tests are small uniformly on windows containing a fixed proportion of this scale. The zero symbols are also negligible at this scale. For their matrices $1_{q\mid x\pm z}$ use the same proof with operator norm one, or apply the norm bound $2\sqrt q$ unchanged. It follows by Walsh inversion that the four joint nonzero sign counts differ by $o(H C_p)$ from one fourth of the selected edge count for almost every $q$, uniformly over the allowed windows and endpoint subsets. All statements are absolute at the specified scale. A window with few or no pairs is allowed.

For $C_p\ll M^2/p^2$ and $M\ge p^2$, put $R_0=HM/p^2$. One can use $Q=LR_0$ and the corresponding truncation uniformly for these $p$. This gives the conclusion at reference scale $HM^2/p^2$ whenever $R_0/L\to\infty$. In particular:

* When $M/p^2\gg L g(N)$ with $g(N)\to\infty$, exact prime-square targets are covered at the scale $M^2/p^2$.
* When $M\asymp p^2$ and second moments are bounded as above, any $H/L\to\infty$ is enough. Here one may take $Q=LH$ up to fixed factors. On an entire band $p\asymp y$, $M\asymp y^2$, these conclusions hold in mean over $(p,q)$ with the same second band for all $p$, and allow choices at both primes.

A cap on just a subpopulation is enough if the result is applied to that subpopulation, chosen before $q$. For example, at $M\asymp p^2$ the cap of [the distinct-endpoint theorem](sidon-distinct-endpoints.md) at $a=0$ gives a subpopulation of comparable size with bounded second moment per vertex. A test on this subpopulation is not a bound for the discarded part.

## 5. Scope

This gives simultaneous character estimates subject to genuine prime-square restrictions on the same pair, including arbitrary moving exact digits in the high-multiplicity case. It does not show the restricted pair set has positive cardinality. A second-prime sign test sees neither the missing constant term on an empty graph nor the difference between an empty target and a small target on its error scale. The necessity of a scale restriction in the sparse case is discussed in [the matching note](sidon-lift-matching.md).
