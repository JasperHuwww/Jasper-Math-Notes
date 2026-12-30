# Products of distinct primes and coherent choices of signed frequencies

> Historical hypothesis. The [three-prime argument](upper-eight-eleven.md) rules out the stated size range for genuine squarefree-sum sets and avoids the composite cluster estimate used here.

2026-12-27. Local research draft. Throughout use [the audit](spectrum-audit.md), $0<v<4u/15$, $0<u<1/100$, $B_0=4u-3v$, $X=\lfloor N^{1/(15/4-u)}\rfloor$. Assume $M=|A|\ge N X^{-1+v}$ and all sums, including doubles, squarefree. Write $F(\theta)=M^{-1}\sum_{n\in A}e(n\theta)$. The following uses actual residues of the same $A$ across primes. No saving on the unrestricted exponent is claimed.

## 1. Four fractions with squarefree bases

For each squarefree $1<d\le X$ use all fractions modulo 1 of the form
$$
 \alpha=\sum_{p\mid d}a_p/p^2,\qquad 0<a_p<p^2 . \tag{1}
$$
The reduced denominator of $\alpha$ has radical $d$ and the tuple is unique by CRT. Count **these** fractions in bins of length $1/N$ and denote their occupancies by $t_I$. We can also restrict the set of bases. Then
$$
 \sum_{I:t_I\ge4} t_I^4\le Y^4 X^{o(1)},\qquad Y=X^{1/4+u}. \tag{2}
$$

Here is a check for composite and noncoprime bases. We use [Bombieri–Zannier, On the number of rational points on certain elliptic curves, Theorem 1](https://www.mathnet.ru/links/397dad0d46b926d68f0d110ee7f9e7cf/im483_eng.pdf#page=2), the full rational 2-torsion result rather than the corollary restricted to primes. The counting procedure follows [Konyagin, §2](https://www.mathnet.ru/links/f8488604facb9dcb05d24cf5984121be/im486_eng.pdf#page=4).

Order four fractions $a_i/d_i^2$ in one bin, with $0<a_i<d_i^2$, by increasing value. Distinct tuples cannot have the same value or even the same base in one bin. Put $g=\gcd(d_1,d_2,d_3,d_4)$, $m_i=d_i/g$, and
$$
 \Delta_{ij}=a_j m_i^2-a_i m_j^2,\qquad 0<\Delta_{ij}\le Y/g^2.
$$
Their Plücker relation gives $(Y/g^2)^4 X^{o(1)}$ choices by factoring the three products. For fixed minors the primitive positive vector $(m_i)$ is determined by the ratio $t=m_2^2/m_1^2$, because
$$
 \Delta_{12}(m_3/m_1)^2=U t-V,\qquad
 \Delta_{12}(m_4/m_1)^2=W t-Z,
 \quad (U,V,W,Z)=(\Delta_{13},\Delta_{23},\Delta_{14},\Delta_{24}).
$$
The vector gives the rational point
$$
 x=UWt,\quad y=UW\Delta_{12}m_2m_3m_4/m_1^3,\qquad
 y^2=x(x-VW)(x-UZ).
$$
Indeed $UZ-VW=\Delta_{12}\Delta_{34}\ne0$. All three roots are rational and distinct. The coefficients and the projective coordinates have heights bounded by fixed powers of $X$. The stated theorem gives $X^{o(1)}$ possibilities uniformly for these points, hence for $(m_i)$. For fixed $g,m_i,\Delta_{ij}$ two choices of numerators differ by a rational multiple of $(m_i^2)$, which is an **integer** multiple by primitivity. There are at most $g^2$ such choices in the required ranges. Thus summing over $g$ costs $\sum g^{-6}=O(1)$. This proves (2). We use no coprimality of two different bases in this argument.

## 2. Common numerator pools

Use any family $\mathcal D$ of squarefree bases $d\le X$ with $|\mathcal D|=X^{1-o(1)}$. Compute (2) within the family. For all fractions in a base write $F_d(\boldsymbol a)=F(\alpha)$, viewing it as an array on the nonzero local numerator sets. The sign identity at this level is
$$
 \sum_{\boldsymbol a}F_d(\boldsymbol a)^2=(-1)^{\omega(d)}. \tag{3}
$$
Indeed for a pair $i,j\in A$ each prime contributes $-1$ after summing the nonzero characters. In particular signs alternate between primes and semiprimes.

Retain a pool $\mathcal B_d$ of tuples with
$$
 X^{v-o(1)}\le t_I\le X^{4u/3+o(1)},\qquad
 \sum_{d\in\mathcal D}|\mathcal B_d|\le X^{1+B_0+o(1)},\qquad
 \sum_{d\in\mathcal D}\sum_{\boldsymbol a\notin\mathcal B_d}|F_d(\boldsymbol a)|^2
       =o(|\mathcal D|). \tag{4}
$$
Use (2) and the bin supremum estimate as in [the audit §3](spectrum-audit.md), with cutoff slack tending to zero slowly enough to absorb $X/|\mathcal D|$. The pools do not depend on $A$. Do not generally discard nonreduced individual coordinates without further counting. For the special choice $d=pq$ with distinct primes in $(\sqrt X/2,\sqrt X]$, if $p\mid a_p$ or $q\mid a_q$ then the reduced denominator is at most $2X^{3/2}$. The distinct fractions in this subcollection are separated by at least $1/(4X^3)>1/N$, so these too can be discarded at a squared cost $O(N/M)=o(|\mathcal D|)$.

Let $\phi_p$ equal $1$ on the residues of $A$ modulo $p^2$, equal $-1$ on their negatives, and vanish elsewhere. It is well-defined and odd. In the expansion $\phi_p(x)=\sum_{a\ne0} c_p(a)e(ax/p^2)$ the coefficients are purely imaginary, and
$$
 \|c_p\|_2^2=2|A\bmod p^2|/p^2\le1 .
$$
For any divisor $d_0\mid d$ write $F_1=1$ when $d_0=1$. Then
$$
 F_{d_0}(\boldsymbol a_0)
 =\sum_{\boldsymbol a'} F_d(\boldsymbol a_0,\boldsymbol a')
             \prod_{p\mid d/d_0} c_p(a'_p). \tag{5}
$$
This follows by multiplying by the $\phi_p$ inside the average on $A$. If we zero the entries outside $\mathcal B_d$, the squared error in (5), summed over the surviving **coordinates** $\boldsymbol a_0$ of the subarray (all nonzero numerator tuples at $d_0$), is at most the deleted squared mass of this base. This is just Cauchy–Schwarz in the contracted slots. The bound holds simultaneously for every divisor, with no summation over divisors required.

For every good $d$ with $o(1)$ deleted mass and $|\mathcal B_d|\le X^{B_0+o(1)}$, the entire Fourier array at each divisor is therefore supported up to squared error $o(1)$ on the corresponding projection of the tuple pool. These conditions hold for all but $o(|\mathcal D|)$ bases by (4). In particular at almost every $p\in(\sqrt X/2,\sqrt X]$ there is a set of $\le X^{B_0+o(1)}$ unit numerators carrying all but $o(1)$ of its nonconstant Fourier mass. Indeed almost every such prime has a good incident $pq$. The mass at nonzero multiples of $p$ alone is $o(1)$, giving $p\sum_{r\bmod p}(\Pr_A(n\equiv r)-1/p)^2=o(1)$ there.

## 3. A common signed graph on primes of size $\sqrt X$

Let $P$ denote the primes in $(\sqrt X/2,\sqrt X]$. Use the semiprime family above throughout this section. For a fixed choice of one unit numerator per prime set $\theta_p=a_p/p^2$ and $\sigma_p=\operatorname{sgn}(\operatorname{Im}F(\theta_p))$.

**Proposition.** One can make a single choice of $\theta_p$ for $X^{1/2-o(1)}$ primes such that
$$
 |\operatorname{Im}F(\theta_p)|\ge X^{-B_0/2-o(1)} \tag{6}
$$
on the selected vertices, and on at least $X^{1-B_0-o(1)}$ unordered edges $pq$ one has
$$
 (a_p,a_q)\in\mathcal B_{pq},\qquad
 -\sigma_p\sigma_q\operatorname{Re}F(\theta_p+\theta_q)
                       \ge X^{-B_0/2-o(1)}. \tag{7}
$$
The numerator used at a given prime is unchanged across all of its edges. A choice of sign may also be absorbed by reflecting individual frequencies only if the corresponding change in the sum or difference test is retained.

**Proof.** Keep the $1-o(1)$ fraction of primes from the last paragraph of §2. At each keep its projected pool, dropping squared imaginary parts below $X^{-B_0-o(1)}$ with enough slack that the total additional loss at this prime is $o(1)$. Let $b_p(a)=\operatorname{Im}F(a/p^2)$ on the remaining pool and zero elsewhere. By the prime identity $\sum b_p^2\ge1-o(1)$. Write $w_p=b_p/\|b_p\|_2$, a signed real vector, and let
$$
 g_p(n)=-i\sum_a w_p(a)e(an/p^2),\qquad G(n)=\sum_p g_p(n).
$$
Then $\operatorname{Re}\mathbb E_A g_p=\|b_p\|_2$. We can make each local pool symmetric under $a\mapsto -a$ by adjoining negatives before thresholding. This at most doubles the size, preserves the unit condition, and makes $g_p$ real. Consequently
$$
 \mathbb E_A G^2\ge (1-o(1))|P|^2 .
$$
Each diagonal term is at most $\|w_p\|_1^2\le X^{B_0+o(1)}$, so the diagonal is negligible. The sum over ordered distinct primes is
$$
 \sum_{p\ne q}\sum_{a,b}-w_p(a)w_q(b)
                  \operatorname{Re}F(a/p^2+b/q^2).
$$
By (4) and Cauchy–Schwarz the part outside the semiprime pools costs $o(|P|^2)$, since $\sum_{p\ne q}\|w_p\otimes w_q\|_2^2\le |P|^2$. Inside these pools the entries of real magnitude below $X^{-B_0/2-o(1)}$ also cost $o(|P|^2)$ after choosing the slack, by their count in (4). Dropping terms of the wrong sign can only increase the sum. Since $|F|\le1$, we obtain $\sum_{\mathrm{eligible}}|w_p(a)w_q(b)|\gg |P|^2$, with eligibility defined by (7). Another Cauchy–Schwarz using the cardinality bound gives
$$
 \sum_{\mathrm{eligible}}w_p(a)^2 w_q(b)^2
 \gg |P|^4 X^{-1-B_0-o(1)}=X^{1-B_0-o(1)}.
$$
Select each numerator independently with probabilities $w_p(a)^2$. The last sum is the expected number of eligible ordered edges, proving existence. $\square$

## 4. A possible next test

The graph has a collection of four-cycles. A cycle of four distinct primes $p,q,r,s$ has an exact relation
$$
 (\theta_p+\theta_q)+(\theta_r+\theta_s)
         =(\theta_q+\theta_r)+(\theta_s+\theta_p).
$$
Each edge is itself a crowded semiprime fraction. Companions may be chosen at that edge but must be counted with their true denominator labels. A large number of cycles alone gives far fewer than the number of all approximate additive relations required of an almost extremal spectrum. The potential gain is in the repeated **exact** prime coordinates at a vertex. The next issue is whether the companion relations on the four edges can coexist, or whether the neighbourhoods of a vertex must concentrate in a progression excluded by [the integer progression bound](spectrum-progressions.md).

## 5. Companions can themselves use the common vertex pools

There is a strengthening of §3. Use as vertices the pairs $x=(p,a)$ in the final symmetric pools of that proof. Write $\theta_x=a/p^2$, $w_x=|w_p(a)|$, $s_x=\operatorname{sgn} w_p(a)$, and $-x=(p,p^2-a)$. Thus $w_{-x}=w_x$, $s_{-x}=-s_x$ and $\sum_x w_x^2\le |P|$. Use one copy of each unordered pair of vertices of distinct underlying primes. Its frequency is $\theta_x+\theta_y$ modulo one. Call a pair eligible when it meets (7) with these signs. Section 3 gives
$$
 \sum_{\mathrm{eligible}\ \{x,y\}} w_xw_y\,|\operatorname{Re}F(\theta_x+\theta_y)|
       \gg |P|^2 . \tag{8}
$$
This is before the random choice of a single numerator per prime.

Within every bin colour eligible pairs by the product $s_xs_y$. Discard each bin-colour group containing fewer than $T=X^{v-o(1)}$ pairs, with sufficiently slowly tending exponent error. Their contribution is at most
$$
 \left(\sum_{\{x,y\}}w_x^2w_y^2\right)^{1/2}
 \left(2T\sum_I \sup_I|F|^2\right)^{1/2}
 \ll |P|\sqrt{TN/M}=o(|P|^2).
$$
Thus the selection argument works in the remaining groups. Every selected edge has at least $T-1$ companions which also satisfy (6) at both ends and (7), with the same product of signs. No two edges in its group share an underlying prime. Indeed, the distance between two different sums sharing a prime is at least $1/X^3$ since their denominators have lcm at most $X^3$. Equality of two frequencies forces both labelled endpoints identical by CRT. Here $1/N=o(1/X^3)$. This justifies using the groups as matchings of underlying primes. The companions use the fixed pools, and need not be among the final random representatives.

## 6. Three simultaneous pairings of four prime labels

An additional necessary condition goes beyond the cycles of §4. It retains all three pairings of the very same four labelled vertices. Let $\mathcal E$ consist of ordered tuples of four vertices at distinct primes satisfying
$$
 \|\theta_1+\theta_2+\theta_3+\theta_4\|\le 1/N,\qquad
 s_1s_2s_3s_4=1,
$$
with weight $w_1w_2w_3w_4$. We can require in addition that $\{1,2\}$ and $\{-3,-4\}$ are eligible pairs in one bin-colour group. By Cauchy–Schwarz in (8), grouping within bins and using the sampling estimate,
$$
 \sum_{\mathcal E} w_1w_2w_3w_4
  \gg {|P|^4\over N/M} - O(|P|^2)
  \gg {X^{1+v}\over(\log X)^4}. \tag{9}
$$
In detail, replace $|\operatorname{Re}F|$ by its bin supremum. The squared sum of the bin-colour weights is at least a constant times $|P|^4/(N/M)$. Expand those squares, delete the identical pairs at cost $\sum w_x^2 w_y^2\le |P|^2$, and negate both vertices of the second pair. Different pairs have four different primes.

Let $\mathcal L$ be **all** unordered pairs from the symmetric pools at different primes, including pairs on which (7) is unknown. A pair $xy$ has frequency $\theta_{xy}$ and colour $s_xs_y$. Define its count $t_R(xy)$ to be the number of pairs of the same colour within circle distance $R/N$ of $\theta_{xy}$, including itself. The following restrictions can be imposed on every surviving edge of (9) while keeping a positive proportion of the displayed lower bound.

* For **each** of the six pairs $xy$ of an edge, $t_2(xy)\ge X^{v-o(1)}$. If $t_2(xy)<T$, the complementary pair after negation, say $zt$, is within $1/N$ and has the same colour. It has at most $T$ choices given $xy$, and conversely $t_1(zt)\le t_2(xy)<T$ by containment of windows. Thus all such terms cost $O(T |P|^2)$ by $2w_xw_yw_zw_t\le w_x^2w_y^2+w_z^2w_t^2$. Sum over the six positions.
* For **each** pair, $t_2(xy)\le X^{(4u-v)/2+o(1)}$. For a fixed position, group the first pair by bin $I$ and let $n_I$ count all pairs of $\mathcal L$ in bins within four bin steps of $I$, dropping the colour. Any pair within two steps and its relevant neighbours are covered. An edge with $t_2(xy)>H$ must have $n_I>H$. Both contributing pairs lie in these bins after negation of the second. Their total weight for this $I$ is at most $O(n_I^2)$ since $w_x\le1$. For $H$ large, $\sum_{n_I>H}n_I^4\ll X^{1+4u+o(1)}$ follows from (2) by charging the largest of the nine bin counts. Thus the loss is $\ll X^{1+4u+o(1)}/H^2$. Choose $H=X^{(4u-v)/2+o(1)}$ with sufficiently slowly decreasing slack. Counting entries rather than edges would incorrectly replace the denominator $H^2$ by $H^3$.

The following sharper conclusion concerns the size of the **common numerator**. Put
$$
 \Delta=(p_1p_2p_3p_4)^2
 \left(\sum_i\theta_i-\operatorname{nint}\left(\sum_i\theta_i\right)\right).
$$
It is a nonzero signed integer, since its residue modulo $p_i^2$ is the unit $a_i\prod_{j\ne i}p_j^2$. Its absolute value is at most $Y$. It is unchanged up to sign under all three splittings into two pairs, using the negative of the complementary pair. One can retain only
$$
 X^{1/4+3v/4-o(1)}\le|\Delta|\le X^{1/4+u}. \tag{10}
$$
Indeed, for $|\Delta|\le D$ count collisions at resolution $256D/X^4$ since $p_i>\sqrt X/2$. Partition the circle into comparable bins, so only a constant number of neighbouring bins need be included. If $b_I$ is the count of all pair entries in one such bin then $\sum_{b_I\ge4} b_I^4\ll D^4X^{o(1)}$ by §1 with a constant multiple of $D$. Write $m_I=\sum_{\{x,y\}\in I}w_x^2 w_y^2$. We have $\sum m_I\ll X$ and $0\le m_I\le b_I$. The sum of the squared bin weights is at most $\sum b_I m_I$ by Cauchy–Schwarz. This also handles a bounded number of adjacent bins up to a constant by $2xy\le x^2+y^2$. Split at $b_I=H$:
$$
 \sum_{b_I\le H} b_I m_I\ll HX,\qquad
 \sum_{b_I>H} b_I m_I\le D^4 X^{o(1)}/H^2.
$$
Choose $H=X^{v-o(1)}$, then $D=X^{1/4+3v/4-o(1)}$ with sufficiently larger slack. Both terms are negligible in (9). This proves (10).

Finally these restrictions can be combined with a simultaneous weighted degree condition. Starting with the surviving four-tuples, delete all tuples incident to a specified pair of labels in any two fixed positions if the sum of the products of the remaining two weights is below $T w_x w_y$. Repeat until stable. Once a pair in specified positions has been deleted it incurs no further charge there, so all deletions together cost $O(T|P|^2)$, negligible for the same choice of slack in $T$. In the resulting nonempty family, for every incident pair of labels in fixed positions,
$$
 \sum_{\text{completions }z,t} w_z w_t \ \ge\ X^{v-o(1)} w_x w_y . \tag{11}
$$
This pruning preserves the ambient pool counts $t_2$, but does not assert that every ambient companion belongs to the pruned family.

## 7. A sufficient arithmetic target

It would suffice to rule out (9)–(11) for a symmetric collection of at most $X^{B_0+o(1)}$ unit numerators per prime in $(\sqrt X/2,\sqrt X]$, with nonnegative weights of squared sum at most one per prime. One may use the stronger input that (6) and (7) hold on the specified positions. The same small integer $\Delta$ is constrained at four primes by
$$
 \Delta\equiv a_i\big(\textstyle\prod_{j\ne i} p_j\big)^2\bmod p_i^2 .
$$
For fixed $p_i,a_i$ and a fixed $\Delta$ there are at most two classes of the product of the other primes modulo $p_i^2$, by the unit condition and oddness. Counting this condition separately at a single prime is insufficient. Every relevant pair must have many completions inside the same family. The extra three-way compatibility is lost if these estimates are applied to a different family for each pairing.

