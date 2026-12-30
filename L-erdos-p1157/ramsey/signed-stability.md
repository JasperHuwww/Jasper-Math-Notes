# Linear stability for signed Latin intercalates

[Local hand proof, provisional, using the deficit in [signed eighth (7)](signed-eighth.md). All probabilities include repetitions. The constants are convenient. The argument for the residual sign test is independent of the Latin stability argument.]

## 1. Statements

Write $\lambda$ for the probability of nonreturn or return with positive product in a full Latin table with arbitrary signs. Write $\varepsilon=\lambda-1/8$ and let $L$ be the three-bit twist of [signed eighth (2)](signed-eighth.md).

* On a binary addition table $G$ with $\varepsilon\le 10^{-5}$, there is an index-eight subgroup $H$ such that the positive-product test disagrees with $1_H(d)$ on at most $42\varepsilon$ of uniform squares $(x,y,d)$. For any linear quotient $\pi:G\to\mathbb F_2^3$ with that kernel, one can change at most $\varepsilon/(3/2-72\varepsilon)$ of all cell bits to obtain
$$
                 L(\pi x,\pi y)+a(x)+b(y)+c(x+y).                  \tag{1}
$$
* On an arbitrary full Latin table of order $n$ and sufficiently small $\varepsilon$, there is a binary space of order $M=n+O(\varepsilon n)$. After discarding $O(\varepsilon n)$ vertices from each part and injecting the rest separately, the signed triples and those of a full binary table of form (1) differ by $O(\varepsilon n^2)$ triples in symmetric difference, counting discarded entries. If $n$ is itself a power of two one can take $M=n$ and use three bijections.
* For binary addition, $n\ge32$, if the unordered monochromatic count exceeds the minimum of [signed eighth (12)](signed-eighth.md) by at most $\xi n^3$, then $\varepsilon+\sum_i\ell_i\le16\xi$ by the counting identity there. Thus for small $\xi$ the colouring is within $O(\xi)$ of (1). The three line biases of that nearby example are small in mean square. We do not assert that the nearby example is exactly balanced.

First we prove a correction lemma for signs. All sums of bits are in $\mathbb F_2$. Distances of permutations use normalized Hamming measure, invariant on both sides.

## 2. A correction lemma for an approximate two-cocycle

Let $G$ be any finite group, written multiplicatively in this section only. Suppose $F:G^2\to\mathbb F_2$ vanishes if either input is the identity. Write
$$
 e=\Pr_{x,y,t}\big[F(x,y)+F(xy,t)\ne F(y,t)+F(x,yt)\big].
$$
If $e<1/72$, there is a normalized exact two-cocycle $C$ differing from $F$ on at most $(22/3)e$ of ordered pairs.

On $G\times\mathbb F_2$ let $T_x(t,u)=(xt,u+F(x,t))$, and let $Q$ flip the bit. All the permutations commute with $Q$. Define
$$
 d(x,y)=\operatorname{dist}(T_xT_y,Q^{F(x,y)}T_{xy}),\qquad
 e_x=\mathbb E_y d(x,y).
$$
Then $\mathbb E e_x=e$. For each $x$ choose $ab=x$ minimizing $d(a,b)$ among the choices with $e_a+e_b\le6e$. At least two thirds of the decompositions qualify as each factor separately is uniform. Set
$$
        S_x=Q^{F(a,b)}T_aT_b,\qquad
        \mathbb E_x\operatorname{dist}(S_x,T_x)\le 3e/2.             \tag{2}
$$
At the identity take the two identity factors, so $S_1=I$. The bound in (2) uses the average of $d(a,b)$ over qualifying choices, then the unconditional average with factor $3/2$. Each $S_x$ has a representation costing at most $6e$ in the sum of the $e_a$ of its letters.

For a word $W$ of such letters and flips with group product $w$, the mean over uniform $t$ of the distance from $WT_t$ to the closer of $T_{wt},QT_{wt}$ is at most the sum of its letter costs. Read the word from right to left, applying the transition defining $d$ and accumulating flips. Each intermediate group element is uniform, with no independence required. Apply this to $S_xS_y$ and $S_{xy}$ at the **same** $t$. The triangle inequality and right invariance give
$$
           \min_{j=0,1}\operatorname{dist}(S_xS_y,Q^j S_{xy})
                                                           \le18e.
$$
Indeed the left side does not depend on $t$ and is bounded by the sum of the two approximation errors at each $t$. The two targets have distance one. Let $C(x,y)$ be the unique minimizing bit. It vanishes on the axes. Comparing both bracketings of $S_xS_yS_z$ gives the cocycle identity exactly since $4\cdot18e<1$.

If $F(x,y)\ne C(x,y)$, then $\operatorname{dist}(S_xS_y,Q^{F(x,y)}S_{xy})\ge1-18e$. By (2) the mean of this distance is at most $e+3(3e/2)=11e/2$. Divide by $1-18e>3/4$ to prove the assertion. This proof does not require the extension defined by the exact cocycle to split.

## 3. Correcting failed square sums

Let $G$ now be a finite binary vector space, and let $A:G^2\to\mathbb F_2$. Let $\gamma$ be the probability at independent uniform $x,y,d$ that
$$
          A(x,y)+A(x+d,y)+A(x,y+d)+A(x+d,y+d)=1 .
$$
If $\gamma\le 1/512$, then $A$ differs from some $a(x)+b(y)+c(x+y)$ on at most $52\gamma$ of all cells.

Choose independent uniform origins $p,q$. Normalize
$$
 F(x,y)= A(p+x,q+y)+A(p+x,q)+A(p,q+y)+A(p,q).
$$
Write $\alpha$ for the failure rate of $F(x,y)=F(x,x+y)$ on uniform pairs, and $e$ for its cocycle failure rate. The origin average of $\alpha$ is $\gamma$. Indeed the comparison is a square with shift $x$ against the zero row of $F$. Exchanging the axes, the failure rate of $F(x,y)=F(x+y,y)$ also averages to $\gamma$. More generally any one square whose shift is uniform and whose starting location before translation and shift are independent of the origins costs $\gamma$ in the joint average. This holds even when that location depends on the shift.

We have $\mathbb E_{p,q} e\le 7\gamma$. Use a square at $(x,y)$ with shift $x+z$ for independent uniform $x,y,z$. Besides $F(x,y)$, its terms are transformed as follows, one elementary comparison per arrow.
$$
\begin{aligned}
 F(x,y+x+z)&\longrightarrow F(x,y+z),\\
 F(z,y)&\longrightarrow F(z,z+y)\longrightarrow F(y,z+y)
                                    \longrightarrow F(y,z),\\
 F(z,y+x+z)&\longrightarrow F(x+y,y+x+z)\longrightarrow F(x+y,z).
\end{aligned}
$$
All six comparisons use pairs with uniform independent entries, as their two linear forms are independent. The four final terms give precisely the cocycle equation. Choose origins with $\alpha+14e\le99\gamma$. Thus $e\le99/(14\cdot512)<1/72$. Section 2 yields a normalized cocycle $C$ within $\Delta\le (22/3)e\le52\gamma$ of $F$.

It remains to exclude nonsplit extensions. The cocycle law gives $C(x,y)+C(x,x+y)=C(x,x)$. Consequently $q_0(x)=C(x,x)$ has support of density at most
$$
               \alpha+2\Delta\le(22/21)\,99\gamma<1/4 .
$$
In the group with product $(x,s)(y,t)=(x+y,s+t+C(x,y))$ the commutators lie in the central bit. They give a bilinear form on the quotient because commutators are central and the choice of lift is immaterial. Squaring a product therefore gives $q_0(x+h)=q_0(x)+q_0(h)+B(x,h)$ with $B$ this form. If $q_0(h)=1$, the derivative in direction $h$ is nonzero on at least half the points, requiring support of density at least $1/4$. Thus $q_0=0$ identically. The extension has exponent two and is a binary vector space. A section obtained by lifting a basis gives $C(x,y)=g(x)+g(y)+g(x+y)$. Undo the gauge and the translation. A translate of each of the three unary functions is still a function of its own argument. This proves §3.


## 4. Agreement between slices in the binary table

On $G$ with $z=x+y$ let $B(x,y,d)$ be the indicator of positive sign product on the simultaneous square, and $p(d)=\mathbb E_{x,y}B(x,y,d)$. Its mean is $\mu=1/8+\varepsilon$. We prove
$$
          \mathbb E p(d)(1-p(d))\le 21\varepsilon.              \tag{3}
$$
In each of the six orientations in [signed eighth §3](signed-eighth.md) use the fixed column $w$ and the label indices $i,j$ for the slice $B_w(i,j)$. Here $V_w=J-2B_w$ and $d=i+j$. Write $b_w(i)=\mathbb E_j B_w(i,j)$. In this section overbars include all six orientations. Put
$$
   u=\overline{\mathbb E_{w,i}(b_w(i)-1/8)^2},\qquad
   T=\overline{\Pr_{w,w',i,j,k}[\text{triangle parities differ}]} .
$$
The parities are the sums of the three $B$ entries on $i,j,k$ at independent $w,w'$. There are no failed returns, so this disagreement is precisely $2f(1-f)$ in the common-input comparison averaged over the three labels. The row term in that same deficit is $12u$. Thus
$$
                      h:=T+12u\le (21/2)\varepsilon .                 \tag{4}
$$
Let $D=B_w\mathbin{\mathrm{xor}}B_{w'}$ and $r_i$ be its row means. Write $R=\overline{\mathbb E_{w,w',i}r_i}$. Expanding the parity of the three difference bits gives
$$
      T=3R-6\overline{\mathbb E r_i^2}+4\overline{\mathbb E_{w,w'}\tau(D)}
           \ \ge\ 3R-6\overline{\mathbb E r_i^2}.
$$
For $r\ge0$ one has $r^2\le r/3+(4/3)(r-1/4)_+^2$, by a square for $r\ge1/4$. Since $r_i\le b_w(i)+b_{w'}(i)$, the mean square of the positive part is at most $4u$. Hence
$$
              R\le T+32u\le (8/3)h .
                                                                     \tag{5}
$$
Here the row bound for $r\ge 1/4$ has slack $(2r-1)^2/12$.

For fixed $d$ the three quantities $x,y,x+y$ are pairwise independent uniform under the original square law. In an orientation with label axis $z$, two independent columns at fixed $i,j=i+d$ sample $B$ independently given $z=i,d$. This follows by the bijective change of variables from $(x,y)$ to $(z,y)$. The same statement holds on every axis since one may permute the coordinates of the cell and the three differences remain $d$. Thus $R$ is twice the mean of the three residual variances after conditioning on $d$ and one of the three axes. For fixed $d$ the centered conditional expectations are pairwise orthogonal, so the sum of their squared norms is at most $\operatorname{Var}(B\mid d)$. The sum of the three residual variances is at least twice that variance. We obtain the estimate
$$
                   \mathbb E p(1-p)\le3R/4\le2h\le21\varepsilon,    \tag{6}
$$
which implies (3).

## 5. Rounding the direction law

Use normalized averaging for all kernels. Randomize a slice $B_w$ by a common uniform translation of its two indices, averaging also over $w$ and the six orientations. Write $A$ for the random symmetric kernel so obtained and $P=\mathbb E A$. Then $P(i,j)=p(i+j)$. In particular
$$
 \mathbb E\|A-P\|_{\rm HS}^2=\mathbb E_d p(d)(1-p(d))\le 2h.
$$
Since $A-P$ is symmetric, the Hilbert-Schmidt norm of its square is at most its squared Hilbert-Schmidt norm. We use this to bound $\|\mathbb E A^2-P^2\|_{\rm HS}$ by the same quantity.

Write $V=J-2A$. The square term of [signed eighth (7)](signed-eighth.md) gives $\mathbb E\|V^2+V/4-3J/4\|_{\rm HS}^2\le((21/2)\varepsilon-h)/2$. Also
$$
     \tfrac14\mathbb E[V^2+V/4-3J/4]
                       =\mathbb E A^2-P/8-\varepsilon J.
$$
Therefore for $\varepsilon\le 10^{-5}$,
$$
    \|P^2-P/8\|_{\rm HS}
       \le \sqrt{((21/2)\varepsilon-h)/32}+22\varepsilon
       \le\sqrt{\varepsilon/2}.                                     \tag{7}
$$
In the character basis $P$ has real eigenvalues $a_\chi=\mathbb E_d p(d)\chi(d)$. These characters are the ordinary binary linear signs and form an orthonormal basis by cancellation. There are no coefficients in $[1/40,1/10]$ since each such coefficient has $|a_\chi(a_\chi-1/8)|\ge1/400>\sqrt{\varepsilon/2}$. Put $S=\{\chi:a_\chi>1/10\}$. The farther root is at distance at least $1/10$. Hence
$$
 \sum_\chi(a_\chi-1_S(\chi)/8)^2
 \le100\sum_\chi(a_\chi^2-a_\chi/8)^2
 \le\min\left(50\varepsilon,\ \tfrac{110}{32}((21/2)\varepsilon-h)
                                   +1100(22\varepsilon)^2\right).   \tag{8}
$$
In the second bound we used $(a+b)^2\le1.1a^2+11b^2$ in (7). Positivity of $p$ gives $a_{\chi\psi}\ge a_\chi+a_\psi-\mu>1/16$ for two members, so the forbidden interval forces $a_{\chi\psi}>1/10$. The trivial character belongs to $S$, so $S$ is a subgroup.

Its order is eight. In fact $\sum a_\chi^2=\mu-\mathbb E p(1-p)$. At least sixteen members would contribute more than $.16>\mu$. At most four would give at most $4\mu^2+50\varepsilon<\mu-21\varepsilon$ by (8). These are the only alternatives since the order is a power of two. Put $H=\bigcap_{\chi\in S}\ker\chi$. The inverse transform of $1_S/8$ equals $1_H$ by character cancellation. Its mean is $1/8$, as required. Finally
$$
 \Pr[B(x,y,d)\ne 1_H(d)]
   =\mathbb E p(1-p)+\mathbb E (p-1_H)^2
   \le 2h+\tfrac{110}{32}((21/2)\varepsilon-h)+1100(22\varepsilon)^2\le42\varepsilon.                       \tag{9}
$$
The first equality uses conditional mean square and the binary values of the two tests. For any quotient $\pi$ with kernel $H$, subtract $L(\pi x,\pi y)$ from the given cell bits. Its positive-product test for the twist alone is $1_H$. Hence the remaining square failure rate is the left side of (9), which is at most $42/10^5<1/512$. Section 3 gives an initial approximation with error at most $52\cdot42\varepsilon=2184\varepsilon$. The subgroup is unique at this accuracy, since two distinct index-eight subgroups differ on density at least $1/8$.

## 6. The optimal first-order constant on a binary host

Choose the nearest sign of form (1) with the recovered quotient, and mark as errors the cells where it differs. Write $r$ for their density and $r_i$ for their density on a line of axis $i$ (row, column or label). Each $r_i\le1/2$ by optimality since flipping a whole line preserves (1). Set $s=\sum_i\mathbb E r_i^2$. At each error cell select **one** of its three axes having largest incident error density, breaking ties arbitrarily. Write $t_i$ for the density on a line of cells selected for this axis and $s_*=\sum_i\mathbb E t_i^2$.

Let $k$ count the error corners in a square with multiplicity. On $d\notin H$ the contribution to $\varepsilon$ is $1_{\{k\text{ odd}\}}$, and on $d\in H$ it is the negative of that indicator. Outside $H$ we use $1_{\{k\text{ odd}\}}\ge k-2\binom{k}{2}$. Inside $H$ pair up two formal corners whenever both are errors selecting the axis of their common line. There is at most one partner per corner, also at $d=0$ since the three formal pairings are distinct. If $j$ pairs are selected, $1_{\{k\text{ odd}\}}\le k-2j$.

The signed linear contribution from $k$ is $4r(1-2/8)=3r$. For each of the three axes there are two pairs of corners. Each is a pair of independent uniform cells on a uniform line before conditioning. Conditioning on $d\in H$ gives independent uniform cells in a common uniform coset of $H$ along that line. This uses the free coordinate on a row or column, and the row coordinate on a fixed label. The mean square of the coset densities is at least the mean square of the line densities. Thus each designated pair has unconditional probability of being two errors **and** $d\notin H$ at most $(7/8)\mathbb E r_i^2$, and probability of being a selected pair **and** $d\in H$ at least $(1/8)\mathbb E t_i^2$. We obtain
$$
          \varepsilon\ge 3r-\tfrac72s+\tfrac12s_*.                   \tag{10}
$$

Let $\int_E$ denote expectation over the whole table with the error indicator inserted. At each error cell write $m$ for the chosen density and $a,b$ for the other two. Then
$$
  s=\int_E(m+a+b),\qquad
  s-s_*=\sum_i\mathbb E(r_i-t_i)(r_i+t_i)\le2\int_E(a+b).
$$
For $0\le a,b\le m\le1/2$ one has
$$
           3m+4(a+b)\le 3/2+12(ma+mb+ab).
$$
For $m\ge1/3$ use $4\le12m$. Otherwise $3m+(4-12m)(a+b)\le11m-24m^2\le121/96$. Pairwise independence of the axes under the full cell law gives $\int_E(ma+mb+ab)\le 3r^2$, since the symmetric sum is the sum of the three products of the original line densities. It follows that
$$
      \tfrac72s-\tfrac12s_*\le\tfrac32 r+36r^2,\qquad
      \boxed{\varepsilon\ge\tfrac32 r-36r^2.}                       \tag{11}
$$
From §5, $r\le2184\varepsilon\le .02184$. Hence $3/2-36r>1/2$ and $r\le2\varepsilon$. Substituting once more proves $r\le\varepsilon/(3/2-72\varepsilon)$ as claimed. The estimate (11) itself applies at any distance when the error set is minimized over unary gauges for a fixed twist.

**Sharpness.** In dimension at least four, fix a linear bit $\ell$ nonzero on $H$. Starting from the twist, toggle just the cells $(0,y)$ with $\ell(y)=1$. This changes $1/(2n)$ of the cells. The parity flips exactly when $\ell(d)=1$ and the row pair includes zero. Its probability is $1/n$ and its signed contribution is $\varepsilon=3/(4n)$, since $\ell$ is balanced on each coset of $H$. For any fixed such $d$, the $n/2$ squares on rows $0,d$ and disjoint column pairs $y,y+d$ all have incorrect parity. Any correction keeping $H$ must touch at least $n/2$ cells. A correction changing $H$ must touch a fraction at least $(1/8-1/n)/4$ by the subgroup separation in §5 and a union bound over the four positions. For $n\ge32$ this too is at least $1/(2n)$. Thus the distance to the entire equality family is exactly $(2/3)\varepsilon$ along these examples. This concerns signed equality, without the extra balance constraints for the monochromatic minimum.

## 7. A binary model for a full Latin table with few nonreturns

We first ignore signs. This combines the random fitted label in [intercalate cube §§3–4](../intercalate-cube.md) with the short-word construction of [Pasch charts §2](pasch-charts.md). Here the translations need not be involutions or come from a Steiner system. We prove that $\delta\le10^{-6}$ implies a model with
$$
      |M-n|\le 1200\delta n,\qquad
      \text{at least }(1-3040\delta)n^2\text{ common cells}.         \tag{12}
$$
In each part the discarded fraction is at most $1000\delta$.

Take a random reference label $o$ and row $a$, and put $P_s=H_o^{-1}H_s$. Use the coordinates $s$ for rows $P_sa$, columns $H_oP_sa$ and the original labels. Define $s*t$ by $P_{s*t}a=P_sP_ta$. These are bijective charts by Latin completeness and the product is Latin with identity $o$. The cell on row $t$ with label $s$ has column $s*t$. Averaging over the reference choices,
$$
  \mathbb E_{o,s}d(P_s^2,I)=\delta,\qquad
  \mathbb E_{o,a,s,t}d(P_sP_t,P_{s*t})\le9\delta .                   \tag{13}
$$
For the second bound $\mathbb E d(P_sP_j,P_jP_s)\le3\delta$ follows by comparing $P_s^{-1}P_j$ to its inverse and replacing two inverses. At the fresh input $P_j a$ compare $P_{s*t}P_j a$ to $P_jP_{s*t}a=P_jP_sP_ta$, then commute $P_j$ past both factors. The first swap uses that $s*t$ is uniform for each fixed $o,a$ and independent of $j$. For the last two, the inputs $P_ta$ and $a$ are respectively uniform when the commuting pair and $o$ are fixed. Conditional on $o,a,s,t$, the input $P_j a$ is uniform. Thus all three charges are justified.

Fix references such that the sum of the two left-hand errors averaged over $s,t$ is at most $10\delta$. Call $s$ good when
$$
           d(P_s^2,I)+\mathbb E_t d(P_sP_t,P_{s*t})\le .01 .
$$
The discarded fraction $r$ is at most $1000\delta\le .001$. The identity is good. A good letter acting on $P_t$ changes its index by the permutation $t\mapsto s*t$ at mean distance at most $.01$ from the predicted translation. The inverse letter has the same mean cost with the inverse index permutation by invariance of the distance. For a word $W$ of length at most four in good letters and inverses, write $w$ for the resulting index permutation. Then
$$
                  \mathbb E_t d(WP_t,P_{w(t)})\le .04 .
$$
Each intermediate index is uniform. Apply this bound to two words at the same $t$. The distance between their two predicted translations is either zero or one, so the distance between the words is at most $.08$ or at least $.92$. Consequently distance less than $1/2$ defines an equivalence on these words. Also every such word can be shortened within $.05$ to $P_{w(t)}P_t^{-1}$ for some good $t,w(t)$, since the qualifying fraction is at least $1-2r$.

On classes with representatives of length at most two, multiply by concatenating and shortening. Changing both representatives and both shortenings costs at most $2(.08)+2(.05)<1/2$. Both bracketings of a triple are within $.10$ of the same unshortened product. The empty word gives an identity and the reversed inverse word gives an inverse. This defines a group of order $M$ containing the distinct classes $S$ of the good letters, each squaring to the identity. Whenever three indices $s,t,s*t$ are good and $d(P_sP_t,P_{s*t})<1/4$, their classes obey the multiplication rule because the shortening changes distance by at most $.05$.

For each group element $g$ choose a representative of length at most two. Except on a fraction at most $.08+2r$ of indices $t$, both $t,w(t)$ are good and $d(WP_t,P_{w(t)})<1/4$ by the mean cost $.02$. Thus $g[P_t]=[P_{w(t)}]$. Summing $|S\cap gS|$ over $g$ yields $M\le |S|^2/((1-.08-2r)n)<1.09n$. In particular $|S|>3M/4$. For each $s\in S$, over half the group consists of $t\in S$ with $st\in S$. Those $t$ commute with $s$ since all three square to the identity. The centralizer is therefore the whole group. Since $S$ generates, this is a binary vector space.

Each group element outside $S$ is a product of two elements in $S$ in at least $2|S|-M>.9n$ ways. For such a representation either $s*t$ is discarded or the original transition error is at least $1/4$. There are at most $(r+40\delta)n^2$ such pairs by (13) with the chosen references. Hence $M-|S|\le1200\delta n$, giving the size bound. At most $(3r+40\delta)n^2$ original cells have a bad index or large transition error. All other cells have additive coordinates under the injections into this group, proving (12).

## 8. Transfer with signs

Give common cells their actual sign bits and fill all other cells of the model arbitrarily. By (12) the unfilled fraction before this step is at most $5500\delta$ of the $M^2$ model positions. In a random model square, each corner has uniform position, so at most $22000\delta$ of the samples can use any added cell. On all remaining squares the ordered row and two labels give an injective map into the original return tests with the same four signs, also on repeated samples. It follows that
$$
           \lambda_G\le(n/M)^3\lambda+22000\delta
                       \le\lambda+26000\delta .
$$
Here $M\ge(1-1000\delta)n$ and $\delta\le10^{-6}$. Since $\delta\le112\varepsilon$ by [signed eighth (1)](signed-eighth.md), it suffices to take $\varepsilon\le 3\cdot10^{-12}$ to apply the binary result to $G$. Ignoring a further $O(\varepsilon n^2)$ sign disagreements proves the second statement of §1. When $n$ is a power of two, (12) forces $M=n$, and the partial injections extend to bijections. Only the binary sign repair has the sharp first-order constant of §6. The passage through the host approximation is quantitatively much weaker.

For the third statement, [signed eighth §9](signed-eighth.md) gives the identity before any changes of signs. Editing a fraction $r$ of cells changes each axis mean squared bias by at most $4r$, because the biases have magnitude at most one and the mean absolute change is at most $2r$. This proves the claimed control for the recovered sign. No count for general two-colour Latin tables is being assumed to have the binary minimum.


## 9. Checks and scope

[Finite checker](check_signed_stability.py) verifies the seven-square identity symbolically on the 512 triples of the three-dimensional formal binary space. It runs the cocycle repair on two order-32 examples, one noncommutative, including a nonsplit target in the binary case. The tests include 65,536 cocycle triples, 1,364,992 fitted-label inputs, 3,594,240 square samples and 34 instances of the local inequality (11). The one-row constructions are checked directly. The small-error numerical thresholds use exact rational comparisons. These computations do not certify every analytic step. For the balanced subclass and an obstruction to approximation by that subclass see [balanced twists](balanced-twists.md).

For related near-group work see the comparison at [Pasch charts §1](pasch-charts.md). The uniform finite two-cocycle repair in §2 uses the bar equation on all random triples with trivial binary coefficients. No stability assertion for an arbitrary generating presentation, or priority claim, is intended.

