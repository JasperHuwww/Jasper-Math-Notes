# An explicit gap in the common vertex estimate

> **Later status.** [The growing-band estimate](growing-rank-gap.md) gives a larger asymptotic saving with an unspecified positive constant.

Local proof draft. We quantify [the rank obstruction](noisy-rank-gap.md). The independent collaboration thread suggested the Chebyshev polynomial test, the localized matching test and the numerical parameters. We use a secant bound on **every reoptimized fibre** rather than an equality hypothesis. This proof refers to the lemmas of the preceding note, without assuming its conclusion.

## 1. Statement

Let $A\subseteq[1,N]$ be nonempty and occupy at most half the classes modulo every odd prime square. This includes sets for which every sum, including doubles, is squarefree. Write
$$
 L=\log(2N),\quad \ell=\log L,\quad n=L/\ell,\quad
 \Delta=L/\ell^2,\quad V=\log\log\ell,\quad m=8/11,\quad
 c_*=\log(3\sqrt3/4),\quad a=c_*/2 ,
$$
$$
 K=\tfrac12\log(\pi e)-\log4,\qquad
 C_2=\frac{2c_*}{121}\left(2(1+\log2)-K-\frac{c_*}{11}\right).
$$
For all sufficiently large $N$ we obtain
$$
 \boxed{\quad
 \frac{\log |A|}{\log N}\le m-\frac{4c_*}{121\ell}
 -\frac{c_*V/121+C_2+2\cdot10^{-9}}{\ell^2}.
 \quad} \tag{1}
$$
The improvement is explicit in the coefficient. We give no effective threshold in $N$. The asymptotic comparison is with [the common vertex estimate, (2)](common-vertex-slicing.md). The implicit tail correction beyond that estimate in [the quantitative refinement, (6)](common-vertex-rate.md) is $o(\ell^{-2})$ in the exponent. The two valid bounds can be used separately.

Here are the fixed parameters for this proof. Throughout, $o(1)$ is as $N\to\infty$ with all these numbers fixed.
$$
 \delta=2\cdot10^{-9},\quad \rho\in\{j/10^4:1\le j\le20\},\quad t=(1-\rho)/2,
 \quad w=26\rho,\quad k=24,\quad \eta=10^{-12},
 \quad \sigma=10^{-3},\quad p_0=0.015,\qquad U=\rho n.
$$
We choose one value of $\rho$ in §3 along a subsequence. The unit $U$ is used for counts. Rounding a fixed multiple of $U$ to an integer changes estimates by $o(U)$.

## 2. Transfer from a violation

Suppose (1) fails on a sequence. Use
$$
 \beta_L=\frac{c_*}{2\ell-V/2+K},\qquad \beta(b)=\beta_L+b/\ell^2,
 \qquad b_0=-a\log t,\quad\beta=\beta(b_0),\qquad
 \Psi(b)=m\int_0^b(1-2e^{-z/a})_+\,dz.
$$
Write $G_T(b)=F_T(\beta(b))/\Delta$, with $F_T$ the log optimal energy on $T$ in its given integer lattice as in [the rank obstruction, §§1–3](noisy-rank-gap.md). By [the three-prime bound](upper-eight-eleven.md), $\log |A|/L\to m$. Put $\varrho=E(A)/|A|^3$. By [the energy alternative, §§1, 3](three-prime-energy.md),
$$
 \log\varrho\ge11\log|A|-8\log N-O(\ell).
$$
Adding $\beta_L\log|A|$ and substituting the violating size gives
$$
 (\log\varrho+\beta_L\log|A|)/\Delta
 \ge -ma(1+\log2)-11\delta-o(1).
$$
Indeed the $1/\ell$ coefficients cancel, and the extra deficit $\delta$ in the size coefficient costs $(11+\beta_L)\delta$ here.

This meets condition (3) of [the common vertex proof](common-vertex-slicing.md), which supplies $S\subseteq A$. Its §§4–5 give $G_S(0)=0$ eventually and
$$
 \limsup (G_S(b_2)-G_S(b_1))\le\Psi(b_2)-\Psi(b_1)
 \quad(0\le b_1\le b_2\text{ fixed}).
$$
Its uniform test (7) gives $G_S(B)\ge mB-ma(1+\log2)-11\delta-o(1)$ for every fixed $B>b$. Subtract the increment bound on $[b,B]$ and then let $B\to\infty$. Hence
$$
 G_S(b)\ge\Psi(b)-11\delta-o(1),\qquad
 G_S(b)\le\Psi(b)+o(1)\quad(b\ge0\text{ fixed}). \tag{2}
$$
The following argument also works given such an $S$ and the forced prime squares of the common vertex construction directly.

## 3. A size bound for all the fibres that will be used

Put $\rho_j=j/10^4$ and $b_j'=a\log(2/(1-\rho_j))$ for $0\le j\le20$, $h_j=b_j'-b_{j-1}'$ for $1\le j\le20$, and
$$
 \mathcal L=2a\eta\log(1+\sigma^{-2})/p_0.
$$
By (2), $G_S(b_0')=o(1)$ and
$$
 G_S(b_{20}')\ge ma(-\log(1-\rho_{20})-\rho_{20})-11\delta-o(1)
 \ge ma\cdot 2\cdot10^{-6}-11\delta-o(1).
$$
On the other hand $h_j\le a\cdot10^{-4}/0.998$, whence
$$
 \sum_{j=1}^{20}(0.59\rho_j h_j+\mathcal L)
 \le 0.59 a\cdot210\cdot10^{-8}/0.998+20\mathcal L
 < ma\cdot 2\cdot10^{-6}-11\delta-8\cdot10^{-10}.
$$
For the strict margin, factor out $a$ and use $a=\tfrac14\log(27/16)>0.13$ (the first two terms of the series for $\tfrac12\operatorname{arctanh}(11/43)$ suffice) and $\log(1000001)<14$ (use $e>2.7$). Passing to a subsequence fixes an index $j$ with
$$
 G_S(b_j')-G_S(b_{j-1}')\ge 0.59\rho_j h_j+\mathcal L+10^{-11}.
$$
Use $\rho=\rho_j$ for the rest of the proof, so that $b_0=-a\log t=b_j'$. Suppose a nonempty finite set $T$ in an integer lattice projects injectively by an additive coordinate into $S$, and
$$
 G_T(b_0)\ge G_S(b_0)-\mathcal L-o(1). \tag{3}
$$
This includes $S$ itself. At $b_{j-1}'$ we have $G_T(b_{j-1}')\le G_S(b_{j-1}')$ by projection. For **any** optimizer at $b_0$ with law $\nu$ and positive support $C$, the subgradient $H(\nu)/L$ is bounded below by the left secant. Thus
$$
 \frac{\log|C|}{L}\ge\frac{H(\nu)}{L}
 \ge 0.59\rho+\frac{10^{-11}-o(1)}{h_j}>0.59\rho. \tag{4}
$$
The choice of $j$ is made once, before choosing any graph, projection, matching or observation.

Take $T=S$ and write $B_0$ for the optimizer support, $\mu_0$ for its law and $D_0$ for its difference gcd. By the forced squares in [the common vertex construction, §4](common-vertex-slicing.md) up to $(t-\epsilon)L$ for every fixed $\epsilon>0$, the part of $D_0$ from primes at most $tL$ has log at least $(1-\rho-o(1))L$. Reindexing $B_0$ on its progression gives
$$
 \log |B_0|\le m(L-\log D_0)+o(L).
$$
Here and below, on a progression of polynomial length with fixed positive exponent, the three-prime bound uses only one band. Omit the $O(L)$ prime divisors of the step from that band and use the invertible affine changes at the other primes. For a sequence of lengths with exponent tending to zero the trivial estimate suffices. Passing to subsequences covers intermediate lengths, with the same estimates for a union of progressions of the same step by using their common upper length.

Take the primes in $(tL,(t+w)L]$ coprime to $D_0$, and call them $\mathcal P$. Each omission consumes at least $\ell+O(1)$ in $\log D_0$ beyond the forced part. By (4) and $1-0.59/m=0.18875$, fewer than $0.19U$ are omitted eventually. By the prime number theorem
$$
 25.8 U<|\mathcal P|\le(26+o(1))U. \tag{5}
$$
For every $C$ as in (4) projecting into $B_0$, two consequences will be useful. Suppose at $p\in\mathcal P$ the lift $Y_p$ is an integer representative of a unit affine map of $x\bmod p^2$ of range size at most $p^2$.

* Fewer than $0.095U$ lifts are constant on $C$. Otherwise each of $\lceil0.095U\rceil$ constant lifts fixes a residue modulo its prime square in addition to the progression of step $D_0$. The reindexed upper bound for $\log|C|/(\rho L)$ is $m(1-2\cdot0.095)+o(1)<0.59$.
* A disjoint matching of pairs with $Y_p\pm Y_{p'}$ constant on $C$ has fewer than $0.152U$ pairs. Indeed choose $\lceil0.152U\rceil$ such pairs. Each allows $O(L^2)$ joint residue choices and imposes two prime squares. CRT and the progression estimate give at most
$$
 2\cdot 0.152 + m(1-4\cdot0.152)+o(1)<0.59
$$
for the same ratio. The signs and constants may depend on the pair. Both counts are uniform over the allowed supports.

## 4. Exact lifts and the actual entropy

Use the centred lifts $Y_p$ on $B_0$ and the scale $\lambda=t^2 L^2/(4\sqrt{2\log\ell})$ of [the rank obstruction, §2](noisy-rank-gap.md). The hypotheses for its one-prime argument hold everywhere on $\mathcal P$. Indeed $p\nmid D_0$ gives a nonconstant first digit of the positive support. The vanishing cap follows from [the optimizer dichotomy](optimizer-small-primes.md). The tilted energy lower bound follows from the actual quartet law. Since $\log p=\ell+O(1)$ and $b_0$ is fixed, the bounded remainder, radius upper bound, arithmetic ordering and cyclic tails used there apply without any assumption of equality in (2). In particular
$$
 \mathbb E_{\mu_0}Y_p^2/\lambda^2\le(p/(tL))^4+o(1).
$$
Sum using the prime number theorem over the entire band for an upper bound. The resulting bound is increasing with $\rho$ and at $\rho=0.002$ is still
$$
 U^{-1}\mathbb E_{\mu_0}\sum_{p\in\mathcal P}Y_p^2/\lambda^2
 \le \int_0^{26}(1+z\rho/t)^4\,dz+o(1)<32.014 .
$$
Keep vertices satisfying $\sum_p Y_p^2/\lambda^2\le32.02U$, an event of probability bounded below by an absolute positive constant. Lift to the graph of all $Y_p$ with the original integer coordinate $X$. By the quartet defect entropy argument of [§2 there](noisy-rank-gap.md), the log optimum on this restricted graph is at least $F_S(\beta)-o(\Delta)$. In detail, the four marginal tail bounds at the $1/16$ grid and the four-indicator inequality give probability $\le\ell^{-2.6+o(1)}$ for each nonzero defect. The entire defect vector still has entropy $o(\Delta)$ when the first slot passes the vertex test. One prescribed defect therefore has joint probability with that test at least $\exp(-o(\Delta))$. Fourier Hölder for the translated count with the first input restricted gives the asserted lower bound.

Reoptimize on this restricted graph. Denote the positive support by $B$, the law by $\mu$, the quartet by $\Pi$, and $H=H(\mu)$. From now on equations are in the graph. Every $Y_p$ is an exact integer additive function there. We have
$$
 G_B(b_0)\ge G_S(b_0)-o(1),\qquad H>0.59\rho L,\qquad
 v_p=(Y_p-\mathbb E_\mu Y_p)/\lambda,\qquad
 \sum_{p\in\mathcal P}\|v_p\|^2\le32.02U. \tag{6}
$$
Norms are in $L^2(\mu)$, with centred representatives for additive functions modulo constants. On the positive support of any new optimizer on any nonempty subset of $B$, **every nonconstant integer additive function** has standard deviation at least $(1-o(1))\lambda$ by [the integer length bound](freiman-information.md) and the expansion in [the rank obstruction, §3](noisy-rank-gap.md). The error is uniform and standard deviations at this step use the new law.

Let $V_0$ be the real span modulo constants of the lifts, let $\Lambda_0$ be its saturated lattice of integer additive coordinates and put $d=\dim V_0$. Here the actual $H$ replaces the asymptotic equality used in the earlier rank argument. By [sharp Freiman information, (2)](sharp-freiman-information.md) and $F_B\ge0$,
$$
 (c_*-o(1))d\le\beta H-F_B(\beta)\le\beta H,\qquad
 d\le H/(2\ell)+o(n).
$$
In fact $d\le|\mathcal P|=O(n)$ and $d\to\infty$ by separation. The lifts separate by (5), since $D_0\prod_{p\in\mathcal P}p^2>N$. The dual lattice entropy comparison of [the rank obstruction, (11)](noisy-rank-gap.md) gives
$$
 H-o(L)\le\log\operatorname{covol}(\Lambda_0)
       \le 2d\ell+O(d)\le H+o(L). \tag{7}
$$
The middle estimate uses a basis in real span selected from the $O(L^2)$-length lifts. Thus all three estimates match at the **same unknown entropy**.

Use $X'=(X-x_0)/D_0$, $\|X'\|\le N^{\rho+o(1)}$. If $X'$ is outside $V_0$, divide its class by $\prod_{p\in\mathcal P}p^2$ using the unit congruences exactly as in [§5 there](noisy-rank-gap.md). Adjoining this divided vector to $\Lambda_0$ gives a separating lattice of log covolume at most
$$
 H+(\rho-2\cdot25.8\rho)L+o(L),
$$
contradicting the first bound of (7) for a separating lattice. Thus $X'\in V_0$.

Apply the quotient construction of the same §5. Its only volume input for the minimizing sublattice is $\log\operatorname{covol}(\Lambda_0)=2d\ell+o(L)$ from (7). The resulting subspace $V_*$ has dimension $o(n)$ and cannot contain $X'$ since its sublattice has log covolume at most $o(L)$ while $H>0.59\rho L$. In the orthogonal quotient by $V_*$ the shortest nonzero tensor of degree $k$ has length at least $L^{2k-o(1)}$. The divisibility and volume comparison of (14) there now gives, for the rank $R$ of the projected $k$-th powers,
$$
 R\le (2k\rho/3+o(1))n=(16+o(1))U. \tag{8}
$$
Indeed, for $r\ge R-1$ independent powers omitting the projected $X'^{\otimes k}$ from their span, the comparison gives $2r\ell\le k\rho L+r\ell/2+o(L)$. The equality $w=k\rho$ of the earlier parameter choice plays no role in this comparison.

## 5. Using a different observation test for each short list or matching

Let $V'$ be any subspace of centred additive functions on $B$ of dimension $d'\le\eta n$. Let $P$ project away from $V'$. Write $W$ for the evaluations of an orthonormal basis of $V'$. Use the four observations $T_i=W(X_i)+\sigma G_i$ with the matching Gaussian quartet, and write $\mathbf T=(T_i)_i$. As in [the observation inequality (8)](noisy-rank-gap.md),
$$
 J=I(X_1;T_1)\le(d'/2)\log(1+\sigma^{-2}),\qquad I(\mathbf X;\mathbf T)\le 3J .
$$
For an event $A_1$ depending on the first vertex and the observations, let $C_{\mathbf T}$ be its passing set of vertices at fixed observations. If $\Pr(A_1)\ge p_0$, some nonempty such set satisfies (3). Indeed, applying that inequality to the conditional four slots given $\mathbf T$ and the event bit, and bounding the three other log optima by $F_B(\beta)$, gives
$$
 \mathbb E\,1_{A_1}\big(F_B(\beta)-F_{C_{\mathbf T}}(\beta)\big)
 \le4(\beta J+\log2).
$$
Only passing observations enter this expectation. The best passing fibre therefore loses at most $(\mathcal L+o(1))\Delta$ by $\beta\ell\to a$ and (6). In particular the size and both CRT bounds in §3 apply after reoptimizing there.

For any fixed vector $v$ in our function space use the scalar product of its $V'$ coefficients with $T_1$ to predict its value at $X_1$. Its mean squared error is
$$
 \|Pv\|^2+\sigma^2\|(1-P)v\|^2. \tag{9}
$$
At **fixed** observations the prediction is an ordinary constant. This allows two applications on selected subfamilies.

* If at least $1.53U$ projected vectors $z_p=Pv_p$ have norm below $0.96$, choose $\lceil1.53U\rceil$ of them. The average expected squared error for predicting the corresponding $v_p$ is at most $0.96^2+0.000033$ by (6) and (9). The probability that the observed average squared error is at most $0.936$ exceeds $p_0$ by Markov. Reoptimize on a passing fibre as just proved. Every nonconstant coordinate has variance at least $1-o(1)$ there in the normalization of (6), and its mean squared error about any fixed centre is at least this variance. Hence at least $(0.064-o(1))1.53U>0.095U$ lifts are constant there, a contradiction.
* If there is a disjoint matching of at least $0.89U$ pairs with $\|z_p\pm z_{p'}\|<0.90$, choose $\lceil0.89U\rceil$ of them, with the appropriate signs. Predict the corresponding $v_p\pm v_{p'}$. The expected average error is at most $0.90^2+2\sigma^2\cdot32.02/0.89$, by disjointness and $\|v\pm v'\|^2\le 2(\|v\|^2+\|v'\|^2)$. Markov gives probability greater than $p_0$ for an average at most $0.824$. On a reoptimized passing fibre at least $(0.176-o(1))0.89U>0.152U$ pairs must then have constant signed sum by the same variance bound. This contradicts the other CRT bound.

These tests need no common choice of passing fibre for different matchings or subspaces. In the first test replacing $0.936$ by $0.935$ would leave the Markov estimate below $p_0$.

## 6. A polynomial test of the rank

Use for $V'$ the span of $V_*$ and the first $\lfloor\eta n/2\rfloor$ eigenvectors of $\sum_p v_p\otimes v_p$ in decreasing eigenvalue order, within $V_0$. By (7) there are enough eigenvectors. Eventually $\dim V'\le\eta n$. For the corresponding $P$, (6) gives
$$
 \left\|\sum_p z_p\otimes z_p\right\|_{\rm op}
 \le 32.02U/(\lfloor\eta n/2\rfloor+1).
$$
Fewer than $5.74U$ of the original norms exceed $1.45$. Indeed at least $(25.8-0.095)U$ lifts are nonconstant by §§3–4, each with squared norm at least $1-o(1)$. The number of large ones in units of $U$ is therefore at most $(32.02-25.7)/(1.45^2-1)<5.74$ for large $N$.

Remove those large norms, remove projected norms below $0.96$ and remove the endpoints of a maximal matching of short signed pairs from §5. This leaves an index set $I$ with
$$
 |I|>(25.8-5.74-1.53-2\cdot0.89)U=16.75U,\qquad
 0.96\le\|z_p\|\le1.45,\qquad\|z_p\pm z_{p'}\|\ge0.90\quad(p\ne p').
$$
For $u_p=z_p/\|z_p\|$ and $x_{pj}=\langle u_p,u_j\rangle$ this gives
$$
 |x_{pj}|\le c=0.808\quad(p\ne j),\qquad
 \sum_{j\in I}x_{pj}^2\le B_*:=1.4\cdot10^{11}.
$$
For the first bound maximize $(s^2+r^2-0.90^2)/(2sr)$ on $[0.96,1.45]^2$. It is convex in either variable separately and all four corners give less than $c$. The second bound uses the operator bound divided by $0.96^2$, with $\rho\le0.002$.

Use the Chebyshev polynomials $T_0=1$, $T_1(x)=x$, $T_{j+1}(x)=2xT_j(x)-T_{j-1}(x)$ and the symmetric matrix
$$
 A_{pj}=\frac{x_{pj} T_{23}(x_{pj}/c)}{T_{23}(1/c)}.
$$
It has diagonal one. The polynomial in the numerator involves only powers of the same parity as $k=24$, of degree at most $k$. Each lower power $u_p^{\otimes(k-2j)}$ is a linear image of $u_p^{\otimes k}$ by contracting $j$ disjoint pairs of slots, because $\|u_p\|=1$. Hence every column of $A$ is evaluation of one linear functional on the list of degree-$k$ tensors. Its rank is at most their span dimension, which is at most $R$ since $P$ kills $V_*$ and the rescaling is nonzero on $I$.

On $[-1,1]$ one has $|T_{23}|\le1$ by the cosine identity. Consequently
$$
 \operatorname{tr}(A^2)\le |I|\left(1+B_*/T_{23}(1/c)^2\right)<1.018|I|.
$$
The strict comparison uses only the rational recurrence at $1/c=125/101$. Cauchy on the nonzero real eigenvalues is valid even if the matrix is indefinite. It yields
$$
 R\ge\operatorname{rank} A\ge\frac{(\operatorname{tr}A)^2}{\operatorname{tr}(A^2)}
 >\frac{16.75}{1.018}U>16.4U ,
$$
contradicting (8). This proves (1).

The [rational checks](code/check_noisy_rank_gap.py) include the finite secant comparison, both observation thresholds, the frame constants and the polynomial recurrence. [Selected algebra in Lean](NoisyRankGap.lean) checks only finite inequalities and identities. The analytic and asymptotic arguments remain informal.
