# Arbitrary fixed degree in the central sampler

[PROOF, provisional hand proof.] The short amplification in §1 lets us require **all** the seed identities on an offset. This replaces the regularity and root arguments in [quartic sampling](../quartic-sampling.md). The use of density Hales–Jewett in §3 is as in that proof. There is no inverse theorem in this sampling lemma.

## 1. Smaller than any prescribed exponential of a polynomial

Let $R=\mathbb Z/p^a$ be fixed, $Y$ any finite $R$-module, $0\le c\le1$ on $Y$, and $T:R^r\to Y$ given by independent uniform columns. For every fixed $\epsilon>0$ and $D>0$, uniformly in $Y,c$, with probability tending to one as $r\to\infty$,
$$
    \Pr_{t\in Y}\left(\left|\mathbb E_x c(t+Tx)-\mathbb E c\right|>
                      \epsilon\right)\le p^{-r^D}.                 \tag{1}
$$
This strengthens [ring sampling (1)](../ring-sampling.md). Take $0<\epsilon<1$. Set
$$
 h=\lceil(D+2)\log_{3/2}r\rceil,\quad
 \delta=\epsilon/(2h),\quad b=\lceil\log_p(2/\delta)\rceil,\quad
 r_0=r-bh\ge r/2
$$
for large $r$. Start at tolerance $\epsilon/2$ with $r_0$ columns. Averaged over the columns and offset, the squared deviation is at most $p^{-r_0}$, since two coefficient vectors with primitive difference have independent uniform images after the common offset. By Markov the bad offset fraction is at most $Q_0=p^{-r/4}$ with probability tending to one.

Adjoin $b$ fresh columns $S$ and increase tolerance by $\delta$. Conditional on the previous columns let the previous bad offset fraction be $q$. For a new bad offset $t$, more than fraction $\delta$ of $x\in R^b$ have $t+Sx$ previously bad, by boundedness and averaging. Since $p^{-b}<\delta$ two such vectors differ modulo $p$. For any fixed such pair their offsets are independent uniform over $t,S$. Thus the conditional expected new bad fraction is at most $|R|^{2b}q^2$. If $q\le Q_j$, Markov bounds the probability of exceeding $Q_{j+1}=Q_j^{3/2}$ by $|R|^{2b}Q_j^{1/2}$. The sum of these bounds for $h$ steps is $o(1)$ and $Q_h\le p^{-r^D}$. This proves (1). The independent uniform offset in the pair calculation is indispensable. The estimate concerns the fraction of bad offsets for typical columns, without claiming a bound at a fixed prescribed offset.

## 2. Finite tests for difference polynomials

Use circle polynomials of difference degree at most $d$ on finite abelian groups killed by $m$. After subtracting a constant they take values killed by $m^d$. Indeed their first differences, after subtracting their values at zero, are killed by $m^{d-1}$ by induction. Sum along a cycle of length $m$ to bound each constant first difference at zero. The same argument gives the primary bound on each primary group. Moreover a polynomial splits into a sum of primary polynomials and a constant. Variation in any one primary input is killed by a power of its prime, hence every mixed difference between distinct primary inputs vanishes. These facts apply on Cartesian powers as well.

On $R^s$ a function $F$ of difference degree $\le d$ in any abelian target satisfies
$$
     F(x)=\sum_{|\alpha|\le d}
           \left(\prod_i {x_i\choose \alpha_i}\right)
              (\partial_1^{\alpha_1}\cdots\partial_s^{\alpha_s}F)(0).
                                                                    \tag{2}
$$
Here $\partial_i$ is forward difference by the basis vector. Use integer representatives and expand the shift operators by the binomial theorem. In particular at most $\binom{s+d}d$ tests suffice for identical vanishing. For a test with values in $\mathbb Z/p^c$, each summand in (2) depends on at most $d$ digit blocks. Its $j$th output digit, or that of any fixed binomial of its representative, has field degree at most $ad(p-1)$ by interpolation. For a sum take $\binom{\sum u_i}{p^j}\bmod p$ for digit $j$, using nonnegative lifts of these summands. In the binomial sum expansion at most $p^j$ summands occur nontrivially in a product. Therefore a zero test has field degree bounded in terms of $a,c,d,p$ alone. The field indicator of $L$ simultaneous tests has degree $O_{a,c,d,p}(L)$. If nonempty it has density at least $p^{-O_{a,c,d,p}(L)}$, by reducing exponents and induction using the leading coefficient in a variable on which the polynomial depends. The same bound holds on any finite $R$-module by a free presentation.

We use also that composing a degree-$d$ polynomial with a map given by sums of linear and bilinear expressions has difference degree at most $2d$. On an increment cube write its input as a constant plus a sum indexed by singleton and pair subsets of the increments, each term present exactly when its subset is present. Expand the translations by these terms as identity plus difference at the constant base. Only products of at most $d$ differences survive. Each depends on at most $2d$ increment bits, proving the assertion. This argument handles repeated variables and requires no division.

## 3. Restriction on a chart

The statement and notation are those of [quartic sampling §1](../quartic-sampling.md) on the integer chart, now for any fixed exponent $m$, with arbitrary fixed difference degree and a bounded number of central arguments per reading. Work on one primary module $W$ at a time, coefficients in $R$ as above. Protect mixed observables averaged over the remaining components, then proceed to the next component. Use the full correction subgroup projected to this component. Nonnegative extra counts can be prescribed on any fixed finite list of formal configurations per output dimension provided they have uniformly vanishing old means and the central variables after restriction are independent uniforms on the smaller group. In particular one may use inputs parametrized by three ordinary axis values on any true square. On the other axes their affine corrections must be consistent under restriction.

Fix the output width, dimension and error $\nu>0$. Let $N$ be the number of cells, $k_0$ bound the number of generators of $K$, and $L\ge1$ bound the number of extra counts. Choose $l$ large and fixed, $Y=W^l$. For each active old cell $s$, set
$$
  c_s(y)=\max_F\left|\mathbb E_{\alpha_1,\ldots,\alpha_j\in R^l}
          F(y\alpha_1,\ldots,y\alpha_j)-\mathbb E_{W^j}F\right|
$$
over its bounded list of observables of bounded arities $j$. For an empty list use zero. For uniform $y$, each squared error is bounded in mean by the failure probability of rank $2j$ for $2j$ uniform columns over $\mathbb F_p$ of length $l$. A unit minor gives independent uniforms by surjectivity. Choose $l$ to give $\mathbb E c_s\le\nu/(100N)$ and rank failure at every required arity at most $\nu/(100L)$, including the arities of the extra counts.

For every new cell require
$$
          Q(y\alpha_1+d_1,\ldots,y\alpha_j+d_j)
                  =Q(y\alpha_1,\ldots,y\alpha_j)                    \tag{3}
$$
for all its readings, all coefficient columns and all $d_i\in K$. The list length is bounded independently of the old dimension. Its joint solution set is invariant by $K^l$ since all shifts are required. The equations imply invariance on $W'=K+\operatorname{span}_R y$. For a fixed $T:R^r\to Y$ require (3) for **every** $y=t+Tx$, $x\in R^r$. By (2) there are $O((1+r)^d)$ equations in $t$, each of degree at most $d$, when the original readings have degree at most $d$. Hence the set $\mathcal S$ of offsets is $K^l$-invariant and, if nonempty, has density $\ge p^{-C(1+r)^d}$ for fixed $C$ independent of $r$ and the old dimension.

Choose $r$ sufficiently large and fixed. By (1) at $D=d+2$, tolerance $\nu/(100N)$, some $T$ works on a positive fraction of the active cells. Keep those cells. Impose (3) at $y=Tx$ for every $x$ by the auxiliary matrix argument of [integer charts §4](integer-charts.md). Explicitly, at a fixed old cell write each $d_i$ as a formal combination of the generators $B(i,D_s),B(j,D_s),B(D_s,D_t)$ in the copying matrix. The old bilinear containment gives values in $W$. Every difference in (3) has degree at most $2d$ in this matrix by §2 and vanishes at zero. For $d\ge1$ colour with its values at all nonempty subset sums of $2d$ auxiliary matrices, for the entire fixed list. The joint alphabet has a positive-density colour class on retained cells. Apply blocked [density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2) with independent toggles of each auxiliary matrix by the copying matrix $H$ on the variable blocks. At each new cell, the first difference by $H$ vanishes at every nonempty subset sum of the baseline matrices. Its $2d$-fold difference vanishes, giving zero at the empty sum too. Constant readings are automatic. Thus $0\in\mathcal S$ on the resulting grid. In particular the large constants in the colour set are fixed before the input dimension tends to infinity.

Draw $t$ uniformly from $\mathcal S$ and $x$ independently uniform. For $y=t+Tx$ the law is $K^l$-invariant and dominated by $p^{C(1+r)^d}$ times uniform. At every retained cell (1) shows
$$
                 \mathbb E c_s(y)\le 2\nu/(100N)
                                      +p^{C(1+r)^d-r^{d+2}} .
$$
For each fixed $y$ the error of the mean on $(W')^j$ is at most $\mathbb E_{d'\in K^l} c_s(y+d')+\nu/(100L)$. To see this add independent uniform $K$ shifts to the coefficient samples and replace them by $d'\alpha_i$ at full column rank. Taking expectations and summing the averaged $c_s$ gives probability above $3/4$ of preserving all cell means within $\nu$ for sufficiently large $r$. For extra counts use the same coefficient sampling with fresh independent $K$ shifts. On the full rank event their expectations are at most the fixed domination constant times the old vanishing means. The total deficient-rank cost is at most $\nu/100$, paid **before** domination. Markov gives a common choice. This proves the claimed restriction. As in the earlier charts take the output dimension growing and tolerance decreasing sufficiently slowly through a bounded number of passes.

This proof only needs polynomial invariance, bounded observables, and nonnegative vanishing counts. No assertion about a signed integral at every square is being used.

## 4. Arithmetic checks

[Finite checker](check_offset_amplification.py), seed 11571176. On 450 trials it found 3,002 final bad offsets, each with earlier bad offsets in distinct residue classes. In 181 nonprimitive pair tests the uniform pair property failed. For a degree-five binomial example on modules modulo eight and nine, it tested 870 offsets, 64 of them feasible, and all 63,942 reconstructions of the first difference from low-order coefficients. This tests the finite identities, without simulating the asymptotic tail.
